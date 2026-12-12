#!/usr/bin/env python3
"""A team of agents navigating the town on one mission, each choosing for its own drone.

    python scripts/nav_team.py --drones 2                                   # the rule navigators, on the mock
    python scripts/nav_team.py --drones 4 --mission agentic_nav/missions/team_patrol_4h.toml
    python scripts/nav_team.py --drones 2 --policy echo                     # the model's path, with a stand-in
    python scripts/nav_team.py --drones 2 --policy ollama --ollama-host http://127.0.0.1:11435

THE MOCK ONLY, so far (stages S1 and S2 of the swarm). Every drone is its own
agent: its own book, battery, guardian and navigator, on its own pad. The
mission is given to all of them in the same words and gives nobody a place.
They hear each other's status and announced routes, a model may send words
(`say`), and a flight whose route comes too near a teammate in the air is
refused (`agentic_nav/team.py`). ONE MODEL serves the whole team, one ask
at a time.

THE MODEL'S TIME (2026-11-22). By default the mock's clock stands still while
the model is asked. `--think-s 10` pays it: each drone waits 10 s of mission
time for every answer, hovering or on its pad, while the others fly on.
`--parallel` then sends the asks of drones waiting at once to the server
together (start the server with OLLAMA_NUM_PARALLEL); `--ahead-s 20` asks
ahead while a drone flies to a place, for its arrival (`NavPolicy`).
`--ollama-host A,B` gives each block of drones its own server, each still
answering one ask at a time (`SplitAsk`; needs --think-s): the way to
answer several drones at once without changing the answers.

`rule` is the baseline: each drone goes to the place that has waited longest
for anyone, first one no teammate is flying to. `echo` answers what the
rule would, through the model's own path. `ollama` is the real model.

Every choice is printed as it is made and written at once to
`<stem>.progress.jsonl`. Writes `runs/nav-team/nav-team-<mock|airsim>-<stamp>[-label].jsonl`
and `.md`.

THE MOCK IS NOT EVIDENCE of what several drones do in CarlaAir.
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import os
import sys
import time
from dataclasses import replace
from typing import Any

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav.nav_ask import NavOllamaAsk, SplitAsk, split_drones  # noqa: E402
from agentic_nav.nav_mission import as_ordered, load_mission  # noqa: E402
from agentic_nav.nav_policy import echo_ask  # noqa: E402
from agentic_nav.nav_team_flight import fly_nav_team_live, fly_nav_team_on_mock, team_visits  # noqa: E402
from agentic_uav.core.clock import RealClock  # noqa: E402
from agentic_uav.simulator.airsim_adapter import AIRSIM_PORT, AirSimAdapter  # noqa: E402
from agentic_nav.places import make_places  # noqa: E402
from agentic_uav.control.static_nav import StaticNav, parse_static_map  # noqa: E402
from agentic_uav.experiments.llm import preflight  # noqa: E402
from agentic_nav.nav_llm import load_nav_llm  # noqa: E402
from agentic_uav.experiments.provenance import provenance  # noqa: E402
from agentic_uav.experiments.runner import load_toml  # noqa: E402

DEFAULT_MAP = os.path.join(ROOT, "configs", "staticmap", "town10hd.toml")
DEFAULT_MISSION = os.path.join(ROOT, "agentic_nav", "missions", "team_patrol_30min.toml")
DEFAULT_OUT = os.path.join(ROOT, "runs", "nav-team")


def thinking(run) -> dict:
    asked = sorted(s for e in run.each.values() for x in e["decisions"].get("log", []) for s in x.get("latency_s", []))
    if not asked:
        return {"asks": 0, "total_s": 0.0, "median_s": 0.0, "max_s": 0.0}
    mid = len(asked) // 2
    median = asked[mid] if len(asked) % 2 else (asked[mid - 1] + asked[mid]) / 2.0
    return {"asks": len(asked), "total_s": round(sum(asked), 3), "median_s": round(median, 3), "max_s": asked[-1]}


def teamwork(run) -> dict:
    """How the team worked together, from what each drone chose and said (2026-11-26). Reported, never judged.

    The model's FIRST answer, before any correction. A choice of a place a teammate was at or going to
    (`teammate_at_or_going`, in every team context) is a CLASH:
    the team's check then refuses it, or two drones serve one place. With shared plans, a choice of a place in a
    teammate's plan is counted too. Words: to the team (announcing) or to one drone (addressing it)."""
    chose = held = planned = mine = theirs = high = 0
    for name, e in run.each.items():
        for x in e["decisions"]["log"]:
            if not x.get("context") or not x.get("replies"):
                continue
            try:                                     # the model's FIRST answer: what it meant, before any correction
                first = json.loads(x["replies"][0])
            except (ValueError, TypeError):
                continue
            if not isinstance(first, dict) or first.get("selected_tool") not in ("go_to", "wait_for"):
                continue
            target = (first.get("parameters") or {}).get("target")
            row = ((x["context"].get("patrol") or {}).get("places") or {}).get(target) if isinstance(target, str) else None
            if row is None:
                continue
            chose += 1
            high += (x.get("parameters") or {}).get("altitude_m") is not None
            held += bool(row.get("teammate_at_or_going"))
            planned += bool(row.get("in_teammates_plans"))
            own = (x["context"].get("you") or {}).get("claim") or []
            mine += target in own
            theirs += bool(target not in own and row.get("claimed_by"))
    texts = run.radio.get("texts", [])
    to_team = sum(1 for t in texts if t.get("to") == "team")
    to_one = sum(1 for t in texts if t.get("to") not in ("team", "command"))
    return {"go_to_a_place": chose, "to_a_place_a_teammate_held": held, "to_a_place_in_a_teammates_plan": planned,
            "to_a_place_it_claimed": mine, "to_a_place_a_teammate_claimed": theirs, "at_a_height_it_chose": high,
            "held_share": round(held / chose, 3) if chose else None, "words_to_team": to_team, "words_to_one": to_one}


def _lookup_line(run) -> str:
    """NAV-04 arm C: how many look-ups, of what, in how many choices."""
    looks = [x for e in run.each.values() for d in e["decisions"]["log"] for x in d.get("lookups", [])]
    choices = sum(1 for e in run.each.values() for d in e["decisions"]["log"] if d.get("lookups"))
    asked = sum(1 for e in run.each.values() for d in e["decisions"]["log"] if d.get("kind") in
                ("llm", "corrected", "fallback"))
    by: dict[str, int] = {}
    for x in looks:
        by[str(x.get("tool"))] = by.get(str(x.get("tool")), 0) + 1
    return (f"{len(looks)} look-ups in {choices} of {asked} choices"
            + (" (" + ", ".join(f"{n} {t}" for t, n in sorted(by.items())) + ")" if by else ""))


def summary(run, places, started_wall: str, nav, model: str = "") -> list[str]:
    m = run.mission
    lines = [f"# Navigation team — mock, {len(run.drones)} drones, policy `{run.policy}`" + (f", model `{model}`" if model else ""),
             "", f"Run {started_wall}, `scripts/nav_team.py`. Map {nav.town.name} ({nav.cfg.sha256[:12]}…), "
             f"{len(places)} named places at {m.place_spacing_m:g} m spacing. Routes quoted at {m.speed_mps:g} m/s.", "",
             f"**Mission `{m.name}`:** {m.text}", ""]
    if run.search:                              # a search (2026-12-04): the thing, who found and confirmed it, the teamwork
        s = run.search
        lines += ["## The search", "",
                  f"{s['what'].capitalize()} hidden at **{s['truck_spot']}** {tuple(s['truck_xy'])} (search seed "
                  f"{s['seed']}), seen within {s['sight_m']:g} m; what each drone knew of the others: **{s['info']}**."
                  + (" The finder was told to wait **near** it, its spot left free (NAV-04 arm A)."
                     if s.get("finder") == "near" else "")
                  + (" The points beside teammates were shown **with their routes** (NAV-04 arm B)."
                     if s.get("point_routes") else "")
                  + (" The model could **look things up** over MCP before answering (NAV-04 arm C): "
                     + _lookup_line(run) + "." if s.get("lookups") else ""), "",
                  "| | |", "|---|---|",
                  f"| Found | {s['found_by'] or 'nobody'}" + (f", at {s['found_at_s']:g} s" if s['found_by'] else "") + " |",
                  f"| Confirmed | {s['confirmed_by'] or 'nobody'}" + (f", at {s['confirmed_at_s']:g} s" if s['confirmed_by'] else "")
                  + " |",
                  f"| Spots searched | {s['spots_searched']} of {s['spots_total']} |",
                  f"| Spots searched more than once | {s['spots_searched_more_than_once']} |",
                  f"| Spots by each drone | " + ", ".join(f"{d} {n}" for d, n in s["spots_by_drone"].items()) + " |",
                  f"| Messages sent | {s['texts_sent']} |", ""]
        truck = (getattr(run, "live", None) or {}).get("truck") if isinstance(getattr(run, "live", None), dict) else None
        if truck:                               # live, the truck shown for the camera (2026-12-08)
            lines += [f"In CarlaAir a parked truck (`{truck['blueprint']}`) stood on the road at {tuple(truck['xy'])}, "
                      f"{truck['from_spot_m']:g} m from the hidden spot, for the camera. The drones saw the truck by the "
                      f"study's rule, within {s['sight_m']:g} m of the spot on their polled positions, not by looking.", ""]
    lines += ["## The team's patrol", "",
             "| Place | Visits by the team | " + " | ".join(run.drones) + " | Longest without a visit s |",
             "|---|---|" + "---|" * len(run.drones) + "---|"]
    for t in as_ordered(m).targets:
        v = run.visits[t]
        lines.append(f"| {t} | {v['visits']} | " + " | ".join(str(v["by"].get(d, 0)) for d in run.drones)
                     + f" | {v['longest_wait_s']:.0f} |")
    lines += ["", "## Each drone", "",
              "| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |",
              "|---|---|---|---|---|---|---|---|---|"]
    for d in run.drones:
        e = run.each[d]
        log = [x for x in e["decisions"]["log"] if x["kind"] not in ("procedural", "ahead_unused")]
        speeds: dict[str, int] = {}
        for x in log:
            s = x.get("parameters", {}).get("speed_mps")
            if s is not None:
                speeds[f"{s:g}"] = speeds.get(f"{s:g}", 0) + 1
        b = e["book"].get("battery", {})
        low = f"{b['lowest']:.1f}" if "lowest" in b else "— (car)"
        lines.append(f"| {d} | {e['distance_m']:.0f} | {low} | {b.get('charges', 0)} | {len(log)} | "
                     f"{len(e['guardian']['interventions'])} | {sum(1 for s in e['skills'] if s[1] != 'success')} | "
                     f"{e['book'].get('team', {}).get('said', 0)} | "
                     + (", ".join(f"{n} at {s} m/s" for s, n in sorted(speeds.items(), key=lambda r: float(r[0]))) or "—") + " |")
    a = run.apart
    tw = teamwork(run)
    if tw["go_to_a_place"]:
        lines += ["", "## Teamwork", "",
                  f"Of {tw['go_to_a_place']} choices of a place, {tw['to_a_place_a_teammate_held']} "
                  f"({100 * tw['held_share']:.0f} %) were of one a teammate was at or going to"
                  + (f", {tw['to_a_place_in_a_teammates_plan']} of one in a teammate's plan" if tw["to_a_place_in_a_teammates_plan"] else "")
                  + (f", {tw['to_a_place_it_claimed']} of one it had claimed and {tw['to_a_place_a_teammate_claimed']} "
                     "of one only a teammate had" if tw["to_a_place_it_claimed"] or tw["to_a_place_a_teammate_claimed"] else "")
                  + (f", {tw['at_a_height_it_chose']} at a height it chose" if tw["at_a_height_it_chose"] else "")
                  + f". Words: {tw['words_to_team']} to the team, {tw['words_to_one']} to one teammate."]
    bids = {}                                   # the opening bid: each drone's first
    for d in run.drones:
        first = [x["bid"] for x in run.each[d]["decisions"]["log"] if x["kind"] == "bid"]
        if first:
            bids[d] = first[0]
    again = {d: [x for x in run.each[d]["decisions"]["log"] if x["kind"] == "bid" and x.get("again")] for d in run.drones}
    if bids:                                    # the bidding round (2026-11-27): each drone's bids, as its model gave them
        lines += ["", "## The opening bids", "", "Lower: better placed, as each drone's model judged it. — : no usable bid.", "",
                  "| Place | " + " | ".join(bids) + " |", "|---|" + "---|" * len(bids)]
        lines += [f"| {p} | " + " | ".join(f"{b[p]:g}" if p in b else "—" for b in bids.values()) + " |" for p in m.targets]
    air = {d: [x for x in run.each[d]["decisions"]["log"] if x["kind"] != "bid" and x.get("bid")] for d in run.drones}
    if any(air.values()):                       # bids the model changed in a reply, in the air (--bid-anytime, 2026-11-27)
        lines += ["", "## Bids changed in a reply", "",
                  "Each drone's model changed its bid when it judged it should: how often, and its last bid.", "",
                  "| Drone | Bids changed | First at s | Last bid |", "|---|---|---|---|"]
        for d, rows in air.items():
            last = rows[-1]["bid"] if rows else {}
            lines += [f"| {d} | {len(rows)} | {rows[0]['at']:.0f} | " + (", ".join(f"{p} {last[p]:g}" for p in m.targets
                      if p in last) or "--") + " |" if rows else f"| {d} | 0 | -- | -- |"]
    if any(again.values()):                     # bidding again, back on the pad and charged (2026-11-27)
        lines += ["", "## Bids again, after charging", "",
                  "Each drone's bids made again on its pad, charged: at what mission time, and the bid per place.", ""]
        for d, rows in again.items():
            for x in rows:
                lines += [f"- {d} at {x['at']:.0f} s: " + (", ".join(f"{p} {x['bid'][p]:g}" for p in m.targets
                                                                  if p in x["bid"]) or "no usable bid")]
    lines += ["", "## Kept apart", ""]
    if a.get("min_m") is None:
        lines += ["No two drones were in the air at once."]
    else:
        lines += [f"The closest two drones came in the air: {a['min_m']:.1f} m ({a['drones'][0]} and {a['drones'][1]}, at "
                  f"{a['at_s']:.0f} s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.",
                  f"Routes found too near a teammate and not flown (the rule's own tries are counted too): "
                  f"{run.radio['routes_found_too_near']}. Drones in the air are routed {run.radio['clear_m']:g} m apart."]
    texts = run.radio["texts"]
    lines += ["", f"## What was said ({len(texts)} messages)", ""]
    if texts:
        lines += ["| At s | From | To | Text |", "|---|---|---|---|"]
        lines += [f"| {x['at']:.0f} | {x['from']} | {x['to']} | {x['text'].replace('|', '/')} |" for x in texts[:200]]
        if len(texts) > 200:
            lines += [f"... and {len(texts) - 200} more, in the record."]
    else:
        lines += ["Nothing: the rule navigator says nothing." if run.policy == "rule" else "Nothing."]
    if m.orders:
        lines += ["", f"## Command's orders ({len(m.orders)})", ""]
        for o in run.orders:
            lines.append(f"- **{o['at_s']:.0f} s:** {o['text']}")
            for p, w in o.get("about_waits_s", {}).items():
                lines.append(f"  - {p}: longest wait {w['before']} s before the order, {w['after']} s after it "
                             f"({w['visits_after']} visits after)")
            for p, s in o.get("added", {}).items():
                lines.append(f"  - {p} added: first visited " + (f"{s:g} s after the order" if s is not None else "NEVER"))
            if o.get("dropped"):
                lines.append(f"  - dropped: {', '.join(o['dropped'])}")
            if "ended_s" in o:
                lines.append(f"  - the patrol now ends at {o['patrol_s']:g} s; each drone ended at: "
                             + ", ".join(f"{d} {s:.0f} s" for d, s in o["ended_s"].items() if s is not None))
        reports = run.radio.get("reports", [])
        lines += ["", f"## Reports to Command ({len(reports)})", ""]
        lines += [f"- {x['at']:.0f} s, {x['from']}: {x['text']}" for x in reports[:60]] or ["None."]
    t = thinking(run)
    if run.asking:
        a, log = run.asking, [x for e in run.each.values() for x in e["decisions"]["log"]]
        ahead = [x for x in log if "ahead" in x]
        unused = [x for x in log if x["kind"] == "ahead_unused"]
        waited = sum(x.get("thought_s", 0.0) for x in log)
        lines += ["", "## The model's time", "",
                  f"Each answer took {a['think_s']:g} s of mission time (`--think-s`), the drone waiting for it; "
                  + ("the asks of drones waiting at once were made together. "
                     if a["parallel"] else "the server answered one ask at a time. ")
                  + f"They waited {waited:.0f} s in all, across {len(run.drones)} vehicles."]
        if a.get("ahead_s") is not None:
            why: dict[str, int] = {}
            for x in unused:
                k = "a teammate has taken the place it chose" if " has taken " in x["why"] else x["why"].split(":")[0]
                why[k] = why.get(k, 0) + 1
            lines += ["", f"Asked ahead within {a['ahead_s']:g} s of arriving (`--ahead-s`): {len(ahead) + len(unused)} "
                      f"times; the answer used on arriving {len(ahead)} times, set aside {len(unused)}"
                      + (" (" + "; ".join(f"{k}: {n}" for k, n in sorted(why.items(), key=lambda r: -r[1])) + ")"
                         if why else "") + "."]
            rechecked = [x["ahead"]["recheck"] for x in ahead if "recheck" in x["ahead"]]
            rechecked += [x["recheck"] for x in unused if "recheck" in x]
            if rechecked:                       # --ahead-news recheck (2026-12-12): words shown to the model on arriving
                kept = sum(1 for r in rechecked if r.get("kept"))
                took = sorted(r["latency_s"] for r in rechecked if "latency_s" in r)
                lines += [f"Rechecked on arriving, for words heard since the ask (`--ahead-news recheck`): "
                          f"{len(rechecked)} times; the model kept its answer {kept} times, changed it "
                          f"{len(rechecked) - kept}" + (f"; each recheck took {took[len(took) // 2]:.1f} s (median), "
                                                        f"{took[-1]:.1f} s at most" if took else "") + "."]
    if model:
        tokens = [x.get("tokens", 0) for e in run.each.values() for x in e["decisions"]["log"]]
        lines += ["", f"The model was asked {t['asks']} times: {t['total_s']:.1f} s in all, median {t['median_s']:.2f} s, "
                  f"longest {t['max_s']:.2f} s; {sum(tokens)} tokens, the largest single choice {max(tokens, default=0)}. "
                  + ("The mock's clock does not run while the model is asked; live, every drone would hover through its "
                     "own asks, and through its teammates' when the one server is busy." if not run.asking else
                     "The seconds here are the server's, measured; the mission paid the fixed thinking time above.")]
    lines += ["", f"{run.duration_s:.0f} s of the mock's clock.", "",
              f"**Mission: {'MET' if run.met else 'NOT MET'}** — {run.why}."]
    return lines


def with_seed(config: Any, seed: int | None) -> Any:
    """The pinned model's manifest with only its sampling seed changed; as it is, with none given.

    At the pinned seed the team runs are deterministic -- a repeat is the same run choice for choice (S2,
    2026-11-16) -- so the model's own variation is measured across seeds. Everything else stays pinned."""
    return config if seed is None else replace(config, options={**config.options, "seed": int(seed)})


def cut_summary(run: Any, places: dict, mission: Any, floor_m: float, cut_s: float) -> dict[str, Any]:
    """--stop-at-s (2026-11-28): a run stopped early, judged on what it flew up to the cut -- each place's visits and
    longest wait to the cut, how the answers went, and the lowest battery. The full patrol's MET does not apply: the
    drones are stopped in the air, mid-patrol, on purpose. Why: a four-hour patrol takes five hours to fly; its first
    6,000 s already show how a change does, so a change is tried on the cut and only a winner flies the full patrol."""
    paths = {d: [tuple(p) for p in e["path"] if p[0] <= cut_s] for d, e in run.each.items() if e.get("kind") != "car"}
    visits = team_visits(replace(mission, patrol_s=cut_s), places, paths, floor_m)
    kinds: dict[str, int] = {}
    lowest = None
    for e in run.each.values():
        for entry in (e.get("decisions") or {}).get("log", []):
            if entry.get("kind") != "procedural" and entry.get("at", 0.0) <= cut_s:
                kinds[entry["kind"]] = kinds.get(entry["kind"], 0) + 1
        battery = (e.get("book") or {}).get("battery")
        if battery is not None:
            lowest = battery["lowest"] if lowest is None else min(lowest, battery["lowest"])
    asked = sum(kinds.values())
    gaps = [v["longest_wait_s"] for v in visits.values()]
    return {"cut_s": cut_s, "visits": sum(v["visits"] for v in visits.values()),
            "longest_gap_s": max(gaps, default=None), "places": visits, "answers": dict(sorted(kinds.items())),
            "corrected_pct": round(100 * kinds.get("corrected", 0) / asked, 1) if asked else None,
            "fallback_pct": round(100 * kinds.get("fallback", 0) / asked, 1) if asked else None,
            "lowest_battery": lowest}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="A team of agents navigating the town on one mission.")
    parser.add_argument("--drones", type=int, default=2, help="how many drones, 2 to 4 (default 2)")
    parser.add_argument("--policy", choices=("rule", "echo", "ollama"), default="rule")
    parser.add_argument("--sim", choices=("mock", "airsim"), default="mock",
                        help="airsim: LIVE in CarlaAir (Town10HD, a fresh launch), the same team as the mock (2026-11-29)")
    parser.add_argument("--traffic-room", action=argparse.BooleanOptionalAction, default=None,
                        help="keep clear of the traffic's room over every road (default: on live, off on the mock, "
                        "which has no traffic; v25)")
    parser.add_argument("--car-view", choices=("chase", "driver", "above", "none"), default="chase",
                        help="live, with --cars: the first car's camera, shown live in the dashboard's Car view")
    parser.add_argument("--host", default="127.0.0.1", help="with --sim airsim: AirSim's host")
    parser.add_argument("--port", type=int, default=AIRSIM_PORT, help="with --sim airsim: AirSim's port")
    parser.add_argument("--ollama-host", metavar="URL", help="with --policy ollama: the server, e.g. http://127.0.0.1:11435")
    parser.add_argument("--llm", default="default", help="the model manifest in configs/llm/ (default: the pinned 70B)")
    parser.add_argument("--mission", default=DEFAULT_MISSION)
    parser.add_argument("--map", default=DEFAULT_MAP, help="the static-map manifest")
    parser.add_argument("--out", default=DEFAULT_OUT)
    parser.add_argument("--block", metavar="LABEL", help="short label appended to the file names")
    parser.add_argument("--stop-at-s", type=float, metavar="S",
                        help="stop the patrol after S s of mission time and judge it on that stretch: visits, longest "
                        "wait, answers, battery (2026-11-28)")
    parser.add_argument("--seed", type=int, help="with --policy ollama: the model's sampling seed for this run "
                        "(default: the pinned manifest's). At the pinned temperature, 0, it changes nothing")
    parser.add_argument("--search-seed", type=int, metavar="K",
                        help="a search mission (2026-12-04): where the thing is hidden -- seed K takes the K-th of one "
                        "fixed shuffle of the spots, so seeds 0..n-1 hide it at n different spots (default 0)")
    parser.add_argument("--search-info", choices=("board", "talk", "none", "talk_points", "talk_plan"),
                        help="a search mission: what each drone knows of the others' search, over the mission file's: "
                        "the shared board, only what teammates say, or nothing (no messages); talk_points: talk, plus clear points "
                        "within sight of each hovering teammate (2026-12-05); talk_plan: talk_points after a planning round, each drone "
                        "in turn saying its plan before take-off (2026-12-06)")
    parser.add_argument("--point-routes", action="store_true",
                        help="a search in talk_points or talk_plan (NAV-04 arm B, 2026-12-07): the points shown beside "
                        "hovering teammates also get a planned route in \"routes\" (length, time, battery, blocked or "
                        "not), as a spot has")
    parser.add_argument("--show-truck", action=argparse.BooleanOptionalAction, default=True,
                        help="a search flown live (--sim airsim, 2026-12-08): put a parked red truck on the road at the "
                        "hidden spot, for the camera; the drones still see it by the study's rule, by position "
                        "(default on; --no-show-truck for none)")
    parser.add_argument("--lookups", action="store_true",
                        help="a search (NAV-04 arm C, 2026-12-07): before answering, the model may look things up "
                        "over MCP -- points_within_sight and route_to, at most 3 per choice, each paid as an answer's "
                        "thinking time (agentic_nav/lookups.py)")
    parser.add_argument("--start-seed", type=int, help="begin the agents in a seeded order, each up to 5 s later: "
                        "a different start, so a different run (default: roster order, 0.1 s apart)")
    parser.add_argument("--cars", type=int, default=0, help="cars on the roads with the drones, 0 to 2 (default 0)")
    parser.add_argument("--command", action="store_true",
                        help="live command (--sim airsim, 2026-12-11): what you do in the top view while the team flies "
                        "reaches it -- orders in words, a vehicle to pursue (every vehicle may then follow it), the "
                        "camera locked on it. A Command mission (one with [[orders]]): agentic_nav/missions/"
                        "team_command.toml")
    parser.add_argument("--sectors", action="store_true", help="show the drones the town in two suggested halves")
    parser.add_argument("--prompt-order", choices=("sorted", "static-first"), default="sorted",
                        help="the context's order: sorted by key (as every run before), or the parts that do not change "
                        "first, so a server reuses them (faster; the same facts)")
    parser.add_argument("--layers", action=argparse.BooleanOptionalAction, default=True,
                        help="cruising layers (28 and 38 m), on unless --no-layers (2026-11-26): the model may send a "
                        "go_to at a layer, which climbs, flies level and arrives, or leave the height out; it is told at "
                        "which layers a refused route is clear; with --agree each claims a layer too")
    parser.add_argument("--layer-clear-first", action=argparse.BooleanOptionalAction, default=True,
                        help="with layers, on unless --no-layer-clear-first (2026-11-26): a route blocked only at the "
                        "usual heights is shown as clear at its layers (usual_heights_blocked gives the reason), "
                        "not as blocked")
    parser.add_argument("--bid", action="store_true",
                        help="the opening round begins with bids (2026-11-27): every drone's model gives, all at once, "
                        "a number per place to watch -- how costly it is for that drone -- and every bid is shown "
                        "for the claims; implies --agree")
    parser.add_argument("--bid-arrival", action="store_true",
                        help="with --bid: bids are seconds to get to each place, and each drone's model must bid "
                        "again at every place it reaches (2026-11-28); every bid shown with its age")
    parser.add_argument("--speed-table", action="store_true",
                        help="every route from where the drone is shown at every allowed speed: its time, length "
                        "and battery at each (2026-11-28)")
    parser.add_argument("--bid-from-table", action="store_true",
                        help="with --bid-arrival and --speed-table: each bid must be one of the drone's own route "
                        "times to that place, in seconds, at a speed it chooses (2026-11-28)")
    parser.add_argument("--ahead-news", choices=("any", "place", "recheck"), default="place",
                        help="with --ahead-s, which news since an ask ahead sets its answer aside: 'place' (the default "
                        "since 12-12): every order, and a word only if it names the place the answer chose or names no "
                        "place; 'any' word or order (the rule from 11-22 to 12-12); or 'recheck': every order, and for words the "
                        "model is shown its early answer and the words and answers again (2026-12-12)")
    parser.add_argument("--book-flown-only", action="store_true",
                        help="only a route that will be flown stays reserved on the team's board: the rule's fallback "
                        "is worked out quietly, and a step that flies nothing drops any reservation (2026-11-28)")
    parser.add_argument("--refusal-options", action="store_true",
                        help="a route refused for a teammate: the correction says what is clear for the same place "
                        "then, at each speed and height (2026-11-28)")
    parser.add_argument("--bid-anytime", action="store_true",
                        help="with --bid: each drone's model may change its bid in any reply, judged from where it is "
                        "then (2026-11-27); every bid shown with its age")
    parser.add_argument("--rebid", action="store_true",
                        help="with --bid: each drone's model bids again each time it is back on its pad and charged "
                        "(2026-11-27), its new bid shown with how long ago every bid was made")
    parser.add_argument("--agree", action="store_true",
                        help="the team divides the places: each model claims its own, first in an opening round "
                        "before take-off, in start order; claims shown to all, never enforced")
    parser.add_argument("--share-plans", action="store_true",
                        help="post each drone's plan (its next places) on the board; teammates see who means to go where")
    parser.add_argument("--wait-tool", action="store_true",
                        help="offer the model wait_for: hold until a route is clear, then fly it without asking again")
    parser.add_argument("--blocked-at", choices=("now", "answer"), default="now",
                        help="with --show-blocked: check the routes as they are now, or as they will be when the "
                        "answer is acted on (--think-s seconds on)")
    parser.add_argument("--show-blocked", action="store_true", help="tell each drone's model which routes the team's "
                        "route check would refuse now, by speed, and why")
    parser.add_argument("--think-s", type=float, default=0.0, help="the model's time, paid: each drone waits this "
                        "much mission time for each answer (a multiple of 0.5; default 0, the clock stands still)")
    parser.add_argument("--ahead-s", type=float, help="with --think-s: ask ahead when a flight to a place is this "
                        "close to its end, for the arrival")
    parser.add_argument("--parallel", action="store_true", help="with --think-s: the asks of drones waiting at "
                        "once go to the server together (start it with OLLAMA_NUM_PARALLEL)")
    args = parser.parse_args(argv)
    if (args.think_s or args.ahead_s is not None or args.parallel) and args.policy == "rule":
        parser.error("--think-s, --ahead-s and --parallel are the model's: with --policy echo or ollama")
    if (args.ahead_s is not None or args.parallel) and args.think_s <= 0:
        parser.error("--ahead-s and --parallel need --think-s")
    hosts = [h.strip() for h in (args.ollama_host or "").split(",") if h.strip()]
    if not 0 <= args.cars <= 2:
        parser.error("--cars is 0 to 2")
    if len(hosts) > 1 and args.think_s <= 0:
        parser.error("several servers need --think-s: without it the drones never wait at once")
    if len(hosts) > args.drones + args.cars:
        parser.error("at most one server per vehicle")
    if not 2 <= args.drones <= 4:
        parser.error("--drones is 2 to 4")
    if args.rebid and not args.bid:
        parser.error("--rebid goes with --bid")
    if args.bid_arrival and not args.bid:
        parser.error("--bid-arrival goes with --bid")
    if args.bid_from_table and not (args.bid_arrival and args.speed_table):
        parser.error("--bid-from-table goes with --bid-arrival and --speed-table")
    if args.bid_anytime and not args.bid:
        parser.error("--bid-anytime goes with --bid")
    if (args.policy == "ollama") != bool(args.ollama_host):
        parser.error("--policy ollama and --ollama-host go together")
    if args.sim == "airsim" and args.policy == "echo":
        parser.error("live (--sim airsim): the rule or the model")
    if args.seed is not None and args.policy != "ollama":
        parser.error("--seed is the model's: it goes with --policy ollama")
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, OSError):
        pass

    started_wall = time.strftime("%Y-%m-%dT%H:%M:%S")
    print("reading the static map ...", flush=True)
    traffic_room = args.sim == "airsim" if args.traffic_room is None else args.traffic_room
    nav = StaticNav(parse_static_map(load_toml(args.map), args.map), traffic=traffic_room)
    if traffic_room:
        print(f"keeping clear of the traffic's room over every road ({len(nav.town.roads)} road points)", flush=True)
    mission = load_mission(args.mission)
    if mission.kind != "patrol":
        parser.error("a team's mission is a patrol")
    if (args.search_seed is not None or args.search_info or args.point_routes or args.lookups) \
            and mission.search is None:
        parser.error("--search-seed, --search-info, --point-routes and --lookups are for a search mission "
                     "(a [search] table)")
    if args.lookups and args.ahead_s is not None:
        parser.error("--lookups: look-ups are made when the drone is asked, not ahead (--ahead-s)")
    if args.search_info or args.point_routes or args.lookups:
        try:
            mission = dataclasses.replace(mission, search=dataclasses.replace(
                mission.search, info=args.search_info or mission.search.info,
                point_routes=args.point_routes or mission.search.point_routes,
                lookups=args.lookups or mission.search.lookups))
        except ValueError as exc:
            parser.error(str(exc))
    if mission.search is not None and args.sim != "mock" and args.cars:
        parser.error("a search is flown by drones only (no --cars)")
    if args.command and (args.sim != "airsim" or mission.search is not None or not mission.orders):
        parser.error("--command is live (--sim airsim), with a Command mission (one with [[orders]]), not a search")
    if args.stop_at_s is not None and not 0 < args.stop_at_s < mission.patrol_s:
        parser.error(f"--stop-at-s is between 0 and the patrol's {mission.patrol_s:g} s")
    places = make_places(nav, mission.place_spacing_m)
    ask, model, served = (None if args.policy == "rule" else echo_ask), "", {}
    if args.policy == "ollama":
        config, deviation = load_nav_llm(args.llm)
        pinned_seed = config.options.get("seed")
        config = with_seed(config, args.seed)
        for host in hosts:
            try:
                before = preflight(config, host)
            except Exception as exc:
                print(f"NOT RUN: no Ollama server answered at {host}: {exc!r}")
                return 2
            if before:
                print(f"NOT RUN at {host}: " + "; ".join(before))
                return 2
        asks = [NavOllamaAsk(config, host, parallel=args.parallel) for host in hosts]
        roster = [f"Drone{i + 1}" for i in range(args.drones)] + [f"Car{i + 1}" for i in range(args.cars)]
        if args.cars and len(hosts) == args.drones > 1:
            # One drone per server (2026-12-11, after the first live command take, where two drones shared one
            # server and answered in 11-15 s): the cars share Drone1's. The split is in blocks, in this order.
            roster = roster[:1] + roster[args.drones:] + roster[1:args.drones]
        ask, model = (asks[0] if len(asks) == 1 else SplitAsk(asks, roster)), config.model
        served = {"model": config.as_json(), "endpoint": args.ollama_host, "seed": config.options.get("seed"),
                  "pinned_seed": pinned_seed, "temperature": config.options.get("temperature"),
                  "deviation": deviation}
        if len(hosts) > 1:
            served["servers"] = {d: hosts[i] for d, i in split_drones(roster, len(hosts)).items()}
            print("servers: " + ", ".join(f"{v} {h}" for v, h in served["servers"].items()), flush=True)
        if args.sim == "airsim":                  # live: every server loaded before a drone leaves the ground
            for host, a in zip(hosts, asks):
                print(f"loading {config.model} at {host} (up to a minute) ...", flush=True)
                try:
                    a.warm_up()
                except Exception as exc:
                    print(f"NOT RUN: the model at {host} did not answer the warm-up question: {exc!r}")
                    return 2
        print(f"asking {config.model} at {args.ollama_host}, temperature {config.options.get('temperature')}, "
              f"seed {config.options.get('seed')} ...", flush=True)
    wall = time.perf_counter()
    os.makedirs(args.out, exist_ok=True)
    stem = os.path.join(args.out, f"nav-team-{args.sim}-{time.strftime('%Y%m%d-%H%M%S')}" + (f"-{args.block}" if args.block else ""))
    progress = open(stem + ".progress.jsonl", "w", encoding="utf-8", newline="\n")
    first: list[float] = []

    def on_decision(entry: dict) -> None:
        """Each choice as it is made: on disk at once, and one line on the screen."""
        first[:] = first or [entry["at"]]
        progress.write(json.dumps(entry, sort_keys=True, default=str) + "\n")
        progress.flush()
        if entry["kind"] == "procedural":
            return
        if entry["kind"] == "ahead_unused":
            print(f"[{entry['at'] - first[0]:7.0f} s] {entry['drone']} asked ahead for {entry['target']}, set aside: "
                  f"{entry['why']}", flush=True)
            return
        d = entry["decision"]
        what = (f"{entry.get('tool')} {json.dumps(entry.get('parameters', {}), sort_keys=True)}" if entry.get("tool")
                else f"{d.get('skill', d['kind'])} {d.get('objective') or ''}")
        asked = f"  asked {sum(entry['latency_s']):.1f} s" if entry.get("latency_s") else ""
        if entry.get("thought_s") is not None:
            asked += f", waited {entry['thought_s']:g} s" + (" (asked ahead)" if entry.get("ahead") else "")
        print(f"[{entry['at'] - first[0]:7.0f} s] {entry['drone']} {entry['kind']:<9} {what}  battery "
              f"{entry.get('battery', 0):.1f} %{asked}"
              + (f"  PROBLEMS: {'; '.join(entry['problems'])}" if entry.get("problems") else ""), flush=True)
        for word in entry.get("said") or []:
            print(f"            {entry['drone']} to {word.get('to')}: {word.get('text')}", flush=True)

    print(f"{args.drones} drones, mission {mission.name}, routes quoted at {mission.speed_mps:g} m/s ...", flush=True)
    try:
        kind = "rule" if args.policy == "rule" else "llm"
        settings = dict(show_blocked=args.show_blocked, prompt_order=args.prompt_order, blocked_at=args.blocked_at,
                        wait_tool=args.wait_tool, share_plans=args.share_plans, agree=args.agree or args.bid,
                        layers=args.layers, layer_clear_first=args.layer_clear_first, bid=args.bid, rebid=args.rebid,
                        bid_anytime=args.bid_anytime, bid_arrival=args.bid_arrival, speed_table=args.speed_table,
                        bid_from_table=args.bid_from_table, refusal_options=args.refusal_options,
                        book_flown_only=args.book_flown_only, sectors=args.sectors, ahead_news=args.ahead_news)
        if args.sim == "mock":
            run = fly_nav_team_on_mock(nav, mission, args.drones, kind, ask, places=places, max_s=args.stop_at_s,
                                       on_decision=on_decision, start_seed=args.start_seed, think_s=args.think_s,
                                       ahead_s=args.ahead_s, parallel=args.parallel or len(hosts) > 1,
                                       cars=args.cars, search_seed=(args.search_seed if mission.search is not None
                                                                     else None), **settings)
        else:
            print(f"connecting to the simulator at {args.host}:{args.port}, resetting the scene ...", flush=True)

            def connect():
                return AirSimAdapter.connect(args.host, args.port)
            carla_world = None
            if args.cars or args.command or (mission.search is not None and args.show_truck):
                # the cars are CARLA vehicles, and a search's truck is shown as one: CARLA's own port (2000), same host
                import carla
                client = carla.Client(args.host, 2000)
                client.set_timeout(30.0)
                carla_world = client.get_world()
            run = fly_nav_team_live(nav, mission, connect(), connect, RealClock(), args.drones, kind, ask,
                                    places=places, max_s=args.stop_at_s, on_decision=on_decision,
                                    start_seed=args.start_seed, think_s=args.think_s,
                                    parallel=args.parallel or len(hosts) > 1, cars=args.cars,
                                    carla_world=carla_world, ahead_s=args.ahead_s,
                                    car_view=None if args.car_view == "none" else args.car_view,
                                    search_seed=args.search_seed if mission.search is not None else None,
                                    show_truck=args.show_truck, command=args.command, **settings)
    finally:
        progress.close()
    # From here the record is written, and Ctrl+C waits for it (2026-12-11): a second Ctrl+C in the first live
    # command take landed while it was being written, and left it empty -- with it the drones' tracks, so a drone
    # pressed against a building could not be traced. One Ctrl+C stops the flight; the record is always kept.
    import signal
    signal.signal(signal.SIGINT, signal.SIG_IGN)
    print("writing the record (Ctrl+C is ignored until it is written) ...", flush=True)
    # The raw record first (2026-11-29): the first live model flight to reach its end lost it to a bug in the
    # summary below (a KeyError), keeping only the progress file. Rewritten in full at the end.
    with open(stem + ".jsonl", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps({"t": started_wall, "sim": args.sim, "ask": args.policy, "provisional": True,
                                 "stop_at_s": args.stop_at_s, "code": provenance(), **run.as_json()},
                                sort_keys=True, default=str) + "\n")
    lines = summary(run, places, started_wall, nav, model)
    if args.start_seed is not None:
        lines[3:3] = [f"Start seed **{args.start_seed}**: the agents began "
                      + ", ".join(f"{d} at {s:g} s" for d, s in sorted(run.start['delays_s'].items(), key=lambda kv: kv[1]))
                      + ".", ""]
    if served.get("deviation"):
        lines[3:3] = [f"**Temperature {served['temperature']:g}**, sampling seed **{served['seed']}** — manifest "
                      f"`{args.llm}`, a declared deviation from rule {served['deviation']['from']}: "
                      f"{served['deviation']['reason']} (approved: {served['deviation']['approved']}).", ""]
    elif served.get("seed") is not None:
        lines[3:3] = [f"The model's sampling seed: **{served['seed']}** (the pinned manifest's is "
                      f"{served['pinned_seed']}; temperature and everything else as pinned).", ""]
    if args.policy == "ollama":
        after = []
        for host in hosts:
            try:
                after += [f"{host}: {p}" for p in preflight(load_nav_llm(args.llm)[0], host)]
            except Exception as exc:
                after.append(f"the server at {host} did not answer afterwards: {exc!r}")
        served["preflight_after"] = after
        if served.get("servers"):
            lines[3:3] = ["Each drone asked its own server, each answering one ask at a time: "
                          + ", ".join(f"{d} at {h}" for d, h in served["servers"].items()) + ".", ""]
        if after:
            lines += ["", "**The server was not the pinned model's at the end:** " + "; ".join(after)]
    settings = {"layers": args.layers, "layer_clear_first": args.layers and args.layer_clear_first, "agree": args.agree or args.bid, "bid": args.bid, "rebid": args.rebid, "bid_anytime": args.bid_anytime, "bid_arrival": args.bid_arrival, "speed_table": args.speed_table, "bid_from_table": args.bid_from_table, "refusal_options": args.refusal_options, "book_flown_only": args.book_flown_only, "show_blocked": args.show_blocked,
                "blocked_at": args.blocked_at, "wait_tool": args.wait_tool, "share_plans": args.share_plans,
                "prompt_order": args.prompt_order, "cars": args.cars, "sectors": args.sectors}
    if args.ahead_s is not None:
        settings["ahead_news"] = args.ahead_news
    lines[3:3] = ["Settings: " + ", ".join(f"`{k}` {v}" for k, v in settings.items()) + ".", ""]
    cut = None
    if args.stop_at_s is not None:
        cut = cut_summary(run, places, mission, nav.cfg.floor_altitude_m, args.stop_at_s)
        a = cut["answers"]
        lines[3:3] = [f"**Stopped at {args.stop_at_s:g} s on purpose** (`--stop-at-s`): the MET line below is for the "
                      f"full patrol and does not apply. On the stretch flown: {cut['visits']} visits, the longest wait "
                      f"{cut['longest_gap_s']} s; {sum(a.values())} answers -- {a.get('corrected', 0)} corrected "
                      f"({cut['corrected_pct']} %), {a.get('fallback', 0)} fallbacks ({cut['fallback_pct']} %); "
                      f"lowest battery {cut['lowest_battery']} %.", ""]
    print("\n".join(lines))
    record = {"t": started_wall, "sim": args.sim, "ask": args.policy, "llm": served, "thinking": thinking(run),
              "teamwork": teamwork(run), "settings": settings, "stop_at_s": args.stop_at_s, "cut": cut,
              "static_map": nav.as_json(), "places": {k: p.as_json() for k, p in places.items()},
              "wall_s": round(time.perf_counter() - wall, 1), "code": provenance(), **run.as_json()}
    with open(stem + ".jsonl", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(record, sort_keys=True, default=str) + "\n")
    with open(stem + ".md", "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines) + "\n")
    print(f"raw     : {stem}.jsonl\nsummary : {stem}.md")
    return 0 if run.met or cut is not None else 1        # a cut run ends as asked; its numbers are in `cut`


if __name__ == "__main__":
    raise SystemExit(main())
