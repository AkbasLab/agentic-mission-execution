# 11. Live command and pursuit

*2026-12-10 to 12-11.* The top view becomes a command console for an air-ground team:
- two drones and a car, flown live in CarlaAir on the laptop with the 70B on Vega;
- the user picks any vehicle in the town, and the team finds it, follows it and keeps the camera on it;
- orders in the user's own words, sent while the team flies, such as "a show of force from opposite directions";
- two rehearsals with the real model on the mock, and what they show;
- the evening of 12-11: two live takes, what the model needed to pursue a car (and got), and a fault in stopping a leg mid-flight, narrowed by live probes to the model's flights.

Built and tested on the mock 12-11; **flown live twice on 12-11**, both takes ended by a drone flying into a building after its leg was stopped mid-flight (below). Not yet a clean live take.

[< 10. The team search](10-the-team-search.md) · [Account](../README.md)

---

## The live rehearsals before it (12-10)

Two drones and Car1, flown live in CarlaAir (Town10HD) on the laptop, a `llama3.3:70b` server for each on Vega's gpu01
(job 89530), reached through SSH tunnels.

- **The graphics card set the pace.** CarlaAir's launcher starts at Epic quality, 1920x1080, with 30 autopilot cars and
  50 walkers. With our car's camera on top, a 4 GB RTX 3050 lagged, and at the low frame rate CARLA's background cars
  ran into each other. Low quality was too poor to show, and Medium still lagged. **Epic without the car's camera**
  (`--car-view none`) was the setting kept.
- **The 12:17 rehearsal (600 s):**
  - the drones: 37 visits, closest 4.0 m (at the pads), only ground contacts;
  - Car1 ran into roadside vegetation at 111 s and never got free: 528 s slow with no cause, and only 3 choices from
    its model in that time. Nothing in the car's loop treats "not moving and not blocked" as a reason to ask again.
    **Open**, and it matters here, where the car is the ground pursuer.

## The idea

**An order goes to every vehicle's model word for word**, as an order from Command, through the orders channel built
in [chapter 4](04-commands-orders.md). Nothing about how to carry it out is written in code: "show of force from
opposite directions" is done however the models agree between them. The code gives the models what they need to
know about the vehicle, and one new action.

## What the team knows about a pursued vehicle

Every vehicle's context gains `"pursuit"`:

| Situation | What the model is told |
|---|---|
| A teammate within **20 m** across, at any height ("eyes on") | its position, heading and speed every step, and who sees it |
| Just lost | where the team last saw it, and who saw it |
| Lost for longer | a **traffic camera's report** of where it was, every **15 s**, with its age |

20 m is the sighting rule of the team search ([chapter 10](10-the-team-search.md)), measured on the polled
positions.

## The one new action: `follow`

- **Drones:** `follow(target, speed_mps, side, distance_m, max_s, altitude_m?)`, `side` one of behind, ahead, left,
  right or over (left and right are the vehicle's own), 8-40 m off, for 5-60 s.
- **The car:** `follow(target, speed_mps, side, max_s)`, behind (12 m back) or ahead (40 m on, to cut it off), by road.
- **How it is flown.** The code carries out the model's choice between its answers, as `wait_for` does:
  - every 4 s it re-aims at where the vehicle will be on arrival, looking at most 12 s ahead;
  - a leg is re-aimed only if the point has moved 5 m or more (8 m for the car);
  - a leg the separation check refuses is not flown: a 4 s hold, then it tries again.
- **The model is asked again** when `max_s` is up, when the vehicle is no longer known, or when Command gives a new
  order.
- **Why it is needed.** An answer takes 4-15 s through the tunnel, and a car at 30 km/h moves 30-120 m in that time.
  Choosing places alone, the drones would always arrive where the car used to be.

`follow` is offered only while something is pursued. Every other mission's tools, and the frozen flying code, are
unchanged.

## Real time

- The flight reads the command file twice a second, and an order is given to every vehicle at once.
- Each drone looks every 2 s (it was 10 s) and is **asked at once, even mid-leg**: a new order interrupts a follow,
  a wait or a charge.
- An order shows in the flying within about **5-15 s**: one look plus one answer.

## The camera

The simulator's window is locked behind and above the pursued vehicle (14 m back, 9 m up, pitched 25° down), moved
five times a second through CARLA's spectator ([CARLA Python API](https://carla.readthedocs.io/en/latest/python_api/)).
The first pick locks it; the top view can move it to another vehicle or free it. It costs no extra rendering, unlike
the car's camera. Turning the drones' noses to the vehicle is **not built**: it needs the frozen executor.

## The Command panel

- Selecting a car or a walker in the top view shows **Pursue** (then **Stop pursuing T1**). A pursued vehicle wears a
  ring: green with who has eyes on it, red when lost, dashed while the camera is on it.
- **Presets** fill the text box: Follow, Show of force, Surround, Escort, Break off, Return home. Any order can be
  typed; Ctrl+Enter sends it.
- The viewer writes only `runs/live/command.jsonl`; the flight acts on it.

## The code

| File | What |
|---|---|
| [`agentic_nav/pursuit.py`](../../agentic_nav/pursuit.py) | Pursued vehicles, sightings, camera reports, the command file, the CARLA feed and camera |
| [`agentic_nav/nav_core.py`](../../agentic_nav/nav_core.py) | The drones' `follow`, and a new order asked at once |
| [`agentic_nav/car.py`](../../agentic_nav/car.py) | The car's `follow` by road |
| [`agentic_nav/team.py`](../../agentic_nav/team.py) | `TeamRadio.give`: an order added mid-flight |
| [`agentic_nav/nav_team_flight.py`](../../agentic_nav/nav_team_flight.py) | The command listener, live and on the mock |
| [`agentic_nav/missions/team_command.toml`](../../agentic_nav/missions/team_command.toml) | The mission: patrol until Command gives other orders |
| [`scripts/top_view.py`](../../scripts/top_view.py), [`agentic_nav/top_view.html`](../../agentic_nav/top_view.html) | The Command panel |
| [`scripts/nav_team.py`](../../scripts/nav_team.py) | `--command` |
| [`scripts/live_checks.py`](../../scripts/live_checks.py) | Live checks: P1 (a leg stopped, one drone) and P2 (a team flight's stops, judged) |
| [`tests/test_pursuit.py`](../../tests/test_pursuit.py) | 23 tests |

## Tests

`tests/test_pursuit.py`, 19 tests at first and 23 after the evening's changes, all pass. The end-to-end one, on the mock with the rule standing in for the
model: 2 drones and the car patrol; a truck driving the roads at 3 m/s is picked at 120 s, an order follows at 200 s.
- Every vehicle followed it: Drone1 on its left, Drone2 on its right, the car behind.
- First seen 9 s after the pick; eyes on for 198 of the ~210 s left.
- The order was heard by all three within 2 s. Closest two drones: 4.0 m. No contacts.

Three faults were found by these tests before any flight, and fixed: a follow ending mid-leg was not put to the model
until the leg ended; event times read 0 on a clock starting at 0; a just-lost vehicle was reported where the camera
last saw it rather than where the team did.

The full suite (1897 tests) found one older test listing every tool name without `follow`; it was updated.

## Two rehearsals with the real model, on the mock (12-11)

**Not study data**: checks before the live demo. The mock town, the real `llama3.3:70b` on the three gpu01 servers.
- **The team:** 2 drones and Car1, the `team_command` mission, the demo's settings.
- **The pursued vehicle:** a red fire truck on an 808 m loop of the roads at 6 m/s.
- **The script:** the pick at 90 s; at 270 s "Show of force: close in on the pursued vehicle from opposite
  directions, all at once."; at 420 s "Break off the pursuit and go back to the patrol."; the end at 540 s.

| | 1: the pick as built | 2: the pick + "This replaces the patrol until Command says otherwise" |
|---|---|---|
| First seen after the pick | 21 s (Car1) | 21 s (Car1) |
| Eyes on, of the 450 s after the pick | **184 s** | 77.5 s |
| How long the pursuit held (the models' reason codes) | ~40 s, then back to the patrol; again from 270 s | **until the break-off**, all three |
| `follow` chosen | 5 (after the show-of-force order) | **0** |
| Holds (blocked routes) | 9 | 34 |
| Answers / corrected / fallbacks | 86 / 12 / 0 | 131 / 36 / 0 |
| Break-off | obeyed at once by all three | the same |
| Closest two drones; contacts | 4.0 m; none | 4.0 m; none |

Median answer: 10.1-10.6 s.

**What they show:**
1. **Command is heard and obeyed in real time.** Every pick and order changed what all three were doing within one
   answer; the break-off was obeyed at once, both times.
2. **The wording matters.** As built, the pick did not outweigh the patrol: the models went back to it within ~40 s.
   One added sentence held all three on the pursuit for 330 s.
3. **The models chase places, not the vehicle.** Most pursuit moves were `go_to` a patrol place near the last
   report. All three crowded the same few places, so routes were refused and holds rose from 9 to 34, which is why
   eyes on fell though the intent held longer.
4. **The car never chose `follow`.**

**Likely why, to check:** every patrol place comes with a computed route, time and battery cost, and the model
chooses by those numbers; a pursued vehicle gets only a position and a distance, and `follow` is described in a rule
at the end of the instructions, not in the tools list at the top. Two changes are proposed, each giving the model
facts or tools and neither making its choices: routes to the points on each side of a pursued vehicle, and `follow`
listed with the drones' other tools. **Neither is built**; both wait on a decision.

## The evening of 12-11: live takes, fixes and probes

### Take 1 (18:40, `demo-command-1`)

Two drones and Car1, CarlaAir Epic, the model on **two** gpu02 servers (gpu01 was full; the two drones shared one).
- Every command arrived: picks (a black Chevrolet Impala, a silver Nissan Patrol), Show of force, Surround, return home.
- Car1 drove home at once when told. The drones kept to patrol places, all at 5 m/s, and **no vehicle chose `follow`**.
  Answers took 11-15 s for the drones on their shared server, 8 s for the car.
- At ~280 s Drone1 ended pressed against `ProceduralBuilding_121`, 20.5 m up, about 8 m off its planned leg, just
  after an order had cut the leg it was flying. Its model then chose "hold, obstacle" until the run was stopped.
- **The record was lost:** Ctrl+C was pressed twice, and the second press interrupted its writing.

### What the model needed (built 12-11, 19:00-19:45)

The take, and the two rehearsals above, showed why the drones did not pursue: told only where the car **had been**,
never given its heading, speed or a time to reach it, they flew to old positions at 5 m/s. Each change below gives the
model a fact or a tool; none chooses for it.

| | Change |
|---|---|
| A | The traffic camera's report gains the car's heading and speed, and `now_if_straight_on`: where it would be had it kept straight on (at most 30 s) |
| B | `reach`: at each allowed speed, the seconds to catch the car (null when it outruns you) and to a point 100 m ahead of it, beside the seconds the car needs to get there |
| C | `follow` listed with the drones' other tools, not only in a rule at the end |
| D | Sight 60 m (20 m before): from 28 m up a drone sees far more |
| E | `routes.to_pursued_vehicles`: the planned route to where the car is now and to 100 m ahead of it, at each speed, as every place has; for Car1, the road routes behind and ahead of it |
| F | A place refused during a pursuit names `follow` as a way out, beside "hold" and "another place" |
| G | With as many servers as drones, each drone has its own; the car shares Drone1's |
| H | Once a flight is stopped by hand, or its record is being written, Ctrl+C is ignored: the record is always kept |

**Rehearsals on the mock with the real model, the pursued car at 8 m/s.** On the mock each answer can be charged 12 s
of mission time, about what it takes live, so the car drives on while the model thinks.

| | Before (A-D only, 12 s answers) | With E-F (12 s answers) |
|---|---|---|
| Drones' choices during the pursuit | places near the car, then holds | **flew to the car, then `follow`** (Drone1 4, Drone2 5) |
| Car1 `follow` | 4 | **6**, from 10 s after the pick |
| Speed while pursuing | Drone2 at 5 m/s | **both at 8 m/s** |
| Holds (blocked routes) | 11 | **2 each** |
| Contacts | none | none |

The car on the mock drives one loop again and again, so its "eyes on" seconds are flattered and not counted here.

### Take 2 (20:46, `demo-command-2`)

The same team with A-H. The top view showed the pursuit working live: Car1 `follow T1 at 8 m/s`, T1 (a red BMW Grand
Tourer) with eyes on it by Car1 and Drone1. But at 353 s Drone1 flew into the **same building**, and Car1 touched a
background car; NOT MET. This time the record was kept, with each drone's position every 0.1 s, and it shows the
fault:

1. at P01 Drone1 began a 4-waypoint leg to P02, and did not move for 13.4 s;
2. Command's pick stopped that leg; the model's new leg to P07 was planned from P01;
3. the drone then flew **the stopped leg's route, waypoint by waypoint**, and from its end turned toward P07's first
   waypoint; that straight line, from a place the new leg was never planned from, ran into the building.

Drone2's one stop in the take went 9.4 m off its new leg too.

### Live probes (`scripts/live_checks.py`, 21:20-21:55)

| Probe | What flies | Stops | Clean |
|---|---|---|---|
| P1 | one drone, through the frozen executor, stopped after 4 s or 0.3 s, quiet or with 8 more connections polling | 5 | **5** (overrun at most 3.5 m, coasting) |
| P2 | the rule team (no model) and Car1 live, an order every 20 s cutting their legs, 10 background cars | 20 | **19** (one 6.4 m for 1.2 s at 8 m/s) |
| P2 | the same with 30 background cars, as in take 2 | 24 | **23** (one 5.9 m) |
| Take 2 | the model team | 2 | **0** (71 m, 9.4 m) |

`P2-check` reads a flight's record and judges every leg stopped and replaced: the greatest distance from the new leg
until the drone's next leg, and the nearest it came to the stopped leg's waypoints.

**What they show.** Stopping a leg works in CarlaAir, alone and in a full team flight with the agent, the guardian,
Command's orders and a busy town. The fault comes only in the model's flights, and only on the legs that sat still
after starting: 10-14 s in take 2 (Drone1 13.4 s, Drone2 10.3 s), never more than 3 s in the probes (median 0.2 s).
10-14 s is one model answer. Why a leg can wait that long in a model flight was open, and needed the servers to
find.

### The cause, and two fixes (22:00-23:00)

**The cause.** When a drone asks the model, the navigator refreshed what the drone knows of itself only during the
short think time (0.5 s), then waited 10-15 s for the answer without looking again. The new leg was planned and
checked from where the drone had been when it asked, and on live flights the drone keeps flying in that time. Before
the command console this never mattered: a drone asked only when it had stopped at a waypoint. An order that cuts a
leg makes it ask while flying, 40-75 m from where it ends up. Neither the mock (its clock waits for the answer) nor
the rule team (it answers at once) can show it; the trace stamps a leg as started when it was asked, which is why
the legs seemed to sit still for one answer's time.

**Fix 1, `live_wait`.** On live flights the navigator keeps the drone's sensors ticking every 0.25 s while it waits,
so the answer is planned and checked from where the drone is when it arrives. A test fails on the old code.

**Model P2 (22:22, `probe-p2-model`)**, the model team with the fix, an order every 20 s, 30 background cars: no drone
contact (Car1 touched a background car); the drones moved 38-74 m while the model thought; the worst stray from a new
leg fell from 71 m (take 2) to 12 m. Four of nine stops still went 8-12 m off, all at 8 m/s on sharp turns: at the
3.5 m/s² measured in P1 a drone needs about 9 m to stop, so it swings wide first.

**Fix 2, `brake_first`.** On live flights, a leg that replaces a stopped one while the drone moves faster than 2 m/s
starts at the point where the drone will have stopped (its braking distance v²/7 straight ahead), and only if that
stretch is clear of the map and the team; the rest is planned from there. `P2-check` now measures from the moment the
answer arrived. Tested on the mock (26 pursuit tests); **not yet confirmed live**: the next step is the same model
P2 again, then the demo take.

## 12-12: the braking fix confirmed, and asking ahead live

**The braking fix, live** (06:10, `probe-p2-model-2`; the model team, an order every 20 s, 30 background cars):
13 of 13 stops within 5 m of the new leg (worst 2.9 m, was 12.2 m); no drone contact.

**The hover at every place.** With the 70B a drone hovers at each place for its next answer: 9-14 s, longer when
two vehicles share a server. Asking ahead (built for the mock on 11-22) asks while the drone is still flying there
and uses the answer on arriving if nothing since bears on it. It stayed off live because live drones arrive 8-9 s off
their route time, and the mock's rule (arrive within 2 s of it) would throw almost every answer away.

**Live version** (`--ahead-s`): the time left is the route still to fly from where the drone is; an arrival counts if
it is where the answer was asked for; an answer still being thought on arriving is awaited with the drone's sensors
read. An order or a word since the ask sets the answer aside (command and control first). An option,
`--ahead-news place`, keeps every order but lets a teammate's word set the answer aside only if it names the place
the answer chose, or names no place. After the runs below, `place` is the default of `scripts/nav_team.py`.

| Run (2 drones + Car1, 600 s, no orders) | Asked ahead | Used | Set aside | Hover after the opening (Drone1, Drone2) | Visits |
|---|---|---|---|---|---|
| `ahead-live-1` (300 s, `any`) | 15 | 7 | 8 (7 for words) | -- | -- |
| `ahead-live-2` (`any`) | 26 | 11 | 15 (13 for words) | 53 s, 100 s | 46 |
| `ahead-live-3` (`place`) | 32 | **29** | 3 (words about the chosen place) | 32 s, 16 s | 53 |
| `ahead-live-4` (`place`) | 34 | **27** | 7 | 32 s, 46 s | 53 |

A used answer means no hover at all; a fresh one costs 8-9 s. No drone contact in any run; Car1 touched background
cars in most (the traffic issue).

**Were kept answers worse?** From the same four logs, the teammate's latest word at the moment each choice was
flown: no kept answer sent a drone where the other drone was going, under either rule. Under `place`, 7 of 56 kept
answers chose a place Car1 had named, every one in a word 15-126 s before the ask, which the model saw (fresh answers do
the same, 1 of 11; Car1 names a place once and does not say when it has been). No word after an ask was missed.

**A third rule, `--ahead-news recheck`** (built 12-12, not yet flown live). Both rules above are code judging
which words matter. With `recheck`, an order still sets the answer aside, but if a teammate's word came since the
ask, the model is shown its own early answer and the words, and answers again: the same answer keeps it, another
changes it. The run report counts how often it kept or changed its answer, and how long each recheck took.

**Orders and ask-ahead together** (`probe-p2-ahead` 1-6, `place`, an order every 20 s, 300 s each): 45 of 46 stops
within 5 m, no drone contact. The one failure (21 m) led to a timing fault in the RECORD, not the flight: live, a
decision's `decided_at` added the 0.25 s waits at face value, but each live wait also reads the sensors and runs
longer, so it came 1.6-4.5 s before the answer really did, and `P2-check` judged that leg from before the answer.
New record fields (`skill_times`, `review_times`, `handover_s` with the answer's and handover's real times) showed
the chain after a real answer: our code hands over in under 1 s, the guardian reviews in ~0.01 s, the old leg ends
at once and the new one starts 0.1 s later. Live, the time waited is now counted as it really passed; in the last
probe `decided_at` was within 0.1-1.6 s of the answer (a few answers asked twice still show 6-21 s: open).

### The design that follows

The pursuit was fitted into legs: an order or a `follow` re-aim stops one leg and starts another. A design for
pursuing moving vehicles without that, [`docs/continuous-pursuit/design.md`](../../docs/continuous-pursuit/design.md):
the model sets the intent; a mode graph holds each drone's state; a fast loop flies short steps, each checked against
the map and the team, and never stops a leg mid-flight; and live checks like P1 and P2 run before any demo. Not built.

## Pursuit takes, 2026-12-12

Eighteen takes in one day, each 900 s: two drones and Car1 after a car Command names, then Escort ("one of you on
each side"), Show of force, and "Everyone return home and land now". From pursuit-6 on the orders came from
`scripts/live_orders.py` at 60, 180, 300 and 460 s, with nobody at the top view. Each problem was found in a take,
fixed, and flown again. Every fix gives the model a fact or keeps a move safe; the choices stay the model's.

| Found in | What happened | What changed |
|---|---|---|
| pursuit-1 | the drones kept patrolling; Car1 stood on a tree for 294 s | the Pursue order says it replaces the patrol; `follow` works from any distance; the car backs off when stuck |
| pursuit-2, -3 | return home ignored; 8 m/s drones lost a 7 m/s car | Command's newest order shown as the one that holds; freeze v29, 12 m/s |
| pursuit-3 | Drone1 touched Drone2 coming home at 8 m/s, run on over its pad | the last 12 m home at 3 m/s, over the pad and straight down |
| pursuit-4 | a side refused for buildings, asked again four times (130 s) | a refused follow is told which sides and distances are clear |
| pursuit-5 | one follow leg failed 25 times in 16 s | after three failed legs in a row the follow ends and the model is asked |
| pursuit-6 | crash on arriving at "T1 now" (the new name for a pursued car's point) | the point flown to is what the flight is judged against |
| pursuit-9 | 38 m at 12 m/s ran on to 41.9 m, over the ceiling, held there 620 s | above 8 m/s a climb within 6 m of the ceiling is refused, with why |
| pursuit-10 | Car1 pressed against a bus 88 s, the bus counted as traffic ahead | touching and standing still counts as stuck |
| pursuit-13 | Drone1 at 39.2 m, above the planner's top height: every route refused 450 s | straight down 2 m first, then routed |

Clean takes (no contact by any vehicle, every order carried out, both drones landed): pursuit-7, -11, -12, -14 and
-17. In pursuit-14 the escort held Drone1 on the left and Drone2 on the right, both at 12 m/s, for 240 s, sides the
drones settled between themselves. Not yet three clean takes in a row. After landing the drones took off again (only charge and take_off
were offered on the pad while patrol time was left). Decided the same night: under live command, once Command has
given orders, a drone on its pad may also end its mission and stay down; not yet flown. Still open: a bus hits Car1 parked at its
depot (pursuit-13, -16, -18); pursuit-16 froze for about four minutes, most likely in the simulator; pedestrians stand
still. The reports and records: `results/nav-team-airsim-20261212-*-pursuit-*`.

## The other towns, night of 2026-12-12 to 12-13

The first live flights outside Town10HD, run unattended without the model servers: in each of Town01-05, CarlaAir in
that town, Car1's lanes exported from CARLA, a speed test at 10, 12 and 14 m/s, and a 10-minute live team (two drones,
Car1) on the rule policy. What had to change first:

- **Every other town's spawn has something on it** (within 2 m of AirSim's zero: 0.5 m tall in Town01, 2.2 m in
  Town02 and Town05, 11.3 m in Town04, 15.3 m in Town03), so the live flight's rule "pads at the spawn" now holds
  for Town10HD only; another town's mission gives its pads, and the drones are placed on them as every live drone is.
- **Town03-05's study pads are on roads** (0.1-1.2 m from one): fine on the mock, which has no traffic, but live the
  car's depot, the lane nearest the pads, put Car1 under the drones. The depot is now the nearest lane at least 12 m
  from every pad, and live copies of those missions (`live_patrol_town03/04/05.toml`) have pads found by a search:
  12+ m from any road, the column clear to 30 m, a clear speed-test line.
- The speed test takes `--pad`; the live car reads lanes from `AUV_LANES_DIR` until a town's lanes are frozen.

| Town | Speed test (10-14 m/s) | Drones, 10 min | Car1, 10 min |
|---|---|---|---|
| Town03 | measured, no contact | 4.1 km each, no contact | 2.4 km, no contact |
| Town02 | a contact with a cube at the pad at take-off | 4.2 km each, no contact | 0.6 km, no contact |
| Town05 | measured, no contact | 4.0 km each, no contact | a wall at 110 s |
| Town04 | measured, no contact | no contact; Drone1 held at 40.6 m, over the 40 m ceiling, its last 290 s | a wall, two cars, the road edge |
| Town01 | measured, no contact | Drone1 hit a house, a lamp and a tree where the map is clear; Drone2 never left its pad (its height read 2.8 m by the poll, 5.3 m by its take-off) | a pole |

Open: Town01's heights (most likely the ground under its pads is not the map's one ground height), the ceiling trap
at 8 m/s on Town04's tall buildings, and the live car in Town04 and Town05. The lanes and the new pads wait for a
freeze (v30). Reports: `results/towns-live/`.

## Pursuit takes in Town03 and Town02, 2026-12-13

The Town10HD demo flown in two other towns, unattended, with the model (llama3.3:70b, one server per drone on Vega):
the same timetable, from `scripts/live_orders.py` (pursue a moving car at 60 s; "Escort the pursued vehicle..." at
180 s; "Show of force..." at 300 s; "Everyone return home and land now." at 460 s), 900 s a take. The missions are
`live_command_town03` and `live_command_town02`: `team_command` with each town's places and pads off the road.
A clean take: no contact by any vehicle, every order carried out, both drones landed, Car1 back at its depot.

| Town | Takes | Clean | Three in a row |
|---|---|---|---|
| Town03 | 1-3 | 1, 2, 3 | yes (1-3) |
| Town02 | 1-9 | 4, 7, 8, 9 | yes (7-9) |

What the Town02 takes found, each fixed before the next take:

| Take | What happened | Cause | Fix |
|---|---|---|---|
| 1 | Car1 could not drive home | its one-way road network had gaps on curves (points 2.50-2.53 m apart, joined only up to 2.5 m): 71% of Town02 was one network | joins up to 3.0 m (`car_live.ALONG_MAX_M`); every town 99.7-100% one network |
| 2 | Car1 waited 859 s at a corner | a pedestrian (CarlaAir's walkers stand still) on the corner's sidewalk, in the strip straight ahead but off the route | walkers count only on the car's route |
| 1-2 | each drone "touched Cube47" | the sidewalk the pads stand on, named by its mesh | contacts with what CARLA's map calls ground (roads, sidewalks, ...) judged as ground |
| 3 | Car1 touched a fence and a pole | the 3.0 m joins also joined crossing lanes inside junctions: a U-turn onto the kerb | a lane joins the next only if that one runs within 60 deg of it |
| 5 | Drone2 pulled into Drone1 at its pad | Drone2 flew home along the row of pads, over Drone1 already landed; CarlaAir pulls a drone up into one passing over it | a way home over a teammate's pad comes in from the side |
| 6 | Drone2 held in the air for 425 s | it touched the free camera (CarlaAir's SpectatorPawn) and stayed against it | **open**: moving the camera from CARLA's API has no effect in CarlaAir |

Still open: in every Town02 take Drone2 brushes the free camera, which stands about 8 m from the pads, at 25 s (logged,
not judged: the camera is a simulator artifact); in take 7 Drone2 took off again 3 s after landing; the drones
mostly chose 5 m/s, and none chose 12. Reports: `results/towns-pursuit/`.

## Pursuit takes 2026-12-13 to 12-14: Town10HD, Town01, Town05, Town04

The same timetable (pursue at 60 s, escort at 180 s, show of force at 300 s, home at 460 s), unattended, with the
model (llama3.3:70b). From the night of 12-13 each vehicle had its own server on Vega, Car1 included (three on one
node). Every take's collisions are recorded, the autopilot traffic's too (`results/traffic-collisions/`): a stuck
autopilot vehicle is removed after 15 s against something, and the Microlino and the fire truck are not spawned.

A clean take here: no contact by any of our vehicles, both drones landed on their pads, Car1 back at its depot.
Whether each order was carried out is measured separately (below).

| Town | Takes | Clean | Three or more in a row |
|---|---|---|---|
| Town10HD | 19-43 | 19, 22-24, 27-30, 32-34, 36-37, 39, 42-43 | 22-24, 27-30, 32-34 |
| Town01 (pads moved to 32, 68) | 1-3 | 1, 2, 3 | yes (1-3) |
| Town05 (pads at -19, -23) | 1-3 | 1, 2, 3 | yes (1-3) |
| Town04 | 1-2 | none | stopped: its hills are not in the frozen map |

What the takes found, and what was done:

| Take | What happened | Fix |
|---|---|---|
| pursuit-20, -21 | Car1 touched a bus, then a Mustang coming up behind as it moved off | a vehicle's edges as points 1.5 m apart; Car1 yields before moving off (`fe97597`, `7240edb`) |
| pursuit-22 | Drone2 chose Drone1's side of a pursued car known only by the camera | each teammate's side shown then too (`e2d4c34`) |
| pursuit-25 | Car1 brushed roadside vegetation, cornering wide | **open**: a kinematic replay of the route stayed within 0.51 m, so it is CARLA's handling |
| pursuit-26 | Drone1's 12 m/s leg ran 8 m past its end, directly under Drone2, and CarlaAir pulled them together | a follow leg is checked again on the way against where the teammates are now (`50cceec`) |
| pursuit-28 | Drone1 chose, again and again, a side inside a building's clearance | the model is told which sides are clear now (`78142b4`) |
| town04-1 | a street light by Drone2's pad refused its take-off; it stayed "taking off" and Drone1 could not come home | a refused take-off goes back to the state before it; new pads (`f20a37c`) |
| town04-2 | Drone2 flew into a hillside at 18.7 m (not in the map); Car1 backed off 80 times into one guardrail | Car1 stops after 3 back-offs and tells its model why (`0c87fda`); the terrain: **open** |
| pursuit-31 | Drone1, left at 39.4 m between the top height and the ceiling, was refused every route home | v30 (`2c477b7`) |
| pursuit-32 | both drones landed and ended; Car1 held at its depot 460 s, until the 900 s stop | at its depot under command, Car1 may end its mission (`d292379`); takes now end when all are home |
| pursuit-34 | Drone2 held 30 follow steps (~120 s): a 12 m/s climb to 35-37 m ran past the 40 m ceiling | v31: the ceiling to 120 m, the floor kept (`2cea68f`) |
| pursuit-35 | Car1 moved off turning across a coupe passing on its left, 3.2 m off where it stood | the yield measured against its route for the next 8 m too (`129a680`) |
| pursuit-38 | side by side through a bend, a new route swung Car1 into a Cybertruck in the next lane; pressed 75 s | Car1 brakes rather than swing across a vehicle beside it (`a7e7024`) |
| pursuit-40 | both drones coming home at once to pads 4 m apart; Drone2 passed 0.9 m across and 13 m over Drone1, CarlaAir snapped them, and Drone1 never flew again | **open**: the across check compares planned times; 10 s of slack refused the ordinary last stretch home and was undone |
| pursuit-40, -41 | Car1 brushed a traffic sign (5 s) and a pole | **open** |

**Faster than 12 m/s, measured and refused.** The speed test of 12-14 (`results/speed-test-airsim-20261214-200622-s-fast2.md`),
on the same 80 m line as 12-12's:

| Commanded m/s | Run past the end m | Sideways, level and slanted legs m | Sideways, straight climb m |
|---|---|---|---|
| 12 (12-12) | 8.4 | 1.6 | 2.1 |
| 14 | 11.1 | 2.1 | 6.6 |
| 16 | 14.0 | 3.0 | 9.8 |

Routes keep 2 m from everything sideways; every kind of leg strays past that above 12 m/s, and the straight climbs
by 6-10 m. 18 and 20 m/s were not flown: at 16 the run past the end, 14 m, nearly used the line's 15 m to spare.

**The orders.** Measured each take (`aftertake`): Pursue was met by at least one vehicle in most takes; Escort (both
drones alongside the pursued car on opposite sides) was rarely held, at best 30% of its window (pursuit-39), and the
Show of force (both within 25 m from directions 120 deg or more apart) at best 18% (Town05). Return home was carried
out in every take but pursuit-26, pursuit-31, pursuit-40 and town04-1, each in the table above.

**Waiting for the model.** Each answer took about 15 s for a drone and 10 s for Car1, in every town. A drone that was
not asked ahead hovers meanwhile: in pursuit-34 Drone1 waited 139 s and Drone2 258 s of the 443 s before the home order.

## The master run, 2026-12-15: live command from the dashboard

**Video:** [AMES: Agentic Mission Execution System in CarlaAir | AI Drones and Car Team in a Live Pursuit](https://youtu.be/ZEElxZdM438)

### Rehearsal, the night before (takes 44-62)

Eight order plans flown in turn in Town10HD, unattended, one server per vehicle on Vega: split, relay, cutoff,
high_low, discreet, report, patrol_first and standard. 19 takes; 8 clean (47, 49, 51, 52, 55, 56, 58, 59). Take 49
(report) carried out every order, with the pursued vehicle in sight 87-88% of the time. The takes found five faults,
each fixed with a test:

| Take | What happened | Fix |
|---|---|---|
| pursuit-44 | Mid-corner, Car1 sped up still pointing the old way, ran 7 m wide and hit a pole | `ac6cc73`: the bend speed also counts the turn from where the car points |
| pursuit-45 | Drone2's agent stopped at 160 s when its chosen target was [x, y]; the take wrote no record | `edb7a6d`: a target given as coordinates names no place when words since the ask are weighed |
| pursuit-46 | A lane change 3 m ahead for 3.5 m across swung Car1 40 deg into a fixed object | `f4071e9`: lane changes go at least twice as far forward as across (27 deg at most), up to 12 m |
| pursuit-50 | Both drones followed T1 "over"; they met over it at 29 m and never landed | `471fca6`: over a pursued vehicle is one drone's place; the nearer keeps it, the other is told and chooses another side |
| (view) | With the v31 ceiling, the simulator's view sat 160 m over the pads | `4ca1ff9`: the view keeps its height under a 40 m ceiling |

Not fixed: a second drone contact (pursuit-53, while one drone flew to a point 100 m ahead of T1) and Car1's
touches at corners and close behind traffic (pursuit-48, 54, 57, 60-62).

### The master run (master-live-2)

No timetable: the team took off on the standing order to patrol until Command spoke, and every order after that was
given live from the top view's Command panel. Town10HD, CarlaAir quality High, 30 autopilot cars and 50 pedestrians,
llama3.3:70b with one server per vehicle on Vega (`live_serve.pbs`, three on one node), freeze v31.

| Mission time | Order (from the dashboard) | T1 in sight | What the team did |
|---|---|---|---|
| 0-188 s | (standing order: patrol) | - | Drones flew the patrol points, Car1 its own route |
| 188 s | Pursue the orange Carla Cola truck (T1) | 49% | Car1 closed in first (within 50 m 36%); Drone2 headed straight for it |
| 209 s | Follow, keep eyes on it at all times | 77% | Drone1 behind it at 20 m (within 50 m 68%), Drone2 on its right |
| 441 s | Escort, one on each side | 60% | All three chose its left side: escorted on one side only |
| 544 s | Surround, from every side | 57% | Drone1 right then over, Drone2 over then behind, Car1 ahead |
| 714 s | Follow, keep eyes on it at all times | 81% | Drone2 took the close follow from its right, 42 m median |
| 910 s | Surround, from every side | 69% | Four sides covered; all three at their closest in the run |
| 1106 s | Everyone return home and land now | - | Drone1 landed 74 s after, Drone2 80 s after, both 0.0 m from their pads; Car1 home |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../figures/master-run-dark.svg">
  <img alt="Master run: share of each live order's window with the pursued truck in sight, 49 to 81 percent" src="../figures/master-run-light.svg" width="100%">
</picture>

The chart is drawn from [`results/master-run/master-live-2-orders.json`](../results/master-run/master-live-2-orders.json) by
[`figures/make_master_run_chart.py`](../figures/make_master_run_chart.py).

No drone touched anything. Car1 scraped a pole and a building at 1078-1085 s, near the end of the last surround.
"In sight" is the share of the window with at least one vehicle having eyes on T1, from the record's pursuit track.

Record: [`master-run/nav-team-airsim-20261215-191238-master-live-2.md`](../results/master-run/nav-team-airsim-20261215-191238-master-live-2.md)
(raw: the `.jsonl.gz` beside it); every vehicle's collisions:
[`traffic-collisions/traffic-collisions-master-live-2.jsonl`](../results/traffic-collisions/traffic-collisions-master-live-2.jsonl).

A first try (master-live-1) was stopped at 217 s: the laptop's NVIDIA card was full with CarlaAir, the recording
and the top view together, and the autopilot traffic crashed in the lag. For the second, the recording (OBS) and the
browser ran on the laptop's Intel graphics, and the top view read the simulator once a second (`--period 1.0`).

## How to fly it

All three tabs in the `carlaAir` environment (the base Python has no `ollama`, `airsim` or `carla`):
1. CarlaAir: `.\CarlaAir.ps1 Town10HD`.
2. The top view: `python scripts/top_view.py`, at http://127.0.0.1:8765.
3. The flight:
   ```
   python scripts/nav_team.py --sim airsim --drones 2 --cars 1 --car-view none --command --policy ollama --ollama-host <one server per drone, from tools/vega.py hosts> --llm nav16k --think-s 0.5 --parallel --start-seed 2 --layers --layer-clear-first --book-flown-only --show-blocked --blocked-at answer --refusal-options --ahead-s 15 --speed-table --mission agentic_nav/missions/team_command.toml --stop-at-s 900 --block demo-command-1
   ```
4. Click a moving car, press **Pursue**, and send orders. The Pursue order itself now says it replaces the patrol.
   Unattended, `python scripts/live_orders.py --block <the flight's block> --pursue-at 60 --order 180 "<words>" ...`
   picks a moving car and sends the orders on a timetable, through the same command file.

The record keeps every command (`live.command.commands`) and the pursuit: picks, first sightings, eyes on, losses,
the seconds each vehicle had eyes on it, the camera reports, and its track (`live.command.pursuit`).

## Sources

- CARLA: A. Dosovitskiy, G. Ros, F. Codevilla, A. López, V. Koltun, "CARLA: An Open Urban Driving Simulator,"
  *CoRL 2017*, PMLR 78:1-16. The spectator and actors: [CARLA Python API](https://carla.readthedocs.io/en/latest/python_api/).
- AirSim: S. Shah, D. Dey, C. Lovett, A. Kapoor, "AirSim: High-Fidelity Visual and Physical Simulation for
  Autonomous Vehicles," *Field and Service Robotics*, 2017 ([arXiv:1705.05065](https://arxiv.org/abs/1705.05065)).
- The model: Llama Team, AI @ Meta, "The Llama 3 Herd of Models," 2024
  ([arXiv:2407.21783](https://arxiv.org/abs/2407.21783)); served with [Ollama](https://ollama.com).

---

[< 10. The team search](10-the-team-search.md) · [Account](../README.md)
