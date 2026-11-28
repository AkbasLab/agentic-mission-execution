"""The top view's mission panel (agentic_nav/mission_feed.py), 2026-11-25: a team flight's live record read into the
mission clock, the drones and cars, each one's latest choice and battery, and the message board.

    python -m unittest tests.test_mission_feed
"""

import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav.mission_feed import KEEP_MESSAGES, MissionFeed, compact  # noqa: E402


def reply(tool, params, say=None):
    r = {"selected_tool": tool, "parameters": params}
    if say is not None:
        r["say"] = say
    return json.dumps(r)


class FeedTests(unittest.TestCase):
    def test_clock_vehicles_and_latest_choice(self):
        f = MissionFeed()
        f.add(json.dumps({"drone": "Drone2", "at": 100.0, "kind": "procedural", "battery": 99.8,
                          "decision": {"objective": "take off"}}))
        f.add(json.dumps({"drone": "Drone1", "at": 102.0, "decided_at": 112.0, "kind": "llm", "tool": "go_to",
                          "parameters": {"target": "P05", "speed_mps": 5.0}, "battery": 98.0,
                          "replies": [reply("go_to", {"target": "P05"})]}))
        f.add(json.dumps({"drone": "Car1", "at": 105.0, "kind": "llm", "tool": "go_to", "battery": 100.0,
                          "parameters": {"target": "P01", "speed_mps": 8.0}, "context": {"you": {"kind": "car"}}}))
        s = f.snapshot()
        self.assertEqual((s["drones"], s["cars"], s["decisions"]), (2, 1, 2))
        self.assertEqual(s["mission_time_s"], 12.0)                       # from the first ask to the last decision
        self.assertEqual(s["vehicles"]["Drone1"]["tool"], "go_to")
        self.assertEqual(s["vehicles"]["Drone2"]["doing"], "take off")
        self.assertEqual(s["vehicles"]["Car1"]["kind"], "car")

    def test_the_words_come_from_the_used_reply(self):
        f = MissionFeed()
        f.add({"drone": "Drone3", "at": 50.0, "kind": "corrected", "tool": "hold", "parameters": {"duration_s": 10},
               "replies": [reply("go_to", {"target": "P07"}, [{"to": "team", "text": "going to P07"}]),
                           reply("hold", {"duration_s": 10}, [{"to": "Drone1", "text": "waiting for you"}])]})
        f.add({"drone": "Drone4", "at": 60.0, "kind": "fallback", "tool": "hold", "parameters": {},
               "replies": [reply("go_to", {}, [{"to": "team", "text": "not sent"}])]})
        f.add({"drone": "Drone1", "at": 70.0, "kind": "llm", "said": [{"to": "team", "text": "as recorded"}]})
        m = f.snapshot()["messages"]
        self.assertEqual([(x["from"], x["to"], x["text"]) for x in m],
                         [("Drone3", "Drone1", "waiting for you"), ("Drone1", "team", "as recorded")])
        self.assertEqual(m[0]["at_s"], 0.0)

    def test_what_is_not_a_record_is_passed_over(self):
        f = MissionFeed()
        f.add('{"drone": "Drone1", "at": 1')           # a line still being written
        f.add("")
        f.add({"note": "no vehicle"})
        self.assertEqual(f.bad_lines, 1)
        self.assertEqual(f.snapshot()["drones"], 0)

    def test_compact_keeps_only_what_the_panel_uses(self):
        rec = {"drone": "Drone1", "at": 1.0, "kind": "llm", "tool": "go_to", "parameters": {"target": "P01"},
               "context": {"you": {"x": 1.0}, "routes": {"huge": "x" * 10000}}, "prompt_digest": "abc",
               "replies": [reply("go_to", {"target": "P01"}, [{"to": "team", "text": "hi"}])]}
        out = compact(rec)
        self.assertNotIn("context", out)
        self.assertNotIn("replies", out)
        self.assertEqual(out["said"], [{"to": "team", "text": "hi"}])
        self.assertLess(len(json.dumps(out)), 300)

    def test_a_record_cut_on_vega_keeps_its_positions_and_places(self):
        full = {"drone": "Drone1", "at": 10.0, "kind": "llm", "tool": "go_to", "parameters": {"target": "P02"},
                "context": {"you": {"x": 5.0, "y": -3.0, "altitude_m": 12.0, "airborne": True},
                            "places": {"P02": {"x": 100.0, "y": -50.0}},
                            "patrol": {"places": {"P02": {"team_visits": 3, "since_last_visit_by_anyone_s": 40,
                                                          "teammate_at_or_going": "Drone2"}}}}}
        for rec in (full, compact(full)):
            f = MissionFeed()
            f.add(rec)
            s = f.snapshot()
            self.assertEqual(s["vehicles"]["Drone1"]["pos"], [5.0, -3.0, 12.0])
            self.assertTrue(s["vehicles"]["Drone1"]["airborne"])
            self.assertEqual(s["places"]["P02"]["visits"], 3)
            self.assertEqual(s["places"]["P02"]["holder"], "Drone2")

    def test_tracks_are_the_routes_sent_a_drones_waypoints_and_a_cars_road(self):
        f = MissionFeed()
        f.add({"drone": "Drone1", "at": 1.0, "kind": "llm", "tool": "go_to", "context": {"you": {"x": 0.0, "y": 0.0}},
               "decision": {"command": {"waypoints": [{"x": 10.0, "y": 0.0, "altitude_m": 20.0}, {"x": 10.0, "y": 5.0}]}}})
        f.add({"drone": "Car1", "at": 2.0, "kind": "llm", "tool": "go_to", "context": {"you": {"x": 1.0, "y": 1.0, "kind": "car"}},
               "decision": {"kind": "start", "waypoints": [[2.0, 1.0], [3.0, 1.0]]}})
        v = f.snapshot()["vehicles"]
        self.assertEqual(v["Drone1"]["tracks"], [[[0.0, 0.0], [10.0, 0.0], [10.0, 5.0]]])
        self.assertEqual(v["Car1"]["tracks"], [[[1.0, 1.0], [2.0, 1.0], [3.0, 1.0]]])

    def test_the_board_keeps_the_last_messages(self):
        f = MissionFeed()
        for i in range(KEEP_MESSAGES + 10):
            f.add({"drone": "Drone1", "at": float(i), "kind": "llm", "said": [{"to": "team", "text": str(i)}]})
        self.assertEqual(f.snapshot()["messages_total"], KEEP_MESSAGES)
        self.assertEqual(f.snapshot(3)["messages"][-1]["text"], str(KEEP_MESSAGES + 9))


if __name__ == "__main__":
    unittest.main()
