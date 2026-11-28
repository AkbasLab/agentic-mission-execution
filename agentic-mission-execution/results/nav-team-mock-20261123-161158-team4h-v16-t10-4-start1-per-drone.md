# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-23T16:11:56, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:12021, Drone2 at http://127.0.0.1:12031, Drone3 at http://127.0.0.1:12061, Drone4 at http://127.0.0.1:12081.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone4 at 1.28 s, Drone3 at 2.45 s, Drone1 at 2.58 s, Drone2 at 3.56 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 115 | 31 | 24 | 33 | 27 | 439 |
| P02 | 119 | 29 | 25 | 36 | 29 | 445 |
| P05 | 88 | 23 | 22 | 21 | 22 | 492 |
| P07 | 115 | 25 | 28 | 33 | 29 | 524 |
| P09 | 101 | 19 | 21 | 30 | 31 | 360 |
| P10 | 103 | 23 | 28 | 28 | 24 | 600 |
| P12 | 71 | 18 | 14 | 24 | 15 | 629 |
| P13 | 71 | 13 | 16 | 20 | 22 | 660 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 24863 | 20.7 | 8 | 328 | 6 | 0 | 325 | 191 at 5 m/s |
| Drone2 | 23632 | 20.6 | 6 | 327 | 7 | 0 | 323 | 183 at 5 m/s, 2 at 8 m/s |
| Drone3 | 29987 | 20.8 | 7 | 343 | 6 | 0 | 338 | 229 at 5 m/s, 1 at 8 m/s |
| Drone4 | 25930 | 20.8 | 8 | 339 | 7 | 0 | 336 | 203 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 2.4 m (Drone2 and Drone3, at 6982 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 5734. Drones in the air are routed 10 m apart.

## What was said (1322 messages)

| At s | From | To | Text |
|---|---|---|---|
| 17 | Drone4 | team | Drone4 going to P01 |
| 28 | Drone3 | team | Drone3 going to P05 instead |
| 44 | Drone1 | team | Drone1 going to P02 |
| 67 | Drone4 | team | Drone4 going to P07 |
| 78 | Drone3 | team | Drone3 holding at P05 due to Drone4 |
| 108 | Drone3 | team | Drone3 holding at P05 due to Drone4 |
| 109 | Drone2 | team | Drone2 holding at P10 due to Drone3 |
| 123 | Drone4 | team | Drone4 holding at P07 to avoid Drone2 at P10 |
| 123 | Drone1 | team | Drone1 holding at P02 due to Drone4 at P07 |
| 128 | Drone3 | team | Drone3 going to P09 |
| 129 | Drone2 | team | Drone2 going to P12 |
| 153 | Drone4 | team | Drone4 holding at P07 to avoid Drone2 at P12 |
| 162 | Drone2 | team | Drone2 holding at P12 due to Drone4 at P07 |
| 163 | Drone1 | team | Drone1 going to P05 |
| 193 | Drone4 | team | Drone4 holding at P07 to avoid Drone3 at P09 |
| 194 | Drone3 | team | Drone3 holding at P09 due to Drone4 at P07 |
| 212 | Drone2 | team | Drone2 holding at P12 due to Drone1 at P05 |
| 221 | Drone1 | team | Drone1 holding at P05 due to Drone2 at P12 |
| 224 | Drone3 | team | Drone3 holding at P09 due to blocked route to P13 |
| 233 | Drone4 | team | Drone4 holding at P07 to avoid Drone3 at P09 |
| 244 | Drone3 | team | Drone3 going to P13 |
| 262 | Drone2 | team | Drone2 holding at P12 due to Drone3 at P09 |
| 262 | Drone3 | team | Drone3 going to P10 |
| 271 | Drone1 | team | Drone1 holding at P05 due to Drone4 at P07 |
| 273 | Drone4 | team | Drone4 holding at P07 to avoid Drone3 at P10 |
| 282 | Drone2 | team | Drone2 going to P13 |
| 296 | Drone3 | team | Drone3 going to P01 |
| 313 | Drone4 | team | Drone4 holding at P07 to avoid Drone3 at P10 |
| 321 | Drone1 | team | Drone1 holding at P05 due to Drone4 at P07 |
| 324 | Drone2 | team | Drone2 going to P09 |
| 346 | Drone3 | team | Drone3 going to P02 |
| 352 | Drone2 | team | Drone2 holding at P09 due to Drone3 at P01 |
| 353 | Drone4 | team | Drone4 holding at P07 to avoid Drone3 at P01 |
| 361 | Drone1 | team | Drone1 going to P10 |
| 383 | Drone4 | team | Drone4 going to P12 |
| 386 | Drone3 | team | Drone3 holding at P02 due to Drone1 |
| 392 | Drone2 | team | Drone2 going to P01 |
| 406 | Drone3 | team | Drone3 going to P05 |
| 408 | Drone1 | team | Drone1 holding at P10 due to Drone3 at P02 |
| 413 | Drone4 | team | Drone4 going to P13 |
| 444 | Drone2 | team | Drone2 going to P02 |
| 454 | Drone3 | team | Drone3 going to P07 |
| 458 | Drone1 | team | Drone1 holding at P10 due to Drone3 at P05 |
| 465 | Drone4 | team | Drone4 holding at P13 to avoid Drone1 at P10 |
| 474 | Drone2 | team | Drone2 going to P05 |
| 477 | Drone3 | team | Drone3 going to P09 |
| 498 | Drone1 | team | Drone1 going to P07 |
| 505 | Drone4 | team | Drone4 holding at P13 to avoid Drone3 at P09 |
| 526 | Drone1 | team | Drone1 going to P01 |
| 528 | Drone3 | team | Drone3 going to P10 |
| 532 | Drone2 | team | Drone2 holding at P05 due to Drone1 at P07 |
| 545 | Drone4 | team | Drone4 holding at P13 to avoid Drone3 at P10 |
| 552 | Drone2 | team | Drone2 going to P07 |
| 563 | Drone3 | team | Drone3 going to P12 |
| 575 | Drone2 | team | Drone2 going to P10 |
| 582 | Drone1 | team | Drone1 holding at P01 due to route blockage |
| 585 | Drone4 | team | Drone4 holding at P13 to avoid Drone1 at P01 |
| 595 | Drone3 | team | Drone3 holding at P12 due to Drone2 |
| 603 | Drone2 | team | Drone2 going to P07 |
| 615 | Drone4 | team | Drone4 going to P09 |
| 622 | Drone1 | team | Drone1 going to P02 |
| 630 | Drone3 | team | Drone3 holding at P12 due to Drone1 at P01 |
| 633 | Drone4 | team | Drone4 going to P10 |
| 641 | Drone2 | team | Drone2 holding at P07 due to Drone1 at P02 |
| 655 | Drone3 | team | Drone3 going to P01 |
| 662 | Drone1 | team | Drone1 holding at P02 due to Drone2 at P07 |
| 668 | Drone4 | team | Drone4 going to P12 |
| 671 | Drone2 | team | Drone2 holding at P07 due to Drone3 at P01 |
| 691 | Drone4 | team | Drone4 going to P05 |
| 701 | Drone2 | team | Drone2 holding at P07 due to Drone4 at P12 |
| 702 | Drone1 | team | Drone1 going to P09 |
| 716 | Drone3 | team | Drone3 going to P02 |
| 731 | Drone2 | team | Drone2 going to P10 |
| 733 | Drone4 | team | Drone4 going to P01 |
| 746 | Drone3 | team | Drone3 going to P05 |
| 747 | Drone1 | team | Drone1 holding at P09 due to Drone3 at P02 |
| 759 | Drone2 | team | Drone2 going to P07 |
| 773 | Drone4 | team | Drone4 going to P02 |
| 797 | Drone2 | team | Drone2 holding at P07 due to Drone1 at P09 |
| 797 | Drone1 | team | Drone1 holding at P09 due to Drone2 at P07 |
| 803 | Drone4 | team | Drone4 going to P01 |
| 803 | Drone3 | team | Drone3 holding at P05 due to Drone4 at P02 |
| 837 | Drone2 | team | Drone2 holding at P07 due to Drone3 at P05 |
| 837 | Drone1 | team | Drone1 going to P13 |
| 838 | Drone3 | team | Drone3 holding at P05 due to Drone1 at P09 |
| 843 | Drone4 | team | Drone4 holding at P01 to avoid Drone1 at P09 |
| 855 | Drone1 | team | Drone1 going to P12 |
| 863 | Drone3 | team | Drone3 going to P02 |
| 873 | Drone4 | team | Drone4 going to P09 |
| 877 | Drone2 | team | Drone2 holding at P07 due to route conflict with Drone4 |
| 907 | Drone1 | team | Drone1 holding at P12 due to Drone2 at P07 |
| 911 | Drone3 | team | Drone3 going to P01 |
| 917 | Drone2 | team | Drone2 holding at P07 due to Drone3 at P02 |
| 927 | Drone4 | team | Drone4 going to P13 |
| 941 | Drone3 | team | Drone3 going to P02 |
| 947 | Drone1 | team | Drone1 going to P10 |
| 955 | Drone4 | team | Drone4 holding at P13 to avoid Drone3 at P02 |
| 957 | Drone2 | team | Drone2 holding at P07 due to route conflict with Drone3 |
| 970 | Drone1 | team | Drone1 going to P05 |
| 971 | Drone3 | team | Drone3 going to P01 |
| 997 | Drone2 | team | Drone2 holding at P07 due to route conflict with Drone4 at P13 |
| 1001 | Drone3 | team | Drone3 going to P02 |
| 1005 | Drone4 | team | Drone4 holding at P13 to avoid route conflict with Drone3 |
| 1017 | Drone1 | team | Drone1 holding at P05 due to Drone3 at P01 |
| 1027 | Drone2 | team | Drone2 going to P10 |
| 1031 | Drone3 | team | Drone3 going to P09 |
| 1055 | Drone2 | team | Drone2 going to P07 |
| 1055 | Drone4 | team | Drone4 holding at P13 to avoid route conflict with Drone2 |
| 1057 | Drone1 | team | Drone1 going to P01 |
| 1076 | Drone3 | team | Drone3 holding at P09 due to route conflict with Drone1 |
| 1083 | Drone2 | team | Drone2 going to P02 |
| 1105 | Drone4 | team | Drone4 holding at P13 to avoid route conflict with Drone1 |
| 1107 | Drone1 | team | Drone1 holding at P01 due to Drone2 at P02 |
| 1111 | Drone3 | team | Drone3 holding at P09 due to route conflict with Drone1 |
| 1135 | Drone2 | team | Drone2 going to P05 |
| 1147 | Drone1 | team | Drone1 going to P02 |
| 1155 | Drone4 | team | Drone4 holding at P13 to avoid route conflict with Drone1 |
| 1166 | Drone3 | team | Drone3 going to P07 |
| 1177 | Drone1 | team | Drone1 going to P09 |
| 1192 | Drone2 | team | Drone2 holding at P05 due to route conflict with Drone1 |
| 1195 | Drone4 | team | Drone4 going to P10 |
| 1222 | Drone1 | team | Drone1 holding at P09 due to route conflict with Drone3 |
| 1226 | Drone3 | team | Drone3 holding at P07 due to route conflict with Drone4 |
| 1232 | Drone2 | team | Drone2 holding at P05 due to route conflict with Drone4 |
| 1239 | Drone4 | team | Drone4 holding at P10 to avoid route conflict with Drone2 |
| 1262 | Drone2 | team | Drone2 going to P12 |
| 1266 | Drone3 | team | Drone3 holding at P07 due to route conflict with Drone2 |
| 1272 | Drone1 | team | Drone1 holding at P09 due to route conflict with Drone3 |
| 1289 | Drone4 | team | Drone4 holding at P10 to avoid route conflict with Drone3 |
| 1304 | Drone2 | team | Drone2 going to P13 |
| 1306 | Drone3 | team | Drone3 holding at P07 due to route conflict with Drone4 |
| 1322 | Drone1 | team | Drone1 holding at P09 due to route conflict with Drone2 |
| 1331 | Drone3 | team | Drone3 going to P01 |
| 1339 | Drone4 | team | Drone4 holding at P10 to avoid route conflict with Drone3 |
| 1346 | Drone2 | team | Drone2 going to P02 |
| 1362 | Drone1 | team | Drone1 going to P13 |
| 1376 | Drone3 | team | Drone3 going to P05 |
| 1379 | Drone4 | team | Drone4 going to P07 |
| 1381 | Drone1 | team | Drone1 going to P09 |
| 1389 | Drone2 | team | Drone2 going to P01 |
| 1399 | Drone1 | team | Drone1 going to P10 |
| 1416 | Drone3 | team | Drone3 going to P02 |
| 1417 | Drone4 | team | Drone4 holding at P07 to avoid route conflict with Drone3 |
| 1429 | Drone2 | team | Drone2 holding at P01 due to route conflict with Drone3 |
| 1434 | Drone1 | team | Drone1 going to P12 |
| 1457 | Drone4 | team | Drone4 going to P10 |
| 1459 | Drone2 | team | Drone2 going to P09 |
| 1467 | Drone1 | team | Drone1 holding at P12 due to route conflict with Drone3 |
| 1474 | Drone3 | team | Drone3 holding at P02 due to route conflict with Drone2 |
| 1495 | Drone4 | team | Drone4 holding at P10 to avoid route conflict with Drone1 |
| 1504 | Drone3 | team | Drone3 going to P07 |
| 1517 | Drone1 | team | Drone1 holding at P12 due to route conflict with Drone3 |
| 1523 | Drone2 | team | Drone2 holding at P09 due to route conflict with Drone1 |
| 1535 | Drone4 | team | Drone4 going to P01 |
| 1553 | Drone2 | team | Drone2 going to P13 |
| 1557 | Drone1 | team | Drone1 going to P02 |
| 1564 | Drone3 | team | Drone3 holding at P07 due to route conflict with Drone1 |
| 1571 | Drone2 | team | Drone2 going to P09 |
| 1585 | Drone4 | team | Drone4 going to P05 |
| 1594 | Drone3 | team | Drone3 going to P10 |
| 1600 | Drone2 | team | Drone2 holding at P09 due to route conflict with Drone3 |
| 1625 | Drone4 | team | Drone4 going to P07 |
| 1627 | Drone1 | team | Drone1 holding at P02 due to route conflict with Drone4 |
| 1632 | Drone3 | team | Drone3 holding at P10 due to route conflict with Drone4 |
| 1640 | Drone2 | team | Drone2 holding at P09 due to route conflict with Drone4 |
| 1648 | Drone4 | team | Drone4 going to P12 |
| 1667 | Drone1 | team | Drone1 going to P01 |
| 1672 | Drone3 | team | Drone3 holding at P10 due to route conflict with Drone2 |
| 1680 | Drone2 | team | Drone2 holding at P09 due to route conflict with Drone1 |
| 1688 | Drone4 | team | Drone4 holding at P12 to avoid route conflict with Drone3 |
| 1702 | Drone3 | team | Drone3 going to P07 |
| 1707 | Drone1 | team | Drone1 holding at P01 due to route conflict with Drone3 |
| 1710 | Drone2 | team | Drone2 going to P02 |
| 1728 | Drone4 | team | Drone4 going to P09 |
| 1730 | Drone3 | team | Drone3 going to P05 |
| 1745 | Drone2 | team | Drone2 going to P07 |
| 1757 | Drone1 | team | Drone1 holding at P01 due to route conflict with other drones |
| 1763 | Drone3 | team | Drone3 holding at P05 due to route conflict with Drone2 |
| 1774 | Drone4 | team | Drone4 going to P13 |
| 1802 | Drone4 | team | Drone4 holding at P13 to avoid route conflict with Drone2 |
| 1803 | Drone3 | team | Drone3 holding at P05 due to route conflict with Drone1 |
| 1805 | Drone2 | team | Drone2 holding at P07 due to route conflict with Drone3 |
| 1807 | Drone1 | team | Drone1 holding at P01 due to route conflict with Drone2 |
| 1833 | Drone3 | team | Drone3 going to P02 |
| 1835 | Drone2 | team | Drone2 going to P10 |
| 1847 | Drone1 | team | Drone1 going to P05 |
| 1852 | Drone4 | team | Drone4 holding at P13 to avoid route conflict with Drone2 |
| 1863 | Drone2 | team | Drone2 going to P12 |
| 1881 | Drone3 | team | Drone3 going to P01 |
| 1892 | Drone4 | team | Drone4 going to P02 |
| 1896 | Drone2 | team | Drone2 holding at P12 due to route conflict with Drone3 |
| 1897 | Drone1 | team | Drone1 holding at P05 due to route conflict with Drone4 |
| 1911 | Drone3 | team | Drone3 going to P07 |
| 1936 | Drone2 | team | Drone2 holding at P12 due to route conflict with Drone4 |
| 1945 | Drone4 | team | Drone4 holding at P02 to avoid route conflict with Drone1 |
| 1947 | Drone1 | team | Drone1 holding at P05 due to route conflict with Drone3 |
| 1956 | Drone3 | team | Drone3 going to P10 |
| 1966 | Drone2 | team | Drone2 going to P10 |
| 1966 | Drone3 | team | Drone3 returning home to charge due to low battery |
| 1985 | Drone4 | team | Drone4 going to P01 |
... and 1122 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. The drones waited 18160 s in all, across 4 drones.

The model was asked 1816 times: 17117.4 s in all, median 10.50 s, longest 22.76 s; 11156177 tokens, the largest single choice 12709. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14544 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 2.4 m in the air, all landed on their pads.
