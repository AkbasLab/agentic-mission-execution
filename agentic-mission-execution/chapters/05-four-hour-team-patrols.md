# 5. Four-hour team patrols

*2026-11-20 to 11-23.* Two and four drones for four hours: battery margins under 1 %, a 1.74 m near-miss, the model's thinking time paid, a server per drone (v13-v16).

[< 4. Command's orders](04-commands-orders.md) · [Account](../README.md) · [6. Cutting the wasted asks >](06-cutting-the-wasted-asks.md)

---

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


---

[< 4. Command's orders](04-commands-orders.md) · [Account](../README.md) · [6. Cutting the wasted asks >](06-cutting-the-wasted-asks.md)
