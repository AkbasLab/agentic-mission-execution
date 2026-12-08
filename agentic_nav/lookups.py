"""The look-ups a drone's model may make before it answers, served over MCP (NAV-04 arm C, 2026-12-07).

    server = lookup_server(lambda: (core, belief))     # the drone's book and what it believes NOW
    client = McpClient(LocalTransport(server)); client.initialize()

Two tools, both READ ONLY: neither moves a drone, reserves anything, ranks a choice or says what to do.

    points_within_sight(of)   of: a spot or place id, a teammate's id, or [x, y] -> clear points within sight of it
                              (as board's points_to_see_it_from: `search.viewpoints`, clear of every teammate in the air)
    route_to(target)          target: a spot or place id, "home", or [x, y] -> the planned route from here: length,
                              time, legs, battery cost, and why it would be refused when the answer is acted on -- the
                              row "routes"."from_here_to" gives a spot

WHY (NAV-02 Finding 8). In every miss the truck's spot was shown blocked to the teammates, and none chose a point beside
it. Talk mode gives no such points, and tells the model not to measure distances from coordinates. Arm C gives no
points either: it lets the model ASK for them, and asks whether it does.

Answers are computed on the world as it is when the look-up is made: the drone has waited its thinking time for each
ask before (`NavPolicy`), as for an answer.
"""

from __future__ import annotations

import json
import math
from typing import Any, Callable

from .mcp_lite import McpServer, Tool

__all__ = ["LOOKUP_TOOLS", "lookup_server", "route_rows", "ollama_tools", "MAX_LOOKUPS"]

MAX_LOOKUPS = 3                 # look-ups per choice; then the drone answers

_PLACE_OR_POINT = {"description": "a spot or place id such as \"P12\", or a point [x, y]",
                   "anyOf": [{"type": "string"},
                             {"type": "array", "items": {"type": "number"}, "minItems": 2, "maxItems": 2}]}

LOOKUP_TOOLS = {
    "points_within_sight": (
        "Clear points within sight of a spot, a teammate or a point: each is within you_see_it_within_m of it and at "
        "least 10 m across from every teammate in the air, so a drone may go_to it and wait there.",
        {"type": "object", "properties": {"of": {**_PLACE_OR_POINT, "description":
                                                  "a spot or place id, a teammate's id such as \"Drone2\", or [x, y]"}},
         "required": ["of"], "additionalProperties": False}),
    "route_to": (
        "The planned route from where you are to a spot, home, or a point [x, y]: its length, time and battery cost, "
        "and, if it would be refused when your answer is acted on, why.",
        {"type": "object", "properties": {"target": {**_PLACE_OR_POINT, "description":
                                                      "a spot or place id, \"home\", or [x, y]"}},
         "required": ["target"], "additionalProperties": False}),
}


def _target(value: Any) -> Any:
    """A place id, or [x, y] -- also as the text "[x, y]" or "x, y", which models often send for an array."""
    if isinstance(value, str):
        s = value.strip()
        if s.startswith("[") or ("," in s and not s[:1].isalpha()):
            try:
                v = json.loads(s if s.startswith("[") else f"[{s}]")
            except ValueError:
                raise ValueError(f"{value!r} is neither an id nor [x, y]") from None
            value = v
        else:
            return s
    if isinstance(value, (list, tuple)) and len(value) == 2 and all(
            isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) for v in value):
        return [float(value[0]), float(value[1])]
    raise ValueError(f"{value!r} is neither an id nor [x, y]")


def route_rows(core: Any, belief: Any, targets: list[Any]) -> dict[str, dict[str, Any]]:
    """The route to each target (a place id, "home" or [x, y]) as `options` and `blocked_now` give a spot's: length,
    time, legs, battery cost, and (with show_blocked) why it would be refused when the answer is acted on. Keyed as
    the planner labels the target. Asked quietly: nothing is reserved or counted."""
    from .nav_core import ARRIVED_M, HOME, NoRouteError
    from .nav_policy import _costed
    me, mission = belief.self_, core.mission
    shown = getattr(core, "show_blocked", False) and core.team is not None
    ahead = getattr(core, "blocked_lookahead_s", 0.0)
    key = "blocked_when_answered" if ahead > 0 else "blocked_now"
    out: dict[str, dict[str, Any]] = {}
    if shown:
        core.team.quiet = True
    try:
        for t in targets:
            label, goal, problems = core._goal(t, None, me)
            if label in out:
                continue
            if problems or goal is None:
                out[label] = {"reachable": False, "why": "; ".join(problems) or "no such place"}
                continue
            if math.dist((me.x, me.y, me.altitude_m), goal) <= ARRIVED_M:
                out[label] = {"reachable": True, "here": True, "route_m": 0.0, "time_s": 0.0}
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
                    reason = core.team.conflict(r, float(speed), me.updated_at + ahead, home=t == HOME)
                    if reason is not None:
                        why.setdefault(reason, []).append(float(speed))
                if why:
                    row[key] = [{"at_mps": sorted(s), "why": reason} for reason, s in why.items()]
            out[label] = row
    finally:
        if shown:
            core.team.quiet = False
    return out


def lookup_server(now: Callable[[], tuple[Any, Any]]) -> McpServer:
    """The two look-ups for one drone; `now()` gives its book and its belief at the moment of the look-up."""
    from .search import Search, viewpoints

    def points_within_sight(args: dict[str, Any]) -> dict[str, Any]:
        core, belief = now()
        of = _target(args.get("of"))
        spec = core.search.spec if getattr(core, "search", None) is not None else Search()
        if isinstance(of, list):
            xy = (of[0], of[1])
        elif of in core.places:
            xy = (core.places[of].x, core.places[of].y)
        elif core.team is not None and of in core.team.mates():
            s = core.team.mates()[of]
            if s.get("x") is None:
                raise ValueError(f"where {of} is has not been heard yet")
            xy = (s["x"], s["y"])
        else:
            raise ValueError(f"{of!r} is not a spot, a place or a teammate")
        points = viewpoints(core, xy, spec)
        return {"of": args.get("of"), "at": [round(xy[0], 1), round(xy[1], 1)], "within_m": spec.sight_m,
                "points": points, **({} if points else {"note": "no clear point within sight now"})}

    def route_to(args: dict[str, Any]) -> dict[str, Any]:
        core, belief = now()
        if not belief.self_.airborne:
            raise ValueError("routes are planned from the air: take off first")
        target = _target(args.get("target"))
        label, row = next(iter(route_rows(core, belief, [target]).items()))
        return {"target": label, **row}

    handlers = {"points_within_sight": points_within_sight, "route_to": route_to}
    return McpServer("auv-lookups", "1", {n: Tool(d, s, handlers[n]) for n, (d, s) in LOOKUP_TOOLS.items()})


def ollama_tools(listed: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """MCP's tools/list as Ollama's chat `tools` (its function-calling form)."""
    return [{"type": "function", "function": {"name": t["name"], "description": t.get("description", ""),
                                              "parameters": t["inputSchema"]}} for t in listed]
