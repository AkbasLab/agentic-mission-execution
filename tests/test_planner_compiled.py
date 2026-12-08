"""Freeze v26 (2026-11-29): the compiled planner finds exactly the plain planner's routes, quicker.

Live, a drone plans from wherever it is, so each search must be quick itself (the first live team flights hovered
80-100 s after take-off while four drones searched in plain Python). Where Numba is installed the search and the
line test run compiled with the same steps; these tests plan the same routes both ways, in one process, and require
every one identical. Without Numba they are skipped: then only the plain code runs.
"""

from __future__ import annotations

import os
import random
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import agentic_nav.planner3d as p3  # noqa: E402
from agentic_nav.places import make_places  # noqa: E402
from agentic_uav.control.static_nav import NoRouteError, StaticNav, parse_static_map  # noqa: E402
from agentic_uav.experiments.runner import load_toml  # noqa: E402


@unittest.skipUnless(p3.numba is not None, "Numba is not installed: only the plain planner runs")
class CompiledIsThePlainPlannerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = os.path.join(ROOT, "configs", "staticmap", "town10hd.toml")
        cls.navs = {t: StaticNav(parse_static_map(load_toml(path), path), traffic=t) for t in (False, True)}

    def both(self, nav, work):
        out = {}
        for compiled in (False, True):
            p3.COMPILED = compiled
            try:
                out[compiled] = work(nav)
            finally:
                p3.COMPILED = True
        return out[False], out[True]

    def test_every_route_is_the_same_from_anywhere(self):
        for traffic, nav in self.navs.items():
            places = make_places(nav, 60.0)
            pts = [(p.x, p.y, p.altitude_m) for _, p in sorted(places.items())]
            rnd = random.Random(29)
            starts = [(rnd.uniform(-4, 4), rnd.uniform(-2, 14), 5.0)] + [
                (p[0] + rnd.uniform(-3, 3), p[1] + rnd.uniform(-3, 3), p[2] + rnd.uniform(0, 3)) for p in rnd.sample(pts, 3)]
            jobs = [(s, g, v) for s in starts for g in rnd.sample(pts, 4) for v in (3.0, 8.0)]

            def plan(n):
                out = []
                for s, g, v in jobs:
                    try:
                        out.append(n.route(s, g, v))
                    except NoRouteError as exc:
                        out.append(str(exc))
                return out
            plain, compiled = self.both(nav, plan)
            with self.subTest(traffic=traffic):
                self.assertEqual(compiled, plain)

    def test_every_line_test_is_the_same(self):
        nav = self.navs[False]
        rnd = random.Random(3)
        tracks = [[(rnd.uniform(-50, 300), rnd.uniform(-300, 50), rnd.uniform(2, 40)) for _ in range(3)] for _ in range(400)]
        plain, compiled = self.both(nav, lambda n: [tuple(n.problems(t, 5.0)) for t in tracks])
        self.assertEqual(compiled, plain)

    def test_the_tables_are_built_once_per_grid(self):
        nav = self.navs[False]
        a = p3._Space(nav.grid, (0, 0, 5), (1, 1, 5), -1.6, 38.4, 2.0, 2.0, 2.0)
        b = p3._Space(nav.grid, (5, 5, 5), (9, 9, 5), -1.6, 38.4, 2.0, 2.0, 2.0)
        self.assertIs(a.low_array, b.low_array)
        self.assertIs(a.need, b.need)


if __name__ == "__main__":
    unittest.main()
