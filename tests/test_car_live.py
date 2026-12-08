"""The live car's driving, tested on a simple car model without CARLA (2026-11-29): it follows a road route,
slows for bends, stops at the end, and brakes for traffic and red lights."""

from __future__ import annotations

import math
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav.car_live import (CarState, Driver, KinematicCar, pursue, target_speed,  # noqa: E402
                                  traffic_ahead)

DT = 1.0 / 20.0


def drive(path, cruise, car, steps=2400, others=lambda t, s: (), red=lambda t: False):
    driver = Driver(path, cruise)
    trace = []
    for i in range(steps):
        t = i * DT
        c = driver.step(car.state, DT, others(t, car.state), red(t))
        trace.append((t, car.apply(c, DT), c))
        if driver.arrived:
            break
    return driver, trace


def off_route(path, p):
    best = float("inf")
    for a, b in zip(path, path[1:]):
        ax, ay, bx, by = *a, *b
        L2 = (bx - ax) ** 2 + (by - ay) ** 2
        f = 0 if L2 == 0 else max(0, min(1, ((p[0] - ax) * (bx - ax) + (p[1] - ay) * (by - ay)) / L2))
        best = min(best, math.dist(p, (ax + f * (bx - ax), ay + f * (by - ay))))
    return best


class FollowTests(unittest.TestCase):
    def test_a_straight_road_is_driven_at_the_cruise_and_ends_stopped(self):
        path = [(float(x), 0.0) for x in range(0, 202, 2)]
        driver, trace = drive(path, 8.0, KinematicCar(0, 0, 0))
        self.assertTrue(driver.arrived)
        self.assertGreater(max(s.speed for _, s, _ in trace), 7.0)
        self.assertLess(math.dist((trace[-1][1].x, trace[-1][1].y), path[-1]), 2.0)
        self.assertLess(max(off_route(path, (s.x, s.y)) for _, s, _ in trace), 0.5)

    def test_a_right_angle_turn_is_kept_to_the_road_and_slowed_for(self):
        path = [(float(x), 0.0) for x in range(0, 62, 2)] + [(60.0, float(y)) for y in range(2, 62, 2)]
        driver, trace = drive(path, 10.0, KinematicCar(0, 0, 0))
        self.assertTrue(driver.arrived)
        self.assertLess(max(off_route(path, (s.x, s.y)) for _, s, _ in trace), 1.5)     # inside its lane
        at_corner = [s.speed for _, s, _ in trace if math.dist((s.x, s.y), (60, 0)) < 6]
        self.assertLess(max(at_corner), 6.0)                                            # slowed for the bend

    def test_a_junction_as_carla_draws_it_is_driven_on_its_curve(self):
        r = 8.0                                                                         # a quarter circle, 8 m
        arc = [(52 + r * math.sin(a), r - r * math.cos(a)) for a in [i * math.pi / 24 for i in range(1, 12)]]
        path = [(float(x), 0.0) for x in range(0, 54, 2)] + arc + [(60.0, float(y)) for y in range(8, 62, 2)]
        driver, trace = drive(path, 10.0, KinematicCar(0, 0, 0))
        self.assertTrue(driver.arrived)
        self.assertLess(max(off_route(path, (s.x, s.y)) for _, s, _ in trace), 0.5)

    def test_steering_toward_plus_y_is_right_as_in_carla(self):
        steer, curvature, _ = pursue(CarState(0, 0, 0, 5), [(0, 0), (10, 5), (20, 10)], 0, 2.9, math.radians(70))
        self.assertGreater(steer, 0)
        self.assertGreater(curvature, 0)


class ReflexTests(unittest.TestCase):
    def test_only_what_is_in_the_lane_ahead_counts(self):
        s = CarState(0, 0, 0, 8.0)
        self.assertAlmostEqual(traffic_ahead(s, [(15, 0.5)]), 15.0)
        self.assertIsNone(traffic_ahead(s, [(15, 4.0)]))         # the next lane
        self.assertIsNone(traffic_ahead(s, [(-10, 0.0)]))        # behind
        self.assertIsNone(traffic_ahead(s, [(80, 0.0)]))         # far ahead

    def test_it_stops_short_of_a_stopped_car_and_goes_on_when_it_moves_off(self):
        path = [(float(x), 0.0) for x in range(0, 202, 2)]
        stopped = lambda t, s: [(80.0, 0.0)] if t < 30 else []
        driver, trace = drive(path, 8.0, KinematicCar(0, 0, 0), others=stopped)
        before = [s for t, s, _ in trace if t < 30]
        self.assertLess(max(s.x for s in before), 80.0 - 4.0)     # never ran into it
        self.assertLess(before[-1].speed, 0.3)                    # waited behind it
        self.assertTrue(driver.arrived)                           # then drove on to the end

    def test_a_red_light_holds_it_and_green_lets_it_go(self):
        path = [(float(x), 0.0) for x in range(0, 102, 2)]
        driver, trace = drive(path, 8.0, KinematicCar(0, 0, 0), red=lambda t: 3 <= t < 15)
        held = [s.speed for t, s, _ in trace if 10 <= t < 15]
        self.assertLess(max(held), 0.3)
        self.assertTrue(driver.arrived)

    def test_the_target_speed_never_exceeds_what_the_bend_end_or_traffic_allow(self):
        self.assertEqual(target_speed(8.0, 0.0, 100.0, None), 8.0)
        self.assertLess(target_speed(8.0, 0.2, 100.0, None), 8.0)
        self.assertEqual(target_speed(8.0, 0.0, 0.3, None), 0.0)
        self.assertEqual(target_speed(8.0, 0.0, 100.0, 5.0), 0.0)


if __name__ == "__main__":
    unittest.main()


class LaneGraphTests(unittest.TestCase):
    """The roads one way (2026-11-29): each lane's direction from CARLA's map (maps/Town10HD.lanes.json.gz)."""

    @classmethod
    def setUpClass(cls):
        from agentic_nav.car_live import LaneGraph
        from agentic_uav.control.static_nav import StaticNav, parse_static_map
        from agentic_uav.experiments.runner import load_toml
        path = os.path.join(ROOT, "configs", "staticmap", "town10hd.toml")
        cls.nav = StaticNav(parse_static_map(load_toml(path), path))
        cls.graph = LaneGraph(cls.nav)

    def test_no_link_runs_against_its_lane(self):
        g = self.graph
        against = [(i, j) for i, es in enumerate(g.edges) for j, _ in es
                   if math.cos(math.atan2(g.points[j][1] - g.points[i][1], g.points[j][0] - g.points[i][0])
                               - math.radians(g.lanes[i]["yaw"])) < 0]
        self.assertEqual(against, [])

    def test_every_place_reaches_every_other_keeping_to_the_lanes(self):
        import itertools
        from agentic_nav.places import make_places
        places = make_places(self.nav, 60.0)
        for a, b in itertools.permutations(sorted(places), 2):
            path, length = self.graph.route((places[a].x, places[a].y), (places[b].x, places[b].y))
            self.assertGreater(len(path), 1)

    def test_a_start_takes_the_lane_running_the_cars_way(self):
        g = self.graph
        i = 100
        heading = math.radians(g.lanes[i]["yaw"])
        j = g.nearest(g.points[i], heading + math.pi)                    # facing the other way
        self.assertLess(math.cos(math.radians(g.lanes[j]["yaw"]) - heading), 0)
