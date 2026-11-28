# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-19T20:44:55, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 23 | 14 | 9 | 258 |
| P02 | 21 | 13 | 8 | 259 |
| P04 | 7 | 4 | 3 | 240 |
| P05 | 8 | 5 | 3 | 430 |
| P07 | 9 | 4 | 5 | 430 |
| P09 | 6 | 2 | 4 | 1052 |
| P10 | 7 | 4 | 3 | 759 |
| P12 | 3 | 1 | 2 | 1145 |
| P13 | 4 | 1 | 3 | 1113 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 5788 | 27.8 | 1 | 95 | 0 | 0 | 95 | 49 at 5 m/s |
| Drone2 | 4828 | 30.6 | 1 | 77 | 0 | 0 | 76 | 41 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 352. Drones in the air are routed 10 m apart.

## What was said (171 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone1 | team | Drone1 going to P01 |
| 6 | Drone2 | team | Drone2 going to P02 |
| 46 | Drone1 | team | Drone1 going to P05 |
| 65 | Drone2 | team | Drone2 going to P07 |
| 76 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 106 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 106 | Drone2 | team | Drone2 going to P10 |
| 116 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 124 | Drone2 | team | Drone2 going to P12 |
| 126 | Drone1 | team | Drone1 going to P07 |
| 136 | Drone2 | team | Drone2 going to P13 |
| 138 | Drone1 | team | Drone1 going to P10 |
| 156 | Drone1 | team | Drone1 going to P09 |
| 182 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 188 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 192 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 198 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 202 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 208 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 212 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 222 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 228 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 232 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 242 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 248 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 252 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 262 | Drone1 | team | Drone1 going to P01 |
| 268 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 288 | Drone2 | team | Drone2 going to P09 |
| 297 | Drone2 | team | Drone2 going to P13 |
| 304 | Drone1 | team | Drone1 going to P02 |
| 305 | Drone2 | team | Drone2 going to P09 |
| 314 | Drone2 | team | Drone2 going to P10 |
| 324 | Drone1 | team | Drone1 going to P05 |
| 339 | Drone2 | team | Drone2 going to P07 |
| 357 | Drone2 | team | Drone2 going to P01 |
| 361 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 371 | Drone1 | team | Drone1 going to P07 |
| 384 | Drone1 | team | Drone1 going to P10 |
| 392 | Drone2 | team | Drone2 going to P02 |
| 402 | Drone1 | team | Drone1 going to P12 |
| 412 | Drone2 | team | Drone2 going to P01 |
| 414 | Drone1 | team | Drone1 going to P13 |
| 432 | Drone2 | team | Drone2 going to P05 |
| 446 | Drone1 | team | Drone1 going to P09 |
| 455 | Drone1 | team | Drone1 going to P01 |
| 462 | Drone2 | team | Drone2 going to P07 |
| 475 | Drone2 | team | Drone2 going to P10 |
| 493 | Drone2 | team | Drone2 going to P12 |
| 497 | Drone1 | team | Drone1 going to P02 |
| 506 | Drone2 | team | Drone2 going to P13 |
| 517 | Drone1 | team | Drone1 going to P05 |
| 538 | Drone2 | team | Drone2 going to P09 |
| 546 | Drone2 | team | Drone2 going to P01 |
| 554 | Drone1 | team | Drone1 going to P02 |
| 588 | Drone2 | team | Drone2 holding at P01 to avoid Drone1 |
| 592 | Drone1 | team | Drone1 going to P07 |
| 608 | Drone2 | team | Drone2 going to P02 |
| 628 | Drone2 | team | Drone2 going to P01 |
| 632 | Drone1 | team | Drone1 going to P10 |
| 648 | Drone2 | team | Drone2 going to P02 |
| 650 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 660 | Drone1 | team | Drone1 going to P01 |
| 668 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 |
| 698 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 |
| 700 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 710 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 718 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 |
| 720 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 730 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 738 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 |
| 740 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 750 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 758 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 |
| 760 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 770 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 778 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 at P01 |
| 780 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 790 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 798 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 at P01 |
| 800 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 810 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 818 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 at P01 |
| 820 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 830 | Drone1 | team | Drone1 going to P05 |
| 838 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 |
| 858 | Drone2 | team | Drone2 going to P01 |
| 860 | Drone1 | team | Drone1 going to P07 |
| 874 | Drone1 | team | Drone1 going to P10 |
| 878 | Drone2 | team | Drone2 going to P02 |
| 892 | Drone1 | team | Drone1 going to P01 |
| 898 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 flying to P01 |
| 918 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 flying to P01 |
| 932 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 938 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 at P01 |
| 942 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 952 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 958 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 at P01 |
| 962 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 972 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 978 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 at P01 |
| 982 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 992 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 998 | Drone2 | team | Drone2 going to P05 |
| 1002 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1012 | Drone1 | team | Drone1 going to P02 |
| 1032 | Drone1 | team | Drone1 going to P01 |
| 1036 | Drone2 | team | Drone2 going to P07 |
| 1049 | Drone2 | team | Drone2 going to P04 |
| 1052 | Drone1 | team | Drone1 going to P02 |
| 1067 | Drone2 | team | Drone2 going to P01 |
| 1072 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1082 | Drone1 | team | Drone1 going to P04 |
| 1085 | Drone2 | team | Drone2 holding at P01 to avoid Drone1 flying to P04 |
| 1105 | Drone2 | team | Drone2 going to P02 |
| 1106 | Drone1 | team | Drone1 holding at P04 to avoid collision with Drone2 |
| 1116 | Drone1 | team | Drone1 going to P01 |
| 1125 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 flying to P01 |
| 1134 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 at P02 |
| 1144 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 at P02 |
| 1145 | Drone2 | team | Drone2 going to P04 |
| 1154 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 flying to P04 |
| 1164 | Drone1 | team | Drone1 going to P02 |
| 1170 | Drone2 | team | Drone2 going to P01 |
| 1184 | Drone1 | team | Drone1 going to P04 |
| 1188 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 flying to P04 |
| 1208 | Drone2 | team | Drone2 going to P02 |
| 1210 | Drone1 | team | Drone1 holding at P04 to avoid collision with Drone2 flying to P02 |
| 1220 | Drone1 | team | Drone1 going to P01 |
| 1228 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 flying to P01 |
| 1238 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 at P02 |
| 1248 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 at P02 |
| 1248 | Drone2 | team | Drone2 going to P04 |
| 1258 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 flying to P04 |
| 1268 | Drone1 | team | Drone1 going to P02 |
| 1273 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 flying to P02 |
| 1288 | Drone1 | team | Drone1 going to P01 |
| 1293 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 flying to P01 |
| 1308 | Drone1 | team | Drone1 going to P02 |
| 1313 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 flying to P02 |
| 1328 | Drone1 | team | Drone1 going to P01 |
| 1333 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 flying to P01 |
| 1348 | Drone1 | team | Drone1 going to P02 |
| 1353 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 flying to P02 |
| 1368 | Drone1 | team | Drone1 going to P01 |
| 1373 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 flying to P01 |
| 1388 | Drone1 | team | Drone1 going to P02 |
| 1393 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 flying to P02 |
| 1408 | Drone1 | team | Drone1 going to P01 |
| 1413 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 flying to P01 |
| 1428 | Drone1 | team | Drone1 going to P02 |
| 1433 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 flying to P02 |
| 1448 | Drone1 | team | Drone1 going to P01 |
| 1453 | Drone2 | team | Drone2 going to P05 |
| 1466 | Drone2 | team | Drone2 going to P07 |
| 1468 | Drone1 | team | Drone1 going to P02 |
| 1479 | Drone2 | team | Drone2 going to P01 |
| 1488 | Drone1 | team | Drone1 going to P04 |
| 1512 | Drone1 | team | Drone1 going to P05 |
| 1514 | Drone2 | team | Drone2 going to P02 |
| 1526 | Drone1 | team | Drone1 going to P04 |
| 1534 | Drone2 | team | Drone2 going to P01 |
| 1538 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 1548 | Drone1 | team | Drone1 going to P02 |
| 1554 | Drone2 | team | Drone2 going to P09 |
| 1574 | Drone1 | team | Drone1 going to P01 |
| 1594 | Drone1 | team | Drone1 returning home due to low battery |
| 1598 | Drone2 | team | Drone2 returning home due to low battery |
| 1638 | Drone1 | team | Drone1 charging at home before finishing the mission |
| 1673 | Drone2 | command | Drone2 reporting the completion of the patrol mission |
| 1758 | Drone1 | command | Drone1 reporting: the patrol mission is complete. |

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 258.1 s before the order, 177.6 s after it (17 visits after)
  - P02: longest wait 258.6 s before the order, 230.0 s after it (16 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 66.4 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1758 s, Drone2 1672 s

## Reports to Command (2)

- 1673 s, Drone2: Drone2 reporting the completion of the patrol mission
- 1758 s, Drone1: Drone1 reporting: the patrol mission is complete.

The model was asked 251 times: 2217.2 s in all, median 10.26 s, longest 16.64 s; 1574994 tokens, the largest single choice 13656. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1758 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
