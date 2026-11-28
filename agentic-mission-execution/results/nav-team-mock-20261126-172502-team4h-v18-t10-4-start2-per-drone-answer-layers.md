# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-26T17:24:58, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:12781, Drone2 at http://127.0.0.1:12791, Drone3 at http://127.0.0.1:12821, Drone4 at http://127.0.0.1:12841.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 133 | 34 | 36 | 29 | 34 | 524 |
| P02 | 140 | 25 | 40 | 36 | 39 | 502 |
| P05 | 128 | 28 | 32 | 36 | 32 | 468 |
| P07 | 135 | 35 | 38 | 28 | 34 | 531 |
| P09 | 92 | 25 | 22 | 23 | 22 | 622 |
| P10 | 97 | 26 | 26 | 23 | 22 | 513 |
| P12 | 65 | 23 | 22 | 12 | 8 | 911 |
| P13 | 52 | 14 | 16 | 11 | 11 | 1390 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 29763 | 21.5 | 7 | 324 | 6 | 0 | 320 | 1 at 3 m/s, 220 at 5 m/s |
| Drone2 | 32218 | 21.1 | 7 | 331 | 8 | 0 | 327 | 1 at 3 m/s, 242 at 5 m/s |
| Drone3 | 29638 | 20.8 | 7 | 312 | 12 | 5 | 308 | 4 at 3 m/s, 199 at 5 m/s |
| Drone4 | 30018 | 21.2 | 7 | 307 | 7 | 0 | 301 | 6 at 3 m/s, 205 at 5 m/s |

## Teamwork

Of 1196 choices of a place, 22 (2 %) were of one a teammate was at or going to, 515 at a height it chose. Words: 1256 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone3 and Drone4, at 47 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 4372. Drones in the air are routed 10 m apart.

## What was said (1256 messages)

| At s | From | To | Text |
|---|---|---|---|
| 18 | Drone2 | team | Drone2 going to P05 |
| 21 | Drone1 | team | Drone1 going to P01 |
| 27 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 30 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 47 | Drone3 | team | Drone3 going to P02 |
| 59 | Drone2 | team | Drone2 going to P07 |
| 60 | Drone4 | team | Drone4 holding to avoid blocked route to P02 |
| 80 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 80 | Drone4 | team | Drone4 going to P05 |
| 81 | Drone2 | team | Drone2 going to P10 |
| 100 | Drone1 | team | Drone1 going to P07 |
| 119 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 119 | Drone4 | team | Drone4 going to P09 |
| 126 | Drone3 | team | Drone3 holding to avoid blocked route to P09 |
| 146 | Drone3 | team | Drone3 going to P01 |
| 156 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 159 | Drone2 | team | Drone2 going to P12 |
| 176 | Drone3 | team | Drone3 going to P05 |
| 181 | Drone2 | team | Drone2 going to P13 |
| 186 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 189 | Drone4 | team | Drone4 holding to avoid blocked route to P13 |
| 216 | Drone3 | team | Drone3 going to P10 |
| 219 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 223 | Drone2 | team | Drone2 going to P01 |
| 226 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 239 | Drone4 | team | Drone4 going to P02 |
| 256 | Drone1 | team | Drone1 going to P05 |
| 263 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 274 | Drone4 | team | Drone4 going to P07 |
| 283 | Drone3 | team | Drone3 going to P07 |
| 289 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 292 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 309 | Drone1 | team | Drone1 going to P10 |
| 311 | Drone3 | team | Drone3 going to P09 |
| 332 | Drone2 | team | Drone2 going to P02 |
| 338 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 346 | Drone1 | team | Drone1 going to P12 |
| 360 | Drone2 | team | Drone2 going to P05 |
| 362 | Drone3 | team | Drone3 going to P13 |
| 368 | Drone4 | team | Drone4 holding to avoid blocked route to P05 |
| 369 | Drone1 | team | Drone1 going to P13 |
| 382 | Drone3 | team | Drone3 going to P12 |
| 388 | Drone4 | team | Drone4 going to P10 |
| 407 | Drone2 | team | Drone2 going to P07 |
| 411 | Drone1 | team | Drone1 going to P01 |
| 428 | Drone4 | team | Drone4 holding to avoid collision |
| 429 | Drone2 | team | Drone2 going to P09 |
| 436 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 448 | Drone4 | team | Drone4 going to P02 |
| 466 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 471 | Drone1 | team | Drone1 going to P05 |
| 479 | Drone2 | team | Drone2 going to P10 |
| 496 | Drone4 | team | Drone4 going to P01 |
| 496 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 511 | Drone1 | team | Drone1 going to P07 |
| 524 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 526 | Drone4 | team | Drone4 going to P13 |
| 534 | Drone1 | team | Drone1 going to P02 |
| 536 | Drone3 | team | Drone3 going to P01 |
| 554 | Drone2 | team | Drone2 going to P12 |
| 584 | Drone4 | team | Drone4 going to P05 |
| 586 | Drone1 | team | Drone1 going to P09 |
| 587 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 606 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 617 | Drone2 | team | Drone2 going to P07 |
| 621 | Drone1 | team | Drone1 going to P02 |
| 646 | Drone3 | team | Drone3 going to P09 |
| 652 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P07 |
| 657 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 666 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 672 | Drone4 | team | Drone4 going to P10 |
| 687 | Drone2 | team | Drone2 going to P12 |
| 700 | Drone3 | team | Drone3 going to P01 |
| 716 | Drone1 | team | Drone1 holding to avoid collision with other drones |
| 717 | Drone2 | team | Drone2 going to P13 |
| 720 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 752 | Drone3 | team | Drone3 going to P05 |
| 760 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P13 |
| 766 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 769 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 790 | Drone4 | team | Drone4 going to P07 |
| 802 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 806 | Drone1 | team | Drone1 going to P01 |
| 809 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P07 |
| 818 | Drone4 | team | Drone4 going to P09 |
| 832 | Drone3 | team | Drone3 going to P02 |
| 839 | Drone2 | team | Drone2 going to P02 |
| 846 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 869 | Drone4 | team | Drone4 going to P10 |
| 879 | Drone3 | team | Drone3 going to P05 |
| 881 | Drone2 | team | Drone2 going to P05 |
| 896 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 904 | Drone4 | team | Drone4 going to P12 |
| 926 | Drone4 | team | Drone4 going to P13 |
| 936 | Drone1 | team | Drone1 going to P07 |
| 937 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 938 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 968 | Drone2 | team | Drone2 going to P01 |
| 978 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P05 |
| 987 | Drone3 | team | Drone3 holding to avoid collision with other drones |
| 992 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 1006 | Drone2 | team | Drone2 going to P09 |
| 1017 | Drone3 | team | Drone3 going to P01 |
| 1028 | Drone4 | team | Drone4 holding to avoid collision with other drones |
| 1032 | Drone1 | team | Drone1 going to P10 |
| 1058 | Drone4 | team | Drone4 going to P02 |
| 1067 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 1070 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 1070 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P02 |
| 1101 | Drone4 | team | Drone4 going to P05 |
| 1107 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 1110 | Drone1 | team | Drone1 going to P07 |
| 1110 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P02 |
| 1138 | Drone1 | team | Drone1 going to P02 |
| 1140 | Drone2 | team | Drone2 going to P10 |
| 1147 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P09 |
| 1148 | Drone4 | team | Drone4 going to P07 |
| 1171 | Drone4 | team | Drone4 going to P09 |
| 1175 | Drone2 | team | Drone2 going to P12 |
| 1187 | Drone3 | team | Drone3 holding to avoid collision with other drones |
| 1190 | Drone1 | team | Drone1 going to P13 |
| 1207 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P13 |
| 1217 | Drone3 | team | Drone3 going to P07 |
| 1222 | Drone4 | team | Drone4 going to P10 |
| 1232 | Drone1 | team | Drone1 going to P01 |
| 1247 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P07 |
| 1262 | Drone3 | team | Drone3 going to P05 |
| 1267 | Drone4 | team | Drone4 holding to avoid collision with other drones |
| 1277 | Drone2 | team | Drone2 going to P07 |
| 1285 | Drone3 | team | Drone3 going to P02 |
| 1303 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P02 |
| 1307 | Drone4 | team | Drone4 going to P05 |
| 1317 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P05 |
| 1333 | Drone3 | team | Drone3 going to P09 |
| 1347 | Drone2 | team | Drone2 going to P02 |
| 1353 | Drone1 | team | Drone1 holding to avoid collision |
| 1355 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P07 |
| 1368 | Drone3 | team | Drone3 going to P10 |
| 1393 | Drone1 | team | Drone1 going to P07 |
| 1405 | Drone4 | team | Drone4 holding to avoid collision with other drones |
| 1409 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P07 |
| 1413 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P05 |
| 1439 | Drone2 | team | Drone2 going to P09 |
| 1443 | Drone3 | team | Drone3 going to P12 |
| 1445 | Drone4 | team | Drone4 going to P01 |
| 1448 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 1465 | Drone3 | team | Drone3 going to P13 |
| 1484 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P13 |
| 1485 | Drone4 | team | Drone4 going to P02 |
| 1488 | Drone1 | team | Drone1 going to P10 |
| 1515 | Drone4 | team | Drone4 going to P07 at cruising layer |
| 1516 | Drone1 | team | Drone1 going to P05 |
| 1517 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P02 |
| 1524 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P10 |
| 1554 | Drone1 | team | Drone1 going to P01 |
| 1557 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P09 |
| 1564 | Drone2 | team | Drone2 holding to avoid collision with other drones |
| 1594 | Drone1 | team | Drone1 going to P02 |
| 1594 | Drone2 | team | Drone2 going to P10 |
| 1597 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P01 |
| 1598 | Drone4 | team | Drone4 going to P12 at cruising layer |
| 1624 | Drone1 | team | Drone1 going to P01 |
| 1629 | Drone2 | team | Drone2 going to P07 |
| 1637 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P12 |
| 1640 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P01 |
| 1654 | Drone1 | team | Drone1 going to P02 |
| 1657 | Drone2 | team | Drone2 going to P05 |
| 1667 | Drone3 | team | Drone3 going to P09 |
| 1680 | Drone2 | team | Drone2 going to P01 |
| 1684 | Drone1 | team | Drone1 going to P07 |
| 1690 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P05 |
| 1696 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P07 |
| 1720 | Drone2 | team | Drone2 going to P02 |
| 1734 | Drone1 | team | Drone1 going to P05 |
| 1736 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P02 |
| 1740 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P09 |
| 1750 | Drone2 | team | Drone2 going to P01 |
| 1766 | Drone3 | team | Drone3 going to P07 |
| 1767 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P01 |
| 1780 | Drone2 | team | Drone2 going to P10 |
| 1790 | Drone4 | team | Drone4 holding to avoid collision with other drones |
| 1807 | Drone1 | team | Drone1 going to P07 at 38m |
| 1816 | Drone3 | team | Drone3 going to P01 |
| 1830 | Drone4 | team | Drone4 going to P02 at cruising layer |
| 1831 | Drone2 | team | Drone2 going to P02 |
| 1836 | Drone1 | team | Drone1 going to P09 at 38m |
| 1861 | Drone3 | team | Drone3 going to P05 |
| 1879 | Drone2 | team | Drone2 going to P07 |
| 1885 | Drone1 | team | Drone1 going to P10 at 38m |
| 1901 | Drone3 | team | Drone3 going to P12 |
| 1920 | Drone1 | team | Drone1 going to P01 at 28m |
| 1923 | Drone4 | team | Drone4 going to P01 at cruising layer |
| 1929 | Drone2 | team | Drone2 going to P05 |
| 1930 | Drone1 | team | Drone1 returning home to charge |
| 1943 | Drone3 | team | Drone3 going to P10 |
| 1952 | Drone2 | team | Drone2 going to P02 |
| 1953 | Drone4 | team | Drone4 going to P09 at cruising layer |
| 1963 | Drone4 | team | Drone4 returning home to charge |
| 1966 | Drone3 | team | Drone3 going to P07 |
| 1972 | Drone2 | team | Drone2 holding at P05, waiting for route to clear |
... and 1056 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 16180 s in all, across 4 vehicles.

The model was asked 1618 times: 17282.2 s in all, median 11.66 s, longest 71.08 s; 11251763 tokens, the largest single choice 15482. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14610 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
