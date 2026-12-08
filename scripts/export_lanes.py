#!/usr/bin/env python3
"""Each road point's lane, from CARLA's own map (2026-11-29): its direction of travel, road, lane, and junction.

    python scripts/export_lanes.py configs/staticmap/town10hd.toml     # CarlaAir running with that town

Our road network (agentic_nav/roads.py) joins the exported road points by distance, with no direction: the mock
car never needed one. Live, a route must keep to each lane's direction, or it meets the traffic head-on. This reads,
for every road point of the map (in the map's own order), the driving lane CARLA has there: the lane's heading
(degrees, CARLA's yaw: from +x toward +y), its road, section and lane ids, whether it is in a junction, and how far
the point is from that lane's centre. Read only: nothing is spawned, moved or changed. Written beside the map as
maps/<Town>.lanes.json.gz.
"""

from __future__ import annotations

import gzip
import json
import math
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav.static_map import load_map  # noqa: E402
from agentic_uav.control.static_nav import parse_static_map  # noqa: E402
from agentic_uav.experiments.runner import load_toml  # noqa: E402


def main(argv: list[str]) -> int:
    import carla
    manifest = argv[0] if argv else os.path.join(ROOT, "configs", "staticmap", "town10hd.toml")
    cfg = parse_static_map(load_toml(manifest), manifest)
    path = cfg.map if os.path.isabs(cfg.map) else os.path.join(ROOT, cfg.map)
    town = load_map(path)
    client = carla.Client("127.0.0.1", 2000)
    client.set_timeout(30.0)
    world = client.get_world()
    amap = world.get_map()
    if not amap.name.endswith(town.name):
        print(f"CarlaAir has {amap.name} loaded, not {town.name}")
        return 2
    lanes = []
    for x, y, z in town.roads:
        wp = amap.get_waypoint(carla.Location(x, y, z), project_to_road=True, lane_type=carla.LaneType.Driving)
        loc = wp.transform.location
        lanes.append({"yaw": round(wp.transform.rotation.yaw, 2), "road": wp.road_id, "section": wp.section_id,
                      "lane": wp.lane_id, "junction": bool(wp.is_junction),
                      "off_m": round(math.hypot(loc.x - x, loc.y - y), 2)})
    out = path.replace(".map.json.gz", ".lanes.json.gz")
    with gzip.open(out, "wt", encoding="utf-8") as handle:
        json.dump({"format": 1, "map": town.name, "map_file": os.path.basename(path), "roads": len(town.roads),
                   "source": {"exported": time.strftime("%Y-%m-%dT%H:%M:%S"), "carla_map": amap.name,
                              "script": "scripts/export_lanes.py"},
                   "lanes": lanes}, handle)
    off = sorted(l["off_m"] for l in lanes)
    print(f"{len(lanes)} road points -> {out}; {sum(l['junction'] for l in lanes)} in junctions; "
          f"distance to the lane centre: median {off[len(off) // 2]:.2f} m, max {off[-1]:.2f} m")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
