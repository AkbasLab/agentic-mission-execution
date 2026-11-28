# Findings

What the runs of Agentic Mission Execution showed, the surprising first. Each finding names the runs behind it;
the full story, in date order, is in the [chapters](README.md#the-story-chapter-by-chapter), and every run is listed in
[`results/RUNS.md`](results/RUNS.md) (159 runs: 102 MET, 53 NOT MET, 4 speed tests).

## About the model

1. **It patrols to the very edge of its battery, and never goes home by its own choice.** Asked to patrol for four
   hours, the 70B chose another place every time the battery ran low; it went home only when the guardian refused
   that place (all eight times on the mock, all six times live, 2026-11-14). Team drones still ended at 20-21 %
   against a 20 % reserve in run after run: the margin is the guardian's, not the model's.
2. **Four hours live in CarlaAir without one malformed reply** -- 322 asks, every one usable -- yet NOT MET: it
   touched a parked fire truck about nine minutes in, and the battery reached 18.6 % (2026-11-14, live).
3. **It charged 300 s every time**, the longest the tool allows, though the battery is full after about 160 s.
4. **It finished the mission early when the words allowed it.** Under Command's orders every team ended its patrol
   around 1,500-1,600 s of 1,650; all eight runs NOT MET. Once `finish_mission` was offered only after the patrol's
   end, all eight were MET (2026-11-19). Before that, an order of ours whose words and facts disagreed made all
   eight NOT MET: the drones followed the words.
5. **It flies at 5 m/s almost always**, whatever speeds it is offered; in one run a drone took 3 m/s for a 208 m leg
   on 27.7 % battery, the leg behind the NOT MET of 84724.
6. **Its bids say nothing about where it is -- and asking again makes them more alike.** Asked before take-off how
   costly each place would be for it, every drone in all five bidding runs gave one of two near-identical sets (P05
   0.4, P01 0.5 ... P13 0.8-0.9). Asked again after every charge, mid-patrol, with the drones in different places on
   different batteries, they bid 25 times: 25 of the run's 29 bids were one and the same set, and no drone changed
   its claim in four hours (84842, 2026-11-27). Allowed to change its bid in any reply, judged from where it is,
   no drone did, in 1,345 asks (84859, 2026-11-27): a bid, like a claim, is settled once made. The bid reads like the
   model's picture of the map, not of its situation.
7. **The order of the facts in its prompt changes its choices.** The same facts with the unchanging parts first made
   each answer 24 % faster but changed a third of the choices, and flown, the patrol was worse: fewer visits, a place
   left 38 minutes, nine times the fallbacks (replay 84171, 2026-11-25). Kept sorted.
8. **Claims are lopsided.** Told to divide the places, the first two drones claimed all eight, the other two claimed
   places not on the patrol, and P12 and P13 waited up to 27 minutes (84508); with bids, the same places were claimed
   twice in every start-2 run.

## About the team and its safety

9. **Every near-miss came from the safety net itself.** Two drones came 1.74 m apart because the guardian's own way
   home skipped the team's traffic check (v13 -> fixed in v14), and drones held over the pads because every way home
   ended 5 m over the pad -- the height a drone just taken off hovers at, 4 m away (84647, 84655 -> fixed in v19).
   Since v19, no two drones closer than 3.9 m.
10. **Battery misses were never the model's choice of place but the guardian's arithmetic**: a hold never counted
    against the battery (v13), a traffic wait not kept in hand (v15, v16, v18), a slow leg counted at 5 m/s and the
    way home's climb and descent left out (84724 -> v20). Each miss was below the reserve by 0.02-1.2 %.
11. **Cruising layers were the single best change**: drones may climb to 28 or 38 m and pass each other at
    different heights; +10 % visits, the shortest worst wait (730 s), a quarter fewer holds, four of four starts MET
    (84550, 84573, 84574, 84589).
12. **Paid thinking time halves the patrol.** Charging the model's 10 s per answer to the mission clock cut the
    visits from ~1,700 to ~850 in four hours: on real hardware the model's latency is a mission cost, not a detail.
13. **A model server per drone** made every answer ~10 s with no queueing (2.4 h of wall time for a 4 h mission);
    one server answering four at once changed the answers.

## About the setup

14. **Prompts were silently cut.** With bids, a drone's ask reached the servers' 8,192 tokens and the server dropped
    the system prompt with the tools' parameters 183-231 times a run; the model then answered `hold {"seconds": 30}`
    and fell back to the rule 75-97 times a run, against 1-9 without bids. Every bidding result up to 84756 was flown
    so. Freeze v21 gave the team runs a 16,384-token context: re-flown (84841, 84842), asks reached 8,879 tokens,
    none was cut, fallbacks fell to 2 and 9, and second answers from 18 % to 15 %. Both MET -- but neither run did
    better on the patrol than 84756 with its cut prompts (972 and 897 visits against 988; P13 waited up to 20 and 17
    minutes against 14): one run each, so not a measured effect.
15. **The drone runs past a waypoint the faster it flies** -- 1.4 m at 3 m/s, 2.5 m at 5, 5.3-5.8 m at 8 -- and cruises
    at about 95 % of what it is told (speed test, live, 2026-11-14); the static-obstacle check allows for it (v9).

## Known limits

- **A wait on the way home longer than the 40 s kept in hand.** Routes home from the far side share one 205 m leg into
  the pads, so a drone behind a teammate on it can wait ~60 s (84724). Replayed: allowing for it would cost ~0.67 %
  battery on 85 % of legs; left as it is.
- **Almost everything is on the mock.** Live in CarlaAir: single drones only. The mock flies the plan it is given and
  agrees with itself; it is not evidence about the real simulator.
- **One run per setting** in most comparisons: differences of a few percent are not measured effects.
