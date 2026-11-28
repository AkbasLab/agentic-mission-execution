"""A flight across the town on planned routes: the first use of the static map (2026-11-11).

    nav = StaticNav(cfg)
    mission = nav_mission(nav, "Drone1", pad=(0.0, 0.0), goals=[(230.0, -150.0, 6.0)])
    plan_problems(nav, mission, pad=(0.0, 0.0))      # [] -- each command checked as the guardian checks it
    records = fly_team([mission], connect, clock)    # the skill layer, as Phase 3 flew it

WHAT IS FLOWN. One drone: take off to the routes' floor; to each goal in turn
by the any-height planner's route (`StaticNav.route`), as one
FOLLOW_WAYPOINTS -- straight legs, each free to climb or descend along its
length; hold there; back over the pad the same way; land. Every command is a
skill from `control/skills.py`; no model decides anything, so no Vega job is
needed. It is Phase 3's exit flight with the town in the way.

CHECKED BEFORE IT FLIES, by the rule the guardian applies (`StaticNav.problems`
on `guardian.track3d`, the track of each command from where the one before
ends): a plan with any problem is not flown. `straight_mission` is the same
flight WITHOUT the planner -- one leg straight to each goal at one height --
kept to show, on the mock, what the check refuses and what the town does to
a drone that flies it anyway.

THE VERDICT: every skill succeeded, and the drone touched nothing but the
ground. On the mock the world's contacts are exact (`MockWorld.contacts`); in
CarlaAir the drone's collision record is read before and after.
"""

from __future__ import annotations

import math
from dataclasses import asdict
from typing import Any

from ..control.contacts import is_ground
from ..control.navigation import Waypoint
from ..control.skills import (
    DEFAULT_SPEED_MPS,
    FollowWaypointsCommand,
    HoldPositionCommand,
    LandCommand,
    TakeOffCommand,
)
from ..control.static_nav import StaticNav
from ..safety.guardian import track3d
from .team_flight import DroneMission, SkillRecord

Point3 = tuple[float, float, float]
HOLD_S = 5.0


def _follow(points: list[Point3], speed_mps: float) -> FollowWaypointsCommand:
    return FollowWaypointsCommand(tuple(Waypoint(round(x, 2), round(y, 2), round(alt, 2)) for x, y, alt in points),
                                  speed_mps=speed_mps)


def nav_mission(nav: StaticNav, drone: str, pad: tuple[float, float], goals: list[Point3],
                speed_mps: float = DEFAULT_SPEED_MPS, hold_s: float = HOLD_S) -> DroneMission:
    """Take off, each goal (x, y, altitude) in turn by a planned route, hold at each, back over the pad, land."""
    if not goals:
        raise ValueError("a navigation flight needs at least one goal")
    floor = nav.cfg.floor_altitude_m
    over_pad: Point3 = (pad[0], pad[1], floor)
    here = over_pad
    commands: list[Any] = [TakeOffCommand(altitude_m=floor, speed_mps=speed_mps)]
    for goal in goals:
        commands += [_follow(nav.route(here, goal, speed_mps)[1:], speed_mps), HoldPositionCommand(hold_s)]
        here = goal
    commands += [_follow(nav.route(here, over_pad, speed_mps)[1:], speed_mps), LandCommand()]
    return DroneMission(drone, tuple(commands))


def straight_mission(nav: StaticNav, drone: str, pad: tuple[float, float], goals: list[Point3],
                     altitude_m: float, speed_mps: float = DEFAULT_SPEED_MPS, hold_s: float = HOLD_S) -> DroneMission:
    """The same flight with no planner: straight to each goal at `altitude_m`, and straight back."""
    commands: list[Any] = [TakeOffCommand(altitude_m=altitude_m, speed_mps=speed_mps)]
    for x, y, _ in goals:
        commands += [_follow([(x, y, altitude_m)], speed_mps), HoldPositionCommand(hold_s)]
    commands += [_follow([(pad[0], pad[1], altitude_m)], speed_mps), LandCommand()]
    return DroneMission(drone, tuple(commands))


def plan_tracks(mission: DroneMission, pad: tuple[float, float]) -> list[list[Point3]]:
    """Each command's track, from where the one before it ends; the first from the pad, on the ground."""
    here: Point3 = (pad[0], pad[1], 0.0)
    tracks = []
    for command in mission.commands:
        track = track3d(command, here, pad)
        tracks.append(track)
        here = track[-1]
    return tracks


def plan_problems(nav: StaticNav, mission: DroneMission, pad: tuple[float, float]) -> list[str]:
    """What the guardian's static-obstacle check would refuse in this plan: "<n> <SKILL>: why", in order."""
    found = []
    for index, (command, track) in enumerate(zip(mission.commands, plan_tracks(mission, pad))):
        speed = asdict(command).get("speed_mps")           # as the guardian reads it: a landing has none
        found += [f"{index} {command.skill.value}: {why}" for why in nav.problems(track, speed)]
    return found


def plan_length(mission: DroneMission, pad: tuple[float, float]) -> float:
    """Metres flown, every leg of every command."""
    return sum(math.dist(a, b) for track in plan_tracks(mission, pad) for a, b in zip(track, track[1:]))


def verdict(records: dict[str, list[SkillRecord]], contacts: list[dict[str, Any]]) -> tuple[bool, str]:
    """Whether the flight did what it set out to: every skill succeeded, nothing touched but the ground."""
    problems = []
    for drone, rs in sorted(records.items()):
        for r in rs:
            if r.safety:
                continue
            if r.result is None:
                problems.append(f"{drone}: {r.command.skill.value} skipped after a failure")
            elif not r.result.ok:
                problems.append(f"{drone}: {r.command.skill.value} {r.result.status.value} "
                                f"({r.result.error_code.value if r.result.error_code else ''}) {r.result.message}")
    hits = [c for c in contacts if not is_ground(c.get("object", ""))]
    if hits:
        first = hits[0]
        problems.append(f"{len(hits)} contact(s) with something other than the ground, the first {first.get('drone')} "
                        f"with {first.get('object')}" + (f" at {first['at_s']:.1f} s" if "at_s" in first else ""))
    return (not problems, "; ".join(problems) or "every skill succeeded and nothing was touched but the ground")
