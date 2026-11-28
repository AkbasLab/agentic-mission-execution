# 3. A team given one mission

*2026-11-15 to 11-17.* Several drones, each its own agent, given the same words: the team radio, keeping apart, and the two faults the model's first team flight found (v11, v12).

[< 2. The model flies the mission](02-the-model-flies-the-mission.md) · [Account](../README.md) · [4. Command's orders >](04-commands-orders.md)

---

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


---

[< 2. The model flies the mission](02-the-model-flies-the-mission.md) · [Account](../README.md) · [4. Command's orders >](04-commands-orders.md)
