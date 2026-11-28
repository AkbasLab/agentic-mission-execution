#!/usr/bin/env python3
"""Tests for measuring a flight from where the drone was: speed, climb, overshoot; and for the speed test's plan.

    python -m unittest discover -s tests -p test_flight_metrics.py

WHY THESE EXIST
---------------
The route planner's flying speed and climb rate were assumed, and the
clearance it keeps is smaller than an overshoot an earlier phase saw. The
speed test measures all three from the drone's positions, and its numbers
will be quoted and used to set the planner's. So the measuring is tested
against flights whose answers are known by construction: a drone that speeds
up, cruises below the speed commanded, runs past its waypoint and comes back,
and strays to one side by a known amount. And the plan it flies -- which legs,
in which order, along a line checked to be clear -- is pinned, because a test
flight that strikes a building measures nothing.
"""

import contextlib
import gzip
import importlib.util
import io
import json
import math
import os
import sys
import tempfile
import time
import unittest
from types import SimpleNamespace

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import test_static_nav as town  # noqa: E402
from agentic_nav import carla_export  # noqa: E402
from agentic_nav.flight_metrics import MIN_DT_S, Sample, from_knots, kind_of, leg_metrics, summarise  # noqa: E402
from agentic_uav.control.static_nav import StaticNav, parse_static_map  # noqa: E402
from agentic_uav.core.clock import RealClock  # noqa: E402
from agentic_uav.simulator.mock_adapter import MockVehicleAdapter, MockWorld  # noqa: E402
from agentic_uav.simulator.scenario_manager import ensure_vehicles  # noqa: E402

_spec = importlib.util.spec_from_file_location("speed_test_script", os.path.join(ROOT, "scripts", "speed_test.py"))
script = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(script)


def flight():
    """A level leg (0,0,10) -> (40,0,10), t = 100..112: 2 s speeding up to 4 m/s, cruising, 1.5 m past the end at
    t = 111, back on it at t = 112, held there; 0.4 m to one side in the middle."""
    knots = [(100.0, (0.0, 0.0, 10.0)), (102.0, (4.0, 0.0, 10.0)), (106.0, (20.0, 0.4, 10.0)), (110.0, (36.0, 0.0, 10.0)),
             (111.0, (41.5, 0.0, 10.0)), (112.0, (40.0, 0.0, 10.0)), (116.0, (40.0, 0.0, 10.0))]
    return from_knots(knots, 0.05)


class MetricsTests(unittest.TestCase):
    def test_the_exact_trace_as_a_sampler_sees_it(self):
        s = from_knots([(0.0, (0.0, 0.0, 0.0)), (1.0, (2.0, 0.0, 0.0)), (1.0, (2.0, 0.0, 0.0)), (2.0, (2.0, 0.0, 4.0))], 0.25)
        self.assertEqual((s[0].p, s[-1].p, s[-1].t), ((0.0, 0.0, 0.0), (2.0, 0.0, 4.0), 2.0))
        self.assertEqual(len(s), 9)
        self.assertAlmostEqual(s[2].x, 1.0)
        self.assertEqual(from_knots([]), [])

    def test_a_leg_measured_from_positions_not_from_the_command(self):
        m = leg_metrics(flight(), (0.0, 0.0, 10.0), (40.0, 0.0, 10.0), 100.0, 112.0, settle_s=3.0)
        self.assertEqual((m["length_m"], m["climb_m"], m["duration_s"]), (40.0, 0.0, 12.0))
        self.assertAlmostEqual(m["mean_speed_mps"], 40.0 / 12.0, places=3)        # what the leg should be costed at
        self.assertAlmostEqual(m["cruise_speed_mps"], 4.0, delta=0.02)            # what it held, not the 5 commanded
        self.assertAlmostEqual(m["climb_rate_mps"], 0.0, delta=0.01)
        self.assertAlmostEqual(m["overshoot_m"], 1.5, delta=0.01)                 # 1.5 m past the end
        self.assertAlmostEqual(m["lateral_m"], 0.4, delta=0.01)
        self.assertEqual((m["arrival_error_m"], m["settle_error_m"]), (0.0, 0.0))

    def test_an_overshoot_after_the_skill_ended_is_still_seen(self):
        knots = [(0.0, (0.0, 0.0, 10.0)), (8.0, (40.0, 0.0, 10.0)), (9.0, (42.8, 0.0, 10.0)), (11.0, (40.5, 0.0, 10.0))]
        m = leg_metrics(from_knots(knots), (0.0, 0.0, 10.0), (40.0, 0.0, 10.0), 0.0, 8.0, settle_s=3.0)
        self.assertAlmostEqual(m["overshoot_m"], 2.8, delta=0.01)                 # Phase 4's 2.8 m, a second after arrival
        self.assertAlmostEqual(m["settle_error_m"], 0.5, delta=0.01)
        self.assertEqual(leg_metrics(from_knots(knots), (0.0, 0.0, 10.0), (40.0, 0.0, 10.0), 0.0, 8.0, settle_s=0.0)["overshoot_m"], 0.0)

    def test_a_climb_a_descent_and_a_slant(self):
        up = from_knots([(0.0, (0.0, 0.0, 10.0)), (6.0, (0.0, 0.0, 25.0))])
        self.assertAlmostEqual(leg_metrics(up, (0, 0, 10), (0, 0, 25), 0.0, 6.0)["climb_rate_mps"], 2.5, delta=0.01)
        down = from_knots([(0.0, (0.0, 0.0, 25.0)), (10.0, (0.0, 0.0, 10.0))])
        self.assertAlmostEqual(leg_metrics(down, (0, 0, 25), (0, 0, 10), 0.0, 10.0)["climb_rate_mps"], -1.5, delta=0.01)
        slant = from_knots([(0.0, (0.0, 0.0, 10.0)), (10.0, (40.0, 0.0, 25.0))])
        m = leg_metrics(slant, (0, 0, 10), (40, 0, 25), 0.0, 10.0)
        self.assertAlmostEqual(m["cruise_speed_mps"], math.hypot(40, 15) / 10.0, delta=0.01)
        self.assertAlmostEqual(m["climb_rate_mps"], 1.5, delta=0.01)
        self.assertEqual([kind_of((0, 0, 10), b) for b in ((40, 0, 10), (0, 0, 25), (40, 0, 25))], ["level", "climb", "slant up"])
        self.assertEqual([kind_of((0, 0, 25), b) for b in ((0, 0, 10), (40, 0, 10))], ["descent", "slant down"])

    def test_noise_between_two_close_samples_is_not_a_speed(self):
        samples = [Sample(0.0, 0.0, 0.0, 10.0), Sample(0.001, 0.05, 0.0, 10.0)]          # 5 cm in a millisecond
        samples += [Sample(t / 10.0, 4.0 * t / 10.0, 0.0, 10.0) for t in range(1, 101)]
        m = leg_metrics(samples, (0, 0, 10), (40, 0, 10), 0.0, 10.0)
        self.assertAlmostEqual(m["cruise_speed_mps"], 4.0, delta=0.05)
        self.assertGreater(MIN_DT_S, 0.1)

    def test_what_cannot_be_measured_says_so(self):
        for bad in (dict(a=(0, 0, 10), b=(0, 0, 10), t0=100.0, t1=112.0), dict(a=(0, 0, 10), b=(40, 0, 10), t0=112.0, t1=100.0),
                    dict(a=(0, 0, 10), b=(40, 0, 10), t0=500.0, t1=510.0)):
            with self.assertRaises(ValueError):
                leg_metrics(flight(), bad["a"], bad["b"], bad["t0"], bad["t1"])

    def test_legs_of_one_kind_together(self):
        rows = [leg_metrics(flight(), (0.0, 0.0, 10.0), (40.0, 0.0, 10.0), 100.0, 112.0),
                leg_metrics(from_knots([(0.0, (40.0, 0.0, 10.0)), (10.0, (0.0, 0.0, 10.0)), (13.0, (0.0, 0.0, 10.0))]),
                            (40.0, 0.0, 10.0), (0.0, 0.0, 10.0), 0.0, 10.0)]
        s = summarise(rows)
        self.assertEqual((s["legs"], s["overshoot_max_m"], s["lateral_max_m"]), (2, 1.5, 0.4))
        self.assertAlmostEqual(s["cruise_speed_mps"], 4.0, delta=0.02)


class PlanTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        path = os.path.join(cls.tmp.name, "MadeUp.map.json.gz")
        carla_export.write_map(path, town.town_data())
        cls.nav = StaticNav(parse_static_map(town.manifest(path)), root=cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_the_legs_flown_at_each_speed(self):
        legs = script.legs_for(40.0, 180.0, 10.0, 25.0, [3.0, 8.0])
        self.assertEqual([leg["kind"] for leg in legs[:6]], ["level", "level", "climb", "descent", "slant up", "slant down"])
        self.assertEqual([leg["speed_mps"] for leg in legs], [3.0] * 6 + [8.0] * 6)
        far = legs[0]["to"]
        self.assertAlmostEqual(far[0], -40.0)
        self.assertAlmostEqual(far[1], 0.0, places=9)
        for a, b in zip(legs, legs[1:]):
            self.assertEqual(a["to"], b["from"])                       # each leg starts where the last one ended
        self.assertEqual(legs[-1]["to"], (0.0, 0.0, 10.0))             # and the last one ends over the pad, low
        mission = script.mission_for(legs, 10.0)
        skills = [c.skill.value for c in mission.commands]
        self.assertEqual((skills[0], skills[-1], skills.count("GO_TO_WAYPOINT"), skills.count("HOLD_POSITION")),
                         ("TAKE_OFF", "LAND", 12, 13))
        self.assertEqual([c.speed_mps for c in mission.commands if c.skill.value == "GO_TO_WAYPOINT"], [3.0] * 6 + [8.0] * 6)

    def test_the_line_is_one_the_guardians_rule_passes_with_room_past_its_end(self):
        self.assertEqual(script.line_problems(self.nav, 40.0, 180.0, 10.0, 25.0), [])
        toward_the_block = math.degrees(math.atan2(-40.0, 60.0))                   # the 30 m block at (60, -40)
        self.assertNotEqual(script.line_problems(self.nav, 60.0, toward_the_block, 10.0, 25.0), [])
        self.assertNotEqual(script.line_problems(self.nav, 50.0, toward_the_block, 10.0, 25.0), [])   # it ends short, but not by 15 m
        self.assertEqual(script.choose_heading(self.nav, 40.0, 10.0, 25.0, None), 180.0)   # south first, away from the town
        self.assertIsNone(script.choose_heading(self.nav, 60.0, 10.0, 25.0, toward_the_block))
        self.assertEqual(script.choose_heading(self.nav, 40.0, 10.0, 25.0, 90.0), 90.0)
        self.assertIsNone(script.choose_heading(self.nav, 400.0, 10.0, 25.0, None))        # nothing that long fits on the map


class LivePathTests(unittest.TestCase):
    """The code only a live flight runs, run here against a stand-in: the first live speed test died in it."""

    def test_the_sampler_starts_samples_and_stops(self):
        class Adapter:
            calls = 0

            def get_pose(self, name):
                Adapter.calls += 1
                if Adapter.calls == 3:
                    raise RuntimeError("one read fails")
                return SimpleNamespace(x=1.0, y=2.0, z=3.0)

        sampler = script.Sampler(Adapter(), RealClock())
        sampler.start()
        deadline = time.time() + 5.0
        while len(sampler.raw) < 5 and time.time() < deadline:
            time.sleep(0.01)
        sampler.stop()                                         # this line raised TypeError on 2026-11-14
        self.assertGreaterEqual(len(sampler.raw), 5)
        self.assertEqual(sampler.errors, 1)                    # a failed read is counted, and the sampling goes on
        self.assertEqual(sampler.raw[0][1:], (1.0, 2.0, 3.0))
        self.assertEqual(sorted(t for t, *_ in sampler.raw), [t for t, *_ in sampler.raw])
        taken = len(sampler.raw)
        time.sleep(0.15)
        self.assertEqual(len(sampler.raw), taken)              # stopped means stopped

    def test_a_whole_flight_down_the_live_path_writes_its_results(self):
        # The mock's world on the REAL clock, handed to the script as if it were CarlaAir: the sampler, the
        # collision monitor and everything after the flight run exactly as they do live. Short legs, to keep it brief.
        with tempfile.TemporaryDirectory() as tmp:
            map_path = os.path.join(tmp, "MadeUp.map.json.gz")
            carla_export.write_map(map_path, town.town_data())
            values = town.manifest(map_path)["static_map"]
            values["map"] = map_path.replace("\\", "/")
            manifest = os.path.join(tmp, "madeup.toml")
            with open(manifest, "w", encoding="utf-8") as handle:
                handle.write("[static_map]\n" + "".join(f"{k} = {json.dumps(v)}\n" for k, v in values.items()))

            def stand_in(sim, host, port, nav):
                world = MockWorld(declared=("Drone1",), clock=RealClock(), obstacle_at=nav.hit)
                scene = MockVehicleAdapter(world)
                scene.reset()
                layout = ensure_vehicles(scene, ["Drone1"], settle=world.clock.sleep)
                return scene, (lambda: MockVehicleAdapter(world)), world.clock, layout, None     # no world: "live"

            out = os.path.join(tmp, "out")
            keep = (script.prepare, script.HOLD_S)
            script.prepare, script.HOLD_S = stand_in, 0.3
            try:
                with contextlib.redirect_stdout(io.StringIO()) as printed:
                    code = script.main(["--sim", "airsim", "--map", manifest, "--speeds", "6", "--length", "9", "--low", "3",
                                        "--high", "6", "--out", out, "--block", "t"])
            finally:
                script.prepare, script.HOLD_S = keep
            self.assertEqual(code, 0, printed.getvalue()[-1500:])
            names = sorted(os.listdir(out))
            self.assertEqual([n.split("-t")[-1] for n in names], [".jsonl", ".md", ".raw.json.gz", ".samples.json.gz"])
            with open(os.path.join(out, names[0]), encoding="utf-8") as handle:
                rows = [json.loads(line) for line in handle]
            header, legs = rows[0], rows[1:]
            self.assertTrue(header["measured"], header["problems"])
            self.assertEqual((header["sample_errors"], header["collision_polling"]["usable"]), (0, True))
            self.assertGreater(header["samples"], 50)
            self.assertEqual([leg["kind"] for leg in legs], ["level", "level", "climb", "descent", "slant up", "slant down"])
            for leg in legs:                                   # the mock flies at the speed commanded; the clock is real
                self.assertAlmostEqual(leg["mean_speed_mps"], 6.0, delta=1.5, msg=leg)
                self.assertLess(leg["overshoot_m"], 0.5)
            with gzip.open(os.path.join(out, names[2]), "rt", encoding="utf-8") as handle:
                raw = json.load(handle)
            self.assertEqual(len(raw["samples_ned"]), header["samples"])
            self.assertEqual(len(raw["legs"]), 6)


if __name__ == "__main__":
    unittest.main()
