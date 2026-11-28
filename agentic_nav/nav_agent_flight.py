"""One navigating agent flown on the mock town: the closed loop, end to end, and what it is judged on.

    run = fly_nav_agent_on_mock(nav, mission, "rule")                    # the baseline
    run = fly_nav_agent_on_mock(nav, mission, "llm", ask=echo_ask)       # a model (here the echo stand-in)
    run.met, run.why, run.as_json()

A fresh mock world with the town in it (`MockWorld(obstacle_at=nav.hit)`: a
drone inside anything on the map records a collision), the drone on its pad,
and the study's own agent loop, sensors, executor and guardian round the
navigation policy -- the guardian given the static map, so its 14th check,
at the command's own speed, stands between every choice and the drone.

JUDGED, from what the drone did and not from what the agent says:

    every place the mission names was reached   a point of the flown path within ARRIVED_M of it on the
                                                ground plane, at or above the floor
    nothing was touched but the ground          the mock's contacts with the town
    it came home and landed                     on the ground at the end, within the landing radius of its pad
    the agent ended the mission itself          a FINISH decision, not the time limit

THE MOCK IS NOT EVIDENCE that a drone would fly this in CarlaAir: it moves
points in straight lines and knows nothing of overshoot. It is where the loop
is shown to close and the code is tested; live flights are the user's to fly.

LIVE (`fly_nav_agent_live`): the same loop round a running simulator, as the
study's own live agent flights are set up, judged the same way on the polled
path and the drone's polled collision record.
"""

from __future__ import annotations

import math
import os
import threading
from dataclasses import dataclass, field
from types import SimpleNamespace
from typing import Any, Callable

from agentic_uav.agents.drone_agent import DroneAgent
from agentic_uav.control.action_executor import ActionExecutor
from agentic_uav.control.monitor import SeparationMonitor
from agentic_uav.control.skills import SkillRunner
from agentic_uav.control.static_nav import OBSTACLE
from agentic_uav.core.models import Position
from agentic_uav.experiments.runner import load_toml
from agentic_uav.experiments.search_relay import RESET_SETTLE_S, check_live_pads, wait_at_rest
from agentic_uav.experiments.single_agent import FIRST_POLL_TIMEOUT_S
from agentic_uav.safety import guardian as g
from agentic_uav.simulator.mock_adapter import MockVehicleAdapter, MockWorld
from agentic_uav.simulator.observer import DEFAULT_POLL_HZ, PollingObserver, mock_trajectories, trajectories_from_samples
from agentic_uav.simulator.scenario_manager import ensure_vehicles
from agentic_uav.simulator.sensing import mock_sensors, polled_sensors

from .battery import RechargingBattery
from .nav_core import ARRIVED_M, NavCore
from .nav_mission import DRONE, NavMission, town_scenario
from .nav_policy import NavPolicy
from .nav_rule import RuleNavigator
from .places import Place, make_places

__all__ = ["NavRun", "fly_nav_agent_on_mock", "fly_nav_agent_live", "polled_contacts", "judge", "guardian_limits",
           "LAYER_M"]

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAYER_M = 12.0                  # the guardian's own layer for a fallback climb; any fallback is checked on the map
LANDED_WITHIN_M = 5.0           # the guardian's landing radius


def guardian_limits() -> g.GuardianLimits:
    return g.parse_limits(load_toml(os.path.join(REPO_ROOT, "configs", "guardian", "default.toml")))


@dataclass(frozen=True)
class NavRun:
    mission: NavMission
    policy: str
    met: bool
    why: str
    finished: bool
    duration_s: float
    distance_m: float
    reached: tuple[str, ...]                 # judged from the path, in the order reached
    skills: tuple[tuple[str, str], ...]
    contacts: tuple[dict[str, Any], ...]
    book: dict[str, Any]
    decisions: dict[str, Any]
    guardian: dict[str, Any]
    trace: tuple[dict[str, Any], ...] = field(default=(), repr=False)
    path: tuple[tuple[float, float, float, float], ...] = field(default=(), repr=False)
    live: dict[str, Any] = field(default_factory=dict, repr=False)      # a live flight's own: polls, ground, layout

    def as_json(self) -> dict[str, Any]:
        out = {"kind": "nav_agent_run", "mission": self.mission.as_json(), "policy": self.policy, "met": self.met,
                "verdict": self.why, "finished": self.finished, "duration_s": round(self.duration_s, 1),
                "distance_m": round(self.distance_m, 1), "reached": list(self.reached),
                "skills": [list(s) for s in self.skills], "contacts": list(self.contacts), "book": self.book,
                "decisions": self.decisions, "guardian": self.guardian, "trace": list(self.trace),
                "path": [[round(v, 2) for v in p] for p in self.path]}
        if self.live:
            out["live"] = self.live
        return out


def judge(mission: NavMission, places: dict[str, Place], path: list[tuple[float, float, float, float]],
          airborne_at_end: bool, home: tuple[float, float], contacts: list[dict[str, Any]], finished: bool,
          floor_m: float, book: dict[str, Any] | None = None) -> tuple[bool, str, tuple[str, ...]]:
    """(met, why, the places reached in order) from the flown path: (t, x, y, altitude) points."""
    first: dict[str, float] = {}
    for t, x, y, altitude in path:
        for name in mission.targets:
            p = places[name]
            if name not in first and math.hypot(x - p.x, y - p.y) <= ARRIVED_M and altitude >= floor_m - 0.5:
                first[name] = t
    reached = tuple(sorted(first, key=first.get))
    problems = []
    missed = [t for t in mission.targets if t not in first]
    if missed:
        problems.append(f"not reached: {', '.join(missed)}")
    struck = sorted({c["object"] for c in contacts if c.get("kind", "obstacle") != "ground"})
    if struck:
        problems.append(f"touched {', '.join(struck)}")
    if not path:
        problems.append("nothing was flown")
    else:
        _, x, y, _ = path[-1]
        away = math.hypot(x - home[0], y - home[1])
        if airborne_at_end:
            problems.append("still in the air at the end")
        elif away > LANDED_WITHIN_M:
            problems.append(f"on the ground {away:.0f} m from its pad")
    if not finished:
        problems.append("the agent did not end the mission itself")
    if mission.kind == "patrol":                 # for its whole time, on its own battery, not cut short
        book = book or {}
        lasted = book.get("elapsed_s", path[-1][0] if path else 0.0)     # the book's clock: a drone charging on its
        if lasted < mission.patrol_s - 1.0:                              # pad at the end moves no point of the path
            problems.append(f"ended after {lasted:.0f} s of a {mission.patrol_s:g} s patrol")
        if book.get("ended"):
            problems.append(f"ended early: {book['ended']}")
        battery = book.get("battery")
        if battery is not None and battery["lowest"] < battery["reserve"] - 1e-9:
            problems.append(f"the battery fell to {battery['lowest']:.1f} %, under its {battery['reserve']:g} % reserve")
    if problems:
        return False, "; ".join(problems), reached
    if mission.kind == "patrol":
        return True, (f"patrolled {lasted:.0f} s, every place visited, the battery never under its reserve, "
                      "nothing touched but the ground, landed at home"), reached
    return True, f"every place reached ({', '.join(reached)}), nothing touched but the ground, landed at home", reached


def _battery(sensors: Any, mission: NavMission) -> tuple[Any, RechargingBattery | None]:
    """A mission whose battery charges reads it from `RechargingBattery`; any other, as the study reads it."""
    if mission.charge_per_s <= 0:
        return sensors, None
    battery = RechargingBattery(sensors, mission)
    return battery.sensors(), battery


def _chooser(nav: Any, mission: NavMission, places: dict[str, Place], policy: str, ask: Any, on_decision: Any,
             pad: tuple[float, float]) -> tuple[NavCore, Any]:
    core = NavCore(nav, mission, places)
    rule = RuleNavigator(core, sink=on_decision if policy == "rule" else None)
    if mission.kind == "patrol":                 # every route between two places, planned before anything flies
        core.between(SimpleNamespace(self_=SimpleNamespace(home=pad)))
    return core, (rule if policy == "rule" else NavPolicy(core, rule, ask, sink=on_decision))


def _book(core: NavCore, battery: RechargingBattery | None) -> dict[str, Any]:
    return core.as_json() if battery is None else {**core.as_json(), "battery": battery.as_json()}


def fly_nav_agent_on_mock(nav: Any, mission: NavMission, policy: str = "rule",
                          ask: Callable[[dict[str, Any]], str] | None = None, pad: tuple[float, float] = (0.0, 0.0),
                          places: dict[str, Place] | None = None, max_s: float | None = None,
                          on_decision: Callable[[dict[str, Any]], None] | None = None) -> NavRun:
    if policy not in ("rule", "llm"):
        raise ValueError("policy is 'rule' or 'llm'")
    if (policy == "llm") != (ask is not None):
        raise ValueError("an 'llm' flight needs `ask`, and only an 'llm' flight takes one")
    places = make_places(nav, mission.place_spacing_m) if places is None else places
    scenario = town_scenario(nav, mission, pad)
    world = MockWorld(declared=[DRONE], obstacle_at=nav.hit)
    MockVehicleAdapter(world).place_vehicle(DRONE, Position(pad[0], pad[1], world.ground_z))
    executor = ActionExecutor(SkillRunner(MockVehicleAdapter(world), DRONE, world.clock))
    sensors, battery = _battery(mock_sensors(world, scenario, DRONE), mission)
    core, chooser = _chooser(nav, mission, places, policy, ask, on_decision, pad)
    out: dict[str, Any] = {}
    start = world.clock.now()

    def body() -> None:
        with world.clock.participate():
            try:
                brief = scenario.brief()
                guardian = g.Guardian(brief, DRONE, guardian_limits(), executor.handle(), LAYER_M, None, nav)
                agent = DroneAgent(brief, sensors, guardian.handle(), chooser, validator=guardian.review)
                guardian.attach(agent.belief)
                out.update(agent=agent, guardian=guardian)
                agent.assign(mission.name)
                agent.run(max_s=mission.deadline_s if max_s is None else max_s)
            except BaseException as exc:          # recorded, never silent
                out["error"] = exc

    thread = threading.Thread(target=body, name=f"{DRONE}-nav-agent")
    thread.start()
    thread.join()
    executor.close()
    if "error" in out:
        raise RuntimeError(f"the navigation agent raised: {type(out['error']).__name__}: {out['error']}") from out["error"]
    agent, guardian = out["agent"], out["guardian"]
    knots = mock_trajectories(world, [DRONE])[DRONE].knots
    path = [(k.t - start, k.x, k.y, k.altitude_m) for k in knots]
    contacts = [c for c in world.contacts() if c["object"] == OBSTACLE]
    book = _book(core, battery)
    met, why, reached = judge(mission, places, path, bool(knots and knots[-1].airborne), pad, contacts,
                              agent.finished, nav.cfg.floor_altitude_m, book)
    skills = tuple((e.command.skill.value, "running" if e.running else
                    (e.result.status.value if e.result is not None else "error")) for e in executor.history())
    distance = sum(math.dist(a[1:], b[1:]) for a, b in zip(path, path[1:]))
    return NavRun(mission, policy, met, why, agent.finished, world.clock.now() - start, distance, reached, skills,
                  tuple(contacts), book, chooser.as_json(),
                  {"approved": guardian.approved, "interventions": list(guardian.log)},
                  tuple(e.as_json() for e in agent.trace), tuple(path))


def polled_contacts(watched: dict[str, Any]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """From the separation monitor's result: the contacts to judge, and how the polling went.

    As `scripts/nav_flight.py` reads it: AirSim keeps only the most recent collision, so the drone's record is
    polled while it flies; a contact with the free camera is a simulator artifact, kept but not judged; polling
    that took no sample, or failed on one in ten or more, is not usable.
    """
    rows = watched.get("collisions_polled", [])
    judged = [{"drone": c["drone"], "object": c["object"], "kind": c["kind"], "at_s": c["first_at_s"],
               "last_at_s": c["last_at_s"], "events": c["events"]} for c in rows if c["kind"] != "camera"]
    samples, errors = watched.get("samples", 0), watched.get("sample_errors", 0)
    usable = bool(watched.get("measured")) and samples > 0 and errors * 10 < samples + errors
    return judged, {"source": "SeparationMonitor", "interval_s": watched.get("interval_s"), "samples": samples,
                    "sample_errors": errors, "usable": usable,
                    "camera": [c for c in rows if c["kind"] == "camera"]}


def fly_nav_agent_live(nav: Any, mission: NavMission, scene: Any, connect: Callable[[], Any], clock: Any,
                       policy: str = "rule", ask: Callable[[dict[str, Any]], str] | None = None,
                       places: dict[str, Place] | None = None, poll_hz: float = DEFAULT_POLL_HZ,
                       settle_s: float = RESET_SETTLE_S, max_s: float | None = None,
                       on_decision: Callable[[dict[str, Any]], None] | None = None) -> NavRun:
    """The same loop with the simulator outside: reset, place, wait for rest, then the agent, live.

    As the study's `fly_agent_live`: the agent on the calling thread on the real clock, every skill on its own
    connection, the poller and the collision monitor on theirs, the sensors read from the polls. The guardian has
    the static map, as on the mock. WHILE THE MODEL IS ASKED the agent's thread waits and nothing is commanded: it
    is asked only with no skill flying, so the drone hovers where the last skill left it, and the route is planned
    from where it was when the ask began. JUDGED as on the mock, on the polled path; the contacts are the drone's
    collision record polled as it flew, and a flight whose polling was not usable is NOT MET.
    """
    if policy not in ("rule", "llm"):
        raise ValueError("policy is 'rule' or 'llm'")
    if (policy == "llm") != (ask is not None):
        raise ValueError("an 'llm' flight needs `ask`, and only an 'llm' flight takes one")
    places = make_places(nav, mission.place_spacing_m) if places is None else places
    scenario = town_scenario(nav, mission)
    drones = check_live_pads(scenario)
    scene.reset()
    clock.sleep(settle_s)
    scene.confirm_connection()
    layout = ensure_vehicles(scene, drones, settle=clock.sleep)
    layout["at_rest_s"] = wait_at_rest(scene, drones, clock)
    grounds = {d: scene.get_pose(d).z for d in drones}
    observer = PollingObserver(connect, drones, grounds, clock=clock, hz=poll_hz)
    monitor = SeparationMonitor(connect(), drones)
    observer.start()
    monitor.start()
    began = clock.now()
    while not all(observer.samples().get(d) for d in drones):      # the first poll, before anything reads
        if clock.now() - began > FIRST_POLL_TIMEOUT_S:
            observer.stop()
            monitor.stop()
            raise RuntimeError(f"no poll of {drones} within {FIRST_POLL_TIMEOUT_S:g} s")
        clock.sleep(0.05)
    executor = ActionExecutor(SkillRunner(connect(), DRONE, clock), clock, abort_via=connect(), connect=connect)
    sensors, battery = _battery(polled_sensors(observer, scenario, DRONE, grounds), mission)
    core, chooser = _chooser(nav, mission, places, policy, ask, on_decision, (0.0, 0.0))
    brief = scenario.brief()
    guardian = g.Guardian(brief, DRONE, guardian_limits(), executor.handle(), LAYER_M, None, nav)
    agent = DroneAgent(brief, sensors, guardian.handle(), chooser, validator=guardian.review)
    guardian.attach(agent.belief)
    start = clock.now()
    try:
        agent.assign(mission.name)
        agent.run(max_s=mission.deadline_s if max_s is None else max_s)
    finally:
        executor.close()
        end = clock.now()
        watched = monitor.stop()
        observer.stop()
    samples = observer.samples()
    knots = trajectories_from_samples(samples, grounds)[DRONE].knots
    path = [(k.t - start, k.x, k.y, k.altitude_m) for k in knots if k.t >= start]
    contacts, polling = polled_contacts(watched)
    book = _book(core, battery)
    met, why, reached = judge(mission, places, path, bool(knots and knots[-1].airborne), (0.0, 0.0), contacts,
                              agent.finished, nav.cfg.floor_altitude_m, book)
    if not polling["usable"]:
        met, why = False, why + "; collisions were NOT polled during the flight, so a contact cannot be ruled out"
    skills = tuple((e.command.skill.value, "running" if e.running else
                    (e.result.status.value if e.result is not None else "error")) for e in executor.history())
    distance = sum(math.dist(a[1:], b[1:]) for a, b in zip(path, path[1:]))
    live = {"poll_hz": poll_hz, "grounds": {d: round(z, 3) for d, z in grounds.items()}, "collision_polling": polling,
            "layout": {"added": layout.get("added", []), "layout": layout.get("layout", {}),
                       "at_rest_s": layout.get("at_rest_s", {})}}
    return NavRun(mission, policy, met, why, agent.finished, end - start, distance, reached, skills,
                  tuple(contacts), book, chooser.as_json(),
                  {"approved": guardian.approved, "interventions": list(guardian.log)},
                  tuple(e.as_json() for e in agent.trace), tuple(path), live)
