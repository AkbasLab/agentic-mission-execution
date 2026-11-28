# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-23T18:39:43, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:12121, Drone2 at http://127.0.0.1:12131, Drone3 at http://127.0.0.1:12161, Drone4 at http://127.0.0.1:12181.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 111 | 30 | 31 | 28 | 22 | 522 |
| P02 | 104 | 24 | 32 | 27 | 21 | 603 |
| P05 | 88 | 19 | 23 | 25 | 21 | 518 |
| P07 | 105 | 26 | 19 | 30 | 30 | 770 |
| P09 | 84 | 16 | 30 | 21 | 17 | 649 |
| P10 | 89 | 24 | 20 | 24 | 21 | 606 |
| P12 | 60 | 16 | 14 | 15 | 15 | 711 |
| P13 | 62 | 11 | 22 | 16 | 13 | 776 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 22456 | 20.7 | 6 | 319 | 6 | 0 | 317 | 174 at 5 m/s |
| Drone2 | 24178 | 20.9 | 6 | 332 | 6 | 0 | 330 | 195 at 5 m/s |
| Drone3 | 24789 | 20.7 | 6 | 344 | 6 | 0 | 340 | 133 at 5 m/s, 57 at 8 m/s |
| Drone4 | 21578 | 20.9 | 6 | 325 | 5 | 0 | 322 | 166 at 5 m/s, 2 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.7 m (Drone3 and Drone4, at 27 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 5867. Drones in the air are routed 10 m apart.

## What was said (1309 messages)

| At s | From | To | Text |
|---|---|---|---|
| 21 | Drone1 | team | Drone1 going to P01 |
| 28 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 30 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 56 | Drone3 | team | Drone3 going to P07 |
| 58 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 80 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 84 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 88 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 108 | Drone2 | team | Drone2 going to P02 |
| 120 | Drone1 | team | Drone1 going to P05 |
| 134 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 134 | Drone4 | team | Drone4 going to P12 |
| 160 | Drone1 | team | Drone1 going to P09 |
| 164 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 167 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 187 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 214 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 216 | Drone1 | team | Drone1 going to P13 |
| 217 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 237 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 245 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 254 | Drone3 | team | Drone3 going to P10 |
| 267 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 277 | Drone2 | team | Drone2 going to P01 |
| 285 | Drone3 | team | Drone3 holding to avoid Drone4 at P12 |
| 295 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 307 | Drone2 | team | Drone2 going to P02 |
| 315 | Drone3 | team | Drone3 holding to avoid Drone4 at P12 |
| 317 | Drone4 | team | Drone4 holding to avoid Drone3 at P10 |
| 345 | Drone1 | team | Drone1 holding to avoid Drone3 at P10 |
| 345 | Drone3 | team | Drone3 holding to avoid Drone4 at P12 |
| 347 | Drone4 | team | Drone4 holding to avoid Drone3 at P10 |
| 347 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 365 | Drone3 | team | Drone3 going to P07 |
| 387 | Drone2 | team | Drone2 going to P05 |
| 395 | Drone1 | team | Drone1 holding to avoid Drone4 at P12 |
| 397 | Drone4 | team | Drone4 holding to avoid Drone1 at P13 |
| 397 | Drone3 | team | Drone3 holding to avoid Drone1 at P13 |
| 417 | Drone3 | team | Drone3 going to P10 |
| 438 | Drone3 | team | Drone3 going to P07 |
| 444 | Drone2 | team | Drone2 holding to avoid Drone3 at P10 |
| 445 | Drone1 | team | Drone1 holding to avoid Drone4 at P12 |
| 447 | Drone4 | team | Drone4 holding to avoid Drone3 at P10 |
| 460 | Drone3 | team | Drone3 going to P09 |
| 484 | Drone2 | team | Drone2 going to P01 |
| 495 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P01 |
| 497 | Drone4 | team | Drone4 holding to avoid Drone1 at P13 |
| 505 | Drone3 | team | Drone3 going to P10 instead of P13 due to Drone1 |
| 524 | Drone2 | team | Drone2 going to P07 |
| 541 | Drone3 | team | Drone3 holding to avoid Drone1 at P13 |
| 545 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 547 | Drone4 | team | Drone4 holding to avoid Drone1 at P13 |
| 561 | Drone3 | team | Drone3 going to P01 |
| 580 | Drone2 | team | Drone2 holding to avoid Drone3 at P10 |
| 585 | Drone1 | team | Drone1 going to P02 |
| 596 | Drone3 | team | Drone3 going to P05 |
| 597 | Drone4 | team | Drone4 holding to avoid Drone1 at P02 |
| 625 | Drone3 | team | Drone3 going to P01 |
| 630 | Drone2 | team | Drone2 holding to avoid Drone3 at P05 |
| 637 | Drone4 | team | Drone4 going to P10 |
| 637 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P01 |
| 655 | Drone3 | team | Drone3 going to P13 |
| 669 | Drone4 | team | Drone4 holding to avoid Drone2 at P07 |
| 670 | Drone2 | team | Drone2 going to P09 |
| 677 | Drone1 | team | Drone1 going to P01 |
| 696 | Drone3 | team | Drone3 going to P12 |
| 707 | Drone1 | team | Drone1 going to P02 |
| 709 | Drone4 | team | Drone4 going to P07 |
| 721 | Drone2 | team | Drone2 going to P10 |
| 736 | Drone3 | team | Drone3 holding to avoid Drone4 at P10 |
| 737 | Drone1 | team | Drone1 going to P01 |
| 737 | Drone4 | team | Drone4 going to P05 |
| 766 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 766 | Drone3 | team | Drone3 holding to avoid Drone4 at P05 |
| 770 | Drone4 | team | Drone4 holding to avoid Drone1 at P01 |
| 777 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P05 |
| 786 | Drone3 | team | Drone3 going to P07 |
| 816 | Drone2 | team | Drone2 holding to avoid Drone3 at P07 |
| 817 | Drone1 | team | Drone1 going to P02 |
| 818 | Drone3 | team | Drone3 holding to avoid Drone4 at P05 |
| 820 | Drone4 | team | Drone4 holding to avoid Drone1 at P01 |
| 847 | Drone1 | team | Drone1 going to P01 |
| 848 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 856 | Drone2 | team | Drone2 going to P12 |
| 870 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 878 | Drone2 | team | Drone2 going to P13 |
| 878 | Drone3 | team | Drone3 holding to avoid Drone2 at P12 |
| 887 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P12 |
| 898 | Drone3 | team | Drone3 going to P10 |
| 910 | Drone4 | team | Drone4 going to P02 |
| 927 | Drone1 | team | Drone1 going to P05 |
| 930 | Drone3 | team | Drone3 holding to avoid Drone4 at P02 |
| 930 | Drone2 | team | Drone2 holding to avoid Drone3 at P10 |
| 958 | Drone4 | team | Drone4 going to P01 |
| 970 | Drone2 | team | Drone2 going to P07 |
| 977 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P13 |
| 980 | Drone3 | team | Drone3 holding to avoid Drone2 at P13 |
| 988 | Drone4 | team | Drone4 going to P09 |
| 1000 | Drone3 | team | Drone3 going to P12 |
| 1017 | Drone1 | team | Drone1 going to P01 |
| 1018 | Drone3 | team | Drone3 going to P10 |
| 1031 | Drone2 | team | Drone2 holding to avoid Drone3 at P10 |
| 1046 | Drone3 | team | Drone3 holding to avoid Drone4 at P09 |
| 1052 | Drone4 | team | Drone4 holding to avoid Drone3 at P10 |
| 1057 | Drone1 | team | Drone1 going to P02 |
| 1071 | Drone2 | team | Drone2 going to P05 |
| 1076 | Drone3 | team | Drone3 going to P01 |
| 1094 | Drone2 | team | Drone2 going to P07 |
| 1097 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P05 |
| 1102 | Drone4 | team | Drone4 holding to avoid Drone1 at P02 |
| 1111 | Drone3 | team | Drone3 going to P05 |
| 1117 | Drone2 | team | Drone2 going to P10 |
| 1147 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P09 |
| 1150 | Drone3 | team | Drone3 holding to avoid Drone4 at P09 |
| 1152 | Drone4 | team | Drone4 holding to avoid Drone1 at P02 |
| 1155 | Drone2 | team | Drone2 holding to avoid Drone4 at P09 |
| 1187 | Drone1 | team | Drone1 going to P07 |
| 1190 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 1192 | Drone4 | team | Drone4 going to P13 |
| 1205 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 1210 | Drone4 | team | Drone4 going to P01 |
| 1220 | Drone3 | team | Drone3 going to P02 |
| 1238 | Drone1 | team | Drone1 going to P09 |
| 1245 | Drone2 | team | Drone2 going to P12 |
| 1263 | Drone3 | team | Drone3 holding to avoid Drone1 at P09 |
| 1271 | Drone4 | team | Drone4 going to P05 |
| 1278 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 1293 | Drone3 | team | Drone3 going to P07 |
| 1299 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P02 |
| 1311 | Drone4 | team | Drone4 going to P01 |
| 1328 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 1329 | Drone3 | team | Drone3 going to P10 |
| 1349 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P10 |
| 1351 | Drone4 | team | Drone4 going to P02 |
| 1351 | Drone3 | team | Drone3 going to P07 |
| 1368 | Drone2 | team | Drone2 going to P01 |
| 1382 | Drone3 | team | Drone3 holding to avoid Drone2 at P10 |
| 1389 | Drone1 | team | Drone1 going to P10 |
| 1391 | Drone4 | team | Drone4 holding to avoid Drone2 at P01 |
| 1412 | Drone3 | team | Drone3 going to P05 |
| 1431 | Drone4 | team | Drone4 going to P07 |
| 1434 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P02 |
| 1438 | Drone2 | team | Drone2 holding to avoid Drone4 at P02 |
| 1440 | Drone3 | team | Drone3 holding to avoid Drone4 at P02 |
| 1470 | Drone3 | team | Drone3 going to P02 |
| 1474 | Drone1 | team | Drone1 going to P12 |
| 1488 | Drone2 | team | Drone2 holding to avoid Drone3 at P02 |
| 1491 | Drone4 | team | Drone4 holding to avoid Drone2 at P01 |
| 1504 | Drone3 | team | Drone3 going to P09 |
| 1506 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P02 |
| 1528 | Drone2 | team | Drone2 going to P02 |
| 1530 | Drone3 | team | Drone3 going to P13 |
| 1531 | Drone4 | team | Drone4 going to P10 |
| 1546 | Drone1 | team | Drone1 going to P07 |
| 1555 | Drone3 | team | Drone3 holding to avoid Drone2 at P01 |
| 1558 | Drone2 | team | Drone2 going to P05 |
| 1559 | Drone4 | team | Drone4 going to P12 |
| 1586 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P12 |
| 1592 | Drone4 | team | Drone4 holding to avoid Drone1 at P07 |
| 1595 | Drone3 | team | Drone3 holding to avoid Drone1 at P07 |
| 1606 | Drone2 | team | Drone2 going to P09 |
| 1625 | Drone3 | team | Drone3 going to P01 |
| 1626 | Drone1 | team | Drone1 going to P10 |
| 1642 | Drone4 | team | Drone4 holding to avoid Drone3 at P01 |
| 1664 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P09 |
| 1667 | Drone3 | team | Drone3 going to P02 |
| 1672 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 1682 | Drone4 | team | Drone4 going to P01 |
| 1689 | Drone3 | team | Drone3 going to P05 |
| 1714 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P09 |
| 1722 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 1723 | Drone3 | team | Drone3 going to P07 |
| 1742 | Drone4 | team | Drone4 going to P02 |
| 1751 | Drone3 | team | Drone3 holding to avoid Drone1 at P10 |
| 1754 | Drone1 | team | Drone1 going to P12 |
| 1762 | Drone2 | team | Drone2 going to P13 |
| 1772 | Drone4 | team | Drone4 going to P05 |
| 1777 | Drone1 | team | Drone1 going to P10 |
| 1780 | Drone2 | team | Drone2 going to P09 |
| 1791 | Drone3 | team | Drone3 holding to avoid Drone1 at P10 |
| 1799 | Drone1 | team | Drone1 going to P12 |
| 1809 | Drone2 | team | Drone2 going to P13 |
| 1822 | Drone1 | team | Drone1 going to P01 |
| 1827 | Drone2 | team | Drone2 going to P09 |
| 1830 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 1831 | Drone3 | team | Drone3 holding to avoid Drone4 at P05 |
| 1846 | Drone2 | team | Drone2 going to P10 |
| 1861 | Drone3 | team | Drone3 going to P02 |
| 1880 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 1881 | Drone2 | team | Drone2 going to P07 |
| 1892 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P07 |
| 1897 | Drone3 | team | Drone3 going to P09 |
| 1909 | Drone2 | team | Drone2 going to P02 |
| 1920 | Drone4 | team | Drone4 going to P07 |
| 1923 | Drone3 | team | Drone3 going to P10 |
| 1932 | Drone1 | team | Drone1 going to P05 |
| 1933 | Drone3 | team | Drone3 returning home to charge |
| 1943 | Drone4 | team | Drone4 going to P10 |
| 1961 | Drone2 | team | Drone2 going to P01 |
| 1971 | Drone4 | team | Drone4 going to P07 |
... and 1109 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. The drones waited 18740 s in all, across 4 drones.

The model was asked 1874 times: 17395.4 s in all, median 10.48 s, longest 22.71 s; 11516156 tokens, the largest single choice 12635. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14672 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.7 m in the air, all landed on their pads.
