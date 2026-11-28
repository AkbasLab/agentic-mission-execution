# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-27T00:48:29, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` True, `bid` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:13001, Drone2 at http://127.0.0.1:13011, Drone3 at http://127.0.0.1:13041, Drone4 at http://127.0.0.1:13061.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone4 at 1.28 s, Drone3 at 2.45 s, Drone1 at 2.58 s, Drone2 at 3.56 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 144 | 33 | 30 | 36 | 45 | 597 |
| P02 | 144 | 31 | 35 | 35 | 43 | 649 |
| P05 | 126 | 25 | 27 | 30 | 44 | 608 |
| P07 | 152 | 37 | 38 | 36 | 41 | 576 |
| P09 | 100 | 28 | 25 | 26 | 21 | 565 |
| P10 | 113 | 31 | 31 | 28 | 23 | 698 |
| P12 | 126 | 38 | 37 | 28 | 23 | 618 |
| P13 | 98 | 29 | 22 | 29 | 18 | 693 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 35626 | 20.5 | 11 | 337 | 12 | 3 | 313 | 12 at 3 m/s, 237 at 5 m/s, 15 at 8 m/s |
| Drone2 | 37093 | 21.1 | 10 | 331 | 13 | 2 | 305 | 11 at 3 m/s, 232 at 5 m/s, 17 at 8 m/s |
| Drone3 | 35386 | 21.2 | 10 | 340 | 11 | 2 | 319 | 6 at 3 m/s, 241 at 5 m/s, 15 at 8 m/s |
| Drone4 | 36966 | 21.0 | 11 | 349 | 9 | 1 | 335 | 5 at 3 m/s, 255 at 5 m/s, 14 at 8 m/s |

## Teamwork

Of 1195 choices of a place, 102 (8 %) were of one a teammate was at or going to, 452 of one it had claimed and 493 of one only a teammate had, 932 at a height it chose. Words: 1178 to the team, 94 to one teammate.

## The opening bids

Lower: better placed, as each drone's model judged it. — : no usable bid.

| Place | Drone1 | Drone2 | Drone3 | Drone4 |
|---|---|---|---|---|
| P01 | 0.5 | 0.5 | 0.5 | 0.5 |
| P02 | 0.6 | 0.6 | 0.6 | 0.6 |
| P05 | 0.4 | 0.4 | 0.4 | 0.4 |
| P07 | 0.7 | 0.7 | 0.7 | 0.7 |
| P09 | 0.8 | 0.8 | 0.8 | 0.8 |
| P10 | 0.7 | 0.7 | 0.6 | 0.6 |
| P12 | 0.6 | 0.6 | 0.7 | 0.7 |
| P13 | 0.8 | 0.8 | 0.9 | 0.9 |

## Kept apart

The closest two drones came in the air: 2.2 m (Drone1 and Drone2, at 1988 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 3665. Drones in the air are routed 10 m apart.

## What was said (1272 messages)

| At s | From | To | Text |
|---|---|---|---|
| 32 | Drone4 | team | Claiming P01, P05, P07 and taking off. |
| 43 | Drone3 | team | Claiming P02, P09, P10, P12, P13 and taking off. |
| 48 | Drone4 | team | Flying to P01 at 5 m/s. |
| 54 | Drone1 | team | Claiming P02, P09, P10 and taking off. |
| 59 | Drone3 | team | Flying to P02 at 5 m/s. |
| 64 | Drone2 | team | Claiming P02, P09, P10 and taking off. |
| 70 | Drone1 | team | Flying to P05 at 5 m/s. |
| 80 | Drone2 | team | Flying to P02 at 5 m/s. |
| 98 | Drone4 | team | Flying to P05 at 5 m/s. |
| 112 | Drone1 | team | Flying to P07 at 5 m/s. |
| 128 | Drone3 | team | Flying to P09 at 5 m/s. |
| 138 | Drone4 | team | Flying to P07 at 3 m/s. |
| 152 | Drone2 | team | Flying to P09 at 5 m/s. |
| 162 | Drone3 | team | Flying to P10 at 5 m/s. |
| 179 | Drone4 | team | Flying to P10 at 3 m/s. |
| 184 | Drone1 | team | Holding for 20 seconds to avoid collision with Drone3. |
| 196 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone3. |
| 197 | Drone3 | team | Flying to P12 at 5 m/s. |
| 214 | Drone1 | team | Flying to P12 at 5 m/s to avoid collision with Drone3. |
| 220 | Drone3 | team | Flying to P13 at 5 m/s. |
| 228 | Drone4 | team | Holding for 30 seconds to avoid collision with Drone3. |
| 236 | Drone2 | team | Flying to P13 at 5 m/s. |
| 254 | Drone2 | team | Flying to P01 at 5 m/s. |
| 256 | Drone1 | team | Flying to P10 at 5 m/s to avoid collision. |
| 262 | Drone3 | team | Flying to P01 at 5 m/s. |
| 268 | Drone4 | team | Flying to P12 at 3 m/s. |
| 280 | Drone1 | team | Flying to P12 at 5 m/s. |
| 299 | Drone4 | team | Flying to P13 at 5 m/s. |
| 303 | Drone1 | team | Flying to P13 at 5 m/s. |
| 313 | Drone2 | team | Flying to P05 at 5 m/s. |
| 330 | Drone3 | team | Holding for 30 seconds to avoid collision with Drone2. |
| 341 | Drone4 | team | Flying to P02 at 5 m/s. |
| 345 | Drone1 | team | Flying to P02 at 5 m/s. |
| 350 | Drone2 | team | Flying to P07 at 5 m/s. |
| 370 | Drone3 | team | Flying to P05 at 5 m/s. |
| 372 | Drone2 | team | Flying to P10 at 5 m/s. |
| 387 | Drone1 | team | Flying to P09 at 5 m/s. |
| 394 | Drone4 | team | Holding for 30 seconds to avoid collision with Drone1. |
| 400 | Drone2 | team | Flying to P12 at 5 m/s. |
| 409 | Drone3 | Drone1 | I am flying to P07. |
| 409 | Drone3 | Drone2 | I am flying to P07. |
| 423 | Drone2 | team | Flying to P13 at 5 m/s. |
| 431 | Drone3 | team | Flying to P01 at 5 m/s. |
| 431 | Drone1 | team | Holding for 30 seconds to avoid collision with Drone3. |
| 434 | Drone4 | Drone1 | I am flying to P01. |
| 434 | Drone4 | Drone2 | I am flying to P01. |
| 465 | Drone2 | team | Flying to P09 at 5 m/s. |
| 471 | Drone1 | team | Flying to P10 at 5 m/s. |
| 474 | Drone4 | team | Holding for 30 seconds to avoid collision with Drone3. |
| 476 | Drone3 | team | Flying to P02 at 5 m/s. |
| 506 | Drone1 | team | Flying to P12 at 5 m/s. |
| 523 | Drone2 | team | Waiting for Drone3 to move from P02 |
| 545 | Drone3 | team | Starting patrol, covering P01, P02, P03 |
| 553 | Drone4 | team | Flying to P07 at 5 m/s. |
| 569 | Drone1 | team | Flying to P09 at 5 m/s. |
| 574 | Drone3 | team | Flying to P02 at 5 m/s. |
| 591 | Drone4 | team | Holding for 30 seconds to avoid collision with Drone2. |
| 598 | Drone2 | team | Holding position for 10 seconds to avoid collision with Drone4. |
| 599 | Drone1 | team | Waiting for 30s to avoid collision with Drone2. |
| 604 | Drone3 | Drone1 | I am going to P05. |
| 604 | Drone3 | Drone2 | I am going to P05. |
| 628 | Drone2 | team | Holding position for 10 seconds to avoid collision with Drone4. |
| 631 | Drone4 | team | Flying to P10 at 5 m/s. |
| 639 | Drone1 | team | Flying to P12 at 5 m/s. |
| 648 | Drone2 | team | Flying to P12 at 5 m/s. |
| 651 | Drone3 | Drone1 | I am flying to P01. |
| 651 | Drone3 | Drone2 | I am flying to P01. |
| 659 | Drone4 | team | Flying to P07 at 5 m/s. |
| 681 | Drone2 | team | Flying to P13 at 5 m/s. |
| 685 | Drone1 | team | Flying to P13 at 5 m/s. |
| 699 | Drone3 | team | Starting patrol, covering P01 and P02 |
| 709 | Drone4 | team | I am flying to P02 at 5 m/s. |
| 711 | Drone3 | team | Flying to P02 at 5 m/s. |
| 723 | Drone2 | team | Flying to P12 at 5 m/s. |
| 741 | Drone3 | team | Flying to P05 at 5 m/s. |
| 752 | Drone1 | team | Flying to P10 at 5 m/s. |
| 756 | Drone4 | team | I am flying to P01 at 5 m/s. |
| 775 | Drone2 | Drone3 | Waiting for you to pass. |
| 785 | Drone4 | team | Flying to P02 at 5 m/s. |
| 787 | Drone1 | team | Flying to P12 at 5 m/s. |
| 788 | Drone3 | team | Flying to P07 at 5 m/s. |
| 795 | Drone2 | team | Flying to P07 at 5 m/s. |
| 810 | Drone1 | team | Flying to P13 at 5 m/s. |
| 813 | Drone4 | team | Flying to P01 at 5 m/s. |
| 825 | Drone2 | team | Flying to P05 at 5 m/s. |
| 842 | Drone4 | team | Flying to P02 at 5 m/s. |
| 857 | Drone2 | team | Holding at P05 for 10 seconds. |
| 860 | Drone3 | team | Holding for 20s to avoid collision with Drone2. |
| 862 | Drone1 | team | Waiting for Drone3 to move from P07 |
| 877 | Drone2 | team | Flying to P09 at 5 m/s. |
| 880 | Drone4 | team | Holding for 30 seconds due to blocked route to P09. |
| 887 | Drone1 | Drone2 | I am flying to P01. |
| 887 | Drone1 | Drone3 | I am flying to P01. |
| 890 | Drone3 | team | I am flying to P10 at 5 m/s. |
| 920 | Drone4 | team | Flying to P05 at 5 m/s. |
| 928 | Drone3 | team | Holding for 20s to avoid collision with Drone4. |
| 932 | Drone2 | team | Flying to P10 at 5 m/s. |
| 945 | Drone1 | team | Flying to P02 at 5 m/s. |
| 958 | Drone3 | team | Flying to P12 at 5 m/s. |
| 967 | Drone2 | team | Flying to P12 at 3 m/s. |
| 967 | Drone4 | Drone1 | I am flying to P07. |
| 967 | Drone4 | Drone2 | I am flying to P07. |
| 974 | Drone1 | Drone2 | I am flying to P07 |
| 974 | Drone1 | Drone3 | I am flying to P07 |
| 981 | Drone3 | team | Flying to P10 at 5 m/s. |
| 997 | Drone2 | team | Flying to P13 at 5 m/s. |
| 999 | Drone4 | team | Holding for 30 seconds due to blocked route to P09. |
| 1003 | Drone3 | team | Flying to P13 at 5 m/s. |
| 1024 | Drone1 | team | Flying to P01 at 5 m/s. |
| 1037 | Drone3 | team | Flying to P09 at 5 m/s. |
| 1039 | Drone2 | team | Flying to P02 at 5 m/s. |
| 1039 | Drone4 | team | Flying to P09 at 5 m/s. |
| 1055 | Drone3 | team | Flying to P13 at 5 m/s. |
| 1069 | Drone1 | team | Flying to P05 at 5 m/s. |
| 1073 | Drone3 | team | Flying to P12 at 5 m/s. |
| 1081 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1089 | Drone4 | team | Flying to P13 at 5 m/s. |
| 1108 | Drone1 | team | Flying to P02 at 5 m/s. |
| 1110 | Drone2 | team | Flying to P07 at 5 m/s. |
| 1115 | Drone3 | Drone1 | I am going to P02. |
| 1115 | Drone3 | Drone2 | I am going to P02. |
| 1117 | Drone4 | team | Holding for 30 seconds due to blocked route to P02. |
| 1155 | Drone1 | team | Flying to P09 at 5 m/s. |
| 1157 | Drone4 | team | Flying to P10 at 5 m/s. |
| 1165 | Drone2 | team | Holding at P07 for 30 seconds due to blocked route to P09. |
| 1185 | Drone3 | team | Starting patrol at P01 |
| 1190 | Drone4 | team | Flying to P12 at 5 m/s. |
| 1199 | Drone1 | team | Holding at P09 for 30 seconds due to blocked route to P10. |
| 1205 | Drone2 | team | Flying to P10 at 5 m/s. |
| 1213 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1215 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1233 | Drone2 | team | Flying to P12 at 5 m/s. |
| 1244 | Drone3 | team | Flying to P05 at 5 m/s. |
| 1257 | Drone1 | team | Flying to P01 at 5 m/s. |
| 1266 | Drone2 | team | Holding at P12 for 30 seconds due to blocked route to P10. |
| 1271 | Drone4 | team | Flying to P07 at 5 m/s. |
| 1301 | Drone3 | team | Holding at P05 for 30 seconds due to blocked route to P02. |
| 1306 | Drone2 | team | Flying to P09 at 5 m/s. |
| 1316 | Drone1 | team | Flying to P02 at 5 m/s. |
| 1321 | Drone4 | team | Flying to P10 at 5 m/s. |
| 1354 | Drone1 | team | Holding for 30 seconds due to blocked route to P07. |
| 1359 | Drone4 | team | Waiting to avoid collision with Drone1 at P02 |
| 1361 | Drone2 | team | Starting patrol at P12 |
| 1371 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1389 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1393 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1407 | Drone2 | team | Flying to P13 at 5 m/s. |
| 1438 | Drone1 | team | Flying to P07 at 5 m/s. |
| 1438 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1453 | Drone2 | team | Flying to P05 at 5 m/s. |
| 1466 | Drone4 | team | Flying to P09 at 5 m/s. |
| 1474 | Drone1 | team | Holding at P07 for 30 seconds due to blocked route to P10. |
| 1480 | Drone3 | team | Holding for 30 seconds due to blocked route to P09. |
| 1511 | Drone4 | team | Holding at P09 for 30 seconds due to blocked route to P10. |
| 1514 | Drone1 | team | Flying to P10 at 5 m/s. |
| 1530 | Drone3 | team | Going to P13 |
| 1542 | Drone1 | team | Flying to P12 at 5 m/s. |
| 1546 | Drone2 | Drone1 | I am flying to P12. |
| 1546 | Drone2 | Drone3 | I am flying to P12. |
| 1565 | Drone1 | team | Flying to P13 at 5 m/s. |
| 1569 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1573 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1578 | Drone2 | team | Holding at P12 for 30 seconds due to blocked route to P13. |
| 1607 | Drone1 | team | Flying to P02 at 5 m/s. |
| 1618 | Drone2 | team | Flying to P07 at 5 m/s. |
| 1627 | Drone4 | team | Flying to P05 at 5 m/s. |
| 1643 | Drone3 | team | Flying to P12 at 5 m/s. |
| 1649 | Drone1 | team | Flying to P09 at 5 m/s. |
| 1658 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone1. |
| 1675 | Drone4 | team | Holding at P05 for 30 seconds due to blocked route to P07. |
| 1683 | Drone1 | team | Flying to P13 at 5 m/s. |
| 1698 | Drone2 | team | Flying to P10 at 5 m/s. |
| 1701 | Drone1 | team | Flying to P01 at 5 m/s. |
| 1703 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1715 | Drone4 | team | Flying to P07 at 5 m/s. |
| 1726 | Drone2 | team | Flying to P12 at 5 m/s. |
| 1737 | Drone4 | team | Flying to P09 at 5 m/s. |
| 1749 | Drone2 | team | Flying to P13 at 5 m/s. |
| 1760 | Drone1 | team | Flying to P05 at 5 m/s. |
| 1773 | Drone3 | team | Holding at P02 for 30 seconds due to route blockage. |
| 1786 | Drone4 | team | Flying to P10 at 5 m/s. |
| 1791 | Drone2 | team | Flying to P07 at 5 m/s. |
| 1798 | Drone1 | team | Flying to P07 at 5 m/s. |
| 1813 | Drone3 | team | Flying to P09 at 5 m/s. |
| 1820 | Drone1 | team | Flying to P10 at 3 m/s. |
| 1821 | Drone4 | team | Flying to P12 at 5 m/s. |
| 1841 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1844 | Drone4 | team | Flying to P13 at 5 m/s. |
| 1847 | Drone3 | team | Flying to P10 at 5 m/s. |
| 1860 | Drone1 | team | Flying to P12 at 5 m/s. |
| 1882 | Drone1 | team | Flying to P10 at 3 m/s. |
| 1882 | Drone3 | team | Flying to P12 at 5 m/s. |
| 1886 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1886 | Drone2 | team | Flying to P02 at 5 m/s. |
| 1892 | Drone3 | team | Returning home to charge due to low battery |
| 1896 | Drone4 | team | Returning home to charge due to low battery. |
| 1913 | Drone1 | team | Flying to P12 at 5 m/s. |
| 1915 | Drone2 | team | Flying to P05 at 5 m/s. |
| 1959 | Drone3 | team | Charging at home due to low battery. |
| 1981 | Drone4 | team | Charging at home due to low battery. |
... and 1072 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 16790 s in all, across 4 vehicles.

The model was asked 1679 times: 20976.0 s in all, median 13.12 s, longest 60.08 s; 12271863 tokens, the largest single choice 16449. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14691 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 2.2 m in the air, all landed on their pads.
