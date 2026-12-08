"""Write the team search for Town01-05 (agentic_nav/missions/team_search_town0K.toml), by one rule (2026-12-06).

Town10HD's search (team_search.toml) has 42 spots: all of its places at 30 m. The other towns have 34 to 293 places at
30 m, so taking all of them would change the size of the search as much as the town. Here each town keeps the 42 places
nearest its pads (all of them where it has fewer), at the same 30 m spacing: the same count and density, a different
street layout. The pads are the town's team patrol's (team_patrol_4h_town0K.toml); every other line is team_search's.

    python scripts/make_town_searches.py          # writes the five files
    python scripts/make_town_searches.py --near   # NAV-04 arm A: team_search_town01/03/04_near.toml (or the towns named)
"""
from __future__ import annotations

import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

try:                                   # 3.11+; the laptop's 3.10 has the same parser as tomli (as runner.load_toml)
    import tomllib  # noqa: E402
except ModuleNotFoundError:
    import tomli as tomllib  # noqa: E402

from agentic_nav.places import make_places  # noqa: E402
from agentic_uav.control.static_nav import StaticNav, parse_static_map  # noqa: E402

MISSIONS = os.path.join(ROOT, "agentic_nav", "missions")
SPOTS = 42
SPACING_M = 30.0


def town_spots(town: str) -> tuple[list[float], list[str]]:
    with open(os.path.join(MISSIONS, f"team_patrol_4h_{town}.toml"), "rb") as f:
        pads = tomllib.load(f)["mission"]["pads_at"]
    path = os.path.join(ROOT, "configs", "staticmap", f"{town}.toml")
    with open(path, "rb") as f:
        nav = StaticNav(parse_static_map(tomllib.load(f), path))
    places = make_places(nav, SPACING_M)
    near = sorted(places, key=lambda n: (math.hypot(places[n].x - pads[0], places[n].y - pads[1]), n))[:SPOTS]
    return pads, sorted(near, key=lambda s: int(s[1:]))


def write(town: str) -> str:
    pads, spots = town_spots(town)
    with open(os.path.join(MISSIONS, "team_search.toml"), encoding="utf-8") as f:
        base = f.read()
    body = base[base.index("[mission]"):]
    body = body.replace('name = "team_search"', f'name = "team_search_{town}"\npads_at = [{pads[0]:g}, {pads[1]:g}]')
    rows = ", ".join(f'"{s}"' for s in spots)
    lines, line = [], "targets = ["
    for part in rows.split(", "):
        if len(line) + len(part) + 2 > 118:
            lines.append(line.rstrip())
            line = "           "
        line += part + ", "
    lines.append(line.rstrip(", ") + "]")
    body = re.sub(r"targets = \[[^\]]*\]", "\n".join(lines), body, count=1)
    head = (f"# The team search (team_search.toml) in {town.capitalize()}: fly with --map configs/staticmap/{town}.toml.\n"
            f"# Written by scripts/make_town_searches.py (2026-12-06): the {len(spots)} places at 30 m nearest the pads of\n"
            f"# team_patrol_4h_{town} (of {len(make_places_count[town])} in the town), so the search has Town10HD's size and\n"
            f"# density and only the streets differ. Everything else is team_search's.\n\n")
    out = os.path.join(MISSIONS, f"team_search_{town}.toml")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(head + body)
    return out


make_places_count: dict[str, list[str]] = {}

NEAR_FROM = "The one who finds it stays with it and tells the team"
NEAR_TO = "The one who finds it stays within sight of it, leaving its spot free for the one who confirms, and tells the team"


def write_near(town: str) -> str:
    """NAV-04 arm A (2026-12-07): the town's search with the finder told to wait NEAR the thing, not over it -- the
    mission's words and `finder = "near"` (which changes the two matching lines of the instructions); nothing else."""
    with open(os.path.join(MISSIONS, f"team_search_{town}.toml"), encoding="utf-8") as f:
        base = f.read()
    flat = " ".join(base.split())
    if " ".join(NEAR_FROM.split()) not in flat:
        raise SystemExit(f"team_search_{town}.toml does not say {NEAR_FROM!r}")
    body = base[base.index("[mission]"):]
    start, end = body.index('text = """') + len('text = """'), body.index('"""', body.index('text = """') + 10)
    words = " ".join(body[start:end].split()).replace(NEAR_FROM, NEAR_TO)
    lines, line = [], ""
    for w in words.split():
        if len(line) + len(w) + 1 > 116:
            lines.append(line)
            line = w
        else:
            line = f"{line} {w}" if line else w
    lines.append(line)
    body = body[:start] + "\n" + "\n".join(lines) + "\n" + body[end:]
    body = body.replace(f'name = "team_search_{town}"', f'name = "team_search_{town}_near"')
    body = body.replace('info = "board"', 'info = "board"\nfinder = "near"')
    head = (f"# The team search in {town.capitalize()} with the finder told to wait NEAR the thing, its spot left free\n"
            f"# (NAV-04 arm A): team_search_{town}.toml with only the mission's words on the finder and finder = \"near\".\n"
            f"# Written by scripts/make_town_searches.py --near (2026-12-07). Fly with --map configs/staticmap/{town}.toml.\n\n")
    out = os.path.join(MISSIONS, f"team_search_{town}_near.toml")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(head + body)
    return out


if __name__ == "__main__" and sys.argv[1:2] == ["--near"]:
    for t in sys.argv[2:] or ("town01", "town03", "town04"):
        print(write_near(t))
elif __name__ == "__main__":
    for t in ("town01", "town02", "town03", "town04", "town05"):
        path = os.path.join(ROOT, "configs", "staticmap", f"{t}.toml")
        with open(path, "rb") as f:
            make_places_count[t] = list(make_places(StaticNav(parse_static_map(tomllib.load(f), path)), SPACING_M))
        print(write(t))
