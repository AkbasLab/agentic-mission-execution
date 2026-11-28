#!/usr/bin/env python3
"""The guardian's own routes, checked against where the teammates are going (freeze v14).

    python -m unittest tests.test_traffic_fallback

WHY THESE EXIST
---------------
In the four-drone four-hour patrol on v13 (2026-11-21, results `team4h-v13-4-start1`)
Drone2, low on battery, was refused a hold and the guardian sent it home by the
map's route. Drone3, also low, was already flying home on a route the team's
check (`TeamLink.conflict`) had cleared 34 s before, when Drone2 was far away.
The guardian's route was checked against the map, the zones and the keep-outs --
never against Drone3's way home, which the guardian, knowing only where a
teammate was last heard, cannot see -- and it was not announced, so the board
showed Drone2 with no route. The two came 1.74 m apart over the pads at
3,706.5 s: NOT MET. Replayed, the team's check refuses that route "36 s from
now". Now the guardian asks it (`Guardian(traffic=...)`, wired by the team
flight to `NavCore.traffic`), holds with the reason when it refuses, and a route
it passes is announced like a chosen one.
"""

import math
import os
import sys
import unittest
from types import SimpleNamespace

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from test_guardian import BRIEF, LIMITS, Clock, Handle, belief  # noqa: E402
from agentic_nav.nav_core import NavCore  # noqa: E402
from agentic_nav.team import TeamRadio, along  # noqa: E402
from agentic_uav.control.skills import FollowWaypointsCommand, HoldPositionCommand  # noqa: E402
from agentic_uav.safety import guardian as g  # noqa: E402

# The record, at 3,670.06 s (team4h-v13-4-start1): Drone3 flying home since 3,636.33 s on the route it announced,
# and the route home the guardian gave Drone2.
D3_AT, D3_NOW = 3636.33, (144.44, -139.22, 34.783)
D3_ROUTE = [(239.7, -241.2, 29.0), (227.18, -225.96, 33.0), (217.18, -186.96, 33.0), (164.18, -147.96, 33.0),
            (153.18, -147.96, 33.0), (150.18, -144.96, 35.0), (44.18, -38.96, 31.0), (20.18, -14.96, 27.0),
            (8.0, 0.0, 5.0)]
D2_NOW = 3670.06
D2_ROUTE = [(180.1, -53.6, 22.0), (37.18, -7.96, 21.0), (23.18, -5.96, 17.0), (4.0, 0.0, 5.0)]


def board(with_drone3=True):
    radio = TeamRadio(["Drone1", "Drone2", "Drone3", "Drone4"])
    if with_drone3:
        radio.link("Drone3").post({"at": D2_NOW, "x": D3_NOW[0], "y": D3_NOW[1], "altitude_m": D3_NOW[2],
                                   "airborne": True, "doing": "flying to HOME",
                                   "flying": {"route": D3_ROUTE, "speed_mps": 5.0, "at": D3_AT, "home": True}})
    return radio


def drone2_book(radio):
    """The parts of Drone2's NavCore that `traffic` uses; Drone2 on the board where it was, with no route."""
    radio.link("Drone2").post({"at": D2_NOW, "x": 180.1, "y": -53.6, "altitude_m": 22.0, "airborne": True,
                               "doing": "holding", "flying": None})
    return SimpleNamespace(team=radio.link("Drone2"), _flying=None)


def drone3_rest(now):
    """What is left of Drone3's route at `now`: from where it is along it, at 5 m/s."""
    left, i = 5.0 * (now - D3_AT), 0
    while i < len(D3_ROUTE) - 1 and math.dist(D3_ROUTE[i], D3_ROUTE[i + 1]) <= left:
        left -= math.dist(D3_ROUTE[i], D3_ROUTE[i + 1])
        i += 1
    return [along(D3_ROUTE, 5.0, now - D3_AT)] + D3_ROUTE[i + 1:]


def with_traffic(answer):
    calls = []

    def traffic(track, speed, now, home):
        calls.append((list(track), speed, now, home))
        return answer
    clock = Clock()
    return g.Guardian(BRIEF, "Drone1", LIMITS, Handle(clock).skill_handle(), 12.0, traffic=traffic), calls


SHORT = 30.0        # far from home on this little: the battery fallback, RETURN_HOME


class GuardianTrafficTests(unittest.TestCase):
    def test_a_way_home_that_crosses_a_teammate_is_a_hold_with_the_reason(self):
        gd, calls = with_traffic("the route comes within 2 m of Drone3 (flying to HOME) 36 s from now")
        view = g.GuardianView.of(belief(x=180.0, y=-50.0, alt=22.0, battery=SHORT), 100.0)
        name, chosen = gd.choose_fallback(view, [("battery", "short")])
        self.assertEqual(name, g.HOLD_POSITION)
        self.assertIsInstance(chosen.command, HoldPositionCommand)
        self.assertIn("its RETURN_HOME would not be safe: the route comes within 2 m of Drone3", chosen.reason)

    def test_the_question_is_the_way_home_from_here_at_its_speed(self):
        gd, calls = with_traffic(None)
        view = g.GuardianView.of(belief(x=180.0, y=-50.0, alt=22.0, battery=SHORT), 100.0)
        name, chosen = gd.choose_fallback(view, [("battery", "short")])
        self.assertEqual(name, g.RETURN_HOME)
        (track, speed, now, home), = calls
        self.assertEqual(track[0], (180.0, -50.0, 22.0))
        self.assertAlmostEqual(math_dist(track[-1][:2], view.home), 0.0, places=6)
        self.assertEqual((speed, now, home), (chosen.command.speed_mps, 100.0, True))

    def test_without_the_check_nothing_changes(self):
        clock = Clock()
        plain = g.Guardian(BRIEF, "Drone1", LIMITS, Handle(clock).skill_handle(), 12.0)
        gd, _ = with_traffic(None)
        view = g.GuardianView.of(belief(x=180.0, y=-50.0, alt=22.0, battery=SHORT), 100.0)
        a, b = plain.choose_fallback(view, [("battery", "short")]), gd.choose_fallback(view, [("battery", "short")])
        self.assertEqual(a[0], b[0])
        self.assertEqual(a[1].command, b[1].command)

    def test_a_hold_is_not_asked_about(self):
        gd, calls = with_traffic("never")
        b = belief(x=60.0, y=-40.0, alt=12.0, battery=90.0)
        name, _ = gd.choose_fallback(g.GuardianView.of(b, 100.0), [("separation", "near")])
        self.assertEqual(calls, [])


class TeamTrafficTests(unittest.TestCase):
    def test_the_four_hour_case_is_refused_for_drone3(self):
        """Replayed from the record: the team's check refuses Drone2's way home, 36 s ahead -- the near-miss."""
        book = drone2_book(board())
        why = NavCore.traffic(book, D2_ROUTE, 5.0, D2_NOW, True)
        self.assertIsNotNone(why)
        self.assertIn("Drone3", why)
        self.assertIn("36 s from now", why)
        self.assertIsNone(book._flying)                          # refused: nothing announced

    def test_a_clear_way_home_is_announced(self):
        radio = board(with_drone3=False)
        book = drone2_book(radio)
        self.assertIsNone(NavCore.traffic(book, D2_ROUTE, 5.0, D2_NOW, True))
        self.assertEqual(book._flying, {"route": D2_ROUTE, "speed_mps": 5.0, "at": D2_NOW, "home": True})
        self.assertEqual(radio.board.get("Drone2", {}).get("reserved", {}).get("route"), D2_ROUTE)

    def test_once_announced_a_teammate_plans_round_it(self):
        """Drone3 asking for its way home AFTER Drone2's is on the board is refused -- both directions are covered."""
        radio = board(with_drone3=False)
        book = drone2_book(radio)
        NavCore.traffic(book, D2_ROUTE, 5.0, D2_NOW, True)
        radio.link("Drone2").post({"at": D2_NOW, "x": 180.1, "y": -53.6, "altitude_m": 22.0, "airborne": True,
                                   "doing": "holding", "flying": book._flying})
        radio.link("Drone3").post({"at": D2_NOW, "x": D3_NOW[0], "y": D3_NOW[1], "altitude_m": D3_NOW[2],
                                   "airborne": True, "doing": "hovering", "flying": None})
        why = radio.link("Drone3").conflict(drone3_rest(D2_NOW), 5.0, D2_NOW, home=True)
        self.assertIsNotNone(why)
        self.assertIn("Drone2", why)

    def test_no_team_no_question(self):
        self.assertIsNone(NavCore.traffic(SimpleNamespace(team=None, _flying=None), D2_ROUTE, 5.0, D2_NOW, True))


def math_dist(a, b):
    return math.dist(a, b)


if __name__ == "__main__":
    unittest.main()
