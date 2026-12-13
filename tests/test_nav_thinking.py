"""The model's time, paid: thinking time, asks answered side by side, and asking ahead (2026-11-22).

    python -m unittest tests.test_nav_thinking

On `test_nav_team`'s made-up town and short patrol, with the echo stand-in (it answers what the rule would).
What is tested: a run without any of it is the run it always was; with thinking time each choice is flown
that much mission time after it was asked, the same every run, and the waiting drone is still heard by its
teammates; with `parallel` the asks of drones waiting at once really are made together, and without it
never; asked ahead, the model is told the drone as it will be on arriving, the answer is used on arriving
when nothing has happened since, and set aside with why when something has.
"""

from __future__ import annotations

import gzip
from dataclasses import replace
import json
import os
import sys
import tempfile
import threading
import time
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import replay_asks  # noqa: E402
from test_nav_team import TeamTown  # noqa: E402
from agentic_nav.nav_ask import NavOllamaAsk, SplitAsk, split_drones  # noqa: E402
from agentic_nav.nav_policy import NavPolicy, echo_ask  # noqa: E402
from agentic_nav.nav_team_flight import fly_nav_team_on_mock  # noqa: E402
from agentic_nav.team import TeamRadio  # noqa: E402

THINK_S = 5.0


class Counted:
    """The echo, a little slow, counting how many asks were being answered at once."""

    def __init__(self, delay_s: float = 0.02) -> None:
        self.delay_s, self.now, self.most, self.calls = delay_s, 0, 0, 0
        self._lock = threading.Lock()

    def __call__(self, request):
        with self._lock:
            self.now += 1
            self.calls += 1
            self.most = max(self.most, self.now)
        time.sleep(self.delay_s)
        with self._lock:
            self.now -= 1
        return echo_ask(request)


def talking(request):
    """The echo, with a word to the team at every choice."""
    reply = json.loads(echo_ask(request))
    reply["say"] = [{"to": "team", "text": f"{request['meta']['drone']}: {reply['selected_tool']}"}]
    return json.dumps(reply)


def asked(run, drone):
    return [x for x in run.each[drone]["decisions"]["log"] if x["kind"] not in ("procedural",)]


class ThinkingTests(TeamTown):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.paid = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "llm", echo_ask, places=cls.places, think_s=THINK_S)

    def test_the_summary_reads_a_live_run_that_never_asks_ahead(self):
        """2026-11-29: the first live model flight to reach its end crashed in the summary (KeyError 'ahead_s'):
        the live runner's `asking` had no such key. Its summary is written whether the key is there or not."""
        import importlib.util
        spec = importlib.util.spec_from_file_location("nav_team_script", os.path.join(ROOT, "scripts", "nav_team.py"))
        script = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(script)
        live_shaped = replace(self.paid, asking={"think_s": THINK_S, "parallel": True})      # as before the fix
        text = "\n".join(script.summary(live_shaped, self.places, "now", self.nav))
        self.assertIn("## The model's time", text)
        self.assertNotIn("Asked ahead", text)

    def test_without_it_the_run_is_the_run_it_always_was(self):
        plain = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places, think_s=0.0)
        for d in self.flown.drones:
            self.assertEqual(self.chosen(plain, d), self.chosen(self.flown, d))
            self.assertFalse(any("thought_s" in x for x in asked(plain, d)))
        self.assertNotIn("asking", plain.as_json())

    def test_each_choice_is_flown_the_thinking_time_after_it_was_asked(self):
        self.assertTrue(self.paid.met, self.paid.why)
        self.assertEqual(self.paid.as_json()["asking"], {"think_s": THINK_S, "ahead_s": None, "parallel": False})
        for d in self.paid.drones:
            choices = [x for x in asked(self.paid, d) if x["kind"] in ("llm", "corrected")]
            self.assertTrue(choices)
            flown = {round(f["at"], 3) for f in self.paid.each[d]["book"]["flown"]}
            for x in choices:
                self.assertEqual(x["thought_s"], THINK_S * len(x["replies"]))
                self.assertAlmostEqual(x["decided_at"], x["at"] + x["thought_s"], places=3)
                self.assertIn(round(x["decided_at"], 3), flown)        # the book flew it then, from where it then was

    def test_the_wait_costs_the_patrol_its_time(self):
        # In the time spent waiting the drones fly less. Measured on what is flown (v23, 2026-11-29): from the
        # pads along y the 600 s patrol's visits tie (51 and 51) while the paid run flies 64 legs, 5,608 m, against
        # 81 legs, 7,046 m; before v23 the visits alone showed it.
        def flown(run):
            return (sum(len(run.each[d]["book"]["flown"]) for d in run.drones),
                    sum(run.each[d]["distance_m"] for d in run.drones))
        (legs_before, m_before), (legs_after, m_after) = flown(self.flown), flown(self.paid)
        self.assertLess(legs_after, legs_before)
        self.assertLess(m_after, m_before)
        # visits: within one. Since the slow last stretch home (2026-12-12) the paid run made 52 to the free run's 51;
        # the legs and metres above are what the wait costs
        self.assertLessEqual(sum(v["visits"] for v in self.paid.visits.values()),
                             sum(v["visits"] for v in self.flown.visits.values()) + 1)

    def test_a_drone_waiting_for_its_answer_is_still_heard(self):
        for d in self.paid.drones:
            held = [i for i in self.paid.each[d]["guardian"]["interventions"] if "not knowing" in json.dumps(i)]
            self.assertEqual(held, [])

    def test_it_is_the_same_run_every_time(self):
        again = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places, think_s=THINK_S)
        for d in self.paid.drones:
            self.assertEqual(self.chosen(again, d), self.chosen(self.paid, d))
        self.assertEqual(again.visits, self.paid.visits)
        self.assertEqual(again.apart, self.paid.apart)

    def test_side_by_side_the_asks_are_made_together_and_the_run_is_the_same(self):
        one, many = Counted(), Counted()
        serial = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", one, places=self.places, think_s=THINK_S)
        side = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", many, places=self.places, think_s=THINK_S,
                                    parallel=True)
        self.assertEqual(one.most, 1)
        self.assertGreaterEqual(many.most, 2)
        for d in self.paid.drones:
            self.assertEqual(self.chosen(serial, d), self.chosen(self.paid, d))
            self.assertEqual(self.chosen(side, d), self.chosen(self.paid, d))

    def test_two_servers_each_one_at_a_time_answer_two_drones_at_once_and_the_run_is_the_same(self):
        a, b, both = Counted(), Counted(), Counted()
        split = SplitAsk([a, b], ["Drone1", "Drone2"])
        both.most = 0

        def watched(request):                       # how many asks were out at once, across the two servers
            with both._lock:
                both.now += 1
                both.most = max(both.most, both.now)
            try:
                return split(request)
            finally:
                with both._lock:
                    both.now -= 1
        run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", watched, places=self.places, think_s=THINK_S,
                                   parallel=True)
        self.assertEqual((a.most, b.most), (1, 1))                 # each server one at a time
        self.assertGreaterEqual(both.most, 2)                       # the two side by side
        self.assertGreater(a.calls, 0)
        self.assertGreater(b.calls, 0)
        for d in self.paid.drones:
            self.assertEqual(self.chosen(run, d), self.chosen(self.paid, d))

    def test_the_roster_is_split_in_blocks(self):
        four = ["Drone1", "Drone2", "Drone3", "Drone4"]
        self.assertEqual(split_drones(four, 2), {"Drone1": 0, "Drone2": 0, "Drone3": 1, "Drone4": 1})
        self.assertEqual(split_drones(four, 1), dict.fromkeys(four, 0))
        self.assertEqual(split_drones(four, 4), {d: i for i, d in enumerate(four)})
        with self.assertRaises(ValueError):
            split_drones(four, 5)

    def test_what_cannot_be_is_refused(self):
        with self.assertRaises(ValueError):
            fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places, parallel=True)
        with self.assertRaises(ValueError):
            fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places, think_s=0.3)
        with self.assertRaises(ValueError):
            fly_nav_team_on_mock(self.nav, self.patrol, 2, "rule", places=self.places, think_s=THINK_S)
        with self.assertRaises(ValueError):
            fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places, ahead_s=10.0)


class AheadTests(TeamTown):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.progress = []
        cls.ahead = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "llm", echo_ask, places=cls.places, think_s=THINK_S,
                                         ahead_s=2 * THINK_S, on_decision=cls.progress.append)

    def used(self, run):
        return [x for d in run.drones for x in asked(run, d) if "ahead" in x]

    def test_answers_asked_ahead_are_used_on_arriving_with_less_waiting(self):
        self.assertTrue(self.ahead.met, self.ahead.why)
        used = self.used(self.ahead)
        self.assertTrue(used)
        for x in used:
            self.assertLess(x["thought_s"], THINK_S)
            self.assertEqual(x["ahead"]["target"], x["context"]["asked_ahead"]["arriving_at"])
            self.assertLessEqual(x["ahead"]["asked_at"], x["at"])
        waited = sum(x.get("thought_s", 0.0) for d in self.ahead.drones for x in asked(self.ahead, d))
        paid = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places, think_s=THINK_S)
        self.assertLess(waited, sum(x.get("thought_s", 0.0) for d in paid.drones for x in asked(paid, d)))

    def test_an_answer_is_set_aside_only_for_what_bears_on_it(self):
        log = [x for d in self.ahead.drones for x in asked(self.ahead, d)]
        unused = [x for x in log if x["kind"] == "ahead_unused"]
        self.assertFalse(any(x["why"].startswith("news came") for x in unused))     # the echo says nothing
        for x in unused:
            self.assertTrue(x["why"].startswith(("it did not arrive", "it arrived", "the answer cannot",
                                                 "something else")) or " has taken " in x["why"], x["why"])
        self.assertGreater(len(self.used(self.ahead)), len(unused))

    def test_the_model_is_told_the_drone_as_it_will_be_on_arriving(self):
        for x in self.used(self.ahead):
            c, place = x["context"], self.places[x["ahead"]["target"]]
            self.assertIn("still flying there", c["asked_ahead"]["note"])
            self.assertAlmostEqual(c["you"]["x"], place.x, delta=1.0)
            self.assertAlmostEqual(c["you"]["y"], place.y, delta=1.0)
            self.assertIsNone(c["you"]["skill_flying"])
            self.assertEqual(c["patrol"]["at_place"], place.id)
            self.assertIn(place.id, c["visited"])
            self.assertEqual(c["now"]["events"], ["skill_succeeded"])

    def test_it_is_the_same_run_every_time(self):
        again = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places, think_s=THINK_S,
                                     ahead_s=2 * THINK_S)
        for d in self.ahead.drones:
            self.assertEqual(self.chosen(again, d), self.chosen(self.ahead, d))
            self.assertEqual([x["kind"] for x in asked(again, d)], [x["kind"] for x in asked(self.ahead, d)])
        self.assertEqual(again.visits, self.ahead.visits)

    def test_recheck_words_go_to_the_model_with_its_answer_and_a_whole_team_flies(self):
        # `ahead_news` "recheck" (2026-12-12): a word since the ask is not a reason to set the answer aside; the
        # model is shown it with its early answer and answers again
        run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", talking, places=self.places, think_s=THINK_S,
                                   ahead_s=2 * THINK_S, ahead_news="recheck")
        self.assertTrue(run.met, run.why)
        log = [x for d in run.drones for x in asked(run, d)]
        rechecked = [x for x in log if "recheck" in (x.get("ahead") or {})]
        self.assertTrue(rechecked)
        for x in rechecked:
            r = x["ahead"]["recheck"]
            self.assertTrue(r["words"])
            self.assertIn("kept", r)
            self.assertEqual(len(x["replies"]), 1)
        unused = [x for x in log if x["kind"] == "ahead_unused"]
        self.assertFalse(any("a word" in x["why"] for x in unused))

    def test_an_answer_is_set_aside_when_news_came_and_the_model_asked_again(self):
        run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", talking, places=self.places, think_s=THINK_S,
                                   ahead_s=2 * THINK_S)
        self.assertTrue(run.met, run.why)
        unused = [x for d in run.drones for x in asked(run, d) if x["kind"] == "ahead_unused"]
        self.assertTrue(any(x["why"].startswith("news came") for x in unused))
        for d in run.drones:
            log = asked(run, d)
            for i, x in enumerate(log[:-1]):
                if x["kind"] == "ahead_unused":                   # and the choice after it was asked afresh
                    # a whole wait for the new answer, after any of the old one's waited out before the news
                    self.assertGreaterEqual(log[i + 1]["thought_s"], THINK_S)
                    self.assertNotIn("ahead", log[i + 1])

    def test_nothing_is_reserved_for_the_team_while_working_out_an_arrival(self):
        radio = TeamRadio(["Drone1", "Drone2"])
        link = radio.link("Drone1")
        link.post({"at": 0.0, "x": 0.0, "y": 0.0, "altitude_m": 10.0, "airborne": True})
        link.quiet = True
        self.assertIsNone(link.conflict([(0.0, 0.0, 10.0), (50.0, 0.0, 10.0)], 5.0, 0.0))
        self.assertNotIn("reserved", radio.board["Drone1"])
        link.quiet = False
        self.assertIsNone(link.conflict([(0.0, 0.0, 10.0), (50.0, 0.0, 10.0)], 5.0, 0.0))
        self.assertIn("reserved", radio.board["Drone1"])

    def test_an_ask_made_ahead_is_replayed_exactly(self):
        fd, path = tempfile.mkstemp(suffix=".progress.jsonl.gz")
        os.close(fd)
        self.addCleanup(os.remove, path)
        with gzip.open(path, "wt", encoding="utf-8") as f:
            for e in self.progress:
                f.write(json.dumps(e, sort_keys=True, default=str) + "\n")
        replayed = replay_asks.recorded_asks(path, 10_000)
        llm = [e for e in self.progress if e["kind"] == "llm"]
        self.assertEqual(len(replayed), len(llm))
        self.assertTrue(any("asked_ahead" in json.loads(a["messages"][1]["content"]) for a in replayed))

    def test_asking_ahead_needs_thinking_time(self):
        with self.assertRaises(ValueError):
            NavPolicy.__init__(object.__new__(NavPolicy), self.ahead_core(), self.ahead_rule(), echo_ask, ahead_s=5.0)

    def ahead_core(self):
        from agentic_nav.nav_core import NavCore
        self._core = NavCore(self.nav, self.patrol, self.places)
        return self._core

    def ahead_rule(self):
        from agentic_nav.nav_rule import RuleNavigator
        return RuleNavigator(self._core)


class GoingHomeTogetherTests(TeamTown):
    """Each navigator is told which teammates are flying home and when each will be over its pad (2026-11-23)."""

    def test_a_teammate_flying_home_is_shown_with_when_it_gets_there(self):
        from agentic_nav.nav_policy import TEAM_SYSTEM
        self.assertIn("GOING HOME TOGETHER", TEAM_SYSTEM)
        run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places)
        shown = [row["flying_home"] for d in run.drones for x in asked(run, d) if x.get("context")
                 for row in x["context"]["team"].values() if "flying_home" in row]
        self.assertTrue(shown)
        self.assertTrue(all(isinstance(f["over_its_pad_in_s"], int) and f["over_its_pad_in_s"] >= 0 for f in shown))


class BlockedNowTests(TeamTown):
    """Each navigator can be told which routes the team's route check would refuse now (2026-11-25)."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.told = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "llm", echo_ask, places=cls.places, show_blocked=True)

    def test_the_blocked_routes_are_shown_and_why(self):
        rows = [(x["context"]["routes"], x) for d in self.told.drones for x in asked(self.told, d) if x.get("context")]
        self.assertTrue(all("blocked_now_note" in r for r, _ in rows))
        shown = [v["blocked_now"] for r, _ in rows for v in r["from_here_to"].values() if "blocked_now" in v]
        self.assertTrue(shown)
        for b in shown:
            for row in b:
                self.assertTrue(set(row["at_mps"]) <= set(self.patrol.speeds_mps))
                self.assertTrue(isinstance(row["why"], str) and row["why"])
            self.assertEqual(len({r["why"] for r in b}), len(b))                  # one row per reason

    def test_a_route_shown_clear_is_not_refused_and_one_shown_blocked_is(self):
        for d in self.told.drones:
            for x in asked(self.told, d):
                if x["kind"] != "llm" or x.get("tool") != "go_to" or not isinstance(x["parameters"].get("target"), str):
                    continue
                row = x["context"]["routes"]["from_here_to"].get(x["parameters"]["target"], {})
                blocked = {s for r in row.get("blocked_now", []) for s in r["at_mps"]}
                self.assertNotIn(float(x["parameters"]["speed_mps"]), blocked)

    def test_asking_reserves_nothing_and_without_it_nothing_changes(self):
        for d in self.flown.drones:
            log = [x for x in self.flown.each[d]["decisions"]["log"] if x.get("context")]
            self.assertTrue(all("blocked_now_note" not in x["context"]["routes"] for x in log))
        echo = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places)
        for d in self.flown.drones:
            self.assertEqual(self.chosen(self.told, d), self.chosen(echo, d))     # the rule's run: told or not
        self.assertEqual(self.told.radio["routes_found_too_near"], echo.radio["routes_found_too_near"])


_WAITS: dict = {}


def waiter(request):
    """The echo, but now and then it waits: every 3rd choice for the place the rule picked (clear: it goes at once),
    every 5th for a place a teammate holds, briefly (it may run out, and is asked again). Never instead of home."""
    reply = json.loads(echo_ask(request))
    ctx = json.loads(request["messages"][1]["content"])
    if "wait_for" not in ctx.get("tools_now", []) or reply["selected_tool"] != "go_to":
        return json.dumps(reply)
    n = _WAITS[request["meta"]["drone"]] = _WAITS.get(request["meta"]["drone"], 0) + 1
    held = [p for p, row in ctx.get("patrol", {}).get("places", {}).items()
            if row.get("teammate_at_or_going") and p != ctx.get("patrol", {}).get("at_place")]
    if n % 5 == 0 and held:
        reply.update(selected_tool="wait_for", parameters={"target": held[0], "speed_mps": 8.0, "max_s": 10.0})
    elif n % 3 == 0 and isinstance(reply["parameters"].get("target"), str):
        reply.update(selected_tool="wait_for", parameters={"target": reply["parameters"]["target"], "speed_mps": 8.0,
                                                           "max_s": 30.0})
    return json.dumps(reply)


class WaitToolTests(TeamTown):
    """wait_for: hold until a route is clear, then fly it without asking again (2026-11-26)."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        _WAITS.clear()
        cls.waited = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "llm", waiter, places=cls.places, wait_tool=True)

    def test_a_wait_flies_when_the_way_is_clear_without_asking_again(self):
        run = self.waited
        self.assertTrue(run.met, run.why)
        log = [x for d in run.drones for x in run.each[d]["decisions"]["log"]]
        chose = [x for x in log if x.get("tool") == "wait_for"]
        self.assertTrue(chose)
        flown = [x for x in log if x["kind"] == "procedural" and "waited" in x["decision"].get("reason", "")
                 and "clear" in x["decision"].get("reason", "")]
        self.assertTrue(flown)                                    # carried out by the procedure, not a new ask
        steps = [x for x in log if x["kind"] == "procedural" and "waiting for the route" in x["decision"].get("reason", "")]
        self.assertTrue(all(x["decision"].get("skill") in ("HOLD_POSITION", None) for x in steps))
        ran_out = [x for x in log if x.get("context") and "still blocked" in json.dumps(x["context"]["now"]["last_choice"])]
        self.assertTrue(ran_out)                                  # a wait that ran out: asked again, and told so

    def test_offered_only_with_the_option_and_checked(self):
        from agentic_nav.nav_policy import TEAM_SYSTEM
        ctx = [x["context"] for x in self.flown.each["Drone1"]["decisions"]["log"] if x.get("context")]
        self.assertTrue(all("wait_for" not in c["tools_now"] for c in ctx))
        self.assertNotIn("WAITING FOR A ROUTE", TEAM_SYSTEM)
        ctx = [x["context"] for x in self.waited.each["Drone1"]["decisions"]["log"] if x.get("context")
               and x["context"]["you"]["airborne"]]
        self.assertTrue(all("wait_for" in c["tools_now"] for c in ctx))
        from agentic_nav.nav_core import NavCore
        from types import SimpleNamespace
        core = NavCore(self.nav, self.patrol, self.places)
        core.wait_tool, core.tools = True, core.tools + ("wait_for",)
        me = SimpleNamespace(x=0.0, y=0.0, altitude_m=12.0, airborne=True, home=(0.0, 0.0), updated_at=1.0)
        b = SimpleNamespace(self_=me)
        self.assertIn("max_s must be", core.check("wait_for", {"target": "P02", "speed_mps": 8.0, "max_s": 500}, b)[0])
        self.assertIn("speed_mps", core.check("wait_for", {"target": "P02", "speed_mps": 7.0, "max_s": 30}, b)[0])
        self.assertIn("place id", core.check("wait_for", {"target": [1, 2], "speed_mps": 8.0, "max_s": 30}, b)[0])


def planner(request):
    """The echo, with a plan: the place the rule picked, then the two it would pick after (by name)."""
    reply = json.loads(echo_ask(request))
    ctx = json.loads(request["messages"][1]["content"])
    target = (reply.get("parameters") or {}).get("target")
    if isinstance(target, str):
        rest = [p for p in sorted(ctx.get("patrol", {}).get("places", {})) if p != target]
        reply["plan"] = [target] + rest[:2]
    return json.dumps(reply)


class SharedPlansTests(TeamTown):
    """--share-plans: each drone's plan on the board; teammates see who means to go where (2026-11-26)."""

    def test_the_plans_are_shown_to_the_teammates_and_only_with_the_option(self):
        run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", planner, places=self.places, share_plans=True)
        self.assertTrue(run.met, run.why)
        ctx = [x["context"] for x in asked(run, "Drone2") if x.get("context") and x["context"]["you"]["airborne"]]
        self.assertTrue(any(c["team"]["Drone1"].get("plan") for c in ctx))
        self.assertTrue(any("Drone1" in row.get("in_teammates_plans", []) for c in ctx for row in c["patrol"]["places"].values()))
        self.assertTrue(all("plans_note" in c["patrol"] for c in ctx))
        for c in ctx:                                             # a teammate's plan is three of the mission's places
            plan = c["team"]["Drone1"].get("plan") or []
            self.assertLessEqual(len(plan), 3)
            self.assertTrue(set(plan) <= set(self.patrol.targets))
        plain = [x["context"] for x in asked(self.flown, "Drone2") if x.get("context")]
        self.assertTrue(all("plans_note" not in c.get("patrol", {}) for c in plain))
        self.assertTrue(all("plan" not in row for c in plain for row in c.get("team", {}).values()))


class BlockedAtAnswerTests(TeamTown):
    """--blocked-at answer: the routes checked as they will be when the answer is acted on (2026-11-26)."""

    def test_checked_at_the_answers_time_and_told_so(self):
        from agentic_nav.team import TeamLink
        asked_at = []
        real = TeamLink.conflict

        def spy(link, route, speed, now, home=False):
            if link.quiet:
                asked_at.append(now)
            return real(link, route, speed, now, home)
        TeamLink.conflict = spy
        try:
            run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places,
                                       think_s=THINK_S, show_blocked=True, blocked_at="answer")
        finally:
            TeamLink.conflict = real
        rows = [x for d in run.drones for x in asked(run, d) if x.get("context") and x["context"]["you"]["airborne"]]
        self.assertTrue(rows)
        for x in rows:
            r = x["context"]["routes"]
            self.assertIn("blocked_when_answered_note", r)
            self.assertNotIn("blocked_now_note", r)
            self.assertTrue(all("blocked_now" not in v for v in r["from_here_to"].values()))
        asks = sorted({round(x["at"], 3) for x in rows})
        self.assertTrue(any(round(t - THINK_S, 3) in asks for t in asked_at))   # each check is THINK_S after an ask
        self.assertFalse(any(round(t, 3) in asks and round(t - THINK_S, 3) not in asks for t in asked_at))

    def test_now_is_as_before_and_what_cannot_be_is_refused(self):
        run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places,
                                   think_s=THINK_S, show_blocked=True)
        r = [x for x in asked(run, "Drone1") if x.get("context") and x["context"]["you"]["airborne"]][0]["context"]["routes"]
        self.assertIn("blocked_now_note", r)
        with self.assertRaises(ValueError):
            fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places, blocked_at="later")


class PromptOrderTests(TeamTown):
    """--prompt-order static-first: the same facts, the unchanging ones first (2026-11-25)."""

    def test_the_same_facts_the_unchanging_first_and_off_by_default(self):
        from agentic_nav.nav_policy import render, render_static_first
        seen = []
        echo = lambda request: (seen.append(request), echo_ask(request))[1]
        run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo, places=self.places, prompt_order="static-first")
        user = seen[3]["messages"][1]["content"]
        self.assertTrue(user.startswith('{"places": '))
        ctx = json.loads(user)
        self.assertEqual(render(ctx, "S")[1]["content"], json.dumps(ctx, sort_keys=True, default=str))
        self.assertEqual(render_static_first(ctx, "S")[1]["content"], user)
        # The same drone's later ask: each drone has its own server, so that is the start a server can reuse (v23:
        # from the pads along y, seen[10] became Drone2's, whose routes home differ from the first character on).
        def whose(request):                                      # a drone is known by its pad
            return tuple(json.loads(request["messages"][1]["content"])["you"]["home"])
        later = next(r for r in seen[10:] if whose(r) == whose(seen[3]))["messages"][1]["content"]
        common = len(os.path.commonprefix([user, later]))
        self.assertGreater(common, len(user) // 5)                   # a long unchanged start for the server to reuse
        for d in self.flown.drones:                                  # the echo answers the rule: the same run
            plain = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places) if d == "Drone1" else plain
            self.assertEqual(self.chosen(run, d), self.chosen(plain, d))
        log = [x for x in plain.each["Drone1"]["decisions"]["log"] if x.get("context")]
        self.assertTrue(all(digest_of(x) for x in log))
        with self.assertRaises(ValueError):
            fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places, prompt_order="random")


def digest_of(entry):
    from agentic_nav.nav_policy import TEAM_SYSTEM, digest, render
    return digest(render(entry["context"], TEAM_SYSTEM)) == entry["prompt_digest"]      # sorted when off


class BroughtHomeTests(TeamTown):
    """A drone the guardian flew home in place of its last choice lands by itself (2026-11-23, job 83173)."""

    def ended(self, x, y, skill="FOLLOW_WAYPOINTS", fallback="RETURN_HOME", flown_at=100.0, going_home=False):
        from types import SimpleNamespace
        from agentic_nav.nav_core import FLYING, NavCore
        core = NavCore(self.nav, self.patrol, self.places)
        core.stage, core.target, core.going_home = FLYING, "P02", going_home
        core.flown = [{"at": flown_at, "tool": "go_to", "parameters": {}}]
        core.guardian_log = [{"at": 100.0, "fallback": fallback, "executed": {"skill": "FOLLOW_WAYPOINTS"}}]
        me = SimpleNamespace(x=x, y=y, altitude_m=12.0, airborne=True, home=(0.0, 0.0), updated_at=150.0)
        core._ended(me, skill, True, {})
        return core

    def test_brought_home_by_the_guardian_it_lands(self):
        from agentic_nav.nav_core import HOME, OVER_HOME
        core = self.ended(0.5, -0.5)
        self.assertEqual((core.stage, core.target, core.going_home), (OVER_HOME, HOME, True))
        self.assertIn("guardian flew the drone home", core.last["result"])
        self.assertEqual(core.failures, {})                      # not counted as a failure to reach P02

    def test_anything_else_is_still_a_choice(self):
        from agentic_nav.nav_core import IDLE
        self.assertEqual(self.ended(40.0, 40.0).stage, IDLE)                         # not over its pad
        self.assertEqual(self.ended(0.5, 0.5, fallback="HOLD_POSITION").stage, IDLE)  # the guardian held it
        self.assertEqual(self.ended(0.5, 0.5, skill="HOLD_POSITION").stage, IDLE)     # a hold ended there
        self.assertEqual(self.ended(0.5, 0.5, flown_at=120.0).stage, IDLE)           # the book chose since
        self.assertEqual(self.ended(0.5, 0.5, going_home=True).stage, IDLE)        # its own way home: as before


class ParallelAskTests(unittest.TestCase):
    """The real model's ask: one call at a time, or, with `parallel`, as many as are made."""

    class Slow:
        def __init__(self):
            self.now = self.most = 0
            self._lock = threading.Lock()

        def chat(self, model, messages, format, options):
            with self._lock:
                self.now += 1
                self.most = max(self.most, self.now)
            time.sleep(0.05)
            with self._lock:
                self.now -= 1
            return {"message": {"content": "{}"}, "prompt_eval_count": 3, "eval_count": 2}

    def most_at_once(self, parallel):
        config = type("C", (), {"model": "m", "options": {}, "timeout_s": 1.0})()
        client = self.Slow()
        ask = NavOllamaAsk(config, "http://nowhere", client=client, parallel=parallel)
        threads = [threading.Thread(target=ask, args=({"messages": []},)) for _ in range(4)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        self.assertEqual(ask.calls, 4)
        return client.most

    def test_one_at_a_time_unless_parallel(self):
        self.assertEqual(self.most_at_once(False), 1)
        self.assertGreaterEqual(self.most_at_once(True), 2)


if __name__ == "__main__":
    unittest.main()


def claimer(request):
    """The echo, claiming: in the opening round, its share of the unclaimed places (rounded up) and a take-off; after it,
    its claim as it stands."""
    reply = json.loads(echo_ask(request))
    ctx = json.loads(request["messages"][1]["content"])
    if "opening" in ctx:
        free = ctx["patrol"]["unclaimed"]
        left = 1 + sum(1 for row in ctx["team"].values() if "claim" not in row)   # this drone and those yet to claim
        reply.update(selected_tool="take_off", parameters={}, claim=free[:-(-len(free) // left)])
    else:
        reply["claim"] = ctx["you"].get("claim") or []
    return json.dumps(reply)


class AgreeTests(TeamTown):
    """--agree: the team divides the places by claims, first in an opening round before take-off (2026-11-26)."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.agreed = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "llm", claimer, places=cls.places, agree=True)
        cls.plain = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "llm", echo_ask, places=cls.places)

    def test_the_opening_round_in_start_order(self):
        run = self.agreed
        self.assertTrue(run.met, run.why)
        order = sorted(run.drones, key=lambda d: (run.start["delays_s"][d], d))
        first, second = order
        openings = {d: [x for x in asked(run, d) if x.get("context") and "opening" in x["context"]] for d in order}
        for d in order:                                     # one opening ask each, answered with a take-off
            self.assertEqual(len(openings[d]), 1, d)
            self.assertEqual(openings[d][0]["tool"], "take_off")
            self.assertFalse(openings[d][0]["context"]["you"]["airborne"])
        self.assertIn("You claim first", openings[first][0]["context"]["opening"])
        self.assertIn("2 drones", openings[first][0]["context"]["opening"])
        self.assertIn(f"Still to claim after you: {second}", openings[first][0]["context"]["opening"])
        self.assertIn("You claim last", openings[second][0]["context"]["opening"])
        seen = openings[second][0]["context"]["team"][first].get("claim")
        self.assertTrue(seen, "the second drone saw the first's claim before claiming")
        self.assertIn(first, openings[second][0]["context"]["opening"])
        # between them every place has an owner, and nobody claimed a place twice (the stand-in takes what is free)
        later = [x["context"] for x in asked(run, second) if x.get("context") and x["context"]["you"]["airborne"]]
        self.assertTrue(later)
        self.assertEqual(later[-1]["patrol"]["unclaimed"], [])
        for row in later[-1]["patrol"]["places"].values():
            self.assertEqual(len(row["claimed_by"]), 1)

    def test_the_teamwork_score_counts_the_claims(self):
        from nav_team import teamwork
        tw = teamwork(self.agreed)
        self.assertGreater(tw["to_a_place_it_claimed"] + tw["to_a_place_a_teammate_claimed"], 0)

    def test_only_with_the_option(self):
        plain = [x["context"] for d in self.plain.drones for x in asked(self.plain, d) if x.get("context")]
        self.assertTrue(plain)
        self.assertTrue(all("opening" not in c and "claim" not in c["you"] for c in plain))
        self.assertTrue(all("claimed_by" not in row for c in plain for row in c.get("patrol", {}).get("places", {}).values()))

    def test_the_reply_and_its_schema(self):
        from agentic_nav.nav_policy import parse_reply, reply_schema, PATROL_TOOLS
        ok = json.dumps({"situation_assessment": "", "plan": [], "selected_tool": "take_off", "parameters": {},
                         "confidence": 1, "reason_code": "X", "claim": ["P01"]})
        self.assertIn("unknown key 'claim'", parse_reply(ok, PATROL_TOOLS, True)[2])
        self.assertEqual(parse_reply(ok, PATROL_TOOLS, True, True)[2], [])
        bad = ok.replace('["P01"]', '"P01"')
        self.assertIn("claim must be a list of place ids", parse_reply(bad, PATROL_TOOLS, True, True)[2])
        self.assertNotIn("claim", reply_schema(PATROL_TOOLS, True)["properties"])
        self.assertIn("claim", reply_schema(PATROL_TOOLS, True, True)["required"])

    def test_a_claim_never_made_holds_nobody_up_for_good(self):
        run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places, agree=True)
        self.assertTrue(run.met, run.why)
        order = sorted(run.drones, key=lambda d: (run.start["delays_s"][d], d))
        took_off = [x for x in run.each[order[1]]["decisions"]["log"] if x.get("tool") == "take_off"
                    or "take off" in str(x.get("decision"))]
        self.assertTrue(took_off)
        self.assertLessEqual(float(took_off[0]["at"]), 125.0 + run.start["delays_s"][order[1]])


def layerer(request):
    """The claimer, with heights: in the opening round it also claims the layer no teammate has; after it, each
    go_to at its own layer, or, refused at the usual heights, at a layer shown clear."""
    from agentic_nav.nav_core import LAYERS_M
    reply = json.loads(claimer(request))
    ctx = json.loads(request["messages"][1]["content"])
    if "opening" in ctx:
        taken = {row.get("layer_m") for row in ctx["team"].values()}
        reply["layer_m"] = next((h for h in LAYERS_M if h not in taken), 0)
        return json.dumps(reply)
    mine = ctx["you"].get("layer_m") or 0
    reply["layer_m"] = mine
    params = reply.get("parameters") or {}
    if reply.get("selected_tool") == "go_to" and isinstance(params.get("target"), str):
        row = ctx.get("routes", {}).get("from_here_to", {}).get(params["target"], {})
        clear = row.get("clear_at_layer_m", {}).get(f"{params['speed_mps']:g}")
        if clear:
            params["altitude_m"] = clear[0]
        elif mine:
            params["altitude_m"] = mine
    return json.dumps(reply)


class LayersTests(TeamTown):
    """--layers: cruising layers at 28 and 38 m; refused routes shown clear higher up; a layer claimed (2026-11-26)."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.agreed_plain = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "llm", claimer, places=cls.places, agree=True,
                                                show_blocked=True)
        cls.layered = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "llm", layerer, places=cls.places, agree=True,
                                           layers=True, show_blocked=True)
        cls.clear_first = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "llm", layerer, places=cls.places, agree=True,
                                               layers=True, layer_clear_first=True, show_blocked=True)

    def test_a_flight_at_a_layer_climbs_flies_level_and_arrives_at_it(self):
        from types import SimpleNamespace
        from agentic_nav.nav_core import NavCore
        core = NavCore(self.nav, self.patrol, self.places)
        core.layers = True
        p = self.places["P02"]
        me = SimpleNamespace(x=p.x, y=p.y, altitude_m=p.altitude_m, airborne=True, home=(0.0, 0.0), updated_at=1.0)
        label, goal, problems = core._goal("P06", 38.0, me)
        self.assertEqual(problems, [])
        route = core._route(me, goal, 8.0)
        self.assertEqual(route[0], (p.x, p.y, p.altitude_m))
        self.assertEqual(route[1], (p.x, p.y, 38.0))                 # straight up where it is
        self.assertGreaterEqual(min(z for _, _, z in route[1:]), 37.5)  # never under the layer on the way
        self.assertEqual(route[-1], goal)
        core.layers = False                                          # without the option: the planner's own route
        self.assertNotEqual(core._route(me, goal, 8.0), route)

    def test_the_team_claims_layers_and_flies_them(self):
        run = self.layered
        self.assertTrue(run.met, run.why)
        order = sorted(run.drones, key=lambda d: (run.start["delays_s"][d], d))
        later = [x["context"] for x in asked(run, order[1]) if x.get("context") and x["context"]["you"]["airborne"]]
        self.assertEqual(later[-1]["you"]["layer_m"], 38.0)
        self.assertEqual(later[-1]["team"][order[0]]["layer_m"], 28.0)
        flown = [x for d in run.drones for x in run.each[d]["decisions"]["log"]
                 if x.get("tool") == "go_to" and (x.get("parameters") or {}).get("altitude_m") in (28.0, 38.0)]
        self.assertTrue(flown)
        from nav_team import teamwork
        self.assertGreater(teamwork(run)["at_a_height_it_chose"], 0)

    def test_refused_routes_are_shown_clear_at_a_layer(self):
        from agentic_nav.nav_core import LAYERS_M
        ctx = [x["context"] for d in self.layered.drones for x in asked(self.layered, d) if x.get("context")]
        shown = [row["clear_at_layer_m"] for c in ctx for row in c.get("routes", {}).get("from_here_to", {}).values()
                 if "clear_at_layer_m" in row]
        blocked = [row for c in ctx for row in c.get("routes", {}).get("from_here_to", {}).values()
                   if "blocked_now" in row]
        self.assertTrue(blocked, "the short patrol has refused routes to show")
        self.assertTrue(shown)
        for speeds in shown:
            for layers in speeds.values():
                self.assertTrue(set(layers) <= set(LAYERS_M))

    def test_a_route_clear_at_a_layer_is_shown_clear(self):
        """--layer-clear-first: a route blocked only at the usual heights carries no "blocked_now"; its layers are
        named, and the usual heights' reason moves to "usual_heights_blocked". The prompt says so; without the
        option nothing moves."""
        from agentic_nav.nav_policy import LAYER_CLEAR_FIRST_RULE
        run = self.clear_first
        self.assertTrue(run.met, run.why)
        rows = [row for d in run.drones for x in asked(run, d) if x.get("context")
                for row in x["context"].get("routes", {}).get("from_here_to", {}).values()]
        layered = [row for row in rows if "clear_at_layer_m" in row]
        self.assertTrue(layered)
        for row in layered:
            self.assertNotIn("blocked_now", row)
            self.assertIn("usual_heights_blocked", row)
        from agentic_nav.nav_core import NavCore
        from agentic_nav.nav_policy import NavPolicy
        from agentic_nav.nav_rule import RuleNavigator
        for on in (True, False):
            core = NavCore(self.nav, self.patrol, self.places)
            core.layers, core.layer_clear_first = True, on
            system = NavPolicy(core, RuleNavigator(core), lambda request: "").system
            self.assertEqual(LAYER_CLEAR_FIRST_RULE in system, on)
        old = [row for d in self.layered.drones for x in asked(self.layered, d) if x.get("context")
               for row in x["context"].get("routes", {}).get("from_here_to", {}).values()]
        self.assertTrue(all("usual_heights_blocked" not in row for row in old))

    def test_only_with_the_option(self):
        from agentic_nav.nav_policy import LAYERS_RULE, NavPolicy
        plain = [x["context"] for d in self.agreed_plain.drones for x in asked(self.agreed_plain, d) if x.get("context")]
        self.assertTrue(plain)
        self.assertTrue(all("clear_at_layer_m" not in row for c in plain
                            for row in c.get("routes", {}).get("from_here_to", {}).values()))
        self.assertTrue(all("layer_m" not in c["you"] for c in plain))
        self.assertNotIn(LAYERS_RULE.strip()[:20], json.dumps(self.agreed_plain.each))

    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()

    def test_the_reply_and_its_schema(self):
        from agentic_nav.nav_policy import parse_reply, reply_schema, PATROL_TOOLS
        base = {"situation_assessment": "", "plan": [], "selected_tool": "take_off", "parameters": {},
                "confidence": 1, "reason_code": "X", "claim": ["P02"]}
        self.assertIn("unknown key 'layer_m'", parse_reply(json.dumps({**base, "layer_m": 28}), PATROL_TOOLS, True, True)[2])
        self.assertEqual(parse_reply(json.dumps({**base, "layer_m": 28}), PATROL_TOOLS, True, True, True)[2], [])
        self.assertEqual(parse_reply(json.dumps({**base, "layer_m": 0}), PATROL_TOOLS, True, True, True)[2], [])
        self.assertIn("layer_m must be", parse_reply(json.dumps({**base, "layer_m": 30}), PATROL_TOOLS, True, True, True)[2][0])
        self.assertNotIn("layer_m", reply_schema(PATROL_TOOLS, True, True)["properties"])
        self.assertIn("layer_m", reply_schema(PATROL_TOOLS, True, True, True)["required"])


class ClaimNotKeptTests(TeamTown):
    def test_a_claim_of_a_place_not_watched_is_told_not_dropped_silently(self):
        def wide(request):
            reply = json.loads(claimer(request))
            reply["claim"] = list(reply.get("claim") or []) + ["NOWHERE"]
            return json.dumps(reply)
        run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", wide, places=self.places, agree=True)
        self.assertTrue(run.met, run.why)
        later = [x["context"] for x in asked(run, "Drone1") if x.get("context") and x["context"]["you"]["airborne"]]
        self.assertIn("NOWHERE", later[-1]["you"]["claim_not_kept"])
        self.assertNotIn("NOWHERE", later[-1]["you"]["claim"])


def bidder(request):
    """The claimer, bidding: Drone1 bids low on the first half of the places, every other drone on the second half;
    at its claim, it takes the free places it bid lowest on of all the bids shown."""
    ctx = json.loads(request["messages"][1]["content"])
    if request["meta"].get("ask") == "bid":
        places = sorted(ctx["patrol"]["places"])
        half = len(places) // 2
        mine = places[:half] if request["meta"]["drone"] == "Drone1" else places[half:]
        return json.dumps({"situation_assessment": "bidding", "bid": {p: 1 if p in mine else 9 for p in places}})
    reply = json.loads(claimer(request))
    if "opening" in ctx:
        me = request["meta"]["drone"]
        reply["claim"] = [p for p, row in sorted(ctx["patrol"]["places"].items())
                          if row.get("bids") and min(row["bids"], key=lambda m: (row["bids"][m], m)) == me]
    return json.dumps(reply)


class BidTests(TeamTown):
    """--bid: the opening round begins with bids, all at once, shown to every drone for the claims (2026-11-27)."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.written = []        # what the progress file is given, as it is given (json: later changes not seen)
        cls.bid = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "llm", bidder, places=cls.places, agree=True, bid=True,
                                       on_decision=lambda e: cls.written.append(json.loads(json.dumps(e, default=str))))

    def test_the_progress_file_is_given_each_bid(self):
        """Item 34 (2026-11-27): the bid was added to the entry after it was written to the progress file."""
        written = [x for x in self.written if x.get("kind") == "bid"]
        self.assertEqual(len(written), len(self.bid.drones))
        for x in written:
            self.assertEqual(set(x["bid"]), set(self.patrol.targets))

    def test_every_drone_bids_once_before_any_claim(self):
        run = self.bid
        self.assertTrue(run.met, run.why)
        bids = {d: [x for x in asked(run, d) if x["kind"] == "bid"] for d in run.drones}
        claims = {d: [x for x in asked(run, d) if x["kind"] != "bid" and x.get("context")
                      and "opening" in x["context"]] for d in run.drones}
        for d in run.drones:
            self.assertEqual(len(bids[d]), 1, d)
            self.assertEqual(len(claims[d]), 1, d)
            self.assertEqual(set(bids[d][0]["bid"]), set(self.patrol.targets))
            self.assertIsNone(bids[d][0]["tool"])
            self.assertEqual(bids[d][0]["context"]["tools_now"], [])
            self.assertIn("First every drone bids", bids[d][0]["context"]["opening"])
        last_bid = max(float(bids[d][0]["at"]) for d in run.drones)
        self.assertTrue(all(float(claims[d][0]["at"]) >= last_bid for d in run.drones), "claims wait for the bids")

    def test_the_claims_see_every_bid_and_follow_them(self):
        run = self.bid
        for d in run.drones:
            ctx = [x for x in asked(run, d) if x["kind"] != "bid" and x.get("context")
                   and "opening" in x["context"]][0]["context"]
            self.assertIn("bids", ctx["opening"])
            for p in self.patrol.targets:
                self.assertEqual(set(ctx["patrol"]["places"][p]["bids"]), set(run.drones), (d, p))
        later = [x["context"] for x in asked(run, "Drone2") if x.get("context") and x["context"]["you"]["airborne"]]
        places = sorted(self.patrol.targets)
        half = len(places) // 2
        self.assertEqual(sorted(later[-1]["team"]["Drone1"]["claim"]), places[:half])
        self.assertEqual(sorted(later[-1]["you"]["claim"]), places[half:])

    def test_a_bid_never_made_holds_nobody_up_for_good(self):
        run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", echo_ask, places=self.places, agree=True, bid=True)
        self.assertTrue(run.met, run.why)
        for d in run.drones:
            b = [x for x in asked(run, d) if x["kind"] == "bid"]
            self.assertEqual(len(b), 1)
            self.assertEqual(b[0]["bid"], {})
            self.assertTrue(b[0]["problems"])
            took_off = [x for x in run.each[d]["decisions"]["log"] if x.get("tool") == "take_off"]
            self.assertTrue(took_off)
            self.assertLessEqual(float(took_off[0]["at"]), 260.0 + run.start["delays_s"][d])

    def test_the_bid_reply(self):
        from agentic_nav.nav_policy import bid_schema, parse_bid
        t = ["P01", "P02"]
        self.assertEqual(parse_bid('{"situation_assessment": "", "bid": {"P01": 1, "P02": 2.5}}', t),
                         ({"P01": 1.0, "P02": 2.5}, []))
        self.assertIn("no bid for P02", parse_bid('{"bid": {"P01": 1}}', t)[1])
        self.assertIn("'P09' is not a place to watch", parse_bid('{"bid": {"P01": 1, "P02": 1, "P09": 1}}', t)[1])
        self.assertIn("the bid for P02 must be a number", parse_bid('{"bid": {"P01": 1, "P02": "low"}}', t)[1])
        self.assertTrue(parse_bid("nope", t)[1])
        self.assertEqual(bid_schema(t)["properties"]["bid"]["required"], t)

    def test_only_with_the_option(self):
        on = self.bid
        self.assertTrue(any(x["kind"] == "bid" for d in on.drones for x in asked(on, d)))
        with self.assertRaises(ValueError):
            fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", bidder, places=self.places, bid=True)
        plain = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", claimer, places=self.places, agree=True)
        ctxs = [x["context"] for d in plain.drones for x in asked(plain, d) if x.get("context")]
        self.assertTrue(all("bids" not in row for c in ctxs for row in c["patrol"]["places"].values()))
        self.assertFalse(any(x["kind"] == "bid" for d in plain.drones for x in asked(plain, d)))

    def test_the_rule_makes_no_bid_and_flies_on(self):
        run = fly_nav_team_on_mock(self.nav, self.patrol, 2, "rule", places=self.places, agree=True, bid=True)
        self.assertTrue(run.met, run.why)

    def test_the_summary_shows_the_bids(self):
        from nav_team import summary
        lines = "\n".join(summary(self.bid, self.places, "now", self.nav))
        self.assertIn("## The opening bids", lines)
        self.assertIn(f"| {self.patrol.targets[0]} | ", lines.split("## The opening bids")[1])


def rebidder(request):
    """The bidder, charging once each time it lands with patrol time left, and bidding again after it: its bid again is
    the opening's turned round (Drone1 low on the second half, every other drone on the first)."""
    ctx = json.loads(request["messages"][1]["content"])
    if request["meta"].get("ask") == "bid" and "bidding_again" in ctx:
        places = sorted(ctx["patrol"]["places"])
        half = len(places) // 2
        mine = places[half:] if request["meta"]["drone"] == "Drone1" else places[:half]
        return json.dumps({"situation_assessment": "bidding again", "bid": {p: 1 if p in mine else 9 for p in places}})
    if "charge" in ctx["tools_now"] and ctx["now"]["last_choice"].get("result") != "charged":
        return json.dumps({"situation_assessment": "charging", "plan": [], "selected_tool": "charge",
                           "parameters": {"duration_s": 30}, "confidence": 1.0, "reason_code": "CHARGE",
                           "claim": ctx["you"].get("claim") or []})
    return bidder(request)


class RebidTests(TeamTown):
    """--rebid: each drone bids again each time it is back on its pad and charged (2026-11-27). The opening bids were
    the same for every drone in all five bidding runs: on the pads, every drone is equally placed."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.written = []
        cls.patrol = replace(cls.patrol, hover_drain_per_s=0.2)    # short of battery mid-patrol: home, land, charge
        cls.flight = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "llm", rebidder, places=cls.places, agree=True, bid=True,
                                       rebid=True,
                                       on_decision=lambda e: cls.written.append(json.loads(json.dumps(e, default=str))))

    def bids(self, d):
        return [x for x in asked(self.flight, d) if x["kind"] == "bid"]

    def test_a_drone_back_and_charged_bids_again_once_per_landing(self):
        run = self.flight
        self.assertTrue(run.met, run.why)
        again = {d: [x for x in self.bids(d) if x.get("again")] for d in run.drones}
        self.assertTrue(any(again.values()), "no drone ever charged: the test proves nothing")
        for d in run.drones:
            log = run.each[d]["decisions"]["log"]
            landings, charged = [], False                                      # each time on the pad: did it charge?
            for x in log:
                if x.get("tool") == "take_off":
                    landings.append(charged)
                    charged = False
                charged = charged or x.get("tool") == "charge"
            landings.append(charged)
            self.assertFalse(self.bids(d)[0].get("again"), d)                 # the opening's bid comes first
            self.assertEqual(len(again[d]), sum(landings), d)                  # once per landing, however many charges
            for x in again[d]:
                self.assertEqual(x["context"]["tools_now"], [])
                self.assertIn("bidding_again", x["context"])
                self.assertNotIn("opening", x["context"])
                self.assertIsNone(x["tool"])
                later = [y for y in log if float(y["at"]) > float(x["at"]) and y.get("tool")]
                self.assertEqual(later[0]["context"]["tools_now"], ["charge", "take_off"], d)   # then chooses as usual

    def test_the_teammates_see_the_new_bid_and_how_old_each_is(self):
        run = self.flight
        places = sorted(self.patrol.targets)
        half = len(places) // 2
        checked = 0
        for d in run.drones:
            mate = next(m for m in run.drones if m != d)
            for x in [x for x in self.bids(d) if x.get("again")]:
                mine = places[half:] if d == "Drone1" else places[:half]
                self.assertEqual(x["bid"], {p: 1 if p in mine else 9 for p in places})
                after = [y for y in asked(run, mate) if y.get("context") and float(y["at"]) > float(x["at"]) + 1]
                if not after:
                    continue
                seen = after[0]["context"]["patrol"]
                self.assertEqual({p: seen["places"][p]["bids"][d] for p in places}, x["bid"])
                self.assertAlmostEqual(seen["bids_made_s_ago"][d], float(after[0]["at"]) - float(x["at"]), delta=1.0)
                self.assertIn(mate, seen["bids_made_s_ago"])
                checked += 1
        self.assertTrue(checked, "no teammate was asked after a bid again: the test proves nothing")

    def test_the_prompt_tells_of_bidding_again_only_with_rebid(self):
        ctx = [x for x in asked(self.flight, "Drone1") if x.get("prompt_digest")]
        self.assertTrue(ctx)
        from agentic_nav.nav_policy import REBID_RULE
        self.assertIn("BIDDING AGAIN", REBID_RULE)
        plain = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", rebidder, places=self.places, agree=True, bid=True)
        self.assertFalse([x for d in plain.drones for x in asked(plain, d) if x["kind"] == "bid" and x.get("again")])
        self.assertTrue(all("bids_made_s_ago" not in x["context"]["patrol"] for d in plain.drones
                            for x in asked(plain, d) if x.get("context") and "patrol" in x["context"]))

    def test_the_progress_file_is_given_each_bid_again(self):
        written = [x for x in self.written if x.get("kind") == "bid" and x.get("again")]
        self.assertEqual(len(written), sum(len([x for x in self.bids(d) if x.get("again")]) for d in self.flight.drones))
        self.assertTrue(all(set(x["bid"]) == set(self.patrol.targets) for x in written))

    def test_rebid_needs_bid(self):
        with self.assertRaises(ValueError):
            fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", rebidder, places=self.places, agree=True, rebid=True)

    def test_the_summary_shows_the_opening_bids_and_the_bids_again(self):
        from nav_team import summary
        lines = "\n".join(summary(self.flight, self.places, "now", self.nav))
        self.assertIn("## The opening bids", lines)
        self.assertIn("## Bids again, after charging", lines)
        opening = lines.split("## The opening bids")[1].split("## Bids again")[0]
        first = self.bids("Drone1")[0]["bid"]
        p = self.patrol.targets[0]
        self.assertIn(f"| {p} | {first[p]:g} |", opening)          # the opening's bid, not the last one


def anytime_bidder(request):
    """The bidder; once in the air after 100 s, Drone1 changes its bid in its reply, judged from where it is."""
    ctx = json.loads(request["messages"][1]["content"])
    reply = json.loads(bidder(request))
    if (request["meta"].get("ask") != "bid" and request["meta"]["drone"] == "Drone1" and ctx["you"]["airborne"]
            and ctx["now"].get("elapsed_s", 0) >= 0 and "bids_made_s_ago" in ctx["patrol"]
            and ctx["patrol"]["bids_made_s_ago"].get("Drone1", 0) > 100):
        reply["bid"] = {p: 5 for p in ctx["patrol"]["places"]}
        reply["bid"]["NOWHERE"] = 1
    return json.dumps(reply)


class BidAnytimeTests(TeamTown):
    """--bid-anytime: the model may change its bid in any reply, judged from where it is then (2026-11-27). Re-bids on
    the pad (84842) were the opening's own: every drone on its pad, charged, the same model asked the same thing."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.written = []
        cls.flight = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "llm", anytime_bidder, places=cls.places, agree=True,
                                          bid=True, bid_anytime=True,
                                          on_decision=lambda e: cls.written.append(json.loads(json.dumps(e, default=str))))

    def changed(self, d):
        return [x for x in asked(self.flight, d) if x["kind"] != "bid" and x.get("bid")]

    def test_a_bid_in_a_reply_replaces_the_drones_bid_and_reaches_the_team(self):
        run = self.flight
        self.assertTrue(run.met, run.why)
        made = self.changed("Drone1")
        self.assertTrue(made, "Drone1 never changed its bid: the test proves nothing")
        self.assertFalse(self.changed("Drone2"))
        first = made[0]
        self.assertEqual(set(first["bid"]), set(self.patrol.targets))           # NOWHERE is not a place to watch
        self.assertTrue(all(v == 5.0 for v in first["bid"].values()))
        after = [y["context"] for y in asked(run, "Drone2") if y.get("context") and float(y["at"]) > float(first["at"]) + 1]
        self.assertTrue(after)
        seen = after[0]["patrol"]
        self.assertTrue(all(seen["places"][p]["bids"]["Drone1"] == 5.0 for p in self.patrol.targets))
        self.assertLess(seen["bids_made_s_ago"]["Drone1"], seen["bids_made_s_ago"]["Drone2"])
        self.assertTrue([x for x in self.written if x.get("drone") == "Drone1" and x.get("kind") != "bid" and x.get("bid")])

    def test_the_bid_is_offered_in_the_schema_and_the_rule_only_with_the_flag(self):
        from agentic_nav.nav_policy import BID_ANYTIME_RULE, parse_reply, reply_for, reply_schema
        self.assertIn("bid", reply_schema(bid=True)["properties"])
        self.assertNotIn("bid", reply_schema(bid=True)["required"])
        self.assertNotIn("bid", reply_schema()["properties"])
        self.assertIn("from where you are NOW", BID_ANYTIME_RULE)
        good = json.loads(reply_for("hold", {"duration_s": 10}))
        _, _, problems = parse_reply(json.dumps({**good, "bid": {"P02": 1}}), bid=True)
        self.assertEqual(problems, [])
        _, _, problems = parse_reply(json.dumps({**good, "bid": {"P02": "low"}}), bid=True)
        self.assertIn("bid must be an object of place id -> number", problems)
        _, _, problems = parse_reply(json.dumps({**good, "bid": {"P02": 1}}))
        self.assertTrue(any("unknown key 'bid'" in p for p in problems))

    def test_without_the_flag_nobody_bids_in_the_air(self):
        plain = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", bidder, places=self.places, agree=True, bid=True)
        self.assertFalse([x for d in plain.drones for x in asked(plain, d) if x["kind"] != "bid" and x.get("bid")])
        with self.assertRaises(ValueError):
            fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", bidder, places=self.places, agree=True, bid_anytime=True)

    def test_the_summary_shows_the_bids_changed_in_a_reply(self):
        from nav_team import summary
        lines = "\n".join(summary(self.flight, self.places, "now", self.nav))
        self.assertIn("## Bids changed in a reply", lines)
        self.assertIn(f"| Drone1 | {len(self.changed('Drone1'))} |", lines)
        self.assertIn("| Drone2 | 0 | -- | -- |", lines)


ARRIVAL_SKIPPED = []


def arrival_bidder(request):
    """The bidder; at each place reached ("bid_now"), every drone bids its route time to each place from there. Drone2
    leaves its first such bid out, to be asked again."""
    ctx = json.loads(request["messages"][1]["content"])
    reply = json.loads(bidder(request))
    if "bid_now" in ctx:
        routes = ctx["routes"]["from_here_to"]
        reply["bid"] = {p: routes[p]["time_s"] if routes.get(p, {}).get("reachable") else 9999.0
                        for p in ctx["patrol"]["places"]}
        if request["meta"]["drone"] == "Drone2" and not ARRIVAL_SKIPPED and len(request["messages"]) == 2:
            ARRIVAL_SKIPPED.append(True)
            del reply["bid"]
    return json.dumps(reply)


class BidArrivalTests(TeamTown):
    """--bid-arrival and --speed-table (2026-11-28): bids are seconds to each place, required at every place reached;
    every route shown at every allowed speed. 84859: free to change its bid, the model never did."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        ARRIVAL_SKIPPED.clear()
        cls.flight = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "llm", arrival_bidder, places=cls.places, agree=True,
                                          bid=True, bid_arrival=True, speed_table=True)

    def made(self, d):
        return [x for x in asked(self.flight, d) if x["kind"] != "bid" and x.get("bid")]

    def test_each_place_reached_brings_a_bid_in_seconds_that_reaches_the_team(self):
        run = self.flight
        self.assertTrue(run.met, run.why)
        for d in run.drones:
            due = [x for x in asked(run, d) if x.get("context") and "bid_now" in x["context"]]
            self.assertTrue(due, f"{d} was never asked for a bid at a place")
            self.assertTrue(self.made(d))
        first = self.made("Drone1")[0]
        routes = first["context"]["routes"]["from_here_to"]
        want = {p: float(routes[p]["time_s"]) if routes.get(p, {}).get("reachable") else 9999.0
                for p in self.patrol.targets}
        self.assertEqual(first["bid"], want)
        later = [y["context"] for y in asked(run, "Drone2") if y.get("context") and float(y["at"]) > float(first["at"]) + 1]
        self.assertTrue(later)
        self.assertIn("Drone1", later[0]["patrol"]["bids_made_s_ago"])
        self.assertEqual({p: later[0]["patrol"]["places"][p]["bids"]["Drone1"] for p in self.patrol.targets}.keys(),
                         set(self.patrol.targets))

    def test_a_reply_without_the_bid_due_is_asked_again(self):
        self.assertTrue(ARRIVAL_SKIPPED, "Drone2 never left its bid out: the test proves nothing")
        again = [x for x in asked(self.flight, "Drone2") if x.get("context") and "bid_now" in x["context"]
                 and len(x.get("replies", [])) > 1]
        self.assertTrue(again)
        self.assertEqual(again[0]["kind"], "corrected")
        self.assertTrue(again[0].get("bid"))

    def test_every_route_is_shown_at_every_speed_with_its_battery(self):
        ctx = next(x["context"] for x in asked(self.flight, "Drone1")
                   if x.get("context") and x["context"]["you"]["airborne"] and x["context"]["routes"]["from_here_to"])
        speeds = [f"{s:g}" for s in self.patrol.speeds_mps]
        rows = [r for r in ctx["routes"]["from_here_to"].values() if r.get("reachable") and "route_m" in r and not r.get("here")]
        self.assertTrue(rows)
        for r in rows:
            self.assertEqual(list(r["at_speed_mps"]), speeds)
            clear = [r["at_speed_mps"][s] for s in speeds if "route_m" in r["at_speed_mps"][s]]
            self.assertTrue(clear)
            self.assertTrue(all("battery_percent" in c and "time_s" in c for c in clear))

    def test_rules_schema_and_flags(self):
        from agentic_nav.nav_policy import (BID_ARRIVAL_RULE, BID_SECONDS_RULE, SPEED_TABLE_RULE, parse_reply,
                                            reply_for, reply_schema)
        s = reply_schema(bid_for=["P01", "P02"])
        self.assertIn("bid", s["required"])
        self.assertEqual(s["properties"]["bid"]["required"], ["P01", "P02"])
        good = json.loads(reply_for("hold", {"duration_s": 10}))
        self.assertEqual(parse_reply(json.dumps({**good, "bid": {"P01": 30, "P02": 50}}), bid_for=["P01", "P02"])[2], [])
        self.assertIn("no bid for P02", parse_reply(json.dumps({**good, "bid": {"P01": 30}}), bid_for=["P01", "P02"])[2])
        self.assertTrue(any("needed now" in p for p in parse_reply(json.dumps(good), bid_for=["P01"])[2]))
        self.assertIn("SECONDS", BID_ARRIVAL_RULE)
        self.assertIn("SECONDS", BID_SECONDS_RULE)
        self.assertIn("at_speed_mps", SPEED_TABLE_RULE)
        plain = fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", bidder, places=self.places, agree=True, bid=True)
        ctxs = [x["context"] for d in plain.drones for x in asked(plain, d) if x.get("context")]
        self.assertFalse([c for c in ctxs if "bid_now" in c])
        self.assertFalse([r for c in ctxs for r in c["routes"]["from_here_to"].values() if "at_speed_mps" in r])
        with self.assertRaises(ValueError):
            fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", bidder, places=self.places, agree=True, bid_arrival=True)


TABLE_MISSED = []


def table_bidder(request):
    """--bid-from-table: every bid, opening and at a place, is the time shown at 5 m/s ("bid_times_s"), 0 where it is.
    Drone2's first bid at a place is in metres instead, to be asked again."""
    ctx = json.loads(request["messages"][1]["content"])
    reply = json.loads(bidder(request))
    times = ctx.get("bid_times_s")
    if times is not None and (request["meta"].get("ask") == "bid" or "bid_now" in ctx):
        reply["bid"] = {p: (times[p].get("5", next(iter(times[p].values()))) if p in times else 9999.0)
                        for p in ctx["patrol"]["places"]}
        if ("bid_now" in ctx and request["meta"]["drone"] == "Drone2" and not TABLE_MISSED
                and len(request["messages"]) == 2):
            TABLE_MISSED.append(True)
            routes = ctx["routes"]["from_here_to"]
            reply["bid"] = {p: (routes[p]["route_m"] + 50.0 if routes.get(p, {}).get("reachable") else 9999.0)
                            for p in ctx["patrol"]["places"]}
    return json.dumps(reply)


class BidFromTableTests(TeamTown):
    """--bid-from-table (2026-11-28): each bid must be one of the drone's own route times in seconds. 84920: asked for
    seconds, about half the bids came back as route metres and a third copied the last bid."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        TABLE_MISSED.clear()
        cls.flight = fly_nav_team_on_mock(cls.nav, cls.patrol, 2, "llm", table_bidder, places=cls.places, agree=True,
                                          bid=True, bid_arrival=True, speed_table=True, bid_from_table=True)

    def test_the_times_are_shown_and_bids_are_taken_from_them(self):
        run = self.flight
        self.assertTrue(run.met, run.why)
        opening = [x for x in asked(run, "Drone1") if x["kind"] == "bid"][0]
        self.assertIn("bid_times_s", opening["context"])
        self.assertIn("bid_times_s", opening["context"]["opening"])
        self.assertEqual(set(opening["context"]["bid_times_s"]), set(self.patrol.targets))   # empty on the pad in 85035
        self.assertTrue(all(len(v) > 1 for v in opening["context"]["bid_times_s"].values()))
        self.assertEqual(opening["bid"], {p: v.get("5", next(iter(v.values())))
                                          for p, v in opening["context"]["bid_times_s"].items()})
        due = [x for x in asked(run, "Drone1") if x.get("context") and "bid_now" in x["context"]]
        self.assertTrue(due)
        ctx = due[0]["context"]
        here = ctx["patrol"]["at_place"]
        self.assertEqual(ctx["bid_times_s"][here], {"here": 0.0})
        self.assertIn("bid_times_s", ctx["bid_now"])
        for p, row in ctx["bid_times_s"].items():
            if p != here:
                at = ctx["routes"]["from_here_to"][p]["at_speed_mps"]
                self.assertEqual(row, {s: r["time_s"] for s, r in at.items() if "time_s" in r})
        self.assertEqual(due[0]["bid"][here], 0.0)

    def test_a_bid_in_metres_is_asked_again(self):
        self.assertTrue(TABLE_MISSED, "Drone2 never bid in metres: the test proves nothing")
        again = [x for x in asked(self.flight, "Drone2") if x.get("context") and "bid_now" in x["context"]
                 and len(x.get("replies", [])) > 1]
        self.assertTrue(again)
        self.assertEqual(again[0]["kind"], "corrected")
        times = again[0]["context"]["bid_times_s"]
        self.assertEqual(again[0]["bid"], {p: times[p].get("5", next(iter(times[p].values()))) if p in times
                                           else 9999.0 for p in self.patrol.targets})

    def test_checks_rule_and_flags(self):
        from agentic_nav.nav_policy import BID_TABLE_RULE, _bid_off_table, parse_bid, parse_reply, reply_for
        times = {"P01": {"3": 60.0, "5": 36.0, "8": 22.5}, "P02": {"here": 0.0}}
        self.assertEqual(_bid_off_table({"P01": 36.4, "P02": 0}, times), [])
        self.assertEqual(_bid_off_table({"P01": 180.0}, None), [])
        bad = _bid_off_table({"P01": 180.0, "P02": 5.0}, times)
        self.assertEqual(len(bad), 2)
        self.assertIn("22.5 at 8 m/s", bad[0])
        self.assertIn("0 (you are there)", bad[1])
        good = json.loads(reply_for("hold", {"duration_s": 10}))
        self.assertEqual(parse_reply(json.dumps({**good, "bid": {"P01": 22.5, "P02": 0}}),
                                     bid_for=["P01", "P02"], bid_times=times)[2], [])
        self.assertTrue(parse_reply(json.dumps({**good, "bid": {"P01": 180, "P02": 0}}),
                                    bid_for=["P01", "P02"], bid_times=times)[2])
        self.assertTrue(parse_bid(json.dumps({"bid": {"P01": 180, "P02": 0}}), ["P01", "P02"], times)[1])
        self.assertIn("bid_times_s", BID_TABLE_RULE)
        with self.assertRaises(ValueError):
            fly_nav_team_on_mock(self.nav, self.patrol, 2, "llm", bidder, places=self.places, agree=True, bid=True,
                                 bid_arrival=True, bid_from_table=True)


class RefusalNoteTests(unittest.TestCase):
    """--refusal-options (2026-11-28): the words added to a refusal for a teammate."""

    class Core:
        refusal_options = True

        def __init__(self, ways):
            self.ways, self.asked = ways, []

        def clear_ways(self, belief, target):
            self.asked.append(target)
            return self.ways

    def test_the_note(self):
        from agentic_nav.nav_policy import REFUSAL_RULE, refusal_note
        near = ["P09 cannot be flown to now: the route comes within 3 m of Drone3"]
        core = self.Core({"5": ["usual", 38.0], "8": [28.0, 38.0]})
        note = refusal_note(core, "go_to", {"target": "P09", "speed_mps": 8}, near, None)
        self.assertEqual(note, "Clear to P09 when your next answer is acted on -- at 5 m/s: the usual heights and the "
                               "38 m layer (altitude_m 38); at 8 m/s: the 28 m layer (altitude_m 28) and the 38 m layer "
                               "(altitude_m 38).")
        self.assertIn("Nothing to home", refusal_note(self.Core({}), "return_home", {"speed_mps": 8},
                                                       ["home cannot be flown to now: x"], None))
        self.assertIsNone(refusal_note(core, "go_to", {"target": "P09"}, ["no clear route to P09 at 8 m/s"], None))
        self.assertIsNone(refusal_note(core, "hold", {}, near, None))
        core.refusal_options = False
        self.assertIsNone(refusal_note(core, "go_to", {"target": "P09"}, near, None))
        self.assertIn("altitude_m", REFUSAL_RULE)
