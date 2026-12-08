"""One row per team-search run: its conditions, its outcome, how it was confirmed, and the model's time (2026-12-07).

    python scripts/search_index.py RUNS_DIR [RUNS_DIR ...] --out search_index.csv

Reads every run record (`nav-team-*.jsonl`, not `*.progress.jsonl`) that holds a search, and writes a CSV (and the same
rows as JSON lines beside it, `.jsonl`). Nothing is changed in the records. Every later comparison -- modes, towns,
temperatures, NAV-04's arms -- reads this one table instead of each run file (Aditya, 12-07: "we have all the data from
all the different kind of conditional runs").

THE COLUMNS
    run, started, commit, engine          the record's file stem, its start, the code's commit, "ollama" or the other
    mission, town, scenario, truck_spot   the mission's name, its town (Town10HD when the name has none), the search
                                          seed (the scenario: where the truck is), the spot it is at
    mode, temperature, sampling_seed      what each drone knew of the others; the model's temperature and seed
    finder, point_routes, lookups         NAV-04's arms A, B, C ("over"/False/False: as before)
    met, verdict                          the judgement, and its words
    found_by, found_at_s, confirmed_by, confirmed_at_s, find_to_confirm_s
    confirmed_how                         the confirmer's last destination flown before it saw the truck (NAV-02
                                          Finding 8): "point beside" ([x, y]), "the truck's spot", "passing" (on its
                                          way to another spot), "" when never confirmed
    confirmed_by_rule                     that destination was the rule's (a fallback), not the model's
    after_find_answers, at_spot_answers   the teammates' answers after the find (refused ones too), and how many of
                                          them aimed at the truck's spot (refused while the finder holds over it)
    spots_searched, searched_twice, messages
    choices, corrected, fallback          model choices, those needing a second answer, and those the rule made
    lookups                               look-ups made (arm C)
    model_asks, model_median_s, model_max_s, model_tokens
                                          THE MODEL'S TIME, kept apart from the team's (AUV-12F)
    mission_s                             the mock's clock at the end
"""

from __future__ import annotations

import argparse
import csv
import glob
import json
import os
import re
import statistics
import sys
from typing import Any

COLUMNS = ["run", "started", "commit", "engine", "mission", "town", "scenario", "truck_spot", "mode", "temperature",
           "sampling_seed", "finder", "point_routes", "lookups_on", "met", "verdict", "found_by", "found_at_s",
           "confirmed_by", "confirmed_at_s", "find_to_confirm_s", "confirmed_how", "confirmed_by_rule",
           "after_find_answers", "at_spot_answers", "spots_searched", "searched_twice",
           "messages", "choices", "corrected", "fallback", "lookups", "model_asks", "model_median_s", "model_max_s",
           "model_tokens", "mission_s"]
MODEL_KINDS = ("llm", "corrected", "fallback")


def confirmed_how(d: dict[str, Any]) -> tuple[str, bool]:
    s = d["search"]
    who, at = s.get("confirmed_by"), s.get("confirmed_at_s")
    if not who or at is None:
        return "", False
    log = d["each"][who]["decisions"]["log"]
    gone = [x for x in log if x.get("kind") in MODEL_KINDS + ("rule",) and x.get("tool") == "go_to"
            and x.get("at", 1e18) <= at]
    target = (gone[-1].get("parameters") or {}).get("target") if gone else None
    rule = bool(gone) and gone[-1].get("kind") in ("fallback", "rule")
    if isinstance(target, list):
        return "point beside", rule
    if target == s.get("truck_spot"):
        return "the truck's spot", rule
    return "passing", rule


def after_find(d: dict[str, Any]) -> tuple[int, int]:
    """The teammates' answers after the find, refused ones too, and those aiming at the truck's spot."""
    s = d["search"]
    finder, at, spot = s.get("found_by"), s.get("found_at_s"), s.get("truck_spot")
    if not finder or at is None:
        return 0, 0
    answers = at_spot = 0
    for drone, e in d["each"].items():
        if drone == finder:
            continue
        for x in e["decisions"].get("log", []):
            if x.get("kind") not in MODEL_KINDS or x.get("at", -1) < at:
                continue
            for r in x.get("replies", []):
                try:
                    reply = json.loads(r)
                except (TypeError, ValueError):
                    continue
                if not isinstance(reply, dict):
                    continue
                answers += 1
                at_spot += (reply.get("parameters") or {}).get("target") == spot
    return answers, at_spot


def row(path: str, d: dict[str, Any]) -> dict[str, Any]:
    s, llm, mission = d["search"], d.get("llm") or {}, d.get("mission") or {}
    opts = ((llm.get("model") or {}).get("options") or {})
    name = mission.get("name", "")
    town = re.search(r"town0\d", name)
    log = [x for e in d["each"].values() for x in e["decisions"].get("log", [])]
    chosen = [x for x in log if x.get("kind") in MODEL_KINDS]
    latencies = [v for x in log for v in x.get("latency_s", [])]
    tokens = sum(x.get("tokens", 0) for x in log if isinstance(x.get("tokens"), int))
    found, conf = s.get("found_at_s"), s.get("confirmed_at_s")
    how, by_rule = confirmed_how(d)
    answers, at_spot = after_find(d)
    return {
        "run": os.path.basename(path)[:-len(".jsonl")], "started": d.get("t"), "commit": (d.get("code") or {}).get("commit"),
        "engine": llm.get("engine") or d.get("ask") or "", "mission": name, "town": town.group(0).capitalize() if town else "Town10HD",
        "scenario": s.get("seed"), "truck_spot": s.get("truck_spot"), "mode": s.get("info"),
        "temperature": opts.get("temperature"), "sampling_seed": llm.get("seed"),
        "finder": s.get("finder", "over"), "point_routes": bool(s.get("point_routes")), "lookups_on": bool(s.get("lookups")),
        "met": bool(d.get("met")), "verdict": d.get("verdict"),
        "found_by": s.get("found_by") or "", "found_at_s": found, "confirmed_by": s.get("confirmed_by") or "",
        "confirmed_at_s": conf, "find_to_confirm_s": None if found is None or conf is None else round(conf - found, 1),
        "confirmed_how": how, "confirmed_by_rule": by_rule, "after_find_answers": answers,
        "at_spot_answers": at_spot, "spots_searched": s.get("spots_searched"),
        "searched_twice": s.get("spots_searched_more_than_once"), "messages": s.get("texts_sent"),
        "choices": len(chosen), "corrected": sum(x.get("kind") == "corrected" for x in chosen),
        "fallback": sum(x.get("kind") == "fallback" for x in chosen),
        "lookups": sum(len(x.get("lookups", [])) for x in log),
        "model_asks": len(latencies), "model_median_s": round(statistics.median(latencies), 3) if latencies else None,
        "model_max_s": round(max(latencies), 3) if latencies else None, "model_tokens": tokens,
        "mission_s": d.get("duration_s")}


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("dirs", nargs="+")
    p.add_argument("--out", required=True)
    a = p.parse_args(argv)
    rows, skipped = [], []
    for folder in a.dirs:
        for path in sorted(glob.glob(os.path.join(folder, "nav-team-*.jsonl"))):
            if path.endswith(".progress.jsonl"):
                continue
            try:
                with open(path, encoding="utf-8") as f:
                    d = json.loads(f.read())
            except (OSError, ValueError) as exc:
                skipped.append(f"{path}: {exc.__class__.__name__}")
                continue
            if isinstance(d, dict) and d.get("search"):
                rows.append(row(path, d))
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COLUMNS)
        w.writeheader()
        w.writerows(rows)
    with open(os.path.splitext(a.out)[0] + ".jsonl", "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    print(f"{len(rows)} search runs -> {a.out}" + (f"; {len(skipped)} unreadable" if skipped else ""))
    for s in skipped[:10]:
        print("  skipped", s, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
