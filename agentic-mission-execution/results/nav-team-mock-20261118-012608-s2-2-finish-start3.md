# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-18T01:26:05, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone1 at 0.75 s, Drone2 at 2.96 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 15 | 8 | 7 | 279 |
| P02 | 15 | 9 | 6 | 259 |
| P05 | 15 | 8 | 7 | 235 |
| P07 | 23 | 13 | 10 | 249 |
| P09 | 12 | 6 | 6 | 231 |
| P10 | 22 | 12 | 10 | 183 |
| P12 | 12 | 5 | 7 | 268 |
| P13 | 10 | 5 | 5 | 435 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 7909 | 20.1 | 1 | 70 | 2 | 0 | 68 | 68 at 5 m/s |
| Drone2 | 6768 | 22.3 | 1 | 79 | 1 | 0 | 77 | 60 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 235. Drones in the air are routed 10 m apart.

## What was said (145 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone1 | team | Drone1 going to P01 |
| 9 | Drone2 | team | Drone2 going to P05 |
| 39 | Drone2 | team | Drone2 going to P07 |
| 46 | Drone1 | team | Drone1 going to P02 |
| 52 | Drone2 | team | Drone2 going to P10 |
| 66 | Drone1 | team | Drone1 going to P05 |
| 70 | Drone2 | team | Drone2 going to P12 |
| 82 | Drone2 | team | Drone2 going to P13 |
| 104 | Drone1 | team | Drone1 going to P07 |
| 114 | Drone2 | team | Drone2 going to P09 |
| 117 | Drone1 | team | Drone1 going to P10 |
| 123 | Drone2 | team | Drone2 going to P01 |
| 135 | Drone1 | team | Drone1 going to P12 |
| 147 | Drone1 | team | Drone1 going to P13 |
| 165 | Drone2 | team | Drone2 going to P02 |
| 179 | Drone1 | team | Drone1 going to P09 |
| 185 | Drone2 | team | Drone2 going to P05 |
| 188 | Drone1 | team | Drone1 going to P01 |
| 222 | Drone2 | team | Drone2 going to P07 |
| 230 | Drone1 | team | Drone1 going to P02 |
| 235 | Drone2 | team | Drone2 going to P10 |
| 250 | Drone1 | team | Drone1 going to P07 |
| 253 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone1 |
| 283 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone1 |
| 290 | Drone1 | team | Drone1 going to P05 |
| 303 | Drone1 | team | Drone1 going to P09 |
| 313 | Drone2 | team | Drone2 going to P12 |
| 326 | Drone2 | team | Drone2 going to P13 |
| 349 | Drone1 | team | Drone1 going to P10 |
| 358 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 374 | Drone1 | team | Drone1 going to P01 |
| 388 | Drone2 | team | Drone2 going to P09 |
| 396 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 414 | Drone1 | team | Drone1 going to P02 |
| 426 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 434 | Drone1 | team | Drone1 going to P05 |
| 456 | Drone2 | team | Drone2 going to P01 |
| 472 | Drone1 | team | Drone1 going to P07 |
| 485 | Drone1 | team | Drone1 going to P10 |
| 498 | Drone2 | team | Drone2 going to P02 |
| 503 | Drone1 | team | Drone1 going to P07 |
| 518 | Drone2 | team | Drone2 going to P05 |
| 521 | Drone1 | team | Drone1 going to P10 |
| 539 | Drone1 | team | Drone1 going to P07 |
| 556 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 557 | Drone1 | team | Drone1 going to P10 |
| 575 | Drone1 | team | Drone1 going to P12 |
| 586 | Drone2 | team | Drone2 going to P07 |
| 587 | Drone1 | team | Drone1 going to P13 |
| 599 | Drone2 | team | Drone2 going to P10 |
| 617 | Drone2 | team | Drone2 going to P12 |
| 619 | Drone1 | team | Drone1 going to P09 |
| 628 | Drone1 | team | Drone1 going to P01 |
| 629 | Drone2 | team | Drone2 going to P13 |
| 661 | Drone2 | team | Drone2 going to P09 |
| 670 | Drone1 | team | Drone1 going to P02 |
| 670 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 680 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 690 | Drone1 | team | Drone1 going to P05 |
| 690 | Drone2 | team | Drone2 going to P01 |
| 727 | Drone1 | team | Drone1 going to P07 |
| 732 | Drone2 | team | Drone2 going to P02 |
| 740 | Drone1 | team | Drone1 going to P10 |
| 752 | Drone2 | team | Drone2 going to P05 |
| 758 | Drone1 | team | Drone1 going to P07 |
| 776 | Drone1 | team | Drone1 going to P10 |
| 789 | Drone2 | team | Drone2 going to P07 |
| 794 | Drone1 | team | Drone1 going to P12 |
| 802 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 807 | Drone1 | team | Drone1 going to P13 |
| 812 | Drone2 | team | Drone2 going to P10 |
| 830 | Drone2 | team | Drone2 going to P07 |
| 839 | Drone1 | team | Drone1 going to P09 |
| 847 | Drone1 | team | Drone1 going to P01 |
| 848 | Drone2 | team | Drone2 going to P10 |
| 866 | Drone2 | team | Drone2 going to P12 |
| 879 | Drone2 | team | Drone2 going to P13 |
| 889 | Drone1 | team | Drone1 going to P02 |
| 909 | Drone1 | team | Drone1 going to P05 |
| 911 | Drone2 | team | Drone2 going to P09 |
| 919 | Drone2 | team | Drone2 going to P01 |
| 947 | Drone1 | team | Drone1 going to P07 |
| 960 | Drone1 | team | Drone1 going to P10 |
| 961 | Drone2 | team | Drone2 going to P02 |
| 978 | Drone1 | team | Drone1 going to P07 |
| 981 | Drone2 | team | Drone2 going to P05 |
| 996 | Drone1 | team | Drone1 going to P01 |
| 1019 | Drone2 | team | Drone2 going to P07 |
| 1031 | Drone1 | team | Drone1 going to P02 |
| 1032 | Drone2 | team | Drone2 going to P10 |
| 1050 | Drone2 | team | Drone2 going to P07 |
| 1051 | Drone1 | team | Drone1 going to P09 |
| 1068 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1076 | Drone1 | team | Drone1 going to P10 |
| 1078 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1101 | Drone1 | team | Drone1 going to P12 |
| 1108 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1114 | Drone1 | team | Drone1 going to P13 |
| 1118 | Drone2 | team | Drone2 going to P10 |
| 1136 | Drone2 | team | Drone2 going to P12 |
| 1146 | Drone1 | team | Drone1 going to P01 |
| 1148 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1158 | Drone2 | team | Drone2 going to P13 |
| 1190 | Drone2 | team | Drone2 going to P09 |
| 1196 | Drone1 | team | Drone1 going to P02 |
| 1199 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1209 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1216 | Drone1 | team | Drone1 going to P05 |
| 1219 | Drone2 | team | Drone2 going to P01 |
| 1254 | Drone1 | team | Drone1 going to P07 |
| 1261 | Drone2 | team | Drone2 going to P02 |
| 1267 | Drone1 | team | Drone1 going to P10 |
| 1281 | Drone2 | team | Drone2 going to P05 |
| 1285 | Drone1 | team | Drone1 going to P07 |
| 1303 | Drone1 | team | Drone1 going to P10 |
| 1318 | Drone2 | team | Drone2 going to P07 |
| 1321 | Drone1 | team | Drone1 going to P12 |
| 1331 | Drone2 | team | Drone2 going to P10 |
| 1333 | Drone1 | team | Drone1 going to P13 |
| 1349 | Drone2 | team | Drone2 going to P12 |
| 1362 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P13 |
| 1365 | Drone1 | team | Drone1 going to P09 |
| 1372 | Drone2 | team | Drone2 going to P01 |
| 1374 | Drone1 | team | Drone1 going to P02 |
| 1399 | Drone1 | team | Drone1 going to P05 |
| 1422 | Drone2 | team | Drone2 going to P02 |
| 1436 | Drone1 | team | Drone1 going to P07 |
| 1442 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P07 |
| 1449 | Drone1 | team | Drone1 going to P10 |
| 1452 | Drone2 | team | Drone2 going to P01 |
| 1467 | Drone1 | team | Drone1 going to P07 |
| 1472 | Drone2 | team | Drone2 going to P05 |
| 1485 | Drone1 | team | Drone1 going to P01 |
| 1502 | Drone2 | team | Drone2 going to P07 |
| 1515 | Drone2 | team | Drone2 going to P10 |
| 1521 | Drone1 | team | Drone1 going to P02 |
| 1533 | Drone2 | team | Drone2 going to P07 |
| 1541 | Drone1 | team | Drone1 going to P05 |
| 1551 | Drone2 | team | Drone2 going to P09 |
| 1578 | Drone1 | team | Drone1 going to P07 |
| 1592 | Drone2 | team | Drone2 going to P10 |
| 1607 | Drone1 | team | Drone1 going to P01 |
| 1617 | Drone2 | team | Drone2 going to P12 |
| 1630 | Drone2 | team | Drone2 going to P13 |
| 1630 | Drone2 | team | Drone2 going home to charge |

The model was asked 167 times: 1570.9 s in all, median 10.15 s, longest 10.60 s; 958358 tokens, the largest single choice 11840. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1992 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.9 m in the air, all landed on their pads.
