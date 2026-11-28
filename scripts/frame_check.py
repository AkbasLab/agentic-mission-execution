#!/usr/bin/env python3
"""Measure where AirSim's zero is on the exported map, by reading the same objects through CARLA and through AirSim.

    python scripts/frame_check.py                         # -> maps/<Town>.frame.json
    python scripts/frame_check.py --carla-port 2100 --airsim-port 41500

READS ONLY, from both: CARLA's environment objects (name, position) and
AirSim's scene objects (`simListSceneObjects`, `simGetObjectPose`) and
vehicles' poses. It takes no API control, arms nothing, moves nothing.

WHY. The map file is in CARLA's frame; the drones are flown in AirSim's NED.
The two should differ only by where zero is (`agentic_nav/frame.py`). Each
static mesh found under the same name on both sides implies a zero; the check
passes when nearly all of them imply the same one, to within 5 cm. If they do
not, the frames differ by more than a shift and nothing may be planned on the
map until that is understood: the script says so and writes no file.

Also printed: each drone's position, on the map, and its height above the
nearest road point -- a second, independent look at the result.

Exit code 0 when the frame was measured and written.
"""

from __future__ import annotations

import argparse
import datetime
import json
import math
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO not in sys.path:
    sys.path.insert(0, REPO)

from agentic_nav.frame import consensus, implied_zero  # noqa: E402
from agentic_nav.static_map import find_map, load_map  # noqa: E402

TOLERANCE_M = 0.05
ENOUGH = 0.9                # of the pairs must imply the same zero
FEWEST = 10


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--carla-port", type=int, default=2000)
    parser.add_argument("--airsim-port", type=int, default=41451)
    parser.add_argument("--pairs", type=int, default=80, help="how many objects to compare at most (default 80)")
    parser.add_argument("--out", help="the file to write (default maps/<Town>.frame.json)")
    args = parser.parse_args(argv)

    import airsim
    import carla

    client = carla.Client(args.host, args.carla_port)
    client.set_timeout(30.0)
    world = client.get_world()
    name = world.get_map().name.split("/")[-1]
    on_map = {}
    for obj in world.get_environment_objects(carla.CityObjectLabel.Any):
        on_map.setdefault(obj.name, []).append(obj.transform.location)

    sim = airsim.VehicleClient(ip=args.host, port=args.airsim_port)
    sim.confirmConnection()
    scene = sorted(sim.simListSceneObjects("SM_.*"))
    print(f"map {name}: {len(on_map)} CARLA object names, {len(scene)} AirSim scene objects named SM_*")

    # One AirSim actor <-> the one CARLA object named after it ("<actor>_SM_0"): single static meshes, whose
    # position is the same thing on both sides.
    candidates = [(actor, on_map[actor + "_SM_0"][0]) for actor in scene
                  if len(on_map.get(actor + "_SM_0", ())) == 1]
    step = max(1, len(candidates) // args.pairs)
    zeros, rows = [], []
    for actor, where in candidates[::step][:args.pairs]:
        p = sim.simGetObjectPose(actor).position
        ned = (p.x_val, p.y_val, p.z_val)
        if not all(math.isfinite(v) for v in ned):
            continue
        zero = implied_zero((where.x, where.y, where.z), ned)
        zeros.append(zero)
        rows.append((actor, (where.x, where.y, where.z), ned, zero))
    print(f"objects found under the same name on both sides: {len(candidates)}; compared: {len(zeros)}")
    if len(zeros) < FEWEST:
        print(f"NOT MEASURED: fewer than {FEWEST} objects could be compared.")
        print("  CARLA names, a sample: ", sorted(on_map)[:8])
        print("  AirSim names, a sample:", scene[:8])
        return 1

    frame, agree = consensus(zeros, TOLERANCE_M)
    print(f"{'object':<34}{'on the map (x, y, z up)':>30}{'AirSim NED (x, y, z)':>30}{'zero it implies':>30}")
    for actor, m, ned, zero in rows[:12]:
        print(f"{actor[:33]:<34}" + "".join(f"{'(%.2f, %.2f, %.2f)' % t:>30}" for t in (m, ned, zero)))
    print(f"AirSim's zero on the map: x = {frame.ox:.3f}, y = {frame.oy:.3f}, z = {frame.oz:.3f} m "
          f"({agree} of {len(zeros)} objects within {TOLERANCE_M * 100:.0f} cm of it)")
    if agree < ENOUGH * len(zeros):
        print("NOT A PLAIN SHIFT: the objects do not imply one zero. No file written.")
        return 1

    town_path = find_map(os.path.join(REPO, "maps"), name)
    town = load_map(town_path) if os.path.isfile(town_path) else None
    vehicles = {}
    for vehicle in sim.listVehicles():
        p = sim.simGetVehiclePose(vehicle).position
        x, y, z = frame.to_map(p.x_val, p.y_val, p.z_val)
        vehicles[vehicle] = {"ned": [round(p.x_val, 3), round(p.y_val, 3), round(p.z_val, 3)],
                             "map": [round(x, 3), round(y, 3), round(z, 3)]}
        above = f", {z - town.ground_near(x, y):.2f} m above the nearest road point" if town and town.roads else ""
        print(f"{vehicle}: NED ({p.x_val:.2f}, {p.y_val:.2f}, {p.z_val:.2f}) -> map ({x:.2f}, {y:.2f}, {z:.2f}){above}")

    out = args.out or os.path.join(REPO, "maps", f"{name}.frame.json")
    record = {"map": name, "airsim_zero_on_map": [round(frame.ox, 3), round(frame.oy, 3), round(frame.oz, 3)],
              "rule": "ned = (x - ox, y - oy, -(z - oz))", "objects_compared": len(zeros), "objects_agreeing": agree,
              "tolerance_m": TOLERANCE_M, "vehicles_at_measurement": vehicles,
              "measured": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
              "script": "scripts/frame_check.py"}
    with open(out, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(record, handle, indent=2)
        handle.write("\n")
    print(f"written: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
