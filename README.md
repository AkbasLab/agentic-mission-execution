# Agentic Mission Execution

**Drone teams run by a language model carry out a mission given to them in words, on a map of the town, under a
safety guardian.** Each drone is its own agent: the pinned `llama3.3:70b` chooses its every step from tools and
facts, never from a plan written in code. The simulator is [CarlaAir](https://github.com/louiszengCN/CarlaAir)
(CARLA + AirSim, Town10HD); long team runs fly on a mock of it, with the model served on an HPC cluster (ERAU Vega).

**What the runs found, the surprising first: [`agentic-mission-execution/FINDINGS.md`](agentic-mission-execution/FINDINGS.md).**
Every run, with its verdict: [`agentic-mission-execution/results/RUNS.md`](agentic-mission-execution/results/RUNS.md).

The full account -- what was built, every run, what each run found and what was changed for it -- is
[`agentic-mission-execution/README.md`](agentic-mission-execution/README.md) (the write-up as a PDF:
[`docs/map-navigation/map-navigation.pdf`](docs/map-navigation/map-navigation.pdf)), with every run's record in
[`agentic-mission-execution/results/`](agentic-mission-execution/results/).

## What is here

| | |
|---|---|
| `agentic-mission-execution/` | The account, run by run, and the records: each run's `.jsonl.gz`, summary `.md`, model-server logs and job printout |
| `agentic_nav/` | The navigating agents: the town as a grid of obstacle heights and routes at any height (A*, Dijkstra); the team (radio, claims, bids, charging, Command's orders); the model's asks and the procedure around them; the missions (`agentic_nav/missions/`) |
| `agentic_uav/` | The library the agents run on: skills and the mock simulator, the safety guardian (with its `static_obstacle` and team-traffic checks), the static map in the mission's frame (`control/static_nav.py`), the model client |
| `scripts/` | `nav_team.py` (a team on the mock), `nav_flight.py` / `nav_agent.py` (one drone, live or mock), `top_view.py` (the town from above), `plan_route.py`, `export_map.py`, `frame_check.py`, `speed_test.py`, `replay_asks.py`, `replay_variants.py` |
| `maps/` | Town10HD as a file: 79,000 static objects, and where AirSim's zero sits on it |
| `configs/` | The guardian, keep-outs, the static map, the model manifests (`llm/nav16k.toml` for the team runs), and `frozen.toml`: every frozen version of the flying code with a note of what changed and why |
| `docs/map-navigation/` | The write-up: [**map-navigation.pdf**](docs/map-navigation/map-navigation.pdf) (to 2026-11-18), its LaTeX source and the script that makes its figures |
| `docs/vega/` | The job scripts the team runs fly with (`nav_team_split.pbs`: a model server per drone) |
| `tests/` | The tests of all of the above |

## Running it

Python 3.10, the conda environment in `environment.yml` (or `requirements.txt`). A team on the mock with the rule
policy needs no model:

    python scripts/nav_team.py --drones 4 --policy rule

With the model, an Ollama server per drone serving the pinned `llama3.3:70b` (`configs/llm/nav16k.toml`); see
`python scripts/nav_team.py --help` and `docs/vega/nav_team_split.pbs`. Tests: `cd tests && python -m unittest`.

## Where it came from

This work began on 2026-11-11 after a 21-phase study of decentralized agentic UAV coordination (FICS Research
Group), whose records are kept in [AkbasLab/FICSAgenticDroneSim](https://github.com/AkbasLab/FICSAgenticDroneSim),
branch `SC`. `agentic_uav/` is that study's package, carried here because the agents run on it; the changes made to
it for this work are the frozen versions recorded in `configs/frozen.toml` from version 7 on.

All code here is original to the project. **Licence: MIT**, held by the Flexible & Intelligent Complex Systems
(FICS) Research Group -- see [`LICENSE`](LICENSE).
