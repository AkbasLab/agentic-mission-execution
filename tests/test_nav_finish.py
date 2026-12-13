"""A patrol is over only when its time is up, and the model sees the mission as Command's orders have it.

    python -m unittest tests.test_nav_finish

S2b (2026-11-19): in all sixteen runs on the orders mission, drones landed with
patrol time left and chose finish_mission, though the prompt said "only once
patrol_over". The patrol's end is now a fact the tools keep: on its pad, with
patrol time left, a drone may charge or take off again, and finish_mission is
not among "tools_now". Every other choice stays the model's.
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
from agentic_nav.nav_mission import NavMission, Order  # noqa: E402
from agentic_nav.nav_policy import PATROL_SYSTEM, echo_ask, reply_for  # noqa: E402
from agentic_nav.nav_team_flight import fly_nav_team_on_mock  # noqa: E402


def views(requests):
    return [json.loads(r["messages"][1]["content"]) for r in requests]


class FinishOnlyWhenThePatrolIsOverTests(TeamTown):
    """A model that tries to end the mission on its pad mid-patrol is refused, and ends it only once it is over."""

    def test_finish_is_offered_on_the_pad_only_once_the_patrol_is_over(self):
        requests = []

        def ask(request):                        # a model that wants to stop at every landing
            requests.append(request)
            if "charge" in json.loads(request["messages"][1]["content"])["tools_now"] or \
                    "finish_mission" in json.loads(request["messages"][1]["content"])["tools_now"]:
                return reply_for("finish_mission", {"report": "done"}, "QUIT")
            return echo_ask(request)
        run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", ask, places=self.places)
        seen = views(requests)
        mid = [v for v in seen if not v["you"]["airborne"] and "charge" in v["tools_now"]]
        self.assertTrue(mid, "no drone was ever on its pad with patrol time left: the test proves nothing")
        self.assertTrue(all("finish_mission" not in v["tools_now"] for v in mid))
        self.assertTrue(all(v["patrol"]["patrol_time_left_s"] > 0 and "patrol_over" not in v["patrol"] for v in mid))
        over = [v for v in seen if "finish_mission" in v["tools_now"]]
        self.assertTrue(over and all(v["patrol"].get("patrol_over") or v["patrol"].get("ended_early") for v in over))
        for d in run.drones:                     # nobody's mission ended before the patrol's time was up
            self.assertGreaterEqual(run.each[d]["book"]["elapsed_s"], self.patrol.patrol_s - 1.0)
        refused = [e for d in run.drones for e in run.each[d]["decisions"]["log"]
                   if any("finish_mission" in p and "cannot be used" in p for p in e.get("problems", []))
                   or any("is not one of" in p and "finish_mission" in p for p in e.get("problems", []))]
        self.assertTrue(refused, "the early finish was never refused")

    def test_the_rule_team_and_the_echo_model_fly_as_before(self):
        self.assertTrue(self.flown.met, self.flown.why)
        echoed = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places)
        self.assertTrue(echoed.met, echoed.why)

    def test_the_prompt_says_finish_mission_waits_for_patrol_over(self):
        self.assertIn('finish_mission is in "tools_now" only once "patrol_over" is true', PATROL_SYSTEM)


class MissionInForceTests(TeamTown):
    """Once Command changes the mission, the view shows the mission as ordered beside the words first given."""

    def test_the_view_shows_the_watch_list_and_end_in_force(self):
        ordered = NavMission(
            "made_up_orders", "Patrol P02, P06, P09 and P11 together for ten minutes.", ta.TARGETS, speed_mps=8.0,
            deadline_s=1500.0, kind="patrol", patrol_s=600.0, hover_drain_per_s=0.1, move_drain_per_m=0.01,
            reserve=20.0, charge_per_s=1.0,
            orders=(Order(250.0, "Add P05.", targets=ta.TARGETS + ("P05",)),
                    Order(350.0, "The patrol now ends at 450 s.", patrol_s=450.0)))
        requests = []

        def ask(request):
            requests.append(request)
            return echo_ask(request)
        fly_nav_team_on_mock(self.nav, ordered, 2, "llm", ask, places=self.places)
        seen = views(requests)
        first, last = seen[0], seen[-1]
        self.assertEqual(first["mission_in_force"]["watch_list"], list(ta.TARGETS))
        self.assertEqual(first["mission_in_force"]["patrol_ends_at_s"], 600.0)
        self.assertEqual(last["mission_in_force"]["watch_list"], list(ta.TARGETS) + ["P05"])
        self.assertEqual(last["mission_in_force"]["patrol_ends_at_s"], 450.0)
        self.assertEqual(last["mission"]["text"], ordered.text)          # the words first given, unchanged

    def test_mission_in_force_leaves_whether_to_patrol_to_commands_words(self):
        # 2026-12-12 (pursuit-1): read as "this holds", it kept the drones on patrol after Command replaced it
        from agentic_nav import nav_policy
        import inspect
        src = inspect.getsource(nav_policy)
        self.assertNotIn("where they change the mission's words, \"\n", src)
        self.assertIn("Command's orders in words say", src)
        from agentic_nav.pursuit import PURSUIT_RULE
        self.assertIn("follow works from any distance", PURSUIT_RULE)
        self.assertNotIn("Use go_to to get near first", PURSUIT_RULE)

    def test_a_mission_without_orders_has_no_mission_in_force(self):
        requests = []

        def ask(request):
            requests.append(request)
            return echo_ask(request)
        fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", ask, places=self.places)
        self.assertTrue(all("mission_in_force" not in v for v in views(requests)))


if __name__ == "__main__":
    unittest.main()
