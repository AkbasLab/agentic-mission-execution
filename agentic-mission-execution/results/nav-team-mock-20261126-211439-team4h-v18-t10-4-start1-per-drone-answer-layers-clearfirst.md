# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-26T21:14:36, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:12761, Drone2 at http://127.0.0.1:12771, Drone3 at http://127.0.0.1:12801, Drone4 at http://127.0.0.1:12821.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone4 at 1.28 s, Drone3 at 2.45 s, Drone1 at 2.58 s, Drone2 at 3.56 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 145 | 38 | 39 | 35 | 33 | 389 |
| P02 | 139 | 40 | 35 | 31 | 33 | 484 |
| P05 | 137 | 37 | 39 | 30 | 31 | 507 |
| P07 | 152 | 40 | 45 | 29 | 38 | 375 |
| P09 | 105 | 30 | 26 | 22 | 27 | 566 |
| P10 | 109 | 26 | 26 | 24 | 33 | 687 |
| P12 | 84 | 22 | 17 | 21 | 24 | 695 |
| P13 | 61 | 18 | 13 | 15 | 15 | 976 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 34495 | 20.3 | 7 | 339 | 12 | 4 | 337 | 7 at 3 m/s, 253 at 5 m/s, 2 at 8 m/s |
| Drone2 | 34086 | 21.3 | 9 | 331 | 8 | 1 | 327 | 9 at 3 m/s, 242 at 5 m/s, 2 at 8 m/s |
| Drone3 | 28422 | 21.1 | 7 | 284 | 6 | 0 | 281 | 123 at 3 m/s, 91 at 5 m/s, 2 at 8 m/s |
| Drone4 | 33089 | 20.6 | 7 | 319 | 6 | 0 | 309 | 38 at 3 m/s, 199 at 5 m/s, 6 at 8 m/s |

## Teamwork

Of 1191 choices of a place, 62 (5 %) were of one a teammate was at or going to, 841 at a height it chose. Words: 1254 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 2.3 m (Drone1 and Drone2, at 1974 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 3522. Drones in the air are routed 10 m apart.

## What was said (1254 messages)

| At s | From | To | Text |
|---|---|---|---|
| 17 | Drone4 | team | Drone4 going to P01 |
| 18 | Drone3 | team | Drone3 going to P05 |
| 29 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 30 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 49 | Drone1 | team | Drone1 going to P07 |
| 50 | Drone2 | team | Drone2 going to P07 |
| 67 | Drone4 | team | Drone4 going to P02 |
| 84 | Drone2 | team | Drone2 going to P10 |
| 89 | Drone3 | team | Drone3 holding to avoid Drone2 at P07 |
| 97 | Drone4 | team | Drone4 going to P05 |
| 105 | Drone2 | team | Drone2 going to P09 |
| 113 | Drone1 | team | Drone1 holding to avoid Drone2 at P10 |
| 119 | Drone3 | team | Drone3 going to P07 |
| 133 | Drone1 | team | Drone1 going to P10 |
| 141 | Drone2 | team | Drone2 going to P13 |
| 149 | Drone3 | team | Drone3 going to P01 |
| 161 | Drone2 | team | Drone2 going to P02 |
| 161 | Drone1 | team | Drone1 going to P12 |
| 175 | Drone4 | team | Drone4 going to P07 |
| 184 | Drone1 | team | Drone1 going to P13 |
| 198 | Drone4 | team | Drone4 going to P09 |
| 204 | Drone2 | team | Drone2 going to P05 |
| 217 | Drone3 | team | Drone3 going to P02 |
| 236 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 251 | Drone2 | team | Drone2 going to P01 |
| 256 | Drone1 | team | Drone1 going to P01 |
| 258 | Drone3 | team | Drone3 going to P07 |
| 259 | Drone4 | team | Drone4 holding to avoid blockage at P05 |
| 291 | Drone2 | team | Drone2 going to P02 |
| 299 | Drone4 | team | Drone4 going to P10 |
| 314 | Drone1 | team | Drone1 going to P05 |
| 321 | Drone2 | team | Drone2 going to P05 |
| 334 | Drone3 | team | Drone3 going to P02 |
| 344 | Drone4 | team | Drone4 holding to avoid blockage at P07 |
| 353 | Drone1 | team | Drone1 going to P07 |
| 375 | Drone1 | team | Drone1 going to P09 |
| 379 | Drone2 | team | Drone2 holding to avoid blockage at P07 |
| 384 | Drone4 | team | Drone4 going to P12 |
| 399 | Drone2 | team | Drone2 going to P07 |
| 406 | Drone4 | team | Drone4 going to P13 |
| 411 | Drone3 | team | Drone3 going to P01 |
| 422 | Drone2 | team | Drone2 going to P10 |
| 425 | Drone1 | team | Drone1 going to P02 |
| 450 | Drone2 | team | Drone2 going to P12 |
| 451 | Drone3 | team | Drone3 going to P05 |
| 458 | Drone4 | team | Drone4 holding to avoid blockage at P01 |
| 469 | Drone1 | team | Drone1 holding to avoid blockage at P05 |
| 472 | Drone2 | team | Drone2 going to P09 |
| 489 | Drone1 | team | Drone1 going to P01 |
| 508 | Drone4 | team | Drone4 holding to avoid blockage at P01 |
| 509 | Drone3 | team | Drone3 going to P07 |
| 518 | Drone1 | team | Drone1 going to P07 |
| 528 | Drone2 | team | Drone2 holding to avoid blockage at P07 |
| 548 | Drone2 | team | Drone2 going to P01 |
| 548 | Drone4 | team | Drone4 going to P01 |
| 549 | Drone3 | team | Drone3 holding to avoid blockage at P09 |
| 565 | Drone1 | team | Drone1 going to P10 |
| 589 | Drone3 | team | Drone3 going to P10 |
| 593 | Drone1 | team | Drone1 going to P12 |
| 600 | Drone2 | team | Drone2 going to P02 |
| 616 | Drone1 | team | Drone1 going to P13 |
| 619 | Drone4 | team | Drone4 holding to avoid blockage at P01 |
| 628 | Drone3 | team | Drone3 going to P12 |
| 630 | Drone2 | team | Drone2 going to P05 |
| 658 | Drone1 | team | Drone1 going to P09 |
| 659 | Drone4 | team | Drone4 going to P07 |
| 669 | Drone3 | team | Drone3 holding to avoid blockage at P09 |
| 676 | Drone1 | team | Drone1 going to P01 |
| 677 | Drone2 | team | Drone2 going to P07 at 38m |
| 706 | Drone2 | team | Drone2 going to P10 |
| 709 | Drone3 | team | Drone3 going to P09 |
| 715 | Drone4 | team | Drone4 holding to avoid blockage at P07 |
| 729 | Drone1 | team | Drone1 going to P02 |
| 744 | Drone2 | team | Drone2 holding to avoid blockage at P02 |
| 758 | Drone1 | team | Drone1 going to P05 |
| 764 | Drone2 | team | Drone2 going to P01 |
| 765 | Drone4 | team | Drone4 holding to avoid blockage at P10 |
| 778 | Drone3 | team | Drone3 going to P02 |
| 805 | Drone1 | team | Drone1 going to P07 at 38m |
| 813 | Drone2 | team | Drone2 going to P09 at 38m |
| 815 | Drone4 | team | Drone4 holding to avoid blockage at P09 |
| 828 | Drone3 | team | Drone3 going to P01 |
| 829 | Drone1 | team | Drone1 going to P10 |
| 855 | Drone4 | team | Drone4 going to P02 |
| 857 | Drone1 | team | Drone1 going to P12 |
| 869 | Drone3 | team | Drone3 going to P05 at 28m |
| 875 | Drone2 | team | Drone2 holding to avoid blockage at P12 |
| 879 | Drone1 | team | Drone1 going to P10 |
| 895 | Drone2 | team | Drone2 going to P07 at 38m |
| 902 | Drone1 | team | Drone1 going to P07 at 28m |
| 907 | Drone4 | team | Drone4 going to P01 |
| 940 | Drone3 | team | Drone3 holding to avoid blockage at P07 |
| 942 | Drone1 | team | Drone1 holding to avoid blockage at P01 |
| 944 | Drone2 | team | Drone2 going to P02 at 38m |
| 947 | Drone4 | team | Drone4 holding to avoid blockage at P01 |
| 980 | Drone3 | team | Drone3 going to P09 |
| 982 | Drone1 | team | Drone1 holding to avoid blockage at P05 |
| 994 | Drone2 | team | Drone2 going to P05 at 38m |
| 997 | Drone4 | team | Drone4 holding to avoid blockage at P01 |
| 1012 | Drone1 | team | Drone1 going to P13 at 28m |
| 1037 | Drone4 | team | Drone4 going to P07 |
| 1041 | Drone2 | team | Drone2 going to P02 at 38m |
| 1062 | Drone1 | team | Drone1 going to P01 at 28m |
| 1064 | Drone3 | team | Drone3 going to P10 at 28m |
| 1082 | Drone4 | team | Drone4 going to P05 |
| 1090 | Drone3 | team | Drone3 going to P12 at 38m |
| 1098 | Drone2 | team | Drone2 holding to avoid blockage at P09 |
| 1105 | Drone4 | team | Drone4 going to P07 |
| 1118 | Drone2 | team | Drone2 going to P09 at 38m |
| 1120 | Drone1 | team | Drone1 going to P05 at 28m |
| 1124 | Drone3 | team | Drone3 going to P10 at 38m |
| 1138 | Drone4 | team | Drone4 holding to avoid blockage at P07 |
| 1153 | Drone2 | team | Drone2 going to P13 at 38m |
| 1154 | Drone3 | team | Drone3 going to P01 at 28m |
| 1169 | Drone1 | team | Drone1 holding to avoid blockage at P01 |
| 1171 | Drone2 | team | Drone2 going to P02 at 38m |
| 1178 | Drone4 | team | Drone4 going to P10 |
| 1199 | Drone1 | team | Drone1 going to P07 at 28m |
| 1206 | Drone4 | team | Drone4 going to P12 |
| 1213 | Drone2 | team | Drone2 going to P12 at 38m |
| 1221 | Drone1 | team | Drone1 going to P05 at 28m |
| 1229 | Drone4 | team | Drone4 going to P13 |
| 1234 | Drone3 | team | Drone3 going to P02 |
| 1243 | Drone1 | team | Drone1 going to P02 at 38m |
| 1271 | Drone2 | team | Drone2 going to P01 at 28m |
| 1276 | Drone3 | team | Drone3 going to P05 at 28m |
| 1281 | Drone4 | team | Drone4 holding to avoid blockage at P09 |
| 1292 | Drone1 | team | Drone1 going to P09 at 28m |
| 1328 | Drone1 | team | Drone1 going to P10 at 28m |
| 1331 | Drone4 | team | Drone4 holding to avoid blockage at P02 |
| 1332 | Drone2 | team | Drone2 going to P02 at 38m |
| 1350 | Drone3 | team | Drone3 going to P07 at 28m |
| 1363 | Drone2 | team | Drone2 going to P01 at 28m |
| 1363 | Drone1 | team | Drone1 going to P12 at 38m |
| 1380 | Drone3 | team | Drone3 going to P05 at 28m |
| 1381 | Drone4 | team | Drone4 holding to avoid blockage at P01 |
| 1388 | Drone1 | team | Drone1 going to P02 at 38m |
| 1393 | Drone2 | team | Drone2 going to P02 at 28m |
| 1410 | Drone3 | team | Drone3 going to P07 at 28m |
| 1421 | Drone4 | team | Drone4 going to P09 |
| 1422 | Drone2 | team | Drone2 going to P05 at 28m |
| 1446 | Drone1 | team | Drone1 going to P01 at 28m |
| 1449 | Drone4 | team | Drone4 holding to avoid blockage at P09 |
| 1450 | Drone3 | team | Drone3 holding at P07 for 30s due to blocked route to P10 |
| 1469 | Drone2 | team | Drone2 going to P02 at 38m |
| 1476 | Drone1 | team | Drone1 going to P13 at 38m |
| 1489 | Drone4 | team | Drone4 going to P10 |
| 1500 | Drone3 | team | Drone3 holding at P07 for 30s due to blocked route to P10 |
| 1518 | Drone2 | team | Drone2 going to P01 at 28m |
| 1524 | Drone4 | team | Drone4 going to P12 |
| 1540 | Drone3 | team | Drone3 going to P05 at 28m |
| 1545 | Drone1 | team | Drone1 holding at P13 for 30s due to blocked route to P09 |
| 1547 | Drone4 | team | Drone4 going to P02 |
| 1548 | Drone2 | team | Drone2 going to P07 at 38m |
| 1570 | Drone3 | team | Drone3 going to P09 at 28m |
| 1585 | Drone1 | team | Drone1 going to P10 at 28m |
| 1607 | Drone4 | team | Drone4 going to P01 |
| 1620 | Drone2 | team | Drone2 going to P05 at 28m |
| 1620 | Drone1 | team | Drone1 going to P12 at 28m |
| 1637 | Drone4 | team | Drone4 going to P07 |
| 1653 | Drone1 | team | Drone1 holding at P12 for 30s due to blocked route to P07 |
| 1654 | Drone2 | team | Drone2 holding at P05 for 30s due to blocked route to P07 |
| 1655 | Drone3 | team | Drone3 going to P13 at 28m |
| 1678 | Drone3 | team | Drone3 going to P01 at 28m |
| 1683 | Drone4 | team | Drone4 going to P10 |
| 1694 | Drone2 | team | Drone2 going to P07 at 28m |
| 1703 | Drone1 | team | Drone1 holding at P12 for 30s due to blocked route to P10 |
| 1711 | Drone4 | team | Drone4 going to P02 |
| 1716 | Drone2 | team | Drone2 going to P09 at 38m |
| 1743 | Drone1 | team | Drone1 going to P10 at 28m |
| 1759 | Drone4 | team | Drone4 going to P05 |
| 1765 | Drone1 | team | Drone1 going to P07 at 28m |
| 1769 | Drone3 | team | Drone3 going to P02 at 28m |
| 1803 | Drone1 | team | Drone1 holding at P07 for 30s due to blocked route to P01 |
| 1806 | Drone4 | team | Drone4 going to P10 |
| 1820 | Drone3 | team | Drone3 holding at P02 for 30s due to blocked route to P10 |
| 1843 | Drone1 | team | Drone1 going to P05 at 28m |
| 1844 | Drone4 | team | Drone4 going to P12 at 28m |
| 1855 | Drone2 | team | Drone2 taking off to visit P09, P10, and P13 |
| 1860 | Drone3 | team | Drone3 going to P01 at 28m |
| 1866 | Drone4 | team | Drone4 going to P07 at 28m |
| 1875 | Drone1 | team | Drone1 holding at P05 for 30s due to blocked route to P01 |
| 1881 | Drone2 | team | Drone2 holding for 30s due to blocked route to P09 |
| 1895 | Drone1 | team | Drone1 holding for 30s due to blocked route home |
| 1896 | Drone4 | team | Drone4 going to P09 at 28m |
| 1900 | Drone3 | team | Drone3 going to P02 at 28m |
| 1915 | Drone1 | team | Drone1 holding for 30s due to blocked route home |
| 1921 | Drone2 | team | Drone2 going to P01 at 28m |
| 1941 | Drone3 | team | Drone3 going to P01 at 28m |
| 1946 | Drone4 | team | Drone4 going to P13 at 28m |
| 1954 | Drone2 | team | Drone2 taking off to visit P02, P10, and P13 |
| 1979 | Drone2 | team | Drone2 holding for 30s due to blocked route to P07 |
| 1981 | Drone3 | team | Drone3 going to P07 at 28m |
| 1991 | Drone3 | team | Drone3 returning home to charge due to low battery |
| 2019 | Drone2 | team | Drone2 going to P05 at 28m |
| 2069 | Drone3 | team | Drone3 charging at home due to low battery |
| 2081 | Drone2 | team | Drone2 going to P07 at 28m |
| 2103 | Drone2 | team | Drone2 going to P10 at 28m |
| 2113 | Drone2 | team | Drone2 returning home to charge due to low battery |
| 2164 | Drone2 | team | Drone2 charging at home due to low battery |
... and 1054 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 15370 s in all, across 4 vehicles.

The model was asked 1537 times: 16694.6 s in all, median 11.63 s, longest 74.72 s; 10709954 tokens, the largest single choice 15716. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14671 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 2.3 m in the air, all landed on their pads.
