"""The map track's manifests: a temperature above 0 only with a declared deviation from rule 12.7 (NAV-03).

    python -m unittest tests.test_nav_llm

Written for pytest on 2026-12-07 (3bd7916), which neither the laptop nor Vega has, so the suite could not import it;
the same twelve checks in unittest (2026-12-07 evening).
"""

from __future__ import annotations

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav.nav_llm import load_nav_llm, parse_nav_llm  # noqa: E402
from agentic_uav.experiments.llm import load_llm, parse_llm  # noqa: E402

BASE = {"model": {"name": "llama3.3:70b", "digest": "a" * 64},
        "options": {"temperature": 0, "seed": 0, "num_ctx": 16384, "num_predict": 400},
        "call": {"timeout_s": 60.0}}
DEV = {"from": "12.7", "reason": "the temperature study", "approved": "Aditya, 2026-12-07"}


def warm(t, **extra):
    return {**BASE, "options": {**BASE["options"], "temperature": t}, **extra}


class NavLlmTests(unittest.TestCase):
    def test_the_frozen_loader_still_refuses_any_temperature_but_zero(self):
        with self.assertRaisesRegex(ValueError, "12.7"):
            parse_llm(warm(0.3))
        with self.assertRaises(ValueError):
            load_llm("nav16k-t03")            # the study's manifests are not for the phases' loader

    def test_without_a_deviation_it_loads_exactly_as_the_frozen_loader(self):
        config, dev = parse_nav_llm(BASE)
        self.assertIsNone(dev)
        self.assertEqual(config, parse_llm(BASE))
        with self.assertRaisesRegex(ValueError, "12.7"):
            parse_nav_llm(warm(0.7))           # no deviation: refused, as before

    def test_a_declared_deviation_allows_a_temperature_above_zero(self):
        config, dev = parse_nav_llm(warm(0.3, deviation=DEV))
        self.assertEqual((config.options["temperature"], dev), (0.3, DEV))
        self.assertEqual({k: v for k, v in config.options.items() if k != "temperature"},
                         {k: v for k, v in BASE["options"].items() if k != "temperature"})

    def test_a_malformed_deviation_is_refused(self):
        for bad in ({"from": "12.7", "reason": "x"},                                 # missing approved
                    {"from": "12.7", "reason": "", "approved": "y"},                 # empty
                    {"from": "12.6", "reason": "x", "approved": "y"},                # another rule
                    {"from": "12.7", "reason": "x", "approved": "y", "extra": "z"}):  # unknown key
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                parse_nav_llm(warm(0.3, deviation=bad))

    def test_a_deviation_needs_a_temperature_above_zero_and_at_most_two(self):
        for t in (0, -0.1, 2.5):
            with self.subTest(t=t), self.assertRaises(ValueError):
                parse_nav_llm(warm(t, deviation=DEV))

    def test_the_rest_is_still_checked_by_the_frozen_loader(self):
        bad = warm(0.3, deviation=DEV)
        bad["options"] = {**bad["options"], "top_k": 40}
        with self.assertRaisesRegex(ValueError, "options"):
            parse_nav_llm(bad)

    def test_the_study_manifests_differ_from_nav16k_only_in_temperature(self):
        base, _ = load_nav_llm("nav16k")
        for name, t in (("nav16k-t03", 0.3), ("nav16k-t07", 0.7)):
            with self.subTest(name=name):
                config, dev = load_nav_llm(name)
                self.assertTrue(dev and dev["from"] == "12.7")
                self.assertEqual(config.options, {**base.options, "temperature": t})
                self.assertEqual((config.model, config.digest, config.timeout_s),
                                 (base.model, base.digest, base.timeout_s))


if __name__ == "__main__":
    unittest.main()
