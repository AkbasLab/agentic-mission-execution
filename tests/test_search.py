"""A team search: something hidden in Town10HD, found and confirmed together (agentic_nav/search.py, 2026-12-04).

    python -m unittest tests.test_search

On the real map (the mission's 42 spots at 30 m), the mock flying four drones. What is tested is what the search
adds to the patrol: the mission file's [search] table, where the thing is hidden, the shared log of who saw it,
the rule team's search and confirmation, what each drone's model is told in each information mode, and the
verdict.
"""

from __future__ import annotations

import json
import math
import os
import sys
import unittest
from dataclasses import replace

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_uav.control.static_nav import StaticNav, parse_static_map  # noqa: E402
from agentic_uav.experiments.runner import load_toml  # noqa: E402
from agentic_nav.nav_mission import load_mission, parse_mission  # noqa: E402
from agentic_nav.nav_policy import echo_ask  # noqa: E402
from agentic_nav.nav_team_flight import fly_nav_team_on_mock  # noqa: E402
from agentic_nav.places import make_places  # noqa: E402
from agentic_nav.search import (ROUTES_SHOWN, Search, SearchLog, pick_truck, points_beside_teammates,  # noqa: E402
                                search_system, viewpoints)
from agentic_nav.team import team_scenario  # noqa: E402

MISSION = os.path.join(ROOT, "agentic_nav", "missions", "team_search.toml")
MAP = os.path.join(ROOT, "configs", "staticmap", "town10hd.toml")
SETTINGS = dict(layers=True, layer_clear_first=True, book_flown_only=True)


class SearchSpecTests(unittest.TestCase):
    """The mission file, the hiding place, the log: no flight."""

    def test_the_mission_file_is_a_patrol_of_42_spots_with_a_search(self):
        m = load_mission(MISSION)
        self.assertEqual((m.kind, len(m.targets), m.place_spacing_m), ("patrol", 42, 30.0))
        self.assertEqual(m.search, Search("the red truck", 20.0, "board"))
        self.assertEqual(m.as_json()["search"], {"what": "the red truck", "sight_m": 20.0, "info": "board"})

    def test_a_bad_search_table_is_refused(self):
        data = load_toml(MISSION)
        for bad, word in (({"info": "telepathy"}, "info"), ({"sight_m": "far"}, "sight_m"), ({"where": "P01"}, "where")):
            with self.subTest(bad=bad), self.assertRaises(ValueError) as caught:
                parse_mission({**data, "search": {**data["search"], **bad}})
            self.assertIn(word, str(caught.exception))
        with self.assertRaises(ValueError):                    # a search is a patrol
            parse_mission({**data, "mission": {**data["mission"], "kind": "visit", "patrol_s": 0}})

    def test_a_mission_without_a_search_is_recorded_as_before(self):
        patrol = load_mission(os.path.join(ROOT, "agentic_nav", "missions", "team_patrol_30min.toml"))
        self.assertIsNone(patrol.search)
        self.assertNotIn("search", patrol.as_json())

    def test_seeds_hide_it_at_different_spots_and_each_seed_always_at_the_same(self):
        spots = [f"P{i:02d}" for i in range(1, 43)]
        picked = [pick_truck(spots, k) for k in range(42)]
        self.assertEqual(sorted(picked), spots)               # every spot once
        self.assertEqual(pick_truck(spots, 5), pick_truck(list(reversed(spots)), 5))

    def test_the_second_drone_to_see_it_confirms_and_ends_the_search_for_everyone(self):
        ended = []

        class Book:
            def __init__(self, name):
                self.name = name

            def end_early(self, why):
                ended.append((self.name, why))
        log = SearchLog(Search(), "P07", (10.0, 20.0), start=100.0)
        log.cores = [Book("Drone1"), Book("Drone2")]
        log.saw("Drone2", 130.0, 10.0, 20.0)
        log.saw("Drone2", 140.0, 10.0, 20.0)                  # the finder again: no confirmation
        self.assertFalse(log.over)
        self.assertEqual(ended, [])
        log.saw("Drone1", 150.0, 10.0, 20.0)
        self.assertTrue(log.over)
        self.assertEqual([n for n, _ in ended], ["Drone1", "Drone2"])
        self.assertIn("found by Drone2 and confirmed by Drone1", ended[0][1])
        self.assertEqual({k: log.as_json()[k] for k in ("found_by", "found_at_s", "confirmed_by", "confirmed_at_s")},
                         {"found_by": "Drone2", "found_at_s": 30.0, "confirmed_by": "Drone1", "confirmed_at_s": 50.0})

    def test_the_instructions_say_what_each_mode_knows(self):
        board, talk, none = (search_system(i) for i in ("board", "talk", "none"))
        self.assertIn("spots_searched_by_team", board)
        self.assertIn("points_to_see_it_from", board)
        self.assertIn("NOT\n  which spots it has searched", talk)
        self.assertIn('"say"', talk)
        self.assertIn("you cannot talk to each other", none)
        self.assertNotIn('"say"', none)
        for s in (board, talk, none):
            self.assertIn("3 m across", s)


class SearchFlightTests(unittest.TestCase):
    """Four drones on the mock, in Town10HD."""

    @classmethod
    def setUpClass(cls):
        cls.nav = StaticNav(parse_static_map(load_toml(MAP), MAP))
        cls.mission = load_mission(MISSION)
        cls.places = make_places(cls.nav, cls.mission.place_spacing_m)
        cls.rule = fly_nav_team_on_mock(cls.nav, cls.mission, 4, "rule", places=cls.places, search_seed=1, **SETTINGS)

    def test_the_thing_is_one_of_the_studys_targets_seen_within_sight(self):
        log_xy = tuple(self.rule.search["truck_xy"])
        sc = team_scenario(self.nav, self.mission, ["Drone1", "Drone2"], truck=log_xy)
        self.assertEqual((sc.detection.radius_m, sc.mission.targets_to_find), (20.0, 1))
        self.assertEqual(sc.targets.fixed, (log_xy,))
        plain = team_scenario(self.nav, self.mission, ["Drone1", "Drone2"])
        self.assertEqual(plain.mission.targets_to_find, 0)

    def test_the_rule_team_finds_confirms_and_comes_home(self):
        s = self.rule.search
        self.assertTrue(self.rule.met, self.rule.why)
        self.assertEqual(s["truck_spot"], pick_truck(self.mission.targets, 1))
        self.assertNotEqual(s["found_by"], s["confirmed_by"])
        self.assertLess(s["found_at_s"], s["confirmed_at_s"])
        self.assertEqual(s["spots_searched_more_than_once"], 0)       # the board: nobody searches a spot twice
        self.assertIn("found by", self.rule.why)
        for d, e in self.rule.each.items():                             # every drone saw the end, and finished
            self.assertTrue(e["finished"], d)
            self.assertIn("the search is over", e["book"].get("ended", ""))
        self.assertGreaterEqual(self.rule.apart["min_m"], 3.0)

    def test_a_confirmation_comes_from_beside_the_finder_never_over_it(self):
        s = self.rule.search
        a, b = s["sightings"][s["found_by"]], s["sightings"][s["confirmed_by"]]
        self.assertEqual((a["x"], a["y"]), (b["x"], b["y"]))           # both saw the one thing
        path, t = self.rule.each[s["confirmed_by"]]["path"], s["confirmed_at_s"]
        p, q = next((p, q) for p, q in zip(path, path[1:]) if p[0] <= t <= q[0])     # the leg it was on: its corners
        f = 0.0 if q[0] == p[0] else (t - p[0]) / (q[0] - p[0])                       # only, so where along it
        x, y = p[1] + f * (q[1] - p[1]), p[2] + f * (q[2] - p[2])
        self.assertLessEqual(math.hypot(x - a["x"], y - a["y"]), 20.0 + 0.5)
        finder = self.rule.each[s["found_by"]]["path"]
        self.assertGreaterEqual(min(math.hypot(x - f[1], y - f[2]) for f in finder if abs(f[0] - t) < 5), 3.0)

    def test_viewpoints_are_within_sight_and_clear_of_a_teammate_over_it(self):
        class Team:
            drone = "Drone2"

            def mates(self):
                return {"Drone1": {"x": 121.6, "y": -59.0, "airborne": True}}
        book = type("Book", (), {})()
        book.nav, book.team = self.nav, Team()
        points = viewpoints(book, (121.6, -59.0), Search())
        self.assertTrue(points)
        for x, y in points:
            self.assertLessEqual(math.hypot(x - 121.6, y + 59.0), 20.0)
            self.assertGreaterEqual(math.hypot(x - 121.6, y + 59.0), 10.0)

    def test_what_each_drones_model_is_told_in_each_mode(self):
        for info in ("board", "talk", "none"):
            with self.subTest(info=info):
                asked = []

                def ask(request):
                    asked.append(request)
                    return echo_ask(request)
                mission = replace(self.mission, search=replace(self.mission.search, info=info))
                run = fly_nav_team_on_mock(self.nav, mission, 4, "llm", ask, places=self.places, search_seed=1,
                                           show_blocked=True, refusal_options=True, **SETTINGS)
                self.assertEqual(run.search["info"], info)
                self.assertIsNotNone(run.search["found_by"])
                contexts = [json.loads(r["messages"][1]["content"]) for r in asked]
                flying = [c for c in contexts if c["you"]["airborne"] and "search" in c]
                self.assertTrue(flying)
                c = flying[len(flying) // 2]
                self.assertEqual(len(c["spots"]), 42)
                self.assertNotIn("places", c)
                self.assertNotIn("patrol", c)
                self.assertNotIn("between", c["routes"])
                self.assertLessEqual(len(c["routes"]["from_here_to"]), ROUTES_SHOWN + 2)   # + home, + the thing's spot
                self.assertLess(max(len(r["messages"][1]["content"]) for r in asked), 12000)  # it fits, with room
                mates = c["team"].values()
                if info == "board":
                    self.assertIn("spots_searched_by_team", c["search"])
                    self.assertIn("messages", c)
                else:
                    self.assertNotIn("spots_searched_by_team", c["search"])
                    self.assertFalse(any("flying_to" in m or "at_place" in m for m in mates))
                    self.assertTrue(all(m.get("doing") in (None, "flying", "hovering", "on its pad", "taking off",
                                                           "landing", "over its pad", "nothing heard yet")
                                        for m in mates))
                self.assertEqual("messages" in c, info != "none")

    def test_talk_points_shows_clear_points_beside_each_hovering_teammate(self):
        """talk_points (2026-12-05): talk, plus the geometry the board gives -- clear points within sight of any
        hovering teammate, nothing of what it has seen. (On the rule's flight nobody hovers while another is asked:
        the second drone confirms 0.6 s after the find. So the teammates are set here.)"""
        class Team:
            drone = "Drone2"

            def mates(self):
                return {"Drone1": {"x": 121.6, "y": -59.0, "airborne": True, "doing": "holding"},
                        "Drone3": {"x": 40.0, "y": 10.0, "airborne": True, "doing": "hovering at P05"},
                        "Drone4": {"x": 0.0, "y": 0.0, "airborne": True, "doing": "flying to P12"},
                        "Drone5": {"x": 60.0, "y": 60.0, "airborne": False, "doing": "landed on its pad"}}
        book = type("Book", (), {})()
        book.nav, book.team = self.nav, Team()
        beside = points_beside_teammates(book, Search())
        self.assertEqual(sorted(beside), ["Drone1", "Drone3"])
        for mate, (mx, my) in (("Drone1", (121.6, -59.0)), ("Drone3", (40.0, 10.0))):
            self.assertTrue(1 <= len(beside[mate]) <= 4)
            for x, y in beside[mate]:
                self.assertLessEqual(math.hypot(x - mx, y - my), 20.0)
        self.assertIn("points_beside_teammates", search_system("talk_points"))
        self.assertNotIn("points_beside_teammates", search_system("talk"))
        self.assertIn("only if it tells you", search_system("talk_points"))

    def test_talk_plan_opens_with_each_drone_saying_its_plan_in_turn(self):
        """talk_plan (2026-12-06): before anyone takes off each drone's model says its plan, in the start order, and
        hears the words of those before it -- only as words: nothing structured is shared, and nothing says how to
        divide the town. (A short search: the round is what is tested, not the find.)"""
        asked = []

        def planner(request):
            reply = json.loads(echo_ask(request))
            me = json.loads(request["messages"][1]["content"])["you"]["id"]
            asked.append((me, request))
            reply["say"] = [{"to": "team", "text": f"{me} will search its own corner"}]
            return json.dumps(reply)
        short = replace(self.mission, patrol_s=30.0, deadline_s=200.0,
                        search=replace(self.mission.search, info="talk_plan"))
        run = fly_nav_team_on_mock(self.nav, short, 4, "llm", planner, places=self.places, search_seed=1,
                                   start_seed=2, **SETTINGS)
        order = sorted(run.start["delays_s"], key=lambda d: (run.start["delays_s"][d], d))
        first = {}
        for me, request in asked:
            first.setdefault(me, request)
        self.assertEqual(list(first), order)                           # asked first in the start order
        for i, me in enumerate(order):
            c = json.loads(first[me]["messages"][1]["content"])
            note = c["search"]["planning_round"]
            self.assertFalse(c["you"]["airborne"])
            self.assertEqual(c["tools_now"], ["take_off"])
            self.assertIn("You speak first." if i == 0 else f"Already spoken: {', '.join(order[:i])}", note)
            self.assertIn("You speak last." if i == 3 else "Still to speak after you", note)
            heard = json.dumps(c.get("messages", []))
            for earlier in order[:i]:                                  # it has heard every plan said before its own
                self.assertIn(f"{earlier} will search its own corner", heard)
            for later in order[i + 1:]:
                self.assertNotIn(f"{later} will search", heard)
            self.assertNotIn("planned", json.dumps(c["team"]))         # whose turn is over is never shown as a fact
        self.assertEqual([t["from"] for t in run.radio["texts"][:4]], order)
        later = [json.loads(r["messages"][1]["content"]) for _, r in asked[4:]]
        self.assertTrue(later)
        self.assertFalse(any("planning_round" in c.get("search", {}) for c in later))   # the round happens once
        system = search_system("talk_plan")
        self.assertIn("PLAN TOGETHER FIRST", system)
        self.assertIn("points_beside_teammates", system)
        for info in ("board", "talk", "none", "talk_points"):
            self.assertNotIn("PLAN TOGETHER", search_system(info))

    def test_a_drone_that_cannot_talk_sends_nothing(self):
        mission = replace(self.mission, search=replace(self.mission.search, info="none"))

        def chatty(request):
            reply = json.loads(echo_ask(request))
            reply["say"] = [{"to": "team", "text": "I see it"}]
            return json.dumps(reply)
        run = fly_nav_team_on_mock(self.nav, mission, 2, "llm", chatty, places=self.places, search_seed=1, **SETTINGS)
        self.assertEqual(run.search["texts_sent"], 0)
        self.assertEqual(run.radio["texts"], [])

    def test_a_search_never_found_is_not_met(self):
        short = replace(self.mission, patrol_s=20.0, deadline_s=200.0)
        run = fly_nav_team_on_mock(self.nav, short, 2, "rule", places=self.places, search_seed=1, **SETTINGS)
        self.assertFalse(run.met)
        self.assertIn("the red truck was not found", run.why)

    def test_a_search_is_flown_by_drones_with_no_opening_round(self):
        for extra in ({"cars": 1}, {"agree": True}):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                fly_nav_team_on_mock(self.nav, self.mission, 2, "rule", places=self.places, search_seed=1, **extra)
        patrol = load_mission(os.path.join(ROOT, "agentic_nav", "missions", "team_patrol_30min.toml"))
        with self.assertRaises(ValueError):
            fly_nav_team_on_mock(self.nav, patrol, 2, "rule", search_seed=1)


class ConfirmationStudyTests(unittest.TestCase):
    """NAV-04 (2026-12-07): arm A, the finder told to wait near the thing (`finder = "near"`, the *_near missions);
    arm B, routes to the points beside teammates (`point_routes`). Both off by default, and then nothing changes."""

    TOWNS = ("town01", "town03", "town04")

    @classmethod
    def setUpClass(cls):
        cls.nav = StaticNav(parse_static_map(load_toml(MAP), MAP))
        cls.mission = load_mission(MISSION)
        cls.places = make_places(cls.nav, cls.mission.place_spacing_m)

    def test_the_near_missions_differ_from_their_towns_only_in_the_finders_words(self):
        for town in self.TOWNS:
            with self.subTest(town=town):
                base = load_mission(os.path.join(ROOT, "agentic_nav", "missions", f"team_search_{town}.toml"))
                near = load_mission(os.path.join(ROOT, "agentic_nav", "missions", f"team_search_{town}_near.toml"))
                self.assertEqual(near.search.finder, "near")
                self.assertEqual(near.as_json()["search"]["finder"], "near")
                a, b = base.as_json(), near.as_json()
                for d in (a, b):
                    d.pop("name", None)
                    d.pop("text", None)
                    d["search"].pop("finder", None)
                self.assertEqual(a, b)
                self.assertEqual(near.name, f"team_search_{town}_near")
                self.assertIn("stays with it and tells the team", base.text)
                self.assertIn("stays within sight of it, leaving its spot free for the one who confirms, and tells "
                              "the team", near.text)
                self.assertEqual(base.text.replace(
                    "stays with it and tells", "stays within sight of it, leaving its spot free for the one who "
                    "confirms, and tells"), near.text)

    def test_by_default_a_search_and_its_instructions_are_as_before(self):
        self.assertEqual(Search().as_json(), {"what": "a red truck", "sight_m": 20.0, "info": "board"})
        self.assertEqual(load_mission(MISSION).as_json()["search"],
                         {"what": "the red truck", "sight_m": 20.0, "info": "board"})
        import subprocess
        import types
        old = subprocess.run(["git", "show", "68e7c03:agentic_nav/search.py"], cwd=ROOT, capture_output=True,
                             text=True, encoding="utf-8")
        if old.returncode != 0:
            self.skipTest("68e7c03 is not in this checkout")
        module = types.ModuleType("agentic_nav.search_68e7c03")
        module.__package__ = "agentic_nav"
        sys.modules[module.__name__] = module                         # dataclasses look their module up
        try:
            exec(compile(old.stdout, "search_68e7c03.py", "exec"), module.__dict__)
        finally:
            sys.modules.pop(module.__name__, None)
        for info in ("board", "talk", "none", "talk_points", "talk_plan"):
            with self.subTest(info=info):
                self.assertEqual(search_system(info), module.search_system(info))
                self.assertEqual(search_system(info, "over"), module.search_system(info))

    def test_near_changes_only_where_the_finder_waits(self):
        for info in ("board", "talk", "none", "talk_points", "talk_plan"):
            with self.subTest(info=info):
                over, near = search_system(info), search_system(info, "near")
                self.assertIn("Stay with it (go_to that spot, then\n  hold)", over)
                self.assertNotIn("Stay with it", near)
                self.assertIn("leave\n  its spot free for the one who confirms", near)
                self.assertIn("where you wait is yours to choose", near)
                self.assertIn("go_to its spot if that is clear", near)
                tail = over[over.index("- When the search is over"):]
                self.assertEqual(tail, near[near.index("- When the search is over"):])
                head = over[:over.index("- WHEN YOU SEE IT")]
                self.assertEqual(head, near[:near.index("- WHEN YOU SEE IT")])

    def test_bad_values_are_refused(self):
        with self.assertRaises(ValueError):
            Search(finder="beside")
        for info in ("board", "talk", "none"):
            with self.subTest(info=info), self.assertRaises(ValueError) as caught:
                Search(info=info, point_routes=True)
            self.assertIn("point_routes", str(caught.exception))
        self.assertTrue(Search(info="talk_plan", point_routes=True).as_json()["point_routes"])
        data = load_toml(MISSION)
        for bad, word in (({"finder": 3}, "finder"), ({"point_routes": "yes"}, "point_routes"),
                          ({"finder": "under"}, "finder")):
            with self.subTest(bad=bad), self.assertRaises(ValueError) as caught:
                parse_mission({**data, "search": {**data["search"], **bad}})
            self.assertIn(word, str(caught.exception))

    def _fly_with_a_hoverer(self, point_routes: bool):
        """Drone1 takes off and holds where it is; the others fly as echo_ask has them. So while they are asked a
        teammate is hovering, and talk_points shows points beside it."""
        asked = []

        def ask(request):
            asked.append(request)
            reply = json.loads(echo_ask(request))
            c = json.loads(request["messages"][1]["content"])
            if c["you"]["id"] == "Drone1" and c["you"]["airborne"] and "hold" in c["tools_now"]:
                reply.update(selected_tool="hold", parameters={"duration_s": 30})
            return json.dumps(reply)
        mission = replace(self.mission, patrol_s=90.0, deadline_s=400.0,
                          search=replace(self.mission.search, info="talk_points", point_routes=point_routes))
        run = fly_nav_team_on_mock(self.nav, mission, 4, "llm", ask, places=self.places, search_seed=1,
                                   show_blocked=True, refusal_options=True, blocked_at="answer", **SETTINGS)
        contexts = [json.loads(r["messages"][1]["content"]) for r in asked]
        return run, [c for c in contexts if c["you"]["airborne"] and c.get("search", {}).get("points_beside_teammates")]

    def test_point_routes_give_each_point_beside_a_teammate_a_route_as_a_spot_has(self):
        run, shown = self._fly_with_a_hoverer(True)
        self.assertTrue(run.search.get("point_routes"))
        self.assertTrue(shown, "no ask showed points beside a hovering teammate")
        rows = 0
        for c in shown:
            table = c["routes"]["from_here_to"]
            points = [p for pts in c["search"]["points_beside_teammates"].values() for p in pts]
            for x, y in points:
                label = f"[{x:g}, {y:g}]"
                if label in table:
                    rows += 1
                    row = table[label]
                    if row.get("reachable"):
                        self.assertTrue({"route_m", "time_s", "legs", "battery_percent"} <= set(row), row)
                        self.assertGreater(row["time_s"], 0.0)
            self.assertFalse([k for k in table if k.startswith("[") and json.loads(k) not in points])
            self.assertIn("go_to with target [x, y]", c["routes"]["points_note"])
        self.assertGreater(rows, 0)

    def test_the_look_up_rule_is_there_only_with_lookups(self):
        for info in ("board", "talk", "none", "talk_points", "talk_plan"):
            with self.subTest(info=info):
                off, on = search_system(info), search_system(info, "over", True)
                self.assertNotIn("LOOK THINGS UP", off)
                self.assertIn("LOOK THINGS UP", on)
                self.assertIn("at most 3 times for one choice", on)
                self.assertEqual(on.replace(on[on.index("- LOOK THINGS UP"):on.index("- WHEN YOU SEE IT")], ""), off)
        self.assertTrue(Search(info="talk", lookups=True).as_json()["lookups"])
        self.assertNotIn("lookups", Search(info="talk").as_json())

    def _fly_looking_up(self, calls_per_round, think_s=0.5):
        """A stand-in for the model on Ollama's tool calling: in each choice it makes `calls_per_round` look-ups a
        round -- points within sight of Drone1, then the route to the first point it got -- until it is offered no
        tools or has looked up twice, then answers as the rule would."""
        seen = []

        class Asker:
            calls = 0

            def __call__(self, request):                 # never used with look-ups on
                raise AssertionError("asked without chat_round")

            def chat_round(self, ask):
                seen.append(ask)
                tool_msgs = [m for m in ask["messages"] if m.get("role") == "tool"]
                if ask.get("tools") and len(tool_msgs) < 2 * max(1, calls_per_round) and calls_per_round:
                    got = [json.loads(m["content"]) for m in tool_msgs if m["content"].startswith("{")]
                    pts = next((g["points"] for g in got if g.get("points")), None)
                    if pts:
                        call = {"name": "route_to", "arguments": {"target": pts[0]}}
                    else:
                        call = {"name": "points_within_sight", "arguments": {"of": "Drone1"}}
                    calls = [call] * calls_per_round
                    return {"content": "", "tool_calls": calls, "tokens": 10,
                            "assistant": {"role": "assistant", "content": "", "tool_calls": [
                                {"function": c} for c in calls]}}
                return {"content": ask["meta"]["rule_reply"], "tool_calls": [], "tokens": 5,
                        "assistant": {"role": "assistant", "content": ask["meta"]["rule_reply"]}}
        mission = replace(self.mission, patrol_s=60.0, deadline_s=400.0,
                          search=replace(self.mission.search, info="talk", lookups=True))
        run = fly_nav_team_on_mock(self.nav, mission, 2, "llm", Asker(), places=self.places, search_seed=1,
                                   show_blocked=True, refusal_options=True, blocked_at="answer", think_s=think_s,
                                   **SETTINGS)
        return run, seen

    def test_look_ups_are_served_over_mcp_recorded_and_paid_for(self):
        run, seen = self._fly_looking_up(1)
        self.assertTrue(run.search.get("lookups"))
        entries = [d for e in run.each.values() for d in e["decisions"]["log"] if d.get("lookups")]
        self.assertTrue(entries, "no choice made a look-up")
        looks = [x for d in entries for x in d["lookups"]]
        self.assertEqual({x["tool"] for x in looks}, {"points_within_sight", "route_to"})
        for x in looks:
            if not x["is_error"]:
                got = json.loads(x["result"])
                if x["tool"] == "points_within_sight":
                    self.assertEqual(got["of"], "Drone1")
                    for px, py in got["points"]:
                        self.assertLessEqual(math.hypot(px - got["at"][0], py - got["at"][1]), 20.0)
                else:
                    self.assertIn("reachable", got)
        for d in entries:                                 # each round is an ask, paid as one: think_s of mission time
            rounds = sum(r["rounds"] for r in d["ask_rounds"])
            self.assertAlmostEqual(d["thought_s"], 0.5 * rounds, places=6)
            self.assertLessEqual(sum(x["made"] for x in d["lookups"]), 3)
        offered = [a for a in seen if a.get("tools")]
        self.assertTrue(offered)
        self.assertEqual(sorted(t["function"]["name"] for t in offered[0]["tools"]),
                         ["points_within_sight", "route_to"])
        self.assertTrue(all(a.get("schema") is None for a in offered))     # tools on: no reply schema

    def test_at_most_three_look_ups_then_it_must_answer(self):
        run, seen = self._fly_looking_up(2)               # two calls a round: 2, then 1 more allowed, then answer
        entries = [d for e in run.each.values() for d in e["decisions"]["log"] if d.get("lookups")]
        self.assertTrue(entries)
        for d in entries:
            done = [x for x in d["lookups"] if x["made"]]
            self.assertLessEqual(len(done), 3)
            if len(d["lookups"]) > 3:
                self.assertTrue(all(x["is_error"] and not x["made"] for x in d["lookups"] if x not in done))
        finals = [a for a in seen if not a.get("tools")]
        self.assertTrue(finals and all(a.get("schema") for a in finals))   # the last round can only answer

    def test_an_answer_written_as_a_tool_call_is_asked_again_with_the_schema(self):
        """2026-12-09 (llama3.2:3b on the laptop): offered tools, the model wrote its answer as a call,
        {"name": "go_to", "parameters": {...}}, which Ollama passes on as text since go_to is no look-up. That is not
        an answer: the round is asked once more, with the reply schema and no tools, and THAT reply is taken."""
        seen = []

        class Asker:
            calls = 0

            def __call__(self, request):
                raise AssertionError("asked without chat_round")

            def chat_round(self, ask):
                seen.append(ask)
                if ask.get("tools"):
                    text = json.dumps({"name": "go_to", "parameters": {"target": "P01", "speed_mps": 5.0}})
                    return {"content": text, "tool_calls": [], "tokens": 5,
                            "assistant": {"role": "assistant", "content": text}}
                return {"content": ask["meta"]["rule_reply"], "tool_calls": [], "tokens": 5,
                        "assistant": {"role": "assistant", "content": ask["meta"]["rule_reply"]}}
        mission = replace(self.mission, patrol_s=40.0, deadline_s=300.0,
                          search=replace(self.mission.search, info="talk", lookups=True))
        run = fly_nav_team_on_mock(self.nav, mission, 2, "llm", Asker(), places=self.places, search_seed=1,
                                   show_blocked=True, refusal_options=True, blocked_at="answer", think_s=0.5,
                                   **SETTINGS)
        log = [d for e in run.each.values() for d in e["decisions"]["log"] if d.get("kind") in ("llm", "corrected", "fallback")]
        self.assertTrue(log)
        self.assertFalse([d for d in log if d["kind"] == "fallback"])     # every choice answered, none by the rule
        rounds = [r for d in log for r in d.get("ask_rounds", [])]
        self.assertTrue(rounds and all(r.get("reformatted") and r["rounds"] == 2 for r in rounds))
        offered = [a for a in seen if a.get("tools")]
        second = [a for a in seen if not a.get("tools")]
        self.assertEqual(len(offered), len(second))                        # one re-ask per answer written as a call
        self.assertTrue(all(a.get("schema") for a in second))              # ... with the schema, and no tools

    def test_without_lookups_nothing_is_offered(self):
        run, shown = self._fly_with_a_hoverer(False)
        self.assertNotIn("lookups", run.search)
        self.assertFalse([d for e in run.each.values() for d in e["decisions"]["log"] if d.get("lookups")])

    def test_without_point_routes_no_point_is_in_the_routes(self):
        run, shown = self._fly_with_a_hoverer(False)
        self.assertNotIn("point_routes", run.search)
        self.assertTrue(shown)
        for c in shown:
            self.assertFalse([k for k in c["routes"]["from_here_to"] if k.startswith("[")])
            self.assertNotIn("points_note", c["routes"])


if __name__ == "__main__":
    unittest.main()
