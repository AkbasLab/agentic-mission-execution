"""Does a drone flying over another pull it up into a contact? A controlled test in CarlaAir (2026-12-04).

    python scripts/overhead_test.py                        # the threshold sweeps: gaps 10, 25, 40 m
    python scripts/overhead_test.py --gaps 25 --offsets 2,1,0.5

Why: in the live flight of 2026-11-30 00:16 (`live-demo-4d-fast2`) Drone2, hovering at 14.1 m, rose to 28.5 m in
0.11 s as Drone1 flew 0.5 m across and 14.4 m above it, and the two touched. The first run of this test
(2026-12-04 12:53, `runs/overhead/overhead-20261204-125308.jsonl`) reproduced it: 25 m above, nothing at 5 m and 2 m
across; straight over, as Drone1 came within 0.3-0.7 m across, Drone2 jumped 14.5 -> 39.9 m in 0.06 s, touched it,
and stayed stuck there for good.

So each sweep can find one contact only, and uses one lower drone up. The test: Drone2, Drone3 and Drone4 each hover
at --low m over their own spot on open ground west of the pads ((-40, 0), (-40, -25), (-40, 25): clear of everything
from 3 to 57 m on the static map); Drone1 flies straight over a spot, west to east, at --low plus one gap, with the
sideways offset stepping down (--offsets) until the lower drone is moved -- that gap's threshold -- then goes on to
the next spot and the next gap. Its way back between passes runs 12.5 m from every spot. Everything is polled 20
times a second; for each pass the record says how far and how fast the lower drone moved, the closest the two came
(across, and in all), and whether AirSim logged a contact between them. Ctrl+C: every drone hovers where it is, and
what was flown is written. Needs a FRESH CarlaAir in Town10HD (the drones are added at runtime, as in the team
flights). This changes no code that flies the missions.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import threading
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav.team import team_pads  # noqa: E402
from agentic_uav.simulator.airsim_adapter import AirSimAdapter  # noqa: E402
from agentic_uav.simulator.scenario_manager import ensure_vehicles  # noqa: E402

UP = "Drone1"
SPOTS = {"Drone2": (-40.0, 0.0), "Drone3": (-40.0, -25.0), "Drone4": (-40.0, 25.0)}
WAYS = {"Drone2": [(-25.0, 4.0)], "Drone3": [(-10.0, 8.0), (-10.0, -25.0)], "Drone4": [(-20.0, 12.0), (-20.0, 25.0)]}
HALF = 35.0                        # a pass runs from 35 m west of the spot to 35 m east of it
BACK = 12.5                        # the way back: this far from the spot, on the side away from the others
POLL_HZ = 20.0
MOVED_M = 1.0                      # the lower drone's height off its hover by more than this: it was moved


def poll(client, names, grounds, out, stop):
    while not stop.is_set():
        t = time.perf_counter()
        row = {"t": t}
        for d in names:
            p = client.simGetVehiclePose(vehicle_name=d).position
            c = client.simGetCollisionInfo(vehicle_name=d)
            row[d] = (p.x_val, p.y_val, grounds[d] - p.z_val, c.object_name, c.time_stamp)
        out.append(row)
        time.sleep(max(0.0, 1.0 / POLL_HZ - (time.perf_counter() - t)))


def go(client, d, points, speed, grounds):
    """Fly `d` along (x, y, altitude) points and wait until it is there."""
    import airsim
    path = [airsim.Vector3r(x, y, grounds[d] - a) for x, y, a in points]
    client.moveOnPathAsync(path, speed, timeout_sec=120, vehicle_name=d).join()
    client.hoverAsync(vehicle_name=d).join()


def hover_all(client, names):
    for d in names:
        try:
            client.hoverAsync(vehicle_name=d)
        except Exception:                                  # noqa: BLE001 -- a stop must not fail
            pass


def judge(samples, low_d, low, began_stamps):
    """What happened to the lower drone during one pass."""
    alts = [s[low_d][2] for s in samples]
    worst = max(abs(a - low) for a in alts)
    fastest = max((abs(b[low_d][2] - a[low_d][2]) / max(b["t"] - a["t"], 1e-3)
                   for a, b in zip(samples, samples[1:])), default=0.0)
    closest = min(math.dist(s[low_d][:3], s[UP][:3]) for s in samples)
    across = min(math.hypot(s[low_d][0] - s[UP][0], s[low_d][1] - s[UP][1]) for s in samples)
    # The closest across while the lower drone was still where it hovered: the distance that set it off.
    still = [math.hypot(s[low_d][0] - s[UP][0], s[low_d][1] - s[UP][1]) for s in samples
             if abs(s[low_d][2] - low) <= MOVED_M]
    contact = any(samples[-1][d][4] != began_stamps[d] and samples[-1][d][3] in (low_d, UP) for d in (low_d, UP))
    return {"moved_m": round(worst, 2), "fastest_mps": round(fastest, 1), "closest_m": round(closest, 2),
            "closest_across_m": round(across, 2), "across_before_m": round(min(still), 2) if still else None,
            "highest_m": round(max(alts), 2), "lowest_m": round(min(alts), 2), "contact": contact,
            "moved": worst > MOVED_M}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=41451)
    ap.add_argument("--low", type=float, default=14.0, help="the lower drones' hover height, m (14, as at P05)")
    ap.add_argument("--gaps", default="10,25,40", help="one sweep per gap (Drone1 above the lower drone), m; "
                    "at most three, one lower drone each")
    ap.add_argument("--offsets", default="2,1.5,1,0.75,0.5,0.25,0", help="sideways offsets, largest first, m")
    ap.add_argument("--speed", type=float, default=8.0)
    args = ap.parse_args(argv)
    gaps = [float(g) for g in args.gaps.split(",")]
    offsets = sorted((float(o) for o in args.offsets.split(",")), reverse=True)
    lows = list(SPOTS)[:len(gaps)]
    if len(gaps) > len(SPOTS):
        ap.error(f"at most {len(SPOTS)} gaps: one lower drone each")

    import airsim  # noqa: F401  -- only now: --help needs no simulator
    adapter = AirSimAdapter.connect(args.host, args.port)
    client = adapter.client
    names = [UP, *SPOTS]
    ensure_vehicles(adapter, names, settle=time.sleep, pads=team_pads(names))
    time.sleep(3.0)
    grounds = {d: adapter.get_pose(d).z for d in names}
    print("grounds:", {d: round(g, 2) for d, g in grounds.items()}, flush=True)
    for d in names:
        client.enableApiControl(True, vehicle_name=d)
        client.armDisarm(True, vehicle_name=d)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    os.makedirs(os.path.join(ROOT, "runs", "overhead"), exist_ok=True)
    out_path = os.path.join(ROOT, "runs", "overhead", f"overhead-sweep-{stamp}.jsonl")
    results = []
    try:
        for d in lows:                                     # one at a time, each by its own way, then Drone1
            pad = team_pads(names)[d]
            client.takeoffAsync(vehicle_name=d).join()
            go(client, d, [(pad[0], pad[1], args.low), *[(x, y, args.low) for x, y in WAYS[d]],
                           (*SPOTS[d], args.low)], 5.0, grounds)
        client.takeoffAsync(vehicle_name=UP).join()
        for low_d, gap in zip(lows, gaps):
            sx, sy = SPOTS[low_d]
            back = sy + (BACK if sy >= 0 else -BACK)
            high = args.low + gap
            for off in offsets:
                y = sy + off
                here = adapter.get_pose(UP)
                go(client, UP, [(here.x, here.y, high), (-5.0, here.y, high), (-5.0, back, high),
                                (sx - HALF, back, high), (sx - HALF, y, high)], args.speed, grounds)
                time.sleep(3.0)
                began = {d: client.simGetCollisionInfo(vehicle_name=d).time_stamp for d in names}
                samples, stop = [], threading.Event()
                th = threading.Thread(target=poll, args=(client.__class__(ip=args.host, port=args.port),
                                                        [UP, low_d], grounds, samples, stop), daemon=True)
                th.start()
                go(client, UP, [(sx + HALF, y, high)], args.speed, grounds)
                time.sleep(2.0)
                stop.set()
                th.join()
                r = {"lower": low_d, "gap_m": gap, "offset_m": off, "low_m": args.low, "high_m": high,
                     "speed_mps": args.speed, **judge(samples, low_d, args.low, began)}
                results.append(r)
                with open(out_path, "a", encoding="utf-8", newline="\n") as f:
                    f.write(json.dumps({**r, "samples": [{"t": round(s["t"] - samples[0]["t"], 3),
                                                          **{d: [round(v, 3) if isinstance(v, float) else v
                                                                 for v in s[d][:4]] for d in (UP, low_d)}}
                                                         for s in samples]}) + "\n")
                print(f"{low_d} gap {gap:4.1f} m offset {off:4.2f} m: closest across {r['closest_across_m']:4.2f} m "
                      f"(still in place down to {r['across_before_m']} m), moved {r['moved_m']:5.2f} m "
                      f"at up to {r['fastest_mps']:5.1f} m/s, contact {'YES' if r['contact'] else 'no'}", flush=True)
                if r["moved"]:
                    break                                  # this lower drone is used up: the next gap
    except KeyboardInterrupt:
        print("stopped by hand: every drone hovers where it is", flush=True)
    finally:
        hover_all(client, names)
    if results:
        print("\n| lower | gap m | offset m | closest across m | still in place down to m | moved m | contact |")
        print("|---|---|---|---|---|---|---|")
        for r in results:
            print(f"| {r['lower']} | {r['gap_m']:g} | {r['offset_m']:g} | {r['closest_across_m']} | "
                  f"{r['across_before_m']} | {r['moved_m']} | {'YES' if r['contact'] else 'no'} |")
        print(f"\nrecord: {out_path}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
