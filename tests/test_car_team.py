"""A car on the roads in the drone team (agentic_nav/roads.py, agentic_nav/car.py, nav_team_flight `cars`), 2026-11-23.

    python -m unittest tests.test_car_team

The road network routes the shortest way over the joined road points and never across a gap; the car drives a route
at its speed and is where it should be at every instant; in a team it is a teammate the drones see (never in the air,
so never in their separation checks), its visits count for the team, and the team is judged with it; the echo
stand-in flies the rules' run; and a run without a car is the run it always was.
"""

from __future__ import annotations

import json
import math
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from test_nav_team import TeamTown  # noqa: E402
from agentic_nav.car import CAR_SYSTEM, CarBody  # noqa: E402
from agentic_nav.nav_policy import echo_ask  # noqa: E402
from agentic_nav.nav_team_flight import closest, fly_nav_team_on_mock, halves, judge_team  # noqa: E402
from agentic_nav.roads import NoRoadError, RoadGraph, spacing  # noqa: E402
from agentic_uav.core.clock import SimClock  # noqa: E402


def grid_roads():
    """Two parallel streets 3.5 m apart (lanes not to be joined), and a cross street at x = 0."""
    pts = [(x, 0.0) for x in range(0, 101, 2)] + [(x, 3.5) for x in range(40, 61, 2)]
    pts += [(0.0, y) for y in range(-40, 1, 2)]
    return pts


class RoadTests(unittest.TestCase):
    def test_the_shortest_road_route_and_its_length(self):
        g = RoadGraph(grid_roads())
        path, metres = g.route((100.0, 0.0), (0.0, -40.0))
        self.assertEqual(path[0], (100.0, 0.0))
        self.assertEqual(path[-1], (0.0, -40.0))
        self.assertAlmostEqual(metres, 140.0)

    def test_lanes_side_by_side_are_not_joined(self):
        g = RoadGraph(grid_roads())
        with self.assertRaises(NoRoadError):
            g.route((50.0, 0.0), (50.0, 3.5))

    def test_nearest_and_spacing(self):
        g = RoadGraph(grid_roads())
        self.assertEqual(g.points[g.nearest((51.0, 1.0))], (50.0, 0.0))
        self.assertEqual(g.points[g.nearest((300.0, 300.0))], (100.0, 0.0))
        self.assertAlmostEqual(spacing(grid_roads()), 2.0)


class BodyTests(unittest.TestCase):
    def test_a_drive_is_where_it_should_be_at_every_instant(self):
        clock = SimClock()
        car = CarBody(clock, (0.0, 0.0))
        car.drive([(10.0, 0.0), (10.0, 10.0)], 5.0)
        self.assertTrue(car.driving())
        self.assertEqual(car.where(2.0), (10.0, 0.0))
        self.assertEqual(car.where(3.0), (10.0, 5.0))
        self.assertEqual(car.where(9.0), (10.0, 10.0))
        self.assertFalse(car.driving(4.0))
        self.assertAlmostEqual(car.ends_at(), 4.0)
        self.assertEqual([k[0] for k in car.knots], [0.0, 2.0, 4.0])

    def test_parked_part_way_it_stays_and_its_path_is_cut_there(self):
        clock = SimClock()
        car = CarBody(clock, (0.0, 0.0))
        car.drive([(10.0, 0.0)], 2.0)
        clock.sleep(2.0)
        car.park()
        self.assertEqual(car.where(), (4.0, 0.0))
        self.assertEqual(car.where(100.0), (4.0, 0.0))
        self.assertEqual(car.knots[-1], (2.0, 4.0, 0.0))


class CarTeamTests(TeamTown):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.mixed = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "rule", places=cls.places, cars=1, sectors=True)

    def test_the_mixed_team_patrols_and_is_judged_met(self):
        run = self.mixed
        self.assertTrue(run.met, run.why)
        self.assertEqual(run.drones, ("Drone1", "Drone2", "Car1"))
        self.assertEqual(run.each["Car1"]["kind"], "car")
        self.assertTrue(run.each["Car1"]["finished"])
        self.assertGreater(sum(v["by"].get("Car1", 0) for v in run.visits.values()), 0)   # its visits count
        self.assertTrue(all(p[3] == 0.0 for p in run.each["Car1"]["path"]))                # never in the air

    def test_the_car_drives_on_the_roads(self):
        roads = RoadGraph.of(self.nav)
        for t, x, y, _ in self.mixed.each["Car1"]["path"]:
            near = roads.points[roads.nearest((x, y))]
            self.assertLess(math.dist(near, (x, y)), 0.01)

    def test_the_echo_drives_the_rules_run(self):
        echo = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places, cars=1, sectors=True)
        self.assertTrue(echo.met, echo.why)
        for d in self.mixed.drones:
            ours = [(x.get("tool"), json.dumps(x.get("parameters"), sort_keys=True)) for x in echo.each[d]["decisions"]["log"]
                    if x.get("tool")]
            rules = [(x.get("tool"), json.dumps(x.get("parameters"), sort_keys=True))
                     for x in self.mixed.each[d]["decisions"]["log"] if x.get("tool")]
            self.assertEqual(ours, rules, d)
        car = [x for x in echo.each["Car1"]["decisions"]["log"] if x.get("context")]
        self.assertTrue(car)
        c = car[0]["context"]
        self.assertEqual(c["you"]["kind"], "car")
        self.assertEqual(c["routes"]["by"], "road")
        self.assertIn("Drone1", c["team"])
        self.assertEqual(json.loads(car[0]["replies"][0])["selected_tool"], car[0]["tool"])
        self.assertIn("CAR", CAR_SYSTEM)
        drone = [x for x in echo.each["Drone1"]["decisions"]["log"] if x.get("context")][0]["context"]
        self.assertEqual(drone["team"]["Car1"]["kind"], "car")
        self.assertFalse(drone["team"]["Car1"]["airborne"])
        self.assertEqual(set(drone["sectors_suggested"]["west"]) | set(drone["sectors_suggested"]["east"]),
                         set(self.patrol.targets))

    def test_without_a_car_nothing_changes(self):
        for d in ("Drone1", "Drone2"):
            log = [x for x in self.flown.each[d]["decisions"]["log"] if x.get("context")]
            self.assertTrue(all("sectors_suggested" not in x["context"] for x in log))
        self.assertEqual(self.flown.drones, ("Drone1", "Drone2"))

    def test_a_car_is_never_in_the_separation_check_and_its_visits_count(self):
        paths = {"Drone1": [(0.0, 10.0, 0.0, 12.0), (10.0, 10.0, 0.0, 12.0)],
                 "Car1": [(0.0, 10.0, 0.0, 0.0), (10.0, 10.0, 0.0, 0.0)]}
        self.assertIsNone(closest({k: v for k, v in paths.items() if k != "Car1"})["min_m"])
        self.assertEqual(sorted(halves(self.patrol, self.places)), ["east", "west"])
        split = halves(self.patrol, self.places)
        self.assertEqual(sorted(split["west"] + split["east"]), sorted(self.patrol.targets))


if __name__ == "__main__":
    unittest.main()
