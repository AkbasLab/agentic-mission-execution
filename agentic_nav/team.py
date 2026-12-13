"""Several navigating agents on one mission: what they tell each other, and how they are kept apart.

    radio = TeamRadio(["Drone1", "Drone2"])
    core.join(radio.link("Drone1"))               # one NavCore per drone, each with its own link
    radio.log                                     # every message a model sent, for the record

THE MISSION IS THE TEAM'S. Every drone is its own agent with its own book and
its own navigator (the rule, or a model). Nothing here gives a place to a
drone, or an order to anyone: each chooses for itself, on what it knows and
what it has heard. What this module adds is what there is to hear.

TWO THINGS ARE SAID.

A STATUS, by the book itself, whenever its drone's state changes: where it
is, whether it is in the air, its battery, what it is doing, WHERE IT IS
FLYING TO AND BY WHAT ROUTE, and its own count of visits to each place. The
latest status of each drone stands on the radio's board, where every
teammate reads it. From the statuses each book knows the TEAM's visits to
every place and how long ago the last was, by anyone.

WORDS, by whoever chooses (`say`, a part of a model's reply): a short text
to the whole team or to one drone. They are delivered to the recipient's
book, shown to its navigator at its next choice, and bind nothing. The rule
navigator says nothing.

KEPT APART (`TeamLink.conflict`). The guardian's own separation check
(`agentic_uav.safety.guardian`) refuses a path that passes within 2 m of a
teammate's LAST KNOWN POSITION. It knows nothing of where the teammate is
going, and over the town routes are flown at any height and cross: two
drones at 8 m/s close at 16. So a flight is checked here first, against
every teammate in the air: this drone along its route at its speed, the
teammate along the route it announced (or holding where it is), half a
second at a time. A route that brings the two within `CLEAR_M` of each other
-- and nearer than they already are, so that a drone can always fly AWAY
from one beside it -- is a PROBLEM, with the teammate and the time, and is
not flown. Nor is a route laid within `NOW_M` of where a teammate is at
this moment, whenever the drone would get there: the guardian refuses such
a path whatever the timing, so it is refused here first, with the reason.
Either way it is
not flown; whoever chose chooses again. A route that passes is RESERVED on
the board at once, under the radio's lock, so that two drones choosing at
the same moment cannot both be given crossing routes. A teammate that has
reserved a route is kept clear of BOTH where it is and along that route: it
has not left yet, and a route the rule only tried may never be flown.
OVER THEIR OWN PADS two drones may come within PAD_CLEAR_M: the pads are
the live spawn layout, 4 m apart, and two drones coming home together are
nothing else.

WHAT THIS IS NOT. The radio is perfect: one board, in one process, read at
once by everyone. That is a modelling choice for the first swarm flights,
not a claim about a radio; the study's own network model
(`agentic_uav.simulator.network`) carries only its own message types, which
are frozen. A teammate's position between statuses is WORKED OUT from its
announced route at a constant speed, not measured. And a drone that leaves
its route (a flight that fails half way) is where its next status says, not
where the board had it.
"""

from __future__ import annotations

import math
import threading
from typing import Any

from agentic_uav.core.scenario import Scenario
from agentic_uav.experiments.scenarios import parse
from agentic_uav.simulator.scenario_manager import SPACING

from .nav_mission import NavMission
from .places import DEFAULT_INSET_M, town_bounds

__all__ = ["TeamRadio", "TeamLink", "team_drones", "team_pads", "team_scenario", "along", "mate_at", "tracks", "over_pad", "CLEAR_M", "PAD_CLEAR_M", "HOME_CLEAR_M", "NOW_M", "ACROSS_M",
           "SAY_MAX", "TEXT_MAX", "INBOX_N", "TEAM", "COMMAND"]

CLEAR_M = 10.0                  # two drones in the air are not routed nearer each other than this
PAD_CLEAR_M = 3.0               # over their own pads, two drones may be this near: the pads are 4 m apart (live layout)
PAD_ZONE_M, PAD_ZONE_UP_M = 1.0, 12.0     # 'over its own pad': within this of it on the ground plane, this low --
#                                           narrow, so two pads' columns, 4 m apart, stay 2 m apart
HEARD_LAG_S = 1.5               # the guardian knows a teammate from heartbeats, a second apart: up to this old
HOME_CLEAR_M = 3.5              # but a drone going HOME has right of way: along its way home, only this near
LAND_MPS = 1.0                  # a drone home over its pad lands (the mock's landing speed) and leaves the air:
GROUND_M = 0.5                  # at or under this it is down, and in nobody's way
ACROSS_M = 3.0                  # and never this near ACROSS, at any height (2026-12-04): CarlaAir snaps a drone up
#                                 into one passing within ~0.3-0.6 m across over it, 10, 25 or 40 m above alike
#                                 (scripts/overhead_test.py); never at 1 m or more. Over two pads, the pads' own rule.
NOW_M = 3.5                     # nor is a route laid this near where a teammate is NOW, whenever it would get there:
#                                 the guardian refuses 2 m from a last known position, and takes no account of time
STEP_S = 0.5                    # how finely two tracks are compared
SAY_MAX = 2                     # texts in one reply
TEXT_MAX = 240                  # characters in one text
INBOX_N = 8                     # texts kept for the navigator to read
TEAM = "team"                   # the recipient that is everyone
COMMAND = "command"             # who gives the team its orders, and hears its reports (S2b)
MAX_DRONES = 4


def team_drones(n: int) -> list[str]:
    if not 1 <= n <= MAX_DRONES:
        raise ValueError(f"a team is 1 to {MAX_DRONES} drones, got {n}")
    return [f"Drone{i + 1}" for i in range(n)]


def team_pads(drones: list[str], at: tuple[float, float] = (0.0, 0.0)) -> dict[str, tuple[float, float]]:
    """Each drone's pad: drone i at (0, i x SPACING) from `at` (a mission's `pads_at`) -- a row along y since v23
    (2026-11-29, Aditya's choice; along x before). Live, `ensure_vehicles` places the drones on these pads."""
    return {d: (at[0], at[1] + i * SPACING) for i, d in enumerate(sorted(drones))}


def team_scenario(nav: Any, mission: NavMission, drones: list[str], inset_m: float = DEFAULT_INSET_M,
                  truck: tuple[float, float] | None = None) -> Scenario:
    """`nav_mission.town_scenario` for several drones, each on its own pad. `truck`: a search's hidden thing, one of
    the study's own targets at that (x, y), seen within the mission's sight_m (2026-12-04, `search.py`)."""
    sight = mission.search.sight_m if mission.search is not None else 10.0
    x0, y0, x1, y1 = town_bounds(nav, inset_m)
    reach = 2.0 * max(x1 - x0, y1 - y0) + 1000.0
    pads = team_pads(drones, mission.pads_at)
    return parse({
        "scenario_id": f"nav_team_{mission.name}", "random_seed": 0, "faults": [],
        "description": f"{len(drones)} agents navigating {nav.town.name}: {mission.text}",
        "mission": {"type": "distributed_search", "deadline_s": mission.deadline_s, "required_coverage": 1.0,
                    "targets_to_find": 0 if truck is None else 1},
        "base": {"position": list(mission.pads_at)},
        "network": {"profile": "perfect", "communication_range_m": reach},
        "detection": ({"radius_m": 10.0, "min_observation_s": 2.0, "line_of_sight": False} if truck is None else
                      {"radius_m": sight, "min_observation_s": 0.5, "line_of_sight": False}),
        "battery": {"capacity": 100.0, "hover_drain_per_s": mission.hover_drain_per_s,
                    "move_drain_per_m": mission.move_drain_per_m, "reserve": mission.reserve},
        "safety": {"min_separation_m": 2.0},
        "targets": ({"count": 0, "placement": "random_in_sectors", "min_spacing_m": 0.0} if truck is None else
                    {"count": 1, "placement": "fixed", "fixed": [[float(truck[0]), float(truck[1])]],
                     "min_spacing_m": 0.0}),
        "vehicles": [{"id": d, "start": [pads[d][0], pads[d][1], 0.0]} for d in sorted(drones)],
        "sectors": [{"id": "TOWN", "bounds": [x0, y0, x1, y1]}],
        "restricted_zones": [],
    }, source=f"team_scenario({mission.name}, {len(drones)})")


def along(route: list[tuple[float, float, float]], speed: float, t: float) -> tuple[float, float, float]:
    """Where a drone flying `route` at a constant `speed` is `t` seconds after starting: at its end, once there."""
    if t <= 0 or len(route) < 2 or speed <= 0:
        return tuple(route[0])
    left = t * speed
    for a, b in zip(route, route[1:]):
        d = math.dist(a, b)
        if left <= d and d > 0:
            f = left / d
            return tuple(a[k] + (b[k] - a[k]) * f for k in range(3))
        left -= d
    return tuple(route[-1])


def _off(a: tuple[float, ...], b: tuple[float, ...], p: tuple[float, ...]) -> float:
    """The distance from `p` to the segment a-b."""
    ab = [bi - ai for ai, bi in zip(a, b)]
    length2 = sum(c * c for c in ab)
    t = 0.0 if length2 == 0 else max(0.0, min(1.0, sum(u * (pi - ai) for u, ai, pi in zip(ab, a, p)) / length2))
    return math.dist([ai + t * c for ai, c in zip(a, ab)], p)


def mate_at(status: dict[str, Any], t: float, reserved: bool = False) -> tuple[float, float, float]:
    """Where a teammate is taken to be at time `t`, from its status: along the route it is flying, or where it was.

    With `reserved`: along the route it has reserved and not yet begun, instead. A drone that has reserved a
    route is still where it is until it flies it -- and may never fly it -- so BOTH are kept clear of (`tracks`).

    A route HOME does not end in the air: the drone lands, at LAND_MPS, once there (the two-drone model flight:
    a teammate that had gone home and landed was still taken to hover over its pad, across the other's way home).
    """
    flying = status.get("reserved") if reserved else status.get("flying")
    if flying:
        x, y, z = along(flying["route"], flying["speed_mps"], t - flying["at"])
        if flying.get("home") and flying["speed_mps"] > 0:
            length = sum(math.dist(a, b) for a, b in zip(flying["route"], flying["route"][1:]))
            z = max(0.0, z - LAND_MPS * max(0.0, t - flying["at"] - length / flying["speed_mps"]))
        return (x, y, z)
    return (status["x"], status["y"], status["altitude_m"])


def left_s(status: dict[str, Any], t: float, reserved: bool = False) -> float:
    """How long a teammate has still to fly, at time `t`, along the route `mate_at` follows: 0 if holding."""
    flying = status.get("reserved") if reserved else status.get("flying")
    if not flying or flying["speed_mps"] <= 0:
        return 0.0
    length = sum(math.dist(a, b) for a, b in zip(flying["route"], flying["route"][1:]))
    landing = flying["route"][-1][2] / LAND_MPS if flying.get("home") else 0.0
    return max(0.0, length / flying["speed_mps"] + landing - (t - flying["at"]))


def over_pad(p: tuple[float, float, float], pad: tuple[float, float]) -> bool:
    return math.hypot(p[0] - pad[0], p[1] - pad[1]) <= PAD_ZONE_M and p[2] <= PAD_ZONE_UP_M


def tracks(status: dict[str, Any]) -> list[bool]:
    """The ways a teammate may be going, as `mate_at`'s `reserved`: what it is doing, and what it has reserved."""
    return [False, True] if status.get("reserved") else [False]


class TeamRadio:
    """The board every drone's latest status stands on, and the texts on their way. One per flight."""

    def __init__(self, drones: list[str], orders: tuple[Any, ...] = (),
                 pads: dict[str, tuple[float, float]] | None = None) -> None:
        if len(set(drones)) != len(drones) or not drones:
            raise ValueError(f"the roster must name each drone once: {drones}")
        self.drones = list(drones)
        # Each vehicle's pad: the drones' live layout; a team with a car (2026-11-23) gives them, the car's its depot.
        self.pads = team_pads(self.drones) if pads is None else dict(pads)
        self.lock = threading.RLock()
        self.board: dict[str, dict[str, Any]] = {}
        self.inbox: dict[str, list[dict[str, Any]]] = {d: [] for d in drones}
        self.log: list[dict[str, Any]] = []                 # every text, as sent
        self.statuses = 0
        self.refused = 0                                    # routes found too near a teammate (the rule's tries too)
        self.orders = tuple(orders)                         # Command's, each given at its time after `t0`
        self.t0: float | None = None                        # the team's start, on the flight's clock
        self.delivered: dict[str, dict[int, float]] = {d: {} for d in drones}   # order -> when each heard it

    def give(self, order: Any) -> None:
        """An order from Command given NOW, during the flight (live command, 2026-12-11): heard by every vehicle at its
        next look, as the mission's own timed orders are. Its `at_s` is when it was given, from the team's start."""
        with self.lock:
            self.orders = self.orders + (order,)

    def link(self, drone: str) -> "TeamLink":
        if drone not in self.drones:
            raise ValueError(f"{drone} is not on the roster {self.drones}")
        return TeamLink(self, drone)

    def as_json(self) -> dict[str, Any]:
        with self.lock:
            out = {"drones": list(self.drones), "statuses": self.statuses, "texts": list(self.log),
                   "routes_found_too_near": self.refused, "clear_m": CLEAR_M}
            if self.orders:
                out.update(orders=[o.as_json() for o in self.orders],
                           orders_heard_s={d: {str(i): t for i, t in got.items()} for d, got in self.delivered.items()},
                           reports=[row for row in self.log if row["to"] == COMMAND])
            return out


class TeamLink:
    """All one drone's book can do with the radio."""

    def __init__(self, radio: TeamRadio, drone: str) -> None:
        self.radio, self.drone = radio, drone
        self.mates_of = [d for d in radio.drones if d != drone]
        # True while a choice is worked out for where the drone WILL be (an ask ahead, `NavPolicy`, 2026-11-22):
        # `conflict` then answers without reserving the route or counting a refusal -- nothing is flown from it.
        self.quiet = False

    def pads_crossed(self, route: list[tuple[float, float, float]]) -> list[str]:
        """The teammates whose pad `route` passes over, within ACROSS_M across, at any height (2026-12-13).

        town02-pursuit-5: Drone2 flew home at 39 m straight over Drone1, landed on its pad 4 m short of Drone2's in
        the row; CarlaAir snapped Drone1 up into it (the column effect, ACROSS_M), and Drone2 never landed. A drone on
        its pad is out of the air and so out of `conflict`; its pad is not. A route starting over a pad is not
        counted for that pad (a drone taking off beside it)."""
        out = []
        for mate, pad in sorted(self.radio.pads.items()):
            if mate == self.drone or math.hypot(pad[0] - route[0][0], pad[1] - route[0][1]) < ACROSS_M:
                continue
            if any(_off(a[:2], b[:2], tuple(pad[:2])) < ACROSS_M for a, b in zip(route, route[1:])):
                out.append(mate)
        return out

    def post(self, status: dict[str, Any]) -> None:
        """This drone's status, in place of its last. Any route it had reserved goes with the old one."""
        with self.radio.lock:
            self.radio.board[self.drone] = dict(status)
            self.radio.statuses += 1

    def unreserve(self) -> None:
        """Drop the route this drone has reserved and not flown (`--book-flown-only`, 2026-11-28): after a step that
        flies nothing, a reservation left on the board is a route nobody will fly."""
        with self.radio.lock:
            mine = self.radio.board.get(self.drone)
            if mine is not None:
                mine.pop("reserved", None)

    def mates(self) -> dict[str, dict[str, Any]]:
        with self.radio.lock:
            return {d: dict(s) for d, s in self.radio.board.items() if d != self.drone}

    def orders_due(self, now: float) -> list[Any]:
        """Command's orders this drone has not yet heard whose time has come, in order; each heard once."""
        out = []
        with self.radio.lock:
            if self.radio.t0 is None:
                return out
            for i, o in enumerate(self.radio.orders):
                if i not in self.radio.delivered[self.drone] and now - self.radio.t0 >= o.at_s - 1e-9:
                    self.radio.delivered[self.drone][i] = round(now - self.radio.t0, 2)
                    out.append(o)
        return out

    def say(self, to: Any, text: Any, at: float) -> list[str]:
        """Send words. The problems, if it could not be sent; [] when it was. To Command: recorded, sent on to
        nobody (Command hears; it does not answer)."""
        if not isinstance(text, str) or not text.strip():
            return ["a text must be words"]
        to_command = to == COMMAND and bool(self.radio.orders)
        if to != TEAM and to not in self.mates_of and not to_command:
            return [f"say to {TEAM!r} or to one of {self.mates_of}"
                    + (f" or to {COMMAND!r}" if self.radio.orders else "") + f", not {to!r}"]
        row = {"at": round(at, 3), "from": self.drone, "to": to, "text": text.strip()[:TEXT_MAX]}
        with self.radio.lock:
            self.radio.log.append(row)
            for d in ([] if to_command else self.mates_of if to == TEAM else [to]):
                self.radio.inbox[d].append(dict(row))
        return []

    def take(self) -> list[dict[str, Any]]:
        """The texts that have arrived for this drone since it last took them."""
        with self.radio.lock:
            got, self.radio.inbox[self.drone] = self.radio.inbox[self.drone], []
        return got

    def conflict(self, route: list[tuple[float, float, float]], speed: float, now: float,
                 home: bool = False) -> str | None:
        """Why `route`, flown from now at `speed`, comes too near a teammate in the air; None, and reserved, if it does not.

        `home`: the route is this drone's way home, which has RIGHT OF WAY: along it a teammate is kept HOME_CLEAR_M
        away, not CLEAR_M. The two-drone flight with the model (S2, 2026-11-16): both low on battery, both going
        home to pads 4 m apart, and the 10 m rule refused one of them its way home; it hovered instead, and never
        got home. Where a teammate is NOW stays NOW_M, and the guardian's own 2 m check stays behind it."""
        clear = HOME_CLEAR_M if home else CLEAR_M
        duration = sum(math.dist(a, b) for a, b in zip(route, route[1:])) / speed if speed > 0 else 0.0
        with self.radio.lock:
            for mate, status in sorted(self.radio.board.items()):
                if mate == self.drone or not status.get("airborne"):
                    continue
                doing = status.get("doing") or "in the air"
                # Where it is now, and anywhere it has been since a heartbeat the guardian may still be going by.
                since = [mate_at(status, now - HEARD_LAG_S + k * STEP_S) for k in range(int(HEARD_LAG_S / STEP_S) + 1)]
                points = [(status["x"], status["y"], status["altitude_m"])] + since
                near = min(min((_off(a, b, p) for a, b in zip(route, route[1:])), default=math.dist(route[0], p))
                           for p in points)
                if near < NOW_M:
                    self.radio.refused += 0 if self.quiet else 1
                    return (f"the route passes {near:.0f} m from where {mate} is now ({doing}): too near, whenever "
                            "it would get there")
                if not home:
                    # NOT STACKED (2026-11-29): a route does not end over or under where a teammate waits, at any
                    # height. The first live model flight (85456): Drone3 parked at 38 m over Drone1 at 18 m at P13,
                    # Drone4 over Drone2 at P12 -- 20 m apart, so cleared -- then each pair blocked the other's next
                    # route and held, and the pairs touched when the flight was stopped and the upper drones sank.
                    for reserved in tracks(status):
                        rest = mate_at(status, now + 1e6, reserved)      # where it ends up waiting
                        if rest[2] <= GROUND_M:
                            continue
                        across = math.hypot(route[-1][0] - rest[0], route[-1][1] - rest[1])
                        pads_ok = (over_pad(route[-1], self.radio.pads[self.drone])
                                   and over_pad(rest, self.radio.pads[mate]))
                        if across < CLEAR_M and not pads_ok:
                            self.radio.refused += 0 if self.quiet else 1
                            dz = route[-1][2] - rest[2]
                            height = "at its height" if abs(dz) < 1.0 else f"{abs(dz):.0f} m {'under' if dz < 0 else 'over'} it"
                            return (f"the route ends {across:.0f} m across from where {mate} waits ({doing}), {height}: "
                                    "two drones never wait one over the other, at any height")
                worst: tuple[float, float] | None = None
                overhead: tuple[float, float, float] | None = None
                for reserved in tracks(status):
                    # Until BOTH have stopped: this drone waits at its route's end, and a teammate still on its way
                    # may arrive there after it (the first four-drone flight: two drones, one place, 4 s apart).
                    steps = int(math.ceil(max(duration, left_s(status, now, reserved)) / STEP_S)) + 4
                    start = math.dist(route[0], mate_at(status, now, reserved))
                    first = mate_at(status, now, reserved)
                    start_across = math.hypot(route[0][0] - first[0], route[0][1] - first[1])
                    for i in range(steps + 1):
                        t = i * STEP_S
                        mine, theirs = along(route, speed, t), mate_at(status, now + t, reserved)
                        if theirs[2] <= GROUND_M:                 # gone home and landed: out of the air
                            continue
                        d = math.dist(mine, theirs)
                        over = over_pad(mine, self.radio.pads[self.drone]) and over_pad(theirs, self.radio.pads[mate])
                        limit = PAD_CLEAR_M if over else clear
                        if d < limit and d < start - 0.5 and (worst is None or d < worst[0]):
                            worst = (d, t)
                        # ACROSS, at any height: measured to the stretch flown until the next step, not only at the
                        # steps (4 m apart at 8 m/s), so a pass 3 m across cannot fall between two of them.
                        ahead = along(route, speed, t + STEP_S)
                        across = _off(mine[:2], ahead[:2], theirs[:2])
                        if (across < ACROSS_M and across < start_across - 0.5 and not over
                                and (overhead is None or across < overhead[0])):
                            overhead = (across, t, mine[2] - theirs[2])
                if worst is not None:                     # the older rule first, when both refuse the same route
                    why = (f"the route comes within {worst[0]:.0f} m of {mate} ({doing}) {worst[1]:.0f} s from now: "
                           + (f"even a drone going home is kept {HOME_CLEAR_M:g} m from the others" if home else
                              f"drones in the air are kept {CLEAR_M:g} m apart"))
                    self.radio.refused += 0 if self.quiet else 1
                    return why
                if overhead is not None:
                    across, t, dz = overhead
                    height = "at its height" if abs(dz) < 1.0 else f"{abs(dz):.0f} m {'under' if dz < 0 else 'over'} it"
                    self.radio.refused += 0 if self.quiet else 1
                    return (f"the route passes {across:.1f} m across from {mate} ({doing}) {t:.0f} s from now, "
                            f"{height}: drones are kept {ACROSS_M:g} m apart across, at any height")
            mine = self.radio.board.get(self.drone)
            if mine is not None and not self.quiet:
                mine["reserved"] = {"route": [tuple(p) for p in route], "speed_mps": speed, "at": now, "home": home}
        return None
