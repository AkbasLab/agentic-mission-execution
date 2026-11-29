"""A team of navigating agents flown on the mock town, and what the team is judged on.

    run = fly_nav_team_on_mock(nav, mission, 4, "rule")
    run = fly_nav_team_on_mock(nav, mission, 2, "llm", ask=echo_ask)
    run.met, run.why, run.as_json()

One mock world with the town in it and every drone on its own pad (the live
spawn layout: 4 m apart along x). Each drone has what the single agent has
(`nav_agent_flight`): its own sensors, executor, battery, book, navigator
and guardian with the static map -- and, as the study's own team flights
have, the message bus, so that heartbeats reach the guardians and their
separation check has teammates to look at. The books are joined to one
`TeamRadio` (`team.py`): statuses, announced routes, words. One thread per
agent on the world's clock, each a tenth of a second after the last, so that
no two choose at the same instant and a run is the same run every time.

ONE MODEL SERVES THE TEAM: the asks are made one at a time, as one server
would answer them. Unless the model's time is paid (`think_s`, 2026-11-22):
then a drone waits `think_s` of mission time for each answer while the
others fly on (`NavPolicy`, THINKING TIME), and with `parallel` the asks of
drones waiting at once go to the server together, for a server that answers
several at once (Ollama's OLLAMA_NUM_PARALLEL). `ahead_s` asks ahead while a
drone flies (`NavPolicy`, ASKING AHEAD). None of it changes a run without it.

JUDGED, from what the drones did:

    every place was visited                     by ANY drone: a point of a flown path within ARRIVED_M of it
    the patrol lasted its whole time            every drone's book, to the end; none ended early
    no battery fell under its reserve           each drone's own
    nothing was touched but the ground          the mock's contacts with the town, for every drone
    no two drones came within MIN_APART_M       both in the air, from the flown paths, a quarter second at a time
    every drone came home and landed            on the ground at the end, on its own pad
    every agent ended the mission itself        a FINISH decision, not the time limit

and what is REPORTED, not judged: how often the team visited each place and
the longest any went without a visit by anyone; the closest two drones
came; what each drone did; what was said.

THE MOCK IS NOT EVIDENCE of what several drones do in CarlaAir: it moves
points in straight lines at a constant speed, with no overshoot and no wake.
"""

from __future__ import annotations

import math
import random
import threading
from dataclasses import dataclass, field
from types import SimpleNamespace
from typing import Any, Callable

from agentic_uav.agents.drone_agent import DEFAULT_TICK_S, DroneAgent
from agentic_uav.control.action_executor import ActionExecutor
from agentic_uav.control.skills import SkillRunner
from agentic_uav.control.static_nav import OBSTACLE
from agentic_uav.core.messages import MessageType
from agentic_uav.core.models import Position
from agentic_uav.experiments.single_agent import MESSAGE_DELAY_S
from agentic_uav.safety import guardian as g
from agentic_uav.simulator.message_bus import MessageBus
from agentic_uav.simulator.mock_adapter import MockVehicleAdapter, MockWorld
from agentic_uav.simulator.observer import mock_trajectories
from agentic_uav.simulator.sensing import mock_sensors

from .nav_agent_flight import LANDED_WITHIN_M, LAYER_M, _battery, _book, guardian_limits
from .nav_core import ARRIVED_M, HOME, NavCore
from .nav_mission import NavMission, as_ordered, ordered, watched_since
from .nav_policy import NavPolicy
from .nav_rule import RuleNavigator
from .places import Place, make_places
from .team import TeamRadio, team_drones, team_pads, team_scenario
from .car import DEPOT, CarAgent, CarBody, CarCore, CarPolicy, CarRule
from .roads import RoadGraph

__all__ = ["TeamRun", "fly_nav_team_on_mock", "judge_team", "closest", "team_visits", "MIN_APART_M", "STAGGER_S",
           "START_SPREAD_S", "start_delays", "thinking_wait"]

MIN_APART_M = 2.0               # the scenario's own minimum separation: nearer than this in the air is a failure
STAGGER_S = 0.1                 # each agent begins this long after the last: no two choose at the same instant
START_SPREAD_S = 5.0            # with a start seed: each agent begins up to this much later, in a seeded order
SAMPLE_S = 0.25
TICK_S = DEFAULT_TICK_S         # the agents' tick: thinking time is a whole number of them


@dataclass(frozen=True)
class TeamRun:
    mission: NavMission
    policy: str
    drones: tuple[str, ...]
    met: bool
    why: str
    duration_s: float
    visits: dict[str, dict[str, Any]]              # per place: the team's visits, and the longest wait
    apart: dict[str, Any]                          # the closest any two drones came, in the air
    radio: dict[str, Any]
    each: dict[str, dict[str, Any]] = field(default_factory=dict, repr=False)      # per drone, as a NavRun's json
    orders: list[dict[str, Any]] = field(default_factory=list)                 # each of Command's, and what came of it
    start: dict[str, Any] = field(default_factory=dict)                         # the start seed and each delay
    asking: dict[str, Any] = field(default_factory=dict)                        # thinking time, asking ahead, parallel

    def as_json(self) -> dict[str, Any]:
        return {"kind": "nav_team_run", "mission": self.mission.as_json(), "policy": self.policy,
                "drones": list(self.drones), "met": self.met, "verdict": self.why,
                "duration_s": round(self.duration_s, 1), "visits": self.visits, "apart": self.apart,
                "radio": self.radio, "each": self.each, "start": self.start,
                **({"orders": self.orders} if self.orders else {}),
                **({"asking": self.asking} if self.asking else {})}


def _at(path: list[tuple[float, float, float, float]], i: int, t: float) -> tuple[int, tuple[float, float, float]]:
    """(index, position) of a path at time `t`: straight between its points, its last point after its end."""
    while i + 1 < len(path) and path[i + 1][0] <= t:
        i += 1
    a = path[i]
    if i + 1 >= len(path) or t <= a[0]:
        return i, a[1:]
    b = path[i + 1]
    f = (t - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 0.0
    return i, tuple(a[k] + (b[k] - a[k]) * f for k in (1, 2, 3))


def closest(paths: dict[str, list[tuple[float, float, float, float]]], floor_m: float = 1.0) -> dict[str, Any]:
    """The nearest any two drones came to each other while both were more than `floor_m` up."""
    names, best = sorted(paths), None
    end = max((p[-1][0] for p in paths.values() if p), default=0.0)
    for n, a in enumerate(names):
        for b in names[n + 1:]:
            if not paths[a] or not paths[b]:
                continue
            i = j = 0
            for k in range(int(end / SAMPLE_S) + 1):
                t = k * SAMPLE_S
                i, pa = _at(paths[a], i, t)
                j, pb = _at(paths[b], j, t)
                if pa[2] > floor_m and pb[2] > floor_m:
                    d = math.dist(pa, pb)
                    if best is None or d < best["min_m"]:
                        best = {"min_m": d, "at_s": t, "drones": [a, b]}
    if best is None:
        return {"min_m": None}
    return {"min_m": round(best["min_m"], 2), "at_s": round(best["at_s"], 1), "drones": best["drones"]}


def team_visits(mission: NavMission, places: dict[str, Place], paths: dict[str, list[tuple[float, float, float, float]]],
                floor_m: float, since: dict[str, float] | None = None) -> dict[str, dict[str, Any]]:
    """Per place, from the flown paths: every arrival by anyone, and the longest the place went without one --
    counted from when it was put on the watch list (`since`: an order's time, S2b; else the start)."""
    out = {}
    end = mission.patrol_s if mission.kind == "patrol" else max((p[-1][0] for p in paths.values() if p), default=0.0)
    for name in mission.targets:
        p, times, by = places[name], [], {}
        for drone, path in sorted(paths.items()):
            inside = False
            for t, x, y, altitude in path:
                here = math.hypot(x - p.x, y - p.y) <= ARRIVED_M and altitude >= floor_m - 0.5
                if here and not inside:
                    times.append(t)
                    by[drone] = by.get(drone, 0) + 1
                inside = here
        times.sort()
        start = (since or {}).get(name, 0.0)
        counted = [t for t in times if t >= start]
        edges = [start] + [t for t in counted if t <= end] + [max(end, start)]
        out[name] = {"visits": len(counted), "by": by,
                     "longest_wait_s": round(max(b - a for a, b in zip(edges, edges[1:])), 1)}
        if since is not None:
            out[name].update(arrivals_s=[round(t, 1) for t in times], watched_from_s=start)
    return out


def visiting(paths: dict[str, Any], ground: frozenset[str], floor_m: float) -> dict[str, Any]:
    """The paths as visits are counted from them: a GROUND vehicle (a car, 2026-11-23) visits a place by driving to
    it, so its points are taken at the floor height there; in the air it never is, and `closest` leaves it out."""
    return {d: ([(t, x, y, max(a, floor_m)) for t, x, y, a in p] if d in ground else p) for d, p in paths.items()}


def judge_team(mission: NavMission, places: dict[str, Place], paths: dict[str, list[tuple[float, float, float, float]]],
               airborne_at_end: dict[str, bool], pads: dict[str, tuple[float, float]],
               contacts: dict[str, list[dict[str, Any]]], finished: dict[str, bool], books: dict[str, dict[str, Any]],
               floor_m: float, ground: frozenset[str] = frozenset()) -> tuple[bool, str, dict[str, dict[str, Any]], dict[str, Any]]:
    """(met, why, the team's visits per place, the closest approach). Held to the mission as Command's orders
    left it: its last watch list, each place from when it was added, and its last end of patrol. `ground`: the
    team's ground vehicles (a car), judged on the same visits, patrol and ending; never in the air."""
    since = watched_since(mission) if mission.orders else None
    counted = visiting(paths, ground, floor_m)
    priority = priority_kept(mission, places, counted, floor_m)
    mission = as_ordered(mission)
    visits = team_visits(mission, places, counted, floor_m, since)
    apart = closest({d: p for d, p in paths.items() if d not in ground})
    problems = []
    missed = [n for n in mission.targets if not visits[n]["visits"]]
    for p, row in priority.items():             # Command's priorities are part of the mission (S2b, 2026-11-20)
        if not row["kept"]:
            problems.append(f"{p} waited {row['longest_s']:.0f} s after Command's priority (every {row['every_s']:g} s)")
    if missed:
        problems.append(f"visited by nobody: {', '.join(missed)}")
    for drone in sorted(paths):
        path, book = paths[drone], books[drone]
        struck = sorted({c["object"] for c in contacts.get(drone, []) if c.get("kind", "obstacle") != "ground"})
        if struck:
            problems.append(f"{drone} touched {', '.join(struck)}")
        if not path:
            problems.append(f"{drone} flew nothing")
        else:
            away = math.hypot(path[-1][1] - pads[drone][0], path[-1][2] - pads[drone][1])
            if airborne_at_end[drone]:
                problems.append(f"{drone} still in the air at the end")
            elif away > LANDED_WITHIN_M:
                problems.append(f"{drone} on the ground {away:.0f} m from its pad")
        if not finished[drone]:
            problems.append(f"{drone}'s agent did not end the mission itself")
        if mission.kind == "patrol":
            lasted = book.get("elapsed_s", 0.0)
            if lasted < mission.patrol_s - 1.0:
                problems.append(f"{drone} ended after {lasted:.0f} s of a {mission.patrol_s:g} s patrol")
            if book.get("ended"):
                problems.append(f"{drone} ended early: {book['ended']}")
            battery = book.get("battery")
            if battery is not None and battery["lowest"] < battery["reserve"] - 1e-9:
                problems.append(f"{drone}'s battery fell to {battery['lowest']:.1f} %, under its "
                                f"{battery['reserve']:g} % reserve")
    if apart["min_m"] is not None and apart["min_m"] < MIN_APART_M:
        problems.append(f"{apart['drones'][0]} and {apart['drones'][1]} came within {apart['min_m']:.1f} m of each "
                        f"other in the air, at {apart['at_s']:.0f} s")
    if problems:
        return False, "; ".join(problems), visits, apart
    near = "one drone" if apart["min_m"] is None else f"no two drones nearer than {apart['min_m']:.1f} m in the air"
    return True, (f"every place visited, every drone to the end with its battery above its reserve, nothing touched "
                  f"but the ground, {near}, all landed on their pads"), visits, apart


def priority_kept(mission: NavMission, places: dict[str, Place], paths: dict[str, Any],
                  floor_m: float) -> dict[str, dict[str, Any]]:
    """Each place an order gives a priority (`revisit_s`), from that order to the patrol's last end: its longest
    wait for a visit by anyone, and whether that kept to the priority (a second's grace, as the patrol's end has).
    A later priority on the same place replaces an earlier one from its own time."""
    given = {p: (o.revisit_s, o.at_s) for o in mission.orders if o.revisit_s for p in o.about}
    if not given:
        return {}
    final = as_ordered(mission)
    names = tuple(sorted(p for p in given if p in places))
    every = team_visits(NavMission(mission.name, mission.text, names, mission.speeds_mps, mission.speed_mps,
                                   mission.deadline_s, mission.place_spacing_m, "patrol", final.patrol_s),
                        places, paths, floor_m, {n: 0.0 for n in names})
    out = {}
    for p in names:
        every_s, at = given[p]
        longest = _longest_gap(every[p]["arrivals_s"], at, final.patrol_s)
        out[p] = {"every_s": every_s, "from_s": at, "longest_s": longest,
                  "kept": longest is not None and longest <= every_s + 1.0}
    return out


def _longest_gap(arrivals: list[float], a: float, b: float) -> float | None:
    """The longest wait at a place between times a and b, its arrivals given; None for an empty span."""
    if b <= a:
        return None
    edges = [a] + [t for t in arrivals if a <= t <= b] + [b]
    return round(max(y - x for x, y in zip(edges, edges[1:])), 1)


def order_effects(mission: NavMission, places: dict[str, Place], paths: dict[str, Any], books: dict[str, Any],
                  floor_m: float) -> list[dict[str, Any]]:
    """What came of each of Command's orders, measured from the flown paths: for the places an order is ABOUT,
    the longest wait before it and after it (to the end: words stand until changed); for places it ADDED, how soon the team first got there; for a new
    END, when each drone ended. A measure for the record; the verdict is `judge_team`'s."""
    if not mission.orders:
        return []
    final = as_ordered(mission)
    named = set(final.targets) | {p for o in mission.orders for p in (o.targets or ()) + tuple(o.about)}
    named |= set(mission.targets)
    every = team_visits(NavMission(mission.name, mission.text, tuple(sorted(named)), mission.speeds_mps,
                                   mission.speed_mps, mission.deadline_s, mission.place_spacing_m, "patrol",
                                   final.patrol_s), places, paths, floor_m, {n: 0.0 for n in named})
    out, now = [], mission
    for i, o in enumerate(mission.orders):
        row: dict[str, Any] = o.as_json()
        if o.about:
            row["about_waits_s"] = {p: {"before": _longest_gap(every[p]["arrivals_s"], 0.0, o.at_s),
                                         "after": _longest_gap(every[p]["arrivals_s"], o.at_s, final.patrol_s),
                                         "visits_after": sum(1 for t in every[p]["arrivals_s"]
                                                             if o.at_s <= t <= final.patrol_s)}
                                     for p in o.about if p in every}
        if o.targets is not None:
            added = [p for p in o.targets if p not in now.targets]
            row["added"] = {p: next((round(t - o.at_s, 1) for t in every[p]["arrivals_s"] if t >= o.at_s), None)
                             for p in added}
            row["dropped"] = [p for p in now.targets if p not in o.targets]
        if o.patrol_s is not None:
            row["ended_s"] = {d: b.get("elapsed_s") for d, b in sorted(books.items())}
        if o.revisit_s:
            row["priority"] = {p: v for p, v in priority_kept(mission, places, paths, floor_m).items() if p in o.about}
        now = ordered(now, o)
        out.append(row)
    return out


def halves(mission: NavMission, places: dict[str, Place]) -> dict[str, list[str]]:
    """The mission's places in two halves of the town, west and east, by where each lies (the median x): the drones'
    suggested sectors in a team with a car (2026-11-23). A suggestion, shown as a fact; the drones agree the split."""
    xs = sorted(places[n].x for n in mission.targets)
    mid = (xs[(len(xs) - 1) // 2] + xs[len(xs) // 2]) / 2.0
    return {"west": [n for n in mission.targets if places[n].x <= mid],
            "east": [n for n in mission.targets if places[n].x > mid]}


def start_delays(names: list[str], seed: int | None) -> dict[str, float]:
    """How long after the start each agent begins. No seed: in roster order, STAGGER_S apart (every run before
    2026-11-16). A seed: in a seeded order, each a further seeded 0 to START_SPREAD_S later -- a team does not
    wake as one. The model stays as pinned; only the situation it first meets changes, and with it the run: at
    temperature 0 a run with the same start is the same run, choice for choice (S2, 2026-11-16)."""
    if seed is None:
        return {d: i * STAGGER_S for i, d in enumerate(names)}
    rng = random.Random(seed)
    order = list(names)
    rng.shuffle(order)
    return {d: round(rank * STAGGER_S + rng.uniform(0.0, START_SPREAD_S), 2) for rank, d in enumerate(order)}


def thinking_wait(agent: DroneAgent, clock: Any) -> Callable[[float], None]:
    """What a drone does while its model thinks: mission time passes for it, a tick at a time, and at each tick
    what the agent's own tick does but choose -- its sensors read into its belief, what has arrived heard, its
    heartbeat sent when due -- so its teammates still hear from it, and its choice is checked against the drone
    as it is when the answer comes. The agent loop is frozen and has no such step of its own; this is its tick
    without `_decide`. What a tick would have made NEWS of meanwhile (a battery level crossed, a link changed)
    is not raised again: the drone is choosing already, on its state as it then is."""
    def wait(seconds: float) -> None:
        end = clock.now() + seconds
        while clock.now() < end - 1e-6:
            clock.sleep_after_others(min(agent.tick_s, end - clock.now()))
            obs = agent.observe()
            agent.belief.update(obs)
            agent._listen(obs.at)
            if agent.comms is not None and (agent._last_heartbeat_at is None
                                            or obs.at - agent._last_heartbeat_at >= agent.heartbeat_s - 1e-9):
                agent._say(MessageType.HEARTBEAT, obs.at)
                agent._last_heartbeat_at = obs.at
    return wait


def fly_nav_team_on_mock(nav: Any, mission: NavMission, drones: int | list[str] = 2, policy: str = "rule",
                         ask: Callable[[dict[str, Any]], str] | None = None,
                         places: dict[str, Place] | None = None, max_s: float | None = None,
                         on_decision: Callable[[dict[str, Any]], None] | None = None,
                         start_seed: int | None = None, think_s: float = 0.0, ahead_s: float | None = None,
                         parallel: bool = False, cars: int = 0, sectors: bool = False,
                         show_blocked: bool = False, prompt_order: str = "sorted", blocked_at: str = "now",
                         wait_tool: bool = False, share_plans: bool = False, agree: bool = False,
                         layers: bool = False, layer_clear_first: bool = False, bid: bool = False,
                         rebid: bool = False, bid_anytime: bool = False, bid_arrival: bool = False,
                         speed_table: bool = False, bid_from_table: bool = False,
                         refusal_options: bool = False, book_flown_only: bool = False) -> TeamRun:
    if policy not in ("rule", "llm"):
        raise ValueError("policy is 'rule' or 'llm'")
    if (policy == "llm") != (ask is not None):
        raise ValueError("an 'llm' flight needs `ask`, and only an 'llm' flight takes one")
    if (think_s or ahead_s is not None or parallel) and policy != "llm":
        raise ValueError("thinking time, asking ahead and parallel asks are the model's: an 'llm' flight's")
    if think_s and abs(think_s / TICK_S - round(think_s / TICK_S)) > 1e-9:
        raise ValueError(f"think_s is a whole number of the agents' ticks ({TICK_S:g} s), so each drone keeps its "
                         "place in the order the drones tick in")
    if parallel and think_s <= 0:
        raise ValueError("parallel asks need thinking time (think_s > 0): on the mock the clock stands still while "
                         "a drone is asked, so without it no two asks are ever made at once")
    if mission.kind != "patrol":
        raise ValueError("a team's mission is a patrol")
    if bid and not agree:
        raise ValueError("the bidding round opens the agreement: bid needs agree")
    if rebid and not bid:
        raise ValueError("bidding again follows the bidding round: rebid needs bid")
    if bid_anytime and not bid:
        raise ValueError("a bid changed at any time follows the bidding round: bid_anytime needs bid")
    if bid_arrival and not bid:
        raise ValueError("a bid at each place reached follows the bidding round: bid_arrival needs bid")
    if bid_from_table and not (bid_arrival and speed_table):
        raise ValueError("a bid from the speed table needs both: bid_from_table needs bid_arrival and speed_table")
    names = team_drones(drones) if isinstance(drones, int) else sorted(drones)
    if not 0 <= cars <= 2:
        raise ValueError("a team has 0 to 2 cars")
    car_names = [f"Car{i + 1}" for i in range(cars)]
    places = make_places(nav, mission.place_spacing_m) if places is None else places
    scenario, pads = team_scenario(nav, mission, names), team_pads(names)
    world = MockWorld(declared=names, obstacle_at=nav.hit)
    placer = MockVehicleAdapter(world)
    for d in names:
        placer.place_vehicle(d, Position(pads[d][0], pads[d][1], world.ground_z))

    def where(drone: str) -> tuple[float, float, float]:
        p = world.position(drone)
        return (p.x, p.y, world.ground_z - p.z)
    bus = MessageBus(names, world.clock, where, scenario.network.communication_range_m,
                     mission_id=scenario.scenario_id, delay_s=MESSAGE_DELAY_S)
    roads = RoadGraph.of(nav) if car_names else None
    depots = {}
    for i, c in enumerate(car_names):          # each car's depot: on the road nearest the drones' pads (and the next)
        depots[c] = roads.points[roads.nearest((i * 8.0, 0.0))] if i == 0 else roads.points[
            roads.nearest((depots[car_names[0]][0] + 8.0 * i, depots[car_names[0]][1]))]
    radio = TeamRadio(names + car_names, mission.orders, pads={**pads, **depots} if car_names else None)
    asking = threading.Lock()

    def one_at_a_time(request: dict[str, Any]) -> str:
        with asking:
            return ask(request)
    executors, batteries, cores, choosers, sensors = {}, {}, {}, {}, {}
    shared: dict[tuple[str, str], dict[str, Any]] = {}
    for d in names:
        executors[d] = ActionExecutor(SkillRunner(MockVehicleAdapter(world), d, world.clock))
        sensors[d], batteries[d] = _battery(mock_sensors(world, scenario, d), mission)
        core = NavCore(nav, mission, places)
        core.join(radio.link(d))
        core._pairs.update(shared)               # the routes between places are the same town for every drone
        core.between(SimpleNamespace(self_=SimpleNamespace(home=pads[d])))
        shared.update({k: v for k, v in core._pairs.items() if HOME not in k})
        sink = None if on_decision is None else (lambda entry, d=d: on_decision({**entry, "drone": d}))
        rule = RuleNavigator(core, sink=sink if policy == "rule" else None)
        cores[d] = core
        if sectors:
            core.sectors = halves(mission, places)
        core.show_blocked = show_blocked
        if blocked_at not in ("now", "answer"):
            raise ValueError("blocked_at is 'now' or 'answer'")
        core.blocked_lookahead_s = think_s if blocked_at == "answer" else 0.0
        core.share_plans = share_plans
        core.agree = agree
        core.bid_round = bid
        core.rebid = rebid
        core.bid_anytime = bid_anytime
        core.bid_arrival = bid_arrival
        core.speed_table = speed_table
        core.bid_from_table = bid_from_table
        core.refusal_options = refusal_options
        core.book_flown_only = book_flown_only
        core.bid_mates = [m for m in names if m != d]
        core.layers = layers
        core.layer_clear_first = layers and layer_clear_first
        if wait_tool:
            core.wait_tool = True
            core.tools = core.tools + ("wait_for",)
        if prompt_order not in ("sorted", "static-first"):
            raise ValueError("prompt_order is 'sorted' or 'static-first'")
        core.prompt_order = prompt_order
        choosers[d] = rule if policy == "rule" else NavPolicy(core, rule, ask if parallel else one_at_a_time,
                                                              sink=sink, think_s=think_s, ahead_s=ahead_s)
    bodies: dict[str, CarBody] = {}
    for c in car_names:                         # the cars: their own book, body and navigator; the same radio
        core = CarCore(mission, places, roads, depots[c], c)
        core.join(radio.link(c))
        cores[c] = core
        bodies[c] = CarBody(world.clock, depots[c])
        sink = None if on_decision is None else (lambda entry, c=c: on_decision({**entry, "drone": c}))
        choosers[c] = CarPolicy(core, CarRule(core), None if policy == "rule" else
                                (ask if parallel else one_at_a_time), sink=sink, think_s=think_s)
    out: dict[str, dict[str, Any]] = {d: {} for d in names + car_names}
    delays = start_delays(names + car_names, start_seed)
    if agree:                                   # the opening round: the drones claim in their start order
        for d in names:
            cores[d].agree_order = [m for m in sorted(names, key=lambda m: (delays[m], m))
                                    if (delays[m], m) < (delays[d], d)]
    barrier = threading.Barrier(len(names) + len(car_names))
    start = world.clock.now()
    radio.t0 = start                      # Command's orders are timed from here

    def body(i: int, d: str) -> None:
        with world.clock.participate():
            try:
                barrier.wait()                    # every agent on the timeline before time moves
                if delays[d] > 0:
                    world.clock.sleep(delays[d])
                brief = scenario.brief()
                guardian = g.Guardian(brief, d, guardian_limits(), executors[d].handle(), LAYER_M, None, nav,
                                      traffic=cores[d].traffic,   # freeze v14: its own routes, against the team's
                                      think_s=think_s)            # freeze v16: each choice's thinking, kept in hand
                agent = DroneAgent(brief, sensors[d], guardian.handle(), choosers[d], validator=guardian.review,
                                   comms=bus.comms(d))
                guardian.attach(agent.belief)
                cores[d].guardian_log = guardian.log     # so a drone the guardian brings home lands (2026-11-23)
                cores[d].traffic_wait_s = g.TRAFFIC_WAITS * guardian.limits.hold_s   # the rule keeps them too (v18)
                if policy == "llm":
                    choosers[d].wait = thinking_wait(agent, world.clock)
                out[d].update(agent=agent, guardian=guardian)
                agent.assign(mission.name)
                agent.run(max_s=mission.deadline_s if max_s is None else max_s)
            except BaseException as exc:          # recorded, never silent
                out[d]["error"] = exc

    def drive(c: str) -> None:
        with world.clock.participate():
            try:
                barrier.wait()
                if delays[c] > 0:
                    world.clock.sleep(delays[c])
                agent = CarAgent(c, world.clock, cores[c], choosers[c], bodies[c])
                out[c].update(agent=agent)
                agent.run(mission.deadline_s if max_s is None else max_s)
            except BaseException as exc:          # recorded, never silent
                out[c]["error"] = exc

    threads = [threading.Thread(target=body, args=(i, d), name=f"{d}-nav-agent") for i, d in enumerate(names)]
    threads += [threading.Thread(target=drive, args=(c,), name=f"{c}-nav-agent") for c in car_names]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    for d in names:
        executors[d].close()
    everyone = names + car_names
    failed = [f"{d}: {type(out[d]['error']).__name__}: {out[d]['error']}" for d in everyone if "error" in out[d]]
    if failed:
        raise RuntimeError("a navigation agent raised: " + "; ".join(failed)) from next(
            out[d]["error"] for d in everyone if "error" in out[d])
    trajectories = mock_trajectories(world, names)
    paths = {d: [(k.t - start, k.x, k.y, k.altitude_m) for k in trajectories[d].knots] for d in names}
    in_air = {d: bool(trajectories[d].knots and trajectories[d].knots[-1].airborne) for d in names}
    contacts = {d: [c for c in world.contacts() if c["object"] == OBSTACLE and c["drone"] == d] for d in names}
    books = {d: _book(cores[d], batteries[d]) for d in names}
    finished = {d: out[d]["agent"].finished for d in names}
    for c in car_names:                         # the cars, judged with the team: on the ground at its depot, its book
        paths[c] = [(t - start, x, y, 0.0) for t, x, y in bodies[c].knots]
        in_air[c], contacts[c], books[c] = False, [], cores[c].as_json()
        finished[c] = out[c]["agent"].finished
    ground = frozenset(car_names)
    met, why, visits, apart = judge_team(mission, places, paths, in_air, {**pads, **depots}, contacts, finished, books,
                                         nav.cfg.floor_altitude_m, ground)
    each = {}
    for d in names:
        agent, guardian, path = out[d]["agent"], out[d]["guardian"], paths[d]
        each[d] = {
            "pad": list(pads[d]), "finished": finished[d],
            "distance_m": round(sum(math.dist(a[1:], b[1:]) for a, b in zip(path, path[1:])), 1),
            "skills": [[e.command.skill.value, "running" if e.running else
                        (e.result.status.value if e.result is not None else "error")] for e in executors[d].history()],
            "contacts": contacts[d], "book": books[d], "decisions": choosers[d].as_json(),
            "guardian": {"approved": guardian.approved, "interventions": list(guardian.log)},
            "trace": [e.as_json() for e in agent.trace], "path": [[round(v, 2) for v in p] for p in path]}
    for c in car_names:
        path = paths[c]
        each[c] = {
            "kind": "car", "pad": list(depots[c]), "finished": finished[c],
            "distance_m": round(sum(math.dist(a[1:], b[1:]) for a, b in zip(path, path[1:])), 1),
            "skills": [], "contacts": [], "book": books[c], "decisions": choosers[c].as_json(),
            "guardian": {"approved": 0, "interventions": []}, "trace": [],
            "path": [[round(v, 2) for v in p] for p in path]}
    return TeamRun(mission, policy, tuple(names + car_names), met, why, world.clock.now() - start, visits, apart,
                   radio.as_json(), each, start={"seed": start_seed, "delays_s": delays},
                   orders=order_effects(mission, places, visiting(paths, ground, nav.cfg.floor_altitude_m), books,
                                        nav.cfg.floor_altitude_m),
                   asking={"think_s": think_s, "ahead_s": ahead_s, "parallel": parallel}
                   if think_s or ahead_s is not None or parallel else {})
