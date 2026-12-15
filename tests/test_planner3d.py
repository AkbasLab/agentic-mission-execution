#!/usr/bin/env python3
"""Tests for routes at any height: over what is low, round what is tall, on a slant where that is quicker.

    python -m unittest discover -s tests -p test_planner3d.py

WHY THESE EXIST
---------------
A route flown at one height wastes the map: a drone held at 10 m goes round a
12 m shed it could cross with a short climb. The planner here chooses the
height along the way. What must hold is what held for the level planner,
one dimension up -- every point of a finished route either clear of each box
sideways or above it by the vertical clearance, measured against the BOXES,
not the grid -- and what is new: it never cruises below the floor except to
take off and land, never goes above the ceiling, takes the crossing when the
crossing is quicker and the way round when the drone climbs slowly, and A*
and Dijkstra agree on how quick the quickest route is.
"""

import math
import os
import random
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav.grid import HeightGrid  # noqa: E402
from agentic_nav.planner import NoRouteError, find_route  # noqa: E402
from agentic_nav.planner3d import find_route_3d, leg_time, route_clear_3d, route_time  # noqa: E402
from agentic_nav.static_map import Box  # noqa: E402

BOUNDS = (0.0, 0.0, 100.0, 100.0)
CELL = 2.0


def box(cx, cy, hx, hy, top, yaw=0.0):
    return Box("Buildings", "b", (cx, cy, top / 2.0), (hx, hy, top / 2.0), (0.0, yaw, 0.0))


def grid_of(boxes):
    return HeightGrid.from_boxes(boxes, BOUNDS, CELL)


def along(route, step=0.2):
    for a, b in zip(route.points, route.points[1:]):
        n = max(1, math.ceil(math.dist(a, b) / step))
        for k in range(n + 1):
            yield tuple(a[i] + (b[i] - a[i]) * k / n for i in range(3))


def breaches(route, boxes, clearance=2.0, vertical=2.0):
    """Points along the route nearer a box than the clearance sideways AND not above it by the vertical clearance."""
    return [(p, b.name) for p in along(route) for b in boxes
            if b.distance(p[0], p[1]) < clearance - 1e-6 and p[2] < b.top + vertical - 1e-6]


class SpeedModelTests(unittest.TestCase):
    def test_a_leg_takes_the_longer_of_flying_it_and_climbing_it(self):
        self.assertAlmostEqual(leg_time((0, 0, 0), (30, 40, 0), 5.0, 2.0), 10.0)           # 50 m level
        self.assertAlmostEqual(leg_time((0, 0, 0), (0, 0, 10), 5.0, 2.0), 5.0)             # straight up at 2 m/s
        self.assertAlmostEqual(leg_time((0, 0, 0), (40, 0, 30), 5.0, 2.0), 15.0)           # 50 m long, but 30 m of climb
        self.assertAlmostEqual(leg_time((0, 0, 0), (40, 0, 30), 5.0, 5.0), 10.0)
        self.assertAlmostEqual(leg_time((0, 0, 30), (40, 0, 0), 5.0, 2.0), 15.0)           # down as up
        self.assertAlmostEqual(route_time([(0, 0, 0), (0, 0, 10), (50, 0, 10)], 5.0, 2.0), 15.0)


class Route3Tests(unittest.TestCase):
    def test_open_ground_up_across_and_down(self):
        r = find_route_3d(grid_of([]), (10, 10, 0), (90, 10, 0), floor_z=6.0, ceiling_z=40.0)
        self.assertEqual(r.points[0], (10.0, 10.0, 0.0))
        self.assertEqual(r.points[-1], (90.0, 10.0, 0.0))
        for x, y, z in along(r):
            if min(math.hypot(x - 10, y - 10), math.hypot(x - 90, y - 10)) > CELL:
                self.assertGreaterEqual(z, 6.0 - 1e-6)                 # below the floor only to take off and land
            self.assertLessEqual(z, 40.0 + 1e-6)
        self.assertAlmostEqual(max(p[2] for p in r.points), 6.0)       # no higher than it has to
        self.assertLess(r.length_m, 80.0 + 2 * 6.0 + 2.0)
        self.assertAlmostEqual(r.climb_m, 6.0)
        self.assertAlmostEqual(r.time_s, route_time(r.points, 5.0, 5.0))

    def test_over_the_low_building_on_a_slant(self):
        boxes = [box(50, 50, 6, 35, top=12.0)]                         # a long shed across the way, 12 m high
        grid = grid_of(boxes)
        r = find_route_3d(grid, (20, 50, 6), (80, 50, 6), floor_z=6.0, ceiling_z=40.0)
        self.assertEqual(breaches(r, boxes), [])
        self.assertGreaterEqual(max(p[2] for p in r.points), 14.0)     # over it, by the vertical clearance
        level = find_route(grid, (20, 50), (80, 50), 6.0)              # held at 6 m it must go round the end
        self.assertLess(r.length_m, level.length_m - 20.0)
        slants = [(a, b) for a, b in zip(r.points, r.points[1:])
                  if abs(b[2] - a[2]) > 1.0 and math.hypot(b[0] - a[0], b[1] - a[1]) > 5.0]
        self.assertGreaterEqual(len(slants), 2)                        # it rises and falls on the way, not up-along-down
        self.assertTrue(route_clear_3d(grid, r.points, 6.0, 40.0))
        self.assertFalse(route_clear_3d(grid, [(20, 50, 6), (80, 50, 6)], 6.0, 40.0))
        self.assertFalse(route_clear_3d(grid, [(20, 50, 20), (80, 50, 20)], 6.0, 15.0))     # above the ceiling

    def test_round_the_tall_building_under_the_ceiling(self):
        boxes = [box(50, 50, 6, 20, top=100.0)]
        r = find_route_3d(grid_of(boxes), (20, 50, 6), (80, 50, 6), floor_z=6.0, ceiling_z=40.0)
        self.assertEqual(breaches(r, boxes), [])
        self.assertLessEqual(max(p[2] for p in r.points), 40.0)
        self.assertGreater(max(abs(p[1] - 50) for p in r.points), 20.0)     # round an end of it

    def test_a_slow_climber_goes_round_what_a_fast_one_crosses(self):
        boxes = [box(50, 50, 4, 14, top=20.0)]
        grid = grid_of(boxes)
        fast = find_route_3d(grid, (30, 50, 6), (70, 50, 6), 6.0, 40.0, speed_mps=5.0, climb_mps=5.0)
        slow = find_route_3d(grid, (30, 50, 6), (70, 50, 6), 6.0, 40.0, speed_mps=5.0, climb_mps=0.5)
        self.assertGreaterEqual(max(p[2] for p in fast.points), 22.0)       # over
        self.assertLess(max(p[2] for p in slow.points), 22.0)               # round: 16 m of climb would take 32 s
        self.assertGreater(max(abs(p[1] - 50) for p in slow.points), 14.0)
        self.assertEqual(breaches(slow, boxes), [])
        self.assertLess(slow.time_s, route_time(fast.points, 5.0, 0.5))     # and it IS quicker for the slow one

    def test_many_towns_every_route_clear_in_three_dimensions_and_both_algorithms_as_quick(self):
        rng = random.Random(11)
        flown = 0
        for town in range(10):
            boxes = [box(rng.uniform(10, 90), rng.uniform(10, 90), rng.uniform(2, 9), rng.uniform(2, 9),
                         top=rng.choice((8.0, 18.0, 30.0, 70.0)), yaw=rng.uniform(0, 180)) for _ in range(10)]
            grid = grid_of(boxes)
            for _ in range(5):
                # At cell centres and on levels, so that the route flown is exactly the path searched and the two
                # algorithms' times can be held to each other.
                start = (rng.randrange(1, 49) * 2 + 1.0, rng.randrange(1, 49) * 2 + 1.0, rng.choice((0.0, 6.0, 20.0)))
                goal = (rng.randrange(1, 49) * 2 + 1.0, rng.randrange(1, 49) * 2 + 1.0, rng.choice((0.0, 6.0, 20.0)))
                kw = dict(floor_z=6.0, ceiling_z=40.0, speed_mps=5.0, climb_mps=2.0)
                try:
                    a = find_route_3d(grid, start, goal, **kw)
                except NoRouteError:
                    with self.assertRaises(NoRouteError):
                        find_route_3d(grid, start, goal, algorithm="dijkstra", **kw)
                    continue
                flown += 1
                self.assertEqual(breaches(a, boxes), [], (town, start, goal))
                self.assertTrue(all(p[2] <= 40.0 + 1e-6 for p in a.points))
                self.assertEqual(a.points, find_route_3d(grid, start, goal, **kw).points)      # the same again
                raw_a = find_route_3d(grid, start, goal, smooth=False, **kw)
                raw_d = find_route_3d(grid, start, goal, smooth=False, algorithm="dijkstra", **kw)
                self.assertEqual(breaches(raw_d, boxes), [])
                tie = 1e-3 * (raw_a.length_m + raw_d.length_m)                                # the tie-break's slack
                self.assertAlmostEqual(raw_a.time_s, raw_d.time_s, delta=tie)                  # as quick as each other
                self.assertLessEqual(raw_a.cells_expanded, raw_d.cells_expanded)
                self.assertLessEqual(a.time_s, raw_a.time_s + 1e-6)                            # taut is never slower
                greedy = find_route_3d(grid, start, goal, smooth=False, greed=1.5, **kw)
                self.assertEqual(breaches(greedy, boxes), [])
                self.assertLessEqual(greedy.time_s, 1.5 * raw_d.time_s + tie)                  # greed's promise
                self.assertLessEqual(greedy.cells_expanded, raw_a.cells_expanded)
                self.assertGreaterEqual(a.time_s, leg_time(start, goal, 5.0, 2.0) - 1e-6)
        self.assertGreaterEqual(flown, 12)                     # of 50 asked; the rest start or end inside an obstacle

    def test_one_level_is_the_level_planner(self):
        boxes = [box(50, 50, 6, 20, top=100.0)]
        grid = grid_of(boxes)
        flat = find_route_3d(grid, (20, 50, 10), (80, 50, 10), floor_z=10.0, ceiling_z=10.0)
        level = find_route(grid, (20, 50), (80, 50), 10.0)
        self.assertTrue(all(p[2] == 10.0 for p in flat.points))
        self.assertAlmostEqual(flat.length_m, level.length_m, delta=0.5)

    def test_what_cannot_be_flown_says_why(self):
        grid = grid_of([box(50, 50, 10, 10, top=30.0), box(80, 80, 5, 5, top=100.0)])
        kw = dict(floor_z=6.0, ceiling_z=40.0)
        cases = [((50, 50, 0), (10, 10, 0), "start"),          # on the ground inside a building's clearance
                 ((10, 10, 0), (50, 50, 20), "goal"),          # beside it, below its top
                 ((10, 10, 0), (80, 80, 0), "goal"),           # nothing flyable over it under the ceiling
                 ((10, 10, 0), (150, 10, 0), "outside"),
                 ((10, 10, 50), (20, 20, 0), "ceiling")]
        for start, goal, word in cases:
            with self.assertRaises(NoRouteError) as caught:
                find_route_3d(grid, start, goal, **kw)
            self.assertIn(word, str(caught.exception), (start, goal))
        over = find_route_3d(grid, (10, 10, 0), (50, 50, 33), **kw)            # above the building is a place to be
        self.assertEqual(over.points[-1], (50.0, 50.0, 33.0))
        for bad in (dict(algorithm="rrt"), dict(speed_mps=0.0), dict(climb_mps=-1.0), dict(level_step_m=0.0),
                    dict(greed=0.5)):
            with self.assertRaises(ValueError):
                find_route_3d(grid, (10, 10, 0), (20, 20, 0), **{**kw, **bad})
        with self.assertRaises(ValueError):
            find_route_3d(grid, (10, 10, 0), (20, 20, 0), floor_z=10.0, ceiling_z=5.0)

    def test_above_the_top_level_but_under_the_ceiling_is_a_place_to_start_and_end(self):
        # Levels 5, 7, ... 39 under a 40 m ceiling. Pursuit-31 (2026-12-14): a follow leg left Drone1 at 39.4 m and
        # every route from there was refused, as if nothing over it were flyable; it never came home.
        boxes = [box(50, 50, 10, 10, top=20.0), box(80, 20, 4, 4, top=37.2)]
        grid, kw = grid_of(boxes), dict(floor_z=5.0, ceiling_z=40.0)
        r = find_route_3d(grid, (20, 20, 39.5), (90, 90, 6.0), **kw)
        self.assertEqual((r.points[0], r.points[-1]), ((20.0, 20.0, 39.5), (90.0, 90.0, 6.0)))
        self.assertTrue(all(p[2] <= 40.0 for p in r.points))
        self.assertEqual(breaches(r, boxes), [])
        back = find_route_3d(grid, (90, 90, 6.0), (20, 20, 39.8), **kw)
        self.assertEqual(back.points[-1], (20.0, 20.0, 39.8))
        self.assertEqual(breaches(back, boxes), [])
        # Over a building whose clearance reaches above the top level there is still no level to fly at: refused.
        with self.assertRaises(NoRouteError) as caught:
            find_route_3d(grid, (80, 20, 39.6), (20, 20, 10.0), **kw)
        self.assertIn("nothing between the floor and the ceiling", str(caught.exception))

    def test_start_and_goal_in_one_cell(self):
        r = find_route_3d(grid_of([]), (10.2, 10.2, 8.0), (10.8, 10.6, 8.0), floor_z=6.0, ceiling_z=40.0)
        self.assertEqual((r.points[0], r.points[-1]), ((10.2, 10.2, 8.0), (10.8, 10.6, 8.0)))
        self.assertLess(r.length_m, 2.0)


if __name__ == "__main__":
    unittest.main()
