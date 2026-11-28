# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-25T19:27:42, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:12521, Drone2 at http://127.0.0.1:12531, Drone3 at http://127.0.0.1:12561, Drone4 at http://127.0.0.1:12581.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **0**: the agents began Drone3 at 1.29 s, Drone2 at 2.22 s, Drone1 at 2.66 s, Drone4 at 4.22 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 111 | 28 | 31 | 28 | 24 | 976 |
| P02 | 101 | 30 | 27 | 22 | 22 | 1060 |
| P05 | 101 | 26 | 25 | 22 | 28 | 1124 |
| P07 | 97 | 26 | 25 | 19 | 27 | 1096 |
| P09 | 73 | 18 | 15 | 19 | 21 | 1667 |
| P10 | 60 | 13 | 18 | 14 | 15 | 1884 |
| P12 | 36 | 5 | 7 | 13 | 11 | 2302 |
| P13 | 26 | 5 | 6 | 9 | 6 | 2302 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 23769 | 20.8 | 7 | 306 | 10 | 1 | 298 | 157 at 5 m/s, 3 at 8 m/s |
| Drone2 | 24365 | 20.6 | 6 | 302 | 7 | 0 | 295 | 162 at 5 m/s, 3 at 8 m/s |
| Drone3 | 23456 | 20.8 | 9 | 307 | 9 | 0 | 299 | 154 at 5 m/s, 5 at 8 m/s |
| Drone4 | 23413 | 20.8 | 7 | 316 | 14 | 0 | 309 | 162 at 5 m/s, 4 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 5 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 5416. Drones in the air are routed 10 m apart.

## What was said (1201 messages)

| At s | From | To | Text |
|---|---|---|---|
| 17 | Drone3 | team | Drone3 going to P01 |
| 30 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 48 | Drone2 | team | Drone2 going to P02 |
| 77 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 79 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 89 | Drone4 | team | Drone4 going to P07 |
| 117 | Drone2 | team | Drone2 going to P05 |
| 119 | Drone1 | team | Drone1 going to P09 |
| 122 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 127 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 167 | Drone3 | team | Drone3 going to P02 |
| 172 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 175 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 197 | Drone3 | team | Drone3 going to P10 |
| 205 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 211 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 222 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 225 | Drone2 | team | Drone2 going to P01 |
| 254 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 261 | Drone1 | team | Drone1 holding to avoid Drone3 at P10 |
| 262 | Drone4 | team | Drone4 going to P12 |
| 265 | Drone2 | team | Drone2 going to P02 |
| 292 | Drone4 | team | Drone4 going to P13 |
| 294 | Drone3 | team | Drone3 going to P07 |
| 305 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 311 | Drone1 | team | Drone1 holding to avoid Drone4 at P13 |
| 322 | Drone3 | team | Drone3 going to P05 |
| 325 | Drone2 | team | Drone2 going to P01 |
| 344 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 345 | Drone3 | team | Drone3 going to P02 |
| 351 | Drone1 | team | Drone1 going to P10 |
| 364 | Drone4 | team | Drone4 going to P05 |
| 365 | Drone2 | team | Drone2 holding to avoid Drone4 at P13 |
| 385 | Drone2 | team | Drone2 going to P07 |
| 393 | Drone3 | team | Drone3 going to P09 |
| 396 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 428 | Drone3 | team | Drone3 going to P12 |
| 432 | Drone4 | team | Drone4 holding to avoid Drone2 at P07 |
| 436 | Drone1 | team | Drone1 going to P01 |
| 440 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 460 | Drone2 | team | Drone2 going to P09 |
| 472 | Drone4 | team | Drone4 going to P07 |
| 474 | Drone3 | team | Drone3 going to P13 |
| 486 | Drone1 | team | Drone1 going to P02 |
| 495 | Drone4 | team | Drone4 going to P10 |
| 516 | Drone3 | team | Drone3 going to P07 |
| 516 | Drone1 | team | Drone1 going to P05 |
| 521 | Drone2 | team | Drone2 holding to avoid Drone3 at P13 |
| 523 | Drone4 | team | Drone4 going to P01 |
| 541 | Drone2 | team | Drone2 going to P10 |
| 564 | Drone1 | team | Drone1 going to P02 |
| 573 | Drone4 | team | Drone4 going to P09 |
| 577 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P02 |
| 586 | Drone2 | team | Drone2 holding to avoid Drone3 at P07 |
| 611 | Drone1 | team | Drone1 going to P01 |
| 627 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P01 |
| 637 | Drone4 | team | Drone4 holding to avoid Drone2 at P12 |
| 639 | Drone2 | team | Drone2 going to P13 |
| 651 | Drone1 | team | Drone1 holding to avoid Drone2 at P13 |
| 667 | Drone3 | team | Drone3 going to P05 |
| 677 | Drone4 | team | Drone4 going to P02 |
| 691 | Drone1 | team | Drone1 going to P07 |
| 691 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 700 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P02 |
| 711 | Drone2 | team | Drone2 going to P01 |
| 722 | Drone4 | team | Drone4 holding to avoid Drone2 at P01 |
| 740 | Drone3 | team | Drone3 going to P09 |
| 747 | Drone1 | team | Drone1 holding to avoid Drone3 at P05 |
| 762 | Drone4 | team | Drone4 going to P05 |
| 777 | Drone1 | team | Drone1 holding to avoid Drone4 at P05 |
| 782 | Drone2 | team | Drone2 holding to avoid Drone4 at P02 |
| 796 | Drone3 | team | Drone3 going to P10 |
| 809 | Drone4 | team | Drone4 going to P02 |
| 812 | Drone2 | team | Drone2 holding to avoid Drone4 at P05 |
| 817 | Drone1 | team | Drone1 going to P09 |
| 831 | Drone3 | team | Drone3 going to P12 |
| 852 | Drone2 | team | Drone2 going to P05 |
| 857 | Drone4 | team | Drone4 going to P07 |
| 863 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P02 |
| 868 | Drone1 | team | Drone1 going to P10 |
| 902 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 913 | Drone1 | team | Drone1 holding to avoid Drone4 at P07 |
| 913 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P07 |
| 917 | Drone4 | team | Drone4 holding to avoid Drone3 at P12 |
| 927 | Drone2 | team | Drone2 going to P01 |
| 953 | Drone1 | team | Drone1 going to P02 |
| 967 | Drone4 | team | Drone4 holding to avoid Drone3 at P12 |
| 977 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 996 | Drone3 | team | Drone3 going to P05 |
| 1007 | Drone4 | team | Drone4 going to P09 |
| 1011 | Drone1 | team | Drone1 holding to avoid Drone3 at P05 |
| 1027 | Drone2 | team | Drone2 holding to avoid Drone4 at P09 |
| 1051 | Drone1 | team | Drone1 going to P07 |
| 1058 | Drone4 | team | Drone4 going to P10 |
| 1062 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P07 |
| 1067 | Drone2 | team | Drone2 going to P02 |
| 1101 | Drone1 | team | Drone1 going to P12 |
| 1102 | Drone3 | team | Drone3 going to P01 |
| 1103 | Drone4 | team | Drone4 holding to avoid Drone1 at P07 |
| 1107 | Drone2 | team | Drone2 holding to avoid Drone3 at P05 |
| 1131 | Drone1 | team | Drone1 going to P13 |
| 1142 | Drone3 | team | Drone3 going to P09 |
| 1143 | Drone4 | team | Drone4 going to P07 |
| 1147 | Drone2 | team | Drone2 going to P05 |
| 1171 | Drone4 | team | Drone4 going to P01 |
| 1183 | Drone1 | team | Drone1 holding to avoid Drone3 at P09 |
| 1194 | Drone2 | team | Drone2 going to P07 |
| 1196 | Drone3 | team | Drone3 going to P10 |
| 1217 | Drone4 | team | Drone4 going to P02 |
| 1223 | Drone1 | team | Drone1 going to P05 |
| 1227 | Drone2 | team | Drone2 holding to avoid Drone4 at P02 |
| 1231 | Drone3 | team | Drone3 going to P12 |
| 1247 | Drone4 | team | Drone4 going to P09 |
| 1253 | Drone3 | team | Drone3 going to P01 |
| 1267 | Drone2 | team | Drone2 going to P02 |
| 1281 | Drone1 | team | Drone1 going to P07 |
| 1292 | Drone4 | team | Drone4 holding to avoid Drone2 at P07 |
| 1304 | Drone1 | team | Drone1 going to P10 |
| 1314 | Drone3 | team | Drone3 going to P05 |
| 1329 | Drone2 | team | Drone2 holding to avoid Drone3 at P05 |
| 1332 | Drone1 | team | Drone1 going to P07 |
| 1342 | Drone4 | team | Drone4 holding to avoid Drone1 at P10 |
| 1354 | Drone3 | team | Drone3 going to P01 |
| 1360 | Drone1 | team | Drone1 going to P12 |
| 1369 | Drone2 | team | Drone2 going to P05 |
| 1390 | Drone1 | team | Drone1 going to P02 |
| 1392 | Drone4 | team | Drone4 holding to avoid Drone1 at P12 |
| 1417 | Drone2 | team | Drone2 going to P07 |
| 1434 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P07 |
| 1440 | Drone2 | team | Drone2 going to P10 |
| 1442 | Drone4 | team | Drone4 holding to avoid Drone2 at P07 |
| 1461 | Drone1 | team | Drone1 holding to avoid Drone4 at P09 |
| 1478 | Drone2 | team | Drone2 holding to avoid Drone3 at P01 |
| 1482 | Drone4 | team | Drone4 going to P07 |
| 1484 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P09 |
| 1501 | Drone1 | team | Drone1 going to P09 |
| 1524 | Drone3 | team | Drone3 going to P02 |
| 1528 | Drone2 | team | Drone2 holding to avoid Drone3 at P01 |
| 1532 | Drone4 | team | Drone4 going to P05 |
| 1546 | Drone1 | team | Drone1 holding to avoid Drone3 at P02 |
| 1555 | Drone4 | team | Drone4 going to P01 |
| 1564 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P05 |
| 1568 | Drone2 | team | Drone2 going to P07 |
| 1586 | Drone1 | team | Drone1 going to P05 |
| 1604 | Drone3 | team | Drone3 going to P09 |
| 1605 | Drone4 | team | Drone4 holding to avoid Drone3 at P02 |
| 1606 | Drone2 | team | Drone2 holding to avoid Drone1 at P05 |
| 1646 | Drone2 | team | Drone2 going to P02 |
| 1649 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P01 |
| 1652 | Drone1 | team | Drone1 holding to avoid Drone4 at P01 |
| 1655 | Drone4 | team | Drone4 holding to avoid Drone2 at P07 |
| 1698 | Drone2 | team | Drone2 going to P07 |
| 1699 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P02 |
| 1702 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 1705 | Drone4 | team | Drone4 holding to avoid Drone2 at P02 |
| 1742 | Drone1 | team | Drone1 going to P02 |
| 1745 | Drone4 | team | Drone4 going to P10 |
| 1749 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P01 |
| 1773 | Drone2 | team | Drone2 going to P05 |
| 1795 | Drone4 | team | Drone4 going to P12 |
| 1799 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P05 |
| 1799 | Drone1 | team | Drone1 holding to avoid Drone2 at P05 |
| 1806 | Drone2 | team | Drone2 holding to avoid Drone1 at P02 |
| 1818 | Drone4 | team | Drone4 going to P13 |
| 1839 | Drone1 | team | Drone1 going to P01 |
| 1849 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P05 |
| 1856 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 1869 | Drone1 | team | Drone1 going to P07 |
| 1870 | Drone4 | team | Drone4 holding to avoid Drone1 at P01 |
| 1896 | Drone2 | team | Drone2 going to P01 |
| 1899 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P05 |
| 1910 | Drone4 | team | Drone4 going to P02 |
| 1915 | Drone1 | team | Drone1 going to P10 |
| 1939 | Drone3 | team | Drone3 going to P07 |
| 1946 | Drone2 | team | Drone2 holding to avoid Drone3 at P09 |
| 1952 | Drone4 | team | Drone4 going to P05 |
| 1953 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 1986 | Drone2 | team | Drone2 going to P09 |
| 1989 | Drone3 | team | Drone3 going to P02 |
| 1993 | Drone1 | team | Drone1 going to P02 |
| 1996 | Drone2 | team | Drone2 going to P02 |
| 2000 | Drone4 | team | Drone4 going to P09 |
| 2009 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P02 |
| 2010 | Drone4 | team | Drone4 going to P01 |
| 2020 | Drone4 | team | Drone4 going to P09 |
| 2026 | Drone2 | team | Drone2 going to P01 |
| 2039 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P01 |
| 2040 | Drone4 | team | Drone4 holding to avoid Drone2 at P01 |
| 2049 | Drone3 | team | Drone3 going to P09 |
| 2050 | Drone4 | team | Drone4 going to P09 |
| 2056 | Drone2 | team | Drone2 going to P09 |
| 2060 | Drone4 | team | Drone4 going to P02 |
| 2061 | Drone1 | team | Drone1 taking off to continue patrol |
| 2076 | Drone1 | team | Drone1 going to P01 |
| 2099 | Drone3 | team | Drone3 taking off to continue patrol |
| 2100 | Drone4 | team | Drone4 taking off to continue patrol |
| 2110 | Drone2 | team | Drone2 charging its battery before continuing the patrol |
| 2114 | Drone3 | team | Drone3 going to P02 |
| 2115 | Drone4 | team | Drone4 going to P02 |
| 2125 | Drone4 | team | Drone4 going to P05 |
... and 1001 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 17770 s in all, across 4 vehicles.

The model was asked 1777 times: 13181.3 s in all, median 7.95 s, longest 23.22 s; 10947131 tokens, the largest single choice 12904. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14704 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
