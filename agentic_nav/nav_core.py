"""What a navigating agent can do, whoever chooses: the tools, the procedure, and the book it keeps.

    core = NavCore(nav, mission, places)
    core.note(belief, events)                     # what just happened, written into the book (safe to call twice)
    decision = procedure(core, belief, events)    # what is not a choice: take off, carry on, land over home
    problems = core.check(tool, params, belief)   # can this tool be used now, as given?
    decision = core.execute(tool, params, belief, reason)
    core.options(belief)                          # the routes from here to what is left, COMPUTED
    core.between(belief)                          # and between every two of them, and home: for a whole tour

THE SPLIT is Phase 12's (`agentic_uav.agents.llm_policy`), for the same
reason: the rule navigator and the model must differ ONLY in who chooses. So
both choose a TOOL, and a tool runs here, on one set of primitives.

THE TOOLS, one per decision:

    go_to           target: a place id | "home" | [x, y];  speed_mps: one of the mission's;
                    altitude_m (optional): the height to arrive at; left out, the place's own
    hold            duration_s: 1 to 30
    return_home     speed_mps -- fly home; the landing then follows as procedure
    land            only over home
    finish_mission  report: words -- only on the ground, after landing

A tool names WHERE and HOW FAST. It never carries a route. `go_to` asks the
planner (`StaticNav.route`) for the route from where the drone is to the
target at that speed, at whatever heights are quickest, and flies it as one
FOLLOW_WAYPOINTS. A target with no clear route at that speed is a PROBLEM,
with the planner's reason, and nothing is flown.

WHAT IS PROCEDURE, never asked of anyone: the take-off when the mission is
given; carrying on while a skill is flying (so the model is only ever asked
with the drone holding still or on the ground -- see `nav_policy`); and the
landing once `return_home` has brought the drone over its pad.

THE BOOK: which places have been visited, what the last skill did, what was
refused and why. A place counts as VISITED when a flight to it ended with the
drone within `ARRIVED_M` of it -- judged from where the drone is, not from
what was commanded, because the guardian may have flown something else. And
a place the drone is over when ANY skill ends is visited too: the pad can be
a place, and the take-off ends over it.

A PATROL (`mission.kind`, 2026-11-14) is the same loop for hours. The places
are visited again and again until `patrol_s` has passed, so the book counts:
how often each place has been visited, when last, and the longest it went
without -- an arrival counts once, however long the drone then stays. The
battery charges on the pad, so after a landing the mission is not over and
there are two more tools, on the ground at home only:

    charge          duration_s: 10 to 300 -- stay landed, charging
    take_off        back into the air

A visit mission has neither, and is told of neither. When the patrol's time
is up nothing remains, and what is left is to come home, land and finish.
`end_early(why)` does the same before time: nothing remains from then on.

IN A TEAM (`join`, 2026-11-15; `team.py`) the book also says and hears: it
posts its drone's status whenever that changes -- with the route it is
flying -- reads its teammates', takes in the words sent to it, and refuses a
flight whose route comes too near a teammate in the air. A book that has
joined nothing is exactly the single drone's.
"""

from __future__ import annotations

import math
import re
from typing import Any

from agentic_uav.agents.belief_state import BeliefState
from agentic_uav.agents.decision import Decision
from agentic_uav.control.navigation import Waypoint
from agentic_uav.control.skills import FollowWaypointsCommand, HoldPositionCommand, LandCommand, TakeOffCommand
from agentic_uav.core.events import Event, Trigger

from .nav_mission import NavMission, ordered
from .planner import NoRouteError
from .places import Place, hover_altitude

__all__ = ["NavCore", "procedure", "TOOLS", "PATROL_TOOLS", "PARAMS", "HOME", "ARRIVED_M", "LEG_OVERHEAD_S"]

TOOLS = ("go_to", "hold", "return_home", "land", "finish_mission")
PATROL_TOOLS = TOOLS + ("charge", "take_off")
PARAMS: dict[str, dict[str, str]] = {
    "go_to": {"target": "a place id, \"home\", or [x, y]", "speed_mps": "one of the speeds allowed",
              "altitude_m": "optional: the height to arrive at"},
    "hold": {"duration_s": "1 to 30"},
    "return_home": {"speed_mps": "one of the speeds allowed"},
    "land": {},
    "finish_mission": {"report": "what was done, in a sentence or two"},
    "charge": {"duration_s": "10 to 300: stay landed on the pad, charging"},
    "take_off": {},
    "wait_for": {"target": "a place id, or \"home\"", "speed_mps": "one of the speeds allowed",
                 "max_s": "5 to 120: the longest to wait"},
    # Live command (2026-12-11, pursuit.py): stay with a vehicle Command named, re-aimed as it moves.
    "follow": {"target": "a pursued vehicle's id (T1, T2, ...)", "speed_mps": "one of the speeds allowed",
               "side": "behind, ahead, left, right or over", "distance_m": "8 to 40",
               "max_s": "5 to 60: how long to follow before you are asked again",
               "altitude_m": "optional: the height to follow at"},
}
OPTIONAL = {"go_to": {"altitude_m"}, "follow": {"altitude_m"}}
FOLLOW_TOOL = "follow"
FAST_CLIMB_MPS = 8.0              # above this a climb runs on: the top FAST_CLIMB_MARGIN_M under the ceiling is kept
FAST_CLIMB_MARGIN_M = 6.0         # clear (pursuit-9, 12-12: 38 m at 12 m/s reached 41.9 m)
OUT_OF_STEP_M = 2.0               # a drone with no route out of where it is tries lower, this far apart (12-12)
PAD_SIDE_M = 8.0                # a way home over a teammate's pad comes in from this far to the side (2026-12-13)
FOLLOW_FAILS_MAX = 3             # a follow whose legs fail this many times in a row ends; the model is asked (12-12)
FOLLOW_REAIM_M = 5.0             # a follow's leg is re-aimed only when its point has moved at least this far
WAIT_TOOL = "wait_for"
WAIT_STEP_S = 2.0                # a wait for a route: held this long at a time, the route checked after each
WAIT_MIN_S, WAIT_MAX_S = 5.0, 120.0
LAYERS_M = (28.0, 38.0)          # with --layers: the cruising heights offered, 10 m apart (CLEAR_M) under the 40 m ceiling
AGREE_WAIT_S = 120.0             # the opening round: the longest a drone waits for the claims due before its own
HOME = "home"
# THE LAST STRETCH HOME (2026-12-12, pursuit-3): flown home at 8 m/s, Drone1 ran on 5.8 m past its pad, over the next
# pad 4 m away where Drone2 had landed, and came down past it: CarlaAir counted a contact, 14 m up. A trip home
# faster than HOME_FINAL_MPS is flown at its speed to HOME_FINAL_M short of the pad, then over the pad and straight
# down at HOME_FINAL_MPS (run-on 1.5 m at 3 m/s).
HOME_FINAL_M, HOME_FINAL_MPS = 12.0, 3.0
ARRIVED_M = 2.5                 # a flight to a place ended this close to it, on the ground plane: visited
OVER_HOME_M = 3.0               # within the guardian's landing radius (5 m), with room
HOLD_MAX_S = 30.0
CHARGE_MIN_S, CHARGE_MAX_S = 10.0, 300.0
MAX_TAKEOFFS = 3
MAX_FAILURES = 2                # flights to one target that failed: after this the rule leaves it
TEAM_INBOX_N, TEAM_SAY_MAX = 8, 2  # as team.INBOX_N and team.SAY_MAX: the words kept, and sent in one reply
MIN_STEP_M = 4.0                # two waypoints closer than this are one, where the route stays clear (see `thin`)
LEG_OVERHEAD_S = 0.8            # measured 2026-11-14: a leg costs about this much more than its length at cruise

GROUND, TAKING_OFF, IDLE, FLYING, HOLDING, OVER_HOME, LANDING, LANDED = (
    "ground", "taking_off", "idle", "flying", "holding", "over_home", "landing", "landed")
BUSY = (TAKING_OFF, FLYING, HOLDING, LANDING)


def thin(nav: Any, route: list[tuple[float, float, float]], speed: float,
         min_m: float = MIN_STEP_M) -> list[tuple[float, float, float]]:
    """`route` without the waypoints that make a step shorter than `min_m`, wherever it stays clear without them.

    Added 2026-11-15 after the four-hour live flight: of 8 legs with two waypoints under 4 m apart, 7 ended
    NOT_REACHED. A drone at 5 m/s cannot stop within the 1 m tolerance over so short a step, and the skill reads
    its position once, as the move returns. Of 301 legs with no such pair, 2 failed.

    The first point (where the drone is) and the last (the goal) are never dropped. A waypoint is dropped only
    if the route without it passes `nav.problems` at this speed, the guardian's own check; otherwise it stays,
    short step and all. The one nearest its neighbours goes first.
    """
    route = list(route)
    while len(route) > 2:
        short = sorted((min(math.dist(route[i - 1], route[i]), math.dist(route[i], route[i + 1])), i)
                       for i in range(1, len(route) - 1))
        for step, i in short:
            if step >= min_m:
                return route
            without = route[:i] + route[i + 1:]
            if not nav.problems(without, speed):
                route = without
                break
        else:
            return route
    return route


def _number(v: Any) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


BRAKE_MPS2 = 3.5          # live: a drone's braking, measured (P1, 12-11: 3.5 m from 5 m/s)
BRAKE_FROM_MPS = 2.0      # slower than this, a drone stops where it is near enough


class _At:
    """A drone's state with its position moved (where it will have stopped): everything else as it is."""

    def __init__(self, me: Any, point: tuple[float, float, float]) -> None:
        self._me, self.x, self.y = me, point[0], point[1]

    def __getattr__(self, name: str) -> Any:
        return getattr(self._me, name)


class NavCore:
    def __init__(self, nav: Any, mission: NavMission, places: dict[str, Place]) -> None:
        missing = [t for t in mission.targets if t not in places]
        if missing:
            raise ValueError(f"the mission names places that are not on this map at this spacing: {missing}")
        self.nav, self.mission, self.places = nav, mission, places
        self.patrol = mission.kind == "patrol"
        self.tools = PATROL_TOOLS if self.patrol else TOOLS
        self.started_at: float | None = None    # the first the book heard of anything
        self.now = 0.0
        self.ended: str | None = None           # why the mission was ended before its time, if it was
        self.visits: dict[str, int] = {}        # a patrol's count: arrivals at each place
        self.last_visit: dict[str, float] = {}  # seconds from the start
        self.longest_gap: dict[str, float] = {}
        self.charging_until: float | None = None
        self._at: str | None = None             # the place the drone arrived at and has not left
        self.stage = GROUND
        self.target: str | None = None          # what the flight in progress, or just ended, was to
        self.going_home = False
        self.takeoffs = 0
        self.visited: list[str] = []
        self.failures: dict[str, int] = {}
        self.refused: dict[str, str] = {}       # target -> the guardian's reason, the last time
        self.last: dict[str, Any] = {}          # how the last choice went, for the next one's context
        self.flown: list[dict[str, Any]] = []   # every tool executed: for the report
        self._before: tuple[str, str | None, bool] | None = None
        self._seen_serial = 0
        self._seen_refusals: tuple[float, int] = (-1.0, 0)
        self._routes: dict[tuple, Any] = {}
        self._pairs: dict[tuple[str, str], dict[str, Any]] = {}
        self.team: Any = None                   # a TeamLink, once joined
        self.heard: list[dict[str, Any]] = []   # the words sent to this drone, the last few
        self.orders: list[dict[str, Any]] = []  # Command's orders, as heard, with when (S2b)
        self.said = 0
        self.think_s = 0.0                      # mission seconds each choice waits for its answer (NavPolicy)
        self.traffic_wait_s = 0.0               # the guardian's traffic waits, kept in hand by the rule too (v18)
        self._flying: dict[str, Any] | None = None      # the route in the air, as announced
        self._posted: tuple | None = None
        self.guardian_log: list[dict[str, Any]] | None = None   # the guardian's interventions, where a runner gives them
        self.show_blocked = False               # tell the model which routes the team check refuses now (2026-11-25)
        self.prompt_order = "sorted"            # or "static-first": the unchanging context first (2026-11-25)
        self.blocked_lookahead_s = 0.0          # check the routes this far ahead: the answer's time (2026-11-26)
        self.wait_tool = False                  # offer wait_for: hold until a route is clear, then fly it (2026-11-26)
        self.share_plans = False                # post the model's plan on the board for the team to see (2026-11-26)
        self.plan: list[str] = []               # this drone's plan as its model last wrote it: the next places
        self.waiting: dict[str, Any] | None = None   # a wait_for under way: its target, speed, and when it gives up
        self.layers = False                     # cruising layers: go_to at a layer climbs, flies level, arrives (2026-11-26)
        self.layer_clear_first = False          # with layers: a route clear at a layer is shown so, its usual heights' block a detail
        self.layer: float | None = None         # with --layers and --agree: the layer this drone's model claimed (0: none)
        self.agree = False                      # the team divides the places: each model claims its own (2026-11-26)
        self.claim: list[str] | None = None     # this drone's places, as its model last claimed them; None: not yet
        self.agree_order: list[str] = []        # the teammates who claim before this drone in the opening round
        self.claim_dropped: list[Any] = []      # what its last claim named that is not a place to watch: told next ask
        self.opening = False                    # the opening ask is under way: on the pad, before the first take-off
        self.opened = False                     # the opening round is behind this drone
        self._opening_since: float | None = None
        self.bid_round = False                  # with agree: the opening round begins with bids, all at once (2026-11-27)
        self.bid: dict[str, float] | None = None    # this drone's bids, as its model gave them; {}: it gave none
        self.bidding = False                    # the bid ask is due: the model's policy asks it
        self.bid_mates: list[str] = []          # the other drones, who bid too (a car does not)
        self._claims_since: float | None = None # when the claims began, after the bids
        self.plan_round = False                 # talk_plan: before take-off each model SAYS its plan, in turn (2026-12-06)
        self.plan_order: list[str] = []         # the teammates who speak before this drone in the planning round
        self.planned = False                    # this drone's planning turn is over (its words, if any, are sent)
        self.rebid = False                      # with bid_round: bid again when back on its pad and charged (2026-11-27)
        self.bid_anytime = False                # with bid_round: the model may change its bid in any reply (2026-11-27)
        self.bid_arrival = False                # with bid_round: at each place reached, a bid in seconds, required (2026-11-28)
        self.speed_table = False                # every route from here shown at every allowed speed (2026-11-28)
        self.bid_from_table = False             # each bid one of its own route times, in seconds (2026-11-28)
        self.refusal_options = False            # a route refused for a teammate: what is clear then (2026-11-28)
        self.book_flown_only = False            # only a route that will be flown stays reserved (2026-11-28)
        self.rebidding = False                  # the bid ask now due is such a bid again, not the opening's
        self.bid_at: float | None = None        # when this drone last bid (the board's clock)
        self._bid_flight = -1                   # its flights when it last bid: one bid again per landing
        self.flights = 0                        # take-offs, the model's and the procedure's alike
        self.search: Any = None                 # a team search's SearchLog, shared by the team (2026-12-04, search.py)
        self.sighted: dict[str, float] | None = None    # where and when this drone saw what the search is for
        self.pursuit: Any = None                # live command: the vehicles Command named (2026-12-11, pursuit.py)
        self.following: dict[str, Any] | None = None    # a follow under way: the model's choice, carried out
        self._home_final: list | None = None             # the last stretch home, flown slowly once the rest is (12-12)
        self._final_leg: list | None = None
        self.new_order = False                  # Command has given an order not yet put to the model

    # ------------------------------------------------------------------ the team

    def join(self, link: Any) -> None:
        self.team = link

    def _doing(self) -> str:
        if self.following is not None:
            f = self.following
            return f"following {f['target']} ({f['side']}, {f['distance_m']:g} m)"
        if self.stage == FLYING and self.target is not None:
            return f"flying to {self.target}"
        if self.charging_until is not None:
            return "charging on its pad"
        return {GROUND: "on its pad", LANDED: "landed on its pad", TAKING_OFF: "taking off", HOLDING: "holding",
                OVER_HOME: "over its pad", LANDING: "landing", IDLE: f"hovering at {self._at}" if self._at else
                "hovering"}.get(self.stage, self.stage)

    def _post(self, me: Any) -> None:
        """This drone's status onto the board, when anything a teammate would want to know has changed."""
        if self.team is None:
            return
        if self.stage == TAKING_OFF and self._flying is None:     # a take-off is a flight too: straight up to its height
            self._flying = {"route": [(me.x, me.y, me.altitude_m), (me.x, me.y, self.nav.cfg.floor_altitude_m)],
                            "speed_mps": self.mission.speed_mps, "at": me.updated_at}
        key = (self.stage, self.target, self._at, me.airborne, self.charging_until, sum(self.visits.values()),
               None if self._flying is None else self._flying["at"], round(me.x), round(me.y), round(me.altitude_m),
               tuple(self.plan) if self.share_plans else (),
               tuple(self.claim) if self.agree and self.claim is not None else None, self.layer,
               tuple(sorted(self.bid.items())) if self.bid_round and self.bid is not None else None, self.bid_at,
               self.sighted is not None, self.planned,
               None if self.following is None else (self.following['target'], self.following['side']))
        if key == self._posted:
            return
        self._posted = key
        began = self.started_at or 0.0
        self.team.post({"at": me.updated_at, "x": me.x, "y": me.y, "altitude_m": me.altitude_m,
                        "airborne": bool(me.airborne) or self.stage == TAKING_OFF, "battery": me.battery,
                        "doing": self._doing(), "target": self.target if self.stage == FLYING else None,
                        "at_place": self._at, "flying": self._flying,
                        "visits": {n: [self.visits[n], began + self.last_visit[n]] for n in self.visits},
                        **({"plan": list(self.plan)} if self.share_plans else {}),
                        **({"claim": list(self.claim)} if self.agree and self.claim is not None else {}),
                        **({"layer_m": self.layer} if self.layer is not None else {}),
                        **({"bid": dict(self.bid), "bid_at": self.bid_at}
                           if self.bid_round and self.bid is not None else {}),
                        **({"sighted": dict(self.sighted)} if self.sighted is not None and self.search is not None
                           and self.search.spec.info == "board" else {}),
                        **({"planned": True} if self.plan_round and self.planned else {})})

    def traffic(self, route: list[tuple[float, float, float]], speed: float, now: float, home: bool) -> str | None:
        """The guardian's question about a fallback of its own (`Guardian(traffic=...)`, freeze v14): why this route
        comes too near a teammate, by the same check as any chosen route (`TeamLink.conflict`); None when it does not.
        A route that passes is then the drone's ANNOUNCED route, like a chosen one, so the teammates plan round it
        (the four-hour patrol on v13: Drone2 was sent home by the guardian, was on the board with no route, and came
        1.74 m from Drone3 going home to the next pad)."""
        if self.team is None:
            return None
        why = self.team.conflict(list(route), speed, now, home=home)
        if why is None:
            self._flying = {"route": [tuple(p) for p in route], "speed_mps": float(speed), "at": now, "home": home}
        return why

    def announce(self, belief: BeliefState) -> None:
        """After a step of the procedure, which changes what the drone is doing without anyone choosing: a drone
        taking off must be on the board as in the air BEFORE it has climbed (the first team flight: a teammate
        flew 3 m past one still shown on its pad)."""
        self._post(belief.self_)

    def _hear(self) -> None:
        if self.team is not None:
            self.heard = (self.heard + self.team.take())[-TEAM_INBOX_N:]
            for order in self.team.orders_due(self.now):    # Command's: heard, and the mission is as it now says
                self.orders.append({"heard_at": self.now, **order.as_json()})
                self.mission = ordered(self.mission, order)
                # Live command: put to the model at once (on its pad before the first take-off it is asked anyway).
                self.new_order = self.pursuit is not None and self.stage != GROUND

    def say(self, texts: Any, now: float) -> list[str]:
        """Send a reply's words. The problems with any that could not be sent; the rest are sent."""
        if getattr(self, "search", None) is not None and self.search.spec.info == "none":
            return []                           # a search without talking: nothing is sent (2026-12-04)
        if not texts:
            return []
        if self.team is None:
            return ["there is no team to say anything to"]
        problems = []
        for row in list(texts)[:TEAM_SAY_MAX]:
            if not isinstance(row, dict) or set(row) != {"to", "text"}:
                problems.append(f"a text is {{\"to\": ..., \"text\": ...}}, not {row!r}")
                continue
            found = self.team.say(row["to"], row["text"], now)
            problems += found
            self.said += 0 if found else 1
        return problems

    def team_visits(self) -> dict[str, dict[str, Any]]:
        """For each place: the TEAM's visits, and when and by whom the last was -- this drone's own and what it heard."""
        began = self.started_at or 0.0
        out = {n: {"visits": self.visits.get(n, 0), "last_at": began + self.last_visit[n] if n in self.last_visit else None,
                   "last_by": "you" if n in self.last_visit else None} for n in self.mission.targets}
        for mate, status in sorted((self.team.mates() if self.team is not None else {}).items()):
            for n, (count, at) in status.get("visits", {}).items():
                if n not in out:
                    continue
                out[n]["visits"] += count
                if out[n]["last_at"] is None or at > out[n]["last_at"]:
                    out[n].update(last_at=at, last_by=mate)
        return out

    def unclaimed_before(self) -> list[str]:
        """The opening round (2026-11-26): the teammates due to claim before this drone whose claim is not yet
        on the board."""
        mates = self.team.mates() if self.team is not None else {}
        return [m for m in self.agree_order if "claim" not in (mates.get(m) or {})]

    def unplanned_before(self) -> list[str]:
        """The planning round (talk_plan, 2026-12-06): the teammates due to speak before this drone whose turn is
        not yet over. Only that their turn is over is on the board; what they planned reaches it only as words."""
        mates = self.team.mates() if self.team is not None else {}
        return [m for m in self.plan_order if not (mates.get(m) or {}).get("planned")]

    def unbid(self) -> list[str]:
        """The bidding round (2026-11-27): the teammates whose bids are not yet on the board."""
        mates = self.team.mates() if self.team is not None else {}
        return [m for m in self.bid_mates if "bid" not in (mates.get(m) or {})]

    def bids(self) -> dict[str, dict[str, float]]:
        """Each drone's bids as posted, this drone's own included: drone -> place -> its bid."""
        out = {m: dict(s["bid"]) for m, s in sorted((self.team.mates() if self.team is not None else {}).items())
               if isinstance(s.get("bid"), dict)}
        if self.bid is not None and self.team is not None:
            out[self.team.drone] = dict(self.bid)
        return out

    def bid_ages(self, now: float) -> dict[str, float]:
        """How long ago each drone's bids were made, this drone's own included: drone -> seconds."""
        out = {m: round(now - float(s["bid_at"]), 1)
               for m, s in sorted((self.team.mates() if self.team is not None else {}).items())
               if isinstance(s.get("bid"), dict) and isinstance(s.get("bid_at"), (int, float))}
        if self.bid is not None and self.bid_at is not None and self.team is not None:
            out[self.team.drone] = round(now - self.bid_at, 1)
        return out

    def claims(self) -> dict[str, list[str]]:
        """Each drone's claim as last posted, this drone's own included: drone -> its places."""
        out = {m: list(s["claim"]) for m, s in sorted((self.team.mates() if self.team is not None else {}).items())
               if isinstance(s.get("claim"), list)}
        if self.claim is not None and self.team is not None:
            out[self.team.drone] = list(self.claim)
        return out

    def claimed(self) -> dict[str, str]:
        """The places a teammate is flying to, or is at: place -> teammate."""
        out: dict[str, str] = {}
        for mate, status in sorted((self.team.mates() if self.team is not None else {}).items()):
            for n in (status.get("target"), status.get("at_place") if status.get("airborne") else None):
                if n in self.places:
                    out.setdefault(n, mate)
        return out

    # ------------------------------------------------------------------ the book

    def elapsed(self) -> float:
        return 0.0 if self.started_at is None else self.now - self.started_at

    def patrol_left(self) -> float:
        return max(0.0, self.mission.patrol_s - self.elapsed())

    def remaining(self) -> list[str]:
        if self.ended is not None:
            return []
        if self.patrol:
            if self.patrol_left() <= 0:
                return []
            if self.search is not None:         # the spots not yet searched: by anyone (the board), or by this drone
                from .search import searched_spots
                done = searched_spots(self, self.search.spec.info == "board")
                return [t for t in self.mission.targets if t not in done]
            return list(self.mission.targets)
        return [t for t in self.mission.targets if t not in self.visited]

    def end_early(self, why: str) -> None:
        """Nothing remains from now on: what is left is home, the landing and the report."""
        if self.ended is None:
            self.ended = why

    def _visit(self, name: str) -> None:
        if not self.patrol:
            if name not in self.visited:
                self.visited.append(name)
            return
        if self._at == name:                    # still there: one arrival, one visit
            return
        t = self.elapsed()
        self.longest_gap[name] = max(self.longest_gap.get(name, 0.0), t - self.last_visit.get(name, 0.0))
        self.visits[name] = self.visits.get(name, 0) + 1
        self.last_visit[name] = t
        self.visited.append(name)
        self._at = name

    def gaps(self) -> dict[str, float]:
        """The longest each place has gone without a visit, counting the wait that is still running."""
        t = min(self.elapsed(), self.mission.patrol_s) if self.patrol else self.elapsed()
        return {n: round(max(self.longest_gap.get(n, 0.0), t - self.last_visit.get(n, 0.0)), 1)
                for n in self.mission.targets}

    def note(self, belief: BeliefState, events: tuple[Event, ...]) -> None:
        me = belief.self_
        if self.started_at is None:
            self.started_at = me.updated_at
        self.now = me.updated_at
        self._hear()
        if self.search is not None:             # what the search is for, seen: logged; a second drone ends the search
            for e in events:
                if e.trigger is Trigger.TARGET_DETECTED and self.sighted is None:
                    self.sighted = {"at": e.at, "x": float(e.detail["x"]), "y": float(e.detail["y"])}
                    self.search.saw(self.team.drone if self.team is not None else me.vehicle_id, e.at,
                                    self.sighted["x"], self.sighted["y"])
        refusals = [e for e in events if e.trigger is Trigger.GUARD_REJECTED]
        for e in events:
            if e.trigger not in (Trigger.SKILL_SUCCEEDED, Trigger.SKILL_FAILED, Trigger.SKILL_ABORTED):
                continue
            serial = e.detail.get("serial", 0)
            if serial <= self._seen_serial:
                continue
            self._seen_serial = serial
            self._ended(me, e.detail.get("skill"), e.trigger is Trigger.SKILL_SUCCEEDED, e.detail)
        key = (me.updated_at, len(refusals))
        if refusals and key != self._seen_refusals:
            self._seen_refusals = key
            reasons = "; ".join(refusals[-1].detail.get("reasons", [])) or "refused"
            if self.target is not None and self.stage == FLYING:
                self.refused[self.target] = reasons
            self.last = {"result": "refused by the guardian", "why": reasons, "target": self.target}
            if self._before is not None:        # the command never ran: the book as it was before it
                self.stage, self.target, self.going_home, self._at = self._before
                self._before = None
                self.charging_until = None
                self._flying = None
        self._post(me)

    def _ended(self, me: Any, skill: str | None, ok: bool, detail: dict[str, Any]) -> None:
        self._before = None
        self._flying = None
        target, home = self.target, self.going_home
        self.last = {"skill": skill, "result": "succeeded" if ok else detail.get("status", "failed"), "target": target}
        if not ok:
            self.last["why"] = detail.get("message")
        if not me.airborne:
            self.stage = LANDED if skill == "LAND" and ok else GROUND
            return
        self.stage = IDLE
        for name in self.remaining():                 # wherever a skill ends, a place the drone is AT is visited:
            p = self.places[name]                     # the pad may itself be one, and take-off ends over it
            if (math.hypot(me.x - p.x, me.y - p.y) <= ARRIVED_M
                    and me.altitude_m >= self.nav.cfg.floor_altitude_m - 0.5):
                self._visit(name)
        if self._brought_home(me, skill, home):
            # The guardian flew it home in place of the last choice (its battery fallback, RETURN_HOME): it lands,
            # as after the model's own return_home ("the landing follows by itself"). Asked instead, the model
            # answered `charge` in the air, was corrected, then landed: 10-20 s of thinking time hovering at about
            # 20.5 %, and every drone of the first run with thinking time under its reserve (job 83173,
            # 2026-11-23). The user's decision, 2026-11-23.
            self.stage, self.target, self.going_home = OVER_HOME, HOME, True
            self.last = {"skill": skill, "result": "the guardian flew the drone home in place of the last choice; "
                         "it lands on its pad now", "target": HOME, "arrived": True}
            return
        if skill != "FOLLOW_WAYPOINTS" or target is None:
            return
        final, self._home_final = getattr(self, "_home_final", None), None
        if final is not None and target == HOME and home:
            if ok and math.hypot(me.x - final[0][0], me.y - final[0][1]) <= 3.0 * ARRIVED_M:
                self.stage, self.going_home, self._final_leg = FLYING, True, final    # the procedure flies it now
                return
        tx, ty = self._xy(target, me)
        near = math.hypot(me.x - tx, me.y - ty)
        if near <= ARRIVED_M:
            self.refused.pop(target, None)
            if target in self.places:
                self._visit(target)
            if target == HOME and home:
                self.stage = OVER_HOME
            self.last["arrived"] = True
        else:
            self.failures[target] = self.failures.get(target, 0) + 1
            self.last.update(arrived=False, short_by_m=round(near, 1))
            self.going_home = False

    def _brought_home(self, me: Any, skill: str | None, home: bool) -> bool:
        """The flight that just ended was the guardian's way home, put in place of this book's last choice, and it
        has brought the drone over its pad. Known from the guardian's own log (`guardian_log`, given by the team
        runner): its latest entry ran RETURN_HOME, and the book has commanded nothing since."""
        log = self.guardian_log
        if not log or skill != "FOLLOW_WAYPOINTS" or home:
            return False
        latest = log[-1]
        if latest.get("fallback") != "RETURN_HOME" or latest.get("executed") is None:
            return False
        if self.flown and self.flown[-1]["at"] > latest["at"] + 1e-6:
            return False
        return math.hypot(me.x - me.home[0], me.y - me.home[1]) <= OVER_HOME_M

    def _xy(self, target: str, me: Any) -> tuple[float, float]:
        if target == HOME:
            return me.home
        if target in self.places:
            return self.places[target].x, self.places[target].y
        x, y = target.strip("[]").split(",")
        return float(x), float(y)

    # --------------------------------------------------------------- the routes

    def _goal(self, target: Any, altitude: Any, me: Any) -> tuple[str, tuple[float, float, float] | None, list[str]]:
        """(label, the point to arrive at, problems)."""
        c = self.nav.cfg
        if target == HOME:
            label, x, y, least = HOME, me.home[0], me.home[1], c.floor_altitude_m
        elif isinstance(target, str) and target in self.places:
            p = self.places[target]
            label, x, y, least = p.id, p.x, p.y, p.altitude_m
        elif isinstance(target, str) and _xy_text(target) is not None:
            # 2026-12-12 (pursuit-5): the model wrote the point as text, "[143.3, -141.1]"; refused, it was asked again
            return self._goal(list(_xy_text(target)), altitude, me)
        elif isinstance(target, str) and self._pursued_row(target, me) is not None:
            # 2026-12-12 (pursuit-3, -4): answering `go_to "T1 now"`, the model named a row of "to_pursued_vehicles"
            # rather than its [x, y]; refused, the answer was asked again and the drone waited 30-39 s. The row's
            # own name is taken for its point, where the vehicle is when the answer is acted on.
            x, y = self._pursued_row(target, me)
            # labelled by its point, not the row's name: the row moves on, and the flight's end is judged against the
            # point flown to (pursuit-6 crashed at 78 s, _xy given "T1 now")
            label, least = f"[{x:g}, {y:g}]", hover_altitude(self.nav, x, y)
            if least is None:
                return label, None, [f"{target} ({x:g}, {y:g}) is outside the mapped town, or beside something too "
                                     f"tall to arrive at under the {c.ceiling_altitude_m:g} m ceiling"]
        elif isinstance(target, (list, tuple)) and len(target) == 2 and all(_number(v) for v in target):
            x, y = float(target[0]), float(target[1])
            label, least = f"[{x:g}, {y:g}]", hover_altitude(self.nav, x, y)
            if least is None:
                return label, None, [f"({x:g}, {y:g}) is outside the mapped town, or beside something too tall "
                                     f"to arrive at under the {c.ceiling_altitude_m:g} m ceiling"]
        else:
            return str(target), None, [f"target {target!r} is not a place id, \"home\" or [x, y]"]
        if altitude is None:
            return label, (x, y, least), []
        if not _number(altitude):
            return label, None, [f"altitude_m {altitude!r} is not a number"]
        if not c.floor_altitude_m - 1e-9 <= altitude <= c.ceiling_altitude_m + 1e-9:
            return label, None, [f"altitude_m {altitude:g} is outside {c.floor_altitude_m:g} to "
                                 f"{c.ceiling_altitude_m:g} m (left out, {label} is arrived at at {least:g} m)"]
        return label, (x, y, float(altitude)), []

    def _route(self, me: Any, goal: tuple[float, float, float], speed: float) -> list[tuple[float, float, float]]:
        brake = self._brake_point(me, speed)
        if brake is None:
            return self._route_from(me, goal, speed)
        # LIVE, a leg replaced in flight (2026-12-11): planned from where the drone will have stopped, reached
        # straight ahead first. The live P2 with the model: answers 10-15 s late, the drones at 8 m/s swung 8-12 m
        # wide of a new leg planned from where they were, the planner's clearance 2 m.
        c = self.nav.cfg
        here = (me.x, me.y, min(c.ceiling_altitude_m, max(c.floor_altitude_m, me.altitude_m)))
        rest = self._route_from(_At(me, brake), goal, speed)
        return [here, brake] + list(rest[1:])

    def _brake_point(self, me: Any, speed: float) -> tuple[float, float, float] | None:
        """Live only (`brake_first`): where a drone moving faster than BRAKE_FROM_MPS will have stopped, along its
        way, if that stretch is clear; else None, and the route is planned from where it is."""
        v = getattr(me, "velocity", None)
        if not getattr(self, "brake_first", False) or not getattr(me, "airborne", False) or not v:
            return None
        s = math.hypot(v[0], v[1])
        if s < BRAKE_FROM_MPS:
            return None
        c = self.nav.cfg
        alt = min(c.ceiling_altitude_m, max(c.floor_altitude_m, me.altitude_m))
        d = s * s / (2.0 * BRAKE_MPS2)
        point = (round(me.x + v[0] / s * d, 1), round(me.y + v[1] / s * d, 1), alt)
        if self.nav.problems([(me.x, me.y, alt), point], speed):
            return None
        return point

    def _route_from(self, me: Any, goal: tuple[float, float, float], speed: float) -> list[tuple[float, float, float]]:
        c = self.nav.cfg
        home = getattr(me, "home", None)
        if getattr(me, "airborne", False) and home is not None and (goal[0], goal[1]) == (home[0], home[1]) \
                and abs(goal[2] - c.floor_altitude_m) < 1e-6:
            # Home: over the pad, then straight down its own column (`StaticNav.home_route`, freeze v19), the same
            # way the guardian's own trip home now flies; where that is not clear, routed as before.
            height = min(c.ceiling_altitude_m, max(c.floor_altitude_m, me.altitude_m))
            key = ("home", (round(me.x, 1), round(me.y, 1), round(height, 1)), tuple(me.home), speed)
            if key not in self._routes:
                try:
                    self._routes[key] = list(self.nav.home_route((me.x, me.y, height), me.home, height, speed))
                except NoRouteError as exc:
                    self._routes[key] = exc
            if not isinstance(self._routes[key], NoRouteError):
                around = ("around",) + key            # the pads stand still: worked out once
                if around not in self._routes:
                    self._routes[around] = self._around_pads(me, self._routes[key], height, speed)
                return self._routes[around]
        if self.layers and goal[2] in LAYERS_M and me.airborne:
            return self._layered(me, goal, speed)
        start = (me.x, me.y, min(c.ceiling_altitude_m, max(c.floor_altitude_m, me.altitude_m)))
        key = (tuple(round(v, 1) for v in start), tuple(round(v, 1) for v in goal), speed)
        if key not in self._routes:
            try:
                self._routes[key] = thin(self.nav, self.nav.route(start, goal, speed), speed)
            except NoRouteError as exc:
                self._routes[key] = self._out_of(start, goal, speed, exc)
        found = self._routes[key]
        if isinstance(found, NoRouteError):
            raise found
        return found

    def _around_pads(self, me: Any, route: list[tuple[float, float, float]], height: float,
                     speed: float) -> list[tuple[float, float, float]]:
        """A way home that passes over a teammate's pad (`TeamLink.pads_crossed`, 2026-12-13) comes in from the side
        instead: level to PAD_SIDE_M off its own pad, square to the row of pads, then over the pad and down. Either
        side, the nearer first; if neither is clear of the other pads and flyable, the straight way, as before."""
        team = self.team
        if team is None or not team.pads_crossed(route):
            return route
        pads = [tuple(p[:2]) for _, p in sorted(team.radio.pads.items())]
        home = (float(me.home[0]), float(me.home[1]))
        far = max(pads, key=lambda p: math.dist(p, home))
        rx, ry = far[0] - home[0], far[1] - home[1]
        n = math.hypot(rx, ry)
        if n < 1e-6:
            return route
        sx, sy = -ry / n, rx / n                                  # square to the row
        sides = sorted((1.0, -1.0), key=lambda k: math.dist((me.x, me.y), (home[0] + k * sx, home[1] + k * sy)))
        for k in sides:
            side = (round(home[0] + k * PAD_SIDE_M * sx, 1), round(home[1] + k * PAD_SIDE_M * sy, 1), height)
            try:
                first = list(thin(self.nav, self.nav.route(route[0], side, speed), speed))
                last = list(self.nav.home_route(side, me.home, height, speed))
            except NoRouteError:
                continue
            way = first + last[1:]
            if not team.pads_crossed(way) and not self.nav.problems(way, speed):
                return way
        return route

    def _out_of(self, start: tuple[float, float, float], goal: tuple[float, float, float], speed: float,
                exc: NoRouteError) -> list[tuple[float, float, float]] | NoRouteError:
        """A drone where the map has nothing flyable over its start (2026-12-12, pursuit-13: Drone1 at 37.6 m beside
        a tall building, every way home refused for 450 s): straight down its own column to the first height a route
        leaves from, if that column is clear; else the planner's refusal, as before."""
        if "over the start" not in str(exc):
            return exc
        c = self.nav.cfg
        h = start[2] - OUT_OF_STEP_M
        while h >= c.floor_altitude_m - 1e-9:
            down = (start[0], start[1], round(h, 1))
            if not self.nav.problems([start, down], speed):
                try:
                    return [start] + list(thin(self.nav, self.nav.route(down, goal, speed), speed))
                except NoRouteError:
                    pass
            h -= OUT_OF_STEP_M
        return exc

    def _layered(self, me: Any, goal: tuple[float, float, float], speed: float) -> list[tuple[float, float, float]]:
        """A flight at a cruising layer (`--layers`, 2026-11-26): straight up (or down) to the layer where the drone
        is, level at the layer to over the place -- the planner's route between two points at one height, over
        anything taller where it must -- arriving over the place at the layer. A visit counts at any height.

        Why: the team's check keeps drones 10 m apart in THREE dimensions, but left to the planner every drone flies
        the same lowest heights over the same streets (in 84356 the model set a height on 4 of 802 flights), so a
        route a teammate is on is refused when a layer above it was free."""
        here = (me.x, me.y, min(self.nav.cfg.ceiling_altitude_m, max(self.nav.cfg.floor_altitude_m, me.altitude_m)))
        top = (me.x, me.y, goal[2])
        key = ("layer", tuple(round(v, 1) for v in top), tuple(round(v, 1) for v in goal), speed)
        if key not in self._routes:
            try:
                self._routes[key] = list(self.nav.route(top, goal, speed))
            except NoRouteError as exc:
                self._routes[key] = exc
        found = self._routes[key]
        if isinstance(found, NoRouteError):
            raise found
        if abs(here[2] - top[2]) <= 0.5:
            return [here] + found[1:]
        climb = [here, top]
        trouble = self.nav.problems(climb, speed)
        if trouble:
            raise NoRouteError(f"cannot climb straight to the {goal[2]:g} m layer here: {trouble[0]}")
        return climb + found[1:]

    def clear_layers(self, belief: BeliefState, blocked: dict[str, dict[str, str]]) -> dict[str, dict[str, list[float]]]:
        """For each route `blocked_now` found refused, at each refused speed: the cruising layers at which the same
        flight would be clear (`--layers`). Asked quietly, as `blocked_now`."""
        me = belief.self_
        if not self.layers or self.team is None or not me.airborne:
            return {}
        out: dict[str, dict[str, list[float]]] = {}
        self.team.quiet = True
        try:
            for target, speeds in blocked.items():
                if target == HOME:
                    continue
                for speed in speeds:
                    ok = []
                    for layer in LAYERS_M:
                        label, goal, problems = self._goal(target, layer, me)
                        if problems:
                            continue
                        try:
                            route = self._route(me, goal, float(speed))
                        except NoRouteError:
                            continue
                        if self.team.conflict(route, float(speed), me.updated_at + self.blocked_lookahead_s) is None:
                            ok.append(layer)
                    if ok:
                        out.setdefault(target, {})[speed] = ok
        finally:
            self.team.quiet = False
        return out

    def clear_ways(self, belief: BeliefState, target: str) -> dict[str, list[Any]]:
        """--refusal-options (2026-11-28): for one place (or home), at each allowed speed, the heights at which a flight
        there would be clear of every teammate when the next answer is acted on: "usual" (the planner's heights) and
        each cruising layer (`--layers`). Speeds with nothing clear are left out. Asked quietly, as `blocked_now`.

        Why: in 85035 most corrections were a go_to refused for a teammate, and the retry was a hold -- the drone told
        why, never what was open. 45 of the first 99 were routes shown clear that closed while four drones answered at
        once; 16 ignored a layer shown clear."""
        me = belief.self_
        if self.team is None or not me.airborne:
            return {}
        out: dict[str, list[Any]] = {}
        heights: list[float | None] = [None] + (list(LAYERS_M) if self.layers and target != HOME else [])
        self.team.quiet = True
        try:
            for speed in self.mission.speeds_mps:
                ok: list[Any] = []
                for h in heights:
                    label, goal, problems = self._goal(target, h, me)
                    if problems or math.dist((me.x, me.y, me.altitude_m), goal) <= ARRIVED_M:
                        continue
                    try:
                        route = self._route(me, goal, float(speed))
                    except NoRouteError:
                        continue
                    if self.team.conflict(route, float(speed), me.updated_at + self.blocked_lookahead_s,
                                          home=target == HOME) is None:
                        ok.append("usual" if h is None else h)
                if ok:
                    out[f"{speed:g}"] = ok
        finally:
            self.team.quiet = False
        return out

    def blocked_now(self, belief: BeliefState) -> dict[str, dict[str, str]]:
        """For each place left, and home: at each allowed speed, why the team's route check (`check`, `TeamLink.conflict`)
        would refuse flying there NOW; clear speeds are left out. Asked quietly: nothing is reserved or counted.

        Why (2026-11-25): in the v16 set 39 % of the model's choices could not be used, 88 % of them a go_to refused
        by this check, and the retry was a hold almost every time -- 30-60 s standing still per refusal, paid thinking
        time included. The model chose blind to a fact the code already computes; this gives it the fact.

        AHEAD (`blocked_lookahead_s`, 2026-11-26): checked as the routes will be when the drone acts on its answer,
        that many seconds on -- the teammates where their announced routes put them then. Flown checking NOW (84169),
        295 of the 419 answers still refused were for a route shown clear that had closed during the 10 s of thinking."""
        me = belief.self_
        if self.team is None or not me.airborne:
            return {}
        out: dict[str, dict[str, str]] = {}
        self.team.quiet = True
        try:
            for target in self.remaining() + [HOME]:
                label, goal, problems = self._goal(target, None, me)
                if problems or math.dist((me.x, me.y, me.altitude_m), goal) <= ARRIVED_M:
                    continue
                for speed in self.mission.speeds_mps:
                    try:
                        route = self._route(me, goal, float(speed))
                    except NoRouteError:
                        continue
                    why = self.team.conflict(route, float(speed), me.updated_at + self.blocked_lookahead_s,
                                             home=target == HOME)
                    if why is not None:
                        out.setdefault(target, {})[f"{speed:g}"] = why
        finally:
            self.team.quiet = False
        return out

    def options(self, belief: BeliefState) -> dict[str, dict[str, Any]]:
        """From where the drone is, at the mission's speed: the route to each place left, and home. Computed."""
        me, speed, out = belief.self_, self.mission.speed_mps, {}
        for target in self.remaining() + [HOME]:
            label, goal, problems = self._goal(target, None, me)
            if math.hypot(me.x - goal[0], me.y - goal[1]) <= ARRIVED_M and target == HOME:
                out[target] = {"reachable": True, "here": True, "route_m": 0.0, "time_s": 0.0}
                continue
            try:
                route = self._route(me, goal, speed)
            except NoRouteError as exc:
                out[target] = {"reachable": False, "why": str(exc)}
                if self.speed_table:            # not at the quoted speed; perhaps slower (2026-12-12, quoted at 12)
                    out[target]["at_speed_mps"] = self._at_speeds(me, goal)
                continue
            legs = list(zip([(me.x, me.y, me.altitude_m)] + route[1:], route[1:]))
            length = sum(math.dist(a, b) for a, b in legs)
            out[target] = {"reachable": True, "route_m": round(length, 1), "time_s": round(self._seconds(legs, speed), 1),
                           "legs": len(legs)}
            if self.speed_table:                # every allowed speed (2026-11-28): what each would take and cost
                out[target]["at_speed_mps"] = self._at_speeds(me, goal)
            if target in self.refused:
                out[target]["refused"] = self.refused[target]
            if self.failures.get(target):
                out[target]["failed_flights"] = self.failures[target]
        return out

    def _seconds(self, legs: list[Any], speed: float) -> float:
        return sum(max(math.dist(a, b) / speed, abs(b[2] - a[2]) / self.nav.cfg.climb_mps) + LEG_OVERHEAD_S
                   for a, b in legs)

    def _at_speeds(self, me: Any, goal: tuple[float, float, float]) -> dict[str, dict[str, Any]]:
        """The route to `goal` at each speed the mission allows: its length and time, or that there is none (a
        faster drone runs further past each waypoint, so a route clear slowly may not be clear fast)."""
        rows: dict[str, dict[str, Any]] = {}
        for s in self.mission.speeds_mps:
            try:
                route = self._route(me, goal, s)
            except NoRouteError:
                rows[f"{s:g}"] = {"reachable": False}
                continue
            legs = list(zip([(me.x, me.y, me.altitude_m)] + route[1:], route[1:]))
            rows[f"{s:g}"] = {"route_m": round(sum(math.dist(a, b) for a, b in legs), 1),
                              "time_s": round(self._seconds(legs, s), 1)}
        return rows

    def between(self, belief: BeliefState) -> dict[str, dict[str, Any]]:
        """The route between every two places left, and from each to home, at the mission's speed. Computed.

        Added 2026-11-14 after the real model's first run: told only the routes from where it was, it could not
        weigh a whole tour, and chose much as nearest-first does. Each pair is planned ONE way (the first named
        to the second) and stands for both: the way back is the same town, and within a few metres of it. A pair
        is planned once and kept; the places do not move.
        """
        me, speed, c = belief.self_, self.mission.speed_mps, self.nav.cfg
        points = {t: self.places[t].point for t in self.remaining()}
        points[HOME] = (me.home[0], me.home[1], c.floor_altitude_m)
        names, out = list(points), {}
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                if (a, b) not in self._pairs:
                    try:
                        route = self.nav.route(points[a], points[b], speed)
                    except NoRouteError as exc:
                        self._pairs[(a, b)] = {"reachable": False, "why": str(exc)}
                        continue
                    legs = list(zip(route, route[1:]))
                    self._pairs[(a, b)] = {
                        "reachable": True, "route_m": round(sum(math.dist(p, q) for p, q in legs), 1),
                        "time_s": round(sum(max(math.dist(p, q) / speed, abs(q[2] - p[2]) / c.climb_mps)
                                            + LEG_OVERHEAD_S for p, q in legs), 1)}
                out[f"{a} - {b}"] = self._pairs[(a, b)]
        return out

    # ---------------------------------------------------------------- the tools

    def available(self, belief: BeliefState) -> list[str]:
        me = belief.self_
        if not me.airborne and self.opening and self.stage == GROUND:
            return ["take_off"]                       # the opening round: claim, then take off
        if not me.airborne:
            on_pad = math.hypot(me.x - me.home[0], me.y - me.home[1]) <= OVER_HOME_M + 2.0
            if self.patrol and self.stage == LANDED and on_pad and self.remaining():
                # The patrol's time is not up: the mission is not over, so it cannot be declared over. Until
                # patrol_over the drone on its pad may charge or take off again, and nothing else (S2b, 2026-11-19:
                # in all sixteen runs drones landed with patrol time left and chose finish_mission, though the
                # prompt said only once patrol_over; a mission that says "patrol for N" means N).
                # Live command (2026-12-12, Aditya's decision): Command's orders, not the patrol's clock, say when
                # the work is done -- after "return home and land now" the drones charged full, took off again and
                # one ended a take in the air (pursuit-12), and Drone2's finish_mission on its pad was refused
                # (pursuit-7). Under live command, a drone on its pad may also end its mission and stay down.
                if self.pursuit is not None and self.orders:
                    return ["charge", "take_off", "finish_mission"]
                return ["charge", "take_off"]
            return ["finish_mission"]
        return (["go_to", "hold", "return_home", "land"] + ([WAIT_TOOL] if self.wait_tool else [])
                + ([FOLLOW_TOOL] if self.pursuit is not None and self.pursuit.active() else []))

    def join_pursuit(self, pursuit: Any) -> None:
        """Live command (2026-12-11): the vehicles Command names are this drone's to pursue; `follow` is a tool."""
        self.pursuit = pursuit
        if FOLLOW_TOOL not in self.tools:
            self.tools = self.tools + (FOLLOW_TOOL,)

    def pursuit_routes(self, belief: BeliefState) -> dict[str, dict[str, Any]]:
        """Live command (2026-12-11, after two rehearsals where the drones chose places and never the vehicle): each
        pursued vehicle as rows of "routes", the way a place is shown -- the planned route from here to where it is
        now ("T1 now") and to the road 100 m ahead of it ("T1 ahead 100 m"), at each allowed speed, with the [x, y]
        to go_to and, ahead, the seconds the vehicle needs to get there. Facts only: what to do is the model's."""
        from .pursuit import AHEAD_M, follow_point
        me, out = belief.self_, {}
        if self.pursuit is None or not me.airborne:
            return out
        for qid in sorted(self.pursuit.active()):
            state = self.pursuit.known(qid, me.updated_at)
            if state is None:
                continue
            for label, side, dist in ((f"{qid} now", "over", 0.0), (f"{qid} ahead {AHEAD_M:g} m", "ahead", AHEAD_M)):
                x, y = follow_point(state, side, dist, 0.0)
                row: dict[str, Any] = {"go_to": [round(x, 1), round(y, 1)]}
                least = hover_altitude(self.nav, x, y)
                if least is None:
                    row.update(reachable=False, why="outside the mapped town, or beside something too tall")
                else:
                    row["at_speed_mps"] = self._at_speeds(me, (x, y, least))
                    if side == "ahead":
                        row["it_gets_there_s"] = round(AHEAD_M / state[4]) if state[4] > 0.5 else None
                out[label] = row
        return out

    def _pursued_row(self, name: str, me: Any) -> tuple[float, float] | None:
        """The point of a "to_pursued_vehicles" row by its name ("T1 now", "T1 ahead 100 m"), now; else None."""
        from .pursuit import AHEAD_M, follow_point
        if self.pursuit is None:
            return None
        for qid in self.pursuit.active():
            for label, side, dist in ((f"{qid} now", "over", 0.0), (f"{qid} ahead {AHEAD_M:g} m", "ahead", AHEAD_M)):
                if name.strip().lower() == label.lower():
                    state = self.pursuit.known(qid, me.updated_at)
                    return None if state is None else follow_point(state, side, dist, 0.0)
        return None

    def follow_goal(self, params: dict[str, Any], me: Any) -> tuple[list[float] | None, list[str]]:
        """Where a follow flies to now: [x, y] near the vehicle, on its side, aimed at where it will be on arrival.
        (None, problems) when it cannot be followed."""
        from .pursuit import follow_point
        state = self.pursuit.known(str(params["target"]), me.updated_at)
        if state is None:
            return None, [f"{params['target']!r} is not a vehicle being pursued that the team knows the place of; "
                          f"pursued: {sorted(self.pursuit.active())}"]
        lead = math.hypot(state[1] - me.x, state[2] - me.y) / float(params["speed_mps"])
        x, y = follow_point(state, str(params["side"]), float(params["distance_m"]), lead)
        if str(params["side"]) == "over" and self.team is not None:
            # 2026-12-15 (pursuit-50): both drones followed T1 "over", one point for both: they met over it at 29 m
            # and CarlaAir held them together until the take ended, neither landing. Over a vehicle is one drone's
            # place: the teammate nearer the vehicle keeps it; the other is told, and chooses another side.
            from .pursuit import FOLLOWING_WORDS
            mine = math.hypot(state[1] - me.x, state[2] - me.y)
            for mate, s in sorted(self.team.mates().items()):
                m = FOLLOWING_WORDS.search(str(s.get("doing") or ""))
                if not m or m.group(1) != str(params["target"]) or m.group(2) != "over" or s.get("x") is None:
                    continue
                theirs = math.hypot(state[1] - s["x"], state[2] - s["y"])
                if theirs < mine or (theirs == mine and mate < self.team.drone):
                    return None, [f"{mate} is following {params['target']} over it, {theirs:.0f} m from it (you are "
                                  f"{mine:.0f} m): two drones over one vehicle meet there; choose another side"]
        return [round(x, 1), round(y, 1)], []

    def _check_follow(self, params: dict[str, Any], belief: BeliefState) -> list[str]:
        from .pursuit import FOLLOW_MAX_M, FOLLOW_MAX_S, FOLLOW_MIN_M, FOLLOW_MIN_S, SIDES
        me = belief.self_
        speed, side, dist, max_s = params["speed_mps"], params["side"], params["distance_m"], params["max_s"]
        if not _number(speed) or float(speed) not in self.mission.speeds_mps:
            return [f"speed_mps must be one of {list(self.mission.speeds_mps)}, got {speed!r}"]
        if side not in SIDES:
            return [f"side must be one of {list(SIDES)}, got {side!r}"]
        if not (_number(dist) and FOLLOW_MIN_M <= dist <= FOLLOW_MAX_M):
            return [f"distance_m must be {FOLLOW_MIN_M:g} to {FOLLOW_MAX_M:g}, got {dist!r}"]
        if not (_number(max_s) and FOLLOW_MIN_S <= max_s <= FOLLOW_MAX_S):
            return [f"max_s must be {FOLLOW_MIN_S:g} to {FOLLOW_MAX_S:g}, got {max_s!r}"]
        goal, problems = self.follow_goal(params, me)
        if problems:
            return problems
        _, point, problems = self._goal(goal, params.get("altitude_m"), me)
        if problems:
            return [f"following {params['target']} {side} at {dist:g} m: {p}" for p in problems]
        return []

    def check(self, tool: str, params: dict[str, Any], belief: BeliefState) -> list[str]:
        me = belief.self_
        if tool not in self.tools:
            return [f"{tool!r} is not a tool"]
        allowed, optional = PARAMS[tool], OPTIONAL.get(tool, set())
        problems = [f"{tool} has no parameter {k!r}" for k in params if k not in allowed]
        problems += [f"{tool} needs {k!r}" for k in allowed if k not in params and k not in optional]
        if problems:
            return problems
        if tool not in self.available(belief):
            return [f"{tool} cannot be used {'in the air' if me.airborne else 'on the ground'}: "
                    f"choose from {self.available(belief)}"]
        if tool == "finish_mission":
            ok = isinstance(params["report"], str) and params["report"].strip()
            return [] if ok else ["report must be words"]
        if tool == WAIT_TOOL:
            m = params["max_s"]
            if not (_number(m) and WAIT_MIN_S <= m <= WAIT_MAX_S):
                return [f"max_s must be {WAIT_MIN_S:g} to {WAIT_MAX_S:g}, got {m!r}"]
            speed = params["speed_mps"]
            if not _number(speed) or float(speed) not in self.mission.speeds_mps:
                return [f"speed_mps must be one of {list(self.mission.speeds_mps)}, got {speed!r}"]
            target = params["target"]
            label, goal, problems = self._goal(target, None, me) if (
                isinstance(target, str) and (target == HOME or target in self.places)) else (
                str(target), None, [f"wait_for needs a place id or \"home\", got {target!r}"])
            if problems:
                return problems
            if math.dist((me.x, me.y, me.altitude_m), goal) <= ARRIVED_M:
                return [f"the drone is already at {label}"]
            try:
                self._route(me, goal, float(speed))
            except NoRouteError as exc:
                return [f"no clear route to {label} at {speed:g} m/s: {exc}"]
            return []
        if tool == FOLLOW_TOOL:
            # The first leg need not be clear now: a follow holds a step and tries again when it is not (_following).
            return self._check_follow(params, belief)
        if tool == "hold":
            d = params["duration_s"]
            return [] if _number(d) and 1.0 <= d <= HOLD_MAX_S else [f"duration_s must be 1 to {HOLD_MAX_S:g}, got {d!r}"]
        if tool == "charge":
            d = params["duration_s"]
            return [] if _number(d) and CHARGE_MIN_S <= d <= CHARGE_MAX_S else [
                f"duration_s must be {CHARGE_MIN_S:g} to {CHARGE_MAX_S:g}, got {d!r}"]
        if tool == "take_off":
            return []
        if tool == "land":
            away = math.hypot(me.x - me.home[0], me.y - me.home[1])
            return [] if away <= OVER_HOME_M else [f"land only over home: it is {away:.0f} m away -- return_home first"]
        speed = params["speed_mps"]
        if not _number(speed) or float(speed) not in self.mission.speeds_mps:
            return [f"speed_mps must be one of {list(self.mission.speeds_mps)}, got {speed!r}"]
        label, goal, problems = self._goal(HOME if tool == "return_home" else params["target"], params.get("altitude_m"), me)
        if problems:
            return problems
        if math.dist((me.x, me.y, me.altitude_m), goal) <= ARRIVED_M:
            return [f"the drone is already at {label}"]
        try:
            route = self._route(me, goal, float(speed))
        except NoRouteError as exc:
            return [f"no clear route to {label} at {speed:g} m/s: {exc}"]
        top = max([goal[2]] + [p[2] for p in route if len(p) > 2])
        ceiling = self.nav.cfg.ceiling_altitude_m
        if float(speed) > FAST_CLIMB_MPS and top > ceiling - FAST_CLIMB_MARGIN_M + 1e-9:
            # 2026-12-12 (pursuit-9): go_to at 38 m and 12 m/s ran on to 41.9 m, over the 40 m ceiling; beside a tall
            # building the guardian could not bring it down, and held it there for the last 620 s of the take
            return [f"at {speed:g} m/s a climb to {top:g} m runs on past the {ceiling:g} m ceiling: above "
                    f"{FAST_CLIMB_MPS:g} m/s keep to {ceiling - FAST_CLIMB_MARGIN_M:g} m or lower (altitude_m), or "
                    f"fly {label} at {FAST_CLIMB_MPS:g} m/s or slower"]
        if self.team is not None:                     # and clear of every teammate in the air, along its own route
            near = self.team.conflict(route, float(speed), me.updated_at, home=tool == "return_home")
            if near is not None:
                return [f"{label} cannot be flown to now: {near}"]
        return []

    def execute(self, tool: str, params: dict[str, Any], belief: BeliefState, reason: str = "") -> Decision:
        """The tool as a decision. `check` first: this assumes it passed. In a team, the new status is posted."""
        self._flying = None
        decision = self._execute(tool, params, belief, reason)
        self._post(belief.self_)
        if self.book_flown_only and self.team is not None and self._flying is None:
            self.team.unreserve()                  # a step that flies nothing: no route of its own on the board
        return decision

    def _execute(self, tool: str, params: dict[str, Any], belief: BeliefState, reason: str = "") -> Decision:
        me = belief.self_
        self._before = (self.stage, self.target, self.going_home, self._at)
        self.flown.append({"at": round(me.updated_at, 3), "tool": tool, "parameters": dict(params)})
        if tool == "finish_mission":
            return Decision.finish(self.mission.name, f"{reason}: {params['report']}".strip(": "))
        if tool == FOLLOW_TOOL:                   # the model's "stay with that vehicle": re-aimed a step at a time
            self.following = {"target": str(params["target"]), "speed_mps": float(params["speed_mps"]),
                              "side": str(params["side"]), "distance_m": float(params["distance_m"]),
                              "altitude_m": params.get("altitude_m"), "since": me.updated_at,
                              "until": me.updated_at + float(params["max_s"]), "aimed_at": None, "aimed": None,
                              "legs": 0, "held": 0}
            return _follow_step(self, belief, reason or f"following {params['target']}")
        if tool == WAIT_TOOL:                     # the model's "go there once the way is clear": held a step at a time
            self.waiting = {"target": params["target"], "speed_mps": float(params["speed_mps"]),
                            "until": me.updated_at + float(params["max_s"]), "since": me.updated_at}
            self.stage = HOLDING
            return Decision.start(HoldPositionCommand(duration_s=WAIT_STEP_S), "hold",
                                  f"{reason}: waiting for the route to {params['target']}".strip(": "))
        if tool == "hold":
            self.stage = HOLDING
            return Decision.start(HoldPositionCommand(duration_s=float(params["duration_s"])), "hold", reason)
        if tool == "land":
            self.stage = LANDING
            return Decision.start(LandCommand(), "land on the pad", reason)
        if tool == "charge":                      # nothing is commanded: the drone stays landed, and is asked again
            self.charging_until = me.updated_at + float(params["duration_s"])
            return Decision.carry_on(reason=f"{reason}: charging for {float(params['duration_s']):g} s".strip(": "))
        if tool == "take_off":
            self.stage = TAKING_OFF
            self.flights += 1
            self.opening = False
            return Decision.start(TakeOffCommand(altitude_m=self.nav.cfg.floor_altitude_m,
                                                 speed_mps=self.nav.cfg.climb_mps), "take off", reason)   # v23: the climb rate
        home = tool == "return_home"
        label, goal, _ = self._goal(HOME if home else params["target"], params.get("altitude_m"), me)
        route = self._route(me, goal, float(params["speed_mps"]))
        self._home_final = None
        if home and float(params["speed_mps"]) > HOME_FINAL_MPS:
            first, final = _home_split(route, HOME_FINAL_M)
            if final is not None and not self.nav.problems(final, HOME_FINAL_MPS):
                route, self._home_final = first, final
        target = params.get("target")             # straight up or down where it is: still at the same place
        stay = (self._at if isinstance(target, list) and len(target) == 2
                and math.hypot(target[0] - me.x, target[1] - me.y) <= ARRIVED_M else None)
        self.stage, self.target, self.going_home, self._at = FLYING, label, home, stay
        self._flying = {"route": [tuple(p) for p in route], "speed_mps": float(params["speed_mps"]),
                        "at": me.updated_at, "home": home}
        return Decision.start(FollowWaypointsCommand(tuple(Waypoint(*p) for p in route[1:]),
                                                     speed_mps=float(params["speed_mps"])),
                              f"reach {label}", reason)

    def report(self) -> str:
        if self.search is not None:
            mine = sorted(n for n in self.mission.targets if self.visits.get(n))
            return (f"searched {len(mine)} spots in {self.elapsed():.0f} s"
                    + (f"; saw {self.search.spec.what} at ({self.sighted['x']:.0f}, {self.sighted['y']:.0f})"
                       if self.sighted else "") + (f"; {self.ended}" if self.ended else "") + "; landed at home")
        if self.patrol:
            seen = ", ".join(f"{n} x{self.visits.get(n, 0)}" for n in self.mission.targets)
            return (f"patrolled {self.elapsed():.0f} s of {self.mission.patrol_s:g}: {seen}"
                    + (f"; ended early: {self.ended}" if self.ended else "") + "; landed at home")
        left = self.remaining()
        return (f"visited {', '.join(self.visited) or 'nothing'}"
                + (f"; not reached: {', '.join(left)}" if left else "; every place named") + "; landed at home")

    def as_json(self) -> dict[str, Any]:
        out = {"stage": self.stage, "visited": list(self.visited), "remaining": self.remaining(),
               "failures": dict(self.failures), "refused": dict(self.refused), "flown": list(self.flown)}
        if self.ended is not None:
            out["ended"] = self.ended
        if self.patrol:
            out.update(visits={n: self.visits.get(n, 0) for n in self.mission.targets}, longest_gap_s=self.gaps(),
                       elapsed_s=round(self.elapsed(), 1))
        if self.team is not None:
            out["team"] = {"said": self.said, "heard": len(self.heard)}
        if self.search is not None:
            out["search"] = {"searched": sorted(n for n in self.mission.targets if self.visits.get(n)),
                             "sighted": None if self.sighted is None else
                             {k: round(v, 1) for k, v in self.sighted.items()}}
        return out


def procedure(core: NavCore, belief: BeliefState, events: tuple[Event, ...]) -> Decision | None:
    """What is not a choice. None: somebody must choose."""
    me = belief.self_
    if any(e.trigger is Trigger.GUARD_REJECTED for e in events):
        core.waiting = core.following = None
        return None                                   # a refusal is always answered by choosing again
    if core.new_order and (me.airborne or core.stage == LANDED) and core.stage not in (TAKING_OFF, LANDING):
        # Live command (2026-12-11): an order from Command is put to the model at once, whatever it was doing --
        # a follow, a wait, a charge -- so that what the user asks shows in the flying within one answer.
        core.new_order = False
        core.waiting = core.following = None
        core._final_leg = core._home_final = None
        core.charging_until = None
        core.last = {"result": "Command has given a new order (see \"orders\"): choose what to do now"}
        return None
    final = getattr(core, "_final_leg", None)
    if final is not None:                            # the last stretch home, slowly (HOME_FINAL_MPS)
        core._final_leg = None
        if me.airborne and core.going_home:
            here = (me.x, me.y, me.altitude_m)
            core._flying = {"route": [here] + [tuple(p) for p in final[1:]], "speed_mps": HOME_FINAL_MPS,
                            "at": me.updated_at, "home": True}
            core.stage, core.target = FLYING, HOME
            return Decision.start(FollowWaypointsCommand(tuple(Waypoint(*p) for p in final[1:]),
                                                         speed_mps=HOME_FINAL_MPS),
                                  "reach home", "procedure: the last stretch home, slowly")
    if core.waiting is not None:
        decision = _waiting(core, belief)
        if decision is not None:
            return decision
    if core.following is not None:
        decision = _following(core, belief)
        if decision is not None:
            return decision
        if me.airborne:
            return None                               # the follow is over: the model is asked now, its last leg flying on
    if core.stage in BUSY:
        if me.current_skill is not None:
            return Decision.carry_on(reason="procedure: a skill is flying")
        # The book says a skill is flying and none is: the guardian ran a fallback in the choice's place that
        # started nothing. The book is put right, and somebody chooses again.
        core.stage = IDLE if me.airborne else GROUND
        core.last = {"result": "the last choice did not fly: the guardian put a fallback in its place",
                     "target": core.target}
    if not me.airborne:
        if core.opening:                              # the opening ask was answered without a take-off
            core.opening = False
        if core.agree and not core.opened and core.stage == GROUND:
            # The opening round (2026-11-26): before the first take-off each drone's model claims its places, in
            # the team's start order, so that each sees the claims made before its own. Waits at most AGREE_WAIT_S
            # for those before it: a claim lost or never made holds nobody up for good.
            if core._opening_since is None:
                core._opening_since = me.updated_at
            if core.bid_round:
                # The bidding round (2026-11-27): first every drone's model bids, all at once -- for each place, how
                # costly it is for this drone to look after -- then the claims, in turn, each seeing every bid. Waits
                # at most AGREE_WAIT_S for the teammates' bids, then AGREE_WAIT_S for the claims due before its own.
                if core.bid is None:
                    core.bidding = True
                    return None                       # the model bids
                missing = core.unbid()
                if missing and me.updated_at - core._opening_since < AGREE_WAIT_S:
                    return Decision.carry_on(reason=f"procedure: the bidding round: {', '.join(missing)} to bid")
                if core._claims_since is None:
                    core._claims_since = me.updated_at
            since = core._claims_since if core._claims_since is not None else core._opening_since
            before = core.unclaimed_before()
            if before and me.updated_at - since < AGREE_WAIT_S:
                return Decision.carry_on(reason=f"procedure: the opening round: {', '.join(before)} to claim first")
            core.opened = core.opening = True
            return None                               # the model claims its places, and takes off
        if core.plan_round and not core.opened and core.stage == GROUND:
            # The planning round (talk_plan, 2026-12-06): before the first take-off each drone's model says its plan
            # to the team, in the team's start order, so each hears the plans said before its own. In plain talk the
            # drones never divided the town (about 20 of 42 spots searched twice); here each is given its turn to.
            # Waits at most AGREE_WAIT_S for those before it, as the opening round does.
            if core._opening_since is None:
                core._opening_since = me.updated_at
            before = core.unplanned_before()
            if before and me.updated_at - core._opening_since < AGREE_WAIT_S:
                return Decision.carry_on(reason=f"procedure: the planning round: {', '.join(before)} to speak first")
            core.opened = core.opening = True
            return None                               # the model says its plan, and takes off
        if core.charging_until is not None:
            if me.updated_at < core.charging_until - 1e-9:
                return Decision.carry_on(reason="procedure: charging on the pad")
            core.charging_until = None
            core.last = {"result": "charged", "battery_percent": round(me.battery, 1)}
            if core.rebid and core.bid_round and core.opened and core._bid_flight != core.flights:
                # Bidding again (2026-11-27): the opening bids were the same for every drone in all five bidding
                # runs -- on the pads, 4 m apart and fully charged, every drone is equally placed, so honest bids
                # cannot tell them apart. Back on its pad and charged, mid-patrol, a drone IS placed apart from its
                # teammates: in the air elsewhere, on other batteries, with places visited at other times. Its model
                # bids again, once per landing; the teammates see the new bid beside theirs and how old each is.
                core.bidding = core.rebidding = True
                return None                           # the model bids
        if core.stage == LANDED:
            return None                               # the report is a choice
        if core.takeoffs >= MAX_TAKEOFFS:
            core.stage = LANDED
            return None
        core.takeoffs += 1
        core.flights += 1
        # 2026-12-14 (town04-pursuit-1): the guardian refused Drone2's take-off (a street light by its pad); with no
        # state to go back to, it stayed "taking off" -- offered only finish_mission, and on the board in the air over
        # the pads, so Drone1 could not come home for 450 s. A refused procedural take-off goes back like a chosen one.
        core._before = (core.stage, core.target, core.going_home, core._at)
        core.stage = TAKING_OFF
        return Decision.start(TakeOffCommand(altitude_m=core.nav.cfg.floor_altitude_m, speed_mps=core.nav.cfg.climb_mps),
                              "take off", "procedure: the mission was given")
    if core.stage == OVER_HOME:
        core.stage = LANDING
        return Decision.start(LandCommand(), "land on the pad", "procedure: home was reached")
    return None


_XY_TEXT = re.compile(r"^\s*\[\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\]\s*$")


def _xy_text(text: str) -> tuple[float, float] | None:
    """A point written as text, "[x, y]": (x, y); else None."""
    m = _XY_TEXT.match(text)
    return (float(m.group(1)), float(m.group(2))) if m else None


def _home_split(route: list[tuple[float, float, float]], short_m: float):
    """A route home [start, ..., over the pad, down] cut `short_m` before the point over the pad: (the route to
    the cut, [cut, over, down]); (route, None) when the level way in is shorter than that."""
    if len(route) < 3:
        return route, None
    over, down = route[-2], route[-1]
    if math.hypot(over[0] - down[0], over[1] - down[1]) > 0.5:      # not over the pad and down: leave it
        return route, None
    left, i = short_m, len(route) - 2
    while i > 0:
        a, b = route[i - 1], route[i]
        seg = math.dist(a, b)
        if seg >= left:
            f = 1.0 - left / seg
            cut = tuple(round(a[k] + (b[k] - a[k]) * f, 2) for k in range(3))
            return list(route[:i]) + [cut], [cut, over, down]
        left -= seg
        i -= 1
    return route, None


def _following(core: NavCore, belief: BeliefState) -> Decision | None:
    """A follow under way (live command, 2026-12-11): while its leg flies, carry on; every FOLLOW_STEP_S, aim again at
    where the vehicle will be; when max_s is up, or the vehicle is no longer known, the model is asked (None), told how
    the follow went. The model's own choice -- which vehicle, which side, how near, how fast -- carried out between its
    answers, as wait_for is."""
    from .pursuit import FOLLOW_STEP_S
    me, f = belief.self_, core.following
    if not me.airborne or core.ended or core.pursuit is None:
        core.following = None
        return None
    now = me.updated_at
    seen = core.pursuit.active().get(f["target"])
    eyes = {"you_see_it": bool(seen and core.team is not None and core.team.drone in seen.eyes_on)}
    if now >= f["until"] - 1e-9:
        core.following = None
        core.last = {"result": f"followed {f['target']} for {round(now - f['since'])} s, as you chose; "
                               f"{f['legs']} legs flown, {f['held']} steps held", "target": f["target"], **eyes,
                     **({"last_held_because": f["held_why"]} if f.get("held_why") else {})}
        return None
    if core.pursuit.known(f["target"], now) is None:
        core.following = None
        core.last = {"result": f"{f['target']} is no longer known to the team (lost, or no longer pursued): "
                               f"followed {round(now - f['since'])} s", "target": f["target"]}
        return None
    if (core.stage in BUSY and me.current_skill is not None and f["aimed"] is not None
            and now - f["aimed"] < FOLLOW_STEP_S - 1e-9):
        return Decision.carry_on(reason=f"procedure: following {f['target']}")
    # 2026-12-12 (pursuit-5): the vehicle stopped, and one leg to the same point was flown and failed 25 times in
    # 16 s, each tried again at the next tick. After FOLLOW_FAILS_MAX failed legs in a row the follow ends and the
    # model is asked, told so.
    if core.last.get("skill") == "FOLLOW_WAYPOINTS" and core.last.get("result") not in ("succeeded", "aborted") \
            and f.get("_seen_last") is not core.last:
        f["failed_in_row"] = f.get("failed_in_row", 0) + 1
    elif core.last.get("result") == "succeeded":
        f["failed_in_row"] = 0
    f["_seen_last"] = core.last
    if f.get("failed_in_row", 0) >= FOLLOW_FAILS_MAX:
        core.following = None
        core.last = {"result": f"following {f['target']}: the leg to {f.get('aimed_at')} failed "
                               f"{f['failed_in_row']} times in a row ({core.last.get('why') or core.last.get('result')}); "
                               f"followed {round(now - f['since'])} s", "target": f["target"], **eyes}
        return None
    return _follow_step(core, belief, f"following {f['target']}")


def _follow_step(core: NavCore, belief: BeliefState, reason: str) -> Decision:
    """One step of a follow: fly to the point beside the vehicle when it has moved (re-aimed mid-leg if need be),
    else hold a step where it is. A leg the team's check refuses now is not flown: a step is held, and tried again."""
    from .pursuit import FOLLOW_STEP_S
    me, f = belief.self_, core.following
    params = {"target": f["target"], "speed_mps": f["speed_mps"], "side": f["side"], "distance_m": f["distance_m"]}
    goal, problems = core.follow_goal(params, me)
    f["aimed"] = me.updated_at
    why = "; ".join(problems) if problems else "its place is not known"
    if goal is not None:
        on_its_way = core.stage == FLYING and me.current_skill is not None
        go = {"target": goal, "speed_mps": f["speed_mps"],
              **({"altitude_m": f["altitude_m"]} if f["altitude_m"] is not None else {})}
        if on_its_way and f["aimed_at"] is not None and math.dist(goal, f["aimed_at"]) < FOLLOW_REAIM_M:
            # 2026-12-14 (pursuit-26): a leg checked clear when it began is checked again on the way, against where the
            # teammates are now. Drone1's leg at 12 m/s, 33 m down to 14 m, ran 8 m past its end to directly under
            # Drone2, which had stopped there meanwhile at 26.5 m; CarlaAir snapped them together for the rest of the take.
            mates = tuple(core.team.mates()) if core.team is not None else ()
            refused = core.check("go_to", {**go, "target": list(f["aimed_at"])}, belief)
            if not any(m in p for p in refused for m in mates):
                return Decision.carry_on(reason=f"procedure: {reason}: on its way")
            why = "on the way, a teammate came near the leg: " + "; ".join(refused)
            f["refused_in_row"] = f.get("refused_in_row", 0) + 1
            f["held"] += 1
            f["held_why"] = why
            decision = core.execute("hold", {"duration_s": FOLLOW_STEP_S}, belief,
                                    f"{reason}: stopped on the way ({why[:160]})")
            core.flown.pop()
            core.following = f
            return decision
        if math.hypot(goal[0] - me.x, goal[1] - me.y) <= ARRIVED_M:
            why = "already at the point beside it"
        else:
            refused = core.check("go_to", go, belief)
            if not refused:
                decision = core.execute("go_to", go, belief, reason)
                core.flown.pop()                          # a leg of the follow, not a choice of its own
                core.following = f                        # execute's go_to does not end the follow it is a leg of
                f["aimed_at"], f["legs"] = goal, f["legs"] + 1
                f["refused_in_row"] = 0
                return decision
            why = "; ".join(refused) if isinstance(refused, (list, tuple)) else str(refused)
            # 2026-12-14 (pursuit-21): 11 legs in a row refused, each "at 12 m/s a climb to 37 m runs on past the 40 m
            # ceiling", the drone holding 4-s steps all the while. After FOLLOW_FAILS_MAX refused legs in a row the
            # follow ends and the model is asked, told why and at which of its speeds the leg is clear now.
            f["refused_in_row"] = f.get("refused_in_row", 0) + 1
            if f["refused_in_row"] >= FOLLOW_FAILS_MAX:
                clear = [sp for sp in core.mission.speeds_mps
                         if not core.check("go_to", {**go, "speed_mps": sp}, belief)]
                # 2026-12-14 (pursuit-28): Drone1's "left, 20 m" lay in a building's clearance; told only that it was
                # refused, it chose left again twice. Which sides of the vehicle are clear now, at its speed: facts.
                sides_clear = []
                for side in ("left", "right", "behind", "ahead"):
                    for dist in sorted({float(f["distance_m"]), 10.0}):
                        g, probs = core.follow_goal({**params, "side": side, "distance_m": dist}, me)
                        if g is not None and not probs and not core.check("go_to", {**go, "target": g}, belief):
                            sides_clear.append({"side": side, "distance_m": dist})
                core.following = None
                core.last = {"result": f"following {f['target']} stopped: {f['refused_in_row']} legs in a row "
                                       f"refused by the check ({why}); followed {round(me.updated_at - f['since'])} s",
                             "target": f["target"], "leg_clear_now_at_speeds_mps": clear,
                             "sides_clear_now_at_your_speed": sides_clear}
                return None
    # Why it held (2026-12-14, pursuit-20: Drone1 held 4-s steps from 118 to 240 s, 128 m from T1, the log saying only
    # "holding a step"): the reason is kept, for the record and for the model when the follow ends.
    f["held"] += 1
    f["held_why"] = why
    decision = core.execute("hold", {"duration_s": FOLLOW_STEP_S}, belief, f"{reason}: holding a step ({why[:160]})")
    core.flown.pop()
    core.following = f
    return decision


def _waiting(core: NavCore, belief: BeliefState) -> Decision | None:
    """A wait_for under way (2026-11-26): while its hold step flies, carry on; when a step ends, fly the route if the
    team's check now clears it -- the model's own choice, made when it chose to wait -- else hold another step; when
    its time is up, or the drone is not where a wait leaves it, the model is asked (None), told how the wait went.

    Why: in 84169 the model chose 415 holds of 10-30 s, each followed by another 10 s ask, mostly because the place
    it wanted was blocked by a teammate's route. A wait asks once and goes the moment the way is clear."""
    me, w = belief.self_, core.waiting
    if not me.airborne or core.ended or not core.remaining() and w["target"] != HOME:
        core.waiting = None
        return None
    if core.stage in BUSY and me.current_skill is not None:
        return Decision.carry_on(reason=f"procedure: waiting for the route to {w['target']}")
    params = {"target": w["target"], "speed_mps": w["speed_mps"]}
    tool = "return_home" if w["target"] == HOME else "go_to"
    if tool == "return_home":
        params = {"speed_mps": w["speed_mps"]}
    waited = round(me.updated_at - w["since"])
    if not core.check(tool, params, belief):
        core.waiting = None
        decision = core.execute(tool, params, belief, f"waited {waited} s for the route: clear")
        core.last = {"result": f"waited {waited} s; the route to {w['target']} cleared and it was flown",
                     "target": w["target"]}
        return decision
    if me.updated_at >= w["until"] - 1e-9:
        core.waiting = None
        core.last = {"result": f"waited {waited} s for the route to {w['target']}; still blocked", "target": w["target"]}
        return None
    return core.execute("hold", {"duration_s": WAIT_STEP_S}, belief, f"waiting for the route to {w['target']}")
