#!/usr/bin/env python3
"""The replay of recorded asks (scripts/replay_asks.py) rebuilds exactly what was asked, or skips it.

    python -m unittest tests.test_replay_asks
"""

import gzip
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import replay_asks as r  # noqa: E402
from agentic_nav.nav_policy import TEAM_COMMAND_SYSTEM, TEAM_SYSTEM, digest, render  # noqa: E402

REPLY = '{"selected_tool": "go_to", "parameters": {"target": "P02", "speed_mps": 5.0}}'


def record(context, system=TEAM_SYSTEM, digest_of=None, **extra):
    rec = {"kind": "llm", "at": 1.0, "drone": "Drone1", "context": context, "replies": [REPLY],
           "prompt_digest": digest(render(digest_of or context, system))}
    rec.update(extra)
    return rec


class ReplayTests(unittest.TestCase):
    def write(self, recs, gz=False):
        fd, path = tempfile.mkstemp(suffix=".progress.jsonl" + (".gz" if gz else ""))
        os.close(fd)
        self.addCleanup(os.remove, path)
        with (gzip.open if gz else open)(path, "wt", encoding="utf-8") as f:
            for rec in recs:
                f.write(json.dumps(rec) + "\n")
        return path

    def test_rebuilt_exactly_from_either_team_system(self):
        path = self.write([record({"a": 1}), record({"b": 2}, TEAM_COMMAND_SYSTEM)])
        asks = r.recorded_asks(path, 10)
        self.assertEqual([a["messages"][0]["content"] for a in asks], [TEAM_SYSTEM, TEAM_COMMAND_SYSTEM])
        self.assertEqual(asks[0]["then"], REPLY)

    def test_a_record_that_cannot_be_rebuilt_is_skipped(self):
        path = self.write([record({"a": 1}, digest_of={"a": 2}), {"kind": "procedural", "at": 0.5},
                           record({"c": 3}, replies=[])])
        self.assertEqual(r.recorded_asks(path, 10), [])

    def test_gzip_and_the_first_n(self):
        path = self.write([record({"i": i}) for i in range(5)], gz=True)
        self.assertEqual(len(r.recorded_asks(path, 3)), 3)

    def test_the_choice_compared(self):
        self.assertEqual(r.choice(REPLY), ("go_to", '{"speed_mps": 5.0, "target": "P02"}'))
        self.assertEqual(r.choice("not json"), (None, None))


if __name__ == "__main__":
    unittest.main()
