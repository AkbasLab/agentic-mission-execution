#!/usr/bin/env python3
"""Ask the model again what one drone asked in a past team flight, the way it was asked or a variant of it, and
measure how long each answer takes and whether it chooses the same.

    python scripts/replay_variants.py --records <run>.progress.jsonl[.gz] --drone Drone1 --variant ordered \
        --ollama-host http://127.0.0.1:11681 --n 150 --out replay-ordered.json

WHY (2026-11-25). Each answer takes ~10 s: ~5.5 s reading a ~5,900-token prompt, ~4.7 s writing ~115 tokens
(AUV-12F). A server reuses the start of a prompt it has just read (its prompt cache), but only an UNCHANGED start;
the context is sorted by key, so parts that change every ask ("memory", "mission"'s clock, "now") come before parts
that never change in a patrol ("places", the routes "between" places), and only the system prompt is reused. With a
server per drone, each server sees one drone's asks in turn: the ideal case for reuse. Variants:

    plain           as flown (`nav_policy.render`)
    ordered         the same context, the parts that do not change first: places, speeds, altitude limits, routes
                    (its "between" before "from_here_to"), then the rest as before. The same facts, in another order.
    ordered_short   ordered, and the system prompt asks for a short reply (assessment, plan, words)

One drone's asks only, in their order (`--drone`), as its own server would have had them; each rebuilt exactly
(checked against the record's `prompt_digest`) before any variant is made. Compared with the FIRST reply recorded
then. Reported per ask: seconds, and the server's own counts and times -- prompt tokens it actually read
(`prompt_eval_count`), its reading and writing time, tokens written. Nothing here decides anything for a drone.
"""

from __future__ import annotations

import argparse
import gzip
import json
import os
import sys
import time
from typing import Any

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from agentic_nav.nav_core import PATROL_TOOLS  # noqa: E402
from agentic_nav.nav_policy import (  # noqa: E402
    TEAM_COMMAND_SYSTEM, TEAM_SYSTEM, digest, render, render_static_first, reply_schema)
from agentic_uav.experiments.llm import load_llm, preflight  # noqa: E402
from replay_asks import choice  # noqa: E402

FIRST = ("places", "speeds_allowed_mps", "altitude_limits_m", "routes")
SHORT = ("\n\nKeep the reply short: situation_assessment under 12 words; plan at most 3 places; each \"say\" text "
         "under 10 words.")
VARIANTS = ("plain", "ordered", "ordered_short")


def ordered(context: dict[str, Any], system: str) -> list[dict[str, str]]:
    """The context with the parts that do not change in a patrol first: as a flight asks it with --prompt-order
    static-first (`nav_policy.render_static_first`)."""
    return render_static_first(context, system)


def messages_for(variant: str, context: dict[str, Any], system: str) -> list[dict[str, str]]:
    if variant == "plain":
        return render(context, system)
    if variant == "ordered":
        return ordered(context, system)
    if variant == "ordered_short":
        return ordered(context, system + SHORT)
    raise ValueError(f"variant is one of {VARIANTS}")


def drone_asks(path: str, drone: str, n: int) -> list[dict[str, Any]]:
    """One drone's asks, in order, each rebuilt exactly: (context, system, the first reply then)."""
    opener = gzip.open if path.endswith(".gz") else open
    out = []
    with opener(path, "rt", encoding="utf-8") as f:
        for line in f:
            rec = json.loads(line)
            if rec.get("drone") != drone or not rec.get("replies") or "context" not in rec:
                continue
            for system in (TEAM_SYSTEM, TEAM_COMMAND_SYSTEM):
                if digest(render(rec["context"], system)) == rec.get("prompt_digest"):
                    out.append({"at": rec["at"], "context": rec["context"], "system": system, "then": rec["replies"][0]})
                    break
            if len(out) >= n:
                break
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--records", required=True)
    ap.add_argument("--drone", default="Drone1")
    ap.add_argument("--variant", choices=VARIANTS, required=True)
    ap.add_argument("--ollama-host", required=True)
    ap.add_argument("--n", type=int, default=150)
    ap.add_argument("--llm", default="default")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    import ollama
    config = load_llm(args.llm)
    problems = preflight(config, args.ollama_host)
    if problems:
        print("not the study's model:", problems)
        return 2
    asks = drone_asks(args.records, args.drone, args.n)
    if not asks:
        print("no ask of that drone could be rebuilt exactly")
        return 2
    client = ollama.Client(host=args.ollama_host, timeout=config.timeout_s)
    schema = reply_schema(PATROL_TOOLS, True)
    rows = []
    started_all = time.perf_counter()
    for i, a in enumerate(asks):
        messages = messages_for(args.variant, a["context"], a["system"])
        started = time.perf_counter()
        r = client.chat(model=config.model, messages=messages, format=schema, options=dict(config.options))
        now = r["message"]["content"]
        ns = 1e9
        rows.append({"i": i, "at": a["at"], "latency_s": round(time.perf_counter() - started, 3),
                     "prompt_read_tokens": r.get("prompt_eval_count"), "read_s": round((r.get("prompt_eval_duration") or 0) / ns, 3),
                     "written_tokens": r.get("eval_count"), "write_s": round((r.get("eval_duration") or 0) / ns, 3),
                     "prompt_chars": sum(len(m["content"]) for m in messages),
                     "same_text": now == a["then"], "same_choice": choice(now) == choice(a["then"]),
                     "then": a["then"], "now": now})
    wall = time.perf_counter() - started_all

    def med(key: str) -> Any:
        vals = sorted(r[key] for r in rows if r[key] is not None)
        return vals[len(vals) // 2] if vals else None
    summary = {"records": os.path.basename(args.records), "drone": args.drone, "variant": args.variant,
               "asks": len(rows), "same_text": sum(r["same_text"] for r in rows),
               "same_choice": sum(r["same_choice"] for r in rows), "wall_s": round(wall, 1),
               "median_latency_s": med("latency_s"), "median_read_s": med("read_s"), "median_write_s": med("write_s"),
               "median_prompt_read_tokens": med("prompt_read_tokens"), "median_written_tokens": med("written_tokens")}
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump({"summary": summary, "rows": rows}, f, indent=1)
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    sys.exit(main())
