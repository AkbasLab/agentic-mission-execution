"""Live command: the user picks a vehicle in the town and gives the team orders while it flies (2026-12-11).

    pursuit = Pursuit(clock.now)
    inbox = CommandInbox(COMMAND_FILE, since=time.time())
    for entry in inbox.poll():                      # what the user did in the top view since the last look
        apply_command(entry, pursuit, radio, now)   # an order to the team, a vehicle to pursue, the camera
    pursuit.observe(now, {"Drone1": (x, y, z), "Car1": (x, y, 0.0)})

Aditya, 2026-12-10: "after our selection [of] any car the team navigates and follows them both on ground and air";
"the drones can fly from opposite directions showing a show of force or anything i choose ... as a prompt for the
agents, and this should be in real time. I choose any car or truck or anything and they should follow it and
locate it and keep the camera view on it."

WHAT THE TEAM KNOWS of a pursued vehicle (a QUARRY), and nothing more:
    its description, as CARLA names it (make, model, colour) and its id here (T1, T2, ...);
    EYES ON: while any teammate is within SIGHT_M of it, across, at any height, the whole team has its position,
        heading and speed, every step -- the study's own detection rule (search.py), on the polled positions;
    LOST: otherwise only a TRAFFIC CAMERA's report of where it was, made every REPORT_S, with its age. Where it
        has gone since is for the team to work out.

WHAT THE MODEL DECIDES: everything. Who goes after which vehicle, from which side, how near, at what height and
speed; whether to cut it off or follow behind; when to break off to charge. An order from Command is WORDS, given
to every agent as it is written (team.py's orders, S2b): "show of force from opposite directions" is carried out
the way the team agrees to, never by code written for it.

FOLLOW, the one new action: `follow(target, speed_mps, side, distance_m, max_s)`. The vehicle keeps to a point
`distance_m` from the quarry on its `side` (behind, ahead, left, right, or over it for a drone), re-aimed every
FOLLOW_STEP_S at where the quarry will be when it gets there, until `max_s` has passed, the quarry is lost, or
Command gives a new order -- then its model is asked again. It is what the model chose, carried out between its
answers: an answer takes 4-15 s, and a car at 30 km/h moves 30-120 m in that time.

THE CAMERA: Command may lock the simulator's view on a quarry (`camera`): the window looks at it from behind and
above, so a recording always shows it. Done by the flight (`QuarryFeed`), which owns a CARLA connection anyway.

Everything the user did is in the record, with when: every order, every pick, every camera change.
"""

from __future__ import annotations

import json
import math
import re
import os
import threading
import time
from dataclasses import dataclass, field
from typing import Any, Callable

__all__ = ["Pursuit", "Quarry", "CommandInbox", "QuarryFeed", "ScriptedQuarry", "apply_command", "describe",
           "follow_point", "write_command", "SIGHT_M", "REPORT_S", "SIDES", "FOLLOW_STEP_S", "FOLLOW_MIN_M",
           "FOLLOW_MAX_M", "FOLLOW_MIN_S", "FOLLOW_MAX_S", "COMMAND_FILE", "PURSUIT_FILE", "PURSUIT_RULE",
           "CAR_PURSUIT_RULE", "project", "catch_s", "reach", "pursuit_system", "PROJECT_MAX_S", "AHEAD_M"]

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMMAND_FILE = os.path.join(REPO, "runs", "live", "command.jsonl")     # the top view writes, the flight reads
PURSUIT_FILE = os.path.join(REPO, "runs", "live", "pursuit.json")      # the flight writes, the top view reads

SIGHT_M = 60.0                  # eyes on: a teammate within this of the quarry, across, at any height. 20 m (the
                                # search's rule) until 2026-12-11: from 28 m up a drone sees far more (Aditya's choice,
                                # after the first live take, where the drones seldom got eyes on the car)
PROJECT_MAX_S = 30.0            # a lost quarry carried on along its heading for at most this long, in "now_if_straight_on"
AHEAD_M = 100.0                 # the point ahead of a quarry whose times are given ("ahead_100m")
REPORT_S = 15.0                 # a lost quarry: a traffic camera's report of where it is, this often
SIDES = ("behind", "ahead", "left", "right", "over")
CAR_SIDES = ("behind", "ahead")  # a car keeps to the road: it follows, or drives ahead to cut the quarry off
FOLLOW_STEP_S = 4.0             # a follow is re-aimed this often
FOLLOW_LEAD_MAX_S = 12.0        # aimed at where the quarry will be on arrival, looking no further ahead than this
FOLLOW_MIN_M, FOLLOW_MAX_M = 8.0, 40.0
FOLLOW_MIN_S, FOLLOW_MAX_S = 5.0, 60.0
FEED_HZ = 5.0                   # the quarries' positions read from CARLA this often
CAMERA_BACK_M, CAMERA_PITCH_DEG = 30.0, -55.0
CAMERA_OVER_CEILING_M = 15.0    # the simulator's view: this far over the drones' ceiling (2026-12-13). The free camera
#                                 is a body the drones collide with: at 9 m over the quarry, in town02-pursuit-6 it
#                                 was left where the pursuit ended and Drone2 climbed into it, pinned there 425 s


CAMERA_VIEW_CEILING_M = 40.0    # the view is set over a ceiling of at most this (2026-12-15): v31 raised the drones'
#                                 ceiling to 120 m and the view went with it, 160 m over the pads, too far to see the
#                                 team; the user asked for the view as it was. Drones may now fly above it.


def camera_height(nav: Any, x: float, y: float) -> float:
    """The map height for the simulator's view over (x, y) (mission frame): over the drones' usual heights."""
    return nav.to_map(x, y, min(nav.cfg.ceiling_altitude_m, CAMERA_VIEW_CEILING_M) + CAMERA_OVER_CEILING_M)[2]


def park_camera(world: Any, nav: Any, at: tuple[float, float]) -> None:
    """The simulator's view over `at` (mission frame), looking down, out of every drone's way (2026-12-13: in each
    Town02 take Drone2 touched the free camera where the town starts it, 25 s after take-off)."""
    import carla
    x, y, _ = nav.to_map(at[0], at[1], 0.0)
    world.get_spectator().set_transform(carla.Transform(carla.Location(x, y, camera_height(nav, *at) + 25.0),
                                                        carla.Rotation(pitch=-89.0)))

PURSUIT_RULE = """

PURSUIT. Command may name vehicles in the town for the team to pursue: each is in "pursuit" in your context, with
its id (T1, T2, ...) and what it looks like. While any of you is within sight of one (see "sight_m"), the whole team
has its position, heading and speed ("eyes_on_by" names who sees it). Otherwise "pursuit" gives a traffic
camera's last report of where it was, its heading and speed then, and how long ago; "now_if_straight_on" is where it
would be now had it kept straight on (it may have turned). "reach" gives, at each speed you may fly, how long you
need to catch it, and to get ahead of it, beside how long it needs to get there: a car is fast, and from behind
you catch it only if you are faster. "routes" also has "to_pursued_vehicles": the planned route from you to where
each vehicle is now and to the road ahead of it, at each speed, as for a place, with the [x, y] to go_to.
The tool follow is listed with your tools: follow(target: a vehicle's id, speed_mps, side: "behind", "ahead", "left", "right" or
"over", distance_m: 8 to 40, max_s: 5 to 60, altitude_m: optional). It keeps you at distance_m from the vehicle on
that side of it, re-aimed every few seconds, until max_s passes, the vehicle is lost, or Command gives a new order;
then you are asked again. follow works from any distance: from afar it flies toward where the vehicle will be
when you get there, and keeps re-aiming as it moves. go_to flies to a fixed point: by the time you get there, a
moving vehicle has gone on. How the team covers a vehicle -- who follows, who goes ahead, from which sides, how
high -- is for you to agree between you."""

CAR_PURSUIT_RULE = """
- PURSUIT. Command may name vehicles in the town for the team to pursue: each is in "pursuit", with its id (T1, ...)
  and what it looks like. While any teammate is within sight of one (see "sight_m"), the team has its position,
  heading and speed ("eyes_on_by"); otherwise a traffic camera's last report of where it was, its heading and speed
  then, and how long ago. "routes" has "to_pursued_vehicles": the road route to each vehicle's road behind it and
  ahead of it, the two sides a follow drives to, with the seconds the vehicle needs to get to the point ahead.
  One more tool: follow(target: a vehicle's id, speed_mps, side: "behind" or "ahead", max_s: 5 to 60). It drives the
  roads after the vehicle ("behind") or to the road ahead of it ("ahead", to cut it off), re-aimed every few seconds,
  until max_s passes, the vehicle is lost, or Command gives a new order; then you are asked again."""


COLOURS = {"red": (200, 30, 30), "dark red": (110, 20, 20), "orange": (230, 120, 30), "yellow": (230, 210, 40),
           "green": (40, 150, 60), "dark green": (20, 70, 30), "blue": (40, 70, 200), "dark blue": (20, 30, 90),
           "light blue": (120, 170, 230), "purple": (110, 50, 150), "pink": (230, 130, 170), "brown": (110, 70, 40),
           "beige": (210, 190, 150), "white": (240, 240, 240), "silver": (180, 180, 185), "grey": (120, 120, 125),
           "black": (25, 25, 25)}


def describe(type_id: str, attributes: dict[str, Any] | None = None) -> str:
    """What a vehicle looks like, in words, from CARLA's blueprint id and its colour attribute:
    ("vehicle.audi.tt", {"color": "17,37,103"}) -> "dark blue Audi Tt"."""
    parts = type_id.split(".")
    make = parts[1] if len(parts) > 1 else type_id
    model = " ".join(parts[2:]) if len(parts) > 2 else ""
    name = " ".join(w.capitalize() for w in f"{make} {model}".replace("_", " ").split())
    rgb = (attributes or {}).get("color")
    colour = ""
    if isinstance(rgb, str):
        try:
            r, g, b = (int(v) for v in rgb.split(","))
            colour = min(COLOURS, key=lambda c: sum((a - b) ** 2 for a, b in zip(COLOURS[c], (r, g, b))))
        except ValueError:
            colour = ""
    kind = "walker" if type_id.startswith("walker.") else ""
    return " ".join(w for w in (colour, name if kind != "walker" else "person on foot") if w)


@dataclass
class Quarry:
    """One vehicle the team is pursuing."""
    id: str                                    # T1, T2, ...: what the team calls it
    actor: int                                 # CARLA's actor id
    description: str
    picked_at: float                           # mission clock
    samples: list[tuple[float, float, float, float, float]] = field(default_factory=list)   # (t, x, y, yaw, speed)
    eyes_on: set[str] = field(default_factory=set)
    first_seen: dict[str, Any] | None = None   # {"at", "by"}: the first time anyone had eyes on it
    eyes_on_s: float = 0.0                     # how long, in all, someone had eyes on it
    seen_by_s: dict[str, float] = field(default_factory=dict)   # each teammate's share of it
    report: dict[str, Any] | None = None       # the traffic camera's latest: {"at", "x", "y"}
    reports: int = 0
    gone: bool = False                         # left the town (destroyed): nothing more to know
    dropped_at: float | None = None

    def latest(self) -> tuple[float, float, float, float, float] | None:
        return self.samples[-1] if self.samples else None


def follow_point(state: tuple[float, float, float, float, float], side: str, distance_m: float,
                 lead_s: float = 0.0) -> tuple[float, float]:
    """Where to be, to keep `distance_m` from a quarry on its `side`: from its latest (t, x, y, yaw_deg, speed),
    carried on `lead_s` along its heading at its speed (where it will be on arrival). "over": the point itself."""
    _, x, y, yaw, speed = state
    h = math.radians(yaw)
    ahead = min(max(lead_s, 0.0), FOLLOW_LEAD_MAX_S) * speed
    x, y = x + ahead * math.cos(h), y + ahead * math.sin(h)
    if side == "over":
        return (x, y)
    along, across = {"behind": (-1.0, 0.0), "ahead": (1.0, 0.0), "left": (0.0, 1.0), "right": (0.0, -1.0)}[side]
    # Left is the quarry's own left: a quarter turn anticlockwise from its heading, in the mission frame.
    return (x + distance_m * (along * math.cos(h) - across * math.sin(h)),
            y + distance_m * (along * math.sin(h) + across * math.cos(h)))


FOLLOWING_WORDS = re.compile(r"following (T\d+) \((behind|ahead|left|right|over)\b")


def side_of(x: float, y: float, yaw_deg: float, px: float, py: float) -> str:
    """Which side of a vehicle at (x, y) heading `yaw_deg` the point (px, py) is on: the side `follow_point` names
    (left: a quarter turn anticlockwise from its heading), by the larger of along and across."""
    h = math.radians(yaw_deg)
    dx, dy = px - x, py - y
    along, across = dx * math.cos(h) + dy * math.sin(h), -dx * math.sin(h) + dy * math.cos(h)
    if abs(along) >= abs(across):
        return "ahead" if along > 0 else "behind"
    return "left" if across > 0 else "right"


def teammates_with(qid: str, x: float, y: float, yaw_deg: float, mates: dict) -> dict:
    """Pursuit-19 (2026-12-14): for a pursued vehicle seen at (x, y, yaw), each teammate's follow of it (its own
    words on the board, "following T1 (right, 20 m)") and the side of it the teammate is on now, with how far.
    Facts for the model, which chooses its own side."""
    out = {}
    for mate, s in sorted(mates.items()):
        if s.get("x") is None or s.get("y") is None:
            continue
        m = FOLLOWING_WORDS.search(str(s.get("doing") or ""))
        following = m.group(2) if m and m.group(1) == qid else None
        d = math.hypot(s["x"] - x, s["y"] - y)
        out[mate] = {"following_on_its": following,
                     "now_on_its": side_of(x, y, yaw_deg, s["x"], s["y"]) if d > 2.0 else "over it",
                     "distance_m": round(d, 1)}
    return out


def project(x: float, y: float, yaw_deg: float, speed: float, age_s: float) -> tuple[float, float]:
    """Where a vehicle seen at (x, y) would be `age_s` later, had it kept straight on at that speed (at most
    PROJECT_MAX_S on: a car turns at junctions)."""
    d = speed * min(max(age_s, 0.0), PROJECT_MAX_S)
    h = math.radians(yaw_deg)
    return x + d * math.cos(h), y + d * math.sin(h)


def catch_s(me: tuple[float, float], at: tuple[float, float], yaw_deg: float, speed: float,
            my_speed: float) -> float | None:
    """The soonest a pursuer at `me` flying straight at `my_speed` meets a vehicle at `at` going straight on at
    `speed` (None: never -- it outruns you)."""
    h = math.radians(yaw_deg)
    vx, vy = speed * math.cos(h), speed * math.sin(h)
    dx, dy = at[0] - me[0], at[1] - me[1]
    a, b, c = vx * vx + vy * vy - my_speed * my_speed, 2.0 * (dx * vx + dy * vy), dx * dx + dy * dy
    if c == 0.0:
        return 0.0
    if abs(a) < 1e-9:
        return -c / b if b < 0 else None
    disc = b * b - 4 * a * c
    if disc < 0:
        return None
    roots = [t for t in ((-b - math.sqrt(disc)) / (2 * a), (-b + math.sqrt(disc)) / (2 * a)) if t > 0]
    return min(roots) if roots else None


def reach(me: tuple[float, float], at: tuple[float, float], yaw_deg: float, speed: float,
          speeds: Any) -> dict[str, Any]:
    """At each speed: the seconds to catch the vehicle, and to a point AHEAD_M ahead of it, beside the seconds it
    needs to get there itself (null when stopped)."""
    h = math.radians(yaw_deg)
    ax, ay = at[0] + AHEAD_M * math.cos(h), at[1] + AHEAD_M * math.sin(h)
    ahead = math.hypot(ax - me[0], ay - me[1])
    out: dict[str, Any] = {}
    for s in speeds:
        t = catch_s(me, at, yaw_deg, speed, float(s))
        out[f"{float(s):g}_mps"] = {"catch_s": None if t is None else round(t),
                                    "ahead_100m_s": round(ahead / float(s))}
    out["it_reaches_ahead_100m_s"] = round(AHEAD_M / speed) if speed > 0.5 else None
    return out


def pursuit_system(system: str) -> str:
    """A drone's instructions with follow listed among its tools, and the pursuit's rule at the end."""
    from .nav_core import PARAMS
    line = "  follow(" + ", ".join(f"{k}: {v}" for k, v in PARAMS["follow"].items()) + ")"
    head, sep, rest = system.partition("Tools:\n")
    if sep and "\n\n" in rest:
        tools, tail = rest.split("\n\n", 1)
        system = head + sep + tools + "\n" + line + "\n\n" + tail
    return system + PURSUIT_RULE


class Pursuit:
    """The quarries, what the team sees of them, and what Command did. Thread-safe: the flight's command loop
    writes, every agent reads."""

    def __init__(self, now: Callable[[], float], sight_m: float = SIGHT_M, report_s: float = REPORT_S) -> None:
        self.now, self.sight_m, self.report_s = now, float(sight_m), float(report_s)
        self.lock = threading.RLock()
        self.quarries: dict[str, Quarry] = {}
        self.camera: str | None = None          # the quarry the simulator's view is locked on
        self.events: list[dict[str, Any]] = []  # what Command did, and what happened: picks, sightings, losses
        self.t0: float | None = None            # the team's start
        self._last_observe: float | None = None
        self.serial = 0                         # one more on each pick or drop: an agent's book notices

    # ------------------------------------------------------------ Command's side

    def pick(self, actor: int, description: str) -> str:
        """A vehicle to pursue: its id for the team (T1, ...); the same id again for the same vehicle."""
        with self.lock:
            for q in self.quarries.values():
                if q.actor == actor and q.dropped_at is None:
                    return q.id
            qid = f"T{len(self.quarries) + 1}"
            self.quarries[qid] = Quarry(qid, int(actor), description, self.now())
            self.serial += 1
            self._event("picked", qid, description=description, actor=int(actor))
            return qid

    def drop(self, qid: str) -> bool:
        with self.lock:
            q = self.quarries.get(qid)
            if q is None or q.dropped_at is not None:
                return False
            q.dropped_at = self.now()
            self.serial += 1
            if self.camera == qid:
                self.camera = None
            self._event("dropped", qid)
            return True

    def lock_camera(self, qid: str | None) -> bool:
        with self.lock:
            if qid is not None and qid not in self.active():
                return False
            self.camera = qid
            self._event("camera", qid)
            return True

    def by_actor(self, actor: int) -> str | None:
        with self.lock:
            return next((q.id for q in self.quarries.values() if q.actor == actor and q.dropped_at is None), None)

    # ------------------------------------------------------------ the world's side

    def active(self) -> dict[str, Quarry]:
        with self.lock:
            return {k: q for k, q in self.quarries.items() if q.dropped_at is None and not q.gone}

    def update(self, qid: str, t: float, x: float, y: float, yaw_deg: float, speed: float) -> None:
        with self.lock:
            q = self.quarries.get(qid)
            if q is not None:
                q.samples.append((float(t), float(x), float(y), float(yaw_deg), float(speed)))
                if len(q.samples) > 600:        # the last two minutes at FEED_HZ: the record keeps a thinned track
                    q.samples = q.samples[::2]

    def gone(self, qid: str) -> None:
        with self.lock:
            q = self.quarries.get(qid)
            if q is not None and not q.gone:
                q.gone = True
                if self.camera == qid:
                    self.camera = None
                self._event("left the town", qid)

    def observe(self, now: float, positions: dict[str, tuple[float, float, float]]) -> None:
        """Who has eyes on what now, from every teammate's position; the time each was seen counted; and a lost
        quarry's traffic camera report, when one is due."""
        with self.lock:
            dt = 0.0 if self._last_observe is None else max(0.0, now - self._last_observe)
            self._last_observe = now
            for q in self.active().values():
                last = q.latest()
                if last is None:
                    continue
                _, x, y, yaw, speed = last
                seeing = {v for v, p in positions.items() if math.hypot(p[0] - x, p[1] - y) <= self.sight_m}
                if seeing and q.first_seen is None:
                    q.first_seen = {"at": self._since(now), "by": sorted(seeing)}
                    self._event("first seen", q.id, by=sorted(seeing))
                if seeing and not q.eyes_on:
                    self._event("eyes on", q.id, by=sorted(seeing))
                if q.eyes_on and not seeing:
                    self._event("lost", q.id)
                    # Where the team last saw it stands for a report until the camera's next one, REPORT_S on.
                    q.report = {"at": now, "x": x, "y": y, "yaw": yaw, "speed": speed, "by": sorted(q.eyes_on)}
                if q.eyes_on and seeing:
                    q.eyes_on_s += dt
                    for v in q.eyes_on & seeing:
                        q.seen_by_s[v] = q.seen_by_s.get(v, 0.0) + dt
                q.eyes_on = seeing
                if not seeing and (q.report is None or now - q.report["at"] >= self.report_s - 1e-9):
                    q.report = {"at": now, "x": x, "y": y, "yaw": yaw, "speed": speed, "by": None}
                    q.reports += 1

    # ------------------------------------------------------------ what an agent is told

    def known(self, qid: str, now: float) -> tuple[float, float, float, float, float] | None:
        """The quarry as the team knows it now: its live state with eyes on it; else the camera's last report, as a
        state with no motion and its time; None if nothing is known."""
        with self.lock:
            q = self.active().get(qid)
            if q is None:
                return None
            if q.eyes_on and q.latest() is not None:
                return q.latest()
            if q.report is not None:
                r = q.report
                x, y = project(r["x"], r["y"], r.get("yaw", 0.0), r.get("speed", 0.0), now - r["at"])
                return (now, x, y, r.get("yaw", 0.0), r.get("speed", 0.0))
            return None

    def view(self, me: str, xy: tuple[float, float], now: float,
             speeds: tuple[float, ...] | list[float] = ()) -> dict[str, Any] | None:
        """The "pursuit" an agent's model is given; None when nothing is being pursued. With `speeds`, each vehicle
        also has how long it takes you, at each, to catch it and to be ahead of it (`reach`)."""
        with self.lock:
            rows = {}
            for q in self.active().values():
                row: dict[str, Any] = {"looks_like": q.description}
                last = q.latest()
                if q.eyes_on and last is not None:
                    t, x, y, yaw, speed = last
                    row.update(eyes_on_by=sorted(q.eyes_on), x=round(x, 1), y=round(y, 1),
                               heading_deg=round(yaw % 360.0), speed_mps=round(speed, 1),
                               distance_from_you_m=round(math.hypot(x - xy[0], y - xy[1]), 1),
                               you_see_it=me in q.eyes_on)
                    if speeds:
                        row["reach"] = reach(xy, (x, y), yaw, speed, speeds)
                elif q.report is not None:
                    r = q.report
                    yaw, speed, age = r.get("yaw", 0.0), r.get("speed", 0.0), now - r["at"]
                    px, py = project(r["x"], r["y"], yaw, speed, age)
                    row.update(eyes_on_by=[], last_report={
                        "from": "traffic camera" if not r.get("by") else
                                f"the team: last seen by {', '.join(r['by'])}",
                        "x": round(r["x"], 1), "y": round(r["y"], 1),
                        "heading_deg": round(yaw % 360.0), "speed_mps": round(speed, 1),
                        "age_s": round(age),
                        "distance_from_you_m": round(math.hypot(r["x"] - xy[0], r["y"] - xy[1]), 1)},
                        now_if_straight_on={"x": round(px, 1), "y": round(py, 1),
                                            "distance_from_you_m": round(math.hypot(px - xy[0], py - xy[1]), 1)})
                    if speeds:
                        row["reach"] = reach(xy, (px, py), yaw, speed, speeds)
                else:
                    row.update(eyes_on_by=[], last_report=None)
                if q.first_seen is None:
                    row["never_seen_yet"] = True
                rows[q.id] = row
            if not rows:
                return None
            out = {"sight_m": self.sight_m, "camera_report_every_s": self.report_s, "vehicles": rows}
            if speeds:
                out["reach_is"] = (f"straight-line seconds from you, as the crow flies (a route is longer): at each "
                                   f"speed, to catch the vehicle where it will be (null: it outruns you at that "
                                   f"speed), and to a point {AHEAD_M:.0f} m ahead of it on its heading, with the "
                                   f"seconds it needs to get there")
            return out

    # ------------------------------------------------------------ the record

    def _since(self, t: float) -> float:
        """Seconds from the team's start (a start at 0 is a start: the mock's clock begins there)."""
        return round(t - (self.t0 if self.t0 is not None else t), 2)

    def _event(self, what: str, qid: str | None, **detail: Any) -> None:
        self.events.append({"at_s": self._since(self.now()), "event": what, "target": qid, **detail})

    def as_json(self) -> dict[str, Any]:
        with self.lock:
            return {"sight_m": self.sight_m, "report_every_s": self.report_s, "events": list(self.events),
                    "quarries": {q.id: {
                        "actor": q.actor, "looks_like": q.description,
                        "picked_at_s": self._since(q.picked_at),
                        "first_seen": q.first_seen,
                        "first_seen_after_pick_s": (None if q.first_seen is None else
                                                    round(q.first_seen["at"] - self._since(q.picked_at), 2)),
                        "eyes_on_s": round(q.eyes_on_s, 1), "seen_by_s": {k: round(v, 1) for k, v in q.seen_by_s.items()},
                        "reports": q.reports, "gone": q.gone,
                        **({"dropped_at_s": self._since(q.dropped_at)} if q.dropped_at is not None else {}),
                        "track": [[self._since(t), round(x, 1), round(y, 1)]
                                  for t, x, y, _, _ in q.samples[::max(1, int(FEED_HZ))]]}
                                 for q in self.quarries.values()}}

    def snapshot(self) -> dict[str, Any]:
        """What the top view shows of the pursuit, live: each quarry, who sees it, the camera."""
        with self.lock:
            return {"time": time.time(), "camera": self.camera, "quarries": {
                q.id: {"actor": q.actor, "looks_like": q.description, "eyes_on_by": sorted(q.eyes_on),
                       "gone": q.gone, "dropped": q.dropped_at is not None,
                       "first_seen": q.first_seen, "eyes_on_s": round(q.eyes_on_s, 1),
                       "report": None if q.report is None else {k: round(v, 1) for k, v in q.report.items()
                                                                 if isinstance(v, (int, float))}}
                for q in self.quarries.values()}, "events": self.events[-12:]}


# ---------------------------------------------------------------- Command's words, from the top view

def write_command(entry: dict[str, Any], path: str = COMMAND_FILE) -> dict[str, Any]:
    """One thing the user did, appended for the flight to read: {"kind": "order"|"pursue"|"drop"|"camera", ...}."""
    entry = {"time": time.time(), **entry}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry) + "\n")
    return entry


class CommandInbox:
    """The command file, read from where it was last read: only what was written after `since` (wall clock)."""

    def __init__(self, path: str = COMMAND_FILE, since: float | None = None) -> None:
        self.path, self.since = path, time.time() if since is None else since
        self._offset = 0

    def poll(self) -> list[dict[str, Any]]:
        try:
            with open(self.path, encoding="utf-8") as handle:
                handle.seek(self._offset)
                text = handle.read()
        except OSError:
            return []
        lines = text.split("\n")
        whole, rest = lines[:-1], lines[-1]       # a line still being written is left for the next look
        self._offset += len(text.encode("utf-8")) - len(rest.encode("utf-8"))
        out = []
        for line in whole:
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if isinstance(entry, dict) and float(entry.get("time", 0.0)) >= self.since:
                out.append(entry)
        return out


def apply_command(entry: dict[str, Any], pursuit: Pursuit, radio: Any, now: float,
                  order: Callable[..., Any]) -> dict[str, Any]:
    """Carry out one thing the user did. `order(at_s, text)` makes a Command order (nav_mission.Order); it is given to
    the whole team through `radio` at once. Returns what was done, for the record and the console."""
    kind, at_s = entry.get("kind"), round(now - (radio.t0 or now), 2)
    if kind == "order":
        text = " ".join(str(entry.get("text", "")).split())
        if not text:
            return {"ignored": "an order needs words"}
        radio.give(order(at_s, text))
        return {"order": text, "at_s": at_s}
    if kind == "pursue":
        actor = entry.get("actor")
        if not isinstance(actor, int):
            return {"ignored": f"no vehicle id: {actor!r}"}
        looks = str(entry.get("looks_like") or describe(str(entry.get("type", "vehicle")), entry.get("attributes")))
        qid = pursuit.pick(actor, looks)
        # 2026-12-12 (pursuit-1, -2): the order said nothing of the patrol, and the mission's "patrol ... until Command
        # gives you other orders" left the drones patrolling on; the user then had to send "This replaces the patrol"
        # every take. The pick says it now.
        text = (f"Pursue the {looks}: it is {qid} in \"pursuit\". Find it, keep eyes on it, and stay with it. "
                "This replaces the patrol until Command says otherwise: every vehicle, drones and car, works on the "
                "pursuit."
                + (f" {' '.join(str(entry['text']).split())}" if entry.get("text") else ""))
        radio.give(order(at_s, text))
        if entry.get("camera", True) and pursuit.camera is None:
            pursuit.lock_camera(qid)
        return {"pursue": qid, "looks_like": looks, "order": text, "at_s": at_s}
    if kind == "drop":
        qid = entry.get("target") or pursuit.by_actor(entry.get("actor", -1))
        if not pursuit.drop(str(qid)):
            return {"ignored": f"not being pursued: {qid!r}"}
        text = f"Stop pursuing {qid}."
        radio.give(order(at_s, text))
        return {"drop": qid, "order": text, "at_s": at_s}
    if kind == "camera":
        target = entry.get("target")
        if target in (None, "", "off"):
            pursuit.lock_camera(None)
            return {"camera": None}
        qid = target if target in pursuit.quarries else pursuit.by_actor(entry.get("actor", -1))
        return {"camera": qid} if qid and pursuit.lock_camera(qid) else {"ignored": f"no such vehicle: {target!r}"}
    return {"ignored": f"unknown kind {kind!r}"}


# ---------------------------------------------------------------- the quarries' positions

class QuarryFeed:
    """LIVE: each quarry's position read from CARLA at FEED_HZ, in the mission frame; the simulator's view kept on the
    quarry the camera is locked on. On its own thread and its own CARLA connection (`world`)."""

    def __init__(self, world: Any, nav: Any, pursuit: Pursuit, clock: Any, write_to: str | None = PURSUIT_FILE) -> None:
        self.world, self.nav, self.pursuit, self.clock, self.write_to = world, nav, pursuit, clock, write_to
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._loop, name="quarry-feed", daemon=True)
        self.errors = 0

    def start(self) -> None:
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        self._thread.join(2.0)

    def _loop(self) -> None:
        import carla
        last_write = 0.0
        while not self._stop.is_set():
            began = time.time()
            try:
                active = self.pursuit.active()
                for qid, q in active.items():
                    actor = self.world.get_actor(q.actor)
                    if actor is None or not actor.is_alive:
                        self.pursuit.gone(qid)
                        continue
                    t, v = actor.get_transform(), actor.get_velocity()
                    x, y, _ = self.nav.to_mission(t.location.x, t.location.y, 0.0)
                    # The heading in the mission frame: the map's yaw carried through the same transform.
                    h = math.radians(t.rotation.yaw)
                    ax, ay, _ = self.nav.to_mission(t.location.x + math.cos(h), t.location.y + math.sin(h), 0.0)
                    yaw = math.degrees(math.atan2(ay - y, ax - x))
                    self.pursuit.update(qid, self.clock.now(), x, y, yaw, math.hypot(v.x, v.y))
                    if self.pursuit.camera == qid:
                        back = carla.Location(t.location.x - CAMERA_BACK_M * math.cos(h),
                                              t.location.y - CAMERA_BACK_M * math.sin(h), camera_height(self.nav, x, y))
                        self.world.get_spectator().set_transform(
                            carla.Transform(back, carla.Rotation(pitch=CAMERA_PITCH_DEG, yaw=t.rotation.yaw)))
            except RuntimeError:
                self.errors += 1
            if self.write_to and time.time() - last_write >= 0.5:
                write_json(self.write_to, self.pursuit.snapshot())
                last_write = time.time()
            self._stop.wait(max(0.0, 1.0 / FEED_HZ - (time.time() - began)))


class ScriptedQuarry:
    """ON THE MOCK, for tests: a quarry that drives `path` (mission frame) at `speed` on the mission clock."""

    def __init__(self, pursuit: Pursuit, qid: str, path: list[tuple[float, float]], speed: float, clock: Any) -> None:
        self.pursuit, self.qid, self.path, self.speed, self.clock = pursuit, qid, path, float(speed), clock
        self.start = clock.now()

    def tick(self) -> None:
        travelled = (self.clock.now() - self.start) * self.speed
        for a, b in zip(self.path, self.path[1:]):
            d = math.dist(a, b)
            if travelled <= d and d > 0:
                f = travelled / d
                x, y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
                yaw = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
                self.pursuit.update(self.qid, self.clock.now(), x, y, yaw, self.speed)
                return
            travelled -= d
        a, b = self.path[-2], self.path[-1]
        self.pursuit.update(self.qid, self.clock.now(), b[0], b[1], math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])), 0.0)


def write_json(path: str, data: dict[str, Any]) -> None:
    """Written whole or not at all; a reader holding the file a moment is waited for, never a crash (the car view's
    PermissionError on Windows, 2026-12-10)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as handle:
        json.dump(data, handle)
    for _ in range(5):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            time.sleep(0.02)
