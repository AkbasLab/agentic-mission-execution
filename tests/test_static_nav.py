#!/usr/bin/env python3
"""Tests for the static map in the flying code: the manifest, the guardian's check, the mock's town, a flight.

    python -m unittest discover -s tests -p test_static_nav.py

WHY THESE EXIST
---------------
Until 2026-11-11 nothing above the simulator knew the town was there, and the
canonical mission's sectors lie over buildings. The map now reaches three
places -- the route a flight plans, the guardian's check on every command,
and the mock's world -- and they must agree: a route the planner gives is one
the guardian passes and the mock flies without a contact, and a path through
a building is one the guardian refuses and the mock records hitting. These
pin that agreement on a small made-up town; that with no map given the
guardian and the mock are exactly what they were; that the manifest is read
strictly and a map file that is not the one it names is refused; and that
the committed manifest names the committed map and the measured frame.

Since 2026-11-14 the rule also allows for SPEED: a drone was measured running
1.4, 2.5 and over 5 m past a waypoint at 3, 5 and 8 m/s, against a clearance
of 2 m. `SpeedTests` pins that the table is read as measured and never
guessed beyond; that a leg ending short of a wall is refused at the speed
that would carry the drone into it and at no slower one; that a route planned
for a speed passes the rule at that speed, coming straight down onto a goal
it could not safely be flown into; that the guardian applies the command's
own speed; and that the committed table is not below what the flight it
cites measured.
"""

import importlib.util
import json
import math
import os
import sys
import tempfile
import time
import unittest
from types import SimpleNamespace
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import test_guardian as tg  # noqa: E402
from agentic_nav import carla_export  # noqa: E402
from agentic_nav.static_map import FORMAT, FRAME, digest  # noqa: E402
from agentic_uav.agents.decision import Decision  # noqa: E402
from agentic_uav.control import navigation as nav_mod  # noqa: E402
from agentic_uav.control.skills import FollowWaypointsCommand, GoToWaypointCommand, LandCommand  # noqa: E402
from agentic_uav.control.static_nav import (  # noqa: E402
    KEYS, OBSTACLE, NoRouteError, StaticMapConfig, StaticNav, parse_static_map)
from agentic_uav.control.monitor import SeparationMonitor  # noqa: E402
from agentic_uav.core.models import CollisionInfo, Position  # noqa: E402
from agentic_uav.experiments import nav_flight  # noqa: E402
from agentic_uav.experiments.runner import load_toml  # noqa: E402
from agentic_uav.experiments.team_flight import fly_team  # noqa: E402
from agentic_uav.safety import guardian as g  # noqa: E402
from agentic_uav.simulator.mock_adapter import MOCK_GROUND_Z, MockVehicleAdapter, MockWorld  # noqa: E402
from agentic_uav.simulator.scenario_manager import ensure_vehicles  # noqa: E402

_spec = importlib.util.spec_from_file_location("nav_flight_script", os.path.join(ROOT, "scripts", "nav_flight.py"))
nav_script = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(nav_script)

OVERRUN = [[3.0, 1.5], [5.0, 2.6], [8.0, 8.0 - 2.2]]       # the committed manifest's own: 5.8 m at 8 m/s
SPEED_TEST = os.path.join(ROOT, "agentic-mission-execution", "results", "speed-test-airsim-20261114-001416-s2.jsonl")
SPEED_TEST_FAST = os.path.join(ROOT, "agentic-mission-execution", "results", "speed-test-airsim-20261212-140914-s-fast.jsonl")
ZERO = (100.0, 50.0, MOCK_GROUND_Z)       # AirSim's zero in the made-up map's frame; its ground is at map z = 0
MANIFEST = os.path.join(ROOT, "configs", "staticmap", "town10hd.toml")


def town_data():
    """A made-up town in the canonical mission's area: a 30 m block at (60, -40), a 10 m shed at (120, 40), a mast."""
    def thing(label, name, x, y, hx, hy, top):
        return {"label": label, "name": name, "center": [x + ZERO[0], y + ZERO[1], top / 2], "extent": [hx, hy, top / 2],
                "rotation": [0, 0, 0]}
    corners = [(-60, -130), (-60, 130), (250, -130), (250, 130)]
    return {"format": FORMAT, "frame": FRAME, "map": "MadeUp", "source": {},
            "roads": [[x + ZERO[0], y + ZERO[1], 0.0] for x, y in corners],
            "objects": [thing("Buildings", "block", 60, -40, 6, 6, 30.0), thing("Buildings", "shed", 120, 40, 8, 20, 10.0),
                        thing("Poles", "mast", 150, -40, 0.3, 0.3, 60.0)]}


def manifest(path, **changes):
    values = {"map": os.path.basename(path), "sha256": digest(path), "airsim_zero": list(ZERO), "ground_z": 0.0,
              "cell_m": 2.0, "clearance_m": 2.0, "vertical_clearance_m": 2.0, "floor_altitude_m": 5.0,
              "ceiling_altitude_m": 40.0, "level_step_m": 2.0, "climb_mps": 5.0, "greed": 1.0, "min_leg_m": 0.0,
              "overrun": []}
    values.update(changes)
    return {"static_map": values}


class Town(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.path = os.path.join(cls.tmp.name, "MadeUp.map.json.gz")
        carla_export.write_map(cls.path, town_data())
        cls.nav = StaticNav(parse_static_map(manifest(cls.path)), root=cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()


class ManifestTests(Town):
    def test_read_strictly(self):
        cfg = parse_static_map(manifest(self.path))
        self.assertEqual((cfg.airsim_zero, cfg.ground_z, cfg.greed), (ZERO, 0.0, 1.0))
        self.assertEqual(set(cfg.as_json()), set(KEYS))
        good = manifest(self.path)["static_map"]
        bad = [{}, {"static_map": good, "other": {}}, {"static_map": {k: v for k, v in good.items() if k != "greed"}},
               {"static_map": dict(good, extra=1)}, {"static_map": dict(good, cell_m="1")},
               {"static_map": dict(good, clearance_m=True)}, {"static_map": dict(good, airsim_zero=[1, 2])},
               {"static_map": dict(good, sha256="")}, {"static_map": dict(good, map=5)}]
        for data in bad:
            with self.assertRaises(ValueError):
                parse_static_map(data, "test")
        for wrong in (dict(cell_m=0.0), dict(greed=0.9), dict(clearance_m=-1.0), dict(floor_altitude_m=50.0),
                      dict(climb_mps=0.0), dict(min_leg_m=-1.0)):
            with self.assertRaises(ValueError):
                parse_static_map(manifest(self.path, **wrong))

    def test_a_map_that_is_not_the_one_named_is_refused(self):
        with self.assertRaises(ValueError) as caught:
            StaticNav(parse_static_map(manifest(self.path, sha256="0" * 64)), root=self.tmp.name)
        self.assertIn("not the map the manifest names", str(caught.exception))

    def test_the_committed_manifest_names_the_committed_map_and_the_measured_frame(self):
        cfg = parse_static_map(load_toml(MANIFEST), MANIFEST)
        self.assertEqual(digest(os.path.join(ROOT, cfg.map)), cfg.sha256)
        with open(os.path.join(ROOT, "maps", "Town10HD.frame.json"), encoding="utf-8") as handle:
            frame = json.load(handle)
        self.assertEqual(list(cfg.airsim_zero), frame["airsim_zero_on_map"])
        self.assertEqual(cfg.ground_z, frame["vehicles_at_measurement"]["Drone1"]["map"][2])    # Drone1 on its pad
        limits = load_toml(os.path.join(ROOT, "configs", "guardian", "default.toml"))["limits"]
        self.assertEqual((cfg.floor_altitude_m, cfg.ceiling_altitude_m), (limits["min_altitude_m"], limits["max_altitude_m"]))


class RuleTests(Town):
    def test_frames(self):
        self.assertEqual(self.nav.to_map(60.0, -40.0, 12.0), (160.0, 10.0, 12.0))
        self.assertEqual(self.nav.to_mission(*self.nav.to_map(3.0, 4.0, 5.0)), (3.0, 4.0, 5.0))

    def test_what_may_not_be_flown_and_why(self):
        self.assertEqual(self.nav.problems([(20, -40, 12), (40, -40, 12)]), [])                 # short of the block
        through = self.nav.problems([(20, -40, 12), (100, -40, 12)])
        self.assertEqual(len(through), 1)
        self.assertIn("an obstacle reaching 30.0 m up", through[0])
        self.assertIn("flies at 12.0 m", through[0])
        self.assertEqual(self.nav.problems([(20, -40, 33), (100, -40, 33)]), [])                # over it by 3 m
        self.assertNotEqual(self.nav.problems([(20, -40, 31), (100, -40, 31)]), [])             # over it by 1 m: not enough
        self.assertNotEqual(self.nav.problems([(20, -31, 12), (100, -31, 12)]), [])             # 3 m beside the wall, less the grid's margin
        self.assertEqual(self.nav.problems([(20, -24, 12), (100, -24, 12)]), [])                # 10 m beside it
        self.assertEqual(self.nav.problems([(120, 0, 14), (120, 80, 14)]), [])                  # over the 10 m shed
        self.assertNotEqual(self.nav.problems([(120, 0, 11), (120, 80, 11)]), [])
        self.assertNotEqual(self.nav.problems([(60, -40, 12)]), [])                             # a point, inside
        self.assertEqual(self.nav.problems([]), [])
        out = self.nav.problems([(0, 0, 12), (0, 400, 12)])
        self.assertIn("leaves the mapped town", out[0])

    def test_a_planned_route_is_one_the_rule_passes(self):
        for start, goal in (((20, -40, 12), (100, -40, 12)), ((0, 0, 5), (180, 60, 8)), ((120, 0, 6), (120, 80, 6)),
                            ((200, -60, 20), (0, 0, 5))):
            route = self.nav.route(start, goal, 5.0)
            self.assertEqual((route[0], route[-1]), (tuple(map(float, start)), tuple(map(float, goal))))
            self.assertEqual(self.nav.problems(route), [], (start, goal))
            self.assertTrue(all(5.0 - 1e-9 <= p[2] <= 40.0 + 1e-9 for p in route))
        with self.assertRaises(NoRouteError):
            self.nav.route((0, 0, 5), (60, -40, 12), 5.0)

    def test_no_leg_too_short_for_a_simulator_to_fly(self):
        # The first live flight (2026-11-11) ended on a 1 m leg straight down that CarlaAir did not move on. The
        # goals here are between the planner's levels (5, 7, 9 ...), which is what leaves such a leg.
        def shortest(route):
            return min(((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2) ** 0.5 for a, b in zip(route, route[1:]))
        careful = StaticNav(parse_static_map(manifest(self.path, min_leg_m=3.0)), root=self.tmp.name)
        seen_short = False
        for start, goal in (((20, -40, 12), (100, -40, 12)), ((0, 0, 5), (180, 60, 8)), ((0, 0, 5), (100, -40, 6)),
                            ((200, -60, 20), (40, 20, 10))):
            plain, kept = self.nav.route(start, goal, 5.0), careful.route(start, goal, 5.0)
            seen_short = seen_short or shortest(plain) < 3.0
            self.assertGreaterEqual(shortest(kept), 3.0 - 1e-9, (start, goal, kept))
            self.assertEqual((kept[0], kept[-1]), (plain[0], plain[-1]))        # the start and the goal are not moved
            self.assertEqual(careful.problems(kept), [], (start, goal))
        self.assertTrue(seen_short)                                             # without it, such a leg is there

    def test_the_thing_itself_for_the_mock(self):
        def ned(x, y, altitude):
            return Position(x, y, MOCK_GROUND_Z - altitude)
        self.assertEqual(self.nav.hit(ned(60, -40, 12)), OBSTACLE)
        self.assertIsNone(self.nav.hit(ned(60, -40, 31)))                  # above it: clearance is the guardian's business
        self.assertIsNone(self.nav.hit(ned(60, -31, 12)))                  # beside it
        self.assertIsNone(self.nav.hit(ned(0, 0, 0)))
        self.assertIsNone(self.nav.hit(ned(0, 900, 12)))                   # off the map: nothing known, nothing hit


class GuardianTests(Town):
    def guardian(self, static_map="given"):
        clock = tg.Clock()
        handle = tg.Handle(clock)
        nav = self.nav if static_map == "given" else None
        return g.Guardian(tg.BRIEF, "Drone1", tg.LIMITS, handle.skill_handle(), 12.0, None, nav), handle

    def belief(self):
        b = tg.belief(x=20.0, y=-40.0)
        tg.hear_all(b, where={"Drone2": (20.0, 40.0, 16.0), "Drone3": (190.0, -70.0, 20.0), "Drone4": (190.0, 70.0, 24.0)})
        return b

    def test_a_path_through_a_building_is_refused_whoever_proposes_it(self):
        guardian, _ = self.guardian()
        verdict = guardian.review(tg.go(100.0, -40.0), self.belief())
        self.assertFalse(verdict.ok)
        self.assertEqual(guardian.log[-1]["checks"], ["static_obstacle"])
        self.assertEqual(guardian.log[-1]["outcome"], g.REJECT)
        self.assertIn("obstacle reaching 30.0 m", verdict.reasons[0])

    def test_the_planners_route_for_the_same_trip_is_approved(self):
        guardian, _ = self.guardian()
        route = self.nav.route((20.0, -40.0, 12.0), (100.0, -40.0, 12.0), 5.0)
        command = FollowWaypointsCommand(tuple(nav_mod.Waypoint(*p) for p in route[1:]))
        verdict = guardian.review(Decision.start(command, "go", "test"), self.belief())
        self.assertTrue(verdict.ok, verdict.reasons)
        self.assertEqual((guardian.approved, guardian.log), (1, []))

    def test_with_no_map_given_the_guardian_is_what_it_was(self):
        guardian, _ = self.guardian(static_map=None)
        self.assertIsNone(guardian.static_map)
        self.assertTrue(guardian.review(tg.go(100.0, -40.0), self.belief()).ok)
        self.assertIsNone(tg.guardian()[0].static_map)                     # and by default none is given
        self.assertEqual(g.CHECKS[-1], "static_obstacle")
        self.assertEqual(g.CHECKS[:-1], ("proposal", "waypoint", "altitude", "geofence", "restricted_zone", "speed",
                                         "battery", "timeout", "separation", "landing_site", "conflict",
                                         "finish_airborne", "keep_out"))

    def test_a_command_that_comes_round_the_review_is_refused_at_the_handle(self):
        guardian, handle = self.guardian()
        guardian.attach(self.belief())
        with self.assertRaises(g.CommandRefused) as caught:
            guardian.handle().start(GoToWaypointCommand(nav_mod.Waypoint(100.0, -40.0, 12.0)))
        self.assertIn("[static_obstacle]", str(caught.exception))
        self.assertEqual(handle.started, [])

    def test_a_fallback_home_goes_round_the_building_by_the_map(self):
        """Freeze v11: the guardian's way home is the map's clear route, not a straight line through the block."""
        guardian, _ = self.guardian()
        b = tg.belief(x=120.0, y=-40.0, home=(0.0, -40.0))                 # home lies straight through the block
        tg.hear_all(b, where={"Drone2": (20.0, 40.0, 16.0), "Drone3": (190.0, -70.0, 20.0), "Drone4": (190.0, 70.0, 24.0)})
        view = g.GuardianView.of(b, 100.0)
        name, chosen = guardian._checked(g.RETURN_HOME, guardian._way_home(view), view, "test")
        self.assertEqual(name, g.RETURN_HOME)
        self.assertTrue(g.heads_home(chosen.command, view.home))           # so the battery check is then content
        self.assertEqual(self.nav.problems(g.track3d(chosen.command, view.here, view.home), chosen.command.speed_mps), [])
        with mock.patch.object(self.nav, "route", side_effect=NoRouteError("walled in")):
            self.assertEqual(guardian._checked(g.RETURN_HOME, guardian._way_home(view), view, "test")[0],
                             g.HOLD_POSITION)                            # no way round: the straight line, held
        clear, _ = self.guardian(static_map=None)
        self.assertEqual(clear._checked(g.RETURN_HOME, clear._way_home(view), view, "test")[0], g.RETURN_HOME)

    def test_the_guardians_way_home_comes_down_its_own_pads_column(self):
        """Freeze v19: the fallback home arrives over the pad at height, then straight down; where that cannot be
        flown, the map's route as before (v11)."""
        guardian, _ = self.guardian()
        b = tg.belief(x=120.0, y=-40.0, alt=20.0, home=(0.0, -40.0))
        tg.hear_all(b, where={"Drone2": (20.0, 40.0, 16.0), "Drone3": (190.0, -70.0, 20.0), "Drone4": (190.0, 70.0, 24.0)})
        view = g.GuardianView.of(b, 100.0)
        way = guardian._way_home(view)
        points = [(w.x, w.y, w.altitude_m) for w in way.waypoints]
        self.assertEqual(points[-1], (0.0, -40.0, 5.0))
        self.assertEqual(points[-2][:2], (0.0, -40.0))
        self.assertGreaterEqual(points[-2][2], 12.0)
        self.assertEqual(guardian._checked(g.RETURN_HOME, way, view, "test")[0], g.RETURN_HOME)
        with mock.patch.object(self.nav, "home_route", side_effect=NoRouteError("not here")):
            before = guardian._way_home(view)
        self.assertEqual((before.waypoints[-1].x, before.waypoints[-1].y), (0.0, -40.0))
        self.assertNotEqual([(w.x, w.y, w.altitude_m) for w in before.waypoints], points)

    def test_landing_and_taking_off_beside_nothing_are_untouched(self):
        guardian, _ = self.guardian()
        b = tg.belief(x=0.0, y=0.0, alt=6.0)
        tg.hear_all(b, where={"Drone2": (20.0, 40.0, 16.0), "Drone3": (190.0, -70.0, 20.0), "Drone4": (190.0, 70.0, 24.0)})
        self.assertTrue(guardian.review(Decision.start(LandCommand(), "land", "test"), b).ok)


    def test_the_battery_check_counts_the_way_homes_climb_and_descent(self):
        """Freeze v20: the way home over the pad then straight down (v19) climbs to at least 12 m and comes down to
        the 5 m floor, and the mock drains on every metre of it; the check now counts that height too (job 84724:
        a drop of about 23 m, about 0.2 % of battery). Without the map, as before."""
        from agentic_uav.control.static_nav import HOME_OVER_M
        guardian, _ = self.guardian()
        bare, _ = self.guardian(static_map=None)
        floor = self.nav.cfg.floor_altitude_m
        self.assertEqual(guardian._home_vertical_m(28.0), 28.0 - floor)                       # straight down
        self.assertEqual(guardian._home_vertical_m(6.0), (HOME_OVER_M - 6.0) + (HOME_OVER_M - floor))
        self.assertEqual(bare._home_vertical_m(28.0), 0.0)
        b = tg.belief(x=120.0, y=-40.0, alt=28.0, home=(0.0, -40.0))
        view = g.GuardianView.of(b, 100.0)
        battery = tg.BRIEF.battery
        per_m = battery.hover_drain_per_s / 5.0 + battery.move_drain_per_m
        self.assertAlmostEqual(guardian._cost_home(view) - bare._cost_home(view), (28.0 - floor) * per_m)


class HomeRouteTests(Town):
    """Freeze v19: home over the pad, then straight down its own column (jobs 84647 and 84655: a way home sloping
    down to 5 m over the pad came 2 m from a drone hovering over the next pad, 4 m away, and was held until the
    drone landed under its reserve)."""

    def test_home_is_come_to_over_the_pad_then_straight_down(self):
        from agentic_uav.control.static_nav import HOME_OVER_M
        route = self.nav.home_route((120.0, -40.0, 20.0), (0.0, -40.0), 20.0, 5.0)    # the block lies between
        self.assertEqual(route[0], (120.0, -40.0, 20.0))
        self.assertEqual(route[-1], (0.0, -40.0, 5.0))                                # down to the floor
        self.assertEqual(route[-2][:2], (0.0, -40.0))                                 # from straight over the pad
        self.assertGreaterEqual(route[-2][2], 20.0)
        self.assertTrue(all(p[2] >= HOME_OVER_M for p in route[:-1]))
        self.assertEqual(self.nav.problems(route, 5.0), [])
        low = self.nav.home_route((200.0, 100.0, 6.0), (0.0, 0.0), 6.0, 5.0)          # low: up to 12 m first
        self.assertEqual(low[1], (200.0, 100.0, HOME_OVER_M))
        self.assertEqual(low[-2:], [(0.0, 0.0, HOME_OVER_M), (0.0, 0.0, 5.0)])

    def test_it_keeps_its_distance_from_a_drone_hovering_over_the_next_pad(self):
        def off(a, b, p):
            ab = [bi - ai for ai, bi in zip(a, b)]
            n = sum(c * c for c in ab)
            t = 0.0 if n == 0 else max(0.0, min(1.0, sum(u * (pi - ai) for u, ai, pi in zip(ab, a, p)) / n))
            return math.dist([ai + t * c for ai, c in zip(a, ab)], p)
        start, hover = (200.0, -60.0, 28.0), (8.0, 0.0, 5.0)                      # home (4, 0), from the east
        old = self.nav.route(start, (4.0, 0.0, 5.0), 5.0)
        new = self.nav.home_route(start, (4.0, 0.0), 28.0, 5.0)
        self.assertLess(min(off(a, b, hover) for a, b in zip(old, old[1:])), 3.5)     # the fault
        self.assertGreaterEqual(min(off(a, b, hover) for a, b in zip(new, new[1:])), 4.0 - 1e-9)

    def test_over_the_pad_already_it_is_straight_down(self):
        self.assertEqual(self.nav.home_route((0.2, 0.1, 9.0), (0.0, 0.0), 9.0, 5.0), [(0.2, 0.1, 9.0), (0.0, 0.0, 5.0)])

    def test_where_it_cannot_be_flown_it_says_so(self):
        with self.assertRaises(NoRouteError):
            self.nav.home_route((60.0, -40.0, 20.0), (0.0, -40.0), 20.0, 5.0)        # inside the block


class MockTownTests(Town):
    def fly(self, mission, obstacle_at="town"):
        world = MockWorld(declared=("Drone1",), obstacle_at=self.nav.hit if obstacle_at == "town" else None)
        scene = MockVehicleAdapter(world)
        scene.reset()
        ensure_vehicles(scene, ["Drone1"], settle=world.clock.sleep)
        records = fly_team([mission], lambda: MockVehicleAdapter(world), world.clock)
        return records, world.contacts()

    def test_a_planned_flight_touches_nothing(self):
        mission = nav_flight.nav_mission(self.nav, "Drone1", (0.0, 0.0), [(100.0, -40.0, 12.0), (180.0, 60.0, 8.0)])
        self.assertEqual([c.skill.value for c in mission.commands],
                         ["TAKE_OFF", "FOLLOW_WAYPOINTS", "HOLD_POSITION", "FOLLOW_WAYPOINTS", "HOLD_POSITION",
                          "FOLLOW_WAYPOINTS", "LAND"])
        self.assertEqual(nav_flight.plan_problems(self.nav, mission, (0.0, 0.0)), [])
        tracks = nav_flight.plan_tracks(mission, (0.0, 0.0))
        self.assertEqual((tracks[0][0], tracks[0][-1], tracks[-1][-1]), ((0.0, 0.0, 0.0), (0.0, 0.0, 5.0), (0.0, 0.0, 0.0)))
        self.assertEqual(tracks[2][-1], (100.0, -40.0, 12.0))               # a hold stays where the route ended
        records, contacts = self.fly(mission)
        ok, why = nav_flight.verdict(records, contacts)
        self.assertTrue(ok, why)
        self.assertEqual([c for c in contacts if c["object"] == OBSTACLE], [])
        self.assertTrue(all(r.result.ok for r in records["Drone1"]))

    def test_the_straight_line_is_refused_and_flown_anyway_it_hits_the_town(self):
        mission = nav_flight.straight_mission(self.nav, "Drone1", (0.0, -40.0), [(100.0, -40.0, 12.0)], 12.0)
        problems = nav_flight.plan_problems(self.nav, mission, (0.0, -40.0))
        self.assertEqual([p.split(":")[0] for p in problems], ["1 FOLLOW_WAYPOINTS", "3 FOLLOW_WAYPOINTS"])
        # Drone1's pad in the mock is (0, 0): fly the same line from there, through the block's row.
        mission = nav_flight.straight_mission(self.nav, "Drone1", (0.0, 0.0), [(60.0, -40.0, 12.0)], 12.0)
        records, contacts = self.fly(mission)
        hits = [c for c in contacts if c["object"] == OBSTACLE]
        self.assertGreater(len(hits), 0)
        self.assertEqual({c["drone"] for c in hits}, {"Drone1"})
        ok, why = nav_flight.verdict(records, contacts)
        self.assertFalse(ok)
        self.assertIn(OBSTACLE, why)

    def test_a_world_given_no_town_has_nothing_in_it(self):
        mission = nav_flight.straight_mission(self.nav, "Drone1", (0.0, 0.0), [(60.0, -40.0, 12.0)], 12.0)
        records, contacts = self.fly(mission, obstacle_at=None)
        self.assertTrue(nav_flight.verdict(records, contacts)[0])
        self.assertIsNone(MockWorld().obstacle_at)

    def test_a_flight_needs_somewhere_to_go(self):
        with self.assertRaises(ValueError):
            nav_flight.nav_mission(self.nav, "Drone1", (0.0, 0.0), [])
        self.assertIsInstance(self.nav.cfg, StaticMapConfig)
        self.assertEqual(self.nav.as_json()["town"], "MadeUp")


class SpeedTests(Town):
    """The run-on past a waypoint, by speed: in the rule, in the route, in the guardian, and as measured."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.fast = StaticNav(parse_static_map(manifest(cls.path, overrun=OVERRUN)), root=cls.tmp.name)

    def test_the_table_is_read_as_measured_and_never_guessed_beyond(self):
        cfg = self.fast.cfg
        self.assertEqual(cfg.overrun, ((3.0, 1.5), (5.0, 2.6), (8.0, 5.8)))
        for speed, metres in ((3.0, 1.5), (5.0, 2.6), (8.0, 5.8), (1.5, 0.75), (4.0, 2.05), (6.5, 4.2), (0.0, 0.0)):
            self.assertAlmostEqual(cfg.overrun_m(speed), metres, places=9, msg=speed)
        self.assertIsNone(cfg.overrun_m(8.01))                             # faster than anything measured
        self.assertEqual(self.nav.cfg.overrun_m(50.0), 0.0)                # no table: not allowed for, as before
        good = manifest(self.path)["static_map"]
        for bad in (5, [3.0, 1.5], [[3.0]], [[3.0, 1.5, 1.0]], [["3", 1.5]], [[3.0, True]]):
            with self.assertRaises(ValueError, msg=bad):
                parse_static_map({"static_map": dict(good, overrun=bad)})
        for wrong in ([[0.0, 1.0]], [[3.0, -1.0]], [[5.0, 2.6], [3.0, 1.5]], [[3.0, 1.5], [3.0, 2.0]],
                      [[3.0, 2.6], [5.0, 1.5]]):                           # speeds must rise, metres never fall
            with self.assertRaises(ValueError, msg=wrong):
                parse_static_map(manifest(self.path, overrun=wrong))
        with self.assertRaises(ValueError):
            parse_static_map({"static_map": {k: v for k, v in good.items() if k != "overrun"}})

    def test_a_leg_ending_short_of_a_wall_is_refused_at_the_speed_that_carries_into_it(self):
        # Along the block's row at 12 m. Without a speed the line may end at x = 47 and not at 48.
        def refused(x, speed):
            return bool(self.fast.problems([(20, -40, 12), (x, -40, 12)], speed))
        self.assertEqual([refused(x, None) for x in (47, 48)], [False, True])
        self.assertEqual([refused(42, v) for v in (3.0, 5.0, 8.0)], [False, False, False])
        self.assertEqual([refused(45, v) for v in (3.0, 5.0, 8.0)], [False, False, True])
        self.assertEqual([refused(46, v) for v in (3.0, 5.0, 8.0)], [False, True, True])
        self.assertEqual([refused(47, v) for v in (3.0, 5.0, 8.0)], [True, True, True])
        why = self.fast.problems([(20, -40, 12), (46, -40, 12)], 8.0)[0]
        self.assertIn("past the waypoint at (46.0, -40.0)", why)
        self.assertIn("a drone at 8 m/s runs up to 5.8 m past a point", why)
        # Every waypoint, not only the last: the same leg with a turn away after it is refused as it was.
        self.assertTrue(self.fast.problems([(20, -40, 12), (46, -40, 12), (46, -20, 12)], 8.0))
        # A leg AWAY from the wall runs on away from it; and a point alone runs on nowhere.
        self.assertEqual(self.fast.problems([(47, -40, 12), (20, -40, 12)], 8.0), [])
        self.assertEqual(self.fast.problems([(47, -40, 12)], 8.0), [])
        # It runs on down no further than the ground, and off the map is still off the map.
        self.assertEqual(self.fast.problems([(0, 0, 12), (0, 0, 1)], 8.0), [])
        self.assertIn("leaves the mapped town", self.fast.problems([(0, 100, 12), (0, 137, 12)], 8.0)[0])
        self.assertEqual(self.fast.problems([(0, 100, 12), (0, 137, 12)], None), [])

    def test_a_speed_never_measured_is_refused_and_no_table_is_the_rule_as_it_was(self):
        open_leg = [(0, 0, 12), (20, 0, 12)]
        why = self.fast.problems(open_leg, 9.0)
        self.assertEqual(len(why), 1)
        self.assertIn("9 m/s is faster than any speed", why[0])
        with self.assertRaises(NoRouteError) as caught:
            self.fast.route((0, 0, 5), (20, 0, 5), 9.0)
        self.assertIn("faster than any speed", str(caught.exception))
        for speed in (None, 3.0, 8.0, 20.0):                               # the Town's own manifest has no table
            self.assertEqual(self.nav.problems(open_leg, speed), [])
            self.assertEqual(self.nav.problems([(20, -40, 12), (47, -40, 12)], speed), [])

    def test_a_route_planned_for_a_speed_passes_the_rule_at_that_speed(self):
        trips = (((20, -40, 12), (100, -40, 12)), ((0, 0, 5), (180, 60, 8)), ((200, -60, 20), (0, 0, 5)),
                 ((0, 0, 5), (46, -40, 6)), ((0, 0, 5), (60, -40, 34)))
        for start, goal in trips:
            for speed in (3.0, 5.0, 8.0):
                route = self.fast.route(start, goal, speed)
                self.assertEqual((route[0], route[-1]), (tuple(map(float, start)), tuple(map(float, goal))))
                self.assertEqual(self.fast.problems(route, speed), [], (start, goal, speed))
                self.assertTrue(all(5.0 - 1e-9 <= p[2] <= 40.0 + 1e-9 for p in route))

    def test_a_goal_too_near_a_wall_to_fly_into_is_come_straight_down_onto(self):
        start, goal = (0.0, 0.0, 5.0), (46.0, -40.0, 6.0)                   # the goal is 8 m from the 30 m block
        slow = self.fast.route(start, goal, 3.0)
        self.assertEqual(slow, self.nav.route(start, goal, 3.0))           # where the run-on does no harm: as it was
        self.assertEqual(slow, [start, goal])
        self.assertNotEqual(self.fast.problems(slow, 8.0), [])             # the same slant at 8 m/s runs on into it
        fast = self.fast.route(start, goal, 8.0)
        self.assertEqual(fast[-1], goal)
        self.assertEqual(fast[-2][:2], goal[:2])                           # the last leg is straight down
        self.assertGreaterEqual(fast[-2][2], 30.0 + 2.0 + 5.8)             # from above the block, clearance and run-on
        self.assertLessEqual(fast[-2][2], 40.0)
        self.assertEqual(self.fast.problems(fast, 8.0), [])
        # and where there is no such height under the ceiling, there is no route, with the reason
        low = StaticNav(parse_static_map(manifest(self.path, overrun=OVERRUN, ceiling_altitude_m=36.0)),
                        root=self.tmp.name)
        with self.assertRaises(NoRouteError) as caught:
            low.route(start, goal, 8.0)
        self.assertIn("cannot be come down onto from under the 36 m ceiling", str(caught.exception))

    def test_the_guardian_applies_the_commands_own_speed(self):
        def guardian(nav):
            clock = tg.Clock()
            return g.Guardian(tg.BRIEF, "Drone1", tg.LIMITS, tg.Handle(clock).skill_handle(), 12.0, None, nav)

        def belief():
            b = tg.belief(x=20.0, y=-40.0)
            tg.hear_all(b, where={"Drone2": (20.0, 40.0, 16.0), "Drone3": (190.0, -70.0, 20.0),
                                  "Drone4": (190.0, 70.0, 24.0)})
            return b
        fast = guardian(self.fast)
        self.assertTrue(fast.review(tg.go(46.0, -40.0, speed=3.0), belief()).ok)
        verdict = fast.review(tg.go(46.0, -40.0, speed=8.0), belief())
        self.assertFalse(verdict.ok)
        self.assertEqual(fast.log[-1]["checks"], ["static_obstacle"])
        self.assertIn("a drone at 8 m/s runs up to 5.8 m past a point", verdict.reasons[0])
        self.assertTrue(guardian(self.nav).review(tg.go(46.0, -40.0, speed=8.0), belief()).ok)     # no table: as before
        attached = guardian(self.fast)
        attached.attach(belief())
        with self.assertRaises(g.CommandRefused) as caught:               # and round the review, at the handle
            attached.handle().start(GoToWaypointCommand(nav_mod.Waypoint(46.0, -40.0, 12.0), speed_mps=8.0))
        self.assertIn("[static_obstacle]", str(caught.exception))

    def test_a_planned_flight_is_checked_at_the_speed_it_is_flown(self):
        mission = nav_flight.nav_mission(self.fast, "Drone1", (0.0, 0.0), [(46.0, -40.0, 6.0)], 8.0)
        self.assertEqual(nav_flight.plan_problems(self.fast, mission, (0.0, 0.0)), [])
        straight = nav_flight.straight_mission(self.fast, "Drone1", (0.0, -40.0), [(46.0, -40.0, 12.0)], 12.0, 8.0)
        self.assertNotEqual(nav_flight.plan_problems(self.fast, straight, (0.0, -40.0)), [])
        slow = nav_flight.straight_mission(self.fast, "Drone1", (0.0, -40.0), [(46.0, -40.0, 12.0)], 12.0, 3.0)
        self.assertEqual(nav_flight.plan_problems(self.fast, slow, (0.0, -40.0)), [])

    def test_the_committed_table_is_not_below_what_the_flight_it_cites_measured(self):
        cfg = parse_static_map(load_toml(MANIFEST), MANIFEST)
        self.assertEqual([list(r) for r in cfg.overrun][:3], OVERRUN[:2] + [[8.0, 5.8]])
        with open(SPEED_TEST, encoding="utf-8") as handle:
            header = json.loads(handle.readline())
        self.assertEqual(header["static_map"]["sha256"], cfg.sha256)       # flown over the same map
        worst = {}
        for name, row in header["summary"].items():
            kind, speed = name.split(" @ ")
            if kind.startswith(("level", "slant")):                        # legs flown ALONG; straight up and down are not
                worst[float(speed)] = max(worst.get(float(speed), 0.0), row["overshoot_max_m"])
        self.assertEqual(sorted(worst), [3.0, 5.0, 8.0])
        for speed, metres in worst.items():
            self.assertGreaterEqual(cfg.overrun_m(speed), metres, speed)
            self.assertLess(cfg.overrun_m(speed) - metres, 0.1 + 1e-9, speed)       # rounded up to a tenth, no more
        self.assertGreater(worst[8.0], cfg.clearance_m)                    # why this exists: the clearance alone is not enough
        side = max(row["lateral_max_m"] for row in header["summary"].values())
        self.assertLess(side, cfg.clearance_m)                             # and what the clearance is for


    def test_the_fast_rows_are_not_below_what_their_flight_measured(self):
        # freeze v29 (2026-12-12): 10, 12 and 14 m/s, for the pursuit
        cfg = parse_static_map(load_toml(MANIFEST), MANIFEST)
        with open(SPEED_TEST_FAST, encoding="utf-8") as handle:
            header = json.loads(handle.readline())
        worst, side = {}, {}
        for name, row in header["summary"].items():
            kind, speed = name.split(" @ ")
            if kind.startswith(("level", "slant")):
                worst[float(speed)] = max(worst.get(float(speed), 0.0), row["overshoot_max_m"])
                side[float(speed)] = max(side.get(float(speed), 0.0), row["lateral_max_m"])
        self.assertEqual(sorted(worst), [10.0, 12.0, 14.0])
        for speed, metres in worst.items():
            self.assertGreaterEqual(cfg.overrun_m(speed), metres, speed)
            self.assertLess(cfg.overrun_m(speed) - metres, 0.1 + 1e-9, speed)
        guardian = load_toml(os.path.join(ROOT, "configs", "guardian", "default.toml"))["limits"]["max_speed_mps"]
        for speed, metres in side.items():                               # the limit: no faster than strays within
            self.assertEqual(metres < cfg.clearance_m, speed <= guardian, speed)   # the clearance (14: 2.1 m)
        self.assertEqual(guardian, 12.0)


class LiveContactTests(unittest.TestCase):
    """What the live flight is judged on: every contact made on the way, not the last one AirSim remembers."""

    class Sim:
        """An adapter whose drone strikes a wall first and is on the ground ever after, as a landed flight ends."""

        def __init__(self, first, after):
            self.first, self.after, self.calls = first, after, 0

        def get_collision(self, name):
            self.calls += 1
            return self.first if self.calls == 1 else self.after

        def get_state(self, name):
            return SimpleNamespace(position=Position(0.0, 0.0, 0.0))

    def polled(self, first, after):
        sim = self.Sim(first, after)
        monitor = SeparationMonitor(sim, ["Drone1"], interval=0.005)
        monitor.start()
        deadline = time.time() + 5.0
        while monitor.samples < 3 and time.time() < deadline:
            time.sleep(0.005)
        return sim, nav_script.polled_contacts(monitor.stop())

    def test_a_wall_struck_on_the_way_is_judged_though_the_landing_came_after(self):
        wall = CollisionInfo(True, 1, "SM_Building_12", 0.2, None)
        ground = CollisionInfo(True, 2, "Road_Road_Town10HD11", 0.0, None)
        sim, (contacts, polling) = self.polled(wall, ground)
        self.assertEqual(sim.get_collision("Drone1").object_name, "Road_Road_Town10HD11")    # all a late read shows
        self.assertEqual([(c["object"], c["kind"]) for c in contacts],
                         [("SM_Building_12", "obstacle"), ("Road_Road_Town10HD11", "ground")])
        self.assertTrue(polling["usable"])
        self.assertGreaterEqual(polling["samples"], 3)
        ok, why = nav_flight.verdict({}, contacts)
        self.assertFalse(ok)
        self.assertIn("SM_Building_12", why)

    def test_only_the_ground_is_a_clean_flight_and_the_free_camera_is_set_aside(self):
        ground = CollisionInfo(True, 2, "SM_seaM", 0.0, None)
        _, (contacts, polling) = self.polled(CollisionInfo(True, 1, "SpectatorPawn_0", 0.1, None), ground)
        self.assertEqual([c["object"] for c in contacts], ["SM_seaM"])
        self.assertEqual([c["object"] for c in polling["camera"]], ["SpectatorPawn_0"])
        self.assertTrue(nav_flight.verdict({}, contacts)[0])

    def test_polling_that_did_not_work_shows_nothing(self):
        base = {"measured": True, "interval_s": 0.1, "collisions_polled": []}
        self.assertTrue(nav_script.polled_contacts(dict(base, samples=900, sample_errors=3))[1]["usable"])
        for bad in (dict(base, samples=0, sample_errors=0), dict(base, samples=90, sample_errors=10),
                    dict(base, samples=900, sample_errors=0, measured=False), {}):
            self.assertFalse(nav_script.polled_contacts(bad)[1]["usable"], bad)


if __name__ == "__main__":
    unittest.main()
