"""Between the map file's frame (CARLA's: metres, z up) and AirSim's NED, in which the drones are flown.

    frame = Frame(ox, oy, oz)             # where AirSim's zero is, in the map's frame
    frame.to_ned(x, y, z)                 # a map point as AirSim states it
    frame.to_map(x, y, z)                 # an AirSim position on the map

Both frames are the same Unreal world, so they can differ only by where zero
is and by NED's z pointing down: x and y keep their directions. That is the
CLAIM; `consensus` is how it is checked rather than assumed. The same objects
are read through both APIs, each pair gives the zero it implies, and if the
claim holds every pair implies the same zero. A flipped or swapped axis makes
the pairs disagree by as much as the objects are apart.
"""

from __future__ import annotations

import statistics
from dataclasses import dataclass

Point3 = tuple[float, float, float]


@dataclass(frozen=True)
class Frame:
    ox: float
    oy: float
    oz: float

    def to_ned(self, x: float, y: float, z: float) -> Point3:
        return x - self.ox, y - self.oy, -(z - self.oz)

    def to_map(self, x: float, y: float, z: float) -> Point3:
        return x + self.ox, y + self.oy, self.oz - z


def implied_zero(map_point: Point3, ned_point: Point3) -> Point3:
    """Where AirSim's zero is on the map, if these are one point seen both ways."""
    return map_point[0] - ned_point[0], map_point[1] - ned_point[1], map_point[2] + ned_point[2]


def consensus(zeros: list[Point3], tolerance_m: float = 0.05) -> tuple[Frame, int]:
    """The zero most pairs imply (the median, axis by axis), and how many pairs are within the tolerance of it."""
    if not zeros:
        raise ValueError("no pairs to take a frame from")
    centre = tuple(statistics.median(z[i] for z in zeros) for i in range(3))
    agree = sum(all(abs(z[i] - centre[i]) <= tolerance_m for i in range(3)) for z in zeros)
    return Frame(*centre), agree
