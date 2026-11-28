#!/usr/bin/env python3
"""Tests for navigation on the static map: the map file, the height grid, and the A*/Dijkstra planner.

    python -m unittest discover -s tests -p test_static_map_nav.py

WHY THESE EXIST
---------------
The town's buildings, trees, poles and lights are known before take-off, so a
route can be planned clear of them. Everything between CARLA's boxes and the
points a drone is sent to is approximation -- boxes onto cells, cells grown by
a clearance, a grid path pulled taut -- and each step must err on the side of
the obstacle. So the central test measures a finished route against the BOXES
themselves, not against the grid that planned it: every point along it at
least the clearance from every box too tall to fly over. The rest pin what the
comparison of the two algorithms rests on (the same length, A* settling fewer
cells, the same answer every time) and what the file reader refuses.
"""

import json
import math
import os
import random
import sys
import tempfile
import types
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav import carla_export  # noqa: E402
from agentic_nav.frame import Frame, consensus, implied_zero  # noqa: E402
from agentic_nav.grid import HeightGrid  # noqa: E402
from agentic_nav.planner import (  # noqa: E402
    NoRouteError, best_route, find_route, length, route_clear)
from agentic_nav.static_map import (  # noqa: E402
    FORMAT, FRAME, Box, MapError, digest, find_map, frame_path, load_map, parse_map)

BOUNDS = (0.0, 0.0, 100.0, 100.0)


def box(cx, cy, hx, hy, top=30.0, yaw=0.0, label="Buildings", pitch=0.0, roll=0.0):
    return Box(label, "b", (cx, cy, top / 2.0), (hx, hy, top / 2.0), (pitch, yaw, roll))


def closest(route, boxes, step=0.1):
    """The least horizontal distance from any point along the route to any of the boxes."""
    least = math.inf
    for a, b in zip(route.points, route.points[1:]):
        n = max(1, math.ceil(math.dist(a, b) / step))
        for k in range(n + 1):
            x, y = a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n
            least = min(least, min(bx.distance(x, y) for bx in boxes))
    return least


class BoxTests(unittest.TestCase):
    def test_a_level_box_is_its_own_rectangle(self):
        b = box(10, 20, 4, 2, top=30, yaw=90)
        self.assertTrue(b.level)
        self.assertEqual(b.top, 30.0)
        self.assertAlmostEqual(b.distance(10, 20), 0.0)
        self.assertAlmostEqual(b.distance(10, 26), 2.0)       # turned 90 degrees: its long side lies along y
        self.assertAlmostEqual(b.distance(15, 20), 3.0)

    def test_a_tilted_box_is_held_whole(self):
        b = box(0, 0, 3, 4, top=24, pitch=30)                 # half sizes 3, 4, 12, leaning 30 degrees along x
        self.assertFalse(b.level)
        s, c = math.sin(math.radians(30)), math.cos(math.radians(30))
        cx, cy, hx, hy, yaw = b.footprint()
        self.assertAlmostEqual(hx, 3 * c + 12 * s)
        self.assertAlmostEqual(hy, 4.0)
        self.assertEqual(yaw, 0.0)
        self.assertAlmostEqual(b.top, 12.0 + 3 * s + 12 * c)
        self.assertEqual(box(0, 0, 3, 4, top=24, pitch=-30).footprint(), b.footprint())      # whichever way it leans

    def test_a_sheet_stored_on_end_and_rolled_flat_lies_flat(self):
        # Town10HD's SM_Plane5: 0.1 x 1.4 x 80.6 half sizes, rolled 90 degrees and turned 180. It is a flat sheet
        # 161 m long near the ground, not a tower 80 m high.
        b = Box("Other", "SM_Plane5", (-150.0, 205.0, -1.4), (0.1, 1.4, 80.6), (0.0, -180.0, 90.0))
        _, _, hx, hy, _ = b.footprint()
        self.assertAlmostEqual(hx, 0.1, places=6)
        self.assertAlmostEqual(hy, 80.6, places=6)
        self.assertAlmostEqual(b.top, 0.0, places=6)

    def test_a_tilted_box_however_turned_holds_its_corners(self):
        rng = random.Random(3)
        for _ in range(200):
            e = (rng.uniform(0, 5), rng.uniform(0, 5), rng.uniform(0, 20))
            pitch, yaw, roll = rng.uniform(-180, 180), rng.uniform(-180, 180), rng.uniform(-180, 180)
            hx, hy, hz = Box("Poles", "p", (0, 0, 0), e, (pitch, yaw, roll)).spread()
            p, y, r = (math.radians(a) for a in (pitch, yaw, roll))
            for sx in (-1, 1):
                for sy in (-1, 1):
                    for sz in (-1, 1):
                        vx, vy, vz = sx * e[0], sy * e[1], sz * e[2]
                        vy, vz = vy * math.cos(r) - vz * math.sin(r), vy * math.sin(r) + vz * math.cos(r)   # roll
                        vx, vz = vx * math.cos(p) + vz * math.sin(p), -vx * math.sin(p) + vz * math.cos(p)  # pitch
                        vx, vy = vx * math.cos(y) - vy * math.sin(y), vx * math.sin(y) + vy * math.cos(y)   # yaw
                        self.assertLessEqual(abs(vx), hx + 1e-9)
                        self.assertLessEqual(abs(vy), hy + 1e-9)
                        self.assertLessEqual(abs(vz), hz + 1e-9)
            self.assertLessEqual(max(hx, hy, hz), math.sqrt(sum(v * v for v in e)) + 1e-9)   # never beyond its diagonal

    def test_what_is_an_obstacle(self):
        for label in ("Buildings", "Vegetation", "Poles", "TrafficLight", "Bridge", "Car", "SomethingNew"):
            self.assertTrue(box(0, 0, 1, 1, label=label).obstacle, label)      # a Car in the file is a parked prop
        for label in ("Roads", "Sidewalks", "Ground", "Terrain", "Water", "RailTrack"):
            self.assertFalse(box(0, 0, 1, 1, label=label).obstacle, label)

    def test_ground_that_stands_above_the_ground_is_an_obstacle(self):
        def thing(label, name, z, half):
            return {"label": label, "name": name, "center": [20, 0, z], "extent": [5, 5, half], "rotation": [0, 0, 0]}
        town = parse_map({"format": FORMAT, "frame": FRAME, "map": "T", "roads": [[0, 0, 3.0], [40, 0, 3.0]],
                          "objects": [thing("Sidewalks", "kerb", 3.1, 0.2), thing("Sidewalks", "walkway", 11.8, 0.2),
                                      thing("RailTrack", "viaduct", 9.2, 1.0), thing("Water", "river", 1.0, 0.0)]})
        self.assertEqual([b.name for b in town.obstacles()], ["walkway", "viaduct"])    # the road surface is at 3 m
        self.assertIs(town.obstacles(), town.obstacles())
        no_roads = parse_map({"format": FORMAT, "frame": FRAME, "map": "T", "roads": [],
                              "objects": [thing("Sidewalks", "walkway", 11.8, 0.2), thing("Poles", "pole", 4, 4)]})
        self.assertEqual([b.name for b in no_roads.obstacles()], ["pole"])    # no ground known to stand above


class MapFileTests(unittest.TestCase):
    def data(self, **changes):
        data = {"format": FORMAT, "frame": FRAME, "map": "Town", "source": {"carla": "x"},
                "objects": [{"label": "Buildings", "name": "a", "center": [10, 10, 15], "extent": [5, 5, 15],
                             "rotation": [0, 0, 0]},
                            {"label": "Roads", "name": "r", "center": [50, 50, 0], "extent": [500, 500, 0.1],
                             "rotation": [0, 0, 0]}],
                "roads": [[0, 0, 1.0], [40, 0, 3.0]]}
        data.update(changes)
        return data

    def test_reads_what_was_written(self):
        town = parse_map(self.data())
        self.assertEqual(town.name, "Town")
        self.assertEqual(town.labels(), {"Buildings": 1, "Roads": 1})
        self.assertEqual([b.name for b in town.obstacles()], ["a"])
        self.assertEqual(town.ground_near(35, 2), 3.0)
        x_min, y_min, x_max, y_max = town.bounds()            # the road's huge box does not set the size
        self.assertLess(x_max, 100)
        self.assertLessEqual(x_min, 0)

    def test_refuses_what_it_cannot_trust(self):
        bad = [self.data(format=2), self.data(frame="ned"), self.data(map=""), self.data(objects="none"), [],
               self.data(objects=[{"label": "Buildings", "center": [0, 0], "extent": [1, 1, 1], "rotation": [0, 0, 0]}]),
               self.data(objects=[{"label": "Buildings", "center": [0, 0, 0], "extent": [1, -1, 1],
                                   "rotation": [0, 0, 0]}]),
               self.data(objects=[{"label": "Buildings", "center": [0, 0, float("nan")], "extent": [1, 1, 1],
                                   "rotation": [0, 0, 0]}]),
               self.data(objects=[{"center": [0, 0, 0], "extent": [1, 1, 1], "rotation": [0, 0, 0]}]),
               self.data(roads=[[0, 0]])]
        for data in bad:
            with self.assertRaises(MapError):
                parse_map(data)

    def test_the_file_and_its_digest(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "t.map.json")
            carla_export.write_map(path, self.data())
            self.assertEqual(load_map(path), parse_map(self.data()))
            first = digest(path)
            with open(path, "rb") as handle:
                raw = handle.read()
            with open(path, "wb") as handle:
                handle.write(raw.replace(b"\n", b"\r\n"))
            self.assertEqual(digest(path), first)             # a checkout's line endings are not a different map
            with open(path, "w", encoding="utf-8") as handle:
                handle.write("{not json")
            with self.assertRaises(MapError):
                load_map(path)

    def test_a_compressed_map_is_the_same_map(self):
        with tempfile.TemporaryDirectory() as tmp:
            plain, packed = os.path.join(tmp, "T.map.json"), os.path.join(tmp, "T.map.json.gz")
            carla_export.write_map(plain, self.data())
            carla_export.write_map(packed, self.data())
            self.assertEqual(load_map(packed), load_map(plain))
            self.assertEqual(digest(packed), digest(plain))            # of the contents, not of the file
            with open(packed, "rb") as handle:
                first = handle.read()
            self.assertEqual(first[:2], b"\x1f\x8b")
            carla_export.write_map(packed, self.data())
            with open(packed, "rb") as handle:
                self.assertEqual(handle.read(), first)                # no time stamp inside: the same bytes again
            self.assertEqual(find_map(tmp, "T"), packed)              # the compressed one is preferred
            self.assertEqual(find_map(tmp, "Other"), os.path.join(tmp, "Other.map.json"))
            self.assertEqual(frame_path(packed), os.path.join(tmp, "T.frame.json"))
            self.assertEqual(frame_path(plain), os.path.join(tmp, "T.frame.json"))
            with open(packed, "wb") as handle:
                handle.write(b"\x1f\x8bnot a gzip file")
            with self.assertRaises(MapError):
                load_map(packed)


class ExportTests(unittest.TestCase):
    def thing(self, label, name, x, y, z, ex, ey, ez, yaw=0.0, ident=1):
        v = types.SimpleNamespace
        return v(type=label, name=name, id=ident,
                 bounding_box=v(location=v(x=x, y=y, z=z), extent=v(x=ex, y=ey, z=ez),
                                rotation=v(pitch=0.0, yaw=yaw, roll=0.0)))

    def test_carla_objects_become_a_readable_map(self):
        v = types.SimpleNamespace
        objects = [self.thing("Poles", "pole", 5.00049, 6, 4, 0.2, 0.2, 4, ident=2 ** 63),
                   self.thing("CityObjectLabel.Buildings", "house", 20, 20, 10, 5, -6, 10, yaw=45.0)]
        roads = [v(x=1.0, y=2.0, z=0.5), v(x=1.0, y=2.0, z=0.5), v(x=0.0, y=0.0, z=0.4)]
        data = carla_export.map_data("Town10HD", objects, roads, {"carla": "0.9.16"})
        self.assertEqual([o["label"] for o in data["objects"]], ["Buildings", "Poles"])     # sorted; the enum's prefix gone
        self.assertEqual(data["objects"][0]["extent"], [5.0, 6.0, 10.0])
        self.assertEqual(data["objects"][1]["center"][0], 5.0)                              # millimetres
        self.assertEqual(data["objects"][1]["id"], str(2 ** 63))
        self.assertEqual(data["roads"], [[0.0, 0.0, 0.4], [1.0, 2.0, 0.5]])
        again = carla_export.map_data("Town10HD", objects[::-1], roads[::-1], {"carla": "0.9.16"})
        self.assertEqual(json.dumps(data), json.dumps(again))                               # the order CARLA gives is not kept
        self.assertEqual(len(parse_map(data).obstacles()), 2)

    def test_a_number_that_is_not_one_stops_the_export(self):
        with self.assertRaises(ValueError):
            carla_export.map_data("T", [self.thing("Poles", "p", float("inf"), 0, 0, 1, 1, 1)], [], {})


class FrameTests(unittest.TestCase):
    def test_there_and_back(self):
        f = Frame(12.5, -40.0, 29.25)
        self.assertEqual(f.to_ned(12.5, -40.0, 29.25), (0.0, 0.0, 0.0))
        self.assertEqual(f.to_ned(20.5, -38.0, 0.0), (8.0, 2.0, 29.25))       # the road, 29.25 m below zero: z DOWN
        self.assertEqual(f.to_map(*f.to_ned(3.0, 4.0, 5.0)), (3.0, 4.0, 5.0))

    def test_one_zero_from_many_objects_or_none(self):
        rng = random.Random(5)
        true = Frame(12.5, -40.0, 29.25)
        points = [(rng.uniform(-100, 100), rng.uniform(-100, 100), rng.uniform(0, 30)) for _ in range(40)]
        zeros = [implied_zero(p, true.to_ned(*p)) for p in points]
        zeros[3] = (zeros[3][0] + 2.0, zeros[3][1], zeros[3][2])              # one object whose origin is elsewhere
        frame, agree = consensus(zeros)
        self.assertAlmostEqual(frame.ox, 12.5)
        self.assertAlmostEqual(frame.oy, -40.0)
        self.assertAlmostEqual(frame.oz, 29.25)
        self.assertEqual(agree, 39)
        flipped = [implied_zero(p, (n[0], -n[1], n[2])) for p, n in ((p, true.to_ned(*p)) for p in points)]
        self.assertLess(consensus(flipped)[1], 5)                             # y mirrored: no one zero fits
        with self.assertRaises(ValueError):
            consensus([])


class GridTests(unittest.TestCase):
    def test_a_box_marks_every_cell_it_touches(self):
        b = box(50, 50, 5, 3, top=20)
        grid = HeightGrid.from_boxes([b], BOUNDS)
        self.assertEqual(grid.shape, (100, 100))
        for ix in range(100):
            for iy in range(100):
                x0, y0 = ix, iy                                # the cell is [x0, x0+1] x [y0, y0+1]
                touches = x0 < 55 and x0 + 1 > 45 and y0 < 53 and y0 + 1 > 47
                if touches:
                    self.assertEqual(grid.top[ix, iy], 20.0, (ix, iy))
        self.assertEqual(grid.top[30, 30], -math.inf)
        self.assertEqual(grid.cell_of(50.2, 49.9), (50, 49))
        self.assertEqual(grid.centre(50, 49), (50.5, 49.5))

    def test_a_turned_box_and_the_taller_of_two(self):
        thin = box(50, 50, 20, 0.5, top=10, yaw=45)
        grid = HeightGrid.from_boxes([thin, box(50, 50, 2, 2, top=40)], BOUNDS)
        self.assertEqual(grid.top[60, 60], 10.0)               # along the diagonal
        self.assertEqual(grid.top[60, 40], -math.inf)          # not across it
        self.assertEqual(grid.top[50, 50], 40.0)

    def test_blocked_depends_on_the_height_flown(self):
        grid = HeightGrid.from_boxes([box(50, 50, 5, 5, top=20)], BOUNDS)
        self.assertTrue(grid.blocked(15.0)[50, 50])
        self.assertTrue(grid.blocked(21.0)[50, 50])            # over it, but not by the 2 m vertical clearance
        self.assertFalse(grid.blocked(22.5)[50, 50])
        self.assertFalse(grid.blocked(15.0)[20, 20])

    def test_the_clearance_grows_an_obstacle(self):
        b = box(50, 50, 5, 5, top=20)
        grid = HeightGrid.from_boxes([b], BOUNDS)
        blocked = grid.blocked(10.0, clearance_m=3.0)
        for ix in range(100):
            for iy in range(100):
                if b.distance(ix + 0.5, iy + 0.5) <= 3.0 + math.sqrt(0.5):     # any point of the cell within 3 m
                    self.assertTrue(blocked[ix, iy], (ix, iy))
        self.assertFalse(blocked[50, 65])
        self.assertIs(grid.grown(3.0), grid.grown(3.0))        # worked out once
        with self.assertRaises(ValueError):
            grid.grown(-1.0)

    def test_from_a_map(self):
        town = parse_map({"format": FORMAT, "frame": FRAME, "map": "T", "roads": [[0, 0, 0], [60, 0, 0]],
                          "objects": [{"label": "Vegetation", "name": "tree", "center": [30, 10, 4],
                                       "extent": [2, 2, 4], "rotation": [0, 0, 0]},
                                      {"label": "Roads", "name": "road", "center": [30, 0, 0],
                                       "extent": [30, 4, 0.5], "rotation": [0, 0, 0]}]})
        grid = HeightGrid.from_map(town, cell_m=2.0, margin_m=10.0)
        self.assertEqual(grid.top[grid.cell_of(30, 10)], 8.0)
        self.assertEqual(grid.top[grid.cell_of(30, 0)], -math.inf)     # a road on the ground is not an obstacle
        self.assertTrue(grid.inside(*grid.cell_of(-9, -9)))


class PlannerTests(unittest.TestCase):
    def test_nothing_in_the_way_is_a_straight_line(self):
        grid = HeightGrid.from_boxes([], BOUNDS)
        for algorithm in ("astar", "dijkstra"):
            r = find_route(grid, (5.2, 5.7), (90.1, 40.3), 10.0, algorithm=algorithm)
            self.assertEqual(r.points, ((5.2, 5.7), (90.1, 40.3)))
            self.assertAlmostEqual(r.length_m, math.dist((5.2, 5.7), (90.1, 40.3)))
            self.assertEqual(r.algorithm, algorithm)

    def test_round_a_building_keeping_the_clearance_from_the_box_itself(self):
        boxes = [box(50, 50, 10, 25, top=40)]
        grid = HeightGrid.from_boxes(boxes, BOUNDS)
        r = find_route(grid, (10, 50), (90, 50), 20.0, clearance_m=3.0)
        self.assertGreater(len(r.points), 2)
        self.assertGreaterEqual(closest(r, boxes), 3.0)
        self.assertEqual(r.points[0], (10, 50))
        self.assertEqual(r.points[-1], (90, 50))
        self.assertTrue(route_clear(grid, r.points, 20.0, clearance_m=3.0))
        self.assertFalse(route_clear(grid, [(10, 50), (90, 50)], 20.0, clearance_m=3.0))
        self.assertTrue(route_clear(grid, [(10, 50), (90, 50)], 45.0, clearance_m=3.0))      # over it

    def test_many_towns_every_route_clear_of_the_boxes_and_both_algorithms_agree(self):
        rng = random.Random(7)
        flown = 0
        for town in range(12):
            boxes = [box(rng.uniform(10, 90), rng.uniform(10, 90), rng.uniform(1, 8), rng.uniform(1, 8),
                         top=rng.choice((8.0, 30.0, 60.0)), yaw=rng.uniform(0, 180)) for _ in range(14)]
            grid = HeightGrid.from_boxes(boxes, BOUNDS)
            level, clearance = 20.0, 2.0
            tall = [b for b in boxes if b.top + 2.0 > level]
            for _ in range(4):
                start, goal = (rng.uniform(1, 99), rng.uniform(1, 99)), (rng.uniform(1, 99), rng.uniform(1, 99))
                try:
                    a = find_route(grid, start, goal, level, clearance)
                except NoRouteError:
                    with self.assertRaises(NoRouteError):
                        find_route(grid, start, goal, level, clearance, algorithm="dijkstra")
                    continue
                d = find_route(grid, start, goal, level, clearance, algorithm="dijkstra")
                flown += 1
                for r in (a, d):
                    self.assertGreaterEqual(closest(r, tall), clearance, (town, start, goal, r.algorithm))
                    self.assertAlmostEqual(r.length_m, length(r.points))
                self.assertLessEqual(a.cells_expanded, d.cells_expanded)
                raw_a = find_route(grid, start, goal, level, clearance, smooth=False)
                raw_d = find_route(grid, start, goal, level, clearance, algorithm="dijkstra", smooth=False)
                self.assertAlmostEqual(raw_a.length_m, raw_d.length_m, places=6)    # both shortest on the grid
                self.assertLessEqual(a.length_m, raw_a.length_m + 1e-9)             # pulled taut is never longer
                self.assertGreaterEqual(a.length_m, math.dist(start, goal) - 1e-9)
                self.assertEqual(a.points, find_route(grid, start, goal, level, clearance).points)   # the same again
        self.assertGreaterEqual(flown, 25)                     # of 48 asked; the rest start or end inside an obstacle

    def test_no_squeezing_between_two_corners(self):
        # Two buildings touching at a corner, walls to the map's edges: the only gap is the corner itself.
        boxes = [box(25, 50, 25, 1), box(75, 52, 25, 1)]
        grid = HeightGrid.from_boxes(boxes, BOUNDS)
        with self.assertRaises(NoRouteError):
            find_route(grid, (50, 20), (50, 80), 10.0, clearance_m=0.0)

    def test_through_the_gap_in_a_wall(self):
        boxes = [box(20, 50, 20, 1), box(75, 50, 25, 1)]       # a wall across the map with a gap from x=40 to x=50
        grid = HeightGrid.from_boxes(boxes, BOUNDS)
        r = find_route(grid, (80, 10), (80, 90), 10.0, clearance_m=1.0)
        self.assertGreaterEqual(closest(r, boxes), 1.0)
        self.assertTrue(any(40 < x < 50 and 45 < y < 55 for x, y in self.along(r)))
        with self.assertRaises(NoRouteError):                  # the gap is 10 m wide: no room at 6 m each side
            find_route(grid, (80, 10), (80, 90), 10.0, clearance_m=6.0)

    def along(self, route, step=0.5):
        for a, b in zip(route.points, route.points[1:]):
            n = max(1, math.ceil(math.dist(a, b) / step))
            for k in range(n + 1):
                yield a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n

    def test_what_cannot_be_flown_says_why(self):
        grid = HeightGrid.from_boxes([box(50, 50, 10, 10, top=40)], BOUNDS)
        cases = [((50, 50), (90, 90), "start"), ((10, 10), (50, 50), "goal"), ((10, 10), (150, 10), "outside"),
                 ((-5, 10), (10, 10), "outside")]
        for start, goal, word in cases:
            with self.assertRaises(NoRouteError) as caught:
                find_route(grid, start, goal, 20.0)
            self.assertIn(word, str(caught.exception))
        with self.assertRaises(ValueError):
            find_route(grid, (10, 10), (20, 20), 20.0, algorithm="rrt")

    def test_start_and_goal_in_one_cell(self):
        grid = HeightGrid.from_boxes([], BOUNDS)
        r = find_route(grid, (10.1, 10.1), (10.9, 10.8), 5.0)
        self.assertEqual(r.points, ((10.1, 10.1), (10.9, 10.8)))

    def test_over_the_low_building_round_the_tall_one(self):
        def town(top):
            return HeightGrid.from_boxes([box(50, 50, 5, 40, top=top)], BOUNDS)
        low = best_route(town(12.0), (20, 50), (80, 50), levels=(10.0, 20.0), start_z=10.0, goal_z=10.0)
        self.assertEqual(low.level_z, 20.0)                    # 10 m up and 10 m down beats 60 m round
        self.assertEqual(len(low.points), 2)
        self.assertAlmostEqual(low.cost_m, 60.0 + 20.0)
        tall = best_route(town(100.0), (20, 50), (80, 50), levels=(10.0, 20.0), start_z=10.0, goal_z=10.0)
        self.assertEqual(tall.level_z, 10.0)                   # both go round; staying level is cheaper
        self.assertGreater(len(tall.points), 2)
        with self.assertRaises(NoRouteError):
            best_route(town(100.0), (50, 50), (80, 50), levels=(10.0, 20.0), start_z=10.0, goal_z=10.0)
        with self.assertRaises(NoRouteError):
            best_route(town(100.0), (20, 50), (80, 50), levels=(), start_z=10.0, goal_z=10.0)


if __name__ == "__main__":
    unittest.main()
