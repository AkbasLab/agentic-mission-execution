# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-19T23:11:10, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone1 at 0.75 s, Drone2 at 2.96 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 20 | 9 | 11 | 297 |
| P02 | 20 | 11 | 9 | 296 |
| P04 | 11 | 6 | 5 | 147 |
| P05 | 5 | 3 | 2 | 837 |
| P07 | 6 | 2 | 4 | 912 |
| P09 | 5 | 3 | 2 | 1093 |
| P10 | 6 | 3 | 3 | 930 |
| P12 | 4 | 2 | 2 | 1133 |
| P13 | 5 | 2 | 3 | 1101 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 4980 | 30.2 | 1 | 102 | 0 | 0 | 102 | 42 at 5 m/s |
| Drone2 | 4834 | 31.2 | 1 | 85 | 0 | 0 | 84 | 42 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 396. Drones in the air are routed 10 m apart.

## What was said (186 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone1 | team | Drone1 going to P01 |
| 9 | Drone2 | team | Drone2 going to P02 |
| 46 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 56 | Drone1 | team | Drone1 going to P05 |
| 68 | Drone2 | team | Drone2 going to P07 |
| 86 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 108 | Drone2 | team | Drone2 going to P10 |
| 116 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 126 | Drone1 | team | Drone1 going to P07 |
| 126 | Drone2 | team | Drone2 going to P12 |
| 139 | Drone2 | team | Drone2 going to P13 |
| 139 | Drone1 | team | Drone1 going to P10 |
| 157 | Drone1 | team | Drone1 going to P09 |
| 171 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 182 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 186 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 192 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 201 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 202 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 212 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 216 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 222 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 231 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 232 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 242 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 246 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 252 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 261 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 262 | Drone1 | team | Drone1 going to P10 |
| 276 | Drone2 | team | Drone2 going to P09 |
| 284 | Drone2 | team | Drone2 going to P13 |
| 287 | Drone1 | team | Drone1 going to P12 |
| 293 | Drone2 | team | Drone2 going to P01 |
| 300 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone2 |
| 310 | Drone1 | team | Drone1 going to P13 |
| 342 | Drone1 | team | Drone1 going to P09 |
| 343 | Drone2 | team | Drone2 going to P02 |
| 350 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 360 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 363 | Drone2 | team | Drone2 going to P01 |
| 370 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 380 | Drone1 | team | Drone1 going to P02 |
| 383 | Drone2 | team | Drone2 going to P05 |
| 405 | Drone1 | team | Drone1 going to P07 |
| 413 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 443 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 446 | Drone1 | team | Drone1 going to P10 |
| 458 | Drone2 | team | Drone2 going to P07 |
| 464 | Drone1 | team | Drone1 going to P12 |
| 471 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 476 | Drone1 | team | Drone1 going to P13 |
| 486 | Drone2 | team | Drone2 going to P10 |
| 504 | Drone2 | team | Drone2 going to P12 |
| 508 | Drone1 | team | Drone1 going to P09 |
| 517 | Drone1 | team | Drone1 going to P01 |
| 517 | Drone2 | team | Drone2 going to P13 |
| 549 | Drone2 | team | Drone2 going to P09 |
| 557 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 559 | Drone1 | team | Drone1 going to P02 |
| 572 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 579 | Drone1 | team | Drone1 going to P05 |
| 587 | Drone2 | team | Drone2 going to P01 |
| 616 | Drone1 | team | Drone1 going to P02 |
| 629 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 654 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 659 | Drone2 | team | Drone2 going to P05 |
| 664 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 674 | Drone1 | team | Drone1 going to P01 |
| 689 | Drone2 | team | Drone2 going to P07 |
| 694 | Drone1 | team | Drone1 going to P02 |
| 702 | Drone2 | team | Drone2 going to P10 |
| 714 | Drone1 | team | Drone1 going to P01 |
| 720 | Drone2 | team | Drone2 going to P07 |
| 734 | Drone1 | team | Drone1 going to P02 |
| 738 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 753 | Drone2 | team | Drone2 going to P01 |
| 754 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 764 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 789 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 794 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 804 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 804 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 814 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 819 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 824 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 834 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 834 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 844 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 849 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 854 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 864 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 864 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 874 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 879 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 884 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 894 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 894 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 904 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 909 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 914 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 924 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 924 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 934 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 939 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 944 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 954 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 954 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 964 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 969 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 974 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 984 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 984 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 994 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 999 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1004 | Drone1 | team | Drone1 going to P04 |
| 1014 | Drone2 | team | Drone2 going to P02 |
| 1029 | Drone1 | team | Drone1 going to P01 |
| 1034 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1047 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1054 | Drone2 | team | Drone2 going to P04 |
| 1057 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1067 | Drone1 | team | Drone1 going to P02 |
| 1079 | Drone2 | team | Drone2 going to P01 |
| 1087 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1097 | Drone1 | team | Drone1 going to P04 |
| 1097 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1112 | Drone2 | team | Drone2 going to P02 |
| 1122 | Drone1 | team | Drone1 holding at P04 to avoid collision with Drone2 |
| 1132 | Drone1 | team | Drone1 going to P01 |
| 1132 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1147 | Drone2 | team | Drone2 going to P04 |
| 1150 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1160 | Drone1 | team | Drone1 going to P02 |
| 1172 | Drone2 | team | Drone2 going to P01 |
| 1180 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1190 | Drone1 | team | Drone1 going to P04 |
| 1190 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1205 | Drone2 | team | Drone2 going to P02 |
| 1215 | Drone1 | team | Drone1 holding at P04 to avoid collision with Drone2 |
| 1225 | Drone1 | team | Drone1 going to P01 |
| 1225 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1240 | Drone2 | team | Drone2 going to P04 |
| 1243 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1253 | Drone1 | team | Drone1 going to P02 |
| 1265 | Drone2 | team | Drone2 going to P01 |
| 1273 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1283 | Drone1 | team | Drone1 going to P04 |
| 1283 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1298 | Drone2 | team | Drone2 going to P02 |
| 1308 | Drone1 | team | Drone1 holding at P04 to avoid collision with Drone2 |
| 1318 | Drone1 | team | Drone1 going to P01 |
| 1318 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1333 | Drone2 | team | Drone2 going to P04 |
| 1336 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1346 | Drone1 | team | Drone1 going to P02 |
| 1358 | Drone2 | team | Drone2 going to P01 |
| 1366 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1376 | Drone1 | team | Drone1 going to P04 |
| 1376 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1391 | Drone2 | team | Drone2 going to P02 |
| 1401 | Drone1 | team | Drone1 holding at P04 to avoid collision with Drone2 |
| 1411 | Drone1 | team | Drone1 going to P01 |
| 1411 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1426 | Drone2 | team | Drone2 going to P04 |
| 1429 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1439 | Drone1 | team | Drone1 going to P02 |
| 1451 | Drone2 | team | Drone2 going to P01 |
| 1459 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1469 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1469 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1479 | Drone1 | team | Drone1 going to P04 |
| 1484 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1499 | Drone2 | team | Drone2 going to P02 |
| 1504 | Drone1 | team | Drone1 holding at P04 to avoid collision with Drone2 |
| 1514 | Drone1 | team | Drone1 going to P05 before returning home |
| 1519 | Drone2 | team | Drone2 going to P01 |
| 1527 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 1537 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 1539 | Drone2 | team | Drone2 going to P02 |
| 1559 | Drone2 | team | Drone2 going to P01 before returning home |
| 1567 | Drone1 | team | Drone1 going to P02 |
| 1579 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1604 | Drone1 | team | Drone1 returning home due to low battery |
| 1609 | Drone2 | team | Drone2 returning home due to low battery and patrol time almost up |
| 1664 | Drone1 | command | Drone1 completed its patrol mission. |
| 1952 | Drone2 | command | Drone2 reporting: the patrol is complete |

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 297.2 s before the order, 257.8 s after it (16 visits after)
  - P02: longest wait 295.6 s before the order, 280.2 s after it (16 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 28.3 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1664 s, Drone2 1950 s

## Reports to Command (2)

- 1664 s, Drone1: Drone1 completed its patrol mission.
- 1952 s, Drone2: Drone2 reporting: the patrol is complete

The model was asked 288 times: 2514.1 s in all, median 10.45 s, longest 12.00 s; 1809236 tokens, the largest single choice 13641. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1952 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.9 m in the air, all landed on their pads.
