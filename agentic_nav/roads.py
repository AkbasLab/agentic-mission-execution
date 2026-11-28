"""The town's roads as a network a ground vehicle can be routed on (2026-11-23).

    roads = RoadGraph.of(nav)                    # the exported road points, in the mission frame
    path, metres = roads.route((x0, y0), (x1, y1))

WHAT IT IS MADE FROM. The town's export (`carla_export.map_data`) keeps the LOCATIONS of the simulator's road
waypoints, about 2 m apart along every lane, and nothing of how they join. Joined to every other point within
`LINK_M` (2.5 m), Town10HD's 2,996 points make one connected network: the points along a lane are 1.9-2.3 m apart,
and neighbouring lanes are about 3.5 m apart, so a lane is joined along itself and at its junctions, not across to
the lane beside it.

WHAT IT IS NOT. Lanes have no direction here and there are no traffic rules: a route may use either side of a road.
It is the mock's road model, as the mock's drone is a point in straight lines. Routing is our own: the shortest path
over the joined points (Dijkstra's algorithm, E. W. Dijkstra, "A note on two problems in connexion with graphs",
Numerische Mathematik 1, 1959). No simulator driving agent or route planner is used (the study's clean-room rule).
"""

from __future__ import annotations

import heapq
import math
from typing import Any

__all__ = ["RoadGraph", "LINK_M", "NoRoadError"]

LINK_M = 2.5


class NoRoadError(Exception):
    """No road route between the two points."""


def spacing(points: list[tuple[float, float]], sample: int = 200) -> float:
    """The typical distance from a road point to its nearest neighbour: the median over an even sample."""
    import numpy as np
    pts = np.asarray(points, dtype=float)
    if len(pts) < 2:
        return 0.0
    idx = np.linspace(0, len(pts) - 1, min(sample, len(pts))).astype(int)
    d = np.sqrt(((pts[idx][:, None, :] - pts[None, :, :]) ** 2).sum(-1))
    d[np.arange(len(idx)), idx] = np.inf
    return float(np.median(d.min(1)))


class RoadGraph:
    def __init__(self, points: list[tuple[float, float]], link_m: float = LINK_M) -> None:
        if not points:
            raise ValueError("a road network needs road points")
        self.points = [(float(x), float(y)) for x, y in points]
        self.link_m = link_m
        self._cell: dict[tuple[int, int], list[int]] = {}
        for i, (x, y) in enumerate(self.points):
            self._cell.setdefault(self._key(x, y), []).append(i)
        self.edges: list[list[tuple[int, float]]] = [[] for _ in self.points]
        for i, (x, y) in enumerate(self.points):
            for j in self._near(x, y):
                if j > i:
                    d = math.dist(self.points[i], self.points[j])
                    if d <= link_m:
                        self.edges[i].append((j, d))
                        self.edges[j].append((i, d))
        self._paths: dict[tuple[int, int], tuple[list[int], float]] = {}

    @classmethod
    def of(cls, nav: Any, link_m: float | None = None) -> "RoadGraph":
        """The town's exported road points, in the mission frame (as `places.make_places` reads them). Joined within
        `link_m`; by default 1.25 times the points' typical spacing, and never under LINK_M -- Town10HD's 2.5 m, a
        made-up town's own (the tests' roads are 5 m apart)."""
        points = [tuple(nav.to_mission(p[0], p[1], 0.0)[:2]) for p in nav.town.roads]
        return cls(points, max(LINK_M, 1.25 * spacing(points)) if link_m is None else link_m)

    def _key(self, x: float, y: float) -> tuple[int, int]:
        return (math.floor(x / self.link_m), math.floor(y / self.link_m))

    def _near(self, x: float, y: float) -> list[int]:
        kx, ky = self._key(x, y)
        return [j for dx in (-1, 0, 1) for dy in (-1, 0, 1) for j in self._cell.get((kx + dx, ky + dy), [])]

    def nearest(self, xy: tuple[float, float]) -> int:
        """The road point nearest `xy` (searched outward, cell ring by ring)."""
        kx, ky = self._key(*xy)
        best, ring = None, 0
        while True:
            for dx in range(-ring, ring + 1):
                for dy in range(-ring, ring + 1):
                    if max(abs(dx), abs(dy)) != ring:
                        continue
                    for j in self._cell.get((kx + dx, ky + dy), []):
                        d = math.dist(xy, self.points[j])
                        if best is None or d < best[0]:
                            best = (d, j)
            # a point in a farther ring is at least (ring) cells away: stop once nothing nearer can be found
            if best is not None and best[0] <= ring * self.link_m:
                return best[1]
            ring += 1
            if ring > 10_000:
                raise NoRoadError("no road point at all")

    def _shortest(self, a: int, b: int) -> tuple[list[int], float]:
        if (a, b) in self._paths:
            return self._paths[(a, b)]
        dist, back, todo = {a: 0.0}, {}, [(0.0, a)]
        while todo:
            d, u = heapq.heappop(todo)
            if u == b:
                break
            if d > dist[u]:
                continue
            for v, w in self.edges[u]:
                nd = d + w
                if nd < dist.get(v, math.inf) - 1e-12:
                    dist[v], back[v] = nd, u
                    heapq.heappush(todo, (nd, v))
        if b not in dist:
            raise NoRoadError(f"no road joins point {a} to point {b}")
        path = [b]
        while path[-1] != a:
            path.append(back[path[-1]])
        path.reverse()
        self._paths[(a, b)] = (path, dist[b])
        return path, dist[b]

    def route(self, start: tuple[float, float], goal: tuple[float, float]) -> tuple[list[tuple[float, float]], float]:
        """(the points to drive through, from the road point nearest `start` to the one nearest `goal`; metres along
        them, counting the way onto the road from `start`). A vehicle already on the road is within centimetres."""
        a, b = self.nearest(start), self.nearest(goal)
        nodes, length = self._shortest(a, b)
        path = [self.points[i] for i in nodes]
        return path, length + math.dist(start, path[0])
