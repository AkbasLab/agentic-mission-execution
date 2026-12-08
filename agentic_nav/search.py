"""A team SEARCH: find something hidden in the town, together (2026-12-04).

    mission = load_mission("agentic_nav/missions/team_search.toml")      # a patrol with a [search] table
    run = fly_nav_team_on_mock(nav, mission, 4, "llm", ask, search_seed=3)

WHY. The patrol shows THAT the model coordinates, but it is a problem a plain rule already solves well (visit what
has waited longest), so the model has little room to plan: in six towns it made 58-99 % of the rule's visits
(finding 18). A search needs the team to divide the town, tell each other what it has covered, and converge when
one finds the thing: where a rule does worse, and where teamwork shows. Aditya, 2026-12-04: "we want to see the
creativity or intelligence in team work, collaboration and smart planning".

THE MISSION is a patrol in all its machinery -- places (here: SEARCH SPOTS, 30 m apart), the radio, the battery,
the guardian, the clock (`patrol_s`: the time the search may take) -- with a `[search]` table:

    what      what is hidden, in words ("a red truck")
    sight_m   a drone sees it when it flies within this of it, across, at any height (default 20)
    info      what each drone knows of the others' search: "board" (every teammate's searched spots and
              sightings, as they happen), "talk" (only what teammates SAY; their positions and batteries, not
              where they have searched or are going), "none" (positions only, and no messages at all),
              "talk_points" (talk, plus clear points beside any hovering teammate, 2026-12-05), "talk_plan"
              (talk_points, after a planning round: before take-off each drone in turn SAYS its plan, 2026-12-06)

THE THING is placed at one spot, chosen by a seed (`pick_truck`); no drone is told where. It is one of the study's
own targets (`team.team_scenario(..., truck=)`): each drone's sensors report it the moment its flown path comes
within sight_m -- the study's detection rule, exact on the mock's path and on the live poller's -- and the drone's
agent hears a TARGET_DETECTED event at once.

THE END. The search is over when a SECOND drone has seen it too (`SearchLog`): every drone's book is then ended
("search over"), and they go home and land. A spot is searched when a drone arrives at it (an arrival, as a
patrol's visit). MET: found, confirmed, every drone home and finished, nothing touched, batteries above reserve.

THE RULE team (`search_pick`), the baseline, always reads the board: the quickest unsearched spot no teammate is
flying to; once the thing is seen, the finder goes to its spot and holds there, the nearest other drone goes to
confirm, and the rest go home.
"""

from __future__ import annotations

import math
import random
import threading
from dataclasses import dataclass
from typing import Any

__all__ = ["Search", "SearchLog", "SEARCH_INFO", "pick_truck", "search_system", "search_view", "search_pick",
           "searched_spots", "ROUTES_SHOWN"]

SEARCH_INFO = ("board", "talk", "none", "talk_points", "talk_plan")
POINTS = ("talk_points", "talk_plan")   # the modes that show clear points beside a hovering teammate
BESIDE_N = 4                   # talk_points: at most this many clear points shown beside each hovering teammate
ROUTES_SHOWN = 8               # routes shown to the model: to this many of the quickest spots left, and home
HOLD_S = 10.0
VIEW_M = 14.0                  # a viewpoint: this far from the thing, inside sight_m, and clear of a finder over it
VIEW_APART_M = 10.0            # ... and at least this far across from any teammate waiting there (team.CLEAR_M)


FINDER = ("over", "near")      # where the finder is told to wait (NAV-04 arm A, 2026-12-07)


@dataclass(frozen=True)
class Search:
    """What a search is for, how near a drone must come to see it, and what each drone knows of the others.

    Two keys for the confirmation study (NAV-04, 2026-12-07; NAV-02 Finding 8: in every miss so far the finder held
    over the thing, its spot was shown blocked to every teammate, and none chose a point beside it):

        finder        "over" (as before: the finder goes to the thing's spot and holds over it) or "near" (it stays
                      within sight of it and leaves the spot free; where it waits is its own choice) -- arm A
        point_routes  the points shown for confirming (talk_points, talk_plan: `points_beside_teammates`) also get a
                      row in "routes"."from_here_to", as a spot has: length, time, battery, and whether it is blocked
                      when answered -- arm B. Nothing is ranked or recommended.

    Both default to what every earlier run had, and are recorded only when set otherwise."""
    what: str = "a red truck"
    sight_m: float = 20.0
    info: str = "board"
    finder: str = "over"
    point_routes: bool = False
    lookups: bool = False        # NAV-04 arm C: the model may look things up over MCP before it answers (`lookups.py`)

    def __post_init__(self) -> None:
        if not self.what.strip():
            raise ValueError("a search says what it is for")
        if not self.sight_m > 0:
            raise ValueError(f"sight_m is positive, not {self.sight_m}")
        if self.info not in SEARCH_INFO:
            raise ValueError(f"info is one of {SEARCH_INFO}, not {self.info!r}")
        if self.finder not in FINDER:
            raise ValueError(f"finder is one of {FINDER}, not {self.finder!r}")
        if self.point_routes and self.info not in POINTS:
            raise ValueError(f"point_routes is for the modes that show points beside teammates {POINTS}, "
                             f"not {self.info!r}")

    def as_json(self) -> dict[str, Any]:
        out: dict[str, Any] = {"what": self.what, "sight_m": self.sight_m, "info": self.info}
        if self.finder != "over":
            out["finder"] = self.finder
        if self.point_routes:
            out["point_routes"] = True
        if self.lookups:
            out["lookups"] = True
        return out


SHUFFLE_SEED = 2026            # the one order the spots are taken in, seed after seed


def pick_truck(targets: tuple[str, ...] | list[str], seed: int) -> str:
    """The spot the thing is hidden at, by the seed alone: seed k takes the k-th spot of ONE fixed shuffle of them
    all, so seeds 0 to n-1 hide it at n different spots (a plain random choice put it at P16 for seeds 3 and 4)."""
    order = sorted(targets)
    random.Random(SHUFFLE_SEED).shuffle(order)
    return order[seed % len(order)]


class SearchLog:
    """Who has seen the thing, and when: the ground truth of the search, shared by the team's books (thread-safe).
    The first sighting is the find; a sighting by ANOTHER drone confirms it and ends the search for everyone."""

    def __init__(self, spec: Search, spot: str, xy: tuple[float, float], start: float = 0.0) -> None:
        self.spec, self.spot, self.xy, self.start = spec, spot, (float(xy[0]), float(xy[1])), start
        self.lock = threading.Lock()
        self.sightings: dict[str, dict[str, float]] = {}
        self.found: tuple[str, float] | None = None
        self.confirmed: tuple[str, float] | None = None
        self.cores: list[Any] = []

    def saw(self, drone: str, at: float, x: float, y: float) -> None:
        with self.lock:
            if drone in self.sightings:
                return
            self.sightings[drone] = {"at": at, "x": x, "y": y}
            if self.found is None:
                self.found = (drone, at)
                return
            if self.confirmed is not None or drone == self.found[0]:
                return
            self.confirmed = (drone, at)
            why = f"the search is over: {self.spec.what} found by {self.found[0]} and confirmed by {drone}"
            cores = list(self.cores)
        for core in cores:
            core.end_early(why)

    @property
    def over(self) -> bool:
        return self.confirmed is not None

    def as_json(self) -> dict[str, Any]:
        rel = (lambda t: None if t is None else round(t - self.start, 1))
        return {**self.spec.as_json(), "truck_spot": self.spot, "truck_xy": [round(v, 1) for v in self.xy],
                "found_by": self.found[0] if self.found else None, "found_at_s": rel(self.found[1]) if self.found else None,
                "confirmed_by": self.confirmed[0] if self.confirmed else None,
                "confirmed_at_s": rel(self.confirmed[1]) if self.confirmed else None,
                "sightings": {d: {"at_s": rel(s["at"]), "x": round(s["x"], 1), "y": round(s["y"], 1)}
                              for d, s in sorted(self.sightings.items())}}


# ----------------------------------------------------------------- what a drone knows

def searched_spots(core: Any, team: bool) -> dict[str, list[str]]:
    """spot -> who has searched it (arrived at it): "you", and with `team` every teammate as the board has it."""
    out: dict[str, list[str]] = {}
    for n in core.mission.targets:
        if core.visits.get(n):
            out.setdefault(n, []).append("you")
    if team and core.team is not None:
        for mate, status in sorted(core.team.mates().items()):
            for n in status.get("visits", {}):
                if n in core.mission.targets:
                    out.setdefault(n, []).append(mate)
    return out


def _nearest_spot(core: Any, x: float, y: float) -> str:
    return min(core.mission.targets, key=lambda n: (math.hypot(core.places[n].x - x, core.places[n].y - y), n))


def _seen_by_mates(core: Any) -> dict[str, dict[str, Any]]:
    """Teammates' sightings as the board has them ("board" only)."""
    out = {}
    if core.team is not None:
        for mate, status in sorted(core.team.mates().items()):
            s = status.get("sighted")
            if isinstance(s, dict):
                out[mate] = s
    return out


def viewpoints(core: Any, xy: tuple[float, float], spec: Search) -> list[list[float]]:
    """Points to see the thing from without crowding a drone already over it (2026-12-04, the first rule search:
    the nearest drone went to confirm, and the team check refused it the spot itself, a teammate waiting there;
    it held for good). VIEW_M from it in the eight directions, wherever the map lets a drone arrive and no teammate
    in the air is within VIEW_APART_M across. Each is within sight_m: arriving there confirms."""
    from .places import hover_altitude
    r = min(VIEW_M, spec.sight_m - 2.0)
    mates = [(s["x"], s["y"]) for s in (core.team.mates().values() if core.team is not None else [])
             if s.get("airborne")]
    out = []
    for k in range(8):
        a = k * math.pi / 4
        x, y = round(xy[0] + r * math.cos(a), 1), round(xy[1] + r * math.sin(a), 1)
        if hover_altitude(core.nav, x, y) is None:
            continue
        if any(math.hypot(x - mx, y - my) < VIEW_APART_M for mx, my in mates):
            continue
        out.append([x, y])
    return out


def points_beside_teammates(core: Any, spec: Search) -> dict[str, list[list[float]]]:
    """talk_points (2026-12-05): clear points within sight of each teammate hovering in the air -- the geometry the
    board gives its drones, for any teammate, saying nothing of what it has seen. In talk mode a drone told of a
    find tried to fly onto the finder's spot, was refused, and drifted off (87597): working out a point beside it
    needs coordinates the model is told not to measure. Up to BESIDE_N each, as `viewpoints` finds them."""
    if core.team is None:
        return {}
    out = {}
    for mate, s in sorted(core.team.mates().items()):
        if s.get("airborne") and _generic(s.get("doing")) == "hovering" and s.get("x") is not None:
            pts = viewpoints(core, (s["x"], s["y"]), spec)[:BESIDE_N]
            if pts:
                out[mate] = pts
    return out


POINT_ROUTES_NOTE = ("Rows named \"[x, y]\" are the points in \"search\".\"points_beside_teammates\", planned as a spot "
                     "is: to fly to one, go_to with target [x, y].")


def point_routes(core: Any, belief: Any, points: list[list[float]]) -> dict[str, dict[str, Any]]:
    """NAV-04 arm B (2026-12-07): the route to each point shown for confirming, as `options` and `blocked_now` give a
    spot's -- length, time, legs, battery cost, and (with show_blocked) why it would be refused when the answer is
    acted on. Keyed "[x, y]", as the planner labels a point. Asked quietly: nothing is reserved or counted.

    Why: in the talk_plan misses the points were shown in 226 of the teammates' 246 asks after the find and never
    taken; every choice was a row of "routes"."from_here_to", and the points were bare coordinates (NAV-02 Finding 8)."""
    from .nav_core import ARRIVED_M, NoRouteError
    from .nav_policy import _costed
    me, mission = belief.self_, core.mission
    shown = getattr(core, "show_blocked", False) and core.team is not None
    ahead = getattr(core, "blocked_lookahead_s", 0.0)
    key = "blocked_when_answered" if ahead > 0 else "blocked_now"
    out: dict[str, dict[str, Any]] = {}
    if shown:
        core.team.quiet = True
    try:
        for p in points:
            label, goal, problems = core._goal(p, None, me)
            if label in out or problems or goal is None or math.dist((me.x, me.y, me.altitude_m), goal) <= ARRIVED_M:
                continue
            try:
                route = core._route(me, goal, mission.speed_mps)
            except NoRouteError as exc:
                out[label] = {"reachable": False, "why": str(exc)}
                continue
            legs = list(zip([(me.x, me.y, me.altitude_m)] + route[1:], route[1:]))
            row = _costed(mission, {"reachable": True, "route_m": round(sum(math.dist(a, b) for a, b in legs), 1),
                                    "time_s": round(core._seconds(legs, mission.speed_mps), 1), "legs": len(legs)})
            if shown:
                why: dict[str, list[float]] = {}
                for speed in mission.speeds_mps:
                    try:
                        r = core._route(me, goal, float(speed))
                    except NoRouteError:
                        continue
                    reason = core.team.conflict(r, float(speed), me.updated_at + ahead)
                    if reason is not None:
                        why.setdefault(reason, []).append(float(speed))
                if why:
                    row[key] = [{"at_mps": sorted(s), "why": reason} for reason, s in why.items()]
            out[label] = row
    finally:
        if shown:
            core.team.quiet = False
    return out


def confirmer(core: Any, belief: Any, finder: str, xy: tuple[float, float]) -> str | None:
    """Who of the rule team confirms a teammate's sighting: the nearest drone in the air and not on its way home;
    if none is, the nearest on the ground (it takes off). The same answer from every drone's book, so no two
    defer to each other: in the first rule searches each drone deferred to a nearer one already on its way home,
    and nobody came (seed 3, 2026-12-04)."""
    me = belief.self_
    mine = core.team.drone if core.team is not None else me.vehicle_id
    rows = {mine: {"x": me.x, "y": me.y, "airborne": bool(me.airborne), "home": bool(core.going_home)}}
    for m, s in (core.team.mates().items() if core.team is not None else []):
        rows[m] = {"x": s["x"], "y": s["y"], "airborne": bool(s.get("airborne")),
                   "home": bool((s.get("flying") or {}).get("home"))}
    rows.pop(finder, None)
    for pool in ([m for m, r in rows.items() if r["airborne"] and not r["home"]],
                 [m for m, r in rows.items() if not r["airborne"]]):
        if pool:
            return min(pool, key=lambda m: (math.hypot(rows[m]["x"] - xy[0], rows[m]["y"] - xy[1]), m))
    return None


GENERIC = {"flying": "flying", "hovering": "hovering", "holding": "hovering", "on its pad": "on its pad",
           "landed on its pad": "on its pad", "charging on its pad": "on its pad", "taking off": "taking off",
           "landing": "landing", "over its pad": "over its pad"}


def _generic(doing: Any) -> Any:
    """What a teammate is doing, without where it is going or which spot it is at ("talk" and "none")."""
    if not isinstance(doing, str):
        return doing
    for k, v in GENERIC.items():
        if doing.startswith(k):
            return v
    return "flying"


def search_view(core: Any, context: dict[str, Any], belief: Any) -> dict[str, Any]:
    """The patrol's context made a search's: the spots, what is left, what is known of the thing; routes only to the
    quickest ROUTES_SHOWN spots left and home (42 spots' every route would not fit the model's context); and, unless
    the board is shared, nothing of where teammates have searched or are going."""
    log, me, now = core.search, belief.self_, belief.self_.updated_at
    spec = log.spec
    board = spec.info == "board"
    searched = searched_spots(core, board)
    left = [n for n in core.remaining()]
    routes = context.get("routes", {})
    table = routes.get("from_here_to", {})
    reachable = sorted((n for n in left if (table.get(n) or {}).get("reachable")),
                       key=lambda n: (table[n].get("time_s", 1e9), n))
    shown = set(reachable[:ROUTES_SHOWN])
    patrol = context.pop("patrol", {})
    search: dict[str, Any] = {
        "looking_for": spec.what, "you_see_it_within_m": spec.sight_m,
        "search_time_left_s": patrol.get("patrol_time_left_s"), "at_spot": patrol.get("at_place"),
        "spots_searched_by_you": sorted(n for n, who in searched.items() if "you" in who),
        "spots_left": len(left), "battery": patrol.get("battery")}
    if board:
        search["spots_searched_by_team"] = {n: who for n, who in sorted(searched.items())}
    mine = getattr(core, "sighted", None)
    if mine is not None:
        spot = _nearest_spot(core, mine["x"], mine["y"])
        search["you_see_it"] = {"x": round(mine["x"], 1), "y": round(mine["y"], 1), "spot": spot,
                                "seen_s_ago": round(now - mine["at"])}
        shown.add(spot)
    if board:
        seen = {}
        for mate, s in _seen_by_mates(core).items():
            spot = _nearest_spot(core, s["x"], s["y"])
            seen[mate] = {"x": round(s["x"], 1), "y": round(s["y"], 1), "spot": spot, "seen_s_ago": round(now - s["at"])}
            shown.add(spot)
        if seen:
            search["seen_by_teammates"] = seen
    if mine is None and board and search.get("seen_by_teammates"):
        where = next(iter(search["seen_by_teammates"].values()))   # points to see it from, beside the finder
        search["points_to_see_it_from"] = viewpoints(core, (where["x"], where["y"]), spec)
    if patrol.get("patrol_over"):
        search["time_up"] = True
    if core.ended:
        search["over"] = core.ended
    context["search"] = search
    context["spots"] = {n: [round(core.places[n].x), round(core.places[n].y)] for n in core.mission.targets}
    context["remaining"] = left
    context.pop("places", None)
    context.pop("other_places_nearby", None)
    if routes:
        routes["from_here_to"] = {k: v for k, v in table.items() if k in shown or k == "home"}
        routes.pop("between", None)
        routes["note"] = (f"Routes to the {ROUTES_SHOWN} quickest spots left, to any spot where it has been seen, "
                          "and home. Any spot may be chosen; the planner finds the route.")
    if not board and "team" in context:
        for row in context["team"].values():
            for k in ("flying_to", "at_place", "plan", "claim"):
                row.pop(k, None)
            if "doing" in row:
                row["doing"] = _generic(row["doing"])
    if spec.info in POINTS:
        beside = points_beside_teammates(core, spec)
        if beside:
            search["points_beside_teammates"] = beside
            if spec.point_routes and routes and me.airborne:
                rows = point_routes(core, belief, [p for pts in beside.values() for p in pts])
                if rows:
                    routes["from_here_to"].update(rows)
                    routes["points_note"] = POINT_ROUTES_NOTE
    if spec.info == "none":
        context.pop("messages", None)
    if getattr(core, "plan_round", False) and getattr(core, "opening", False) and core.team is not None:
        search["planning_round"] = planning_note(core)
    return context


def planning_note(core: Any) -> str:
    """talk_plan's opening (2026-12-06): whose turn it is, who has spoken, who will hear. What each planned is only
    in the words it sent ("messages"); nothing here says how to divide the town."""
    waiting = core.unplanned_before()
    heard = [m for m in core.plan_order if m not in waiting]
    after = [m for m in core.team.mates_of if m not in core.plan_order]
    return ("Before anyone takes off, the team plans the search: each drone in turn says its plan to the team in "
            "\"say\". It is your turn now: say your plan to the team, then take_off. "
            + (f"Already spoken: {', '.join(heard)} (their words are in \"messages\"). " if heard else
               "" if waiting else "You speak first. ")
            + (f"Not heard from: {', '.join(waiting)}. " if waiting else "")
            + (f"Still to speak after you: {', '.join(after)}; they will hear you." if after else "You speak last."))


# ----------------------------------------------------------------- what it is told

def _max_lookups() -> int:
    from .lookups import MAX_LOOKUPS
    return MAX_LOOKUPS


WHEN_OVER = (                  # where the finder waits, as every run before NAV-04 was told
    "- WHEN YOU SEE IT, \"search\".\"you_see_it\" says where, and the spot it is at. Stay with it (go_to that "
    "spot, then\n  hold) until a second drone has seen it too: the search is over only when two drones have "
    "seen it.\n"
    "- TO CONFIRM a sighting, a second drone must come within you_see_it_within_m of it. The finder holds over "
    "its spot,\n  and a drone may not wait over or beside a teammate: go_to an [x, y] point beside it instead")
WHEN_NEAR = (                  # NAV-04 arm A: within sight, the spot left free; where to wait is the finder's choice
    "- WHEN YOU SEE IT, \"search\".\"you_see_it\" says where, and the spot it is at. Stay within sight of it "
    "(within\n  you_see_it_within_m of it: where you are when you see it is) until a second drone has seen it too, "
    "and leave\n  its spot free for the one who confirms: where you wait is yours to choose. The search is over only "
    "when two\n  drones have seen it.\n"
    "- TO CONFIRM a sighting, a second drone must come within you_see_it_within_m of it. The finder waits within "
    "sight of\n  it, and a drone may not wait over or beside a teammate: go_to its spot if that is clear, or an "
    "[x, y] point\n  beside it")


LOOKUP_RULE = (                # NAV-04 arm C: what the look-ups are, and what they cost; nothing on when to use them
    "- LOOK THINGS UP. Before you answer you may call the look-up tools, at most {n} times for one choice. Each "
    "takes the\n  same thinking time as an answer, waited where you are. points_within_sight(of) gives clear points "
    "within sight of\n  a spot, a teammate or [x, y]; route_to(target) gives the planned route to a spot, home or "
    "[x, y], and whether it\n  would be refused. Then answer with ONE JSON object, as above.\n")


def search_system(info: str, finder: str = "over", lookups: bool = False) -> str:
    """The model's standing instructions for a search, by what it knows of its teammates; `finder` "near" (NAV-04 arm
    A, 2026-12-07) changes only the two lines on where the finder waits. With "over" the text is as before, byte for
    byte."""
    from .nav_core import PARAMS, PATROL_TOOLS
    say = info != "none"
    answer = ('{"situation_assessment": "<one sentence>", "plan": ["<spot>", ...], "selected_tool": "<one tool>",\n'
              ' "parameters": {...}, "confidence": <0..1>, "reason_code": "<SHORT_CODE>"'
              + (',\n "say": [{"to": "team" or "<drone id>", "text": "<a short message>"}]}' if say else "}"))
    tools = "\n".join(f"  {t}({', '.join(f'{k}: {v}' for k, v in PARAMS[t].items())})" for t in PATROL_TOOLS)
    if info == "board":
        team = (
            "- THE TEAM. \"team\" in your context is what you know of each teammate: where it is, what it is doing, "
            "where it is\n  flying to, its battery, and how old that news is. \"search\".\"spots_searched_by_team\" "
            "says which spots each drone\n  has searched, and \"search\".\"seen_by_teammates\" says where a teammate "
            "has seen what you are looking for.\n"
            "- TALK TO EACH OTHER. \"say\" sends a short message to the whole team (\"to\": \"team\") or to one drone. "
            "Use it to\n  divide the town between you, to say what you will search, to ask for something, to answer. "
            "\"messages\" in\n  your context is what teammates have sent you. Leave \"say\" out, or empty, when you "
            "have nothing to say.\n")
    elif info in ("talk", "talk_points", "talk_plan"):
        team = (
            "- THE TEAM. \"team\" in your context says where each teammate is, its battery, and how old that news is "
            "-- but NOT\n  which spots it has searched or where it is going, and not whether it has seen what you are "
            "looking for:\n  you know those only if it tells you.\n"
            "- TALK TO EACH OTHER. \"say\" sends a short message to the whole team (\"to\": \"team\") or to one drone. "
            "Use it to\n  divide the town between you, to say which spots you have searched or will search, and above "
            "all to tell\n  the team when you see what you are looking for, and where. \"messages\" in your context "
            "is what teammates\n  have sent you. Leave \"say\" out, or empty, when you have nothing to say.\n")
    else:
        team = (
            "- THE TEAM. \"team\" in your context says where each teammate is, its battery, and how old that news is. "
            "In this\n  mission you cannot talk to each other: no messages are sent or received.\n")
    return (
        "You are the navigator of one drone in a TEAM of drones SEARCHING a town. The mission is the team's: every "
        "drone has a\nnavigator like you, each choosing for its own drone. Nobody gives you orders and you give none: "
        "you work it out\nbetween you.\n\n"
        "You decide WHERE and HOW FAST. You never write a route: a planner that knows every building, tree and pole\n"
        "turns your choice into a clear route at whatever heights are quickest, and a safety guardian checks every\n"
        "command before it can fly. If a choice cannot be flown you are told why, and you choose again.\n\n"
        "Answer with ONE JSON object and nothing else:\n" + answer + "\n\nTools:\n" + tools + "\n\nRules:\n"
        "- Choose only a tool listed under \"tools_now\" in your context.\n"
        "- THE SEARCH. \"search\" says what you are looking for and how close you must come to see it "
        "(you_see_it_within_m:\n  across, at any height). The town is divided into search spots (\"spots\": each "
        "spot's [x, y]). A spot is\n  searched when a drone arrives at it; anything within you_see_it_within_m of "
        "where you fly is seen on the way\n  too. \"remaining\" lists the spots not yet searched"
        + (" by anyone" if info == "board" else " by you") + ". Do not measure distances from coordinates:\n"
        "  \"routes\".\"from_here_to\" gives the planned route length, time and battery cost to the quickest spots "
        "left and\n  home; any spot may be chosen.\n"
        + (LOOKUP_RULE.format(n=_max_lookups()) if lookups else "")
        + (WHEN_OVER if finder == "over" else WHEN_NEAR)
        + (" (\"search\".\"points_to_see_it_from\"\n  lists some, each within sight of it and clear of the finder)"
           if info == "board" else
           " (\"search\".\"points_beside_teammates\" lists, for each teammate hovering\n  in the air, some clear "
           "points within sight of it)" if info in POINTS else ", within sight of where\n  you are told it is")
        + ".\n"
        "- When the search is over (\"search\".\"over\"), or its time is up (\"search\".\"time_up\"), nothing "
        "remains: return_home,\n  and after the landing finish_mission with a short report. finish_mission is in "
        "\"tools_now\" only then.\n"
        "- THE BATTERY IS YOURS TO MANAGE. It drains in the air and charges only while the drone is landed on its "
        "pad at\n  home. Never let it fall below the reserve: before you go anywhere, be sure what is left covers the "
        "way there\n  AND the way home from there. To charge: return_home; the landing follows by itself; then on "
        "the ground choose\n  charge, and take_off when you are ready to go on.\n"
        "- In \"plan\" write the next few spots you mean to search, in order; then choose the tool that begins it.\n"
        + team
        + ("- PLAN TOGETHER FIRST. Before anyone takes off, each drone in turn says its plan to the team "
           "(\"search\".\"planning_round\"\n  says when it is your turn); you hear the plans of those before you.\n"
           if info == "talk_plan" else "") +
        "- KEEPING APART. Drones in the air are kept 10 m from each other, and never within 3 m across of each "
        "other at any\n  height. A flight that would come too near a teammate is refused and you are told which "
        "teammate and when:\n  choose another spot, hold a few seconds and try again, or move out of the way. A "
        "drone going HOME has right of\n  way: its way home is kept only 3.5 m from the others.\n"
        "- Faster is not always better: a faster flight needs more room and its route may be longer.\n"
        "- Give a short reason_code, not an explanation.\n\n"
        "Priorities: keep the drone safe; never run the battery under its reserve; find it, TOGETHER; land at home.")


# ----------------------------------------------------------------- the rule team

def search_pick(core: Any, belief: Any, options: dict[str, Any], can: list[str],
                speed: float) -> tuple[str, dict[str, Any]] | None:
    """The rule's choice in a search, on the board; None: nothing to search here (the rule then goes home)."""
    log, me = core.search, belief.self_
    if log.over or core.ended or core.patrol_left() <= 0:
        return None
    mine = getattr(core, "sighted", None)
    if mine is not None:                                # the finder: to its spot, then hold over it
        spot = _nearest_spot(core, mine["x"], mine["y"])
        if core._at != spot and (options.get(spot) or {}).get("reachable") and not core.check(
                "go_to", {"target": spot, "speed_mps": speed}, belief):
            return "go_to", {"target": spot, "speed_mps": speed}
        return "hold", {"duration_s": HOLD_S}
    seen = _seen_by_mates(core)
    if seen:                                            # found by a teammate: the nearest other drone confirms
        finder, s = next(iter(seen.items()))
        if confirmer(core, belief, finder, (s["x"], s["y"])) == (core.team.drone if core.team else me.vehicle_id):
            for p in sorted(viewpoints(core, (s["x"], s["y"]), log.spec),
                            key=lambda p: (math.hypot(p[0] - me.x, p[1] - me.y), p)):
                if not core.check("go_to", {"target": p, "speed_mps": speed}, belief):
                    return "go_to", {"target": p, "speed_mps": speed}
            return "hold", {"duration_s": HOLD_S}
        return None                                     # another is nearer: home
    if not can:
        return None
    taken = core.claimed()
    return "go_to", {"target": min(can, key=lambda t: (t in taken, options[t]["time_s"], t)), "speed_mps": speed}
