# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-25T18:21:45, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:12321, Drone2 at http://127.0.0.1:12331, Drone3 at http://127.0.0.1:12361, Drone4 at http://127.0.0.1:12381.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **0**: the agents began Drone3 at 1.29 s, Drone2 at 2.22 s, Drone1 at 2.66 s, Drone4 at 4.22 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 118 | 38 | 31 | 26 | 23 | 563 |
| P02 | 120 | 31 | 31 | 29 | 29 | 543 |
| P05 | 107 | 28 | 23 | 26 | 30 | 497 |
| P07 | 134 | 38 | 32 | 36 | 28 | 437 |
| P09 | 98 | 16 | 29 | 27 | 26 | 783 |
| P10 | 97 | 23 | 26 | 25 | 23 | 621 |
| P12 | 63 | 13 | 18 | 19 | 13 | 687 |
| P13 | 55 | 7 | 19 | 12 | 17 | 932 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 27060 | 20.5 | 7 | 321 | 7 | 0 | 318 | 2 at 3 m/s, 199 at 5 m/s, 1 at 8 m/s |
| Drone2 | 29864 | 20.5 | 7 | 328 | 8 | 2 | 326 | 1 at 3 m/s, 212 at 5 m/s, 5 at 8 m/s |
| Drone3 | 28124 | 20.8 | 7 | 318 | 6 | 0 | 318 | 207 at 5 m/s |
| Drone4 | 25847 | 21.2 | 7 | 323 | 6 | 0 | 311 | 196 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 2369 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 5528. Drones in the air are routed 10 m apart.

## What was said (1273 messages)

| At s | From | To | Text |
|---|---|---|---|
| 18 | Drone2 | team | Drone2 going to P01 |
| 20 | Drone4 | team | Drone4 going to P05 |
| 27 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 29 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 47 | Drone3 | team | Drone3 going to P07 |
| 49 | Drone1 | team | Drone1 going to P02 |
| 68 | Drone2 | team | Drone2 going to P09 |
| 69 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 95 | Drone3 | team | Drone3 going to P10 |
| 109 | Drone4 | team | Drone4 going to P01 |
| 122 | Drone2 | team | Drone2 going to P13 |
| 123 | Drone3 | team | Drone3 going to P12 |
| 145 | Drone3 | team | Drone3 going to P05 |
| 151 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 157 | Drone1 | team | Drone1 going to P09 |
| 159 | Drone4 | team | Drone4 holding to avoid blocked route to P05 |
| 187 | Drone3 | team | Drone3 going to P02 |
| 192 | Drone1 | team | Drone1 going to P07 |
| 201 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 209 | Drone4 | team | Drone4 holding to avoid blocked route to P07 |
| 241 | Drone2 | team | Drone2 going to P09 |
| 245 | Drone3 | team | Drone3 holding to avoid collision with teammate |
| 249 | Drone4 | team | Drone4 going to P10 |
| 252 | Drone1 | team | Drone1 going to P05 |
| 266 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 275 | Drone1 | team | Drone1 going to P01 |
| 295 | Drone3 | team | Drone3 holding to avoid collision with teammates |
| 300 | Drone4 | team | Drone4 going to P12 |
| 306 | Drone2 | team | Drone2 going to P13 |
| 315 | Drone1 | team | Drone1 going to P07 |
| 332 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 332 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 335 | Drone3 | team | Drone3 going to P01 |
| 361 | Drone1 | team | Drone1 going to P10 |
| 365 | Drone3 | team | Drone3 going to P02 |
| 382 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 382 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 395 | Drone3 | team | Drone3 going to P07 |
| 399 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 422 | Drone2 | team | Drone2 going to P01 |
| 422 | Drone4 | team | Drone4 going to P09 |
| 439 | Drone1 | team | Drone1 going to P02 |
| 445 | Drone3 | team | Drone3 going to P05 |
| 468 | Drone4 | team | Drone4 going to P13 |
| 468 | Drone3 | team | Drone3 going to P07 |
| 492 | Drone2 | team | Drone2 holding to avoid collision with teammates |
| 496 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 497 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 501 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 536 | Drone4 | team | Drone4 going to P10 |
| 542 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 547 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 551 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 570 | Drone4 | team | Drone4 going to P12 |
| 582 | Drone2 | team | Drone2 going to P05 |
| 591 | Drone3 | team | Drone3 going to P10 |
| 593 | Drone4 | team | Drone4 going to P13 |
| 597 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 611 | Drone2 | team | Drone2 going to P07 |
| 629 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 634 | Drone2 | team | Drone2 going to P09 |
| 635 | Drone4 | team | Drone4 going to P01 |
| 647 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 669 | Drone3 | team | Drone3 going to P12 |
| 685 | Drone2 | team | Drone2 going to P13 |
| 692 | Drone3 | team | Drone3 going to P10 |
| 695 | Drone4 | team | Drone4 going to P05 |
| 697 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 704 | Drone2 | team | Drone2 going to P12 |
| 714 | Drone3 | team | Drone3 going to P07 |
| 742 | Drone3 | team | Drone3 going to P09 |
| 745 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 746 | Drone2 | team | Drone2 going to P01 |
| 747 | Drone1 | team | Drone1 holding to avoid collision with teammates |
| 785 | Drone4 | team | Drone4 going to P07 |
| 787 | Drone1 | team | Drone1 going to P10 |
| 793 | Drone3 | team | Drone3 going to P13 |
| 806 | Drone2 | team | Drone2 going to P02 |
| 818 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 822 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 834 | Drone1 | team | Drone1 going to P12 |
| 836 | Drone2 | team | Drone2 going to P01 |
| 866 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 866 | Drone2 | team | Drone2 going to P02 |
| 868 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 872 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 896 | Drone2 | team | Drone2 going to P01 |
| 906 | Drone1 | team | Drone1 going to P09 |
| 912 | Drone3 | team | Drone3 going to P02 |
| 918 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 926 | Drone2 | team | Drone2 going to P05 |
| 952 | Drone1 | team | Drone1 going to P13 |
| 964 | Drone3 | team | Drone3 holding to avoid collision |
| 966 | Drone2 | team | Drone2 going to P10 |
| 968 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 970 | Drone1 | team | Drone1 going to P01 |
| 1004 | Drone3 | team | Drone3 going to P05 |
| 1014 | Drone2 | team | Drone2 going to P09 |
| 1018 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 1031 | Drone1 | team | Drone1 going to P02 |
| 1049 | Drone2 | team | Drone2 going to P13 |
| 1061 | Drone1 | team | Drone1 going to P01 |
| 1062 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 1067 | Drone2 | team | Drone2 going to P09 |
| 1068 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 1086 | Drone2 | team | Drone2 going to P10 |
| 1091 | Drone1 | team | Drone1 going to P02 |
| 1102 | Drone3 | team | Drone3 going to P01 |
| 1108 | Drone4 | team | Drone4 going to P12 |
| 1121 | Drone1 | team | Drone1 going to P05 |
| 1121 | Drone2 | team | Drone2 going to P07 |
| 1138 | Drone4 | team | Drone4 going to P09 |
| 1149 | Drone2 | team | Drone2 going to P02 |
| 1152 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 1168 | Drone1 | team | Drone1 going to P07 |
| 1184 | Drone4 | team | Drone4 going to P13 |
| 1201 | Drone2 | team | Drone2 going to P05 |
| 1202 | Drone3 | team | Drone3 holding to avoid collision |
| 1202 | Drone4 | team | Drone4 going to P10 |
| 1231 | Drone1 | team | Drone1 going to P02 |
| 1236 | Drone4 | team | Drone4 going to P12 |
| 1242 | Drone3 | team | Drone3 going to P07 |
| 1258 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1259 | Drone4 | team | Drone4 going to P10 |
| 1283 | Drone1 | team | Drone1 going to P09 |
| 1287 | Drone3 | team | Drone3 going to P12 |
| 1291 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 1298 | Drone2 | team | Drone2 going to P01 |
| 1317 | Drone3 | team | Drone3 going to P13 |
| 1328 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 1331 | Drone4 | team | Drone4 going to P02 |
| 1348 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 1358 | Drone1 | team | Drone1 going to P05 |
| 1369 | Drone3 | team | Drone3 holding to avoid collision |
| 1379 | Drone4 | team | Drone4 going to P07 |
| 1398 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 1409 | Drone3 | team | Drone3 going to P09 |
| 1424 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 1428 | Drone3 | team | Drone3 going to P10 |
| 1438 | Drone2 | team | Drone2 going to P02 |
| 1440 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 1454 | Drone1 | team | Drone1 going to P09 |
| 1473 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 1478 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 1480 | Drone4 | team | Drone4 going to P05 |
| 1503 | Drone4 | team | Drone4 going to P01 |
| 1518 | Drone2 | team | Drone2 going to P07 |
| 1520 | Drone1 | team | Drone1 holding to avoid collision with other drones |
| 1523 | Drone3 | team | Drone3 holding to avoid collision |
| 1550 | Drone1 | team | Drone1 going to P13 |
| 1553 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 1563 | Drone3 | team | Drone3 going to P12 |
| 1569 | Drone1 | team | Drone1 going to P02 |
| 1579 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1585 | Drone3 | team | Drone3 going to P10 |
| 1593 | Drone4 | team | Drone4 going to P05 |
| 1611 | Drone1 | team | Drone1 going to P01 |
| 1618 | Drone3 | team | Drone3 holding to avoid collision |
| 1629 | Drone2 | team | Drone2 holding to avoid collision |
| 1633 | Drone4 | team | Drone4 going to P02 |
| 1651 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 1658 | Drone3 | team | Drone3 going to P09 |
| 1669 | Drone2 | team | Drone2 going to P05 |
| 1680 | Drone4 | team | Drone4 going to P10 |
| 1691 | Drone1 | team | Drone1 going to P07 |
| 1702 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1703 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 1737 | Drone1 | team | Drone1 going to P12 |
| 1737 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 1743 | Drone3 | team | Drone3 going to P01 |
| 1752 | Drone2 | team | Drone2 holding to avoid collision |
| 1767 | Drone1 | team | Drone1 going to P07 |
| 1777 | Drone4 | team | Drone4 going to P02 |
| 1795 | Drone3 | team | Drone3 going to P12 |
| 1797 | Drone1 | team | Drone1 going to P10 |
| 1802 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 1825 | Drone4 | team | Drone4 going to P01 |
| 1835 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 1842 | Drone2 | team | Drone2 going to P07 |
| 1855 | Drone3 | team | Drone3 going to P09 |
| 1865 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 1865 | Drone2 | team | Drone2 going to P05 |
| 1865 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 1888 | Drone2 | team | Drone2 going to P02 |
| 1900 | Drone3 | team | Drone3 going to P07 |
| 1915 | Drone1 | team | Drone1 holding to avoid collision |
| 1915 | Drone4 | team | Drone4 holding to avoid collision |
| 1935 | Drone2 | team | Drone2 going to P09 |
| 1950 | Drone3 | team | Drone3 going to P12 |
| 1965 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 1965 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 1970 | Drone2 | team | Drone2 going to P13 |
| 1975 | Drone1 | team | Drone1 returning home to charge |
| 1980 | Drone3 | team | Drone3 going to P05 |
| 2005 | Drone4 | team | Drone4 going to P07 |
| 2022 | Drone3 | team | Drone3 going to P02 |
| 2032 | Drone3 | team | Drone3 returning home to charge |
| 2043 | Drone1 | team | Drone1 charging at home |
| 2051 | Drone4 | team | Drone4 going to P10 |
| 2055 | Drone2 | team | Drone2 charging at home |
... and 1073 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 17120 s in all, across 4 vehicles.

The model was asked 1712 times: 16938.4 s in all, median 11.03 s, longest 49.83 s; 11296224 tokens, the largest single choice 14232. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14519 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.9 m in the air, all landed on their pads.
