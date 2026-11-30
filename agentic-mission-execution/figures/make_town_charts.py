"""The six-town charts: the model team against the rule team in every exported CARLA town, first 6,000 s.

    python agentic-mission-execution/figures/make_town_charts.py

Standard library only. Reads results/towns6.json (scored from the run records, both teams cut at 6,000 s and counted
one way; each town's record files are named in it) and writes, in light and dark, into this folder:
  towns-visits-{light,dark}.svg   team visits, model and rule, each town
  towns-wait-{light,dark}.svg     the longest any watched place went without a visit, model and rule, each town
Colours: categorical slots 1 and 2 of the reference data-viz palette (blue: model, orange: rule), checked for
colour-blindness in both modes; every bar carries its value, so colour is never the only key.
"""
import json
import os
from html import escape

from make_progress_charts import TEXT, THEMES, W, Svg

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "results", "towns6.json")
ORDER = ["Town01", "Town02", "Town03", "Town04", "Town05", "Town10HD"]
PAL = {"light": dict(model="#2a78d6", rule="#eb6834"), "dark": dict(model="#3987e5", rule="#d95926")}
H6 = 540
L6, R6, T6, B6 = 84, 22, 162, 104


def bar(svg, x, y0, y1, w, fill, tip):
    """A bar from the baseline y0 up to y1, its top rounded 4 px, a 2 px surface gap left by its width."""
    r = min(4.0, w / 2, max(0.0, y0 - y1))
    d = (f"M{x:.1f},{y0:.1f} L{x:.1f},{y1 + r:.1f} Q{x:.1f},{y1:.1f} {x + r:.1f},{y1:.1f} "
         f"L{x + w - r:.1f},{y1:.1f} Q{x + w:.1f},{y1:.1f} {x + w:.1f},{y1 + r:.1f} L{x + w:.1f},{y0:.1f} Z")
    svg.add(f'<path d="{d}" fill="{fill}"><title>{escape(tip)}</title></path>')


def chart(rows, th, pal, key, fmt, top, ticks, title, sub, note, out, extra=None):
    svg = Svg(th, H6)
    y = lambda v: T6 + (top - v) / top * (H6 - T6 - B6)
    for v in ticks:
        svg.line(L6, y(v), W - R6, y(v), th["grid"])
        svg.text(L6 - 8, y(v) + 4, fmt(v), 11, th["muted"], "end")
    svg.line(L6, y(0), W - R6, y(0), th["axis"])
    group = (W - L6 - R6) / len(ORDER)
    w = min(52.0, group * 0.32)
    for i, town in enumerate(ORDER):
        row = rows[town]
        cx = L6 + group * (i + 0.5)
        for j, who in enumerate(("model", "rule")):
            v = row[who][key]
            x = cx - w - 1 if j == 0 else cx + 1
            bar(svg, x, y(0), y(v), w, pal[who],
                f"{town}, {who}: {fmt(v)} ({row[who]['file']})")
            svg.text(x + w / 2, y(v) - 6, fmt(v), 11, th["ink2"], "middle")
        svg.text(cx, H6 - B6 + 26, town, 12, th["ink"], "middle", "600")
        if extra:
            svg.text(cx, H6 - B6 + 50, extra(row), 10, th["muted"], "middle")
    lx = 24
    for who, label in (("model", "model team (llama3.3:70b)"), ("rule", "rule team")):
        svg.add(f'<rect x="{lx}" y="{100}" width="16" height="16" rx="3" fill="{pal[who]}"/>')
        svg.text(lx + 24, 114, label, 12, th["ink2"])
        lx += 24 + 12 * TEXT * 0.56 * len(label) + 28
    svg.text(W - R6, H6 - 12, note, 10, th["muted"], "end")
    svg.save(out, title, sub)


def main():
    rows = json.load(open(DATA, encoding="utf-8"))
    for name, th in THEMES.items():
        pal = PAL[name]
        chart(rows, th, pal, "visits", lambda v: f"{v:,}", 1400, [0, 400, 800, 1200],
              "Visits in the first 6,000 s, six towns",
              "Four drones, the same mission in each town; the model team against the rule team",
              "both cut at 6,000 s and counted one way; each bar's record is in its tooltip",
              os.path.join(HERE, f"towns-visits-{name}.svg"),
              extra=lambda r: f"model {r['ratio_pct']:.0f} % of rule")
        chart(rows, th, pal, "longest_wait_s", lambda v: f"{v:,.0f} s", 2800, [0, 700, 1400, 2100, 2800],
              "Longest a watched place went unvisited, six towns",
              "Even where the totals match, the model leaves some places waiting far longer",
              "lower is better; first 6,000 s",
              os.path.join(HERE, f"towns-wait-{name}.svg"),
              extra=lambda r: f"fewest visits {r['model']['fewest']} vs {r['rule']['fewest']}")


if __name__ == "__main__":
    main()
