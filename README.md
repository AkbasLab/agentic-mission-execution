# Agentic Mission Execution

**Drone teams run by a language model carry out a mission given to them in words, on a map of the town, under a
safety guardian.** Each drone is its own agent: the pinned `llama3.3:70b` chooses its every step from tools and
facts, never from a plan written in code. The simulator is [CarlaAir](https://github.com/louiszengCN/CarlaAir)
(CARLA + AirSim, Town10HD); long team runs fly on a mock of it, with the model served on an HPC cluster (ERAU Vega).

## Find your way

| I want to... | Go to |
|---|---|
| Watch it fly | [The two videos](#watch-it-fly) |
| See the progress at a glance | [The charts](#progress-run-by-run) |
| Read what we found | [`FINDINGS.md`](agentic-mission-execution/FINDINGS.md): 15 findings, the surprising first |
| See every run and its result | [`RUNS.md`](agentic-mission-execution/results/RUNS.md): every run in one table |
| See every version and what it fixed | [`VERSIONS.md`](agentic-mission-execution/VERSIONS.md): v7 to v21 |
| Read the full story | [Seven chapters](agentic-mission-execution/README.md#the-story-chapter-by-chapter), in the order it happened |
| Read the write-up | [`map-navigation.pdf`](docs/map-navigation/map-navigation.pdf) (to 2026-11-18) |
| Understand the code | [`agentic_nav/`](agentic_nav/) (the agents) · [`agentic_uav/`](agentic_uav/) (the library and the guardian) · [`scripts/`](scripts/) · [`configs/`](configs/) · [`tests/`](tests/): each folder has a short guide |
| Run it myself | [Running it](#running-it) |

## Watch it fly

Screen recordings of the live runs in CarlaAir, with the model served on ERAU Vega.

<table>
<tr>
<td width="50%" valign="top">
<a href="https://youtu.be/cc_Ncc9l3QU"><img src="https://i.ytimg.com/vi/cc_Ncc9l3QU/hqdefault.jpg" alt="LLM-piloted drone: 4-hour autonomous patrol in CarlaAir" width="100%"></a>
<br><b><a href="https://youtu.be/cc_Ncc9l3QU">LLM-Piloted Drone: 4-Hour Autonomous Patrol in CarlaAir</a></b> &nbsp;<code>freeze v9</code>
<br>Llama 3.3 70B chooses every step of a four-hour patrol, live (2026-11-14, code <code>1872cd9</code>): 322 asks, not one malformed reply; NOT MET (a parked fire truck touched, battery 18.6 %).
Record: <a href="agentic-mission-execution/results/nav-agent-airsim-20261114-192917-f4.md"><code>nav-agent-airsim-20261114-192917-f4</code></a>.
</td>
<td width="50%" valign="top">
<a href="https://youtu.be/lQx-x2Rx7D4"><img src="https://i.ytimg.com/vi/lQx-x2Rx7D4/hqdefault.jpg" alt="CarlaAir nav flight 1" width="100%"></a>
<br><b><a href="https://youtu.be/lQx-x2Rx7D4">CarlaAir Nav Flight 1</a></b> &nbsp;<code>freeze v8</code>
<br>A planned flight with no model in the loop, to test the routes over the town's map, live (2026-11-11, code <code>2695c42</code>): from the pad across Town10HD among buildings up to 34 m, and back; MET. Its 3 min 53 s matches the two full flights on v8 that evening; most likely <a href="agentic-mission-execution/results/nav-flight-airsim-20261111-215959-live1.md"><code>nav-flight-airsim-20261111-215959-live1</code></a>.
</td>
</tr>
</table>

## Progress, run by run

Every four-hour run in which the model flew the team, oldest to newest. Each frozen version of the flying code (v12 to v20) was a fix for what the run before it found.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="agentic-mission-execution/figures/battery-dark.svg">
  <img alt="Lowest battery in every four-hour model run, against the 20 % reserve" src="agentic-mission-execution/figures/battery-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="agentic-mission-execution/figures/met-dark.svg">
  <img alt="Runs MET by frozen version" src="agentic-mission-execution/figures/met-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="agentic-mission-execution/figures/visits-dark.svg">
  <img alt="Team visits in four hours, four drones, thinking time paid" src="agentic-mission-execution/figures/visits-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="agentic-mission-execution/figures/apart-dark.svg">
  <img alt="The closest two drones came in each run" src="agentic-mission-execution/figures/apart-light.svg" width="100%">
</picture>

The charts are drawn from the run records by [`agentic-mission-execution/figures/make_progress_charts.py`](agentic-mission-execution/figures/make_progress_charts.py) (standard library only); each point is one run in [`agentic-mission-execution/results/RUNS.md`](agentic-mission-execution/results/RUNS.md).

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
