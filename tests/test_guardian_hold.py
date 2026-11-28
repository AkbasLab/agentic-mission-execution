#!/usr/bin/env python3
"""A hold in the air, counted in the guardian's battery check (freeze v13).

    python -m unittest tests.test_guardian_hold

WHY THESE EXIST
---------------
HOLD_POSITION is waived from the HOME ON WHAT IS LEFT rule -- holding is the safe
thing to do -- and a command the guardian clears goes ahead even when the drone is
already short of home. In the four-hour team patrol (2026-11-20, results
`team4h-*`) the model held 10 s at a time to let a teammate pass, far from home
with the battery near the edge; the guardian approved every hold, and five drones
in three runs landed 0.1-0.9 % under the 20 % reserve (one held three times in a
row, 353 m out). The guardian now counts a hold's own time, then the way home and
the landing; short of that, the hold is refused with the reason, and a drone that
keeps asking is sent home. A hold on the ground or over home is as before.
"""

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from test_guardian import BRIEF, belief, guardian  # noqa: E402
from agentic_uav.agents import drone_agent  # noqa: E402
from agentic_uav.agents.decision import Decision  # noqa: E402
from agentic_uav.control.skills import HoldPositionCommand  # noqa: E402
from agentic_uav.safety import guardian as g  # noqa: E402

HERE = (60.0, -40.0)                                     # belief()'s default position, 72 m from home


def hold(s=10.0):
    return Decision.start(HoldPositionCommand(duration_s=s), "hold", "LLM AVOID_COLLISION")


def edge(b, s=10.0):
    """The battery at which a hold of `s` here, then home and the landing, ends exactly on the reserve."""
    view = g.GuardianView.of(b, 100.0)
    return BRIEF.battery.reserve + BRIEF.battery.hover_drain_per_s * s + g.cost_home(view, BRIEF.battery)


class HoldBatteryTests(unittest.TestCase):
    def test_a_hold_that_would_leave_the_drone_short_of_home_is_refused(self):
        held = BRIEF.battery.hover_drain_per_s * 10.0
        level = edge(belief()) - held / 2                       # enough to fly home and land now, not after the hold
        gd, _, _ = guardian()
        v = gd.review(hold(), belief(battery=level))
        self.assertFalse(v.ok)
        self.assertEqual(gd.log[0]["outcome"], g.REJECT)
        self.assertEqual(gd.log[0]["checks"], ["battery"])
        self.assertIn("to hold 10 s here, fly home and land: under the 20 % reserve", v.reasons[0])

    def test_a_hold_with_enough_left_is_approved_as_before(self):
        gd, _, _ = guardian()
        v = gd.review(hold(), belief(battery=edge(belief()) + 0.01))
        self.assertTrue(v.ok)
        self.assertIsNone(v.outcome)
        self.assertEqual(gd.log, [])

    def test_a_longer_hold_needs_more(self):
        level = edge(belief(), 10.0) + 0.01
        gd, _, _ = guardian()
        self.assertTrue(gd.review(hold(10.0), belief(battery=level)).ok)
        gd, _, _ = guardian()
        self.assertFalse(gd.review(hold(30.0), belief(battery=level)).ok)

    def test_on_the_ground_or_over_home_a_hold_costs_nothing_more(self):
        low = BRIEF.battery.reserve + 0.05
        gd, _, _ = guardian()
        self.assertTrue(gd.review(hold(), belief(x=0.0, y=0.0, alt=0.0, airborne=False, battery=low)).ok)
        gd, _, _ = guardian()
        self.assertTrue(gd.review(hold(), belief(x=1.0, y=0.5, alt=5.0, battery=low)).ok)   # within 2 m of home

    def test_a_drone_that_keeps_asking_to_hold_is_sent_home(self):
        b = belief(battery=edge(belief()) - 0.1)
        gd, _, _ = guardian()
        verdicts = [gd.review(hold(), b) for _ in range(drone_agent.MAX_REJECTIONS + 1)]
        self.assertEqual([v.ok for v in verdicts[:-1]], [False] * drone_agent.MAX_REJECTIONS)
        self.assertEqual((verdicts[-1].outcome, verdicts[-1].fallback), (g.FALLBACK, g.RETURN_HOME))

    def test_the_four_hour_case(self):
        """Drone3, four drones start 1, at 5,704 s: 353 m out on 23.56 %, the team_patrol_4h battery. Approved then;
        a 10 s hold and the way home and landing come to 4.13 %, so refused now."""
        from dataclasses import replace
        battery = replace(BRIEF.battery, hover_drain_per_s=0.03, move_drain_per_m=0.004, reserve=20.0)
        gd, _, _ = guardian()
        gd.brief = replace(BRIEF, battery=battery)
        view = g.GuardianView.of(belief(x=268.9, y=-228.2, alt=18.0, battery=23.564), 100.0)   # 353 m from home
        need = battery.hover_drain_per_s * 10.0 + g.cost_home(view, battery)
        self.assertAlmostEqual(need, 4.13, places=2)
        self.assertTrue(gd._hold_battery(HoldPositionCommand(duration_s=10.0), view))
        self.assertEqual(gd._hold_battery(HoldPositionCommand(duration_s=10.0),
                                          g.GuardianView.of(belief(x=268.9, y=-228.2, alt=18.0, battery=24.2), 100.0)),
                         [])


if __name__ == "__main__":
    unittest.main()
