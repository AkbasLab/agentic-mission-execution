"""The car LIVE in CarlaAir: a real CARLA vehicle driven on our own road routes (2026-11-29).

    body = LiveCarBody.spawn(world, nav, depot_xy, clock)     # a CARLA vehicle on the road at the depot
    car = CarAgent("Car1", clock, core, policy, body)         # the mock car's own core, navigator and loop (car.py)
    ...
    body.destroy()

WHY: the team's car (car.py) has a body that is a point sliding along its road route at a constant speed. Live, the
same navigator, core and loop drive a real vehicle: `LiveCarBody` has the mock body's interface (where, driving,
ends_at, drive, park, knots, serial), and behind it a control loop at CONTROL_HZ turns the route into throttle, steer
and brake. Clean-room, by the study's rule: no CARLA driving agent, planner or traffic manager drives it -- only
CARLA's vehicle (its position, speed, light state, and `apply_control`).

THE DRIVING (pure functions, tested on a simple car model without CARLA):
- steering, "pure pursuit": aim at the route point a lookahead ahead (longer at speed), and steer the arc that
  passes through it, as a share of the vehicle's own largest steering angle;
- speed: throttle and brake hold the target, slower in a bend (a sideways pull of at most LATERAL_MPS2, and slowed
  before a sharp turn seen ahead within stopping distance) and slowing to stop at the route's end (braking at most
  STOP_DECEL_MPS2);
- the REFLEX: any vehicle or walker in the lane ahead within stopping distance and a margin, and the car brakes
  until it is gone; a red light where the car stands, and it waits.

FRAMES: the map is in CARLA's own frame; the mission's is the map's less the AirSim zero (nav.to_map / to_mission).
"""

from __future__ import annotations

import math
import threading
import time
from dataclasses import dataclass
from typing import Any

__all__ = ["place_truck", "TRUCK_BLUEPRINTS", "CarState", "Control", "pursue", "target_speed", "traffic_ahead",
           "outline", "route_ahead", "KinematicCar", "Driver", "LiveCarBody",
           "LaneGraph", "HeadingRoads", "load_lanes", "CONTROL_HZ"]

CONTROL_HZ = 20.0
LOOKAHEAD_MIN_M, LOOKAHEAD_MAX_M, LOOKAHEAD_S = 4.0, 12.0, 0.9   # lookahead: 0.9 s of travel, 4 to 12 m
LATERAL_MPS2 = 2.5                    # the sideways pull allowed in a bend
STOP_DECEL_MPS2 = 2.5                 # braking to stop at the route's end
ARRIVED_M = 2.0                       # within this of the route's end, and slow: arrived
REFLEX_DECEL_MPS2 = 4.0               # the stopping distance the reflex allows for
REFLEX_MARGIN_M = 6.0                 # ... and this much more
LANE_HALF_M = 1.8                     # the corridor ahead the reflex watches: a lane wide
KP_THROTTLE, KI_THROTTLE, KP_BRAKE = 0.35, 0.05, 0.5
# STUCK (2026-12-12, pursuit-1; item 85): wanting to drive, standing still with no red light and no traffic ahead,
# for STUCK_S -- pressed against a kerb, a tree or a car -- and the car backs off straight for BACK_S, then drives on.
# In pursuit-1 Car1 stood against a tree for 294 s, its record "slow, no cause", until the run was stopped.
STUCK_S, BACK_S, BACK_THROTTLE = 3.0, 2.0, 0.5
# BACK_MAX (2026-12-14, town04-pursuit-2): backed off and driven on into the same guardrail 80 times in 10 minutes.
# After BACK_MAX back-offs on one drive the car stops and the drive ends as not arrived, the reason told to its model.
BACK_MAX = 3
TOUCH_RECENT_S = 0.5              # touching now: a contact sensed within this (2026-12-12, pursuit-10)
YIELD_S = 4.0                         # moving off: no moving vehicle may pass this near within this long (2026-12-14)
YIELD_M = 3.0                         # (a car in the next lane passes 3.5 m off: not yielded to)
YIELD_FROM_MPS = 1.0                  # ...when the car is slower than this
YIELD_AHEAD_M = 8.0                   # ...nor this near any point of its own route this far on (2026-12-14, pursuit-35)
SIDE_M = 2.8                          # driving: no vehicle in another lane may come this near (centre to centre)...
SIDE_S = (0.5, 1.0, 1.5)              # ...of where its route takes the car at each of these (2026-12-14, pursuit-38)
BEHIND_CLEAR_M = 8.0                  # not while anything is this near behind it, in its lane
MAX_THROTTLE = 0.75


@dataclass(frozen=True)
class CarState:
    """Where the car is (mission frame, metres), which way it faces (radians, from +x toward +y), how fast (m/s)."""
    x: float
    y: float
    yaw: float
    speed: float


@dataclass(frozen=True)
class Control:
    throttle: float
    steer: float                      # -1 (full left) to 1 (full right): toward +y is right, as CARLA's
    brake: float
    reverse: bool = False             # backing off, when stuck (2026-12-12)


def _local(state: CarState, p: tuple[float, float]) -> tuple[float, float]:
    """A point in the car's own frame: ahead, and to its right (+)."""
    dx, dy = p[0] - state.x, p[1] - state.y
    c, s = math.cos(state.yaw), math.sin(state.yaw)
    return dx * c + dy * s, -dx * s + dy * c


def _ahead_point(path: list[tuple[float, float]], start: int, here: tuple[float, float],
                 lookahead: float) -> tuple[tuple[float, float], int]:
    """The route point `lookahead` metres along from the nearest point at or after `start`, and that nearest index."""
    best, near = float("inf"), start
    for i in range(start, min(len(path), start + 60)):
        d = math.dist(path[i], here)
        if d < best:
            best, near = d, i
    left = lookahead
    for i in range(near, len(path) - 1):
        seg = math.dist(path[i], path[i + 1])
        if seg >= left:
            f = left / seg
            return (path[i][0] + (path[i + 1][0] - path[i][0]) * f, path[i][1] + (path[i + 1][1] - path[i][1]) * f), near
        left -= seg
    return path[-1], near


def pursue(state: CarState, path: list[tuple[float, float]], start: int, wheelbase_m: float,
           max_steer_rad: float) -> tuple[float, float, int]:
    """Pure pursuit: (steer share -1..1, the arc's curvature 1/m, the nearest route index)."""
    lookahead = min(LOOKAHEAD_MAX_M, max(LOOKAHEAD_MIN_M, LOOKAHEAD_S * state.speed))
    goal, near = _ahead_point(path, start, (state.x, state.y), lookahead)
    ahead, right = _local(state, goal)
    dist = max(math.hypot(ahead, right), 1e-3)
    alpha = math.atan2(right, ahead)
    curvature = 2.0 * math.sin(alpha) / dist
    angle = math.atan(wheelbase_m * curvature)
    return max(-1.0, min(1.0, angle / max_steer_rad)), curvature, near


def remaining_m(path: list[tuple[float, float]], near: int, here: tuple[float, float]) -> float:
    if near >= len(path) - 1:
        return math.dist(here, path[-1])
    return math.dist(here, path[near + 1]) + sum(math.dist(path[i], path[i + 1]) for i in range(near + 1, len(path) - 1))


BEND_SPEEDS = ((60.0, 3.5), (30.0, 5.5))   # a turn of more than this many degrees ahead: no faster than this, m/s
PREVIEW_M = 10.0                          # bends are looked for this far beyond the stopping distance


def bend_ahead_deg(path: list[tuple[float, float]], near: int, within_m: float, yaw: float | None = None) -> float:
    """The largest turn of the route (degrees) between its heading here and its heading up to `within_m` ahead.

    With `yaw`, the car's own heading (radians), the turn is also measured from where the car POINTS (2026-12-15,
    pursuit-44): mid-corner its nearest route point is already in the turn, the route's heading there has turned
    part of the way, and what remains looked small: Car1 sped up from 3.8 to 7.8 m/s still pointing -42 deg while its
    road went to -128, ran 7 m wide onto the sidewalk and into a pole. The larger of the two counts."""
    def heading(i: int) -> float:
        return math.atan2(path[i + 1][1] - path[i][1], path[i + 1][0] - path[i][0])
    if near >= len(path) - 1:
        return 0.0
    starts = [heading(near)] + ([yaw] if yaw is not None else [])
    run, worst = 0.0, 0.0
    for i in range(near, len(path) - 1):
        run += math.dist(path[i], path[i + 1])
        if run > within_m:
            break
        for h0 in starts:
            turn = abs((heading(i) - h0 + math.pi) % (2 * math.pi) - math.pi)
            worst = max(worst, math.degrees(turn))
    return worst


def bend_limit(cruise: float, speed: float, path: list[tuple[float, float]], near: int,
               yaw: float | None = None) -> float:
    """The cruise, capped for a sharp bend coming within stopping distance and PREVIEW_M (so the car is slow by then)."""
    turn = bend_ahead_deg(path, near, speed ** 2 / (2.0 * STOP_DECEL_MPS2) + PREVIEW_M, yaw)
    for degrees, cap in BEND_SPEEDS:
        if turn > degrees:
            return min(cruise, cap)
    return cruise


def target_speed(cruise: float, curvature: float, left_m: float, blocked_m: float | None) -> float:
    """The speed to hold now: the cruise, no faster than the bend allows, slowing to stop at the end and for traffic."""
    v = cruise
    if abs(curvature) > 1e-6:
        v = min(v, math.sqrt(LATERAL_MPS2 / abs(curvature)))
    v = min(v, math.sqrt(max(0.0, 2.0 * STOP_DECEL_MPS2 * max(0.0, left_m - 0.5))))
    if blocked_m is not None:
        v = min(v, math.sqrt(max(0.0, 2.0 * REFLEX_DECEL_MPS2 * max(0.0, blocked_m - REFLEX_MARGIN_M))))
    return v


def _along(corridor: list[tuple[float, float]], p: tuple[float, float]) -> tuple[float, float]:
    """A point against a polyline: (how far along it the point's nearest place is, how far off it the point is)."""
    best, at, run = float("inf"), 0.0, 0.0
    for a, b in zip(corridor, corridor[1:]):
        seg = math.dist(a, b)
        if seg < 1e-9:
            continue
        f = max(0.0, min(1.0, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / (seg * seg)))
        q = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        d = math.dist(p, q)
        if d < best:
            best, at = d, run + f * seg
        run += seg
    return at, best


def route_ahead(state: CarState, path: list[tuple[float, float]], near: int, length_m: float) -> list[tuple[float, float]]:
    """The route from where the car is, `length_m` of it: the road it is about to take, bends and turns included."""
    out, left = [(state.x, state.y)], length_m
    for i in range(min(near + 1, len(path) - 1), len(path)):
        seg = math.dist(out[-1], path[i])
        if seg >= left:
            f = left / max(seg, 1e-9)
            out.append((out[-1][0] + (path[i][0] - out[-1][0]) * f, out[-1][1] + (path[i][1] - out[-1][1]) * f))
            return out
        out.append(path[i])
        left -= seg
    return out


def traffic_ahead(state: CarState, others: list[tuple[float, float]], path: list[tuple[float, float]] | None = None,
                  near: int = 0, walkers: list[tuple[float, float]] = ()) -> float | None:
    """The distance to the nearest vehicle or walker in the lane ahead within stopping distance and the margin.

    `others` are points: since 2026-12-12 each vehicle's OUTLINE (its corners and centre) and where they will be in
    the next 1.5 s, not one centre point (`LiveCarBody._others`). With the route (`path`, the car's place on it
    `near`), the lane watched follows the road the car is about to take, through bends and turns; the strip
    straight ahead is watched too. Why: of Car1's 13 touches on 12-12, 7 were a fire truck, ambulance or bus,
    whose centre lies metres from its body, and the straight strip looked past every turn.

    WALKERS (2026-12-13) count only in the lane the car is about to take, when it has a route: in town02-pursuit-2
    Car1 stood 859 s at a corner, a pedestrian on the corner's sidewalk 1.8 m off the straight strip -- the car never
    turned, so the pedestrian (frozen, as CarlaAir's walkers are) never left it. Vehicles count in both."""
    reach = state.speed ** 2 / (2.0 * REFLEX_DECEL_MPS2) + REFLEX_MARGIN_M + 4.0
    corridor = route_ahead(state, path, near, reach) if path is not None and len(path) >= 2 else None
    found = None
    with_route = corridor is not None and len(corridor) >= 2
    for p in list(others) + ([] if with_route else list(walkers)):
        ahead, right = _local(state, p)
        if 0.5 < ahead <= reach and abs(right) <= LANE_HALF_M:
            found = ahead if found is None else min(found, ahead)
        elif corridor is not None and len(corridor) >= 2 and ahead > 0.5:
            at, off = _along(corridor, p)
            if 0.5 < at <= reach and off <= LANE_HALF_M:
                found = at if found is None else min(found, at)
    for p in (walkers if with_route else ()):
        if _local(state, p)[0] > 0.5:
            at, off = _along(corridor, p)
            if 0.5 < at <= reach and off <= LANE_HALF_M:
                found = at if found is None else min(found, at)
    return found


PREDICT_S = (0.5, 1.0, 1.5)           # where each vehicle will be, at its speed now: crossing traffic seen in time
OUTLINE_STEP_M = 1.5                  # (under the lane's 3.6 m width) a vehicle's edges as points this far apart at most (2026-12-14, pursuit-20)


def outline(x: float, y: float, yaw: float, half_len: float, half_wid: float, vx: float = 0.0, vy: float = 0.0,
            car: CarState | None = None) -> list[tuple[float, float]]:
    """A vehicle as points: its centre and its edges, now and, if it is moving, at each of PREDICT_S. With `car`,
    a vehicle behind the car is not carried forward (it would seem to come up ahead of a car that also moves).

    EDGES (2026-12-14, pursuit-20): the four corners, and points at most OUTLINE_STEP_M apart along every edge. With
    the corners alone, a bus 3.94 m wide standing square in Car1's lane had both rear corners 1.9-2.1 m off its line,
    outside the lane watched (LANE_HALF_M 1.8): only its centre counted, 5.6 m beyond its back, and Car1 ran into it."""
    c, s = math.cos(yaw), math.sin(yaw)
    shape = [(0.0, 0.0)]
    for sx in (-1, 1):                                    # the back and the front, across
        n = max(1, math.ceil(2 * half_wid / OUTLINE_STEP_M))
        shape += [(sx * half_len, -half_wid + 2 * half_wid * i / n) for i in range(n + 1)]
    for sy in (-1, 1):                                    # the sides, along (corners already in)
        n = max(1, math.ceil(2 * half_len / OUTLINE_STEP_M))
        shape += [(-half_len + 2 * half_len * i / n, sy * half_wid) for i in range(1, n)]
    times = (0.0,)
    if math.hypot(vx, vy) > 0.5 and (car is None or _local(car, (x, y))[0] > -1.0):
        times = (0.0,) + PREDICT_S
    return [(x + vx * t + dx * c - dy * s, y + vy * t + dx * s + dy * c) for t in times for dx, dy in shape]


def must_yield(state: CarState, movers: list[tuple[float, float, float, float]],
               ahead: list[tuple[float, float]] = ()) -> bool:
    """Moving off, or crawling (slower than YIELD_FROM_MPS): True while a moving vehicle -- (x, y, vx, vy), from any
    side -- will pass within YIELD_M of the car, or of any point of `ahead` (its route for the next YIELD_AHEAD_M), in
    the next YIELD_S. Why: in pursuit-21 (2026-12-14) Car1, standing, turned out across the lane a Mustang was coming
    up at 7 m/s, 14 m behind; the lane ahead it watches never held the Mustang, and the Mustang hit it. ROUTE AHEAD:
    in pursuit-35 (2026-12-14) a coupe coming up on Car1's left at 6-7 m/s was to pass 3.2 m from where Car1 stood,
    just outside YIELD_M; Car1 moved off turning left, across the coupe's way, and they met side by side."""
    if state.speed >= YIELD_FROM_MPS:
        return False
    spots = [(state.x, state.y)] + list(ahead)
    for x, y, vx, vy in movers:
        v2 = vx * vx + vy * vy
        if v2 < 1.0:                                    # under 1 m/s: standing traffic is the lane ahead's business
            continue
        for px, py in spots:
            dx, dy = px - x, py - y
            t = max(0.0, min(YIELD_S, (dx * vx + dy * vy) / v2))      # when it comes nearest that spot
            if t > 0.0 and math.hypot(dx - vx * t, dy - vy * t) <= YIELD_M:
                return True
    return False


def side_conflict(state: CarState, movers: list[tuple[float, float, float, float]],
                  ahead: list[tuple[float, float]]) -> bool:
    """Driving: True when a moving vehicle in ANOTHER lane, beside the car or coming up behind it, will be within
    SIDE_M (centre to centre) of where the car's own route takes it, at its speed now, at any of SIDE_S. Why: in
    pursuit-38 (2026-12-14) Car1 and a Cybertruck went side by side through a long bend, 3.5 m apart, the truck in
    the next lane and a little behind; at its end Car1's route swung across into that lane and they met, and Car1 was
    pressed against it 75 s. The lane ahead it watches never held the truck, and the yield is only for moving off.
    A vehicle ahead in the car's own lane is the lane ahead's business; one behind in it, its own."""
    if len(ahead) < 2:
        return False
    v = max(state.speed, 2.0)

    def along(d: float) -> tuple[float, float]:
        left = d
        for a, b in zip(ahead, ahead[1:]):
            seg = math.dist(a, b)
            if seg >= left:
                f = left / max(seg, 1e-9)
                return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
            left -= seg
        return ahead[-1]

    for x, y, vx, vy in movers:
        if vx * vx + vy * vy < 1.0:
            continue                                    # standing: the lane ahead's business
        fwd, right = _local(state, (x, y))
        if abs(right) <= LANE_HALF_M or not -8.0 <= fwd <= 4.0:
            continue                                    # in its own lane, or not beside it
        for t in SIDE_S:
            px, py = along(v * t)
            if math.hypot(x + vx * t - px, y + vy * t - py) < SIDE_M:
                return True
    return False


class Driver:
    """One route, driven: each step reads the car and gives the control. Stateless but for the route and its PI."""

    def __init__(self, path: list[tuple[float, float]], cruise_mps: float, wheelbase_m: float = 2.9,
                 max_steer_rad: float = math.radians(70.0)) -> None:
        if len(path) < 2:
            raise ValueError("a route is at least two points")
        self.path, self.cruise = [(float(x), float(y)) for x, y in path], float(cruise_mps)
        self.wheelbase, self.max_steer = wheelbase_m, max_steer_rad
        self.near, self._integral, self.arrived = 0, 0.0, False
        self.blocked_m: float | None = None
        self.yielding = False
        self.giving_way = False
        self._stuck, self._backing, self.backed = 0.0, 0.0, 0
        self.gave_up: str | None = None

    def step(self, state: CarState, dt: float, others: list[tuple[float, float]] = (), red_light: bool = False,
             touching: bool = False, walkers: list[tuple[float, float]] = (),
             movers: list[tuple[float, float, float, float]] = ()) -> Control:
        steer, curvature, self.near = pursue(state, self.path, self.near, self.wheelbase, self.max_steer)
        left = remaining_m(self.path, self.near, (state.x, state.y))
        self.blocked_m = traffic_ahead(state, list(others), self.path, self.near, list(walkers))
        cruise = bend_limit(self.cruise, state.speed, self.path, self.near, state.yaw)
        want = 0.0 if red_light else target_speed(cruise, curvature, left, self.blocked_m)
        self.yielding = must_yield(state, list(movers), route_ahead(state, self.path, self.near, YIELD_AHEAD_M)[1:])
        if self.yielding:
            want = 0.0
        self.giving_way = state.speed >= YIELD_FROM_MPS and side_conflict(
            state, list(movers), route_ahead(state, self.path, self.near, max(state.speed, 2.0) * SIDE_S[-1] + 2.0))
        if self.giving_way:
            want = 0.0                                              # brake: let it go by before crossing its way
        if left <= ARRIVED_M and state.speed < 0.5:
            self.arrived = True
        if self.arrived or self.gave_up is not None:
            return Control(0.0, 0.0, 1.0)
        others = list(others) + list(walkers)
        clear_behind = not any(-BEHIND_CLEAR_M <= a <= -0.5 and abs(r) <= LANE_HALF_M
                               for a, r in (_local(state, p) for p in others))
        if self._backing > 0.0:
            self._backing -= dt
            if clear_behind:
                return Control(BACK_THROTTLE, 0.0, 0.0, True)
            self._backing = 0.0
        # touching: standing still against something, held as "traffic ahead" by what it touches -- pursuit-10
        # (2026-12-12): pressed against a bus for 88 s, never backing off, the bus being the traffic ahead
        if state.speed < 0.3 and not red_light and not self.yielding and (
                touching or (want > 1.0 and self.blocked_m is None)):
            self._stuck += dt
            if self._stuck >= STUCK_S and self.backed >= BACK_MAX:
                self.gave_up = (f"stuck: backed off {self.backed} times and drove on into the same thing again"
                                f"{' (touching it)' if touching else ''}; stopped where it is")
                return Control(0.0, 0.0, 1.0)
            if self._stuck >= STUCK_S and clear_behind:
                self._stuck, self._backing, self._integral = 0.0, BACK_S - dt, 0.0
                self.backed += 1
                return Control(BACK_THROTTLE, 0.0, 0.0, True)
        else:
            self._stuck = 0.0
        error = want - state.speed
        if error >= 0:
            self._integral = max(0.0, min(5.0, self._integral + error * dt))
            return Control(min(MAX_THROTTLE, KP_THROTTLE * error + KI_THROTTLE * self._integral), steer, 0.0)
        self._integral = 0.0
        brake = 1.0 if want == 0.0 and state.speed < 1.0 else min(1.0, KP_BRAKE * -error)
        return Control(0.0, steer, brake if -error > 0.3 or want == 0.0 else 0.0)


class KinematicCar:
    """A simple car to test the driver on: the kinematic bicycle, throttle as acceleration, brake as deceleration."""

    def __init__(self, x: float, y: float, yaw: float, wheelbase_m: float = 2.9,
                 max_steer_rad: float = math.radians(70.0)) -> None:
        self.state = CarState(x, y, yaw, 0.0)
        self.wheelbase, self.max_steer = wheelbase_m, max_steer_rad

    def apply(self, c: Control, dt: float) -> CarState:
        s = self.state
        accel = 4.0 * c.throttle - 8.0 * c.brake - 0.05 * s.speed
        speed = max(0.0, s.speed + accel * dt)
        delta = max(-1.0, min(1.0, c.steer)) * self.max_steer           # full steer is the wheels' largest angle
        yaw = s.yaw + speed / self.wheelbase * math.tan(delta) * dt
        self.state = CarState(s.x + speed * math.cos(yaw) * dt, s.y + speed * math.sin(yaw) * dt, yaw, speed)
        return self.state


# ---------------------------------------------------------------- the roads one way: each lane's direction (CARLA's)
AHEAD_DEG = 60.0                      # a link follows a lane when it points within this of the lane's heading
ALONG_MAX_M = 3.0                     # ...to the next point along at most this far (2026-12-13: the road graph's 2.5 m left
                                      # Town01-04's curves, 2.50-2.53 m apart, unjoined: Town02 only 71% one network)
                                      # ...and only into a lane running within AHEAD_DEG of this one (2026-12-13:
                                      # town02-pursuit-3, junction lanes crossing each other joined, a U-turn onto a kerb)
CHANGE_MIN_AHEAD_M = 3.0              # a lane change goes forward at least this far...
CHANGE_SLOPE = 2.0                    # ...and at least this many times as far as it goes across: a swerve of 27 deg at
#                                       most (2026-12-15, pursuit-46: 3 m ahead for 3.5 m across let Car1 swing 40 deg
#                                       into the next lane and into a fixed object at its edge)...
CHANGE_MAX_M = 12.0                   # ...to a point at most this far away (6 m before: too near for that slope)...
CHANGE_COST_M = 4.0                   # ...and is counted this much longer than it is


def load_lanes(nav: Any) -> list[dict[str, Any]]:
    """The map's lanes file (scripts/export_lanes.py): one lane per road point, in the map's order."""
    import gzip
    import json
    import os
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = nav.cfg.map if os.path.isabs(nav.cfg.map) else os.path.join(root, nav.cfg.map)
    lanes_path = path.replace(".map.json.gz", ".lanes.json.gz")
    # A town's lanes not yet in maps/ (frozen): AUV_LANES_DIR names a folder that holds <Town>.lanes.json.gz
    # (2026-12-12, the first live flights in Town01-05 before their lanes are frozen)
    other = os.environ.get("AUV_LANES_DIR")
    if other and not os.path.exists(lanes_path):
        lanes_path = os.path.join(other, os.path.basename(lanes_path))
    with gzip.open(lanes_path, "rt", encoding="utf-8") as handle:
        data = json.load(handle)
    if data.get("roads") != len(nav.town.roads):
        raise ValueError(f"{lanes_path} is for {data.get('roads')} road points; the map has {len(nav.town.roads)}")
    return data["lanes"]


class LaneGraph:
    """The road network one way (2026-11-29): a point joins the next only in its lane's direction of travel, and a
    lane changes to the next lane of the same road and direction only forward, outside junctions. On the same points
    and joins as `roads.RoadGraph`, which the mock car keeps: the mock is unchanged."""

    def __init__(self, nav: Any, lanes: list[dict[str, Any]] | None = None) -> None:
        from .roads import RoadGraph
        self.base = RoadGraph.of(nav)
        self.lanes = load_lanes(nav) if lanes is None else lanes
        if len(self.lanes) != len(self.base.points):
            raise ValueError("one lane per road point")
        pts = self.points = self.base.points
        along = math.cos(math.radians(AHEAD_DEG))
        self.edges: list[list[tuple[int, float]]] = [[] for _ in pts]
        for i, (x, y) in enumerate(pts):
            h = math.radians(self.lanes[i]["yaw"])
            hx, hy = math.cos(h), math.sin(h)
            for j in self._within(x, y, CHANGE_MAX_M):
                if j == i:
                    continue
                dx, dy = pts[j][0] - x, pts[j][1] - y
                d = math.hypot(dx, dy)
                ahead = dx * hx + dy * hy
                if (d <= max(self.base.link_m, ALONG_MAX_M) and ahead > 0 and ahead >= d * along
                        and math.cos(math.radians(self.lanes[j]["yaw"]) - h) >= along):   # its lane runs this way too
                    self.edges[i].append((j, d))                       # along the lane
                elif (self._change(i, j) and ahead >= CHANGE_MIN_AHEAD_M
                      and ahead >= CHANGE_SLOPE * math.sqrt(max(0.0, d * d - ahead * ahead))):
                    self.edges[i].append((j, d + CHANGE_COST_M))       # into the next lane, forward
        self._paths: dict[tuple[int, int], tuple[list[int], float]] = {}

    def _within(self, x: float, y: float, r: float) -> list[int]:
        cells = math.ceil(r / self.base.link_m)
        kx, ky = self.base._key(x, y)
        return [j for dx in range(-cells, cells + 1) for dy in range(-cells, cells + 1)
                for j in self.base._cell.get((kx + dx, ky + dy), []) if math.dist((x, y), self.points[j]) <= r]

    def _change(self, i: int, j: int) -> bool:
        a, b = self.lanes[i], self.lanes[j]
        return (a["road"] == b["road"] and a["section"] == b["section"] and not a["junction"] and not b["junction"]
                and abs(a["lane"] - b["lane"]) == 1 and a["lane"] * b["lane"] > 0)

    def nearest(self, xy: tuple[float, float], heading: float | None = None) -> int:
        """The road point nearest `xy`; given a heading (radians), the nearest whose lane runs within 90 deg of it."""
        if heading is None:
            return self.base.nearest(xy)
        for r in (4.0, 8.0, 16.0, 40.0):
            found = [j for j in self._within(xy[0], xy[1], r)
                     if math.cos(math.radians(self.lanes[j]["yaw"]) - heading) > 0]
            if found:
                return min(found, key=lambda j: math.dist(xy, self.points[j]))
        return self.base.nearest(xy)

    def _shortest(self, a: int, b: int) -> tuple[list[int], float]:
        import heapq
        from .roads import NoRoadError
        if (a, b) in self._paths:
            return self._paths[(a, b)]
        dist, back, todo = {a: 0.0}, {}, [(0.0, a)]
        while todo:
            d, u = heapq.heappop(todo)
            if u == b:
                break
            if d > dist[u]:
                continue
            for v, w in self.edges[u]:
                nd = d + w
                if nd < dist.get(v, math.inf) - 1e-12:
                    dist[v], back[v] = nd, u
                    heapq.heappush(todo, (nd, v))
        if b not in dist:
            raise NoRoadError(f"no one-way road joins point {a} to point {b}")
        path = [b]
        while path[-1] != a:
            path.append(back[path[-1]])
        path.reverse()
        self._paths[(a, b)] = (path, dist[b])
        return path, dist[b]

    def route(self, start: tuple[float, float], goal: tuple[float, float],
              heading: float | None = None) -> tuple[list[tuple[float, float]], float]:
        """As `RoadGraph.route`, one way: from the start's lane running the car's way (given its heading)."""
        a, b = self.nearest(start, heading), self.nearest(goal)
        nodes, length = self._shortest(a, b)
        path = [self.points[i] for i in nodes]
        return path, length + math.dist(start, path[0])


class HeadingRoads:
    """The one-way network as the team car's core reads it (`route(a, b)`): a route from where the car is starts in
    the lane running the way the car faces. Between two places, the lane nearest each."""

    def __init__(self, lanes: LaneGraph, body: Any) -> None:
        self.lanes, self.body = lanes, body
        self.points = lanes.points

    def nearest(self, xy: tuple[float, float]) -> int:
        return self.lanes.nearest(xy)

    def route(self, start: tuple[float, float], goal: tuple[float, float]) -> tuple[list[tuple[float, float]], float]:
        here = self.body.state()
        heading = here.yaw if math.dist(start, (here.x, here.y)) < 5.0 else None
        return self.lanes.route(start, goal, heading)


def write_latest(image: Any, path: str, vehicle: Any = None) -> None:
    """One camera picture as the file the dashboard reads: a JPEG, replaced whole (never half written), with a small
    JSON beside it saying when it was taken and how fast the car was going."""
    import json
    import os
    import numpy as np
    from PIL import Image
    rgb = np.frombuffer(image.raw_data, dtype=np.uint8).reshape(image.height, image.width, 4)[:, :, 2::-1]
    tmp = path + ".tmp.jpg"
    Image.fromarray(np.ascontiguousarray(rgb)).save(tmp, "JPEG", quality=80)
    os.replace(tmp, path)
    speed = None
    if vehicle is not None:
        try:
            v = vehicle.get_velocity()
            speed = round(math.hypot(v.x, v.y) * 3.6, 1)
        except RuntimeError:
            pass
    with open(path + ".tmp.json", "w", encoding="utf-8") as handle:
        json.dump({"time": time.time(), "frame": image.frame, "kmh": speed}, handle)
    os.replace(path + ".tmp.json", os.path.splitext(path)[0] + ".json")


class LiveCarBody:
    """The mock CarBody's interface on a real CARLA vehicle: a control loop at CONTROL_HZ drives each route given."""

    def __init__(self, world: Any, vehicle: Any, nav: Any, clock: Any) -> None:
        import carla                                           # only live
        self._carla, self.world, self.vehicle, self.nav, self.clock = carla, world, vehicle, nav, clock
        physics = vehicle.get_physics_control()
        self.max_steer = math.radians(max(w.max_steer_angle for w in physics.wheels))
        front = (physics.wheels[0].position + physics.wheels[1].position) / 2.0
        rear = (physics.wheels[2].position + physics.wheels[3].position) / 2.0
        self.wheelbase = max(2.0, min(4.5, front.distance(rear) / 100.0))   # wheel positions are in centimetres
        self.driver: Driver | None = None
        self.serial = 0
        self.knots: list[tuple[float, float, float]] = []
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._loop, name="car-driver", daemon=True)
        self._ends = 0.0
        self.held: dict[str, float] = {"red light": 0.0, "traffic ahead": 0.0, "slow, no cause": 0.0, "moving": 0.0,
                                  "backing off, stuck": 0.0}
        self.contacts: dict[str, dict[str, Any]] = {}          # what it touched: CARLA's collision sensor, by object
        self._sensor = None
        try:
            bp = world.get_blueprint_library().find("sensor.other.collision")
            self._sensor = world.spawn_actor(bp, self._carla.Transform(), attach_to=vehicle)
            self._sensor.listen(self._touched)
        except RuntimeError:
            self._sensor = None                                # no sensor: contacts not sensed (said in the record)
        x, y = self.where()
        self.knots.append((clock.now(), x, y))
        self._thread.start()

    @classmethod
    def spawn(cls, world: Any, nav: Any, xy: tuple[float, float], heading_xy: tuple[float, float], clock: Any,
              blueprint: str = "vehicle.tesla.model3", name: str = "Car1") -> "LiveCarBody":
        """A vehicle on the road at `xy` (mission frame), facing `heading_xy`, 0.5 m above the road."""
        import carla
        mx, my, _ = nav.to_map(xy[0], xy[1], 0.0)
        road_z = nav.town.ground_near(mx, my)
        yaw = math.degrees(math.atan2(heading_xy[1] - xy[1], heading_xy[0] - xy[0]))
        bp = world.get_blueprint_library().find(blueprint)
        bp.set_attribute("role_name", f"auv_{name}")         # the dashboard knows a team car by it (auv_Car1)
        h = math.radians(yaw)
        vehicle = None
        for along in (0.0, -8.0, 8.0, -16.0, 16.0, -24.0):     # traffic on the spot: a little back or on, same lane
            loc = carla.Location(mx + along * math.cos(h), my + along * math.sin(h), road_z + 0.5)
            vehicle = world.try_spawn_actor(bp, carla.Transform(loc, carla.Rotation(yaw=yaw)))
            if vehicle is not None:
                break
        if vehicle is None:
            raise RuntimeError(f"CARLA would not place the car at {xy} or 24 m either way along its lane "
                               "(traffic standing there?)")
        return cls(world, vehicle, nav, clock)

    # ---- the mock body's interface
    def state(self) -> CarState:
        t = self.vehicle.get_transform()
        v = self.vehicle.get_velocity()
        x, y, _ = self.nav.to_mission(t.location.x, t.location.y, 0.0)
        return CarState(x, y, math.radians(t.rotation.yaw), math.hypot(v.x, v.y))

    def where(self, t: float | None = None) -> tuple[float, float]:
        s = self.state()
        return (s.x, s.y)

    def driving(self, t: float | None = None) -> bool:
        with self._lock:
            return self.driver is not None and not self.driver.arrived and self.driver.gave_up is None

    def stopped_why(self) -> str | None:
        """Why the last drive ended short of its end (BACK_MAX), or None."""
        with self._lock:
            return None if self.driver is None else self.driver.gave_up

    def ends_at(self) -> float:
        return self._ends

    def drive(self, path: list[tuple[float, float]], speed: float) -> None:
        here = self.where()
        pts = [here] + [p for p in path if math.dist(p, here) > 0.5]
        if len(pts) < 2:
            pts.append(here)
        length = sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
        with self._lock:
            self.driver = Driver(pts, speed, self.wheelbase, self.max_steer)
            self.serial += 1
            self._ends = self.clock.now() + length / max(speed, 0.1)

    def park(self) -> None:
        with self._lock:
            self.driver = None
            self.serial += 1
        self.vehicle.apply_control(self._carla.VehicleControl(throttle=0.0, steer=0.0, brake=1.0))

    VIEWS = {"chase": (-7.0, 0.0, 3.0, -12.0), "driver": (0.3, -0.35, 1.25, 0.0), "above": (-1.0, 0.0, 22.0, -70.0)}

    def watch(self, view: str = "chase", follow: bool = True, frames_dir: str | None = None,
              every_s: float = 1.0, size: tuple[int, int] = (960, 540), live_file: str | None = None,
              live_every_s: float = 0.25) -> None:
        """The view from the car: `follow` keeps the CarlaAir window's view on it (behind it, at the wheel, or from
        above); a camera on it saves a picture every `every_s` seconds in `frames_dir`, and keeps `live_file` the
        latest picture, `live_every_s` apart (the dashboard's Car view shows it). Look only: it changes nothing the
        car does."""
        if view not in self.VIEWS:
            raise ValueError(f"view is one of {sorted(self.VIEWS)}")
        self._view = self.VIEWS[view] if follow else None
        if frames_dir or live_file:
            import os
            for folder in (frames_dir, os.path.dirname(live_file) if live_file else None):
                if folder:
                    os.makedirs(folder, exist_ok=True)
            tick = min(t for t in (every_s if frames_dir else None, live_every_s if live_file else None) if t)
            bp = self.world.get_blueprint_library().find("sensor.camera.rgb")
            bp.set_attribute("image_size_x", str(size[0]))
            bp.set_attribute("image_size_y", str(size[1]))
            bp.set_attribute("fov", "90")
            bp.set_attribute("sensor_tick", str(tick))
            x, y, z, pitch = self.VIEWS[view]
            where = self._carla.Transform(self._carla.Location(x=x, y=y, z=z), self._carla.Rotation(pitch=pitch))
            self._camera = self.world.spawn_actor(bp, where, attach_to=self.vehicle)
            saved = {"at": -1e9}

            def picture(image: Any) -> None:
                if live_file:
                    write_latest(image, live_file, self.vehicle)
                if frames_dir and image.timestamp - saved["at"] >= every_s - 1e-3:
                    saved["at"] = image.timestamp
                    image.save_to_disk(os.path.join(frames_dir, "%06d.png" % image.frame))
            self._camera.listen(picture)

    def _follow(self) -> None:
        view = getattr(self, "_view", None)
        if view is None:
            return
        t = self.vehicle.get_transform()
        x, y, z, pitch = view
        h = math.radians(t.rotation.yaw)
        loc = self._carla.Location(t.location.x + x * math.cos(h) - y * math.sin(h),
                                   t.location.y + x * math.sin(h) + y * math.cos(h), t.location.z + z)
        self.world.get_spectator().set_transform(
            self._carla.Transform(loc, self._carla.Rotation(pitch=pitch, yaw=t.rotation.yaw)))

    def _touched(self, event: Any) -> None:
        other = event.other_actor
        name = other.type_id if other is not None else "something"
        seen = self.contacts.setdefault(name, {"object": name, "events": 0, "first_at_s": None, "last_at_s": None})
        now = self.clock.now()
        seen["events"] += 1
        seen["first_at_s"] = now if seen["first_at_s"] is None else seen["first_at_s"]
        seen["last_at_s"] = now

    def destroy(self) -> None:
        self._stop.set()
        self._thread.join(timeout=2.0)
        for actor in (getattr(self, "_camera", None), self._sensor, self.vehicle):
            try:
                if actor is not None:
                    if actor is not self.vehicle:
                        actor.stop()
                    actor.destroy()
            except RuntimeError:
                pass

    # ---- the control loop
    def _others(self, here: Any) -> tuple[list[tuple[float, float]], list[tuple[float, float]],
                                          list[tuple[float, float, float, float]]]:
        """Every vehicle and walker within 60 m, as its outline now and where it will be (`outline`, 2026-12-12):
        the vehicles' points, and the walkers' (2026-12-13, `traffic_ahead`)."""
        out: list[tuple[float, float]] = []
        walkers: list[tuple[float, float]] = []
        movers: list[tuple[float, float, float, float]] = []      # each vehicle's centre and velocity (must_yield)
        car = None
        try:
            car = self.state()
        except RuntimeError:
            pass
        sizes = self.__dict__.setdefault("_sizes", {})
        for a in self.world.get_actors():
            if a.id == self.vehicle.id or not (a.type_id.startswith("vehicle.") or a.type_id.startswith("walker.")):
                continue
            t = a.get_transform()
            loc = t.location
            if abs(loc.x - here.x) >= 60 or abs(loc.y - here.y) >= 60:
                continue
            if a.id not in sizes:
                e = a.bounding_box.extent
                sizes[a.id] = (max(float(e.x), 0.3), max(float(e.y), 0.3))
            half_len, half_wid = sizes[a.id]
            v = a.get_velocity()
            x, y, _ = self.nav.to_mission(loc.x, loc.y, 0.0)
            if a.type_id.startswith("vehicle."):
                vx, vy, _ = self.nav.to_mission(loc.x + float(v.x), loc.y + float(v.y), 0.0)
                movers.append((x, y, vx - x, vy - y))
            (walkers if a.type_id.startswith("walker.") else out).extend(
                outline(x, y, math.radians(t.rotation.yaw), half_len, half_wid, float(v.x), float(v.y), car))
        return out, walkers, movers

    def _loop(self) -> None:
        period, last = 1.0 / CONTROL_HZ, time.perf_counter()
        while not self._stop.is_set():
            time.sleep(max(0.0, period - (time.perf_counter() - last)))
            now = time.perf_counter()
            dt, last = now - last, now
            with self._lock:
                driver = self.driver
            try:
                self._follow()                                 # the window's view on the car, if asked
            except RuntimeError:
                pass
            if driver is None:
                continue
            try:
                s = self.state()
                red = self.vehicle.is_at_traffic_light() and \
                    self.vehicle.get_traffic_light_state() == self._carla.TrafficLightState.Red
                touching = any(v["last_at_s"] is not None and self.clock.now() - v["last_at_s"] <= TOUCH_RECENT_S
                               for v in list(self.contacts.values()))
                vehicles, walkers, movers = self._others(self.vehicle.get_location())
                c = driver.step(s, dt, vehicles, red, touching, walkers, movers)
                self.vehicle.apply_control(self._carla.VehicleControl(throttle=c.throttle, steer=c.steer, brake=c.brake,
                                                                      reverse=c.reverse))
                if not driver.arrived:                         # what held it back, second by second
                    why = ("backing off, stuck" if c.reverse else "moving" if s.speed > 1.0 else "red light" if red else
                           "traffic ahead" if driver.blocked_m is not None else "slow, no cause")
                    self.held[why] += dt
                if not self.knots or math.dist(self.knots[-1][1:], (s.x, s.y)) > 0.5:
                    self.knots.append((self.clock.now(), s.x, s.y))
            except RuntimeError:                               # the simulator went away: stop driving
                break


# ----------------------------------------------------------------- the search's truck, seen in CarlaAir (2026-12-08)

TRUCK_BLUEPRINTS = ("vehicle.carlamotors.firetruck", "vehicle.carlamotors.carlacola", "vehicle.carlamotors.european_hgv",
                    "vehicle.mitsubishi.fusorosa", "vehicle.ford.ambulance")   # the first CarlaAir has, red if it can be
TRUCK_RED = "255,0,0"


def place_truck(world: Any, nav: Any, xy: tuple[float, float], heading_deg: float = 0.0,
                blueprints: tuple[str, ...] = TRUCK_BLUEPRINTS) -> tuple[Any, tuple[float, float], str]:
    """A live search's hidden truck made visible (the live demo, 2026-12-08): a parked truck on the road at `xy`
    (mission frame), red where its blueprint takes a colour, its brake on, its physics off so nothing moves it.
    Returns (the actor, where it stands in the mission frame, its blueprint). It is for the camera: the drones still
    see the truck by the study's rule -- within sight_m of the hidden spot, on their polled positions -- not by
    looking. Tried at the spot and up to 6 m along the road either way (traffic standing there)."""
    import carla
    mx, my, _ = nav.to_map(xy[0], xy[1], 0.0)
    road_z = nav.town.ground_near(mx, my)
    library = world.get_blueprint_library()
    chosen = None
    for name in blueprints:
        found = library.filter(name)
        if found:
            chosen = found[0]
            break
    if chosen is None:
        raise RuntimeError(f"CarlaAir has none of the truck blueprints {list(blueprints)}")
    if chosen.has_attribute("color"):
        chosen.set_attribute("color", TRUCK_RED)
    chosen.set_attribute("role_name", "auv_truck")
    h = math.radians(heading_deg)
    for along in (0.0, 3.0, -3.0, 6.0, -6.0):
        loc = carla.Location(mx + along * math.cos(h), my + along * math.sin(h), road_z + 0.3)
        actor = world.try_spawn_actor(chosen, carla.Transform(loc, carla.Rotation(yaw=heading_deg)))
        if actor is not None:
            actor.set_simulate_physics(False)
            try:
                actor.apply_control(carla.VehicleControl(hand_brake=True, brake=1.0))
            except RuntimeError:
                pass
            px, py, _ = nav.to_mission(loc.x, loc.y, 0.0)
            return actor, (px, py), chosen.id
    raise RuntimeError(f"CARLA would not place the truck at {xy} or 6 m either way (traffic standing there?)")
