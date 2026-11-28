# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-17T22:39:07, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 15 | 8 | 7 | 200 |
| P02 | 14 | 7 | 7 | 248 |
| P05 | 13 | 7 | 6 | 247 |
| P07 | 24 | 11 | 13 | 356 |
| P09 | 16 | 7 | 9 | 252 |
| P10 | 24 | 10 | 14 | 345 |
| P12 | 12 | 5 | 7 | 332 |
| P13 | 16 | 6 | 10 | 260 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 7448 | 20.9 | 2 | 75 | 2 | 0 | 74 | 64 at 5 m/s |
| Drone2 | 8187 | 20.9 | 2 | 84 | 1 | 0 | 83 | 75 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 3 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 238. Drones in the air are routed 10 m apart.

## What was said (157 messages)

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
| 300 | Drone1 | team | Drone1 going to P10 |
| 318 | Drone1 | team | Drone1 going to P07 |
| 331 | Drone2 | team | Drone2 going to P09 |
| 336 | Drone1 | team | Drone1 going to P10 |
| 340 | Drone2 | team | Drone2 going to P01 |
| 354 | Drone1 | team | Drone1 going to P07 |
| 372 | Drone1 | team | Drone1 going to P02 |
| 382 | Drone2 | team | Drone2 going to P05 |
| 412 | Drone2 | team | Drone2 going to P07 |
| 414 | Drone1 | team | Drone1 going to P01 |
| 425 | Drone2 | team | Drone2 going to P10 |
| 434 | Drone1 | team | Drone1 going to P02 |
| 443 | Drone2 | team | Drone2 going to P07 |
| 454 | Drone1 | team | Drone1 going to P05 |
| 461 | Drone2 | team | Drone2 going to P10 |
| 479 | Drone2 | team | Drone2 going to P07 |
| 491 | Drone1 | team | Drone1 going to P09 |
| 497 | Drone2 | team | Drone2 going to P10 |
| 515 | Drone2 | team | Drone2 going to P12 |
| 527 | Drone2 | team | Drone2 going to P13 |
| 537 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 559 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 567 | Drone1 | team | Drone1 going to P01 |
| 569 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 579 | Drone2 | team | Drone2 going to P09 |
| 588 | Drone2 | team | Drone2 going to P13 |
| 596 | Drone2 | team | Drone2 going to P02 |
| 609 | Drone1 | team | Drone1 going to P05 |
| 629 | Drone2 | team | Drone2 going to P01 |
| 639 | Drone1 | team | Drone1 going to P07 |
| 649 | Drone2 | team | Drone2 going to P02 |
| 652 | Drone1 | team | Drone1 going to P10 |
| 669 | Drone2 | team | Drone2 going to P07 |
| 670 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone2 |
| 700 | Drone1 | team | Drone1 going to P12 |
| 709 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 712 | Drone1 | team | Drone1 going to P13 |
| 719 | Drone2 | team | Drone2 going to P10 |
| 737 | Drone2 | team | Drone2 going to P07 |
| 744 | Drone1 | team | Drone1 going to P09 |
| 753 | Drone1 | team | Drone1 going to P01 |
| 755 | Drone2 | team | Drone2 going to P10 |
| 773 | Drone2 | team | Drone2 going to P12 |
| 786 | Drone2 | team | Drone2 going to P13 |
| 795 | Drone1 | team | Drone1 going to P02 |
| 815 | Drone1 | team | Drone1 going to P05 |
| 818 | Drone2 | team | Drone2 going to P09 |
| 826 | Drone2 | team | Drone2 going to P01 |
| 852 | Drone1 | team | Drone1 going to P07 |
| 866 | Drone1 | team | Drone1 going to P10 |
| 868 | Drone2 | team | Drone2 going to P02 |
| 884 | Drone1 | team | Drone1 going to P07 |
| 888 | Drone2 | team | Drone2 going to P05 |
| 902 | Drone1 | team | Drone1 going to P10 |
| 920 | Drone1 | team | Drone1 going to P07 |
| 926 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 938 | Drone1 | team | Drone1 going to P09 |
| 941 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 951 | Drone2 | team | Drone2 going to P01 |
| 978 | Drone1 | team | Drone1 going to P10 |
| 981 | Drone2 | team | Drone2 going to P02 |
| 1001 | Drone2 | team | Drone2 going to P07 |
| 1004 | Drone1 | team | Drone1 going to P12 |
| 1016 | Drone1 | team | Drone1 going to P13 |
| 1041 | Drone2 | team | Drone2 going to P10 |
| 1048 | Drone1 | team | Drone1 going to P09 |
| 1056 | Drone1 | team | Drone1 going to P13 |
| 1059 | Drone2 | team | Drone2 going to P12 |
| 1065 | Drone1 | team | Drone1 going to P01 |
| 1072 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone1 |
| 1082 | Drone2 | team | Drone2 going to P13 |
| 1114 | Drone2 | team | Drone2 going to P09 |
| 1116 | Drone1 | team | Drone1 going to P02 |
| 1122 | Drone2 | team | Drone2 going to P10 |
| 1136 | Drone1 | team | Drone1 going to P05 |
| 1147 | Drone2 | team | Drone2 going to P12 |
| 1160 | Drone2 | team | Drone2 going to P13 |
| 1173 | Drone1 | team | Drone1 going to P07 |
| 1186 | Drone1 | team | Drone1 going to P10 |
| 1192 | Drone2 | team | Drone2 going to P09 |
| 1200 | Drone2 | team | Drone2 going to P13 |
| 1204 | Drone1 | team | Drone1 going to P12 |
| 1209 | Drone2 | team | Drone2 going to P09 |
| 1216 | Drone1 | team | Drone1 going to P10 |
| 1217 | Drone2 | team | Drone2 going to P01 |
| 1229 | Drone1 | team | Drone1 going to P07 |
| 1247 | Drone1 | team | Drone1 going to P09 |
| 1259 | Drone2 | team | Drone2 going to P02 |
| 1279 | Drone2 | team | Drone2 going to P05 |
| 1288 | Drone1 | team | Drone1 going to P13 |
| 1296 | Drone1 | team | Drone1 going to P01 |
| 1317 | Drone2 | team | Drone2 going to P07 |
| 1330 | Drone2 | team | Drone2 going to P10 |
| 1347 | Drone1 | team | Drone1 going to P02 |
| 1348 | Drone2 | team | Drone2 going to P07 |
| 1366 | Drone2 | team | Drone2 going to P10 |
| 1367 | Drone1 | team | Drone1 going to P05 |
| 1384 | Drone2 | team | Drone2 going to P07 |
| 1402 | Drone2 | team | Drone2 going to P10 |
| 1404 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 1414 | Drone1 | team | Drone1 going to P07 |
| 1420 | Drone2 | team | Drone2 going to P12 |
| 1428 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 1432 | Drone2 | team | Drone2 going to P13 |
| 1438 | Drone1 | team | Drone1 going to P10 |
| 1456 | Drone1 | team | Drone1 going to P12 |
| 1464 | Drone2 | team | Drone2 going to P09 |
| 1468 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone2 |
| 1473 | Drone2 | team | Drone2 going to P13 |
| 1478 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone2 |
| 1481 | Drone2 | team | Drone2 going to P01 |
| 1508 | Drone1 | team | Drone1 going to P13 |
| 1532 | Drone2 | team | Drone2 going to P02 |
| 1540 | Drone1 | team | Drone1 going to P09 |
| 1548 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 1552 | Drone2 | team | Drone2 going to P05 |
| 1558 | Drone1 | team | Drone1 going to P01 |
| 1589 | Drone2 | team | Drone2 going to P07 |
| 1589 | Drone2 | team | Drone2 returning home to charge |
| 1600 | Drone1 | team | Drone1 going to P02 |
| 1600 | Drone1 | team | Drone1 returning home to charge |
| 1620 | Drone2 | team | Drone2 charging at home |
| 1644 | Drone1 | team | Drone1 taking off to return home and land |
| 1650 | Drone1 | team | Drone1 going to P05 to patrol before returning home to charge |
| 1653 | Drone1 | team | Drone1 charging at home before finishing the mission |
| 1740 | Drone2 | team | Drone2 taking off to visit a few more places before finishing the mission |
| 1746 | Drone2 | team | Drone2 going to P07 |
| 1784 | Drone2 | team | Drone2 going to P10 |
| 1802 | Drone2 | team | Drone2 returning home to land and finish the mission |
| 1953 | Drone1 | team | Drone1 finished the mission. |

The model was asked 173 times: 1635.1 s in all, median 10.12 s, longest 10.50 s; 989159 tokens, the largest single choice 11898. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1953 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
