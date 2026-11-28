"""The static map as a grid: for each square of ground, how high the tallest thing on it reaches.

    grid = HeightGrid.from_map(town, cell_m=1.0)
    blocked = grid.blocked(level_z=45.0, clearance_m=2.0, vertical_clearance_m=2.0)    # True where not to fly

ONE NUMBER A CELL. `top[ix, iy]` is the top (z up, metres) of the tallest
obstacle whose footprint touches the cell, and -inf where nothing stands. A
drone flying level at `level_z` may cross a cell when it clears that top by
the vertical clearance; so the same grid answers "go over the low building or
round the tall one" for any height. Everything is solid from its top to the
ground: nothing here flies under a bridge or a tree's branches.

CONSERVATIVE, each step of the way, so that a route clear on the grid is clear
of the boxes:

* a box marks every cell its footprint touches (the test is on cell centres,
  against the footprint widened by half a cell's diagonal);
* the clearance grows every obstacle outward by the clearance plus one cell's
  diagonal, the most by which two points can be closer than their cells' centres;
* outside the grid nothing is known, so everything is blocked.
"""

from __future__ import annotations

import math

import numpy as np

from .static_map import Box, StaticMap

FREE = -math.inf


class HeightGrid:
    def __init__(self, x_min: float, y_min: float, cell_m: float, top: np.ndarray) -> None:
        if cell_m <= 0:
            raise ValueError("a cell must have a size")
        self.x_min, self.y_min, self.cell_m = float(x_min), float(y_min), float(cell_m)
        self.top = top
        self._grown: dict[float, np.ndarray] = {}

    # ---------------------------------------------------------------- building

    @classmethod
    def from_boxes(cls, boxes, bounds: tuple[float, float, float, float], cell_m: float = 1.0) -> "HeightGrid":
        """The grid over `bounds` (x_min, y_min, x_max, y_max) with every box in `boxes` marked."""
        x_min, y_min, x_max, y_max = bounds
        if x_max <= x_min or y_max <= y_min:
            raise ValueError(f"the bounds enclose no area: {bounds}")
        nx, ny = math.ceil((x_max - x_min) / cell_m), math.ceil((y_max - y_min) / cell_m)
        grid = cls(x_min, y_min, cell_m, np.full((nx, ny), FREE))
        for box in boxes:
            grid._mark(box)
        return grid

    @classmethod
    def from_map(cls, town: StaticMap, cell_m: float = 1.0, margin_m: float = 10.0) -> "HeightGrid":
        """The grid of a static map's obstacles, with `margin_m` of open ground round the town."""
        x_min, y_min, x_max, y_max = town.bounds()
        return cls.from_boxes(town.obstacles(), (x_min - margin_m, y_min - margin_m, x_max + margin_m,
                                                 y_max + margin_m), cell_m)

    def _mark(self, box: Box) -> None:
        cx, cy, hx, hy, yaw = box.footprint()
        pad = self.cell_m * math.sqrt(2.0) / 2.0
        reach = math.hypot(hx, hy) + pad
        nx, ny = self.top.shape
        i0 = max(0, math.floor((cx - reach - self.x_min) / self.cell_m))
        i1 = min(nx, math.ceil((cx + reach - self.x_min) / self.cell_m) + 1)
        j0 = max(0, math.floor((cy - reach - self.y_min) / self.cell_m))
        j1 = min(ny, math.ceil((cy + reach - self.y_min) / self.cell_m) + 1)
        if i0 >= i1 or j0 >= j1:
            return
        xs = self.x_min + (np.arange(i0, i1) + 0.5) * self.cell_m - cx
        ys = self.y_min + (np.arange(j0, j1) + 0.5) * self.cell_m - cy
        dx, dy = xs[:, None], ys[None, :]
        u = dx * math.cos(yaw) + dy * math.sin(yaw)
        v = -dx * math.sin(yaw) + dy * math.cos(yaw)
        inside = (np.abs(u) <= hx + pad) & (np.abs(v) <= hy + pad)
        part = self.top[i0:i1, j0:j1]
        part[inside] = np.maximum(part[inside], box.top)

    # ----------------------------------------------------------------- reading

    @property
    def shape(self) -> tuple[int, int]:
        return self.top.shape

    def cell_of(self, x: float, y: float) -> tuple[int, int]:
        """The cell holding x, y. It may lie outside the grid; `inside` says."""
        return math.floor((x - self.x_min) / self.cell_m), math.floor((y - self.y_min) / self.cell_m)

    def inside(self, ix: int, iy: int) -> bool:
        return 0 <= ix < self.top.shape[0] and 0 <= iy < self.top.shape[1]

    def centre(self, ix: int, iy: int) -> tuple[float, float]:
        return self.x_min + (ix + 0.5) * self.cell_m, self.y_min + (iy + 0.5) * self.cell_m

    def grown(self, clearance_m: float) -> np.ndarray:
        """`top` with every obstacle grown outward by `clearance_m` (and one cell's diagonal, to be sure of it)."""
        if clearance_m < 0:
            raise ValueError("a clearance cannot be negative")
        if clearance_m not in self._grown:
            reach = clearance_m / self.cell_m + math.sqrt(2.0)
            r = math.floor(reach)
            nx, ny = self.top.shape
            out = self.top.copy()
            for dx in range(-r, r + 1):
                for dy in range(-r, r + 1):
                    if (dx or dy) and math.hypot(dx, dy) <= reach:
                        src = self.top[max(0, -dx):nx - max(0, dx), max(0, -dy):ny - max(0, dy)]
                        dst = out[max(0, dx):nx - max(0, -dx), max(0, dy):ny - max(0, -dy)]
                        np.maximum(dst, src, out=dst)
            self._grown[clearance_m] = out
        return self._grown[clearance_m]

    def blocked(self, level_z: float, clearance_m: float = 2.0, vertical_clearance_m: float = 2.0) -> np.ndarray:
        """Where a drone flying level at `level_z` (z up) would be within the clearances of an obstacle."""
        if vertical_clearance_m < 0:
            raise ValueError("a clearance cannot be negative")
        return self.grown(clearance_m) + vertical_clearance_m > level_z
