"""A running mission, as the top view shows it: its clock, its vehicles, and every word between them (2026-11-25).

    feed = MissionFeed()
    feed.add(line)            # each line of a team flight's <stem>.progress.jsonl, as it is written
    feed.snapshot()           # for the page: mission time, drones and cars, each one's latest, the message board

What a flight writes as it goes (`scripts/nav_team.py`, one JSON object per decision) is all this reads: the
vehicle (`drone`), the mission clock (`at`, and `decided_at` when the model's time is paid), the choice (`tool`,
`parameters`), the battery, and the words sent (`said`: to the team or to one vehicle). A car is a vehicle named
CarN or whose context says `kind: car`. Nothing here talks to a simulator or a model: the top view's server finds
the file (on this machine or on Vega) and hands the lines over.

`compact(rec)` keeps only those fields: what is sent from Vega, where a four-hour record grows to some 33 MB because
every line also holds the model's whole context.
"""

from __future__ import annotations

import json
from typing import Any

__all__ = ["MissionFeed", "compact", "KEEP_MESSAGES", "TRAIL_N"]

KEEP_MESSAGES = 2000
TRAIL_N = 60                 # each vehicle's last positions kept, one per decision
TRACKS_N = 40                # each vehicle's last flights or drives kept, each as its route


def compact(rec: dict[str, Any]) -> dict[str, Any]:
    """The fields of one progress record the top view uses."""
    out = {k: rec[k] for k in ("drone", "at", "decided_at", "kind", "tool", "parameters", "battery", "said") if k in rec}
    if "said" not in out and rec.get("kind") in ("llm", "corrected") and rec.get("replies"):
        # The live record is written before the words are added to it (`NavPolicy` records, then sends): the words
        # are the used reply's own "say", the last reply.
        try:
            said = json.loads(rec["replies"][-1]).get("say")
        except (ValueError, AttributeError):
            said = None
        if isinstance(said, list):
            out["said"] = said
    context = rec.get("context") or {}
    you = context.get("you") or {}
    if you.get("kind"):
        out["vehicle_kind"] = you["kind"]
    if isinstance(you.get("x"), (int, float)) and isinstance(you.get("y"), (int, float)):
        out["pos"] = [you["x"], you["y"], you.get("altitude_m", 0.0)]      # the mission frame: the drones' own
        out["airborne"] = bool(you.get("airborne", False))
    places = context.get("places") or {}
    if places:
        out["places"] = {n: [p["x"], p["y"]] for n, p in places.items() if isinstance(p, dict) and "x" in p and "y" in p}
    book = ((context.get("patrol") or {}).get("places")) or {}
    if book:
        out["book"] = {n: [r.get("team_visits"), r.get("since_last_visit_by_anyone_s"), r.get("teammate_at_or_going")]
                       for n, r in book.items() if isinstance(r, dict)}
    decision = rec.get("decision") or {}
    if decision.get("objective"):
        out["objective"] = decision["objective"]
    route = (decision.get("command") or {}).get("waypoints") or decision.get("waypoints")
    if route:                                       # the track it was sent along: a drone's waypoints, a car's road
        out["route"] = [[round(p["x"], 1), round(p["y"], 1)] if isinstance(p, dict) else [round(p[0], 1), round(p[1], 1)]
                        for p in route]
    return out


class MissionFeed:
    def __init__(self) -> None:
        self.first_at: float | None = None
        self.last_at: float | None = None
        self.vehicles: dict[str, dict[str, Any]] = {}
        self.messages: list[dict[str, Any]] = []
        self.decisions = 0
        self.bad_lines = 0
        self.places: dict[str, list[float]] = {}
        self.place_book: dict[str, dict[str, Any]] = {}

    def add(self, line: str | dict[str, Any]) -> None:
        if isinstance(line, str):
            line = line.strip()
            if not line:
                return
            try:
                rec = json.loads(line)
            except ValueError:                      # a line still being written, or not a record
                self.bad_lines += 1
                return
        else:
            rec = line
        name = rec.get("drone")
        if not isinstance(name, str) or not isinstance(rec.get("at"), (int, float)):
            return
        if "context" in rec or "replies" in rec or "decision" in rec:     # a full record; one cut on Vega is not cut twice
            rec = compact(rec)
        at = float(rec.get("decided_at") or rec["at"])
        self.first_at = at if self.first_at is None else min(self.first_at, float(rec["at"]))
        self.last_at = at if self.last_at is None else max(self.last_at, at)
        kind = "car" if rec.get("vehicle_kind") == "car" or name.lower().startswith("car") else "drone"
        v = self.vehicles.setdefault(name, {"kind": kind, "choices": 0})
        v["kind"] = kind if kind == "car" else v["kind"]
        if rec.get("battery") is not None:
            v["battery"] = round(float(rec["battery"]), 1)
        if rec.get("pos"):
            v["pos"], v["airborne"] = [round(float(c), 1) for c in rec["pos"]], rec.get("airborne", False)
            trail = v.setdefault("trail", [])
            if not trail or trail[-1] != v["pos"][:2]:
                trail.append(v["pos"][:2])
                del trail[:-TRAIL_N]
        if rec.get("route") and rec.get("pos"):
            tracks = v.setdefault("tracks", [])
            tracks.append([rec["pos"][:2]] + rec["route"])
            del tracks[:-TRACKS_N]
        for n, xy in (rec.get("places") or {}).items():
            self.places[n] = [round(float(xy[0]), 1), round(float(xy[1]), 1)]
        for n, (visits, since, holder) in (rec.get("book") or {}).items():
            row = self.place_book.setdefault(n, {"visits": 0, "last_visit_at": None})
            if isinstance(visits, int):
                row["visits"] = max(row["visits"], visits)
            if isinstance(since, (int, float)):
                seen = float(rec["at"]) - since
                if row["last_visit_at"] is None or seen > row["last_visit_at"]:
                    row["last_visit_at"] = seen
            row["holder"] = holder
        if rec.get("kind") != "procedural":
            self.decisions += 1
            v["choices"] += 1
        if rec.get("tool"):
            v.update(tool=rec["tool"], parameters=rec.get("parameters") or {}, at=at)
        elif rec.get("objective"):
            v.update(doing=rec["objective"])
        for word in rec.get("said") or []:
            if isinstance(word, dict) and isinstance(word.get("text"), str):
                self.messages.append({"at": at, "from": name, "to": word.get("to"), "text": word["text"]})
        if len(self.messages) > KEEP_MESSAGES:
            del self.messages[:len(self.messages) - KEEP_MESSAGES]

    def snapshot(self, last_messages: int = 400) -> dict[str, Any]:
        start = self.first_at or 0.0
        vehicles = {}
        for name, v in sorted(self.vehicles.items()):
            row = {"kind": v["kind"], "choices": v["choices"]}
            for k in ("battery", "tool", "parameters", "doing", "pos", "airborne", "trail", "tracks"):
                if k in v:
                    row[k] = v[k]
            if "at" in v:
                row["at_s"] = round(v["at"] - start, 1)
            vehicles[name] = row
        return {"mission_time_s": None if self.last_at is None else round(self.last_at - start, 1),
                "drones": sum(1 for v in self.vehicles.values() if v["kind"] == "drone"),
                "cars": sum(1 for v in self.vehicles.values() if v["kind"] == "car"),
                "decisions": self.decisions, "vehicles": vehicles, "messages_total": len(self.messages),
                "places": {n: {"x": xy[0], "y": xy[1], "visits": self.place_book.get(n, {}).get("visits", 0),
                               "since_s": None if self.place_book.get(n, {}).get("last_visit_at") is None or self.last_at is None
                               else round(self.last_at - self.place_book[n]["last_visit_at"]),
                               "holder": self.place_book.get(n, {}).get("holder")}
                           for n, xy in sorted(self.places.items())},
                "messages": [dict(m, at_s=round(m["at"] - start, 1)) for m in self.messages[-last_messages:]]}
