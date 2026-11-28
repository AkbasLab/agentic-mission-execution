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
  `configs/frozen.toml` (v7 to v21): the battery margin of a trip home held up by teammates, near-misses between a
  guardian's way home and a teammate's, drones hovering over the next pad, the battery estimate of slow legs, and
  prompts cut by a full context window. The full log, run by run, is below.
- **Known limits**: a wait on the way home longer than the 40 s kept in hand; opening bids that cannot tell drones
  apart; everything here except the single-drone flights is on the mock, not live.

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

## What exists

| Piece | Where |
|---|---|
| The town as a file: 79,000 static objects of Town10HD, exported 2026-11-11 | `maps/Town10HD.map.json.gz` (`scripts/export_map.py`) |
| Where AirSim's zero is on it: a plain shift, 80 of 80 objects within 5 cm | `maps/Town10HD.frame.json` (`scripts/frame_check.py`) |
| The map as a grid of obstacle heights; routes at one height (A*, Dijkstra) and at any height | `agentic_nav/` (`scripts/plan_route.py`) |
| The map in the mission's own frame; the one rule for a clear path | `agentic_uav/control/static_nav.py`, `configs/staticmap/town10hd.toml` |
| The guardian's 14th check, `static_obstacle` | `agentic_uav/safety/guardian.py` |
| The town in the mock: a drone inside an obstacle records a collision | `agentic_uav/simulator/mock_adapter.py` |
| One drone across the town and back on planned routes | `agentic_uav/experiments/nav_flight.py`, `scripts/nav_flight.py` |
| The top view: the grid map, drones, cars, traffic signals, parked vehicles; search and click for an ID | `scripts/top_view.py` |

Freeze versions 7 and 8 (`configs/frozen.toml`) record the changes to the flying code, each with its note.

## The live flights (2026-11-11 and 2026-11-14)

All flown by the user in CarlaAir on the laptop, Town10HD, a fresh launch each, one drone, at 3 m/s but for the last, at 5:

    python scripts/nav_flight.py --goal 266.4 -54.8 6 --sim airsim --speed 3 --block <label>

From the pad to a road corner on the far side of the town, 6 m up, a 5 s hold, back over the pad, and a landing:
about 570 m in all, at 13–17 m through the town, where buildings and trees reach 34 m. Each plan passed the
static-obstacle check before anything flew. The records are in `results/`, copied unchanged from `runs/nav/`.

| Record | Code | Result |
|---|---|---|
| `nav-flight-airsim-20261111-212635-live1` | `bba3506` | **NOT MET.** Seven of the route's eight legs flown, 285 m, no contact; the eighth, 1 m straight down onto the goal, was not flown: stopped 1.41 m from the target (tolerance 1 m). Safety hold and landing ran |
| `nav-flight-airsim-20261111-212940-live1` | `bba3506` | **NOT MET**, the same way: 1.43 m from the target |
| `nav-flight-airsim-20261111-215959-live1` | `2695c42` | **MET.** Every skill succeeded; nothing touched but the ground |
| `nav-flight-airsim-20261111-221530-live2` | `2695c42` | **MET**, the same |
| `nav-flight-airsim-20261114-000357-live3` | `7fafba2` | **MET**, and the first with collisions polled as it flew: 1,951 samples at 10 Hz, none failed, and the only contact in all of them the pad's own ground mesh, 2.2 s in (the drop when the scene is reset) |

| `nav-flight-airsim-20261114-005611-live5` | `bfaa7ab` | **MET at 5 m/s**, the first flight under the speed rule (freeze version 9): the 585 m route, down onto the goal from 14 m; 142.9 s from take-off to landed, against 215.8 s for `live3` at 3 m/s; 1,294 collision samples, none failed, nothing but the ground. Clean tree |

The fifth was flown on 2026-11-14, the same flight by the same command. Its record says `dirty: true` because the
speed test's files were in the tree, not yet committed; nothing it flew with had changed since `7fafba2`.

Between the second and the third: the planner no longer leaves a leg shorter than 3 m where it can be helped
(`min_leg_m`, commit `2695c42`, freeze version 8). The route's last two points went from (266, −55, 7) → (266, −55, 6)
to (264, −54, 8) → (266, −55, 6). Why CarlaAir did not move on a 1 m leg is not established; the two NOT MET flights
stand as they were flown.

A correction: commit `2695c42`'s message, freeze version 8's note and the comment in `configs/staticmap/town10hd.toml`
name the 21:26 flight and give it 1.43 m. The 21:26 flight stopped 1.41 m short; 1.43 m was the 21:29 flight.

## The speed test (2026-11-14)

    python scripts/speed_test.py --sim airsim --block s2

`results/speed-test-airsim-20261114-001416-s2.*`, flown by the user: one drone over the open ground by its pad, a
40 m line due south between 10 m and 25 m, chosen by the script as clear by the static-obstacle rule with 15 m to
spare past each end. Eighteen legs, each one GO_TO_WAYPOINT followed by a 3 s hold; the drone's true position read
20 times a second (3,479 samples, none failed); collisions polled (1,988 looks, nothing but the ground). What the
drone did, from its positions and not from the command (`agentic_nav/flight_metrics.py`):

| Commanded | Level: cruise | Level: mean over the 40 m | Straight up | Straight down | Runs past the waypoint (level / slant) | Strays sideways |
|---|---|---|---|---|---|---|
| 3 m/s | 2.88 m/s | 2.73 m/s | 3.05 m/s | 3.08 m/s | 1.43 m / 1.22 m | 0.77 m |
| 5 m/s | 4.79 m/s | 4.38 m/s | 5.10 m/s | 5.16 m/s | 2.55 m / 2.40 m | 1.10 m |
| 8 m/s | 7.53 m/s | 6.61 m/s | 6.28 m/s | 5.49 m/s | 5.26 m / 5.76 m | 1.36 m |

What it says:

- **It cruises a little under what it is told** (96 %, 96 %, 94 %), and a leg costs about 0.8 s more than its length
  at that cruise speed, at every speed: speeding up, slowing down, settling. So a 40 m leg is covered at 91 %, 88 %
  and 83 % of the speed commanded; a shorter leg at less.
- **It climbs and descends as fast as it flies, up to 5 m/s.** At 8 m/s commanded it reached 6.3 m/s up and 5.5 m/s
  down over 15 m, which may be the drone's limit or only too short a leg to tell. The manifest's `climb_mps = 5.0`
  ("as the flying speed, until measured") is right at the 3 and 5 m/s the flights have used.
- **It runs past a waypoint it is to stop at, further the faster it flies: 1.4 m at 3 m/s, 2.5 m at 5, 5.3 to 5.8 m
  at 8.** The routes keep 2 m from everything. Only 3 m/s is inside that. The skill reports arrival as the drone
  passes within its 1 m tolerance, still moving (it was 0.5 m from the point at that moment on every level leg);
  the running on comes after, and at 8 m/s it was still 1.2 to 1.8 m off three seconds later.

What it does not say: one flight, one or two legs of each kind at each speed, so these are single measurements and
not distributions; a 40 m line and a 15 m climb only; and a drone STOPPING at a waypoint. What a drone does at a
waypoint it turns at and flies on from, as in FOLLOW_WAYPOINTS, was not measured. The record says `dirty: true`:
the speed test's own files were not yet committed when it was flown.

The first attempt, the same evening, flew all eighteen legs and wrote nothing: the script's position sampler
subclassed `threading.Thread` and kept its stop flag under a name `Thread.join` calls, so stopping it raised after
the flight and before any result was saved. That code runs only against the live simulator, and the mock run that
had tested the script never reached it. Fixed, what was flown is now written the moment the flight ends, and
`tests/test_flight_metrics.py` flies the whole live path offline against the mock on the real clock.

## Speed allowed for (2026-11-14, freeze version 9)

The run-on the speed test measured is now in the rule both the planner and the guardian use
(`agentic_uav/control/static_nav.py`), from a table in the manifest:

    overrun = [[3.0, 1.5], [5.0, 2.6], [8.0, 5.8]]      # m/s commanded, metres run past a waypoint

- **The check.** Each leg of a path is checked as if the drone ran straight on past its end by the table's
  distance for the speed it is flown at (between two rows, the straight line between them; below the first, in
  proportion). At every waypoint, not only the last: the measurement is of a drone stopping, and what it does at a
  waypoint it turns at is not known, so the stop is taken as the worse case. The 2 m clearance is not reduced:
  it is for straying sideways (0.8 to 1.4 m measured), and the run-on is added to it.
- **A speed above the table is refused**, by the planner and the guardian alike: nothing is known about it.
- **The route.** The route keeping the clearance alone is tried first, and kept if it passes at that speed. If
  not, an end with something near enough to run on into is not flown into on a slant but come straight down onto
  (or up off) from a point above it, high enough to be clear by the clearances and the run-on; and between those
  points the route is sought again keeping a metre more from everything, sideways and above, each time.
- **The guardian** applies the speed of the command it is reviewing. A manifest with an empty table, and a guardian
  given no map, behave exactly as before.

On the mock, with the real map, for the flight flown live (`--goal 266.4 -54.8 6`): at 3 m/s the route is the one
already flown (570 m); at 5 m/s it is 585 m and comes down onto the goal from 14 m; at 8 m/s 595 m, from 18 m. All
three MET on the mock, which is not evidence. **Flown live once, at 5 m/s, on 2026-11-14: `live5` above, MET.** Nothing has been flown live at 8 m/s. The table is
one flight's single measurements; `tests/test_static_nav.py` pins that it is not below what that flight recorded.

## The navigating agent (2026-11-14: built and flown on the mock only)

One agent is given a mission in words and flies it over the town in a closed loop:

    python scripts/nav_agent.py --policy rule       # the baseline: nearest place first
    python scripts/nav_agent.py --policy echo       # the LLM policy, asked through a stand-in
    python scripts/nav_agent.py --policy ollama --ollama-host http://127.0.0.1:11435     # the real model
    python scripts/nav_agent.py --places            # the town's named places

It chooses ONE tool; the planner turns that into a route at the speed chosen; the guardian checks the command as it
checks every command; the drone flies it; and how that went -- arrived, refused and why, failed -- is in the
context of its next choice. The agent loop, sensors, executor and guardian are the study's own, unchanged; all the
new code is in `agentic_nav/`, outside the freeze, and no frozen file was touched.

| Piece | Where |
|---|---|
| Named places from the map: on the roads, 60 m apart, each with a height it can be arrived at at any speed (15 on Town10HD) | `agentic_nav/places.py` |
| A mission: its words, the places to visit, the speeds allowed | `agentic_nav/nav_mission.py`, `agentic_nav/missions/patrol4.toml` |
| The tools (`go_to`, `hold`, `return_home`, `land`, `finish_mission`), the procedure, the book of what was visited | `agentic_nav/nav_core.py` |
| The rule navigator: nearest place first, by computed route time. The baseline and the fallback | `agentic_nav/nav_rule.py` |
| The LLM policy: the context, the reply read strictly, one correction, then the rule | `agentic_nav/nav_policy.py` |
| One agent flown on the mock town, and judged from the path it flew | `agentic_nav/nav_agent_flight.py`, `scripts/nav_agent.py` |
| The real model: the study's pinned one on an Ollama server, sent the navigation reply schema | `agentic_nav/nav_ask.py` |

**Latency (AUV-12F).** The model is only ever asked with no skill flying: every asking moment is the end of a
skill, when the drone hovers where it was already checked to be clear. While it flies nobody is asked. The route is
planned when the reply arrives, from where the drone then is. Every ask is timed in the record. This covers a place
that does not move; it does not cover a moving target, and nothing here flies to one.

**On the mock, on the real map, mission `patrol4`** (visit P01, P05, P12, P13 in whatever order is quickest, come
home, land): the rule navigator flew P05, P01, P12, P13 and home, 1,088 m in 226 s of the mock's clock, MET, the
guardian approving everything as proposed. The LLM policy asked through the echo stand-in flew the same flight
exactly, in six choices. Nearest-first is not the shortest way round these four, on purpose: a better order exists.

**The real model's path.** `--policy ollama` asks the study's pinned model
(`configs/llm/default.toml`) at `--ollama-host`; the server is checked before and after, and one that does not
serve exactly that model is not asked. The mock's clock does not run while the model thinks, so the summary gives
the mock's flying time and, beside it, that plus every second spent asking: what the mission would take with the
drone hovering through each ask. That sum is arithmetic on two measurements, not a flight.

**The real model, asked for the first time (2026-11-14, `results/nav-agent-mock-20261114-093934-d1.*`).** Run by
the user: llama3.3:70b at its pinned digest on Vega (gpu02, card 3, job 80317) through the SSH tunnel, the mock on
the laptop, mission `patrol4`. The server was the pinned model's before and after.

| | Rule navigator | llama3.3:70b |
|---|---|---|
| Order | P05, P01, P12, P13 | P05, P01, **P13, P12** |
| Flown on the mock | 1,088 m, 226 s | 1,000 m, 208 s |
| Result | MET | MET |

- **Every reply was usable the first time**: six asks, six choices, no correction, no fallback, and the guardian
  approved every command as proposed. About 1,670 tokens an ask, 10,046 in all.
- **It differed from the rule once**, at P01: the rule goes to the nearer P12, the model went to P13 and took P12
  on the way home. That one choice is the 88 m.
- **It is not the best order.** All 24 orders were then flown on the mock at 5 m/s: the shortest is P01, P13, P12,
  P05 at 907 m; the model's 1,000 m is the fourth of 24, the rule's 1,088 m the eleventh, the worst 1,324 m. The
  model's reason codes were NEAR, NEXT, NEXT, LAST: it chose much as the rule does. It is told the route from where
  it IS to each place left, and nothing about the routes BETWEEN places, so it cannot weigh a whole tour; that is
  the context's doing as much as the model's.
- **Latency.** The first ask took 53.9 s, the model loading onto the card (a 60 s timeout: it was close). The other
  five took 3.2 to 4.1 s, 18.2 s together. Phase 12 measured a median of 3.2 s for this model on its own prompts.
  Each of those seconds is the drone hovering: 208 s of flying and 72 s of asking would be 280 s, or 226 s with a
  warm model -- as long as the rule's flight, for a route 88 m shorter. The sum is arithmetic, not a flight.

**Told the routes between places, it flew the same order (`results/nav-agent-mock-20261114-100641-d2.*`).** After
the first run the context was given the planned route between every two places left and from each to home
(`NavCore.between`, ten pairs here), the reply a `plan` field for the order it means to fly, and the instructions a
line that the nearest place next is often not the quickest way round. Run by the user in the same Vega job, the
same mission:

- **The same flight: P05, P01, P13, P12, 1,000 m, MET.** Six usable replies again, nothing refused.
- **Its first plan was the rule's own order**, P05, P01, P12, P13 (1,088 m). At P01 it changed the plan to P13,
  P12, as it had chosen without a plan the first time. It never wrote the 907 m order.
- So the numbers for a whole tour were in front of it and it did not use them to find one. Adding five numbers
  for each of 24 orders is arithmetic, and the reply gives it nowhere to do it. That is one run, and says nothing
  about another model or another prompt.
- Asks: 36.1 s the first (the model loading again), then 3.4 to 5.1 s, a little longer than the first run's 3.2
  to 4.1 s with the larger context and the plan to write. 11,507 tokens against 10,046.

The record says `dirty: true`: the change it tests was not yet committed.

TWO RUNS, at temperature 0, on one mission, on the mock. They show the loop works with the real model in it and
what one mission cost; they are not a measurement of how well the model navigates. The first record says
`dirty: true` too: the real-model path's own code was not yet committed when it was run.

**The live part (step E).** `scripts/nav_agent.py --sim airsim` flies the same loop
with CarlaAir outside it (`fly_nav_agent_live`), set up as the study's own live agent flights are: the agent on the
real clock, every skill on its own connection, the sensors read from a 10 Hz poll, the guardian holding the static
map. What is different from the mock, and why:

- **The model is loaded before take-off.** The first ask of each real-model run waited 54 s and 36 s for the server
  to load the model. Live that would be a drone hovering for most of a minute, so the script asks one small
  question first and throws the answer away (`NavOllamaAsk.warm_up`); the seconds it took are in the record.
- **The drone hovers through every ask.** The model is asked only with no skill flying, and nothing is commanded
  until it answers, so the flight's own time holds the asking. No decision carries an `issued_at`, so the
  guardian's 2 s command timeout (AUV-12F) does not apply here: the route is planned from where the drone was when
  the ask began, and it has not been commanded since.
- **Contacts are the drone's collision record, polled ten times a second** while it flies, as the route flights
  read it. A flight whose polling was not usable is NOT MET.
- `--policy echo` is refused live: it would fly the rule's flight.

Exercised before any live command was given, with the mock world on the real clock standing in for the simulator
and a stand-in server that takes 4 s to answer: the script whole, the committed mission, in real time. Rule: MET,
1,088 m, 234 s, 2,120 collision samples. Stand-in model: MET, its own order, 1,067 m, 188 s with six 4 s asks
inside it. THE STAND-IN IS THE MOCK: it shows the live path's code runs end to end, nothing about CarlaAir.

**Flown in CarlaAir by the rule navigator, four times, MET each time (2026-11-14, by the user).**
`python scripts/nav_agent.py --sim airsim --policy rule --block e1`, a fresh launch of Town10HD each time:

| Record | Distance m | Time s | Collision samples | Verdict |
|---|---|---|---|---|
| `nav-agent-airsim-20261114-130921-e1` | 1120 | 254 | 2244 | MET |
| `nav-agent-airsim-20261114-131354-e1` | 1120 | 254 | 2245 | MET |
| `nav-agent-airsim-20261114-133918-e1` | 1120 | 257 | 2269 | MET |
| `nav-agent-airsim-20261114-134921-e1` | 1119 | 255 | 2271 | MET |

Every flight: the order P05, P01, P12, P13, seven skills all succeeded, every decision approved by the guardian as
proposed, no collision sample failed, and the only contact the ground under the pad at 0.0 s (the drop when the
scene is reset). The mock flies the same mission in 1,088 m and 226 s; live it is about 30 m and 30 s more. No
model was in these flights: they show the live path works in CarlaAir, which is what the model's flight needs
first. The records say `dirty: true`: the live part was not yet committed when they were flown.

**Flown in CarlaAir with the 70B choosing: MET (`results/nav-agent-airsim-20261114-140154-e2.*`, by the user).**
The first flight in the simulator in which a model chose every step. `--sim airsim --policy ollama`, Vega gpu01
card 0 (job 80365) through the tunnel, a fresh launch, commit `8b6e032`, clean tree.

- **Order P05, P01, P13, P12, then home and landed**: the order it flew twice on the mock. 1,039 m in 268 s.
- **Six asks, six usable replies**, nothing corrected, nothing refused; the guardian approved all 29 decisions as
  proposed. Its plan at the first ask was the rule's order again, changed at P01 to P13, P12.
- **The asks: 3.7 to 5.5 s each, 27.9 s in all**, with the drone hovering through each. The model was loaded
  before take-off (38.7 s, on the ground), so no ask waited for that. 11,508 tokens.
- **Nothing touched but the ground**: 2,347 collision samples, none failed.
- Beside the rule's live flights (about 1,120 m, 254 to 257 s): 80 m shorter and about 12 s longer. The shorter
  path saved less time than the asking cost. ONE FLIGHT, one mission, temperature 0.

**What this is not.** One live flight with the model is one flight: it shows the closed loop works in CarlaAir with the real model in it, not how well the model navigates. The mock moves points in straight lines and is not
evidence of what a drone does. `tests/test_nav_agent.py` (28 tests then, one of them in real time and run only when asked for) pins the loop on a made-up town: the echo
flies the rule's flight, a script flies its own order, an unusable reply is corrected once and then the rule
flies, no reply is a recorded fallback, and a choice the guardian refuses comes back with its reasons and the
agent chooses again.

**Found while building, not changed.** `StaticNav.route` (frozen) finds no route to a goal that stands above
everything within reach by less than the run-on: it neither flies straight in nor comes down from above. It fails
safe (no route, nothing flown). The places avoid it by standing higher: 18 m beside an 8 m lamp post. Mending it
is a change to a frozen file and is the user's decision.

## The long patrol (2026-11-14: step F, stage F1 -- built, flown on the mock by the rule only)

A flight of hours needs a mission that lasts, a battery that can be charged, and a record that survives the run
dying. All three are in `agentic_nav/`; nothing frozen was changed.

- **A patrol mission** (`kind = "patrol"` in the mission file; `missions/patrol_4h.toml`, and `patrol_30min.toml`
  for rehearsal). Eight of the town's places, visited again and again until `patrol_s` has passed. The book counts
  the visits to each place, when the last was, and the longest it went without one; an arrival counts once however
  long the drone stays. Eight places and not fifteen, because the model is told the route between every two of
  them and the whole context has to fit the pinned model's 8,192 tokens.
- **A battery that charges on the pad** (`battery.py`, `[battery]` in the mission file). The study's battery is
  worked out from the whole path and only falls. This one keeps a level: the same drain in the air, and
  `charge_per_s` while landed within 5 m of the pad. The guardian judges on it, because it reads the battery from
  the agent's belief. THE NUMBERS ARE A MODEL, NOT A MEASUREMENT: 0.03 % a second and 0.004 % a metre, about 27
  minutes of flying from full to the 20 % reserve; 0.5 % a second on the pad.
- **Two more tools, on the ground at home, for a patrol only**: `charge(duration_s)` and `take_off()`. After a
  landing the mission is not over; whoever chooses decides how long to charge and when to go up again. A visit
  mission has neither tool and is told of neither: its prompt and schema are unchanged.
- **The model is given all of it and decides** (the user's direction, 2026-11-14): for every place its visits and
  the time since the last; the battery's level, reserve and rates; and on every route, from here and between
  places, its length, time and battery cost, computed. No order is worked out for it and no "go home now" is
  sent to it. The guardian's own battery check stays behind every command.
- **The rule navigator's patrol**, the baseline: the place that has waited longest, if the battery covers the way
  there and home from there with 5 % to spare; otherwise home; charge to 95 %; up again.
- **A model that goes silent** (three asks in a row with no reply: the tunnel, the job's walltime) ends a patrol:
  nothing remains, the rule brings the drone home and lands it, and the run is NOT MET with the reason. One missed
  reply is the rule's choice for that step, as before.
- **The record as it goes**: every choice is appended to `<stem>.progress.jsonl` and printed as it is made.

`python scripts/nav_agent.py --policy rule --mission agentic_nav/missions/patrol_4h.toml`, on the mock (about
four minutes on the laptop): **MET.** 14,466 s, 64.0 km, each place visited 78 or 79 times and none left longer
than 402 s; nine charges, 1,187 s on the pad; the battery never under 25.7 %; 1,700 decisions, all approved by
the guardian as proposed. A JUDGED PATROL is: flown for its whole time, every place visited, the battery never
under its reserve, not ended early, nothing touched, landed at home, ended by the agent. This is the mock and the
rule: it shows the code flies four hours, nothing about the model or CarlaAir.

The live path was exercised with a patrol too, in real time, the mock standing in for the simulator and a
stand-in server that takes 4 s to answer and knows nothing of batteries (`patrol_30min`, 26 minutes): polled
sensors, the charging battery, 67 asks hovered through, 14,171 collision samples, every choice on disk as it was
made. The stand-in ended the mission the moment it had landed, at 1,540 s, and the run was judged NOT MET for
exactly that: "ended after 1540 s of a 1800 s patrol". The largest choice was 1,920 tokens by the stand-in's
own count, which is not the model's. `tests/test_nav_agent.py` is now 38 tests; the full suite, 1,551, passes.

Next, F2: the real model on the
mock; then F3, thirty minutes live; then F4, the four hours.

## The model flies the patrol on the mock (2026-11-14: step F, stage F2)

The pinned `llama3.3:70b` on Vega, temperature 0, chose every step of both patrols; the mock flew them. No
simulator. Records: `results/nav-agent-mock-20261114-172356-f2.*` (thirty minutes) and
`results/nav-agent-mock-20261114-174149-f2.*` (four hours). Code at `de3b33b`.

| | 30 minutes | 4 hours | the rule, 4 hours |
|---|---|---|---|
| Verdict | MET | **NOT MET** | MET |
| Patrolled s | 1,887 | 14,474 | 14,466 |
| Flown km | 7.8 | 60.8 | 64.0 |
| Visits to each place | 7 or 8 | 61 to 64 | 78 or 79 |
| Longest a place waited s | 427 | 694 | 402 |
| Times it went home to charge | 1 | 7 | 9 |
| Lowest battery % (reserve 20) | 21.2 | **19.9** | 25.7 |
| Guardian refusals | 1 | 7 | 0 |
| Asks; median s; in all s | 66; 8.0; 549 | 527; 8.0; 4,170 | -- |
| Largest ask, tokens (limit 8,192) | 4,403 | 4,418 | -- |

- **The model never went home for the battery by its own choice.** All eight times, in both runs, it chose another
  place with 21 to 24 % left; the guardian refused that flight ("under the 20 % reserve"); asked again, it chose
  `return_home` and gave low battery as its reason. It was given the level, the reserve, the rates and the
  battery cost of every route. The guardian managed the battery; the model followed.
- **The four hours are NOT MET for 0.14 %.** Flying to the guardian's limit each time, the drone landed between
  20.0 and 21.6 %, and once the level reached 19.86 %. The guardian's estimate of the way home leaves no margin
  for the landing. The rule keeps 5 % in hand and never comes near it. Nothing was changed after seeing this.
- **It charged 300 s every time**, the longest the tool allows, though the battery is full after about 160 s; then
  it took off again, every time, with no reminder. About 140 s idle on the pad at each charge.
- **It finished properly**: at 14,400 s it chose `return_home` with reason TIME_UP, landed, reported.
- 5 m/s on every flight (512 of 512). Its choice was the rule's in 429 of 527 asks. No reply was missing or
  malformed in 593 asks. The four-hour run took 72 minutes of the laptop's clock.

This is the mock: it says how the model chooses over four hours and nine charges, nothing about CarlaAir. Two
runs, one model, temperature 0.

## The model flies four hours live in CarlaAir (2026-11-14: step F, stage F4)

Flown by the user on the laptop, a fresh launch of Town10HD, the pinned `llama3.3:70b` on Vega choosing every
step, code at `1872cd9`, clean. Record: `results/nav-agent-airsim-20261114-192917-f4.*`. The thirty-minute live
rehearsal (F3) was skipped by the user's decision, so this was the first patrol in CarlaAir. The top view
(`scripts/top_view.py`) was to be open during the flight: one more client reading the simulator.

**NOT MET**: it touched a fire truck, and the battery fell to 18.6 % (reserve 20 %). It flew the whole time, took
every decision, and landed at home by its own choice.

| | live, 4 hours | the mock, 4 hours (F2) |
|---|---|---|
| From the task to the end s | 14,599 | 14,474 |
| Flown km | 41.4 | 60.8 |
| Visits to each place | 31 to 39 | 61 to 64 |
| Longest a place waited s | 1,131 | 694 |
| Times it went home to charge | 6 | 7 |
| Lowest battery % | 18.6 | 19.9 |
| Guardian refusals (all battery) | 6 | 7 |
| Asks; median s; in all s | 322; 7.9; 2,604 | 527; 8.0; 4,170 |
| Largest ask, tokens | 4,481 | 4,418 |
| Flight legs that failed | 9 of 303 | 0 |
| Collision samples (0 failed) | 89,500 | -- |

- **Not one reply was missing or malformed in four hours**: 322 asks, the tunnel and the job held, the drone
  hovered through every ask (2,604 s, 18 % of the flight).
- **The battery, as on the mock**: all six times the model chose another place first, the guardian refused, and
  then it chose `return_home`. It charged 300 s each time and took off again unprompted. At 14,518 s it chose
  `return_home` for TIME_UP, landed and reported.
- **The contact.** `BP_FireTruck_C_2147443552`, 35 collision events over 3.7 s, about nine minutes in. It is not
  in the static map. By the times, the drone was at or just leaving P05, whose arrival height is 5 m over a
  road (it was between 4.6 and 7 m). The contact clock and the path clock differ by some 20 s, so the exact
  position is inferred, not read. The path shows no knock. The planner and the guardian know the static map
  only; nothing in this track looks for traffic.
- **Nine legs ended NOT_REACHED**: the drone stopped 1.0 to 2.9 m from a waypoint whose tolerance is 1.0 m, some
  of them waypoints in the middle of a route. None in the five earlier live flights (25 legs) or on the mock.
  The cause is not known. After each, the model was asked and went on to its next place.
- **Why 18.6 %**: at 3,989 s a leg home failed half way; the model was asked again, chose home again, and the
  hover through that ask and the extra flying took the level under the reserve by the landing.
- **Fewer visits than the mock** because live the asks are flown through, not skipped, and the legs take longer.

One flight, one model, temperature 0. It shows the closed loop holding for four hours in CarlaAir; it does not
show a met mission.

## The legs that stopped short, and what was done (2026-11-15)

**The cause.** The planner's routes sometimes hold two waypoints 1.4 to 3.0 m apart: at a corner, or as the step
straight down onto a place that the planner adds on purpose. A drone at 5 m/s cannot stop within the 1.0 m
tolerance over so short a step, and the skill reads its position once, as the move returns
(`_fly_to`, `agentic_uav/control/skills.py`); a second or two later it has settled back. In the four-hour
flight, of 8 legs with two waypoints under 4 m apart 7 failed; of the 301 others, 2. The simulator was not
slowing: the path was sampled evenly throughout.

**What was done, outside the freeze.** `thin` in `agentic_nav/nav_core.py`: a waypoint that makes a step shorter
than 4 m is dropped, if the route without it passes the guardian's own check (`StaticNav.problems`) at the speed
it is flown at; the start and the goal are never dropped. Of the 10 distinct routes of that flight with a short
step, 5 lose it.

**What it does not mend.** The other 5 are the step down onto a place (P09 and P10 among them: P09 failed three
times out of three). That waypoint is needed for the route to be clear, and stays. That is mended in the
skill itself, a frozen file, with the user's OK: **freeze version 10** (`configs/frozen.toml`, 2026-11-15).
`_fly_to` now gives a drone read up to 5 m outside the tolerance, as the move returns, up to 2 s to settle onto
the point, then sends it there once more at no more than 1 m/s, and only then judges the arrival. A drone left
well short, and the timeout, are judged as before. Four new tests in `tests/test_skills.py`, four in
`tests/test_nav_agent.py`; the full suite, 1,559 tests, passes.

**One live flight on the route that failed three times out of three** (2026-11-15, flown by the user, fresh
launch; `results/nav-flight-airsim-20261115-032403-v10.*`; the tree was `e84404e` plus these changes, not yet
committed): `python scripts/nav_flight.py --goal 239.7 -241.2 29 --sim airsim --speed 5`, home to P09 and back.
**MET**: every leg succeeded, nothing touched, 1,587 collision samples. The 3 m step down onto P09 took 6.5 s,
where the flying of it is a second or two: by that time the drone was read off the point, did not settle in the
2 s, and was brought on by the slow move, ending 0.3 m from P09 on the ground plane. That is read from the leg's
duration; the skill does not record which of the two it used. ONE FLIGHT. The thinning has not met a route it
changes in CarlaAir: this route has no waypoint it can drop.

## The swarm, stage S1: several agents on one mission, on the mock (2026-11-15)

The user's direction: a swarm of drones, each run by its own agent, given ONE mission, that decide, plan,
coordinate and carry it out themselves; they are to communicate and collaborate; and fly fast. Built in
`agentic_nav/` and `scripts/nav_team.py`, outside the freeze; nothing frozen was changed.

- **One mission, given to every drone in the same words**, says what is wanted and nothing of who does what
  (`missions/team_patrol_30min.toml`, `team_patrol_4h.toml`): the eight places, between them, so that none goes long
  without a visit by anyone. Each drone is its own agent with its own book, battery, pad, guardian and navigator.
- **What a drone hears** (`team.py`, the team radio): every teammate's status whenever it changes -- where it is,
  what it is doing, the place and the ROUTE it is flying, its battery, its visits -- so each knows the TEAM's visits
  to every place and how long ago the last was, by whom.
- **What a model may say**: a `say` field in its reply, short texts to the whole team or to one drone, delivered to
  the others' next choice. They bind nobody. The model is told to use them to agree who covers what, to ask and to
  answer. Nothing assigns anything.
- **Kept apart**: a flight whose route, flown from now at its speed, comes within 10 m of a teammate in the air --
  along the route the teammate announced, until both have stopped -- is refused with the teammate's name, before the
  guardian sees it; so is a route within 3.5 m of where a teammate is or was a heartbeat ago. Over their own pads,
  4 m apart in the live layout, 3 m is allowed. The guardian's own 2 m check stays behind it.
- **Fast**: routes are quoted at 8 m/s, the fastest the guardian allows (the overshoot was measured up to 8).
- **The rule navigator for a team** (the baseline): the place that has waited longest for anyone, first one no
  teammate is going to or at; if every way is blocked, it holds; three holds in a row and it climbs 12 m where it is,
  out of the others' way. It says nothing.
- **One model serves the team**, one ask at a time, as one server would.

Four faults the made-up test town found, each fixed and given its own test: a route a teammate had only tried hid
where it was hovering; the check stopped looking once this drone had stopped, so two drones were sent to one place
and met at 0.0 m four seconds apart; three drones each holding a place another wanted never moved (hence the climb);
and the pads, 4 m apart, against a 10 m rule, kept drones coming home from ever landing. A fifth the real town found:
a take-off was not announced, so a drone climbing off its pad was shown on the ground and a teammate's first route
passed 2.2 m from it. Take-offs are announced now.

**The rule navigators on the real town, 30 minutes at 8 m/s** (`results/nav-team-mock-*`; `--policy echo` flies the
model's path with the rule's answers and was the rule's flight, choice for choice):

| | 2 drones | 4 drones |
|---|---|---|
| Verdict | MET | MET |
| Visits by the team | 155 | 323 |
| Longest any place went without a visit s | 358 | 320 |
| Each drone flew km | 13.0, 12.9 | 12.5 to 13.0 |
| Lowest battery % (reserve 20) | 24.4 | 23.3 |
| Guardian refusals; flights failed | 0; 0 | 0; 0 |
| Closest two drones in the air m | 4.0 (over the pads) | 3.4 (beside the pads, after take-off) |
| Routes found too near a teammate | 289 | 1,539 |

Four drones visit about twice as often as two, but the longest wait hardly falls (320 s against 358): the rule
sends each drone to the place waited longest for, so the drones bunch on the same few places. That is the baseline
the model is to be held to. 38 tests in `tests/test_nav_team.py`. THE MOCK IS NOT EVIDENCE of what several drones do
in CarlaAir. NEXT, S2: the real model, on the mock.

## The swarm, stage S2: the 70B runs the team, on the mock (2026-11-15/16)

Each drone's choices made by the pinned `llama3.3:70b`, one ask at a time from one server, with the team prompt,
the team radio and `say`; code `05c9244`, clean; the 30-minute team patrol at 8 m/s. Flown on Vega as
NON-INTERACTIVE jobs (`docs/vega/nav_team.pbs`, new: it checks the commit and a clean tree, picks an idle healthy
GPU by its UUID -- gpu01's GPU 2 answers "Unknown Error" and PBS kept handing it out -- refuses a server on the
CPU, warms the model, flies, and keeps the server log). Records: `results/nav-team-mock-20261115-233950-s2-4v.*`
(job 80677) and `results/nav-team-mock-20261116-013228-s2-2v.*` (job 80678), each with its job printout and its
server log (`.log.gz`). Two earlier tries from the laptop through the tunnel are not records: the tunnel dropped
in one and the model's asks failed from 801 s; the other was stopped to move the work onto Vega.

| 30 min, mock | rule, 2 (S1) | **model, 2** | rule, 4 (S1) | **model, 4** |
|---|---|---|---|---|
| Verdict | MET | **NOT MET** | MET | **MET** |
| Visits by the team | 155 | 136 | 323 | 200 |
| Longest any place went without a visit s | 358 | 370 | 320 | 384 |
| Each drone flew km | 13.0, 12.9 | 7.5, 8.8 | 12.5 to 13.0 | 5.7 to 6.0 |
| Lowest battery % (reserve 20) | 24.4 | **0.0** (Drone1) | 23.3 | 20.1 |
| Closest two drones in the air m | 4.0 (pads) | 4.0 (pads) | 3.4 | 3.8 (take-off) |
| Asks; median s; longest s | -- | 186; 9.9; 12.4 | -- | 785; 10.1; 12.0 |
| Wall time | -- | 30 min | -- | 1 h 52 min |

**Four drones: MET**, but the team covered the town less well than the rule: 200 visits against 323, the longest
wait 384 s against 320, half the distance flown. When a teammate's route blocked its own, the model held, and said
so: 285 of its 492 texts are a hold ("Drone3 holding at P05 due to Drone1's route to P01"). It flew mostly at 8 m/s.
At take-off, with four drones 4 m apart, it twice asked for a 40 s hold (the tool allows 1 to 30) and once chose the
place a teammate was already flying to; the rule flew those three.

**Two drones: NOT MET -- a fault of the system, found by the model's flight.** At 1,557 s Drone1 was at P12, far
from home, with 23.3 %. The model chose P13; the guardian refused it (battery). Asked again, the model chose
`return_home` -- the right choice -- and the TEAM CHECK refused it: Drone2 (23.6 %) was going home too, to a pad 4 m
from Drone1's, and the 10 m rule kept Drone1 off its way home. The model then held 30 s, "to avoid collision with
Drone2". From then on the GUARDIAN took over at each 10 s tick (battery: short of home, not heading there); its own
way home was a straight line at its 12 m layer, which the static map refused (2 m from a 13.9 m obstacle near
(179, -45); replayed afterwards: the navigator's route home from the same point was clear), so it held instead --
113 times, 1,140 s, the model never asked again -- until the battery was empty. Neither path had been reached
before: in F2 and F4 the model always chose home itself, and nothing ever refused it.

What the model said: 656 texts, every one to the whole team, none to one drone; announcements of where it was going
or why it held. No drone proposed dividing the places. With two drones it chose 5 m/s almost always (75 of 76 legs);
with four, mostly 8. No prompt was cut: the server logged `truncated = 0` for every ask; the largest single ask was
5,924 tokens (the 11,000-token "choices" are corrected ones, two asks).

**The two faults, fixed (2026-11-16):**

- **A drone going home has right of way** (`agentic_nav/team.py`, outside the freeze): along its way home a teammate
  is kept 3.5 m off, not 10 (`HOME_CLEAR_M`); where a teammate is now stays 3.5 m, and the guardian's 2 m check is
  behind it. And a teammate whose announced route goes home is taken to LAND there, at 1 m/s, and then to be out of
  the air -- it had been taken to hover over its pad for ever, across the other's way home. The team prompt says so.
  Three new tests.
- **The guardian's fallback way home follows the map** (`agentic_uav/safety/guardian.py`, **freeze v11**): with the
  static map, its RETURN_HOME is the map's own clear route; only where the map finds none is it the straight line
  (and so a hold, as before). The test that held a fallback through a building now goes round it.

**The rule teams again, on the fixed code** (`results/nav-team-mock-*-v11-2.*`, `-v11-4.*`): 2 drones MET, 151
visits, longest wait 363 s (S1: 155, 358); 4 drones MET, 319 visits, longest wait 315 s (S1: 323, 320); lowest
battery 24.9 %; no guardian refusals, no failed flights. The rule never reached either fault, so its flights change
only in small ways: it is still the baseline.

**The model teams again, on the fixed code `ff4f849`** (Vega jobs 80796 and 80797;
`results/nav-team-mock-20261116-100600-s2-2-v11.*`, `-103210-s2-4-v11.*`, each with job printout and server log):

| 30 min, mock, model | 2 drones, before | **2 drones, fixed** | 4 drones, before | **4 drones, fixed** |
|---|---|---|---|---|
| Verdict | NOT MET | **MET** | MET | **NOT MET** |
| Visits by the team | 136 | 134 | 200 | 84 |
| Longest any place went without a visit s | 370 | 327 | 384 | 1,311 |
| Each drone flew km | 7.5, 8.8 | 7.9, 7.9 | 5.7 to 6.0 | 2.4 to 3.6 |
| Lowest battery % (reserve 20) | 0.0 | 20.1 | 20.1 | 19.3 |
| Guardian's fallbacks | 113 holds | none | none | 1 flight home, 1 landing |
| Asks; median s | 186; 9.9 | 145; 10.0 | 785; 10.1 | 875; 7.9 |

- **Two drones: MET.** Both home, both above the reserve; 142 texts, all to the team.
- **Four drones: NOT MET, by the model's choices; the fixes did what they were for.** From 900 s to the end of the
  patrol not one of the four flew: all four hovered in the east of the town, each at a place another wanted --
  Drone1 at P13 wanting P09, Drone3 at P09 wanting P13, Drone2 at P10 wanting P12, Drone4 at P12 wanting P13 --
  and each, refused, held and asked for the same place again (390 holds). P01, P02, P05 and P07 were free, and went
  unvisited for up to 1,311 s; no drone chose one, and none moved out of the way, which the prompt offers. Then,
  with the patrol over (its context said `patrol_time_left_s: 0`), Drone2 went on patrolling for some 480 s,
  telling itself "the patrol has 674 seconds left"; the guardian's new way home flew it home at 2,211 s (the first
  time that path was used), and the model's next choices took it on to land at 19.3 %, 0.7 under the reserve.
- **The same model, one sentence of prompt apart** (the right of way), flew a MET four-drone team the night before
  and this one now: temperature 0 fixes each answer, not where a team of answers leads. One run of each is no
  measure of the model; repeats are.

The rule's make-way climb is not given to the model: the model is given the structure and the facts and its choices
are recorded (the track's standing direction).

**Repeated: the model teams are deterministic** (Vega jobs 80886 and 80887, the same code `ff4f849`, seed 0,
temperature 0; `results/nav-team-mock-20261116-144645-s2-2-r1.*` and `-151516-s2-4-r1.*`, the raw records gzipped).
Both repeats came out the same as the morning's runs choice for choice -- 72 and 72 choices with two drones, 115,
180, 83 and 106 with four, not one different -- with the same visits, distances, batteries and token counts
(791,187 and 4,847,791). The threads' timing on the mock never changes a prompt enough to change an answer. So the
four-drone MET of the night before and NOT MET of this morning are the one sentence of prompt between them, not
chance; and repeats at one seed measure nothing. The four further repeats queued were cancelled.

**Other seeds would not help either**: at temperature 0 the model takes its likeliest word every time, so its
sampling seed changes nothing (`--seed` was added to `scripts/nav_team.py`, and is kept for a run at a temperature
above 0, which the pinned protocol does not allow). What varies instead is THE START (`--start-seed N`, `START=N` in
`docs/vega/nav_team.pbs`): the agents begin in a seeded order, each a seeded 0 to 5 s later, as a team does not wake
as one; the model stays as pinned. Without it a run starts as every run before. The rule's two-drone team at start
seed 1 flew its own run (159 visits, longest wait 357 s; MET).

**The model's two-drone team at start seed 1: NOT MET, and a fault of ours in what it was shown** (Vega job 80983,
`1410c19`; `results/nav-team-mock-20261116-192313-s2-2-start1.*`). A different run from the first choice: 162
visits, longest wait 314 s, better than the default start's; but both drones dipped to 19.9 % (0.1 under the reserve)
on their last way home before charging, and Drone2 patrolled on for 800 s after the patrol was over. Its context
held TWO clocks named alike: `patrol.patrol_time_left_s: 58` and `mission.time_left_s: 958` -- the latter the
countdown to the mission's deadline, 2,700 s, the latest the drones may still fly. The model quoted the second:
"the patrol has 958 seconds left" (the four-drone team's "674 seconds left" that morning was the same). The model
did not invent a number; it was handed two with one name.

**Fixed (2026-11-16, `agentic_nav/nav_policy.py`, outside the freeze)**: in a patrol the deadline is now
`mission.must_be_landed_within_s`, the patrol clock stays `patrol.patrol_time_left_s`, `patrol.patrol_over: true`
is shown once it is up, and the prompt says which is which. The same facts, named for what they are. A visit
mission, with one clock, keeps `time_left_s`. The other five start-seed runs were stopped before they told anything
more (job 80984, four drones at seed 1, cut off about 40 minutes in; its partial record is not kept).

### S2 measured: eight model-team runs on clear clocks, four starts per team size (2026-11-16/17)

Code `9441f33`, the pinned model at temperature 0, the 30-minute team patrol at 8 m/s; start seed 0 (roster order,
0.1 s apart) and 1 to 3 (a seeded order, each 0 to 5 s later). Vega jobs 80997 to 81004, two at a time. Records
`results/nav-team-mock-*-s2-{2,4}-clock-start{0,1,2,3}.*` (raw records gzipped), each with its job printout and
server log.

| 2 drones | start 0 | start 1 | start 2 | start 3 |
|---|---|---|---|---|
| Verdict | NOT MET | **MET** | NOT MET | NOT MET |
| Why | 19.9 % (0.1 under) | -- | both ended 140 s early | 19.9 % (0.1 under) |
| Visits by the team | 132 | 118 | 125 | 138 |
| Longest wait s | 331 | 361 | 286 | 316 |
| Lowest battery % | 19.9 | 20.8 | 20.5 | 20.0 |
| Holds | 2 | 16 | 20 | 3 |

| 4 drones | start 0 | start 1 | start 2 | start 3 |
|---|---|---|---|---|
| Verdict | **MET** | NOT MET | **MET** | **MET** |
| Why | -- | gridlocked; Drone1 ended 8 s early | -- | -- |
| Visits by the team | 111 | **19** | 118 | 124 |
| Longest wait s | 568 | **1,702** | 706 | 971 |
| Lowest battery % | 29.9 | 40.4 | 26.4 | 25.6 |
| Holds | 394 | 663 | 291 | 423 |
| All four parked on the east places | 36 % of the patrol | **88 %** | 22 % | 17 % |
| Refused, then asked for the same place again / another | 306 / 44 | 635 / 19 | 205 / 31 | 295 / 65 |

The rule on the same code, for comparison: 2 drones MET, 151 visits, longest wait 363 s; 4 drones MET, 319 visits,
315 s.

What the eight say:

- **The clocks hold.** In none of the eight did a drone patrol past time-up; with the patrol over, each went home or
  finished within seconds ("Patrol time is up, heading home to land and report").
- **Two drones cover the town steadily** -- 118 to 138 visits, longest waits 286 to 361 s, close to the rule's -- and
  miss on margins. Twice the miss is 0.1 % of battery, the same way each time: the model patrols until the guardian
  refuses a place ("22.6 % left, about 3.4 % to fly this and home: under the 20 % reserve"), goes straight home, and
  the landing, which the guardian's check does not count, takes it to 19.9 %. That is the guardian landing margin
  left open since F4, not the model. Once (start 2) both drones, home and low with about 140 s of patrol left,
  chose `finish_mission` instead of charging and waiting out the time -- the model's own choice.
- **Four drones fall into one trap, and do not always climb out.** In all four starts the drones drifted east and
  sat one on each of P09, P10, P12 and P13, each wanting a place another held (for 17 to 88 % of the patrol). Two
  habits make it: refused, the model asks for THE SAME place again 85 to 97 % of the time, and holds; and each waits
  for a teammate who is waiting for it. It breaks only when one drone happens to choose a free place in the west --
  within one to three minutes at starts 0, 2 and 3; never, for 25 minutes, at start 1 (19 visits in the whole
  patrol). There, for the first time, a drone spoke to one teammate directly, 169 times: Drone2 to Drone3, "Drone2
  waiting for Drone3 to move from P13" -- while Drone3, at P13, waited for Drone2 to leave P09. Neither offered to
  move. Even when it breaks, the four cover the town worse than two do (111 to 124 visits, waits up to 971 s).
- The same trap formed in the very first four-drone run, the MET one of 2026-11-15 (8 % of its patrol, from 950 s),
  and broke within a minute. What changed between MET and gridlock was when the drones fell in and whether one
  happened to step out, not the model's way of choosing.

So, of the S2 question -- can the model, given the structure and the facts, run a team: two drones, nearly; four,
3 of 4 on the verdict and poorly on the patrol, and once not at all. The rule's two answers to a blocked place (go
where no teammate is going; climb out of the way after three blocked holds) are in the model's prompt as options; it
rarely takes them. One model, temperature 0, four starts per size on the mock; THE MOCK IS NOT EVIDENCE of what
several drones do in CarlaAir.

Open, for the user's decision: the guardian's landing margin (frozen; would turn both 0.1 % misses into METs);
whether to show the model which places no teammate is at or heading to (structure, not a choice made for it); and
whether a Command node that issues objectives only (S2b) breaks a gridlock -- before S3 flies a team in CarlaAir.

### The guardian counts the landing (freeze v12, 2026-11-17)

The guardian's battery checks -- "home on what is left" for every flight it approves, and its own "short of home"
for the drone already flying -- counted the flight home and not the landing. Measured: the 46 flights home the model
made in S2 cost 0.09 % more than that estimate at the median, 0.28 % at worst; live landings in F4 took 4.5 to
9.9 s (seven of them), the mock's 5 s. A drone the check let go to the very edge therefore landed just under its
reserve: the two 0.1 % misses of S2, and a part of F4's 18.6 %.

`agentic_uav/safety/guardian.py`: `LANDING_S = 10.0`, counted in both checks (at 0.03 %/s in the air, 0.3 %);
`agents/validation.battery_problems` takes it as `landing_s`, 0 for every other caller, so a drone's own validator
and every earlier phase's words are as they were; the guardian's refusal now reads "... to fly this and home, and
land: under the 20 % reserve". Replayed: the leg that led to start 3's miss (Drone1 to P05 at 23.3 %) was approved
before and is refused now; start 0's (Drone2 to P10 at 23.5 %) sat on the old check's edge, within the record's 0.1 %
rounding, and is refused now by 0.3 %. The rule teams, which keep about 25 %, fly exactly as before on v12 (2 drones
151 visits, 4 drones 319, both MET; `results/nav-team-mock-*-v12-{2,4}.*`). Two new guardian tests; suite green.
The model's own figures (each route's battery cost in its view) do not include the landing; the guardian's line now
sits 0.3 % inside them.

### The places a teammate holds, laid out for the model (2026-11-17)

S2's gridlock had all its facts in plain sight: the "team" part of each drone's view says where each teammate is
and where it is flying, and the prompt says "a place a teammate is flying to, or is at, is being looked after". The
model did not join the two; four drones each kept asking for a place another held, while four others stood free.
Now each place in "patrol" names the teammate at it or flying to it (`teammate_at_or_going`, or null), and
"patrol" lists the places none is (`no_teammate_at_or_going`, in the mission's order, not ranked); the prompt says
so. The same facts, read off the team; nothing is chosen for the model, nothing refused that was not before
(`agentic_nav/nav_policy.py`, outside the freeze; one new test). One change at a time: the landing is NOT added to
the battery costs the model sees. 
**Flown (2026-11-17, code `3fd45dc` -- freeze v12 and the laid-out places; Vega jobs 81207 to 81214; records
`results/nav-team-mock-*-s2-{2,4}-free-start{0,1,2,3}.*`).** Each against the clear-clock run at the same start:

| 4 drones | start 0 | start 1 | start 2 | start 3 |
|---|---|---|---|---|
| Verdict, before -> now | MET -> NOT MET | NOT MET -> **MET** | MET -> **MET** | MET -> NOT MET |
| Visits by the team | 111 -> **220** | 19 -> **221** | 118 -> **232** | 124 -> **217** |
| Longest wait s | 568 -> **212** | 1,702 -> **188** | 706 -> **217** | 971 -> **195** |
| All four locked in the east | 36 % -> **0** | 88 % -> **0** | 22 % -> **0** | 17 % -> **0** |
| Holds | 394 -> 97 | 663 -> 109 | 291 -> 110 | 423 -> 101 |
| Why not MET now | 3 drones ended 54-80 s early; one at 19.9 % | -- | -- | 2 drones ended 56-74 s early |

| 2 drones | start 0 | start 1 | start 2 | start 3 |
|---|---|---|---|---|
| Verdict, before -> now | NOT MET -> **MET** | MET -> NOT MET | NOT MET -> **MET** | NOT MET -> **MET** |
| Visits / longest wait s | 120 / 387 | 129 / 350 | 128 / 343 | 132 / 405 |
| Lowest battery % | 19.9 -> 21.1 | 20.8 -> 20.4 | 20.5 -> 20.4 | 20.0 -> 21.1 |
| Why not MET now | -- | Drone2 ended 88 s early, at 81.6 % | -- | -- |

- **The trap is gone.** In none of the four four-drone runs did the four lock up; their first choice was a place no
  teammate held about nine times in ten. The team's visits doubled, and its longest wait (188 to 217 s) is now
  shorter than the rule's (315 s), on fewer visits than the rule's 319.
- **The landing margin holds.** No drone of the two-drone team went under its reserve (lowest 20.4 to 21.1 %).
- **What is left is the model's: finishing early.** 3 of the 8 missed because drones chose `finish_mission` 54 to 88 s
  before the patrol's end ("The patrol time is almost up..."), with `patrol_time_left_s` 54 to 88 in their view and
  `patrol_over` absent -- once with 81.6 % battery. The one battery dip (19.9 %, four drones at start 0) was a drone
  that kept choosing places at 20 % until the guardian flew it home and landed it.

Model 5 of 8 MET (2 drones 3 of 4, 4 drones 2 of 4), against 4 of 8 on clear clocks alone. One model, temperature 0,
four starts per size, on the mock.

**The finish, said plainly (2026-11-17).** The patrol prompt now adds to "when the patrol's time is up ... finish_mission":
"finish_mission only once `patrol_over` is true: until then there is patrol time left to use -- patrol, charge, or
hold -- however little it is." A rule the model is told; `finish_mission` is still offered, and the choice still its
own (the user's call, over hiding the tool until the patrol is over). `agentic_nav/nav_policy.py`; the single-drone
patrol prompt says it too.

**Flown (2026-11-17/18, code `d51a4a9`, Vega jobs 81436 to 81443; `results/nav-team-mock-*-s2-{2,4}-finish-start*.*`):**

| | start 0 | start 1 | start 2 | start 3 |
|---|---|---|---|---|
| 2 drones, before -> now | MET -> **MET** | NOT MET -> **MET** | MET -> **MET** | MET -> **MET** |
| 2 drones visits / longest s | 134 / 356 | 129 / 360 | 123 / 499 | 124 / 435 |
| 4 drones, before -> now | NOT MET -> NOT MET | MET -> NOT MET | MET -> NOT MET | NOT MET -> **MET** |
| 4 drones visits / longest s | 216 / 206 | 222 / 196 | 216 / 174 | 241 / 179 |
| 4 drones: why not MET | Drone1 at 19.6 %, and ended 80 s early | Drone4 ended 95 s early | Drone1 56 s, Drone4 4 s early | -- |

- **Two drones: 4 of 4 MET**, every drone to the end, lowest battery 20.2 to 21.6 %.
- **Four drones: 1 of 4**, but the early finishes fell from five drones to four, and each now has one story: late in
  the patrol, low, the drone chose one more place, the guardian refused it, it went home -- and, landed with 4 to 95 s
  of patrol left, it chose `finish_mission` instead of charging or holding ("The patrol time is almost up and the
  battery is low"), with `patrol_over` not yet in its view and the prompt saying to wait for it. The one battery miss
  (19.6 %) was a drone that, home-bound by the guardian's fallback, chose yet another place at 19.7 % before it was
  landed. The four-drone coverage holds (216 to 241 visits, longest waits 174 to 206 s, no lock).

Model 5 of 8 MET again, now 4 of 4 with two drones. One model, temperature 0, four starts per size, on the mock.

## The swarm, stage S2b: Command gives the team its orders (2026-11-18)

The vision: give the team ONE mission and let it decide, plan, coordinate and execute. S2b adds the one who gives
it: COMMAND, which states objectives -- at the start and during the mission -- and never says which drone does what.

- **Orders in the mission file** (`[[orders]]` in `agentic_nav/nav_mission.py`): each at its time from the team's
  start, in words; it may also carry facts the system then holds the team to -- a new watch list (`targets`) or a
  new end of the patrol (`patrol_s`). `about` names the places an order is about, for the record's measure only.
  Nothing in an order can name a drone.
- **On the radio** (`agentic_nav/team.py`): each drone hears an order when its time has come, once (when, per drone,
  is recorded); its book then keeps the mission as the order has it -- the places, the patrol clock
  (`nav_core.py`). A drone may report to Command (`say` to "command"): recorded, sent on to nobody.
- **What the model is told** (`nav_policy.py`): an "orders" section, from Command, with each order's age and any
  watch list or new end; and a prompt that says Command gives objectives, never who does what, and that the team
  agrees how to carry each out. Only a mission WITH orders gets this prompt: every mission without them is asked
  exactly as before (tested).
- **Judged by the orders** (`nav_team_flight.py`): on the last watch list, each place from when it was added, and to
  the last end of the patrol. And measured, per order: for the places it is about, the longest wait before it and
  after it; for a place added, how soon it was first visited; for a new end, when each drone ended.

The test mission, `missions/team_patrol_30min_orders.toml`: the 30-minute team patrol, and three orders -- at 600 s
"P01 and P02 have priority from now on: visit each of them at least every three minutes" (words only); at 1,000 s,
P04 added to the watch; at 1,400 s, the patrol to end at 1,650 s instead of 1,800 ("come home, land and report by
then"). 7 new tests.

**The rule on it** (`results/nav-team-mock-20261118-165703-s2b-rule-{2,4}.*`; it reads no words, and follows the
facts): 2 drones MET, 142 visits; 4 drones MET, 291 visits. The priority: longest wait at P01 and P02 after it
296 to 314 s, where 180 s was asked -- the rule cannot read it. P04: first visited 26 to 42 s after it was added.
The earlier end: patrolled to 1,650 s, then home, so landed at 1,672 to 1,719 s -- after the time the order's words
asked; the verdict holds the team to the patrol's end, and the measure shows when each landed. NEXT: the model, on
Vega, at start seeds 0 to 3, two and four drones.

## S2b flown: the model under Command's orders, and an order that contradicted itself (2026-11-19)

Vega jobs 81828-81835, code `2a6d6e8`, clean; the orders mission at start seeds 0 to 3, two and four drones
(`results/nav-team-mock-2026111{8,9}-*-s2b-{2,4}-start{0..3}.*`, each with its job printout and server log).

**All eight NOT MET, and for one reason: our third order contradicted itself.** Its fact, `patrol_s = 1650`, holds the
team to patrolling *until* 1,650 s; its words said "come home, land and report *by then*". The model did what the
words said, and every verdict reads "ended after N s of a 1,650 s patrol". The rule, which reads no words, patrolled
to 1,650 s and landed after it -- so it passed. The verdicts stand as recorded; what they measure is the mission's
contradiction, not the model. (The gap was seen in the rule baseline above, "landed after the time the order's words
asked", and not followed up.)

| Order | 2 drones (4 runs) | 4 drones (4 runs) | rule |
|---|---|---|---|
| Earlier end, 1,650 s: drones finished at | 1,542-1,583 s -- **every drone landed before 1,650 s**, as the words asked | 1,602-1,742 s: some before, some after, in every run | patrolled to 1,650, landed 1,672-1,719 |
| P04 added at 1,000 s: first visited | 25-40 s after | 16-27 s after | 26-42 s |
| P01 and P02 every 3 min (180 s): longest wait after the order | **within 180 s in 2 of 4** (start1 167/178 s; start3 108/158 s); others 190-252 s | 0 of 4: 145-289 s, and P02 waited 563-569 s in two runs | 296-314 s |
| Reports to Command | every run (in one, one drone of two) | every run (one drone reported twice) | -- |

- **Two drones carried out all three orders in words**: the priority held in two runs and nearly in the other two
  (before the order their longest waits were 136-269 s), P04 at once, landed by the new end, reported.
- **Four drones** took P04 at once but lost the priority, and did not agree when to come home: within one run drones
  ended up to 140 s apart. They would fail the earlier end on either reading of the order.
- Asks: 193-273 (two drones) and 573-594 (four), median about 10.1 s.

**The fix** (2026-11-19): the order's words now say what its fact does -- "The patrol now ends at 1,650 s instead of
1,800 s: keep patrolling until then, then come home, land and report." Nothing else changed: the times, the judge, the
prompt. NEXT: the same eight runs again on the corrected mission.

## S2b again, the order's words fixed: still NOT MET -- the model finishes before the patrol is over (2026-11-19)

Vega jobs 82137-82144 on gpu02, code `4afe950`, clean; the same eight runs, the third order now "...keep patrolling
until then, then come home, land and report" (`results/nav-team-mock-20261119-*-s2b-fix-{2,4}-start{0..3}.*`). A
first submission (82129-82136) landed on gpu01, whose GPU 2 answers "Unknown Error" again and on which Ollama found
no CUDA at all: every job stopped in seconds on the server's CPU check, nothing flown; resubmitted pinned to gpu02.

Up to 1,400 s each run is the first set's, choice for choice (same starts, temperature 0): only the order's words
differ. **All eight NOT MET again**, now for a different reason, the model's own:

| | first set (old words) | **fixed words** |
|---|---|---|
| 2 drones: drones ended | 1,542-1,583 s, all before 1,650 | **1,584-1,896 s**; 1 or 2 drones a run before 1,650 |
| 4 drones: drones ended | 1,602-1,742 s | 1,582-1,738 s; 1 to 4 drones a run before 1,650 (all four in two runs) |
| P01 and P02 within 180 s after the order | 2 drones 2 of 4, 4 drones 0 of 4 | the same: 2 of 4 (start1 107/140 s, start3 118/100 s), 0 of 4 (P02 563-569 s in two) |
| P04 first visited | 16-40 s | 16-40 s |
| Lowest battery | -- | 25.0-34.2 %, never under the 20 % reserve |
| Reports to Command | every run | every run |

**Why, from the decisions:** in every run at least one drone heads home between about 1,500 and 1,600 s -- saying
`LOW_BATTERY` with 30-35 % left, or `TIMEUP` with some 90 s of patrol left -- and once landed chooses `finish_mission`
("PATROL_OVER: the patrol is complete") while its view does not say `patrol_over`. The prompt's rule, "finish_mission
only once patrol_over is true", is in the Command prompt word for word (checked), and the view's patrol clock runs to
the ordered 1,650 s (`core.patrol_left()` on the ordered mission; checked). So the information and the rule were
there: the model chose to wrap up early. It is the four-drone teams' early finish of the finish-rule runs above;
shortening the patrol by order brings it out in both team sizes. The words now hold drones out longer -- some to 1,896 s
-- but not every drone to the end.

Also seen: the view's `mission.text` still says "for thirty minutes", the mission as first written; only the orders
section carries the new end. Not what made these drones finish early (they finished early, not late), but the model
is shown two ends. NEXT, the user's to choose: record this as the model's limit, or give it more structure (e.g. offer
`finish_mission` only once the patrol is over; show the mission text as ordered).

## S2b with the patrol's end kept by the tools: all eight MET (2026-11-19)

The user's principle: a mission's words are its objective -- "patrol for four hours" means four hours. Code `293242b`:
on its pad with patrol time left a drone is offered `charge` or `take_off`, and `finish_mission` only once
`patrol_over` (or once the patrol was ended early); every other choice stays the model's. With Command's orders the
view also shows `mission_in_force` (the watch list and patrol end as ordered) beside the words first given. 5 tests
(`tests/test_nav_finish.py`; they fail on the old code); suite 1,618 OK.

Flown on gpu02 (`results/nav-team-mock-20261119-*-s2b-end-{2,4}-start{0..3}.*`): two single-flight jobs (82333, 82334)
and three of the new paired jobs (`docs/vega/nav_team_pair.pbs`: two flights a job, each on its own card and server;
82356-82358), which brought the set in about an hour sooner (done 23:55 against about 01:00). A first single job for 4 drones start 1 (82335) was
cancelled 17 s into its flight when the set was regrouped; it is not a record (its stub progress file is not kept).

**All eight MET**, where each earlier set had none:

| | old words | fixed words | **end kept by the tools** |
|---|---|---|---|
| MET, 2 drones / 4 drones | 0 / 0 | 0 / 0 | **4 / 4** |
| Drones ended (landed, patrol over) | 1,542-1,742 s | 1,582-1,896 s | **1,650-1,950 s: none before 1,650** |
| Visits, 2 drones / 4 drones | 78-110 / 160-177 | 81-111 / 161-172 | 82-103 / 151-180 |
| P01 and P02 within 180 s after the priority order | 2 of 4 / 0 of 4 | 2 of 4 / 0 of 4 | 2 of 4 (start1 103/150, start2 140/154) / 0 of 4 |
| P04 first visited | 16-40 s | 16-40 s | 21-66 s |
| Lowest battery | -- | 25.0-34.2 % | 25.6-31.6 % |
| Reports to Command | every run | every run | every run, every drone |

- **What the drones did instead of finishing early:** the model never even asked to finish before `patrol_over`
  (0 refusals in eight runs: it chose from "tools_now"). A drone home in the patrol's last five minutes charged on its
  pad until the end (18 such choices) or took off again (2). Coverage did not suffer: visits as before.
- **The priority is unchanged:** two drones held "every three minutes" in two runs of four, as in both earlier sets;
  four drones never did. The model hears the priority but a four-drone team does not organise around it.
- The view's change (`mission_in_force`) is present from the first ask on a mission with orders, so these runs are not
  the earlier sets choice for choice before 1,400 s.

## S2b with Command's priority as a fact: seven of eight MET, and better coverage (2026-11-20)

The words are the objective, so the order now carries the measurable part of "visit P01 and P02 at least every
three minutes": `revisit_s = 180` with its places (code `58b0fb9`). Each priority place's row shows
`priority_every_s` and `priority_due_in_s` once the order is heard; the prompt says keeping it is the whole team's;
the verdict holds the team to it from the order to the patrol's end (1 s grace). 6 tests; suite 1,624 OK.

Flown on gpu02 as four paired jobs (82382-82385), starts 0-3, two and four drones
(`results/nav-team-mock-20261120-*-s2b-prio-{2,4}-start{0..3}.*`). The rule, which reads no priorities, on the same
mission (`...-s2b-prio-rule-{2,4}.*`): NOT MET, P01 and P02 waiting 297-314 s.

| | end kept (19 Nov), the priority in words | **the priority as a fact** | rule |
|---|---|---|---|
| Verdict (would be, for 19 Nov), 2 / 4 drones | 2 / 0 of 4 | **4 / 3 of 4** | NOT MET / NOT MET |
| Longest wait at P01, P02 after the order | 103-300 s | **73-185 s** (2 drones 73-156, 4 drones 73-185) | 297-314 s |
| Visits by the team, 2 / 4 drones | 82-103 / 151-180 | **110-131 / 208-229** | 142 / 291 |
| P04 first visited | 21-66 s | 16-138 s | -- |
| Lowest battery | 25.6-31.6 % | 21.2-27.8 % | -- |
| Asks, 2 / 4 drones | 207-288 / 490-560 | 176-201 / 449-474 | -- |

- **Seven of eight MET.** The one not: four drones, start 1, where P02 once waited 184 s, four over its 180 (P01: 101).
  Two drones kept both places within 156 s in every run; four drones within 175 s in three runs.
- **The whole patrol got better, not only P01 and P02:** a third more visits by the team (two drones 110-131 against
  82-103; four 208-229 against 151-180), in fewer asks. A due time per place gave the team a shared clock; less was
  said about P01 and P02 (61-94 messages naming them a run, against 81-146), more was flown.
- Batteries ran lower (lowest 21.2 %), never under the 20 % reserve.
- P04 was once slower to be visited (138 s, two drones start 1), with the priority places taking the team's time.
- Each run's view has the priority only from the order on; before it, the runs are as the 19 November set's (not
  choice for choice: the earlier set had no priority rows at all, so the prompt differs from the start).

## The four-hour team patrol: one of four MET, every miss a battery margin under 1 % (2026-11-20)

`team_patrol_4h`: two and four drones patrol eight places for four hours, charging on their own pads (code
`58b0fb9`). Flown on Vega: 82464 (2 drones, start 0) and 82465 (2 drones, start 1) on gpu01, single jobs; 82459 (4
drones, starts 0 and 1) on gpu02, a paired job (`results/nav-team-mock-20261120-*-team4h-{2,4}-start{0,1}.*`). The rule
on the same mission, on the laptop's mock (`...-team4h-rule-{2,4}.*`).

| | 2 drones, start 0 | 2 drones, start 1 | 4 drones, start 0 | 4 drones, start 1 | rule, 2 / 4 drones |
|---|---|---|---|---|---|
| Verdict | **MET** | NOT MET: Drone2 19.9 % | NOT MET: Drone1 19.8 %, Drone3 19.9 % | NOT MET: Drone2 19.9 %, Drone3 19.1 % | MET / MET |
| Visits by the team | 926 | 961 | 1,662 | 1,587 | 1,260 / 2,505 |
| Longest any place waited | 656 s | 789 s | 573 s | 520 s | 365 / 329 s |
| Lowest battery, any drone | 20.1 % | 19.9 % | 19.8 % | 19.1 % | 24.9 / 24.5 % |
| Charges per drone | 8 | 8 | 8-9 | 8 | 11 |
| Flown per drone | 56-57 km | 57 km | 49-61 km | 49-51 km | 97-98 km |
| Speed chosen | 5 m/s | 5 m/s | 5 m/s (one drone 8 m/s 301 times) | 5 m/s | 8 m/s (fixed) |
| Holds, of all choices | 11 % | 8 % | 29 % | 28 % | -- |
| Asks; wall time | 1,221; 3.4 h | 1,201; 3.4 h | 3,189; 8.3 h | 2,955; 7.9 h | --; 0.4 / 0.8 h |

- **Every miss is the same, and it is the guardian's:** a hold was never checked against the battery. HOLD_POSITION
  is waived from the HOME ON WHAT IS LEFT rule (`validation.BATTERY_WAIVED`), and a command the guardian clears goes
  ahead even when the drone is already short of home. In all five drones that went under, the model chose 10 s holds
  (to let a teammate pass) far from home with the battery near the edge -- Drone3 (four drones, start 1) three in a
  row, 353 m out -- the guardian approved each, and the way home that followed (the model's own, or the guardian's
  fallback) landed 0.1-0.9 % under the reserve.
- **Fixed after the set (freeze v13):** the guardian refuses a hold in the air away from home when the hold's own
  drain, the way home and the landing would leave it under the reserve, with the reason; a drone that keeps asking
  is sent home (`Guardian._hold_battery`; `tests/test_guardian_hold.py`, 6 tests, 4 fail on v12; suite 1,630 OK).
  Re-flown on 2026-11-21: the next section.
- **The model patrols to the edge of the reserve.** Lowest batteries 19.1-20.7 % in every model drone against the
  rule's 24.5-25 %: the model keeps patrolling until the guardian refuses its next place, then goes home.
- **It covers less than the rule:** about three-quarters of the visits with two drones and two-thirds with four;
  places waited 1.6-2.2 times as long. It chose 5 m/s almost always (the rule flies 8), and flew half the distance.
- **Four drones hold much more:** 28-29 % of choices against 8-11 % with two, mostly to let a teammate pass --
  the crowding the 30-minute sets showed, now over 4 hours.
- **Over 2,000-3,000 asks a run the choices did not drift:** every drone patrolled, charged eight times and came home
  at the end; no run failed a flight to the end, and no two drones came nearer than 3.8 m.

## The four-hour patrol re-flown on v13: three of four MET, every drone above the reserve (2026-11-21)

The same `team_patrol_4h` on code `e67d3cd` (freeze v13, the hold counted in the battery check). Flown on Vega as two
paired jobs: 82669 (2 drones, starts 0 and 1, gpu01, 22:59-02:26) and 82670 (4 drones, starts 0 and 1, gpu02,
04:19-12:45) (`results/nav-team-mock-*-team4h-v13-{2,4}-start{0,1}.*`, printouts `nav-pair-team4h-v13-*-job*.txt`).
In brackets, the same run on v12 (the section above).

| | 2 drones, start 0 | 2 drones, start 1 | 4 drones, start 0 | 4 drones, start 1 |
|---|---|---|---|---|
| Verdict | **MET** (MET) | **MET** (NOT MET) | **MET** (NOT MET) | NOT MET: Drone2 and Drone3 1.8 m apart (NOT MET) |
| Lowest battery, any drone | 20.08 % (20.1) | 20.23 % (19.9) | 20.09 % (19.8) | 20.05 % (19.1) |
| Visits by the team | 929 (926) | 952 (961) | 1,821 (1,662) | 1,627 (1,587) |
| Longest any place waited | 668 s (656) | 789 s (789) | 292 s (573) | 545 s (520) |
| Charges per drone | 8 | 8 | 8-9 | 8-9 |
| Flown per drone | 55-56 km | 57-58 km | 50-73 km | 52-54 km |
| Speed chosen | 5 m/s | 5 m/s | 5 m/s; 8 m/s 553 times | 5 m/s |
| Holds, of the model's choices | 11 % | 8 % | 24 % | 25 % |
| Holds the guardian refused / then sent home | 0 / 0 | 2 / 1 | 2 / 0 | 7 / 3 |
| Asks; wall time | 1,236; 3.4 h | 1,197; 3.3 h | 3,127; 8.4 h | 2,815; 7.6 h |

- **The battery fix holds:** all twelve drones ended above the 20 % reserve (lowest 20.05 %). Every refusal of a
  hold names its cost, e.g. "22.4 % left, about 3.0 % to hold 30 s here, fly home and land: under the 20 %
  reserve"; a drone that asked again was sent home. Coverage did not suffer; four drones, start 0 covered
  more than on v12, with the longest wait halved.
- **The margins are still thin:** the model still patrols until the guardian refuses its next place (each drone
  was refused 3-7 flights for battery), so the lowest batteries sit 0.05-0.4 % above the reserve. The rule keeps
  4.5-5 %.
- **The one miss is new: two drones 1.74 m apart over the pads** (four drones, start 1, 3,706.5 s). At 3,670 s
  Drone2, low on battery, asked twice to hold to let a teammate pass; the guardian refused and sent it home by
  the map's route. Drone3, also low, was already flying home on a route the team's check (`TeamLink.conflict`)
  had cleared at 3,636 s, when Drone2 was far away. Drone2's last leg came in low across Drone3's pad, at (8, 0),
  as Drone3 came down onto it. Closest otherwise in any four-hour run: 3.84 m, the pads at take-off.
- **Cause: the guardian's own route home skipped the team's traffic check.** A route the model chooses goes through
  `TeamLink.conflict`, which flies both drones forward along their announced routes half a second at a time, and is
  then announced on the team board. The guardian's fallback route (`_way_home`, checked in `_checked` against the
  zones, the fence, the keep-outs and the map) did neither: never checked against where a teammate is going -- the
  guardian knows only where it was last heard -- and never announced, so the board showed Drone2 with no route.
  Replayed on the record, the team's check refuses that route: "within 2 m of Drone3 (going home) 36 s from now",
  the near-miss to the second. Not new in v13 (fallback routes home existed before); v13 adds one more way to be
  sent home.
- **Fixed after the set (freeze v14):** the guardian takes an optional TRAFFIC check (`Guardian(traffic=...)`, off
  unless given, like the keep-outs and the map). Every fallback of its own that moves is asked about; one it refuses
  is a hold, with the reason, until the way is clear. The team flight wires it to the team's own check
  (`NavCore.traffic` -> `TeamLink.conflict`), and a route that passes is announced on the board like a chosen one, so
  the teammates plan round it. `tests/test_traffic_fallback.py`: 8 tests, including the replay; all fail on v13.
  Re-flown on 2026-11-22: the next section.

## The four-drone pair re-flown on v14: no near-miss, start 1 under the reserve by 0.2 % (2026-11-22)

The four-drone pair of `team_patrol_4h` on code `9cf5242` (freeze v14, the guardian's own routes asked about
the team's). Flown on Vega as job 82928 (gpu02, 2026-11-21 16:09 to 2026-11-22 00:23)
(`results/nav-team-mock-*-team4h-v14-4-start{0,1}.*`, printout `nav-pair-team4h-v14-*-job82928.txt`). In brackets,
the same run on v13 (the section above).

| | 4 drones, start 0 | 4 drones, start 1 |
|---|---|---|
| Verdict | **MET** (MET) | NOT MET: Drone2, Drone3, Drone4 at 19.96, 19.98, 19.83 % (NOT MET: 1.74 m apart) |
| Closest two drones came in the air | 3.7 m, over their pads (--) | **3.9 m**, on the pads at take-off (1.74 m) |
| Lowest battery, any drone | 20.03 % (20.09) | 19.83 % (20.05) |
| Visits by the team | 1,632 (1,821) | 1,590 (1,627) |
| Longest any place waited | 487 s (292) | 580 s (545) |
| Refused by the guardian, per drone | 6-8 | 6-11 |
| The guardian's routes home held by the traffic check | 0 | 2 |
| Asks; wall time | 2,987; 8.1 h | 2,927; 8.1 h |

- **The near-miss is fixed.** The new check fired twice in start 1, both times the case it was built for:
  Drone2 at 5,719 s and Drone4 at 7,726 s, each refused a hold for battery and sent home by the guardian, and
  each route home "passes 3 m from where Drone3 is now". Each drone held 10 s instead, then flew home on a route
  the check passed and announced. No two drones came nearer than 3.9 m in the air outside the pads.
- **The miss is battery, by 0.02-0.17 %.** The battery check and the traffic check each work; together they can
  force the very hold the battery check has just refused. Drone4, 332 m out on 23.77 %, was refused a 10 s hold
  (hold, way home and landing about 3.9 %: under the reserve), was held those 10 s anyway by the traffic check,
  and landed on 19.83 %. Drone2 the same (19.96 %). Drone3 was never held: sent home at 7,653 s on 23.63 %, it
  landed on 19.98 %; the way-home estimate is about 0.1 % short at the edge, as on v13 (lowest 20.05 %).
- **Fixed after the run (freeze v15):** with the traffic check on, every battery check of the guardian's keeps one
  wait for a teammate (`hold_s`, 10 s hovered) in hand: the HOME ON WHAT IS LEFT check of a flight
  (`battery_problems(..., wait_s=)`), the hold check, and the "short of home" check that sends a drone home. A
  drone goes home about 0.3 % sooner, and one wait on the way lands it on the reserve, not under it; a refusal
  says so ("..., keeping 10 s to wait for a teammate: under the 20 % reserve"). Without the traffic check nothing
  changes. `tests/test_traffic_battery.py`: 6 tests, including Drone4 at 7,726 s (20.15 % after the way home on
  v14, so not yet sent home; 19.85 % with the wait kept, so sent home before); all fail on v14. Re-flown on
  2026-11-22: the next section.

## The four-drone pair re-flown on v15: both MET, the traffic check's wait kept in hand (2026-11-22)

The four-drone pair of `team_patrol_4h` on code `f3587ab` (freeze v15, one wait for a teammate kept in every
battery check). Flown on Vega as job 83011 (gpu02, 2026-11-22 06:33 to 14:19)
(`results/nav-team-mock-*-team4h-v15-4-start{0,1}.*`, printout `nav-pair-team4h-v15-*-job83011.txt`). In brackets,
the same run on v14 (the section above).

| | 4 drones, start 0 | 4 drones, start 1 |
|---|---|---|
| Verdict | **MET** (MET) | **MET** (NOT MET: 19.83 %) |
| Closest two drones came in the air | 4.0 m, over their pads (3.7 m) | 3.9 m, at take-off (3.9 m) |
| Lowest battery, any drone | 20.39 % (20.03) | **20.26 %** (19.83) |
| Visits by the team | 1,655 (1,632) | 1,626 (1,590) |
| Longest any place waited | 552 s (487) | 426 s (580) |
| Refused by the guardian, per drone | 3-5 (6-8) | 1-15 (6-11) |
| The guardian's routes home held by the traffic check | 0 (0) | 2 (2) |
| Asks; wall time | 2,879; 7.6 h | 2,851; 7.7 h |

- **The case v15 was built for happened twice, and both landed above the reserve.** Drone3, sent home by the
  guardian for battery, was held 10 s by the traffic check each time ("the route passes 3 m from where Drone1 is
  now (flying to home)"): at 11,540 s on 22.65 %, landing on 20.50 %; and at 13,562 s on 24.12 %, landing on
  **20.26 %**, the lowest of the run. On v14 the same sequence landed Drone4 on 19.83 %.
- **Nothing was lost for the margin.** Drones go home about 0.3 % sooner, yet visits rose in both starts
  (1,655 and 1,626) and the guardian refused fewer choices in start 0. One run per start; the differences in
  visits and waits are within what the starts vary by, not an effect claimed for v15.
- **The model still chose 5 m/s** for almost every flight (start 0 Drone1 picked 8 m/s 61 times; the other drones
  once or twice), as on v13 and v14.
- **Not covered:** two traffic holds on one trip home (v15 keeps one wait in hand), and the way-home estimate's
  ~0.1 % shortfall at the edge, which the kept wait now hides rather than fixes.


## Six runs on v15: five MET; the one miss is two traffic holds on one trip home (2026-11-22/23)

The v15 set completed: the four-drone pair above (job 83011, starts 0 and 1), a two-drone pair (job 83073, gpu01,
2026-11-22 14:39 to 18:03, starts 0 and 1) and a second four-drone pair (job 83074, gpu01, 2026-11-22 16:40 to
2026-11-23 01:22, starts 2 and 3), all on code `f3587ab`, all `team_patrol_4h`
(`results/nav-team-mock-*-team4h-v15-*`, printouts `nav-pair-team4h-v15-*-job830{11,73,74}.txt`). Lowest battery
is each drone's own record of its battery (`book.battery.lowest`).

| Run | Verdict | Lowest battery | Closest in the air | Visits | Longest wait | Guardian refusals | Asks; wall |
|---|---|---|---|---|---|---|---|
| 4 drones, start 0 (83011) | MET | 20.29 % | 4.0 m | 1,655 | 552 s | 16 | 2,879; 7.6 h |
| 4 drones, start 1 (83011) | MET | 20.17 % | 3.9 m | 1,626 | 426 s | 24 | 2,851; 7.7 h |
| 2 drones, start 0 (83073) | MET | 20.42 % | 4.0 m | 915 | 693 s | 14 | 1,184; 3.3 h |
| 2 drones, start 1 (83073) | MET | 20.47 % | 4.0 m | 951 | 697 s | 14 | 1,213; 3.4 h |
| 4 drones, start 2 (83074) | MET | 20.31 % | 3.8 m | 1,772 | 354 s | 17 | 3,223; 8.7 h |
| 4 drones, start 3 (83074) | **NOT MET** | **19.87 %** | 3.7 m | 1,793 | 408 s | 34 | 3,280; 8.7 h |

- **The miss is the case v15 left uncovered: two traffic holds on one trip home.** Start 3, Drone1, 13,691 s, on
  24.3 %: the guardian refused its choice for battery and sent it home, but the way home passed 1 m from Drone3
  (flying to P09), so it held 10 s -- the one wait v15 keeps in hand. At 13,701 s the same again: a second 10 s
  hold. It then flew home and landed on 19.87 %. Every other drone of the six runs landed at or above 20.17 %.
- **Separation held in all six** (closest 3.7 m, at take-off or over the pads); no contact with the town.
- **Correction to the section above:** its lowest batteries (20.39 % and 20.26 %) were not each drone's battery
  record; the record says 20.29 % and 20.17 %. Both above the reserve; the verdicts stand.
- In start 2 Drone1, and in start 3 Drone3, the model flew almost every leg at 8 m/s (572 and 571 flights);
  everywhere else 5 m/s, as before. Those two drones flew ~72 km, the others ~50 km.
- **Open (a frozen-code change, freeze v16, for the user to decide):** keep two waits in hand; or give a drone
  sent home for battery right of way over the teammate in its way; or let the guardian's way home try another
  height before holding.

## The model's time paid: thinking time, servers, v16, and a car in the team (2026-11-23)

Runs on Vega with thinking time (`--think-s 10`: each answer costs 10 s of mission time, the drone waiting for it,
its teammates flying on; `f9fddb4`), all four drones (or 2 drones + 1 car), `team_patrol_4h` unless said
(`results/nav-team-mock-20261123-*`, printouts `nav-*-job*.txt`, replays `replay-*.json`).

| Run | Code | Servers | Asking ahead | Verdict | Lowest battery | Team visits | Wall |
|---|---|---|---|---|---|---|---|
| 83172 start 0 | v15 | 1 | 20 s | NOT MET | 19.61 % (all four under) | 853 | 6.9 h |
| 83172 start 1 | v15 | 1 | 20 s | NOT MET | 19.57 % (two under) | 863 | 6.8 h |
| 83173 start 0 | v15 | 2 | 20 s | NOT MET | 18.24 % (all four under) | 854 | 4.1 h |
| 83210 start 0 | v15 + `f8d1dcd` | 2 | 20 s | NOT MET | 19.85 % (one under) | 930 | 4.3 h |
| **83256 start 0** | **v16** | **4 (one per drone)** | none | **MET** | **20.35 %** | 716 | **2.4 h** |
| **83269** mixed 30 min, 2 drones + 1 car | `965489b` | 3 (one per vehicle) | none | **MET** | 28.0 % | 126 | 0.3 h |

- **Paid thinking time halves the patrol** (visits ~855 against 1,626-1,793 on v15 without it) and exposed two gaps,
  both fixed: a drone the guardian flew home was asked over its pad what to do (10-20 s hovering at ~20.5 %; now it
  lands by itself, `f8d1dcd`), and the guardian did not count the thinking before a drone turns home, nor a second
  traffic hold (freeze v16, `a0c1614`: two waits and one choice's thinking kept in hand; a team's battery landing
  only on its own pad, found when testing v16: 1.8 m on the tests' short patrol). 83256, on v16: MET, all four
  drones 20.35-20.92 %; one start only. Its longest wait, 1,008 s, is the price of the larger margin, or of no
  asking ahead -- one run cannot tell which.
- **Answering several drones at once.** One server set to answer 4 at once changes the answers (replay 83088:
  99/200 same text, 189 same choice, against 195 and 199 one at a time) -- rejected. A server per pair of drones
  (`SplitAsk`, `8aa80f5`) halves the wall time; a server per drone (83256) takes 2.4 h for the 4-h mission, against
  6.9 h on one server, every answer ~10.4 s with no queueing. But runs on different servers part from the first
  answers (same prompt, "10.0" against "10"), so a run is repeatable only on the same servers.
- **Asking ahead dropped** (Aditya, 2026-11-23): an answer made before arriving could miss a word or an order that
  came meanwhile -- command and control first. With the real model most early answers were set aside anyway (626
  of 846 in 83173), because the drones speak at almost every choice.
- **Flash attention is no lever:** already on by default (replay 83255: 10.29 against 10.35 s, the same answers).
- **The car in the team** (`54104a3`; the road network is our own, the car its own small agent, the drones' code
  untouched): MET with the real model. The car made 57 of the 126 visits (P09 13 times) by road, the drones 34 and
  35; batteries never under 28 %; one rule fallback for the car in 58 choices; 155 messages, nearly all "going to
  P..", and a few "waiting for you to move". **The drones did not divide the town** into the suggested halves:
  each visited all eight places. One 30-minute run.

## The v16 set on a server per drone: four of four MET (2026-11-23)

`team_patrol_4h`, four drones, code `a0c1614` (freeze v16), thinking time 10 s, no asking ahead, one 70B server per
drone (gpu01's four cards). Starts 0-3: jobs 83256, 83301, 83302, 83323 (`results/nav-team-mock-*-team4h-v16-t10-4-start*-per-drone.*`).

| Start | Verdict | Lowest battery | Closest in the air | Visits | Longest wait | Choices | Corrected | Rule fallback | Sent home by the guardian / by the model | Wall |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | MET | 20.35 % | 3.9 m | 716 | 1,008 s | 1,317 | 524 | 3 | 9 / 16 | 2.38 h |
| 1 | MET | 20.63 % | **2.35 m** | 783 | 660 s | 1,337 | 472 | 7 | 6 / 22 | 2.41 h |
| 2 | MET | 20.66 % | 3.7 m | 703 | 776 s | 1,320 | 550 | 4 | 9 / 15 | 2.45 h |
| 3 | MET | 20.77 % | 3.6 m | 795 | 656 s | 1,375 | 502 | 7 | 4 / 21 | 2.45 h |

- **Every drone above the reserve in all four**, 20.35 % the lowest; the runs with thinking time before v16 and the
  landing fix went to 18.2-19.9 %. No traffic hold on any way home in the set; 106 charges in all.
- **The 2.35 m in start 1 is over the pads:** Drone2 coming down near its pad (4, 0) at 6,982 s while Drone3 took
  off from the next pad (8, 0); pads are 4 m apart. Above the 2 m limit, the tightest of the set.
- **Wall time 2.4 h for a 4-h mission**, every answer ~10.4 s median (longest 22-23 s), no queueing.
- **The price of paid thinking time:** 703-795 visits against 1,626-1,793 on v15 without it, and waits up to
  656-1,008 s. **About 38 % of choices needed a correction** (the first answer could not be used), each costing
  another 10 s; cutting that is the clearest way to win patrol time back.
- Speeds: 5 m/s almost always; start 3 chose 8 m/s 251 times, start 2 59, starts 0-1 almost never.

## Cutting the wasted asks: telling the model which routes are blocked; the prompt's order (2026-11-25)

In the v16 set 39 % of the model's choices needed a second answer, 88 % of them a go_to refused by the team's route
check, and the retry was a hold almost every time. Two changes were flown against 83256 (v16, start 0, a server per
drone, thinking 10 s), each alone (`results/nav-team-mock-20261125-*`):

| | 83256 baseline | 84169 `--show-blocked` | 84194 `--prompt-order static-first` |
|---|---|---|---|
| Verdict, lowest battery | MET, 20.35 % | MET, 20.47 % | MET, 20.65 % |
| Team visits | 716 | **792 (+11 %)** | 605 (-15 %) |
| Longest a place waited | 1,008 s | **932 s** | **2,302 s** |
| Second answers | 524 (40 %) | **419 (32 %)** | 519 (42 %) |
| Rule fallbacks | 3 | 3 | **27** |
| Holds chosen | 527 | **415** | 528 |
| Median answer; wall time | 10.4 s; 2.38 h | 11.0 s; 2.49 h | **8.0 s; 1.80 h** |

- **`--show-blocked` helps**: each place's route says, by speed, whether the team's check would refuse it now
  (`blocked_now`). Fewer second answers and holds, more visits, shorter waits. Of the 419 second answers left, 295
  were for a route shown clear that was refused when the answer came 10 s later (teammates had moved or reserved
  meanwhile); 112 were the model choosing a route shown blocked. Next: check the routes as they will be when the
  answer arrives.
- **The prompt's order matters.** Replayed (job 84171), the same facts with the unchanging parts first made each
  answer 24 % faster (the server reuses the prompt's start) but changed a third of the choices; flown, the decisions
  were worse: fewer visits, a place left 38 min, nine times the fallbacks. Kept sorted. The speed only shortens the
  wall time: the mission pays a fixed 10 s per answer either way.

## Blocked routes as of the answer, v18, and cruising layers (2026-11-26)

All flown on start 0, a server per drone, thinking 10 s, `--show-blocked` (`results/nav-team-mock-20261126-*`):

| | 84356 `--blocked-at answer` | 84369 + `--wait-tool` | 84390 + `--share-plans` | 84508 v18 + `--agree --layers` | 84550 v18 + `--layers` |
|---|---|---|---|---|---|
| Verdict, lowest battery | MET, 20.5 % | **NOT MET**, 20.0 % | MET, 20.5 % | MET, 20.9 % | MET, **21.1 %** |
| Team visits | 805 | 784 | 773 | **905** | 886 |
| Longest a place waited | 850 s | 1,020 s | 837 s | 1,631 s | **730 s** |
| Second answers | 451 (34 %) | 428 (33 %) | 495 (37 %) | **285 (22 %)** | 337 (26 %) |
| Rule fallbacks | 12 | 11 | **4** | 5 | 8 |
| Holds chosen | 442 | 424 | 488 | **288** | 330 |
| Median answer; wall time | 11.0 s; 2.56 h | 11.0 s; 2.52 h | 11.3 s; 2.57 h | 13.1 s; 3.01 h | 11.7 s; 2.73 h |

- **Blocked as of the answer** (84356): routes are checked as they will be when the answer arrives (the
  thinking time ahead). More visits and a shorter worst wait than `--show-blocked` alone (84169: 792, 932 s).
- **A wait-until-clear tool** (84369) did not help, and its miss was a trip home that met four traffic holds,
  more than the guardian's margin kept (v16: two). **Freeze v18** keeps four waits in hand
  (`TRAFFIC_WAITS = 4`, 50 s at hold 10 s and thinking 10 s).
- **Shared plans** (84390) changed little and raised the second answers.
- **Cruising layers** (`--layers`, 28 m and 38 m): a drone may climb straight up to a layer and cruise there, and
  the route check is 3D, so two drones share a street at different heights. Flown alone (84550) it gave the best run so
  far: +10 % visits, the shortest worst wait yet (730 s), a quarter fewer holds, and the widest battery margin. The
  model chose a layer on 614 of 907 flights.
- **The opening agreement** (`--agree`, with layers, 84508): each drone claims places and a layer before take-off.
  Fewest second answers and holds, most visits, but lopsided: the first two drones claimed all eight places, the
  other two claimed places not on the patrol, then settled on P01/P07 with P09 or P10. P12 and P13 were left to
  Drone2 alone and waited up to 27 min. No claim was changed in four hours. `ed75374` gives the opening the team's
  size, the places, who has claimed and who is still to claim, and tells a drone back when its claim names places
  that are not to be watched; it is not flown yet.
- Next: layers alone on starts 1-3 (below).

## Starts 1-3, the clear-at-layer display, bids, and freezes v19-v20 (2026-11-26/27)

All four-hour team patrols, a server per drone, thinking 10 s, blocked as of the answer, cruising layers on
(`e3d9710`; `results/nav-team-mock-2026112[67]-*`, printouts `nav-split-*-job*.txt`).

**Layers, then the clear-at-layer display** (`--layer-clear-first`, `03c02b4`: a route blocked at the usual heights
but clear at a layer is shown clear there):

| | 84573 layers, start 1 | 84574 layers, start 2 | 84589 layers, start 3 | 84608 display, start 1 | 84618 display, start 2 | 84647 display, start 3 |
|---|---|---|---|---|---|---|
| Verdict, lowest battery | MET, 20.9 % | MET, 20.8 % | MET, 21.2 % | MET, 20.3 % | MET, 20.6 % | **NOT MET**, 18.8 % |
| Team visits | 902 | 842 | 908 | 932 | 893 | 962 |
| Longest a place waited | P13 893 s | P13 1,390 s | P13 692 s | P13 976 s | P13 675 s | P13 826 s |
| Second answers | 332 (25 %) | 343 (27 %) | 335 (25 %) | 255 (20 %) | **186 (16 %)** | 281 (21 %) |
| Rule fallbacks | 5 | 1 | 4 | 9 | 2 | 5 |
| Holds chosen | 325 | 340 | 322 | 240 | **175** | 267 |
| Closest two drones | 3.8 m | 4.0 m | 3.9 m | 2.3 m | 3.9 m | 2.5 m |
| Median answer; wall time | 11.8 s; 2.78 h | 11.8 s; 2.61 h | 11.9 s; 2.78 h | 11.7 s; 2.74 h | 11.7 s; 2.60 h | 11.9 s; 2.69 h |

**Bids** (`--bid`, `ad06953`: before the claims every drone's model bids, all at once, a number per place; the claims
then see every bid), and the two freezes they led to:

| | 84636 v18, start 1 | 84655 v18, start 2 | 84724 v19, start 2 | 84725 v19, start 3 | **84756 v20, start 2** |
|---|---|---|---|---|---|
| Verdict, lowest battery | MET, 20.5 % | **NOT MET**, 19.1 % | **NOT MET**, 18.8 % | MET, 20.2 % | **MET, 21.1 %** |
| Team visits | 1,003 | 1,011 | 937 | **1,037** | 988 |
| Longest a place waited | P10 698 s | P13 801 s | P12 958 s | **P12 620 s** | P13 843 s |
| Second answers | 245 (18 %) | 220 (16 %) | 227 (17 %) | **179 (13 %)** | 244 (18 %) |
| Rule fallbacks | 78 | 79 | 97 | 75 | 97 |
| Holds chosen | 199 | 185 | 173 | **137** | 192 |
| Closest two drones | 2.2 m | 3.9 m | 4.0 m | 4.0 m | 4.0 m |
| Median answer; wall time | 13.2 s; 3.28 h | 13.3 s; 3.23 h | 13.3 s; 3.28 h | 13.4 s; 3.24 h | 13.2 s; 3.28 h |

- **Layers alone held on every start** (84573, 84574, 84589; with 84550 on start 0, four of four MET), but P13, the
  far corner, waited longest on all four, up to 23 min on start 2.
- **The clear-at-layer display** cut the second answers and the holds by about a quarter and raised the visits, but
  start 3 (84647) was NOT MET, and 84608 and 84647 brought two drones within 2.3-2.5 m (as did the first bidding
  run, 84636: 2.2 m); every run since v19 kept 3.9 m or more.
- **The pad area, found and fixed (freeze v19, `bd7cf30`).** 84647 and 84655 were NOT MET the same way: every way
  home was a slope ending 5 m over the pad -- the height a drone just taken off hovers at over its own pad, 4 m from
  the next -- and the team's check, which keeps a route 3.5 m from where a teammate IS, refused the guardian's way
  home while a teammate hovered there (9 and 11 holds). From v19 a way home flies over the pad at 12 m or its height,
  then straight down its own column. Re-flown (84724, 84725): no hold for a drone over a pad.
- **The battery estimate (freeze v20, `95c02ba`).** 84724 was NOT MET another way: Drone3 was let fly 208 m at
  3 m/s on 27.7 %, the guardian estimating every leg at 5 m/s and the way home as a straight line; then its way home
  was held 61 s behind a teammate flying the same last leg home. v20 counts a slow leg at its own speed and the way
  home's climb and descent. Re-flown on start 2 (84756): MET, every drone 21.1-21.4 %, ways home held twice (84724:
  10), 51 more visits than 84724. One run per setting: the margin over 84618 is not a measured effect.
- **A known limit: a wait on the way home longer than the 40 s kept in hand.** Over the seven start-2 and start-3
  runs the guardian's way home was held in 8 streaks, 3 over 40 s: two from the pad area (fixed by v19) and 84724's
  61 s. The routes home from the far side share one straight 205 m leg into the pads, so the wait behind a teammate on
  it is bounded by that leg, not by a count of holds. Replayed (not built): keeping the last leg's time in hand would
  hold about 0.67 % more battery back on ~85 % of legs and refuse 5-14 more legs a run, against one event costing
  about 0.63 %. Left as it is; watched for.
- **The opening bids were flat.** In all five bidding runs every drone gave one of two near-identical sets (P05 0.4,
  P01 0.5 ... P13 0.8-0.9), at most 0.1 apart for any place: on the pads, 4 m apart and fully charged, every drone is
  equally placed, so honest bids cannot tell them apart. The claims did not divide the places (start 2: P12 and P13
  claimed twice in all three runs; start 3: two drones claimed nothing). Bidding runs did well, but on newer code, so
  it is not credited to the bids. `74a4e33` adds `--rebid`: a drone back on its pad and charged bids again, once per
  landing, and every drone sees each bid's age (`bids_made_s_ago`); flying on start 2 at 16k (84842).
- **The bids raised the rule fallbacks**, 75-97 a run against 1-9 without: the model's `hold` came without
  `duration_s` or outside its 1-30 s range (84756: 58 of 97). The cause: the asks filled the servers' 8,192-token
  context (every drone's bid under every place, and on a correction the first reply too), and the server shifted it,
  discarding the system prompt with the tools' parameters -- 183-231 times in each bidding run, never without bids
  (largest asks 7,100-7,960 tokens). Every bidding result here was flown so. **Freeze v21** (`0e97fb2`):
  `configs/llm/nav16k.toml`, the same pinned model at 16,384 tokens, for these runs; re-flying start 2 with bids
  (84841) and with bids and re-bids (84842).
- `93f8075`: the live progress file now has each parsed bid; it had only the reply text.
- **The drone-car team** (84591, 30 min, two drones and a car, v18, layers; against 83269): MET, 138 visits (126),
  longest wait 290 s (300), second answers 8 % (17 %), lowest battery 25.2 % (28.0 %).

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
