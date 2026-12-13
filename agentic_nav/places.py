"""Named places in the town: where an agent may be told, or may choose, to go.

    places = make_places(nav)                 # {"P01": Place(...), ...}, the same every time for the same map
    hover_altitude(nav, x, y)                 # how high to be over a point to arrive there at any speed, or None

WHY. An agent that navigates needs somewhere to go that it can name. The map
is 79,000 boxes; a model cannot be handed that, and must not be left to guess
coordinates between buildings. So the town is given a short list of places,
made from the map itself and not by hand: points ON THE ROADS (where the sky
is most often open), about `spacing_m` apart, each with the height a drone can
ARRIVE at there whatever its speed.

HOW. A lattice `spacing_m` apart, anchored at the mission frame's zero so the
same map always gives the same places; each node is moved to the nearest road
point, and dropped if there is none within half the spacing, if two nodes land
on the same point, or if it lies within `inset_m` of the map's edge (the
agent's geofence, `nav_mission.town_scenario`, is drawn the same distance in).

THE ARRIVAL HEIGHT (`hover_altitude`) is the planner's own rule with the
largest run-on in the manifest's table added TWICE: the lowest height, at or
above the floor, that is above everything within the clearance PLUS that
run-on by the vertical clearance PLUS that run-on. Sideways, because a drone
arriving at 8 m/s runs on 5.8 m along its leg; and above, because a leg that
arrives descending runs on DOWN. A drone arriving there at any speed in the
table, from any direction, is still clear, so a place can be flown straight
into. Where nothing stands within reach, that is the floor; beside an 8 m
lamp post it is 18 m. (Found the first time the agent flew, 2026-11-14: with
the run-on added sideways only, the planner refused, rightly, every route to
three places of four.) A place whose arrival height would be above
`max_altitude_m` (it is beside something tall) is dropped: it is not a place
to stop at.

Ids are P01, P02 ... in order of x then y. They are stable for a map, a
spacing and an inset, and for nothing else: a mission names its places and
records the spacing it was written for.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any

import numpy as np

__all__ = ["Place", "make_places", "hover_altitude", "town_bounds", "DEFAULT_SPACING_M", "DEFAULT_INSET_M"]

DEFAULT_SPACING_M = 60.0
DEFAULT_INSET_M = 60.0          # places, and the agent's sector, stay this far inside the mapped area
DEFAULT_MAX_ALTITUDE_M = 30.0


@dataclass(frozen=True)
class Place:
    id: str
    x: float                    # the mission's frame: metres from the drones' zero
    y: float
    altitude_m: float           # the height to arrive at, above the drones' ground
    note: str = ""

    @property
    def point(self) -> tuple[float, float, float]:
        return (self.x, self.y, self.altitude_m)

    def as_json(self) -> dict[str, Any]:
        return {"id": self.id, "x": round(self.x, 1), "y": round(self.y, 1), "altitude_m": self.altitude_m,
                "note": self.note}


PLACES_SPEED_MPS = 8.0      # the places were laid out by the run-on at this speed (2026-11-14 to 12-12)


def _reach(nav: Any) -> float:
    """The run-on the places are kept clear by: at PLACES_SPEED_MPS, not the fastest row. Freeze v29 (2026-12-12)
    measured 10, 12 and 14 m/s; by the fastest row the places moved, and P09 and P11 were gone. The places stay where
    every mission and record has them; a route flown faster is checked at its own speed, and refused if it does not
    fit."""
    rows = nav.cfg.overrun
    if not rows:
        return 0.0
    at = nav.cfg.overrun_m(PLACES_SPEED_MPS)
    return float(at if at is not None else rows[-1][1])


def _grown(nav: Any) -> np.ndarray:
    """The grid's tops grown by the clearance and the largest run-on, worked out once for a map."""
    cached = getattr(nav, "_places_grown", None)
    if cached is None:
        cached = nav.grid.grown(nav.cfg.clearance_m + _reach(nav))
        nav._places_grown = cached
    return cached


def town_bounds(nav: Any, inset_m: float = DEFAULT_INSET_M) -> tuple[float, float, float, float]:
    """(x0, y0, x1, y1) in the mission's frame: the mapped area, `inset_m` in from every edge."""
    g = nav.grid
    nx, ny = g.shape
    x0, y0, _ = nav.to_mission(g.x_min, g.y_min, 0.0)
    x1, y1, _ = nav.to_mission(g.x_min + nx * g.cell_m, g.y_min + ny * g.cell_m, 0.0)
    if x1 - x0 <= 2 * inset_m or y1 - y0 <= 2 * inset_m:
        raise ValueError(f"the mapped area ({x1 - x0:.0f} m by {y1 - y0:.0f} m) is too small for an inset of {inset_m:g} m")
    return (x0 + inset_m, y0 + inset_m, x1 - inset_m, y1 - inset_m)


def hover_altitude(nav: Any, x: float, y: float) -> float | None:
    """The height to arrive at over (x, y), to the metre above; None outside the map or above the ceiling."""
    c = nav.cfg
    mx, my, _ = nav.to_map(x, y, 0.0)
    ix, iy = nav.grid.cell_of(mx, my)
    if not nav.grid.inside(ix, iy):
        return None
    top = float(_grown(nav)[ix, iy])
    need = c.floor_altitude_m if math.isinf(top) else max(
        c.floor_altitude_m, math.ceil(top + c.vertical_clearance_m + _reach(nav) - c.ground_z))
    return None if need > c.ceiling_altitude_m else float(need)


def make_places(nav: Any, spacing_m: float = DEFAULT_SPACING_M, inset_m: float = DEFAULT_INSET_M,
                max_altitude_m: float = DEFAULT_MAX_ALTITUDE_M) -> dict[str, Place]:
    if spacing_m <= 0:
        raise ValueError("the spacing must be positive")
    x0, y0, x1, y1 = town_bounds(nav, inset_m)
    roads = np.array([nav.to_mission(p[0], p[1], 0.0)[:2] for p in nav.town.roads], dtype=float)
    if roads.size == 0:
        return {}
    found: dict[tuple[float, float], tuple[float, float, float]] = {}
    for i in range(math.ceil(x0 / spacing_m), math.floor(x1 / spacing_m) + 1):
        for j in range(math.ceil(y0 / spacing_m), math.floor(y1 / spacing_m) + 1):
            d2 = (roads[:, 0] - i * spacing_m) ** 2 + (roads[:, 1] - j * spacing_m) ** 2
            k = int(np.argmin(d2))
            if d2[k] > (spacing_m / 2.0) ** 2:
                continue
            x, y = round(float(roads[k, 0]), 1), round(float(roads[k, 1]), 1)
            if not (x0 <= x <= x1 and y0 <= y <= y1):
                continue
            altitude = hover_altitude(nav, x, y)
            if altitude is None or altitude > max_altitude_m:
                continue
            found[(x, y)] = (x, y, altitude)
    out = {}
    for n, (x, y, altitude) in enumerate(sorted(found.values()), start=1):
        out[f"P{n:02d}"] = Place(f"P{n:02d}", x, y, altitude, f"on a road, {math.hypot(x, y):.0f} m from the zero")
    return out
