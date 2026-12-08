"""The real model behind the navigation policy: the study's pinned model on an Ollama server.

    config = load_llm()                                   # configs/llm/default.toml: llama3.3:70b, its digest, temperature 0
    problems = preflight(config, endpoint)                # the server serves exactly that model, or it is not used
    ask = NavOllamaAsk(config, endpoint)
    policy = NavPolicy(core, rule, ask)

WHY ITS OWN CLASS. The study's `OllamaAsk` (`agentic_uav.planners.llm_ask`,
frozen) sends Phase 12's reply schema with every call, and its tool names are
the search mission's. This sends the navigation policy's schema
(`nav_policy.reply_schema`) and is otherwise the same on purpose: the same
manifest, the same options, the same timeout, one call at a time, and the
tokens the server counted handed back in `meta["tokens"]`.

`parallel` (2026-11-22): calls are no longer made one at a time here, for a
server that answers several at once (OLLAMA_NUM_PARALLEL) and a team whose
drones wait for answers at the same time (`NavPolicy`, THINKING TIME).

THE MODEL IS THE STUDY'S, PINNED: `load_llm` and `preflight` are the study's
own and are not copied here. A server holding another copy of the name is
refused before anything is asked.

`client` is for tests: anything with `chat(model=, messages=, format=,
options=)` that answers as Ollama does.
"""

from __future__ import annotations

import contextlib
import threading
from typing import Any

from .nav_policy import reply_schema

__all__ = ["NavOllamaAsk", "SplitAsk", "split_drones"]


class NavOllamaAsk:
    def __init__(self, config: Any, endpoint: str, client: Any = None, parallel: bool = False) -> None:
        self.model, self.endpoint, self.options = config.model, endpoint, dict(config.options)
        if client is None:
            import ollama
            client = ollama.Client(host=endpoint, timeout=config.timeout_s)
        self.client = client
        self.calls = 0
        self.parallel = parallel
        self._lock = threading.Lock()
        self._count = threading.Lock()

    def warm_up(self) -> None:
        """One small question, its answer thrown away: the server loads the model, so the first real ask does not
        wait for that (36 to 54 s, measured 2026-11-14) with a drone in the air. Raises if nothing answers."""
        with self._lock:
            self.client.chat(model=self.model, messages=[{"role": "user", "content": "Reply with the word ready."}],
                             options={**self.options, "num_predict": 8})

    def __call__(self, request: dict[str, Any]) -> str:
        with self._count:
            self.calls += 1
        with contextlib.nullcontext() if self.parallel else self._lock:
            response = self.client.chat(model=self.model, messages=request["messages"],
                                        format=request.get("schema") or reply_schema(),
                                        options=self.options)
        counted = [response["prompt_eval_count"], response["eval_count"]]
        if any(n is not None for n in counted):
            request.setdefault("meta", {})["tokens"] = sum(n for n in counted if n is not None)
        return response["message"]["content"]

    def chat_round(self, ask: dict[str, Any]) -> dict[str, Any]:
        """One ask that may be answered by tool calls (NAV-04 arm C, 2026-12-07): Ollama's chat with `tools`, and
        no `format` while tools are offered (a reply schema would forbid a call). Returns the reply's text, its tool
        calls as {"name", "arguments"}, the assistant message to send back with the tools' answers, and the tokens."""
        with self._count:
            self.calls += 1
        kwargs: dict[str, Any] = {"model": self.model, "messages": ask["messages"], "options": self.options}
        if ask.get("tools"):
            kwargs["tools"] = ask["tools"]
        if ask.get("schema"):
            kwargs["format"] = ask["schema"]
        with contextlib.nullcontext() if self.parallel else self._lock:
            response = self.client.chat(**kwargs)
        message = response["message"]
        calls = []
        for c in _get(message, "tool_calls") or []:
            f = _get(c, "function")
            arguments = _get(f, "arguments")
            calls.append({"name": _get(f, "name"),
                          "arguments": dict(arguments) if hasattr(arguments, "keys") else arguments})
        content = _get(message, "content") or ""
        assistant: dict[str, Any] = {"role": "assistant", "content": content}
        if calls:
            assistant["tool_calls"] = [{"function": {"name": c["name"], "arguments": c["arguments"]}} for c in calls]
        counted = [response["prompt_eval_count"], response["eval_count"]]
        return {"content": content, "tool_calls": calls, "assistant": assistant,
                "tokens": sum(n for n in counted if n is not None)}


def _get(obj: Any, key: str) -> Any:
    """A field of Ollama's reply, as a dict (tests, older clients) or as the client's typed objects."""
    if obj is None:
        return None
    if isinstance(obj, dict):
        return obj.get(key)
    return getattr(obj, key, None)


def split_drones(drones: list[str], n: int) -> dict[str, int]:
    """Which of `n` servers each drone asks: the roster in n blocks, in order (4 drones, 2 servers: 1-2, 3-4)."""
    if not 1 <= n <= len(drones):
        raise ValueError(f"{n} servers for {len(drones)} drones: one to one per drone")
    return {d: i * n // len(drones) for i, d in enumerate(drones)}


class SplitAsk:
    """Each drone's asks to its own server (2026-11-23).

    The replay test (job 83088) found that ONE server set to answer several asks at once changes its answers, so
    a team's waits overlap usefully only on several servers, each answering one ask at a time as every flight
    so far: drones on different servers are answered side by side, drones on the same server in turn. Each
    server is its own `NavOllamaAsk`, with its own lock. Used with the runner's `parallel`, and thinking time."""

    def __init__(self, asks: list[Any], drones: list[str]) -> None:
        self.asks, self.of = list(asks), split_drones(drones, len(asks))

    def __call__(self, request: dict[str, Any]) -> str:
        return self.asks[self.of[request["meta"]["drone"]]](request)

    def chat_round(self, ask: dict[str, Any]) -> dict[str, Any]:
        return self.asks[self.of[ask["meta"]["drone"]]].chat_round(ask)

    @property
    def calls(self) -> int:
        return sum(a.calls for a in self.asks)
