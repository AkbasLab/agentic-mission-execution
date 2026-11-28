#!/usr/bin/env python3
"""Read the running simulator's town once and write it as a static map file.

    python scripts/export_map.py                      # -> maps/<Town>.map.json.gz
    python scripts/export_map.py --port 2100          # a simulator on another CARLA port
    python scripts/export_map.py --force              # replace a map already exported
    python scripts/export_map.py --list               # the towns this simulator has (nothing loaded or written)
    python scripts/export_map.py --all                # LOADS each town in turn and exports it (see below)
    python scripts/export_map.py --all --towns Town01,Town02    # only these

READS ONLY. It asks CARLA for the loaded town's name, its static objects
(`world.get_environment_objects`: buildings, vegetation, poles, traffic
lights and signs, bridges, fences, walls ... each a box with a label) and its
road waypoints every 2 m. It loads no map, spawns nothing, moves nothing and
changes no setting; AirSim is not contacted at all.

What it prints is the first look at the data: how many boxes each label has,
the tallest thing under each, and the town's size. A label with a few
enormous boxes (a whole terrain mesh, say) shows up here, before any route is
planned on it. The file's format and frame are in `agentic_nav/static_map.py`.

--all (2026-11-25, for the top view's map picker) is the one exception to
"loads no map": it asks for the simulator's towns, loads each that has no
file yet (`client.load_world`), exports it, and at the end loads back the
town it found. Loading a town resets the CARLA world -- anything spawned is
gone, and an AirSim flight in progress would lose its town -- so run it only
with nothing flying, and expect each town to take a minute or more to load.
A town that fails to load or export is reported and skipped.

Exit code 0 when the file was written (with --all: when every town was).
"""

from __future__ import annotations

import argparse
import datetime
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO not in sys.path:
    sys.path.insert(0, REPO)

from agentic_nav import carla_export  # noqa: E402
from agentic_nav.static_map import digest, parse_map  # noqa: E402


def summary(data: dict) -> str:
    town = parse_map(data)
    lines = [f"map {town.name}: {len(town.boxes)} objects, {len(town.roads)} road points",
             f"{'label':<16}{'boxes':>7}{'obstacles':>11}{'tallest top (m)':>17}{'widest (m)':>12}"]
    kept = set(town.obstacles())
    for label, count in town.labels().items():
        boxes = [b for b in town.boxes if b.label == label]
        widest = max(2.0 * max(b.footprint()[2], b.footprint()[3]) for b in boxes)
        lines.append(f"{label:<16}{count:>7}{sum(b in kept for b in boxes):>11}"
                     f"{max(b.top for b in boxes):>17.1f}{widest:>12.1f}")
    x_min, y_min, x_max, y_max = town.bounds()
    lines.append(f"obstacles and roads span x {x_min:.1f} .. {x_max:.1f}, y {y_min:.1f} .. {y_max:.1f} "
                 f"({x_max - x_min:.0f} m by {y_max - y_min:.0f} m)")
    if town.roads:
        zs = [p[2] for p in town.roads]
        lines.append(f"road surface height (z up): {min(zs):.2f} .. {max(zs):.2f} m")
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=2000, help="the simulator's CARLA port (default 2000)")
    parser.add_argument("--out", help="the file to write (default maps/<Town>.map.json.gz; without .gz, not compressed)")
    parser.add_argument("--road-spacing", type=float, default=2.0, help="metres between road points (default 2)")
    parser.add_argument("--force", action="store_true", help="replace the file if it exists")
    parser.add_argument("--list", action="store_true", help="list the towns the simulator has; load and write nothing")
    parser.add_argument("--all", action="store_true", help="load each town in turn and export it (resets the world)")
    parser.add_argument("--towns", help="with --all: only these, comma-separated (default: every Town* that is not an "
                        "_Opt copy of another; asset and test levels are never loaded)")
    parser.add_argument("--load-timeout", type=float, default=600.0, help="seconds to wait for a town to load (default 600)")
    args = parser.parse_args(argv)

    import carla                                        # only here: everything else runs without the simulator

    client = carla.Client(args.host, args.port)
    client.set_timeout(30.0)
    if args.list or args.all:
        towns = sorted(client.get_available_maps())
        print("the simulator's towns:\n  " + "\n  ".join(towns))
        if args.list:
            return 0
        if args.towns:
            wanted = [t.strip() for t in args.towns.split(",") if t.strip()]
            missing = [t for t in wanted if t not in {p.split("/")[-1] for p in towns}]
            if missing:
                print(f"not towns of this simulator: {', '.join(missing)}", file=sys.stderr)
                return 2
            towns = [p for p in towns if p.split("/")[-1] in wanted]
        else:                                           # towns only: not AirSimAssets and the like, not _Opt copies
            towns = [p for p in towns if p.split("/")[-1].startswith("Town") and not p.endswith("_Opt")]
        print("to export: " + ", ".join(p.split("/")[-1] for p in towns))
        if args.out:
            print("--out names one file: it cannot go with --all", file=sys.stderr)
            return 2
        start = client.get_world().get_map().name
        failed = []
        for path in towns:
            name = path.split("/")[-1]
            out = os.path.join(REPO, "maps", f"{name}.map.json.gz")
            if os.path.exists(out) and not args.force:
                print(f"{name}: already exported ({out}); --force replaces it")
                continue
            print(f"{name}: loading ...", flush=True)
            try:
                client.set_timeout(args.load_timeout)
                world = client.load_world(path)
                client.set_timeout(30.0)
                export(client, world, out, args.road_spacing)
            except Exception as exc:                    # one town failing does not stop the others
                print(f"{name}: FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
                failed.append(name)
        client.set_timeout(args.load_timeout)
        if client.get_world().get_map().name.split("/")[-1] != start.split("/")[-1]:
            print(f"loading back {start.split('/')[-1]} ...", flush=True)
            client.load_world(start.split("/")[-1])      # the map's name is a path; loading takes the town's name
        print("done" + (f"; failed: {', '.join(failed)}" if failed else ""))
        return 1 if failed else 0

    world = client.get_world()
    name = world.get_map().name.split("/")[-1]
    out = args.out or os.path.join(REPO, "maps", f"{name}.map.json.gz")
    if os.path.exists(out) and not args.force:
        print(f"{out} exists; --force replaces it", file=sys.stderr)
        return 1
    export(client, world, out, args.road_spacing)
    return 0


def export(client, world, out: str, road_spacing: float) -> None:
    """The loaded town, written to `out`, with its summary printed."""
    import carla

    carla_map = world.get_map()
    name = carla_map.name.split("/")[-1]

    objects = list(world.get_environment_objects(carla.CityObjectLabel.Any))
    roads = [w.transform.location for w in carla_map.generate_waypoints(road_spacing)]
    source = {"exported": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
              "client_version": client.get_client_version(), "server_version": client.get_server_version(),
              "map_path": carla_map.name, "road_spacing_m": road_spacing, "script": "scripts/export_map.py"}
    data = carla_export.map_data(name, objects, roads, source)

    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    carla_export.write_map(out, data)
    print(summary(data))
    print(f"written: {out}")
    print(f"sha256:  {digest(out)}")


if __name__ == "__main__":
    sys.exit(main())
