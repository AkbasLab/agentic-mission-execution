"""An LLM as one drone's navigator, in a closed loop: it chooses, the town answers, it chooses again.

    core = NavCore(nav, mission, places)
    policy = NavPolicy(core, RuleNavigator(core), ask)     # ask: the model, injected -- Ollama, echo, scripted
    agent = DroneAgent(brief, sensors, guardian.handle(), policy, validator=guardian.review)
    policy.log                                             # every decision: the context, the replies, the latency

THE LOOP. The agent loop (`agentic_uav.agents.drone_agent`) calls `decide`
when something has happened. What is procedure -- the take-off, carrying on
while a skill flies, the landing over home -- is done without asking
(`nav_core.procedure`). Everything else is the MODEL's:

  1. what the rule navigator would choose is worked out (it changes nothing):
     it is the echo model's answer, and the fallback;
  2. the drone's context is built (`build_context`): the mission's words, where
     it is, how its last choice went, and the route to each place left and
     to home, COMPUTED by the planner -- the model never does arithmetic;
  3. the model is asked, once; a reply that cannot be used (not JSON, not a
     tool, no clear route to where it points) is told why and asked ONCE more;
  4. still unusable, or no reply at all: the rule navigator's choice flies,
     and the fallback is recorded with why;
  5. usable: the tool is executed on the same primitives the rule uses.

Then the guardian (`agentic_uav.safety.guardian`) checks the command, as it
checks every command. A refusal comes back as GUARD_REJECTED with its
reasons, and the model is asked again with them in its context. That, and the
result of every flight, is what makes the loop closed.

LATENCY (the paper's finding, AUV-12F). A large model takes seconds to
answer; the guardian calls a decision stale after two. This policy is built
so that does not matter for a place that does not move: THE MODEL IS ONLY
ASKED WHILE THE DRONE IS HOLDING STILL OR ON THE GROUND. Every asking moment
is the end of a skill, and a drone whose skill has ended hovers where it
was already checked to be clear. While it flies, nobody is asked; the route
it is on was planned and checked before it began. And the route is planned
WHEN THE REPLY ARRIVES, from where the drone then is, not from where it was
when the question was put. So the model's time is spent hovering, and is
measured: every entry in the log carries `latency_s`, the wall-clock seconds
of each ask. What this does NOT cover is a target that moves while the model
thinks; nothing here goes to one.

THINKING TIME (`think_s`, 2026-11-22). On the mock the clock stands still
while the model is asked (`agentic_uav.core.clock`: "A caller that wants it
charged sleeps for it"), so a run never pays for the model's time, and two
drones can never be waiting for it at once. With `think_s` > 0 it is paid:
the ask goes out in the background and the drone waits `think_s` of mission
time for the answer, hovering or on its pad, its battery draining or
charging as it would; its teammates fly on meanwhile, and may be asking too,
so one server can answer several of them at once. A FIXED time, not the
measured one, so that a run is still the same run every time; the measured
seconds are still in `latency_s`. `wait` is the runner's: it lets mission
time pass for this drone and keeps its sensors, its hearing and its
heartbeats going meanwhile, so the choice is checked against the drone as
it is when the answer comes. `think_s` 0, the default, is every run before.

ASKING AHEAD (`ahead_s`, 2026-11-22). Most choices are made on arriving at a
place, and with thinking time paid each would begin with a hover. So, when a
flight to a place is `ahead_s` or less from its end, the model is asked
then: its context is the drone's as it will be on arriving -- there, its
battery less the rest of the leg, the visit counted, every route from there
-- and says so ("asked_ahead"). On arriving the answer is used, after
whatever is left of its `think_s`, if nothing has happened since that bears
on THAT answer: it arrived where and about when it was to, no word or order
came, no teammate has since taken the place it chose, and it can be flown
from where the drone now is. (First built to set an answer aside whenever any
teammate took or left any place: on the four-drone patrol that set aside 145
of 168, nearly all for places the answer did not choose. Narrowed the same
day, at the user's decision.) Otherwise it is set aside, recorded with why
("ahead_unused"), and the model is asked as always. The guardian checks the
choice either way, as it checks every command.

ASKING AHEAD LIVE (2026-12-12). Live drones arrive 8-9 s later than their
route time (weekly item 52), so the mock's rule -- the time left read off the
route's timetable, an arrival within ARRIVAL_SLACK_S of it -- would throw
almost every early answer away. Live (`live_wait`) the time left is the route
still to fly from where the drone IS, at its speed, looked at on every check;
an arrival counts if it is where the answer was asked for, within
LIVE_ARRIVAL_SLACK_S; and an answer not yet in on arriving is waited for with
the drone's tick going on, as every live answer is. Everything else is as on
the mock: a word or an order since the ask, a teammate taking the place it
chose, or an answer that cannot be flown from where the drone is, and it is
set aside and the model asked again. Command and control first.

WHICH NEWS (`ahead_news`, 2026-12-12). "any" (the rule since 11-22): any word
or order heard since the ask sets the answer aside. Live, 7 of 15 were set
aside for teammates' words, every one "DroneN is going to Pxx" about another
place. "place": every order still sets it aside; a word does only if it names
the place the answer chose, or names no place at all. "recheck": every order
still sets it aside; if words came, the model is shown its early answer and
the words and answers again (the same answer keeps it), so which words bear
on it is the model's to judge. Live, "place" used
29 of 32 and 27 of 34 early answers against 11 of 26 for "any"; from 12-12
`scripts/nav_team.py` defaults to "place" (the class still defaults to "any",
so records and mock runs from before read the same).

THE REPLY, one JSON object, read strictly:

    {"situation_assessment": "...", "plan": ["P..", ...], "selected_tool": "...", "parameters": {...},
     "confidence": 0.0-1.0, "reason_code": "SHORT_CODE"}

`plan` is the order it means to visit what is left in, written BEFORE the
tool: somewhere to settle a whole tour, which a reply of one tool has no
room for. It is kept in the model's own memory and in the log, and binds
nothing: only the tool is flown. Added 2026-11-14, with the routes BETWEEN
places in the context (`NavCore.between`), after the real model's first run:
told only the routes from where it was, it flew 1,000 m where 907 m was to
be had.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math
import re
import threading
import time
from typing import Any, Callable

from agentic_uav.agents.belief_state import BeliefState
from agentic_uav.agents.decision import Decision
from agentic_uav.core.events import Event, Trigger

from .battery import leg_cost
from .nav_core import LAYERS_M, FLYING, HOME, PARAMS, PATROL_TOOLS, TOOLS, NavCore, procedure
from .nav_rule import RuleNavigator

__all__ = ["NavPolicy", "build_context", "render", "parse_reply", "reply_for", "reply_schema", "echo_ask",
           "ScriptedAsk", "SYSTEM", "PATROL_SYSTEM", "TEAM_SYSTEM", "TEAM_COMMAND_SYSTEM", "TOP", "SAY", "SILENT_N"]

CORRECTIONS = 1
SILENT_N = 3                    # a PATROL's asks in a row with no reply at all: it is ended, the rule brings it home
#                                 (a visit mission is minutes long: there the rule flies each such choice, to the end)
MEMORY_N = 8
OTHER_PLACES_N = 12
TOP = ("situation_assessment", "plan", "selected_tool", "parameters", "confidence", "reason_code")
SAY = "say"                     # a team's reply may also carry words for teammates: optional, never required
CLAIM = "claim"                 # with --agree: the places this drone takes as its own (2026-11-26)
LAYER = "layer_m"               # with --agree and --layers: the cruising layer this drone takes (0: none)
BID = "bid"                     # with --bid: the opening bids, a number per place to watch (2026-11-27)
FOLLOW_WAYPOINTS = "FOLLOW_WAYPOINTS"  # the skill a flight to a place is flown with (control.skills)
PLAN_SHOWN = 3                  # with shared plans: the first places of a drone's plan shown to its teammates
ARRIVAL_SLACK_S = 2.0           # an answer asked ahead is for an arrival within this of the one foreseen
PLACE_WORD = re.compile(r"\bP\d+\b")
VEHICLE_WORD = re.compile(r"\bT\d+\b")     # a pursued vehicle's id (pursuit.py)   # a place named in words ("Drone2 is going to P07")
LIVE_ARRIVAL_SLACK_S = 20.0     # ... live (2026-12-12): drones arrive 8-9 s off their route time (weekly item 52)

SYSTEM = """You are the navigator of one drone flying over a town. You are given a mission in words and you
carry it out from start to end: you decide where the drone goes next, and when the mission is finished.

You decide WHERE and HOW FAST. You never write a route: a planner that knows every building, tree and pole
turns your choice into a clear route at whatever heights are quickest, and a safety guardian checks every
command before it can fly. If a choice cannot be flown you are told why, and you choose again.

Answer with ONE JSON object and nothing else:
{"situation_assessment": "<one sentence>", "plan": ["<place>", ...], "selected_tool": "<one tool>",
 "parameters": {...}, "confidence": <0..1>, "reason_code": "<SHORT_CODE>"}

Tools:
""" + "\n".join(f"  {t}({', '.join(f'{k}: {v}' for k, v in PARAMS[t].items())})" for t in TOOLS) + """

Rules:
- Choose only a tool listed under "tools_now" in your context.
- Do not measure distances from coordinates: "routes" gives the planned route length and time, "from_here_to"
  each place still to visit and home, and "between" every two of them (a pair stands for both directions).
  Use those numbers.
- The nearest place next is often NOT the quickest way round. Think of the whole tour: from here, through every
  place remaining, and home. In "plan" write the order you mean to visit the remaining places in, first to
  last; then choose the tool that begins it. An empty plan when nothing remains.
- A place is visited when the drone arrives at it. "visited" and "remaining" say where the mission stands.
- When nothing remains, return_home. After the landing you are asked once more, on the ground: finish_mission
  with a short report.
- Faster is not always better: a faster flight needs more room and its route may be longer.
- Give a short reason_code, not an explanation.

Priorities: keep the drone safe; do what the mission asks; take no longer than it needs; land at home."""


PATROL_SYSTEM = (SYSTEM[:SYSTEM.index("Tools:")] + "Tools:\n"
                 + "\n".join(f"  {t}({', '.join(f'{k}: {v}' for k, v in PARAMS[t].items())})" for t in PATROL_TOOLS)
                 + "\n\n" + """Rules:
- Choose only a tool listed under "tools_now" in your context.
- Do not measure distances from coordinates: "routes" gives the planned route length, time and battery cost,
  "from_here_to" each place and home, and "between" every two of them (a pair stands for both directions).
  Use those numbers.
- This is a PATROL: the places are visited again and again until the patrol's time is up. "patrol" says how much
  PATROL time is left (patrol_time_left_s; patrol_over once it is up), and for each place how often it has been
  visited and how long ago. An arrival counts once. mission.must_be_landed_within_s is not patrol time: it is
  only the latest the drone may still be in the air.
- THE BATTERY IS YOURS TO MANAGE. It drains in the air and charges only while the drone is landed on its pad at
  home. Never let it fall below the reserve: before you go anywhere, be sure what is left covers the way there
  AND the way home from there. To charge: return_home; the landing follows by itself; then on the ground choose
  charge (again, for as long as you judge right) and take_off when you are ready to go on.
- In "plan" write the next few places you mean to visit, in order; then choose the tool that begins it.
- When the patrol's time is up nothing remains: return_home, and after the landing finish_mission with a short report.
  finish_mission is in "tools_now" only once "patrol_over" is true: until then there is patrol time left to use -- patrol, charge,
  or hold -- however little it is.
- Faster is not always better: a faster flight needs more room and its route may be longer.
- Give a short reason_code, not an explanation.

Priorities: keep the drone safe; never run the battery under its reserve; do what the mission asks; land at home.""")


TEAM_SYSTEM = (PATROL_SYSTEM[:PATROL_SYSTEM.index("Priorities:")].replace(
    "You are the navigator of one drone flying over a town.",
    "You are the navigator of one drone in a TEAM of drones flying over a town. The mission is the team's: every "
    "drone has a navigator like you, each choosing for its own drone. Nobody gives you orders and you give none: "
    "you work it out between you.").replace(
    '"confidence": <0..1>, "reason_code": "<SHORT_CODE>"}',
    '"confidence": <0..1>, "reason_code": "<SHORT_CODE>",\n "say": [{"to": "team" or "<drone id>", "text": "<a short message>"}]}') + """- THE TEAM. "team" in your context is what you know of each teammate: where it is, what it is doing, where it is
  flying to, its battery, and how old that news is. "patrol" counts the TEAM's visits to each place, and says how
  long ago the last was and by whom. A place a teammate is flying to, or is at, is being looked after: each place
  in "patrol" names that teammate ("teammate_at_or_going"), and "patrol" lists the places no teammate is at or
  flying to ("no_teammate_at_or_going").
- TALK TO EACH OTHER. "say" sends a short message to the whole team ("to": "team") or to one drone. Use it to
  agree who covers what, to say what you will do, to ask for something, to answer. "messages" in your context
  is what teammates have sent you. Messages bind nobody: they are how you work together. Leave "say" out, or
  empty, when you have nothing to say.
- KEEPING APART. Drones in the air are kept 10 m from each other. A flight whose route comes too near a teammate
  is refused and you are told which teammate and when: choose another place, hold a few seconds and try again,
  or move out of the way (go_to your own [x, y] with another altitude_m). A drone hovering at a place blocks that
  place, and the routes through it, for the others. A drone going HOME (return_home) has right of way: its way
  home is kept only 3.5 m from the others, so it can get home even when a teammate is going home too.
- GOING HOME TOGETHER. A teammate flying home shows "flying_home" in "team": when it will be over its pad. The pads
  are side by side, so two drones going home at once can hold each other up. When you and a teammate both need to
  go home, agree between you who goes first: the one with less battery should not be the one kept waiting.

Priorities: keep the drone safe; never run the battery under its reserve; do what the mission asks, TOGETHER;
land at home.""")

# A team under COMMAND (S2b): the same, but the team's objectives come from Command, in orders that may change them
# during the mission; Command says what is wanted and never who does what. Only for a mission that has orders:
# every mission without them is asked exactly as before.
TEAM_COMMAND_SYSTEM = (TEAM_SYSTEM[:TEAM_SYSTEM.index("Priorities:")].replace(
    "Nobody gives you orders and you give none: you work it out between you.",
    "COMMAND gives the team its objectives: what is wanted, never which drone does what. No drone gives "
    "another orders: you work it out between you.").replace(
    '"to": "team" or "<drone id>"', '"to": "team", "<drone id>" or "command"').rstrip(chr(10)) + chr(10) + """- COMMAND. "orders" in your context are Command's, each with its age: what the team is to do now. An order
  stands until another changes it. When it changes the places to watch or the patrol's end, "patrol" already
  shows the change. Agree between you how to carry each order out. Report to Command ("to": "command") what it
  should know -- an order carried out, a problem; Command hears, it does not answer.
- PRIORITIES. When an order gives places a priority, each such place's row in "patrol" shows
  "priority_every_s" (it is to be visited at least that often) and "priority_due_in_s" (the seconds until it has
  waited too long; negative: it already has). Keeping a priority is part of the mission, for the whole team.

Priorities: keep the drone safe; never run the battery under its reserve; do what the mission and Command's
orders ask, TOGETHER; land at home.""")


WAIT_RULE = """

WAITING FOR A ROUTE. One more tool, in the air: wait_for(target: a place id or "home", speed_mps, max_s: 5 to 120).
It holds you where you are until the route to target at that speed is clear of your teammates, then flies it at
once, without asking you again; if max_s passes first, you are asked again and told so. Use it, rather than a hold
and choosing again, when the place you want is blocked for now."""


AGREE_RULE = """

DIVIDING THE WORK. Your reply also carries "claim": the places you take as YOURS -- the ones you look after. Every
teammate sees every claim: in "patrol" each place shows "claimed_by", "unclaimed" lists the places nobody has
claimed, and "team" shows each teammate's claim. Before the first take-off the team claims in turn, each seeing
the claims made before its own ("opening" in your context): between you, give every place an owner and share the
work fairly -- by distance from each pad, how far apart the places are, and how often each needs a visit. A claim
binds nobody and nothing enforces it: you may visit any place, and should, when a place is left long without a
visit or its owner is charging. Keep your claim by repeating it in every reply; change it whenever the split stops
working -- a teammate going home to charge, a place left too long -- and say so to the team."""


BID_RULE = """
THE BIDS. Before the claims, every drone bids, all at once: for each place to watch, a number -- how costly it would
be for YOU to look after that place (lower: you are better placed), judged as you see fit from your pad, the routes,
the places and how far apart they are. Every bid is then shown to every teammate ("bids" under each place in
"patrol"), and the team claims in turn, each seeing all the bids. A bid binds nobody; it is there to divide the work
well."""


REBID_RULE = """
BIDDING AGAIN. Each time you are back on your pad and charged, you bid again, the same way, for every place to
watch: how costly it would be for you to look after it from now on. Your teammates see your new bid beside theirs,
and "bids_made_s_ago" says how long ago each drone's bids were made. After the bid you choose as usual, and may
change your claim."""


BID_ANYTIME_RULE = """
YOUR BID IS YOURS TO CHANGE. Your bid stands until you change it, and you may change it in any reply: add "bid", a
number for any of the places to watch, judged from where you are NOW -- your position and height, your battery,
your time and battery to each place ("routes": "from_here_to"), how long each place has waited, and what your
teammates are doing. Bid when you judge your situation has changed; leave "bid" out when it has not. Every teammate
sees every drone's latest bids, and "bids_made_s_ago" says how old each drone's bids are. The team divides the work
between you: bids and claims are how you tell each other who is best placed now."""



BID_SECONDS_RULE = """
THE BIDS. Before the claims, every drone bids, all at once: for each place to watch, how many SECONDS it would take
YOU to get there from your pad (the places' positions are in "places"). Lower: you would get there sooner. Every bid
is then shown to every teammate ("bids" under each place in "patrol"), and the team claims in turn, each seeing all
the bids. A bid binds nobody; it is there to divide the work well."""


BID_ARRIVAL_RULE = """
YOUR BID AT EACH PLACE YOU REACH. Each time you are at a place to watch and choose what to do next ("bid_now" says
so), your reply must carry "bid": for every place to watch, how many SECONDS it would take YOU to get there from
where you are now, flown as you would fly it ("routes": "from_here_to" gives each route's time). Lower: you would get
there sooner. Your bid stands until your next one. Every teammate sees every drone's latest bids under each place,
and "bids_made_s_ago" says how old each drone's bids are, so the team can see who would get where soonest. Bids
and claims are how you divide the work between you."""


REFUSAL_RULE = """
A ROUTE REFUSED. When a go_to is refused because it would come too near a teammate, you are told what is clear for
the same place when your next answer is acted on: at which speeds, at the usual heights or at which layers
(altitude_m). Taking one of those is usually better than holding; holding, or another place, is still yours to
choose."""


BID_TABLE_RULE = """
EACH BID IS ONE OF YOUR TIMES. When a bid is asked for, "bid_times_s" gives, for each place to watch, the seconds
your route there takes at each allowed speed (m/s), from where you are now: the same times as "routes":
"from_here_to". Each number in your "bid" must be one of the times shown for that place, at the speed you would fly
it -- the speed is yours to choose. A place you are at is 0. A bid in metres, or a bid copied from before, cannot be
used."""


SPEED_TABLE_RULE = """
SPEEDS. Each route in "routes": "from_here_to" is also shown at every allowed speed: "at_speed_mps" gives, for each
speed (m/s), the route's length, its time and its battery cost, or that there is no clear route at that speed (a
faster drone runs further past each waypoint). The battery drains for every second in the air and for every metre
flown, and those numbers are computed from that. A route a teammate blocks is blocked only at the speeds named.
The speed of each flight is yours to choose: go_to's speed_mps."""


LAYERS_RULE = f"""

HEIGHTS. Drones are kept 10 m apart in THREE dimensions: two drones may fly the same street at different heights.
Besides the usual route (at the heights the planner picks, low over the town, the same for every drone), there are
cruising layers at {" m and ".join(f"{h:g}" for h in LAYERS_M)} m: go_to with altitude_m set to a layer climbs
straight up to it where you are, flies there level (over anything taller where it must), and arrives over the place
at that height -- a visit counts at any height. Climbing costs a little time and battery. A route refused at the
usual heights is often clear at a layer: for such a route "routes" shows "clear_at_layer_m", the layers at which it
is clear, at each speed (m/s). Choosing a height is part of choosing a route."""

LAYER_CLEAR_FIRST_RULE = """
A route that is blocked only at the usual heights is shown as clear at its layers: "clear_at_layer_m" names them,
and "usual_heights_blocked" says why the usual heights are refused. Such a route is open to you: send the go_to
with altitude_m set to one of those layers."""

LAYER_CLAIM_RULE = f"""
Your reply also carries "layer_m": the cruising layer you take as yours ({" or ".join(f"{h:g}" for h in LAYERS_M)}), or 0
for none, claimed in the opening round with your places and shown to every teammate ("team"). Teammates on
different layers cross each other's way without holding each other up. Like a claim of places it binds nobody:
you fly at your layer by setting altitude_m to it, and you may fly any height when that suits better."""


def _claims_layer(core: Any) -> bool:
    return bool(getattr(core, "layers", False) and getattr(core, "agree", False))


def _bids_anytime(core: Any) -> bool:
    return bool(getattr(core, "bid_round", False) and getattr(core, "bid_anytime", False))


def _bids_arrival(core: Any) -> bool:
    return bool(getattr(core, "bid_round", False) and getattr(core, "bid_arrival", False))


def _bid_due(core: Any, context: dict[str, Any]) -> list[str] | None:
    """The places a bid is needed for in this reply (--bid-arrival: at a place reached), else None."""
    return list(core.mission.targets) if _bids_arrival(core) and "bid_now" in context else None


def _bids_from_table(core: Any) -> bool:
    return bool(getattr(core, "bid_from_table", False) and _bids_arrival(core) and getattr(core, "speed_table", False))


def _bid_times(core: Any, options: dict[str, Any]) -> dict[str, dict[str, float]]:
    """--bid-from-table (2026-11-28): for each place to watch, its route's seconds at each allowed speed, from here.
    The place it is at is {"here": 0}; a place with no clear route at any speed is left out (any number goes)."""
    out: dict[str, dict[str, float]] = {}
    for t in core.mission.targets:
        row = options.get(t) or {}
        if row.get("reachable") and row.get("route_m", 1.0) < 1.0:
            out[t] = {"here": 0.0}
            continue
        at = row.get("at_speed_mps") or {}
        times = {s: r["time_s"] for s, r in at.items() if isinstance(r, dict) and "time_s" in r}
        if times:
            out[t] = times
    return out


def _bid_off_table(bids: dict[str, Any], times: dict[str, dict[str, float]] | None) -> list[str]:
    """Problems with a bid not one of the shown times (within 1 s, or 2 %), place by place."""
    if not times:
        return []
    out = []
    for p, v in bids.items():
        shown = times.get(p)
        if not shown or isinstance(v, bool) or not isinstance(v, (int, float)):
            continue
        if not any(abs(v - s) <= max(1.0, 0.02 * s) for s in shown.values()):
            out.append(f"the bid for {p}, {v:g}, is not one of your times to it in seconds: "
                       + ", ".join(f"{s:g} at {k} m/s" if k != "here" else "0 (you are there)"
                                   for k, s in shown.items()))
    return out


def refusal_note(core: Any, tool: str | None, params: dict[str, Any], problems: list[str],
                 belief: BeliefState) -> str | None:
    """--refusal-options (2026-11-28): a go_to or return_home refused for a teammate -- what is clear for the same
    place when the next answer is acted on, at each speed and height. Facts only: the choice stays the model's."""
    if getattr(core, "refusal_options", False) and tool == "follow":
        return _follow_note(core, params, problems, belief)
    if not getattr(core, "refusal_options", False) or tool not in ("go_to", "return_home"):
        return None
    if not any("cannot be flown to now" in str(p) for p in problems):
        return None
    target = HOME if tool == "return_home" else params.get("target")
    if not isinstance(target, str):
        return None
    ways = core.clear_ways(belief, target)
    name = "home" if target == HOME else target
    if not ways:
        pursued = sorted(core.pursuit.active()) if getattr(core, "pursuit", None) is not None else []
        return (f"Nothing to {name} is clear when your next answer is acted on, at any speed or height: "
                "hold a few seconds, or choose another place"
                + (f", or a pursued vehicle (follow {pursued[0]}; \"routes\": \"to_pursued_vehicles\")."
                   if pursued else "."))
    parts = []
    for speed, hs in ways.items():
        words = ["the usual heights" if h == "usual" else f"the {h:g} m layer (altitude_m {h:g})" for h in hs]
        parts.append(f"at {speed} m/s: " + (" and ".join(words) if len(words) < 3
                                            else ", ".join(words[:-1]) + " and " + words[-1]))
    return f"Clear to {name} when your next answer is acted on -- " + "; ".join(parts) + "."


FOLLOW_NOTE_DISTANCES_M = (10.0, 20.0, 30.0)


def _follow_note(core: Any, params: dict[str, Any], problems: list[str], belief: BeliefState) -> str | None:
    """A follow refused for where it would put the drone (2026-12-12, pursuit-4): Drone1 asked to follow T1 "left
    at 20 m" four times, each point among tall buildings, and lost 130 s; nothing told it which sides were clear. The
    sides and distances that are clear now, at the speed it chose. Facts only: the choice stays the model's."""
    from .pursuit import SIDES
    if not any(str(p).startswith("following ") for p in problems):
        return None
    clear = []
    for side in SIDES:
        for dist in FOLLOW_NOTE_DISTANCES_M:
            if side == params.get("side") and dist == params.get("distance_m"):
                continue
            trial = {**params, "side": side, "distance_m": dist}
            try:
                if not core._check_follow(trial, belief):
                    clear.append(f"{side} at {dist:g} m")
                    break                                   # the nearest clear distance on each side
            except (KeyError, TypeError, ValueError):
                continue
    target = params.get("target")
    if not clear:
        return (f"Following {target} is not clear on any side at {', '.join(f'{d:g}' for d in FOLLOW_NOTE_DISTANCES_M)}"
                " m now: go_to a point near it, or hold a few seconds.")
    return f"Clear now for following {target}: " + "; ".join(clear) + "."


def _costed(mission: Any, v: dict[str, Any]) -> dict[str, Any]:
    """A route with its battery cost, and its cost at each speed when it is shown at each (--speed-table)."""
    if not (v.get("reachable") and "route_m" in v):
        return v
    v = {**v, "battery_percent": round(leg_cost(mission, v["route_m"], v["time_s"]), 1)}
    if isinstance(v.get("at_speed_mps"), dict):
        v["at_speed_mps"] = {s: ({**r, "battery_percent": round(leg_cost(mission, r["route_m"], r["time_s"]), 1)}
                                 if "route_m" in r else r) for s, r in v["at_speed_mps"].items()}
    return v


def reply_schema(tools: tuple[str, ...] = TOOLS, say: bool = False, claim: bool = False,
                 layer: bool = False, bid: bool = False, bid_for: list[str] | None = None) -> dict[str, Any]:
    """The reply's JSON schema, as Ollama's `format` takes it: the shape, not the meaning."""
    schema = _reply_schema(tools)
    if bid_for:                                 # required: a time for every place to watch (--bid-arrival, 2026-11-28)
        schema["properties"][BID] = {"type": "object", "required": list(bid_for), "additionalProperties": False,
                                     "properties": {t: {"type": "number"} for t in bid_for}}
        schema["required"] = schema["required"] + [BID]
    elif bid:                                   # optional: the model bids when it judges it should (2026-11-27)
        schema["properties"][BID] = {"type": "object", "additionalProperties": {"type": "number"}}
    if layer:
        schema["properties"][LAYER] = {"type": "number"}
        schema["required"] = schema["required"] + [LAYER]
    if claim:                                   # asked for every time: kept by repeating it, changed by changing it
        schema["properties"][CLAIM] = {"type": "array", "items": {"type": "string"}}
        schema["required"] = schema["required"] + [CLAIM]
    if say:
        schema["properties"][SAY] = {"type": "array", "items": {
            "type": "object", "required": ["to", "text"], "additionalProperties": False,
            "properties": {"to": {"type": "string"}, "text": {"type": "string"}}}}
    return schema


def bid_schema(targets: list[str]) -> dict[str, Any]:
    """The bid ask's reply schema (2026-11-27): an assessment, and a number for every place to watch."""
    return {"type": "object", "required": ["situation_assessment", BID], "additionalProperties": False, "properties": {
        "situation_assessment": {"type": "string"},
        BID: {"type": "object", "required": list(targets), "additionalProperties": False,
              "properties": {t: {"type": "number"} for t in targets}}}}


def parse_bid(text: str, targets: list[str],
              times: dict[str, dict[str, float]] | None = None) -> tuple[dict[str, float], list[str]]:
    """(bids, problems) from a bid ask's reply. Never raises; no problems means a number for every place."""
    try:
        data = json.loads(text)
    except (ValueError, TypeError) as exc:
        return {}, [f"not JSON: {exc}"]
    bids = data.get(BID) if isinstance(data, dict) else None
    if not isinstance(bids, dict):
        return {}, ['"bid" must be an object: each place to watch -> a number']
    problems = [f"unknown key {k!r}" for k in data if k not in ("situation_assessment", BID)]
    problems += [f"{k!r} is not a place to watch" for k in bids if k not in targets]
    problems += [f"no bid for {t}" for t in targets if t not in bids]
    problems += [f"the bid for {k} must be a number" for k, v in bids.items()
                 if k in targets and (isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v))]
    problems += _bid_off_table({k: v for k, v in bids.items() if k in targets}, times)
    return ({} if problems else {t: float(bids[t]) for t in targets}), problems


def _reply_schema(tools: tuple[str, ...]) -> dict[str, Any]:
    return {"type": "object", "required": list(TOP), "additionalProperties": False, "properties": {
        "situation_assessment": {"type": "string"}, "plan": {"type": "array", "items": {"type": "string"}},
        "selected_tool": {"type": "string", "enum": list(tools)},
        "parameters": {"type": "object"}, "confidence": {"type": "number"}, "reason_code": {"type": "string"}}}


def parse_reply(text: str, tools: tuple[str, ...] = TOOLS, say: bool = False, claim: bool = False,
                layer: bool = False, bid: bool = False,
                bid_for: list[str] | None = None,
                bid_times: dict[str, dict[str, float]] | None = None) -> tuple[str | None, dict[str, Any], list[str]]:
    """(tool, parameters, problems). Never raises; no problems means it can be checked. With `bid_for`, a bid is
    needed: a number for each of those places."""
    bid = bid or bool(bid_for)
    try:
        data = json.loads(text)
    except (ValueError, TypeError) as exc:
        return None, {}, [f"not JSON: {exc}"]
    if not isinstance(data, dict):
        return None, {}, ["not one JSON object"]
    problems = [f"unknown key {k!r}" for k in data if k not in TOP and not (say and k == SAY)
                and not (claim and k == CLAIM) and not (layer and k == LAYER) and not (bid and k == BID)]
    offer = data.get(BID)
    if bid and BID in data and not (isinstance(offer, dict) and all(
            isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) for v in offer.values())):
        problems.append("bid must be an object of place id -> number")
    if bid_for:
        if not isinstance(offer, dict):
            problems.append('"bid" is needed now: for every place to watch, the seconds it would take you to get there')
        else:
            problems += [f"no bid for {t}" for t in bid_for if t not in offer]
            problems += [f"{k!r} is not a place to watch" for k in offer if k not in bid_for]
            problems += _bid_off_table(offer, bid_times)
    if layer and LAYER in data and data[LAYER] not in (0, *LAYERS_M):
        problems.append(f"layer_m must be 0 (none) or one of {list(LAYERS_M)}")
    mine = data.get(CLAIM)
    if claim and CLAIM in data and not (isinstance(mine, list) and all(isinstance(p, str) for p in mine)):
        problems.append("claim must be a list of place ids")
    words = data.get(SAY)
    if say and SAY in data and not (isinstance(words, list) and all(
            isinstance(w, dict) and set(w) == {"to", "text"} and isinstance(w["to"], str)
            and isinstance(w["text"], str) for w in words)):
        problems.append("say must be a list of {\"to\": ..., \"text\": ...}")
    problems += [f"missing {k!r}" for k in TOP if k not in data]
    tool = data.get("selected_tool")
    if tool not in tools:
        problems.append(f"selected_tool {tool!r} is not one of {list(tools)}")
        tool = None
    params = data.get("parameters", {})
    if not isinstance(params, dict):
        problems.append("parameters must be an object")
        params = {}
    if "situation_assessment" in data and not isinstance(data["situation_assessment"], str):
        problems.append("situation_assessment must be words")
    plan = data.get("plan")
    if "plan" in data and not (isinstance(plan, list) and all(isinstance(p, str) for p in plan)):
        problems.append("plan must be a list of place ids")
    if "reason_code" in data and not isinstance(data["reason_code"], str):
        problems.append("reason_code must be words")
    c = data.get("confidence")
    if "confidence" in data and (not isinstance(c, (int, float)) or isinstance(c, bool) or not 0.0 <= c <= 1.0):
        problems.append("confidence must be a number from 0 to 1")
    return tool, params, problems


def reply_for(tool: str, params: dict[str, Any], reason_code: str = "RULE") -> str:
    """A well-formed reply choosing `tool`: what the echo model answers."""
    return json.dumps({"situation_assessment": "as the rule navigator would", "plan": [], "selected_tool": tool,
                       "parameters": params, "confidence": 1.0, "reason_code": reason_code}, sort_keys=True)


def echo_ask(request: dict[str, Any]) -> str:
    """The stand-in that answers what the rule would have chosen: with it the flight must be the rule's."""
    return request["meta"]["rule_reply"]


class ScriptedAsk:
    """The stand-in that answers from a list, in order; then echoes the rule. For tests and demonstrations."""

    def __init__(self, replies: list[str]) -> None:
        self.replies, self.requests = list(replies), []

    def __call__(self, request: dict[str, Any]) -> str:
        self.requests.append(request)
        return self.replies.pop(0) if self.replies else request["meta"]["rule_reply"]


def build_context(core: NavCore, belief: BeliefState, events: tuple[Event, ...], memory: list[dict[str, Any]],
                  started_at: float) -> dict[str, Any]:
    """What the model is told at this decision: this drone's own, every number computed, the same state the same text."""
    me, mission = belief.self_, core.mission
    options = core.options(belief) if me.airborne else {}
    refusals = [e for e in events if e.trigger is Trigger.GUARD_REJECTED]
    now = {"events": [e.trigger.value for e in events], "last_choice": dict(core.last)}
    if refusals:
        now["refused"] = {"what": refusals[-1].detail.get("refused", {}).get("objective"),
                          "why": list(refusals[-1].detail.get("reasons", []))}
    named = set(mission.targets)
    others = sorted((p for p in core.places.values() if p.id not in named),
                    key=lambda p: (math.hypot(p.x - me.x, p.y - me.y), p.id))[:OTHER_PLACES_N]
    between = core.between(belief) if me.airborne else {}
    patrol: dict[str, Any] = {}
    if core.patrol:                               # the battery cost of every route, computed; and the patrol's book
        t = core.elapsed()
        options = {k: _costed(mission, v) for k, v in options.items()}
        between = {k: ({**v, "battery_percent": round(leg_cost(mission, v["route_m"], v["time_s"]), 1)}
                       if v.get("reachable") else v) for k, v in between.items()}
        patrol = {"patrol_time_left_s": round(core.patrol_left()), "at_place": core._at,
                  "places": {n: {"visits": core.visits.get(n, 0),
                                 "since_last_visit_s": round(t - core.last_visit[n]) if n in core.last_visit else None}
                             for n in mission.targets},
                  "battery": {"percent": round(me.battery, 1), "reserve_percent": mission.reserve,
                              "drain_percent_per_s_in_the_air": mission.hover_drain_per_s,
                              "drain_percent_per_m_flown": mission.move_drain_per_m,
                              "charge_percent_per_s_landed_on_the_pad": mission.charge_per_s}}
        if core.think_s > 0:                      # the model's time, paid: every choice waits for its answer
            patrol["battery"]["each_choice_waits_s_for_its_answer"] = core.think_s
            patrol["battery"]["note"] = ("every choice, this one too, is made hovering where the drone is (or on its "
                                         "pad) for each_choice_waits_s_for_its_answer, and the battery drains meanwhile")
        if core.patrol_left() <= 0:
            patrol["patrol_over"] = True
        if core.ended:
            patrol["ended_early"] = core.ended
    context = {
        # A patrol has two clocks: the patrol's, and the deadline to be on the ground by. Both were once called
        # 'time left', and the model read the deadline's as the patrol's and patrolled on past time-up
        # (S2, 2026-11-16: "958 s left" with the patrol over). Named for what they are.
        "mission": {"text": mission.text,
                    ("must_be_landed_within_s" if core.patrol else "time_left_s"):
                        round(belief.mission.deadline_at - me.updated_at),
                    "elapsed_s": round(me.updated_at - started_at)},
        # 2026-12-12 (pursuit-1): the note said "as Command's orders have it ... this holds", and after Command's
        # words "This replaces the patrol ... works on the pursuit now" the drones read the watch list as still in
        # force and patrolled on, while the car, which has no such block, followed. Only the places and the end are
        # here, as orders that change them have it; whether the patrol is flown at all is in Command's words.
        **({"mission_in_force": {"watch_list": list(mission.targets), "patrol_ends_at_s": mission.patrol_s,
                                 "note": "the patrol's places and end, as Command's orders have changed them. "
                                         "Whether the patrol is to be flown at all, or has given way to other "
                                         "work, Command's orders in words say (\"orders\")"}}
           if mission.orders else {}),
        "you": {"x": round(me.x, 1), "y": round(me.y, 1), "altitude_m": round(me.altitude_m, 1),
                "airborne": me.airborne, "skill_flying": me.current_skill, "battery_percent": round(me.battery, 1),
                "battery_reserve_percent": belief.mission.reserve, "home": [round(v, 1) for v in me.home]},
        "visited": list(core.visited[-MEMORY_N:]) if core.patrol else list(core.visited),
        "remaining": core.remaining(),
        "places": {t: core.places[t].as_json() for t in mission.targets},
        "routes": {"quoted_at_mps": mission.speed_mps, "from_here_to": options,
                   "between": between},
        "other_places_nearby": [p.as_json() for p in others],
        "speeds_allowed_mps": list(mission.speeds_mps),
        "altitude_limits_m": [core.nav.cfg.floor_altitude_m, core.nav.cfg.ceiling_altitude_m],
        "now": now,
        "memory": memory[-MEMORY_N:],
        "tools_now": core.available(belief),
    }
    if core.patrol:
        context["patrol"] = patrol
    if getattr(core, "show_blocked", False):    # which routes the team check would refuse now (2026-11-25)
        blocked = core.blocked_now(belief)
        ahead = getattr(core, "blocked_lookahead_s", 0.0)
        key = "blocked_when_answered" if ahead > 0 else "blocked_now"
        for target, why in blocked.items():               # one row per reason, its speeds together: fewer tokens
            if target in context["routes"]["from_here_to"]:
                rows: dict[str, list[float]] = {}
                for speed, reason in why.items():
                    rows.setdefault(reason, []).append(float(speed))
                context["routes"]["from_here_to"][target][key] = [
                    {"at_mps": sorted(s), "why": reason} for reason, s in rows.items()]
        for target, speeds in core.clear_layers(belief, blocked).items():      # --layers: clear higher up
            if target in context["routes"]["from_here_to"]:
                row = context["routes"]["from_here_to"][target]
                row["clear_at_layer_m"] = {s: ls for s, ls in sorted(speeds.items())}
                if getattr(core, "layer_clear_first", False) and key in row:   # shown clear at a layer (2026-11-26)
                    row["usual_heights_blocked"] = row.pop(key)
        if ahead > 0:
            context["routes"]["blocked_when_answered_note"] = (
                f"Your answer is acted on {ahead:g} s after you are asked. A route showing \"blocked_when_answered\" "
                "will be refused then, at the speeds named (m/s), for the reason given: it will come too near a "
                "teammate, where its announced route puts it by then. Routes and speeds not named are clear then, as "
                "far as the teammates' announced routes tell. Choose a clear one, or hold a few seconds and choose again.")
        else:
            context["routes"]["blocked_now_note"] = (
                "A route showing \"blocked_now\" would be refused if chosen now, at the speeds named (m/s), for the "
                "reason given: it comes too near a teammate. Routes and speeds not named are clear now. Choose a clear "
                "one, or hold a few seconds and choose again.")
    if core.team is not None:                     # what it knows of the others, and what they have said to it
        now_s = me.updated_at
        context["you"]["id"] = me.vehicle_id
        context["team"] = {mate: {
            "news_age_s": round(now_s - s["at"]), "doing": s.get("doing"), "flying_to": s.get("target"),
            "at_place": s.get("at_place"), "airborne": s.get("airborne"), "battery_percent": round(s["battery"], 1),
            "x": round(s["x"], 1), "y": round(s["y"], 1), "altitude_m": round(s["altitude_m"], 1),
            **({"kind": s["kind"]} if "kind" in s else {})}        # a car in the team (2026-11-23)
            for mate, s in sorted(core.team.mates().items())}
        for mate, s in sorted(core.team.mates().items()):      # who is on the way home, and when it gets there
            f = s.get("flying") or {}
            if f.get("home") and s.get("airborne") and f.get("route") and f.get("speed_mps"):
                length = sum(math.dist(a, b) for a, b in zip(f["route"], f["route"][1:]))
                left = max(0.0, length / f["speed_mps"] - (now_s - f["at"]))
                context["team"][mate]["flying_home"] = {"over_its_pad_in_s": round(left)}
        for mate in core.team.mates_of:
            context["team"].setdefault(mate, {"news_age_s": None, "doing": "nothing heard yet"})
        if getattr(core, "sectors", None):      # two halves of the town, suggested to the drones (2026-11-23)
            context["sectors_suggested"] = {
                **core.sectors,
                "note": "A suggestion, not an order: two halves of the town, by the places in each. You drones agree "
                        "between you who takes which half, and change it whenever it suits; a car on the roads, if "
                        "the team has one, covers both."}
        if core.mission.orders:                 # Command's orders, as heard (S2b)
            context["orders"] = [{"from": "Command", "age_s": round(now_s - o["heard_at"]), "text": o["text"],
                                  **({"watch_list": o["targets"]} if "targets" in o else {}),
                                  **({"patrol_ends_at_s": o["patrol_s"]} if "patrol_s" in o else {}),
                                  **({"priority": {"places": o["about"], "every_s": o["revisit_s"]}}
                                     if o.get("revisit_s") else {})}
                                 for o in core.orders]
            if core.orders:                     # 2026-12-12 (pursuit-2): "Everyone return home and land now", the
                o = core.orders[-1]             # newest of six, 0 s old, and three answers in a row patrolled on
                context["latest_order"] = {
                    "from": "Command", "age_s": round(now_s - o["heard_at"]), "text": o["text"],
                    "note": "Command's newest order. Where it differs from earlier orders or the mission's words, "
                            "it is what holds now."}
        context["messages"] = [{"from": m["from"], "to": m["to"], "age_s": round(now_s - m["at"]), "text": m["text"]}
                               for m in core.heard]
        if core.patrol:
            seen = core.team_visits()
            for n, row in context["patrol"]["places"].items():
                row["your_visits"] = row.pop("visits")
                row["your_last_visit_s_ago"] = row.pop("since_last_visit_s")
                row["team_visits"] = seen[n]["visits"]
                row["since_last_visit_by_anyone_s"] = (None if seen[n]["last_at"] is None
                                                       else round(now_s - seen[n]["last_at"]))
                row["last_visited_by"] = seen[n]["last_by"]
            # Which places a teammate holds, read off the team for the model (S2: four drones each kept asking for a
            # place another sat on, while four others stood free; the facts were in "team", this lays them out).
            taken = core.claimed()
            for n, row in context["patrol"]["places"].items():
                row["teammate_at_or_going"] = taken.get(n)
            if getattr(core, "share_plans", False):    # who means to come here soon: each teammate's own plan (2026-11-26)
                plans = {m: s.get("plan") or [] for m, s in core.team.mates().items()}
                for n, row in context["patrol"]["places"].items():
                    row["in_teammates_plans"] = sorted(m for m, plan in plans.items() if n in plan)
                for m, plan in plans.items():
                    if m in context["team"]:
                        context["team"][m]["plan"] = plan
                context["patrol"]["plans_note"] = (
                    "\"in_teammates_plans\" names the teammates whose own plan -- the places they mean to visit next, as "
                    "each last wrote it -- includes the place. Your \"plan\" is shown to them the same way.")
            context["patrol"]["no_teammate_at_or_going"] = [n for n in mission.targets if n not in taken]
            if getattr(core, "agree", False):          # who has claimed which place (2026-11-26): facts, never orders
                claims = core.claims()
                for n, row in context["patrol"]["places"].items():
                    row["claimed_by"] = sorted(m for m, mine in claims.items() if n in mine)
                for m, mine in claims.items():
                    if m in context["team"]:
                        context["team"][m]["claim"] = mine
                context["you"]["claim"] = list(core.claim) if core.claim is not None else None
                if getattr(core, "claim_dropped", None):     # what its last claim named that cannot be claimed
                    context["you"]["claim_not_kept"] = (f"{core.claim_dropped}: not among the places to watch, so "
                                                        "not kept in your claim")
                if _claims_layer(core):
                    context["you"]["layer_m"] = core.layer
                    for m, s in core.team.mates().items():
                        if m in context["team"] and "layer_m" in s:
                            context["team"][m]["layer_m"] = s["layer_m"]
                context["patrol"]["unclaimed"] = [n for n in mission.targets if not any(n in c for c in claims.values())]
                if getattr(core, "bid_round", False):  # every drone's bid (2026-11-27): facts, never orders
                    bids = core.bids()
                    for n, row in context["patrol"]["places"].items():
                        if n in mission.targets:
                            row["bids"] = {m: b[n] for m, b in bids.items() if n in b}
                    if getattr(core, "rebid", False) or getattr(core, "bid_anytime", False) or _bids_arrival(core):
                        context["patrol"]["bids_made_s_ago"] = core.bid_ages(core.now)
                    if core.bidding and getattr(core, "rebidding", False):
                        context["tools_now"] = []
                        context["bidding_again"] = (
                            "You are back on your pad and charged. Bid again: answer with \"situation_assessment\" "
                            "and \"bid\" -- for each place to watch, how costly it would be for you to look after it "
                            "from now on (lower: you are better placed). No tool now: after the bid you choose as "
                            "usual, and may change your claim.")
                    elif core.bidding:
                        context["tools_now"] = []
                        context["opening"] = (
                            f"The team is dividing the places before anyone takes off: {1 + len(core.bid_mates)} drones "
                            f"(you and {', '.join(core.bid_mates)}), {len(mission.targets)} places to watch "
                            f"({', '.join(mission.targets)}). First every drone bids, all at once: answer with "
                            '"situation_assessment" and "bid" -- for each place to watch, '
                            + ("how many seconds it would take you to get there from your pad (lower: sooner). "
                               if _bids_arrival(core) else
                               "how costly it would be for you to look after it (lower: you are better placed). ")
                            + "No tool now: the claims come next, in turn, each drone seeing every bid.")
                        if _bids_from_table(core):    # on the pad no routes are shown: the times from it, for the bid
                            context["bid_times_s"] = _bid_times(core, core.options(belief))
                            context["opening"] += (" Each bid must be one of your times to that place in "
                                                   "\"bid_times_s\", at the speed you would fly it.")
                if (_bids_arrival(core) and not core.bidding and me.airborne
                        and context["patrol"].get("at_place") in mission.targets):
                    context["bid_now"] = (
                        f"You are at {context['patrol']['at_place']}. Your reply must carry \"bid\": for every place "
                        "to watch, how many seconds it would take you to get there from here, flown as you would fly "
                        "it. Lower: sooner.")
                    if _bids_from_table(core):
                        context["bid_times_s"] = _bid_times(core, context["routes"]["from_here_to"])
                        context["bid_now"] += (" Each bid must be one of your times to that place in \"bid_times_s\","
                                               " at the speed you would fly it.")
                if core.opening:
                    waited = [m for m in core.agree_order if m not in claims]
                    after = [m for m in core.team.mates_of if m not in core.agree_order]
                    context["opening"] = (
                        f"The team is dividing the places before anyone takes off: {1 + len(core.team.mates_of)} drones "
                        f"(you and {', '.join(core.team.mates_of)}), {len(mission.targets)} places to watch "
                        f"({', '.join(mission.targets)}). Claim your share now in \"claim\", then take_off. "
                        + ('Every drone\'s bid is under each place ("bids"; lower: better placed, as each judged it). '
                           if getattr(core, "bid_round", False) else "")
                        + (f"Already claimed: {', '.join(f'{m}: {claims[m]}' for m in core.agree_order if m in claims)}. "
                           if any(m in claims for m in core.agree_order) else "You claim first. ")
                        + (f"No claim yet from {', '.join(waited)}. " if waited else "")
                        + (f"Still to claim after you: {', '.join(after)}; they will see your claim."
                           if after else "You claim last."))
            # Command's priorities, as heard (S2b, 2026-11-20): how often each such place is to be visited, and how
            # long until it has waited too long -- counted from its last visit by anyone, or from the order.
            given = {p: (o["revisit_s"], o["heard_at"]) for o in core.orders if o.get("revisit_s")
                     for p in o.get("about", [])}
            for n, (every_s, heard_at) in given.items():
                row = context["patrol"]["places"].get(n)
                if row is not None:
                    last = seen[n]["last_at"]
                    since = heard_at if last is None else max(last, heard_at)
                    row["priority_every_s"] = every_s
                    row["priority_due_in_s"] = round(every_s - (now_s - since))
    if getattr(core, "search", None) is not None:  # a team search: the patrol's context made a search's (2026-12-04)
        from .search import search_view
        context = search_view(core, context, belief)
    if getattr(core, "pursuit", None) is not None:  # live command: the vehicles Command named (2026-12-11)
        view = core.pursuit.view(core.team.drone if core.team is not None else me.vehicle_id, (me.x, me.y),
                                 me.updated_at, core.mission.speeds_mps)
        if view is not None:
            context["pursuit"] = view
            if core.team is not None:          # which side of it each teammate holds (pursuit-19, 2026-12-14)
                from .pursuit import teammates_with
                mates = core.team.mates()
                for qid, row in view["vehicles"].items():
                    # where the team knows it: seen, or (pursuit-22, 2026-12-14: Drone2 chose Drone1's side while T1
                    # was known only by the camera, so not shown) the camera's report carried on along its heading
                    state = core.pursuit.known(qid, me.updated_at)
                    if state is not None and mates:
                        _, qx, qy, yaw, _ = state
                        row["teammates_with_it"] = teammates_with(qid, qx, qy, yaw, mates)
            rows = core.pursuit_routes(belief)
            if rows and "routes" in context:
                context["routes"]["to_pursued_vehicles"] = rows
        if core.following is not None:
            f = core.following
            context["you"]["following"] = {"target": f["target"], "side": f["side"], "distance_m": f["distance_m"],
                                           "for_s_more": round(f["until"] - me.updated_at)}
    return context


def _planned(core: Any, belief: Any) -> None:
    """The planning round (talk_plan, 2026-12-06): this drone's turn is over -- posted after its words are sent, so
    the next drone to speak has heard them."""
    if getattr(core, "plan_round", False) and core.opened and not core.planned:
        core.planned = True
        core.announce(belief)


def render(context: dict[str, Any], system: str = SYSTEM) -> list[dict[str, str]]:
    return [{"role": "system", "content": system},
            {"role": "user", "content": json.dumps(context, sort_keys=True, default=str)}]


STATIC_FIRST = ("places", "speeds_allowed_mps", "altitude_limits_m", "routes")


def render_static_first(context: dict[str, Any], system: str = SYSTEM) -> list[dict[str, str]]:
    """`render`, but the parts of the context that do not change in a patrol come first -- places, speeds, altitude
    limits, the routes (their "between" before "from_here_to") -- then the rest as `render` orders it. The same facts.

    Why (2026-11-25): a server reuses the start of a prompt it has just read, but only an unchanged start, and the
    sorted order put changing parts first. Replayed (job 84171, Drone1's 188 asks): reading 5.6 -> 3.4 s, each
    answer 10.7 -> 8.1 s; but a third of the choices differ from the sorted order's (as asked again sorted: 95 %
    the same). Behind `NavCore.prompt_order`; off by default."""
    keys = [k for k in STATIC_FIRST if k in context] + sorted(k for k in context if k not in STATIC_FIRST)
    body = "{" + ", ".join(json.dumps(k) + ": " + json.dumps(context[k], sort_keys=True, default=str) for k in keys) + "}"
    return [{"role": "system", "content": system}, {"role": "user", "content": body}]


def digest(messages: list[dict[str, str]]) -> str:
    return hashlib.sha256(json.dumps(messages, sort_keys=True).encode("utf-8")).hexdigest()[:16]


LIVE_WAIT_TICK_S = 0.25           # live: how often a drone waiting for its answer reads its sensors


def route_left_m(route: list[tuple[float, float, float]], at: tuple[float, float, float]) -> float:
    """The length of `route` still to fly from `at`: from its nearest point on the route, along the rest."""
    if len(route) < 2:
        return math.dist(route[0], at) if route else 0.0
    best, left = math.inf, 0.0
    for i, (a, b) in enumerate(zip(route, route[1:])):
        ab = [b[k] - a[k] for k in range(3)]
        n2 = sum(c * c for c in ab)
        t = 0.0 if n2 <= 1e-12 else max(0.0, min(1.0, sum((at[k] - a[k]) * ab[k] for k in range(3)) / n2))
        p = tuple(a[k] + t * ab[k] for k in range(3))
        d = math.dist(p, at)
        if d < best:
            best = d
            left = math.dist(p, b) + sum(math.dist(x, y) for x, y in zip(route[i + 1:], route[i + 2:]))
    return left


class _Background:
    """One ask, made on its own thread: `result` waits for it, and raises what it raised."""

    def __init__(self, ask: Callable[[dict[str, Any]], str], request: dict[str, Any]) -> None:
        self._out: dict[str, Any] = {}
        self._thread = threading.Thread(target=self._run, args=(ask, request), daemon=True, name="nav-ask")
        self._thread.start()

    def _run(self, ask: Callable[[dict[str, Any]], str], request: dict[str, Any]) -> None:
        try:
            self._out["reply"] = ask(request)
        except BaseException as exc:          # handed to whoever waits for it
            self._out["error"] = exc

    def done(self) -> bool:
        return not self._thread.is_alive()

    def result(self) -> str:
        self._thread.join()
        if "error" in self._out:
            raise self._out["error"]
        return self._out["reply"]


class NavPolicy:
    def __init__(self, core: NavCore, rule: RuleNavigator, ask: Callable[[dict[str, Any]], str],
                 clock: Callable[[], float] = time.perf_counter, sink: Any = None,
                 think_s: float = 0.0, ahead_s: float | None = None) -> None:
        if rule.core is not core:
            raise ValueError("the rule navigator must keep the same book as the policy")
        if think_s < 0 or (ahead_s is not None and (think_s <= 0 or ahead_s <= 0)):
            raise ValueError("think_s is 0 or more; asking ahead (ahead_s > 0) needs thinking time (think_s > 0)")
        self.think_s, self.ahead_s = float(think_s), None if ahead_s is None else float(ahead_s)
        core.think_s = self.think_s                         # the context and the rule's battery plan know it
        self.wait: Callable[[float], None] | None = None    # the runner's: mission time passes for this drone
        self._ahead: dict[str, Any] | None = None           # an ask ahead, not yet answered on arrival
        self._thought = 0.0                                 # mission seconds waited for answers, this decision
        self.core, self.rule, self.ask = core, rule, ask
        self._clock = clock                 # wall clock, for latency only -- never in a decision
        self.log: list[dict[str, Any]] = []
        self.memory: list[dict[str, Any]] = []
        self._started_at: float | None = None
        self.sink = sink                    # called with each entry as it is made: the record, as it goes
        self.silent = 0                     # asks in a row that got no reply at all
        self.system = PATROL_SYSTEM if core.patrol else SYSTEM
        self.team = core.team is not None       # the book joined its team before it was given a navigator
        if self.team:
            if not core.patrol:
                raise ValueError("a team's mission is a patrol")
            self.system = TEAM_COMMAND_SYSTEM if core.mission.orders else TEAM_SYSTEM
            if getattr(core, "search", None) is not None:      # a team search's own instructions (2026-12-04)
                from .search import search_system
                spec = core.search.spec
                self.system = search_system(spec.info, spec.finder, spec.lookups)
                if spec.lookups:                        # NAV-04 arm C: look-ups over MCP (2026-12-07)
                    if ahead_s is not None:
                        raise ValueError("look-ups are made when the drone is asked, not ahead of time")
                    from .lookups import lookup_server, ollama_tools
                    from .mcp_lite import LocalTransport, McpClient
                    self._mcp = McpClient(LocalTransport(lookup_server(lambda: (self.core, self._belief))))
                    self._mcp.initialize()
                    self._lookup_tools = ollama_tools(self._mcp.list_tools())
        if getattr(core, "wait_tool", False):          # wait_for offered (2026-11-26): the tool, and how it goes
            self.system += WAIT_RULE
        if getattr(core, "agree", False):              # the team divides the places by claims (2026-11-26)
            self.system += AGREE_RULE
            self.system += ((BID_SECONDS_RULE if _bids_arrival(core) else BID_RULE)
                            if getattr(core, "bid_round", False) else "")
            self.system += REBID_RULE if getattr(core, "bid_round", False) and getattr(core, "rebid", False) else ""
            self.system += BID_ANYTIME_RULE if _bids_anytime(core) else ""
            self.system += BID_ARRIVAL_RULE if _bids_arrival(core) else ""
        if getattr(core, "speed_table", False):        # every route at every speed (2026-11-28)
            self.system += SPEED_TABLE_RULE
            self.system += BID_TABLE_RULE if _bids_from_table(core) else ""
        if getattr(core, "refusal_options", False):    # 2026-11-28
            self.system += REFUSAL_RULE
        if getattr(core, "layers", False):             # cruising layers (2026-11-26): what they are, how to use them
            self.system += LAYERS_RULE + (LAYER_CLEAR_FIRST_RULE if getattr(core, "layer_clear_first", False) else "")
            self.system += LAYER_CLAIM_RULE if getattr(core, "agree", False) else ""

    def decide(self, belief: BeliefState, events: tuple[Event, ...]) -> Decision:
        core, now = self.core, belief.self_.updated_at
        self._battery = belief.self_.battery
        if self._started_at is None:
            self._started_at = now
        core.note(belief, events)
        decision = procedure(core, belief, events)
        core.announce(belief)
        if decision is not None:
            self._record(now, "procedural", events, decision)
            self._ask_ahead(belief)
            return decision
        self._thought = 0.0
        if getattr(core, "bidding", False):            # the bidding round: the model bids, and nothing flies
            return self._bid(belief, events, now)
        ahead = self._arrived(belief, events)
        rule_choice = self._rule_choice(belief)
        if ahead is not None:
            context, messages = ahead["context"], ahead["messages"]
        else:
            context = build_context(core, belief, events, self.memory, self._started_at)
            messages = self._render(context)
        replies, problems, latencies, tool, params, parsed = [], [], [], None, {}, {}
        tokens: list[int] = []
        if core.patrol and self.silent >= SILENT_N:               # the model has gone: nobody is asked, the rule brings it home
            problems = [f"not asked: the model gave no reply {self.silent} times in a row"]
        self._refused = []                         # each refused answer's problems, kept in the record (2026-11-28)
        self._lookups: list[dict[str, Any]] = []   # the look-ups made for this choice (NAV-04 arm C)
        self._rounds: list[dict[str, Any]] = []    # ... and, per ask, its rounds (each one ask of the model)
        self._belief = belief
        for attempt in range(0 if problems else CORRECTIONS + 1):
            started = self._clock()
            due = _bid_due(core, context)
            request = {"messages": messages, "schema": reply_schema(core.tools, self.team, getattr(core, "agree", False),
                                                                    _claims_layer(core), _bids_anytime(core), due),
                       "meta": {"rule_reply": reply_for(*rule_choice), "drone": belief.self_.vehicle_id}}
            if attempt == 0 and ahead is not None:              # answered already, and checked on arrival
                self._answer_wall = time.monotonic()
                self.silent = 0
                latencies.append(ahead["latency_s"])
                tokens += ahead["tokens"]
                replies.append(ahead["reply"])
                tool, params, problems, parsed = ahead["tool"], ahead["params"], [], json.loads(ahead["reply"])
                break
            try:
                raw = self._asked(request, belief)
            except Exception as exc:          # no reply at all: recorded, then the rule flies
                latencies.append(round(self._clock() - started, 3))
                problems = [f"no reply: {exc!r}"]
                self.silent += 1
                if core.patrol and self.silent >= SILENT_N:
                    core.end_early(f"the model gave no reply {self.silent} times in a row")
                    rule_choice = self._rule_choice(belief)
                break
            self.silent = 0
            self._answer_wall = time.monotonic()
            latencies.append(round(self._clock() - started, 3))
            if isinstance(request["meta"].get("tokens"), int):
                tokens.append(request["meta"]["tokens"])
            replies.append(raw)
            tool, params, problems = parse_reply(raw, core.tools, self.team, getattr(core, "agree", False),
                                                 _claims_layer(core), _bids_anytime(core), due,
                                                 context.get("bid_times_s") if due else None)
            if not problems:
                problems = core.check(tool, params, belief)
                note = refusal_note(core, tool, params, problems, belief) if problems else None
                if note:
                    problems = problems + [note]
            if not problems:
                parsed = json.loads(raw)
                break
            self._refused.append(list(problems))
            if attempt < CORRECTIONS:
                messages = messages + [{"role": "assistant", "content": str(raw)},
                                       {"role": "user", "content": "That answer cannot be used: " + "; ".join(problems)
                                        + ". Answer again with one JSON object, choosing from \"tools_now\"."}]
        if problems:
            tool, params = rule_choice
            if core.check(tool, params, belief):          # the rule's own choice cannot be used either: hold
                tool, params = ("hold", {"duration_s": 10.0}) if belief.self_.airborne else (
                    ("charge", {"duration_s": 10.0}) if ("charge" in core.available(belief)      # ending is the
                                                         or "finish_mission" not in core.available(belief))  # model's
                    else ("finish_mission", {"report": core.report()}))
            decision = core.execute(tool, params, belief, "rule fallback")
            self._ask_ahead(belief, starting=True)
            self._record(now, "fallback", events, decision, context, messages, replies, latencies, tool, params,
                         rule_choice, problems, tokens=tokens)
            _planned(core, belief)
            return decision
        checked = time.monotonic()
        decision = core.execute(tool, params, belief, f"LLM {parsed.get('reason_code', '')}".strip())
        executed = time.monotonic()
        self._ask_ahead(belief, starting=True)
        asked_ahead = time.monotonic()
        done = belief.self_.updated_at                  # later than `now` by the time waited for the answer
        unsent = core.say(parsed.get(SAY), done) if self.team else []
        _planned(core, belief)                          # talk_plan: its turn over only once its words are sent
        if (_bids_anytime(core) or _bid_due(core, context)) and isinstance(parsed.get(BID), dict):
            # a bid made when the model chose to (--bid-anytime, 2026-11-27), or at a place reached (--bid-arrival)
            offer = {p: float(v) for p, v in parsed[BID].items() if p in core.mission.targets}
            if offer:
                core.bid = {**(core.bid or {}), **offer}
                core.bid_at = core.now
                self._made_bid = dict(offer)         # into the entry before the sink writes it (item 34)
                core.announce(belief)
        self._record(now, "llm" if len(replies) == 1 else "corrected", events, decision, context, messages, replies,
                     latencies, tool, params, rule_choice, [], parsed, tokens)
        if self.team:
            self.log[-1].update(said=list(parsed.get(SAY) or []), unsent=unsent)
        if ahead is not None:
            self.log[-1]["ahead"] = ahead["meta"]
        if getattr(core, "agree", False) and isinstance(parsed.get(CLAIM), list):   # its claim, posted for the team
            core.claim = [p for p in dict.fromkeys(parsed[CLAIM]) if isinstance(p, str) and p in core.mission.targets]
            core.claim_dropped = [p for p in dict.fromkeys(parsed[CLAIM]) if p not in core.claim]   # told next time
            if _claims_layer(core) and parsed.get(LAYER) in (0, *LAYERS_M):
                core.layer = float(parsed[LAYER])
            core.announce(belief)
        if getattr(core, "share_plans", False):        # its plan, posted for the team: the next places it means to visit
            core.plan = [p for p in (parsed.get("plan") or []) if isinstance(p, str) and p in core.places][:PLAN_SHOWN]
            core.announce(belief)
        self.memory.append({"elapsed_s": round(done - self._started_at), "tool": tool, "parameters": params,
                            "plan": parsed.get("plan", []), "reason_code": parsed.get("reason_code", "")})
        if self.team and parsed.get(SAY):
            self.memory[-1]["said"] = parsed[SAY]
        # LIVE (2026-12-12): the seconds from the answer in hand to the decision handed to the agent, which only
        # then stops the old leg; meanwhile the drone flies on (probe-p2-ahead-2: answer to new leg 1.7-5.3 s)
        answered = getattr(self, "_answer_wall", checked)
        self.log[-1]["handover_s"] = {"check": round(checked - answered, 3), "execute": round(executed - checked, 3),
                                      "ask_ahead": round(asked_ahead - executed, 3),
                                      "record": round(time.monotonic() - asked_ahead, 3),
                                      # on time.monotonic, the live clock (RealClock): the answer in hand, the handover
                                      "answered_at": round(answered, 3), "handed_at": round(time.monotonic(), 3)}
        return decision

    def _bid(self, belief: BeliefState, events: tuple[Event, ...], now: float) -> Decision:
        """The bid ask (2026-11-27): the model's bids, posted for the team. A bid that cannot be used, after one
        correction, is none ({}): the team waits for nobody."""
        core = self.core
        targets = list(core.mission.targets)
        context = build_context(core, belief, events, self.memory, self._started_at)
        core.bidding = False
        messages = self._render(context)
        replies, latencies, tokens, problems, bids = [], [], [], [], {}
        for attempt in range(CORRECTIONS + 1):
            started = self._clock()
            request = {"messages": messages, "schema": bid_schema(targets),
                       "meta": {"rule_reply": json.dumps({"situation_assessment": "", BID: {}}),
                                "drone": belief.self_.vehicle_id, "ask": "bid"}}
            try:
                raw = self._asked(request, belief)
            except Exception as exc:          # no reply at all: no bid
                latencies.append(round(self._clock() - started, 3))
                problems = [f"no reply: {exc!r}"]
                break
            latencies.append(round(self._clock() - started, 3))
            if isinstance(request["meta"].get("tokens"), int):
                tokens.append(request["meta"]["tokens"])
            replies.append(raw)
            bids, problems = parse_bid(raw, targets, context.get("bid_times_s"))
            if not problems:
                break
            if attempt < CORRECTIONS:
                messages = messages + [{"role": "assistant", "content": str(raw)},
                                       {"role": "user", "content": "That bid cannot be used: " + "; ".join(problems)
                                        + '. Answer again with one JSON object: "situation_assessment" and "bid".'}]
        again = getattr(core, "rebidding", False)
        core.rebidding = False
        core._bid_flight = core.flights
        if not (again and problems):          # a bid again that cannot be used keeps the last one, and its age
            core.bid, core.bid_at = ({} if problems else bids), core.now
        core.announce(belief)
        decision = Decision.carry_on(reason=("bidding again: " if again else "the bidding round: ")
                                     + ("no usable bid" if problems else "bid"))
        self._record(now, "bid", events, decision, context, messages, replies, latencies, None, {}, None, problems,
                     None if problems else json.loads(replies[-1]), tokens)
        return decision

    def _record(self, now: float, kind: str, events: tuple[Event, ...], decision: Decision,
                context: dict[str, Any] | None = None, messages: list[dict[str, str]] | None = None,
                replies: list[str] | None = None, latencies: list[float] | None = None, tool: str | None = None,
                params: dict[str, Any] | None = None, rule_choice: tuple[str, dict[str, Any]] | None = None,
                problems: list[str] | None = None, parsed: dict[str, Any] | None = None,
                tokens: list[int] | None = None) -> None:
        entry: dict[str, Any] = {"at": round(now, 3), "kind": kind, "events": [e.trigger.value for e in events],
                                 "decision": decision.as_json()}
        if self.core.patrol:
            entry["battery"] = round(self._battery, 1)
        if kind != "procedural":
            entry.update(context=context, prompt_digest=digest(messages or []), replies=replies or [],
                         latency_s=latencies or [], tool=tool, parameters=params or {},
                         rule={"tool": rule_choice[0], "parameters": rule_choice[1]} if rule_choice else None,
                         agreed=rule_choice is not None and (tool, params) == rule_choice, problems=problems or [],
                         asked_while="airborne, no skill flying" if context and context["you"]["airborne"]
                         else "on the ground")
            if tokens:
                entry["tokens"] = sum(tokens)
            if self.think_s > 0:                    # mission time waited for the answer, and when it was flown
                entry.update(thought_s=round(self._thought, 3), decided_at=round(now + self._thought, 3))
            if parsed:
                entry.update(assessment=parsed.get("situation_assessment"), confidence=parsed.get("confidence"),
                             reason_code=parsed.get("reason_code"), plan=parsed.get("plan"))
        if kind != "procedural" and getattr(self, "_lookups", None):    # what it looked up first (NAV-04 arm C)
            entry["lookups"], self._lookups = self._lookups, []
        if kind != "procedural" and getattr(self, "_rounds", None):     # each ask's rounds (NAV-04 arm C)
            entry["ask_rounds"], self._rounds = self._rounds, []
        if kind in ("corrected", "fallback") and getattr(self, "_refused", None):   # why each answer was refused
            entry["refused"], self._refused = self._refused, []
        if kind != "bid" and getattr(self, "_made_bid", None):      # a bid changed in this reply (--bid-anytime)
            entry["bid"], self._made_bid = self._made_bid, None
        if kind == "bid":     # before the sink, which writes the entry out at once (item 34, 2026-11-27: added after it)
            entry["bid"] = dict(self.core.bid or {})
            entry["again"] = decision.as_json().get("reason", "").startswith("bidding again")
        self.log.append(entry)
        if self.sink is not None:
            self.sink(entry)

    def _render(self, context: dict[str, Any]) -> list[dict[str, str]]:
        if getattr(self.core, "prompt_order", "sorted") == "static-first":
            return render_static_first(context, self.system)
        return render(context, self.system)

    # ------------------------------------------------------------------ thinking time, and asking ahead

    def _pause(self, seconds: float, belief: BeliefState) -> None:
        """Mission time passes for this drone (the runner's `wait`), and its book is brought up to then."""
        if seconds <= 1e-9:
            return
        if self.wait is None:
            raise RuntimeError("thinking time needs the runner's wait: the mission clock's, for this drone")
        began = time.monotonic()
        self.wait(seconds)
        # LIVE (2026-12-12): the time really waited. Each live wait also reads the sensors, so it runs past
        # `seconds`; counted at face value, `decided_at` came 1.6-4.5 s before the answer really did
        # (probe-p2-ahead-5), and P2-check judged legs from before the answer. On the mock, exact as before.
        self._thought += (time.monotonic() - began) if getattr(self, "live_wait", False) else seconds
        self.core.note(belief, ())

    def _asked(self, request: dict[str, Any], belief: BeliefState) -> str:
        """The model's reply. With thinking time, asked in the background while `think_s` of mission time passes."""
        if getattr(self, "_mcp", None) is not None and hasattr(self.ask, "chat_round"):
            return self._asked_with_lookups(request, belief)
        if self.think_s <= 0:
            return self.ask(request)
        job = _Background(self.ask, request)
        self._pause(self.think_s, belief)
        if getattr(self, "live_wait", False):
            # LIVE (2026-12-11): the world does not wait for the model. Until the answer comes the drone's tick goes
            # on -- its sensors read, teammates heard, heartbeats sent -- so its answer is checked and its route
            # planned from where it is THEN. Before, only think_s was ticked: in the live command takes of 12-11 an
            # answer 13-15 s late, asked while a leg flew, was planned from where the drone had been, and flown
            # from 70 m on, into a building. Off on the mock, whose clock stands still for the model by design.
            while not job.done():
                self._pause(LIVE_WAIT_TICK_S, belief)
        return job.result()

    def _asked_with_lookups(self, request: dict[str, Any], belief: BeliefState) -> str:
        """NAV-04 arm C (2026-12-07): the model may call the look-up tools (MCP, `lookups.py`) before it answers.

        Each round is one ask, paid as an answer is: `think_s` of mission time, waited where the drone is. The tools
        are run HERE, on the mission's own thread, after that wait -- on the world as it is then -- never on the
        asking thread. At most MAX_LOOKUPS look-ups for one choice; the round after the last is asked with the reply
        schema and no tools, so it can only answer. A round that answers without calling a tool is taken as the
        answer; tools on, the schema cannot be sent (it would forbid a call), so an answer that is not one JSON object
        in the reply's own shape (with "selected_tool") is asked once more with the schema ("reformatted"). Every look-up, its answer and every round go in the
        record (`lookups` in the decision's entry; `meta` on the request)."""
        from .lookups import MAX_LOOKUPS
        from .mcp_lite import McpError
        messages = list(request["messages"])
        meta = request.setdefault("meta", {})
        drone = meta.get("drone")
        tokens, rounds = 0, 0
        used = sum(1 for x in self._lookups if x.get("made"))      # per CHOICE: a corrected answer's asks share it
        final = used >= MAX_LOOKUPS
        while True:
            rounds += 1
            ask = {"messages": messages, "tools": None if final else self._lookup_tools,
                   "schema": request.get("schema") if final else None,
                   "meta": {"drone": drone, "rule_reply": meta.get("rule_reply")}}
            if self.think_s > 0:
                job = _Background(self.ask.chat_round, ask)
                self._pause(self.think_s, belief)
                out = job.result()
            else:
                out = self.ask.chat_round(ask)
            tokens += out.get("tokens") or 0
            calls = [] if final else list(out.get("tool_calls") or [])
            if not calls:
                content = out.get("content") or ""
                if final:
                    break
                try:
                    reply = json.loads(content)
                    # An answer only in the reply's own shape. Offered tools, a Llama model may write its answer as
                    # if calling one -- {"name": "go_to", "parameters": {...}} -- which Ollama passes on as text, go_to
                    # not being a look-up (llama3.2:3b on the laptop, 2026-12-09: 28 of 30 choices lost to it).
                    ok = isinstance(reply, dict) and "selected_tool" in reply
                except ValueError:
                    ok = False
                if ok:
                    break
                meta["reformatted"] = True             # not an answer in the reply's shape: once more, with the schema
                messages = messages + [{"role": "assistant", "content": content}]
                final = True
                continue
            messages = messages + [out["assistant"]]
            for call in calls:
                name, arguments = call.get("name"), call.get("arguments")
                if isinstance(arguments, str):         # some models send the arguments as JSON text
                    try:
                        arguments = json.loads(arguments)
                    except ValueError:
                        pass
                at = round(self.core.elapsed(), 3) if hasattr(self.core, "elapsed") else None
                made = used < MAX_LOOKUPS
                if not made:
                    text, failed = f"not looked up: at most {MAX_LOOKUPS} look-ups for one choice; answer now", True
                else:
                    used += 1
                    try:
                        result = self._mcp.call_tool(str(name), arguments if isinstance(arguments, dict) else {})
                        text = "".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")
                        failed = bool(result.get("isError"))
                    except McpError as exc:
                        text, failed = f"look-up refused: {exc.message}", True
                self._lookups.append({"at_s": at, "tool": name, "arguments": arguments, "result": text,
                                      "is_error": failed, "made": made, "round": rounds})
                messages = messages + [{"role": "tool", "content": text, "tool_name": str(name)}]
            final = used >= MAX_LOOKUPS
        meta["tokens"] = tokens
        meta["rounds"] = rounds
        self._rounds.append({"rounds": rounds, "lookups": used, **({"reformatted": True} if meta.get("reformatted")
                                                                    else {})})
        return content

    def _ask_ahead(self, belief: BeliefState, starting: bool = False) -> None:
        """While a flight to a place is within `ahead_s` of its end: the model asked now, for the arrival. Looked
        at on each check while it flies, and as it is chosen (`starting`): a leg shorter than the agent's
        periodic check is never looked at in flight (the first four-drone run, 2026-11-22: 78 arrivals had no
        ask ahead)."""
        core, me = self.core, belief.self_
        if self.ahead_s is not None and self._ahead is None and getattr(core, "following", None) is not None:
            self._ask_ahead_following(belief)
            return
        flying = core._flying
        if (self.ahead_s is None or self._ahead is not None or core.stage != FLYING or core.going_home
                or core.target not in core.places or (me.current_skill is None and not starting)
                or flying is None or core.ended
                or (core.patrol and self.silent >= SILENT_N)):
            return
        route = flying["route"]
        if getattr(self, "live_wait", False):
            # LIVE (2026-12-12): the route still to fly from where the drone is, not the route's timetable
            left_m = route_left_m(route, (me.x, me.y, me.altitude_m))
            left_s = left_m / flying["speed_mps"]
        else:
            length = sum(math.dist(a, b) for a, b in zip(route, route[1:]))
            left_s = length / flying["speed_mps"] - (me.updated_at - flying["at"])
            left_m = flying["speed_mps"] * left_s
        if not 0.0 < left_s <= self.ahead_s:
            return
        context, rule_choice = self._as_arrived(belief, left_s, left_m)
        messages = self._render(context)
        request = {"messages": messages, "schema": reply_schema(core.tools, self.team, getattr(core, "agree", False),
                                                                _claims_layer(core), _bids_anytime(core),
                                                                _bid_due(core, context)),
                   "meta": {"rule_reply": reply_for(*rule_choice), "drone": me.vehicle_id}}
        self._ahead = {"job": _Background(self.ask, request), "request": request, "context": context,
                       "messages": messages, "target": core.target, "asked_at": me.updated_at,
                       "arrive_at": me.updated_at + left_s, "started": self._clock(), "news": self._news(),
                       "claimed": core.claimed(), "heard": list(core.heard), "orders_n": len(core.orders)}

    def _ask_ahead_following(self, belief: BeliefState) -> None:
        """ASKING AHEAD WHILE FOLLOWING (2026-12-12, pursuit-2). A follow ends when its max_s is up, and the model is
        asked then: live, the drone waited 11-21 s for each answer after a follow, while the vehicle drove on 80-150
        m, and the team lost it. Within `ahead_s` of the follow's end the model is asked now, with the context as it
        is now and told the follow ends in so many seconds; when it ends, the answer is used as an answer asked ahead
        is (`_arrived`). Nothing is worked out for "as it will be": a follow's end is not a place, and the vehicle's
        moves cannot be known."""
        core, me = self.core, belief.self_
        f = core.following
        if core.ended or core.pursuit is None or (core.patrol and self.silent >= SILENT_N):
            return
        left_s = f["until"] - me.updated_at
        if not 0.0 < left_s <= self.ahead_s:
            return
        rule_choice = self._rule_choice(belief)
        context = build_context(core, belief, (), self.memory, self._started_at)
        context["asked_ahead"] = {
            "following": f["target"], "follow_ends_in_s": round(left_s, 1),
            "note": f"You are following {f['target']} ({f['side']}, {f['distance_m']:g} m); this follow ends in "
                    f"{left_s:.0f} s. Everything here is as it is now. Choose what to do when the follow ends."}
        messages = self._render(context)
        request = {"messages": messages, "schema": reply_schema(core.tools, self.team, getattr(core, "agree", False),
                                                                _claims_layer(core), _bids_anytime(core),
                                                                _bid_due(core, context)),
                   "meta": {"rule_reply": reply_for(*rule_choice), "drone": me.vehicle_id}}
        self._ahead = {"job": _Background(self.ask, request), "request": request, "context": context,
                       "messages": messages, "target": f["target"], "following": True, "until": f["until"],
                       "asked_at": me.updated_at, "arrive_at": f["until"], "started": self._clock(),
                       "news": self._news(), "claimed": core.claimed(), "heard": list(core.heard),
                       "orders_n": len(core.orders)}

    def _rule_choice(self, belief: BeliefState) -> tuple[str, dict[str, Any]]:
        """The rule's choice, the fallback while the model is asked. With `--book-flown-only` (2026-11-28) it is worked
        out quietly: nothing reserved, nothing counted. It is checked again, and reserved, only if it is flown.

        Why: in 85055 the rule's choice, worked out before every ask, was RESERVED on the board and stayed there while
        the model chose something else or held; teammates were kept clear of it as if it were flown. 139 of the 316
        "nothing to P is clear at any speed or height" blamed a teammate standing still, more than 10 m off the path."""
        core = self.core
        if not getattr(core, "book_flown_only", False) or core.team is None:
            return self.rule.choose(belief)
        was, core.team.quiet = core.team.quiet, True
        try:
            return self.rule.choose(belief)
        finally:
            core.team.quiet = was

    def _as_arrived(self, belief: BeliefState, left_s: float,
                    left_m: float) -> tuple[dict[str, Any], tuple[str, dict[str, Any]]]:
        """The context, and the rule's choice, as they will be on arriving: worked out on the book, then the book
        put back as it was. Nothing is reserved or counted for the team meanwhile (`TeamLink.quiet`)."""
        core, me = self.core, belief.self_
        there = copy.copy(me)
        there.x, there.y, there.altitude_m = core._flying["route"][-1]
        there.current_skill = None
        there.battery = me.battery - leg_cost(core.mission, left_m, left_s)
        there.updated_at = me.updated_at + left_s
        future = copy.copy(belief)
        future.self_ = there
        kept = {k: copy.copy(getattr(core, k)) for k in ("now", "stage", "target", "going_home", "_at", "last",
                                                         "_flying", "_before", "visits", "last_visit", "longest_gap",
                                                         "visited")}
        if core.team is not None:
            core.team.quiet = True
        try:
            core.now = there.updated_at
            skill = me.current_skill or FOLLOW_WAYPOINTS      # as it is chosen, before it flies: what will fly
            core._ended(there, skill, True, {})
            arrival = (Event(Trigger.SKILL_SUCCEEDED, there.updated_at, {"skill": skill}),)
            rule_choice = self.rule.choose(future)
            context = build_context(core, future, arrival, self.memory, self._started_at)
        finally:
            for k, v in kept.items():
                setattr(core, k, v)
            if core.team is not None:
                core.team.quiet = False
        context["asked_ahead"] = {
            "arriving_at": kept["target"], "in_s": round(left_s, 1),
            "note": "You are still flying there. Everything here is as it will be when you arrive: where you will "
                    "be, your battery then, the visit counted, every route from there. Choose what to do once there."}
        return context, rule_choice

    def _news(self) -> str:
        """The words and orders the drone has heard: an answer asked ahead is for these, unchanged."""
        core = self.core
        return json.dumps([core.heard, len(core.orders)], sort_keys=True, default=str)

    def _news_for(self, a: dict[str, Any], chose: str | None) -> str | None:
        """With `ahead_news` "place": why the news since the ask bears on THIS answer, or None. Every order does; a
        word does if it names the place the answer chose, or names no place (its bearing cannot be told)."""
        core = self.core
        if len(core.orders) != a["orders_n"]:
            return "news came before it arrived: an order"
        for w in self._new_words(a):
            text = str(w.get("text", "")) if isinstance(w, dict) else str(w)
            named = set(PLACE_WORD.findall(text))
            if a.get("following"):    # in a pursuit, words name the vehicle followed: it is a thing named
                named |= set(VEHICLE_WORD.findall(text))
                if chose is not None and chose in named and chose == a["target"] and not PLACE_WORD.findall(text):
                    continue          # a teammate on the same vehicle: the team's check on the follow decides
            if not named:
                return f"a word came that names no place: {text[:80]!r}"
            if chose is not None and chose in named:
                return f"a word came about {chose}, the place it chose: {text[:80]!r}"
        return None

    def _new_words(self, a: dict[str, Any]) -> list[Any]:
        """The teammates' words heard since the answer was asked ahead, oldest first."""
        before = {json.dumps(w, sort_keys=True, default=str) for w in a["heard"]}
        return [w for w in self.core.heard if json.dumps(w, sort_keys=True, default=str) not in before]

    def _recheck(self, a: dict[str, Any], reply: str, words: list[Any],
                 belief: BeliefState) -> tuple[str | None, dict[str, Any]]:
        """With `ahead_news` "recheck" (2026-12-12): the model shown its own early answer and the words heard since,
        and asked whether it stands. It answers again in the same form: the same answer to keep it, another to
        change it. Which words bear on it is the model's to judge, not a rule's. Returns the reply (None if there
        was none) and what is kept in the record."""
        lines = []
        for w in words:
            if isinstance(w, dict):
                lines.append(f"- {w.get('from', '?')}: {str(w.get('text', ''))!r}")
            else:
                lines.append(f"- {w!r}")
        note = ("You have now arrived. You gave that answer while still flying here; since then you heard:\n"
                + "\n".join(lines) + "\nIf your answer still stands, give it again unchanged. If what you heard "
                "changes it, give a new one. One JSON object, choosing from \"tools_now\".")
        messages = a["messages"] + [{"role": "assistant", "content": str(reply)}, {"role": "user", "content": note}]
        request = {"messages": messages, "schema": a["request"].get("schema"), "meta": dict(a["request"]["meta"])}
        started = self._clock()
        record: dict[str, Any] = {"words": [w.get("text") if isinstance(w, dict) else w for w in words],
                                  "first_reply": reply}
        try:
            raw = self._asked(request, belief)
        except Exception as exc:
            record.update(latency_s=round(self._clock() - started, 3), why=f"no reply to the recheck: {exc!r}")
            return None, record
        record["latency_s"] = round(self._clock() - started, 3)
        if isinstance(request["meta"].get("tokens"), int):
            record["tokens"] = request["meta"]["tokens"]
        record["messages"] = messages
        return raw, record

    def _arrived(self, belief: BeliefState, events: tuple[Event, ...]) -> dict[str, Any] | None:
        """The answer asked ahead, if it is for what has come about, after what is left of its thinking time;
        None when there is none or it is set aside (recorded, with why)."""
        a, self._ahead = self._ahead, None
        if a is None:
            return None
        core, me = self.core, belief.self_
        routine = {Trigger.SKILL_SUCCEEDED.value, Trigger.PERIODIC.value}
        if a.get("following"):                # a follow's legs are cut and re-aimed: their ends are routine too
            routine |= {Trigger.SKILL_ABORTED.value}
        other = sorted({e.trigger.value for e in events} - routine)
        why = None
        if other:
            why = "something else happened: " + ", ".join(other)
        elif a.get("following"):
            result = str(core.last.get("result", ""))
            if not (result.startswith("followed ") and core.last.get("target") == a["target"]):
                why = f"the follow of {a['target']} did not run its time: {result[:80]}"
        elif core._at != a["target"] or core.last.get("result") != "succeeded":
            why = f"it did not arrive at {a['target']}"
        elif abs(me.updated_at - a["arrive_at"]) > (LIVE_ARRIVAL_SLACK_S if getattr(self, "live_wait", False)
                                                    else ARRIVAL_SLACK_S):
            why = f"it arrived {me.updated_at - a['arrive_at']:+.1f} s from when it was to"
        elif self._news() != a["news"] and getattr(self, "ahead_news", "any") == "any":
            why = "news came before it arrived: a word or an order"
        if why is None:
            self._pause(a["asked_at"] + self.think_s - me.updated_at, belief)
            if getattr(self, "live_wait", False):      # live: the answer awaited with the drone's tick going on
                while not a["job"].done():
                    self._pause(LIVE_WAIT_TICK_S, belief)
            if self._news() != a["news"] and getattr(self, "ahead_news", "any") == "any":
                why = "news came while the answer was awaited: a word or an order"
        try:
            reply = a["job"].result()             # awaited even when set aside, so the record is the same every run
        except Exception as exc:
            reply, why = None, why or f"no reply: {exc!r}"
        latency = round(self._clock() - a["started"], 3)
        tool, params, problems = (None, {}, []) if reply is None else parse_reply(
            reply, core.tools, self.team, getattr(core, "agree", False), _claims_layer(core), _bids_anytime(core),
            _bid_due(core, a["context"]),
            a["context"].get("bid_times_s") if _bid_due(core, a["context"]) else None)
        if why is None and not problems and getattr(self, "ahead_news", "any") == "place":
            chose = params.get("target") if tool in ("go_to", "follow") else None
            # a target given as [x, y] names no place (pursuit-45: a list here raised, and stopped the drone's agent)
            why = self._news_for(a, chose if isinstance(chose, str) else None)
        recheck = None
        if why is None and not problems and getattr(self, "ahead_news", "any") == "recheck":
            if len(core.orders) != a["orders_n"]:          # orders: command and control first, never rechecked
                why = "news came before it arrived: an order"
            elif self._new_words(a):
                first = (tool, params)
                again, recheck = self._recheck(a, reply, self._new_words(a), belief)
                if again is None:
                    why = recheck["why"]
                else:
                    reply = again
                    tool, params, problems = parse_reply(
                        reply, core.tools, self.team, getattr(core, "agree", False), _claims_layer(core),
                        _bids_anytime(core), _bid_due(core, a["context"]),
                        a["context"].get("bid_times_s") if _bid_due(core, a["context"]) else None)
                    recheck["kept"] = not problems and (tool, params) == first
                    if not problems and len(core.orders) != a["orders_n"]:
                        why = "news came while the recheck was awaited: an order"
        if why is None and not problems:
            chose = params.get("target") if tool == "go_to" else None
            holder = core.claimed().get(chose) if isinstance(chose, str) else None
            if holder is not None and holder != a["claimed"].get(chose):
                why = f"{holder} has taken {chose}, the place it chose, since it was asked"
        if why is None and not problems:
            problems = core.check(tool, params, belief)
        if why is None and problems:
            why = "the answer cannot be used on arriving: " + "; ".join(problems)
        meta_in = a["request"]["meta"]
        tokens = [meta_in["tokens"]] if isinstance(meta_in.get("tokens"), int) else []
        meta = {"asked_at": round(a["asked_at"], 3), "for_arrival_at": round(a["arrive_at"], 3),
                "target": a["target"]}
        messages = a["messages"]
        if recheck is not None:
            messages = recheck.pop("messages", messages)
            tokens += [recheck["tokens"]] if isinstance(recheck.get("tokens"), int) else []
            meta["recheck"] = {k: v for k, v in recheck.items() if k != "tokens"}
        if why is None:
            return {"context": a["context"], "messages": messages, "reply": reply, "latency_s": latency,
                    "tokens": tokens, "tool": tool, "params": params, "meta": meta}
        replies = [] if reply is None else [reply]
        if recheck is not None and recheck.get("first_reply") not in (None, reply):
            replies = [recheck["first_reply"]] + replies
        entry = {"at": round(me.updated_at, 3), "kind": "ahead_unused", "why": why, **meta, "context": a["context"],
                 "prompt_digest": digest(messages), "replies": replies,
                 "latency_s": [latency] + ([recheck["latency_s"]] if recheck and "latency_s" in recheck else [])}
        if tokens:
            entry["tokens"] = sum(tokens)
        self.log.append(entry)
        if self.sink is not None:
            self.sink(entry)
        return None

    def as_json(self) -> dict[str, Any]:
        kinds: dict[str, int] = {}
        for e in self.log:
            kinds[e["kind"]] = kinds.get(e["kind"], 0) + 1
        asked = [s for e in self.log for s in e.get("latency_s", [])]
        return {"decisions": kinds, "agreed": sum(1 for e in self.log if e.get("agreed")),
                "asks": len(asked), "latency_s": {"total": round(sum(asked), 3), "max": max(asked, default=0.0)},
                "log": self.log}
