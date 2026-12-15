"""A ground vehicle in the team: a car on the town's roads, with its own navigator (2026-11-23).

    roads = RoadGraph.of(nav)
    car = CarAgent("Car1", world.clock, CarCore(mission, places, roads, depot), ask=ask)   # ask=None: the rule
    car.run(max_s)                                   # on its own thread, inside world.clock.participate()

WHY ITS OWN PARTS. The drone's agent loop, skills, guardian and the mock vehicle are written for aircraft and are
frozen. A car needs none of take-off, landing, altitude or battery, so it has its own small loop on the SAME mission
clock, the same team radio (statuses, routes' targets, words, Command's orders) and the same model, and the drones'
code is untouched. What it shares with the drones is the team: its status on the board (`kind: car`, never in the
air, so the drones' separation checks leave it out), its visits counted with the team's, the places it is driving to
shown to the drones as taken, and its words.

THE CAR, as the mock's drone: a point that drives the road network's shortest route (`roads.RoadGraph`) at a constant
speed, with no traffic, no turning time and no lane rules. It is parked while its navigator thinks. No battery:
the mission's battery is the drones'.

ITS NAVIGATOR. The model, as each drone's (`NavPolicy`): told everything as computed facts -- where it is, every
place's road route and time from here and between every two, the team's visits and who holds what, the teammates
and their words -- and it chooses: go_to a place, hold, return_home (its depot, on the road nearest the drones'
pads), and finish_mission once the patrol is over and it is back. A reply that cannot be used is told why and asked
once more; still unusable, the rule's choice is used and recorded. The RULE (the echo stand-in's answer, and the
fallback): the place the team has waited longest for that no teammate holds.
"""

from __future__ import annotations

import json
import math
import time
from typing import Any, Callable

from .nav_core import ARRIVED_M, TEAM_INBOX_N, TEAM_SAY_MAX, NavCore
from .nav_mission import NavMission, ordered
from .nav_policy import SAY, MEMORY_N, CORRECTIONS, digest, parse_reply, render, reply_for, reply_schema
from .places import Place
from .roads import NoRoadError, RoadGraph

__all__ = ["CarBody", "CarCore", "CarRule", "CarPolicy", "CarAgent", "CAR_TOOLS", "CAR_SPEEDS_MPS", "CAR_SYSTEM",
           "DEPOT", "car_context"]

CAR_TOOLS = ("go_to", "hold", "return_home", "finish_mission")
CAR_SPEEDS_MPS = (5.0, 8.0, 12.0)         # a town car: about 18, 29 and 43 km/h
CAR_QUOTE_MPS = 8.0                       # route times are quoted at this
DEPOT = "depot"
HOLD_MAX_S = 60.0
TICK_S = 0.5
PERIODIC_S = 10.0
CAR_FOLLOW_M = {"behind": 12.0, "ahead": 40.0}    # live command: how far behind it follows, how far ahead it cuts off
FOLLOW_REAIM_M = 8.0                             # a follow's drive is re-aimed only when its point has moved this far

CAR_SYSTEM = """You are the navigator of a CAR in a team with drones, patrolling a town. The car drives on the roads only;
the drones fly. The mission is the team's: every vehicle has a navigator like you, each choosing for its own vehicle.
Nobody gives you orders and you give none: you work it out between you.

You decide WHERE and HOW FAST. You never write a route: a planner that knows every road turns your choice into the
shortest road route. If a choice cannot be driven you are told why, and you choose again.

Answer with ONE JSON object and nothing else:
{"situation_assessment": "<one sentence>", "plan": ["<place>", ...], "selected_tool": "<one tool>",
 "parameters": {...}, "confidence": <0..1>, "reason_code": "<SHORT_CODE>",
 "say": [{"to": "team" or "<vehicle id>", "text": "<a short message>"}]}

Tools:
  go_to(target: a place id, speed_mps: one of speeds_allowed_mps)
  hold(duration_s: seconds, 1 to 60) -- wait where you are
  return_home(speed_mps) -- drive back to your depot
  finish_mission(report: words) -- only once "patrol_over" is true and you are at your depot

Rules:
- Choose only a tool listed under "tools_now" in your context.
- Do not measure distances from coordinates: "routes" gives the road route length and time to each place and to your
  depot from here ("from_here_to"), and between every two of them ("between"). Use those numbers.
- This is a PATROL: the places are visited again and again until the patrol's time is up. "patrol" counts the TEAM's
  visits to each place, how long ago the last was and by whom, which places a teammate is at or going to
  ("teammate_at_or_going") and which no teammate is ("no_teammate_at_or_going"). An arrival counts once.
- THE TEAM. "team" is what you know of each teammate: what it is ("kind"), where it is, what it is doing, where it is
  going, and how old that news is. The drones are faster across the town and must go home to charge; you are slower
  but never need to stop. Divide the work so the places are kept visited.
- TALK TO EACH OTHER. "say" sends a short message to the whole team or to one vehicle: to agree who covers what, to say
  what you will do. "messages" is what teammates have sent you. Leave "say" out when you have nothing to say.
- When the patrol's time is up: return_home, then finish_mission with a short report.
- Give a short reason_code, not an explanation.

Priorities: keep visiting the places, TOGETHER; drive back to your depot at the end."""


class CarBody:
    """Where the car is, on the mission clock: parked, or driving one route at a constant speed. Exact at any instant."""

    def __init__(self, clock: Any, xy: tuple[float, float]) -> None:
        self.clock = clock
        self._from = (float(xy[0]), float(xy[1]))
        self._path: list[tuple[float, float]] = []
        self._cum: list[float] = []
        self._t0 = 0.0
        self._speed = 0.0
        self.knots: list[tuple[float, float, float]] = [(clock.now(), self._from[0], self._from[1])]
        self.serial = 0                       # one per drive or hold; a drive's end is news once

    def where(self, t: float | None = None) -> tuple[float, float]:
        t = self.clock.now() if t is None else t
        if not self._path:
            return self._from
        s = min(self._cum[-1], max(0.0, (t - self._t0) * self._speed))
        for i in range(1, len(self._path)):
            if self._cum[i] >= s - 1e-9:
                a, b = self._path[i - 1], self._path[i]
                seg = self._cum[i] - self._cum[i - 1]
                f = 0.0 if seg <= 0 else (s - self._cum[i - 1]) / seg
                return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        return self._path[-1]

    def driving(self, t: float | None = None) -> bool:
        t = self.clock.now() if t is None else t
        return bool(self._path) and (t - self._t0) * self._speed < self._cum[-1] - 1e-9

    def ends_at(self) -> float:
        return self._t0 + (self._cum[-1] / self._speed if self._path and self._speed > 0 else 0.0)

    def drive(self, path: list[tuple[float, float]], speed: float) -> None:
        here, now = self.where(), self.clock.now()
        self._settle(now)
        pts = [here] + [p for p in path if math.dist(p, here) > 1e-6 or not path]
        self._path, self._cum = pts, [0.0]
        for a, b in zip(pts, pts[1:]):
            self._cum.append(self._cum[-1] + math.dist(a, b))
        self._t0, self._speed = now, float(speed)
        self.serial += 1
        for p, c in zip(pts[1:], self._cum[1:]):
            self.knots.append((now + c / self._speed, p[0], p[1]))

    def park(self) -> None:
        now = self.clock.now()
        self._settle(now)
        self.serial += 1

    def _settle(self, now: float) -> None:
        """Stop where it is now: a drive cut short keeps its path only up to now."""
        here = self.where(now)
        if self._path:
            self.knots = [k for k in self.knots if k[0] <= now + 1e-9]
            if math.dist(self.knots[-1][1:], here) > 1e-9:
                self.knots.append((now, here[0], here[1]))
        self._from, self._path, self._cum, self._speed = here, [], [], 0.0


class CarCore:
    """The car's book: the patrol's count, where it is going, the team. Shaped as the drone's (`NavCore`) where the
    team reads it: the same status on the board, the same visits."""

    team_visits = NavCore.team_visits         # the same accounting as the drones', over the same board
    claimed = NavCore.claimed
    elapsed = NavCore.elapsed
    patrol_left = NavCore.patrol_left
    say = NavCore.say

    def __init__(self, mission: NavMission, places: dict[str, Place], roads: RoadGraph, depot: tuple[float, float],
                 drone: str = "Car1") -> None:
        if mission.kind != "patrol":
            raise ValueError("a car's mission is a patrol")
        self.mission, self.places, self.roads, self.depot, self.id = mission, places, roads, depot, drone
        self.patrol = True
        self.tools = CAR_TOOLS
        self.started_at: float | None = None
        self.now = 0.0
        self.ended: str | None = None
        self.visits: dict[str, int] = {}
        self.last_visit: dict[str, float] = {}
        self.visited: list[str] = []
        self._at: str | None = None
        self.target: str | None = None
        self.going_home = False
        self.driving = False
        self.holding_until: float | None = None
        self.last: dict[str, Any] = {}
        self.flown: list[dict[str, Any]] = []
        self.team: Any = None
        self.heard: list[dict[str, Any]] = []
        self.orders: list[dict[str, Any]] = []
        self.said = 0
        self.think_s = 0.0
        self._pairs: dict[tuple[str, str], dict[str, Any]] = {}
        self._posted: tuple | None = None
        self.pursuit: Any = None                  # live command (2026-12-11, pursuit.py): the vehicles Command named
        self.following: dict[str, Any] | None = None
        self.new_order = False

    def join(self, link: Any) -> None:
        self.team = link

    def join_pursuit(self, pursuit: Any) -> None:
        self.pursuit = pursuit
        if "follow" not in self.tools:
            self.tools = self.tools + ("follow",)

    # ------------------------------------------------------------------ live command: follow

    def _follow_goal(self, f: dict[str, Any], xy: tuple[float, float]) -> tuple[float, float] | None:
        from .pursuit import follow_point
        state = self.pursuit.known(f["target"], self.now)
        if state is None:
            return None
        lead = math.hypot(state[1] - xy[0], state[2] - xy[1]) / f["speed_mps"]
        return follow_point(state, f["side"], CAR_FOLLOW_M[f["side"]], lead)

    def follow_tick(self, xy: tuple[float, float], body: Any) -> dict[str, Any] | None:
        """A follow under way: re-aimed every FOLLOW_STEP_S at the road nearest where the vehicle will be; None when
        it is over (max_s up, the vehicle no longer known) and the model is to be asked, told how it went."""
        from .pursuit import FOLLOW_STEP_S
        f, now = self.following, self.now
        if now >= f["until"] - 1e-9 or self.pursuit.known(f["target"], now) is None:
            over = now >= f["until"] - 1e-9
            self.following = None
            self.last = {"result": (f"followed {f['target']} for {round(now - f['since'])} s, as you chose" if over else
                                    f"{f['target']} is no longer known to the team (lost, or no longer pursued)"),
                         "target": f["target"], "drives": f["legs"]}
            return None
        if f["aimed"] is not None and now - f["aimed"] < FOLLOW_STEP_S - 1e-9:
            return {"kind": "carry_on", "reason": f"procedure: following {f['target']}"}
        return self._follow_step(xy, body)

    def _follow_step(self, xy: tuple[float, float], body: Any) -> dict[str, Any]:
        f = self.following
        f["aimed"] = self.now
        goal = self._follow_goal(f, xy)
        if goal is None:
            return {"kind": "carry_on", "reason": f"procedure: following {f['target']}: not known now"}
        if self.driving and f["aimed_at"] is not None and math.dist(goal, f["aimed_at"]) < FOLLOW_REAIM_M:
            return {"kind": "carry_on", "reason": f"procedure: following {f['target']}: on its way"}
        try:
            path, _ = self.roads.route(xy, goal)
        except NoRoadError:
            return {"kind": "carry_on", "reason": f"procedure: following {f['target']}: no road there now"}
        if len(path) < 2 and math.dist(xy, goal) <= ARRIVED_M:
            return {"kind": "carry_on", "reason": f"procedure: following {f['target']}: there"}
        body.drive(path, f["speed_mps"])
        f["aimed_at"], f["legs"] = goal, f["legs"] + 1
        self.target, self.going_home, self.driving, self._at, self.holding_until = None, False, True, None, None
        self.post(xy)
        return {"kind": "start", "skill": "DRIVE", "objective": f"follow {f['target']} ({f['side']})",
                "waypoints": [[round(p[0], 1), round(p[1], 1)] for p in path[::5] + path[-1:]]}

    # ------------------------------------------------------------------ the book

    def remaining(self) -> list[str]:
        if self.ended is not None:
            return []
        return list(self.mission.targets) if self.patrol_left() > 0 else []

    def _visit(self, name: str) -> None:
        if self._at == name:
            return
        self.visits[name] = self.visits.get(name, 0) + 1
        self.last_visit[name] = self.elapsed()
        self.visited.append(name)
        self._at = name

    def note(self, now: float, xy: tuple[float, float], driving: bool) -> None:
        """Brought up to `now`: what it has heard, and a drive that has just ended."""
        if self.started_at is None:
            self.started_at = now
        self.now = now
        if self.team is not None:
            self.heard = (self.heard + self.team.take())[-TEAM_INBOX_N:]
            for order in self.team.orders_due(now):
                self.orders.append({"heard_at": now, **order.as_json()})
                self.mission = ordered(self.mission, order)
                self.new_order = self.pursuit is not None and self.started_at is not None and now > self.started_at
        if self.driving and not driving:              # a drive has ended: where it was going, it is
            self.driving = False
            self.last = {"result": "arrived", "target": DEPOT if self.going_home else self.target}
            if not self.going_home:
                for name in self.mission.targets:
                    p = self.places[name]
                    if math.hypot(xy[0] - p.x, xy[1] - p.y) <= ARRIVED_M:
                        self._visit(name)
        if self.holding_until is not None and now >= self.holding_until - 1e-9:
            self.holding_until = None
            self.last = {"result": "held", "at_place": self._at}
        self.post(xy)

    def _doing(self) -> str:
        if self.following is not None:
            return f"following {self.following['target']} ({self.following['side']}) by road"
        if self.driving:
            return "driving home to its depot" if self.going_home else f"driving to {self.target}"
        if self.holding_until is not None:
            return f"waiting at {self._at}" if self._at else "waiting"
        if self.going_home:
            return "parked at its depot"
        return f"parked at {self._at}" if self._at else "parked"

    def post(self, xy: tuple[float, float]) -> None:
        if self.team is None:
            return
        key = (self._doing(), self.target, self._at, round(xy[0]), round(xy[1]), sum(self.visits.values()))
        if key == self._posted:
            return
        self._posted = key
        began = self.started_at or 0.0
        self.team.post({"at": self.now, "x": xy[0], "y": xy[1], "altitude_m": 0.0, "airborne": False,
                        "battery": 100.0, "kind": "car", "doing": self._doing(),
                        "target": self.target if self.driving and not self.going_home else None,
                        "at_place": None if self.driving else self._at, "flying": None,
                        "visits": {n: [self.visits[n], began + self.last_visit[n]] for n in self.visits}})

    # ------------------------------------------------------------------ the roads

    def _goal(self, target: str) -> tuple[float, float]:
        return self.depot if target == DEPOT else (self.places[target].x, self.places[target].y)

    def _route(self, a: str | tuple[float, float], b: str) -> dict[str, Any]:
        start = self._goal(a) if isinstance(a, str) else a
        try:
            _, metres = self.roads.route(start, self._goal(b))
        except NoRoadError as exc:
            return {"reachable": False, "why": str(exc)}
        return {"reachable": True, "route_m": round(metres, 1), "time_s": round(metres / CAR_QUOTE_MPS, 1)}

    def pursuit_routes(self, xy: tuple[float, float]) -> dict[str, dict[str, Any]]:
        """Live command (2026-12-11): the road route to each pursued vehicle, as a place's is shown -- to its road
        behind it and ahead of it, the two sides a follow drives to -- and, ahead, the seconds the vehicle needs to
        get there. Facts only."""
        from .pursuit import follow_point
        out: dict[str, dict[str, Any]] = {}
        if self.pursuit is None:
            return out
        for qid in sorted(self.pursuit.active()):
            state = self.pursuit.known(qid, self.now)
            if state is None:
                continue
            for side in ("behind", "ahead"):
                point = follow_point(state, side, CAR_FOLLOW_M[side], 0.0)
                try:
                    _, metres = self.roads.route(xy, point)
                    row: dict[str, Any] = {"reachable": True, "route_m": round(metres, 1),
                                           "time_s": round(metres / CAR_QUOTE_MPS, 1)}
                except NoRoadError as exc:
                    row = {"reachable": False, "why": str(exc)}
                if side == "ahead":
                    row["it_gets_there_s"] = round(CAR_FOLLOW_M[side] / state[4]) if state[4] > 0.5 else None
                out[f"follow {qid} {side}"] = row
        return out

    def options(self, xy: tuple[float, float]) -> dict[str, dict[str, Any]]:
        out = {}
        for target in self.remaining() + [DEPOT]:
            if math.dist(xy, self._goal(target)) <= ARRIVED_M:
                out[target] = {"reachable": True, "here": True, "route_m": 0.0, "time_s": 0.0}
            else:
                out[target] = self._route(xy, target)
        return out

    def between(self) -> dict[str, dict[str, Any]]:
        names = list(self.mission.targets) + [DEPOT]
        out = {}
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                if (a, b) not in self._pairs:
                    self._pairs[(a, b)] = self._route(a, b)
                out[f"{a} - {b}"] = self._pairs[(a, b)]
        return out

    # ------------------------------------------------------------------ the tools

    def available(self, xy: tuple[float, float]) -> list[str]:
        if self.patrol_left() <= 0 and math.dist(xy, self.depot) <= ARRIVED_M:
            return ["finish_mission"]
        if (self.pursuit is not None and self.orders and self.going_home and not self.driving
                and math.dist(xy, self.depot) <= ARRIVED_M):
            # Live command: Command's orders, not the patrol's clock, say when the work is done -- as for a drone on
            # its pad (nav_core.available). Without it Car1 held at its depot for 460 s after "return home" while
            # both drones had landed and ended their missions, and the take ran to its 900 s stop (pursuit-32,
            # 2026-12-14). Only once it has driven home (return_home), as a drone only once landed: a car that starts
            # at its depot is not done. Its model decides whether the work is done.
            return ["go_to", "hold", "return_home", "finish_mission"] + (
                ["follow"] if self.pursuit.active() else [])
        return ["go_to", "hold", "return_home"] + (["follow"] if self.pursuit is not None and self.pursuit.active()
                                                   else [])

    def check(self, tool: str | None, params: dict[str, Any], xy: tuple[float, float]) -> list[str]:
        if tool not in self.available(xy):
            return [f"{tool!r} cannot be used now: choose from {self.available(xy)}"]
        if tool == "follow":
            from .pursuit import CAR_SIDES, FOLLOW_MAX_S, FOLLOW_MIN_S
            allowed = {"target", "speed_mps", "side", "max_s"}
            problems = [f"follow has no parameter {k!r}" for k in params if k not in allowed]
            problems += [f"follow needs {k!r}" for k in sorted(allowed) if k not in params]
            if problems:
                return problems
            speed, max_s = params["speed_mps"], params["max_s"]
            if not isinstance(speed, (int, float)) or isinstance(speed, bool) or float(speed) not in CAR_SPEEDS_MPS:
                return [f"speed_mps must be one of {list(CAR_SPEEDS_MPS)}, got {speed!r}"]
            if params["side"] not in CAR_SIDES:
                return [f"side must be one of {list(CAR_SIDES)} for a car, got {params['side']!r}"]
            if not (isinstance(max_s, (int, float)) and not isinstance(max_s, bool) and FOLLOW_MIN_S <= max_s <= FOLLOW_MAX_S):
                return [f"max_s must be {FOLLOW_MIN_S:g} to {FOLLOW_MAX_S:g}, got {max_s!r}"]
            if self.pursuit.known(str(params["target"]), self.now) is None:
                return [f"{params['target']!r} is not a vehicle being pursued that the team knows the place of; "
                        f"pursued: {sorted(self.pursuit.active())}"]
            return []
        if tool == "finish_mission":
            ok = isinstance(params.get("report"), str) and params["report"].strip()
            return [] if ok else ["report must be words"]
        if tool == "hold":
            d = params.get("duration_s")
            ok = isinstance(d, (int, float)) and not isinstance(d, bool) and 1.0 <= d <= HOLD_MAX_S
            return [] if ok else [f"duration_s must be 1 to {HOLD_MAX_S:g}, got {d!r}"]
        speed = params.get("speed_mps")
        if not isinstance(speed, (int, float)) or isinstance(speed, bool) or float(speed) not in CAR_SPEEDS_MPS:
            return [f"speed_mps must be one of {list(CAR_SPEEDS_MPS)}, got {speed!r}"]
        target = DEPOT if tool == "return_home" else params.get("target")
        if tool == "go_to" and target not in self.places:
            return [f"target must be a place id, got {target!r}"]
        if math.dist(xy, self._goal(target)) <= ARRIVED_M:
            return [f"the car is already at {target}"]
        if not self._route(xy, target)["reachable"]:
            return [f"no road to {target}"]
        return []

    def execute(self, tool: str, params: dict[str, Any], xy: tuple[float, float], body: CarBody) -> dict[str, Any]:
        """The tool, done to the car; and the decision as the log has it. `check` first: this assumes it passed."""
        self.flown.append({"at": round(self.now, 3), "tool": tool, "parameters": dict(params)})
        if tool == "finish_mission":
            return {"kind": "finish", "objective": "finish", "reason": params["report"]}
        self.following = None                     # any other choice ends a follow
        if tool == "follow":
            self.following = {"target": str(params["target"]), "speed_mps": float(params["speed_mps"]),
                              "side": str(params["side"]), "since": self.now,
                              "until": self.now + float(params["max_s"]), "aimed": None, "aimed_at": None, "legs": 0}
            return self._follow_step(xy, body)
        if tool == "hold":
            self.holding_until = self.now + float(params["duration_s"])
            body.park()
            return {"kind": "start", "skill": "HOLD", "objective": "hold"}
        target = DEPOT if tool == "return_home" else params["target"]
        path, _ = self.roads.route(xy, self._goal(target))
        body.drive(path + [self._goal(target)], float(params["speed_mps"]))
        self.target, self.going_home, self.driving, self._at = (None if target == DEPOT else target,
                                                                 target == DEPOT, True, None)
        self.holding_until = None
        self.post(xy)
        track = (path + [self._goal(target)])[::5] + [self._goal(target)]      # the road route, about every 10 m
        return {"kind": "start", "skill": "DRIVE", "objective": f"reach {target}",
                "waypoints": [[round(p[0], 1), round(p[1], 1)] for p in track]}

    def report(self) -> str:
        seen = ", ".join(f"{n} x{self.visits.get(n, 0)}" for n in self.mission.targets)
        return f"patrolled {self.elapsed():.0f} s of {self.mission.patrol_s:g} by road: {seen}; back at the depot"

    def as_json(self) -> dict[str, Any]:
        return {"kind": "car", "visited": list(self.visited), "visits": {n: self.visits.get(n, 0) for n in self.mission.targets},
                "elapsed_s": round(self.elapsed(), 1), "flown": list(self.flown),
                **({"ended": self.ended} if self.ended else {}), "team": {"said": self.said, "heard": len(self.heard)}}


def car_system(core: "CarCore") -> str:
    """The car's instructions. Under live command (a pursuit joined, 2026-12-11) Command's orders are named, as in the
    drones' TEAM_COMMAND_SYSTEM, and `follow` is described; every other car is asked exactly as before."""
    if getattr(core, "pursuit", None) is None:
        return CAR_SYSTEM
    from .pursuit import CAR_PURSUIT_RULE
    system = CAR_SYSTEM.replace(
        'finish_mission(report: words) -- only once "patrol_over" is true and you are at your depot',
        'finish_mission(report: words) -- only at your depot: once "patrol_over" is true, or once Command\'s orders '
        "say the work is done").replace(
        "Nobody gives you orders and you give none: you work it out between you.",
        "COMMAND gives the team its objectives: what is wanted, never which vehicle does what. No vehicle gives another "
        "orders: you work it out between you.").replace(
        '"to": "team" or "<vehicle id>"', '"to": "team", "<vehicle id>" or "command"').replace(
        "  finish_mission(report: words)",
        "  follow(target: a pursued vehicle's id, speed_mps, side: \"behind\" or \"ahead\", max_s: 5 to 60)\n"
        "  finish_mission(report: words)")
    head, tail = system.split("\n\nPriorities:")
    return (head + """
- COMMAND. "orders" in your context are Command's, each with its age: what the team is to do now. An order stands
  until another changes it. Agree between you how to carry each out. Report to Command ("to": "command") what it
  should know; Command hears, it does not answer.""" + CAR_PURSUIT_RULE + "\n\nPriorities: do what Command's orders ask, "
            "TOGETHER; keep visiting the places when no order says otherwise; drive back to your depot at the end.")


class CarRule:
    """The car's rule: the place the team has waited longest for that no teammate holds; home when time is up."""

    def __init__(self, core: CarCore) -> None:
        self.core = core

    def choose(self, xy: tuple[float, float]) -> tuple[str, dict[str, Any]]:
        core = self.core
        tools = core.available(xy)
        if "finish_mission" in tools:
            return "finish_mission", {"report": core.report()}
        if core.patrol_left() <= 0:
            return "return_home", {"speed_mps": CAR_QUOTE_MPS}
        seen, taken, options = core.team_visits(), core.claimed(), core.options(xy)
        can = [t for t in core.remaining() if options[t].get("reachable") and not options[t].get("here")]
        if not can:
            return "hold", {"duration_s": 10.0}
        best = min(can, key=lambda t: (t in taken, -1.0 if seen[t]["last_at"] is None else seen[t]["last_at"],
                                       options[t]["time_s"], t))
        return "go_to", {"target": best, "speed_mps": CAR_QUOTE_MPS}


def car_context(core: CarCore, xy: tuple[float, float], events: list[str], memory: list[dict[str, Any]],
                started_at: float) -> dict[str, Any]:
    """What the car's model is told: its own state, every route computed, the team's book."""
    now, mission = core.now, core.mission
    seen, taken = core.team_visits(), core.claimed()
    places = {}
    for n in mission.targets:
        places[n] = {"your_visits": core.visits.get(n, 0),
                     "your_last_visit_s_ago": round(core.elapsed() - core.last_visit[n]) if n in core.last_visit else None,
                     "team_visits": seen[n]["visits"],
                     "since_last_visit_by_anyone_s": None if seen[n]["last_at"] is None else round(now - seen[n]["last_at"]),
                     "last_visited_by": seen[n]["last_by"], "teammate_at_or_going": taken.get(n)}
    context = {
        "mission": {"text": mission.text, "must_be_back_within_s": round(started_at + mission.deadline_s - now),
                    "elapsed_s": round(now - started_at)},
        "you": {"id": core.id, "kind": "car", "x": round(xy[0], 1), "y": round(xy[1], 1), "at_place": core._at,
                "depot": [round(v, 1) for v in core.depot]},
        "visited": list(core.visited[-MEMORY_N:]),
        "remaining": core.remaining(),
        "places": {t: core.places[t].as_json() for t in mission.targets},
        "routes": {"by": "road", "quoted_at_mps": CAR_QUOTE_MPS, "from_here_to": core.options(xy),
                   "between": core.between()},
        "speeds_allowed_mps": list(CAR_SPEEDS_MPS),
        "now": {"events": list(events), "last_choice": dict(core.last)},
        "memory": memory[-MEMORY_N:],
        "tools_now": core.available(xy),
        "patrol": {"patrol_time_left_s": round(core.patrol_left()), "at_place": core._at, "places": places,
                   "no_teammate_at_or_going": [n for n in mission.targets if n not in taken],
                   **({"patrol_over": True} if core.patrol_left() <= 0 else {})},
    }
    if core.team is not None:
        context["team"] = {mate: {
            "kind": s.get("kind", "drone"), "news_age_s": round(now - s["at"]), "doing": s.get("doing"),
            "flying_to": s.get("target"), "at_place": s.get("at_place"), "airborne": s.get("airborne"),
            "battery_percent": round(s["battery"], 1), "x": round(s["x"], 1), "y": round(s["y"], 1)}
            for mate, s in sorted(core.team.mates().items())}
        for mate in core.team.mates_of:
            context["team"].setdefault(mate, {"news_age_s": None, "doing": "nothing heard yet"})
        context["messages"] = [{"from": m["from"], "to": m["to"], "age_s": round(now - m["at"]), "text": m["text"]}
                               for m in core.heard]
        if core.orders:
            context["orders"] = [{"from": "Command", "age_s": round(now - o["heard_at"]), "text": o["text"]}
                                 for o in core.orders]
            last = core.orders[-1]                 # 2026-12-12 (pursuit-2): as for the drones (nav_policy)
            context["latest_order"] = {"from": "Command", "age_s": round(now - last["heard_at"]), "text": last["text"],
                                       "note": "Command's newest order. Where it differs from earlier orders or the "
                                               "mission's words, it is what holds now."}
    if getattr(core, "pursuit", None) is not None:   # live command: the vehicles Command named (2026-12-11)
        view = core.pursuit.view(core.id, xy, now, CAR_SPEEDS_MPS)
        if view is not None:
            context["pursuit"] = view
            rows = core.pursuit_routes(xy)
            if rows:
                context["routes"]["to_pursued_vehicles"] = rows
        if core.following is not None:
            f = core.following
            context["you"]["following"] = {"target": f["target"], "side": f["side"],
                                           "for_s_more": round(f["until"] - now)}
    return context


class CarPolicy:
    """The car's model navigator: asked, corrected once, the rule's choice when it cannot be used. As `NavPolicy`."""

    def __init__(self, core: CarCore, rule: CarRule, ask: Callable[[dict[str, Any]], str] | None,
                 clock: Callable[[], float] = time.perf_counter, sink: Any = None, think_s: float = 0.0) -> None:
        self.core, self.rule, self.ask, self._clock, self.sink = core, rule, ask, clock, sink
        self.think_s = float(think_s)
        core.think_s = self.think_s
        self.wait: Callable[[float], None] | None = None
        self.log: list[dict[str, Any]] = []
        self.memory: list[dict[str, Any]] = []
        self._started_at: float | None = None

    def decide(self, xy: tuple[float, float], events: list[str], body: CarBody) -> dict[str, Any]:
        core, now = self.core, self.core.now
        if self._started_at is None:
            self._started_at = now
        ask_now = False                                   # live command: asked even while driving
        if core.new_order:                                # an order is put to the model at once
            core.new_order = False
            core.following, core.holding_until, ask_now = None, None, True
            core.last = {"result": "Command has given a new order (see \"orders\"): choose what to do now"}
        elif core.following is not None:                  # a follow under way: the model's choice, carried out
            decision = core.follow_tick(xy, body)
            if decision is not None:
                self._record(now, "procedural", events, decision)
                return decision
            ask_now = True                                # the follow is over: asked, though its last drive goes on
        if not ask_now and (core.driving or core.holding_until is not None):
            decision = {"kind": "carry_on", "reason": "procedure: driving" if core.driving else "procedure: waiting"}
            self._record(now, "procedural", events, decision)
            return decision
        rule_choice = self.rule.choose(xy)
        if self.ask is None:                              # the rule navigator itself
            decision = core.execute(*rule_choice, xy, body)
            self._record(now, "rule", events, decision, tool=rule_choice[0], params=rule_choice[1])
            return decision
        context = car_context(core, xy, events, self.memory, self._started_at)
        messages = render(context, car_system(core))
        replies, latencies, problems, tool, params, parsed, thought = [], [], [], None, {}, {}, 0.0
        for attempt in range(CORRECTIONS + 1):
            request = {"messages": messages, "schema": reply_schema(core.tools, True),
                       "meta": {"rule_reply": reply_for(*rule_choice), "drone": core.id}}
            started = self._clock()
            try:
                if self.think_s > 0:
                    if self.wait is None:
                        raise RuntimeError("thinking time needs the runner's wait")
                    from .nav_policy import _Background
                    job = _Background(self.ask, request)
                    self.wait(self.think_s)
                    thought += self.think_s
                    raw = job.result()
                else:
                    raw = self.ask(request)
            except Exception as exc:
                latencies.append(round(self._clock() - started, 3))
                problems = [f"no reply: {exc!r}"]
                break
            latencies.append(round(self._clock() - started, 3))
            replies.append(raw)
            if thought:                                   # time has passed: where it is now, what it has heard
                xy = body.where()
                core.note(body.clock.now(), xy, body.driving())
            tool, params, problems = parse_reply(raw, core.tools, True)
            if not problems:
                problems = core.check(tool, params, xy)
            if not problems:
                parsed = json.loads(raw)
                break
            if attempt < CORRECTIONS:
                messages = messages + [{"role": "assistant", "content": str(raw)},
                                       {"role": "user", "content": "That answer cannot be used: " + "; ".join(problems)
                                        + ". Answer again with one JSON object, choosing from \"tools_now\"."}]
        if problems:
            rule_choice = self.rule.choose(xy)
            tool, params = rule_choice
            decision = core.execute(tool, params, xy, body)
            self._record(now, "fallback", events, decision, context, messages, replies, latencies, tool, params,
                         rule_choice, problems, thought=thought)
            return decision
        decision = core.execute(tool, params, xy, body)
        unsent = core.say(parsed.get(SAY), core.now)
        self._record(now, "llm" if len(replies) == 1 else "corrected", events, decision, context, messages, replies,
                     latencies, tool, params, rule_choice, [], thought=thought, parsed=parsed)
        self.log[-1].update(said=list(parsed.get(SAY) or [])[:TEAM_SAY_MAX], unsent=unsent)
        self.memory.append({"elapsed_s": round(core.now - self._started_at), "tool": tool, "parameters": params,
                            "plan": parsed.get("plan", []), "reason_code": parsed.get("reason_code", "")})
        return decision

    def _record(self, now: float, kind: str, events: list[str], decision: dict[str, Any], context: Any = None,
                messages: Any = None, replies: Any = None, latencies: Any = None, tool: Any = None, params: Any = None,
                rule_choice: Any = None, problems: Any = None, thought: float = 0.0, parsed: Any = None) -> None:
        entry: dict[str, Any] = {"at": round(now, 3), "kind": kind, "events": list(events), "decision": decision,
                                 "battery": 100.0}
        if tool is not None:
            entry.update(tool=tool, parameters=params or {})
        if context is not None:
            entry.update(context=context, prompt_digest=digest(messages or []), replies=replies or [],
                         latency_s=latencies or [], problems=problems or [], asked_while="parked",
                         rule={"tool": rule_choice[0], "parameters": rule_choice[1]} if rule_choice else None,
                         agreed=rule_choice is not None and (tool, params) == tuple(rule_choice))
            if self.think_s > 0:
                entry.update(thought_s=round(thought, 3), decided_at=round(now + thought, 3))
            if parsed:
                entry.update(reason_code=parsed.get("reason_code"), plan=parsed.get("plan"))
        self.log.append(entry)
        if self.sink is not None:
            self.sink(entry)

    def as_json(self) -> dict[str, Any]:
        kinds: dict[str, int] = {}
        for e in self.log:
            kinds[e["kind"]] = kinds.get(e["kind"], 0) + 1
        asked = [s for e in self.log for s in e.get("latency_s", [])]
        return {"decisions": kinds, "agreed": sum(1 for e in self.log if e.get("agreed")), "asks": len(asked),
                "latency_s": {"total": round(sum(asked), 3), "max": max(asked, default=0.0)}, "log": self.log}


class CarAgent:
    """The car's loop on the mission clock: every tick it looks where it is and what it has heard, and its navigator
    is asked when something has happened (its drive or wait ended, the start) or every PERIODIC_S."""

    def __init__(self, name: str, clock: Any, core: CarCore, policy: CarPolicy, body: CarBody) -> None:
        self.name, self.clock, self.core, self.policy, self.body = name, clock, core, policy, body
        self.finished = False
        self._serial = body.serial

    def wait(self, seconds: float) -> None:
        """While its navigator thinks: time passes for the car, a tick at a time, its status kept on the board."""
        end = self.clock.now() + seconds
        while self.clock.now() < end - 1e-6:
            self.clock.sleep_after_others(min(TICK_S, end - self.clock.now()))
            self.core.now = self.clock.now()
            self.core.post(self.body.where())

    def run(self, max_s: float) -> None:
        start = self.clock.now()
        self.policy.wait = self.wait
        events, last_decision = ["task_assigned"], start
        while not self.finished and self.clock.now() - start < max_s:
            now = self.clock.now()
            xy, driving = self.body.where(now), self.body.driving(now)
            was_busy = self.core.driving or self.core.holding_until is not None
            self.core.note(now, xy, driving)
            why = getattr(self.body, "stopped_why", lambda: None)()
            if why and self.core.last.get("result") == "arrived":    # BACK_MAX (2026-12-14): it did not get there
                self.core.last = {"result": f"did not arrive: {why}", "target": self.core.last.get("target"),
                                  "at": [round(xy[0], 1), round(xy[1], 1)]}
            if was_busy and not (self.core.driving or self.core.holding_until is not None):
                events.append("skill_succeeded")
            if self.core.new_order:                       # live command: an order is put to the model at once
                events.append("order")
            if self.core.following is not None and not events:
                from .pursuit import FOLLOW_STEP_S
                if now - last_decision >= FOLLOW_STEP_S - 1e-9:
                    events.append("follow_step")         # a follow re-aimed: the model's choice, carried out
            if not events and now - last_decision >= PERIODIC_S - 1e-9:
                events.append("periodic")
            if events:
                decision = self.policy.decide(xy, events, self.body)
                last_decision, events = self.clock.now(), []
                if decision["kind"] == "finish":
                    self.finished = True
                    break
            self.clock.sleep_after_others(TICK_S)
