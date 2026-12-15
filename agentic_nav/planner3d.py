"""Routes at any height: over what is low, round what is tall, on a slant where a slant is quicker.

    r = find_route_3d(grid, (8, 0, 0.0), (120, -72, 0.0), floor_z=5.0, ceiling_z=60.0)
    r.points        # ((x, y, z), ...): straight legs, each free to climb or descend along its length
    r.time_s, r.length_m, r.climb_m, r.cells_expanded, r.seconds

`planner.find_route` flies level at a height it is given. This one is given
none: it chooses the height at every step, and changes it whenever that is
quicker. Same grid, same clearances, same frame (x, y, z in the map's metres,
z UP).

WHAT MAY BE FLOWN. A point is flyable when it is above everything in its cell
by the vertical clearance -- the grid's obstacles, already grown sideways by
the horizontal clearance, are solid from their tops to the ground -- and at
or above `floor_z`, the lowest a drone may cruise. Below the floor only within
one cell of the start or of the goal: that is the take-off and the landing.
Nothing above `ceiling_z`.

WHAT QUICKER MEANS. A leg takes the longer of two times: its length at
`speed_mps`, and its height change at `climb_mps`. So a drone that can climb
as fast as it flies (the default, until the speed tests measure it) takes the
shortest path in three dimensions; one that climbs slowly is sent round a
building a faster climber would cross. A slant costs no more than the level
leg beneath it until it is steeper than the climb rate allows -- which is why
the routes rise and fall on the way rather than going up, along, and down. A
thousandth of a second per metre is added so that of two routes as quick, the
shorter is taken.

THE SEARCH is the level planner's, a dimension up: cells stacked in levels
`level_step_m` apart from the floor to the ceiling, each joined to its 26
neighbours, a step taken only if every column it passes is clear at the lower
of its two heights; A* guesses the time left by the time of the straight leg
(never an overestimate, the measure being a norm), Dijkstra guesses nothing.
The path found is then pulled taut against the same rule, which is what turns
its staircase of 45-degree steps into slants.

Dijkstra in three dimensions settles most of the volume and is slow on a
whole town; it is here for the comparison, not for flying.

SPEED (freeze v26, 2026-11-29). Live, a drone plans from wherever it is, so
nothing can be planned ahead: each search must be quick itself. The tables a
search reads (the lowest flyable height and level of every cell) are built
once per grid and its clearances, not once per search; and where Numba is
installed the search and the line test run compiled, with the SAME steps, the
same order of exploring and the same arithmetic, so every route is the one the
plain code finds (checked route by route in the tests). Without Numba, or with
AUV_PLAIN_PLANNER=1, the plain code runs.
"""

from __future__ import annotations

import heapq
import math
import os
import threading
import time
from dataclasses import dataclass

import numpy as np

try:                                               # the compiled search (v26): the same search, as machine code
    import numba
except ImportError:                                # not installed (Vega): the plain search below, the same routes
    numba = None

from .grid import HeightGrid
from .planner import ALGORITHMS, NoRouteError

Point3 = tuple[float, float, float]
TIE_S_PER_M = 1e-3


@dataclass(frozen=True)
class Route3:
    points: tuple[Point3, ...]
    time_s: float                   # by the speed model, without the tie-break
    length_m: float
    climb_m: float                  # every metre gone up, added
    algorithm: str
    cells_expanded: int
    seconds: float                  # wall time the search took


def leg_time(a: Point3, b: Point3, speed_mps: float, climb_mps: float) -> float:
    """Seconds for the straight leg a -> b: its length at `speed_mps`, or its height change at `climb_mps`, if longer."""
    return max(math.dist(a, b) / speed_mps, abs(b[2] - a[2]) / climb_mps)


def route_time(points, speed_mps: float, climb_mps: float) -> float:
    return sum(leg_time(a, b, speed_mps, climb_mps) for a, b in zip(points, points[1:]))


_TABLES: dict[tuple, tuple] = {}
_TABLES_LOCK = threading.Lock()
COMPILED = numba is not None and os.environ.get("AUV_PLAIN_PLANNER") != "1"


def _tables(grid: HeightGrid, floor_z: float, ceiling_z: float, clearance_m: float, vertical_clearance_m: float,
            level_step_m: float, nk: int) -> tuple:
    """The lowest flyable z of every cell (a list for the plain code, an array for the compiled), and the lowest
    flyable level of every cell (capped at `nk`): built once per grid and clearances (v26). Each is exactly what
    the per-search code computed: `grown + vertical clearance`, and `lowest()` cell by cell."""
    key = (id(grid), floor_z, ceiling_z, clearance_m, vertical_clearance_m, level_step_m)
    with _TABLES_LOCK:
        found = _TABLES.get(key)
        if found is not None and found[0] is grid:
            return found[1:]
        need = (grid.grown(clearance_m) + vertical_clearance_m).tolist()
        low = [[min(0 if v <= floor_z else int(math.ceil((v - floor_z) / level_step_m - 1e-9)), nk) for v in row]
               for row in need]
        found = (grid, need, np.array(need, dtype=np.float64), low, np.array(low, dtype=np.int64))
        _TABLES[key] = found
        return found[1:]


class _Space:
    """The flyable volume, as the search and the line test both read it."""

    def __init__(self, grid: HeightGrid, start: Point3, goal: Point3, floor_z: float, ceiling_z: float,
                 clearance_m: float, vertical_clearance_m: float, level_step_m: float) -> None:
        if ceiling_z < floor_z:
            raise ValueError("the ceiling is below the floor")
        if level_step_m <= 0:
            raise ValueError("levels must be some distance apart")
        self.grid, self.start, self.goal = grid, start, goal
        self.floor_z, self.ceiling_z, self.step = floor_z, ceiling_z, level_step_m
        self.nx, self.ny = grid.shape
        self.nk = int(math.floor((ceiling_z - floor_z) / level_step_m + 1e-9)) + 1
        # the lowest flyable z in each cell, and its lowest flyable level: built once per grid (v26)
        self.need, self.need_array, self.low, self.low_array = _tables(
            grid, floor_z, ceiling_z, clearance_m, vertical_clearance_m, level_step_m, self.nk)
        self.near = grid.cell_m                                                    # below the floor only this close to an end

    def level(self, k: int) -> float:
        return self.floor_z + k * self.step

    def lowest(self, ix: int, iy: int) -> int:
        """The lowest level flyable in a cell; `nk` or more when none is."""
        need = self.need[ix][iy]
        return 0 if need <= self.floor_z else int(math.ceil((need - self.floor_z) / self.step - 1e-9))

    def flyable(self, x: float, y: float, z: float) -> bool:
        ix, iy = self.grid.cell_of(x, y)
        if not (0 <= ix < self.nx and 0 <= iy < self.ny) or z < self.need[ix][iy] - 1e-9 or z > self.ceiling_z + 1e-9:
            return False
        return (z >= self.floor_z - 1e-9 or math.hypot(x - self.start[0], y - self.start[1]) <= self.near
                or math.hypot(x - self.goal[0], y - self.goal[1]) <= self.near)

    def line_clear(self, a: Point3, b: Point3) -> bool:
        steps = max(1, math.ceil(math.dist(a, b) / (min(self.grid.cell_m, self.step) / 4.0)))
        if COMPILED:
            g = self.grid
            return bool(_line_clear_nb(self.need_array, float(g.x_min), float(g.y_min), float(g.cell_m), self.nx,
                                       self.ny, float(self.floor_z), float(self.ceiling_z), float(self.near),
                                       float(self.start[0]), float(self.start[1]), float(self.goal[0]),
                                       float(self.goal[1]), float(a[0]), float(a[1]), float(a[2]), float(b[0]),
                                       float(b[1]), float(b[2]), steps))
        previous = None
        for i in range(steps + 1):
            t = i / steps
            x, y, z = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t
            if not self.flyable(x, y, z):
                return False
            cell = self.grid.cell_of(x, y)
            if previous is not None and cell[0] != previous[0] and cell[1] != previous[1]:
                if z < self.need[previous[0]][cell[1]] - 1e-9 or z < self.need[cell[0]][previous[1]] - 1e-9:
                    return False                                   # across a corner: clear of both sides
            previous = cell
        return True


def route_clear_3d(grid: HeightGrid, points, floor_z: float, ceiling_z: float, clearance_m: float = 2.0,
                   vertical_clearance_m: float = 2.0) -> bool:
    """Whether flying `points` in straight legs keeps the clearances, the floor and the ceiling: a guardian's check."""
    points = [tuple(p) for p in points]
    if not points:
        return False
    space = _Space(grid, points[0], points[-1], floor_z, ceiling_z, clearance_m, vertical_clearance_m, 1.0)
    return all(space.line_clear(a, b) for a, b in zip(points, points[1:])) if len(points) > 1 else space.flyable(*points[0])


def _search(space: _Space, start: tuple[int, int, int], goal: tuple[int, int, int], speed: float, climb: float,
            astar: bool, greed: float = 1.0) -> tuple[list[tuple[int, int, int]], int]:
    nx, ny, nk, cell, dz = space.nx, space.ny, space.nk, space.grid.cell_m, space.step
    low = space.low                                    # the table, built once per grid (v26)
    moves = []
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for dk in (-1, 0, 1):
                if dx or dy or dk:
                    d = math.sqrt((dx * cell) ** 2 + (dy * cell) ** 2 + (dk * dz) ** 2)
                    moves.append((dx, dy, dk, max(d / speed, abs(dk) * dz / climb) + TIE_S_PER_M * d))
    gx, gy, gk = goal
    if COMPILED:
        return _search_compiled(space, start, goal, moves, speed, climb, astar, greed)

    def guess(ix: int, iy: int, k: int) -> float:
        d = math.sqrt(((ix - gx) * cell) ** 2 + ((iy - gy) * cell) ** 2 + ((k - gk) * dz) ** 2)
        return greed * (max(d / speed, abs(k - gk) * dz / climb) + TIE_S_PER_M * d)

    def index(ix: int, iy: int, k: int) -> int:
        return (ix * ny + iy) * nk + k

    s, g = index(*start), index(*goal)
    best = {s: 0.0}
    previous: dict[int, int] = {}
    done = set()
    queue = [(guess(*start) if astar else 0.0, s)]
    while queue:
        _, i = heapq.heappop(queue)
        if i in done:
            continue
        done.add(i)
        if i == g:
            break
        column, k = divmod(i, nk)
        ix, iy = divmod(column, ny)
        d = best[i]
        here = low[ix][iy]
        for dx, dy, dk, cost in moves:
            jx, jy, jk = ix + dx, iy + dy, k + dk
            if not (0 <= jx < nx and 0 <= jy < ny and 0 <= jk < nk):
                continue
            lower = jk if dk < 0 else k
            if lower < here or lower < low[jx][jy] or jk < low[jx][jy]:
                continue
            if dx and dy and (lower < low[jx][iy] or lower < low[ix][jy]):
                continue
            j = (jx * ny + jy) * nk + jk
            nd = d + cost
            if j not in done and nd < best.get(j, math.inf):
                best[j] = nd
                previous[j] = i
                heapq.heappush(queue, (nd + guess(jx, jy, jk) if astar else nd, j))
    if g not in done:
        return [], len(done)
    cells, i = [goal], g
    while i != s:
        i = previous[i]
        column, k = divmod(i, nk)
        cells.append((*divmod(column, ny), k))
    return cells[::-1], len(done)


# ---------------------------------------------------------------- the compiled search and line test (v26)
# Each is the plain code above, line for line: the same moves in the same order, the same guess, the same queue of
# (time, cell) pairs, the same tests and tolerances. Where the plain search keeps `best`, `previous` and `done` in a
# dict and a set, these keep them in arrays, valid where `seen`/`settled` hold this search's number: a drone's
# arrays are made once and reused (one set per thread: drones plan side by side).
_WORK = threading.local()

if numba is not None:
    @numba.njit(cache=True)
    def _search_nb(low, nx, ny, nk, moves, sx, sy, sk, gx, gy, gk, cell, dz, speed, climb, astar, greed, tie,
                   best, prev, seen, settled, stamp):
        s = (sx * ny + sy) * nk + sk
        g = (gx * ny + gy) * nk + gk

        def guess(ix, iy, k):
            d = math.sqrt(((ix - gx) * cell) ** 2 + ((iy - gy) * cell) ** 2 + ((k - gk) * dz) ** 2)
            return greed * (max(d / speed, abs(k - gk) * dz / climb) + tie * d)

        best[s] = 0.0
        seen[s] = stamp
        queue = [(guess(sx, sy, sk) if astar else 0.0, s)]
        expanded = 0
        while len(queue) > 0:
            _, i = heapq.heappop(queue)
            if settled[i] == stamp:
                continue
            settled[i] = stamp
            expanded += 1
            if i == g:
                break
            column = i // nk
            k = i - column * nk
            ix = column // ny
            iy = column - ix * ny
            d = best[i]
            here = low[ix, iy]
            for m in range(moves.shape[0]):
                dx, dy, dk, cost = int(moves[m, 0]), int(moves[m, 1]), int(moves[m, 2]), moves[m, 3]
                jx, jy, jk = ix + dx, iy + dy, k + dk
                if not (0 <= jx < nx and 0 <= jy < ny and 0 <= jk < nk):
                    continue
                lower = jk if dk < 0 else k
                if lower < here or lower < low[jx, jy] or jk < low[jx, jy]:
                    continue
                if dx != 0 and dy != 0 and (lower < low[jx, iy] or lower < low[ix, jy]):
                    continue
                j = (jx * ny + jy) * nk + jk
                nd = d + cost
                if settled[j] != stamp and (seen[j] != stamp or nd < best[j]):
                    best[j] = nd
                    seen[j] = stamp
                    prev[j] = i
                    heapq.heappush(queue, ((nd + guess(jx, jy, jk)) if astar else nd, j))
        return settled[g] == stamp, expanded

    @numba.njit(cache=True)
    def _line_clear_nb(need, x_min, y_min, cell, nx, ny, floor_z, ceiling_z, near, sx, sy, gx, gy,
                       ax, ay, az, bx, by, bz, steps):
        px, py, first = 0, 0, True
        for i in range(steps + 1):
            t = i / steps
            x, y, z = ax + (bx - ax) * t, ay + (by - ay) * t, az + (bz - az) * t
            ix, iy = math.floor((x - x_min) / cell), math.floor((y - y_min) / cell)
            if not (0 <= ix < nx and 0 <= iy < ny) or z < need[ix, iy] - 1e-9 or z > ceiling_z + 1e-9:
                return False
            if not (z >= floor_z - 1e-9 or math.hypot(x - sx, y - sy) <= near or math.hypot(x - gx, y - gy) <= near):
                return False
            if not first and ix != px and iy != py:
                if z < need[px, iy] - 1e-9 or z < need[ix, py] - 1e-9:
                    return False                               # across a corner: clear of both sides
            px, py, first = ix, iy, False
        return True


def _search_compiled(space: _Space, start: tuple[int, int, int], goal: tuple[int, int, int], moves: list,
                     speed: float, climb: float, astar: bool, greed: float) -> tuple[list[tuple[int, int, int]], int]:
    nx, ny, nk = space.nx, space.ny, space.nk
    n = nx * ny * nk
    work = getattr(_WORK, "arrays", None)
    if work is None or work[0].shape[0] < n:
        work = (np.empty(n, np.float64), np.empty(n, np.int64), np.zeros(n, np.int64), np.zeros(n, np.int64), [0])
        _WORK.arrays = work
    best, prev, seen, settled, counter = work
    counter[0] += 1
    found, expanded = _search_nb(space.low_array, nx, ny, nk, np.array(moves, dtype=np.float64), *start, *goal,
                                 float(space.grid.cell_m), float(space.step), float(speed), float(climb), bool(astar),
                                 float(greed), float(TIE_S_PER_M), best, prev, seen, settled, counter[0])
    if not found:
        return [], int(expanded)
    s = (start[0] * ny + start[1]) * nk + start[2]
    i = (goal[0] * ny + goal[1]) * nk + goal[2]
    cells = [goal]
    while i != s:
        i = int(prev[i])
        column, k = divmod(i, nk)
        cells.append((*divmod(column, ny), k))
    return cells[::-1], int(expanded)


def _corners(cells: list) -> list:
    if len(cells) < 3:
        return list(cells)
    out = [cells[0]]
    for p, c, q in zip(cells, cells[1:], cells[2:]):
        if tuple(c[i] - p[i] for i in range(3)) != tuple(q[i] - c[i] for i in range(3)):
            out.append(c)
    return out + [cells[-1]]


def _taut(space: _Space, points: list[Point3]) -> list[Point3]:
    out, i = [points[0]], 0
    while i < len(points) - 1:
        j = len(points) - 1
        while j > i + 1 and not space.line_clear(points[i], points[j]):
            j -= 1
        out.append(points[j])
        i = j
    return out


def _no_short_legs(space: _Space, points: list[Point3], min_leg_m: float) -> list[Point3]:
    """`points` with no leg shorter than `min_leg_m`, wherever that can be had without touching the start or the goal.

    WHY (the first live flight, 2026-11-11, `nav-flight-airsim-20261111-212635-live1`): the route ended one level
    above its goal and came down to it in a last leg 1 m long. CarlaAir flew the seven legs before it and did not
    move on that one; the drone was judged 1.43 m from its target and the flight stopped there, 285 m in. A leg
    shorter than the arrival tolerance is not a leg a simulator can be relied on to fly.

    A short leg's middle point is dropped when the leg either side of it can be flown straight through. Failing
    that, for a short leg at the very start or end: the turn is made earlier (or later) along the neighbouring
    leg, far enough for the leg to be long (`_back_along`); or the leg is replaced by one straight up from the
    start, or straight down onto the goal, `min_leg_m` long. Each is taken only if the legs it makes are clear by
    the same test as every other. What none of these mends is left as it is, still clear.
    """
    if min_leg_m <= 0 or len(points) < 3:
        return points
    pts = list(points)
    i = 0
    while i < len(pts) - 1:
        a, b = pts[i], pts[i + 1]
        if math.dist(a, b) >= min_leg_m:
            i += 1
            continue
        last = len(pts) - 1
        if i + 1 < last and space.line_clear(a, pts[i + 2]):
            del pts[i + 1]
            continue
        if i > 0 and space.line_clear(pts[i - 1], b):
            del pts[i]
            i -= 1
            continue
        if i + 1 == last and i > 0:                                     # a short last leg, into the goal
            lifted = (b[0], b[1], b[2] + min_leg_m)
            earlier = _back_along(space, b, a, pts[i - 1], min_leg_m)
            if earlier is not None:
                pts[i] = earlier
            elif lifted[2] <= space.ceiling_z and space.line_clear(pts[i - 1], lifted) and space.line_clear(lifted, b):
                pts[i] = lifted
        elif i == 0 and i + 1 < last:                                   # a short first leg, out of the start
            lifted = (a[0], a[1], a[2] + min_leg_m)
            later = _back_along(space, a, b, pts[i + 2], min_leg_m)
            if later is not None:
                pts[i + 1] = later
            elif lifted[2] <= space.ceiling_z and space.line_clear(a, lifted) and space.line_clear(lifted, pts[i + 2]):
                pts[i + 1] = lifted
        i += 1
    return pts


def _back_along(space: _Space, end: Point3, corner: Point3, beyond: Point3, min_leg_m: float) -> Point3 | None:
    """A point on the leg corner -> beyond to turn at instead of `corner`, so that the leg to `end` is long enough.

    The nearest such point to `corner` from which `end` is at least `min_leg_m` away and can be flown to straight,
    leaving at least `min_leg_m` of the leg it is on; None if there is none.
    """
    span = math.dist(corner, beyond)
    step = space.grid.cell_m / 2.0
    for k in range(1, int(span / step) + 1):
        if span - k * step < min_leg_m:
            return None
        t = k * step / span
        p = tuple(corner[j] + (beyond[j] - corner[j]) * t for j in range(3))
        if math.dist(p, end) >= min_leg_m and space.line_clear(p, end):
            return p
    return None


def find_route_3d(grid: HeightGrid, start: Point3, goal: Point3, floor_z: float, ceiling_z: float,
                  clearance_m: float = 2.0, vertical_clearance_m: float = 2.0, level_step_m: float = 2.0,
                  speed_mps: float = 5.0, climb_mps: float | None = None, algorithm: str = "astar",
                  smooth: bool = True, greed: float = 1.0, min_leg_m: float = 0.0) -> Route3:
    """The quickest route from `start` to `goal`, each x, y, z, at whatever heights between the floor and the ceiling.

    `min_leg_m` above 0 leaves no leg shorter than that where it can be helped (`_no_short_legs`): for routes a
    simulator is to fly. 0, the default, is the route as searched and pulled taut.

    `greed` above 1 trusts A*'s guess that much more than it should: far fewer cells are settled, and the route
    found is at worst `greed` times as slow as the quickest on the grid (before it is pulled taut, which usually
    takes most of that back). 1 is exact. It does nothing to Dijkstra.
    """
    if algorithm not in ALGORITHMS:
        raise ValueError(f"algorithm {algorithm!r}; one of {ALGORITHMS}")
    if speed_mps <= 0 or (climb_mps is not None and climb_mps <= 0):
        raise ValueError("speeds must be positive")
    if greed < 1.0:
        raise ValueError("greed below 1 only makes the search slower")
    climb = speed_mps if climb_mps is None else climb_mps
    began = time.perf_counter()
    start, goal = tuple(float(v) for v in start), tuple(float(v) for v in goal)
    space = _Space(grid, start, goal, floor_z, ceiling_z, clearance_m, vertical_clearance_m, level_step_m)
    ends = {}
    for name, p in (("start", start), ("goal", goal)):
        ix, iy = grid.cell_of(p[0], p[1])
        if not grid.inside(ix, iy):
            raise NoRouteError(f"the {name} {p} is outside the map")
        if p[2] > ceiling_z + 1e-9:
            raise NoRouteError(f"the {name} {p} is above the ceiling ({ceiling_z:g} m)")
        if p[2] < space.need[ix][iy] - 1e-9:
            raise NoRouteError(f"the {name} {p} is within the clearances of an obstacle reaching "
                               f"{space.need[ix][iy] - vertical_clearance_m:.1f} m")
        k = max(space.lowest(ix, iy), int(math.ceil((p[2] - floor_z) / level_step_m - 1e-9)), 0)
        if k == space.nk and space.lowest(ix, iy) < space.nk:
            # Above the top level but under the ceiling, and the top level is flyable here: the route goes straight
            # down to it (or up from it, for the goal) in this column, which is clear from the top level up. Rounding
            # up refused every route from there (pursuit-31, 2026-12-14: a follow leg left Drone1 at 39.4 m, between
            # Town10HD's top level of 39 m and its 40 m ceiling, and it could not come home for the last 230 s).
            k = space.nk - 1
        if k >= space.nk:
            raise NoRouteError(f"nothing between the floor and the ceiling is flyable over the {name} {p}")
        ends[name] = (ix, iy, k)
    cells, expanded = _search(space, ends["start"], ends["goal"], speed_mps, climb, algorithm == "astar", greed)
    if not cells:
        raise NoRouteError(f"no route from {start} to {goal} keeps the clearances between {floor_z:g} m and {ceiling_z:g} m")

    def point(c: tuple[int, int, int], end: Point3 | None = None) -> Point3:
        x, y = (end[0], end[1]) if end is not None else grid.centre(c[0], c[1])
        return (x, y, space.level(c[2]))

    kept = _corners(cells) if smooth else cells
    middle = [point(c) for c in kept[1:-1]]
    points = [start, point(cells[0], start)] + middle + [point(cells[-1], goal), goal]
    points = [p for i, p in enumerate(points) if i == 0 or p != points[i - 1]]
    if smooth and len(points) > 2:
        points = _no_short_legs(space, _taut(space, points), min_leg_m)
    if len(points) == 1:
        points = [start, goal]
    climbed = sum(max(0.0, b[2] - a[2]) for a, b in zip(points, points[1:]))
    return Route3(tuple(points), route_time(points, speed_mps, climb), sum(math.dist(a, b) for a, b in zip(points, points[1:])),
                  climbed, algorithm, expanded, time.perf_counter() - began)
