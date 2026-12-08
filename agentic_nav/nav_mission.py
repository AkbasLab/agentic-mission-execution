"""A navigation mission for one agent, and the scenario its guardian and sensors need.

    mission = load_mission("agentic_nav/missions/patrol4.toml")
    scenario = town_scenario(nav, mission)          # the study's own Scenario, made for the town

A MISSION is words and a little structure: the text the agent is given, the
places it must visit (by id, `places.make_places`), the speeds it may choose
between, the speed the rule navigator flies at, and a deadline. The places'
spacing is part of the mission, because the ids mean nothing without it.

THE SCENARIO. The agent loop (`agentic_uav.agents.drone_agent`), its sensors
and the guardian were built for the study's search mission and take a
`Scenario`: sectors, a base, a battery, a deadline. Nothing here changes
them. `town_scenario` makes one for the town instead: ONE sector, the mapped
area drawn `inset_m` in from its edges, so the guardian's geofence (the
sectors and 20 m round them) lies wholly inside the map; no targets, no
restricted zones; a radio range that covers the town, so the base link never
changes and raises no events. THE BATTERY is a model, as everywhere in this
repository, and its numbers here are chosen so a patrol of a couple of
kilometres uses about a fifth of it: 0.01 % a second and 0.005 % a metre.
They are not measurements of anything.

TWO KINDS (2026-11-14). A `visit` mission names places to reach once, then
home: the first kind, and the default. A `patrol` mission is for hours: the
same places, again and again, for `patrol_s` seconds, with a battery that
CHARGES while the drone sits landed on its pad (`[battery]`, `battery.py`),
so that coming home in time is the agent's own business. A mission file
that says nothing of either is a visit with the battery above, as before.

ORDERS (2026-11-18, the swarm's stage S2b). A team patrol may carry `[[orders]]`: what Command says, and when
(`at_s`, from the team's start). An order is WORDS, and may also carry facts the system then holds the team
to -- a new watch list (`targets`) or a new end of the patrol (`patrol_s`). It never says which drone does what:
that is the team's to work out. `about` names the places an order is about, for the record's measure of it
only; nothing acts on it. A mission without orders is as it was.
"""

from __future__ import annotations

import os
from dataclasses import asdict, dataclass, replace
from typing import Any

from agentic_uav.core.scenario import Scenario
from agentic_uav.experiments.runner import load_toml
from agentic_uav.experiments.scenarios import parse

from .places import DEFAULT_INSET_M, DEFAULT_SPACING_M, town_bounds
from .search import Search

__all__ = ["NavMission", "Order", "load_mission", "parse_mission", "town_scenario", "ordered", "as_ordered",
           "watched_since", "DRONE"]

DRONE = "Drone1"
KEYS = ("name", "text", "targets", "speeds_mps", "speed_mps", "deadline_s", "place_spacing_m")
OPTIONAL_KEYS = ("kind", "patrol_s", "pads_at")
KINDS = ("visit", "patrol")
BATTERY_KEYS = ("hover_drain_per_s", "move_drain_per_m", "reserve", "charge_per_s")
ORDER_KEYS = ("at_s", "text")
ORDER_OPTIONAL_KEYS = ("targets", "patrol_s", "about", "revisit_s")
SEARCH_KEYS = ("what", "sight_m", "info", "finder", "point_routes", "lookups")   # [search], every key optional
#   (2026-12-04: `search.py`; finder, point_routes and lookups 2026-12-07, NAV-04)


@dataclass(frozen=True)
class Order:
    """One of Command's orders: its words, when it is given, and the facts it changes, if any."""
    at_s: float                             # from the team's start
    text: str
    targets: tuple[str, ...] | None = None  # the watch list from now on
    patrol_s: float | None = None           # the patrol now ends this long after the start
    about: tuple[str, ...] = ()             # the places the words are about: for the record's measure only
    revisit_s: float | None = None          # with `about`: each of those places visited at least this often, from
                                            # the order to the patrol's end -- a priority the team is held to (S2b)

    def as_json(self) -> dict[str, Any]:
        out: dict[str, Any] = {"at_s": self.at_s, "text": self.text}
        if self.targets is not None:
            out["targets"] = list(self.targets)
        if self.patrol_s is not None:
            out["patrol_s"] = self.patrol_s
        if self.about:
            out["about"] = list(self.about)
        if self.revisit_s is not None:
            out["revisit_s"] = self.revisit_s
        return out


@dataclass(frozen=True)
class NavMission:
    name: str
    text: str                               # what the agent is told, in words
    targets: tuple[str, ...]                # place ids it must visit, in no order
    speeds_mps: tuple[float, ...] = (3.0, 5.0, 8.0)
    speed_mps: float = 5.0                  # what the rule navigator flies at, and what route times are quoted at
    deadline_s: float = 1800.0
    place_spacing_m: float = DEFAULT_SPACING_M
    kind: str = "visit"                     # or "patrol": the places again and again, for patrol_s
    patrol_s: float = 0.0
    hover_drain_per_s: float = 0.01         # the battery: a model, percent of a full charge
    move_drain_per_m: float = 0.005
    reserve: float = 20.0
    charge_per_s: float = 0.0               # while landed on the pad; 0: it does not charge
    orders: tuple[Order, ...] = ()          # Command's, in time order (a team patrol only)
    search: Search | None = None            # a team SEARCH: a patrol of search spots, with something hidden (2026-12-04)
    pads_at: tuple[float, float] = (0.0, 0.0)   # a team's first pad, the rest 4 m apart along y (along x before v23) (2026-11-29: another
                                            # town's spawn may stand among benches and lamps; Town10HD's is (0, 0))

    def __post_init__(self) -> None:
        if not self.name.strip() or not self.text.strip():
            raise ValueError("a mission needs a name and a text")
        if len(set(self.targets)) != len(self.targets):
            raise ValueError(f"a place is named twice: {self.targets}")
        if not self.speeds_mps or any(v <= 0 for v in self.speeds_mps) or self.speed_mps not in self.speeds_mps:
            raise ValueError(f"speeds positive, and the rule's speed one of them: {self.speeds_mps}, {self.speed_mps}")
        if self.deadline_s <= 0 or self.place_spacing_m <= 0:
            raise ValueError("the deadline and the spacing must be positive")
        if self.kind not in KINDS:
            raise ValueError(f"a mission is one of {KINDS}, not {self.kind!r}")
        if self.kind == "patrol" and not 0 < self.patrol_s < self.deadline_s:
            raise ValueError("a patrol needs patrol_s, positive and under the deadline (which must leave time to land)")
        if self.kind == "visit" and self.patrol_s:
            raise ValueError("patrol_s is for a patrol")
        if min(self.hover_drain_per_s, self.move_drain_per_m, self.charge_per_s) < 0 or not 0 <= self.reserve < 100:
            raise ValueError("the battery's numbers cannot be negative, and the reserve is 0 to under 100")
        if self.orders and self.kind != "patrol":
            raise ValueError("orders are for a patrol")
        if self.search is not None and (self.kind != "patrol" or self.orders):
            raise ValueError("a search is a patrol of search spots, without orders")
        last = 0.0
        for o in self.orders:
            if not o.text.strip():
                raise ValueError("an order needs words")
            if not last < o.at_s < self.deadline_s:
                raise ValueError(f"orders come in time order, after the start and before the deadline: {o.at_s}")
            last = o.at_s
            if o.targets is not None and (not o.targets or len(set(o.targets)) != len(o.targets)):
                raise ValueError(f"an order's watch list names each place once, and at least one: {o.targets}")
            if o.patrol_s is not None and not o.at_s < o.patrol_s < self.deadline_s:
                raise ValueError(f"an order's end of patrol is after the order and before the deadline: {o.patrol_s}")
            if o.revisit_s is not None and (not o.about or not o.revisit_s > 0):
                raise ValueError(f"an order's revisit_s is positive and names the places it is about: {o.revisit_s}")

    def as_json(self) -> dict[str, Any]:
        out = asdict(self)
        out["orders"] = [o.as_json() for o in self.orders]
        if not self.orders:
            del out["orders"]                 # a mission without orders is recorded as it always was
        if self.search is None:
            del out["search"]                 # and one without a search too
        else:
            out["search"] = self.search.as_json()
        return out


def ordered(mission: NavMission, order: Order) -> NavMission:
    """The mission once `order` is heard: its watch list and its end, as the order has them."""
    return replace(mission, targets=mission.targets if order.targets is None else tuple(order.targets),
                   patrol_s=mission.patrol_s if order.patrol_s is None else float(order.patrol_s))


def as_ordered(mission: NavMission) -> NavMission:
    """The mission with every order given: what the team is held to at the end."""
    for o in mission.orders:
        mission = ordered(mission, o)
    return mission


def watched_since(mission: NavMission) -> dict[str, float]:
    """When each place on the final watch list joined it: 0, or the order that added it (last time it did)."""
    since = {t: 0.0 for t in mission.targets}
    for o in mission.orders:
        if o.targets is not None:
            since = {t: since.get(t, o.at_s) for t in o.targets}
    return since


def parse_mission(data: dict[str, Any], source: str = "") -> NavMission:
    """Strictly: [mission] and its keys, every one, nothing else."""
    problems = [f"unknown section [{k}]" for k in data if k not in ("mission", "battery", "orders", "search")]
    search = data.get("search")
    if search is not None:
        if not isinstance(search, dict):
            problems.append("[search] is not a section")
            search = None
        else:
            problems += [f"[search] unknown key {k}" for k in search if k not in SEARCH_KEYS]
            if "sight_m" in search and (not isinstance(search["sight_m"], (int, float)) or isinstance(search["sight_m"], bool)):
                problems.append(f"[search] sight_m is not a number: {search['sight_m']!r}")
            for k in ("what", "info", "finder"):
                if k in search and not isinstance(search[k], str):
                    problems.append(f"[search] {k} is not text: {search[k]!r}")
            for k in ("point_routes", "lookups"):
                if k in search and not isinstance(search[k], bool):
                    problems.append(f"[search] {k} is not true or false: {search[k]!r}")
    orders = data.get("orders", [])
    if not (isinstance(orders, list) and all(isinstance(o, dict) for o in orders)):
        problems.append("[[orders]] is not a list of tables")
        orders = []
    for i, o in enumerate(orders, 1):
        problems += [f"[[orders]] {i} missing {k}" for k in ORDER_KEYS if k not in o]
        problems += [f"[[orders]] {i} unknown key {k}" for k in o if k not in ORDER_KEYS + ORDER_OPTIONAL_KEYS]
        for k in ("at_s", "patrol_s", "revisit_s"):
            if k in o and (not isinstance(o[k], (int, float)) or isinstance(o[k], bool)):
                problems.append(f"[[orders]] {i} {k} is not a number: {o[k]!r}")
        if "text" in o and not isinstance(o["text"], str):
            problems.append(f"[[orders]] {i} text is not words: {o['text']!r}")
        for k in ("targets", "about"):
            if k in o and not (isinstance(o[k], list) and all(isinstance(t, str) for t in o[k])):
                problems.append(f"[[orders]] {i} {k} is not a list of place ids: {o[k]!r}")
    battery = data.get("battery", {})
    if not isinstance(battery, dict):
        problems.append("[battery] is not a section")
        battery = {}
    elif "battery" in data:
        problems += [f"[battery] missing {k}" for k in BATTERY_KEYS if k not in battery]
        problems += [f"[battery] unknown key {k}" for k in battery if k not in BATTERY_KEYS]
        problems += [f"[battery] {k} is not a number: {battery[k]!r}" for k in BATTERY_KEYS
                     if k in battery and (not isinstance(battery[k], (int, float)) or isinstance(battery[k], bool))]
    got = data.get("mission")
    if not isinstance(got, dict):
        problems.append("missing section [mission]")
    else:
        problems += [f"[mission] missing {k}" for k in KEYS if k not in got]
        problems += [f"[mission] unknown key {k}" for k in got if k not in KEYS + OPTIONAL_KEYS]
        if "kind" in got and not isinstance(got["kind"], str):
            problems.append(f"[mission] kind is not text: {got['kind']!r}")
        if "patrol_s" in got and (not isinstance(got["patrol_s"], (int, float)) or isinstance(got["patrol_s"], bool)):
            problems.append(f"[mission] patrol_s is not a number: {got['patrol_s']!r}")
        if "pads_at" in got and not (isinstance(got["pads_at"], list) and len(got["pads_at"]) == 2 and all(
                isinstance(v, (int, float)) and not isinstance(v, bool) for v in got["pads_at"])):
            problems.append(f"[mission] pads_at is not [x, y]: {got['pads_at']!r}")
        for k in ("name", "text"):
            if k in got and not isinstance(got[k], str):
                problems.append(f"[mission] {k} is not text: {got[k]!r}")
        for k in ("speed_mps", "deadline_s", "place_spacing_m"):
            if k in got and (not isinstance(got[k], (int, float)) or isinstance(got[k], bool)):
                problems.append(f"[mission] {k} is not a number: {got[k]!r}")
        if "targets" in got and not (isinstance(got["targets"], list) and all(isinstance(t, str) for t in got["targets"])):
            problems.append(f"[mission] targets is not a list of place ids: {got['targets']!r}")
        if "speeds_mps" in got and not (isinstance(got["speeds_mps"], list) and all(
                isinstance(v, (int, float)) and not isinstance(v, bool) for v in got["speeds_mps"])):
            problems.append(f"[mission] speeds_mps is not a list of numbers: {got['speeds_mps']!r}")
    if problems:
        raise ValueError(f"not a valid navigation mission{' ' + source if source else ''}: " + "; ".join(problems))
    return NavMission(got["name"], " ".join(got["text"].split()), tuple(got["targets"]),
                      tuple(float(v) for v in got["speeds_mps"]), float(got["speed_mps"]), float(got["deadline_s"]),
                      float(got["place_spacing_m"]), got.get("kind", "visit"), float(got.get("patrol_s", 0.0)),
                      **{k: float(v) for k, v in battery.items()},
                      orders=tuple(Order(float(o["at_s"]), " ".join(o["text"].split()),
                                         None if "targets" not in o else tuple(o["targets"]),
                                         None if "patrol_s" not in o else float(o["patrol_s"]),
                                         tuple(o.get("about", ())), None if "revisit_s" not in o else float(o["revisit_s"])) for o in orders),
                      search=None if search is None else Search(**{k: (float(v) if k == "sight_m" else v)
                                                                   for k, v in search.items()}),
                      pads_at=tuple(float(v) for v in got.get("pads_at", (0.0, 0.0))))


def load_mission(path: str) -> NavMission:
    if not os.path.isfile(path):
        raise ValueError(f"no mission file at {path}")
    return parse_mission(load_toml(path), path)


def town_scenario(nav: Any, mission: NavMission, pad: tuple[float, float] = (0.0, 0.0), drone: str = DRONE,
                  inset_m: float = DEFAULT_INSET_M) -> Scenario:
    x0, y0, x1, y1 = town_bounds(nav, inset_m)
    reach = 2.0 * max(x1 - x0, y1 - y0) + 1000.0
    return parse({
        "scenario_id": f"nav_{mission.name}", "random_seed": 0, "faults": [],
        "description": f"One agent navigating {nav.town.name}: {mission.text}",
        "mission": {"type": "distributed_search", "deadline_s": mission.deadline_s, "required_coverage": 1.0,
                    "targets_to_find": 0},
        "base": {"position": [pad[0], pad[1]]},
        "network": {"profile": "perfect", "communication_range_m": reach},
        "detection": {"radius_m": 10.0, "min_observation_s": 2.0, "line_of_sight": False},
        "battery": {"capacity": 100.0, "hover_drain_per_s": mission.hover_drain_per_s,
                    "move_drain_per_m": mission.move_drain_per_m, "reserve": mission.reserve},
        "safety": {"min_separation_m": 2.0},
        "targets": {"count": 0, "placement": "random_in_sectors", "min_spacing_m": 0.0},
        "vehicles": [{"id": drone, "start": [pad[0], pad[1], 0.0]}],
        "sectors": [{"id": "TOWN", "bounds": [x0, y0, x1, y1]}],
        "restricted_zones": [],
    }, source=f"town_scenario({mission.name})")
