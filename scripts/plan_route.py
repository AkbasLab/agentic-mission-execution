#!/usr/bin/env python3
"""Plan one route on an exported static map: at any height (the default), or level at one height with A* against Dijkstra.

    python scripts/plan_route.py --start -172 184 --goal 94 129                  # any height, pad to a road corner
    python scripts/plan_route.py --start -172 184 --goal 94 129 --climb 2        # a drone that climbs at 2 m/s
    python scripts/plan_route.py --start -40 20 --goal 90 -60 --level 30         # level at 30 m: A* against Dijkstra

No simulator: only the map file is read (maps/Town10HD.map.json.gz unless --map names another). Points are in the
map file's frame (CARLA's x, y in metres). HEIGHTS are metres above the road level, the middle value of the road
points' heights; in Town10HD the drones' pads are 1.6 m below it.

ANY HEIGHT (`agentic_nav/planner3d.py`): the route climbs and descends on the way wherever that is quicker, between
--floor and --ceiling, from --start-height to --goal-height. It prints the route's time by the speed model (--speed,
--climb), its length, its climb, and each point with its height. --greed 1 is the exact search (slow on a whole town);
the default 1.2 is within a fifth of it at worst and a few hundred times less work.

LEVEL (`--level H`, `agentic_nav/planner.py`): both algorithms' length, cells settled and time, side by side.

Exit code 0 when a route was found, 1 when there is none.
"""

from __future__ import annotations

import argparse
import math
import os
import statistics
import sys
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO not in sys.path:
    sys.path.insert(0, REPO)

from agentic_nav.grid import HeightGrid  # noqa: E402
from agentic_nav.planner import ALGORITHMS, NoRouteError, find_route  # noqa: E402
from agentic_nav.planner3d import find_route_3d  # noqa: E402
from agentic_nav.static_map import digest, find_map, load_map  # noqa: E402


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--map", default=find_map(os.path.join(REPO, "maps"), "Town10HD"))
    parser.add_argument("--start", type=float, nargs=2, required=True, metavar=("X", "Y"))
    parser.add_argument("--goal", type=float, nargs=2, required=True, metavar=("X", "Y"))
    parser.add_argument("--level", type=float, help="fly level at this height above the road, and compare A* with Dijkstra")
    parser.add_argument("--start-height", type=float, default=0.0, help="any height: where the start is (default 0, on the ground)")
    parser.add_argument("--goal-height", type=float, default=0.0)
    parser.add_argument("--floor", type=float, default=5.0, help="any height: the lowest a drone may cruise (default 5)")
    parser.add_argument("--ceiling", type=float, default=40.0, help="any height: the highest it may go (default 40)")
    parser.add_argument("--speed", type=float, default=5.0, help="flying speed in m/s (default 5)")
    parser.add_argument("--climb", type=float, help="climb and descent rate in m/s (default: as --speed)")
    parser.add_argument("--greed", type=float, default=1.2, help="any height: 1 is the exact search (default 1.2)")
    parser.add_argument("--cell", type=float, default=1.0, help="grid cell size in metres (default 1)")
    parser.add_argument("--clearance", type=float, default=2.0, help="horizontal clearance in metres (default 2)")
    parser.add_argument("--vertical-clearance", type=float, default=2.0)
    parser.add_argument("--points", action="store_true", help="level: print the route's points too")
    args = parser.parse_args(argv)

    town = load_map(args.map)
    began = time.perf_counter()
    grid = HeightGrid.from_map(town, cell_m=args.cell)
    grid.grown(args.clearance)
    road = statistics.median(p[2] for p in town.roads) if town.roads else 0.0
    start, goal = tuple(args.start), tuple(args.goal)
    print(f"map {town.name} (sha256 {digest(args.map)[:12]}...): {len(town.obstacles())} obstacles, "
          f"grid {grid.shape[0]} x {grid.shape[1]} cells of {args.cell:g} m, built in {time.perf_counter() - began:.2f} s")
    print(f"straight-line distance over the ground: {math.dist(start, goal):.1f} m; road level z = {road:.2f} m")

    if args.level is None:
        try:
            r = find_route_3d(grid, (*start, road + args.start_height), (*goal, road + args.goal_height),
                              road + args.floor, road + args.ceiling, args.clearance, args.vertical_clearance,
                              speed_mps=args.speed, climb_mps=args.climb, greed=args.greed)
        except NoRouteError as exc:
            print(f"no route: {exc}")
            return 1
        print(f"any height, {args.floor:g}-{args.ceiling:g} m, speed {args.speed:g} m/s, climb {args.climb or args.speed:g} m/s, "
              f"greed {args.greed:g}:")
        print(f"  time {r.time_s:.1f} s, length {r.length_m:.1f} m, climb {r.climb_m:.1f} m, {len(r.points)} points; "
              f"{r.cells_expanded} cells settled in {r.seconds:.2f} s")
        print(f"  {'x':>10} {'y':>10} {'height':>8}")
        for x, y, z in r.points:
            print(f"  {x:10.2f} {y:10.2f} {z - road:8.1f}")
        return 0

    print(f"{'algorithm':<10}{'length (m)':>12}{'cells settled':>15}{'time (s)':>10}{'points':>8}")
    found = True
    for algorithm in ALGORITHMS:
        try:
            r = find_route(grid, start, goal, road + args.level, args.clearance, args.vertical_clearance, algorithm)
        except NoRouteError as exc:
            print(f"{algorithm:<10}no route: {exc}")
            found = False
            continue
        print(f"{algorithm:<10}{r.length_m:>12.1f}{r.cells_expanded:>15}{r.seconds:>10.3f}{len(r.points):>8}")
        if args.points:
            for x, y in r.points:
                print(f"    {x:10.2f} {y:10.2f}")
    return 0 if found else 1


if __name__ == "__main__":
    sys.exit(main())
