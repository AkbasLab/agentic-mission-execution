"""What the top view shows: the town as a grid seen from above, and who is where on it, each with a name.

    view = View(town, frame, sha)
    view.map_payload()                        # once: the grid, the roads, the parked vehicles, the frame
    state_payload(frame, drones, actors, lights, ...)   # each poll: drones (AirSim), cars, walkers and signals (CARLA)

No simulator and no web server here: `scripts/top_view.py` has both. This is
the part that can be tested, and the page (`top_view.html`) only draws it.

HEIGHTS are sent in metres above the ROAD LEVEL (the middle value of the road
points' heights), which is what a person looking at the town means by "how
high". In Town10HD the drones' pads are 1.6 m below that.

THE GRID is the obstacles' tops, each cell a 16-bit number of tenths of a
metre plus one (0 = nothing there), and beside it the kind of each cell's
tallest obstacle, for the colours.

EVERYTHING THAT CAN BE FOUND HAS A KEY, `<kind>:<id>`, the same on every
poll, so the page can keep one thing selected while it moves:

    drone:Drone1          an AirSim vehicle, by its name
    car:231  walker:240   a CARLA actor, by its id, with its make, model and colour
    light:95              a traffic light, with its state and when it changes
    parked:SM_Tesla_...   a vehicle that is part of the town: a static prop in the map file, which never moves.
                          Kept on the map on purpose, to tell it from a car that is being driven.

A SIGNAL'S FORECAST is what CARLA already knows: the state, how long it has
been in it, and how long that state lasts; so the seconds left, and the state
that follows (green, yellow, red, green ...). A frozen light has no forecast.
"""

from __future__ import annotations

import base64
import math
import statistics
from typing import Any

import numpy as np

from .frame import Frame
from .grid import HeightGrid
from .static_map import StaticMap

KINDS = ("nothing", "building", "vegetation", "pole", "other", "parked vehicle")
VEHICLE_LABELS = frozenset({"Car", "Truck", "Bus", "Train", "Motorcycle", "Bicycle"})
_KIND = {"Buildings": 1, "Walls": 1, "Bridge": 1, "Fences": 1, "GuardRail": 1, "Sidewalks": 1, "RailTrack": 1,
         "Roads": 1, "Vegetation": 2, "Poles": 3, "TrafficLight": 3, "TrafficSigns": 3,
         **{label: 5 for label in VEHICLE_LABELS}}
NEXT_STATE = {"Green": "Yellow", "Yellow": "Red", "Red": "Green"}
ROAD_MARGIN_M = 150.0        # a town far larger than its streets is shown this far around its roads (View.road_frame)
FRAME_RATIO = 3.0            # ... when its whole extent is over this many times that area
COLOURS = {"black": (0, 0, 0), "white": (255, 255, 255), "grey": (128, 128, 128), "silver": (192, 192, 192),
           "red": (200, 20, 20), "orange": (240, 130, 20), "yellow": (240, 220, 30), "green": (30, 150, 50),
           "blue": (30, 70, 200), "light blue": (110, 180, 240), "purple": (120, 50, 160), "brown": (110, 70, 40)}


def kind_of(label: str) -> int:
    return _KIND.get(label, 4)


def colour_name(rgb: tuple[int, int, int]) -> str:
    """The plain name nearest a colour, so that a car can be searched for as "red"."""
    return min(COLOURS, key=lambda name: sum((a - b) ** 2 for a, b in zip(COLOURS[name], rgb)))


def tenths(top: np.ndarray, zero: float) -> np.ndarray:
    """Heights above `zero` as whole tenths of a metre plus one, rounded up; 0 where nothing stands."""
    out = np.zeros(top.shape, dtype="<u2")
    there = np.isfinite(top)
    out[there] = np.clip(np.ceil((top[there] - zero) * 10.0), 0, 65534).astype("<u2") + 1
    return out


def encode(array: np.ndarray) -> str:
    return base64.b64encode(np.ascontiguousarray(array).tobytes()).decode("ascii")


def describe_vehicle(type_id: str, attributes: dict[str, str]) -> dict[str, Any]:
    """A CARLA vehicle's make, model and colour, from its blueprint id ("vehicle.tesla.model3") and attributes."""
    parts = type_id.split(".")
    make = parts[1] if len(parts) > 1 else ""
    model = ".".join(parts[2:]) if len(parts) > 2 else ""
    out: dict[str, Any] = {"type": type_id, "make": make, "model": model, "role": attributes.get("role_name", ""),
                           "colour": None, "colour_name": ""}
    try:
        rgb = tuple(int(v) for v in attributes.get("color", "").split(","))
        if len(rgb) == 3 and all(0 <= v <= 255 for v in rgb):
            out["colour"], out["colour_name"] = list(rgb), colour_name(rgb)
    except ValueError:
        pass
    return out


def forecast(state: str, elapsed_s: float, durations: dict[str, float], frozen: bool) -> dict[str, Any]:
    """A traffic light's state, the seconds until it changes and what it changes to; neither when it is frozen or off."""
    lasts = durations.get(state)
    if frozen or lasts is None or state not in NEXT_STATE:
        return {"state": state, "seconds_left": None, "next": None, "frozen": bool(frozen)}
    return {"state": state, "seconds_left": round(max(0.0, lasts - elapsed_s), 1), "next": NEXT_STATE[state],
            "frozen": False}


class View:
    def __init__(self, town: StaticMap, frame: Frame | None = None, sha: str = "", cell_m: float = 1.0) -> None:
        self.town, self.frame, self.sha = town, frame, sha
        self.road_level = statistics.median(p[2] for p in town.roads) if town.roads else 0.0
        x_min, y_min, x_max, y_max = town.bounds()
        bounds = (x_min - 10.0, y_min - 10.0, x_max + 10.0, y_max + 10.0)
        keep = lambda box: True                                  # noqa: E731
        framed = self.road_frame(town)
        if framed is not None:
            # A town whose objects reach far beyond its streets (Town01, exported 2026-11-25: one "vegetation" box
            # 3.2 km wide -- the landscape -- made it 4.5 km square and its page 82 MB) is shown around its roads,
            # ROAD_MARGIN_M beyond them, without boxes wider than that area itself. Every other town is shown whole.
            bounds = framed
            span = max(bounds[2] - bounds[0], bounds[3] - bounds[1])
            keep = lambda box: 2.0 * max(box.footprint()[2], box.footprint()[3]) <= span   # noqa: E731
        by_kind: dict[int, list] = {k: [] for k in range(1, len(KINDS))}
        for box in town.obstacles():
            if keep(box):
                by_kind[kind_of(box.label)].append(box)
        layers = [HeightGrid.from_boxes(by_kind[k], bounds, cell_m).top for k in range(1, len(KINDS))]
        stack = np.stack(layers)
        top = stack.max(axis=0)
        self.kinds = np.where(np.isfinite(top), stack.argmax(axis=0) + 1, 0).astype("u1")
        self.grid = HeightGrid(bounds[0], bounds[1], cell_m, top)

    @staticmethod
    def road_frame(town: StaticMap) -> tuple[float, float, float, float] | None:
        """The roads' extent, ROAD_MARGIN_M wider, when the town's whole extent is over FRAME_RATIO times its area;
        None otherwise (the town is shown whole)."""
        if not town.roads:
            return None
        xs, ys = [p[0] for p in town.roads], [p[1] for p in town.roads]
        rx0, ry0 = min(xs) - ROAD_MARGIN_M, min(ys) - ROAD_MARGIN_M
        rx1, ry1 = max(xs) + ROAD_MARGIN_M, max(ys) + ROAD_MARGIN_M
        x0, y0, x1, y1 = town.bounds()
        if (x1 - x0) * (y1 - y0) <= FRAME_RATIO * (rx1 - rx0) * (ry1 - ry0):
            return None
        return (max(rx0, x0 - 10.0), max(ry0, y0 - 10.0), min(rx1, x1 + 10.0), min(ry1, y1 + 10.0))

    def parked(self) -> list[dict[str, Any]]:
        """The vehicles that are part of the town, each with its footprint: found and told apart, never tracked."""
        out = []
        for box in self.town.obstacles():
            if box.label in VEHICLE_LABELS:
                cx, cy, hx, hy, yaw = box.footprint()
                out.append({"key": f"parked:{box.name}", "name": box.name, "label": box.label, "x": round(cx, 2),
                            "y": round(cy, 2), "hx": round(hx, 2), "hy": round(hy, 2),
                            "yaw": round(math.degrees(yaw), 1), "height_m": round(box.top - self.road_level, 1)})
        return sorted(out, key=lambda p: p["key"])

    def map_payload(self) -> dict[str, Any]:
        g = self.grid
        return {
            "name": self.town.name, "sha256": self.sha, "cell_m": g.cell_m, "nx": g.shape[0], "ny": g.shape[1],
            "x_min": g.x_min, "y_min": g.y_min, "road_level": self.road_level,
            "frame": None if self.frame is None else [self.frame.ox, self.frame.oy, self.frame.oz],
            "kinds": list(KINDS), "kind": encode(self.kinds), "top": encode(tenths(g.top, self.road_level)),
            "roads": [round(v, 1) for p in self.town.roads for v in p[:2]],
            "parked": self.parked(), "obstacles": len(self.town.obstacles()),
        }


def state_payload(frame: Frame | None, drones: list[dict[str, Any]], actors: list[dict[str, Any]],
                  connected: dict[str, bool], stamp: float, road_level: float = 0.0,
                  notes: list[str] | None = None, lights: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    """Who is where, on the map. Drones arrive in AirSim's NED and need the frame; CARLA's actors are on the map already."""
    out_drones = []
    notes = list(notes or [])
    if drones and frame is None:
        notes.append("drones are not shown: no frame file for this map (run scripts/frame_check.py)")
    elif frame is not None:
        for d in drones:
            x, y, z = frame.to_map(*d["ned"])
            out_drones.append({"key": f"drone:{d['id']}", "id": d["id"], "x": round(x, 2), "y": round(y, 2),
                               "height_m": round(z - road_level, 2), "yaw": round(d.get("yaw", 0.0), 1),
                               "speed": round(d.get("speed", 0.0), 2), "ned": [round(v, 2) for v in d["ned"]]})
    out_actors = []
    for a in actors:
        item = {"key": f"{a['kind']}:{a['id']}", "id": a["id"], "kind": a["kind"], "x": round(a["x"], 2),
                "y": round(a["y"], 2), "height_m": round(a["z"] - road_level, 2), "yaw": round(a.get("yaw", 0.0), 1),
                "speed": round(a.get("speed", 0.0), 2)}
        item.update(describe_vehicle(a.get("type", ""), a.get("attributes", {})))
        if str(item.get("role", "")).startswith("auv_"):        # our own team car (car_live: role_name auv_Car1)
            item["team"] = item["role"][4:]
        out_actors.append(item)
    out_lights = []
    for light in lights or []:
        item = {"key": f"light:{light['id']}", "id": light["id"], "x": round(light["x"], 2), "y": round(light["y"], 2)}
        item.update(forecast(light["state"], light.get("elapsed_s", 0.0), light.get("durations", {}),
                             light.get("frozen", False)))
        out_lights.append(item)
    return {"time": stamp, "connected": connected, "drones": out_drones, "actors": out_actors, "lights": out_lights,
            "notes": notes}
