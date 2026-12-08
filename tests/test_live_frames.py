"""Freeze v23 (2026-11-29): what the first live four-drone flights found.

1. Take-off climbs at the map's climb rate. The team's take-off climbed at the mission speed, 8 m/s in the team
   patrols, and in CarlaAir every climb stopped at 1.53 m of the 5 m asked (live-rule-check-4d); at 5 m/s all four
   drones took off (live-rule-check-4d-climb5).
2. One zero for every drone. AirSim makes the pose a drone is added at that drone's own zero: drones 2-4, added at
   x = 4, 8, 12, read every position 4, 8, 12 m short, and Drone4 flew into a building its own position put 13 m
   away. They are now added at (0, 0, 0) and placed from there, and a flight is refused when any drone's zero
   (its home point) is elsewhere.
3. The navigation team's pads in a row along y (Aditya's choice), placed live on exactly those pads.
"""

from __future__ import annotations

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav.nav_mission import load_mission  # noqa: E402
from agentic_nav.team import team_pads  # noqa: E402
from agentic_uav.core.models import Position  # noqa: E402
from agentic_uav.simulator.scenario_manager import SPACING, ensure_vehicles  # noqa: E402


class _State:
    def __init__(self, position: Position) -> None:
        self.position = position


class FakeScene:
    """Just enough of a scene for `ensure_vehicles`: what was added where, what was placed where, and each drone's
    zero. Like AirSim, a drone's zero is the pose it was added at, and positions read back are in its own frame."""

    def __init__(self, declared: list[str]) -> None:
        self.zero = {d: (0.0, 0.0) for d in declared}     # where each drone's own zero is in the world
        self.at = {d: (0.0, 0.0) for d in declared}       # where each drone stands in the world
        self.added: list[tuple[str, Position]] = []

    def list_vehicles(self) -> list[str]:
        return list(self.zero)

    def add_vehicle(self, name: str, kind: str, position: Position) -> bool:
        self.added.append((name, position))
        self.zero[name] = (position.x, position.y)
        self.at[name] = (position.x, position.y)
        return True

    def place_vehicle(self, name: str, position: Position, ignore_collision: bool = True) -> None:
        zx, zy = self.zero[name]
        self.at[name] = (zx + position.x, zy + position.y)              # moved within its own frame

    def get_state(self, name: str) -> _State:
        zx, zy = self.zero[name]
        x, y = self.at[name]
        return _State(Position(x - zx, y - zy, 0.0))                    # read back in its own frame

    def home_offset_m(self, name: str, reference: str) -> tuple[float, float, float]:
        return (self.zero[name][0] - self.zero[reference][0], self.zero[name][1] - self.zero[reference][1], 0.0)


def no_wait(_s: float) -> None:
    pass


class TakeOffTests(unittest.TestCase):
    def test_the_take_off_climbs_at_the_maps_climb_rate_not_the_mission_speed(self):
        import agentic_nav.nav_core as nc
        with open(nc.__file__, encoding="utf-8") as handle:
            source = handle.read()
        self.assertNotIn("speed_mps=self.mission.speed_mps), \"take off\"", source)
        self.assertNotIn("TakeOffCommand(altitude_m=core.nav.cfg.floor_altitude_m, speed_mps=core.mission.speed_mps)",
                         source)
        self.assertEqual(source.count("speed_mps=self.nav.cfg.climb_mps"), 1)
        self.assertEqual(source.count("speed_mps=core.nav.cfg.climb_mps"), 1)

    def test_the_climb_rate_is_the_speed_that_took_off_live(self):
        from agentic_uav.control.static_nav import parse_static_map
        from agentic_uav.experiments.runner import load_toml
        path = os.path.join(ROOT, "configs", "staticmap", "town10hd.toml")
        self.assertEqual(parse_static_map(load_toml(path), path).climb_mps, 5.0)


class OneZeroTests(unittest.TestCase):
    def test_every_added_drone_is_added_at_the_zero(self):
        names = ["Drone1", "Drone2", "Drone3", "Drone4"]
        scene = FakeScene(["Drone1"])
        ensure_vehicles(scene, names, settle=no_wait, pads=team_pads(names))
        self.assertEqual([(n, (p.x, p.y, p.z)) for n, p in scene.added],
                         [(n, (0.0, 0.0, 0.0)) for n in ("Drone2", "Drone3", "Drone4")])

    def test_so_every_drone_stands_where_it_reads(self):
        names = ["Drone1", "Drone2", "Drone3", "Drone4"]
        scene = FakeScene(["Drone1"])
        ensure_vehicles(scene, names, settle=no_wait, pads=team_pads(names))
        for i, d in enumerate(names):
            self.assertEqual(scene.at[d], (0.0, i * SPACING))                 # the world
            p = scene.get_state(d).position
            self.assertEqual((p.x, p.y), (0.0, i * SPACING))                  # what it reads

    def test_a_flight_that_gives_no_pads_keeps_its_old_calls(self):
        # The earlier phases' flights (the goldens hold their calls): added along x, each its own zero.
        scene = FakeScene(["Drone1"])
        ensure_vehicles(scene, ["Drone1", "Drone2"], settle=no_wait)
        self.assertEqual([(n, (p.x, p.y)) for n, p in scene.added], [("Drone2", (SPACING, 0.0))])

    def test_a_drone_added_elsewhere_before_v23_is_refused(self):
        scene = FakeScene(["Drone1"])
        scene.add_vehicle("Drone2", "SimpleFlight", Position(4.0, 0.0, 0.0))  # as before v23
        with self.assertRaisesRegex(RuntimeError, "different zero.*Drone2.*relaunch the simulator"):
            ensure_vehicles(scene, ["Drone1", "Drone2"], settle=no_wait, pads=team_pads(["Drone1", "Drone2"]))

    def test_an_adapter_that_cannot_say_where_a_zero_is_is_not_asked(self):
        class NoHomes(FakeScene):                                            # the mock has no home points
            home_offset_m = None
        scene = NoHomes(["Drone1"])
        scene.add_vehicle("Drone2", "SimpleFlight", Position(4.0, 0.0, 0.0))  # its zero elsewhere, unseen
        ensure_vehicles(scene, ["Drone1", "Drone2"], settle=no_wait,          # not refused: nothing to ask
                        pads={"Drone1": (0.0, 0.0), "Drone2": (-4.0, 0.0)})


class StackedAtTheZeroTests(unittest.TestCase):
    """Added at the zero, every drone stands there at once, and the zero is Drone1's pad (live, 09:13): a drone put
    where another still stands sticks to it and does not move."""

    class Sticky(FakeScene):
        def place_vehicle(self, name, position, ignore_collision=True):
            zx, zy = self.zero[name]
            target = (zx + position.x, zy + position.y)
            if any(o != name and self.at[o] == self.at[name] == target for o in self.at):
                return                                   # put inside another drone: stuck, nothing moves
            if any(o != name and self.at[o] == target for o in self.at):
                for o in self.at:                        # put onto another drone: both stuck there
                    if self.at[o] == target:
                        self.stuck.add(o)
                self.stuck.add(name)
                self.at[name] = target
                return
            if name in self.stuck:
                return
            self.at[name] = target

    def test_the_first_drone_is_put_on_the_zero_last(self):
        names = ["Drone1", "Drone2", "Drone3", "Drone4"]
        scene = self.Sticky(["Drone1"])
        scene.stuck = set()
        for d in names[1:]:
            scene.add_vehicle(d, "SimpleFlight", Position(0.0, 0.0, 0.0))
        ensure_vehicles(scene, names, settle=no_wait, pads=team_pads(names))
        self.assertEqual(scene.at, team_pads(names))
        self.assertEqual(scene.stuck, set())

    def test_a_drone_still_off_its_pad_is_placed_again(self):
        names = ["Drone1", "Drone2"]
        scene = FakeScene(["Drone1"])
        tries = {"Drone2": 0}
        real = scene.place_vehicle

        def first_try_lost(name, position, ignore_collision=True):
            if name == "Drone2":
                tries["Drone2"] += 1
                if tries["Drone2"] == 1:
                    return                               # the first placement does not take
            real(name, position, ignore_collision)
        scene.place_vehicle = first_try_lost
        ensure_vehicles(scene, names, settle=no_wait, pads=team_pads(names))
        self.assertGreaterEqual(tries["Drone2"], 2)                          # the lost try, then again
        self.assertEqual(scene.at["Drone2"], (0.0, 4.0))


class TrafficRoomTests(unittest.TestCase):
    """v25: live, over every road point the map holds the room the traffic may take, so nothing flies low over a road
    (10:38: a bus hit Drone1 hovering 2.6 m over the road at P05). The mock has no traffic: its map is as it was."""

    @classmethod
    def setUpClass(cls):
        from agentic_uav.control.static_nav import StaticNav, parse_static_map
        from agentic_uav.experiments.runner import load_toml
        path = os.path.join(ROOT, "configs", "staticmap", "town10hd.toml")
        cls.nav = StaticNav(parse_static_map(load_toml(path), path), traffic=True)
        cls.mock = StaticNav(parse_static_map(load_toml(path), path))

    def test_the_mocks_map_is_as_it_was(self):
        from agentic_nav.places import make_places
        from agentic_nav.static_map import TRAFFIC_LABEL
        self.assertFalse(any(b.label == TRAFFIC_LABEL for b in self.mock.town.obstacles()))
        self.assertEqual(len(self.mock.town.obstacles()), 78552)
        self.assertNotIn("traffic_room", self.mock.as_json())
        self.assertTrue(self.nav.as_json()["traffic_room"])
        self.assertEqual(make_places(self.mock, 60.0)["P05"].altitude_m, 5.0)

    def test_every_road_point_has_the_traffics_room_over_it(self):
        from agentic_nav.static_map import TRAFFIC_HEIGHT_M, TRAFFIC_LABEL
        town = self.nav.town
        room = [b for b in town.obstacles() if b.label == TRAFFIC_LABEL]
        self.assertEqual(len(room), len(town.roads))
        self.assertGreaterEqual(TRAFFIC_HEIGHT_M, 4.0)                       # CARLA's tallest are about 3-4 m
        for b, (x, y, z) in zip(room, town.roads):
            self.assertEqual((b.center[0], b.center[1]), (x, y))
            self.assertAlmostEqual(b.top, z + TRAFFIC_HEIGHT_M)

    def test_the_bus_place_is_visited_above_the_traffic(self):
        from agentic_nav.places import make_places
        from agentic_nav.static_map import TRAFFIC_HEIGHT_M
        p05 = make_places(self.nav, 60.0)["P05"]
        road_above_pads = 0.0 - self.nav.cfg.ground_z                        # the road's level over the pads' ground
        self.assertGreaterEqual(p05.altitude_m, road_above_pads + TRAFFIC_HEIGHT_M + self.nav.cfg.vertical_clearance_m)
        self.assertEqual(p05.altitude_m, 14.0)                               # 5.0 on the mock

    def test_a_route_low_over_a_road_is_refused(self):
        p = (121.6, -59.0)                                                   # P05, on a road
        self.assertTrue(self.nav.problems([(p[0], p[1] - 20, 4.0), (p[0], p[1] + 20, 4.0)]))
        self.assertFalse(self.nav.problems([(p[0], p[1], 14.0), (p[0], p[1], 20.0)]))


class OneAtTheZeroTests(unittest.TestCase):
    """Live 10:30 (fresh launch, no reset): Drone2-4 added at the zero together stood inside one another and Drone2
    could not be placed out. Each added drone now leaves the zero before the next is added."""

    class StickyAdds(FakeScene):
        """A drone added where another added drone still stands sticks to it: neither can be placed again."""

        def __init__(self, declared):
            super().__init__(declared)
            self.stuck = set()

        def add_vehicle(self, name, kind, position):
            here = (position.x, position.y)
            others = [o for o in self.at if o not in self.zero_declared and self.at[o] == here]
            ok = super().add_vehicle(name, kind, position)
            if others:
                self.stuck.update(others + [name])
            return ok

        def place_vehicle(self, name, position, ignore_collision=True):
            if name not in self.stuck:
                super().place_vehicle(name, position, ignore_collision)

    def scene(self):
        s = self.StickyAdds(["Drone1"])
        s.zero_declared = {"Drone1"}                     # Drone1 rests on the ground below the zero, apart
        return s

    def test_each_added_drone_leaves_the_zero_before_the_next_is_added(self):
        names = ["Drone1", "Drone2", "Drone3", "Drone4"]
        scene = self.scene()
        ensure_vehicles(scene, names, settle=no_wait, pads=team_pads(names))
        self.assertEqual(scene.stuck, set())
        self.assertEqual(scene.at, team_pads(names))

    def test_a_drone_that_cannot_leave_the_zero_stops_the_flight_before_the_next_is_added(self):
        names = ["Drone1", "Drone2", "Drone3"]
        scene = self.scene()
        scene.stuck.add("Drone2")                        # it will not move
        with self.assertRaisesRegex(RuntimeError, r"Drone2 was added at the zero and could not be placed"):
            ensure_vehicles(scene, names, settle=no_wait, pads=team_pads(names))
        self.assertNotIn("Drone3", scene.zero)           # never added on top of it


class NoResetTests(unittest.TestCase):
    """v24: a live team flight never resets the scene -- since v23 a reset puts every drone at the one zero, inside
    one another (live, 10:20: Drone1 and Drone2 stuck together 32 m up). A drone still under control is released."""

    def test_a_live_flight_releases_and_places_but_never_resets(self):
        from agentic_nav.nav_mission import NavMission
        from agentic_nav.nav_team_flight import fly_nav_team_live, mock_ground
        from agentic_nav.places import make_places
        from agentic_uav.control.static_nav import StaticNav, parse_static_map
        from agentic_uav.core.clock import RealClock
        from agentic_uav.experiments.runner import load_toml
        from agentic_uav.simulator.mock_adapter import MockVehicleAdapter, MockWorld
        path = os.path.join(ROOT, "configs", "staticmap", "town10hd.toml")
        nav = StaticNav(parse_static_map(load_toml(path), path))
        places = make_places(nav, 60.0)
        targets = tuple(sorted(places)[:4])
        mission = NavMission("short", "Patrol together.", targets, speed_mps=8.0, deadline_s=400.0, kind="patrol",
                             patrol_s=60.0, hover_drain_per_s=0.03, move_drain_per_m=0.004, reserve=20.0,
                             charge_per_s=0.5)
        names = ("Drone1", "Drone2")
        world = MockWorld(declared=names, clock=RealClock(), obstacle_at=nav.hit, ground_z=mock_ground(nav))
        calls = []

        class Scene(MockVehicleAdapter):
            def reset(self):
                calls.append("reset")
                raise AssertionError("a live team flight reset the scene")

            def release(self, vehicle_id):
                calls.append(("release", vehicle_id))
                super().release(vehicle_id)

        scene = Scene(world)
        scene.take_control("Drone2")                     # left under control by an earlier flight
        try:
            fly_nav_team_live(nav, mission, scene, lambda: MockVehicleAdapter(world), RealClock(), 2, "rule",
                              places=places, max_s=1.0)
        except AssertionError:
            raise
        except Exception:
            pass                                         # a 1 s flight may be judged a failure: not what is tested
        self.assertNotIn("reset", calls)
        self.assertIn(("release", "Drone2"), calls)
        self.assertNotIn(("release", "Drone1"), calls)


class PadsAlongYTests(unittest.TestCase):
    def test_the_teams_pads_are_a_row_along_y(self):
        self.assertEqual(team_pads(["Drone3", "Drone1", "Drone2", "Drone4"]),
                         {"Drone1": (0.0, 0.0), "Drone2": (0.0, 4.0), "Drone3": (0.0, 8.0), "Drone4": (0.0, 12.0)})

    def test_live_the_drones_are_placed_on_the_teams_pads(self):
        names = ["Drone1", "Drone2", "Drone3", "Drone4"]
        scene = FakeScene(["Drone1"])
        layout = ensure_vehicles(scene, names, settle=no_wait, pads=team_pads(names))
        self.assertEqual(layout["layout"], {d: team_pads(names)[d] for d in names})
        self.assertEqual(scene.at, team_pads(names))

    def test_a_drone_that_does_not_reach_its_pad_is_refused(self):
        names = ["Drone1", "Drone2"]
        scene = FakeScene(["Drone1"])
        scene.place_vehicle = lambda name, position, ignore_collision=True: None   # nothing moves
        with self.assertRaisesRegex(RuntimeError, r"Drone2 (should be at \(0, 4\)|was added at the zero and could not "
                                                  r"be placed on its pad \(0.0, 4.0\))"):
            ensure_vehicles(scene, names, settle=no_wait, pads=team_pads(names))

    def test_every_town_keeps_its_pads_clear_as_a_row_along_y(self):
        # The pads and places of every town re-picked by the 11-29 rules, the row turned along y (v23).
        expected = {"01": (0.0, -25.0), "02": (0.0, 25.0), "03": (-40.0, -45.0), "04": (-130.0, 0.0),
                    "05": (30.0, -30.0)}
        for t, at in expected.items():
            m = load_mission(os.path.join(ROOT, "agentic_nav", "missions", f"team_patrol_4h_town{t}.toml"))
            self.assertEqual(m.pads_at, at, t)
        self.assertEqual(load_mission(os.path.join(ROOT, "agentic_nav", "missions", "team_patrol_4h.toml")).pads_at,
                         (0.0, 0.0))


if __name__ == "__main__":
    unittest.main()
