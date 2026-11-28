#!/usr/bin/env python3
"""One agent navigating the town in a closed loop: it is given a mission in words, and flies it.

    python scripts/nav_agent.py --policy rule                 # the baseline: nearest place first
    python scripts/nav_agent.py --policy echo                 # the LLM policy with the echo stand-in
    python scripts/nav_agent.py --policy ollama --ollama-host http://127.0.0.1:11435     # the real model
    python scripts/nav_agent.py --places                      # list the town's named places, fly nothing
    python scripts/nav_agent.py --sim airsim --policy rule    # LIVE, in CarlaAir: the rule navigator
    python scripts/nav_agent.py --sim airsim --policy ollama --ollama-host http://127.0.0.1:11435   # LIVE, the model

WHAT IT DOES. Reads the static map and a mission (`agentic_nav/missions/`),
makes the town's named places, and flies ONE agent on the MOCK town (or, with
`--sim airsim`, in CarlaAir): the
study's own agent loop, sensors, executor and guardian (given the static map)
round a navigation policy. Each choice is one tool -- go to a place, hold,
return home, land, finish -- turned into a planned route, checked by the
guardian, flown, and its result handed back for the next choice.

POLICIES: `rule` (nearest place first; the baseline and the fallback);
`echo` (the LLM policy asked through a stand-in that answers what the rule
would: it must fly the rule's flight exactly, which shows the asking, reading
and executing path is sound); and `ollama`, THE REAL MODEL -- the study's
pinned one (`configs/llm/default.toml`: llama3.3:70b at its digest,
temperature 0) on the server at `--ollama-host`, normally Vega through the
SSH tunnel. The server is checked before and after: one that does not serve
exactly that model is not asked, and the run says so.

LIVE, `--sim airsim`. CarlaAir must be up on Town10HD, a fresh launch, with
ONE drone declared; the script resets the scene, as every flight script
does. The loop is the same; the simulator is outside it
(`fly_nav_agent_live`). The drone's collision record is polled ten times a
second while it flies, and a flight whose polling did not work is NOT MET.
With the real model, the server is asked one small question BEFORE the drone
takes off, so the model is loaded and the first real ask does not wait 36 to
54 s for that with the drone in the air. WHILE THE MODEL IS ASKED THE DRONE
HOVERS: it is asked only when no skill is flying, and nothing is commanded
until it answers. So live, the time of the flight already holds every ask.
`echo` is refused live: it would fly the rule's flight, which `rule` flies.

TIME, WITH A REAL MODEL. The mock's clock does not run while the model
thinks; a real drone would hover. So the summary gives both: the mock's
flying time, and that plus every second spent asking -- what the mission
would have taken with the drone hovering through each ask. The second is
arithmetic on two measurements, not a flight.

THE MOCK IS NOT EVIDENCE of what a drone does in CarlaAir. It shows the loop
closes and every command passes the guardian.

A PATROL (`--mission agentic_nav/missions/patrol_4h.toml`, or `patrol_30min`)
is the same loop for hours: the places again and again, a battery that
charges only on the pad. Every choice is printed as it is made and written
at once to `<stem>.progress.jsonl`, so a run that dies in its third hour has
left three hours on disk.

Writes `runs/nav-agent/nav-agent-<sim>-<stamp>[-label].jsonl` and `.md`; the
stamp is when the run began.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav.nav_agent_flight import fly_nav_agent_live, fly_nav_agent_on_mock  # noqa: E402
from agentic_nav.nav_ask import NavOllamaAsk  # noqa: E402
from agentic_nav.nav_mission import load_mission  # noqa: E402
from agentic_nav.nav_policy import echo_ask  # noqa: E402
from agentic_nav.places import make_places  # noqa: E402
from agentic_uav.control.static_nav import StaticNav, parse_static_map  # noqa: E402
from agentic_uav.core.clock import RealClock  # noqa: E402
from agentic_uav.experiments.llm import load_llm, preflight  # noqa: E402
from agentic_uav.experiments.provenance import provenance  # noqa: E402
from agentic_uav.experiments.runner import load_toml  # noqa: E402
from agentic_uav.simulator.airsim_adapter import AIRSIM_PORT, AirSimAdapter  # noqa: E402

DEFAULT_MAP = os.path.join(ROOT, "configs", "staticmap", "town10hd.toml")
DEFAULT_MISSION = os.path.join(ROOT, "agentic_nav", "missions", "patrol4.toml")
DEFAULT_OUT = os.path.join(ROOT, "runs", "nav-agent")


def thinking(run) -> dict:
    """Every ask's wall-clock seconds, from the policy's log: how many, the total, the median and the longest."""
    asked = sorted(s for e in run.decisions.get("log", []) for s in e.get("latency_s", []))
    if not asked:
        return {"asks": 0, "total_s": 0.0, "median_s": 0.0, "max_s": 0.0}
    mid = len(asked) // 2
    median = asked[mid] if len(asked) % 2 else (asked[mid - 1] + asked[mid]) / 2.0
    return {"asks": len(asked), "total_s": round(sum(asked), 3), "median_s": round(median, 3), "max_s": asked[-1]}


def summary(run, places, started_wall: str, nav, model: str = "", sim: str = "mock") -> list[str]:
    m = run.mission
    live = sim != "mock"
    lines = [f"# Navigation agent — {'CarlaAir, live' if live else 'mock'}, policy `{run.policy}`" + (f", model `{model}`" if model else ""), "",
             f"Run {started_wall}, `scripts/nav_agent.py`. Map {nav.town.name} ({nav.cfg.sha256[:12]}…), "
             f"{len(places)} named places at {m.place_spacing_m:g} m spacing.", "",
             f"**Mission `{m.name}`:** {m.text}", "",
             "| Place | x | y | Arrival height m |", "|---|---|---|---|"]
    lines += [f"| {t} | {places[t].x:.0f} | {places[t].y:.0f} | {places[t].altitude_m:g} |" for t in m.targets]
    if m.kind == "patrol":
        book = run.book
        lines += ["", "## The patrol", "", "| Place | Visits | Longest without a visit s |", "|---|---|---|"]
        lines += [f"| {t} | {book['visits'][t]} | {book['longest_gap_s'][t]:.0f} |" for t in m.targets]
        b = book.get("battery")
        if b:
            lines += ["", f"Battery: lowest {b['lowest']:.1f} % (reserve {b['reserve']:g} %), charged {b['charges']} "
                      f"times, {b['charged_s']:.0f} s on the pad charging; {b['level']:.1f} % at the end."]
        if book.get("ended"):
            lines += ["", f"**Ended early:** {book['ended']}."]
    lines += ["", "## The choices", "",
              "| At s | Who | Its plan | Tool | Parameters | The rule would | Asked for s | Problems |",
              "|---|---|---|---|---|---|---|---|"]
    t0 = run.decisions["log"][0]["at"] if live and run.decisions["log"] else 0.0     # live, the clock is the wall's
    for e in run.decisions["log"]:
        if e["kind"] == "procedural":
            continue
        d = e["decision"]
        tool = e.get("tool") or ""
        if e["kind"] == "rule":
            tool, params, rule, asked = d.get("skill", d["kind"]), d.get("objective") or "", "—", "—"
        else:
            params = json.dumps(e.get("parameters", {}), sort_keys=True)
            rule = "the same" if e.get("agreed") else (e["rule"]["tool"] + " " + json.dumps(e["rule"]["parameters"], sort_keys=True))
            asked = ", ".join(f"{s:g}" for s in e.get("latency_s", []))
        plan = ", ".join(e.get("plan") or []) or "—"
        lines.append(f"| {e['at'] - t0:.1f} | {e['kind']} | {plan} | {tool} | {params} | {rule} | {asked} | "
                     f"{'; '.join(e.get('problems', [])) or ''} |")
    lines += ["", "## What flew", "", "| # | Skill | How it ended |", "|---|---|---|"]
    lines += [f"| {i} | {s} | {how} |" for i, (s, how) in enumerate(run.skills)]
    kinds = ", ".join(f"{n} {k}" for k, n in sorted(run.decisions["decisions"].items()))
    lines += ["", f"Decisions: {kinds}. Guardian: {run.guardian['approved']} decisions approved as proposed, "
              f"{len(run.guardian['interventions'])} interventions.",
              f"Reached, judged from the path: {', '.join(run.reached) or 'nothing'}. "
              f"{run.distance_m:.0f} m flown in {run.duration_s:.0f} s "
              + ("from the task given to the end, on the polled path." if live else "of the mock's clock.")]
    if live:
        polling = run.live["collision_polling"]
        hits = [c for c in run.contacts if c.get("kind") != "ground"]
        lines += [f"Contacts with anything but the ground: {len(hits)}" + (f" (first: {hits[0]['object']})" if hits else "")
                  + f" (polled every {polling['interval_s']:g} s while it flew: {polling['samples']} samples, "
                  f"{polling['sample_errors']} failed"
                  + (f"; {len(polling['camera'])} with the free camera, set aside" if polling["camera"] else "") + ")."]
    t = thinking(run)
    if model:
        tokens = sum(e.get("tokens", 0) for e in run.decisions["log"])
        largest = max((e.get("tokens", 0) for e in run.decisions["log"]), default=0)
        lines += [f"The model was asked {t['asks']} times: {t['total_s']:.1f} s in all, median {t['median_s']:.2f} s, "
                  f"longest {t['max_s']:.2f} s" + (f"; {tokens} tokens" if tokens else "") + ". " + (
                      "The drone hovered through every ask, so the flight's time above already holds them." if live else
                      f"With the drone hovering through every ask the mission would have taken "
                      f"{run.duration_s + t['total_s']:.0f} s (the mock's flying time plus the asking: arithmetic, "
                      "not a flight).")]
        if largest:
            lines += [f"The largest single choice took {largest} tokens, question and answer together."]
    lines += ["",
              f"**Mission: {'MET' if run.met else 'NOT MET'}** — {run.why}."]
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="One agent navigating the town in a closed loop.")
    parser.add_argument("--sim", choices=("mock", "airsim"), default="mock")
    parser.add_argument("--policy", choices=("rule", "echo", "ollama"), default="rule")
    parser.add_argument("--ollama-host", metavar="URL", help="with --policy ollama: the server, e.g. http://127.0.0.1:11435")
    parser.add_argument("--llm", default="default", help="the model manifest in configs/llm/ (default: the pinned 70B)")
    parser.add_argument("--mission", default=DEFAULT_MISSION)
    parser.add_argument("--map", default=DEFAULT_MAP, help="the static-map manifest")
    parser.add_argument("--places", action="store_true", help="list the named places and stop")
    parser.add_argument("--out", default=DEFAULT_OUT)
    parser.add_argument("--block", metavar="LABEL", help="short label appended to the file names")
    parser.add_argument("--host", default="127.0.0.1", help="AirSim host")
    parser.add_argument("--port", type=int, default=AIRSIM_PORT)
    args = parser.parse_args(argv)
    if args.sim == "airsim" and args.policy == "echo":
        parser.error("--policy echo is for the mock: live it would fly the rule's flight, which --policy rule flies")
    if (args.policy == "ollama") != bool(args.ollama_host):
        parser.error("--policy ollama and --ollama-host go together")
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, OSError):
        pass

    started_wall = time.strftime("%Y-%m-%dT%H:%M:%S")
    print("reading the static map ...", flush=True)
    nav = StaticNav(parse_static_map(load_toml(args.map), args.map))
    mission = load_mission(args.mission)
    places = make_places(nav, mission.place_spacing_m)
    if args.places:
        print(f"{len(places)} places at {mission.place_spacing_m:g} m spacing (x, y, arrival height):")
        for p in places.values():
            print(f"  {p.id}  ({p.x:7.1f}, {p.y:7.1f})  {p.altitude_m:g} m")
        return 0
    ask, model, served = (None if args.policy == "rule" else echo_ask), "", {}
    if args.policy == "ollama":
        config = load_llm(args.llm)
        try:
            before = preflight(config, args.ollama_host)
        except Exception as exc:                  # nothing listening: the tunnel is down, or the server is
            print(f"NOT RUN: no Ollama server answered at {args.ollama_host}: {exc!r}")
            return 2
        if before:
            print("NOT RUN: " + "; ".join(before))
            return 2
        ask, model = NavOllamaAsk(config, args.ollama_host), config.model
        served = {"model": config.as_json(), "endpoint": args.ollama_host}
        if args.sim == "airsim":                  # before the drone leaves the ground
            print(f"loading {config.model} at {args.ollama_host} (up to a minute) ...", flush=True)
            began = time.perf_counter()
            try:
                ask.warm_up()
            except Exception as exc:
                print(f"NOT RUN: the model did not answer the warm-up question: {exc!r}")
                return 2
            served["warm_up_s"] = round(time.perf_counter() - began, 1)
            print(f"loaded: answered in {served['warm_up_s']:g} s", flush=True)
        print(f"asking {config.model} at {args.ollama_host} ...", flush=True)
    wall = time.perf_counter()
    kind = "rule" if args.policy == "rule" else "llm"
    os.makedirs(args.out, exist_ok=True)
    stem = os.path.join(args.out, f"nav-agent-{args.sim}-{time.strftime('%Y%m%d-%H%M%S')}" + (f"-{args.block}" if args.block else ""))
    progress = open(stem + ".progress.jsonl", "w", encoding="utf-8", newline="\n") if mission.kind == "patrol" else None
    first: list[float] = []

    def on_decision(entry: dict) -> None:
        """Each choice as it is made: on disk at once, and one line on the screen."""
        first[:] = first or [entry["at"]]
        progress.write(json.dumps(entry, sort_keys=True, default=str) + "\n")
        progress.flush()
        if entry["kind"] == "procedural":
            return
        d = entry["decision"]
        what = (f"{entry.get('tool')} {json.dumps(entry.get('parameters', {}), sort_keys=True)}" if entry.get("tool")
                else f"{d.get('skill', d['kind'])} {d.get('objective') or ''}")
        asked = f"  asked {sum(entry['latency_s']):.1f} s" if entry.get("latency_s") else ""
        print(f"[{entry['at'] - first[0]:7.0f} s] {entry['kind']:<9} {what}  battery {entry.get('battery', 0):.1f} %{asked}"
              + (f"  PROBLEMS: {'; '.join(entry['problems'])}" if entry.get("problems") else ""), flush=True)
    sink = on_decision if progress is not None else None
    if args.sim == "mock":
        run = fly_nav_agent_on_mock(nav, mission, kind, ask, places=places, on_decision=sink)
    else:
        print(f"connecting to the simulator at {args.host}:{args.port}, resetting the scene ...", flush=True)

        def connect():
            return AirSimAdapter.connect(args.host, args.port)
        run = fly_nav_agent_live(nav, mission, connect(), connect, RealClock(), kind, ask, places=places,
                                 on_decision=sink)
    if progress is not None:
        progress.close()
    lines = summary(run, places, started_wall, nav, model, args.sim)
    if args.policy == "ollama":
        try:
            after = preflight(load_llm(args.llm), args.ollama_host)
        except Exception as exc:
            after = [f"the server did not answer afterwards: {exc!r}"]
        served["preflight_after"] = after
        if after:
            lines += ["", "**The server was not the pinned model's at the end:** " + "; ".join(after)]
    print("\n".join(lines))
    record = {"t": started_wall, "sim": args.sim, "ask": args.policy, "llm": served, "thinking": thinking(run),
              "static_map": nav.as_json(),
              "places": {k: p.as_json() for k, p in places.items()}, "wall_s": round(time.perf_counter() - wall, 1),
              "code": provenance(), **run.as_json()}
    with open(stem + ".jsonl", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(record, sort_keys=True, default=str) + "\n")
    with open(stem + ".md", "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines) + "\n")
    print(f"raw     : {stem}.jsonl\nsummary : {stem}.md")
    return 0 if run.met else 1


if __name__ == "__main__":
    raise SystemExit(main())
