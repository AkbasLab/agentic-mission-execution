"""The live car's driving, tested on a simple car model without CARLA (2026-11-29): it follows a road route,
slows for bends, stops at the end, and brakes for traffic and red lights."""

from __future__ import annotations

import math
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav.car_live import (CarState, Driver, KinematicCar, outline, pursue, target_speed,  # noqa: E402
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

    # 2026-12-12: Car1 touched traffic in 11 of 13 live runs; 7 of the 13 touches were a fire truck, ambulance or bus
    def test_a_big_vehicle_counts_by_its_body_not_its_centre(self):
        s = CarState(0, 0, 0, 5.0)
        truck = outline(15.0, 3.2, 0.0, 5.0, 1.6)          # its centre a lane over, its side in the car's lane
        self.assertIsNone(traffic_ahead(s, [(15.0, 3.2)]))
        self.assertIsNotNone(traffic_ahead(s, truck))
        self.assertLess(traffic_ahead(s, outline(16.0, 0.0, 0.0, 5.0, 1.2)), 11.5)   # its back, not its centre

    # 2026-12-14 (pursuit-20): a bus 3.94 m wide stood square in Car1's lane; its rear corners were 1.9-2.1 m off the
    # car's line, outside the lane watched, and only its centre, 5.6 m beyond its back, counted: Car1 ran into it
    def test_a_wide_vehicle_square_in_the_lane_counts_by_its_back(self):
        s = CarState(0, 0, 0, 9.0)
        bus = outline(13.4, 0.1, 0.0, 5.14, 1.97)               # pursuit-20, 2.3 s before the touch
        self.assertAlmostEqual(traffic_ahead(s, bus), 13.4 - 5.14, places=1)

    def test_the_edges_are_points_no_further_apart_than_the_step(self):
        from agentic_nav.car_live import OUTLINE_STEP_M
        pts = outline(0.0, 0.0, 0.0, 5.14, 1.97)
        back = sorted(y for x, y in pts if abs(x + 5.14) < 1e-9)
        side = sorted(x for x, y in pts if abs(y - 1.97) < 1e-9)
        for edge in (back, side):
            self.assertTrue(all(b - a <= OUTLINE_STEP_M + 1e-9 for a, b in zip(edge, edge[1:])))

    # 2026-12-14 (pursuit-21): Car1, standing, turned out across a lane a Mustang was coming up at 7 m/s 14 m behind
    def test_moving_off_it_waits_for_a_vehicle_coming_up_from_behind_across_its_way(self):
        from agentic_nav.car_live import must_yield
        s = CarState(104.0, 114.6, math.radians(-30), 0.0)
        mustang = (91.4, 127.0, 7.0 * math.cos(math.radians(-43)), 7.0 * math.sin(math.radians(-43)))
        self.assertTrue(must_yield(s, [mustang]))
        self.assertFalse(must_yield(CarState(104.0, 114.6, math.radians(-30), 6.0), [mustang]))   # already going
        alongside = (0.0, 3.5, 7.0, 0.0)                               # the next lane, passing
        self.assertFalse(must_yield(CarState(10.0, 0.0, 0.0, 0.0), [alongside]))
        gone = (20.0, 0.0, 7.0, 0.0)                                   # past it, going away
        self.assertFalse(must_yield(CarState(10.0, 0.0, 0.0, 0.0), [gone]))
        d = Driver([(0.0, 0.0), (30.0, 0.0)], 8.0)
        c = d.step(CarState(0.0, 0.0, 0.0, 0.0), 0.05, movers=[(-12.0, 0.5, 7.0, 0.0)])
        self.assertEqual(c.throttle, 0.0)
        self.assertTrue(d.yielding)

    # 2026-12-14 (pursuit-35): standing, Car1 moved off turning across a coupe coming up on its left at 6-7 m/s that
    # was to pass 3.2 m from where it stood -- just outside YIELD_M -- and they met side by side. Positions from the
    # take's track at 44.7 s; the route is where Car1 then drove.
    def test_moving_off_it_waits_for_a_vehicle_that_will_cross_its_route_ahead(self):
        from agentic_nav.car_live import YIELD_AHEAD_M, must_yield, route_ahead
        s = CarState(-99.06, 122.78, math.radians(50.9), 0.0)
        coupe = (-99.59, 115.91, 2.81, 4.52)
        route = [(-99.06, 122.78), (-98.3, 123.2), (-97.1, 123.5), (-95.7, 123.7), (-93.9, 124.5), (-91.5, 125.9),
                 (-88.5, 127.9), (-85.4, 130.0)]
        self.assertFalse(must_yield(s, [coupe]))                        # the car's own spot alone: it went
        self.assertTrue(must_yield(s, [coupe], route_ahead(s, route, 0, YIELD_AHEAD_M)[1:]))
        d = Driver(route, 8.0)
        c = d.step(s, 0.05, movers=[coupe])
        self.assertEqual(c.throttle, 0.0)
        self.assertTrue(d.yielding)
        straight = [(0.0, 0.0), (30.0, 0.0)]                            # the next lane, passing: still not yielded to
        d = Driver(straight, 8.0)
        d.step(CarState(10.0, 0.0, 0.0, 0.0), 0.05, movers=[(0.0, 3.5, 7.0, 0.0)])
        self.assertFalse(d.yielding)

    # 2026-12-14 (pursuit-38): side by side through a bend with a Cybertruck in the next lane, Car1 was given a new
    # route that swung across into that lane at once, and they met; pressed against it 75 s
    def test_driving_it_brakes_rather_than_swing_across_a_vehicle_beside_it(self):
        from agentic_nav.car_live import side_conflict, route_ahead
        s = CarState(0.0, 0.0, 0.0, 5.0)
        truck = (-2.0, 3.5, 5.0, 0.0)                                   # the next lane, a little behind, as fast
        across = [(0.0, 0.0), (4.0, 1.5), (8.0, 3.5), (20.0, 3.5)]      # the route swings into its lane
        along = [(0.0, 0.0), (20.0, 0.0)]                               # the route keeps to its own lane
        self.assertTrue(side_conflict(s, [truck], route_ahead(s, across, 0, 10.0)))
        self.assertFalse(side_conflict(s, [truck], route_ahead(s, along, 0, 10.0)))
        self.assertFalse(side_conflict(s, [(6.0, 0.2, 5.0, 0.0)], route_ahead(s, along, 0, 10.0)))   # ahead in lane
        self.assertFalse(side_conflict(s, [(-6.0, 0.0, 7.0, 0.0)], route_ahead(s, along, 0, 10.0)))  # behind in lane
        self.assertFalse(side_conflict(s, [(-2.0, 3.5, 0.0, 0.0)], route_ahead(s, across, 0, 10.0)))  # standing
        d = Driver(across, 8.0)
        c = d.step(s, 0.05, movers=[truck])
        self.assertTrue(d.giving_way)
        self.assertEqual(c.throttle, 0.0)
        self.assertGreater(c.brake, 0.0)
        d = Driver(along, 8.0)
        d.step(s, 0.05, movers=[truck])
        self.assertFalse(d.giving_way)

    # 2026-12-15 (pursuit-44): mid-corner, the route's own heading had turned part of the way and what remained looked
    # small; Car1 sped up still pointing the old way, ran 7 m wide and into a pole
    def test_mid_corner_it_stays_slow_until_it_points_the_new_way(self):
        from agentic_nav.car_live import BEND_SPEEDS, bend_limit
        corner = [(float(x), 0.0) for x in range(0, 10, 2)] + [(10.0 + 3 * math.sin(math.radians(a)), -3 + 3 * math.cos(math.radians(a)))
                                                            for a in (30, 60)] + [(13.0, -3.0 - y) for y in range(0, 20, 2)]
        near = 6                                            # its nearest point is already in the turn
        still_old = bend_limit(8.0, 4.0, corner, near, 0.0)                 # pointing the way it came
        turned = bend_limit(8.0, 4.0, corner, near, math.radians(-90.0))    # pointing the new way
        self.assertLessEqual(still_old, BEND_SPEEDS[0][1])
        self.assertEqual(turned, 8.0)
        self.assertEqual(bend_limit(8.0, 4.0, corner, near), 8.0)           # the route's heading alone: it sped up

    def test_the_lane_watched_follows_the_turn_ahead(self):
        path = [(float(x), 0.0) for x in range(0, 12, 2)] + [(10.0, float(y)) for y in range(2, 30, 2)]
        s = CarState(0, 0, 0, 8.0)                          # watching 18 m ahead
        around = [(10.0, 6.0)]                              # round the corner, on the road it is about to take
        self.assertIsNone(traffic_ahead(s, around))
        self.assertIsNotNone(traffic_ahead(s, around, path, 0))
        self.assertIsNone(traffic_ahead(s, [(10.0, -6.0)], path, 0))     # the other way at the corner

    def test_a_vehicle_crossing_in_front_is_seen_before_it_is_there(self):
        s = CarState(0, 0, 0, 5.0)
        crossing = outline(12.0, -9.0, math.pi / 2, 2.3, 1.0, 0.0, 8.0, s)   # 9 m off, coming across at 8 m/s
        self.assertIsNone(traffic_ahead(s, outline(12.0, -9.0, math.pi / 2, 2.3, 1.0)))
        self.assertIsNotNone(traffic_ahead(s, crossing))

    def test_a_vehicle_behind_is_not_carried_forward(self):
        s = CarState(0, 0, 0, 5.0)
        self.assertIsNone(traffic_ahead(s, outline(-6.0, 0.0, 0.0, 2.3, 1.0, 9.0, 0.0, s)))

    def test_it_waits_for_a_car_crossing_its_road_and_never_touches_it(self):
        path = [(float(x), 0.0) for x in range(0, 122, 2)]

        def crosser(t, s):                       # crosses x=60 from y=-70 at 8 m/s: there as the car is (the
            y = -70.0 + 8.0 * t                  # old reflex, centre only and no prediction, touched it at 8.5 s)
            return outline(60.0, y, math.pi / 2, 2.3, 1.0, 0.0, 8.0, s)
        driver, trace = drive(path, 8.0, KinematicCar(0, 0, 0), others=crosser)
        for t, st, _ in trace:
            y = -70.0 + 8.0 * t
            self.assertFalse(abs(st.x - 60.0) < 2.3 + 2.3 and abs(y) < 1.0 + 1.0, f"touched at {t:.1f} s")
        self.assertTrue(driver.arrived)

    def test_stuck_it_backs_off_then_drives_on(self):
        # 2026-12-12 (pursuit-1): Car1 stood against a tree for 294 s, "slow, no cause"
        path = [(float(x), 0.0) for x in range(0, 60, 2)]
        driver = Driver(path, 8.0)
        stuck, controls = CarState(10.0, 0.0, 0.0, 0.0), []
        for i in range(int(9.0 / DT)):
            controls.append(driver.step(stuck, DT))
        backs = [i for i, c in enumerate(controls) if c.reverse]
        self.assertTrue(backs)
        self.assertAlmostEqual(backs[0] * DT, 3.0, delta=0.1)              # after 3 s standing still
        self.assertAlmostEqual(len([c for c in controls[backs[0]:backs[0] + int(2.5 / DT)] if c.reverse]) * DT,
                               2.0, delta=0.1)                              # backs off for 2 s
        self.assertFalse(controls[backs[0] + int(2.2 / DT)].reverse)        # then drives on
        self.assertEqual(driver.backed, 2)                                  # and, still stuck, tries again

    def test_stuck_again_and_again_it_stops_and_says_why(self):
        # 2026-12-14 (town04-pursuit-2): 80 back-offs into the same guardrail in 10 minutes
        path = [(float(x), 0.0) for x in range(0, 60, 2)]
        driver = Driver(path, 8.0)
        stuck = CarState(10.0, 0.0, 0.0, 0.0)
        controls = [driver.step(stuck, DT) for _ in range(int(40.0 / DT))]
        self.assertEqual(driver.backed, 3)
        self.assertIn("backed off 3 times", driver.gave_up)
        self.assertFalse(controls[-1].reverse)
        self.assertEqual(controls[-1].brake, 1.0)

    def test_stuck_it_does_not_back_into_what_is_behind(self):
        path = [(float(x), 0.0) for x in range(0, 60, 2)]
        driver = Driver(path, 8.0)
        stuck = CarState(10.0, 0.0, 0.0, 0.0)
        controls = [driver.step(stuck, DT, [(5.0, 0.0)]) for _ in range(int(6.0 / DT))]
        self.assertFalse(any(c.reverse for c in controls))

    def test_waiting_for_traffic_or_a_light_is_not_stuck(self):
        path = [(float(x), 0.0) for x in range(0, 60, 2)]
        driver = Driver(path, 8.0)
        here = CarState(10.0, 0.0, 0.0, 0.0)
        self.assertFalse(any(driver.step(here, DT, [(18.0, 0.0)]).reverse for _ in range(int(6.0 / DT))))
        self.assertFalse(any(driver.step(here, DT, red_light=True).reverse for _ in range(int(6.0 / DT))))

    def test_touching_what_holds_it_up_it_backs_off(self):
        # 2026-12-12 (pursuit-10): pressed against a bus for 88 s, held as "traffic ahead" by the bus itself
        path = [(float(x), 0.0) for x in range(0, 60, 2)]
        driver = Driver(path, 8.0)
        here = CarState(10.0, 0.0, 0.0, 0.0)
        controls = [driver.step(here, DT, [(13.0, 0.0)], touching=True) for _ in range(int(4.0 / DT))]
        backs = [i for i, c in enumerate(controls) if c.reverse]
        self.assertTrue(backs)
        self.assertAlmostEqual(backs[0] * DT, 3.0, delta=0.1)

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


    def test_a_lane_change_goes_forward_twice_as_far_as_across(self):
        # pursuit-46 (2026-12-15): a change 3 m ahead for 3.5 m across swung Car1 40 deg into a fixed object
        from agentic_nav.car_live import CHANGE_COST_M, CHANGE_SLOPE
        g, n = self.graph, 0
        for i, es in enumerate(g.edges):
            h = math.radians(g.lanes[i]["yaw"])
            for j, w in es:
                dx, dy = g.points[j][0] - g.points[i][0], g.points[j][1] - g.points[i][1]
                if w - math.hypot(dx, dy) >= CHANGE_COST_M - 1e-9:          # a change of lane
                    ahead = dx * math.cos(h) + dy * math.sin(h)
                    across = abs(-dx * math.sin(h) + dy * math.cos(h))
                    self.assertGreaterEqual(ahead + 1e-9, CHANGE_SLOPE * across, (i, j))
                    n += 1
        self.assertGreater(n, 100)                                           # and there are still plenty
    def test_no_link_along_a_lane_joins_a_lane_running_another_way(self):
        # town02-pursuit-3 (2026-12-13): junction lanes crossing each other were joined, and Car1 turned back onto a kerb
        from agentic_nav.car_live import AHEAD_DEG, CHANGE_COST_M
        g = self.graph
        across = [(i, j) for i, es in enumerate(g.edges) for j, w in es if w < CHANGE_COST_M
                  and math.cos(math.radians(g.lanes[j]["yaw"] - g.lanes[i]["yaw"])) < math.cos(math.radians(AHEAD_DEG))]
        self.assertEqual(across, [])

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


class OtherTownLaneTests(unittest.TestCase):
    """Town02's roads one way (2026-12-13): its curves' points 2.50-2.53 m apart, past the road graph's 2.5 m, left
    29% of the town off the network -- in town02-pursuit-1 Car1 could not drive home. With the lanes not yet frozen
    they are read from runs/lanes-staging; without them the test is skipped."""

    def test_in_town02_every_place_and_the_depot_reach_each_other(self):
        import itertools
        staging = os.path.join(ROOT, "runs", "lanes-staging")
        if not os.path.exists(os.path.join(staging, "Town02.lanes.json.gz")):
            self.skipTest("Town02's lanes are not in runs/lanes-staging")
        from unittest import mock
        from agentic_nav.car_live import LaneGraph
        from agentic_nav.places import make_places
        from agentic_uav.control.static_nav import StaticNav, parse_static_map
        from agentic_uav.experiments.runner import load_toml
        path = os.path.join(ROOT, "configs", "staticmap", "town02.toml")
        nav = StaticNav(parse_static_map(load_toml(path), path))
        with mock.patch.dict(os.environ, {"AUV_LANES_DIR": staging}):
            graph = LaneGraph(nav)
        places = make_places(nav, 60.0)
        spots = [(p.x, p.y) for _, p in sorted(places.items())] + [(0.4, -1.3)]     # the depot in town02-pursuit-1
        for a, b in itertools.permutations(spots, 2):
            graph.route(a, b)


class WalkerTests(unittest.TestCase):
    """Walkers count only in the lane the car is about to take (2026-12-13, town02-pursuit-2: 859 s held at a corner
    by a frozen pedestrian on the corner's sidewalk, in the straight strip but off the route)."""

    TURN = [(0.0, 0.0), (2.0, 0.0), (4.0, 1.0), (5.0, 3.0), (5.5, 6.0), (5.5, 15.0)]     # a left turn at once
    CORNER = (7.0, -1.2)                                                                  # straight ahead, off the turn

    def test_a_walker_on_the_corner_off_the_route_does_not_hold_the_car(self):
        from agentic_nav.car_live import traffic_ahead
        self.assertIsNone(traffic_ahead(CarState(0, 0, 0, 0.0), [], self.TURN, 0, [self.CORNER]))

    def test_a_vehicle_there_still_does(self):
        from agentic_nav.car_live import traffic_ahead
        self.assertIsNotNone(traffic_ahead(CarState(0, 0, 0, 0.0), [self.CORNER], self.TURN, 0))

    def test_a_walker_on_the_route_holds_the_car(self):
        from agentic_nav.car_live import traffic_ahead
        self.assertIsNotNone(traffic_ahead(CarState(0, 0, 0, 0.0), [], self.TURN, 0, [(5.0, 3.5)]))
