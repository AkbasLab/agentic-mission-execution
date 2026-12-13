#!/usr/bin/env python3
"""Tests for the navigating agent: the places, the tools, the rule navigator, the LLM policy, the closed loop.

    python -m unittest discover -s tests -p test_nav_agent.py

WHY THESE EXIST
---------------
From 2026-11-14 one agent is given a mission in words and flies it over the
town: it chooses a tool, the planner routes it, the guardian checks it, the
drone flies it, and how that went comes back for the next choice. These pin
the loop on a small made-up town with roads:

* the PLACES are the same every time, lie inside the agent's fence, and can
  each be arrived at, at every speed in the table, by the planner's own rule;
* the RULE NAVIGATOR flies the mission, nearest place first, and ends it;
* the LLM policy asked through the ECHO stand-in flies the rule's flight
  exactly -- so asking, reading and executing are sound -- and through a
  SCRIPT flies the script's order instead;
* a reply that cannot be used is corrected ONCE, then the rule flies, and no
  reply at all is a recorded fallback;
* a choice the GUARDIAN refuses comes back with its reasons and the agent
  chooses again -- the loop is closed;
* the model is only ever asked with NO SKILL FLYING, which is how a slow
  model is made safe for a place that does not move, and every ask is timed;
* a flight is JUDGED from the path flown, not from what the agent says;
* the REAL MODEL's path -- the Ollama ask, the script's check of the server
  before and after, the record -- is flown end to end against a stand-in
  server, so none of it runs for the first time on a GPU session;
* the LIVE path -- the simulator outside the loop, the model loaded before
  take-off, the polled collision record -- keeps the mock's rules, and is
  flown whole in real time (AUV_SLOW_TESTS) with the mock standing in;
* a PATROL is flown for its whole time on a battery that charges only on the
  pad: the rule comes home in time, the model's own charging is obeyed, an
  arrival counts once, a model gone silent ends it safely, and every choice
  is on disk as it is made;
* and on the committed map the committed mission is flown by the rule.
"""

import importlib.util
import io
import json
import math
import os
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from types import SimpleNamespace

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import test_static_nav as ts  # noqa: E402
from agentic_nav import carla_export  # noqa: E402
from agentic_nav.nav_agent_flight import fly_nav_agent_live, fly_nav_agent_on_mock, judge, polled_contacts  # noqa: E402
from agentic_nav.battery import RechargingBattery, leg_cost  # noqa: E402
from agentic_nav.nav_ask import NavOllamaAsk  # noqa: E402
from agentic_nav.nav_core import ARRIVED_M, MIN_STEP_M, PARAMS, PATROL_TOOLS, TOOLS, NavCore, thin  # noqa: E402
from agentic_nav.nav_mission import NavMission, load_mission, parse_mission, town_scenario  # noqa: E402
from agentic_nav.nav_policy import (  # noqa: E402
    PATROL_SYSTEM, SILENT_N, SYSTEM, TOP, ScriptedAsk, echo_ask, parse_reply, reply_for, reply_schema)
from agentic_nav.places import hover_altitude, make_places, town_bounds  # noqa: E402
from agentic_uav.control.static_nav import StaticNav, parse_static_map  # noqa: E402
from agentic_uav.core.clock import RealClock  # noqa: E402
from agentic_uav.experiments.runner import load_toml  # noqa: E402
from agentic_uav.safety import guardian as g  # noqa: E402
from agentic_uav.simulator.mock_adapter import MockVehicleAdapter, MockWorld  # noqa: E402

_spec = importlib.util.spec_from_file_location("nav_agent_script", os.path.join(ROOT, "scripts", "nav_agent.py"))
script = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(script)

TARGETS = ("P02", "P06", "P11", "P09")        # the pad itself, two open corners, and one beside the shed
MISSION_FILE = os.path.join(ROOT, "agentic_nav", "missions", "patrol4.toml")


def town_data():
    """`test_static_nav`'s made-up town -- a 30 m block, a 10 m shed, a mast -- with roads to put places on."""
    data = ts.town_data()
    roads = ([(x, y) for y in (-60, 0, 60) for x in range(-60, 251, 5)]
             + [(x, y) for x in (0, 180) for y in range(-130, 131, 5)])
    data["roads"] = [[x + ts.ZERO[0], y + ts.ZERO[1], 0.0] for x, y in roads]
    return data


def go(target, speed=8.0, code="MINE"):
    return reply_for("go_to", {"target": target, "speed_mps": speed}, code)


class Town(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        path = os.path.join(cls.tmp.name, "MadeUp.map.json.gz")
        carla_export.write_map(path, town_data())
        cls.nav = StaticNav(parse_static_map(ts.manifest(path, overrun=ts.OVERRUN, min_leg_m=3.0)), root=cls.tmp.name)
        cls.places = make_places(cls.nav)
        cls.mission = NavMission("made_up", "Visit P02, P06, P09 and P11, then come home and land.", TARGETS,
                                 deadline_s=900.0)
        cls.rule = fly_nav_agent_on_mock(cls.nav, cls.mission, "rule", places=cls.places)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def fly(self, replies):
        ask = ScriptedAsk(replies)
        return fly_nav_agent_on_mock(self.nav, self.mission, "llm", ask, places=self.places), ask

    @staticmethod
    def choices(run):
        return [e for e in run.decisions["log"] if e["kind"] != "procedural"]


class PlaceTests(Town):
    def test_the_same_places_every_time_on_the_roads_inside_the_fence(self):
        self.assertEqual({k: p.as_json() for k, p in make_places(self.nav).items()},
                         {k: p.as_json() for k, p in self.places.items()})
        self.assertEqual(list(self.places), [f"P{n:02d}" for n in range(1, 13)])
        x0, y0, x1, y1 = town_bounds(self.nav)
        self.assertEqual((x0, y0, x1, y1), (-10.0, -80.0, 200.0, 80.0))       # the mapped area, 60 m in
        for p in self.places.values():
            self.assertTrue(x0 <= p.x <= x1 and y0 <= p.y <= y1, p)
            self.assertIn(p.y, (-60.0, 0.0, 60.0))                             # on a road
        self.assertEqual(self.places["P02"].point, (0.0, 0.0, 5.0))           # open ground: the floor
        self.assertEqual(self.places["P09"].point, (120.0, 60.0, 18.0))       # at the 10 m shed's edge: 10 + 2 + 5.8, up
        self.assertEqual(len(make_places(self.nav, spacing_m=120.0)), 2)
        with self.assertRaises(ValueError):
            make_places(self.nav, spacing_m=0.0)
        with self.assertRaises(ValueError):
            town_bounds(self.nav, inset_m=200.0)

    def test_every_place_can_be_arrived_at_at_every_speed_from_anywhere(self):
        starts = [(0.0, 0.0, 5.0), (180.0, -60.0, 30.0), (60.0, -60.0, 5.0)]
        for p in self.places.values():
            for speed in (3.0, 5.0, 8.0):
                for start in starts:
                    if start[:2] == (p.x, p.y):
                        continue
                    route = self.nav.route(start, p.point, speed)
                    self.assertEqual(self.nav.problems(route, speed), [], (p.id, speed, start))
                    self.assertEqual(route[-1], p.point)

    def test_the_arrival_height_over_any_point(self):
        self.assertEqual(hover_altitude(self.nav, 0.0, 30.0), 5.0)
        self.assertEqual(hover_altitude(self.nav, 60.0, -40.0), 38.0)         # over the 30 m block: 30 + 2 + 5.8, up
        self.assertIsNone(hover_altitude(self.nav, 150.0, -40.0))             # the 60 m mast: above the ceiling
        self.assertIsNone(hover_altitude(self.nav, 0.0, 900.0))               # off the map
        self.assertNotIn(38.0, [p.altitude_m for p in self.places.values()])  # a place that high is not a place


class MissionTests(Town):
    def test_a_mission_is_read_strictly(self):
        m = load_mission(MISSION_FILE)
        self.assertEqual((m.name, m.targets, m.speeds_mps, m.speed_mps), ("patrol4", ("P01", "P05", "P12", "P13"),
                                                                           (3.0, 5.0, 8.0), 5.0))
        self.assertNotIn("\n", m.text)
        good = load_toml(MISSION_FILE)["mission"]
        bad = [{}, {"mission": good, "other": {}}, {"mission": {k: v for k, v in good.items() if k != "text"}},
               {"mission": dict(good, extra=1)}, {"mission": dict(good, targets="P01")},
               {"mission": dict(good, speeds_mps=[3, "5"])}, {"mission": dict(good, deadline_s="900")},
               {"mission": dict(good, name=4)}]
        for data in bad:
            with self.assertRaises(ValueError):
                parse_mission(data, "test")
        for wrong in (dict(targets=["P01", "P01"]), dict(speed_mps=4.0), dict(speeds_mps=[]), dict(deadline_s=0),
                      dict(text="  ")):
            with self.assertRaises(ValueError):
                parse_mission({"mission": dict(good, **wrong)})
        with self.assertRaises(ValueError):
            load_mission(os.path.join(ROOT, "no-such-mission.toml"))

    def test_a_mission_naming_a_place_that_is_not_there_is_refused(self):
        with self.assertRaises(ValueError) as caught:
            NavCore(self.nav, NavMission("m", "go", ("P02", "P99")), self.places)
        self.assertIn("P99", str(caught.exception))

    def test_the_agents_fence_lies_inside_the_map(self):
        scenario = town_scenario(self.nav, self.mission)
        self.assertEqual([s.id for s in scenario.sectors], ["TOWN"])
        box = g.operating_box(scenario.brief(), ts.tg.LIMITS.fence_margin_m)
        for x, y in ((box.x_min, box.y_min), (box.x_max, box.y_max), (box.x_min, box.y_max), (box.x_max, box.y_min)):
            ix, iy = self.nav.grid.cell_of(*self.nav.to_map(x, y, 0.0)[:2])
            self.assertTrue(self.nav.grid.inside(ix, iy), (x, y))
        self.assertEqual((scenario.targets.count, scenario.restricted_zones), (0, ()))


class RuleTests(Town):
    def test_the_rule_navigator_flies_the_mission_nearest_first_and_ends_it(self):
        run = self.rule
        self.assertTrue(run.met, run.why)
        self.assertTrue(run.finished)
        self.assertEqual(run.reached, ("P02", "P06", "P09", "P11"))           # the pad at take-off, then nearest first
        self.assertEqual(run.book["visited"], ["P02", "P06", "P09", "P11"])
        self.assertEqual([s for s, _ in run.skills], ["TAKE_OFF"] + ["FOLLOW_WAYPOINTS"] * 5 + ["LAND"])   # home: two (12-12)
        self.assertTrue(all(how == "success" for _, how in run.skills))
        self.assertEqual(run.guardian["interventions"], [])
        self.assertEqual(run.contacts, ())
        self.assertEqual([f["tool"] for f in run.book["flown"]], ["go_to"] * 3 + ["return_home", "finish_mission"])
        self.assertEqual(run.decisions["decisions"]["rule"], 5)
        self.assertEqual(json.loads(json.dumps(run.as_json()))["met"], True)   # the record is plain data

    def test_only_the_rule_or_a_model_and_a_model_needs_asking(self):
        for policy, ask in (("rule", echo_ask), ("llm", None), ("other", None)):
            with self.assertRaises(ValueError):
                fly_nav_agent_on_mock(self.nav, self.mission, policy, ask, places=self.places)


class PolicyTests(Town):
    def test_the_echo_model_flies_the_rules_flight_exactly(self):
        run = fly_nav_agent_on_mock(self.nav, self.mission, "llm", echo_ask, places=self.places)
        self.assertTrue(run.met, run.why)
        self.assertEqual((run.path, run.skills, run.reached), (self.rule.path, self.rule.skills, self.rule.reached))
        chosen = self.choices(run)
        self.assertEqual([e["kind"] for e in chosen], ["llm"] * 5)
        self.assertTrue(all(e["agreed"] for e in chosen))
        self.assertEqual(run.decisions["agreed"], 5)

    def test_a_script_is_flown_in_its_own_order_at_its_own_speed(self):
        run, ask = self.fly([go("P11"), go("P09"), go("P06")])              # then it echoes: home, the report
        self.assertTrue(run.met, run.why)
        self.assertEqual(run.reached, ("P02", "P11", "P09", "P06"))
        self.assertLess(run.duration_s, self.rule.duration_s)                # 8 m/s against the rule's 5
        chosen = self.choices(run)
        self.assertEqual([e["agreed"] for e in chosen], [False, False, False, True, True])
        self.assertEqual(chosen[0]["rule"], {"tool": "go_to", "parameters": {"target": "P06", "speed_mps": 5.0}})
        self.assertEqual(chosen[0]["reason_code"], "MINE")
        self.assertEqual(run.guardian["interventions"], [])
        self.assertEqual(len(ask.requests), 5)

    def test_what_the_model_is_told(self):
        run, ask = self.fly([])
        first = json.loads(ask.requests[0]["messages"][1]["content"])
        self.assertEqual(ask.requests[0]["messages"][0], {"role": "system", "content": SYSTEM})
        self.assertEqual(first["mission"]["text"], self.mission.text)
        self.assertEqual((first["visited"], first["remaining"]), (["P02"], ["P06", "P11", "P09"]))
        self.assertEqual(first["tools_now"], ["go_to", "hold", "return_home", "land"])
        self.assertEqual(first["speeds_allowed_mps"], [3.0, 5.0, 8.0])
        routes = first["routes"]["from_here_to"]
        self.assertEqual(sorted(routes), ["P06", "P09", "P11", "home"])
        self.assertTrue(routes["home"]["here"])
        for name in ("P06", "P09", "P11"):                                   # every number computed for it
            self.assertTrue(routes[name]["reachable"])
            self.assertGreater(routes[name]["route_m"], 60.0)
            self.assertGreater(routes[name]["time_s"], routes[name]["route_m"] / 5.0)
        pairs = first["routes"]["between"]                                   # and between every two, and home
        self.assertEqual(sorted(pairs), ["P06 - P09", "P06 - P11", "P06 - home", "P09 - home", "P11 - P09", "P11 - home"])
        self.assertTrue(all(p["reachable"] and p["route_m"] > 55.0 and p["time_s"] > 0 for p in pairs.values()))
        self.assertAlmostEqual(pairs["P06 - home"]["route_m"], routes["P06"]["route_m"], delta=1.0)
        self.assertIn('"between"', SYSTEM)
        self.assertEqual(first["now"]["last_choice"]["skill"], "TAKE_OFF")
        self.assertEqual(first["memory"], [])
        last = json.loads(ask.requests[-1]["messages"][1]["content"])        # on the ground, after the landing
        self.assertEqual((last["tools_now"], last["you"]["airborne"], last["remaining"]), (["finish_mission"], False, []))
        self.assertEqual([m["tool"] for m in last["memory"]], ["go_to"] * 3 + ["return_home"])
        self.assertEqual((last["routes"]["between"], last["memory"][0]["plan"]), ({}, []))
        second = json.loads(ask.requests[1]["messages"][1]["content"])       # one place fewer, three pairs fewer
        self.assertEqual(sorted(second["routes"]["between"]), ["P09 - home", "P11 - P09", "P11 - home"])
        self.assertEqual(json.loads(ask.requests[1]["messages"][1]["content"])["now"]["last_choice"],
                         {"skill": "FOLLOW_WAYPOINTS", "result": "succeeded", "target": "P06", "arrived": True})
        for tool in TOOLS:
            self.assertIn(f"  {tool}(", SYSTEM)

    def test_a_reply_that_cannot_be_used_is_corrected_once_then_the_rule_flies(self):
        bad = ["not json", json.dumps([1]), json.dumps({"selected_tool": "go_to"}),
               reply_for("fly_away", {}), go("P99"), go("P11", 9.0), go([0.0, 900.0]), go([150.0, -40.0]),
               reply_for("go_to", {"target": "P11", "speed_mps": 5.0, "altitude_m": 2.0}),
               reply_for("go_to", {"target": "P11"}), reply_for("hold", {"duration_s": 99}),
               reply_for("land", {"now": True}), reply_for("finish_mission", {"report": "done"}), go("P02")]
        said = ["not JSON", "not one JSON object", "missing", "is not one of", "is not a place id", "must be one of",
                "outside the mapped town", "outside the mapped town", "altitude_m 2 is outside", "needs 'speed_mps'",
                "duration_s must be", "has no parameter", "cannot be used in the air", "already at P02"]
        for reply, why in zip(bad, said):
            run, ask = self.fly([reply, go("P11", 5.0)])                     # corrected: the second answer flies
            first = self.choices(run)[0]
            self.assertEqual((first["kind"], first["tool"], len(first["replies"]), len(first["latency_s"])),
                             ("corrected", "go_to", 2, 2), reply)
            self.assertIn(why, ask.requests[1]["messages"][-1]["content"], reply)
            self.assertEqual(ask.requests[1]["messages"][-2], {"role": "assistant", "content": reply})
            self.assertTrue(run.met, run.why)
        run, ask = self.fly(["not json", "still not json"])                  # twice: the rule's choice flies
        first = self.choices(run)[0]
        self.assertEqual((first["kind"], first["tool"], first["parameters"]["target"]), ("fallback", "go_to", "P06"))
        self.assertIn("not JSON", first["problems"][0])
        self.assertEqual(first["decision"]["reason"], "rule fallback")
        self.assertTrue(run.met, run.why)
        self.assertEqual(run.reached, self.rule.reached)

    def test_no_reply_at_all_is_a_recorded_fallback(self):
        def gone(request):
            raise TimeoutError("the server did not answer")
        run = fly_nav_agent_on_mock(self.nav, self.mission, "llm", gone, places=self.places)
        self.assertTrue(run.met, run.why)
        chosen = self.choices(run)
        self.assertEqual({e["kind"] for e in chosen}, {"fallback"})
        self.assertTrue(all("no reply" in e["problems"][0] and e["replies"] == [] for e in chosen))
        self.assertEqual(run.path, self.rule.path)

    def test_a_choice_the_guardian_refuses_comes_back_and_the_agent_chooses_again(self):
        # (245, 0) is on the map and can be routed to, and is 25 m outside the fence: the guardian's to refuse.
        run, ask = self.fly([go([245, 0], 5.0, "FAR"), go("P11"), go("P09"), go("P06")])
        self.assertTrue(run.met, run.why)
        (refusal,) = run.guardian["interventions"]
        self.assertEqual((refusal["outcome"], refusal["checks"]), (g.REJECT, ["geofence"]))
        first, second = self.choices(run)[:2]
        self.assertEqual((first["at"], first["problems"]), (second["at"], []))        # asked again at the same instant
        now = second["context"]["now"]
        self.assertEqual(now["events"][-1], "guard_rejected")
        self.assertEqual(now["refused"]["what"], "reach [245, 0]")
        self.assertIn("outside the geofence", now["refused"]["why"][0])
        self.assertEqual(now["last_choice"]["result"], "refused by the guardian")
        self.assertEqual(second["parameters"]["target"], "P11")
        self.assertEqual(list(run.book["refused"]), ["[245, 0]"])              # in the book, with the reason
        self.assertIn("outside the geofence", run.book["refused"]["[245, 0]"])
        self.assertEqual([s for s, _ in run.skills].count("FOLLOW_WAYPOINTS"), 5)    # the refused one never flew (home: two)
        self.assertEqual(run.reached, ("P02", "P11", "P09", "P06"))

    def test_the_model_is_only_asked_with_no_skill_flying_and_every_ask_is_timed(self):
        def slow(request):
            time.sleep(0.02)
            return request["meta"]["rule_reply"]
        run = fly_nav_agent_on_mock(self.nav, self.mission, "llm", slow, places=self.places)
        self.assertTrue(run.met, run.why)
        chosen = self.choices(run)
        self.assertEqual(len(chosen), 5)
        for e in chosen:
            self.assertIsNone(e["context"]["you"]["skill_flying"], e["at"])
            self.assertEqual(len(e["latency_s"]), 1)
            self.assertGreaterEqual(e["latency_s"][0], 0.02)
        self.assertEqual([e["asked_while"] for e in chosen], ["airborne, no skill flying"] * 4 + ["on the ground"])
        self.assertEqual(run.decisions["asks"], 5)
        self.assertGreaterEqual(run.decisions["latency_s"]["total"], 0.1)
        waiting = [e for e in run.decisions["log"] if e["kind"] == "procedural" and e["decision"]["kind"] == "continue"]
        self.assertGreater(len(waiting), 0)                                    # while it flew, nobody was asked
        self.assertEqual(run.path, self.rule.path)                             # the mock's clock does not wait for it

    def test_a_plan_is_kept_in_the_models_memory_and_binds_nothing(self):
        def reply(target, plan):
            data = json.loads(go(target))
            data["plan"] = plan
            return json.dumps(data)
        run, ask = self.fly([reply("P11", ["P11", "P09", "P06"]), reply("P06", ["P09", "P06"])])    # says P09, flies P06
        self.assertTrue(run.met, run.why)
        chosen = self.choices(run)
        self.assertEqual([e["plan"] for e in chosen[:2]], [["P11", "P09", "P06"], ["P09", "P06"]])
        self.assertEqual(run.reached[:3], ("P02", "P11", "P06"))                # the tool is what flew
        told = json.loads(ask.requests[1]["messages"][1]["content"])["memory"]
        self.assertEqual(told[0]["plan"], ["P11", "P09", "P06"])                # its own plan, back in front of it

    def test_replies_are_read_strictly(self):
        good = reply_for("hold", {"duration_s": 5})
        self.assertEqual(parse_reply(good), ("hold", {"duration_s": 5}, []))
        self.assertEqual(set(json.loads(good)), set(TOP))
        data = json.loads(good)
        for change, why in ((dict(extra=1), "unknown key"), (dict(confidence=2), "confidence"),
                            (dict(confidence=True), "confidence"), (dict(parameters=[1]), "parameters"),
                            (dict(situation_assessment={}), "situation_assessment"), (dict(reason_code=5), "reason_code"),
                            (dict(plan="P01"), "plan must be"), (dict(plan=[1]), "plan must be")):
            self.assertIn(why, " ".join(parse_reply(json.dumps(dict(data, **change)))[2]), change)
        self.assertEqual(parse_reply(None)[0], None)
        schema = reply_schema()
        self.assertEqual((schema["required"], schema["properties"]["selected_tool"]["enum"]), (list(TOP), list(TOOLS)))
        self.assertEqual(set(PARAMS), set(PATROL_TOOLS) | {"wait_for", "follow"})     # wait_for: only with --wait-tool; follow: only in a pursuit


class Server:
    """A stand-in for an Ollama server: reads the context as a model would, and goes to the LAST place remaining.

    Not the rule's choice (nearest first), so a flight through it shows the reply was the server's own.
    """

    def __init__(self):
        self.calls, self.warmed, self.warm_options = [], 0, None

    def chat(self, model, messages, format=None, options=None):
        if format is None:                        # the warm-up question: no schema, nothing chosen
            self.warmed, self.warm_options = self.warmed + 1, options
            return {"message": {"content": "ready"}, "prompt_eval_count": 5, "eval_count": 1}
        self.calls.append({"model": model, "messages": messages, "format": format, "options": options})
        context = json.loads(messages[1]["content"])
        if "finish_mission" in context["tools_now"]:
            tool, params = "finish_mission", {"report": "all four, then home"}
        elif context["remaining"]:
            tool, params = "go_to", {"target": context["remaining"][-1], "speed_mps": 8.0}
        else:
            tool, params = "return_home", {"speed_mps": 8.0}
        return {"message": {"content": reply_for(tool, params, "SERVER")}, "prompt_eval_count": 900, "eval_count": 60}


class RealModelPathTests(Town):
    CONFIG = SimpleNamespace(model="made-up:1b", digest="abc", options={"temperature": 0, "seed": 0}, timeout_s=5.0,
                             as_json=lambda: {"model": "made-up:1b", "digest": "abc"})

    def test_the_ask_sends_the_navigation_schema_and_hands_back_the_tokens(self):
        server = Server()
        ask = NavOllamaAsk(self.CONFIG, "http://stand-in", client=server)
        run = fly_nav_agent_on_mock(self.nav, self.mission, "llm", ask, places=self.places)
        self.assertTrue(run.met, run.why)
        self.assertEqual(run.reached, ("P02", "P09", "P11", "P06"))            # the server's order, not the rule's
        self.assertEqual((ask.calls, len(server.calls)), (5, 5))
        for call in server.calls:
            self.assertEqual((call["model"], call["format"], call["options"]),
                             ("made-up:1b", reply_schema(), {"temperature": 0, "seed": 0}))
            self.assertEqual([m["role"] for m in call["messages"]], ["system", "user"])
        chosen = self.choices(run)
        self.assertEqual([e["tokens"] for e in chosen], [960] * 5)
        self.assertEqual({e["reason_code"] for e in chosen}, {"SERVER"})
        quiet = NavOllamaAsk(self.CONFIG, "http://stand-in", client=SimpleNamespace(chat=lambda **k: {
            "message": {"content": "x"}, "prompt_eval_count": None, "eval_count": None}))
        request = {"messages": []}
        self.assertEqual((quiet(request), request), ("x", {"messages": []}))   # nothing counted, nothing claimed

    def run_script(self, argv, before=(), after=()):
        """`scripts/nav_agent.py` with the server stood in for: its check, its ask, its files."""
        answers, server = [list(before), list(after)], Server()
        keep = (script.preflight, script.NavOllamaAsk, script.load_llm)
        script.preflight = lambda config, endpoint: answers.pop(0)
        script.NavOllamaAsk = lambda config, endpoint: NavOllamaAsk(config, endpoint, client=server)
        script.load_llm = lambda name="default": self.CONFIG
        out = io.StringIO()
        try:
            with redirect_stdout(out):
                code = script.main(argv)
        finally:
            script.preflight, script.NavOllamaAsk, script.load_llm = keep
        return code, out.getvalue(), server

    def test_the_script_flies_the_real_models_path_and_records_it(self):
        with tempfile.TemporaryDirectory() as out_dir:
            code, said, server = self.run_script(["--policy", "ollama", "--ollama-host", "http://stand-in",
                                                  "--out", out_dir, "--block", "t"])
            self.assertEqual(code, 0, said)
            self.assertIn("asking made-up:1b at http://stand-in", said)
            self.assertIn("**Mission: MET**", said)
            self.assertIn("The model was asked 6 times", said)
            self.assertIn("With the drone hovering through every ask the mission would have taken", said)
            self.assertIn("5760 tokens", said)
            self.assertNotIn("was not the pinned model", said)
            names = sorted(os.listdir(out_dir))
            self.assertEqual([n.rsplit(".", 1)[1] for n in names], ["jsonl", "md"])
            with open(os.path.join(out_dir, names[0]), encoding="utf-8") as handle:
                record = json.loads(handle.read())
        self.assertEqual((record["sim"], record["ask"], record["met"]), ("mock", "ollama", True))
        self.assertEqual(record["llm"], {"model": {"model": "made-up:1b", "digest": "abc"}, "endpoint": "http://stand-in",
                                         "preflight_after": []})
        self.assertEqual(record["thinking"]["asks"], 6)
        self.assertEqual(record["book"]["visited"], ["P13", "P12", "P05", "P01"])     # the committed mission, the server's order
        self.assertEqual(len(server.calls), 6)
        self.assertEqual(record["decisions"]["decisions"]["llm"], 6)

    def test_a_server_that_is_not_the_pinned_models_is_not_asked(self):
        with tempfile.TemporaryDirectory() as out_dir:
            code, said, server = self.run_script(["--policy", "ollama", "--ollama-host", "http://stand-in", "--out", out_dir],
                                                 before=["http://stand-in does not serve made-up:1b"])
            self.assertEqual((code, server.calls, os.listdir(out_dir)), (2, [], []))
            self.assertIn("NOT RUN: http://stand-in does not serve made-up:1b", said)
            code, said, _ = self.run_script(["--policy", "ollama", "--ollama-host", "http://stand-in", "--out", out_dir],
                                            after=["the model changed under the name"])
            self.assertIn("**The server was not the pinned model's at the end:** the model changed under the name", said)
        for argv in (["--policy", "ollama"], ["--policy", "echo", "--ollama-host", "http://x"]):
            with self.assertRaises(SystemExit), redirect_stdout(io.StringIO()):
                import contextlib
                with contextlib.redirect_stderr(io.StringIO()):
                    script.main(argv)

    def test_a_server_that_does_not_answer_is_said_plainly(self):
        def down(config, endpoint):
            raise ConnectionError("nothing listening")
        keep = script.preflight
        script.preflight = down
        out = io.StringIO()
        try:
            with redirect_stdout(out):
                code = script.main(["--policy", "ollama", "--ollama-host", "http://127.0.0.1:9"])
        finally:
            script.preflight = keep
        self.assertEqual(code, 2)
        self.assertIn("NOT RUN: no Ollama server answered at http://127.0.0.1:9", out.getvalue())

    def test_the_time_spent_asking_is_counted_from_the_log(self):
        run = SimpleNamespace(decisions={"log": [{"latency_s": [3.0, 1.0]}, {"latency_s": [2.0]}, {"kind": "procedural"},
                                                 {"latency_s": [10.0]}]})
        self.assertEqual(script.thinking(run), {"asks": 4, "total_s": 16.0, "median_s": 2.5, "max_s": 10.0})
        self.assertEqual(script.thinking(SimpleNamespace(decisions={"log": []}))["asks"], 0)
        self.assertEqual(script.thinking(self.rule)["asks"], 0)                # the rule asks nobody


class LiveTests(Town):
    """The live path: the same loop with a simulator outside it. The mock world on the real clock stands in."""

    def test_the_model_is_loaded_by_one_small_question_that_is_not_a_choice(self):
        server = Server()
        ask = NavOllamaAsk(RealModelPathTests.CONFIG, "http://stand-in", client=server)
        ask.warm_up()
        self.assertEqual((server.warmed, server.calls, ask.calls), (1, [], 0))
        self.assertEqual(server.warm_options, {"temperature": 0, "seed": 0, "num_predict": 8})

    def test_the_polled_collision_record_is_read_as_the_route_flights_read_it(self):
        ground = {"drone": "Drone1", "object": "Road_1", "kind": "ground", "first_at_s": 2.2, "last_at_s": 2.2, "events": 1}
        camera = {**ground, "object": "ExternalCamera", "kind": "camera"}
        judged, polling = polled_contacts({"measured": True, "samples": 100, "sample_errors": 0, "interval_s": 0.1,
                                           "collisions_polled": [ground, camera]})
        self.assertEqual(([c["object"] for c in judged], judged[0]["at_s"]), (["Road_1"], 2.2))
        self.assertEqual((polling["usable"], polling["camera"]), (True, [camera]))
        for watched in ({"measured": True, "samples": 0}, {"measured": False, "samples": 9},
                        {"measured": True, "samples": 90, "sample_errors": 10}):
            self.assertFalse(polled_contacts(watched)[1]["usable"], watched)

    def test_the_echo_is_not_flown_live_and_a_live_flight_keeps_the_rules_of_the_mock(self):
        import contextlib
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            script.main(["--sim", "airsim", "--policy", "echo"])
        world = MockWorld(declared=("Drone1",), clock=RealClock())
        for policy, ask in (("llm", None), ("rule", echo_ask), ("other", None)):
            with self.subTest(policy=policy), self.assertRaises(ValueError):
                fly_nav_agent_live(self.nav, self.mission, MockVehicleAdapter(world), lambda: MockVehicleAdapter(world),
                                   RealClock(), policy, ask, places=self.places)

    @unittest.skipUnless(os.environ.get("AUV_SLOW_TESTS"), "real time: set AUV_SLOW_TESTS=1 (about 4 minutes)")
    def test_the_live_path_whole_in_real_time(self):
        clock = RealClock()
        world = MockWorld(declared=("Drone1",), clock=clock, obstacle_at=self.nav.hit)
        server = Server()
        ask = NavOllamaAsk(RealModelPathTests.CONFIG, "http://stand-in", client=server)
        run = fly_nav_agent_live(self.nav, self.mission, MockVehicleAdapter(world), lambda: MockVehicleAdapter(world),
                                 clock, "llm", ask, places=self.places)
        self.assertTrue(run.met, run.why)
        self.assertEqual(sorted(run.reached), sorted(TARGETS))
        self.assertEqual(run.skills[0][0], "TAKE_OFF")
        self.assertEqual(run.skills[-1], ("LAND", "success"))
        self.assertTrue(run.live["collision_polling"]["usable"])
        self.assertEqual(run.guardian["interventions"], [])
        self.assertIn("live", run.as_json())


class PatrolTests(Town):
    """A patrol: the places again and again for a set time, on a battery that charges only on the pad."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.patrol = NavMission("made_up_patrol", "Patrol P02, P06, P09 and P11 for ten minutes; charge at home.", TARGETS,
                                deadline_s=1800.0, kind="patrol", patrol_s=900.0, hover_drain_per_s=0.1,
                                move_drain_per_m=0.01, reserve=20.0, charge_per_s=1.0)
        cls.seen = []
        cls.flown = fly_nav_agent_on_mock(cls.nav, cls.patrol, "rule", places=cls.places, on_decision=cls.seen.append)

    def test_the_rule_patrols_for_the_whole_time_and_charges_when_it_must(self):
        run, book = self.flown, self.flown.book
        self.assertTrue(run.met, run.why)
        self.assertGreaterEqual(run.book["elapsed_s"], 900.0)
        self.assertTrue(all(n >= 2 for n in book["visits"].values()), book["visits"])
        self.assertEqual(sum(book["visits"].values()), len(book["visited"]))
        self.assertGreaterEqual(book["battery"]["charges"], 1)
        self.assertGreaterEqual(book["battery"]["lowest"], 20.0)
        self.assertGreater([s for s, _ in run.skills].count("TAKE_OFF"), 1)       # it went up again after charging
        self.assertEqual(run.skills[-1], ("LAND", "success"))
        self.assertEqual(run.guardian["interventions"], [])
        self.assertEqual(self.seen, run.decisions["log"])                        # every choice, handed over as made
        tools = [e["tool"] for e in self.seen if e.get("tool")]
        self.assertIn("charge", tools)
        self.assertIn("take_off", tools)

    def test_the_echo_flies_the_rules_patrol(self):
        run = fly_nav_agent_on_mock(self.nav, self.patrol, "llm", echo_ask, places=self.places)
        self.assertTrue(run.met, run.why)
        self.assertEqual((run.skills, run.book["visited"]), (self.flown.skills, self.flown.book["visited"]))
        asked = self.choices(run)
        self.assertTrue(all(e["kind"] == "llm" for e in asked))
        context = next(e["context"] for e in asked if e["context"]["you"]["airborne"])
        self.assertEqual(sorted(context["patrol"]["places"]), sorted(TARGETS))
        self.assertEqual(context["patrol"]["battery"]["charge_percent_per_s_landed_on_the_pad"], 1.0)
        routes = context["routes"]
        self.assertTrue(all("battery_percent" in r for r in routes["from_here_to"].values() if "route_m" in r))
        self.assertTrue(all("battery_percent" in r for r in routes["between"].values() if r["reachable"]))
        ground = next(e["context"] for e in asked if "charge" in e["context"]["tools_now"])
        self.assertEqual(ground["tools_now"], ["charge", "take_off"])     # not over yet: no finish (S2b)
        # Two clocks, named for what they are (S2: the model read the deadline's "time left" as the patrol's)
        self.assertNotIn("time_left_s", context["mission"])
        self.assertGreater(context["mission"]["must_be_landed_within_s"], context["patrol"]["patrol_time_left_s"])
        self.assertNotIn("patrol_over", context["patrol"])
        last = asked[-1]["context"]
        self.assertEqual((last["patrol"]["patrol_time_left_s"], last["patrol"].get("patrol_over")), (0, True))

    def test_a_visit_mission_is_told_nothing_of_patrols(self):
        entry = self.choices(fly_nav_agent_on_mock(self.nav, self.mission, "llm", echo_ask, places=self.places))[0]
        self.assertNotIn("patrol", entry["context"])
        self.assertIn("time_left_s", entry["context"]["mission"])               # one clock: its name unchanged
        self.assertNotIn("charge", SYSTEM)
        self.assertNotIn("charge", reply_schema()["properties"]["selected_tool"]["enum"])
        self.assertIn("charge", PATROL_SYSTEM)
        self.assertIn("take_off", reply_schema(PATROL_TOOLS)["properties"]["selected_tool"]["enum"])
        core = NavCore(self.nav, self.mission, self.places)
        self.assertEqual(core.check("charge", {"duration_s": 60}, SimpleNamespace(self_=None)), ["'charge' is not a tool"])

    def test_the_model_charges_for_as_long_as_it_says_and_takes_off_when_it_says(self):
        def ask(request):
            context = json.loads(request["messages"][1]["content"])
            if "charge" not in context["tools_now"]:
                return request["meta"]["rule_reply"]
            if context["you"]["battery_percent"] < 70.0:
                return reply_for("charge", {"duration_s": 120.0}, "MINE")
            return reply_for("take_off", {}, "MINE")
        run = fly_nav_agent_on_mock(self.nav, self.patrol, "llm", ask, places=self.places)
        self.assertTrue(run.met, run.why)
        mine = [e for e in self.choices(run) if e.get("reason_code") == "MINE"]
        self.assertEqual({e["tool"] for e in mine}, {"charge", "take_off"})
        charge = next(i for i, e in enumerate(run.decisions["log"]) if e.get("tool") == "charge")
        after = next(e for e in run.decisions["log"][charge + 1:] if e["kind"] != "procedural")
        self.assertGreaterEqual(after["at"] - run.decisions["log"][charge]["at"], 120.0)      # not asked again before
        self.assertEqual(after["context"]["now"]["last_choice"]["result"], "charged")

    def test_the_ground_tools_are_checked(self):
        core = NavCore(self.nav, self.patrol, self.places)
        core.stage = "landed"
        me = SimpleNamespace(airborne=False, x=0.0, y=0.0, home=(0.0, 0.0), altitude_m=0.0, battery=50.0, updated_at=0.0)
        belief = SimpleNamespace(self_=me)
        self.assertEqual(core.available(belief), ["charge", "take_off"])  # patrol time left: no finish (S2b)
        self.assertIn("cannot be used", core.check("finish_mission", {"report": "done"}, belief)[0])
        self.assertEqual(core.check("charge", {"duration_s": 60}, belief), [])
        self.assertIn("10 to 300", core.check("charge", {"duration_s": 5}, belief)[0])
        self.assertIn("10 to 300", core.check("charge", {"duration_s": 900}, belief)[0])
        self.assertEqual(core.check("take_off", {}, belief), [])
        me.x = 40.0                                                    # landed, but not on its pad
        self.assertEqual(core.available(belief), ["finish_mission"])
        me.x, me.airborne = 0.0, True
        self.assertIn("cannot be used in the air", core.check("charge", {"duration_s": 60}, belief)[0])
        core.end_early("told to")
        me.airborne = False
        self.assertEqual((core.available(belief), core.remaining()), (["finish_mission"], []))

    def test_an_arrival_counts_once_however_long_the_drone_stays(self):
        core = NavCore(self.nav, self.patrol, self.places)
        core.started_at, core.now = 0.0, 100.0
        core._visit("P06")
        core.now = 130.0
        core._visit("P06")                                             # a hold ended over it: the same visit
        self.assertEqual((core.visits, core.last_visit), ({"P06": 1}, {"P06": 100.0}))
        core._at, core.now = None, 400.0                               # it left, and came back
        core._visit("P06")
        self.assertEqual((core.visits["P06"], core.longest_gap["P06"]), (2, 300.0))
        core.now = 500.0
        self.assertEqual(core.gaps()["P06"], 300.0)
        self.assertEqual(core.gaps()["P09"], 500.0)                    # never visited: the whole time so far

    def test_a_model_that_goes_silent_ends_the_patrol_and_the_rule_brings_it_home(self):
        calls = []

        def gone(request):
            calls.append(1)
            raise ConnectionError("the tunnel is down")
        run = fly_nav_agent_on_mock(self.nav, self.patrol, "llm", gone, places=self.places)
        self.assertEqual(len(calls), SILENT_N)                         # then nobody is asked
        self.assertFalse(run.met)
        self.assertIn("ended early: the model gave no reply 3 times in a row", run.why)
        self.assertEqual(run.skills[-1], ("LAND", "success"))
        self.assertTrue(run.finished)
        self.assertLess(run.duration_s, 300.0)
        later = [e for e in self.choices(run) if e["problems"] and e["problems"][0].startswith("not asked")]
        self.assertTrue(later)
        self.assertTrue(all(e["kind"] == "fallback" and not e["latency_s"] for e in later))

    def test_the_battery_drains_in_the_air_and_charges_only_on_the_pad(self):
        state = SimpleNamespace(t=0.0, x=0.0, y=0.0, altitude_m=0.0, airborne=False)
        battery = RechargingBattery(SimpleNamespace(own_state=lambda: state), self.patrol)

        def at(t, x, altitude, airborne):
            state.t, state.x, state.altitude_m, state.airborne = t, x, altitude, airborne
            return round(battery.read(), 3)
        self.assertEqual(at(0.0, 0.0, 0.0, False), 100.0)
        self.assertEqual(at(10.0, 0.0, 0.0, False), 100.0)             # full: nothing to charge
        self.assertEqual(at(20.0, 0.0, 10.0, True), 100.0 - 0.1 * 10 - 0.01 * 10)
        self.assertEqual(at(120.0, 100.0, 10.0, True), 98.9 - 0.1 * 100 - 0.01 * 100)
        self.assertEqual(at(130.0, 100.0, 0.0, False), 87.9)           # landed away from the pad: no charge, no drain
        self.assertEqual(at(140.0, 100.0, 0.0, False), 87.9)
        self.assertEqual(at(150.0, 0.0, 0.0, False), 97.9)             # on the pad: 1 % a second
        self.assertEqual(at(160.0, 0.0, 0.0, False), 100.0)            # and no further than full
        self.assertEqual((battery.charges, battery.lowest, battery.as_json()["charged_s"]), (1, 87.9, 12.1))
        self.assertEqual(leg_cost(self.patrol, 100.0, 20.0), 3.0)

    def test_a_patrol_is_read_strictly_and_judged_on_its_time_and_its_battery(self):
        base = {"name": "p", "text": "patrol", "targets": ["P01"], "speeds_mps": [5.0], "speed_mps": 5.0,
                "deadline_s": 900.0, "place_spacing_m": 60.0}
        cells = {"hover_drain_per_s": 0.03, "move_drain_per_m": 0.004, "reserve": 20.0, "charge_per_s": 0.5}
        m = parse_mission({"mission": {**base, "kind": "patrol", "patrol_s": 600.0}, "battery": cells})
        self.assertEqual((m.kind, m.patrol_s, m.charge_per_s, m.reserve), ("patrol", 600.0, 0.5, 20.0))
        plain = parse_mission({"mission": base})
        self.assertEqual((plain.kind, plain.patrol_s, plain.hover_drain_per_s, plain.charge_per_s), ("visit", 0.0, 0.01, 0.0))
        for bad, why in (({"mission": {**base, "kind": "patrol"}}, "patrol_s"),
                         ({"mission": {**base, "kind": "patrol", "patrol_s": 900.0}}, "under the deadline"),
                         ({"mission": {**base, "kind": "loiter"}}, "one of"),
                         ({"mission": {**base, "patrol_s": 60.0}}, "for a patrol"),
                         ({"mission": base, "battery": {"reserve": 20.0}}, "missing hover_drain_per_s"),
                         ({"mission": base, "battery": {**cells, "volts": 12}}, "unknown key volts"),
                         ({"mission": base, "battery": {**cells, "reserve": "low"}}, "not a number"),
                         ({"mission": base, "battery": {**cells, "charge_per_s": -1.0}}, "cannot be negative")):
            with self.subTest(why=why), self.assertRaisesRegex(ValueError, why):
                parse_mission(bad)
        for name in ("patrol_4h", "patrol_30min"):
            loaded = load_mission(os.path.join(ROOT, "agentic_nav", "missions", name + ".toml"))
            self.assertEqual((loaded.kind, len(loaded.targets), loaded.charge_per_s), ("patrol", 8, 0.5))
            self.assertEqual(town_scenario(self.nav, loaded).battery.hover_drain_per_s, 0.03)
        run, home = self.flown, (0.0, 0.0)
        args = (self.patrol, self.places, list(run.path), False, home, [], True, self.nav.cfg.floor_altitude_m)
        self.assertTrue(judge(*args, run.book)[0])
        self.assertIn("ended after 300 s of a 900 s patrol", judge(*args, {**run.book, "elapsed_s": 300.0})[1])
        low = {**run.book, "battery": {**run.book["battery"], "lowest": 12.0}}
        self.assertIn("the battery fell to 12.0 %, under its 20 % reserve", judge(*args, low)[1])
        self.assertIn("ended early: told to", judge(*args, {**run.book, "ended": "told to"})[1])

    def test_the_script_writes_each_choice_as_it_is_made(self):
        keep = script.load_mission
        script.load_mission = lambda path: self.patrol
        out = io.StringIO()
        try:
            with tempfile.TemporaryDirectory() as out_dir:
                with redirect_stdout(out):
                    code = script.main(["--policy", "rule", "--out", out_dir, "--block", "t",
                                        "--mission", os.path.join(ROOT, "agentic_nav", "missions", "patrol_30min.toml")])
                names = sorted(os.listdir(out_dir))
                with open(os.path.join(out_dir, next(n for n in names if n.endswith(".progress.jsonl"))),
                          encoding="utf-8") as handle:
                    rows = [json.loads(line) for line in handle]
                with open(os.path.join(out_dir, next(n for n in names if n.endswith("-t.jsonl"))), encoding="utf-8") as handle:
                    record = json.loads(handle.read())
        finally:
            script.load_mission = keep
        self.assertEqual(code, 0, out.getvalue()[-1500:])
        self.assertEqual(len(names), 3)
        self.assertEqual(rows, record["decisions"]["log"])
        self.assertIn("## The patrol", out.getvalue())
        self.assertIn("Battery: lowest", out.getvalue())
        self.assertRegex(out.getvalue(), r"\[ +\d+ s\] rule +charge")


class HomeRouteTests(Town):
    def test_the_way_home_is_over_the_pad_then_straight_down(self):
        """Freeze v19: the model's (and the rule's) return_home flies as the guardian's own way home now does."""
        core = NavCore(self.nav, self.mission, self.places)
        me = SimpleNamespace(x=200.0, y=100.0, altitude_m=28.0, airborne=True, home=(0.0, 0.0))
        route = core._route(me, (0.0, 0.0, self.nav.cfg.floor_altitude_m), 5.0)
        self.assertEqual(route, self.nav.home_route((200.0, 100.0, 28.0), (0.0, 0.0), 28.0, 5.0))
        self.assertEqual(route[-2:], [(0.0, 0.0, 28.0), (0.0, 0.0, 5.0)])
        place = self.places[TARGETS[0]]                                    # anywhere else: as before
        self.assertEqual(core._route(me, place.point, 5.0)[-1], place.point)


class ThinTests(Town):
    """Waypoints too close together to stop between are dropped, where the route stays clear (2026-11-15)."""

    ROUTE = [(0.0, 0.0, 5.0), (20.0, 0.0, 10.0), (22.0, 1.0, 10.0), (60.0, 1.0, 10.0), (62.0, 3.0, 8.0), (62.0, 3.0, 5.0)]

    @staticmethod
    def stub(refuse=()):
        calls = []

        def problems(track, speed):
            calls.append((list(track), speed))
            return ["in the way"] if any(p in refuse and p not in track for p in ThinTests.ROUTE) else []
        return SimpleNamespace(problems=problems, calls=calls)

    def test_a_close_waypoint_is_dropped_and_the_ends_are_kept(self):
        nav = self.stub()
        out = thin(nav, self.ROUTE, 5.0)
        self.assertEqual((out[0], out[-1]), (self.ROUTE[0], self.ROUTE[-1]))
        self.assertTrue(all(math.dist(a, b) >= MIN_STEP_M for a, b in zip(out[1:-1], out[2:-1])))
        self.assertLess(len(out), len(self.ROUTE))
        self.assertTrue(all(speed == 5.0 for _, speed in nav.calls))          # checked at the speed it is flown at

    def test_a_waypoint_the_route_is_not_clear_without_stays(self):
        out = thin(self.stub(refuse=tuple(self.ROUTE[1:-1])), self.ROUTE, 5.0)
        self.assertEqual(out, self.ROUTE)
        kept = self.ROUTE[4]                                    # the step down onto the goal: only that one is needed
        out = thin(self.stub(refuse=(kept,)), self.ROUTE, 5.0)
        self.assertIn(kept, out)
        self.assertLess(len(out), len(self.ROUTE))

    def test_nothing_short_nothing_changed_and_nothing_asked(self):
        nav, route = self.stub(), [(0.0, 0.0, 5.0), (30.0, 0.0, 10.0), (60.0, 0.0, 5.0)]
        self.assertEqual(thin(nav, route, 5.0), route)
        self.assertEqual(nav.calls, [])
        self.assertEqual(thin(nav, route[:2], 5.0), route[:2])

    def test_every_route_the_agent_flies_in_the_town_is_still_clear(self):
        core = NavCore(self.nav, self.mission, self.places)
        home = (0.0, 0.0, self.nav.cfg.floor_altitude_m)
        points = [home] + [self.places[t].point for t in TARGETS]
        for a in points:
            for b in points:
                if a == b:
                    continue
                me = SimpleNamespace(x=a[0], y=a[1], altitude_m=a[2])
                route = core._route(me, b, 5.0)
                self.assertEqual(self.nav.problems(route, 5.0), [])
                self.assertEqual(route[-1], tuple(float(v) for v in b))
                planned = self.nav.route(a, b, 5.0)
                self.assertLessEqual(len(route), len(planned))


class JudgeTests(Town):
    def judged(self, path, airborne=False, contacts=(), finished=True):
        return judge(self.mission, self.places, path, airborne, (0.0, 0.0), list(contacts), finished, 5.0)

    def test_a_flight_is_judged_from_the_path_flown(self):
        over = [(float(i), self.places[t].x, self.places[t].y, self.places[t].altitude_m) for i, t in enumerate(TARGETS)]
        home = [(9.0, 0.0, 0.0, 0.0)]
        self.assertEqual(self.judged(over + home)[::2], (True, TARGETS))
        back = [(float(i), x, y, a) for i, (_, x, y, a) in enumerate(reversed(over))]
        self.assertEqual(self.judged(back + home)[2], tuple(reversed(TARGETS)))          # in the order reached
        ok, why, reached = self.judged(over[:3] + home)
        self.assertEqual((ok, reached), (False, TARGETS[:3]))
        self.assertIn("not reached: P09", why)
        near = [(0.0, 60.0 + ARRIVED_M + 0.5, 60.0, 5.0)]                                # P06 missed by 3 m
        self.assertIn("P06", self.judged(over[:1] + near + over[2:] + home)[1])
        self.assertIn("P06", self.judged(over[:1] + [(0.0, 60.0, 60.0, 2.0)] + over[2:] + home)[1])    # under the floor
        self.assertIn("touched SM_Wall", self.judged(over + home, contacts=[{"object": "SM_Wall"}])[1])
        self.assertIn("still in the air", self.judged(over + home, airborne=True)[1])
        self.assertIn("40 m from its pad", self.judged(over + [(9.0, 40.0, 0.0, 0.0)])[1])
        self.assertIn("did not end the mission itself", self.judged(over + home, finished=False)[1])
        self.assertIn("nothing was flown", self.judged([])[1])


class CommittedMapTests(unittest.TestCase):
    def test_the_committed_mission_is_flown_on_the_committed_map(self):
        manifest = os.path.join(ROOT, "configs", "staticmap", "town10hd.toml")
        nav = StaticNav(parse_static_map(load_toml(manifest), manifest))
        mission = load_mission(MISSION_FILE)
        places = make_places(nav, mission.place_spacing_m)
        self.assertEqual(len(places), 15)
        self.assertEqual({t: places[t].point for t in mission.targets},
                         {"P01": (58.4, -180.0, 18.0), "P05": (121.6, -59.0, 5.0), "P12": (276.5, -69.5, 18.0),
                          "P13": (276.9, -228.2, 18.0)})
        run = fly_nav_agent_on_mock(nav, mission, "rule", places=places)
        self.assertTrue(run.met, run.why)
        self.assertEqual(run.reached, ("P05", "P01", "P12", "P13"))            # nearest first: not the shortest way round
        self.assertEqual(round(run.distance_m), 1095)                          # 1,088 before v19: home over the pad, then down
        self.assertEqual((run.contacts, run.guardian["interventions"]), ((), []))


if __name__ == "__main__":
    unittest.main()
