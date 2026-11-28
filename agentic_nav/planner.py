"""Shortest routes over the grid: A* and Dijkstra, the same search with and without a guess of what is left.

    r = find_route(grid, (8, 0), (120, -72), level_z=45.0)                  # A*
    r = find_route(grid, (8, 0), (120, -72), level_z=45.0, algorithm="dijkstra")
    r.points, r.length_m, r.cells_expanded, r.seconds

THE SEARCH. Cells are joined to their eight neighbours, a step across a corner
costing sqrt(2); a diagonal step is taken only when both cells beside it are
free, so no route squeezes between two obstacles that touch at a corner. Each
cell is settled in order of (cost so far + guess of the cost left). Dijkstra's
guess is zero. A*'s is the octile distance, the true cost on an empty grid:
it never overestimates, so both return a route of the same, shortest, length
on the grid, and A* settles fewer cells on the way. Ties are broken by cell
index, so the same question always gives the same route.

THE ROUTE FLOWN. A grid path turns only by 45 degrees. `smooth=True` (the
default) then pulls it taut: from each point it keeps the farthest later point
it can reach in a straight line over free cells. The result is shorter than
the grid path, never longer, and still clear, since the line is checked
against the same blocked cells (and, where it passes a corner, the cells
either side of it).

A LEVEL TO FLY AT. `best_route` asks for a route at each of several heights
and returns the cheapest, counting the climb to that height and the descent
from it: over a low building when the climb is short, round a tall one.

Points are x, y in the grid's own frame (the map's), in metres.
"""

from __future__ import annotations

import heapq
import math
import time
from dataclasses import dataclass

from .grid import HeightGrid

Point2 = tuple[float, float]
SQRT2 = math.sqrt(2.0)
ALGORITHMS = ("astar", "dijkstra")
_STEPS = ((1, 0, 1.0), (-1, 0, 1.0), (0, 1, 1.0), (0, -1, 1.0),
          (1, 1, SQRT2), (1, -1, SQRT2), (-1, 1, SQRT2), (-1, -1, SQRT2))


class NoRouteError(ValueError):
    """No route at this level keeps the clearances."""


@dataclass(frozen=True)
class Route:
    points: tuple[Point2, ...]
    length_m: float
    level_z: float
    algorithm: str
    cells_expanded: int
    seconds: float                  # wall time the search took; the one field that differs between identical calls
    cost_m: float = 0.0             # length plus climb and descent, when a level was chosen by `best_route`


def length(points) -> float:
    return sum(math.dist(a, b) for a, b in zip(points, points[1:]))


def line_clear(grid: HeightGrid, blocked, a: Point2, b: Point2) -> bool:
    """Whether the straight line from a to b stays over free cells of `blocked` (a 2-D array or nested lists)."""
    nx, ny = grid.shape
    steps = max(1, math.ceil(math.dist(a, b) / (grid.cell_m / 4.0)))
    previous = None
    for k in range(steps + 1):
        t = k / steps
        ix, iy = grid.cell_of(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        if not (0 <= ix < nx and 0 <= iy < ny) or blocked[ix][iy]:
            return False
        if previous is not None and ix != previous[0] and iy != previous[1]:
            if blocked[previous[0]][iy] or blocked[ix][previous[1]]:       # across a corner: both sides must be free
                return False
        previous = (ix, iy)
    return True


def route_clear(grid: HeightGrid, points, level_z: float, clearance_m: float = 2.0,
                vertical_clearance_m: float = 2.0) -> bool:
    """Whether flying `points` in straight legs at `level_z` keeps the clearances: the check a guardian makes."""
    blocked = grid.blocked(level_z, clearance_m, vertical_clearance_m).tolist()
    return all(line_clear(grid, blocked, a, b) for a, b in zip(points, points[1:])) if len(points) > 1 else (
        len(points) == 1 and line_clear(grid, blocked, points[0], points[0]))


def _search(blocked: list, nx: int, ny: int, start: tuple[int, int], goal: tuple[int, int],
            astar: bool) -> tuple[list[tuple[int, int]], int]:
    gx, gy = goal

    def guess(ix: int, iy: int) -> float:
        dx, dy = abs(ix - gx), abs(iy - gy)
        return (dx + dy) + (SQRT2 - 2.0) * min(dx, dy)

    s, g = start[0] * ny + start[1], gx * ny + gy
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
        ix, iy = divmod(i, ny)
        d = best[i]
        for dx, dy, cost in _STEPS:
            jx, jy = ix + dx, iy + dy
            if not (0 <= jx < nx and 0 <= jy < ny) or blocked[jx][jy]:
                continue
            if dx and dy and (blocked[jx][iy] or blocked[ix][jy]):
                continue
            j = jx * ny + jy
            nd = d + cost
            if j not in done and nd < best.get(j, math.inf):
                best[j] = nd
                previous[j] = i
                heapq.heappush(queue, (nd + guess(jx, jy) if astar else nd, j))
    if g not in done:
        return [], len(done)
    cells, i = [goal], g
    while i != s:
        i = previous[i]
        cells.append(divmod(i, ny))
    return cells[::-1], len(done)


def _corners(cells: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """The cells where the path starts, turns and ends."""
    if len(cells) < 3:
        return list(cells)
    out = [cells[0]]
    for p, c, q in zip(cells, cells[1:], cells[2:]):
        if (c[0] - p[0], c[1] - p[1]) != (q[0] - c[0], q[1] - c[1]):
            out.append(c)
    return out + [cells[-1]]


def _taut(grid: HeightGrid, blocked: list, points: list[Point2]) -> list[Point2]:
    out, i = [points[0]], 0
    while i < len(points) - 1:
        j = len(points) - 1
        while j > i + 1 and not line_clear(grid, blocked, points[i], points[j]):
            j -= 1
        out.append(points[j])
        i = j
    return out


def find_route(grid: HeightGrid, start: Point2, goal: Point2, level_z: float, clearance_m: float = 2.0,
               vertical_clearance_m: float = 2.0, algorithm: str = "astar", smooth: bool = True) -> Route:
    """The shortest route from `start` to `goal` flying level at `level_z`, keeping the clearances."""
    if algorithm not in ALGORITHMS:
        raise ValueError(f"algorithm {algorithm!r}; one of {ALGORITHMS}")
    began = time.perf_counter()
    blocked = grid.blocked(level_z, clearance_m, vertical_clearance_m).tolist()
    nx, ny = grid.shape
    ends = {}
    for name, p in (("start", start), ("goal", goal)):
        cell = grid.cell_of(*p)
        if not grid.inside(*cell):
            raise NoRouteError(f"the {name} {p} is outside the map")
        if blocked[cell[0]][cell[1]]:
            raise NoRouteError(f"the {name} {p} is within the clearances of an obstacle at level {level_z}")
        ends[name] = cell
    cells, expanded = _search(blocked, nx, ny, ends["start"], ends["goal"], algorithm == "astar")
    if not cells:
        raise NoRouteError(f"no route from {start} to {goal} keeps the clearances at level {level_z}")
    if ends["start"] == ends["goal"]:
        points = [tuple(start), tuple(goal)]
    else:
        middle = [grid.centre(*c) for c in (_corners(cells) if smooth else cells)]
        points = [tuple(start)] + middle + [tuple(goal)]
        if smooth:
            points = _taut(grid, blocked, points)
    return Route(tuple(points), length(points), float(level_z), algorithm, expanded, time.perf_counter() - began)


def best_route(grid: HeightGrid, start: Point2, goal: Point2, levels, start_z: float, goal_z: float,
               clearance_m: float = 2.0, vertical_clearance_m: float = 2.0, algorithm: str = "astar") -> Route:
    """The cheapest route over the given `levels`: its length, plus the climb from `start_z` and the way to `goal_z`.

    Of two levels that cost the same, the one given first wins.
    """
    found, why = None, []
    for level in levels:
        try:
            r = find_route(grid, start, goal, level, clearance_m, vertical_clearance_m, algorithm)
        except NoRouteError as exc:
            why.append(str(exc))
            continue
        cost = r.length_m + abs(level - start_z) + abs(level - goal_z)
        if found is None or cost < found.cost_m:
            found = Route(r.points, r.length_m, r.level_z, r.algorithm, r.cells_expanded, r.seconds, cost)
    if found is None:
        raise NoRouteError("no route at any level: " + "; ".join(why) if why else "no level was given")
    return found
