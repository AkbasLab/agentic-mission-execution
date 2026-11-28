# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-18T00:20:11, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.46 s, Drone1 at 1.91 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 14 | 6 | 8 | 260 |
| P02 | 15 | 8 | 7 | 240 |
| P05 | 13 | 6 | 7 | 202 |
| P07 | 26 | 14 | 12 | 189 |
| P09 | 12 | 6 | 6 | 308 |
| P10 | 22 | 13 | 9 | 283 |
| P12 | 9 | 4 | 5 | 499 |
| P13 | 12 | 4 | 8 | 316 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 7516 | 22.3 | 1 | 70 | 1 | 0 | 69 | 63 at 5 m/s |
| Drone2 | 7252 | 21.5 | 1 | 80 | 1 | 0 | 80 | 64 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 4 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 243. Drones in the air are routed 10 m apart.

## What was said (149 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone2 | team | Drone2 going to P05 |
| 8 | Drone1 | team | Drone1 going to P01 |
| 36 | Drone2 | team | Drone2 going to P07 |
| 47 | Drone1 | team | Drone1 going to P02 |
| 49 | Drone2 | team | Drone2 going to P10 |
| 67 | Drone1 | team | Drone1 going to P09 |
| 67 | Drone2 | team | Drone2 going to P12 |
| 80 | Drone2 | team | Drone2 going to P13 |
| 92 | Drone1 | team | Drone1 going to P10 |
| 112 | Drone2 | team | Drone2 going to P09 |
| 117 | Drone1 | team | Drone1 going to P12 |
| 120 | Drone2 | team | Drone2 going to P01 |
| 130 | Drone1 | team | Drone1 going to P13 |
| 162 | Drone1 | team | Drone1 going to P09 |
| 162 | Drone2 | team | Drone2 going to P02 |
| 170 | Drone1 | team | Drone1 going to P10 |
| 182 | Drone2 | team | Drone2 going to P05 |
| 195 | Drone1 | team | Drone1 going to P07 |
| 213 | Drone1 | team | Drone1 going to P01 |
| 220 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 230 | Drone2 | team | Drone2 going to P07 |
| 243 | Drone2 | team | Drone2 going to P10 |
| 249 | Drone1 | team | Drone1 going to P02 |
| 261 | Drone2 | team | Drone2 going to P07 |
| 269 | Drone1 | team | Drone1 going to P05 |
| 279 | Drone2 | team | Drone2 going to P01 |
| 306 | Drone1 | team | Drone1 going to P07 |
| 314 | Drone2 | team | Drone2 going to P02 |
| 319 | Drone1 | team | Drone1 going to P10 |
| 334 | Drone2 | team | Drone2 going to P09 |
| 337 | Drone1 | team | Drone1 going to P07 |
| 355 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 359 | Drone2 | team | Drone2 going to P13 |
| 365 | Drone1 | team | Drone1 going to P12 |
| 368 | Drone2 | team | Drone2 going to P01 |
| 385 | Drone1 | team | Drone1 going to P10 |
| 398 | Drone1 | team | Drone1 going to P07 |
| 416 | Drone1 | team | Drone1 going to P02 |
| 418 | Drone2 | team | Drone2 going to P05 |
| 448 | Drone2 | team | Drone2 going to P07 |
| 458 | Drone1 | team | Drone1 going to P01 |
| 461 | Drone2 | team | Drone2 going to P10 |
| 478 | Drone1 | team | Drone1 going to P02 |
| 479 | Drone2 | team | Drone2 going to P07 |
| 497 | Drone2 | team | Drone2 going to P10 |
| 498 | Drone1 | team | Drone1 going to P05 |
| 515 | Drone2 | team | Drone2 going to P07 |
| 533 | Drone2 | team | Drone2 going to P10 |
| 535 | Drone1 | team | Drone1 going to P09 |
| 551 | Drone2 | team | Drone2 going to P12 |
| 564 | Drone2 | team | Drone2 going to P13 |
| 581 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 596 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 596 | Drone1 | team | Drone1 holding to avoid Drone2 at P13 |
| 606 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 611 | Drone1 | team | Drone1 going to P01 |
| 616 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 626 | Drone2 | team | Drone2 going to P09 |
| 634 | Drone2 | team | Drone2 going to P13 |
| 643 | Drone2 | team | Drone2 going to P10 |
| 653 | Drone1 | team | Drone1 going to P02 |
| 667 | Drone2 | team | Drone2 going to P07 |
| 673 | Drone1 | team | Drone1 going to P05 |
| 685 | Drone2 | team | Drone2 going to P01 |
| 711 | Drone1 | team | Drone1 going to P07 |
| 720 | Drone2 | team | Drone2 going to P02 |
| 724 | Drone1 | team | Drone1 going to P10 |
| 740 | Drone2 | team | Drone2 going to P05 |
| 742 | Drone1 | team | Drone1 going to P07 |
| 760 | Drone1 | team | Drone1 going to P10 |
| 778 | Drone1 | team | Drone1 going to P07 |
| 778 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 796 | Drone1 | team | Drone1 going to P09 |
| 798 | Drone2 | team | Drone2 going to P01 |
| 828 | Drone2 | team | Drone2 going to P02 |
| 837 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 847 | Drone1 | team | Drone1 going to P13 |
| 848 | Drone2 | team | Drone2 going to P05 |
| 855 | Drone1 | team | Drone1 going to P01 |
| 885 | Drone2 | team | Drone2 going to P07 |
| 898 | Drone2 | team | Drone2 going to P10 |
| 906 | Drone1 | team | Drone1 going to P02 |
| 916 | Drone2 | team | Drone2 going to P07 |
| 926 | Drone1 | team | Drone1 going to P05 |
| 934 | Drone2 | team | Drone2 going to P09 |
| 963 | Drone1 | team | Drone1 going to P07 |
| 975 | Drone2 | team | Drone2 going to P13 |
| 976 | Drone1 | team | Drone1 going to P10 |
| 984 | Drone2 | team | Drone2 going to P09 |
| 992 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 994 | Drone1 | team | Drone1 going to P07 |
| 1012 | Drone1 | team | Drone1 going to P10 |
| 1022 | Drone2 | team | Drone2 going to P13 |
| 1030 | Drone1 | team | Drone1 going to P07 |
| 1031 | Drone2 | team | Drone2 going to P12 |
| 1048 | Drone1 | team | Drone1 going to P10 |
| 1063 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 1066 | Drone1 | team | Drone1 going to P07 |
| 1073 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 1083 | Drone2 | team | Drone2 going to P01 |
| 1084 | Drone1 | team | Drone1 going to P02 |
| 1126 | Drone1 | team | Drone1 going to P05 |
| 1133 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 1143 | Drone2 | team | Drone2 going to P02 |
| 1163 | Drone2 | team | Drone2 going to P07 |
| 1164 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 1174 | Drone1 | team | Drone1 going to P09 |
| 1204 | Drone2 | team | Drone2 going to P10 |
| 1220 | Drone1 | team | Drone1 going to P13 |
| 1222 | Drone2 | team | Drone2 going to P12 |
| 1228 | Drone1 | team | Drone1 going to P01 |
| 1234 | Drone2 | team | Drone2 holding to avoid Drone1 at P13 |
| 1244 | Drone2 | team | Drone2 going to P13 |
| 1276 | Drone2 | team | Drone2 going to P09 |
| 1279 | Drone1 | team | Drone1 going to P02 |
| 1285 | Drone2 | team | Drone2 going to P13 |
| 1293 | Drone2 | team | Drone2 holding to avoid Drone1 at P02 |
| 1299 | Drone1 | team | Drone1 going to P05 |
| 1303 | Drone2 | team | Drone2 going to P01 |
| 1336 | Drone1 | team | Drone1 going to P07 |
| 1349 | Drone1 | team | Drone1 going to P10 |
| 1354 | Drone2 | team | Drone2 going to P02 |
| 1367 | Drone1 | team | Drone1 going to P07 |
| 1374 | Drone2 | team | Drone2 going to P05 |
| 1385 | Drone1 | team | Drone1 going to P10 |
| 1403 | Drone1 | team | Drone1 going to P07 |
| 1411 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 1421 | Drone1 | team | Drone1 going to P10 |
| 1426 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 1436 | Drone2 | team | Drone2 going to P07 |
| 1439 | Drone1 | team | Drone1 going to P12 |
| 1449 | Drone2 | team | Drone2 going to P10 |
| 1452 | Drone1 | team | Drone1 going to P13 |
| 1467 | Drone2 | team | Drone2 going to P12 |
| 1480 | Drone2 | team | Drone2 holding to avoid Drone1 at P13 |
| 1484 | Drone1 | team | Drone1 going to P09 |
| 1490 | Drone2 | team | Drone2 going to P01 |
| 1492 | Drone1 | team | Drone1 going to P10 |
| 1517 | Drone1 | team | Drone1 going to P12 |
| 1530 | Drone1 | team | Drone1 going to P13 |
| 1530 | Drone1 | team | Drone1 returning home to charge |
| 1540 | Drone2 | team | Drone2 going to P02 |
| 1560 | Drone2 | team | Drone2 going to P05 |
| 1592 | Drone1 | team | Drone1 charging at home |
| 1598 | Drone2 | team | Drone2 going to P07 |
| 1611 | Drone2 | team | Drone2 going to P09 |
| 1611 | Drone2 | team | Drone2 returning home to charge |
| 1652 | Drone2 | team | Drone2 charging at home and then finishing the mission |
| 1952 | Drone2 | team | Drone2 finishing the mission |

The model was asked 169 times: 1567.0 s in all, median 10.01 s, longest 10.48 s; 971399 tokens, the largest single choice 11861. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1952 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
