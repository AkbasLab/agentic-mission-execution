#!/usr/bin/env python3
"""Command, on a timetable, for a live take nobody is at the top view for (2026-12-12).

    python scripts/live_orders.py --block pursuit-6 --pursue-at 60 \
        --order 180 "Escort the pursued vehicle: stay alongside it, one of you on each side." \
        --order 300 "Show of force: close in on the pursued vehicle from opposite directions, all at once." \
        --order 480 "Everyone return home and land now."

It waits for the flight named by --block to start (its progress file's first line), then writes to the command file
the top view writes (agentic_nav/pursuit.py COMMAND_FILE): at --pursue-at, a pick of a vehicle moving in the town,
as a click on it and Pursue would; at each --order, the words. The times are seconds from the flight's first
decision. The flight carries each out as it does the top view's.

THE PICK: a CARLA vehicle moving faster than --min-speed, not one of the team's own (role_name auv_*), 60 to 220 m
from the drones' pads (--near, the mission's pads_at; mission frame); the nearest such. If none moves yet it looks again every 5 s. What it picked is printed and
kept in the command file.
"""

from __future__ import annotations

import argparse
import glob
import json
import math
import os
import sys
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO not in sys.path:
    sys.path.insert(0, REPO)

from agentic_nav.pursuit import COMMAND_FILE, describe, write_command  # noqa: E402

AIRSIM_ZERO_ON_MAP = (-172.197, 183.859)       # maps/Town10HD.frame.json: mission = map less this


def zero_on_map(frame: str | None) -> tuple[float, float]:
    """AirSim's zero on the map, from a town's frame file (2026-12-13, for the other towns); Town10HD's without one."""
    if not frame:
        return AIRSIM_ZERO_ON_MAP
    with open(frame, encoding="utf-8") as handle:
        x, y = json.load(handle)["airsim_zero_on_map"][:2]
    return float(x), float(y)


def first_decision_at(block: str, timeout_s: float) -> tuple[str, float]:
    """The flight's progress file and the wall time of its first decision (its file's first line)."""
    end = time.time() + timeout_s
    while time.time() < end:
        files = sorted(glob.glob(os.path.join(REPO, "runs", "nav-team", f"*{block}.progress.jsonl")),
                       key=os.path.getmtime)
        if files:
            path = files[-1]
            with open(path, encoding="utf-8") as handle:
                line = handle.readline()
            if line.strip():
                return path, os.path.getctime(path)
        time.sleep(2.0)
    raise SystemExit(f"no flight {block!r} started within {timeout_s:g} s")


def pick(host: str, port: int, min_speed: float, near: tuple[float, float],
         zero: tuple[float, float] = AIRSIM_ZERO_ON_MAP) -> dict | None:
    import carla
    client = carla.Client(host, port)
    client.set_timeout(10.0)
    world = client.get_world()
    best = None
    for a in world.get_actors().filter("vehicle.*"):
        if str(a.attributes.get("role_name", "")).startswith("auv_"):
            continue
        v = a.get_velocity()
        speed = math.hypot(v.x, v.y)
        if speed < min_speed:
            continue
        loc = a.get_location()
        mx, my = loc.x - zero[0], loc.y - zero[1]
        d = math.hypot(mx - near[0], my - near[1])
        if not 60.0 <= d <= 220.0:
            continue
        if best is None or d < best["distance_m"]:
            best = {"actor": a.id, "type": a.type_id, "attributes": dict(a.attributes), "distance_m": round(d, 1),
                    "speed_mps": round(speed, 1), "at": [round(mx, 1), round(my, 1)]}
    return best


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--block", required=True, help="the flight's --block label")
    parser.add_argument("--pursue-at", type=float, default=60.0)
    parser.add_argument("--order", nargs=2, action="append", default=[], metavar=("AT_S", "WORDS"))
    parser.add_argument("--min-speed", type=float, default=4.0)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=2000)
    parser.add_argument("--wait-start-s", type=float, default=600.0)
    parser.add_argument("--frame", help="the town's frame file, e.g. maps/Town03.frame.json (default Town10HD's)")
    parser.add_argument("--near", nargs=2, type=float, default=(0.0, 0.0), metavar=("X", "Y"),
                        help="the pads (the mission's pads_at), mission frame; default (0, 0)")
    args = parser.parse_args(argv)
    zero = zero_on_map(args.frame)
    path, t0 = first_decision_at(args.block, args.wait_start_s)
    print(f"flight {os.path.basename(path)} started at {time.strftime('%H:%M:%S', time.localtime(t0))}", flush=True)
    plan = [(args.pursue_at, "pursue", None)] + [(float(at), "order", words) for at, words in args.order]
    for at, kind, words in sorted(plan, key=lambda r: r[0]):
        while time.time() < t0 + at:
            time.sleep(0.5)
        if kind == "order":
            entry = write_command({"kind": "order", "text": words})
            print(f"[{time.time() - t0:6.0f} s] order: {words}", flush=True)
            continue
        chosen = None
        while chosen is None:
            chosen = pick(args.host, args.port, args.min_speed, tuple(args.near), zero)
            if chosen is None:
                print(f"[{time.time() - t0:6.0f} s] no vehicle moving 60-220 m away yet; looking again", flush=True)
                time.sleep(5.0)
        looks = describe(chosen["type"], chosen["attributes"])
        entry = write_command({"kind": "pursue", "actor": chosen["actor"], "looks_like": looks})
        print(f"[{time.time() - t0:6.0f} s] pursue: {looks} (actor {chosen['actor']}, {chosen['distance_m']} m from "
              f"the pads, {chosen['speed_mps']} m/s, at {chosen['at']})", flush=True)
    print(f"done; the command file: {COMMAND_FILE}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
