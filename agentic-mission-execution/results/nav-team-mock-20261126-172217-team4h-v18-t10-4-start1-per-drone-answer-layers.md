# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-26T17:22:12, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:12761, Drone2 at http://127.0.0.1:12771, Drone3 at http://127.0.0.1:12801, Drone4 at http://127.0.0.1:12821.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone4 at 1.28 s, Drone3 at 2.45 s, Drone1 at 2.58 s, Drone2 at 3.56 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 147 | 36 | 35 | 37 | 39 | 489 |
| P02 | 148 | 47 | 35 | 30 | 36 | 482 |
| P05 | 138 | 36 | 33 | 34 | 35 | 499 |
| P07 | 141 | 33 | 41 | 36 | 31 | 541 |
| P09 | 104 | 26 | 23 | 27 | 28 | 687 |
| P10 | 100 | 24 | 30 | 25 | 21 | 597 |
| P12 | 71 | 12 | 20 | 19 | 20 | 563 |
| P13 | 53 | 9 | 15 | 12 | 17 | 893 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 32310 | 21.4 | 7 | 330 | 6 | 0 | 328 | 6 at 3 m/s, 226 at 5 m/s |
| Drone2 | 34351 | 20.9 | 10 | 331 | 11 | 2 | 324 | 1 at 3 m/s, 245 at 5 m/s, 1 at 8 m/s |
| Drone3 | 30972 | 21.5 | 8 | 341 | 6 | 0 | 336 | 6 at 3 m/s, 227 at 5 m/s, 1 at 8 m/s |
| Drone4 | 32996 | 21.4 | 9 | 340 | 8 | 0 | 335 | 5 at 3 m/s, 236 at 5 m/s, 1 at 8 m/s |

## Teamwork

Of 1254 choices of a place, 23 (2 %) were of one a teammate was at or going to, 697 at a height it chose. Words: 1323 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 3.8 m (Drone2 and Drone3, at 6934 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 4381. Drones in the air are routed 10 m apart.

## What was said (1323 messages)

| At s | From | To | Text |
|---|---|---|---|
| 17 | Drone4 | team | Drone4 going to P01 |
| 28 | Drone3 | team | Drone3 going to P05 at 28m |
| 29 | Drone1 | team | Drone1 holding to avoid collision |
| 30 | Drone2 | team | Drone2 holding to avoid collision |
| 49 | Drone1 | team | Drone1 going to P02 |
| 50 | Drone2 | team | Drone2 going to P07 |
| 67 | Drone4 | team | Drone4 going to P09 |
| 89 | Drone3 | team | Drone3 going to P10 |
| 108 | Drone2 | team | Drone2 holding to avoid collision |
| 125 | Drone3 | team | Drone3 going to P12 at 28m |
| 128 | Drone1 | team | Drone1 holding to avoid collision |
| 131 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P10 |
| 138 | Drone2 | team | Drone2 holding to avoid collision |
| 148 | Drone1 | team | Drone1 going to P01 |
| 151 | Drone4 | team | Drone4 going to P13 |
| 156 | Drone3 | team | Drone3 going to P13 at 28m |
| 158 | Drone2 | team | Drone2 going to P05 |
| 170 | Drone4 | team | Drone4 going to P07 |
| 181 | Drone2 | team | Drone2 going to P02 |
| 188 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 198 | Drone3 | team | Drone3 going to P09 |
| 208 | Drone1 | team | Drone1 going to P05 |
| 216 | Drone3 | team | Drone3 going to P01 at 28m |
| 228 | Drone2 | team | Drone2 going to P10 |
| 231 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 248 | Drone1 | team | Drone1 going to P02 |
| 261 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P10 |
| 267 | Drone3 | team | Drone3 going to P02 at 28m |
| 275 | Drone2 | team | Drone2 going to P12 |
| 281 | Drone4 | team | Drone4 going to P05 |
| 298 | Drone2 | team | Drone2 going to P07 at 28m |
| 306 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 314 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P07 |
| 318 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P05 |
| 330 | Drone2 | team | Drone2 going to P09 at 28m |
| 334 | Drone4 | team | Drone4 going to P01 |
| 346 | Drone1 | team | Drone1 going to P07 |
| 358 | Drone3 | team | Drone3 going to P10 at 28m |
| 374 | Drone4 | team | Drone4 going to P02 |
| 380 | Drone2 | team | Drone2 going to P13 at 28m |
| 398 | Drone2 | team | Drone2 going to P01 at 28m |
| 404 | Drone4 | team | Drone4 going to P01 |
| 404 | Drone3 | team | Drone3 going to P05 at 28m |
| 406 | Drone1 | team | Drone1 holding to avoid collisions |
| 426 | Drone1 | team | Drone1 going to P09 |
| 434 | Drone4 | team | Drone4 going to P02 |
| 441 | Drone3 | team | Drone3 going to P07 at 28m |
| 456 | Drone2 | team | Drone2 going to P05 at 28m |
| 463 | Drone3 | team | Drone3 going to P10 at 28m |
| 464 | Drone4 | team | Drone4 going to P05 |
| 477 | Drone1 | team | Drone1 going to P13 |
| 495 | Drone2 | team | Drone2 going to P07 at 28m |
| 496 | Drone1 | team | Drone1 going to P01 |
| 501 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P05 |
| 511 | Drone4 | team | Drone4 going to P02 |
| 527 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P02 |
| 541 | Drone3 | team | Drone3 going to P12 at 28m |
| 547 | Drone2 | team | Drone2 going to P05 at 28m |
| 559 | Drone4 | team | Drone4 going to P07 |
| 566 | Drone1 | team | Drone1 holding to avoid collision |
| 573 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P07 |
| 579 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P07 |
| 599 | Drone2 | team | Drone2 going to P02 at 28m |
| 606 | Drone1 | team | Drone1 going to P09 |
| 609 | Drone4 | team | Drone4 going to P05 |
| 623 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 632 | Drone4 | team | Drone4 going to P07 |
| 646 | Drone2 | team | Drone2 going to P10 at 28m |
| 660 | Drone1 | team | Drone1 going to P01 |
| 663 | Drone3 | team | Drone3 going to P01 at 28m |
| 665 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P10 |
| 692 | Drone2 | team | Drone2 going to P12 at 28m |
| 705 | Drone4 | team | Drone4 going to P10 at 28m |
| 712 | Drone1 | team | Drone1 going to P02 |
| 715 | Drone2 | team | Drone2 going to P09 at 28m |
| 723 | Drone3 | team | Drone3 going to P05 at 28m |
| 742 | Drone1 | team | Drone1 going to P07 |
| 744 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P02 |
| 760 | Drone2 | team | Drone2 going to P13 at 28m |
| 761 | Drone3 | team | Drone3 going to P02 at 28m |
| 778 | Drone2 | team | Drone2 going to P01 at 28m |
| 784 | Drone4 | team | Drone4 going to P12 at 28m |
| 793 | Drone1 | team | Drone1 going to P05 |
| 807 | Drone4 | team | Drone4 going to P09 at 28m |
| 816 | Drone1 | team | Drone1 going to P07 |
| 818 | Drone3 | team | Drone3 holding to avoid collision with other drones |
| 837 | Drone2 | team | Drone2 going to P05 at 28m |
| 839 | Drone1 | team | Drone1 going to P10 |
| 852 | Drone4 | team | Drone4 going to P01 at 28m |
| 858 | Drone3 | team | Drone3 going to P07 at 28m |
| 875 | Drone2 | team | Drone2 going to P02 at 28m |
| 877 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 904 | Drone4 | team | Drone4 going to P05 at 28m |
| 907 | Drone1 | team | Drone1 going to P12 |
| 918 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P05 |
| 922 | Drone2 | team | Drone2 going to P01 at 28m |
| 929 | Drone1 | team | Drone1 going to P13 |
| 942 | Drone4 | team | Drone4 going to P02 at 28m |
| 958 | Drone3 | team | Drone3 going to P05 at 28m |
| 961 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P02 |
| 971 | Drone1 | team | Drone1 going to P09 at 28m |
| 989 | Drone4 | team | Drone4 going to P07 at 28m |
| 990 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P02 |
| 1001 | Drone2 | team | Drone2 going to P10 at 28m |
| 1001 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P07 |
| 1030 | Drone3 | team | Drone3 going to P01 at 28m |
| 1039 | Drone4 | team | Drone4 going to P12 at 28m |
| 1041 | Drone1 | team | Drone1 holding to avoid collision |
| 1050 | Drone2 | team | Drone2 going to P07 at 28m |
| 1068 | Drone3 | team | Drone3 going to P02 at 28m |
| 1078 | Drone2 | team | Drone2 going to P05 at 28m |
| 1079 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P07 |
| 1081 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P02 |
| 1096 | Drone3 | team | Drone3 going to P01 at 28m |
| 1109 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P05 |
| 1110 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P01 |
| 1111 | Drone1 | team | Drone1 going to P02 at 28m |
| 1125 | Drone3 | team | Drone3 going to P07 at 28m |
| 1139 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P07 |
| 1146 | Drone1 | team | Drone1 going to P01 at 28m |
| 1150 | Drone2 | team | Drone2 going to P09 at 28m |
| 1169 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P09 |
| 1174 | Drone1 | team | Drone1 going to P10 at 28m |
| 1180 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P01 |
| 1189 | Drone4 | team | Drone4 going to P01 at 28m |
| 1205 | Drone2 | team | Drone2 going to P13 at 28m |
| 1220 | Drone3 | team | Drone3 going to P02 at 28m |
| 1224 | Drone1 | team | Drone1 going to P05 at 28m |
| 1233 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P10 |
| 1249 | Drone4 | team | Drone4 going to P07 at 28m |
| 1260 | Drone1 | team | Drone1 going to P01 at 28m |
| 1270 | Drone3 | team | Drone3 going to P09 at 28m |
| 1273 | Drone2 | team | Drone2 going to P05 at 28m |
| 1298 | Drone1 | team | Drone1 going to P02 at 28m |
| 1304 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P01 |
| 1305 | Drone3 | team | Drone3 going to P10 at 28m |
| 1326 | Drone1 | team | Drone1 going to P01 at 28m |
| 1334 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P10 |
| 1340 | Drone3 | team | Drone3 going to P12 at 28m |
| 1340 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 1354 | Drone4 | team | Drone4 going to P02 at 28m |
| 1362 | Drone3 | team | Drone3 going to P13 at 28m |
| 1365 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P02 |
| 1380 | Drone2 | team | Drone2 going to P07 at 28m |
| 1395 | Drone1 | team | Drone1 going to P05 at 28m |
| 1412 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P02 |
| 1414 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P05 |
| 1414 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P05 |
| 1434 | Drone4 | team | Drone4 going to P09 at 28m |
| 1443 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P02 |
| 1452 | Drone2 | team | Drone2 going to P10 at 28m |
| 1454 | Drone3 | team | Drone3 going to P01 at 28m |
| 1469 | Drone4 | team | Drone4 going to P13 at 28m |
| 1473 | Drone1 | team | Drone1 going to P02 at 28m |
| 1487 | Drone4 | team | Drone4 going to P12 at 28m |
| 1490 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P02 |
| 1513 | Drone3 | team | Drone3 going to P05 at 28m |
| 1530 | Drone2 | team | Drone2 going to P07 at 28m |
| 1530 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P10 |
| 1539 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P10 |
| 1551 | Drone3 | team | Drone3 going to P01 at 28m |
| 1559 | Drone4 | team | Drone4 going to P10 at 28m |
| 1560 | Drone1 | team | Drone1 going to P09 at 28m |
| 1568 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P01 |
| 1581 | Drone4 | team | Drone4 going to P02 at 28m |
| 1595 | Drone1 | team | Drone1 going to P13 at 28m |
| 1599 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P02 |
| 1608 | Drone2 | team | Drone2 going to P05 at 28m |
| 1613 | Drone1 | team | Drone1 going to P10 at 28m |
| 1630 | Drone2 | team | Drone2 going to P07 at 28m |
| 1639 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P01 |
| 1646 | Drone1 | team | Drone1 going to P12 at 28m |
| 1649 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P07 |
| 1659 | Drone4 | team | Drone4 going to P05 at 28m |
| 1662 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P10 |
| 1679 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P07 |
| 1689 | Drone3 | team | Drone3 going to P09 at 38m to avoid collision with teammates |
| 1706 | Drone4 | team | Drone4 going to P01 at 28m |
| 1712 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P05 |
| 1719 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P01 |
| 1744 | Drone4 | team | Drone4 going to P07 at 38m to avoid collision with Drone2 |
| 1752 | Drone2 | team | Drone2 going to P02 at 28m |
| 1759 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P07 |
| 1772 | Drone3 | team | Drone3 going to P01 at 28m |
| 1789 | Drone1 | team | Drone1 going to P05 at 28m |
| 1802 | Drone2 | team | Drone2 going to P09 at 28m |
| 1816 | Drone4 | team | Drone4 going to P10 at 38m |
| 1825 | Drone3 | team | Drone3 going to P02 at 28m |
| 1840 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P02 |
| 1844 | Drone4 | team | Drone4 going to P07 at 38m |
| 1847 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P01 |
| 1854 | Drone3 | team | Drone3 going to P01 at 28m |
| 1870 | Drone1 | team | Drone1 going to P02 at 28m |
| 1882 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P02 |
| 1887 | Drone2 | team | Drone2 going to P05 at 28m |
| 1892 | Drone3 | team | Drone3 holding to avoid collision with teammates |
| 1902 | Drone4 | team | Drone4 going to P09 at 38m |
| 1917 | Drone1 | team | Drone1 going to P07 at 28m |
| 1927 | Drone1 | team | Drone1 going home to charge |
| 1932 | Drone3 | team | Drone3 going to P07 at 28m |
... and 1123 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 16790 s in all, across 4 vehicles.

The model was asked 1679 times: 17981.2 s in all, median 11.68 s, longest 72.71 s; 11690189 tokens, the largest single choice 15371. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14683 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
