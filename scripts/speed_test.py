#!/usr/bin/env python3
"""Measure what the drone really does: its speed, its climb and descent, and how far it runs past a waypoint.

    python scripts/speed_test.py                          # the mock: seconds, no simulator
    python scripts/speed_test.py --check-only             # choose the test line and check it; fly nothing
    python scripts/speed_test.py --sim airsim --block s1  # CarlaAir, running, Town10HD, a fresh launch

WHY. The route planner costs a leg by a flying speed and a climb rate, and
keeps 2 m from everything. Until this is flown both numbers are assumed
(configs/staticmap/town10hd.toml says so), and an earlier phase saw a drone
run about 2.8 m past a pad. Faster flights need those three facts measured.

WHAT IS FLOWN. One drone, over open ground by its pad, on a straight test
line the script chooses: the first heading from the pad along which every
leg below, and 15 m beyond its end, is clear by the guardian's own
static-obstacle rule. Then, for each speed in --speeds:

    level       out along the line and back, at the low altitude
    climb       straight up from the low altitude to the high one, and straight down again
    slant       out along the line WHILE climbing to the high altitude, and back down

Each leg is one GO_TO_WAYPOINT, followed by a 3 s hold so that overshoot and
settling are seen. No model runs. The plan is checked before anything flies.

WHAT IS MEASURED is in `agentic_nav/flight_metrics.py`: from the drone's
position, read 20 times a second on its own connection while it flies (the
mock's exact trace stands in for that on the mock), never from the command
sent. Collisions are polled as for the navigation flight.

Outputs, under runs/speed/ by default (not committed):

    speed-test-<sim>-<stamp>[-<block>].jsonl      a header, then one row per leg with its measurements
    speed-test-<sim>-<stamp>[-<block>].md         the legs, the summary per kind and speed, what it says
    speed-test-<sim>-<stamp>[-<block>].samples.json.gz    every position sample
    speed-test-<sim>-<stamp>[-<block>].raw.json.gz        what was flown, written the moment the flight ends and
                                                          before anything is worked out: nothing is lost to a slip after

Exit code 0 when every leg was flown and measured and nothing was touched but the ground.

ON THE MOCK the numbers are the model's own: a point at exactly the commanded
speed, no overshoot. That run checks this script, not the drone.
"""

from __future__ import annotations

import argparse
import gzip
import io
import json
import math
import os
import sys
import threading
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO not in sys.path:
    sys.path.insert(0, REPO)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import nav_flight
from nav_flight import DEFAULT_MAP, DRONE, polled_contacts, prepare
PAD = nav_flight.PAD  # noqa: E402

from agentic_nav.flight_metrics import Sample, from_knots, kind_of, leg_metrics, summarise  # noqa: E402
from agentic_uav.control.contacts import is_ground  # noqa: E402
from agentic_uav.control.monitor import SeparationMonitor  # noqa: E402
from agentic_uav.control.navigation import Waypoint  # noqa: E402
from agentic_uav.control.skills import GoToWaypointCommand, HoldPositionCommand, LandCommand, TakeOffCommand  # noqa: E402
from agentic_uav.control.static_nav import StaticNav, parse_static_map  # noqa: E402
from agentic_uav.experiments.nav_flight import verdict  # noqa: E402
from agentic_uav.experiments.provenance import provenance  # noqa: E402
from agentic_uav.experiments.runner import load_toml  # noqa: E402
from agentic_uav.experiments.team_flight import DroneMission, fly_team  # noqa: E402

DEFAULT_OUT = os.path.join(REPO, "runs", "speed")
HOLD_S = 3.0
BEYOND_M = 15.0               # the test line is checked this far past its end: room for a drone that runs on
SAMPLE_HZ = 20.0


def legs_for(length_m: float, heading_deg: float, low_m: float, high_m: float, speeds: list[float]) -> list[dict]:
    """The legs flown, in order: each with where it starts and ends (x, y, altitude) and the speed commanded."""
    h = math.radians(heading_deg)
    far = (PAD[0] + length_m * math.cos(h), PAD[1] + length_m * math.sin(h))
    near_low, near_high = (PAD[0], PAD[1], low_m), (PAD[0], PAD[1], high_m)
    far_low, far_high = (far[0], far[1], low_m), (far[0], far[1], high_m)
    legs = []
    for v in speeds:
        for a, b in ((near_low, far_low), (far_low, near_low),             # level, out and back
                     (near_low, near_high), (near_high, near_low),         # straight up and down
                     (near_low, far_high), (far_high, near_low)):          # on a slant, up and down
            legs.append({"from": a, "to": b, "speed_mps": v, "kind": kind_of(a, b)})
    return legs


def line_problems(nav: StaticNav, length_m: float, heading_deg: float, low_m: float, high_m: float) -> list[str]:
    """Why the test line along `heading_deg` may not be flown, with BEYOND_M of room past its end; [] if it may."""
    h = math.radians(heading_deg)
    end = (PAD[0] + (length_m + BEYOND_M) * math.cos(h), PAD[1] + (length_m + BEYOND_M) * math.sin(h))
    back = (PAD[0] - BEYOND_M * math.cos(h), PAD[1] - BEYOND_M * math.sin(h))
    found = []
    for a, b in (((*back, low_m), (*end, low_m)), ((*back, high_m), (*end, high_m)), ((*back, low_m), (*end, high_m)),
                 ((PAD[0], PAD[1], 0.0), (PAD[0], PAD[1], high_m + BEYOND_M / 3.0))):
        found += nav.problems([a, b])
    return found


def choose_heading(nav: StaticNav, length_m: float, low_m: float, high_m: float, asked: float | None) -> float | None:
    """The asked heading if it is clear; else the first clear one, looking away from the town first (south, then round)."""
    if asked is not None:
        return asked if not line_problems(nav, length_m, asked, low_m, high_m) else None
    for step in range(36):
        heading = (180.0 + (step + 1) // 2 * 10.0 * (1 if step % 2 else -1)) % 360.0
        if not line_problems(nav, length_m, heading, low_m, high_m):
            return heading
    return None


def mission_for(legs: list[dict], low_m: float) -> DroneMission:
    commands = [TakeOffCommand(altitude_m=low_m, speed_mps=3.0), HoldPositionCommand(HOLD_S)]
    for leg in legs:
        x, y, alt = leg["to"]
        commands += [GoToWaypointCommand(Waypoint(round(x, 2), round(y, 2), alt), speed_mps=leg["speed_mps"]),
                     HoldPositionCommand(HOLD_S)]
    return DroneMission(DRONE, tuple(commands + [LandCommand()]))


class Sampler:
    """Reads the drone's true position SAMPLE_HZ times a second on its own connection, with the flight's clock.

    It HAS a thread; it is not one. The first version subclassed `threading.Thread` and kept its stop flag in
    `self._stop` -- which is the name of a method `Thread.join` calls. The first live speed test (2026-11-14) flew
    all its legs and then died stopping the sampler, `TypeError: 'Event' object is not callable`, before a single
    result was written. The mock never ran this class, so no test had. `tests/test_flight_metrics.py` now does.
    """

    def __init__(self, adapter, clock) -> None:
        self.adapter, self.clock = adapter, clock
        self.raw: list[tuple[float, float, float, float]] = []
        self.errors = 0
        self._halt = threading.Event()
        self._thread = threading.Thread(target=self._run, daemon=True, name="speed-test-sampler")

    def _run(self) -> None:
        while not self._halt.is_set():
            try:
                p = self.adapter.get_pose(DRONE)
                self.raw.append((self.clock.now(), p.x, p.y, p.z))
            except Exception:
                self.errors += 1                    # counted, never raised: sampling must not disturb a flight
            self._halt.wait(1.0 / SAMPLE_HZ)

    def start(self) -> None:
        self._thread.start()

    def stop(self) -> None:
        self._halt.set()
        self._thread.join(timeout=5.0)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--sim", choices=("mock", "airsim"), default="mock")
    parser.add_argument("--speeds", type=float, nargs="+", default=[3.0, 5.0, 8.0], help="speeds commanded, m/s (default 3 5 8)")
    parser.add_argument("--length", type=float, default=40.0, help="the test line's length in metres (default 40)")
    parser.add_argument("--low", type=float, default=10.0, help="the low altitude (default 10)")
    parser.add_argument("--high", type=float, default=25.0, help="the high altitude (default 25)")
    parser.add_argument("--heading", type=float, help="the line's heading from the pad, degrees (0 north, 90 east); default: chosen")
    parser.add_argument("--map", default=DEFAULT_MAP)
    parser.add_argument("--pad", type=float, nargs=2, metavar=("X", "Y"),
                        help="fly from this pad, not the spawn (another town's mission pads_at; 2026-12-12)")
    parser.add_argument("--check-only", action="store_true", help="choose and check the line; fly nothing")
    parser.add_argument("--out", default=DEFAULT_OUT)
    parser.add_argument("--block", metavar="LABEL")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=41451)
    args = parser.parse_args(argv)
    if not (0 < args.low < args.high):
        parser.error("--low must be above the ground and below --high")
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, OSError):
        pass

    global PAD
    if args.pad:
        PAD = (float(args.pad[0]), float(args.pad[1]))
    started_wall = time.strftime("%Y-%m-%dT%H:%M:%S")
    print("reading the static map ...", flush=True)
    nav = StaticNav(parse_static_map(load_toml(args.map), args.map))
    heading = choose_heading(nav, args.length, args.low, args.high, args.heading)
    if heading is None:
        why = line_problems(nav, args.length, args.heading, args.low, args.high) if args.heading is not None else []
        print("NO CLEAR TEST LINE" + (f" along {args.heading:g} degrees: {why[0]}" if why else
                                      f" of {args.length:g} m from the pad in any direction: try a shorter --length"))
        return 1
    legs = legs_for(args.length, heading, args.low, args.high, args.speeds)
    mission = mission_for(legs, args.low)
    far = legs[0]["to"]
    lines = [f"# Speed test — {args.sim}", "",
             f"Run {started_wall}, `scripts/speed_test.py`. Test line from the pad at ({PAD[0]:g}, {PAD[1]:g}) along {heading:g}° to "
             f"({far[0]:.1f}, {far[1]:.1f}), {args.length:g} m, between {args.low:g} m and {args.high:g} m; clear by the "
             f"static-obstacle rule with {BEYOND_M:g} m to spare past each end. {len(legs)} legs at "
             f"{', '.join(f'{v:g}' for v in args.speeds)} m/s.", ""]
    print("\n".join(lines))
    if args.check_only:
        print("checked only: nothing flown")
        return 0

    scene, connect, clock, layout, world = prepare(args.sim, args.host, args.port, nav, PAD)
    monitor = sampler = None
    if world is None:
        monitor = SeparationMonitor(connect(), [DRONE])
        monitor.start()
        sampler = Sampler(connect(), clock)
        sampler.start()
    os.makedirs(args.out, exist_ok=True)
    stem = f"speed-test-{args.sim}-{time.strftime('%Y%m%d-%H%M%S')}" + (f"-{args.block}" if args.block else "")
    records, polled = {DRONE: []}, None
    try:
        records = fly_team([mission], connect, clock)
    finally:
        # What was flown is written BEFORE anything is worked out from it, and whatever else goes wrong: a flight
        # takes five minutes of the simulator and a person's attention, and must not be lost to a slip afterwards.
        if sampler is not None:
            try:
                sampler.stop()
            except Exception as exc:
                print(f"the sampler did not stop cleanly: {type(exc).__name__}: {exc}", flush=True)
        try:
            polled = monitor.stop() if monitor is not None else None
        except Exception as exc:
            print(f"the collision monitor did not stop cleanly: {type(exc).__name__}: {exc}", flush=True)
        raw = {"legs": legs, "skills": [r.as_json() for r in records.get(DRONE, [])],
               "samples_ned": [] if sampler is None else [[round(v, 4) for v in s] for s in sampler.raw],
               "sample_errors": None if sampler is None else sampler.errors, "polled": polled}
        with gzip.open(os.path.join(args.out, stem + ".raw.json.gz"), "wt", encoding="utf-8") as h:
            json.dump(raw, h)
        print(f"flown   : {os.path.join(args.out, stem + '.raw.json.gz')}", flush=True)

    rows = records[DRONE]
    ground_z = (rows[0].result.details or {}).get("ground_z") if rows and rows[0].result else None
    if ground_z is None:
        print("NOT MEASURED: the take-off did not report the ground's height, so altitudes cannot be worked out")
        return 1
    if world is not None:
        knots = [(t, (p.x, p.y, ground_z - p.z)) for t, p, _ in world.trace(DRONE)]
        samples, sample_errors, contacts, polling = from_knots(knots, 1.0 / SAMPLE_HZ), 0, world.contacts(), None
    else:
        samples = [Sample(t, x, y, ground_z - z) for t, x, y, z in sampler.raw]
        sample_errors = sampler.errors
        contacts, polling = polled_contacts(polled)

    measured, problems = [], []
    goto = [r for r in rows if r.command.skill.value == "GO_TO_WAYPOINT" and not r.safety]
    for leg, record in zip(legs, goto):
        res = record.result
        row = {"kind": leg["kind"], "speed_mps": leg["speed_mps"], "from": list(leg["from"]), "to": list(leg["to"]),
               "status": None if res is None else res.status.value}
        if res is None or not res.ok:
            problems.append(f"{leg['kind']} at {leg['speed_mps']:g} m/s: " + ("skipped" if res is None else
                                                                             f"{res.status.value} {res.message}"))
        else:
            try:
                row.update(leg_metrics(samples, leg["from"], leg["to"], res.started_at, res.ended_at, HOLD_S))
            except ValueError as exc:
                problems.append(f"{leg['kind']} at {leg['speed_mps']:g} m/s: not measured ({exc})")
        measured.append(row)
    if len(goto) < len(legs):
        problems.append(f"{len(legs) - len(goto)} leg(s) never started")

    ok, why = verdict(records, contacts)
    if polling is not None and not polling["usable"]:
        ok, why = False, why + "; collisions were NOT polled during the flight"
    ok = ok and not problems
    lines += ["| Leg | Commanded m/s | Length m | Climb m | Time s | Mean m/s | Cruise m/s | Climb rate m/s | Overshoot m | Sideways m | Settled within m |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
    def cell(v, digits=2):
        return "" if v is None else f"{v:.{digits}f}"
    for row in measured:
        if "length_m" not in row:
            lines.append(f"| {row['kind']} | {row['speed_mps']:g} | not measured ({row['status']}) | | | | | | | | |")
            continue
        lines.append(f"| {row['kind']} | {row['speed_mps']:g} | {row['length_m']:.1f} | {row['climb_m']:+.1f} | "
                     f"{row['duration_s']:.1f} | {cell(row['mean_speed_mps'])} | {cell(row['cruise_speed_mps'])} | "
                     f"{cell(row['climb_rate_mps'])} | {row['overshoot_m']:.2f} | {row['lateral_m']:.2f} | "
                     f"{row['settle_error_m']:.2f} |")
    summary = {}
    lines += ["", "| Kind | Commanded m/s | Legs | Mean m/s | Cruise m/s | Climb rate m/s | Worst overshoot m | Worst sideways m |",
              "|---|---|---|---|---|---|---|---|"]
    for kind in ("level", "climb", "descent", "slant up", "slant down"):
        for v in args.speeds:
            group = [r for r in measured if r["kind"] == kind and r["speed_mps"] == v and "length_m" in r]
            if not group:
                continue
            s = summarise(group)
            summary[f"{kind} @ {v:g}"] = s
            lines.append(f"| {kind} | {v:g} | {s['legs']} | {cell(s['mean_speed_mps'])} | {cell(s['cruise_speed_mps'])} | "
                         f"{cell(s['climb_rate_mps'])} | {s['overshoot_max_m']:.2f} | {s['lateral_max_m']:.2f} |")
    done = [r for r in measured if "length_m" in r]
    worst = max((r["overshoot_m"] for r in done), default=0.0)
    clearance = nav.cfg.clearance_m
    lines += ["", f"Position samples: {len(samples)}" + ("" if world is not None else f" at {SAMPLE_HZ:g} Hz, {sample_errors} failed")
              + ("; the mock's exact trace" if world is not None else "") + ".",
              f"Worst overshoot on any leg: {worst:.2f} m; the routes' sideways clearance is {clearance:g} m"
              + (" — **over the clearance**." if worst > clearance else "."),
              f"Contacts with anything but the ground: {len([c for c in contacts if not is_ground(c.get('object', ''))])}.",
              "", f"**Speed test: {'MEASURED' if ok else 'NOT COMPLETE'}** — " + ("; ".join(problems) or why) + ".", ""]
    if world is not None:
        lines += ["On the mock these are the model's own numbers (a point at exactly the commanded speed): this run "
                  "checks the script, not the drone.", ""]
    print("\n".join(lines[4:]))

    header ={"kind": "header", "t": started_wall, "sim": args.sim, "drone": DRONE, "heading_deg": heading,
              "length_m": args.length, "low_m": args.low, "high_m": args.high, "speeds_mps": args.speeds,
              "ground_z": ground_z, "static_map": nav.as_json(), "summary": summary, "samples": len(samples),
              "sample_errors": sample_errors, "contacts": contacts, "collision_polling": polling,
              "layout": layout["layout"], "code": provenance(), "measured": ok, "problems": problems, "verdict": why}
    with io.open(os.path.join(args.out, stem + ".jsonl"), "w", encoding="utf-8", newline="\n") as h:
        h.write(json.dumps(header) + "\n")
        for row in measured:
            h.write(json.dumps(row) + "\n")
    with io.open(os.path.join(args.out, stem + ".md"), "w", encoding="utf-8", newline="\n") as h:
        h.write("\n".join(lines) + "\n")
    with gzip.open(os.path.join(args.out, stem + ".samples.json.gz"), "wt", encoding="utf-8") as h:
        json.dump([[round(s.t, 3), round(s.x, 3), round(s.y, 3), round(s.altitude, 3)] for s in samples], h)
    print(f"raw     : {os.path.join(args.out, stem + '.jsonl')}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
