"""The rule navigator: nearest place first, then home. The baseline, and what flies when the model cannot.

    rule = RuleNavigator(core)
    tool, params = rule.choose(belief)      # what it would do now, changing nothing
    decision = rule.decide(belief, events)  # as a policy: the agent loop's own interface

It chooses as the model does -- one tool (`nav_core`) -- so the two differ
only in who chose:

    on the ground after landing   finish_mission, with the book's own report
    places left that can be reached   go_to the one whose COMPUTED route takes least time from here,
                                      at the mission's speed (ties: the lower id)
    none left, away from home     return_home
    over home                     land
    nowhere it can go             hold 10 s, and look again

A place is left alone once the guardian has refused a flight to it, or two
flights to it have failed: the rule does not argue. NEAREST FIRST is a greedy
order, not the shortest tour; it is the baseline a model's order is compared
against, and is not claimed to be good.

ON A PATROL the rule is as plain: go to the place that has waited longest (never
visited first; ties, the quicker to reach), if the battery will take the
drone there AND from there home with `MARGIN` to spare above the reserve, by
the planner's routes and the mission's battery model; otherwise home. Landed
on the pad it charges a minute at a time to `FULL` percent and takes off
again, until the patrol's time is up; then it finishes.

IN A TEAM (`team.py`) it is the same rule on what the team has done: the
place that has waited longest for ANYONE, by what this drone has heard, and
first a place no teammate is flying to or is at. A place it can afford but
whose route comes too near a teammate is waited for: it holds, and looks
again. It says nothing to anyone. Held MAKE_WAY_AFTER times in a row with
every way blocked -- three drones each hovering at a place another wants is
a jam no waiting ends (the first three-drone flight, 2026-11-15) -- it MAKES
WAY: up MAKE_WAY_M where it is, so the place beneath it is free again.
"""

from __future__ import annotations

from typing import Any

from agentic_uav.agents.belief_state import BeliefState
from agentic_uav.agents.decision import Decision
from agentic_uav.core.events import Event

from .battery import leg_cost
from .nav_core import HOME, LANDED, MAX_FAILURES, NavCore, procedure

__all__ = ["RuleNavigator", "HOLD_S", "MARGIN", "FULL", "CHARGE_S"]

HOLD_S = 10.0
TEAM_HOLD_S = 5.0               # waiting for a teammate to be out of the way
MAKE_WAY_AFTER = 3              # holds in a row, every way blocked by teammates: then it climbs out of their way
MAKE_WAY_M = 12.0               # by this much (down instead, if the ceiling is nearer): above the 10 m routes are kept apart
MARGIN = 5.0                    # percent kept above the reserve when the rule plans a leg and the way home
FULL = 95.0                     # the rule takes off again at this
CHARGE_S = 60.0


class RuleNavigator:
    def __init__(self, core: NavCore, sink: Any = None) -> None:
        self.core = core
        self.log: list[dict[str, Any]] = []
        self.sink = sink                    # called with each entry as it is made

    def _make_way(self, belief: BeliefState) -> tuple[str, dict[str, Any]]:
        """Hold; or, after MAKE_WAY_AFTER holds in a row, climb (or drop) MAKE_WAY_M where it is."""
        core, me = self.core, belief.self_
        held = 0
        for row in reversed(core.flown):
            if row["tool"] != "hold":
                break
            held += 1
        if held >= MAKE_WAY_AFTER:
            c = core.nav.cfg
            up = me.altitude_m + MAKE_WAY_M
            to = up if up <= c.ceiling_altitude_m else me.altitude_m - MAKE_WAY_M
            if c.floor_altitude_m <= to <= c.ceiling_altitude_m:
                params = {"target": [round(me.x, 1), round(me.y, 1)], "speed_mps": core.mission.speed_mps,
                          "altitude_m": float(round(to))}
                if not core.check("go_to", params, belief):
                    return "go_to", params
        return "hold", {"duration_s": TEAM_HOLD_S}

    def choose(self, belief: BeliefState) -> tuple[str, dict[str, Any]]:
        core, me = self.core, belief.self_
        if not me.airborne:
            if "take_off" in core.available(belief):          # a patrol, landed on its pad, time left
                if getattr(core, "search", None) is not None:  # a search: found by a teammate, it waits for the end,
                    from .search import _seen_by_mates, confirmer   # unless it is the one to confirm (take off)
                    seen = _seen_by_mates(core)
                    if seen and "charge" in core.available(belief):
                        finder, s = next(iter(seen.items()))
                        if confirmer(core, belief, finder, (s["x"], s["y"])) == core.team.drone:
                            return "take_off", {}
                        return "charge", {"duration_s": CHARGE_S}
                if core.mission.charge_per_s > 0 and me.battery < FULL:
                    return "charge", {"duration_s": CHARGE_S}
                return "take_off", {}
            return "finish_mission", {"report": core.report() if core.stage == LANDED else
                                      f"could not fly; {core.report()}"}
        speed = core.mission.speed_mps
        options = core.options(belief)
        can = [t for t in core.remaining() if options[t]["reachable"] and t not in core.refused
               and core.failures.get(t, 0) < MAX_FAILURES
               and not core.check("go_to", {"target": t, "speed_mps": speed}, belief)]
        if core.patrol:
            back, spare = core.between(belief), me.battery - core.mission.reserve - MARGIN

            def afford(t: str) -> bool:
                home = back.get(f"{t} - {HOME}") or back.get(f"{HOME} - {t}") or {}
                # With the model's time paid (`NavPolicy` THINKING TIME), two waits hovering: this choice's
                # answer, and the next one's, at the place, before the way home. None without it. In a team, the
                # guardian's traffic waits on the way home too (`traffic_wait_s`, freeze v18: four holds): the rule
                # plans with what the guardian will ask, so the guardian does not refuse it.
                return bool(home.get("reachable")) and spare >= (
                    leg_cost(core.mission, options[t]["route_m"], options[t]["time_s"])
                    + leg_cost(core.mission, home["route_m"], home["time_s"])
                    + (2 * core.think_s + getattr(core, "traffic_wait_s", 0.0)) * core.mission.hover_drain_per_s)
            can = [t for t in can if afford(t)]
            if getattr(core, "search", None) is not None:      # a team search (2026-12-04, search.py)
                from .search import search_pick
                pick = search_pick(core, belief, options, can, speed)
                return pick if pick is not None else self._home(belief, options, speed)   # nothing to search: home
            if can and core.team is not None:
                seen, taken = core.team_visits(), core.claimed()
                return "go_to", {"target": min(can, key=lambda t: (t in taken, -1.0 if seen[t]["last_at"] is None else
                                                                   seen[t]["last_at"], options[t]["time_s"], t)),
                                 "speed_mps": speed}
            if can:
                return "go_to", {"target": min(can, key=lambda t: (core.last_visit.get(t, -1.0), options[t]["time_s"], t)),
                                 "speed_mps": speed}
            if core.team is not None and any(options[t]["reachable"] and t not in core.refused and afford(t)
                                             for t in core.remaining()):
                return self._make_way(belief)                    # the way is a teammate's for now: wait, not home
        elif can:
            return "go_to", {"target": min(can, key=lambda t: (options[t]["time_s"], t)), "speed_mps": speed}
        return self._home(belief, options, speed)

    def _home(self, belief: BeliefState, options: dict[str, Any], speed: float) -> tuple[str, dict[str, Any]]:
        """Home: land if over it, else the way home (waiting for a teammate in the way), else hold and look again."""
        core = self.core
        home = options[HOME]
        if home.get("here"):
            return "land", {}
        if home["reachable"] and HOME not in core.refused:
            if core.team is not None and core.check("return_home", {"speed_mps": speed}, belief):
                return self._make_way(belief)                    # a teammate is in the way home: wait for it
            return "return_home", {"speed_mps": speed}
        return "hold", {"duration_s": HOLD_S}

    def decide(self, belief: BeliefState, events: tuple[Event, ...]) -> Decision:
        core = self.core
        core.note(belief, events)
        decision = procedure(core, belief, events)
        core.announce(belief)
        kind, tool, params = "procedural", None, {}
        if decision is None and getattr(core, "bidding", False):    # the rule makes no bid: none, and on
            core.bidding, core.bid = False, {}
            core.announce(belief)
            decision = Decision.carry_on(reason="the bidding round: the rule makes no bid")
        if decision is None:
            tool, params = self.choose(belief)
            problems = core.check(tool, params, belief)
            if problems:                              # its own choice cannot be used: hold, and look again
                tool, params = "hold", {"duration_s": HOLD_S}
            decision, kind = core.execute(tool, params, belief, "rule"), "rule"
        self.log.append({"at": round(belief.self_.updated_at, 3), "kind": kind,
                         "events": [e.trigger.value for e in events], "decision": decision.as_json(),
                         "battery": round(belief.self_.battery, 1)})
        if tool is not None:
            self.log[-1].update(tool=tool, parameters=params)
        if self.sink is not None:
            self.sink(self.log[-1])
        return decision

    def as_json(self) -> dict[str, Any]:
        kinds: dict[str, int] = {}
        for e in self.log:
            kinds[e["kind"]] = kinds.get(e["kind"], 0) + 1
        return {"decisions": kinds, "log": self.log}
