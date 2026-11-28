"""What a drone actually did on a leg, from where it was at each moment: its speed, its climb, how far it overshot.

    samples = [Sample(t, x, y, altitude), ...]                     # the drone's position through the flight
    leg_metrics(samples, a, b, t_start, t_end)                     # one straight leg a -> b flown in that time
    summarise(rows)                                                # the legs of one kind at one speed, together

WHY. The any-height planner costs a leg by two numbers, the flying speed and
the climb rate (`planner3d.leg_time`), and keeps 2 m from everything. Both
numbers were assumed, and Phase 4 saw live drones run about 2.8 m past a pad
on arrival: further than the clearance. A flight is only as fast and as safe
as those three facts allow, so they are measured (`scripts/speed_test.py`)
rather than taken from the command that was sent.

WHAT IS MEASURED ON A LEG, all from positions and times, none from the command:

    duration_s        from the skill's start to its end: includes speeding up, slowing down and settling
    mean_speed_mps    the leg's length over that duration: what a planner should cost the leg at
    cruise_speed_mps  the middle value of the speed between a quarter and three quarters of the way along:
                      what the drone holds once it is up to speed
    climb_rate_mps    the same for the rate of change of height (0 on a level leg)
    overshoot_m       how far past the end point it went, along the leg's own direction, until `settle_s` after
    lateral_m         the furthest it strayed sideways from the straight line
    arrival_error_m   how far from the end point it was when the skill said it had arrived
    settle_error_m    and `settle_s` later

Speeds are taken between samples at least `MIN_DT_S` apart, so that two
samples a millisecond apart cannot turn a centimetre of noise into metres a
second. Pure: no simulator, no clock.
"""

from __future__ import annotations

import math
import statistics
from dataclasses import dataclass
from typing import Any

Point3 = tuple[float, float, float]
MIN_DT_S = 0.2
SETTLE_S = 3.0


@dataclass(frozen=True)
class Sample:
    t: float
    x: float
    y: float
    altitude: float

    @property
    def p(self) -> Point3:
        return (self.x, self.y, self.altitude)


def from_knots(knots: list[tuple[float, Point3]], step_s: float = 0.05) -> list[Sample]:
    """Samples every `step_s` along straight motion between knots (time, point): the mock's exact trace as a sampler sees it."""
    out: list[Sample] = []
    for (t0, a), (t1, b) in zip(knots, knots[1:]):
        if t1 <= t0:
            continue
        n = max(1, math.ceil((t1 - t0) / step_s))
        for k in range(n):
            f = k / n
            out.append(Sample(t0 + (t1 - t0) * f, *(a[i] + (b[i] - a[i]) * f for i in range(3))))
    if knots:
        out.append(Sample(knots[-1][0], *knots[-1][1]))
    return out


def _between(samples: list[Sample], t0: float, t1: float) -> list[Sample]:
    return [s for s in samples if t0 - 1e-9 <= s.t <= t1 + 1e-9]


def _rates(samples: list[Sample]) -> list[tuple[float, float, Sample]]:
    """(speed, rate of climb, the later sample) between samples at least MIN_DT_S apart."""
    out, last = [], None
    for s in samples:
        if last is None:
            last = s
            continue
        dt = s.t - last.t
        if dt >= MIN_DT_S:
            out.append((math.dist(s.p, last.p) / dt, (s.altitude - last.altitude) / dt, s))
            last = s
    return out


def leg_metrics(samples: list[Sample], a: Point3, b: Point3, t_start: float, t_end: float,
                settle_s: float = SETTLE_S) -> dict[str, Any]:
    """What the drone did flying the straight leg a -> b between `t_start` and `t_end`. See the module's list."""
    length = math.dist(a, b)
    if length <= 0 or t_end <= t_start:
        raise ValueError("a leg needs a length and a duration")
    u = tuple((b[i] - a[i]) / length for i in range(3))
    during = _between(samples, t_start, t_end)
    after = _between(samples, t_start, t_end + settle_s)
    if len(during) < 2:
        raise ValueError(f"only {len(during)} sample(s) in the leg: nothing to measure")

    def along(p: Point3) -> float:
        return sum((p[i] - a[i]) * u[i] for i in range(3))

    def aside(p: Point3) -> float:
        s = along(p)
        return math.dist(p, tuple(a[i] + u[i] * s for i in range(3)))

    middle = [(v, c) for v, c, s in _rates(during) if 0.25 * length <= along(s.p) <= 0.75 * length]
    duration = t_end - t_start
    out = {
        "length_m": round(length, 2), "climb_m": round(b[2] - a[2], 2), "duration_s": round(duration, 2),
        "mean_speed_mps": round(length / duration, 3),
        "cruise_speed_mps": round(statistics.median(v for v, _ in middle), 3) if middle else None,
        "climb_rate_mps": round(statistics.median(c for _, c in middle), 3) if middle else None,
        "overshoot_m": round(max(0.0, max(along(s.p) for s in after) - length), 2),
        "lateral_m": round(max(aside(s.p) for s in during), 2),
        "arrival_error_m": round(math.dist(during[-1].p, b), 2),
        "settle_error_m": round(math.dist(after[-1].p, b), 2),
        "samples": len(during),
    }
    return out


def kind_of(a: Point3, b: Point3) -> str:
    """level, climb, descent, slant up or slant down: by what the leg changes."""
    run, rise = math.hypot(b[0] - a[0], b[1] - a[1]), b[2] - a[2]
    if abs(rise) < 0.5:
        return "level"
    if run < 0.5:
        return "climb" if rise > 0 else "descent"
    return "slant up" if rise > 0 else "slant down"


def summarise(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """The legs of one kind at one commanded speed, together: middle values, and the worst overshoot and stray."""
    def mid(key: str) -> float | None:
        values = [r[key] for r in rows if r.get(key) is not None]
        return round(statistics.median(values), 3) if values else None
    return {"legs": len(rows), "mean_speed_mps": mid("mean_speed_mps"), "cruise_speed_mps": mid("cruise_speed_mps"),
            "climb_rate_mps": mid("climb_rate_mps"), "overshoot_max_m": max(r["overshoot_m"] for r in rows),
            "lateral_max_m": max(r["lateral_m"] for r in rows),
            "arrival_error_max_m": max(r["arrival_error_m"] for r in rows),
            "settle_error_max_m": max(r["settle_error_m"] for r in rows)}
