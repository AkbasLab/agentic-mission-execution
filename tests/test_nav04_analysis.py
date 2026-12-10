"""NAV-04's analysis (scripts/nav04_analysis.py), written before its runs: the exact tests against values worked by
hand, the pairing of an arm with its cell's baseline, and the report on the index as it stands (2026-12-07).

    python -m unittest tests.test_nav04_analysis
"""

from __future__ import annotations

import math
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import nav04_analysis as N  # noqa: E402

INDEX = os.path.join(ROOT, "agentic-mission-execution", "results", "search_index.csv")


def run(name, town="Town01", scen=2, mode="talk", met=True, how="passing", ftc=100.0, **kw):
    r = {"run": name, "town": town, "scenario": scen, "mode": mode, "engine": "ollama", "temperature": 0,
         "finder": "over", "point_routes": False, "lookups_on": False, "met": met, "confirmed_how": how if met else "",
         "confirmed_by_rule": False, "find_to_confirm_s": ftc if met else None, "at_spot_answers": 0,
         "after_find_answers": 10, "corrected": 1, "choices": 10, "model_asks": 12, "model_median_s": 5.0,
         "model_max_s": 9.0, "lookups": 0}
    r.update(kw)
    return r


class ExactTests(unittest.TestCase):
    def test_mcnemar_by_hand(self):
        self.assertAlmostEqual(N.mcnemar_exact(10, 2), 2 * 79 / 4096)       # P(X <= 2 | 12, 1/2) = (1+12+66)/4096
        self.assertEqual(N.mcnemar_exact(0, 0), 1.0)
        self.assertEqual(N.mcnemar_exact(3, 3), 1.0)
        self.assertAlmostEqual(N.mcnemar_exact(5, 0), 2 / 32)
        self.assertEqual(N.mcnemar_exact(2, 10), N.mcnemar_exact(10, 2))     # two-sided

    def test_wilcoxon_by_hand(self):
        w, p, n = N.wilcoxon_exact([1, 2, 3, 4, 5])                          # all positive: 1 of 32 each tail
        self.assertEqual((w, n), (15.0, 5))
        self.assertAlmostEqual(p, 2 / 32)
        w, p, n = N.wilcoxon_exact([1, -2, 3, 0, 0])                         # zeros dropped
        self.assertEqual((w, n), (4.0, 3))                                   # ranks 1, 2, 3; W+ = 1 + 3
        self.assertAlmostEqual(p, 6 / 8)                                     # W+ over 8 signs: 0,1,2,3,3,4,5,6; 6 are >= 1 from 3
        w, p, n = N.wilcoxon_exact([2, -2, 2, 2])                            # ties: every rank 2.5
        self.assertEqual((w, n), (7.5, 4))
        self.assertAlmostEqual(p, 10 / 16)                                   # |W+ - 5| >= 2.5: 0,1,3,4 positives
        self.assertEqual(N.wilcoxon_exact([]), (0.0, 1.0, 0))

    def test_wilcoxon_matches_the_normal_approximation_when_n_is_large(self):
        d = [((i * 37) % 11) - 4.5 + 0.01 * i for i in range(40)]
        w, p, n = N.wilcoxon_exact(d)
        mean, sd = n * (n + 1) / 4, math.sqrt(n * (n + 1) * (2 * n + 1) / 24)
        z = (w - mean) / sd
        approx = math.erfc(abs(z) / math.sqrt(2))
        self.assertAlmostEqual(p, approx, delta=0.02)


class PairingTests(unittest.TestCase):
    def test_an_arm_run_meets_its_own_cells_baseline_only(self):
        rows = [run("b1"), run("b2", mode="none"), run("b3", scen=5),
                run("a1", finder="near", met=True, how="point beside", ftc=40.0),
                run("a2", mode="none", finder="near"),
                run("a3", scen=9, finder="near"),                            # no baseline for scenario 9
                run("t1", temperature=0.3)]                                  # not a baseline: temperature
        pairs, doubled, lonely = N.pairs_for(rows, N.ARMS["A (finder near)"])
        self.assertEqual(sorted((a["run"], b["run"]) for a, b in pairs), [("a1", "b1"), ("a2", "b2")])
        self.assertEqual(lonely, ["a3"])
        self.assertEqual(doubled, [])
        c = N.compare(pairs)
        self.assertEqual(c["deliberate"], (1, 0))
        self.assertEqual(c["ftc_pairs"], 1)                                 # a2/b2 tie (100 s each): dropped

    def test_a_cell_flown_twice_is_reported_not_paired(self):
        rows = [run("b1"), run("a1", lookups_on=True), run("a2", lookups_on=True)]
        pairs, doubled, lonely = N.pairs_for(rows, N.ARMS["C (look-ups over MCP)"])
        self.assertEqual((pairs, lonely), ([], []))
        self.assertEqual(doubled, [("Town01", 2, "talk", "ollama")])

    def test_deliberate_is_the_models_point_or_spot_never_a_pass_or_the_rule(self):
        self.assertTrue(N.deliberate(run("x", how="point beside")))
        self.assertTrue(N.deliberate(run("x", how="the truck's spot")))
        self.assertFalse(N.deliberate(run("x", how="passing")))
        self.assertFalse(N.deliberate(run("x", how="point beside", confirmed_by_rule=True)))
        self.assertFalse(N.deliberate(run("x", met=False)))

    def test_runs_outside_the_plans_cells_are_reported_never_scored(self):
        rows = [run("b1", town="Town02", mode="talk"), run("p1", town="Town02", mode="talk", lookups_on=True),
                run("b2", mode="none"), run("p2", mode="none", lookups_on=True),           # C is planned for talk only
                run("b3"), run("c1", lookups_on=True)]
        text = N.report(rows)
        self.assertIn("Outside the plan's cells, not scored (2): p1, p2.", text)
        section = text[text.index("## Arm C"):]
        self.assertIn("| all | 1 |", section)                              # c1 with b3 only

    def test_met_and_misses_counted_both_ways(self):
        rows = [run("b1", met=False), run("b2", scen=3), run("a1", finder="near"), run("a2", scen=3, finder="near", met=False)]
        c = N.compare(N.pairs_for(rows, N.ARMS["A (finder near)"])[0])
        self.assertEqual((c["met"], c["met_discordant"]), ((1, 1), (1, 1)))
        self.assertEqual(c["met_p"], 1.0)


class IndexTests(unittest.TestCase):
    @unittest.skipUnless(os.path.exists(INDEX), "the run index is not in this checkout")
    def test_the_index_as_it_stands_has_no_arm_runs_and_the_report_says_so(self):
        rows = N.load(INDEX)
        self.assertGreater(len(rows), 200)
        self.assertTrue(all(isinstance(r["met"], bool) for r in rows))
        text = N.report(rows)
        self.assertEqual(text.count("No paired runs yet."), 3)

    @unittest.skipUnless(os.path.exists(INDEX), "the run index is not in this checkout")
    def test_the_pipeline_runs_end_to_end_on_a_stand_in_arm(self):
        """The temperature runs at 0.3, sampling seed 1, stand in for an arm, to run every step on real rows (nothing
        is concluded from it: the temperature study has its own rule, NAV-03)."""
        rows = N.load(INDEX)
        text = N.report(rows, {"stand-in": lambda r: r.get("temperature") == 0.3 and r.get("sampling_seed") == 1},
                        arm_at_zero=False)
        self.assertIn("## Arm stand-in", text)
        self.assertIn("| all |", text)
        self.assertIn("The model's time, apart (AUV-12F)", text)


if __name__ == "__main__":
    unittest.main()
