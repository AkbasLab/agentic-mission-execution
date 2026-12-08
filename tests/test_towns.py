"""Patrols in every exported town (freeze v22, 2026-11-29): Town01 to Town05 made flyable beside Town10HD.

Each town has a static-map manifest (configs/staticmap/town0N.toml, its own map, digest and measured frame, every
other setting Town10HD's) and a four-hour team patrol (agentic_nav/missions/team_patrol_4h_town0N.toml) with eight
places picked by one rule. And a box wider than BACKGROUND_M both ways is the town's backdrop, not an obstacle:
Town01 exports its terrain as "Vegetation" boxes up to 1,590 m across.
"""

from __future__ import annotations

import json
import os
import sys
import types
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav.nav_mission import load_mission, parse_mission  # noqa: E402
from agentic_nav.team import team_pads  # noqa: E402
from agentic_nav.nav_team_flight import mock_ground  # noqa: E402
from agentic_uav.simulator.mock_adapter import MOCK_GROUND_Z  # noqa: E402
from agentic_nav.static_map import BACKGROUND_M, Box, StaticMap, background, digest  # noqa: E402
from agentic_uav.control.static_nav import parse_static_map  # noqa: E402
from agentic_uav.experiments.runner import load_toml  # noqa: E402

TOWNS = ("01", "02", "03", "04", "05")
BASE = load_mission(os.path.join(ROOT, "agentic_nav", "missions", "team_patrol_4h.toml"))


def box(label: str, half_x: float, half_y: float, top: float = 50.0) -> Box:
    return Box(label, "b", (0.0, 0.0, top / 2.0), (half_x, half_y, top / 2.0), (0.0, 0.0, 0.0))


def load_json(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


class BackgroundTests(unittest.TestCase):
    def test_a_town_sized_box_is_background(self):
        self.assertTrue(background(box("Vegetation", 795.0, 795.0)))           # Town01's Terrain2
        self.assertTrue(background(box("Vegetation", BACKGROUND_M / 2 + 1, BACKGROUND_M / 2 + 1)))

    def test_a_long_or_ordinary_box_is_not(self):
        self.assertFalse(background(box("Buildings", 30.0, 20.0)))
        self.assertFalse(background(box("Walls", 400.0, 0.5)))                 # long one way only: a wall, kept
        self.assertFalse(background(box("Vegetation", BACKGROUND_M / 2, BACKGROUND_M / 2)))

    def test_background_is_left_out_of_the_obstacles(self):
        town = StaticMap("t", (box("Vegetation", 795.0, 795.0, 135.0), box("Buildings", 10.0, 10.0)), (), {})
        self.assertEqual([b.label for b in town.obstacles()], ["Buildings"])


class TownTests(unittest.TestCase):
    def test_every_town_has_a_manifest_naming_its_own_map(self):
        for t in TOWNS:
            path = os.path.join(ROOT, "configs", "staticmap", f"town{t}.toml")
            cfg = parse_static_map(load_toml(path), path)
            self.assertEqual(cfg.map, f"maps/Town{t}.map.json.gz", t)
            self.assertEqual(cfg.sha256, digest(os.path.join(ROOT, cfg.map)), t)

    def test_every_town_has_a_patrol_like_town10hds(self):
        for t in TOWNS:
            m = load_mission(os.path.join(ROOT, "agentic_nav", "missions", f"team_patrol_4h_town{t}.toml"))
            self.assertEqual(m.name, f"team_patrol_4h_town{t}")
            self.assertEqual(len(m.targets), 8)
            for name in m.targets:
                self.assertIn(name, m.text)
            self.assertEqual((m.kind, m.patrol_s, m.deadline_s, m.speeds_mps, m.place_spacing_m),
                             (BASE.kind, BASE.patrol_s, BASE.deadline_s, BASE.speeds_mps, BASE.place_spacing_m))
            self.assertNotEqual(m.pads_at, (0.0, 0.0), t)          # every other town's spawn is among street furniture


class PadsAtTests(unittest.TestCase):
    def test_town10hd_and_every_earlier_mission_keep_their_pads(self):
        self.assertEqual(BASE.pads_at, (0.0, 0.0))
        self.assertEqual(team_pads(["Drone2", "Drone1"]), {"Drone1": (0.0, 0.0), "Drone2": (0.0, 4.0)})   # along y, v23

    def test_pads_start_where_the_mission_says(self):
        self.assertEqual(team_pads(["Drone1", "Drone2", "Drone3"], (-180.0, 40.0)),
                         {"Drone1": (-180.0, 40.0), "Drone2": (-180.0, 44.0), "Drone3": (-180.0, 48.0)})   # along y, v23

    def test_pads_at_must_be_two_numbers(self):
        data = load_toml(os.path.join(ROOT, "agentic_nav", "missions", "team_patrol_4h_town02.toml"))
        for bad in ([1.0], "here", [1.0, True]):
            data["mission"]["pads_at"] = bad
            with self.assertRaises(ValueError):
                parse_mission(data)



class MockGroundTests(unittest.TestCase):
    def nav(self, name, zero_z, ground_z):
        return types.SimpleNamespace(town=types.SimpleNamespace(name=name),
                                     cfg=types.SimpleNamespace(airsim_zero=(0.0, 0.0, zero_z), ground_z=ground_z))

    def test_town10hd_keeps_the_mocks_ground(self):
        self.assertEqual(mock_ground(self.nav("Town10HD", 27.638, -1.607)), MOCK_GROUND_Z)

    def test_another_town_stands_on_its_own_ground(self):
        self.assertAlmostEqual(mock_ground(self.nav("Town02", 4.31, 0.607)), 3.703)   # Drone1 measured at 3.703

    def test_every_town_frame_puts_the_drones_on_their_measured_ground(self):
        for t in TOWNS:
            path = os.path.join(ROOT, "configs", "staticmap", f"town{t}.toml")
            cfg = parse_static_map(load_toml(path), path)
            frame = load_json(os.path.join(ROOT, "maps", f"Town{t}.frame.json"))
            measured = frame["vehicles_at_measurement"]["Drone1"]["ned"][2]
            self.assertAlmostEqual(cfg.airsim_zero[2] - cfg.ground_z, measured, delta=0.05)

if __name__ == "__main__":
    unittest.main()
