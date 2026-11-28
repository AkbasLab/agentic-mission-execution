# 4. Command's orders

*2026-11-18 to 11-20.* Orders that arrive mid-mission, an order of ours that contradicted itself, the model finishing early, and Command's priority as a fact.

[< 3. A team given one mission](03-a-team-given-one-mission.md) · [Account](../README.md) · [5. Four-hour team patrols >](05-four-hour-team-patrols.md)

---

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


---

[< 3. A team given one mission](03-a-team-given-one-mission.md) · [Account](../README.md) · [5. Four-hour team patrols >](05-four-hour-team-patrols.md)
