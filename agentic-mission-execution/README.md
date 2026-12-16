# Agentic Mission Execution

**Drone teams run by a language model carry out a mission given to them in words, on a map of the town, under a
safety guardian.** Everything done after the study's 21-phase plan reached Phase 18 (2026-11-10): not a numbered
phase, a track opened on 2026-11-11 at the user's direction. Until 2026-11-27 it lived in `phases/map-navigation/`;
older notes and freeze records name that path.

## In brief

**The findings, surprising first: [`FINDINGS.md`](FINDINGS.md). Every run: [`results/RUNS.md`](results/RUNS.md).**


- **The town known before take-off.** CarlaAir's Town10HD as a file of 79,000 static objects; routes at any height
  clear of buildings, trees, poles and bridges (A*/Dijkstra, in `agentic_nav/`); a 14th guardian check,
  `static_obstacle`, that refuses any path into the town. Flown live in CarlaAir by one drone (2026-11-11/14).
- **The model flies the mission.** The pinned `llama3.3:70b` (served on ERAU Vega) chooses every step of a patrol
  from tools and facts, never from a plan written in code: flown four hours live in CarlaAir (2026-11-14, NOT MET:
  a fire truck touched, 18.6 % battery) and on the mock.
- **A team given one mission.** Two to four drones, each its own agent with its own model server, battery, pad and
  guardian, given the same words ("patrol these eight places for four hours, between you"), talking over a team
  radio, charging on their own pads, under orders from Command that can arrive mid-mission. Four-hour patrols on
  the mock, with the 70B deciding: 1,000-odd place visits a run, drones kept at least 4 m apart since freeze v19.
- **What the runs found and fixed**, each as a frozen version of the flying code with its note in
  `configs/frozen.toml` (v7 to v28): the battery margin of a trip home held up by teammates, near-misses between a
  guardian's way home and a teammate's, drones hovering over the next pad, the battery estimate of slow legs, and
  prompts cut by a full context window. The full story is told in ten [chapters](#the-story-chapter-by-chapter); every version in [`VERSIONS.md`](VERSIONS.md).
- **Known limits**: a wait on the way home longer than the 40 s kept in hand; opening bids that cannot tell drones
  apart, and a model that never changes its bid when it may; everything here except the single-drone flights and the short live team flights of chapter 9 is on the mock, not live.

| | |
|---|---|
| Code | `agentic_nav/` (the team, the model's asks, the procedure), `agentic_uav/control/static_nav.py`, `agentic_uav/safety/guardian.py`, `scripts/nav_team.py` |
| Records | [`results/`](results/): every run's record (`.jsonl.gz`), summary (`.md`), model-server logs and Vega job printout |
| How runs are flown | [`docs/vega/nav_team_split.pbs`](../docs/vega/nav_team_split.pbs), a server per drone on Vega |
| The write-up so far | [**PDF**](../docs/map-navigation/map-navigation.pdf) (the map, routing and the first flights, to 2026-11-18), LaTeX source [`map-navigation.tex`](../docs/map-navigation/map-navigation.tex) |

Everything here is **off unless a flight is given the map**. Phases 1-18's runs of record flew without it and
reproduce without it.

## Watch it fly

Screen recordings of the live runs in CarlaAir, with the model served on ERAU Vega.

<table>
<tr>
<td width="50%" valign="top">
<a href="https://youtu.be/cc_Ncc9l3QU"><img src="https://i.ytimg.com/vi/cc_Ncc9l3QU/hqdefault.jpg" alt="LLM-piloted drone: 4-hour autonomous patrol in CarlaAir" width="100%"></a>
<br><b><a href="https://youtu.be/cc_Ncc9l3QU">LLM-Piloted Drone: 4-Hour Autonomous Patrol in CarlaAir</a></b> &nbsp;<code>freeze v9</code>
<br>Llama 3.3 70B chooses every step of a four-hour patrol, live (2026-11-14, code <code>1872cd9</code>): 322 asks, not one malformed reply; NOT MET (a parked fire truck touched, battery 18.6 %).
Record: <a href="results/nav-agent-airsim-20261114-192917-f4.md"><code>nav-agent-airsim-20261114-192917-f4</code></a>.
</td>
<td width="50%" valign="top">
<a href="https://youtu.be/lQx-x2Rx7D4"><img src="https://i.ytimg.com/vi/lQx-x2Rx7D4/hqdefault.jpg" alt="CarlaAir nav flight 1" width="100%"></a>
<br><b><a href="https://youtu.be/lQx-x2Rx7D4">CarlaAir Nav Flight 1</a></b> &nbsp;<code>freeze v8</code>
<br>A planned flight with no model in the loop, to test the routes over the town's map, live (2026-11-11, code <code>2695c42</code>): from the pad across Town10HD among buildings up to 34 m, and back; MET. Its 3 min 53 s matches the two full flights on v8 that evening; most likely <a href="results/nav-flight-airsim-20261111-215959-live1.md"><code>nav-flight-airsim-20261111-215959-live1</code></a>.
</td>
</tr>
</table>

## Progress, run by run

Every four-hour run in which the model flew the team, oldest to newest. Each frozen version of the flying code (v12 to v20) was a fix for what the run before it found.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/battery-dark.svg">
  <img alt="Lowest battery in every four-hour model run, against the 20 % reserve" src="figures/battery-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/met-dark.svg">
  <img alt="Runs MET by frozen version" src="figures/met-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/visits-dark.svg">
  <img alt="Team visits in four hours, four drones, thinking time paid" src="figures/visits-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/apart-dark.svg">
  <img alt="The closest two drones came in each run" src="figures/apart-light.svg" width="100%">
</picture>

The charts are drawn from the run records by [`figures/make_progress_charts.py`](figures/make_progress_charts.py) (standard library only); each point is one run in [`results/RUNS.md`](results/RUNS.md).

## Six towns

The same four-drone patrol in every CARLA town exported to a map (Town01-05 and Town10HD): eight places to watch,
the pads at each town's open spawn, the model team (llama3.3:70b, the settings of 85151) against the rule team.
One run each, start seed 2, on the mock; both teams cut at 6,000 s and counted one way.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/towns-visits-dark.svg">
  <img alt="Visits in the first 6,000 s in six towns, model team against rule team" src="figures/towns-visits-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/towns-wait-dark.svg">
  <img alt="The longest a watched place went unvisited in six towns, model team against rule team" src="figures/towns-wait-light.svg" width="100%">
</picture>

| Town | Visits, model | Visits, rule | Model / rule | Longest wait, model | Longest wait, rule | Fewest visits, model / rule |
|---|---:|---:|---:|---:|---:|---:|
| Town01 | 478 | 595 | 80 % | 1,276 s | 352 s | 18 / 69 |
| Town02 | 743 | 1,277 | 58 % | 878 s | 290 s | 44 / 147 |
| Town03 | 395 | 528 | 75 % | 2,677 s | 337 s | 8 / 62 |
| Town04 | 299 | 302 | 99 % | 1,293 s | 473 s | 10 / 33 |
| Town05 | 415 | 461 | 90 % | 843 s | 360 s | 27 / 55 |
| Town10HD | 772 | 1,031 | 75 % | 911 s | 331 s | 48 / 113 |

The totals hide the shape: in every town the model leaves some place waiting 2.3-8 times longer than the rule does,
and in three towns the far places are the ones left ([finding 18](FINDINGS.md#across-towns)). The numbers are in
[`results/towns6.json`](results/towns6.json), each with the record it came from; the charts are drawn by
[`figures/make_town_charts.py`](figures/make_town_charts.py). One seed per town: a pattern across towns, not a
measured rate.

## A team search

Can the team plan together? A red truck is hidden at one of 42 spots in Town10HD
([`missions/team_search.toml`](../agentic_nav/missions/team_search.toml), `agentic_nav/search.py`); four drones must find
it, and a second drone must see it to confirm. What each drone knows of the others is the one thing varied: a shared
**board** (spots searched, sightings, points to confirm from), **talk** (only what teammates say), or **none** (positions
only). Ten seeds each, the 70B on Ollama (jobs 87597-87626), and the rule team on the board. All 40 MET. Medians:

| Team | Found | Confirmed | Find to confirm | Spots searched twice | Messages |
|---|---:|---:|---:|---:|---:|
| Rule, board | 37 s | 43 s | 5 s | 0 | 0 |
| Model, board | 72 s | 123 s | 33 s | 0 | 31.5 |
| Model, talk | 87 s | 294 s | 167 s | 20.5 | 84.5 |
| Model, none | 88 s | 274 s | 122 s | 22.5 | 0 |

With the board the model team never searches a spot twice and confirms in half a minute. Talk is no better than
silence: the drones send 50-180 messages and react to a find at once, but each then tries to fly onto the finder's spot,
is refused, and drifts off; none works out that anywhere within 20 m would do. Structure, not chat, is what lets them
plan together. The records are in [`results/`](results/RUNS.md) (`*search-board-*`, `*search-talk-*`, `*search-none-*`,
`*search-rule-*`, `*search-talk_points-*`, `*search-talk_plan-*`).

Was that the only gap? A fourth mode, **talk_points**, is talk plus the board's geometry and nothing else: for any
teammate hovering in the air, a few clear points within sight of it. Nothing says what anyone has seen or what to do.
Ten more seeds (jobs 87887-87896), all MET:

| Team | Found | Confirmed | Find to confirm | Spots searched twice | Messages |
|---|---:|---:|---:|---:|---:|
| Model, talk_points | 104 s | 154 s | 34 s | 7 | 44 |

Find to confirm falls from 167 s to 34 s, the board's 33 s, and is shorter than talk's on 9 of the 10 seeds. The drones
already understood the find from talk; what they lacked was where to stand. Spots searched twice fall too (20.5 to 7),
most likely because the search ends sooner, but not to the board's 0: talk carries the find, not a record of where
everyone has been.

Would talking first help them divide the town? A fifth mode, **talk_plan**, is talk_points plus a planning round
before take-off: each drone in turn says its plan, having heard those before it. Ten more seeds (jobs 87970,
87987-87995), all MET (`*search-talk_plan-*`):

| Team | Found | Confirmed | Find to confirm | Spots searched twice | Messages |
|---|---:|---:|---:|---:|---:|
| Model, talk_plan | 235 s | 381 s | 52 s | 23.5 | 92.5 |

Planning made the search slower. The round ran as meant, and its words were the same on all ten seeds, since nothing
is known before take-off: "I plan to search P01, P02, and P03 first", then P04-P06, P07-P09, and P10-P12. The plans split
the spots by number, not by area. The numbers run west to east, so the four plans cover the town's west edge, 12
spots of 42. After its three, each drone kept going up the list into the next drone's range, and all four swept the
eastern spots one after another. With the truck at P02-P14 it was found in 47-62 s, faster than with talk_points on
3 of those 4 seeds. With the truck at P24 or beyond it took 224-404 s, about twice as long. A turn to speak is not a
division of the map: the model planned by spot number, and only the board's record of where each drone has been kept
the drones apart.

**Since then** ([chapter 10](chapters/10-the-team-search.md), partial on 12-07): the search in five more towns (250 runs; 144 done, 135 MET at 12-07 20:00), where every miss is a truck found but never confirmed; why: the finder holds over the truck, every route to its spot is refused, and the teammates keep asking for it (finding 22, [`results/search_index.csv`](results/search_index.csv)); a study of the model's temperature (42 of 120 done); and three changes to make confirming deliberate, built but not yet run.

## The story, chapter by chapter

What was built and flown, in the order it happened; each chapter ends with what its runs found and what was changed for it.

1. **[The map and the first flights](chapters/01-the-map-and-the-first-flights.md)** (2026-11-11 to 11-14). The town as a map, routes clear of its buildings, the first live flights in CarlaAir, the speed test, and the check that allows for speed (v7-v9).
2. **[The model flies the mission](chapters/02-the-model-flies-the-mission.md)** (2026-11-14 to 11-15). One drone, the 70B choosing every step: the navigating agent, the four-hour patrol on the mock and live in CarlaAir, and the legs that stopped short (v10).
3. **[A team given one mission](chapters/03-a-team-given-one-mission.md)** (2026-11-15 to 11-17). Several drones, each its own agent, given the same words: the team radio, keeping apart, and the two faults the model's first team flight found (v11, v12).
4. **[Command's orders](chapters/04-commands-orders.md)** (2026-11-18 to 11-20). Orders that arrive mid-mission, an order of ours that contradicted itself, the model finishing early, and Command's priority as a fact.
5. **[Four-hour team patrols](chapters/05-four-hour-team-patrols.md)** (2026-11-20 to 11-23). Two and four drones for four hours: battery margins under 1 %, a 1.74 m near-miss, the model's thinking time paid, a server per drone (v13-v16).
6. **[Cutting the wasted asks](chapters/06-cutting-the-wasted-asks.md)** (2026-11-25 to 11-26). Telling the model which routes are blocked, the prompt's order, a wait tool, shared plans, cruising layers and the opening agreement (v18).
7. **[Layers, bids and the last fixes](chapters/07-layers-bids-and-the-last-fixes.md)** (2026-11-26 to 11-27). Layers on every start, the clear-at-layer display, bids, the pad area (v19), the battery estimate (v20), the long wait home, prompts cut by a full context (v21), the 16k context and bidding again re-flown, and a bid the model may change at any time.
8. **[Bids from the table, the refusal note and phantom bookings](chapters/08-bids-from-the-table-and-phantom-bookings.md)** (2026-11-28 to 11-29). Bids in seconds and from the route table, a note of what is clear when a route is refused (1,361 visits, the most with thinking time paid), a bug that reserved routes no drone flew and its fix, a GPU card lost twice, and short runs cut at 6,000 s: the refusal note with the fix, 772 visits in 6,000 s, 43 % more than any other setting.
9. **[Six towns, live teams and the car](chapters/09-live-teams-and-the-car.md)** (2026-11-29 to 12-04). Patrols in every town (v22), the four-drone team flown live in CarlaAir and what only the live simulator showed (v23, v24, v26), the traffic's room over the roads (v25), a car driven on the lanes with the drones (v27), and the 3 m rule from a drone pulled up into another.
10. **[The team search](chapters/10-the-team-search.md)** (2026-12-04 to 12-08). A hidden truck found and confirmed in five ways of knowing about each other, the same search in five more towns, why found trucks go unconfirmed (the teammates hold and ask again for the blocked spot), the model's temperature (v28), three changes to make confirming deliberate (one over MCP) with their analysis written first, a fourth study planned, and the search flown live with the truck shown. Partial: the studies are still running.
11. **[Live command and pursuit](chapters/11-live-command-and-pursuit.md)** (2026-12-10 to 12-15). Two drones and a car flown live with the model, and the graphics card's limits; then the top view as a command console: pick any vehicle to pursue, orders in the user's words sent mid-flight, the camera locked on the vehicle, one new action (`follow`), and two rehearsals with the real model on the mock: orders obeyed at once, the models chasing places near the vehicle more than following it. Then two live takes; the facts the model needed to pursue (the car's heading, speed, catch times and routes to it), after which the drones followed it on the mock; a leg stopped mid-flight flown on into a building, narrowed by live probes to the model's flights; and a design for continuous pursuit. Then pursuit takes in five towns, three clean in a row in Town10HD, Town03, Town02, Town01 and Town05; the ceiling raised to 120 m (v31), and 14-16 m/s measured and refused. The master run on 12-15: every order given live from the dashboard, 20 minutes, no drone contact ([video](https://youtu.be/ZEElxZdM438)).

Also: **[every frozen version, v7 to v28](VERSIONS.md)** · **[the findings](FINDINGS.md)** · **[every run](results/RUNS.md)**

## What these flights do not show

- **One route, one speed, one drone.** Nothing here is a measurement of how often a planned route is flown clear.
- **No agent planned any live flight.** Their plan is fixed (`nav_flight.nav_mission`): no rule policy, no model. The navigating agent above has flown on the mock only. The rule
  policies and the search do not plan round buildings yet; over the town the guardian would refuse their paths,
  not mend them.
- **The mock agreed, and is not evidence.** With the same map the mock flew the same plan without a contact, and
  flew a straight line at 12 m into the town 517 times (never flown live: a refused path is not flown in CarlaAir).
- **One ground height for the whole town** (the pads', 1.6 m below the road level). The climb rate the planner
  assumes was measured on 2026-11-14 (above) and holds at the speeds flown. The overshoot it measured is allowed for
  from freeze version 9 (above); the first five flights here were flown before that, at 3 m/s; `live5` is the one flown under it.
- **That nothing was struck on the way is not proven by these records.** Live, the script reads the one collision
  AirSim holds for the drone, after the flight: the landing's own contact with the ground overwrites any earlier
  one. So "nothing touched but the ground" in a MET record means the LAST contact was the ground. What there is
  besides: every one of the thirteen legs arrived within a metre of its waypoint in about the time its length
  takes at 3 m/s, which a drone that had hit a building would be unlikely to do. That is an argument, not a
  measurement. From 2026-11-12 `scripts/nav_flight.py` polls the drone's collision record ten times a second
  while it flies (Phase 1's `SeparationMonitor`, which exists for exactly this reason), judges every contact
  seen, and calls a flight NOT MET if the polling did not work. The four flights of 2026-11-11 were flown before
  that; `live3` is the one flown with it, and for that one flight the claim is a measurement: nothing but the
  ground, in 1,951 looks.
