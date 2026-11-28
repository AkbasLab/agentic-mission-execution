"""What the map file holds, made from CARLA's own objects. No `import carla` here, so it is tested without one.

    data = map_data("Town10HD", environment_objects, road_locations, source={...})
    write_map(path, data)

`scripts/export_map.py` connects to the simulator and hands this module what
CARLA returns: `world.get_environment_objects()` (each with a `type`, a `name`
and a `bounding_box` whose location, extent and rotation are in the world's
frame) and the road waypoints' locations. Only attributes are read.
"""

from __future__ import annotations

import gzip
import json
import math
from typing import Any

from .static_map import FORMAT, FRAME, parse_map


def _r(value: float) -> float:
    value = float(value)
    if not math.isfinite(value):
        raise ValueError(f"CARLA returned a number that is not finite: {value!r}")
    return round(value, 3)


def object_record(obj: Any) -> dict[str, Any]:
    """One environment object as the map file records it."""
    box = obj.bounding_box
    return {
        "label": str(obj.type).split(".")[-1],
        "name": str(getattr(obj, "name", "")),
        "id": str(getattr(obj, "id", "")),
        "center": [_r(box.location.x), _r(box.location.y), _r(box.location.z)],
        "extent": [_r(abs(box.extent.x)), _r(abs(box.extent.y)), _r(abs(box.extent.z))],
        "rotation": [_r(box.rotation.pitch), _r(box.rotation.yaw), _r(box.rotation.roll)],
    }


def map_data(name: str, objects, road_locations, source: dict[str, Any]) -> dict[str, Any]:
    """The whole file: sorted, so the same town always gives the same bytes; checked by the reader before it is kept."""
    records = sorted((object_record(o) for o in objects), key=lambda r: (r["label"], r["name"], r["id"], r["center"]))
    roads = sorted({(_r(p.x), _r(p.y), _r(p.z)) for p in road_locations})
    data = {"format": FORMAT, "frame": FRAME, "map": name, "source": source, "objects": records,
            "roads": [list(p) for p in roads]}
    parse_map(data)
    return data


def write_map(path: str, data: dict[str, Any]) -> None:
    """Write the map file; compressed when `path` ends in `.gz`, with no time stamp inside, so the same map is the same bytes."""
    body = (json.dumps(data, separators=(",", ":")) + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        if path.endswith(".gz"):
            with gzip.GzipFile(filename="", mode="wb", fileobj=handle, mtime=0) as packed:
                packed.write(body)
        else:
            handle.write(body)
