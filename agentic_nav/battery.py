"""A battery that charges on the pad: the reading a patrol's agent, and its guardian, are given.

    battery = RechargingBattery(sensors, mission)
    sensors = battery.sensors()          # the same readings, the battery its own
    battery.lowest, battery.charges, battery.as_json()

WHY. The study's battery (`agentic_uav.simulator.mission_world.battery`) is
worked out from the whole flown path and only ever falls: right for one
mission of minutes, and no use for hours. This keeps a level instead, moved
on at every reading by the SAME model -- so much a second in the air, so much
a metre flown, nothing on the ground -- and, on the ground within the landing
radius of the pad, raised by `charge_per_s` up to full.

It is the reading the agent loop takes at every tick (twice a second), so the
distance is summed over half-second steps; a drone holding still while a
model is asked is charged the hover for the whole of the wait. The guardian
reads the battery from the agent's belief, so it judges on this level too.

THE NUMBERS ARE A MODEL, as everywhere in this repository: chosen so that
going home in time is a real choice several times in a long run. They are
not measurements of any battery.
"""

from __future__ import annotations

import dataclasses
import math
from typing import Any

__all__ = ["RechargingBattery", "PAD_RADIUS_M", "leg_cost"]

PAD_RADIUS_M = 5.0              # the guardian's landing radius: landed inside it is on the pad


def leg_cost(mission: Any, route_m: float, time_s: float) -> float:
    """Percent of a full charge a flight of this length and time takes, by the mission's model."""
    return mission.hover_drain_per_s * time_s + mission.move_drain_per_m * route_m


class RechargingBattery:
    def __init__(self, sensors: Any, mission: Any, capacity: float = 100.0) -> None:
        self._inner, self.mission, self.capacity = sensors, mission, capacity
        self.level = capacity
        self.lowest = capacity
        self.charges = 0                     # times it began to charge
        self.charged_s = 0.0
        self._last: tuple[float, float, float, float] | None = None       # t, x, y, altitude
        self._charging = False
        self._home: tuple[float, float] | None = None

    def read(self) -> float:
        s, m = self._inner.own_state(), self.mission
        if self._home is None:
            self._home = (s.x, s.y)              # the first reading is taken on the pad
        if self._last is not None and s.t > self._last[0]:
            dt = s.t - self._last[0]
            if s.airborne:
                moved = math.dist((s.x, s.y, s.altitude_m), self._last[1:])
                self.level -= m.hover_drain_per_s * dt + m.move_drain_per_m * moved
                self._charging = False
            elif m.charge_per_s > 0 and math.hypot(s.x - self._home[0], s.y - self._home[1]) <= PAD_RADIUS_M \
                    and self.level < self.capacity:
                if not self._charging:
                    self._charging, self.charges = True, self.charges + 1
                gain = min(self.capacity - self.level, m.charge_per_s * dt)
                self.level += gain
                self.charged_s += gain / m.charge_per_s
            else:
                self._charging = False
            self.level = max(0.0, self.level)
            self.lowest = min(self.lowest, self.level)
        self._last = (s.t, s.x, s.y, s.altitude_m)
        return self.level

    def sensors(self) -> Any:
        return dataclasses.replace(self._inner, battery=self.read)

    def as_json(self) -> dict[str, Any]:
        return {"level": round(self.level, 2), "lowest": round(self.lowest, 2), "charges": self.charges,
                "charged_s": round(self.charged_s, 1), "reserve": self.mission.reserve}
