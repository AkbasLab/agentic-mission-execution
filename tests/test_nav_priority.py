"""Command's priority as a fact: an order's `revisit_s`, shown to every drone, and part of the verdict.

    python -m unittest tests.test_nav_priority

S2b (2026-11-19): "visit P01 and P02 at least every three minutes" was words
only; four-drone teams never kept it in sixteen runs, two-drone teams in half.
The words are the objective (the user's principle), so the order now carries
the measurable part -- `revisit_s`, with the places it is `about` -- and the
team is held to it: each such place's row in the view shows how often it is to
be visited and how long until it has waited too long, and a place that waited
longer than its priority after the order fails the mission. Who goes where
stays the model's choice.
"""

from __future__ import annotations

import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import test_nav_agent as ta  # noqa: E402
from test_nav_team import TeamTown  # noqa: E402
from agentic_nav.nav_mission import NavMission, Order, load_mission, parse_mission  # noqa: E402
from agentic_nav.nav_policy import TEAM_COMMAND_SYSTEM, TEAM_SYSTEM, echo_ask  # noqa: E402
from agentic_nav.nav_team_flight import fly_nav_team_on_mock  # noqa: E402

BASE = {"mission": {"name": "o", "kind": "patrol", "text": "Patrol.", "targets": ["P02", "P06"],
                    "speeds_mps": [8.0], "speed_mps": 8.0, "patrol_s": 600.0, "deadline_s": 900.0,
                    "place_spacing_m": 60.0}}


def made_up(revisit_s, at_s=150.0):
    return NavMission(
        "made_up_priority", "Patrol P02, P06, P09 and P11 together for ten minutes.", ta.TARGETS, speed_mps=8.0,
        deadline_s=1500.0, kind="patrol", patrol_s=600.0, hover_drain_per_s=0.1, move_drain_per_m=0.01,
        reserve=20.0, charge_per_s=1.0,
        orders=(Order(at_s, "P11 has priority.", about=("P11",), revisit_s=revisit_s),))


class PriorityOrderTests(unittest.TestCase):
    """The order's priority, read and checked."""

    def test_revisit_s_is_read_and_recorded(self):
        m = parse_mission({**BASE, "orders": [{"at_s": 100.0, "text": "P02 first.", "about": ["P02"],
                                               "revisit_s": 120}]})
        self.assertEqual(m.orders[0].revisit_s, 120.0)
        self.assertEqual(m.as_json()["orders"][0]["revisit_s"], 120.0)
        plain = parse_mission({**BASE, "orders": [{"at_s": 100.0, "text": "P02 first.", "about": ["P02"]}]})
        self.assertNotIn("revisit_s", plain.as_json()["orders"][0])        # without it, recorded as before

    def test_a_priority_needs_its_places_and_a_positive_time(self):
        for bad in ([{"at_s": 100.0, "text": "a", "revisit_s": 120}],                       # no places
                    [{"at_s": 100.0, "text": "a", "about": ["P02"], "revisit_s": 0}],
                    [{"at_s": 100.0, "text": "a", "about": ["P02"], "revisit_s": "often"}]):
            with self.assertRaises(ValueError):
                parse_mission({**BASE, "orders": bad})

    def test_the_test_mission_carries_the_three_minutes(self):
        m = load_mission(os.path.join(ROOT, "agentic_nav", "missions", "team_patrol_30min_orders.toml"))
        self.assertEqual((m.orders[0].about, m.orders[0].revisit_s), (("P01", "P02"), 180.0))
        self.assertIn("every three minutes", m.orders[0].text)                # the words unchanged


class PriorityTeamTests(TeamTown):
    """The priority on the made-up town: in every drone's view once heard, and in the verdict."""

    def test_the_view_shows_each_priority_place_and_when_it_is_due(self):
        requests = []

        def ask(request):
            requests.append(request)
            return echo_ask(request)
        fly_nav_team_on_mock(self.nav, made_up(300.0), 2, "llm", ask, places=self.places)
        views = [json.loads(r["messages"][1]["content"]) for r in requests]
        self.assertTrue(all(r["messages"][0]["content"] == TEAM_COMMAND_SYSTEM for r in requests))
        before = [v for v in views if not v["orders"]]
        after = [v for v in views if v["orders"]]
        self.assertTrue(before and after)
        self.assertTrue(all("priority_every_s" not in row for v in before for row in v["patrol"]["places"].values()))
        for v in after:
            row = v["patrol"]["places"]["P11"]
            self.assertEqual(row["priority_every_s"], 300.0)
            self.assertLessEqual(row["priority_due_in_s"], 300)
            self.assertTrue(all("priority_every_s" not in r for n, r in v["patrol"]["places"].items() if n != "P11"))
            self.assertEqual(v["orders"][0]["priority"], {"places": ["P11"], "every_s": 300.0})
        self.assertTrue(any(v["patrol"]["places"]["P11"]["priority_due_in_s"] < 300 for v in after))   # it counts down
        self.assertIn('"priority_due_in_s"', TEAM_COMMAND_SYSTEM)
        self.assertNotIn("PRIORITIES", TEAM_SYSTEM)                           # a team without orders: as before

    def test_a_priority_kept_is_met_and_one_broken_is_not(self):
        kept = fly_nav_team_on_mock(self.nav, made_up(450.0), 2, "rule", places=self.places)
        self.assertTrue(kept.met, kept.why)
        self.assertTrue(kept.orders[0]["priority"]["P11"]["kept"])
        broken = fly_nav_team_on_mock(self.nav, made_up(5.0), 2, "rule", places=self.places)
        self.assertFalse(broken.met)
        self.assertIn("P11 waited", broken.why)
        self.assertIn("after Command's priority (every 5 s)", broken.why)
        row = broken.orders[0]["priority"]["P11"]
        self.assertFalse(row["kept"])
        self.assertGreater(row["longest_s"], 5.0)
        self.assertEqual(row["from_s"], 150.0)

    def test_a_team_without_priorities_is_judged_as_before(self):
        self.assertTrue(self.flown.met, self.flown.why)
        self.assertNotIn("Command's priority", self.flown.why)


if __name__ == "__main__":
    unittest.main()
