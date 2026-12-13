#!/usr/bin/env python3
"""Fly one drone across the town and back on planned routes that keep clear of everything on the static map.

    python scripts/nav_flight.py --goal 230 -150 6                  # the mock: seconds, no simulator
    python scripts/nav_flight.py --goal 230 -150 6 --check-only     # plan and check, fly nothing
    python scripts/nav_flight.py --goal 230 -150 6 --sim airsim     # CarlaAir, running, Town10HD

A goal is x y altitude in the drones' own frame (the top view's coordinates):
x north and y east of Drone1's pad, altitude above the pad's ground. Several
--goal are flown in order. The drone takes off to the routes' floor, flies to
each goal by the any-height planner's route, holds, flies back over its pad
and lands (`agentic_uav/experiments/nav_flight.py`). No model runs.

THE PLAN IS CHECKED BEFORE ANYTHING FLIES, by the guardian's own
static-obstacle rule; a plan with a problem is printed and not flown.
--straight ALT flies straight lines at one height instead of planned routes:
on the mock only, to show what the check refuses and (with --fly-anyway) what
the town does to a drone that flies it regardless.

Outputs, under runs/nav/ by default (not committed):

    nav-flight-<sim>-<stamp>[-<block>].jsonl   a header (the plan, the manifest, the verdict), then one row per skill
    nav-flight-<sim>-<stamp>[-<block>].md      the route, the skills, the verdict

Exit code 0 only if the plan was clear and (unless --check-only) every skill
succeeded with nothing touched but the ground. In CarlaAir the drone's
collision record is polled ten times a second while it flies; a flight whose
polling did not work is NOT MET.

FOR AIRSIM: the simulator must be up on Town10HD with ONE drone declared, on
a fresh launch (leftover drones are refused, as for every live flight). The
script resets the scene, as every flight script does. The top view
(scripts/top_view.py) may be open to watch.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import sys
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO not in sys.path:
    sys.path.insert(0, REPO)

from agentic_uav.control.contacts import is_ground  # noqa: E402
from agentic_uav.control.monitor import SeparationMonitor  # noqa: E402
from agentic_uav.control.static_nav import NoRouteError, StaticNav, parse_static_map  # noqa: E402
from agentic_uav.core.clock import RealClock  # noqa: E402
from agentic_uav.experiments.nav_flight import (  # noqa: E402
    nav_mission, plan_length, plan_problems, plan_tracks, straight_mission, verdict)
from agentic_uav.experiments.provenance import provenance  # noqa: E402
from agentic_uav.experiments.runner import load_toml  # noqa: E402
from agentic_uav.experiments.team_flight import fly_team  # noqa: E402
from agentic_uav.simulator.airsim_adapter import AIRSIM_PORT, AirSimAdapter  # noqa: E402
from agentic_uav.simulator.mock_adapter import MockVehicleAdapter, MockWorld  # noqa: E402
from agentic_uav.simulator.scenario_manager import ensure_vehicles  # noqa: E402

DRONE = "Drone1"
PAD = (0.0, 0.0)
DEFAULT_OUT = os.path.join(REPO, "runs", "nav")
DEFAULT_MAP = os.path.join(REPO, "configs", "staticmap", "town10hd.toml")
RESET_SETTLE_S = 2.0          # as scenario_manager.reset_world waits


def prepare(sim: str, host: str, port: int, nav: StaticNav, pad: tuple[float, float] = PAD):
    """The scene, a connection factory, a clock and (mock only) the world. Reset, with Drone1 and no other."""
    world = None
    if sim == "mock":
        world = MockWorld(declared=(DRONE,), obstacle_at=nav.hit)
        scene = MockVehicleAdapter(world)
        clock = world.clock

        def connect():
            return MockVehicleAdapter(world)
    else:
        scene = AirSimAdapter.connect(host, port)
        clock = RealClock()

        def connect():
            return AirSimAdapter.connect(host, port)
    scene.reset()
    clock.sleep(RESET_SETTLE_S)
    scene.confirm_connection()
    if tuple(pad) == PAD:
        layout = ensure_vehicles(scene, [DRONE], settle=clock.sleep)
    else:                       # another town's pad, off its cluttered spawn (2026-12-12): placed there, as live teams are
        layout = ensure_vehicles(scene, [DRONE], settle=clock.sleep, pads={DRONE: tuple(pad)})
    return scene, connect, clock, layout, world


def polled_contacts(result: dict) -> tuple[list[dict], dict]:
    """From the monitor's result: the contacts a verdict is to judge, and how the polling went.

    WHY POLLED. AirSim keeps only the most recent collision and every landing ends touching the ground, so a read
    after the flight can never show a contact made on the way (`control/monitor.py`, measured 2026-10-06). The first
    four live navigation flights, 2026-11-11, were read that way: their records say what the LAST contact was,
    no more. From here the drone's collision record is polled while it flies.

    A contact with the free camera is a simulator artifact (`control/contacts.py`) and is set aside, kept in the
    record but not judged. Polling that took no sample, or failed on one sample in ten or more, is not usable:
    the flight is then NOT MET, because a clean flight has not been shown.
    """
    judged = [{"drone": c["drone"], "object": c["object"], "kind": c["kind"], "at_s": c["first_at_s"],
               "last_at_s": c["last_at_s"], "events": c["events"], "penetration_m": c["max_penetration_depth"]}
              for c in result.get("collisions_polled", []) if c["kind"] != "camera"]
    camera = [c for c in result.get("collisions_polled", []) if c["kind"] == "camera"]
    samples, errors = result.get("samples", 0), result.get("sample_errors", 0)
    usable = bool(result.get("measured")) and samples > 0 and errors * 10 < samples + errors
    return judged, {"source": "SeparationMonitor", "interval_s": result.get("interval_s"), "samples": samples,
                    "sample_errors": errors, "usable": usable, "camera": camera}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--goal", type=float, nargs=3, action="append", required=True, metavar=("X", "Y", "ALT"))
    parser.add_argument("--sim", choices=("mock", "airsim"), default="mock")
    parser.add_argument("--speed", type=float, default=5.0, help="flying speed in m/s (default 5)")
    parser.add_argument("--hold", type=float, default=5.0, help="seconds held at each goal (default 5)")
    parser.add_argument("--map", default=DEFAULT_MAP, help="the static-map manifest (default configs/staticmap/town10hd.toml)")
    parser.add_argument("--check-only", action="store_true", help="plan and check; fly nothing")
    parser.add_argument("--straight", type=float, metavar="ALT", help="mock only: straight lines at this altitude, no planner")
    parser.add_argument("--fly-anyway", action="store_true", help="mock only, with --straight: fly a plan that failed its check")
    parser.add_argument("--out", default=DEFAULT_OUT)
    parser.add_argument("--block", metavar="LABEL", help="short label appended to the file names")
    parser.add_argument("--host", default="127.0.0.1", help="AirSim host")
    parser.add_argument("--port", type=int, default=AIRSIM_PORT)
    args = parser.parse_args(argv)
    if args.sim == "airsim" and (args.straight is not None or args.fly_anyway):
        parser.error("--straight and --fly-anyway are for the mock: an unplanned or refused path is never flown in CarlaAir")
    if args.fly_anyway and args.straight is None:
        parser.error("--fly-anyway goes with --straight")

    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, OSError):
        pass

    started_wall = time.strftime("%Y-%m-%dT%H:%M:%S")
    print("reading the static map ...", flush=True)
    nav = StaticNav(parse_static_map(load_toml(args.map), args.map))
    goals = [tuple(g) for g in args.goal]
    try:
        mission = (straight_mission(nav, DRONE, PAD, goals, args.straight, args.speed, args.hold)
                   if args.straight is not None else nav_mission(nav, DRONE, PAD, goals, args.speed, args.hold))
    except NoRouteError as exc:
        print(f"NO ROUTE: {exc}")
        return 1
    tracks = plan_tracks(mission, PAD)
    problems = plan_problems(nav, mission, PAD)
    kind = f"straight at {args.straight:g} m" if args.straight is not None else "planned, any height"
    lines = [f"# Navigation flight — {args.sim}", "",
             f"Run {started_wall}, `scripts/nav_flight.py`. Map {nav.town.name} ({nav.cfg.sha256[:12]}…), "
             f"{len(nav.town.obstacles())} obstacles; routes {kind}; {plan_length(mission, PAD):.0f} m in all.", "",
             "| # | Skill | Through (x, y, altitude) |", "|---|---|---|"]
    for index, (command, track) in enumerate(zip(mission.commands, tracks)):
        through = " → ".join(f"({x:.0f}, {y:.0f}, {a:.0f})" for x, y, a in track[1:]) or "—"
        lines.append(f"| {index} | {command.skill.value} | {through} |")
    lines += ["", "**Static-obstacle check: " + ("CLEAR**" if not problems else "REFUSED**")] + [f"- {p}" for p in problems]
    print("\n".join(lines))

    flown = not args.check_only and (not problems or args.fly_anyway)
    records, contacts, ok, why, layout, polling = {}, [], not problems, "", None, None
    if not flown:
        why = "not flown: checked only" if not problems else "not flown: the plan failed its check"
    else:
        scene, connect, clock, layout, world = prepare(args.sim, args.host, args.port, nav)
        monitor = None
        if world is None:
            monitor = SeparationMonitor(connect(), [DRONE])       # its own connection; collisions at 10 Hz
            monitor.start()
        t0 = clock.now()
        try:
            records = fly_team([mission], connect, clock)
        finally:
            polled = monitor.stop() if monitor is not None else None
        if world is not None:
            contacts = world.contacts()
        else:
            contacts, polling = polled_contacts(polled)
        ok, why = verdict(records, contacts)
        if polling is not None and not polling["usable"]:
            ok, why = False, why + "; collisions were NOT polled during the flight, so a contact cannot be ruled out"
        ok = ok and not problems
        lines += ["", "| # | Skill | Status | Error | Start s | End s | Final altitude m |", "|---|---|---|---|---|---|---|"]
        for r in records[DRONE]:
            res, name = r.result, r.command.skill.value + (" (safety)" if r.safety else "")
            if res is None:
                lines.append(f"| {r.index} | {name} | skipped | | | | |")
                continue
            lines.append(f"| {r.index} | {name} | {res.status.value} | {res.error_code.value if res.error_code else ''} | "
                         f"{res.started_at - t0:.1f} | {res.ended_at - t0:.1f} | "
                         f"{'' if res.final_altitude_m is None else f'{res.final_altitude_m:.2f}'} |")
        hits = [c for c in contacts if not is_ground(c.get("object", ""))]
        how = "the mock world, exact" if polling is None else (
            f"polled every {polling['interval_s']:g} s while it flew: {polling['samples']} samples, "
            f"{polling['sample_errors']} failed" + (f"; {len(polling['camera'])} with the free camera, set aside"
                                                    if polling["camera"] else ""))
        lines += ["", f"Contacts with anything but the ground: {len(hits)}"
                  + (f" (first: {hits[0]['object']})" if hits else "") + f" ({how}).",
                  "", f"**Flight: {'MET' if ok else 'NOT MET'}** — {why}.", ""]
        print("\n".join(lines[-(len(records[DRONE]) + 6):]))

    os.makedirs(args.out, exist_ok=True)
    stem = f"nav-flight-{args.sim}-{time.strftime('%Y%m%d-%H%M%S')}" + (f"-{args.block}" if args.block else "")
    header = {"kind": "header", "t": started_wall, "sim": args.sim, "drone": DRONE, "goals": goals, "routes": kind,
              "speed_mps": args.speed, "static_map": nav.as_json(), "plan_problems": problems, "flown": flown,
              "tracks": [[list(p) for p in t] for t in tracks], "contacts": contacts, "collision_polling": polling,
              "layout": None if layout is None else layout["layout"], "code": provenance(), "met": ok, "verdict": why}
    with io.open(os.path.join(args.out, stem + ".jsonl"), "w", encoding="utf-8", newline="\n") as h:
        h.write(json.dumps(header) + "\n")
        for record in records.get(DRONE, []):
            h.write(json.dumps(record.as_json()) + "\n")
    with io.open(os.path.join(args.out, stem + ".md"), "w", encoding="utf-8", newline="\n") as h:
        h.write("\n".join(lines) + "\n")
    print(f"raw     : {os.path.join(args.out, stem + '.jsonl')}")
    return 0 if ok and (flown or args.check_only) else 1


if __name__ == "__main__":
    sys.exit(main())
