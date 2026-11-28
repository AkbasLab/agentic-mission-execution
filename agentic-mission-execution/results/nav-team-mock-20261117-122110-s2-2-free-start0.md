# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-17T12:21:05, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 14 | 7 | 7 | 285 |
| P02 | 15 | 8 | 7 | 265 |
| P05 | 14 | 7 | 7 | 228 |
| P07 | 22 | 8 | 14 | 193 |
| P09 | 12 | 7 | 5 | 330 |
| P10 | 19 | 7 | 12 | 240 |
| P12 | 11 | 6 | 5 | 387 |
| P13 | 13 | 7 | 6 | 338 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 7118 | 21.4 | 1 | 71 | 1 | 0 | 69 | 58 at 5 m/s |
| Drone2 | 7611 | 21.0 | 1 | 71 | 1 | 0 | 69 | 65 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 3 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 221. Drones in the air are routed 10 m apart.

## What was said (138 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone1 | team | Drone1 going to P01 |
| 6 | Drone2 | team | Drone2 going to P05 |
| 36 | Drone2 | team | Drone2 going to P07 |
| 46 | Drone1 | team | Drone1 going to P02 |
| 49 | Drone2 | team | Drone2 going to P10 |
| 66 | Drone1 | team | Drone1 going to P05 |
| 67 | Drone2 | team | Drone2 going to P12 |
| 80 | Drone2 | team | Drone2 going to P13 |
| 103 | Drone1 | team | Drone1 going to P07 |
| 112 | Drone2 | team | Drone2 going to P09 |
| 116 | Drone1 | team | Drone1 going to P10 |
| 120 | Drone2 | team | Drone2 going to P01 |
| 134 | Drone1 | team | Drone1 going to P12 |
| 146 | Drone1 | team | Drone1 going to P13 |
| 162 | Drone2 | team | Drone2 going to P02 |
| 178 | Drone1 | team | Drone1 going to P09 |
| 182 | Drone2 | team | Drone2 going to P05 |
| 187 | Drone1 | team | Drone1 going to P01 |
| 220 | Drone2 | team | Drone2 going to P07 |
| 229 | Drone1 | team | Drone1 going to P02 |
| 233 | Drone2 | team | Drone2 going to P10 |
| 249 | Drone1 | team | Drone1 going to P05 |
| 251 | Drone2 | team | Drone2 going to P07 |
| 269 | Drone2 | team | Drone2 going to P10 |
| 286 | Drone1 | team | Drone1 going to P07 |
| 287 | Drone2 | team | Drone2 going to P12 |
| 299 | Drone2 | team | Drone2 going to P13 |
| 300 | Drone1 | team | Drone1 going to P09 |
| 340 | Drone1 | team | Drone1 going to P10 |
| 346 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 361 | Drone2 | team | Drone2 going to P01 |
| 366 | Drone1 | team | Drone1 going to P07 |
| 384 | Drone1 | team | Drone1 going to P10 |
| 402 | Drone1 | team | Drone1 going to P12 |
| 412 | Drone2 | team | Drone2 going to P02 |
| 414 | Drone1 | team | Drone1 going to P13 |
| 432 | Drone2 | team | Drone2 going to P05 |
| 446 | Drone1 | team | Drone1 going to P01 |
| 469 | Drone2 | team | Drone2 going to P07 |
| 482 | Drone2 | team | Drone2 going to P10 |
| 496 | Drone1 | team | Drone1 going to P02 |
| 500 | Drone2 | team | Drone2 going to P07 |
| 516 | Drone1 | team | Drone1 going to P05 |
| 518 | Drone2 | team | Drone2 going to P10 |
| 536 | Drone2 | team | Drone2 going to P12 |
| 549 | Drone2 | team | Drone2 going to P13 |
| 554 | Drone1 | team | Drone1 going to P07 |
| 567 | Drone1 | team | Drone1 going to P09 |
| 581 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 608 | Drone1 | team | Drone1 going to P10 |
| 611 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 621 | Drone2 | team | Drone2 going to P01 |
| 633 | Drone1 | team | Drone1 going to P12 |
| 646 | Drone1 | team | Drone1 going to P13 |
| 671 | Drone2 | team | Drone2 going to P02 |
| 678 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 688 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 691 | Drone2 | team | Drone2 going to P05 |
| 698 | Drone1 | team | Drone1 going to P01 |
| 729 | Drone2 | team | Drone2 going to P07 |
| 742 | Drone2 | team | Drone2 going to P10 |
| 748 | Drone1 | team | Drone1 going to P02 |
| 760 | Drone2 | team | Drone2 going to P09 |
| 768 | Drone1 | team | Drone1 going to P05 |
| 785 | Drone2 | team | Drone2 going to P13 |
| 793 | Drone2 | team | Drone2 going to P12 |
| 806 | Drone1 | team | Drone1 going to P07 |
| 818 | Drone1 | team | Drone1 going to P10 |
| 825 | Drone2 | team | Drone2 going to P01 |
| 836 | Drone1 | team | Drone1 going to P12 |
| 849 | Drone1 | team | Drone1 going to P13 |
| 876 | Drone2 | team | Drone2 going to P02 |
| 881 | Drone1 | team | Drone1 going to P09 |
| 890 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 896 | Drone2 | team | Drone2 going to P05 |
| 900 | Drone1 | team | Drone1 going to P01 |
| 933 | Drone2 | team | Drone2 going to P02 |
| 942 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 971 | Drone2 | team | Drone2 going to P07 |
| 972 | Drone1 | team | Drone1 going to P05 |
| 1002 | Drone1 | team | Drone1 going to P02 |
| 1011 | Drone2 | team | Drone2 going to P10 |
| 1029 | Drone2 | team | Drone2 going to P09 |
| 1039 | Drone1 | team | Drone1 going to P07 |
| 1054 | Drone2 | team | Drone2 going to P13 |
| 1063 | Drone2 | team | Drone2 going to P09 |
| 1071 | Drone2 | team | Drone2 going to P13 |
| 1080 | Drone1 | team | Drone1 going to P10 |
| 1080 | Drone2 | team | Drone2 going to P12 |
| 1098 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone2 |
| 1112 | Drone2 | team | Drone2 going to P01 |
| 1128 | Drone1 | team | Drone1 going to P12 |
| 1140 | Drone1 | team | Drone1 going to P13 |
| 1162 | Drone2 | team | Drone2 going to P02 |
| 1172 | Drone1 | team | Drone1 going to P09 |
| 1180 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 1182 | Drone2 | team | Drone2 going to P05 |
| 1210 | Drone1 | team | Drone1 going to P01 |
| 1220 | Drone2 | team | Drone2 going to P07 |
| 1233 | Drone2 | team | Drone2 going to P10 |
| 1251 | Drone2 | team | Drone2 going to P07 |
| 1252 | Drone1 | team | Drone1 going to P02 |
| 1269 | Drone2 | team | Drone2 going to P10 |
| 1272 | Drone1 | team | Drone1 going to P05 |
| 1287 | Drone2 | team | Drone2 going to P07 |
| 1305 | Drone2 | team | Drone2 going to P10 |
| 1310 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 1323 | Drone2 | team | Drone2 going to P07 |
| 1340 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 1341 | Drone2 | team | Drone2 going to P09 |
| 1370 | Drone1 | team | Drone1 going to P07 |
| 1382 | Drone2 | team | Drone2 going to P01 |
| 1383 | Drone1 | team | Drone1 going to P10 |
| 1401 | Drone1 | team | Drone1 going to P12 |
| 1414 | Drone1 | team | Drone1 going to P13 |
| 1424 | Drone2 | team | Drone2 going to P02 |
| 1444 | Drone2 | team | Drone2 going to P01 |
| 1446 | Drone1 | team | Drone1 going to P09 |
| 1454 | Drone1 | team | Drone1 going to P13 |
| 1462 | Drone1 | team | Drone1 going to P02 |
| 1464 | Drone2 | team | Drone2 going to P05 |
| 1494 | Drone2 | team | Drone2 going to P07 |
| 1495 | Drone1 | team | Drone1 going to P01 |
| 1507 | Drone2 | team | Drone2 going to P10 |
| 1515 | Drone1 | team | Drone1 going to P02 |
| 1525 | Drone2 | team | Drone2 going to P07 |
| 1535 | Drone1 | team | Drone1 going to P05 |
| 1543 | Drone2 | team | Drone2 going to P10 |
| 1561 | Drone2 | team | Drone2 going to P07 |
| 1572 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 1579 | Drone2 | team | Drone2 going to P09 |
| 1579 | Drone2 | team | Drone2 going home to charge |
| 1588 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 1602 | Drone1 | team | Drone1 going to P07 |
| 1616 | Drone1 | team | Drone1 going to P09 |
| 1616 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 1620 | Drone2 | team | Drone2 charging at home |
| 1630 | Drone1 | team | Drone1 going home to charge |

The model was asked 157 times: 1448.8 s in all, median 9.93 s, longest 10.68 s; 895570 tokens, the largest single choice 11862. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1972 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
