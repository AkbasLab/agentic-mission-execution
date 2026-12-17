"""The master run chart: every order given live from the dashboard, and how much of each order's window the
pursued truck (T1) was in sight.
    python agentic-mission-execution/figures/make_master_run_chart.py
Standard library only. Reads results/master-run/master-live-2-orders.json and writes, in light and dark, into this
folder:
  master-run-{light,dark}.svg   mission time across; each order a bar as wide as its window, as tall as T1's
                                share in sight; patrol before the first order, home and landings after the last
Colours: one series, so one hue (blue) and no legend; every bar carries its value. The red cross marks Car1's
scrapes (the same mark the progress charts use for a fault).
"""
import json
import os

from make_progress_charts import TEXT, THEMES, W, Svg

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "results", "master-run", "master-live-2-orders.json")
H = 520
L, R, T, B = 80, 30, 130, 104


def bar(svg, x0, x1, y0, y1, fill, tip):
    """A bar from the baseline y0 up to y1 between x0 and x1, a 2 px surface gap each side, top rounded 4 px."""
    x0, x1 = x0 + 1, x1 - 1
    w = x1 - x0
    r = min(4.0, w / 2, y0 - y1)
    d = (f"M{x0:.1f},{y0:.1f} L{x0:.1f},{y1 + r:.1f} Q{x0:.1f},{y1:.1f} {x0 + r:.1f},{y1:.1f} "
         f"L{x1 - r:.1f},{y1:.1f} Q{x1:.1f},{y1:.1f} {x1:.1f},{y1 + r:.1f} L{x1:.1f},{y0:.1f} Z")
    svg.add(f'<path d="{d}" fill="{fill}"><title>{tip}</title></path>')


def chart(d, th, out):
    svg = Svg(th, H)
    end = 1200
    x = lambda s: L + s / end * (W - L - R)
    y = lambda v: T + (100 - v) / 100 * (H - T - B)
    for s0, s1, label in ((0, d["patrol_until_s"], "patrol"), (d["home_order_s"], d["end_s"], "home")):
        svg.add(f'<rect x="{x(s0):.1f}" y="{T}" width="{x(s1) - x(s0):.1f}" height="{H - T - B}" fill="{th["band"]}"/>')
        svg.text((x(s0) + x(s1)) / 2, T + 22, label, 11, th["muted"], "middle")
    for v in (0, 25, 50, 75, 100):
        svg.line(L, y(v), W - R, y(v), th["grid"])
        svg.text(L - 10, y(v) + 5, f"{v} %", 11, th["muted"], "end")
    for o in d["orders"]:
        x0, x1, v = x(o["from_s"]), x(o["to_s"]), o["in_sight_pct"]
        bar(svg, x0, x1, y(0), y(v), th["blue"],
            f'{o["order"]}, {o["from_s"]}-{o["to_s"]} s: T1 in sight {v} % of the window')
        if x1 - x0 < 60:   # too narrow for its value on top: the value goes to its left
            svg.text(x0 - 6, y(v) + 6, f"{v} %", 12, th["ink"], "end", "600")
        else:
            svg.text((x0 + x1) / 2, y(v) - 8, f"{v} %", 12, th["ink"], "middle", "600")
        svg.text((x0 + x1) / 2, H - B + 24, o["order"], 11, th["ink2"], "middle")
    svg.line(L, y(0), W - R, y(0), th["axis"])
    for s in (0, 300, 600, 900, 1200):
        svg.text(x(s), H - B + 52, f"{s} s", 10, th["muted"], "middle")
    for who, s in d["landed_s"].items():
        svg.line(x(s), T + 34, x(s), y(0), th["ink2"], 2)
    svg.text(x(min(d["landed_s"].values())) - 6, T + 52, "both landed", 10, th["ink2"], "end")
    sx = x(sum(d["car1_scrapes_s"]) / 2)
    sy = H - B + 47      # in the time-axis row, off the bars, so the red reads against the surface
    svg.cross(sx, sy, th["red"], f'Car1 scraped a pole and a building, {d["car1_scrapes_s"][0]}-{d["car1_scrapes_s"][1]} s')
    svg.text(sx - 14, sy + 5, "Car1 scrape", 10, th["ink2"], "end")
    svg.text(W - R, H - 14, "mission time; bar width = the order's window; record master-live-2, freeze v31", 10,
             th["muted"], "end")
    svg.save(out, "Master run: T1 in sight under each live order",
             "Two drones and Car1, every order given from the dashboard, Town10HD with traffic")


def main():
    d = json.load(open(DATA, encoding="utf-8"))
    for name, th in THEMES.items():
        chart(d, th, os.path.join(HERE, f"master-run-{name}.svg"))


if __name__ == "__main__":
    main()
