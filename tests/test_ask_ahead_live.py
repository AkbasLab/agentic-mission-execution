"""Asking ahead, LIVE (2026-12-12).

Live drones arrive 8-9 s later than their route time (weekly item 52), so on the mock's rule -- the time left read
off the route's timetable, an arrival within 2 s of it -- nearly every early answer was thrown away, and asking ahead
stayed off live. Live, the time left is the route still to fly from where the drone is; an arrival counts if it is
where the answer was asked for; an answer not in yet on arriving is awaited with the drone's tick going on. Command
first is unchanged: a word or an order since the ask sets the answer aside.
"""
from __future__ import annotations

import json
import time
import unittest
from types import SimpleNamespace
from unittest import mock

from agentic_nav import nav_policy
from agentic_nav.nav_policy import NavPolicy, _Background, route_left_m


class RouteLeftTests(unittest.TestCase):
    ROUTE = [(0.0, 0.0, 20.0), (100.0, 0.0, 20.0), (100.0, 50.0, 20.0)]

    def test_from_the_start_it_is_the_whole_route(self):
        self.assertAlmostEqual(route_left_m(self.ROUTE, (0.0, 0.0, 20.0)), 150.0)

    def test_part_way_along_it_is_what_is_left(self):
        self.assertAlmostEqual(route_left_m(self.ROUTE, (60.0, 0.0, 20.0)), 90.0)
        self.assertAlmostEqual(route_left_m(self.ROUTE, (100.0, 20.0, 20.0)), 30.0)

    def test_off_the_route_it_is_from_the_nearest_point(self):
        self.assertAlmostEqual(route_left_m(self.ROUTE, (60.0, 4.0, 20.0)), 90.0)

    def test_at_the_end_nothing_is_left(self):
        self.assertAlmostEqual(route_left_m(self.ROUTE, (100.0, 50.0, 20.0)), 0.0)


def _policy(live: bool) -> NavPolicy:
    policy = NavPolicy.__new__(NavPolicy)
    policy.think_s, policy._thought, policy.ahead_s, policy._ahead = 0.05, 0.0, 15.0, None
    policy.silent, policy.team, policy.log, policy.sink = 0, None, [], None
    policy._clock = time.monotonic
    policy.waited = []
    policy.wait = lambda s: (policy.waited.append(s), time.sleep(s))
    if live:
        policy.live_wait = True
    return policy


class AskAheadLiveTests(unittest.TestCase):
    """When the ask is made: from where the drone is on its route, not from the route's timetable."""

    def flying(self, policy, at_x, flown_s):
        route = [(0.0, 0.0, 20.0), (200.0, 0.0, 20.0)]               # 200 m at 8 m/s: 25 s on the timetable
        core = SimpleNamespace(_flying={"route": route, "speed_mps": 8.0, "at": 0.0}, stage=nav_policy.FLYING,
                               going_home=False, target="P05", places={"P05": object()}, ended=False, patrol=False,
                               tools=(), heard=[], orders=[], claimed=lambda: {}, mission=None)
        policy.core = core
        me = SimpleNamespace(x=at_x, y=0.0, altitude_m=20.0, updated_at=flown_s, current_skill="FOLLOW_WAYPOINTS",
                             vehicle_id="Drone1")
        asked = []
        policy._as_arrived = lambda belief, left_s, left_m: (asked.append((left_s, left_m)) or ({}, ("hold", {})))
        policy._render = lambda context: []
        policy.ask = lambda request: "{}"
        with mock.patch.object(nav_policy, "reply_schema", lambda *a, **k: {}), \
                mock.patch.object(nav_policy, "reply_for", lambda *a, **k: "{}"):
            policy._ask_ahead(SimpleNamespace(self_=me))
        return asked

    def test_live_a_late_drone_is_asked_when_it_is_near_the_end(self):
        # 30 s flown (late on the 25 s timetable) and 120 m along: 80 m, 10 s, still to fly
        asked = self.flying(_policy(True), 120.0, 30.0)
        self.assertEqual(len(asked), 1)
        self.assertAlmostEqual(asked[0][0], 10.0)
        self.assertAlmostEqual(asked[0][1], 80.0)

    def test_on_the_mock_the_timetable_says_it_has_arrived_and_it_is_not_asked(self):
        self.assertEqual(self.flying(_policy(False), 120.0, 30.0), [])

    def test_live_a_drone_far_from_the_end_is_not_asked_yet(self):
        self.assertEqual(self.flying(_policy(True), 20.0, 3.0), [])      # 180 m left: 22.5 s


class ArrivedLiveTests(unittest.TestCase):
    """On arriving: the answer used if it is for this arrival and nothing has come since; awaited if it is slow."""

    def arrive(self, live, late_s, answer_s=0.0, news_after=False, word=None, rule="any", target="P07"):
        policy = _policy(live)
        policy.ahead_news = rule
        core = SimpleNamespace(_at="P05", last={"result": "succeeded"}, heard=[], orders=[], tools=(),
                               claimed=lambda: {}, check=lambda tool, params, belief: [],
                               note=lambda belief, events: None)
        policy.core = core

        def ask(request):
            time.sleep(answer_s)
            return '{"selected_tool": "go_to", "parameters": {"target": "P07"}}'
        policy._ahead = {"job": _Background(ask, {"messages": []}), "request": {"meta": {}}, "context": {},
                         "messages": [], "target": "P05", "asked_at": 0.0, "arrive_at": 10.0,
                         "started": time.monotonic(), "news": policy._news(), "claimed": {},
                         "heard": list(core.heard), "orders_n": len(core.orders)}
        if news_after:
            core.orders.append("Command: return home")
        if word is not None:
            core.heard.append({"at": 5.0, "from": "Drone2", "to": "team", "text": word})
        me = SimpleNamespace(updated_at=10.0 + late_s)
        with mock.patch.object(nav_policy, "parse_reply", lambda *a, **k: ("go_to", {"target": target}, [])):
            used = policy._arrived(SimpleNamespace(self_=me), ())
        return policy, used

    def test_live_an_arrival_9_s_late_uses_the_answer(self):
        _, used = self.arrive(True, 9.0)
        self.assertIsNotNone(used)
        self.assertEqual(used["params"], {"target": "P07"})

    def test_on_the_mock_an_arrival_9_s_late_sets_it_aside(self):
        policy, used = self.arrive(False, 9.0)
        self.assertIsNone(used)
        self.assertIn("arrived", policy.log[-1]["why"])

    def test_live_a_slow_answer_is_awaited_with_the_drone_read_meanwhile(self):
        policy, used = self.arrive(True, 0.0, answer_s=0.6)
        self.assertIsNotNone(used)
        self.assertGreater(len(policy.waited), 2)             # ticks while it waited, not one blind wait
        self.assertGreater(sum(policy.waited), 0.5)

    def test_live_an_order_since_the_ask_sets_the_answer_aside(self):
        policy, used = self.arrive(True, 0.0, news_after=True)
        self.assertIsNone(used)
        self.assertIn("news", policy.log[-1]["why"])


class AheadNewsTests(ArrivedLiveTests):
    """`ahead_news` (2026-12-12): "any" sets an answer aside for any word; "place" only for words about its place."""

    def test_any_a_word_about_another_place_sets_it_aside(self):
        policy, used = self.arrive(True, 0.0, word="Drone2 is going to P10")
        self.assertIsNone(used)

    def test_place_a_word_about_another_place_does_not(self):
        _, used = self.arrive(True, 0.0, word="Drone2 is going to P10", rule="place")
        self.assertIsNotNone(used)

    def test_place_a_word_about_the_chosen_place_does(self):
        policy, used = self.arrive(True, 0.0, word="Drone2 is going to P07", rule="place")
        self.assertIsNone(used)
        self.assertIn("P07", policy.log[-1]["why"])

    def test_place_a_word_naming_no_place_does(self):
        policy, used = self.arrive(True, 0.0, word="watch the north side", rule="place")
        self.assertIsNone(used)
        self.assertIn("names no place", policy.log[-1]["why"])

    def test_place_a_target_given_as_coordinates_is_no_place_named(self):
        # pursuit-45 (2026-12-15): Drone2's answer went to [x, y]; checking whether a word named it raised
        # "unhashable type: 'list'", the drone's agent stopped at 160 s and the take wrote no record
        _, used = self.arrive(True, 0.0, word="Drone2 is going to P10", rule="place", target=[130.4, -206.5])
        self.assertIsNotNone(used)
        policy, used = self.arrive(True, 0.0, word="watch the north side", rule="place", target=[130.4, -206.5])
        self.assertIsNone(used)
        self.assertIn("names no place", policy.log[-1]["why"])

    def test_place_an_order_always_does(self):
        policy, used = self.arrive(True, 0.0, news_after=True, rule="place")
        self.assertIsNone(used)
        self.assertIn("order", policy.log[-1]["why"])


class RecheckTests(unittest.TestCase):
    """`ahead_news` "recheck" (2026-12-12): words since the ask go to the model with its early answer; it decides."""

    def arrive(self, second, word="Drone2 is going to P07", order=False, second_s=0.0):
        policy = _policy(True)
        policy.ahead_news = "recheck"
        core = SimpleNamespace(_at="P05", last={"result": "succeeded"}, heard=[], orders=[], tools=(),
                               claimed=lambda: {}, check=lambda tool, params, belief: [],
                               note=lambda belief, events: None)
        policy.core = core
        asked = []

        def ask(request):
            asked.append(request)
            if len(asked) == 1:
                return '{"selected_tool": "go_to", "parameters": {"target": "P07"}}'
            time.sleep(second_s)
            return second

        def parse(reply, *a, **k):
            d = json.loads(reply)
            if d.get("selected_tool") is None:
                return None, {}, ["no tool"]
            return d["selected_tool"], d["parameters"], []
        policy.ask = ask
        policy._ahead = {"job": _Background(ask, {"messages": []}), "request": {"meta": {}, "schema": {"s": 1}},
                         "context": {}, "messages": [{"role": "user", "content": "context"}], "target": "P05",
                         "asked_at": 0.0, "arrive_at": 10.0, "started": time.monotonic(), "news": policy._news(),
                         "claimed": {}, "heard": list(core.heard), "orders_n": len(core.orders)}
        if order:
            core.orders.append("Command: return home")
        if word is not None:
            core.heard.append({"at": 5.0, "from": "Drone2", "to": "team", "text": word})
        me = SimpleNamespace(updated_at=10.0)
        with mock.patch.object(nav_policy, "parse_reply", parse):
            used = policy._arrived(SimpleNamespace(self_=me), ())
        return policy, used, asked

    KEEP = '{"selected_tool": "go_to", "parameters": {"target": "P07"}}'
    CHANGE = '{"selected_tool": "go_to", "parameters": {"target": "P10"}}'

    def test_no_word_no_recheck(self):
        _, used, asked = self.arrive(self.KEEP, word=None)
        self.assertEqual(len(asked), 1)
        self.assertNotIn("recheck", used["meta"])

    def test_the_model_sees_its_answer_and_the_word(self):
        _, used, asked = self.arrive(self.KEEP)
        self.assertEqual(len(asked), 2)
        msgs = asked[1]["messages"]
        self.assertEqual(msgs[0], {"role": "user", "content": "context"})
        self.assertEqual(msgs[1]["role"], "assistant")
        self.assertIn("P07", msgs[1]["content"])
        self.assertIn("Drone2 is going to P07", msgs[2]["content"])
        self.assertEqual(asked[1]["schema"], {"s": 1})

    def test_kept(self):
        _, used, _ = self.arrive(self.KEEP)
        self.assertEqual(used["params"], {"target": "P07"})
        self.assertTrue(used["meta"]["recheck"]["kept"])
        self.assertEqual(used["meta"]["recheck"]["words"], ["Drone2 is going to P07"])

    def test_changed_is_flown(self):
        _, used, _ = self.arrive(self.CHANGE)
        self.assertEqual(used["params"], {"target": "P10"})
        self.assertFalse(used["meta"]["recheck"]["kept"])
        self.assertEqual(used["reply"], self.CHANGE)
        self.assertEqual(len(used["messages"]), 3)

    def test_a_word_naming_no_place_is_rechecked_not_dropped(self):
        _, used, asked = self.arrive(self.KEEP, word="watch the north side")
        self.assertIsNotNone(used)
        self.assertEqual(len(asked), 2)

    def test_an_order_is_never_rechecked(self):
        policy, used, asked = self.arrive(self.KEEP, order=True)
        self.assertIsNone(used)
        self.assertEqual(len(asked), 1)
        self.assertIn("order", policy.log[-1]["why"])

    def test_an_unusable_recheck_sets_it_aside_with_both_replies(self):
        policy, used, _ = self.arrive('{"selected_tool": null, "parameters": {}}')
        self.assertIsNone(used)
        self.assertEqual(len(policy.log[-1]["replies"]), 2)
        self.assertEqual(len(policy.log[-1]["latency_s"]), 2)

    def test_live_the_recheck_wait_is_counted(self):
        policy, used, _ = self.arrive(self.KEEP, second_s=0.4)
        self.assertGreater(policy._thought, 0.35)
        self.assertGreater(used["meta"]["recheck"]["latency_s"], 0.35)


class FollowAheadTests(unittest.TestCase):
    """Asking ahead while following (2026-12-12, pursuit-2): the answer for when a follow ends, asked before it does."""

    def arrive(self, result="followed T1 for 30 s, as you chose; 7 legs flown, 0 steps held", word=None,
               order=False, events=(), reply_target="T1"):
        policy = _policy(True)
        policy.ahead_news = "place"
        core = SimpleNamespace(_at=None, last={"result": result, "target": "T1"}, heard=[], orders=[], tools=(),
                               claimed=lambda: {}, check=lambda tool, params, belief: [],
                               note=lambda belief, events: None)
        policy.core = core
        reply = json.dumps({"selected_tool": "follow", "parameters": {"target": reply_target}})

        def ask(request):
            return reply
        policy._ahead = {"job": _Background(ask, {"messages": []}), "request": {"meta": {}}, "context": {},
                         "messages": [], "target": "T1", "following": True, "until": 10.0, "asked_at": 0.0,
                         "arrive_at": 10.0, "started": time.monotonic(), "news": policy._news(), "claimed": {},
                         "heard": [], "orders_n": 0}
        if order:
            core.orders.append("Command: return home")
        if word is not None:
            core.heard.append({"at": 5.0, "from": "Car1", "to": "team", "text": word})
        me = SimpleNamespace(updated_at=10.0)
        parse = lambda r, *a, **k: (json.loads(r)["selected_tool"], json.loads(r)["parameters"], [])
        with mock.patch.object(nav_policy, "parse_reply", parse):
            used = policy._arrived(SimpleNamespace(self_=me), events)
        return policy, used

    def test_used_when_the_follow_ran_its_time(self):
        _, used = self.arrive()
        self.assertEqual(used["params"], {"target": "T1"})

    def test_set_aside_when_the_vehicle_was_lost(self):
        policy, used = self.arrive(result="T1 is no longer known to the team (lost, or no longer pursued)")
        self.assertIsNone(used)
        self.assertIn("did not run its time", policy.log[-1]["why"])

    def test_an_order_sets_it_aside(self):
        policy, used = self.arrive(order=True)
        self.assertIsNone(used)
        self.assertIn("order", policy.log[-1]["why"])

    def test_a_teammate_on_the_same_vehicle_does_not(self):
        _, used = self.arrive(word="Car1 is following T1 behind")
        self.assertIsNotNone(used)

    def test_a_word_naming_nothing_does(self):
        policy, used = self.arrive(word="holding for 5 seconds")
        self.assertIsNone(used)

    def test_a_cut_leg_is_routine_in_a_follow(self):
        from agentic_uav.core.events import Event, Trigger
        _, used = self.arrive(events=(Event(Trigger.SKILL_ABORTED, 10.0, {}),))
        self.assertIsNotNone(used)


if __name__ == "__main__":
    unittest.main()
