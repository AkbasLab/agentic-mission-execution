# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-27T10:02:20, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` True, `bid` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:13041, Drone2 at http://127.0.0.1:13051, Drone3 at http://127.0.0.1:13081, Drone4 at http://127.0.0.1:13101.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone2 at 0.63 s, Drone4 at 1.85 s, Drone1 at 3.12 s, Drone3 at 3.33 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 138 | 27 | 47 | 22 | 42 | 293 |
| P02 | 144 | 35 | 44 | 25 | 40 | 544 |
| P05 | 126 | 31 | 34 | 18 | 43 | 542 |
| P07 | 170 | 39 | 39 | 43 | 49 | 272 |
| P09 | 115 | 31 | 30 | 28 | 26 | 594 |
| P10 | 135 | 31 | 32 | 35 | 37 | 476 |
| P12 | 99 | 29 | 22 | 27 | 21 | 620 |
| P13 | 110 | 31 | 31 | 26 | 22 | 599 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 35937 | 20.6 | 9 | 329 | 8 | 1 | 300 | 40 at 3 m/s, 214 at 5 m/s, 14 at 8 m/s |
| Drone2 | 39675 | 21.1 | 9 | 344 | 8 | 0 | 308 | 7 at 3 m/s, 269 at 5 m/s, 18 at 8 m/s |
| Drone3 | 31355 | 20.2 | 14 | 318 | 12 | 0 | 298 | 88 at 3 m/s, 145 at 5 m/s, 10 at 8 m/s |
| Drone4 | 38119 | 20.8 | 11 | 348 | 8 | 1 | 321 | 11 at 3 m/s, 270 at 5 m/s, 11 at 8 m/s |

## Teamwork

Of 1175 choices of a place, 100 (8 %) were of one a teammate was at or going to, 475 of one it had claimed and 504 of one only a teammate had, 977 at a height it chose. Words: 1158 to the team, 69 to one teammate.

## The opening bids

Lower: better placed, as each drone's model judged it. — : no usable bid.

| Place | Drone1 | Drone2 | Drone3 | Drone4 |
|---|---|---|---|---|
| P01 | 0.5 | 0.5 | 0.5 | 0.5 |
| P02 | 0.6 | 0.6 | 0.6 | 0.6 |
| P05 | 0.4 | 0.4 | 0.4 | 0.4 |
| P07 | 0.7 | 0.7 | 0.7 | 0.7 |
| P09 | 0.8 | 0.8 | 0.8 | 0.8 |
| P10 | 0.7 | 0.6 | 0.7 | 0.6 |
| P12 | 0.6 | 0.7 | 0.6 | 0.7 |
| P13 | 0.8 | 0.9 | 0.8 | 0.9 |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone2 and Drone3, at 14360 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 3315. Drones in the air are routed 10 m apart.

## What was said (1227 messages)

| At s | From | To | Text |
|---|---|---|---|
| 31 | Drone2 | team | Claiming P01, P05, P07 and taking off. |
| 42 | Drone4 | team | Claiming P02, P09, P10, P12, P13 and taking off. |
| 47 | Drone2 | team | Flying to P01 at 5 m/s. |
| 54 | Drone1 | team | Claiming P03, P06, P08 and taking off. |
| 58 | Drone4 | team | Flying to P02 at 5 m/s. |
| 64 | Drone3 | team | Claiming P03, P06, P08 and taking off. |
| 80 | Drone3 | team | Flying to P05 at 5 m/s. |
| 97 | Drone2 | team | Flying to P05 at 5 m/s. |
| 100 | Drone1 | team | Claiming P07, P09, P10 and flying to P07 at 5 m/s. |
| 127 | Drone4 | team | Flying to P09 at 5 m/s. |
| 130 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone1. |
| 148 | Drone2 | team | Holding for 15 seconds to avoid collision with Drone1. |
| 152 | Drone1 | team | Flying to P10 at 5 m/s. |
| 160 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone1. |
| 163 | Drone4 | team | Flying to P10 at 3 m/s. |
| 173 | Drone2 | team | Flying to P07 at 5 m/s. |
| 180 | Drone3 | team | Flying to P07 at 5 m/s. |
| 180 | Drone1 | team | Flying to P12 at 5 m/s. |
| 203 | Drone1 | team | Flying to P13 at 5 m/s. |
| 203 | Drone3 | team | Flying to P10 at 3 m/s. |
| 207 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone3. |
| 218 | Drone4 | team | Flying to P12 at 5 m/s. |
| 227 | Drone2 | team | Flying to P01 at 5 m/s. |
| 241 | Drone4 | team | Flying to P13 at 5 m/s. |
| 244 | Drone3 | team | Flying to P02 at 5 m/s. |
| 245 | Drone1 | team | Flying to P09 at 5 m/s. |
| 263 | Drone1 | team | Flying to P05 at 5 m/s. |
| 274 | Drone2 | team | Flying to P02 at 3 m/s. |
| 283 | Drone4 | team | Flying to P07 at 5 m/s. |
| 302 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone2. |
| 315 | Drone2 | team | Flying to P01 at 5 m/s. |
| 328 | Drone1 | team | Holding for 10 seconds to avoid collision. |
| 332 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone2. |
| 333 | Drone4 | team | Flying to P09 at 5 m/s. |
| 343 | Drone2 | team | Flying to P07 at 5 m/s. |
| 358 | Drone1 | team | Holding for 30s to avoid Drone2. |
| 382 | Drone4 | team | Flying to P01 at 5 m/s. |
| 389 | Drone2 | team | Flying to P01 at 5 m/s. |
| 398 | Drone1 | team | Flying to P02 at 5 m/s. |
| 405 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone1. |
| 434 | Drone4 | team | Flying to P05 at 5 m/s. |
| 434 | Drone2 | team | Flying to P05 at 5 m/s. |
| 435 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone4. |
| 445 | Drone1 | team | Flying to P01 at 5 m/s. |
| 455 | Drone3 | team | Flying to P07 at 5 m/s. |
| 471 | Drone4 | team | Flying to P02 at 5 m/s. |
| 473 | Drone2 | team | Flying to P02 at 5 m/s. |
| 474 | Drone1 | team | Flying to P07 at 5 m/s. |
| 483 | Drone3 | team | Flying to P09 at 5 m/s. |
| 518 | Drone4 | team | Flying to P01 at 5 m/s. |
| 531 | Drone1 | team | Holding for 30 seconds due to blocked route to P10 |
| 544 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone2. |
| 547 | Drone4 | team | Flying to P02 at 5 m/s. |
| 563 | Drone2 | team | Flying to P01 at 5 m/s. |
| 564 | Drone3 | team | Flying to P13 at 5 m/s. |
| 571 | Drone1 | team | Flying to P12 at 5 m/s. |
| 575 | Drone4 | Drone1 | I am flying to P09. |
| 575 | Drone4 | Drone2 | I am flying to P09. |
| 583 | Drone3 | team | Flying to P10 at 5 m/s. |
| 601 | Drone1 | team | Flying to P13 at 5 m/s. |
| 610 | Drone4 | team | Flying to P10 at 5 m/s. |
| 613 | Drone2 | team | Flying to P02 at 5 m/s. |
| 616 | Drone3 | team | Flying to P12 at 5 m/s. |
| 639 | Drone3 | team | Flying to P01 at 5 m/s. |
| 655 | Drone4 | team | Starting patrol at P02 |
| 673 | Drone1 | team | Flying to P09 at 5 m/s. |
| 685 | Drone2 | team | Flying to P07 at 5 m/s. |
| 691 | Drone1 | team | Flying to P10 at 5 m/s. |
| 708 | Drone3 | team | Taking P01, P02, P03 |
| 739 | Drone2 | team | Flying to P07 at 5 m/s. |
| 742 | Drone4 | team | Starting patrol, covering P01, P02, P03 |
| 766 | Drone2 | team | Flying to P02 at 5 m/s. |
| 779 | Drone1 | Drone2 | I'm flying to P05 |
| 779 | Drone1 | Drone3 | I'm flying to P05 |
| 781 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone2. |
| 801 | Drone3 | team | Flying to P07 at 5 m/s. |
| 812 | Drone4 | team | Holding for 10 seconds to avoid collision. |
| 832 | Drone4 | team | Flying to P02 at 5 m/s. |
| 850 | Drone1 | Drone2 | I am flying to P01. |
| 850 | Drone1 | Drone3 | I am flying to P01. |
| 853 | Drone3 | team | Flying to P10 at 5 m/s. |
| 864 | Drone4 | team | Flying to P05 at 5 m/s. |
| 880 | Drone2 | team | Flying to P13 at 5 m/s. |
| 881 | Drone3 | team | Flying to P12 at 5 m/s. |
| 888 | Drone1 | team | Flying to P02 at 5 m/s. |
| 898 | Drone2 | team | Flying to P10 at 5 m/s. |
| 903 | Drone3 | team | Flying to P13 at 5 m/s. |
| 911 | Drone4 | team | Flying to P07 at 5 m/s. |
| 932 | Drone2 | team | Flying to P12 at 5 m/s. |
| 933 | Drone4 | team | Flying to P10 at 5 m/s. |
| 947 | Drone3 | team | Flying to P09 at 5 m/s. |
| 954 | Drone2 | team | Flying to P01 at 5 m/s. |
| 961 | Drone4 | team | Flying to P07 at 5 m/s. |
| 989 | Drone4 | team | Flying to P09 at 5 m/s. |
| 1000 | Drone3 | team | Flying to P05 at 5 m/s. |
| 1003 | Drone1 | team | Flying to P12 at 5 m/s. |
| 1026 | Drone1 | team | Flying to P13 at 5 m/s. |
| 1039 | Drone4 | team | Flying to P10 at 5 m/s. |
| 1042 | Drone2 | team | Flying to P05 at 5 m/s. |
| 1048 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1074 | Drone4 | team | Flying to P12 at 5 m/s. |
| 1074 | Drone3 | team | Flying to P12 at 5 m/s. |
| 1089 | Drone2 | team | Flying to P07 at 5 m/s. |
| 1096 | Drone4 | team | Flying to P13 at 5 m/s. |
| 1104 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1111 | Drone2 | team | Flying to P09 at 5 m/s. |
| 1148 | Drone4 | team | Holding for 10 seconds to avoid collision. |
| 1159 | Drone1 | team | Flying to P07 at 5 m/s. |
| 1163 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1171 | Drone2 | team | Holding for 10 seconds due to blocked route to P10. |
| 1191 | Drone2 | team | Flying to P10 at 5 m/s. |
| 1193 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1208 | Drone4 | team | Going to P12 |
| 1236 | Drone2 | Drone4 | Holding for 30 seconds to avoid collision at P12 |
| 1250 | Drone4 | team | Flying to P13 at 5 m/s. |
| 1253 | Drone3 | Drone1 | I am heading to P05 |
| 1253 | Drone3 | Drone2 | I am heading to P05 |
| 1276 | Drone2 | team | Flying to P12 at 5 m/s. |
| 1296 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1297 | Drone1 | team | Holding for 10 seconds due to blocked route to P09. |
| 1299 | Drone2 | team | Flying to P13 at 5 m/s. |
| 1300 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1317 | Drone1 | team | Flying to P09 at 5 m/s. |
| 1337 | Drone1 | team | Flying to P10 at 5 m/s. |
| 1337 | Drone3 | team | Holding for 20 seconds due to blocked route to P10. |
| 1351 | Drone2 | team | Holding for 10 seconds due to Drone1 proximity. |
| 1355 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1367 | Drone3 | team | Flying to P10 at 5 m/s. |
| 1371 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1372 | Drone1 | team | Flying to P12 at 3 m/s. |
| 1383 | Drone4 | team | Flying to P05 at 5 m/s. |
| 1397 | Drone3 | team | Flying to P12 at 5 m/s. |
| 1402 | Drone1 | team | Flying to P13 at 5 m/s. |
| 1419 | Drone3 | team | Flying to P09 at 5 m/s. |
| 1429 | Drone2 | team | Flying to P02 at 5 m/s. |
| 1430 | Drone4 | Drone1 | Flying to P07. |
| 1430 | Drone4 | Drone2 | Flying to P07. |
| 1444 | Drone1 | team | Flying to P05 at 5 m/s. |
| 1452 | Drone4 | team | Flying to P10 at 5 m/s. |
| 1458 | Drone2 | team | Flying to P07 at 5 m/s. |
| 1465 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1480 | Drone4 | team | Flying to P12 at 5 m/s. |
| 1501 | Drone1 | team | Flying to P01 at 5 m/s. |
| 1503 | Drone4 | team | Flying to P13 at 5 m/s. |
| 1508 | Drone2 | team | Flying to P10 at 5 m/s. |
| 1514 | Drone3 | team | Flying to P12 at 5 m/s. |
| 1536 | Drone2 | team | Flying to P02 at 5 m/s. |
| 1544 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1549 | Drone1 | team | Holding for 10 seconds due to blocked route to P02. |
| 1569 | Drone1 | team | Flying to P05 at 5 m/s. |
| 1575 | Drone4 | Drone1 | I'm heading to P09 |
| 1575 | Drone4 | Drone2 | I'm heading to P09 |
| 1584 | Drone2 | team | Flying to P07 at 5 m/s. |
| 1593 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1607 | Drone1 | team | Flying to P07 at 3 m/s. |
| 1632 | Drone3 | team | Flying to P05 at 5 m/s. |
| 1634 | Drone2 | team | Flying to P09 at 5 m/s. |
| 1640 | Drone1 | team | Flying to P09 at 5 m/s |
| 1644 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1673 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1679 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1690 | Drone1 | team | Flying to P10 at 5 m/s. |
| 1694 | Drone2 | team | Holding for 30 seconds due to Drone1 proximity. |
| 1701 | Drone3 | team | Flying to P12 at 5 m/s. |
| 1701 | Drone4 | Drone1 | I am flying to P02. |
| 1701 | Drone4 | Drone2 | I am flying to P02. |
| 1725 | Drone1 | team | Flying to P12 at 5 m/s. |
| 1733 | Drone3 | team | Flying to P10 at 5 m/s. |
| 1734 | Drone2 | team | Flying to P13 at 5 m/s. |
| 1747 | Drone1 | team | Flying to P13 at 3 m/s. |
| 1752 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1756 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1777 | Drone4 | team | Flying to P02 at 5 m/s |
| 1784 | Drone3 | team | Flying to P09 at 5 m/s. |
| 1810 | Drone1 | team | Flying to P05 at 5 m/s. |
| 1810 | Drone2 | team | Flying to P05 at 5 m/s. |
| 1824 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1834 | Drone3 | team | Flying to P10 at 5 m/s. |
| 1849 | Drone2 | team | Flying to P07 at 5 m/s. |
| 1866 | Drone1 | team | Flying to P02 at 5 m/s. |
| 1869 | Drone3 | team | Flying to P09 at 5 m/s. |
| 1876 | Drone1 | team | Flying to P10 at 3 m/s. |
| 1886 | Drone1 | team | Returning home to charge. |
| 1889 | Drone3 | team | Holding for 10 seconds, waiting for route to clear |
| 1893 | Drone2 | team | Taking off to continue patrol. |
| 1897 | Drone4 | team | Charging my battery before taking off to patrol. |
| 1908 | Drone2 | team | Flying to P02 at 5 m/s. |
| 1909 | Drone3 | team | Flying to P12 at 5 m/s. |
| 1928 | Drone2 | team | Starting patrol at P01 |
| 1933 | Drone1 | team | Taking off to continue patrol. |
| 1949 | Drone1 | team | Flying to P05 at 3 m/s. |
| 1961 | Drone2 | team | Charging my battery before taking off to continue patrol. |
| 1979 | Drone3 | team | Taking off to continue patrol. |
| 1994 | Drone3 | team | Flying to P01 at 5 m/s. |
| 2015 | Drone1 | team | Flying to P07 at 3 m/s. |
| 2045 | Drone1 | team | Flying to P10 at 3 m/s. |
| 2046 | Drone3 | team | Flying to P02 at 5 m/s. |
| 2055 | Drone1 | team | Returning home to charge due to low battery |
| 2101 | Drone3 | team | Taking off to continue patrol. |
| 2127 | Drone3 | team | Holding for 10 seconds, waiting for route to clear |
... and 1027 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 15930 s in all, across 4 vehicles.

The model was asked 1593 times: 20327.2 s in all, median 13.31 s, longest 29.62 s; 11704660 tokens, the largest single choice 16438. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14451 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
