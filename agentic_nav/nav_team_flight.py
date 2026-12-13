"""A team of navigating agents flown on the mock town, and what the team is judged on.

    run = fly_nav_team_on_mock(nav, mission, 4, "rule")
    run = fly_nav_team_on_mock(nav, mission, 2, "llm", ask=echo_ask)
    run.met, run.why, run.as_json()

One mock world with the town in it and every drone on its own pad (the live
pads: 4 m apart along y since v23, along x before). Each drone has what the single agent has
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

import json
import math
import os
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
from agentic_uav.control.monitor import SeparationMonitor
from agentic_uav.experiments.search_relay import RESET_SETTLE_S, wait_at_rest
from agentic_uav.experiments.single_agent import FIRST_POLL_TIMEOUT_S, MESSAGE_DELAY_S
from agentic_uav.safety import guardian as g
from agentic_uav.simulator.message_bus import MessageBus
from agentic_uav.simulator.mock_adapter import MOCK_GROUND_Z, MockVehicleAdapter, MockWorld
from agentic_uav.simulator.observer import DEFAULT_POLL_HZ, PollingObserver, mock_trajectories, trajectories_from_samples
from agentic_uav.simulator.scenario_manager import ensure_vehicles
from agentic_uav.simulator.sensing import mock_sensors, polled_sensors

from .nav_agent_flight import LANDED_WITHIN_M, LAYER_M, _battery, _book, guardian_limits, polled_contacts
from .nav_core import ARRIVED_M, HOME, NavCore
from .nav_mission import NavMission, as_ordered, ordered, watched_since
from .nav_policy import NavPolicy
from .nav_rule import RuleNavigator
from .places import Place, make_places
from .search import SearchLog, pick_truck
from .team import TeamRadio, team_drones, team_pads, team_scenario
from .car import DEPOT, CarAgent, CarBody, CarCore, CarPolicy, CarRule
from .car_live import HeadingRoads, LaneGraph, LiveCarBody, place_truck
from .roads import RoadGraph

__all__ = ["TeamRun", "fly_nav_team_on_mock", "fly_nav_team_live", "LIVE_STAGGER_S", "judge_team", "closest", "team_visits", "MIN_APART_M", "STAGGER_S",
           "START_SPREAD_S", "start_delays", "thinking_wait"]

COMMAND_LOOK_S = 2.0            # live command: each drone looks this often (a follow re-aimed, an order heard)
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
    live: dict[str, Any] = field(default_factory=dict)                          # live only: polling, grounds, layout
    search: dict[str, Any] = field(default_factory=dict)                        # a team search: the thing, found, confirmed

    def as_json(self) -> dict[str, Any]:
        return {"kind": "nav_team_run", "mission": self.mission.as_json(), "policy": self.policy,
                "drones": list(self.drones), "met": self.met, "verdict": self.why,
                "duration_s": round(self.duration_s, 1), "visits": self.visits, "apart": self.apart,
                "radio": self.radio, "each": self.each, "start": self.start,
                **({"orders": self.orders} if self.orders else {}),
                **({"asking": self.asking} if self.asking else {}), **({"live": self.live} if self.live else {}),
                **({"search": self.search} if self.search else {})}


def search_measures(log: Any, books: dict[str, dict[str, Any]], radio: dict[str, Any]) -> dict[str, Any]:
    """A search's teamwork, counted (2026-12-04): spots searched by the team, how many were searched more than once
    (by anyone, before the search was over or after), each drone's share, and the words the team sent."""
    arrivals: dict[str, int] = {}
    each = {}
    for d, book in sorted(books.items()):
        visits = book.get("visits") or {}
        each[d] = sum(1 for v in visits.values() if v)
        for n, v in visits.items():
            arrivals[n] = arrivals.get(n, 0) + v
    texts = radio.get("texts") or []
    return {"spots_searched": sum(1 for v in arrivals.values() if v),
            "spots_searched_more_than_once": sum(1 for v in arrivals.values() if v > 1),
            "arrivals": sum(arrivals.values()), "spots_by_drone": each, "texts_sent": len(texts),
            "spots_total": len(next(iter(books.values())).get("visits") or {}) if books else 0}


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
               floor_m: float, ground: frozenset[str] = frozenset(),
               search: Any = None) -> tuple[bool, str, dict[str, dict[str, Any]], dict[str, Any]]:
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
    missed = [] if search is not None else [n for n in mission.targets if not visits[n]["visits"]]
    if search is not None:                      # a search (2026-12-04): found, and confirmed by a second drone
        if search.found is None:
            problems.append(f"{search.spec.what} was not found")
        elif search.confirmed is None:
            problems.append(f"{search.spec.what} was found by {search.found[0]} but never confirmed")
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
        if mission.kind == "patrol" and search is None:
            lasted = book.get("elapsed_s", 0.0)
            if lasted < mission.patrol_s - 1.0:
                problems.append(f"{drone} ended after {lasted:.0f} s of a {mission.patrol_s:g} s patrol")
            if book.get("ended"):
                problems.append(f"{drone} ended early: {book['ended']}")
        if mission.kind == "patrol":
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
    if search is not None:
        return True, (f"{search.spec.what} found by {search.found[0]} and confirmed by {search.confirmed[0]}, every "
                      f"drone's battery above its reserve, nothing touched but the ground, {near}, all landed on "
                      f"their pads"), visits, apart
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


def mock_ground(nav: Any) -> float:
    """The mock's ground in NED for this town (2026-11-29). The mock's default, 29.25, is Town10HD's measured ground,
    kept for Town10HD so every run there is as it was; another town's is where its own frame puts its ground
    (AirSim's zero above the drones' ground). With 29.25 in Town01-03 the drones flew 25 m inside the map."""
    if nav.town.name == "Town10HD":
        return MOCK_GROUND_Z
    return nav.cfg.airsim_zero[2] - nav.cfg.ground_z


def _drone_crew(nav: Any, mission: NavMission, names: list[str], places: dict[str, Place],
                pads: dict[str, tuple[float, float]], radio: TeamRadio, policy: str, ask: Any, one_at_a_time: Any,
                on_decision: Any, think_s: float = 0.0, ahead_s: float | None = None, parallel: bool = False,
                sectors: bool = False, show_blocked: bool = False, prompt_order: str = "sorted",
                blocked_at: str = "now", wait_tool: bool = False, share_plans: bool = False, agree: bool = False,
                layers: bool = False, layer_clear_first: bool = False, bid: bool = False, rebid: bool = False,
                bid_anytime: bool = False, bid_arrival: bool = False, speed_table: bool = False,
                bid_from_table: bool = False, refusal_options: bool = False,
                book_flown_only: bool = False, search: Any = None,
                ahead_news: str = "any") -> tuple[dict[str, Any], dict[str, Any]]:
    """Each drone's book and chooser, every book joined to the radio, with every setting of the run: the one team
    the mock and the live runner both fly (2026-11-29; until then the live runner had its own, from 11-22)."""
    if blocked_at not in ("now", "answer"):
        raise ValueError("blocked_at is 'now' or 'answer'")
    if prompt_order not in ("sorted", "static-first"):
        raise ValueError("prompt_order is 'sorted' or 'static-first'")
    cores, choosers = {}, {}
    shared: dict[tuple[str, str], dict[str, Any]] = {}
    for d in names:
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
        core.prompt_order = prompt_order
        if search is not None:                  # a team search: every book shares its log (2026-12-04)
            core.search = search
            search.cores.append(core)
        choosers[d] = rule if policy == "rule" else NavPolicy(core, rule, ask if parallel else one_at_a_time,
                                                              sink=sink, think_s=think_s, ahead_s=ahead_s)
        if policy != "rule":
            choosers[d].ahead_news = ahead_news     # which words since an ask ahead set its answer aside (12-12)
    return cores, choosers


class OneAtATime:
    """The team's asks, one at a time (each drone's model is asked in turn when the runner is not `parallel`). Also
    passes on `chat_round`, a round of Ollama's tool calling (NAV-04 arm C, 2026-12-07), when the ask has one."""

    def __init__(self, ask: Any) -> None:
        self.ask, self.lock = ask, threading.Lock()
        if ask is not None and hasattr(ask, "chat_round"):
            self.chat_round = self._chat_round

    def __call__(self, request: dict[str, Any]) -> str:
        with self.lock:
            return self.ask(request)

    def _chat_round(self, ask: dict[str, Any]) -> dict[str, Any]:
        with self.lock:
            return self.ask.chat_round(ask)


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
                         refusal_options: bool = False, book_flown_only: bool = False, ahead_news: str = "any",
                         search_seed: int | None = None, command_script: list[dict[str, Any]] | None = None,
                         quarry_paths: dict[int, tuple[list[tuple[float, float]], float]] | None = None) -> TeamRun:
    """The team on the mock town (see the module's docstring).

    LIVE COMMAND ON THE MOCK (2026-12-11), for tests and rehearsal: `command_script` is what a user would do in the top
    view, each entry with its `at_s` from the team's start (pursuit.py's command entries); `quarry_paths` gives each
    vehicle that may be pursued (by its actor id) a path (mission frame) and a speed, driven from when it is picked."""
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
    log = None
    if mission.search is not None:              # a team search: the thing hidden at a spot, by the seed (2026-12-04)
        if car_names:
            raise ValueError("a search is flown by drones only")
        if agree or bid:
            raise ValueError("a search has no opening round of claims or bids: the team divides the town as it goes")
        spot = pick_truck(mission.targets, 0 if search_seed is None else search_seed)
        log = SearchLog(mission.search, spot, (places[spot].x, places[spot].y))
    elif search_seed is not None:
        raise ValueError("search_seed is for a search")
    scenario, pads = team_scenario(nav, mission, names, truck=None if log is None else log.xy), team_pads(names, mission.pads_at)
    world = MockWorld(declared=names, obstacle_at=nav.hit, ground_z=mock_ground(nav))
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
    radio = TeamRadio(names + car_names, mission.orders, pads={**pads, **depots})   # the mission's pads (2026-11-29)
    one_at_a_time = OneAtATime(ask)
    executors, batteries, sensors = {}, {}, {}
    for d in names:
        executors[d] = ActionExecutor(SkillRunner(MockVehicleAdapter(world), d, world.clock))
        sensors[d], batteries[d] = _battery(mock_sensors(world, scenario, d), mission)
    cores, choosers = _drone_crew(nav, mission, names, places, pads, radio, policy, ask, one_at_a_time, on_decision,
                                  think_s=think_s, ahead_s=ahead_s, parallel=parallel, sectors=sectors,
                                  show_blocked=show_blocked, prompt_order=prompt_order, blocked_at=blocked_at,
                                  wait_tool=wait_tool, share_plans=share_plans, agree=agree, layers=layers,
                                  layer_clear_first=layer_clear_first, bid=bid, rebid=rebid, bid_anytime=bid_anytime,
                                  bid_arrival=bid_arrival, speed_table=speed_table, bid_from_table=bid_from_table,
                                  refusal_options=refusal_options, book_flown_only=book_flown_only, search=log,
                                  ahead_news=ahead_news)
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
    if log is not None and log.spec.info == "talk_plan" and policy == "llm":
        for d in names:                         # the planning round (2026-12-06): the drones speak in their start order
            cores[d].plan_round = True
            cores[d].plan_order = [m for m in sorted(names, key=lambda m: (delays[m], m))
                                   if (delays[m], m) < (delays[d], d)]
    pursuit = None
    if command_script is not None:              # live command, scripted (2026-12-11)
        if log is not None or not mission.orders:
            raise ValueError("live command is for a Command mission (one with orders), not a search")
        from .pursuit import Pursuit, pursuit_system
        pursuit = Pursuit(world.clock.now)
        for v in names + car_names:
            cores[v].join_pursuit(pursuit)
        for d in names:
            if hasattr(choosers[d], "system"):
                choosers[d].system = pursuit_system(choosers[d].system)
    barrier = threading.Barrier(len(names) + len(car_names) + (pursuit is not None))
    start = world.clock.now()
    radio.t0 = start                      # Command's orders are timed from here
    if log is not None:
        log.start = start
    commands: list[dict[str, Any]] = []

    def command() -> None:                      # the scripted user, the quarries, and who sees them: every 0.5 s
        from .nav_mission import Order
        from .pursuit import ScriptedQuarry, apply_command
        pursuit.t0 = start
        due = sorted(command_script, key=lambda e: e["at_s"])
        moving: dict[str, ScriptedQuarry] = {}
        limit = mission.deadline_s if max_s is None else max_s
        with world.clock.participate():
            try:
                barrier.wait()
                while world.clock.now() - start < limit and any(t.is_alive() for t in threads):
                    now = world.clock.now()
                    while due and due[0]["at_s"] <= now - start + 1e-9:
                        entry = {k: v for k, v in due.pop(0).items() if k != "at_s"}
                        done = apply_command(entry, pursuit, radio, now, Order)
                        commands.append({"at_s": round(now - start, 2), "entry": entry, "done": done})
                        qid = done.get("pursue")
                        if qid and qid not in moving and entry.get("actor") in (quarry_paths or {}):
                            path, speed = quarry_paths[entry["actor"]]
                            moving[qid] = ScriptedQuarry(pursuit, qid, path, speed, world.clock)
                    for q in moving.values():
                        q.tick()
                    positions = {d: where(d) for d in names}
                    positions.update({c: (*bodies[c].where(), 0.0) for c in car_names})
                    pursuit.observe(now, positions)
                    world.clock.sleep(0.5)
            except BaseException as exc:      # recorded, never silent
                out.setdefault("command", {})["error"] = exc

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
                                   comms=bus.comms(d),
                                   **({"periodic_s": COMMAND_LOOK_S} if pursuit is not None else {}))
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
    helper = None if pursuit is None else threading.Thread(target=command, name="command-script")
    for t in threads:
        t.start()
    if helper is not None:
        helper.start()
    for t in threads:
        t.join()
    if helper is not None:
        helper.join()
        if "error" in out.get("command", {}):
            raise RuntimeError(f"the command script raised: {out['command']['error']!r}") from out["command"]["error"]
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
                                         nav.cfg.floor_altitude_m, ground, search=log)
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
                   live={} if pursuit is None else {"command": {"commands": commands, "pursuit": pursuit.as_json()}},
                   orders=order_effects(mission, places, visiting(paths, ground, nav.cfg.floor_altitude_m), books,
                                        nav.cfg.floor_altitude_m),
                   asking={"think_s": think_s, "ahead_s": ahead_s, "parallel": parallel}
                   if think_s or ahead_s is not None or parallel else {},
                   search={} if log is None else {**log.as_json(), "seed": search_seed,
                                                  **search_measures(log, books, radio.as_json())})


CARVIEW_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "runs", "live", "carview",
                            "latest.jpg")      # the dashboard's Car view reads it (scripts/top_view.py)
LIVE_STAGGER_S = 3.0            # live, each agent begins this much after the last, besides: one climb at a time
def depot_lane(lanes: Any, pads: dict[str, tuple[float, float]]) -> int:
    """The lane point nearest the pads' centre at least DEPOT_CLEAR_M from every pad (2026-12-13)."""
    centre = (sum(p[0] for p in pads.values()) / len(pads), sum(p[1] for p in pads.values()) / len(pads))
    clear = [i for i in range(len(lanes.points))
             if all(math.dist(lanes.points[i], p) >= DEPOT_CLEAR_M for p in pads.values())]
    return min(clear, key=lambda i: math.dist(lanes.points[i], centre)) if clear else lanes.nearest(centre)


DEPOT_CLEAR_M = 12.0             # a live car's depot lane: at least this far from every drone pad (2026-12-13)

CARLA_GROUND = ("Roads", "Sidewalks", "Ground", "Terrain", "RoadLines")


def carla_ground(judged: list[dict[str, Any]], world: Any) -> list[dict[str, Any]]:
    """Contacts with what CARLA's own map calls ground (CARLA_GROUND), judged as ground (2026-12-13).

    AirSim names a contact by its mesh, and contacts.is_ground() knows the ground by such names (road, sidewalk,
    ...). Town02's pads stand on a sidewalk AirSim calls "Cube47": in town02-pursuit-1 and -2 each drone "touched"
    it at 0 s and on landing, a drone at rest on its pad. CARLA's environment objects name it Cube47_SM_0, of type
    Sidewalks. An object is matched by its name or its name followed by "_"."""
    try:
        objects = list(world.get_environment_objects())
    except RuntimeError:
        return judged
    ground = [(str(o.name), str(o.type)) for o in objects if str(o.type) in CARLA_GROUND]
    out = []
    for c in judged:
        if c.get("kind") == "obstacle":
            name = str(c.get("object", ""))
            kind = next((t for n, t in ground if name and (n == name or n.startswith(name + "_"))), None)
            if kind is not None:
                c = {**c, "kind": "ground", "ground_by": f"CARLA's map: {name} is {kind}"}
        out.append(c)
    return out


STOP_JOIN_S = 30.0          # after Ctrl+C, how long each agent's thread is given to end its step


def hover_all(connect: Callable[[], Any], names: list[str]) -> None:
    """Every drone told to hover where it is, on a connection of its own; never raises (a stop must not fail)."""
    try:
        client = connect()
        c = getattr(client, "client", client)       # the adapter's AirSim client, or the client itself
        for d in names:
            try:
                c.hoverAsync(vehicle_name=d)
            except Exception:                       # noqa: BLE001 -- one drone's failure must not stop the others
                pass
    except Exception:                               # noqa: BLE001
        pass


def fly_nav_team_live(nav: Any, mission: NavMission, scene: Any, connect: Callable[[], Any], clock: Any,
                      drones: int | list[str] = 4, policy: str = "rule",
                      ask: Callable[[dict[str, Any]], str] | None = None, places: dict[str, Place] | None = None,
                      poll_hz: float = DEFAULT_POLL_HZ, settle_s: float = RESET_SETTLE_S, max_s: float | None = None,
                      on_decision: Callable[[dict[str, Any]], None] | None = None, start_seed: int | None = None,
                      think_s: float = 0.0, parallel: bool = False, cars: int = 0, carla_world: Any = None,
                      ahead_s: float | None = None, car_view: str | None = "chase", search_seed: int | None = None,
                      show_truck: bool = True, command: bool = False, command_file: str | None = None,
                      **settings: Any) -> TeamRun:
    """The team, LIVE in CarlaAir: release, place on the pads (no reset since v24), wait for rest, then one agent
    per drone on its own thread on the real clock -- the same team as the mock (`_drone_crew`, every setting passed through `settings`), each drone its
    own guardian with the static map, each skill on its own connection, the poller and the collision monitor on
    theirs, the bus judging range from the polls (the 11-22 runner, brought up to date 2026-11-29).

    THINKING TIME LIVE: with `think_s` > 0 the model is asked in the background while the drone's thread waits
    `think_s` of real time (its sensors read, its teammates heard), then for the answer if it is slower; the
    guardian keeps one choice's thinking in hand (v16), as on the mock. Meanwhile the drone flies on with what it
    was doing. With `parallel` each drone's ask goes to its own server at once (`SplitAsk`).
    The agents begin LIVE_STAGGER_S apart: one climb off the pads at a time. JUDGED as on the mock, on the polled
    paths and each drone's polled collision record; a flight whose polling was not usable is NOT MET. Only Town10HD's
    pads (`pads_at` (0, 0)) can be flown live; the drones are placed on them (v23).

    CARS LIVE (2026-11-29): `cars` real CARLA vehicles (`carla_world`), each the team car of the mock (car.py: its
    core, navigator and loop, unchanged) with a live body (car_live.LiveCarBody) driving the one-way lane network
    (car_live.LaneGraph), from a depot on the lane nearest the pads. Judged with the team as on the mock; each car's
    contacts from CARLA's collision sensor on it.

    A SEARCH LIVE (2026-12-08, for the live demo): a search mission flies as on the mock -- the truck hidden at the
    seed's spot, one of the scenario's targets, seen by the study's rule on the polled positions (`polled_sensors`),
    the sightings in the team's `SearchLog`, the planning round for talk_plan, judged with the search. With CARLA's
    world (`carla_world`) and `show_truck`, a parked red truck is also put on the road at the spot, for the camera
    (`car_live.place_truck`), and taken away at the end; where it stood is in the record.

    LIVE COMMAND (2026-12-11, `pursuit.py`): with `command`, what the user does in the top view while the team flies
    reaches it -- read from `command_file` twice a second: an order in words, given to every vehicle at once (Command's
    orders, S2b); a vehicle to pursue, which joins the team's "pursuit"; the simulator's camera locked on one. Every
    vehicle may `follow` a pursued one. The mission must be a Command mission (it has orders). Recorded in
    `live["command"]`: every command, the pursuit's events, and per vehicle pursued: when first seen, how long
    someone had eyes on it, by whom."""
    if policy not in ("rule", "llm"):
        raise ValueError("policy is 'rule' or 'llm'")
    if (policy == "llm") != (ask is not None):
        raise ValueError("an 'llm' flight needs `ask`, and only an 'llm' flight takes one")
    if (think_s or ahead_s is not None or parallel) and policy != "llm":
        raise ValueError("thinking time and parallel asks are the model's: an 'llm' flight's")
    if mission.kind != "patrol":
        raise ValueError("a team's mission is a patrol")
    names = team_drones(drones) if isinstance(drones, int) else sorted(drones)
    places = make_places(nav, mission.place_spacing_m) if places is None else places
    log = None
    if mission.search is not None:              # a search, as on the mock (2026-12-08)
        if cars:
            raise ValueError("a search is flown by drones only")
        if settings.get("agree") or settings.get("bid"):
            raise ValueError("a search has no opening round of claims or bids: the team divides the town as it goes")
        spot = pick_truck(mission.targets, 0 if search_seed is None else search_seed)
        log = SearchLog(mission.search, spot, (places[spot].x, places[spot].y))
    elif search_seed is not None:
        raise ValueError("search_seed is for a search")
    if command and (log is not None or not mission.orders):
        raise ValueError("live command is for a Command mission (one with orders), not a search")
    scenario = team_scenario(nav, mission, names, truck=None if log is None else log.xy)
    pads = team_pads(names, mission.pads_at)
    if nav.town.name == "Town10HD" and tuple(mission.pads_at) != (0.0, 0.0):
        # Town10HD's live flights are from its spawn. Another town's spawn has something on it (2026-12-12: 0.5 to
        # 15.3 m tall within 2 m of (0, 0) in Town01-05), so its mission gives pads_at, and the drones are placed on
        # them as every live drone is (v23: added at the one zero, then placed on its pad).
        raise ValueError(f"live flights in Town10HD are from its spawn: pads_at (0, 0), not {mission.pads_at}")
    live = sorted(names)
    if not 0 <= cars <= 2:
        raise ValueError("a team has 0 to 2 cars")
    car_names = [f"Car{i + 1}" for i in range(cars)]
    if car_names and carla_world is None:
        raise ValueError("live cars need CARLA's world (carla_world)")
    lanes, depots, depot_heading = (LaneGraph(nav) if car_names else None), {}, {}
    if car_names:                              # each car's depot: the lane nearest the pads, the next 12 m behind it
        centre = (sum(p[0] for p in pads.values()) / len(pads), sum(p[1] for p in pads.values()) / len(pads))
        # 2026-12-13 (Town03 live, its pads on a road): the car spawned under the drones on their pads. The nearest
        # lane at least DEPOT_CLEAR_M from every pad; in Town10HD, the pads 95 m from any road, the same lane as before.
        first = depot_lane(lanes, pads)
        h = math.radians(lanes.lanes[first]["yaw"])
        for k, c in enumerate(car_names):
            j = first if k == 0 else lanes.nearest((lanes.points[first][0] - 12.0 * k * math.cos(h),
                                                    lanes.points[first][1] - 12.0 * k * math.sin(h)), h)
            depots[c], depot_heading[c] = lanes.points[j], math.radians(lanes.lanes[j]["yaw"])
    radio = TeamRadio(names + car_names, mission.orders, pads={**pads, **depots})
    one_at_a_time = OneAtATime(ask)
    cores, choosers = _drone_crew(nav, mission, names, places, pads, radio, policy, ask, one_at_a_time, on_decision,
                                  think_s=think_s, ahead_s=ahead_s, parallel=parallel, search=log,
                                  **settings)  # before the scene is set
    # No scene reset (v24, 2026-11-29). Since v23 every drone's spawn is the one zero, so a reset puts all four
    # there at once, inside one another: live, Drone1 and Drone2 stuck together 32 m up and could not be placed
    # apart. Nothing the reset did is missing: a drone still under control from an earlier flight is handed
    # back (disarmed, released) and falls; every drone is then placed on its pad, comes to rest, and its ground
    # is measured there. (The reset also took 2-3 minutes on a fresh launch.)
    scene.confirm_connection()
    present = set(scene.list_vehicles())
    for d in names:
        if d in present and scene.has_control(d):
            scene.release(d)
    clock.sleep(settle_s)
    layout = ensure_vehicles(scene, live, settle=clock.sleep, pads=pads)   # v23: on the team's pads, one zero
    layout["at_rest_s"] = wait_at_rest(scene, live, clock)
    grounds = {d: scene.get_pose(d).z for d in names}
    observer = PollingObserver(connect, names, grounds, clock=clock, hz=poll_hz)
    monitor = SeparationMonitor(connect(), names)
    observer.start()
    monitor.start()
    began = clock.now()
    while not all(observer.samples().get(d) for d in names):        # the first poll, before anything reads
        if clock.now() - began > FIRST_POLL_TIMEOUT_S:
            observer.stop()
            monitor.stop()
            raise RuntimeError(f"no poll of {names} within {FIRST_POLL_TIMEOUT_S:g} s")
        clock.sleep(0.05)

    def where(drone: str) -> tuple[float, float, float]:
        t, x, y, z = observer.samples()[drone][-1]                   # the latest poll
        return (x, y, grounds[drone] - z)
    bus = MessageBus(names, clock, where, scenario.network.communication_range_m,
                     mission_id=scenario.scenario_id, delay_s=MESSAGE_DELAY_S)
    executors, batteries, sensors = {}, {}, {}
    for d in names:
        executors[d] = ActionExecutor(SkillRunner(connect(), d, clock), clock, abort_via=connect(), connect=connect)
        sensors[d], batteries[d] = _battery(polled_sensors(observer, scenario, d, grounds), mission)
    delays = {d: round(v + i * LIVE_STAGGER_S, 2)
              for i, (d, v) in enumerate(start_delays(names + car_names, start_seed).items())}
    if carla_world is not None:                 # the free camera out of the drones' way (pursuit.park_camera)
        from .pursuit import park_camera
        park_camera(carla_world, nav, tuple(mission.pads_at))
    bodies: dict[str, LiveCarBody] = {}
    for c in car_names:                         # the cars: a real vehicle each, its own book and navigator, one radio
        h = depot_heading[c]
        bodies[c] = LiveCarBody.spawn(carla_world, nav, depots[c],
                                      (depots[c][0] + 5.0 * math.cos(h), depots[c][1] + 5.0 * math.sin(h)), clock,
                                      name=c)
        if car_view and c == car_names[0]:      # the first car's camera: the dashboard's Car view (look only)
            bodies[c].watch(car_view, follow=False, live_file=CARVIEW_FILE)
        core = CarCore(mission, places, HeadingRoads(lanes, bodies[c]), depots[c], c)
        core.join(radio.link(c))
        cores[c] = core
        sink = None if on_decision is None else (lambda entry, c=c: on_decision({**entry, "drone": c}))
        choosers[c] = CarPolicy(core, CarRule(core), None if policy == "rule" else
                                (ask if parallel else one_at_a_time), sink=sink, think_s=think_s)
    pursuit = None
    if command:                                 # live command: every vehicle may follow what Command names
        from .pursuit import Pursuit, pursuit_system
        pursuit = Pursuit(clock.now)
        for v in names + car_names:
            cores[v].join_pursuit(pursuit)
        for d in names:
            if hasattr(choosers[d], "system"):
                choosers[d].system = pursuit_system(choosers[d].system)
    if settings.get("agree"):                   # the opening round: the drones claim in their start order
        for d in names:
            cores[d].agree_order = [m for m in sorted(names, key=lambda m: (delays[m], m))
                                    if (delays[m], m) < (delays[d], d)]
    if log is not None and log.spec.info == "talk_plan" and policy == "llm":
        for d in names:                         # the planning round, as on the mock: in the start order
            cores[d].plan_round = True
            cores[d].plan_order = [m for m in sorted(names, key=lambda m: (delays[m], m))
                                   if (delays[m], m) < (delays[d], d)]
    truck, truck_at = None, {}
    if log is not None and carla_world is not None and show_truck:     # the hidden truck, for the camera
        lane = LaneGraph(nav)
        j = lane.nearest(log.xy)
        truck, where_xy, blueprint = place_truck(carla_world, nav, log.xy, lane.lanes[j]["yaw"])
        truck_at = {"blueprint": blueprint, "xy": [round(v, 2) for v in where_xy],
                    "from_spot_m": round(math.dist(where_xy, log.xy), 2)}
    out: dict[str, dict[str, Any]] = {d: {} for d in names + car_names}
    barrier = threading.Barrier(len(names) + len(car_names))
    start = clock.now()
    radio.t0 = start
    if log is not None:
        log.start = start
    commands: list[dict[str, Any]] = []
    feed = stop_commands = None
    if pursuit is not None:
        from .nav_mission import Order
        from .pursuit import COMMAND_FILE, CommandInbox, QuarryFeed, apply_command
        import time as _time
        pursuit.t0 = start
        inbox = CommandInbox(command_file or COMMAND_FILE, since=_time.time())
        stop_commands = threading.Event()
        if carla_world is not None:
            feed = QuarryFeed(carla_world, nav, pursuit, clock)
            feed.start()

        def listen() -> None:                   # what the user does in the top view, reaching the team
            while not stop_commands.is_set():
                now = clock.now()
                for entry in inbox.poll():
                    done = apply_command(entry, pursuit, radio, now, Order)
                    commands.append({"at_s": round(now - start, 2), "entry": entry, "done": done})
                    print(f"[{now - start:7.0f} s] COMMAND {entry.get('kind')}: "
                          + json.dumps({k: v for k, v in done.items() if k != "at_s"}), flush=True)
                positions = {d: where(d) for d in names}
                positions.update({c: (*bodies[c].where(), 0.0) for c in car_names})
                pursuit.observe(now, positions)
                stop_commands.wait(0.5)
        threading.Thread(target=listen, name="command-inbox", daemon=True).start()

    def drive(c: str) -> None:
        try:
            agent = CarAgent(c, clock, cores[c], choosers[c], bodies[c])
            out[c].update(agent=agent)
            barrier.wait()
            if delays[c] > 0:
                clock.sleep(delays[c])
            agent.run(mission.deadline_s if max_s is None else max_s)
        except BaseException as exc:              # recorded, never silent
            out[c]["error"] = exc
            barrier.abort()

    review_times: dict[str, list[list[float]]] = {d: [] for d in names}

    def body(d: str) -> None:
        try:
            brief = scenario.brief()
            guardian = g.Guardian(brief, d, guardian_limits(), executors[d].handle(), LAYER_M, None, nav,
                                  traffic=cores[d].traffic,   # freeze v14: its own routes, against the team's
                                  think_s=think_s)            # freeze v16: each choice's thinking, kept in hand
            reviewed = review_times[d]

            def review(decision, belief, review=guardian.review, reviewed=reviewed):
                # LIVE (2026-12-12): when the guardian looked at each decision, and for how long, on the clock --
                # the step between our handover and the agent stopping the old leg (see `skill_times`)
                began = clock.now()
                try:
                    return review(decision, belief)
                finally:
                    reviewed.append([round(began, 3), round(clock.now() - began, 3)])
            agent = DroneAgent(brief, sensors[d], guardian.handle(), choosers[d], validator=review,
                               comms=bus.comms(d),
                               # live command: looked at every COMMAND_LOOK_S, so a follow is re-aimed and an
                               # order is heard within that, not the 10 s a patrol waits between looks
                               **({"periodic_s": COMMAND_LOOK_S} if pursuit is not None else {}))
            guardian.attach(agent.belief)
            cores[d].guardian_log = guardian.log     # so a drone the guardian brings home lands
            cores[d].traffic_wait_s = g.TRAFFIC_WAITS * guardian.limits.hold_s   # the rule keeps them too (v18)
            if policy == "llm" and think_s > 0:
                choosers[d].wait = thinking_wait(agent, clock)
                choosers[d].live_wait = True        # its answer checked against the drone as it is then (12-11)
                cores[d].brake_first = True         # a leg replaced in flight planned from where it will stop
            out[d].update(agent=agent, guardian=guardian)
            barrier.wait()                        # every agent built before any starts
            if delays[d] > 0:
                clock.sleep(delays[d])
            agent.assign(mission.name)
            agent.run(max_s=mission.deadline_s if max_s is None else max_s)
        except BaseException as exc:              # recorded, never silent
            out[d]["error"] = exc
            barrier.abort()

    threads = [threading.Thread(target=body, args=(d,), name=f"{d}-nav-agent") for d in names]
    threads += [threading.Thread(target=drive, args=(c,), name=f"{c}-nav-agent") for c in car_names]
    stopped_by_hand = None
    try:
        for th in threads:
            th.start()
        try:
            for th in threads:
                while th.is_alive():                # a timed join, so Ctrl+C reaches this thread on Windows too
                    th.join(0.5)
        except KeyboardInterrupt:
            # STOPPED BY HAND (2026-11-29): every agent ends after its step, and every drone hovers where it is.
            # The first live model flight was ended by force; its drones were left mid-command, and two pairs sank
            # into each other. Now Ctrl+C holds the team in place, and the record is still written, cut here.
            stopped_by_hand = clock.now()
            import signal                       # a second Ctrl+C must not cut the stop short (2026-12-11)
            if threading.current_thread() is threading.main_thread():
                signal.signal(signal.SIGINT, signal.SIG_IGN)
            print("stopped by hand: every drone hovers where it is; the record is written up to here "
                  "(Ctrl+C is ignored from now on) ...", flush=True)
            for d in names + car_names:
                if out[d].get("agent") is not None:
                    out[d]["agent"].finished = True
            hover_all(connect, names)
            for th in threads:
                th.join(STOP_JOIN_S)
    finally:
        if stop_commands is not None:
            stop_commands.set()
        if feed is not None:
            feed.stop()
        hover_all(connect, names)                  # at any end: none left mid-command (they stay up, holding)
        for d in names:
            executors[d].close()
        end = clock.now()
        watched = monitor.stop()
        observer.stop()
        car_knots, car_held, car_contacts = {}, {}, {}
        for c, b in bodies.items():                 # the cars parked and taken out of the town
            b.park()
            car_knots[c], car_held[c], car_contacts[c] = list(b.knots), dict(b.held), list(b.contacts.values())
            b.destroy()
        if truck is not None:                       # the truck taken away: the town as it was
            try:
                truck.destroy()
            except RuntimeError:
                pass
    everyone = names + car_names
    if stopped_by_hand is not None:             # what a stopped agent raised on its way out is not a failure
        for d in everyone:
            out[d].pop("error", None)
    failed = [f"{d}: {type(out[d]['error']).__name__}: {out[d]['error']}" for d in everyone
              if "error" in out[d] and not isinstance(out[d]["error"], threading.BrokenBarrierError)]
    if failed or any("error" in out[d] for d in everyone):
        first = next(out[d]["error"] for d in everyone if "error" in out[d])
        raise RuntimeError("a navigation agent raised: " + ("; ".join(failed) or repr(first))) from first
    trajectories = trajectories_from_samples(observer.samples(), grounds)
    paths = {d: [(k.t - start, k.x, k.y, k.altitude_m) for k in trajectories[d].knots if k.t >= start] for d in names}
    in_air = {d: bool(trajectories[d].knots and trajectories[d].knots[-1].airborne) for d in names}
    judged, polling = polled_contacts(watched)
    if carla_world is not None:
        judged = carla_ground(judged, carla_world)
    contacts = {d: [c for c in judged if c["drone"] == d] for d in names}
    books = {d: _book(cores[d], batteries[d]) for d in names}
    finished = {d: out[d]["agent"].finished for d in names}
    for c in car_names:                         # the cars, judged with the team: on the ground at its depot, its book
        paths[c] = [(t - start, x, y, 0.0) for t, x, y in car_knots[c] if t >= start]
        in_air[c], books[c] = False, cores[c].as_json()
        contacts[c] = [{"drone": c, "object": k["object"], "kind": "obstacle", "events": k["events"],
                        "at_s": round(k["first_at_s"] - start, 2), "last_at_s": round(k["last_at_s"] - start, 2)}
                       for k in car_contacts[c]]
        finished[c] = out[c]["agent"].finished
    met, why, visits, apart = judge_team(mission, places, paths, in_air, {**pads, **depots}, contacts, finished,
                                         books, nav.cfg.floor_altitude_m, frozenset(car_names), search=log)
    if not polling["usable"]:
        met, why = False, why + "; collisions were NOT polled during the flight, so a contact cannot be ruled out"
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
            "trace": [e.as_json() for e in agent.trace], "path": [[round(v, 2) for v in p] for p in path],
            # LIVE (2026-12-12): when each skill really started and ended, on the clock, with whether a stop was
            # asked: an answer's leg starts after the old leg's stop is done, inside the agent, after `decided_at`
            # (probe-p2-ahead: Drone2 flew its old leg ~5 s past an answer; the record could not say where it went)
            "skill_times": [[e.serial, e.command.skill.value, round(e.started_at, 3),
                             None if e.result is None else round(e.result.ended_at, 3), e.abort_requested]
                            for e in executors[d].history()],
            "review_times": review_times[d]}
    for c in car_names:
        path = paths[c]
        each[c] = {
            "kind": "car", "pad": list(depots[c]), "finished": finished[c],
            "distance_m": round(sum(math.dist(a[1:], b[1:]) for a, b in zip(path, path[1:])), 1),
            "skills": [], "contacts": contacts[c], "book": books[c], "decisions": choosers[c].as_json(),
            "guardian": {"approved": 0, "interventions": []}, "trace": [], "held_s": {k: round(v, 1) for k, v in
                                                                                   car_held[c].items()},
            "path": [[round(v, 2) for v in p] for p in path]}
    return TeamRun(mission, policy, tuple(everyone), met, why, end - start, visits, apart, radio.as_json(), each,
                   start={"seed": start_seed, "delays_s": delays},
                   orders=order_effects(mission, places, paths, books, nav.cfg.floor_altitude_m),
                   asking={"think_s": think_s, "ahead_s": ahead_s, "parallel": parallel}
                   if think_s or ahead_s is not None or parallel else {},
                   search={} if log is None else {**log.as_json(), "seed": search_seed,
                                                  **search_measures(log, books, radio.as_json())},
                   live={**({"command": {"commands": commands, "pursuit": pursuit.as_json()}}
                            if pursuit is not None else {}),
                         "truck": truck_at, "poll_hz": poll_hz, "grounds": {d: round(z, 3) for d, z in grounds.items()},
                         "collision_polling": polling, "min_separation_m": watched.get("min_separation_m"),
                         "layout": {"added": layout.get("added", []), "layout": layout.get("layout", {}),
                                    "at_rest_s": layout.get("at_rest_s", {})}})
