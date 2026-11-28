# 2. The model flies the mission

*2026-11-14 to 11-15.* One drone, the 70B choosing every step: the navigating agent, the four-hour patrol on the mock and live in CarlaAir, and the legs that stopped short (v10).

[< 1. The map and the first flights](01-the-map-and-the-first-flights.md) · [Account](../README.md) · [3. A team given one mission >](03-a-team-given-one-mission.md)

---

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


---

[< 1. The map and the first flights](01-the-map-and-the-first-flights.md) · [Account](../README.md) · [3. A team given one mission >](03-a-team-given-one-mission.md)
