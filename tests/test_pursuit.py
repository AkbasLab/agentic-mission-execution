"""Live command (2026-12-11, agentic_nav/pursuit.py): the user picks a vehicle and gives orders while the team flies.

    python -m unittest tests.test_pursuit -v
"""

from __future__ import annotations

import json
import math
import os
import sys
import tempfile
import unittest
from agentic_nav.planner import NoRouteError
from types import SimpleNamespace

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))

import test_nav_agent as ta  # noqa: E402
from agentic_nav.car import CarBody, CarCore, car_system  # noqa: E402
from agentic_nav.nav_core import NavCore  # noqa: E402
from agentic_nav.nav_mission import NavMission, Order, load_mission  # noqa: E402
from agentic_nav.nav_policy import TEAM_COMMAND_SYSTEM, reply_for  # noqa: E402
from agentic_nav.nav_team_flight import MIN_APART_M, fly_nav_team_on_mock  # noqa: E402
from agentic_nav.pursuit import (  # noqa: E402
    PURSUIT_RULE, CommandInbox, Pursuit, apply_command, describe, follow_point, write_command)
from agentic_nav.roads import RoadGraph  # noqa: E402
from agentic_nav.team import TeamRadio  # noqa: E402
from agentic_uav.core.clock import SimClock  # noqa: E402

REPO = os.path.dirname(HERE)


class Clock:
    def __init__(self, t=0.0):
        self.t = t

    def __call__(self):
        return self.t


class DescribeTests(unittest.TestCase):
    def test_a_vehicle_is_described_by_its_colour_make_and_model(self):
        self.assertEqual(describe("vehicle.audi.tt", {"color": "17,37,103"}), "dark blue Audi Tt")
        self.assertEqual(describe("vehicle.tesla.model3", {"color": "250,250,250"}), "white Tesla Model3")
        self.assertEqual(describe("vehicle.carlamotors.firetruck"), "Carlamotors Firetruck")
        self.assertEqual(describe("walker.pedestrian.0001"), "person on foot")


class FollowPointTests(unittest.TestCase):
    STATE = (0.0, 100.0, 50.0, 0.0, 5.0)          # at (100, 50), heading +x, 5 m/s

    def test_each_side_is_the_vehicles_own(self):
        at = {side: follow_point(self.STATE, side, 10.0) for side in ("behind", "ahead", "left", "right", "over")}
        self.assertEqual(at["behind"], (90.0, 50.0))
        self.assertEqual(at["ahead"], (110.0, 50.0))
        self.assertEqual(at["left"], (100.0, 60.0))      # a quarter turn anticlockwise from its heading
        self.assertEqual(at["right"], (100.0, 40.0))
        self.assertEqual(at["over"], (100.0, 50.0))

    def test_it_is_aimed_where_the_vehicle_will_be_but_not_too_far_ahead(self):
        x, y = follow_point(self.STATE, "behind", 10.0, lead_s=4.0)
        self.assertAlmostEqual(x, 110.0)
        x, _ = follow_point(self.STATE, "over", 10.0, lead_s=100.0)       # looked ahead at most 12 s
        self.assertAlmostEqual(x, 160.0)
        turned = (0.0, 0.0, 0.0, 90.0, 0.0)                                  # heading +y
        bx, by = follow_point(turned, "behind", 10.0)
        self.assertAlmostEqual(bx, 0.0, places=6)
        self.assertAlmostEqual(by, -10.0)

    # 2026-12-14 (pursuit-19): in Escort the drones chose the same side 3 times in 4; each one's side shown as a fact
    def test_each_teammates_side_of_the_vehicle_is_the_side_follow_point_names(self):
        from agentic_nav.pursuit import side_of, teammates_with
        for side in ("behind", "ahead", "left", "right"):
            x, y = follow_point(self.STATE, side, 15.0)
            self.assertEqual(side_of(100.0, 50.0, 0.0, x, y), side)
        mates = {"Drone1": {"x": 100.0, "y": 70.0, "doing": "following T1 (left, 20 m)"},
                 "Car1": {"x": 85.0, "y": 50.0, "doing": "following T1 (behind, 15 m)"},
                 "Drone3": {"x": None, "y": None, "doing": "on its pad"}}
        got = teammates_with("T1", 100.0, 50.0, 0.0, mates)
        self.assertEqual(got["Drone1"], {"following_on_its": "left", "now_on_its": "left", "distance_m": 20.0})
        self.assertEqual(got["Car1"]["following_on_its"], "behind")
        self.assertNotIn("Drone3", got)
        self.assertIsNone(teammates_with("T2", 100.0, 50.0, 0.0, mates)["Drone1"]["following_on_its"])


class PursuitTests(unittest.TestCase):
    def setUp(self):
        self.clock = Clock(100.0)
        self.p = Pursuit(self.clock)
        self.p.t0 = 100.0

    def test_a_vehicle_is_picked_once_and_named_in_turn(self):
        self.assertEqual(self.p.pick(42, "red truck"), "T1")
        self.assertEqual(self.p.pick(42, "red truck"), "T1")
        self.assertEqual(self.p.pick(7, "blue car"), "T2")
        self.assertTrue(self.p.drop("T1"))
        self.assertFalse(self.p.drop("T1"))
        self.assertEqual(sorted(self.p.active()), ["T2"])
        self.assertEqual(self.p.pick(42, "red truck"), "T3")            # picked again after a drop: a new pursuit

    def test_eyes_on_within_sight_the_time_counted_and_a_camera_report_when_lost(self):
        qid = self.p.pick(42, "red truck")
        self.p.update(qid, 100.0, 0.0, 0.0, 0.0, 5.0)
        self.p.observe(100.0, {"Drone1": (80.0, 0.0, 30.0)})            # 80 m: not seen; the first report
        view = self.p.view("Drone1", (80.0, 0.0), 100.0)["vehicles"][qid]
        self.assertEqual(view["eyes_on_by"], [])
        self.assertEqual(view["last_report"]["x"], 0.0)
        self.assertTrue(view["never_seen_yet"])
        self.assertNotIn("x", view)
        for t in (101.0, 102.0, 103.0):                                    # within sight (60 m) across, at any height
            self.clock.t = t
            self.p.update(qid, t, (t - 100.0) * 5.0, 0.0, 0.0, 5.0)
            self.p.observe(t, {"Drone1": ((t - 100.0) * 5.0 + 15.0, 3.0, 38.0)})
        q = self.p.quarries[qid]
        self.assertEqual(q.first_seen, {"at": 1.0, "by": ["Drone1"]})
        self.assertAlmostEqual(q.eyes_on_s, 2.0)
        view = self.p.view("Drone1", (30.0, 3.0), 103.0)["vehicles"][qid]
        self.assertEqual((view["eyes_on_by"], view["x"], view["heading_deg"], view["speed_mps"], view["you_see_it"]),
                         (["Drone1"], 15.0, 0, 5.0, True))
        self.assertEqual(self.p.known(qid, 103.0)[1:3], (15.0, 0.0))
        reports = q.reports
        self.clock.t = 104.0
        self.p.observe(104.0, {"Drone1": (200.0, 0.0, 30.0)})               # lost: where it was last seen, first
        lost = self.p.view("Drone1", (200.0, 0.0), 104.0)["vehicles"][qid]["last_report"]
        self.assertEqual((lost["from"], lost["x"], lost["age_s"]), ("the team: last seen by Drone1", 15.0, 0))
        for t in (110.0, 118.9, 119.0):                                    # then the camera's, every 15 s
            self.clock.t = t
            self.p.observe(t, {"Drone1": (200.0, 0.0, 30.0)})
        self.assertEqual(q.reports, reports + 1)                          # where it was lost stood for one
        self.assertEqual(self.p.known(qid, 120.0), (120.0, 20.0, 0.0, 0.0, 5.0))   # carried on 1 s at 5 m/s
        self.assertEqual([e["event"] for e in self.p.events], ["picked", "first seen", "eyes on", "lost"])

    def test_a_lost_vehicle_is_told_with_its_heading_speed_and_where_it_would_be_now(self):
        qid = self.p.pick(42, "red truck")
        self.p.update(qid, 100.0, 0.0, 0.0, 90.0, 8.0)
        self.p.observe(100.0, {"Drone1": (0.0, -200.0, 30.0)})           # 200 m off: the camera's report
        row = self.p.view("Drone1", (0.0, -200.0), 110.0, (3.0, 5.0, 8.0))["vehicles"][qid]
        self.assertEqual((row["last_report"]["heading_deg"], row["last_report"]["speed_mps"]), (90, 8.0))
        self.assertEqual((row["now_if_straight_on"]["x"], row["now_if_straight_on"]["y"]), (0.0, 80.0))
        self.assertIsNone(row["reach"]["8_mps"]["catch_s"])                # from behind at its own speed: never
        self.assertIsNone(row["reach"]["3_mps"]["catch_s"])
        self.assertEqual(row["reach"]["it_reaches_ahead_100m_s"], 12)
        self.assertEqual(row["reach"]["8_mps"]["ahead_100m_s"], round(380 / 8))
        self.assertEqual(tuple(round(v, 6) for v in self.p.known(qid, 200.0)[1:3]), (0.0, 240.0))       # carried on at most 30 s
        self.assertNotIn("reach", self.p.view("Drone1", (0.0, -200.0), 110.0)["vehicles"][qid])

    def test_catching_a_vehicle_head_on_and_from_behind(self):
        from agentic_nav.pursuit import catch_s
        self.assertAlmostEqual(catch_s((0, 0), (100, 0), 180.0, 8.0, 5.0), 100 / 13)
        self.assertAlmostEqual(catch_s((0, 0), (100, 0), 0.0, 5.0, 8.0), 100 / 3)
        self.assertIsNone(catch_s((0, 0), (100, 0), 0.0, 8.0, 8.0))
        self.assertEqual(catch_s((0, 0), (0, 0), 0.0, 8.0, 5.0), 0.0)

    def test_follow_is_listed_with_the_drones_tools(self):
        from agentic_nav.nav_policy import TEAM_COMMAND_SYSTEM
        from agentic_nav.pursuit import PURSUIT_RULE, pursuit_system
        s = pursuit_system(TEAM_COMMAND_SYSTEM)
        tools = s[s.index("Tools:"):s.index("Rules:")]
        self.assertIn("  follow(target: ", tools)
        self.assertIn("  go_to(", tools)
        self.assertTrue(s.endswith(PURSUIT_RULE))

    def test_nothing_pursued_nothing_said(self):
        self.assertIsNone(self.p.view("Drone1", (0.0, 0.0), 100.0))

    def test_a_vehicle_that_left_the_town_is_no_longer_pursued(self):
        qid = self.p.pick(42, "red truck")
        self.p.lock_camera(qid)
        self.p.gone(qid)
        self.assertEqual((self.p.active(), self.p.camera), ({}, None))


class CommandTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "live", "command.jsonl")
        self.radio = TeamRadio(["Drone1", "Car1"], (Order(1.0, "orders will come"),))
        self.radio.t0 = 10.0
        self.pursuit = Pursuit(lambda: 50.0)

    def tearDown(self):
        self.tmp.cleanup()

    def test_only_what_was_written_after_the_flight_began_is_read_and_each_once(self):
        write_command({"kind": "order", "text": "old"}, self.path)
        inbox = CommandInbox(self.path, since=float("inf"))
        self.assertEqual(inbox.poll(), [])
        inbox = CommandInbox(self.path, since=0.0)
        self.assertEqual([e["text"] for e in inbox.poll()], ["old"])
        write_command({"kind": "order", "text": "new"}, self.path)
        with open(self.path, "a", encoding="utf-8") as handle:
            handle.write('{"kind": "order", "te')                        # still being written: left for the next look
        self.assertEqual([e["text"] for e in inbox.poll()], ["new"])
        with open(self.path, "a", encoding="utf-8") as handle:
            handle.write('xt": "whole", "time": 1e12}\n')
        self.assertEqual([e["text"] for e in inbox.poll()], ["whole"])
        self.assertEqual(inbox.poll(), [])

    def test_an_order_reaches_every_vehicle_as_it_was_written(self):
        done = apply_command({"kind": "order", "text": "  Show of force:\n opposite directions. "}, self.pursuit,
                             self.radio, 50.0, Order)
        self.assertEqual(done, {"order": "Show of force: opposite directions.", "at_s": 40.0})
        for v in ("Drone1", "Car1"):
            heard = [o.text for o in self.radio.link(v).orders_due(50.0)]
            self.assertEqual(heard, ["orders will come", "Show of force: opposite directions."])
        self.assertEqual(apply_command({"kind": "order", "text": " "}, self.pursuit, self.radio, 50.0, Order),
                         {"ignored": "an order needs words"})

    def test_a_pick_names_the_vehicle_tells_the_team_and_locks_the_camera(self):
        done = apply_command({"kind": "pursue", "actor": 42, "looks_like": "red Carlamotors Firetruck"}, self.pursuit,
                             self.radio, 50.0, Order)
        self.assertEqual(done["pursue"], "T1")
        self.assertIn("Pursue the red Carlamotors Firetruck: it is T1", self.radio.orders[-1].text)
        self.assertEqual(self.pursuit.camera, "T1")
        self.assertEqual(apply_command({"kind": "camera", "target": "off"}, self.pursuit, self.radio, 51.0, Order),
                         {"camera": None})
        self.assertEqual(apply_command({"kind": "drop", "target": "T1"}, self.pursuit, self.radio, 52.0, Order)["drop"],
                         "T1")
        self.assertEqual(self.radio.orders[-1].text, "Stop pursuing T1.")
        self.assertIn("ignored", apply_command({"kind": "launch"}, self.pursuit, self.radio, 53.0, Order))


class CommandMissionTests(unittest.TestCase):
    def test_the_command_mission_loads_and_is_asked_as_a_command_mission(self):
        m = load_mission(os.path.join(REPO, "agentic_nav", "missions", "team_command.toml"))
        self.assertEqual((m.kind, len(m.orders), m.orders[0].at_s), ("patrol", 1, 1.0))
        self.assertIn("follow(target", PURSUIT_RULE)
        self.assertIn("COMMAND gives the team its objectives", TEAM_COMMAND_SYSTEM)


COMMAND_PATROL = NavMission(
    "made_up_command", "Patrol P02, P06, P09 and P11 together until Command gives you other orders.", ta.TARGETS,
    speed_mps=8.0, deadline_s=1500.0, kind="patrol", patrol_s=400.0, hover_drain_per_s=0.05,
    move_drain_per_m=0.005, reserve=20.0, charge_per_s=1.0, orders=(Order(1.0, "Orders will come while you fly."),))


class BookTests(ta.Town):
    """The drone's and the car's book: follow is offered, checked and flown only with something pursued."""

    def setUp(self):
        self.clock = Clock(0.0)
        self.pursuit = Pursuit(self.clock)
        self.pursuit.t0 = 0.0

    def belief(self, x=0.0, y=0.0, alt=28.0, airborne=True, t=10.0):
        return SimpleNamespace(self_=SimpleNamespace(x=x, y=y, altitude_m=alt, airborne=airborne, updated_at=t,
                                                     home=(0.0, 0.0), battery=90.0, current_skill=None,
                                                     vehicle_id="Drone1"))

    def test_a_drone_is_offered_follow_only_while_something_is_pursued(self):
        core = NavCore(self.nav, COMMAND_PATROL, self.places)
        self.assertNotIn("follow", core.available(self.belief()))
        core.join_pursuit(self.pursuit)
        self.assertNotIn("follow", core.available(self.belief()))
        qid = self.pursuit.pick(42, "red truck")
        self.assertIn("follow", core.available(self.belief()))
        self.assertIn("follow", core.tools)
        follow = {"target": qid, "speed_mps": 8.0, "side": "behind", "distance_m": 12.0, "max_s": 30.0}
        self.assertIn("not a vehicle being pursued that the team knows", core.check("follow", follow, self.belief())[0])
        self.pursuit.update(qid, 10.0, 60.0, 0.0, 0.0, 3.0)
        self.pursuit.observe(10.0, {})                                   # not seen: the camera's report
        self.assertEqual(core.check("follow", follow, self.belief()), [])
        self.assertIn("side must be one of", core.check("follow", {**follow, "side": "under"}, self.belief())[0])
        self.assertIn("distance_m must be 8 to 40", core.check("follow", {**follow, "distance_m": 2}, self.belief())[0])
        self.assertIn("max_s must be 5 to 60", core.check("follow", {**follow, "max_s": 600}, self.belief())[0])
        self.assertIn("cannot be used on the ground", core.check("follow", follow, self.belief(airborne=False, alt=0.0))[0])

    def test_over_a_vehicle_is_one_drones_place(self):
        # 2026-12-15 (pursuit-50): both drones followed T1 "over"; they met over it at 29 m and never landed
        core = NavCore(self.nav, COMMAND_PATROL, self.places)
        core.join_pursuit(self.pursuit)
        qid = self.pursuit.pick(42, "red truck")
        self.pursuit.update(qid, 10.0, 60.0, 0.0, 0.0, 3.0)
        self.pursuit.observe(10.0, {})
        board = {"Drone2": {"x": 55.0, "y": 0.0, "doing": f"following {qid} (over, 20 m)"}}
        core.team = SimpleNamespace(drone="Drone1", mates=lambda: board)
        over = {"target": qid, "speed_mps": 8.0, "side": "over", "distance_m": 20.0, "max_s": 30.0}
        problems = core.check("follow", over, self.belief())
        self.assertTrue(problems and "Drone2 is following" in problems[0] and "another side" in problems[0], problems)
        self.assertEqual(core.check("follow", {**over, "side": "behind"}, self.belief()), [])
        board["Drone2"]["x"] = -40.0                     # the teammate farther from it: this drone keeps "over"
        self.assertEqual(core.check("follow", over, self.belief()), [])

    def test_a_refused_follow_is_told_which_sides_are_clear(self):
        # 2026-12-12 (pursuit-4): "left at 20 m" refused four times, nothing said what was clear
        from agentic_nav.nav_policy import refusal_note
        core = NavCore(self.nav, COMMAND_PATROL, self.places)
        core.refusal_options = True
        core.join_pursuit(self.pursuit)
        qid = self.pursuit.pick(42, "red truck")
        self.pursuit.update(qid, 10.0, 60.0, 0.0, 0.0, 3.0)
        self.pursuit.observe(10.0, {})
        follow = {"target": qid, "speed_mps": 8.0, "side": "left", "distance_m": 20.0, "max_s": 30.0}
        refused = ["following T1 left at 20 m: (60, -20) is outside the mapped town, or beside something too tall"]
        calls = []
        real = core._check_follow

        def check(params, belief):
            calls.append((params["side"], params["distance_m"]))
            return refused if params["side"] == "left" else real(params, belief)
        core._check_follow = check
        note = refusal_note(core, "follow", follow, refused, self.belief())
        self.assertTrue(note.startswith(f"Clear now for following {qid}: "))
        self.assertNotIn("left", note)
        self.assertIn("right at 10 m", note)
        self.assertIsNone(refusal_note(core, "follow", follow, ["max_s must be 5 to 60"], self.belief()))

    def test_under_live_command_a_landed_drone_may_end_its_mission_on_its_pad(self):
        # 2026-12-12 (Aditya's decision, after pursuit-7 to -18): stay down after "land now"
        from agentic_nav.nav_core import LANDED
        core = NavCore(self.nav, COMMAND_PATROL, self.places)
        core.stage, core.opening = LANDED, False
        on_pad = self.belief(airborne=False)
        self.assertNotIn("finish_mission", core.available(on_pad))      # no Command: the patrol's time holds
        core.join_pursuit(self.pursuit)
        self.assertNotIn("finish_mission", core.available(on_pad))      # no order heard yet
        core.orders.append({"heard_at": 5.0, "text": "Everyone return home and land now."})
        self.assertEqual(core.available(on_pad), ["charge", "take_off", "finish_mission"])

    def test_a_drone_above_the_flyable_heights_routes_out_by_going_down(self):
        # 2026-12-12 (pursuit-13): Drone1 at 39.2 m, over the planner's top height; every way home refused, 450 s
        core = NavCore(self.nav, COMMAND_PATROL, self.places)
        top = self.nav.cfg.ceiling_altitude_m - 0.3
        b = self.belief(x=60.0, y=0.0, alt=top)
        try:
            self.nav.route((60.0, 0.0, top), (0.0, 0.0, self.nav.cfg.floor_altitude_m), 8.0)
            self.skipTest("the test town plans from just under its ceiling")
        except NoRouteError:
            pass
        self.assertEqual(core.check("return_home", {"speed_mps": 8.0}, b), [])

    def test_a_fast_climb_near_the_ceiling_is_refused_with_why(self):
        # 2026-12-12 (pursuit-9): 38 m at 12 m/s ran on to 41.9 m and was held over the ceiling for 620 s
        from agentic_nav.nav_core import FAST_CLIMB_MARGIN_M
        import agentic_nav.nav_core as nc
        core = NavCore(self.nav, COMMAND_PATROL, self.places)
        speeds = [8.0]                             # the test town's run-on table stops at 8: the limit put under it
        real, nc.FAST_CLIMB_MPS = nc.FAST_CLIMB_MPS, 5.0
        self.addCleanup(setattr, nc, "FAST_CLIMB_MPS", real)
        top = self.nav.cfg.ceiling_altitude_m
        me = self.belief().self_
        problems = core.check("go_to", {"target": [60.0, 0.0], "speed_mps": speeds[0], "altitude_m": top - 2.0}, self.belief())
        self.assertTrue(any("runs on past" in p for p in problems), problems)
        ok = core.check("go_to", {"target": [60.0, 0.0], "speed_mps": speeds[0],
                                  "altitude_m": top - FAST_CLIMB_MARGIN_M}, self.belief())
        self.assertFalse(any("runs on past" in p for p in ok), ok)

    def test_a_go_to_to_a_pursued_row_ends_without_raising(self):
        # 2026-12-12 (pursuit-6): both drones flew go_to "T1 now"; on arriving, _xy("T1 now") raised
        core = NavCore(self.nav, COMMAND_PATROL, self.places)
        core.join_pursuit(self.pursuit)
        qid = self.pursuit.pick(42, "red truck")
        self.pursuit.update(qid, 10.0, 60.0, 0.0, 0.0, 0.0)
        self.pursuit.observe(10.0, {})
        label, goal, problems = core._goal(f"{qid} now", None, self.belief().self_)
        self.assertEqual(problems, [])
        self.assertEqual(core._xy(label, self.belief().self_), goal[:2])

    def test_a_point_written_as_text_is_read(self):
        # 2026-12-12 (pursuit-5): target "[143.3, -141.1]", a string, was refused
        core = NavCore(self.nav, COMMAND_PATROL, self.places)
        label, goal, problems = core._goal("[60.0, -5]", None, self.belief().self_)
        self.assertEqual(problems, [])
        self.assertEqual(goal[:2], (60.0, -5.0))

    def test_a_follow_whose_legs_keep_failing_ends_and_asks_the_model(self):
        # 2026-12-12 (pursuit-5): one leg flown and failed 25 times in 16 s
        from agentic_nav.nav_core import FOLLOW_FAILS_MAX, _following
        core = NavCore(self.nav, COMMAND_PATROL, self.places)
        core.join_pursuit(self.pursuit)
        qid = self.pursuit.pick(42, "red truck")
        self.pursuit.update(qid, 10.0, 60.0, 0.0, 0.0, 0.0)
        self.pursuit.observe(10.0, {})
        b = self.belief()
        core.execute("follow", {"target": qid, "speed_mps": 8.0, "side": "behind", "distance_m": 12.0,
                                "max_s": 60.0}, b)
        results = []
        for i in range(FOLLOW_FAILS_MAX + 1):
            core.last = {"skill": "FOLLOW_WAYPOINTS", "result": "failed", "target": "[48, 0]", "why": "blocked"}
            results.append(_following(core, self.belief(t=11.0 + i)))
            if core.following is None:
                break
        self.assertIsNone(core.following)
        self.assertIsNone(results[-1])
        self.assertIn(f"failed {FOLLOW_FAILS_MAX} times in a row", core.last["result"])
        self.assertEqual(len(results), FOLLOW_FAILS_MAX)

    def test_go_to_takes_a_pursued_rows_name_for_its_point(self):
        # 2026-12-12 (pursuit-3, -4): go_to "T1 now" was refused, and the drone waited 30-39 s for a second answer
        core = NavCore(self.nav, COMMAND_PATROL, self.places)
        core.join_pursuit(self.pursuit)
        qid = self.pursuit.pick(42, "red truck")
        self.pursuit.update(qid, 10.0, 60.0, 0.0, 0.0, 3.0)
        self.pursuit.observe(10.0, {})
        label, goal, problems = core._goal(f"{qid} now", None, self.belief().self_)
        self.assertEqual(problems, [])
        self.assertAlmostEqual(goal[0], 60.0, delta=1.0)
        self.assertAlmostEqual(goal[1], 0.0, delta=1.0)
        _, ahead, _ = core._goal(f"{qid} ahead 100 m", None, self.belief().self_)
        self.assertGreater(ahead[0], 100.0)
        self.assertIn("not a place id", core._goal("T9 now", None, self.belief().self_)[2][0])

    def test_a_pursued_vehicle_is_in_routes_like_a_place(self):
        core = NavCore(self.nav, COMMAND_PATROL, self.places)
        self.assertEqual(core.pursuit_routes(self.belief()), {})
        core.join_pursuit(self.pursuit)
        qid = self.pursuit.pick(42, "red truck")
        self.pursuit.update(qid, 10.0, 60.0, 0.0, 0.0, 8.0)              # at P05, heading +x at 8 m/s
        self.pursuit.observe(10.0, {"Drone1": (50.0, 0.0, 28.0)})        # eyes on
        rows = core.pursuit_routes(self.belief(x=50.0))
        self.assertEqual(sorted(rows), [f"{qid} ahead 100 m", f"{qid} now"])
        self.assertEqual(rows[f"{qid} now"]["go_to"], [60.0, 0.0])
        self.assertEqual(rows[f"{qid} ahead 100 m"]["go_to"], [160.0, 0.0])
        self.assertEqual(rows[f"{qid} ahead 100 m"]["it_gets_there_s"], 12)
        self.assertEqual(sorted(rows[f"{qid} now"]["at_speed_mps"]), ["3", "5", "8"])
        self.assertEqual(core.pursuit_routes(self.belief(airborne=False, alt=0.0)), {})

    def test_live_a_leg_replaced_in_flight_starts_where_the_drone_will_have_stopped(self):
        core = NavCore(self.nav, COMMAND_PATROL, self.places)
        me = self.belief(x=50.0, y=0.0).self_
        me.velocity = (8.0, 0.0, 0.0)                                    # 8 m/s along +x
        goal = (self.places["P05"].x, self.places["P05"].y + 60.0, 28.0)
        plain = core._route(me, goal, 8.0)
        self.assertEqual(plain[0][:2], (50.0, 0.0))                       # off: as every run before
        core.brake_first = True
        braked = core._route(me, goal, 8.0)
        self.assertEqual(braked[0][:2], (50.0, 0.0))
        self.assertAlmostEqual(braked[1][0], 50.0 + 64.0 / 7.0, places=1)  # v^2 / (2 * 3.5) m on
        self.assertEqual(braked[1][1], 0.0)
        me.velocity = (1.0, 0.0, 0.0)                                    # slow: from where it is
        self.assertEqual(core._route(me, goal, 8.0)[1:], plain[1:])

    def test_a_follow_flies_to_the_vehicles_side_and_is_aimed_again_as_it_moves(self):
        core = NavCore(self.nav, COMMAND_PATROL, self.places)
        core.join_pursuit(self.pursuit)
        core.started_at, core.stage = 0.0, "idle"
        qid = self.pursuit.pick(42, "red truck")
        self.pursuit.update(qid, 10.0, 60.0, 0.0, 0.0, 0.0)              # standing at P05, facing +x
        self.pursuit.observe(10.0, {"Drone1": (50.0, 0.0, 28.0)})        # eyes on
        decision = core.execute("follow", {"target": qid, "speed_mps": 5.0, "side": "behind", "distance_m": 12.0,
                                           "max_s": 30.0}, self.belief())
        self.assertEqual(core.target, "[48, 0]")                         # 12 m behind it
        self.assertEqual(decision.command.skill.value, "FOLLOW_WAYPOINTS")
        self.assertEqual([f["tool"] for f in core.flown], ["follow"])    # the legs are not choices of their own
        self.assertEqual(core._doing(), "following T1 (behind, 12 m)")
        from agentic_nav.nav_core import procedure
        me = self.belief(x=49.0, t=12.0)
        me.self_.current_skill = "FOLLOW_WAYPOINTS"
        self.assertEqual(procedure(core, me, ()).kind.value, "continue")     # its leg flies; not yet time to re-aim
        self.pursuit.update(qid, 14.0, 90.0, 0.0, 0.0, 6.0)               # it drove on 30 m
        self.pursuit.observe(14.0, {"Drone1": (80.0, 0.0, 28.0)})
        again = procedure(core, self.belief(x=50.0, t=14.5), ())
        self.assertEqual(again.command.skill.value, "FOLLOW_WAYPOINTS")
        self.assertEqual(core.following["legs"], 2)
        over = procedure(core, self.belief(x=80.0, t=40.0), ())        # max_s is up: the model is asked
        self.assertIsNone(over)
        self.assertIsNone(core.following)
        self.assertIn("followed T1 for 30 s", core.last["result"])

    def test_a_new_order_from_command_is_put_to_the_model_at_once(self):
        radio = TeamRadio(["Drone1"], COMMAND_PATROL.orders)
        radio.t0 = 0.0
        core = NavCore(self.nav, COMMAND_PATROL, self.places)
        core.join(radio.link("Drone1"))
        core.join_pursuit(self.pursuit)
        core.stage = "flying"
        radio.give(Order(20.0, "Show of force from opposite directions."))
        from agentic_nav.nav_core import procedure
        me = self.belief(t=21.0)
        me.self_.current_skill = "FOLLOW_WAYPOINTS"
        core.note(me, ())
        self.assertTrue(core.new_order)
        self.assertIsNone(procedure(core, me, ()))                      # asked now, though a skill is flying
        self.assertFalse(core.new_order)
        self.assertIn("new order", core.last["result"])

    def test_the_car_follows_by_road_behind_or_ahead_only(self):
        roads = RoadGraph.of(self.nav)
        car = CarCore(COMMAND_PATROL, self.places, roads, roads.points[roads.nearest((0.0, 0.0))], "Car1")
        self.assertNotIn("follow", car.available((0.0, 0.0)))
        self.assertNotIn("follow(target", car_system(car))
        car.join_pursuit(self.pursuit)
        qid = self.pursuit.pick(42, "red truck")
        self.pursuit.update(qid, 0.0, 120.0, 60.0, 0.0, 4.0)
        self.pursuit.observe(0.0, {})
        self.assertIn("follow", car.available((0.0, 0.0)))
        rows = car.pursuit_routes((0.0, 0.0))                           # by road, behind it and ahead of it
        self.assertEqual(sorted(rows), [f"follow {qid} ahead", f"follow {qid} behind"])
        self.assertTrue(rows[f"follow {qid} behind"]["reachable"])
        self.assertGreater(rows[f"follow {qid} behind"]["route_m"], 0)
        self.assertEqual(rows[f"follow {qid} ahead"]["it_gets_there_s"], 10)        # 40 m at 4 m/s
        self.assertIn("follow(target", car_system(car))
        self.assertIn("COMMAND gives the team its objectives", car_system(car))
        follow = {"target": qid, "speed_mps": 8.0, "side": "behind", "max_s": 20.0}
        self.assertEqual(car.check("follow", follow, (0.0, 0.0)), [])
        self.assertIn("for a car", car.check("follow", {**follow, "side": "left"}, (0.0, 0.0))[0])
        self.assertIn("follow needs 'max_s'", car.check("follow", {k: v for k, v in follow.items() if k != "max_s"},
                                                        (0.0, 0.0))[0])
        clock = SimClock()
        body = CarBody(clock, (0.0, 0.0))
        decision = car.execute("follow", follow, (0.0, 0.0), body)
        self.assertEqual((decision["kind"], decision["objective"]), ("start", "follow T1 (behind)"))
        self.assertTrue(body.driving())
        self.assertEqual(car._doing(), "following T1 (behind) by road")

    def test_under_command_the_car_at_its_depot_may_end_its_mission(self):
        # Pursuit-32 (2026-12-14): after "return home" both drones landed and ended; Car1 held at its depot for
        # 460 s, never offered finish_mission before the patrol's clock ran out, and the take ran to its stop.
        roads = RoadGraph.of(self.nav)
        car = CarCore(COMMAND_PATROL, self.places, roads, roads.points[roads.nearest((0.0, 0.0))], "Car1")
        depot, away = car.depot, (car.depot[0] + 40.0, car.depot[1])
        self.assertNotIn("finish_mission", car.available(depot))                # no command: the patrol's clock
        car.join_pursuit(self.pursuit)
        self.assertNotIn("finish_mission", car.available(depot))                # no order heard yet
        car.orders.append({"heard_at": 0.0, "text": "Everyone return home and land now."})
        self.assertNotIn("finish_mission", car.available(depot))                # not driven home yet: at the start
        car.going_home = True                                                   # driven home, and arrived
        self.assertIn("finish_mission", car.available(depot))
        self.assertIn("hold", car.available(depot))                             # the model decides
        self.assertNotIn("finish_mission", car.available(away))                 # only at the depot
        self.assertEqual(car.check("finish_mission", {"report": "home"}, depot), [])
        self.assertIn("Command's orders say the work is done", car_system(car))


class CommandFlightTests(ta.Town):
    """Live command on the mock, end to end: the team patrols, a vehicle is picked, the models follow it."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.asked = []

        def ask(request):
            context = json.loads(request["messages"][1]["content"])
            cls.asked.append(context)
            return answer(context, request)

        def answer(context, request):
            me = context["you"].get("id")
            pursued = (context.get("pursuit") or {}).get("vehicles") or {}
            if pursued and "follow" in context["tools_now"]:
                qid = sorted(pursued)[0]
                if context["you"].get("kind") == "car":
                    return reply_for("follow", {"target": qid, "speed_mps": 8.0, "side": "behind", "max_s": 30.0}, "PURSUE")
                side = {"Drone1": "left", "Drone2": "right"}.get(me, "behind")
                return reply_for("follow", {"target": qid, "speed_mps": 8.0, "side": side, "distance_m": 15.0,
                                            "max_s": 30.0, "altitude_m": 28.0}, "PURSUE")
            return request["meta"]["rule_reply"]
        cls.flight_ask = staticmethod(lambda request: answer(json.loads(request["messages"][1]["content"]), request))
        script = [{"at_s": 120.0, "kind": "pursue", "actor": 42, "looks_like": "red Carlamotors Firetruck"},
                  {"at_s": 200.0, "kind": "order", "text": "Show of force: close in from opposite directions."}]
        path = [(-40.0, 60.0), (180.0, 60.0), (180.0, -100.0)]          # along the roads, at 3 m/s
        cls.flight = fly_nav_team_on_mock(cls.nav, COMMAND_PATROL, 2, "llm", ask, places=cls.places, cars=1,
                                       max_s=330.0, command_script=script, quarry_paths={42: (path, 3.0)})
        cls.command = cls.flight.as_json()["live"]["command"]

    def tools(self, vehicle):
        return [e.get("tool") for e in self.flight.each[vehicle]["decisions"]["log"] if e.get("tool")]

    def test_asked_ahead_while_following_the_next_follow_needs_no_wait(self):
        # 2026-12-12 (pursuit-2): after each follow a drone waited 11-21 s for its next answer, and lost the vehicle
        script = [{"at_s": 120.0, "kind": "pursue", "actor": 42, "looks_like": "red Carlamotors Firetruck"}]
        path = [(-40.0, 60.0), (180.0, 60.0), (180.0, -100.0)]
        ask = self.flight_ask
        run = fly_nav_team_on_mock(self.nav, COMMAND_PATROL, 2, "llm", ask, places=self.places, cars=1, max_s=330.0,
                                   command_script=script, quarry_paths={42: (path, 3.0)}, think_s=2.0, ahead_s=8.0)
        for d in ("Drone1", "Drone2"):
            log = run.each[d]["decisions"]["log"]
            used = [x for x in log if x.get("tool") == "follow" and "ahead" in x]
            self.assertTrue(used, d)                                  # follows chosen while the last one flew
            self.assertTrue(all(x["thought_s"] < 2.0 for x in used), d)
            asked = [x for x in log if x.get("context", {}).get("asked_ahead", {}).get("following")]
            self.assertTrue(asked, d)

    def test_the_newest_order_is_shown_on_its_own(self):
        late = [c for c in self.asked if c.get("orders") and c["you"].get("kind") != "car"][-1]
        self.assertEqual(late["latest_order"]["text"], late["orders"][-1]["text"])
        self.assertIn("what holds now", late["latest_order"]["note"])

    def test_the_pick_and_the_order_reached_the_team(self):
        done = [c["done"] for c in self.command["commands"]]
        self.assertEqual(done[0]["pursue"], "T1")
        self.assertEqual(done[1]["order"], "Show of force: close in from opposite directions.")
        heard = self.flight.radio["orders_heard_s"]
        for v in ("Drone1", "Drone2", "Car1"):
            self.assertEqual(len(heard[v]), 3, v)                       # the mission's, the pick's, the words
            self.assertLess(heard[v]["2"] - 200.0, 3.0, v)               # heard within a look (2 s)

    def test_every_vehicle_followed_the_pursued_vehicle_and_the_team_had_eyes_on_it(self):
        for v in ("Drone1", "Drone2", "Car1"):
            self.assertIn("follow", self.tools(v), v)
        t1 = self.command["pursuit"]["quarries"]["T1"]
        self.assertEqual(t1["picked_at_s"], 120.0)
        self.assertGreater(t1["first_seen"]["at"], 120.0)
        self.assertEqual(t1["first_seen_after_pick_s"], round(t1["first_seen"]["at"] - 120.0, 2))
        self.assertEqual(self.command["pursuit"]["events"][0], {"at_s": 120.0, "event": "picked", "target": "T1",
                                                                "description": "red Carlamotors Firetruck", "actor": 42})
        self.assertGreater(t1["eyes_on_s"], 60.0)
        self.assertGreater(len(t1["seen_by_s"]), 1)

    def test_the_drones_were_kept_apart_and_touched_nothing(self):
        self.assertGreaterEqual(self.flight.apart["min_m"], MIN_APART_M)
        for d in ("Drone1", "Drone2"):
            self.assertEqual(self.flight.each[d]["contacts"], [])

    def test_the_models_were_told_what_is_pursued_and_the_order_was_put_to_them_at_once(self):
        told = [c for c in self.asked if "pursuit" in c]
        self.assertTrue(told)
        row = told[0]["pursuit"]["vehicles"]["T1"]
        self.assertEqual(row["looks_like"], "red Carlamotors Firetruck")
        after = [c for c in self.asked if c.get("orders") and any("Show of force" in o["text"] for o in c["orders"])]
        self.assertTrue(after)
        self.assertTrue(any("new order" in str(c["now"].get("last_choice", {}).get("result", "")) for c in after))


if __name__ == "__main__":
    unittest.main()


class LiveWaitTests(unittest.TestCase):
    """Live, a slow answer is checked against the drone as it is when the answer comes (2026-12-11, take 2)."""

    def asked(self, live_wait):
        import time as _time
        from agentic_nav.nav_policy import NavPolicy
        policy = NavPolicy.__new__(NavPolicy)
        waited = []

        def ask(request):
            _time.sleep(0.6)                      # a slow answer: longer than think_s
            return "reply"
        policy.ask, policy.think_s, policy._thought = ask, 0.05, 0.0
        policy.wait = lambda s: (waited.append(s), _time.sleep(s))
        policy.core = SimpleNamespace(note=lambda belief, events: None)
        if live_wait:
            policy.live_wait = True
        self.assertEqual(policy._asked({"messages": []}, SimpleNamespace()), "reply")
        return waited

    def test_live_the_drone_is_read_until_the_answer_comes(self):
        waited = self.asked(True)
        self.assertGreater(sum(waited), 0.5)         # think_s, then ticks until the answer
        self.assertGreater(len(waited), 2)

    def test_live_the_time_waited_is_the_time_it_really_took(self):
        import time as _time
        from agentic_nav.nav_policy import NavPolicy
        for live, expected in ((True, 0.3), (False, 0.05)):
            policy = NavPolicy.__new__(NavPolicy)
            policy._thought = 0.0
            policy.wait = lambda s: _time.sleep(s + 0.25)       # a live wait runs past its seconds (sensor reads)
            policy.core = SimpleNamespace(note=lambda belief, events: None)
            if live:
                policy.live_wait = True
            policy._pause(0.05, SimpleNamespace())
            self.assertAlmostEqual(policy._thought, expected, delta=0.08)

    def test_on_the_mock_only_think_s_is_paid(self):
        self.assertEqual(self.asked(False), [0.05])


class CameraTests(unittest.TestCase):
    """The simulator's view stays over the drones' ceiling (2026-12-13, town02-pursuit-6: Drone2 pinned 425 s
    against the free camera, left 9 m over where the quarry was when the pursuit ended)."""

    def test_the_view_is_higher_than_any_drone_may_fly(self):
        from types import SimpleNamespace
        from agentic_nav.pursuit import CAMERA_OVER_CEILING_M, camera_height
        nav = SimpleNamespace(cfg=SimpleNamespace(ceiling_altitude_m=40.0, ground_z=0.3),
                              to_map=lambda x, y, a: (x + 108.0, y + 307.0, 0.3 + a))
        self.assertAlmostEqual(camera_height(nav, 5.0, 6.0), 0.3 + 40.0 + CAMERA_OVER_CEILING_M)
        nav.cfg.ceiling_altitude_m = 120.0          # v31's ceiling: the view stays where it was (2026-12-15)
        self.assertAlmostEqual(camera_height(nav, 5.0, 6.0), 0.3 + 40.0 + CAMERA_OVER_CEILING_M)
