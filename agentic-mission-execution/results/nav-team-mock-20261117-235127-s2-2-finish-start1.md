# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-17T23:51:25, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone2 at 2.85 s, Drone1 at 4.11 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 17 | 9 | 8 | 222 |
| P02 | 15 | 10 | 5 | 242 |
| P05 | 13 | 6 | 7 | 279 |
| P07 | 25 | 10 | 15 | 242 |
| P09 | 14 | 9 | 5 | 351 |
| P10 | 24 | 10 | 14 | 224 |
| P12 | 10 | 5 | 5 | 358 |
| P13 | 11 | 7 | 4 | 360 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 7559 | 21.2 | 1 | 77 | 1 | 0 | 76 | 67 at 5 m/s |
| Drone2 | 7442 | 21.4 | 1 | 76 | 1 | 0 | 75 | 65 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 241. Drones in the air are routed 10 m apart.

## What was said (151 messages)

| At s | From | To | Text |
|---|---|---|---|
| 9 | Drone2 | team | Drone2 going to P05 |
| 10 | Drone1 | team | Drone1 going to P01 |
| 39 | Drone2 | team | Drone2 going to P07 |
| 50 | Drone1 | team | Drone1 going to P02 |
| 52 | Drone2 | team | Drone2 going to P10 |
| 70 | Drone1 | team | Drone1 going to P09 |
| 70 | Drone2 | team | Drone2 going to P12 |
| 82 | Drone2 | team | Drone2 going to P13 |
| 95 | Drone1 | team | Drone1 going to P10 |
| 114 | Drone2 | team | Drone2 going to P09 |
| 120 | Drone1 | team | Drone1 going to P12 |
| 123 | Drone2 | team | Drone2 going to P01 |
| 132 | Drone1 | team | Drone1 going to P13 |
| 164 | Drone1 | team | Drone1 going to P09 |
| 165 | Drone2 | team | Drone2 going to P02 |
| 173 | Drone1 | team | Drone1 going to P10 |
| 185 | Drone2 | team | Drone2 going to P05 |
| 198 | Drone1 | team | Drone1 going to P07 |
| 216 | Drone1 | team | Drone1 going to P01 |
| 222 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 232 | Drone2 | team | Drone2 going to P07 |
| 245 | Drone2 | team | Drone2 going to P10 |
| 251 | Drone1 | team | Drone1 going to P02 |
| 263 | Drone2 | team | Drone2 going to P07 |
| 271 | Drone1 | team | Drone1 going to P05 |
| 281 | Drone2 | team | Drone2 going to P01 |
| 309 | Drone1 | team | Drone1 going to P07 |
| 317 | Drone2 | team | Drone2 going to P09 |
| 322 | Drone1 | team | Drone1 going to P10 |
| 340 | Drone1 | team | Drone1 going to P12 |
| 352 | Drone1 | team | Drone1 going to P13 |
| 361 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 384 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 391 | Drone2 | team | Drone2 going to P01 |
| 394 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 404 | Drone1 | team | Drone1 going to P09 |
| 413 | Drone1 | team | Drone1 going to P13 |
| 421 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 431 | Drone1 | team | Drone1 going to P02 |
| 433 | Drone2 | team | Drone2 going to P05 |
| 463 | Drone2 | team | Drone2 going to P07 |
| 464 | Drone1 | team | Drone1 going to P01 |
| 476 | Drone2 | team | Drone2 going to P10 |
| 484 | Drone1 | team | Drone1 going to P02 |
| 494 | Drone2 | team | Drone2 going to P07 |
| 504 | Drone1 | team | Drone1 going to P05 |
| 512 | Drone2 | team | Drone2 going to P10 |
| 530 | Drone2 | team | Drone2 going to P12 |
| 541 | Drone1 | team | Drone1 going to P07 |
| 542 | Drone2 | team | Drone2 going to P10 |
| 554 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 555 | Drone2 | team | Drone2 going to P09 |
| 564 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 574 | Drone1 | team | Drone1 going to P10 |
| 580 | Drone2 | team | Drone2 going to P13 |
| 588 | Drone2 | team | Drone2 going to P01 |
| 592 | Drone1 | team | Drone1 going to P12 |
| 605 | Drone1 | team | Drone1 going to P13 |
| 637 | Drone1 | team | Drone1 going to P09 |
| 639 | Drone2 | team | Drone2 going to P02 |
| 645 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 655 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 659 | Drone2 | team | Drone2 going to P05 |
| 665 | Drone1 | team | Drone1 going to P01 |
| 696 | Drone2 | team | Drone2 going to P07 |
| 707 | Drone1 | team | Drone1 going to P02 |
| 709 | Drone2 | team | Drone2 going to P10 |
| 727 | Drone1 | team | Drone1 going to P05 |
| 727 | Drone2 | team | Drone2 going to P07 |
| 745 | Drone2 | team | Drone2 going to P10 |
| 763 | Drone2 | team | Drone2 going to P12 |
| 765 | Drone1 | team | Drone1 going to P07 |
| 776 | Drone2 | team | Drone2 going to P09 |
| 778 | Drone1 | team | Drone1 going to P10 |
| 796 | Drone1 | team | Drone1 going to P07 |
| 811 | Drone2 | team | Drone2 going to P13 |
| 814 | Drone1 | team | Drone1 going to P10 |
| 820 | Drone2 | team | Drone2 going to P01 |
| 832 | Drone1 | team | Drone1 going to P07 |
| 850 | Drone1 | team | Drone1 going to P02 |
| 870 | Drone2 | team | Drone2 going to P05 |
| 892 | Drone1 | team | Drone1 going to P01 |
| 900 | Drone2 | team | Drone2 going to P07 |
| 912 | Drone1 | team | Drone1 going to P02 |
| 913 | Drone2 | team | Drone2 going to P10 |
| 931 | Drone2 | team | Drone2 going to P07 |
| 932 | Drone1 | team | Drone1 going to P05 |
| 949 | Drone2 | team | Drone2 going to P10 |
| 967 | Drone2 | team | Drone2 going to P07 |
| 969 | Drone1 | team | Drone1 going to P09 |
| 985 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 995 | Drone2 | team | Drone2 going to P01 |
| 1015 | Drone1 | team | Drone1 going to P13 |
| 1024 | Drone1 | team | Drone1 going to P12 |
| 1031 | Drone2 | team | Drone2 going to P02 |
| 1051 | Drone2 | team | Drone2 going to P05 |
| 1056 | Drone1 | team | Drone1 going to P10 |
| 1068 | Drone1 | team | Drone1 going to P07 |
| 1086 | Drone1 | team | Drone1 going to P01 |
| 1088 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 1098 | Drone2 | team | Drone2 going to P07 |
| 1111 | Drone2 | team | Drone2 going to P10 |
| 1122 | Drone1 | team | Drone1 going to P02 |
| 1129 | Drone2 | team | Drone2 going to P07 |
| 1142 | Drone1 | team | Drone1 going to P09 |
| 1147 | Drone2 | team | Drone2 going to P10 |
| 1165 | Drone2 | team | Drone2 going to P07 |
| 1167 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 1177 | Drone1 | team | Drone1 going to P13 |
| 1183 | Drone2 | team | Drone2 going to P10 |
| 1185 | Drone1 | team | Drone1 going to P09 |
| 1194 | Drone1 | team | Drone1 going to P01 |
| 1201 | Drone2 | team | Drone2 going to P12 |
| 1214 | Drone2 | team | Drone2 going to P13 |
| 1236 | Drone1 | team | Drone1 going to P02 |
| 1246 | Drone2 | team | Drone2 going to P09 |
| 1254 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 1256 | Drone1 | team | Drone1 going to P05 |
| 1264 | Drone2 | team | Drone2 going to P01 |
| 1293 | Drone1 | team | Drone1 going to P07 |
| 1306 | Drone1 | team | Drone1 going to P10 |
| 1306 | Drone2 | team | Drone2 going to P02 |
| 1324 | Drone1 | team | Drone1 going to P07 |
| 1326 | Drone2 | team | Drone2 going to P05 |
| 1342 | Drone1 | team | Drone1 going to P10 |
| 1360 | Drone1 | team | Drone1 going to P07 |
| 1364 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 1378 | Drone1 | team | Drone1 going to P10 |
| 1379 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 1389 | Drone2 | team | Drone2 going to P07 |
| 1396 | Drone1 | team | Drone1 going to P12 |
| 1402 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 1409 | Drone1 | team | Drone1 going to P13 |
| 1412 | Drone2 | team | Drone2 going to P10 |
| 1430 | Drone2 | team | Drone2 going to P12 |
| 1441 | Drone1 | team | Drone1 going to P09 |
| 1442 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone1 |
| 1449 | Drone1 | team | Drone1 going to P01 |
| 1452 | Drone2 | team | Drone2 going to P02 |
| 1491 | Drone1 | team | Drone1 going to P05 |
| 1503 | Drone2 | team | Drone2 going to P01 |
| 1521 | Drone1 | team | Drone1 going to P02 |
| 1523 | Drone2 | team | Drone2 going to P07 |
| 1558 | Drone2 | team | Drone2 going to P10 |
| 1559 | Drone1 | team | Drone1 going to P01 |
| 1576 | Drone2 | team | Drone2 going to P02 |
| 1576 | Drone2 | team | Drone2 returning home to charge |
| 1579 | Drone1 | team | Drone1 going to P02 |
| 1579 | Drone1 | team | Drone1 returning home to charge |
| 1623 | Drone1 | team | Drone1 is charging before finishing the mission |
| 1633 | Drone2 | team | Drone2 is charging before finishing the mission |

The model was asked 170 times: 1573.3 s in all, median 9.96 s, longest 10.46 s; 977347 tokens, the largest single choice 11857. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1933 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
