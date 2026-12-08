"""The map track's model manifests, with one declared exception to rule 12.7 (2026-12-07).

    config, deviation = load_nav_llm("nav16k-t03")      # configs/llm/nav16k-t03.toml

Rule 12.7 of the study: "temperature zero or lowest supported". The frozen loader
(`agentic_uav.experiments.llm.load_llm`) refuses any other temperature, and the phases keep it so.
The temperature study (NAV-03) asks whether some randomness in the model's choices helps the search
team; for that one question a map-track manifest may set a temperature above 0, but only by saying
so in a `[deviation]` section:

    [deviation]
    from = "12.7"
    reason = "why this manifest leaves the rule"
    approved = "who approved it, and when"

Everything else in the manifest is checked by the frozen `parse_llm`, unchanged: the model, its
digest, exactly temperature/seed/num_ctx/num_predict, the timeout. A manifest without `[deviation]`
is loaded exactly as `load_llm` loads it, so every earlier run and every phase manifest is untouched.
"""

from __future__ import annotations

from dataclasses import replace
from typing import Any

from agentic_uav.experiments.llm import LLMConfig, llm_path, parse_llm
from agentic_uav.experiments.runner import load_toml

DEVIATION_KEYS = ("from", "reason", "approved")


def parse_nav_llm(data: dict[str, Any], source: str = "") -> tuple[LLMConfig, dict[str, str] | None]:
    """A manifest as the frozen loader reads it, plus its declared deviation (None if it has none)."""
    data = dict(data)
    deviation = data.pop("deviation", None)
    where = f" {source}" if source else ""
    if deviation is None:
        return parse_llm(data, source), None
    if not isinstance(deviation, dict) or set(deviation) != set(DEVIATION_KEYS) or not all(
            isinstance(v, str) and v.strip() for v in deviation.values()):
        raise ValueError(f"not a valid map-track manifest{where}: [deviation] must hold exactly "
                         f"{', '.join(DEVIATION_KEYS)}, as non-empty text")
    if deviation["from"] != "12.7":
        raise ValueError(f"not a valid map-track manifest{where}: only rule 12.7 (the temperature) may be left")
    options = data.get("options")
    temperature = options.get("temperature") if isinstance(options, dict) else None
    if not isinstance(temperature, (int, float)) or isinstance(temperature, bool) or not 0 < temperature <= 2:
        raise ValueError(f"not a valid map-track manifest{where}: a [deviation] from 12.7 needs a temperature "
                         "above 0 (and at most 2)")
    # the rest is checked by the frozen loader, exactly as for any other manifest
    config = parse_llm({**data, "options": {**options, "temperature": 0}}, source)
    return replace(config, options={**config.options, "temperature": temperature}), dict(deviation)


def load_nav_llm(name: str = "default") -> tuple[LLMConfig, dict[str, str] | None]:
    path = llm_path(name)
    return parse_nav_llm(load_toml(path), path)
