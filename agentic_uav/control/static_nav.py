"""The town's static map, in the terms a mission speaks: where a path may not go, and a route that may.

    nav = StaticNav(parse_static_map(load_toml("configs/staticmap/town10hd.toml")))
    nav.problems([(0, 0, 12), (230, -150, 12)])      # [] or why this track may not be flown
    nav.route((0, 0, 5), (230, -150, 6), speed_mps=5.0)   # [(x, y, altitude), ...] clear of everything, at any height
    nav.hit(position)                                # for the mock: the obstacle a NED position is inside, or None

WHY. Until 2026-11-11 nothing above the simulator knew the town was there:
the mock has no obstacles, the guardian's checks are about the mission's own
geometry, and the live flights stayed on the open ground by the pads. The
canonical mission's sectors lie over buildings and trees that reach 34 m; at
the policies' 12-16 m about half their area is within 2 m of one. This module
is how the flying code reads the exported map (`agentic_nav/`, `maps/`).

OFF UNLESS GIVEN, like the keep-out: a guardian, a mock world or a flight
that is not handed a `StaticNav` behaves exactly as before, so every earlier
run reproduces.

FRAMES. Above this module everything is the mission's: x and y in the drones'
map metres (AirSim's), and ALTITUDE in metres above the drones' ground,
positive up. The map file is in CARLA's frame. The two differ by a shift
measured on the live simulator (`scripts/frame_check.py`): `airsim_zero`, and
`ground_z`, the height in the map's frame of the ground the drones stand on.
ONE ground height is used for the whole town; the pads' own ground varies by
a few centimetres, and elsewhere the vertical clearance has to absorb the
difference. That is a limit of this version, stated rather than hidden.

THE MAP IS PINNED: the manifest names the file and the SHA-256 of its
contents, and a file that does not match is refused. A run that records the
manifest records which town, as exported when, it kept clear of.

WHAT COUNTS AS CLEAR is the planner's rule, and only that rule, so the route
the planner proposes and the track the guardian checks cannot disagree: a
point is clear when it is above everything in its cell -- the obstacles
grown sideways by `clearance_m` -- by `vertical_clearance_m`. Outside the
mapped area nothing is known, and nothing is clear.
"""

from __future__ import annotations

import math
import os
from dataclasses import asdict, dataclass
from typing import Any

from agentic_nav.frame import Frame
from agentic_nav.grid import HeightGrid
from agentic_nav.planner import NoRouteError
from agentic_nav.planner3d import find_route_3d
from agentic_nav.static_map import digest, load_map

from ..core.models import Position

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NUMBERS = ("ground_z", "cell_m", "clearance_m", "vertical_clearance_m", "floor_altitude_m", "ceiling_altitude_m",
           "level_step_m", "climb_mps", "greed", "min_leg_m")
KEYS = ("map", "sha256", "airsim_zero") + NUMBERS + ("overrun",)
OBSTACLE = "StaticMapObstacle"        # what the mock names a contact with the town; not the ground's name
HOME_OVER_M = 12.0                    # freeze v19: the least height a way home arrives over its pad at (`home_route`)

__all__ = ["StaticMapConfig", "StaticNav", "NoRouteError", "parse_static_map", "OBSTACLE", "HOME_OVER_M"]


@dataclass(frozen=True)
class StaticMapConfig:
    map: str                                    # the map file, relative to the repository
    sha256: str                                 # of its contents
    airsim_zero: tuple[float, float, float]     # where AirSim's zero is, in the map's frame
    ground_z: float                             # the drones' ground, in the map's frame (z up)
    cell_m: float
    clearance_m: float
    vertical_clearance_m: float
    floor_altitude_m: float                     # the lowest a route cruises
    ceiling_altitude_m: float                   # the highest it goes
    level_step_m: float
    climb_mps: float                            # how fast a drone gains or loses height; not yet measured live
    greed: float                                # `planner3d.find_route_3d`'s; 1 is the exact search
    min_leg_m: float                            # no leg of a route shorter than this, where it can be helped; 0: off
    overrun: tuple[tuple[float, float], ...] = ()   # (speed m/s, metres run past a waypoint), measured; (): not allowed for

    def __post_init__(self) -> None:
        if not (self.cell_m > 0 and self.level_step_m > 0 and self.climb_mps > 0 and self.greed >= 1
                and self.min_leg_m >= 0
                and self.clearance_m >= 0 and self.vertical_clearance_m >= 0
                and 0 <= self.floor_altitude_m <= self.ceiling_altitude_m):
            raise ValueError(f"static map: sizes and speeds positive, clearances not negative, greed at least 1, "
                             f"floor not above ceiling: {self}")
        rows = self.overrun
        if any(len(r) != 2 or r[0] <= 0 or r[1] < 0 for r in rows) or any(
                b[0] <= a[0] or b[1] < a[1] for a, b in zip(rows, rows[1:])):
            raise ValueError(f"static map: overrun is (speed, metres) pairs, speeds rising, metres never falling: {rows}")

    def overrun_m(self, speed_mps: float) -> float | None:
        """How far a drone flying at `speed_mps` runs on past a waypoint; None above the fastest speed measured.

        Between two measured speeds, the straight line between them; below the slowest, in proportion to the
        speed. Both overstate a quantity that grows faster than the speed does (1.4, 2.5, 5.3 m at 3, 5, 8 m/s), which
        is the safe side. Above the fastest there is nothing to go on, and nothing is made up. No table: 0.
        """
        rows = self.overrun
        if not rows or speed_mps <= 0:
            return 0.0
        if speed_mps <= rows[0][0]:
            return rows[0][1] * speed_mps / rows[0][0]
        for (v0, m0), (v1, m1) in zip(rows, rows[1:]):
            if speed_mps <= v1:
                return m0 + (m1 - m0) * (speed_mps - v0) / (v1 - v0)
        return None

    def as_json(self) -> dict[str, Any]:
        return asdict(self)


def parse_static_map(data: dict[str, Any], source: str = "") -> StaticMapConfig:
    """Strictly: [static_map] and its keys, every one, nothing else."""
    problems = [f"unknown section [{k}]" for k in data if k != "static_map"]
    got = data.get("static_map")
    if not isinstance(got, dict):
        problems.append("missing section [static_map]")
    else:
        problems += [f"[static_map] missing {k}" for k in KEYS if k not in got]
        problems += [f"[static_map] unknown key {k}" for k in got if k not in KEYS]
        problems += [f"[static_map] {k} is not a number: {got[k]!r}" for k in NUMBERS
                     if k in got and (not isinstance(got[k], (int, float)) or isinstance(got[k], bool))]
        problems += [f"[static_map] {k} is not text: {got[k]!r}" for k in ("map", "sha256")
                     if k in got and (not isinstance(got[k], str) or not got[k])]
        zero = got.get("airsim_zero")
        if "airsim_zero" in got and not (isinstance(zero, list) and len(zero) == 3 and all(
                isinstance(v, (int, float)) and not isinstance(v, bool) for v in zero)):
            problems.append(f"[static_map] airsim_zero is not three numbers: {zero!r}")
        rows = got.get("overrun")
        if "overrun" in got and not (isinstance(rows, list) and all(
                isinstance(r, list) and len(r) == 2 and all(isinstance(v, (int, float)) and not isinstance(v, bool)
                                                            for v in r) for r in rows)):
            problems.append(f"[static_map] overrun is not a list of [speed, metres] pairs: {rows!r}")
    if problems:
        raise ValueError(f"not a valid static-map manifest{' ' + source if source else ''}: " + "; ".join(problems))
    return StaticMapConfig(got["map"], got["sha256"], tuple(float(v) for v in got["airsim_zero"]),
                           *(float(got[k]) for k in NUMBERS),
                           overrun=tuple((float(v), float(m)) for v, m in got["overrun"]))


class StaticNav:
    def __init__(self, cfg: StaticMapConfig, root: str = REPO_ROOT, traffic: bool = False) -> None:
        path = cfg.map if os.path.isabs(cfg.map) else os.path.join(root, cfg.map)
        found = digest(path)
        if found != cfg.sha256:
            raise ValueError(f"static map: {cfg.map} is not the map the manifest names: its contents are "
                             f"{found[:12]}..., the manifest says {cfg.sha256[:12]}...")
        self.cfg = cfg
        self.frame = Frame(*cfg.airsim_zero)
        self.town = load_map(path)
        if traffic:                                  # live, with traffic on the roads: keep clear of its room (v25)
            self.town = self.town.with_traffic()
        self.traffic = traffic
        self.grid = HeightGrid.from_map(self.town, cfg.cell_m)
        self._need = (self.grid.grown(cfg.clearance_m) + cfg.vertical_clearance_m).tolist()
        self._top = self.grid.top.tolist()

    # ------------------------------------------------------------------ frames

    def to_map(self, x: float, y: float, altitude_m: float) -> tuple[float, float, float]:
        return x + self.frame.ox, y + self.frame.oy, self.cfg.ground_z + altitude_m

    def to_mission(self, x: float, y: float, z: float) -> tuple[float, float, float]:
        return x - self.frame.ox, y - self.frame.oy, z - self.cfg.ground_z

    # ------------------------------------------------------------- the guardian

    def problems(self, track: list[tuple[float, float, float]], speed_mps: float | None = None) -> list[str]:
        """Why `track` -- points (x, y, altitude) flown in straight legs -- may not be flown; [] when it may.

        One reason at most: the first place the track comes within the clearances of an obstacle, or leaves the map.

        WITH A SPEED, each leg is checked as if the drone ran on past its end, straight on, by what a drone at that
        speed was measured to run past a waypoint (`StaticMapConfig.overrun_m`, from the speed test of 2026-11-14:
        1.4 m at 3 m/s, 2.5 m at 5, over 5 m at 8, against a clearance of 2 m). At every waypoint, though the
        measurement is of a drone stopping at one: what it does at a waypoint it turns at was not measured, and
        the stop is taken as the worse case. A speed above the fastest measured is refused. The clearance itself
        stays what it is: it is for straying sideways (0.8 to 1.4 m, measured), and the run-on is added to it.
        Without a speed, or with no table in the manifest, the legs as they are: the rule as it was.
        """
        if not track:
            return []
        along = 0.0 if speed_mps is None else self.cfg.overrun_m(speed_mps)
        if along is None:
            return [f"{speed_mps:g} m/s is faster than any speed a drone's running on past a waypoint was measured at "
                    f"({self.cfg.overrun[-1][0]:g} m/s): how far it would run is not known"]
        legs = list(zip(track, track[1:])) or [(track[0], track[0])]
        step = self.cfg.cell_m / 4.0
        nx, ny = self.grid.shape
        for a, b in legs:
            length = math.dist(a, b)
            past = along if length > 1e-9 else 0.0
            n = max(1, math.ceil((length + past) / step))
            for i in range(n + 1):
                d = (length + past) * i / n                          # metres from a, straight on through b
                t = d / length if length > 1e-9 else 0.0
                x, y, alt = (a[k] + (b[k] - a[k]) * t for k in range(3))
                alt = max(alt, 0.0)                                 # it runs on down no further than the ground
                mx, my, mz = self.to_map(x, y, alt)
                ix, iy = self.grid.cell_of(mx, my)
                beyond = (f", {d - length:.1f} m past the waypoint at ({b[0]:.1f}, {b[1]:.1f}): a drone at "
                          f"{speed_mps:g} m/s runs up to {along:.1f} m past a point") if d > length + 1e-9 else ""
                if not (0 <= ix < nx and 0 <= iy < ny):
                    return [f"the path leaves the mapped town at ({x:.1f}, {y:.1f}){beyond}: nothing is known there"]
                need = self._need[ix][iy]
                if mz < need - 1e-9:
                    reach = need - self.cfg.vertical_clearance_m - self.cfg.ground_z
                    return [f"the path passes within {self.cfg.clearance_m:g} m of an obstacle reaching {reach:.1f} m "
                            f"up, at ({x:.1f}, {y:.1f}), where it flies at {alt:.1f} m: under the "
                            f"{self.cfg.vertical_clearance_m:g} m it must clear it by{beyond}"]
        return []

    # --------------------------------------------------------------- the planner

    def route(self, start: tuple[float, float, float], goal: tuple[float, float, float],
              speed_mps: float) -> list[tuple[float, float, float]]:
        """The quickest clear route from `start` to `goal`, each (x, y, altitude), at whatever heights. NoRouteError if none.

        Clear by `problems` AT THAT SPEED: with the drone's running on past each waypoint allowed for.

        1. The route keeping the clearance alone. If it passes, that is the route: a slow drone's is what it was.
        2. If not, the ends are looked at first. An end with something near enough to run on into is not flown
           INTO, on a slant, but DOWN ONTO (or up off): from a point straight above it, high enough that a drone
           running on there in any direction is still clear (`_gate`). Running on at the end of a leg straight
           down is running on down the same clear column.
        3. Between those points the route is sought again, keeping a metre more from everything each time --
           sideways AND above, since a drone running on at the end of a descending leg goes on down -- up to the
           clearances plus the whole run-on, at which a drone running on past any waypoint, in any direction, is
           still the clearances from everything. The first that passes is returned.

        What none of this mends is an end with too little room straight beneath it (a point low over a roof): then
        there is no route at that speed, and the error says why.
        """
        c = self.cfg
        start, goal = tuple(float(v) for v in start), tuple(float(v) for v in goal)
        along = c.overrun_m(speed_mps)
        if along is None:
            raise NoRouteError(self.problems([start, goal], speed_mps)[0])
        direct = self._plan(start, goal, 0.0, speed_mps)
        trouble = self.problems(direct, speed_mps)
        if not trouble:
            return direct
        why = trouble[0]
        over_start, over_goal = self._gate(start, along), self._gate(goal, along)
        for extra in range(0, math.ceil(along) + 1):
            try:
                between = self._plan(over_start, over_goal, min(float(extra), along), speed_mps)
            except NoRouteError as exc:
                why = str(exc)
                break                                   # keeping further still can only be harder
            route = ([start] if over_start != start else []) + between + ([goal] if over_goal != goal else [])
            trouble = self.problems(route, speed_mps)
            if not trouble:
                return route
            why = trouble[0]
        raise NoRouteError(f"no route from {start} to {goal} is clear at {speed_mps:g} m/s, allowing for a drone running "
                           f"{along:.1f} m past each waypoint: {why}")

    def home_route(self, start: tuple[float, float, float], home: tuple[float, float], height_m: float,
                   speed_mps: float) -> list[tuple[float, float, float]]:
        """Home: at `height_m` (at least HOME_OVER_M) to straight over the pad, then straight down its own column to
        the floor. NoRouteError if that cannot be flown clear; the caller then routes home as before (`route`).

        Freeze v19. The way home was `route` to the pad at the floor: a long slope ending 5 m over the pad. A drone
        that has just taken off hovers at that same 5 m over its own pad, and the pads are 4 m apart, so a slope
        coming in past the next pad came within 2 m of a drone hovering there -- and the team's check, which keeps a
        route 3.5 m from where a teammate IS, refused every way home while it hovered. Twice the guardian's own trip
        home was held nine times over and the drone landed under its reserve (2026-11-27, jobs 84647 and 84655: 9
        and 10 such holds; in 5 of the 10 four-hour team runs on v18). Over the pad and straight down, the way home
        passes 7 m or more over any other pad and comes down 4 m from the next pad's column.
        """
        c = self.cfg
        h = min(c.ceiling_altitude_m, max(c.floor_altitude_m, HOME_OVER_M, float(height_m)))
        start = tuple(float(v) for v in start)
        over, down = (float(home[0]), float(home[1]), h), (float(home[0]), float(home[1]), c.floor_altitude_m)
        if math.hypot(start[0] - over[0], start[1] - over[1]) <= 0.5:
            route = [start, down]                                   # over the pad already: straight down
        else:
            top = (start[0], start[1], h)
            level = self.route(top, over, speed_mps)
            route = [start] + ([top] if abs(start[2] - h) > 0.5 else []) + level[1:]
            if abs(h - c.floor_altitude_m) > 0.5:
                route.append(down)
        trouble = self.problems(route, speed_mps)
        if trouble:
            raise NoRouteError(f"home over the pad at {h:g} m, then straight down, is not clear: {trouble[0]}")
        return route

    def _plan(self, start: tuple[float, float, float], goal: tuple[float, float, float], extra_m: float,
              speed_mps: float) -> list[tuple[float, float, float]]:
        """The any-height route keeping `extra_m` more than both clearances, sideways and above."""
        c = self.cfg
        found = find_route_3d(self.grid, self.to_map(*start), self.to_map(*goal), c.ground_z + c.floor_altitude_m,
                              c.ground_z + c.ceiling_altitude_m, c.clearance_m + extra_m,
                              c.vertical_clearance_m + extra_m, c.level_step_m,
                              speed_mps, c.climb_mps, "astar", True, c.greed, c.min_leg_m)
        return [self.to_mission(*p) for p in found.points]

    def _gate(self, point: tuple[float, float, float], along_m: float) -> tuple[float, float, float]:
        """Where to be, over `point`, to come straight down onto it: the point itself when nothing is near enough.

        The lowest height in the point's own cell that is clear, by both clearances PLUS the run-on, of everything
        within reach (to the half metre above), and at least the shortest leg above the point: so that a drone
        arriving there on a descending leg and running on, down and along, is still clear. NoRouteError if that is
        above the ceiling.
        """
        c = self.cfg
        ix, iy = self.grid.cell_of(*self.to_map(*point)[:2])
        if not self.grid.inside(ix, iy):
            return point
        near = float(self.grid.grown(c.clearance_m + along_m)[ix, iy]) + c.vertical_clearance_m - c.ground_z
        if near <= point[2] + 1e-9:
            return point                                # nothing in reach stands as high as the point
        need = near + along_m
        altitude = max(math.ceil(need * 2.0) / 2.0, point[2] + c.min_leg_m)
        if altitude > c.ceiling_altitude_m:
            raise NoRouteError(f"({point[0]:.1f}, {point[1]:.1f}) cannot be come down onto from under the "
                               f"{c.ceiling_altitude_m:g} m ceiling: something within {c.clearance_m + along_m:.1f} m "
                               f"of it reaches {near - c.vertical_clearance_m:.1f} m")
        return (point[0], point[1], altitude)

    # ------------------------------------------------------------------ the mock

    def hit(self, position: Position) -> str | None:
        """For the mock: `OBSTACLE` when a NED position is inside something on the map -- no clearance, the thing itself."""
        mx, my, mz = self.frame.to_map(position.x, position.y, position.z)
        ix, iy = self.grid.cell_of(mx, my)
        if 0 <= ix < self.grid.shape[0] and 0 <= iy < self.grid.shape[1] and mz < self._top[ix][iy]:
            return OBSTACLE
        return None

    def as_json(self) -> dict[str, Any]:
        return {**self.cfg.as_json(), "town": self.town.name, "obstacles": len(self.town.obstacles()),
                **({"traffic_room": True} if self.traffic else {})}          # recorded only when kept (v25)
