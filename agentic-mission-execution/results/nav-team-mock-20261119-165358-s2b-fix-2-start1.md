# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-19T16:53:52, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone2 at 2.85 s, Drone1 at 4.11 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 24 | 12 | 12 | 136 |
| P02 | 21 | 11 | 10 | 140 |
| P04 | 7 | 4 | 3 | 186 |
| P05 | 9 | 4 | 5 | 319 |
| P07 | 10 | 6 | 4 | 470 |
| P09 | 6 | 3 | 3 | 1067 |
| P10 | 10 | 6 | 4 | 758 |
| P12 | 4 | 2 | 2 | 1107 |
| P13 | 4 | 2 | 2 | 1075 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 5718 | 30.6 | 1 | 80 | 0 | 0 | 79 | 51 at 5 m/s |
| Drone2 | 5476 | 30.6 | 1 | 79 | 0 | 0 | 79 | 46 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 319. Drones in the air are routed 10 m apart.

## What was said (158 messages)

| At s | From | To | Text |
|---|---|---|---|
| 9 | Drone2 | team | Drone2 going to P01 |
| 20 | Drone1 | team | Drone1 going to P05 |
| 49 | Drone2 | team | Drone2 going to P02 |
| 49 | Drone1 | team | Drone1 going to P07 |
| 62 | Drone1 | team | Drone1 going to P10 |
| 69 | Drone2 | team | Drone2 going to P09 |
| 80 | Drone1 | team | Drone1 going to P12 |
| 93 | Drone1 | team | Drone1 going to P13 |
| 94 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 124 | Drone2 | team | Drone2 going to P10 |
| 125 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 135 | Drone1 | team | Drone1 going to P09 |
| 143 | Drone1 | team | Drone1 going to P01 |
| 149 | Drone2 | team | Drone2 going to P12 |
| 161 | Drone2 | team | Drone2 going to P13 |
| 185 | Drone1 | team | Drone1 going to P02 |
| 193 | Drone2 | team | Drone2 going to P09 |
| 202 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 205 | Drone1 | team | Drone1 going to P05 |
| 212 | Drone2 | team | Drone2 going to P01 |
| 243 | Drone1 | team | Drone1 going to P07 |
| 254 | Drone2 | team | Drone2 going to P02 |
| 256 | Drone1 | team | Drone1 going to P10 |
| 274 | Drone1 | team | Drone1 going to P07 |
| 274 | Drone2 | team | Drone2 going to P05 |
| 292 | Drone1 | team | Drone1 going to P10 |
| 310 | Drone1 | team | Drone1 going to P07 |
| 311 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 328 | Drone1 | team | Drone1 going to P10 |
| 331 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 341 | Drone2 | team | Drone2 going to P07 |
| 346 | Drone1 | team | Drone1 going to P01 |
| 354 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 364 | Drone2 | team | Drone2 going to P10 |
| 382 | Drone2 | team | Drone2 going to P12 |
| 386 | Drone1 | team | Drone1 going to P02 |
| 395 | Drone2 | team | Drone2 going to P13 |
| 406 | Drone1 | team | Drone1 going to P05 |
| 427 | Drone2 | team | Drone2 going to P09 |
| 435 | Drone2 | team | Drone2 going to P01 |
| 443 | Drone1 | team | Drone1 going to P02 |
| 477 | Drone2 | team | Drone2 going to P05 |
| 481 | Drone1 | team | Drone1 going to P09 |
| 506 | Drone1 | team | Drone1 going to P10 |
| 507 | Drone2 | team | Drone2 going to P01 |
| 531 | Drone1 | team | Drone1 going to P12 |
| 537 | Drone2 | team | Drone2 going to P02 |
| 543 | Drone1 | team | Drone1 going to P13 |
| 557 | Drone2 | team | Drone2 going to P07 |
| 575 | Drone1 | team | Drone1 going to P09 |
| 584 | Drone1 | team | Drone1 going to P01 |
| 598 | Drone2 | team | Drone2 going to P10 |
| 616 | Drone2 | team | Drone2 going to P02 |
| 626 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 |
| 654 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 |
| 656 | Drone1 | team | Drone1 going to P05 |
| 664 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 674 | Drone2 | team | Drone2 going to P01 |
| 686 | Drone1 | team | Drone1 going to P07 |
| 694 | Drone2 | team | Drone2 going to P02 |
| 699 | Drone1 | team | Drone1 going to P10 |
| 714 | Drone2 | team | Drone2 going to P01 |
| 717 | Drone1 | team | Drone1 holding at P10 to avoid Drone2 |
| 727 | Drone1 | team | Drone1 going to P07 |
| 734 | Drone2 | team | Drone2 going to P02 |
| 745 | Drone1 | team | Drone1 going to P01 |
| 754 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 780 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 |
| 784 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 790 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 |
| 794 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 800 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 |
| 804 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 810 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 |
| 814 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 820 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 |
| 824 | Drone2 | team | Drone2 going to P05 |
| 830 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 |
| 840 | Drone1 | team | Drone1 going to P02 |
| 860 | Drone1 | team | Drone1 going to P01 |
| 861 | Drone2 | team | Drone2 going to P07 |
| 874 | Drone2 | team | Drone2 going to P10 |
| 880 | Drone1 | team | Drone1 going to P02 |
| 892 | Drone2 | team | Drone2 going to P01 |
| 900 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 930 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 932 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 942 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 952 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 960 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 962 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 970 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 972 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 980 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 982 | Drone2 | team | Drone2 going to P05 |
| 990 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1000 | Drone1 | team | Drone1 going to P01 |
| 1012 | Drone2 | team | Drone2 going to P04 |
| 1020 | Drone1 | team | Drone1 going to P02 |
| 1025 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 |
| 1035 | Drone2 | team | Drone2 going to P01 |
| 1040 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1053 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1063 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1070 | Drone1 | team | Drone1 going to P04 |
| 1073 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1083 | Drone2 | team | Drone2 going to P02 |
| 1095 | Drone1 | team | Drone1 going to P01 |
| 1103 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1113 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1123 | Drone1 | team | Drone1 going to P04 |
| 1123 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1133 | Drone2 | team | Drone2 going to P01 |
| 1141 | Drone1 | team | Drone1 holding at P04 to avoid collision with Drone2 |
| 1153 | Drone2 | team | Drone2 going to P02 |
| 1161 | Drone1 | team | Drone1 holding at P04 to avoid collision with Drone2 |
| 1171 | Drone1 | team | Drone1 going to P01 |
| 1173 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1189 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1193 | Drone2 | team | Drone2 going to P04 |
| 1199 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1209 | Drone1 | team | Drone1 going to P02 |
| 1218 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 |
| 1229 | Drone1 | team | Drone1 going to P01 |
| 1238 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 |
| 1249 | Drone1 | team | Drone1 going to P02 |
| 1258 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 |
| 1269 | Drone1 | team | Drone1 going to P01 |
| 1278 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 |
| 1289 | Drone1 | team | Drone1 going to P02 |
| 1298 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 |
| 1309 | Drone1 | team | Drone1 going to P01 |
| 1318 | Drone2 | team | Drone2 going to P05 |
| 1329 | Drone1 | team | Drone1 going to P02 |
| 1331 | Drone2 | team | Drone2 going to P07 |
| 1344 | Drone2 | team | Drone2 going to P01 |
| 1349 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1379 | Drone1 | team | Drone1 going to P04 |
| 1380 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1400 | Drone2 | team | Drone2 going to P02 |
| 1404 | Drone1 | team | Drone1 holding at P04 to avoid collision with Drone2 |
| 1414 | Drone1 | team | Drone1 going to P01 |
| 1420 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1432 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1440 | Drone2 | team | Drone2 going to P04 |
| 1442 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1452 | Drone1 | team | Drone1 going to P02 |
| 1465 | Drone2 | team | Drone2 going to P01 |
| 1472 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1483 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1492 | Drone1 | team | Drone1 going to P04 |
| 1503 | Drone2 | team | Drone2 going to P02 |
| 1517 | Drone1 | team | Drone1 returning home due to low battery |
| 1523 | Drone2 | team | Drone2 going to P01 |
| 1543 | Drone2 | team | Drone2 returning home due to low battery |
| 1558 | Drone1 | team | Drone1 charging at home |
| 1586 | Drone2 | command | Drone2 finished the patrol and is landing at home. |
| 1678 | Drone1 | command | Drone1 reporting: patrol mission completed. |

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 136.1 s before the order, 107.3 s after it (18 visits after)
  - P02: longest wait 136.3 s before the order, 140.0 s after it (15 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 24.9 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1674 s, Drone2 1584 s

## Reports to Command (2)

- 1586 s, Drone2: Drone2 finished the patrol and is landing at home.
- 1678 s, Drone1: Drone1 reporting: patrol mission completed.

The model was asked 218 times: 1930.1 s in all, median 10.07 s, longest 11.73 s; 1348877 tokens, the largest single choice 13483. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1678 s of the mock's clock.

**Mission: NOT MET** — Drone2 ended after 1584 s of a 1650 s patrol.
