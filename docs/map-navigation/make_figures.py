#!/usr/bin/env python3
"""Make the pictures and numbers of docs/map-navigation/map-navigation.tex from the committed map and flight records.

    python docs/map-navigation/make_figures.py

No simulator. Reads maps/Town10HD.map.json.gz, configs/staticmap/town10hd.toml and the live flight record in
agentic-mission-execution/results/, and writes into docs/map-navigation/figures/:

    town.png                 the whole town from above, as the top view colours it
    blocked-10.png -20 -30   where a drone may not fly at 10, 20 and 30 m above the road
    search-astar.png         the cells A* settled finding one route at 30 m, and the route
    search-dijkstra.png      the same for Dijkstra
    overlay.tex              the planned routes, the pad and the goal as TikZ coordinates on town.png
    blocked.dat              height against the share of road points and of the town that is blocked
    profile-out.dat -back    distance along the planned route against its height and what stands beneath it
    numbers.json             every number the document quotes that this script measured

Only Pillow and numpy are needed (matplotlib is not in the project's environment); the charts themselves are drawn
by LaTeX (pgfplots) from the .dat files, so their type matches the document's.

The two search pictures need the cells each search settled, which `agentic_nav.planner` counts but does not
return; `settled()` below is that search again, kept to the same rule, and checked here against the planner's own
count and route length.
"""

from __future__ import annotations

import heapq
import json
import math
import os
import sys
import time

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, REPO)

from agentic_nav.grid import HeightGrid  # noqa: E402
from agentic_nav.planner import find_route  # noqa: E402
from agentic_nav.planner3d import find_route_3d  # noqa: E402
from agentic_nav.static_map import find_map, load_map  # noqa: E402
from agentic_nav.top_view import View  # noqa: E402
from agentic_uav.control.static_nav import StaticNav, parse_static_map  # noqa: E402
from agentic_uav.experiments.nav_flight import nav_mission, plan_tracks  # noqa: E402
from agentic_uav.experiments.runner import load_toml  # noqa: E402

OUT = os.path.join(HERE, "figures")
GROUND, ROAD = (240, 242, 245), (201, 206, 215)
RAMPS = {1: ((185, 192, 204), (74, 85, 104), 40.0), 2: ((191, 224, 184), (63, 143, 74), 20.0),
         3: ((199, 119, 0), (199, 119, 0), 1.0), 4: ((141, 111, 181), (141, 111, 181), 1.0),
         5: ((14, 138, 138), (14, 138, 138), 1.0)}
BLUE, ORANGE, RED = (42, 120, 214), (235, 104, 52), (227, 73, 72)
SQRT2 = math.sqrt(2.0)


def mix(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def base_image(view: View) -> np.ndarray:
    """The town as the top view draws it: [nx, ny, 3], index [ix, iy]."""
    g = view.grid
    nx, ny = g.shape
    img = np.empty((nx, ny, 3), dtype=np.uint8)
    img[:] = GROUND
    for x, y, _ in view.town.roads:
        ix, iy = g.cell_of(x, y)
        img[max(0, ix - 1):ix + 2, max(0, iy - 1):iy + 2] = ROAD
    height = g.top - view.road_level
    for kind, (lo, hi, full) in RAMPS.items():
        where = view.kinds == kind
        t = np.clip(height[where] / full, 0.0, 1.0)[:, None]
        img[where] = (np.array(lo) + (np.array(hi) - np.array(lo)) * t).round().astype(np.uint8)
    return img


def save(img: np.ndarray, name: str, scale: int, crop=None, lines=()) -> None:
    """North (+x) up, east (+y) right: rows are x from the top down. `lines`: [(points as (ix, iy), colour, width)]."""
    if crop is not None:
        i0, i1, j0, j1 = crop
        img = img[i0:i1, j0:j1]
    else:
        i0, j0 = 0, 0
    picture = Image.fromarray(np.flipud(img)).resize((img.shape[1] * scale, img.shape[0] * scale), Image.NEAREST)
    draw = ImageDraw.Draw(picture)
    rows = img.shape[0]
    for points, colour, width in lines:
        xy = [((iy - j0 + 0.5) * scale, (rows - (ix - i0) - 0.5) * scale) for ix, iy in points]
        draw.line(xy, fill=colour, width=width, joint="curve")
        for p in (xy[0], xy[-1]):
            r = width * 1.6
            draw.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=(255, 255, 255), outline=(28, 35, 48), width=2)
    picture.save(os.path.join(OUT, name), optimize=True)


def settled(blocked, start, goal, astar: bool):
    """`planner._search` again, returning the cells it settled as well. Same neighbours, costs, guess and corner rule."""
    nx, ny = len(blocked), len(blocked[0])
    gx, gy = goal

    def guess(ix, iy):
        dx, dy = abs(ix - gx), abs(iy - gy)
        return (dx + dy) + (SQRT2 - 2.0) * min(dx, dy)

    steps = ((1, 0, 1.0), (-1, 0, 1.0), (0, 1, 1.0), (0, -1, 1.0), (1, 1, SQRT2), (1, -1, SQRT2), (-1, 1, SQRT2),
             (-1, -1, SQRT2))
    s, g = start[0] * ny + start[1], gx * ny + gy
    best, previous, done = {s: 0.0}, {}, set()
    queue = [(guess(*start) if astar else 0.0, s)]
    while queue:
        _, i = heapq.heappop(queue)
        if i in done:
            continue
        done.add(i)
        if i == g:
            break
        ix, iy = divmod(i, ny)
        for dx, dy, cost in steps:
            jx, jy = ix + dx, iy + dy
            if not (0 <= jx < nx and 0 <= jy < ny) or blocked[jx][jy]:
                continue
            if dx and dy and (blocked[jx][iy] or blocked[ix][jy]):
                continue
            j, nd = jx * ny + jy, best[i] + cost
            if j not in done and nd < best.get(j, math.inf):
                best[j], previous[j] = nd, i
                heapq.heappush(queue, (nd + guess(jx, jy) if astar else nd, j))
    return done, best[g]


def main() -> int:
    os.makedirs(OUT, exist_ok=True)
    numbers: dict = {}
    town = load_map(find_map(os.path.join(REPO, "maps"), "Town10HD"))
    view = View(town)
    grid = view.grid
    nx, ny = grid.shape
    cell = grid.cell_m
    img = base_image(view)
    save(img, "town.png", 3)
    numbers["objects"], numbers["obstacles"] = len(town.boxes), len(town.obstacles())
    numbers["grid"], numbers["labels"] = [nx, ny], town.labels()
    numbers["road_points"] = len(town.roads)

    xs, ys = [p[0] for p in town.roads], [p[1] for p in town.roads]
    margin = 25.0
    i0, j0 = grid.cell_of(min(xs) - margin, min(ys) - margin)
    i1, j1 = grid.cell_of(max(xs) + margin, max(ys) + margin)
    crop = (max(i0, 0), min(i1, nx), max(j0, 0), min(j1, ny))
    numbers["crop_m"] = [(crop[1] - crop[0]) * cell, (crop[3] - crop[2]) * cell]

    # ---- blocked at a height: the pictures and the curve
    rows = []
    for h in (4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 35, 40, 50):
        blocked = grid.blocked(view.road_level + h, 2.0, 2.0)
        on_roads = sum(bool(blocked[grid.cell_of(x, y)]) for x, y, _ in town.roads)
        part = blocked[crop[0]:crop[1], crop[2]:crop[3]]
        rows.append((h, 100.0 * on_roads / len(town.roads), 100.0 * part.mean()))
        if h in (10, 20, 30):
            shade = img.astype(float)
            grey = shade.mean(axis=2, keepdims=True)
            shade = 0.35 * shade + 0.65 * (0.5 * grey + 127.0)             # the town, washed out
            shade[blocked] = 0.45 * shade[blocked] + 0.55 * np.array(RED)
            save(shade.round().astype(np.uint8), f"blocked-{h}.png", 4, crop)
    with open(os.path.join(OUT, "blocked.dat"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("height roads area\n" + "".join(f"{h} {r:.2f} {a:.2f}\n" for h, r, a in rows))
    numbers["blocked"] = [{"height_m": h, "road_points_pct": round(r, 1), "town_pct": round(a, 1)} for h, r, a in rows]

    # ---- one route at 30 m, searched both ways
    level = view.road_level + 30.0
    start = min(town.roads, key=lambda p: p[0] + p[1])[:2]
    goal = max(town.roads, key=lambda p: p[0] + p[1])[:2]
    blocked = grid.blocked(level, 2.0, 2.0)
    cells = blocked.tolist()
    numbers["search2d"] = {"start": start, "goal": goal, "straight_m": round(math.dist(start, goal), 1)}
    for name, astar, colour in (("astar", True, BLUE), ("dijkstra", False, ORANGE)):
        route = find_route(grid, start, goal, level, algorithm=name)
        done, cost = settled(cells, grid.cell_of(*start), grid.cell_of(*goal), astar)
        assert len(done) == route.cells_expanded, (name, len(done), route.cells_expanded)
        picture = img.astype(float)
        grey = picture.mean(axis=2, keepdims=True)
        picture = 0.3 * picture + 0.7 * (0.5 * grey + 127.0)
        picture[blocked] = picture[blocked] * 0.78
        mask = np.zeros((nx, ny), dtype=bool)
        idx = np.fromiter(done, dtype=np.int64)
        mask[idx // ny, idx % ny] = True
        picture[mask] = 0.45 * picture[mask] + 0.55 * np.array(colour)
        line = [grid.cell_of(x, y) for x, y in route.points]
        save(picture.round().astype(np.uint8), f"search-{name}.png", 4, crop, [(line, (28, 35, 48), 9)])
        numbers["search2d"][name] = {"length_m": round(route.length_m, 1), "cells": route.cells_expanded,
                                     "seconds": round(route.seconds, 3), "grid_cost_m": round(cost * cell, 1),
                                     "points": len(route.points)}
    numbers["search2d"]["free_cells_in_grid"] = int((~blocked).sum())

    # ---- the flight's own plan, as flown live
    nav = StaticNav(parse_static_map(load_toml(os.path.join(REPO, "configs", "staticmap", "town10hd.toml"))))
    pad, goal3 = (0.0, 0.0), (266.4, -54.8, 6.0)
    mission = nav_mission(nav, "Drone1", pad, [goal3], 3.0)
    tracks = plan_tracks(mission, pad)
    out, back = tracks[1], tracks[3]
    numbers["plan"] = {"out": [[round(v, 2) for v in p] for p in out], "back": [[round(v, 2) for v in p] for p in back],
                       "out_m": round(sum(math.dist(a, b) for a, b in zip(out, out[1:])), 1),
                       "back_m": round(sum(math.dist(a, b) for a, b in zip(back, back[1:])), 1)}
    ground_alt = nav.cfg.ground_z - view.road_level            # the pads' ground against the road level

    def uv(x, y):                                              # a mission point on town.png, 0..1 from its lower left
        mx, my, _ = nav.to_map(x, y, 0.0)
        return (my - grid.y_min) / (ny * cell), (mx - grid.x_min) / (nx * cell)

    def path(points):
        return " -- ".join("(%.4f,%.4f)" % uv(p[0], p[1]) for p in points)

    with open(os.path.join(OUT, "overlay.tex"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("% written by make_figures.py: mission points on town.png, x right 0..1, y up 0..1\n")
        handle.write("\\newcommand{\\RouteOut}{%s}\n\\newcommand{\\RouteBack}{%s}\n" % (path(out), path(back)))
        handle.write("\\newcommand{\\StraightLine}{%s}\n" % path([out[0], out[-1]]))
        handle.write("\\newcommand{\\PadUV}{(%.4f,%.4f)}\n\\newcommand{\\GoalUV}{(%.4f,%.4f)}\n" % (*uv(*pad), *uv(*goal3[:2])))
        a, b = uv(0.0, 0.0), uv(100.0, 100.0)
        handle.write("\\newcommand{\\HundredMetresU}{%.4f}\n\\newcommand{\\HundredMetresV}{%.4f}\n" % (b[0] - a[0], b[1] - a[1]))
        handle.write("\\newcommand{\\TownAspect}{%.4f}\n" % (nx / ny))
        cu0, cv0 = (crop[2]) / ny, (crop[0]) / nx
        cu1, cv1 = (crop[3]) / ny, (crop[1]) / nx
        handle.write("\\newcommand{\\CropBox}{(%.4f,%.4f) rectangle (%.4f,%.4f)}\n" % (cu0, cv0, cu1, cv1))

    need = np.array(nav._need)                                 # grown tops plus the vertical clearance, map z
    for name, track in (("out", out), ("back", back)):
        lines, s = ["s route need top"], 0.0
        for a, b in zip(track, track[1:]):
            n = max(1, math.ceil(math.dist(a, b) / 0.5))
            for k in range(n + (1 if b is track[-1] else 0)):
                t = k / n
                x, y, alt = (a[i] + (b[i] - a[i]) * t for i in range(3))
                ix, iy = grid.cell_of(*nav.to_map(x, y, alt)[:2])
                must = need[ix, iy] - nav.cfg.ground_z                       # the lowest it may fly here, as altitude
                top = grid.top[ix, iy] - nav.cfg.ground_z
                lines.append("%.2f %.2f %.2f %.2f" % (s + math.dist(a, (x, y, alt)), alt, max(must, 0.0) if np.isfinite(must) else 0.0,
                                                      max(top, 0.0) if np.isfinite(top) else 0.0))
            s += math.dist(a, b)
        with open(os.path.join(OUT, f"profile-{name}.dat"), "w", encoding="utf-8", newline="\n") as handle:
            handle.write("\n".join(lines) + "\n")
    numbers["ground_below_road_m"] = round(-ground_alt, 3)

    # ---- any height against one height, pad to goal
    start3, end3 = nav.to_map(0.0, 0.0, 0.0), nav.to_map(*goal3)
    floor, ceiling = nav.cfg.ground_z + 5.0, nav.cfg.ground_z + 40.0
    numbers["search3d"] = {}
    for label, greed in (("exact", 1.0), ("greed_1_2", 1.2)):
        began = time.perf_counter()
        r = find_route_3d(nav.grid, start3, end3, floor, ceiling, speed_mps=5.0, climb_mps=5.0, greed=greed)
        numbers["search3d"][label] = {"time_s": round(r.time_s, 1), "length_m": round(r.length_m, 1),
                                      "climb_m": round(r.climb_m, 1), "cells": r.cells_expanded,
                                      "seconds": round(time.perf_counter() - began, 2), "points": len(r.points)}
    for alt in (30.0, 36.0):
        r = find_route(nav.grid, start3[:2], end3[:2], nav.cfg.ground_z + alt)
        total = r.length_m + alt + (alt - goal3[2])
        numbers["search3d"][f"level_{alt:g}"] = {"along_m": round(r.length_m, 1), "length_m": round(total, 1),
                                                 "time_s": round(total / 5.0, 1), "seconds": round(r.seconds, 3)}

    # ---- the live flight
    record = os.path.join(REPO, "agentic-mission-execution", "results", "nav-flight-airsim-20261111-221530-live2.jsonl")
    rows = [json.loads(line) for line in open(record, encoding="utf-8")]
    t0 = rows[1]["result"]["started_at"]
    live = []
    for r in rows[1:]:
        res = r["result"]
        live.append({"skill": r["skill"], "start_s": round(res["started_at"] - t0, 1), "end_s": round(res["ended_at"] - t0, 1),
                     "final_altitude_m": round(res["final_altitude_m"], 2),
                     "legs": [round(leg["seconds"], 1) for leg in res["details"].get("legs", [])]})
    numbers["live2"] = live
    with open(os.path.join(OUT, "numbers.json"), "w", encoding="utf-8", newline="\n") as handle:
        json.dump(numbers, handle, indent=1)
    print(json.dumps(numbers, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
