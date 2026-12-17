<h1 align="center">Agentic Mission Execution</h1>

<p align="center">
<b>Drone teams run by a language model carry out a mission given to them in words,<br>
on a map of the town, under a safety guardian.</b>
</p>

<p align="center">
<img alt="Model: llama3.3:70b" src="https://img.shields.io/badge/model-llama3.3%3A70b-2a78d6">
<img alt="Simulator: CarlaAir" src="https://img.shields.io/badge/simulator-CarlaAir%20(CARLA%20%2B%20AirSim)-2a78d6">
<img alt="Served on ERAU Vega" src="https://img.shields.io/badge/served%20on-ERAU%20Vega%20HPC-52514e">
<img alt="Frozen version v21" src="https://img.shields.io/badge/flying%20code-freeze%20v21-52514e">
<img alt="167 runs" src="https://img.shields.io/badge/runs-167%20(106%20MET)-2f9e44">
<img alt="Licence MIT" src="https://img.shields.io/badge/licence-MIT-52514e">
</p>

<a href="docs/dashboard/live-town10hd.png"><img src="docs/dashboard/live-town10hd.png" alt="The operations dashboard following a four-drone team live on Vega over Town10HD" width="100%"></a>

<p align="center"><sub>The operations dashboard following a four-drone team live on Vega, two hours into a four-hour patrol over CarlaAir's Town10HD.</sub></p>

Each drone is its own agent: the pinned `llama3.3:70b` chooses its every step from tools and facts, never from a plan
written in code. The team shares one mission ("patrol these eight places for four hours, between you"), talks over a
team radio, charges on its own pads and keeps itself apart, while a guardian with 14 checks refuses anything unsafe.
The simulator is [CarlaAir](https://github.com/louiszengCN/CarlaAir) (CARLA + AirSim); long team runs fly on a mock of
it, with a model server per drone on an HPC cluster (ERAU Vega).

## At a glance

<table>
<tr>
<td align="center" width="25%"><h2>228</h2>runs, 167 MET<br><sub>every one in <a href="agentic-mission-execution/results/RUNS.md">RUNS.md</a></sub></td>
<td align="center" width="25%"><h2>103,581</h2>choices made by the model<br><sub>274 hours of mission time (<a href="agentic-mission-execution/results/make_totals.py">counted</a>)</sub></td>
<td align="center" width="25%"><h2>50</h2>four-hour team patrols<br><sub>four drones, 34 MET</sub></td>
<td align="center" width="25%"><h2>1,361</h2>place visits in four hours<br><sub>the best with the model's thinking time paid</sub></td>
</tr>
<tr>
<td align="center"><h2>322 / 322</h2>usable replies, 4 h live<br><sub>one drone in CarlaAir, not one malformed</sub></td>
<td align="center"><h2>v7 → v31</h2>frozen versions of the flying code<br><sub>almost every one a fix a run found</sub></td>
<td align="center"><h2>22</h2>findings<br><sub>the surprising first, in <a href="agentic-mission-execution/FINDINGS.md">FINDINGS.md</a></sub></td>
<td align="center"><h2>6 towns</h2>exported from CarlaAir<br><sub>Town01 to Town05 and Town10HD, 79,000 objects in Town10HD</sub></td>
</tr>
</table>

## Find your way

| I want to... | Go to |
|---|---|
| See how it works | [How it works](#how-it-works) |
| See the results so far | [Results so far](#results-so-far) · [the charts](#progress-run-by-run) |
| See what changed, and why | [What changed](#what-changed) · [`VERSIONS.md`](agentic-mission-execution/VERSIONS.md): v7 to v31 |
| Watch it fly | [The three videos](#watch-it-fly) |
| See the operations dashboard | [The dashboard](#the-dashboard) |
| Read what we found | [`FINDINGS.md`](agentic-mission-execution/FINDINGS.md): 22 findings |
| Read the full story | [Ten chapters](agentic-mission-execution/README.md#the-story-chapter-by-chapter), in the order it happened |
| Read the write-up | [`map-navigation.pdf`](docs/map-navigation/map-navigation.pdf) (the map, routing and the first flights, to 2026-11-18) |
| Find my way in the code | [Repository structure](#repository-structure) |
| Run it myself | [Running it](#running-it) |

## How it works

```mermaid
flowchart LR
    M(["Mission in words<br/>patrol 8 places for 4 h"]) --> T

    subgraph T["The team: one agent per drone"]
        direction TB
        F["Facts<br/>battery · places · routes · teammates"] --> L["llama3.3:70b<br/>its own server on Vega"]
        L -- "one tool call<br/>go_to · hold · charge · return_home" --> G{"Safety guardian<br/>14 checks"}
        G -- "refused: why, and what is clear" --> L
    end

    G -- approved --> S["Simulator<br/>mock · CarlaAir"]
    S -- "where it is now" --> F
    T <-- "claims · bids · status" --> R(("team<br/>radio"))
    S -. "record, as it is written" .-> D["Operations dashboard<br/>scripts/top_view.py"]
```

- **The map.** The town is a file of static objects (buildings, trees, poles, bridges) turned into a grid of
  obstacle heights; routes at any height are found around them (A* or Dijkstra, `agentic_nav/`).
- **The model decides.** Each ask gives a drone its facts and its tools; the model answers with one tool call and a
  short reason. Code never chooses for it; when an answer cannot be flown the drone is told why and asked again.
- **The guardian refuses.** Battery margins (with the landing, holds and the model's thinking time kept in hand),
  keep-outs, the town's obstacles and the team's traffic are checked before anything flies (`agentic_uav/safety/`).
- **Everything is recorded.** Every ask, answer, correction and message goes into the run's record, and each run is
  judged at the end: every place visited, every drone home above its reserve, nothing touched, all landed.

## Results so far

| Milestone | Run | Result |
|---|---|---|
| First live flight across the town's map | `live1`, 2026-11-11 | **MET**: among buildings up to 34 m, out and back |
| The model flies a four-hour patrol live in CarlaAir | `f4`, 2026-11-14 | 322 asks, every reply usable; NOT MET (a parked fire truck touched, 18.6 %) |
| First four-hour team patrol, four drones | 2026-11-20 | One of four MET; every miss under 1 % of battery: the guardian's arithmetic (v13-v16) |
| A model server per drone | 83256, 2026-11-23 | **MET**: each answer ~10 s, 2.4 h of wall time for a 4 h mission |
| Cruising layers at 28 and 38 m | 84573-84589, 2026-11-26 | **MET** on every start; the single best change for the team |
| No two drones nearer than 3.9 m | v19 on, 2026-11-27 | Home over the pad, then straight down its own column |
| Most visits with thinking time paid | 85055, 2026-11-28 | **MET**: 1,361 visits, told what is clear when a route is refused |
| A bug of ours behind most corrections | 85107 / 85145, 2026-11-28 | Fixed: corrections 44.7 % → 15.6 % over the first 1,100 s |
| **The best setting yet** | 85151, 2026-11-29 | **772 visits in the first 6,000 s, 43 % more than any other**: the refusal note with the booking fix |
| The same patrol in six towns | 2026-11-29 | 58-99 % of the rule team's visits; in every town some place waits 2.3-8 times longer ([six towns](agentic-mission-execution/README.md#six-towns)) |
| Four drones and a car live in CarlaAir | 2026-11-29/12-04 | The model team flown live for 600 s; faults only the live simulator showed fixed (**v23-v27**); 82 visits, no contact (`live-demo-4d-across3`) |
| A team search: find a hidden truck and confirm it | 2026-12-05/06 | 50 searches by the model and 10 by the rule, all **MET**; a shared board confirms in 33 s, talk alone in 294 s, no better than silence ([chapter 10](agentic-mission-execution/chapters/10-the-team-search.md)) |
| The team search flown live in CarlaAir | 2026-12-09 | Rule-driven rehearsal, four drones: the red truck shown at P26, found at 52 s, confirmed at 69.6 s, all landed, **MET** |
| Command a team live: pick a vehicle, give orders | 2026-12-11 | On the mock with the real 70B: every pick and order obeyed within one answer, the break-off at once; the models chase places near the vehicle more than they follow it ([chapter 11](agentic-mission-execution/chapters/11-live-command-and-pursuit.md)) |
| Pursuing a car: the facts the model needed | 2026-12-11 | Given the car's heading, speed, catch times and routes to it, both drones flew to it and chose `follow` at 8 m/s on the mock with live-length answers; live, a leg stopped mid-flight was flown on, a fault found only in model flights ([chapter 11](agentic-mission-execution/chapters/11-live-command-and-pursuit.md), [design](docs/continuous-pursuit/design.md)) |
| The search in five more towns *(running)* | 2026-12-06/07 | 144 of 250 done, 135 MET; every miss a truck found but never confirmed: the finder blocks its spot (finding 22) |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="agentic-mission-execution/figures/first6000-dark.svg">
  <img alt="Team visits in the first 6,000 s of five settings: the refusal note with the booking fix 772, the next best 540" src="agentic-mission-execution/figures/first6000-light.svg" width="100%">
</picture>

<details>
<summary><b>The latest comparison: the first 6,000 s of five settings (2026-11-28/29)</b></summary>

<br>

| First 6,000 s | Visits | Longest wait | Corrected | Fallbacks | Holds | Lowest battery |
|---|---|---|---|---|---|---|
| 84920, arrival bids, with the bug | 459 | 753 s | 24.0 % | 0.3 % | 156 | 21.3 % |
| 85145, arrival bids, fixed | 532 | 1,114 s | 17.0 % | 0.7 % | 112 | 21.4 % |
| 85055, refusal note, with the bug | 540 | 1,181 s | 36.2 % | 5.5 % | 167 | 21.4 % |
| 85095, table bids only, with the bug | 380 | 722 s | 43.4 % | 1.5 % | 292 | 21.2 % |
| **85151, refusal note, fixed** | **772** | 911 s | 19.8 % | 3.5 % | **75** | 20.7 % |

The booking fix and the refusal note together give 43 % more visits than any other setting, with half the holds;
this is the setting carried forward to other towns and to the live runs. One run each, so a few percent is not a
measured effect; 43 % is not one of those. The story is in
[chapter 8](agentic-mission-execution/chapters/08-bids-from-the-table-and-phantom-bookings.md).

</details>

### Progress, run by run

Every four-hour run in which the model flew the team, oldest to newest (runs stopped early on purpose are left out).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="agentic-mission-execution/figures/visits-dark.svg">
  <img alt="Team visits in four hours, four drones, thinking time paid" src="agentic-mission-execution/figures/visits-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="agentic-mission-execution/figures/battery-dark.svg">
  <img alt="Lowest battery in every four-hour model run, against the 20 % reserve" src="agentic-mission-execution/figures/battery-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="agentic-mission-execution/figures/met-dark.svg">
  <img alt="Runs MET by frozen version" src="agentic-mission-execution/figures/met-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="agentic-mission-execution/figures/apart-dark.svg">
  <img alt="The closest two drones came in each run" src="agentic-mission-execution/figures/apart-light.svg" width="100%">
</picture>

Drawn from the run records by [`make_progress_charts.py`](agentic-mission-execution/figures/make_progress_charts.py)
(standard library only), and redrawn whenever runs are added. Two v21 runs were NOT MET by a GPU card that
failed on Vega, not by the flying (85035, 85107).

### What the runs found

1. **It patrols to the very edge of its battery, and never goes home by its own choice**: the guardian brings it home.
2. **Every near-miss came from the safety net itself**: the guardian's own way home, not the model's choices (v14, v19).
3. **A bug of ours, not the model, made most of the corrections**: routes reserved that no drone flew; fixed, and
   with the refusal note the team made 43 % more visits (85151).
4. **Told what is clear, the model takes it; given only a table, it flies flat out** at 8 m/s and holds.
5. **In six towns it visits less evenly than the rule**, even where it visits as often: some place always waits
   2.3-8 times longer.
6. **Structure, not chat, lets the team plan together**: with a shared board the search team confirms in 33 s; told
   only what teammates say, in 294 s, no better than silence. Given somewhere to stand, the talking team catches up.
7. **Teammates want to confirm, but the only place they know to go is the spot the finder blocks**: 1,292 refused
   answers in the 11 misses; four confirmations in ten are a chance pass.

All 22, with the runs behind each: [`FINDINGS.md`](agentic-mission-execution/FINDINGS.md).

## What changed

The flying code is frozen; every change is a numbered version with its reason in
[`configs/frozen.toml`](configs/frozen.toml). The story in eleven chapters:

| | Chapter | Dates | What changed |
|---|---|---|---|
| 1 | [The map and the first flights](agentic-mission-execution/chapters/01-the-map-and-the-first-flights.md) | Nov&nbsp;11–14 | The town as a map, routes clear of it, the first live flights, the speed test (**v7-v9**) |
| 2 | [The model flies the mission](agentic-mission-execution/chapters/02-the-model-flies-the-mission.md) | Nov&nbsp;14–15 | One drone, the 70B choosing every step, four hours live in CarlaAir (**v10**) |
| 3 | [A team given one mission](agentic-mission-execution/chapters/03-a-team-given-one-mission.md) | Nov&nbsp;15–17 | Several drones, a team radio, keeping apart (**v11, v12**) |
| 4 | [Command's orders](agentic-mission-execution/chapters/04-commands-orders.md) | Nov&nbsp;18–20 | Orders that arrive mid-mission, and the model finishing early |
| 5 | [Four-hour team patrols](agentic-mission-execution/chapters/05-four-hour-team-patrols.md) | Nov&nbsp;20–23 | Battery margins, a 1.74 m near-miss, thinking time paid, a server per drone (**v13-v16**) |
| 6 | [Cutting the wasted asks](agentic-mission-execution/chapters/06-cutting-the-wasted-asks.md) | Nov&nbsp;25–26 | Blocked routes shown, prompt order, shared plans, cruising layers (**v18**) |
| 7 | [Layers, bids and the last fixes](agentic-mission-execution/chapters/07-layers-bids-and-the-last-fixes.md) | Nov&nbsp;26–27 | Bids, the pad area, the battery estimate, a 16k context (**v19-v21**) |
| 8 | [Bids from the table and phantom bookings](agentic-mission-execution/chapters/08-bids-from-the-table-and-phantom-bookings.md) | Nov&nbsp;28–29 | The refusal note, a booking bug and its fix, short runs cut at 6,000 s: the best setting yet (85151) |
| 9 | [Six towns, live teams and the car](agentic-mission-execution/chapters/09-live-teams-and-the-car.md) | Nov&nbsp;29–Dec&nbsp;4 | Every town, the team flown live, the traffic's room over the roads, a car on the lanes, the 3 m rule (**v22-v27**) |
| 10 | [The team search](agentic-mission-execution/chapters/10-the-team-search.md) | Dec&nbsp;4–8 | A hidden truck found and confirmed in five ways of knowing, five more towns, the temperature study (**v28**), three changes to make confirming deliberate, one over MCP, and the search flown live *(partial)* |
| 11 | [Live command and pursuit](agentic-mission-execution/chapters/11-live-command-and-pursuit.md) | Dec&nbsp;10–15 | Two drones and a car commanded live from the top view: pick any vehicle to pursue, orders in words, the camera locked on it; `follow`, rehearsals with the model; flown live twice, a stopped leg flown on into a building, narrowed by live probes to the model's flights; a design for continuous pursuit *(not yet a clean live take)*; pursuit takes in five towns, three clean in a row in each of Town10HD, Town03, Town02, Town01 and Town05 (**v29-v31**); the master run, every order live from the dashboard ([video](https://youtu.be/ZEElxZdM438)) |

Every version, what prompted it and its commit: [`VERSIONS.md`](agentic-mission-execution/VERSIONS.md).

> [!NOTE]
> Almost everything above is on the mock. Live in CarlaAir so far: single drones, the model included, and since
> 2026-11-29 four-drone teams and a car for up to 600 s. Every search but one is on the mock: the first live search, rule-driven, was MET on 2026-12-09.

## Watch it fly

Screen recordings of the live runs in CarlaAir, with the model served on ERAU Vega.

<table>
<tr>
<td colspan="2" valign="top">
<a href="https://youtu.be/ZEElxZdM438"><img src="https://i.ytimg.com/vi/ZEElxZdM438/hqdefault.jpg" alt="AMES: Agentic Mission Execution System in CarlaAir, AI drones and car team in a live pursuit" width="60%"></a>
<br><b><a href="https://youtu.be/ZEElxZdM438">AMES: Agentic Mission Execution System in CarlaAir | AI Drones and Car Team in a Live Pursuit</a></b> &nbsp;<code>freeze v31</code>
<br>The master run (2026-12-15, code <code>471fca6</code>): two drones and a car, each with its own Llama 3.3 70B, every order given live from the dashboard -- pursue, follow, escort, surround, home -- for 20 minutes in Town10HD traffic. The pursued truck in sight up to 81% of an order's window; no drone contact, both drones landed on their pads. Record: <a href="agentic-mission-execution/results/master-run/nav-team-airsim-20261215-191238-master-live-2.md"><code>master-live-2</code></a>; <a href="agentic-mission-execution/chapters/11-live-command-and-pursuit.md#the-master-run-2026-12-15-live-command-from-the-dashboard">chapter 11</a>.
</td>
</tr>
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

The master run, order by order ([chapter 11](agentic-mission-execution/chapters/11-live-command-and-pursuit.md#the-master-run-2026-12-15-live-command-from-the-dashboard)):

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="agentic-mission-execution/figures/master-run-dark.svg">
  <img alt="Master run: share of each live order's window with the pursued truck in sight, 49 to 81 percent" src="agentic-mission-execution/figures/master-run-light.svg" width="100%">
</picture>

## The dashboard

`scripts/top_view.py` is the operations dashboard, in the browser. It follows the newest team mission as its record
is written -- on the laptop, or on Vega over an SSH key login -- and puts it on the town's exported map: buildings,
trees, poles, lights and roads; the patrol places, coloured by the time since a visit; each drone's tracks, battery
and next choice; and every message between the agents. Any exported town can be shown, and any recent record picked
again. With CarlaAir running it also shows the live drones (AirSim) and the cars and traffic signals (CARLA). It only
reads: it sends no command.

    python scripts/top_view.py --offline --vega <user>@<vega-login> --vega-key <key>   # then open http://127.0.0.1:8765

<table>
<tr>
<td width="50%" valign="top">
<a href="docs/dashboard/town04.png"><img src="docs/dashboard/town04.png" alt="The dashboard showing Town04" width="100%"></a>
<br>The same mission with the map set to Town04, exported from CarlaAir.
</td>
<td width="50%" valign="top">
<a href="docs/dashboard/town05.png"><img src="docs/dashboard/town05.png" alt="The dashboard showing Town05" width="100%"></a>
<br>And Town05: every exported town can be opened, ready for missions beyond Town10HD.
</td>
</tr>
</table>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/dashboard/four-hours-dark.png">
  <img alt="The dashboard on a finished four-hour run: 1,957 decisions, 1,830 messages, 1,361 visits, every track" src="docs/dashboard/four-hours-light.png" width="100%">
</picture>
<br>A finished four-hour run opened again (freeze v21, 2026-11-28, MET): 1,957 decisions, 1,830 messages and 1,361
visits, every route flown drawn on the map; the page follows the reader's light or dark theme. The large picture at
the top is the same dashboard following a team live (freeze v16, 2026-11-25): P09, unvisited for over ten minutes,
is red, and P12 and P13, close to it, amber.

## Repository structure

```text
agentic-mission-execution/   the account: README, 11 chapters, FINDINGS, VERSIONS
  results/                   every run: record (.jsonl.gz), summary (.md), server logs, job printout; RUNS.md; search_index.csv
  figures/                   the progress charts and the script that draws them
agentic_nav/                 the navigating agents: map grid and routes, the team, the model's asks, the search, MCP look-ups, missions/
agentic_uav/                 the library they run on: skills, the mock simulator, the safety guardian, the model client
scripts/                     nav_team.py · nav_agent.py · nav_flight.py · top_view.py · drive_car.py · search_index.py · ...
maps/                        the exported towns (Town01-05, Town10HD) and where AirSim's zero sits on each
configs/                     the guardian, keep-outs, the static map, model manifests, frozen.toml
docs/                        map-navigation/ (the write-up, PDF + LaTeX) · vega/ (job scripts) · dashboard/ (screenshots)
tests/                       the tests of all of the above
```

Each code folder has a short guide of its own.

## Running it

Python 3.10, the conda environment in `environment.yml` (or `requirements.txt`). A team on the mock with the rule
policy needs no model:

    python scripts/nav_team.py --drones 4 --policy rule

With the model, an Ollama server per drone serving the pinned `llama3.3:70b` (`configs/llm/nav16k.toml`); see
`python scripts/nav_team.py --help` and `docs/vega/nav_team_split.pbs`. To try a change in two hours instead of five,
`--stop-at-s 6000` stops the patrol there and judges the stretch flown. Tests: `cd tests && python -m unittest`.

A team search, with the rule or the model, in any of the five ways of knowing (`board`, `talk`, `none`,
`talk_points`, `talk_plan`):

    python scripts/nav_team.py --drones 4 --policy rule --mission agentic_nav/missions/team_search.toml --search-seed 3

## Where it came from

This work began on 2026-11-11 after a 21-phase study of decentralized agentic UAV coordination (FICS Research
Group), whose records are kept in [AkbasLab/FICSAgenticDroneSim](https://github.com/AkbasLab/FICSAgenticDroneSim),
branch `SC`. `agentic_uav/` is that study's package, carried here because the agents run on it; the changes made to
it for this work are the frozen versions recorded in `configs/frozen.toml` from version 7 on.

All code here is original to the project. **Licence: MIT**, held by the Flexible & Intelligent Complex Systems
(FICS) Research Group -- see [`LICENSE`](LICENSE).
