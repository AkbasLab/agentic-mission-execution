"""The static map: every fixed object of a CARLA town as a box, read from one file.

    town = load_map("maps/Town10HD.map.json")
    town.obstacles()                    # the boxes a drone must keep clear of
    town.ground_near(12.0, -40.0)       # the road surface's height nearest that point

WHY A FILE. The town does not change between flights, so it is read from the
simulator once (`scripts/export_map.py`) and kept: the planner, the guardian
and the top view then all read the same bytes, with no simulator running, and
a run can record which map it flew on by the file's digest.

THE FRAME is CARLA's, untouched: x and y in metres, z in metres UP. Turning
that into the mission's map metres and AirSim's NED is a translation measured
on the live simulator, and is not done here.

A BOX is conservative where it has to be. A box lying level (pitch and roll
within a degree) is its own rectangle turned by its yaw, and its top is its
centre plus its half height. A tilted box is replaced by the upright,
unturned box that holds it: its eight corners turned by yaw, pitch and roll
(Unreal's order) and their spread taken along x, y and z -- and taken as the
largest over both signs of pitch and of roll, so that a sign convention read
wrongly cannot make it smaller than it is. Town10HD shows why this is worth
the care: its trees lean a few degrees, and its `SM_Plane` meshes are flat
sheets 160 m long stored standing on end and rolled 90 degrees.

WHAT IS AN OBSTACLE. Everything in the file is static: CARLA's environment
objects are the level's own meshes (a `Car` here is a parked prop, on a roof
in Town10HD), never an actor that moves. So every box is an obstacle unless
its label is the ground's (road, sidewalk, terrain, water ...) -- and a
ground-labelled box too when it stands more than a metre above the road
surface nearest it: Town10HD has a walkway 9 m up and a rail track at 7 m.
"""

from __future__ import annotations

import functools
import gzip
import hashlib
import json
import math
import os
from dataclasses import dataclass
from typing import Any

FORMAT = 1
FRAME = "carla: x, y, z in metres, z up"
LEVEL_DEG = 1.0

# The ground itself, flown over rather than round -- unless a box so labelled stands above the ground (see
# `StaticMap.obstacles`). Every other label is an obstacle, including any this list has never heard of.
GROUND_LABELS = frozenset({
    "NONE", "Unlabeled", "Any", "Roads", "Sidewalks", "RoadLines", "Ground", "Terrain", "Water", "Sky", "RailTrack",
})
GROUND_RISE_M = 1.0


class MapError(ValueError):
    """The map file is not a static map this code can read."""


def _turn(degrees: float) -> float:
    d = math.fmod(degrees, 360.0)
    return d - 360.0 if d > 180.0 else d + 360.0 if d <= -180.0 else d


@dataclass(frozen=True)
class Box:
    """One static object: its label, and its bounding box in the map's frame."""

    label: str
    name: str
    center: tuple[float, float, float]
    extent: tuple[float, float, float]          # half sizes along the box's own x, y, z
    rotation: tuple[float, float, float]        # pitch, yaw, roll in degrees, as CARLA gives them

    @property
    def level(self) -> bool:
        pitch, _, roll = self.rotation
        return abs(_turn(pitch)) <= LEVEL_DEG and abs(_turn(roll)) <= LEVEL_DEG

    def spread(self) -> tuple[float, float, float]:
        """Half sizes along the map's x, y, z of the upright box that holds this one, however it is tilted."""
        ex, ey, ez = self.extent
        pitch, yaw, roll = (math.radians(a) for a in self.rotation)
        cy, sy = math.cos(yaw), math.sin(yaw)
        best = [0.0, 0.0, 0.0]
        for p in (pitch, -pitch):
            for r in (roll, -roll):
                cp, sp, cr, sr = math.cos(p), math.sin(p), math.cos(r), math.sin(r)
                rows = ((cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr),      # yaw about z, then pitch
                        (sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr),      # about y, then roll about x
                        (-sp, cp * sr, cp * cr))
                for i, (a, b, c) in enumerate(rows):
                    best[i] = max(best[i], abs(a) * ex + abs(b) * ey + abs(c) * ez)
        return best[0], best[1], best[2]

    @property
    def top(self) -> float:
        """The highest the object reaches, z up."""
        return self.center[2] + (self.extent[2] if self.level else self.spread()[2])

    def footprint(self) -> tuple[float, float, float, float, float]:
        """Its shadow on the ground: centre x, y, half sizes along its own axes, and its yaw in radians."""
        if self.level:
            return (self.center[0], self.center[1], self.extent[0], self.extent[1], math.radians(self.rotation[1]))
        hx, hy, _ = self.spread()
        return (self.center[0], self.center[1], hx, hy, 0.0)

    @property
    def obstacle(self) -> bool:
        """By its label alone. A ground-labelled box that stands above the ground is found by the map, which knows the ground."""
        return self.label not in GROUND_LABELS

    def distance(self, x: float, y: float) -> float:
        """Horizontal distance from a point to the footprint; 0 inside it."""
        cx, cy, hx, hy, yaw = self.footprint()
        dx, dy = x - cx, y - cy
        u = dx * math.cos(yaw) + dy * math.sin(yaw)
        v = -dx * math.sin(yaw) + dy * math.cos(yaw)
        return math.hypot(max(abs(u) - hx, 0.0), max(abs(v) - hy, 0.0))


@dataclass(frozen=True)
class StaticMap:
    name: str
    boxes: tuple[Box, ...]
    roads: tuple[tuple[float, float, float], ...]       # points on the road surface
    source: dict[str, Any]

    def obstacles(self) -> tuple[Box, ...]:
        """Every box to keep clear of: all but the ground, and the ground-labelled ones that stand above it."""
        return self._obstacles

    @functools.cached_property
    def _obstacles(self) -> tuple[Box, ...]:
        def raised(b: Box) -> bool:
            return bool(self.roads) and b.top > self.ground_near(b.center[0], b.center[1]) + GROUND_RISE_M
        return tuple(b for b in self.boxes if b.obstacle or raised(b))

    def labels(self) -> dict[str, int]:
        """How many boxes carry each label."""
        counts: dict[str, int] = {}
        for b in self.boxes:
            counts[b.label] = counts.get(b.label, 0) + 1
        return dict(sorted(counts.items()))

    def bounds(self) -> tuple[float, float, float, float]:
        """x_min, y_min, x_max, y_max holding every obstacle's footprint and every road point."""
        xs, ys = [p[0] for p in self.roads], [p[1] for p in self.roads]
        for b in self.obstacles():
            cx, cy, hx, hy, _ = b.footprint()
            r = math.hypot(hx, hy)
            xs += [cx - r, cx + r]
            ys += [cy - r, cy + r]
        if not xs:
            raise MapError("the map holds no obstacle and no road, so it has no size")
        return min(xs), min(ys), max(xs), max(ys)

    def ground_near(self, x: float, y: float) -> float:
        """The height (z up) of the road point nearest x, y."""
        if not self.roads:
            raise MapError("the map has no road points to take a ground height from")
        return min(self.roads, key=lambda p: (p[0] - x) ** 2 + (p[1] - y) ** 2)[2]


def _triple(value: Any, what: str, where: str) -> tuple[float, float, float]:
    if (not isinstance(value, list) or len(value) != 3
            or not all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) for v in value)):
        raise MapError(f"{where}: {what} must be three finite numbers, not {value!r}")
    return float(value[0]), float(value[1]), float(value[2])


def parse_map(data: Any) -> StaticMap:
    """A StaticMap from the file's contents, or a MapError saying what is wrong with them."""
    if not isinstance(data, dict):
        raise MapError("a map file is one JSON object")
    if data.get("format") != FORMAT:
        raise MapError(f"map format {data.get('format')!r}; this code reads format {FORMAT}")
    if data.get("frame") != FRAME:
        raise MapError(f"map frame {data.get('frame')!r}; expected {FRAME!r}")
    name = data.get("map")
    if not isinstance(name, str) or not name:
        raise MapError("the map has no name")
    objects, roads = data.get("objects"), data.get("roads", [])
    if not isinstance(objects, list) or not isinstance(roads, list):
        raise MapError("'objects' and 'roads' must be lists")
    boxes = []
    for i, o in enumerate(objects):
        where = f"object {i}"
        if not isinstance(o, dict) or not isinstance(o.get("label"), str) or not o["label"]:
            raise MapError(f"{where}: needs a label")
        extent = _triple(o.get("extent"), "extent", where)
        if min(extent) < 0:
            raise MapError(f"{where}: an extent is negative: {extent}")
        boxes.append(Box(o["label"], str(o.get("name", "")), _triple(o.get("center"), "center", where), extent,
                         _triple(o.get("rotation"), "rotation", where)))
    points = tuple(_triple(p, "a road point", f"road point {i}") for i, p in enumerate(roads))
    source = data.get("source", {})
    return StaticMap(name, tuple(boxes), points, dict(source) if isinstance(source, dict) else {})


def _contents(path: str) -> bytes:
    """The map file's JSON bytes: a `.gz` is opened, anything else read as it is."""
    with (gzip.open(path, "rb") if path.endswith(".gz") else open(path, "rb")) as handle:
        return handle.read()


def load_map(path: str) -> StaticMap:
    """Read a map file, plain (`.map.json`) or compressed (`.map.json.gz`, as a town's 15 MB is committed)."""
    try:
        data = json.loads(_contents(path).decode("utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError, gzip.BadGzipFile, EOFError) as exc:
        raise MapError(f"{path} is not a map file: {exc}") from None
    return parse_map(data)


def digest(path: str) -> str:
    """SHA-256 of the map's JSON with LF line endings: what a run records to say which map it flew on.

    Of the contents, not of the file: the same map compressed or not has the same digest.
    """
    return hashlib.sha256(_contents(path).replace(b"\r\n", b"\n")).hexdigest()


def find_map(folder: str, name: str) -> str:
    """Where `name`'s map file is in `folder`: the compressed one if it is there, else the plain one's path."""
    packed = os.path.join(folder, f"{name}.map.json.gz")
    return packed if os.path.isfile(packed) else os.path.join(folder, f"{name}.map.json")


def frame_path(map_path: str) -> str:
    """The frame file that goes with a map file: beside it, `<Town>.frame.json`."""
    base = map_path[:-3] if map_path.endswith(".gz") else map_path
    return (base[:-len(".map.json")] if base.endswith(".map.json") else base) + ".frame.json"
