"""The progress charts on the README: every four-hour model team run, from the committed records.

    python agentic-mission-execution/figures/make_progress_charts.py

Standard library only. Reads results/nav-team-mock-*team4h*.jsonl.gz (policy llm) and writes, in light and dark,
into this folder:
  battery-{light,dark}.svg   the lowest battery of every run, against the 20 % reserve
  visits-{light,dark}.svg    team visits of the four-drone runs that pay the model's thinking time
  met-{light,dark}.svg       how many runs were MET, by frozen version
  apart-{light,dark}.svg     the closest two drones came in each run
  first6000-{light,dark}.svg the first 6,000 s of the settings compared in chapter 8
Colours: the reference data-viz palette (blue series, red with a cross for NOT MET), checked for colour-blindness.
"""
import glob
import gzip
import json
import os
import re
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "..", "results")
THEMES = {
    "light": dict(surface="#fcfcfb", ink="#0b0b0b", ink2="#52514e", muted="#898781", grid="#e1e0d9", axis="#c3c2b7",
                  blue="#2a78d6", red="#d03b3b", band="#f0efec"),
    "dark": dict(surface="#1a1a19", ink="#f0efec", ink2="#c3c2b7", muted="#898781", grid="#2c2c2a", axis="#383835",
                 blue="#3987e5", red="#e66767", band="#242422"),
}
W, H = 960, 480
L, R, T, B = 80, 22, 118, 58         # plot margins
TEXT = 1.4                            # every label drawn this much larger: the charts sit full width on GitHub
                                      # (2026-11-29: at 1.0 they read too small)
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"


def version(day, label):
    m = re.search(r"-v(\d+)-", label)
    if m:
        return int(m.group(1))
    return 12 if day <= "20261120" else 15        # unlabelled runs: v12 on 11-20, v15 with thinking time on 11-23


def runs():
    out = []
    for f in sorted(glob.glob(os.path.join(RESULTS, "nav-team-mock-*team4h*.jsonl.gz"))):
        r = json.loads(gzip.open(f, "rt", encoding="utf-8").readline())
        if r.get("policy") != "llm" or r.get("stop_at_s"):      # cut runs (--stop-at-s) are not four-hour runs
            continue
        day, t, label = re.match(r".*nav-team-mock-(\d{8})-(\d{6})-(.*)\.jsonl\.gz", f).groups()
        lows = [e["book"]["battery"]["lowest"] for e in r["each"].values() if "battery" in e.get("book", {})]
        out.append(dict(when=day + t, day=f"{day[:4]}-{day[4:6]}-{day[6:]}", label=label, ver=version(day, label),
                        drones=len(lows), met=bool(r["met"]), low=min(lows),
                        visits=sum(p["visits"] for p in r["visits"].values()),
                        apart=(r.get("apart") or {}).get("min_m"), paid="-t10" in label))
    return sorted(out, key=lambda x: x["when"])


class Svg:
    def __init__(self, th, h=H):
        self.th, self.h, self.parts = th, h, []

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=12, fill=None, anchor="start", weight="normal"):
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size * TEXT:.1f}" fill="{fill or self.th["ink2"]}" '
                 f'text-anchor="{anchor}" font-weight="{weight}">{escape(s)}</text>')

    def line(self, x1, y1, x2, y2, stroke, width=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" '
                 f'stroke-width="{width}"{d}/>')

    def dot(self, x, y, fill, tip, r=7.5):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{self.th["surface"]}" '
                 f'stroke-width="2"><title>{escape(tip)}</title></circle>')

    def cross(self, x, y, fill, tip, s=8):
        p = (f"M{x - s},{y - s} L{x + s},{y + s} M{x + s},{y - s} L{x - s},{y + s}")
        self.add(f'<g><title>{escape(tip)}</title><path d="{p}" stroke="{self.th["surface"]}" stroke-width="6" '
                 f'stroke-linecap="round"/><path d="{p}" stroke="{fill}" stroke-width="3" stroke-linecap="round"/></g>')

    def save(self, path, title, sub):
        th = self.th
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{self.h}" viewBox="0 0 {W} {self.h}" '
                f'font-family="{FONT}" role="img" aria-label="{escape(title)}">'
                f'<title>{escape(title)}</title>'
                f'<rect width="{W}" height="{self.h}" rx="10" fill="{th["surface"]}"/>'
                f'<text x="24" y="44" font-size="26" font-weight="700" fill="{th["ink"]}">{escape(title)}</text>'
                f'<text x="24" y="74" font-size="17" fill="{th["ink2"]}">{escape(sub)}</text>')
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(head + "".join(self.parts) + "</svg>\n")


def scaler(lo, hi, h=H):
    return lambda v: T + (hi - v) / (hi - lo) * (h - T - B)


def xpos(n):
    step = (W - L - R) / n
    return lambda i: L + step * (i + 0.5), step


def bands(svg, rs, x, step, h=H):
    start = 0
    for i in range(1, len(rs) + 1):
        if i == len(rs) or rs[i]["ver"] != rs[start]["ver"]:
            x0, x1 = x(start) - step / 2, x(i - 1) + step / 2
            if rs[start]["ver"] % 2 == 0:
                svg.add(f'<rect x="{x0:.1f}" y="{T - 18}" width="{x1 - x0:.1f}" height="{h - B - T + 18}" '
                        f'fill="{svg.th["band"]}"/>')
            svg.text((x0 + x1) / 2, T - 5, f"v{rs[start]['ver']}", 11, svg.th["muted"], "middle")
            start = i


def yaxis(svg, ticks, y, fmt):
    for v in ticks:
        svg.line(L, y(v), W - R, y(v), svg.th["grid"])
        svg.text(L - 8, y(v) + 4, fmt(v), 11, svg.th["muted"], "end")
    svg.line(L, H - B, W - R, H - B, svg.th["axis"])


def path(points, stroke, width):
    d = " ".join(("M" if i == 0 else "L") + f"{px:.1f},{py:.1f}" for i, (px, py) in enumerate(points))
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"/>'


def legend(svg, x, y, items):
    for kind, label, colour in items:
        if kind == "dot":
            svg.dot(x + 6, y - 4, colour, label, 5)
        elif kind == "dash":
            svg.line(x - 4, y - 4, x + 14, y - 4, colour, 1.4, "6 4")
        else:
            svg.cross(x + 6, y - 4, colour, label, 5)
        svg.text(x + 18, y, label, 12, svg.th["ink2"])
        x += 44 + 7.6 * TEXT * len(label)


def tip(r, extra=""):
    return (f"{r['day']}, v{r['ver']}, {r['drones']} drones: {'MET' if r['met'] else 'NOT MET'}, lowest battery "
            f"{r['low']:.2f} %, {r['visits']} visits, closest {r['apart']} m{extra} ({r['label']})")


def battery(rs, th, out):
    svg, y = Svg(th), scaler(18.0, 21.6)
    x, step = xpos(len(rs))
    bands(svg, rs, x, step)
    yaxis(svg, [18, 19, 20, 21], y, lambda v: f"{v} %")
    svg.line(L, y(20), W - R, y(20), th["ink2"], 1.4, "6 4")
    svg.add(path([(x(i), y(r["low"])) for i, r in enumerate(rs)], th["axis"], 1.2))
    for i, r in enumerate(rs):
        (svg.dot if r["met"] else svg.cross)(x(i), y(r["low"]), th["blue"] if r["met"] else th["red"], tip(r))
    last = rs[-1]
    svg.text(x(len(rs) - 1) - 12, y(last["low"]) - 14, f"v{last['ver']}: {'MET' if last['met'] else 'NOT MET'} at {last['low']:.1f} %", 12, th["ink"], "end")
    legend(svg, L + 6, H - B + 30, [("dot", "MET", th["blue"]), ("cross", "NOT MET", th["red"]),
                                    ("dash", "20 % reserve", th["ink2"])])
    svg.text(W - R, H - B + 30, f"{len(rs)} four-hour runs, oldest to newest; bands: frozen version", 12,
             th["muted"], "end")
    svg.save(out, "Lowest battery in every four-hour model run",
             "The model flies to the edge of its battery; each frozen version moved the team's margin above the reserve")


def visits(rs, th, out):
    sel = [r for r in rs if r["drones"] == 4 and r["paid"]]
    lo = min(r["visits"] for r in sel) // 100 * 100 - 50          # the scale fits every run (85055: 1,361)
    hi = (max(r["visits"] for r in sel) // 100 + 1) * 100 + 40
    svg, y = Svg(th), scaler(lo, hi)
    x, step = xpos(len(sel))
    bands(svg, sel, x, step)
    yaxis(svg, list(range((lo // 200 + 1) * 200, hi, 200)), y, lambda v: f"{v:,}")
    svg.add(path([(x(i), y(r["visits"])) for i, r in enumerate(sel)], th["blue"], 2.5))
    for i, r in enumerate(sel):
        (svg.dot if r["met"] else svg.cross)(x(i), y(r["visits"]), th["blue"] if r["met"] else th["red"], tip(r))
    notes = [(next(i for i, r in enumerate(sel) if r["ver"] >= 16), "a server per drone"),
             (next(i for i, r in enumerate(sel) if "static-first" in r["label"]), "prompt reordered"),
             (next(i for i, r in enumerate(sel) if "layers" in r["label"]), "cruising layers"),
             (next(i for i, r in enumerate(sel) if r["label"].endswith("-bid")), "bids")]
    for k, (i, label) in enumerate(notes):                  # along the top, two rows, a line down to the run
        ty = T + 16 + 24 * (k % 2)
        svg.line(x(i), ty + 6, x(i), y(sel[i]["visits"]) - 10, th["muted"], 1, "3 3")
        svg.text(x(i), ty, label, 12, th["ink2"], "middle")
    legend(svg, L + 6, H - B + 30, [("dot", "MET", th["blue"]), ("cross", "NOT MET", th["red"])])
    svg.text(W - R, H - B + 30, f"{len(sel)} runs, four drones, the model's 10 s per answer paid in mission time", 12,
             th["muted"], "end")
    first, best = sel[0], max(sel, key=lambda r: r["visits"])
    svg.save(out, f"Team visits in four hours: {first['visits']:,} to {best['visits']:,}",
             "Places visited by the whole team, oldest run to newest; more is better: no place goes long without a visit")


def met(rs, th, out):
    vers = sorted({r["ver"] for r in rs})
    h = 300
    svg = Svg(th, h)
    n = len(vers)
    step = (W - 40) / n
    top, base = T + 12, h - 40
    for k, v in enumerate(vers):
        tot = sum(1 for r in rs if r["ver"] == v)
        ok = sum(1 for r in rs if r["ver"] == v and r["met"])
        cx, bw = 20 + step * (k + 0.5), step * 0.56
        svg.add(f'<rect x="{cx - bw / 2:.1f}" y="{top}" width="{bw:.1f}" height="{base - top}" rx="4" '
                f'fill="{th["grid"]}"/>')
        hh = (base - top) * ok / tot
        if ok:
            svg.add(f'<rect x="{cx - bw / 2:.1f}" y="{base - hh:.1f}" width="{bw:.1f}" height="{hh:.1f}" rx="4" '
                    f'fill="{th["blue"]}"><title>v{v}: {ok} of {tot} MET</title></rect>')
        svg.text(cx, top - 8, f"{ok} of {tot}", 13, th["ink"], "middle", "600")
        svg.text(cx, base + 22, f"v{v}", 13, th["ink2"], "middle")
    svg.save(out, "Runs MET, by frozen version",
             "Blue: four-hour model runs that met every criterion: all places, battery above reserve, no contact, landed")


def apart(rs, th, out):
    svg, y = Svg(th), scaler(1.4, 4.4)
    x, step = xpos(len(rs))
    bands(svg, rs, x, step)
    yaxis(svg, [2, 3, 4], y, lambda v: f"{v} m")
    svg.line(L, y(4), W - R, y(4), th["ink2"], 1.4, "6 4")
    svg.add(path([(x(i), y(r["apart"])) for i, r in enumerate(rs)], th["axis"], 1.2))
    for i, r in enumerate(rs):
        svg.dot(x(i), y(r["apart"]), th["blue"], tip(r))
    w = min(range(len(rs)), key=lambda i: rs[i]["apart"])
    svg.text(x(w) + 12, y(rs[w]["apart"]) + 4, f"{rs[w]['apart']:.2f} m: the guardian's own way home (fixed in v14)",
             12, th["ink"])
    v19 = next(i for i, r in enumerate(rs) if r["ver"] >= 19)
    svg.text(W - R - 4, y(3.72), "since v19: 3.95 m or more", 12,
             th["ink2"], "end")
    legend(svg, L + 6, H - B + 30, [("dash", "4 m: two drones over neighbouring pads", th["ink2"])])
    svg.text(W - R, H - B + 30, f"{len(rs)} four-hour runs, oldest to newest; bands: frozen version", 12,
             th["muted"], "end")
    svg.save(out, "The closest two drones came in each run",
             "Drones in the air are routed 10 m apart; lower is a closer pass between two of them")


CUT_S = 6000.0
ARRIVED_M = 2.5          # agentic_nav/nav_core.py: within this of a place on the ground plane, and at least
FLOOR_M = 5.0            # half a metre under the floor height up: a visit (as agentic_nav/nav_team_flight.team_visits)
SETTINGS = [             # the runs compared over their first 6,000 s (chapter 8), oldest first
    ("20261128-025050", "84920", "Arrival bids", False),
    ("20261128-174607", "85095", "Bids from the table", False),
    ("20261128-125806", "85055", "Refusal note", False),
    ("20261128-223324", "85145", "Arrival bids + fix", True),
    ("20261129-004318", "85151", "Refusal note + fix", True),
]


def first_stretch():
    """Visits, corrections and holds in each compared run's first CUT_S seconds, from its record."""
    out = []
    for stamp, job, name, fixed in SETTINGS:
        f = glob.glob(os.path.join(RESULTS, f"nav-team-mock-{stamp}-*.jsonl.gz"))[0]
        r = json.loads(gzip.open(f, "rt", encoding="utf-8").readline())
        places = [(p["x"], p["y"]) for k, p in r["places"].items() if k in r["visits"]]
        visits = 0
        for e in r["each"].values():
            for px, py in places:
                inside = False
                for t, x, y, alt in e["path"]:
                    if t > CUT_S:
                        break
                    here = ((x - px) ** 2 + (y - py) ** 2) ** 0.5 <= ARRIVED_M and alt >= FLOOR_M - 0.5
                    visits += here and not inside
                    inside = here
        asks = [x for e in r["each"].values() for x in e["decisions"]["log"]
                if x.get("at", 0) <= CUT_S and x["kind"] in ("llm", "corrected", "fallback", "bid")]
        out.append(dict(job=job, name=name, fixed=fixed, visits=visits,
                        corrected=100 * sum(x["kind"] == "corrected" for x in asks) / len(asks),
                        holds=sum(x.get("tool") == "hold" for x in asks)))
    return out


def first(rows, th, out):
    h = 170 + 68 * len(rows)
    svg = Svg(th, h)
    left, right = 230, W - 260
    top = T + 6
    most = max(r["visits"] for r in rows)
    scale = lambda v: left + (right - left) * v / (most * 1.08)
    for v in range(0, int(most * 1.08), 200):
        svg.line(scale(v), top - 6, scale(v), h - 76, th["grid"])
        svg.text(scale(v), h - 54, f"{v:,}", 11, th["muted"], "middle")
    for k, r in enumerate(rows):
        yc = top + 26 + 68 * k
        colour = th["blue"] if r["fixed"] else th["muted"]
        svg.text(left - 14, yc - 4, r["name"], 14, th["ink"], "end", "600")
        svg.text(left - 14, yc + 18, f"job {r['job']}", 11, th["muted"], "end")
        svg.add(f'<rect x="{left}" y="{yc - 16:.1f}" width="{scale(r["visits"]) - left:.1f}" height="32" rx="4" '
                f'fill="{colour}"><title>{r["name"]} ({r["job"]}): {r["visits"]} visits, {r["corrected"]:.1f} % '
                f'corrected, {r["holds"]} holds in the first {CUT_S:,.0f} s</title></rect>')
        svg.text(scale(r["visits"]) + 10, yc + 7, f"{r['visits']:,}", 15, th["ink"], "start", "700")
        svg.text(right + 70, yc - 4, f"{r['corrected']:.1f} % corrected", 12, th["ink2"])
        svg.text(right + 70, yc + 18, f"{r['holds']} holds", 12, th["ink2"])
    svg.add(f'<rect x="{W - 470}" y="{h - 30}" width="15" height="15" rx="2" fill="{th["muted"]}"/>')
    svg.text(W - 448, h - 17, "with the booking bug", 12, th["ink2"])
    svg.add(f'<rect x="{W - 222}" y="{h - 30}" width="15" height="15" rx="2" fill="{th["blue"]}"/>')
    svg.text(W - 200, h - 17, "booking bug fixed", 12, th["ink2"])
    best = max(rows, key=lambda r: r["visits"])
    second = max(r["visits"] for r in rows if r is not best)
    svg.save(out, f"The first {CUT_S:,.0f} s: {best['name'].lower()} visits {100 * (best['visits'] / second - 1):.0f} % more",
             "Team visits in each setting's first 6,000 s, four drones, start 2, freeze v21; corrections and holds at right")


if __name__ == "__main__":
    all_runs, stretch = runs(), first_stretch()
    print([(r['job'], r['visits']) for r in stretch])
    for name, theme in THEMES.items():
        battery(all_runs, theme, os.path.join(HERE, f"battery-{name}.svg"))
        visits(all_runs, theme, os.path.join(HERE, f"visits-{name}.svg"))
        met(all_runs, theme, os.path.join(HERE, f"met-{name}.svg"))
        apart(all_runs, theme, os.path.join(HERE, f"apart-{name}.svg"))
        first(stretch, theme, os.path.join(HERE, f"first6000-{name}.svg"))
    print(len(all_runs), "runs")
