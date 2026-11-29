"""Write RUNS.md, the table of every run in this folder, from the run summaries (.md) and records.

    python agentic-mission-execution/results/make_runs_index.py

Standard library only. Run it after adding a run's files here.
"""
import glob
import gzip
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    rows = []
    for md in sorted(x for x in glob.glob(os.path.join(HERE, "*.md")) if os.path.basename(x) not in ("RUNS.md", "README.md")):
        t = open(md, encoding="utf-8").read()
        base = os.path.basename(md)[:-3]
        m = re.match(r"(nav-agent|nav-flight|nav-team|speed-test)-(airsim|mock)-(\d{8})-(\d{6})-?(.*)", base)
        if not m:
            continue
        kind, sim, day, hhmm, label = m.groups()
        v = re.search(r"(?:Mission|Flight): (MET|NOT MET)", t)
        verdict = v.group(1) if v else "--"
        if "Stopped at" in t and "on purpose" in t:       # --stop-at-s: judged on the stretch flown, not MET or NOT MET
            verdict = "cut " + re.search(r"Stopped at (\d+) s", t).group(1) + " s"
        elif verdict == "NOT MET" and "the model gave no reply" in t:
            verdict = "NOT MET (a model server failed)"
        drones = re.search(r"(\d) drones", t)
        nd = drones.group(1) if drones else ("1" if kind != "nav-team" else "")
        pol = re.search(r"policy `(\w+)`", t)
        low = vis = ""
        rec = next((os.path.join(HERE, base + e) for e in (".jsonl.gz", ".jsonl") if os.path.exists(os.path.join(HERE, base + e))), None)
        if rec and kind == "nav-team":
            try:
                op = gzip.open if rec.endswith(".gz") else open
                r = json.loads(op(rec, "rt", encoding="utf-8").readline())
                lows = [e["book"]["battery"]["lowest"] for e in r["each"].values() if "battery" in e.get("book", {})]
                low = f"{min(lows):.1f}" if lows else ""
                vis = str(sum(p["visits"] for p in r["visits"].values())) if isinstance(r.get("visits"), dict) else ""
            except (OSError, ValueError, KeyError):
                pass
        date = f"{day[:4]}-{day[4:6]}-{day[6:]} {hhmm[:2]}:{hhmm[2:4]}"
        rows.append((date, kind, "live" if sim == "airsim" else "mock", nd, pol.group(1) if pol else "", label or "--",
                     verdict, low, vis, os.path.basename(md)))
    rows.sort()
    met = sum(1 for r in rows if r[6] == "MET")
    nm = sum(1 for r in rows if r[6].startswith("NOT MET"))
    lines = ["# Every run", "",
             f"All {len(rows)} runs of Agentic Mission Execution, oldest first, generated from the summaries in this folder "
             "by `make_runs_index.py`.",
             "Each has its record (`.jsonl.gz`, or `.jsonl` for the early ones) beside its summary (`.md`). *live* = flown in "
             "CarlaAir;",
             "*mock* = the mock simulator, the model on Vega or the rule policy. What each run tested and found is in",
             "the [chapters](../README.md#the-story-chapter-by-chapter), in date order.", "",
             "| When | Kind | Where | Drones | Policy | Label | Verdict | Lowest battery % | Team visits | Summary |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for d, k, s, n, p, lab, v, low, vis, md in rows:
        lines.append(f"| {d} | {k} | {s} | {n} | {p} | {lab} | {'**' + v + '**' if v.startswith('NOT MET') else v} | {low} | {vis} | "
                     f"[summary]({md}) |")
    lines += ["", f"{met} MET, {nm} NOT MET, {len(rows) - met - nm} without a mission verdict (speed tests, and runs stopped early on purpose)."]
    open(os.path.join(HERE, "RUNS.md"), "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    print(len(rows), met, nm)


if __name__ == "__main__":
    main()
