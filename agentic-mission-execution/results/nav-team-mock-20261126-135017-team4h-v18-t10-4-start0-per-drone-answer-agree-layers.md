# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-26T13:50:12, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:12761, Drone2 at http://127.0.0.1:12771, Drone3 at http://127.0.0.1:12801, Drone4 at http://127.0.0.1:12821.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **0**: the agents began Drone3 at 1.29 s, Drone2 at 2.22 s, Drone1 at 2.66 s, Drone4 at 4.22 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 160 | 45 | 31 | 43 | 41 | 432 |
| P02 | 156 | 45 | 40 | 36 | 35 | 503 |
| P05 | 122 | 31 | 25 | 35 | 31 | 570 |
| P07 | 150 | 36 | 34 | 40 | 40 | 530 |
| P09 | 106 | 25 | 31 | 21 | 29 | 643 |
| P10 | 108 | 29 | 31 | 29 | 19 | 699 |
| P12 | 48 | 11 | 22 | 9 | 6 | 1541 |
| P13 | 55 | 9 | 25 | 10 | 11 | 1631 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 33200 | 21.5 | 10 | 332 | 11 | 0 | 326 | 1 at 3 m/s, 244 at 5 m/s, 1 at 8 m/s |
| Drone2 | 34044 | 21.4 | 11 | 333 | 10 | 0 | 330 | 7 at 3 m/s, 246 at 5 m/s, 2 at 8 m/s |
| Drone3 | 31826 | 20.9 | 10 | 329 | 13 | 2 | 327 | 8 at 3 m/s, 229 at 5 m/s |
| Drone4 | 30927 | 21.0 | 7 | 318 | 8 | 2 | 315 | 1 at 3 m/s, 218 at 5 m/s, 1 at 8 m/s |

## Teamwork

Of 1214 choices of a place, 57 (5 %) were of one a teammate was at or going to, 661 of one it had claimed and 553 of one only a teammate had, 924 at a height it chose. Words: 1298 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 9402 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 3350. Drones in the air are routed 10 m apart.

## What was said (1298 messages)

| At s | From | To | Text |
|---|---|---|---|
| 11 | Drone3 | team | Drone3 claims P01, P05, P07 and takes the 28m layer. |
| 22 | Drone2 | team | Drone2 claims P02, P09, P10, P12, P13 and takes the 38m layer. |
| 27 | Drone3 | team | Drone3 is heading to P01 at 5m/s. |
| 33 | Drone1 | team | Drone1 claims P03, P06, P08, P04, P11, P14, P15 and takes the 28m layer. |
| 38 | Drone2 | team | Drone2 is heading to P02 at 5m/s. |
| 44 | Drone4 | team | Drone4 claims P03, P06, P08, P04, P11, P14, P15 and takes the 28m layer. |
| 49 | Drone1 | team | Drone1 is heading to P05 at 5m/s. |
| 60 | Drone4 | team | Drone4 is heading to P07 at 5m/s. |
| 79 | Drone3 | team | Drone3 is holding at P01 for 10 seconds to avoid collision with Drone1 and Drone4 |
| 101 | Drone1 | team | Drone1 is holding at P05 for 10 seconds to avoid collision with Drone4. |
| 107 | Drone4 | team | Drone4 is heading to P10 at 5m/s. |
| 109 | Drone3 | team | Drone3 is holding at P01 for 10 seconds to avoid collision with Drone1 at P05. |
| 110 | Drone2 | team | Drone2 is heading to P09 at 5m/s. |
| 129 | Drone3 | team | Drone3 is heading to P07 at 5m/s. |
| 131 | Drone1 | team | Drone1 is holding at P05 for 10 seconds to avoid collision with Drone3. |
| 135 | Drone4 | team | Drone4 is heading to P12 at 5m/s. |
| 144 | Drone2 | team | Drone2 is heading to P13 at 5m/s. |
| 151 | Drone1 | team | Drone1 is heading to P01 at 5m/s. |
| 157 | Drone4 | team | Drone4 is heading to P13 at 5m/s. |
| 162 | Drone2 | team | Drone2 is heading to P10 at 5m/s. |
| 175 | Drone3 | team | Drone3 is heading to P05 at 5m/s. |
| 188 | Drone1 | team | Drone1 is heading to P02 at 5m/s. |
| 196 | Drone2 | team | Drone2 is heading to P12 at 5m/s. |
| 207 | Drone3 | team | Drone3 is holding at P05 for 10 seconds to avoid collision with Drone1. |
| 209 | Drone4 | team | Drone4 is holding for 10 seconds to avoid collision with Drone1. |
| 217 | Drone1 | team | Drone1 is heading to P07 at 5m/s. |
| 218 | Drone2 | team | Drone2 is heading to P07 at 5m/s. |
| 227 | Drone3 | team | Drone3 is heading to P09 at 3m/s. |
| 239 | Drone4 | team | Drone4 is holding for 10 seconds to avoid collision with Drone3. |
| 248 | Drone2 | team | Drone2 is heading to P01 at 5m/s. |
| 259 | Drone4 | team | Drone4 is heading to P02 at 5m/s. |
| 267 | Drone1 | team | Drone1 is heading to P10 at 5m/s. |
| 294 | Drone2 | team | Drone2 is heading to P05 at 5m/s. |
| 302 | Drone4 | team | Drone4 is heading to P05 at 5m/s. |
| 305 | Drone1 | team | Drone1 is holding at P10 for 30 seconds to avoid collision with Drone3. |
| 314 | Drone3 | team | Drone3 is heading to P02 at 5m/s. |
| 331 | Drone2 | team | Drone2 is heading to P07 at 5m/s. |
| 351 | Drone3 | team | Drone3 is heading to P01 at 5m/s. |
| 353 | Drone2 | team | Drone2 is heading to P01 at 5m/s. |
| 355 | Drone1 | team | Drone1 is holding at P10 for 30 seconds to avoid collision with Drone3. |
| 361 | Drone4 | team | Drone4 is holding for 10 seconds to avoid collision with Drone3. |
| 379 | Drone3 | team | Drone3 is heading to P02 at 5m/s. |
| 381 | Drone4 | team | Drone4 is heading to P07 at 5m/s. |
| 403 | Drone4 | team | Drone4 is heading to P09 at 5m/s. |
| 405 | Drone1 | team | Drone1 is holding at P10 for 30 seconds to avoid collision with Drone4. |
| 408 | Drone3 | team | Drone3 is heading to P05 at 5m/s. |
| 409 | Drone2 | team | Drone2 is holding at P01 for 30 seconds to avoid collision with Drone4. |
| 449 | Drone2 | team | Drone2 is heading to P02 at 5m/s. |
| 455 | Drone1 | team | Drone1 is holding at P10 for 30 seconds to avoid collision with Drone4. |
| 455 | Drone3 | team | Drone3 is heading to P07 at 5m/s. |
| 463 | Drone4 | team | Drone4 is holding for 30 seconds to avoid collision with Drone2. |
| 477 | Drone2 | team | Drone2 is heading to P09 at 5m/s. |
| 479 | Drone3 | team | Drone3 is heading to P01 at 5m/s. |
| 495 | Drone1 | team | Drone1 is heading to P07 at 5m/s. |
| 503 | Drone4 | team | Drone4 is heading to P02 at 5m/s. |
| 512 | Drone2 | team | Drone2 is heading to P13 at 5m/s. |
| 523 | Drone1 | team | Drone1 is heading to P05 at 5m/s. |
| 530 | Drone2 | team | Drone2 is heading to P09 at 5m/s. |
| 536 | Drone3 | team | Drone3 is holding at P01 for 30 seconds to avoid collision with Drone1. |
| 537 | Drone4 | team | Drone4 is heading to P07 at 5m/s. |
| 548 | Drone2 | team | Drone2 is heading to P02 at 5m/s. |
| 555 | Drone1 | team | Drone1 is holding at P05 for 30 seconds to avoid collision with Drone2. |
| 576 | Drone3 | team | Drone3 is heading to P07 at 3m/s. |
| 582 | Drone2 | team | Drone2 is heading to P10 at 5m/s. |
| 595 | Drone1 | team | Drone1 is heading to P09 at 5m/s. |
| 597 | Drone4 | team | Drone4 is holding for 20 seconds to avoid collision with Drone3. |
| 628 | Drone2 | team | Drone2 is heading to P12 at 5m/s. |
| 637 | Drone4 | team | Drone4 is holding for 10 seconds to avoid collision with Drone3. |
| 651 | Drone2 | team | Drone2 is heading to P13 at 5m/s. |
| 657 | Drone4 | team | Drone4 is heading to P01 at 5m/s. |
| 658 | Drone3 | team | Drone3 is holding at P07 for 30 seconds to avoid collision with Drone2. |
| 660 | Drone1 | team | Drone1 is holding at P09 for 30 seconds to avoid collision with Drone3. |
| 698 | Drone3 | team | Drone3 is heading to P05 at 5m/s. |
| 700 | Drone1 | team | Drone1 is heading to P13 at 5m/s. |
| 703 | Drone2 | team | Drone2 is holding at P13 for 30 seconds to avoid collision with Drone1. |
| 713 | Drone4 | team | Drone4 is holding for 30 seconds to avoid collision with Drone3. |
| 718 | Drone1 | team | Drone1 is heading to P02 at 5m/s. |
| 722 | Drone3 | team | Drone3 is heading to P07 at 5m/s. |
| 743 | Drone2 | team | Drone2 is heading to P09 at 5m/s. |
| 744 | Drone3 | team | Drone3 is heading to P10 at 5m/s. |
| 753 | Drone4 | team | Drone4 is heading to P05 at 5m/s. |
| 761 | Drone2 | team | Drone2 is heading to P07 at 5m/s. |
| 770 | Drone1 | team | Drone1 is holding at P02 for 30 seconds to avoid collision with Drone4. |
| 772 | Drone3 | team | Drone3 is heading to P09 at 5m/s. |
| 791 | Drone4 | team | Drone4 is heading to P01 at 5m/s. |
| 807 | Drone3 | team | Drone3 is heading to P12 at 5m/s. |
| 810 | Drone1 | team | Drone1 is heading to P10 at 5m/s. |
| 810 | Drone2 | team | Drone2 is heading to P05 at 5m/s. |
| 829 | Drone4 | team | Drone4 is heading to P02 at 5m/s. |
| 832 | Drone2 | team | Drone2 is heading to P02 at 5m/s. |
| 853 | Drone3 | team | Drone3 is heading to P13 at 5m/s. |
| 857 | Drone4 | team | Drone4 is heading to P01 at 5m/s. |
| 866 | Drone1 | team | Drone1 is holding at P10 for 30 seconds to avoid collision with Drone4. |
| 886 | Drone4 | team | Drone4 is heading to P07 at 5m/s. |
| 889 | Drone2 | team | Drone2 is holding at P02 for 30 seconds to avoid collision with Drone4. |
| 895 | Drone3 | team | Drone3 is heading to P05 at 5m/s. |
| 906 | Drone1 | team | Drone1 is heading to P01 at 5m/s. |
| 929 | Drone2 | team | Drone2 is heading to P09 at 5m/s. |
| 941 | Drone4 | team | Drone4 is holding for 30 seconds to avoid collision with Drone2. |
| 952 | Drone3 | team | Drone3 is heading to P02 at 5m/s. |
| 964 | Drone2 | team | Drone2 is heading to P10 at 5m/s. |
| 966 | Drone1 | team | Drone1 is holding at P01 for 30 seconds to avoid collision with Drone2. |
| 981 | Drone4 | team | Drone4 is heading to P05 at 5m/s. |
| 999 | Drone2 | team | Drone2 is heading to P07 at 5m/s. |
| 1009 | Drone3 | team | Drone3 is holding at P02 for 30 seconds to avoid collision with Drone1. |
| 1013 | Drone4 | team | Drone4 is holding for 30 seconds to avoid collision with Drone1. |
| 1016 | Drone1 | team | Drone1 is holding at P01 for 30 seconds to avoid collision with Drone2. |
| 1027 | Drone2 | team | Drone2 is heading to P10 at 5m/s. |
| 1053 | Drone4 | team | Drone4 is heading to P07 at 5m/s. |
| 1055 | Drone2 | team | Drone2 is heading to P12 at 5m/s. |
| 1059 | Drone3 | team | Drone3 is holding at P02 for 30 seconds to avoid collision with Drone1. |
| 1066 | Drone1 | team | Drone1 is holding at P01 for 30 seconds to avoid collision with Drone4. |
| 1075 | Drone4 | team | Drone4 is heading to P10 at 5m/s. |
| 1077 | Drone2 | team | Drone2 is heading to P13 at 5m/s. |
| 1106 | Drone1 | team | Drone1 is heading to P05 at 5m/s. |
| 1109 | Drone3 | team | Drone3 is holding at P02 for 30 seconds to avoid collision with Drone1. |
| 1113 | Drone4 | team | Drone4 is holding for 30 seconds to avoid collision with Drone1. |
| 1119 | Drone2 | team | Drone2 is heading to P07 at 5m/s. |
| 1145 | Drone1 | team | Drone1 is heading to P01 at 5m/s. |
| 1159 | Drone3 | team | Drone3 is holding at P02 for 30 seconds to avoid collision with Drone1. |
| 1163 | Drone4 | team | Drone4 is holding for 30 seconds to avoid collision with Drone3. |
| 1169 | Drone2 | team | Drone2 is heading to P05 at 5m/s. |
| 1182 | Drone1 | team | Drone1 is heading to P07 at 5m/s. |
| 1199 | Drone3 | team | Drone3 is heading to P01 at 5m/s. |
| 1201 | Drone2 | team | Drone2 is holding at P05 for 30 seconds to avoid collision with Drone1. |
| 1203 | Drone4 | team | Drone4 is heading to P09 at 5m/s. |
| 1228 | Drone1 | team | Drone1 is heading to P10 at 5m/s. |
| 1228 | Drone3 | team | Drone3 is heading to P02 at 5m/s. |
| 1238 | Drone4 | team | Drone4 is heading to P07 at 5m/s. |
| 1241 | Drone2 | team | Drone2 is heading to P07 at 5m/s. |
| 1256 | Drone3 | team | Drone3 is heading to P01 at 5m/s. |
| 1263 | Drone2 | team | Drone2 is heading to P01 at 5m/s. |
| 1266 | Drone1 | team | Drone1 is holding at P10 for 30 seconds to avoid collision with Drone4. |
| 1285 | Drone3 | team | Drone3 is heading to P02 at 5m/s. |
| 1298 | Drone4 | team | Drone4 is holding for 30 seconds to avoid collision with Drone3. |
| 1313 | Drone3 | team | Drone3 is heading to P09 at 5m/s. |
| 1316 | Drone1 | team | Drone1 is holding at P10 for 30 seconds to avoid collision with Drone3. |
| 1319 | Drone2 | team | Drone2 is holding at P01 for 30 seconds to avoid collision with Drone3. |
| 1338 | Drone4 | team | Drone4 is heading to P12 at 5m/s. |
| 1358 | Drone3 | team | Drone3 is holding at P09 for 30 seconds to avoid collision with Drone1. |
| 1359 | Drone2 | team | Drone2 is heading to P02 at 5m/s. |
| 1366 | Drone1 | team | Drone1 is holding at P10 for 30 seconds to avoid collision with Drone2. |
| 1368 | Drone4 | team | Drone4 is heading to P13 at 5m/s. |
| 1387 | Drone2 | team | Drone2 is heading to P01 at 5m/s. |
| 1398 | Drone3 | team | Drone3 is heading to P02 at 5m/s. |
| 1406 | Drone1 | team | Drone1 is heading to P07 at 5m/s. |
| 1410 | Drone4 | team | Drone4 is heading to P05 at 5m/s. |
| 1416 | Drone2 | team | Drone2 is heading to P05 at 5m/s. |
| 1432 | Drone3 | team | Drone3 is heading to P01 at 5m/s. |
| 1434 | Drone1 | team | Drone1 is heading to P09 at 5m/s. |
| 1453 | Drone2 | team | Drone2 is heading to P02 at 5m/s. |
| 1461 | Drone3 | team | Drone3 is heading to P07 at 5m/s. |
| 1477 | Drone4 | team | Drone4 is holding for 30 seconds to avoid collision with Drone3. |
| 1484 | Drone1 | team | Drone1 is heading to P12 at 5m/s. |
| 1500 | Drone2 | team | Drone2 is heading to P09 at 5m/s. |
| 1506 | Drone3 | team | Drone3 is heading to P10 at 5m/s. |
| 1517 | Drone4 | team | Drone4 is heading to P01 at 5m/s. |
| 1530 | Drone1 | team | Drone1 is heading to P13 at 5m/s. |
| 1534 | Drone3 | team | Drone3 is heading to P02 at 5m/s. |
| 1535 | Drone2 | team | Drone2 is heading to P02 at 5m/s. |
| 1555 | Drone4 | team | Drone4 is heading to P07 at 5m/s. |
| 1569 | Drone2 | team | Drone2 is heading to P01 at 5m/s. |
| 1572 | Drone1 | team | Drone1 is heading to P01 at 5m/s. |
| 1582 | Drone3 | team | Drone3 is heading to P05 at 5m/s. |
| 1598 | Drone2 | team | Drone2 is heading to P02 at 3m/s. |
| 1600 | Drone4 | team | Drone4 is heading to P10 at 5m/s. |
| 1628 | Drone4 | team | Drone4 is heading to P07 at 5m/s. |
| 1639 | Drone3 | team | Drone3 is holding at P05 for 30 seconds to avoid collision with Drone4. |
| 1640 | Drone1 | team | Drone1 is holding at P01 for 30 seconds to avoid collision with Drone4. |
| 1656 | Drone4 | team | Drone4 is heading to P09 at 5m/s. |
| 1679 | Drone2 | team | Drone2 is heading to P02 at 5m/s. |
| 1680 | Drone1 | team | Drone1 is heading to P02 at 5m/s. |
| 1689 | Drone3 | team | Drone3 is holding at P05 for 30 seconds to avoid collision with Drone1. |
| 1706 | Drone4 | team | Drone4 is heading to P12 at 5m/s. |
| 1709 | Drone1 | team | Drone1 is heading to P01 at 5m/s. |
| 1725 | Drone2 | team | Drone2 is heading to P07 at 5m/s. |
| 1729 | Drone3 | team | Drone3 is heading to P07 at 5m/s. |
| 1737 | Drone1 | team | Drone1 is heading to P09 at 5m/s. |
| 1751 | Drone3 | team | Drone3 is heading to P10 at 5m/s. |
| 1752 | Drone4 | team | Drone4 is heading to P13 at 5m/s. |
| 1775 | Drone2 | team | Drone2 is heading to P12 at 5m/s. |
| 1779 | Drone3 | team | Drone3 is heading to P12 at 5m/s. |
| 1794 | Drone4 | team | Drone4 is heading to P01 at 5m/s. |
| 1799 | Drone1 | team | Drone1 is holding at P09 for 30 seconds to avoid collision with Drone3. |
| 1805 | Drone2 | team | Drone2 is heading to P10 at 5m/s. |
| 1812 | Drone3 | team | Drone3 is holding at P12 for 30 seconds to avoid collision with Drone4. |
| 1827 | Drone2 | team | Drone2 is heading to P02 at 5m/s. |
| 1837 | Drone2 | team | Drone2 is heading home to charge |
| 1839 | Drone1 | team | Drone1 is heading to P02 at 5m/s. |
| 1852 | Drone3 | team | Drone3 is heading to P07 at 5m/s. |
| 1863 | Drone4 | team | Drone4 is holding at P01 for 30 seconds to avoid collision with Drone3. |
| 1874 | Drone1 | team | Drone1 is heading to P05 at 5m/s. |
| 1882 | Drone3 | team | Drone3 is heading to P10 at 5m/s. |
| 1903 | Drone4 | team | Drone4 is heading to P02 at 5m/s. |
| 1904 | Drone2 | team | Drone2 is charging at home. |
| 1910 | Drone3 | team | Drone3 is heading to P07 at 5m/s. |
| 1931 | Drone1 | team | Drone1 is holding at P05 for 30 seconds to avoid collision with Drone3. |
| 1931 | Drone4 | team | Drone4 is heading to P09 at 5m/s. |
| 1938 | Drone3 | team | Drone3 is heading to P09 at 5m/s. |
| 1941 | Drone4 | team | Drone4 is heading home to charge |
... and 1098 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 16020 s in all, across 4 vehicles.

The model was asked 1602 times: 19707.4 s in all, median 13.10 s, longest 41.76 s; 11909954 tokens, the largest single choice 16430. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14487 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.9 m in the air, all landed on their pads.
