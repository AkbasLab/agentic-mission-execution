"""A team of navigating agents on one mission (agentic_nav/team.py, nav_team_flight.py, scripts/nav_team.py).

    python -m unittest tests.test_nav_team

On `test_nav_agent`'s made-up town, a patrol short enough to fly many times.
What is tested is what the swarm adds to the single agent: what a drone
tells its teammates and hears from them, the route check that keeps two
drones apart, the team's count of visits, the rule navigator's team choice,
a model's words reaching the others, and the team's verdict. That a single
agent is untouched by all of it is `test_nav_agent`'s to show, and it does:
a book that has joined nothing never reaches this code.
"""

from __future__ import annotations

import importlib.util
import io
import json
import os
import sys
import tempfile
import math
import unittest
from contextlib import redirect_stdout
from types import SimpleNamespace

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import test_nav_agent as ta  # noqa: E402
from agentic_nav.nav_core import NavCore  # noqa: E402
from agentic_nav.nav_mission import (  # noqa: E402
    NavMission, Order, as_ordered, load_mission, ordered, parse_mission, watched_since)
from agentic_nav.nav_policy import (  # noqa: E402
    PATROL_SYSTEM, TEAM_COMMAND_SYSTEM, TEAM_SYSTEM, echo_ask, parse_reply, reply_schema)
from agentic_nav.nav_team_flight import (  # noqa: E402
    MIN_APART_M, START_SPREAD_S, closest, fly_nav_team_live, fly_nav_team_on_mock, judge_team, mock_ground,
    start_delays, team_visits)
from agentic_nav.team import ACROSS_M, CLEAR_M, COMMAND, TEAM, TEXT_MAX, TeamRadio, along, mate_at, team_drones, team_pads, team_scenario  # noqa: E402

_spec = importlib.util.spec_from_file_location("nav_team_script", os.path.join(ROOT, "scripts", "nav_team.py"))
script = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(script)


def status(x, y, altitude, airborne=True, **more):
    return {"at": 0.0, "x": x, "y": y, "altitude_m": altitude, "airborne": airborne, "battery": 90.0, "doing": "hovering",
            "target": None, "at_place": None, "flying": None, "visits": {}, **more}


class RadioTests(unittest.TestCase):
    """The board, the words, and the check that keeps two drones apart -- with no town and no flight."""

    def setUp(self):
        self.radio = TeamRadio(["Drone1", "Drone2", "Drone3"])
        self.one, self.two, self.three = (self.radio.link(d) for d in self.radio.drones)

    def test_a_route_is_flown_at_a_constant_speed_and_ends_where_it_ends(self):
        route = [(0.0, 0.0, 10.0), (30.0, 0.0, 10.0), (30.0, 40.0, 10.0)]
        self.assertEqual(along(route, 5.0, 0.0), (0.0, 0.0, 10.0))
        self.assertEqual(along(route, 5.0, 2.0), (10.0, 0.0, 10.0))
        self.assertEqual(along(route, 5.0, 8.0), (30.0, 10.0, 10.0))
        self.assertEqual(along(route, 5.0, 500.0), (30.0, 40.0, 10.0))
        flying = status(0, 0, 10, flying={"route": route, "speed_mps": 5.0, "at": 100.0})
        self.assertEqual(mate_at(flying, 102.0), (10.0, 0.0, 10.0))          # along what it announced
        self.assertEqual(mate_at(status(7, 8, 9), 102.0), (7, 8, 9))         # or where it was

    def test_a_way_home_along_the_row_crosses_the_pads_before_its_own(self):
        # town02-pursuit-5 (2026-12-13): Drone2 home at 39 m straight over Drone1 landed on its pad; CarlaAir
        # snapped Drone1 up into it. The pads in a row along y: (0, 0), (0, 4), (0, 8).
        self.assertEqual(self.radio.pads["Drone3"], (0.0, 8.0))
        along_the_row = [(0.0, -200.0, 39.0), (0.0, 8.0, 39.0), (0.0, 8.0, 5.0)]
        self.assertEqual(self.three.pads_crossed(along_the_row), ["Drone1", "Drone2"])
        from_the_side = [(0.0, -200.0, 39.0), (8.0, 8.0, 39.0), (0.0, 8.0, 39.0), (0.0, 8.0, 5.0)]
        self.assertEqual(self.three.pads_crossed(from_the_side), [])
        self.assertEqual(self.two.pads_crossed([(0.0, 4.0, 0.0), (0.0, 4.0, 20.0)]), [])      # up off its own pad

    def test_words_reach_who_they_are_for_and_nobody_else(self):
        self.assertEqual(self.one.say(TEAM, "  I take the east side  ", 5.0), [])
        self.assertEqual(self.one.say("Drone3", "can you cover P09?", 6.0), [])
        self.assertEqual([m["text"] for m in self.two.take()], ["I take the east side"])
        self.assertEqual([m["text"] for m in self.three.take()], ["I take the east side", "can you cover P09?"])
        self.assertEqual(self.one.take(), [])                               # nothing comes back to the sender
        self.assertEqual(self.two.take(), [])                               # taken once
        self.assertEqual(len(self.radio.log), 2)
        self.assertEqual(self.radio.log[1], {"at": 6.0, "from": "Drone1", "to": "Drone3", "text": "can you cover P09?"})

    def test_words_that_cannot_be_sent_are_problems(self):
        self.assertIn("not 'Drone9'", self.one.say("Drone9", "hello", 0.0)[0])
        self.assertIn("not 'Drone1'", self.one.say("Drone1", "to myself", 0.0)[0])
        self.assertEqual(self.one.say(TEAM, "   ", 0.0), ["a text must be words"])
        self.assertEqual(self.one.say(TEAM, 7, 0.0), ["a text must be words"])
        self.assertEqual(self.radio.log, [])
        self.one.say(TEAM, "x" * 1000, 0.0)
        self.assertEqual(len(self.radio.log[0]["text"]), TEXT_MAX)

    def test_a_route_through_a_teammate_holding_in_the_air_is_refused_with_its_name(self):
        self.two.post(status(50.0, 0.0, 10.0, doing="hovering at P07"))
        self.one.post(status(0.0, 0.0, 10.0))
        why = self.one.conflict([(0.0, 0.0, 10.0), (100.0, 0.0, 10.0)], 8.0, 0.0)
        self.assertIn("Drone2", why)
        self.assertIn("hovering at P07", why)
        self.assertEqual(self.radio.refused, 1)
        self.assertNotIn("reserved", self.radio.board["Drone1"])            # nothing refused is reserved
        self.assertIn("across", self.one.conflict([(0.0, 0.0, 10.0), (100.0, 0.0, 40.0)], 8.0, 0.0))  # over it, 25 m
        self.assertIsNone(self.one.conflict([(0.0, 0.0, 10.0), (100.0, 10.0, 40.0)], 8.0, 0.0))    # 5 m across

    def test_no_drone_waits_over_or_under_a_teammate_at_any_height(self):
        """85456, live: Drone3 parked 20 m over Drone1 at P13 -- cleared by distance -- and the pair blocked each
        other, then touched. A route may not END in a waiting teammate's column, however high; passing 4 m or more
        across is fine (passing straight over is not: the next tests)."""
        self.two.post(status(276.9, -228.2, 18.0, doing="hovering at P13"))
        self.one.post(status(238.8, -241.3, 38.0))
        why = self.one.conflict([(238.8, -241.3, 38.0), (276.9, -228.2, 38.0)], 8.0, 0.0)
        self.assertIn("Drone2 waits (hovering at P13)", why)
        self.assertIn("20 m over it", why)
        self.assertIn("never wait one over the other", why)
        self.assertIsNone(self.one.conflict([(238.8, -241.3, 38.0), (320.0, -250.0, 38.0)], 8.0, 0.0))  # by, on

    def test_no_drone_waits_where_a_teammate_will_wait_either(self):
        """The P12 pair: Drone2 was sent to P12 at 18 m while Drone4's route there, at 38 m, was still being flown."""
        self.two.post(status(240.0, -117.0, 38.0, doing="flying to P12", target="P12",
                             flying={"route": [(240.0, -117.0, 38.0), (276.5, -69.5, 38.0)], "speed_mps": 8.0,
                                     "at": 0.0}))
        self.one.post(status(241.3, -118.7, 28.0))
        why = self.one.conflict([(241.3, -118.7, 28.0), (276.5, -69.5, 18.0)], 8.0, 30.0)
        self.assertIn("20 m under it", why)

    def test_no_drone_passes_straight_over_a_teammate_at_any_height(self):
        """fast2, live, 2026-11-30: Drone1 passed 0.5 m across and 14.4 m over Drone2 hovering at P05, and CarlaAir
        snapped Drone2 up into it. Measured 12-04: within ~0.3-0.6 m across, at 10, 25 and 40 m above alike. The 10 m
        rule (14.4 m away: clear) let it by; ACROSS_M does not, however high."""
        self.two.post(status(122.1, -59.4, 14.1, doing="hovering at P05"))
        self.one.post(status(40.0, -20.0, 28.5))
        for over in (14.4, 25.0, 40.0):
            with self.subTest(over=over):
                high = 14.1 + over
                why = self.one.conflict([(40.0, -20.0, high), (240.0, -117.6, high)], 8.0, 0.0)
                self.assertIn(f"from Drone2 (hovering at P05)", why)
                self.assertIn(f"{over:.0f} m over it", why)
                self.assertIn(f"kept {ACROSS_M:g} m apart across, at any height", why)
        self.assertEqual(self.radio.refused, 3)
        self.assertNotIn("reserved", self.radio.board["Drone1"])

    def test_a_pass_more_than_3_m_across_is_clear_at_any_height(self):
        self.two.post(status(0.0, 0.0, 14.0, doing="hovering at P05"))
        self.one.post(status(-60.0, 4.0, 28.0))
        self.assertIsNone(self.one.conflict([(-60.0, 4.0, 28.0), (60.0, 4.0, 28.0)], 8.0, 0.0))     # 4 m across

    def test_a_pass_between_two_steps_is_still_seen(self):
        """At 8 m/s the steps are 4 m apart: a pass 2.5 m across, closest midway between two, is still refused."""
        self.two.post(status(2.0, 2.5, 10.0, doing="hovering"))
        self.one.post(status(-60.0, 0.0, 30.0))
        why = self.one.conflict([(-60.0, 0.0, 30.0), (60.0, 0.0, 30.0)], 8.0, 0.0)
        self.assertIn("2.5 m across", why)

    def test_a_drone_may_always_fly_out_from_over_a_teammate(self):
        self.two.post(status(0.0, 0.0, 10.0, doing="hovering"))
        self.one.post(status(0.0, 0.0, 30.0))
        self.assertIsNone(self.one.conflict([(0.0, 0.0, 30.0), (80.0, 0.0, 30.0)], 8.0, 0.0))

    def test_a_teammate_on_the_ground_is_not_in_the_way(self):
        self.two.post(status(50.0, 0.0, 0.0, airborne=False, doing="charging on its pad"))
        self.one.post(status(0.0, 0.0, 5.0))
        self.assertIsNone(self.one.conflict([(0.0, 0.0, 5.0), (100.0, 0.0, 5.0)], 8.0, 0.0))

    def test_a_drone_can_always_fly_away_from_one_beside_it(self):
        self.two.post(status(4.0, 0.0, 5.0, doing="hovering"))              # over the next pad, 4 m off
        self.one.post(status(0.0, 0.0, 5.0))
        self.assertIsNone(self.one.conflict([(0.0, 0.0, 5.0), (-60.0, 0.0, 20.0)], 8.0, 0.0))      # away
        self.assertIsNotNone(self.one.conflict([(0.0, 0.0, 5.0), (60.0, 0.0, 6.0)], 8.0, 0.0))    # past it

    def test_where_a_teammate_will_be_is_what_counts_not_where_it_is(self):
        """Two routes that cross: clear if the other has gone by when this one gets there, refused if not."""
        self.one.post(status(0.0, 0.0, 10.0))
        crossing = [(0.0, 0.0, 10.0), (200.0, 0.0, 10.0)]
        self.two.post(status(100.0, -100.0, 10.0, doing="flying to P05", target="P05",
                             flying={"route": [(100.0, -100.0, 10.0), (100.0, 100.0, 10.0)], "speed_mps": 8.0, "at": 0.0}))
        self.assertIn("Drone2 (flying to P05)", self.one.conflict(crossing, 8.0, 0.0))            # both there at 12.5 s
        self.assertIsNone(self.one.conflict(crossing, 8.0, 20.0))                                 # it has gone by

    def test_a_teammate_arriving_after_this_drone_has_stopped_is_seen(self):
        """The bug the first four-drone flight found: both to one place, the nearer there first, the other 4 s later."""
        self.two.post(status(0.0, 0.0, 12.0, doing="flying to P09", target="P09",
                             flying={"route": [(0.0, 0.0, 12.0), (120.0, 60.0, 18.0)], "speed_mps": 8.0, "at": 0.0}))
        self.one.post(status(180.0, 0.0, 5.0))
        why = self.one.conflict([(180.0, 0.0, 5.0), (120.0, 60.0, 18.0)], 8.0, 2.0)       # there in 11 s, it in 15
        self.assertIn("Drone2", why)

    def test_a_drone_going_home_has_right_of_way(self):
        """The fault the two-drone model flight found: both going home to pads 4 m apart; the 10 m rule refused one."""
        self.two.post(status(64.0, 6.0, 18.0, doing="flying home", target="home",
                             flying={"route": [(64.0, 6.0, 18.0), (4.0, 0.0, 5.0)], "speed_mps": 5.0, "at": 0.0,
                                     "home": True}))
        self.one.post(status(-60.0, -6.0, 18.0))
        way_home = [(-60.0, -6.0, 18.0), (0.0, 0.0, 5.0)]                                       # from the other side
        self.assertIn("kept 10 m apart", self.one.conflict(way_home, 5.0, 0.0))                    # as anywhere else
        self.assertIsNone(self.one.conflict(way_home, 5.0, 0.0, home=True))                         # but home goes
        self.assertIn("reserved", self.radio.board["Drone1"])

    def test_a_teammate_gone_home_lands_and_is_out_of_the_way(self):
        """The S2 case: the teammate home first lands; the other's way home crosses its pad after."""
        going = {"route": [(180.0, -54.0, 18.0), (4.0, 0.0, 5.0)], "speed_mps": 5.0, "at": 0.0, "home": True}
        there = sum(math.dist(a, b) for a, b in zip(going["route"], going["route"][1:])) / 5.0
        flying = status(180.0, -54.0, 18.0, doing="flying home", target="home", flying=going)
        self.assertEqual(mate_at(flying, there + 2.0)[2], 3.0)                                   # landing
        self.assertEqual(mate_at(flying, there + 9.0)[2], 0.0)                                   # down
        self.two.post(flying)
        self.one.post(status(276.0, -70.0, 18.0))
        self.assertIsNone(self.one.conflict([(276.0, -70.0, 18.0), (6.0, 0.0, 5.0), (0.0, 0.0, 5.0)], 5.0, 0.0,
                                            home=True))                                         # over its pad, later
        hovering = dict(going, home=False)                                                       # had it stayed up
        self.two.post(status(180.0, -54.0, 18.0, doing="flying to P09", flying=hovering))
        self.assertIsNotNone(self.one.conflict([(276.0, -70.0, 18.0), (6.0, 0.0, 5.0), (0.0, 0.0, 5.0)], 5.0, 0.0,
                                               home=True))

    def test_even_a_drone_going_home_is_kept_off_a_teammate(self):
        self.two.post(status(30.0, 0.0, 10.0, doing="hovering at P07"))
        self.one.post(status(60.0, 0.0, 10.0))
        self.assertIn("from where Drone2 is now",                                                     # through it
                      self.one.conflict([(60.0, 0.0, 10.0), (0.0, 0.0, 10.0)], 5.0, 0.0, home=True))
        self.two.post(status(100.0, -100.0, 10.0, doing="flying to P05", target="P05",
                             flying={"route": [(100.0, -100.0, 10.0), (100.0, 100.0, 10.0)], "speed_mps": 8.0,
                                     "at": 0.0}))
        crossing = [(200.0, 0.0, 10.0), (0.0, 0.0, 10.0)]                                         # both at x=100 at 12.5 s
        self.assertIn("even a drone going home is kept 3.5 m", self.one.conflict(crossing, 8.0, 0.0, home=True))

    def test_a_way_home_down_its_own_column_passes_a_drone_hovering_over_the_next_pad(self):
        """Freeze v19 (jobs 84647, 84655): Drone2 just took off and hovers 5 m over its pad, 4 m from Drone1's.
        Drone1's way home sloping down onto its pad from the east passes 2 m from it, and is refused for as long
        as it hovers; over its own pad at height and straight down, it is clear -- unless that height passes within
        ACROSS_M of the hovering drone's column (2026-12-04): this approach passes 1.5 m across, 23 m over it, and
        waits until it has gone; from a side that keeps 3 m across, or once Drone2 is down, it is clear."""
        self.two.post(status(4.0, 0.0, 5.0, doing="hovering"))
        self.one.post(status(200.0, -80.0, 28.0))
        self.assertIn("from where Drone2 is now",
                      self.one.conflict([(200.0, -80.0, 28.0), (0.0, 0.0, 5.0)], 5.0, 0.0, home=True))
        over_its_column = [(200.0, -80.0, 28.0), (0.0, 0.0, 28.0), (0.0, 0.0, 5.0)]
        self.assertIn("1.5 m across", self.one.conflict(over_its_column, 5.0, 0.0, home=True))
        self.one.post(status(0.0, -200.0, 28.0))
        self.assertIsNone(self.one.conflict([(0.0, -200.0, 28.0), (0.0, 0.0, 28.0), (0.0, 0.0, 5.0)], 5.0, 0.0,
                                            home=True))                                         # 4 m across
        self.two.post(status(4.0, 0.0, 0.0, airborne=False, doing="on its pad"))
        self.one.post(status(200.0, -80.0, 28.0))
        self.assertIsNone(self.one.conflict(over_its_column, 5.0, 0.0, home=True))

    def test_two_drones_may_come_down_onto_their_own_pads_together(self):
        # The pads along y since v23: Drone2's at (0, 4).
        self.two.post(status(0.0, 4.0, 5.0, doing="over its pad"))         # waiting to land on its pad
        self.one.post(status(0.0, 0.0, 12.0))
        self.assertIsNone(self.one.conflict([(0.0, 0.0, 12.0), (0.0, 0.0, 5.0)], 8.0, 0.0))        # down onto its own
        self.assertIsNotNone(self.one.conflict([(0.0, 0.0, 12.0), (6.0, 4.0, 5.0)], 8.0, 0.0))     # beside it instead
        self.one.post(status(0.0, 30.0, 5.0))
        self.assertIsNotNone(self.one.conflict([(0.0, 30.0, 5.0), (0.0, 0.0, 5.0)], 8.0, 0.0))     # past it, low: waits

    def test_where_the_guardian_last_heard_of_a_teammate_is_kept_clear_too(self):
        """A teammate just climbing off a place is still there to the guardian, which heard of it a second ago."""
        self.two.post(status(60.0, 0.0, 5.0, at=10.0, doing="flying to [60, 0]",
                             flying={"route": [(60.0, 0.0, 5.0), (60.0, 0.0, 17.0)], "speed_mps": 8.0, "at": 10.0}))
        self.one.post(status(0.0, 0.0, 5.0))
        why = self.one.conflict([(0.0, 0.0, 5.0), (60.0, 0.0, 5.0)], 8.0, 10.9)
        self.assertIn("Drone2", why)

    def test_a_route_that_passes_is_reserved_so_two_cannot_be_given_crossing_routes(self):
        self.one.post(status(0.0, 0.0, 10.0))
        self.two.post(status(100.0, -100.0, 10.0))
        self.assertIsNone(self.one.conflict([(0.0, 0.0, 10.0), (200.0, 0.0, 10.0)], 8.0, 0.0))
        self.assertEqual(self.radio.board["Drone1"]["reserved"]["speed_mps"], 8.0)
        why = self.two.conflict([(100.0, -100.0, 10.0), (100.0, 100.0, 10.0)], 8.0, 0.0)          # Drone1 has not moved yet
        self.assertIn("Drone1", why)
        self.one.post(status(0.0, 0.0, 10.0))                               # it chose something else: the reservation goes
        self.assertIsNone(self.two.conflict([(100.0, -100.0, 10.0), (100.0, 100.0, 10.0)], 8.0, 0.0))

    def test_a_teammate_that_has_reserved_a_route_is_still_where_it_is(self):
        """The bug the first team flight found: a route the teammate had only tried hid where it was hovering."""
        self.two.post(status(100.0, 0.0, 10.0, doing="hovering at P11"))
        self.one.post(status(0.0, 0.0, 10.0))
        self.assertIsNone(self.two.conflict([(100.0, 0.0, 10.0), (100.0, 300.0, 10.0)], 8.0, 0.0))     # reserved: away
        why = self.one.conflict([(0.0, 0.0, 10.0), (100.0, 0.0, 10.0)], 3.0, 0.0)                     # to where it still is
        self.assertIn("Drone2", why)
        self.assertIn("hovering at P11", why)

    def test_the_roster_and_the_pads(self):
        self.assertEqual(team_drones(3), ["Drone1", "Drone2", "Drone3"])
        self.assertEqual(team_pads(team_drones(3)), {"Drone1": (0.0, 0.0), "Drone2": (0.0, 4.0), "Drone3": (0.0, 8.0)})
        for bad in (0, 5):
            with self.assertRaises(ValueError):
                team_drones(bad)
        with self.assertRaises(ValueError):
            TeamRadio(["Drone1", "Drone1"])
        with self.assertRaises(ValueError):
            self.radio.link("Drone7")


class UnreserveTests(unittest.TestCase):
    """--book-flown-only (2026-11-28): a reservation can be dropped, and the rule's choice is worked out quietly."""

    def setUp(self):
        self.radio = TeamRadio(["Drone1", "Drone2"])
        self.one, self.two = self.radio.link("Drone1"), self.radio.link("Drone2")
        self.one.post(status(0.0, 0.0, 18.0))
        self.two.post(status(100.0, 0.0, 18.0))
        self.route = [(0.0, 0.0, 18.0), (50.0, 50.0, 18.0)]

    def test_unreserve(self):
        self.assertIsNone(self.one.conflict(self.route, 8.0, 0.0))
        self.assertIn("reserved", self.radio.board["Drone1"])
        crossing = [(100.0, 0.0, 18.0), (50.0, 50.0, 18.0)]
        self.assertIsNotNone(self.two.conflict(crossing, 8.0, 0.0))          # kept clear of the reservation
        self.one.unreserve()
        self.assertNotIn("reserved", self.radio.board["Drone1"])
        self.assertIsNone(self.two.conflict(crossing, 8.0, 0.0))             # nothing there now
        self.radio.board.pop("Drone1")
        self.one.unreserve()                                                  # nothing on the board: no error

    def test_the_rule_choice_is_quiet_with_the_flag(self):
        from agentic_nav.nav_policy import NavPolicy
        link, route = self.one, self.route

        class Rule:
            def choose(self, belief):
                link.conflict(route, 8.0, 0.0)
                return "go_to", {"target": "P01", "speed_mps": 8.0}

        class Core:
            team, book_flown_only = link, False
        stub = type("Stub", (), {"core": Core(), "rule": Rule()})()
        self.assertEqual(NavPolicy._rule_choice(stub, None)[0], "go_to")
        self.assertIn("reserved", self.radio.board["Drone1"])
        self.one.unreserve()
        refused = self.radio.refused
        Core.book_flown_only = True
        self.assertEqual(NavPolicy._rule_choice(stub, None)[0], "go_to")
        self.assertNotIn("reserved", self.radio.board["Drone1"])
        self.assertFalse(link.quiet)                                          # put back as it was
        link.quiet = True
        NavPolicy._rule_choice(stub, None)
        self.assertTrue(link.quiet)
        self.assertEqual(self.radio.refused, refused)


class JudgeTests(unittest.TestCase):
    """The team's verdict, from made-up paths."""

    MISSION = NavMission("made_up_team", "Patrol.", ("A", "B"), deadline_s=600.0, kind="patrol", patrol_s=100.0,
                         charge_per_s=1.0)
    PLACES = {"A": SimpleNamespace(x=50.0, y=0.0), "B": SimpleNamespace(x=0.0, y=50.0)}
    PADS = {"Drone1": (0.0, 0.0), "Drone2": (4.0, 0.0)}

    @staticmethod
    def book(lowest=60.0, elapsed=101.0, **more):
        return {"elapsed_s": elapsed, "battery": {"lowest": lowest, "reserve": 20.0}, **more}

    def judged(self, paths, **changed):
        given = {"airborne": {d: False for d in paths}, "contacts": {}, "finished": {d: True for d in paths},
                 "books": {d: self.book() for d in paths}, **changed}
        return judge_team(self.MISSION, self.PLACES, paths, given["airborne"], self.PADS, given["contacts"],
                          given["finished"], given["books"], 5.0)

    def paths(self, second=None):
        one = [(0.0, 0.0, 0.0, 0.0), (5.0, 0.0, 0.0, 10.0), (20.0, 50.0, 0.0, 10.0), (40.0, 0.0, 0.0, 10.0), (45.0, 0.0, 0.0, 0.0)]
        two = second or [(0.0, 4.0, 0.0, 0.0), (5.0, 4.0, 0.0, 20.0), (30.0, 0.0, 50.0, 20.0), (60.0, 4.0, 0.0, 20.0),
                         (65.0, 4.0, 0.0, 0.0)]
        return {"Drone1": one, "Drone2": two}

    def test_a_place_is_the_teams_whoever_went(self):
        met, why, visits, apart = self.judged(self.paths())
        self.assertTrue(met, why)
        self.assertEqual(visits["A"]["by"], {"Drone1": 1})
        self.assertEqual(visits["B"]["by"], {"Drone2": 1})
        self.assertEqual(visits["A"]["longest_wait_s"], 80.0)                # visited at 20 s of 100
        self.assertGreaterEqual(apart["min_m"], MIN_APART_M)
        self.assertIn("no two drones nearer than", why)

    def test_a_place_nobody_went_to_fails_the_team(self):
        paths = self.paths(second=[(0.0, 4.0, 0.0, 0.0), (5.0, 4.0, 0.0, 20.0), (60.0, 4.0, 0.0, 20.0), (65.0, 4.0, 0.0, 0.0)])
        met, why, _, _ = self.judged(paths)
        self.assertFalse(met)
        self.assertIn("visited by nobody: B", why)

    def test_two_drones_too_near_each_other_in_the_air_fail_the_team(self):
        beside = [(0.0, 4.0, 0.0, 0.0), (5.0, 4.0, 0.0, 10.0), (20.0, 50.0, 1.0, 10.0), (30.0, 0.0, 50.0, 10.0),
                  (60.0, 4.0, 0.0, 10.0), (65.0, 4.0, 0.0, 0.0)]
        met, why, _, apart = self.judged(self.paths(second=beside))
        self.assertFalse(met)
        self.assertEqual(apart["drones"], ["Drone1", "Drone2"])
        self.assertLess(apart["min_m"], MIN_APART_M)
        self.assertIn("Drone1 and Drone2 came within", why)

    def test_on_the_ground_together_is_not_too_near(self):
        still = {"Drone1": [(0.0, 0.0, 0.0, 0.0), (50.0, 0.0, 0.0, 0.0)], "Drone2": [(0.0, 1.0, 0.0, 0.0), (50.0, 1.0, 0.0, 0.0)]}
        self.assertEqual(closest(still), {"min_m": None})

    def test_each_drone_is_held_to_its_own_battery_pad_time_and_ending(self):
        paths = self.paths()
        cases = [({"books": {"Drone1": self.book(), "Drone2": self.book(lowest=19.0)}}, "Drone2's battery fell to 19.0 %"),
                 ({"books": {"Drone1": self.book(elapsed=40.0), "Drone2": self.book()}}, "Drone1 ended after 40 s"),
                 ({"books": {"Drone1": self.book(ended="the model gave no reply"), "Drone2": self.book()}}, "Drone1 ended early"),
                 ({"finished": {"Drone1": True, "Drone2": False}}, "Drone2's agent did not end the mission itself"),
                 ({"airborne": {"Drone1": True, "Drone2": False}}, "Drone1 still in the air"),
                 ({"contacts": {"Drone2": [{"object": "OBSTACLE"}]}}, "Drone2 touched OBSTACLE")]
        for changed, expected in cases:
            met, why, _, _ = self.judged(paths, **changed)
            self.assertFalse(met)
            self.assertIn(expected, why)
        wrong_pad = self.paths(second=[(0.0, 4.0, 0.0, 0.0), (5.0, 4.0, 0.0, 20.0), (30.0, 0.0, 50.0, 20.0),
                                       (60.0, 60.0, 0.0, 20.0), (65.0, 60.0, 0.0, 0.0)])
        self.assertIn("Drone2 on the ground 56 m from its pad", self.judged(wrong_pad)[1])

    def test_visits_are_arrivals_not_time_spent(self):
        stay = {"Drone1": [(0.0, 50.0, 0.0, 10.0), (10.0, 50.0, 0.0, 10.0), (20.0, 50.0, 0.0, 10.0), (30.0, 0.0, 0.0, 10.0),
                           (50.0, 50.0, 0.0, 10.0)]}
        self.assertEqual(team_visits(self.MISSION, self.PLACES, stay, 5.0)["A"]["visits"], 2)


class TeamTown(ta.Town):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.patrol = NavMission("made_up_team_patrol", "Patrol P02, P06, P09 and P11 together for ten minutes.", ta.TARGETS,
                                speed_mps=8.0, deadline_s=1500.0, kind="patrol", patrol_s=600.0, hover_drain_per_s=0.1,
                                move_drain_per_m=0.01, reserve=20.0, charge_per_s=1.0)
        cls.seen = []
        cls.flown = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "rule", places=cls.places, on_decision=cls.seen.append)

    @staticmethod
    def chosen(run, drone):
        return [(x["tool"], json.dumps(x["parameters"], sort_keys=True)) for x in run.each[drone]["decisions"]["log"]
                if x.get("tool")]

    def test_the_last_stretch_home_is_flown_slowly_then_it_lands(self):
        # 2026-12-12 (pursuit-3): home at 8 m/s, Drone1 ran on 5.8 m over the next pad and touched Drone2 there
        from agentic_nav.nav_core import HOME_FINAL_MPS
        for d in self.flown.drones:
            log = self.flown.each[d]["decisions"]["log"]
            last = [i for i, x in enumerate(log) if "last stretch home" in str((x.get("decision") or {}).get("reason"))]
            self.assertTrue(last, d)
            for i in last:
                self.assertEqual(log[i]["decision"]["command"]["speed_mps"], HOME_FINAL_MPS)
                after = [x.get("decision", {}).get("skill") for x in log[i + 1:] if x.get("decision", {}).get("skill")]
                self.assertEqual(after[:1], ["LAND"], d)                      # and the landing follows at once
            self.assertNotIn("home", self.flown.each[d].get("book", {}).get("failures", {}))

    def test_a_route_home_is_cut_short_of_the_pad(self):
        from agentic_nav.nav_core import _home_split
        route = [(0.0, -60.0, 20.0), (0.0, -30.0, 20.0), (0.0, 0.0, 20.0), (0.0, 0.0, 5.0)]
        first, final = _home_split(route, 12.0)
        self.assertEqual(first[-1], (0.0, -12.0, 20.0))
        self.assertEqual(final, [(0.0, -12.0, 20.0), (0.0, 0.0, 20.0), (0.0, 0.0, 5.0)])
        self.assertIsNone(_home_split([(0.0, -5.0, 20.0), (0.0, 0.0, 20.0), (0.0, 0.0, 5.0)], 12.0)[1])


class RuleTeamTests(TeamTown):
    """Two rule navigators on one patrol."""

    def test_a_flight_with_a_start_seed_records_it_and_flies_its_own_run(self):
        seeded = fly_nav_team_on_mock(self.nav, self.patrol, 2, "rule", places=self.places, start_seed=6)   # 5 flew as the unseeded run after v19
        self.assertEqual(self.flown.as_json()["start"], {"seed": None, "delays_s": {"Drone1": 0.0, "Drone2": 0.1}})
        self.assertEqual(seeded.as_json()["start"], {"seed": 6, "delays_s": start_delays(["Drone1", "Drone2"], 6)})
        self.assertTrue(seeded.met, seeded.why)
        self.assertNotEqual([self.chosen(seeded, d) for d in ("Drone1", "Drone2")],
                            [self.chosen(self.flown, d) for d in ("Drone1", "Drone2")])

    def test_the_team_patrols_to_the_end_and_is_judged_met(self):
        run = self.flown
        self.assertTrue(run.met, run.why)
        self.assertEqual(run.drones, ("Drone1", "Drone2"))
        for d in run.drones:
            each = run.each[d]
            self.assertTrue(each["finished"])
            self.assertGreaterEqual(each["book"]["elapsed_s"], 600.0)
            self.assertGreaterEqual(each["book"]["battery"]["lowest"], 20.0)
            self.assertEqual(each["contacts"], [])
            self.assertEqual(each["guardian"]["interventions"], [])
            self.assertEqual([s for s in each["skills"] if s[1] != "success"], [])
            self.assertGreater(each["distance_m"], 500.0)

    def test_both_drones_take_part_and_the_count_is_the_teams(self):
        run = self.flown
        for name in ta.TARGETS:
            self.assertGreaterEqual(run.visits[name]["visits"], 2, name)
        took_part = {d for v in run.visits.values() for d in v["by"]}
        self.assertEqual(took_part, {"Drone1", "Drone2"})
        for d in run.drones:                         # a book counts its own drone's visits only
            own = run.each[d]["book"]["visits"]
            for name in ta.TARGETS:
                self.assertLessEqual(own[name], run.visits[name]["visits"])

    def test_a_take_off_is_announced_as_a_flight_up_to_its_height(self):
        """The bug the first real-town four-drone flight found: a drone climbing off its pad was shown on the ground."""
        radio = TeamRadio(["Drone1", "Drone2"])
        core = NavCore(self.nav, self.patrol, self.places)
        core.join(radio.link("Drone2"))
        core.stage = "taking_off"
        core._post(SimpleNamespace(x=4.0, y=0.0, altitude_m=0.0, airborne=False, updated_at=1.0, battery=100.0))
        shown = radio.board["Drone2"]
        self.assertTrue(shown["airborne"])
        self.assertEqual(mate_at(shown, 60.0), (4.0, 0.0, self.nav.cfg.floor_altitude_m))

    def test_they_were_kept_apart_and_the_rule_said_nothing(self):
        run = self.flown
        self.assertGreaterEqual(run.apart["min_m"], MIN_APART_M)
        self.assertEqual(run.radio["texts"], [])
        self.assertGreater(run.radio["statuses"], 20)
        self.assertEqual(run.radio["clear_m"], CLEAR_M)

    def test_every_choice_is_reported_as_it_is_made_with_its_drone(self):
        self.assertEqual({e["drone"] for e in self.seen}, {"Drone1", "Drone2"})
        for d in self.flown.drones:
            mine = [{k: v for k, v in e.items() if k != "drone"} for e in self.seen if e["drone"] == d]
            self.assertEqual(mine, self.flown.each[d]["decisions"]["log"])

    def test_the_same_flight_is_the_same_flight(self):
        again = fly_nav_team_on_mock(self.nav, self.patrol, 2, "rule", places=self.places)
        for d in self.flown.drones:
            self.assertEqual(self.chosen(again, d), self.chosen(self.flown, d))
        self.assertEqual(again.visits, self.flown.visits)
        self.assertEqual(again.apart, self.flown.apart)

    def test_the_echo_flies_the_rules_flight_and_says_nothing(self):
        echo = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places)
        self.assertTrue(echo.met, echo.why)
        for d in self.flown.drones:
            self.assertEqual(self.chosen(echo, d), self.chosen(self.flown, d))
            self.assertEqual(echo.each[d]["decisions"]["decisions"].get("fallback", 0), 0)
        self.assertEqual(echo.radio["texts"], [])

    def test_three_and_four_drones_fly_it_too(self):
        for n in (3, 4):
            run = fly_nav_team_on_mock(self.nav, self.patrol, n, "rule", places=self.places)
            self.assertTrue(run.met, f"{n} drones: {run.why}")
            self.assertEqual(len(run.each), n)
            self.assertGreaterEqual(run.apart["min_m"], MIN_APART_M)

    def test_a_team_needs_a_patrol_and_an_ask_only_for_a_model(self):
        with self.assertRaises(ValueError):
            fly_nav_team_on_mock(self.nav, self.mission, 2, "rule", places=self.places)        # a visit mission
        with self.assertRaises(ValueError):
            fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", places=self.places)
        with self.assertRaises(ValueError):
            fly_nav_team_on_mock(self.nav, self.patrol, 2, "rule", echo_ask, places=self.places)

    def test_a_scenario_for_a_team_has_every_drone_on_its_own_pad(self):
        scenario = team_scenario(self.nav, self.patrol, team_drones(3))
        self.assertEqual([(v.id, v.start_x, v.start_y) for v in scenario.vehicles],
                         [("Drone1", 0.0, 0.0), ("Drone2", 0.0, 4.0), ("Drone3", 0.0, 8.0)])   # along y, v23


class ModelTeamTests(TeamTown):
    """A model's path: what it is told of the team, and its words reaching the others."""

    def talk(self, first_words):
        """The rule's choices, with Drone1's first answer carrying `first_words`; every request is kept."""
        requests, spoken = [], []

        def ask(request):
            requests.append(request)
            reply = json.loads(request["meta"]["rule_reply"])
            if request["meta"]["drone"] == "Drone1" and not spoken:
                spoken.append(True)
                reply["say"] = first_words
            return json.dumps(reply, sort_keys=True)
        run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", ask, places=self.places)
        return run, requests

    @staticmethod
    def context(request):
        return json.loads(request["messages"][1]["content"])

    def test_words_are_sent_delivered_and_shown_to_the_teammate(self):
        words = [{"to": "team", "text": "I will take P06 and P11"}, {"to": "Drone2", "text": "can you watch P09?"}]
        run, requests = self.talk(words)
        self.assertTrue(run.met, run.why)
        self.assertEqual([(t["from"], t["to"], t["text"]) for t in run.radio["texts"]],
                         [("Drone1", "team", "I will take P06 and P11"), ("Drone1", "Drone2", "can you watch P09?")])
        self.assertEqual(run.each["Drone1"]["book"]["team"]["said"], 2)
        first = next(x for x in run.each["Drone1"]["decisions"]["log"] if x.get("said"))
        self.assertEqual((first["said"], first["unsent"]), (words, []))
        heard = [self.context(r)["messages"] for r in requests if r["meta"]["drone"] == "Drone2"]
        self.assertTrue(any([m["text"] for m in h] == ["I will take P06 and P11", "can you watch P09?"] for h in heard))
        got = next(h for h in heard if h)
        self.assertEqual({m["from"] for m in got}, {"Drone1"})
        self.assertTrue(all(m["age_s"] >= 0 for m in got))
        own = [self.context(r)["messages"] for r in requests if r["meta"]["drone"] == "Drone1"]
        self.assertTrue(all(h == [] for h in own))                          # nothing comes back to the one who spoke

    def test_words_to_nobody_are_recorded_as_unsent_and_the_choice_still_flies(self):
        run, _ = self.talk([{"to": "Drone9", "text": "hello"}])
        self.assertTrue(run.met, run.why)
        self.assertEqual(run.radio["texts"], [])
        first = next(x for x in run.each["Drone1"]["decisions"]["log"] if x.get("said"))
        self.assertIn("not 'Drone9'", first["unsent"][0])
        self.assertEqual(first["problems"], [])

    def test_each_navigator_is_told_of_its_team(self):
        run, requests = self.talk([])
        self.assertTrue(all(r["messages"][0]["content"] == TEAM_SYSTEM for r in requests))
        self.assertTrue(all("say" in r["schema"]["properties"] for r in requests))
        later = self.context([r for r in requests if r["meta"]["drone"] == "Drone2"][5])
        self.assertEqual(later["you"]["id"], "Drone2")
        self.assertEqual(set(later["team"]), {"Drone1"})
        mate = later["team"]["Drone1"]
        self.assertEqual(set(mate), {"news_age_s", "doing", "flying_to", "at_place", "airborne", "battery_percent", "x", "y",
                                     "altitude_m"})
        row = later["patrol"]["places"]["P06"]
        self.assertEqual(set(row), {"your_visits", "your_last_visit_s_ago", "team_visits", "since_last_visit_by_anyone_s",
                                    "last_visited_by", "teammate_at_or_going"})
        self.assertGreaterEqual(row["team_visits"], row["your_visits"])
        seen_by = {self.context(r)["patrol"]["places"][n]["last_visited_by"] for r in requests for n in ta.TARGETS}
        self.assertLessEqual({"you", "Drone1", "Drone2"} - {None}, seen_by | {"you"})
        self.assertIn("Drone1", seen_by)                                    # a teammate's visit is known by hearing of it

    def test_the_places_a_teammate_holds_are_laid_out(self):
        """What S2's gridlock lacked in plain view: which places a teammate is at or going to, and which none is."""
        _, requests = self.talk([])
        seen = 0
        for r in requests:
            c = self.context(r)
            mate = next(iter(c["team"].values()))
            held = {mate.get("flying_to"), mate.get("at_place") if mate.get("airborne") else None} & set(ta.TARGETS)
            rows = c["patrol"]["places"]
            self.assertEqual({n for n, row in rows.items() if row["teammate_at_or_going"]}, held)
            self.assertEqual(c["patrol"]["no_teammate_at_or_going"], [n for n in self.patrol.targets if n not in held])
            seen += bool(held)
        self.assertGreater(seen, 0)                                           # some asks did see a place held
        self.assertIn("no_teammate_at_or_going", TEAM_SYSTEM)
        # S2: drones finished 54-88 s early, "almost up"; the rule is now said (the model still chooses)
        self.assertIn('finish_mission is in "tools_now" only once "patrol_over" is true', TEAM_SYSTEM)

    def test_a_route_too_near_a_teammate_is_a_problem_the_model_is_told(self):
        """Drone1 is sent, by its model, straight to where Drone2 has just been sent: told why, then the rule flies."""
        requests = []

        def ask(request):
            requests.append(request)
            reply = json.loads(request["meta"]["rule_reply"])
            context = json.loads(request["messages"][1]["content"])
            going = [m["flying_to"] for m in context["team"].values() if m.get("flying_to")]
            if request["meta"]["drone"] == "Drone1" and going and "go_to" in context["tools_now"] and len(request["messages"]) == 2:
                reply.update(selected_tool="go_to", parameters={"target": going[0], "speed_mps": 8.0})
            return json.dumps(reply, sort_keys=True)
        run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", ask, places=self.places)
        told = [r["messages"][-1]["content"] for r in requests if len(r["messages"]) > 2]
        self.assertTrue(any("cannot be flown to now" in t and "Drone2" in t for t in told), told[:3])
        self.assertGreaterEqual(run.apart["min_m"], MIN_APART_M)
        self.assertTrue(run.met, run.why)

    def test_a_refused_route_is_told_what_is_clear_and_a_clear_layer_flies(self):
        """--refusal-options (2026-11-28): the same refusal, now with what is clear for that place at each speed and
        height; the model takes a layer it is told is clear, and that go_to flies. The refusals are in the record."""
        import re
        requests = []

        def ask(request):
            requests.append(request)
            reply = json.loads(request["meta"]["rule_reply"])
            context = json.loads(request["messages"][1]["content"])
            going = [m["flying_to"] for m in context["team"].values() if m.get("flying_to")]
            last = request["messages"][-1]["content"]
            if request["meta"]["drone"] == "Drone1" and len(request["messages"]) > 2:
                hit = re.search(r"Clear to (\w+) .*?at (\d+) m/s: [^;]*?altitude_m (\d+)", last)
                if hit:
                    reply.update(selected_tool="go_to", parameters={"target": hit.group(1), "speed_mps": float(hit.group(2)),
                                                                    "altitude_m": float(hit.group(3))})
            elif request["meta"]["drone"] == "Drone1" and going and "go_to" in context["tools_now"]:
                reply.update(selected_tool="go_to", parameters={"target": going[0], "speed_mps": 8.0})
            return json.dumps(reply, sort_keys=True)
        run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", ask, places=self.places, layers=True,
                                   refusal_options=True)
        told = [r["messages"][-1]["content"] for r in requests if len(r["messages"]) > 2]
        refused = [t for t in told if "cannot be flown to now" in t]
        self.assertTrue(refused, told[:3])
        self.assertTrue(all("Clear to " in t or "Nothing to " in t for t in refused), refused[:2])
        # Since 2026-11-29 (85456, live) the place a teammate is going to is closed at EVERY height: no layer is
        # offered there, so the refusal says nothing is clear, and no drone parks over or under the other.
        stacked = [t for t in refused if "never wait one over the other" in t]
        self.assertTrue(stacked, refused[:2])
        self.assertTrue(all("Nothing to " in t and "altitude_m" not in t for t in stacked), stacked[:2])
        self.assertGreaterEqual(run.apart["min_m"], MIN_APART_M)
        self.assertTrue(run.met, run.why)
        plain = [x for x in fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", ask, places=self.places,
                                                 layers=True).each["Drone1"]["decisions"]["log"]
                 if x["kind"] in ("corrected", "fallback")]
        self.assertFalse([p for x in plain for ps in x.get("refused", []) for p in ps if "Clear to " in p])

    def test_only_a_route_that_flies_stays_reserved(self):
        """--book-flown-only (2026-11-28): in 85055 the rule's fallback, worked out before every ask, stayed RESERVED
        on the board while the model held, and teammates were kept clear of a route nobody flew. Here the model always
        holds in the air: without the flag a drone that is flying nothing has a reservation on the board at some ask;
        with it, never."""
        from unittest import mock
        from agentic_nav import team as team_mod
        radios = []
        real = team_mod.TeamRadio.__init__

        def keep(radio, *a, **k):
            real(radio, *a, **k)
            radios.append(radio)

        def phantoms(**flags):
            radios.clear()
            seen = []

            def ask(request):
                reply = json.loads(request["meta"]["rule_reply"])
                context = json.loads(request["messages"][1]["content"])
                with radios[0].lock:
                    seen.extend(d for d, s in radios[0].board.items() if s.get("reserved") and not s.get("flying"))
                if "hold" in context["tools_now"]:
                    reply.update(selected_tool="hold", parameters={"duration_s": 10})
                return json.dumps(reply, sort_keys=True)
            with mock.patch.object(team_mod.TeamRadio, "__init__", keep):
                run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", ask, places=self.places, **flags)
            return seen, run
        before, _ = phantoms()
        self.assertTrue(before, "no reservation was left by a drone flying nothing")
        after, _ = phantoms(book_flown_only=True)
        self.assertEqual(after, [])

    def test_the_say_field_is_a_teams_only(self):
        reply = json.dumps({"situation_assessment": "a", "plan": [], "selected_tool": "hold", "parameters": {"duration_s": 5},
                            "confidence": 1.0, "reason_code": "X", "say": [{"to": "team", "text": "hi"}]})
        self.assertEqual(parse_reply(reply, say=True)[2], [])
        self.assertIn("unknown key 'say'", parse_reply(reply)[2])
        bad = json.dumps({**json.loads(reply), "say": [{"to": "team"}]})
        self.assertIn("say must be a list", parse_reply(bad, say=True)[2][0])
        self.assertNotIn("say", reply_schema()["properties"])
        self.assertNotIn("say", reply_schema(say=True)["required"])
        self.assertNotIn("TEAM", PATROL_SYSTEM)
        self.assertIn("TALK TO EACH OTHER", TEAM_SYSTEM)

    def test_a_book_that_joined_nothing_knows_nothing_of_teams(self):
        core = NavCore(self.nav, self.patrol, self.places)
        self.assertIsNone(core.team)
        self.assertNotIn("team", core.as_json())
        self.assertEqual(core.say([{"to": "team", "text": "hi"}], 0.0), ["there is no team to say anything to"])
        self.assertEqual(core.claimed(), {})


class OrderTests(unittest.TestCase):
    """S2b: Command's orders -- in the mission file, on the radio, and what they change."""

    BASE = {"mission": {"name": "o", "kind": "patrol", "text": "Patrol.", "targets": ["P02", "P06"],
                        "speeds_mps": [8.0], "speed_mps": 8.0, "patrol_s": 600.0, "deadline_s": 900.0,
                        "place_spacing_m": 60.0}}

    def mission(self, orders):
        return parse_mission({**self.BASE, "orders": orders})

    def test_orders_are_read_in_time_order_with_what_they_change(self):
        m = self.mission([{"at_s": 100.0, "text": " P02 first,   please ", "about": ["P02"]},
                          {"at_s": 200.0, "text": "Add P11.", "targets": ["P02", "P06", "P11"]},
                          {"at_s": 300.0, "text": "Home early.", "patrol_s": 450.0}])
        self.assertEqual(m.orders[0], Order(100.0, "P02 first, please", None, None, ("P02",)))
        self.assertEqual(as_ordered(m).targets, ("P02", "P06", "P11"))
        self.assertEqual(as_ordered(m).patrol_s, 450.0)
        self.assertEqual(m.targets, ("P02", "P06"))                         # the mission itself as written
        self.assertEqual(watched_since(m), {"P02": 0.0, "P06": 0.0, "P11": 200.0})
        self.assertEqual(ordered(m, m.orders[0]), m)                        # words only change nothing
        self.assertEqual(m.as_json()["orders"][2], {"at_s": 300.0, "text": "Home early.", "patrol_s": 450.0})
        self.assertNotIn("orders", parse_mission(self.BASE).as_json())       # without orders, recorded as before

    def test_orders_that_cannot_be_are_refused(self):
        for bad in ([{"at_s": 200.0, "text": "a"}, {"at_s": 100.0, "text": "b"}],     # out of order
                    [{"at_s": 100.0, "text": "  "}],                                   # no words
                    [{"at_s": 100.0, "text": "a", "patrol_s": 950.0}],                 # past the deadline
                    [{"at_s": 100.0, "text": "a", "patrol_s": 50.0}],                  # before the order
                    [{"at_s": 100.0, "text": "a", "targets": ["P02", "P02"]}],         # a place twice
                    [{"at_s": 100.0, "text": "a", "who": "Drone1"}],                   # nothing says who does what
                    [{"text": "a"}]):
            with self.assertRaises(ValueError):
                self.mission(bad)

    def test_orders_are_heard_once_each_when_their_time_comes(self):
        m = self.mission([{"at_s": 100.0, "text": "a"}, {"at_s": 200.0, "text": "b"}])
        radio = TeamRadio(["Drone1", "Drone2"], m.orders)
        one = radio.link("Drone1")
        self.assertEqual(one.orders_due(500.0), [])                         # before the team has started
        radio.t0 = 50.0
        self.assertEqual(one.orders_due(149.0), [])
        self.assertEqual([o.text for o in one.orders_due(260.0)], ["a", "b"])
        self.assertEqual(one.orders_due(400.0), [])                         # heard once
        self.assertEqual([o.text for o in radio.link("Drone2").orders_due(155.0)], ["a"])
        self.assertEqual(radio.as_json()["orders_heard_s"], {"Drone1": {"0": 210.0, "1": 210.0}, "Drone2": {"0": 105.0}})

    def test_a_report_to_command_is_recorded_and_sent_on_to_nobody(self):
        plain = TeamRadio(["Drone1", "Drone2"])
        self.assertIn("not 'command'", plain.link("Drone1").say(COMMAND, "done", 1.0)[0])   # no Command, no reports
        radio = TeamRadio(["Drone1", "Drone2"], (Order(100.0, "a"),))
        self.assertEqual(radio.link("Drone1").say(COMMAND, "P04 visited", 5.0), [])
        self.assertEqual(radio.link("Drone2").take(), [])
        self.assertEqual(radio.as_json()["reports"], [{"at": 5.0, "from": "Drone1", "to": COMMAND, "text": "P04 visited"}])


class CommandTeamTests(TeamTown):
    """Two navigators under Command's orders, on the made-up town: a priority in words, a place added, an earlier end."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.ordered = NavMission(
            "made_up_orders", "Patrol P02, P06, P09 and P11 together for ten minutes.", ta.TARGETS, speed_mps=8.0,
            deadline_s=1500.0, kind="patrol", patrol_s=600.0, hover_drain_per_s=0.1, move_drain_per_m=0.01,
            reserve=20.0, charge_per_s=1.0,
            orders=(Order(150.0, "P11 has priority.", about=("P11",)),
                    Order(250.0, "Add P05.", targets=ta.TARGETS + ("P05",)),
                    Order(350.0, "Home early: the patrol ends at 450 s.", patrol_s=450.0)))
        cls.obeyed = fly_nav_team_on_mock(cls.nav, cls.ordered, 2, "rule", places=cls.places)

    def test_the_rule_team_follows_the_facts_and_is_judged_by_them(self):
        run = self.obeyed
        self.assertTrue(run.met, run.why)
        self.assertIn("P05", run.visits)                                    # judged on the last watch list
        self.assertEqual(run.visits["P05"]["watched_from_s"], 250.0)
        for d in run.drones:
            ended = run.each[d]["book"]["elapsed_s"]
            self.assertGreaterEqual(ended, 449.0)
            self.assertLess(ended, 600.0)                                   # it came home for the earlier end
        heard = run.radio["orders_heard_s"]
        for d in run.drones:
            for i, at in ((0, 150.0), (1, 250.0), (2, 350.0)):
                self.assertTrue(at <= heard[d][str(i)] <= at + 15.0, (d, i, heard[d]))
        self.assertIsNotNone(run.orders[1]["added"]["P05"])
        self.assertIn("about_waits_s", run.orders[0])
        self.assertEqual(set(run.orders[2]["ended_s"]), set(run.drones))

    def test_the_model_is_told_the_orders_as_heard_and_the_facts_follow(self):
        requests = []

        def ask(request):
            requests.append(request)
            return echo_ask(request)
        run = fly_nav_team_on_mock(self.nav, self.ordered, 2, "llm", ask, places=self.places)
        self.assertTrue(run.met, run.why)
        self.assertTrue(all(r["messages"][0]["content"] == TEAM_COMMAND_SYSTEM for r in requests))
        self.assertIn('"to": "team", "<drone id>" or "command"', TEAM_COMMAND_SYSTEM)
        self.assertNotIn("Nobody gives you orders", TEAM_COMMAND_SYSTEM)
        views = [json.loads(r["messages"][1]["content"]) for r in requests]
        self.assertTrue(any(v["orders"] == [] for v in views))              # before the first
        last = views[-1]
        self.assertEqual([o["text"] for o in last["orders"]],
                         ["P11 has priority.", "Add P05.", "Home early: the patrol ends at 450 s."])
        self.assertEqual(last["orders"][1]["watch_list"], list(ta.TARGETS) + ["P05"])
        self.assertEqual(last["orders"][2]["patrol_ends_at_s"], 450.0)
        self.assertTrue(all(o["from"] == "Command" and o["age_s"] >= 0 for o in last["orders"]))
        late = [v for v in views if any("watch_list" in o for o in v["orders"])]
        self.assertTrue(late and all("P05" in v["patrol"]["places"] for v in late))

    def test_a_team_without_orders_is_asked_exactly_as_before(self):
        self.assertFalse(self.patrol.orders)
        self.assertNotEqual(TEAM_SYSTEM, TEAM_COMMAND_SYSTEM)
        self.assertNotIn("COMMAND", TEAM_SYSTEM)


class ScriptTests(unittest.TestCase):
    def test_the_committed_team_missions_are_read(self):
        for name, seconds in (("team_patrol_30min", 1800.0), ("team_patrol_4h", 14400.0)):
            mission = load_mission(os.path.join(ROOT, "agentic_nav", "missions", name + ".toml"))
            self.assertEqual((mission.kind, mission.patrol_s, mission.speed_mps), ("patrol", seconds, 8.0))
            self.assertEqual(len(mission.targets), 8)
            self.assertIn("together", mission.text)

    def test_a_seed_changes_the_seed_and_nothing_else(self):
        from agentic_uav.experiments.llm import load_llm
        pinned = load_llm("default")
        seeded = script.with_seed(pinned, 3)
        self.assertEqual(seeded.options["seed"], 3)
        self.assertEqual({k: v for k, v in seeded.options.items() if k != "seed"},
                         {k: v for k, v in pinned.options.items() if k != "seed"})
        self.assertEqual((seeded.model, seeded.digest, seeded.timeout_s), (pinned.model, pinned.digest, pinned.timeout_s))
        self.assertEqual(pinned.options["seed"], 0)                          # the manifest itself untouched
        self.assertIs(script.with_seed(pinned, None), pinned)

    def test_a_start_seed_gives_its_own_start_and_the_same_one_again(self):
        names = ["Drone1", "Drone2", "Drone3", "Drone4"]
        self.assertEqual(start_delays(names, None), {"Drone1": 0.0, "Drone2": 0.1, "Drone3": 0.2, "Drone4": 0.30000000000000004})
        one, again, two = start_delays(names, 1), start_delays(names, 1), start_delays(names, 2)
        self.assertEqual(one, again)
        self.assertNotEqual(one, two)
        for delays in (one, two):
            self.assertEqual(sorted(delays), names)
            self.assertTrue(all(0.0 <= s <= START_SPREAD_S + 0.4 for s in delays.values()))
            self.assertEqual(len(set(delays.values())), 4)                   # no two begin together

    def test_a_seed_is_only_for_the_model(self):
        with redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as caught:
            import contextlib
            with contextlib.redirect_stderr(io.StringIO()):
                script.main(["--drones", "2", "--seed", "1"])
        self.assertEqual(caught.exception.code, 2)

    def test_the_script_flies_a_team_and_writes_the_record(self):
        short = NavMission("short_team", "Patrol P02, P06, P09 and P11 together for five minutes.", ta.TARGETS,
                           speed_mps=8.0, deadline_s=900.0, kind="patrol", patrol_s=300.0, hover_drain_per_s=0.03,
                           move_drain_per_m=0.004, reserve=20.0, charge_per_s=0.5)
        keep = script.load_mission
        script.load_mission = lambda path: short
        out = io.StringIO()
        try:
            with tempfile.TemporaryDirectory() as out_dir:
                with redirect_stdout(out):
                    code = script.main(["--drones", "2", "--out", out_dir, "--block", "t"])
                names = sorted(os.listdir(out_dir))
                with open(os.path.join(out_dir, next(n for n in names if n.endswith(".progress.jsonl"))),
                          encoding="utf-8") as handle:
                    rows = [json.loads(line) for line in handle]
                with open(os.path.join(out_dir, next(n for n in names if n.endswith("-t.jsonl"))), encoding="utf-8") as handle:
                    record = json.loads(handle.read())
        finally:
            script.load_mission = keep
        text = out.getvalue()
        self.assertEqual(code, 0, text[-1500:])
        self.assertEqual(len(names), 3)
        self.assertEqual(record["kind"], "nav_team_run")
        self.assertEqual(record["drones"], ["Drone1", "Drone2"])
        self.assertEqual(len(rows), sum(len(e["decisions"]["log"]) for e in record["each"].values()))
        for heading in ("## The team's patrol", "## Each drone", "## Kept apart", "## What was said (0 messages)"):
            self.assertIn(heading, text)
        self.assertRegex(text, r"\[ +\d+ s\] Drone2 rule +go_to")
        self.assertIn("**Mission: MET**", text)

    def test_the_script_can_stop_a_patrol_early_and_judge_the_cut(self):
        short = NavMission("short_team", "Patrol P02, P06, P09 and P11 together for five minutes.", ta.TARGETS,
                           speed_mps=8.0, deadline_s=900.0, kind="patrol", patrol_s=300.0, hover_drain_per_s=0.03,
                           move_drain_per_m=0.004, reserve=20.0, charge_per_s=0.5)
        keep = script.load_mission
        script.load_mission = lambda path: short
        out = io.StringIO()
        try:
            with tempfile.TemporaryDirectory() as out_dir:
                with redirect_stdout(out):
                    code = script.main(["--drones", "2", "--out", out_dir, "--block", "t", "--stop-at-s", "120"])
                with open(os.path.join(out_dir, next(n for n in os.listdir(out_dir) if n.endswith("-t.jsonl"))),
                          encoding="utf-8") as handle:
                    record = json.loads(handle.read())
                with self.assertRaises(SystemExit), redirect_stdout(io.StringIO()), self.assertLogsNothing():
                    script.main(["--drones", "2", "--out", out_dir, "--stop-at-s", "300"])   # not before the end
        finally:
            script.load_mission = keep
        text = out.getvalue()
        self.assertEqual(code, 0, text[-1500:])
        self.assertIn("**Stopped at 120 s on purpose**", text)
        cut = record["cut"]
        self.assertEqual((record["stop_at_s"], cut["cut_s"]), (120.0, 120.0))
        self.assertLess(record["duration_s"], 150.0)
        self.assertGreater(cut["visits"], 0)
        self.assertEqual(cut["visits"], sum(v["visits"] for v in cut["places"].values()))
        self.assertLessEqual(cut["longest_gap_s"], 120.0)
        self.assertEqual(cut["answers"], {"rule": sum(cut["answers"].values())})
        self.assertEqual(cut["corrected_pct"], 0.0)

    def test_the_script_refuses_what_it_cannot_fly(self):
        for argv in (["--drones", "1"], ["--drones", "5"], ["--policy", "ollama"], ["--ollama-host", "http://x"]):
            with self.assertRaises(SystemExit), redirect_stdout(io.StringIO()), self.assertLogsNothing():
                script.main(argv)

    def assertLogsNothing(self):
        import contextlib
        return contextlib.redirect_stderr(io.StringIO())



class LiveTeamTests(ta.Town):
    """The live team runner (2026-11-29), with the mock world on the real clock standing in for CarlaAir -- as the
    single drone's live path is tested: the code only a live flight runs, run before any live flight."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.short = NavMission("short_live_team", "Patrol P02, P06, P09 and P11 together for a minute.", ta.TARGETS,
                               speed_mps=8.0, deadline_s=400.0, kind="patrol", patrol_s=60.0, hover_drain_per_s=0.03,
                               move_drain_per_m=0.004, reserve=20.0, charge_per_s=0.5)

    def world(self, names):
        from agentic_uav.core.clock import RealClock
        from agentic_uav.simulator.mock_adapter import MockVehicleAdapter, MockWorld
        clock = RealClock()
        world = MockWorld(declared=names, clock=clock, obstacle_at=self.nav.hit, ground_z=mock_ground(self.nav))
        return clock, MockVehicleAdapter(world), (lambda: MockVehicleAdapter(world))

    def test_a_live_flight_keeps_the_rules_and_only_the_spawn_layout(self):
        clock, scene, connect = self.world(("Drone1", "Drone2"))
        for policy, ask, extra in (("llm", None, {}), ("rule", echo_ask, {}), ("other", None, {}),
                                   ("rule", None, {"think_s": 10.0})):
            with self.subTest(policy=policy, extra=extra), self.assertRaises(ValueError):
                fly_nav_team_live(self.nav, self.short, scene, connect, clock, 2, policy, ask, places=self.places,
                                  **extra)
        moved = NavMission(**{**self.short.__dict__, "pads_at": (25.0, 0.0)})
        # Town10HD's live flights are from its spawn; another town's mission gives its pads (2026-12-12)
        nav = self.nav

        class Named:                           # the test town, named Town10HD
            def __init__(self, real, **over):
                self._real, self._over = real, over

            def __getattr__(self, k):
                return self._over[k] if k in self._over else getattr(self._real, k)
        town10 = Named(nav, town=Named(nav.town, name="Town10HD"))
        with self.assertRaises(ValueError) as caught:
            fly_nav_team_live(town10, moved, scene, connect, clock, 2, "rule", places=self.places)
        self.assertIn("Town10HD are from its spawn", str(caught.exception))

    def test_a_live_cars_depot_is_never_on_the_drones_pads(self):
        # 2026-12-13, Town03 live: the pads on a road, the car spawned under the drones
        from types import SimpleNamespace
        from agentic_nav.nav_team_flight import DEPOT_CLEAR_M, depot_lane
        lanes = SimpleNamespace(points=[(float(x), 0.0) for x in range(-40, 41, 2)], nearest=lambda xy: 0)
        pads = {"Drone1": (0.0, 0.0), "Drone2": (0.0, 4.0)}
        i = depot_lane(lanes, pads)
        self.assertGreaterEqual(min(math.dist(lanes.points[i], p) for p in pads.values()), DEPOT_CLEAR_M)
        self.assertEqual(abs(lanes.points[i][0]), 12.0)                 # and the nearest such

    def test_a_stop_holds_every_drone_and_never_raises(self):
        """2026-11-29: Ctrl+C (or any end) tells every drone to hover where it is, through the adapter's client; one
        drone's failure does not keep the others from it, and a dead connection does not make the stop fail."""
        from agentic_nav.nav_team_flight import hover_all
        told = []

        class Client:
            def hoverAsync(self, vehicle_name):
                told.append(vehicle_name)
                if vehicle_name == "Drone2":
                    raise RuntimeError("gone")
        hover_all(lambda: SimpleNamespace(client=Client()), ["Drone1", "Drone2", "Drone3"])
        self.assertEqual(told, ["Drone1", "Drone2", "Drone3"])

        def dead():
            raise ConnectionError("no simulator")
        hover_all(dead, ["Drone1"])                                     # returns, quietly

    @unittest.skipUnless(os.environ.get("AUV_SLOW_TESTS"), "real time: set AUV_SLOW_TESTS=1 (about 3 minutes)")
    def test_the_live_team_whole_in_real_time(self):
        clock, scene, connect = self.world(("Drone1", "Drone2"))
        run = fly_nav_team_live(self.nav, self.short, scene, connect, clock, 2, "llm", echo_ask, places=self.places,
                                think_s=2.0, parallel=True, layers=True, layer_clear_first=True,
                                refusal_options=True, book_flown_only=True, show_blocked=True, blocked_at="answer")
        self.assertTrue(run.met, run.why)
        self.assertTrue(run.live["collision_polling"]["usable"])
        self.assertEqual(run.as_json()["asking"], {"think_s": 2.0, "parallel": True})
        self.assertIn("live", run.as_json())
        for d in ("Drone1", "Drone2"):
            skills = [s for s, _ in run.each[d]["skills"]]
            self.assertEqual((skills[0], run.each[d]["skills"][-1]), ("TAKE_OFF", ["LAND", "success"]))
            log = run.each[d]["decisions"]["log"]
            self.assertTrue(any(x.get("thought_s") for x in log))             # every choice waited for its answer
        self.assertEqual(run.start["delays_s"], {"Drone1": 0.0, "Drone2": 3.1})   # 0.1 s apart, and 3 s live

    def test_a_live_search_refuses_what_a_search_cannot_be(self):
        """2026-12-08 (the live demo): a search flies live as on the mock, by drones only, without claims or bids;
        a search seed is for a search."""
        from agentic_nav.nav_mission import load_mission
        clock, scene, connect = self.world(("Drone1", "Drone2"))
        search = load_mission(os.path.join(ROOT, "agentic_nav", "missions", "team_search.toml"))
        for extra in ({"cars": 1, "carla_world": object()}, {"agree": True}, {"bid": True}):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                fly_nav_team_live(self.nav, search, scene, connect, clock, 2, "rule", search_seed=1, **extra)
        with self.assertRaises(ValueError):
            fly_nav_team_live(self.nav, self.short, scene, connect, clock, 2, "rule", places=self.places, search_seed=1)

    @unittest.skipUnless(os.environ.get("AUV_SLOW_TESTS"), "real time: set AUV_SLOW_TESTS=1 (about 2 minutes)")
    def test_a_live_search_whole_in_real_time_with_its_truck_shown(self):
        """The rule team searches live (the mock world on the real clock standing in for CarlaAir): found by one
        drone, confirmed by another, judged with the search; a stand-in for CARLA's world is given the red truck at
        the hidden spot, and it is taken away at the end."""
        from dataclasses import replace
        from agentic_nav.nav_mission import load_mission
        from agentic_nav.search import pick_truck
        placed, gone = [], []

        class Actor:
            id = 7

            def set_simulate_physics(self, on):
                placed.append(("physics", on))

            def apply_control(self, control):
                placed.append(("brake", control.hand_brake))

            def destroy(self):
                gone.append(True)

        class Blueprint:
            id = "vehicle.carlamotors.firetruck"

            def has_attribute(self, name):
                return name == "color"

            def set_attribute(self, name, value):
                placed.append((name, value))

        class Library:
            def filter(self, name):
                return [Blueprint()] if name == "vehicle.carlamotors.firetruck" else []

        class World:
            def get_blueprint_library(self):
                return Library()

            def try_spawn_actor(self, bp, transform):
                placed.append(("at", round(transform.location.x, 1), round(transform.location.y, 1)))
                return Actor()

        from agentic_nav.places import make_places
        from agentic_uav.control.static_nav import StaticNav, parse_static_map
        from agentic_uav.core.clock import RealClock
        from agentic_uav.experiments.runner import load_toml
        from agentic_uav.simulator.mock_adapter import MockVehicleAdapter, MockWorld
        town = os.path.join(ROOT, "configs", "staticmap", "town10hd.toml")
        nav = StaticNav(parse_static_map(load_toml(town), town))          # the real town: the search's 42 spots
        clock = RealClock()
        world = MockWorld(declared=("Drone1", "Drone2"), clock=clock, obstacle_at=nav.hit, ground_z=mock_ground(nav))
        scene, connect = MockVehicleAdapter(world), (lambda: MockVehicleAdapter(world))
        search = load_mission(os.path.join(ROOT, "agentic_nav", "missions", "team_search.toml"))
        search = replace(search, patrol_s=150.0, deadline_s=400.0)
        run = fly_nav_team_live(nav, search, scene, connect, clock, 2, "rule",
                                places=make_places(nav, search.place_spacing_m),
                                search_seed=6, carla_world=World(), layers=True, layer_clear_first=True,
                                book_flown_only=True)
        s = run.as_json()["search"]
        self.assertEqual(s["truck_spot"], pick_truck(search.targets, 6))
        self.assertIsNotNone(s["found_by"])
        self.assertIsNotNone(s["confirmed_by"])
        self.assertNotEqual(s["found_by"], s["confirmed_by"])
        self.assertTrue(run.met, run.why)
        truck = run.live["truck"]
        self.assertEqual(truck["blueprint"], "vehicle.carlamotors.firetruck")
        self.assertLessEqual(truck["from_spot_m"], 6.0)
        self.assertIn(("color", "255,0,0"), placed)
        self.assertIn(("physics", False), placed)
        self.assertEqual(gone, [True])

if __name__ == "__main__":
    unittest.main()


class CarlaGroundTests(unittest.TestCase):
    """What CARLA's map calls ground is judged as ground (2026-12-13): Town02's pads on the sidewalk "Cube47"."""

    def test_a_drone_at_rest_on_a_sidewalk_carla_names_is_on_the_ground(self):
        from types import SimpleNamespace
        from agentic_nav.nav_team_flight import carla_ground
        world = SimpleNamespace(get_environment_objects=lambda: [
            SimpleNamespace(name="Cube47_SM_0", type="Sidewalks"), SimpleNamespace(name="Cube4_SM_0", type="Buildings")])
        judged = carla_ground([{"drone": "Drone1", "object": "Cube47", "kind": "obstacle"},
                               {"drone": "Drone1", "object": "Cube4", "kind": "obstacle"},
                               {"drone": "Drone2", "object": "Cube", "kind": "obstacle"}], world)
        self.assertEqual([c["kind"] for c in judged], ["ground", "obstacle", "obstacle"])
