#!/usr/bin/env python3
"""Waits kept in hand by the guardian's battery checks: one for a teammate (freeze v15); two, and one choice's
thinking time (freeze v16).

    python -m unittest tests.test_traffic_battery

WHY THESE EXIST
---------------
Freeze v14 asks the guardian's own routes about the teammates' (`Guardian(traffic=...)`),
and a route home that crosses one becomes a 10 s hold. The battery checks did not
count that hold. In the four-drone four-hour patrol on v14 (2026-11-22, results
`team4h-v14-4-start1`) Drone4, 332 m out on 23.77 % at 7,726 s, was refused a 10 s
hold -- holding and then flying home would take it under the reserve -- and sent
home; its route crossed Drone3's, so it held those 10 s anyway and landed on
19.83 %. Drone2 the same (19.96 %); Drone3, never held, landed on 19.98 % from the
edge. NOT MET. With the traffic check on, every battery check now keeps one such
wait (`hold_s`) in hand; without it nothing changes.

Freeze v16 (2026-11-23): two such waits, and, where each choice takes mission time
(`think_s`), one choice's thinking. The v15 set (job 83074, start 3): Drone1 at
13,691 s on 24.3 %, 362 m out, sent home, held twice by the traffic check, landed on
19.87 %. The first runs with thinking time (job 83172): a drone let fly to a place
thought 10 s there before turning home, which nothing counted.
"""

import os
import sys
import unittest
from dataclasses import replace

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from test_guardian import BRIEF, LIMITS, Clock, Handle, belief, go  # noqa: E402
from agentic_uav.agents.decision import Decision  # noqa: E402
from agentic_uav.agents.validation import battery_problems  # noqa: E402
from agentic_uav.control.skills import HoldPositionCommand  # noqa: E402
from agentic_uav.safety import guardian as g  # noqa: E402

HOLD = LIMITS.hold_s
WAIT = g.TRAFFIC_WAITS * HOLD                # what the traffic check keeps in hand (v16: two holds; v18: four)
# team_patrol_4h's battery, and Drone4 at 7,726.28 s (team4h-v14-4-start1): 332 m from its pad at (12, 0).
PATROL = replace(BRIEF.battery, hover_drain_per_s=0.03, move_drain_per_m=0.004, reserve=20.0)
D4 = dict(x=239.7, y=-241.2, alt=29.0, home=(12.0, 0.0))


def make(traffic=False, battery=None, think_s=0.0):
    gd = g.Guardian(BRIEF, "Drone1", LIMITS, Handle(Clock()).skill_handle(), 12.0,
                    traffic=(lambda track, speed, now, home: None) if traffic else None, think_s=think_s)
    if battery is not None:
        gd.brief = replace(BRIEF, battery=battery)
    return gd


def hold(s=10.0):
    return Decision.start(HoldPositionCommand(duration_s=s), "hold", "LLM AVOID_COLLISION")


def hover(s, battery=None):
    return (battery or BRIEF.battery).hover_drain_per_s * s


class WaitKeptTests(unittest.TestCase):
    def test_without_the_traffic_check_nothing_changes(self):
        self.assertEqual(make()._wait_s(), 0.0)
        self.assertEqual(make(traffic=True)._wait_s(), WAIT)
        view = g.GuardianView.of(belief(), 100.0)
        self.assertEqual(g.cost_home(view, BRIEF.battery, 0.0), g.cost_home(view, BRIEF.battery))

    def test_a_flight_at_the_old_edge_is_refused_with_the_wait_named(self):
        """A go_to that leaves exactly enough to get home and land: approved without the check, refused with it."""
        here, home, cmd = (60.0, -40.0), (0.0, 0.0), go(80.0, -60.0).command
        cost = float(battery_problems(cmd, here, home, 0.0, BRIEF.battery, g.LANDING_S)[0]
                     .split("about ")[1].split(" %")[0])
        level = BRIEF.battery.reserve + cost + hover(WAIT) / 2
        self.assertTrue(make().review(go(80.0, -60.0), belief(battery=level)).ok)
        v = make(traffic=True).review(go(80.0, -60.0), belief(battery=level))
        self.assertFalse(v.ok)
        self.assertIn(f"and land, keeping {WAIT:g} s in hand to wait: under the 20 % reserve", v.reasons[0])
        self.assertTrue(make(traffic=True).review(go(80.0, -60.0), belief(battery=level + hover(WAIT))).ok)

    def test_a_hold_counts_the_wait_too(self):
        view = g.GuardianView.of(belief(), 100.0)
        edge = BRIEF.battery.reserve + hover(10.0) + g.cost_home(view, BRIEF.battery)
        # above the line where it is sent home at once (reserve + home + WAIT), below the hold's own (that + 10 s)
        level = edge + hover(WAIT) - hover(10.0) / 4
        self.assertTrue(make().review(hold(), belief(battery=level)).ok)
        v = make(traffic=True).review(hold(), belief(battery=level))
        self.assertFalse(v.ok)
        self.assertIn(f"fly home and land, keeping {WAIT:g} s in hand to wait", v.reasons[0])

    def test_sent_home_sooner(self):
        """Between the old edge and the new one: no battery hazard without the check; with it, home."""
        view = g.GuardianView.of(belief(), 100.0)
        level = BRIEF.battery.reserve + g.cost_home(view, BRIEF.battery) + hover(WAIT) / 2
        b = belief(battery=level)
        self.assertFalse([c for c, _ in make()._unsafe_now(g.GuardianView.of(b, 100.0), None) if c == "battery"])
        gd = make(traffic=True)
        self.assertTrue([c for c, _ in gd._unsafe_now(g.GuardianView.of(b, 100.0), None) if c == "battery"])
        name, _ = gd.choose_fallback(g.GuardianView.of(b, 100.0), [])
        self.assertEqual(name, g.RETURN_HOME)

    def test_one_wait_on_the_way_home_still_lands_above_the_reserve(self):
        """At the new edge, held once by the traffic check and then flown home: on the reserve, not under it."""
        gd = make(traffic=True)
        view = g.GuardianView.of(belief(), 100.0)
        edge = BRIEF.battery.reserve + g.cost_home(view, BRIEF.battery, gd._wait_s())
        landed = edge - hover(gd.limits.hold_s) - g.cost_home(view, BRIEF.battery)
        self.assertGreaterEqual(landed, BRIEF.battery.reserve - 1e-9)

    def test_the_four_hour_case(self):
        """Drone4 at 7,726 s on 23.77 %: on v14 not yet short of home (20.15 % after the way home), so it was
        asked about a hold, refused, sent home and held by the traffic check anyway. With the wait kept it is
        already short (19.85 %): it would have been sent home before, with the 10 s in hand."""
        view = g.GuardianView.of(belief(battery=23.766, **D4), 100.0)
        home = g.cost_home(view, PATROL)
        self.assertAlmostEqual(home, 3.62, places=2)
        self.assertFalse([c for c, _ in make(battery=PATROL)._unsafe_now(view, None) if c == "battery"])
        self.assertTrue([c for c, _ in make(traffic=True, battery=PATROL)._unsafe_now(view, None) if c == "battery"])
        self.assertAlmostEqual(23.766 - g.cost_home(view, PATROL, HOLD), 19.85, places=2)


# Drone1 at 13,691.12 s (team4h-v15-4-start3): 24.3 %, at (276.9, -228.2), 18 m up, its pad at (0, 0).
D1 = dict(x=276.9, y=-228.2, alt=18.0, home=(0.0, 0.0))


class V16Tests(unittest.TestCase):
    def test_what_is_kept_in_hand(self):
        self.assertEqual(g.TRAFFIC_WAITS, 4)                                    # v16: 2; v18 (84369): 4
        self.assertEqual(make()._wait_s(), 0.0)                                 # no team, no thinking: as ever
        self.assertEqual(make(traffic=True)._wait_s(), 4 * HOLD)
        self.assertEqual(make(think_s=10.0)._wait_s(), 10.0)
        self.assertEqual(make(traffic=True, think_s=10.0)._wait_s(), 4 * HOLD + 10.0)
        with self.assertRaises(ValueError):
            make(think_s=-1.0)

    def test_the_two_holds_case(self):
        """Drone1 at 13,691 s: held twice on its way home it landed on 19.87 %. On v15 the guardian had let it
        get there; on v16 it is already short of home there, so it would have been sent home sooner."""
        view = g.GuardianView.of(belief(battery=24.3, **D1), 100.0)
        home = g.cost_home(view, PATROL)
        self.assertAlmostEqual(24.3 - home - 2 * hover(HOLD, PATROL), 19.8, places=1)     # what happened
        self.assertGreaterEqual(24.3 - g.cost_home(view, PATROL, HOLD), 20.0 - 0.2)        # v15: about at its edge
        self.assertTrue([c for c, _ in make(traffic=True, battery=PATROL)._unsafe_now(view, None) if c == "battery"])
        self.assertLess(24.3 - g.cost_home(view, PATROL, WAIT), PATROL.reserve)

    def test_at_the_new_edge_thinking_and_two_holds_still_land_on_the_reserve(self):
        gd = make(traffic=True, battery=PATROL, think_s=10.0)
        view = g.GuardianView.of(belief(battery=50.0, **D1), 100.0)
        edge = PATROL.reserve + g.cost_home(view, PATROL, gd._wait_s())
        landed = edge - hover(10.0, PATROL) - 2 * hover(HOLD, PATROL) - g.cost_home(view, PATROL)
        self.assertGreaterEqual(landed, PATROL.reserve - 1e-9)

    def guard(self, drone, traffic):
        return g.Guardian(BRIEF, drone, LIMITS, Handle(Clock()).skill_handle(), 12.0, traffic=traffic)

    def test_a_team_drone_short_of_battery_never_lands_on_a_teammates_pad(self):
        """The tests' short patrol on v16: Drone2 (pad 4, 0), short of battery over Drone1's pad (0, 0), was landed
        there while Drone1 came down onto it: 1.8 m apart. Now it goes to its own pad; alone, as ever."""
        low = belief(x=0.0, y=0.0, alt=17.0, battery=BRIEF.battery.reserve + 0.5, home=(4.0, 0.0))
        view = g.GuardianView.of(low, 100.0)
        name, _ = self.guard("Drone2", None).choose_fallback(view, [("battery", "low")])
        self.assertEqual(name, g.LAND_AT_SAFE_LOCATION)                     # no team: lands where it is, as before
        name, _ = self.guard("Drone2", lambda track, speed, now, home: None).choose_fallback(view, [("battery", "low")])
        self.assertEqual(name, g.RETURN_HOME)                               # a team: home to its own pad first

    def test_over_its_own_pad_it_lands_unless_the_team_check_says_no(self):
        low = belief(x=4.2, y=0.1, alt=17.0, battery=BRIEF.battery.reserve + 0.5, home=(4.0, 0.0))
        view = g.GuardianView.of(low, 100.0)
        name, d = self.guard("Drone2", lambda track, speed, now, home: None).choose_fallback(view, [("battery", "x")])
        self.assertEqual(name, g.LAND_AT_SAFE_LOCATION)
        asked = []

        def busy(track, speed, now, home):
            asked.append(track)
            return "Drone1 is coming down beside it"
        name, d = self.guard("Drone2", busy).choose_fallback(view, [("battery", "x")])
        self.assertEqual(name, g.HOLD_POSITION)
        self.assertIn("Drone1 is coming down beside it", d.reason)
        self.assertTrue(asked and asked[0][-1][2] < asked[0][0][2])          # the descent itself was asked about

    def test_a_flight_is_refused_when_its_arrival_would_leave_no_time_to_think(self):
        here, home, cmd = (60.0, -40.0), (0.0, 0.0), go(80.0, -60.0).command
        cost = float(battery_problems(cmd, here, home, 0.0, BRIEF.battery, g.LANDING_S)[0]
                     .split("about ")[1].split(" %")[0])
        level = BRIEF.battery.reserve + cost + hover(WAIT) + hover(10.0) / 2
        self.assertTrue(make(traffic=True).review(go(80.0, -60.0), belief(battery=level)).ok)
        v = make(traffic=True, think_s=10.0).review(go(80.0, -60.0), belief(battery=level))
        self.assertFalse(v.ok)
        self.assertIn(f"keeping {WAIT + 10.0:g} s in hand to wait", v.reasons[0])


if __name__ == "__main__":
    unittest.main()


# Drone4 at 11,472.72 s (team4h-v16-t10-4-start0-per-drone-blocked-wait, job 84369): at P05 on 23.0 %, its pad at (12, 0).
D4_84369 = dict(x=58.4, y=-180.0, alt=18.0, home=(12.0, 0.0))


class V18Tests(unittest.TestCase):
    def test_the_84369_trip_home(self):
        """Held 40.5 s on the way home and landed on the reserve. Four waits and the thinking time (50 s) cover
        40.5 s of holds: where v16 asked for 23.06 % at P05, v18 asks for 23.66 %, sending it home sooner."""
        view = g.GuardianView.of(belief(battery=23.0, **D4_84369), 100.0)
        gd = make(traffic=True, battery=PATROL, think_s=10.0)
        self.assertEqual(gd._wait_s(), 50.0)
        self.assertGreaterEqual(gd._wait_s(), 40.5)
        self.assertAlmostEqual(PATROL.reserve + g.cost_home(view, PATROL, gd._wait_s()), 23.66, places=2)
        self.assertAlmostEqual(PATROL.reserve + g.cost_home(view, PATROL, 2 * HOLD + 10.0), 23.06, places=2)
