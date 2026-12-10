"""NAV-04's analysis, written before any of its runs (2026-12-07): each arm against the temperature-0 run of the same
cell, as the plan fixes it.

    python scripts/nav04_analysis.py search_index.jsonl [--out report.md]

Reads the run index (`scripts/search_index.py`, its `.jsonl`). Nothing here is tuned on NAV-04's results: the plan
(NAV-04 sections 3 and 4) was written first, and this script before the first of its runs.

THE ARMS, as the index records them
    A  finder == "near"          the finder waits within sight, its spot left free
    B  point_routes              the points beside teammates come with their routes
    C  lookups_on                look-ups over MCP before the answer
    An arm run is paired with the BASELINE of its cell: the same town, scenario and mode, temperature 0, no arm, the
    same engine. A cell flown more than once on either side is not paired (it is reported); a run of a cell with no
    baseline is reported too.

THE MEASURES, per arm (and per mode within it)
    met                     McNemar's exact test on the pairs (two-sided binomial on the discordant pairs) [1]
    deliberate              a run confirmed by the model flying to a point beside the truck or to its spot (not by
                            passing, not by the rule's fallback); a run never confirmed is not deliberate. McNemar
    find_to_confirm_s       Wilcoxon's signed-rank test, exact, on the pairs where both confirmed [2]
    at_spot_share           the teammates' answers after the find that aimed at the truck's spot, as a share
    corrected_share         choices that needed a second answer
    THE MODEL'S TIME, apart (AUV-12F): asks, median and longest seconds, look-ups per choice (arm C)

Every arm is reported, whatever it shows. With few misses in the baselines a real change may not reach significance;
the counts and the size of the difference are given, not only p.

[1] McNemar, Q. (1947), Psychometrika 12(2), 153-157. [2] Wilcoxon, F. (1945), Biometrics Bulletin 1(6), 80-83.
"""

from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
from collections import defaultdict
from typing import Any, Callable

TOWNS = ("Town01", "Town03", "Town04")       # the plan's cells (NAV-04 section 3): these towns, scenarios 0-9 ...
PLANNED_MODES = {"A (finder near)": ("none", "talk", "talk_plan"),           # ... and each arm's own modes
                 "B (routes to the points)": ("talk_plan",),
                 "C (look-ups over MCP)": ("talk",)}
ARMS: dict[str, Callable[[dict[str, Any]], bool]] = {
    "A (finder near)": lambda r: r.get("finder") == "near",
    "B (routes to the points)": lambda r: bool(r.get("point_routes")),
    "C (look-ups over MCP)": lambda r: bool(r.get("lookups_on")),
}


def planned(arm_name: str, r: dict[str, Any]) -> bool:
    """A run in one of the plan's cells for that arm. Anything else (arm C's first check in Town02, say) is reported
    apart and never scored (added 2026-12-07, before any NAV-04 run)."""
    modes = PLANNED_MODES.get(arm_name)
    return modes is None or (r.get("town") in TOWNS and r.get("mode") in modes
                             and isinstance(r.get("scenario"), int) and 0 <= r["scenario"] <= 9)
DELIBERATE = ("point beside", "the truck's spot")


# ----------------------------------------------------------------- the tests, exact, standard library only

def mcnemar_exact(b: int, c: int) -> float:
    """Two-sided exact McNemar: the discordant pairs b (only the arm met) and c (only the baseline), under H0 each
    split 1/2. p = min(1, 2 P(X <= min(b, c))), X ~ Binomial(b + c, 1/2); 1.0 with no discordant pair."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def wilcoxon_exact(diffs: list[float]) -> tuple[float, float, int]:
    """Wilcoxon's signed-rank test, two-sided, exact: zero differences dropped (Wilcoxon's own rule); ties given their
    average rank; the null distribution of W+ by counting every sign assignment (on doubled ranks, so whole numbers).
    Returns (W+, p, n used)."""
    d = [x for x in diffs if x != 0]
    n = len(d)
    if n == 0:
        return 0.0, 1.0, 0
    order = sorted(range(n), key=lambda i: abs(d[i]))
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and abs(d[order[j + 1]]) == abs(d[order[i]]):
            j += 1
        for k in range(i, j + 1):
            ranks[order[k]] = (i + j) / 2 + 1
        i = j + 1
    two = [int(round(2 * r)) for r in ranks]
    w_plus2 = sum(t for t, x in zip(two, d) if x > 0)
    counts = {0: 1}                                         # sum of doubled ranks -> number of sign assignments
    for t in two:
        nxt: dict[int, int] = defaultdict(int)
        for s, m in counts.items():
            nxt[s] += m
            nxt[s + t] += m
        counts = nxt
    total = 2 ** n
    mean2 = sum(two) / 2
    dev = abs(w_plus2 - mean2)
    extreme = sum(m for s, m in counts.items() if abs(s - mean2) >= dev - 1e-9)
    return w_plus2 / 2, min(1.0, extreme / total), n


# ----------------------------------------------------------------- pairing

def cell(r: dict[str, Any]) -> tuple:
    return (r["town"], r["scenario"], r["mode"], r.get("engine") or "ollama")


def is_baseline(r: dict[str, Any]) -> bool:
    return (r.get("temperature") in (0, 0.0, None) and r.get("finder", "over") == "over"
            and not r.get("point_routes") and not r.get("lookups_on"))


def deliberate(r: dict[str, Any]) -> bool:
    return r.get("confirmed_how") in DELIBERATE and not r.get("confirmed_by_rule")


def pairs_for(rows: list[dict[str, Any]], arm: Callable[[dict[str, Any]], bool],
              arm_at_zero: bool = True) -> tuple[list, list, list]:
    """(pairs, arm cells flown twice or with two baselines, arm runs without a baseline). NAV-04's arms are flown at
    temperature 0 (`arm_at_zero`); off only to run the pipeline on a stand-in arm."""
    base: dict[tuple, list] = defaultdict(list)
    for r in rows:
        if is_baseline(r):
            base[cell(r)].append(r)
    mine: dict[tuple, list] = defaultdict(list)
    for r in rows:
        if arm(r) and (not arm_at_zero or r.get("temperature") in (0, 0.0, None)):
            mine[cell(r)].append(r)
    pairs, doubled, lonely = [], [], []
    for k, runs in sorted(mine.items(), key=lambda kv: tuple(str(x) for x in kv[0])):
        if not base.get(k):
            lonely += [r["run"] for r in runs]
        elif len(runs) > 1 or len(base[k]) > 1:
            doubled.append(k)
        else:
            pairs.append((runs[0], base[k][0]))
    return pairs, doubled, lonely


# ----------------------------------------------------------------- the report

def _share(num: float, den: float) -> str:
    return "--" if not den else f"{100.0 * num / den:.1f} %"


def compare(pairs: list[tuple[dict, dict]]) -> dict[str, Any]:
    n = len(pairs)
    a_met = sum(a["met"] for a, _ in pairs)
    b_met = sum(b["met"] for _, b in pairs)
    only_a = sum(a["met"] and not b["met"] for a, b in pairs)
    only_b = sum(b["met"] and not a["met"] for a, b in pairs)
    a_del = sum(deliberate(a) for a, _ in pairs)
    b_del = sum(deliberate(b) for _, b in pairs)
    del_a = sum(deliberate(a) and not deliberate(b) for a, b in pairs)
    del_b = sum(deliberate(b) and not deliberate(a) for a, b in pairs)
    both = [(a, b) for a, b in pairs if a.get("find_to_confirm_s") is not None and b.get("find_to_confirm_s") is not None]
    w, wp, wn = wilcoxon_exact([a["find_to_confirm_s"] - b["find_to_confirm_s"] for a, b in both])
    ftc = lambda side: statistics.median([p[side]["find_to_confirm_s"] for p in both]) if both else None  # noqa: E731
    return {"pairs": n, "met": (a_met, b_met), "met_discordant": (only_a, only_b), "met_p": mcnemar_exact(only_a, only_b),
            "deliberate": (a_del, b_del), "deliberate_discordant": (del_a, del_b), "deliberate_p": mcnemar_exact(del_a, del_b),
            "ftc_pairs": wn, "ftc_median": (ftc(0), ftc(1)), "ftc_w_plus": w, "ftc_p": wp,
            "at_spot": (sum(a.get("at_spot_answers", 0) for a, _ in pairs), sum(a.get("after_find_answers", 0) for a, _ in pairs),
                        sum(b.get("at_spot_answers", 0) for _, b in pairs), sum(b.get("after_find_answers", 0) for _, b in pairs)),
            "corrected": (sum(a.get("corrected", 0) for a, _ in pairs), sum(a.get("choices", 0) for a, _ in pairs),
                          sum(b.get("corrected", 0) for _, b in pairs), sum(b.get("choices", 0) for _, b in pairs))}


def model_time(runs: list[dict[str, Any]]) -> dict[str, Any]:
    med = [r["model_median_s"] for r in runs if r.get("model_median_s") is not None]
    return {"runs": len(runs), "asks": sum(r.get("model_asks", 0) for r in runs),
            "median_of_medians_s": round(statistics.median(med), 2) if med else None,
            "longest_s": max((r.get("model_max_s") or 0 for r in runs), default=None),
            "lookups": sum(r.get("lookups", 0) for r in runs), "choices": sum(r.get("choices", 0) for r in runs)}


def report(rows: list[dict[str, Any]], arms: dict[str, Callable] = ARMS, arm_at_zero: bool = True) -> str:
    out = ["# NAV-04: each arm against its paired temperature-0 cell", "",
           f"From {len(rows)} search runs in the index. Pairs: the same town, scenario, mode and engine; the baseline at "
           "temperature 0 with no arm.", ""]
    for name, arm in arms.items():
        inside = (lambda r, a=arm, n=name: a(r) and planned(n, r))
        outside = sorted(r["run"] for r in rows if arm(r) and not planned(name, r))
        pairs, doubled, lonely = pairs_for(rows, inside, arm_at_zero)
        out += [f"## Arm {name}", ""]
        if outside:
            out += [f"Outside the plan's cells, not scored ({len(outside)}): {', '.join(outside)}.", ""]
        if not pairs:
            out += ["No paired runs yet." + (f" Without a baseline: {', '.join(lonely)}." if lonely else ""), ""]
            continue
        modes = sorted({a["mode"] for a, _ in pairs})
        out += ["| | Pairs | Met: arm / baseline | Only arm met / only baseline | McNemar p | Deliberate: arm / baseline | "
                "McNemar p | Find to confirm, median s: arm / baseline (pairs) | Wilcoxon p | At the blocked spot: arm / baseline | "
                "Corrected: arm / baseline |", "|---|---|---|---|---|---|---|---|---|---|---|"]
        for label, sel in [("all", pairs)] + [(m, [p for p in pairs if p[0]["mode"] == m]) for m in modes]:
            c = compare(sel)
            fa, fb = c["ftc_median"]
            out.append(
                f"| {label} | {c['pairs']} | {c['met'][0]} / {c['met'][1]} | {c['met_discordant'][0]} / "
                f"{c['met_discordant'][1]} | {c['met_p']:.3f} | {c['deliberate'][0]} / {c['deliberate'][1]} | "
                f"{c['deliberate_p']:.3f} | " + ("--" if fa is None else f"{fa:g} / {fb:g} ({c['ftc_pairs']})")
                + f" | {c['ftc_p']:.3f} | {_share(c['at_spot'][0], c['at_spot'][1])} / {_share(c['at_spot'][2], c['at_spot'][3])}"
                f" | {_share(c['corrected'][0], c['corrected'][1])} / {_share(c['corrected'][2], c['corrected'][3])} |")
        a_runs, b_runs = [a for a, _ in pairs], [b for _, b in pairs]
        ta, tb = model_time(a_runs), model_time(b_runs)
        out += ["", "The model's time, apart (AUV-12F):", "",
                "| | Asks | Median of the runs' median answer, s | Longest answer, s | Look-ups per choice |", "|---|---|---|---|---|",
                f"| arm | {ta['asks']} | {ta['median_of_medians_s']} | {ta['longest_s']} | "
                f"{(ta['lookups'] / ta['choices']) if ta['choices'] else 0:.2f} |",
                f"| baseline | {tb['asks']} | {tb['median_of_medians_s']} | {tb['longest_s']} | -- |", ""]
        if doubled:
            out += [f"Not paired, a cell flown more than once: {', '.join('/'.join(map(str, k)) for k in doubled)}.", ""]
        if lonely:
            out += [f"Without a baseline yet: {', '.join(lonely)}.", ""]
    return "\n".join(out)


def _typed(v: str) -> Any:
    """A CSV cell as the .jsonl has it: True/False, a number, empty -> None, else the text."""
    if v == "":
        return None
    if v in ("True", "False"):
        return v == "True"
    try:
        f = float(v)
        return int(f) if f.is_integer() and "." not in v else f
    except ValueError:
        return v


def load(path: str) -> list[dict[str, Any]]:
    """The index as `.jsonl` or as `.csv` (the same columns)."""
    if path.endswith(".csv"):
        import csv
        with open(path, newline="", encoding="utf-8") as f:
            return [{k: (v if k in ("run", "verdict", "truck_spot", "mission", "commit") else _typed(v))
                     for k, v in row.items()} for row in csv.DictReader(f)]
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("index", help="the run index's .jsonl (scripts/search_index.py)")
    p.add_argument("--out", help="write the report here (default: print it)")
    a = p.parse_args(argv)
    text = report(load(a.index))
    if a.out:
        with open(a.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
