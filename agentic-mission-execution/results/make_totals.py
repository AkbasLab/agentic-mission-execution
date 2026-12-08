"""The homepage's totals, counted one stated way from the records in this folder (2026-12-07).

    python agentic-mission-execution/results/make_totals.py

    runs            every run record here (`*.jsonl`, `*.jsonl.gz`; not `*.progress.jsonl`)
    model choices   every choice a drone's model was asked to make: answered first time ("llm"), answered after a
                    correction ("corrected"), or flown by the rule when no answer could be used ("fallback")
    mission hours   the mission clock of every run, summed (the mock's, or CarlaAir's for a live run)

Until 2026-12-07 the homepage gave 98,795 choices and 254 hours for 167 runs, counted without a script; counted this
way, the same 167 runs give 99,661 choices and 269 hours.
"""

from __future__ import annotations

import glob
import gzip
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CHOICES = ("llm", "corrected", "fallback")


def totals(folder: str = HERE) -> dict[str, float]:
    runs, choices, seconds = 0, 0, 0.0
    for path in sorted(glob.glob(os.path.join(folder, "*.jsonl*"))):
        if ".progress." in path:
            continue
        opener = gzip.open if path.endswith(".gz") else open
        try:
            with opener(path, "rt", encoding="utf-8") as f:
                lines = [line for line in f.read().splitlines() if line.strip()]
            record = json.loads(lines[-1])
        except (OSError, ValueError, IndexError):
            continue
        if not isinstance(record, dict):
            continue
        runs += 1
        seconds += record.get("duration_s") or 0.0
        books = (record.get("each") or {}).values() or [record]
        for book in books:
            decisions = book.get("decisions")
            for entry in (decisions.get("log", []) if isinstance(decisions, dict) else []):
                choices += entry.get("kind") in CHOICES
    return {"runs": runs, "model_choices": choices, "mission_hours": round(seconds / 3600.0, 1)}


if __name__ == "__main__":
    print(json.dumps(totals()))
