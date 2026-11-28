#!/usr/bin/env python3
"""Ask the model again what a past team flight asked it, and compare with what it answered then.

    python scripts/replay_asks.py --records <run>.progress.jsonl[.gz] --ollama-host http://127.0.0.1:11681 \
        --n 200 --concurrency 4 --out replay.json

WHY. A team flight asks the model one drone at a time (`nav_team_flight`: "ONE MODEL SERVES THE TEAM"), so
four drones wait in line and a four-hour run takes about eight hours. A server can answer several asks at
once (Ollama's `OLLAMA_NUM_PARALLEL`), but only if the answers do not change -- a run must be the same run
every time at temperature 0. This answers that before any flight code is touched: it rebuilds the exact
messages of recorded asks from their contexts (checked against each record's `prompt_digest`), sends them
`--concurrency` at a time, and compares each answer with the first reply recorded then.

REPORTED: asks replayed; answers identical to the recorded one, character for character; answers with the same
tool and parameters; wall time and asks per minute. Nothing here decides anything for a drone.
"""

from __future__ import annotations

import argparse
import gzip
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from typing import Any

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav.nav_core import PATROL_TOOLS  # noqa: E402
from agentic_nav.nav_policy import TEAM_COMMAND_SYSTEM, TEAM_SYSTEM, digest, render, reply_schema  # noqa: E402
from agentic_uav.experiments.llm import load_llm, preflight  # noqa: E402


def recorded_asks(path: str, n: int) -> list[dict[str, Any]]:
    """The first `n` model asks of a record whose messages can be rebuilt exactly, in the order they were made."""
    opener = gzip.open if path.endswith(".gz") else open
    asks = []
    with opener(path, "rt", encoding="utf-8") as f:
        for line in f:
            rec = json.loads(line)
            if rec.get("kind") != "llm" or not rec.get("replies") or "context" not in rec:
                continue
            for system in (TEAM_SYSTEM, TEAM_COMMAND_SYSTEM):
                messages = render(rec["context"], system)
                if digest(messages) == rec.get("prompt_digest"):
                    asks.append({"at": rec["at"], "drone": rec["drone"], "messages": messages,
                                 "then": rec["replies"][0]})
                    break
            if len(asks) >= n:
                break
    return asks


def choice(raw: str) -> tuple[Any, Any]:
    try:
        reply = json.loads(raw)
        return reply.get("selected_tool"), json.dumps(reply.get("parameters"), sort_keys=True)
    except (ValueError, AttributeError):
        return None, None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--records", required=True, help="a team flight's .progress.jsonl (or .gz)")
    ap.add_argument("--ollama-host", required=True)
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--concurrency", type=int, default=1)
    ap.add_argument("--llm", default="default")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    import ollama
    config = load_llm(args.llm)
    problems = preflight(config, args.ollama_host)
    if problems:
        print("not the study's model:", problems)
        return 2
    asks = recorded_asks(args.records, args.n)
    if not asks:
        print("no ask in the record could be rebuilt exactly")
        return 2
    schema = reply_schema(PATROL_TOOLS, True)
    clients = [ollama.Client(host=args.ollama_host, timeout=config.timeout_s) for _ in range(args.concurrency)]

    def one(i: int) -> dict[str, Any]:
        a = asks[i]
        started = time.perf_counter()
        r = clients[i % args.concurrency].chat(model=config.model, messages=a["messages"], format=schema,
                                               options=dict(config.options))
        now = r["message"]["content"]
        return {"i": i, "at": a["at"], "drone": a["drone"], "latency_s": round(time.perf_counter() - started, 3),
                "same_text": now == a["then"], "same_choice": choice(now) == choice(a["then"]),
                "then": a["then"], "now": now}

    started = time.perf_counter()
    with ThreadPoolExecutor(max_workers=args.concurrency) as pool:
        rows = list(pool.map(one, range(len(asks))))
    wall = time.perf_counter() - started
    summary = {"records": os.path.basename(args.records), "host": args.ollama_host, "concurrency": args.concurrency,
               "asks": len(rows), "same_text": sum(r["same_text"] for r in rows),
               "same_choice": sum(r["same_choice"] for r in rows), "wall_s": round(wall, 1),
               "asks_per_min": round(60 * len(rows) / wall, 2),
               "median_latency_s": sorted(r["latency_s"] for r in rows)[len(rows) // 2]}
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump({"summary": summary, "rows": rows}, f, indent=1)
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    sys.exit(main())
