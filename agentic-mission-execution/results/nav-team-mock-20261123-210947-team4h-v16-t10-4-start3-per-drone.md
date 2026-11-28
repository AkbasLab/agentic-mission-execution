# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-23T21:09:42, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:12221, Drone2 at http://127.0.0.1:12231, Drone3 at http://127.0.0.1:12261, Drone4 at http://127.0.0.1:12281.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone2 at 0.63 s, Drone4 at 1.85 s, Drone1 at 3.12 s, Drone3 at 3.33 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 131 | 29 | 29 | 48 | 25 | 633 |
| P02 | 125 | 29 | 26 | 39 | 31 | 477 |
| P05 | 87 | 16 | 21 | 27 | 23 | 418 |
| P07 | 120 | 30 | 27 | 36 | 27 | 368 |
| P09 | 98 | 22 | 20 | 27 | 29 | 522 |
| P10 | 101 | 24 | 23 | 31 | 23 | 656 |
| P12 | 63 | 16 | 13 | 18 | 16 | 595 |
| P13 | 70 | 17 | 13 | 22 | 18 | 533 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 23899 | 20.9 | 6 | 323 | 6 | 0 | 323 | 191 at 5 m/s |
| Drone2 | 23627 | 20.9 | 6 | 317 | 6 | 0 | 313 | 176 at 5 m/s, 1 at 8 m/s |
| Drone3 | 31321 | 21.3 | 7 | 394 | 5 | 0 | 391 | 5 at 5 m/s, 249 at 8 m/s |
| Drone4 | 25194 | 20.8 | 8 | 341 | 6 | 1 | 337 | 196 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.6 m (Drone3 and Drone4, at 30 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 5847. Drones in the air are routed 10 m apart.

## What was said (1364 messages)

| At s | From | To | Text |
|---|---|---|---|
| 19 | Drone1 | team | Drone1 going to P01 |
| 27 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 28 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 47 | Drone2 | team | Drone2 going to P02 |
| 58 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 58 | Drone3 | team | Drone3 going to P07 |
| 69 | Drone1 | team | Drone1 going to P05 |
| 86 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 88 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 109 | Drone1 | team | Drone1 going to P09 |
| 126 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 128 | Drone4 | team | Drone4 going to P01 |
| 136 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 156 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 165 | Drone1 | team | Drone1 going to P10 |
| 178 | Drone4 | team | Drone4 going to P05 |
| 186 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 196 | Drone2 | team | Drone2 going to P01 |
| 200 | Drone1 | team | Drone1 going to P12 |
| 228 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 232 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 236 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 236 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 248 | Drone4 | team | Drone4 going to P02 |
| 272 | Drone1 | team | Drone1 going to P13 |
| 276 | Drone2 | team | Drone2 going to P05 |
| 276 | Drone3 | team | Drone3 going to P10 |
| 295 | Drone4 | team | Drone4 going to P07 |
| 298 | Drone3 | team | Drone3 going to P12 |
| 324 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 326 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 326 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 346 | Drone4 | team | Drone4 going to P10 |
| 364 | Drone1 | team | Drone1 going to P09 |
| 376 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 376 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 383 | Drone1 | team | Drone1 going to P01 |
| 384 | Drone4 | team | Drone4 holding to avoid Drone1 at P09 |
| 404 | Drone4 | team | Drone4 going to P09 |
| 416 | Drone3 | team | Drone3 going to P10 |
| 426 | Drone2 | team | Drone2 holding to avoid Drone3 at P12 |
| 435 | Drone1 | team | Drone1 going to P02 |
| 439 | Drone4 | team | Drone4 going to P13 |
| 444 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 457 | Drone4 | team | Drone4 going to P12 |
| 466 | Drone2 | team | Drone2 going to P07 |
| 475 | Drone1 | team | Drone1 holding to avoid Drone2 at P05 |
| 494 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P07 |
| 499 | Drone2 | team | Drone2 holding to avoid Drone3 at P10 |
| 499 | Drone4 | team | Drone4 going to P01 |
| 525 | Drone1 | team | Drone1 holding to avoid Drone4 at P01 |
| 534 | Drone3 | team | Drone3 going to P12 |
| 539 | Drone2 | team | Drone2 going to P09 |
| 552 | Drone3 | team | Drone3 going to P13 |
| 560 | Drone4 | team | Drone4 going to P05 |
| 565 | Drone1 | team | Drone1 going to P07 |
| 590 | Drone2 | team | Drone2 going to P10 |
| 592 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P09 |
| 600 | Drone4 | team | Drone4 going to P01 |
| 625 | Drone1 | team | Drone1 holding to avoid Drone2 at P10 |
| 632 | Drone3 | team | Drone3 going to P02 |
| 635 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 650 | Drone4 | team | Drone4 holding to avoid Drone3 at P02 |
| 662 | Drone3 | team | Drone3 going to P09 |
| 665 | Drone1 | team | Drone1 going to P12 |
| 680 | Drone4 | team | Drone4 going to P02 |
| 685 | Drone2 | team | Drone2 holding to avoid Drone1 at P12 |
| 695 | Drone1 | team | Drone1 going to P05 |
| 698 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P12 |
| 710 | Drone4 | team | Drone4 going to P07 |
| 725 | Drone2 | team | Drone2 going to P12 |
| 737 | Drone1 | team | Drone1 going to P01 |
| 738 | Drone3 | team | Drone3 going to P10 |
| 747 | Drone2 | team | Drone2 going to P13 |
| 764 | Drone3 | team | Drone3 going to P02 |
| 787 | Drone1 | team | Drone1 holding to avoid Drone4 at P09 |
| 798 | Drone3 | team | Drone3 going to P05 |
| 799 | Drone2 | team | Drone2 holding to avoid Drone4 at P09 |
| 806 | Drone4 | team | Drone4 going to P10 |
| 827 | Drone1 | team | Drone1 going to P02 |
| 841 | Drone4 | team | Drone4 going to P07 |
| 841 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P10 |
| 849 | Drone2 | team | Drone2 holding to avoid Drone4 at P10 |
| 857 | Drone1 | team | Drone1 going to P09 |
| 869 | Drone4 | team | Drone4 going to P10 |
| 881 | Drone3 | team | Drone3 going to P07 |
| 899 | Drone2 | team | Drone2 holding to avoid Drone1 at P09 |
| 899 | Drone3 | team | Drone3 going to P01 |
| 902 | Drone1 | team | Drone1 holding to avoid Drone4 at P10 |
| 907 | Drone4 | team | Drone4 holding to avoid Drone1 at P09 |
| 932 | Drone3 | team | Drone3 going to P02 |
| 947 | Drone4 | team | Drone4 holding to avoid Drone1 at P09 |
| 949 | Drone2 | team | Drone2 holding to avoid Drone3 at P02 |
| 952 | Drone1 | team | Drone1 holding to avoid Drone3 at P01 |
| 954 | Drone3 | team | Drone3 going to P01 |
| 977 | Drone3 | team | Drone3 going to P02 |
| 977 | Drone4 | team | Drone4 going to P12 |
| 999 | Drone2 | team | Drone2 holding to avoid Drone1 at P09 |
| 1002 | Drone1 | team | Drone1 holding to avoid Drone3 at P10 |
| 1009 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P12 |
| 1009 | Drone4 | team | Drone4 holding to avoid Drone3 at P02 |
| 1039 | Drone4 | team | Drone4 going to P07 |
| 1049 | Drone2 | team | Drone2 holding to avoid Drone1 at P09 |
| 1049 | Drone3 | team | Drone3 going to P01 |
| 1052 | Drone1 | team | Drone1 holding to avoid Drone2 at P13 |
| 1072 | Drone3 | team | Drone3 going to P05 |
| 1079 | Drone4 | team | Drone4 holding to avoid Drone3 at P01 |
| 1099 | Drone2 | team | Drone2 holding to avoid Drone1 at P09 |
| 1102 | Drone1 | team | Drone1 holding to avoid Drone2 at P13 |
| 1109 | Drone4 | team | Drone4 going to P01 |
| 1111 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P07 |
| 1139 | Drone2 | team | Drone2 going to P02 |
| 1142 | Drone1 | team | Drone1 going to P10 |
| 1155 | Drone4 | team | Drone4 going to P09 |
| 1161 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P07 |
| 1182 | Drone2 | team | Drone2 going to P07 |
| 1187 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 1201 | Drone3 | team | Drone3 going to P01 |
| 1209 | Drone4 | team | Drone4 going to P13 |
| 1227 | Drone1 | team | Drone1 going to P12 |
| 1227 | Drone4 | team | Drone4 going to P09 |
| 1241 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P07 |
| 1242 | Drone2 | team | Drone2 holding to avoid Drone1 at P12 |
| 1246 | Drone4 | team | Drone4 going to P02 |
| 1250 | Drone1 | team | Drone1 going to P10 |
| 1282 | Drone1 | team | Drone1 holding to avoid Drone3 at P01 |
| 1282 | Drone2 | team | Drone2 going to P05 |
| 1291 | Drone4 | team | Drone4 holding to avoid Drone2 at P07 |
| 1291 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P07 |
| 1305 | Drone2 | team | Drone2 going to P07 |
| 1321 | Drone4 | team | Drone4 going to P05 |
| 1332 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 1338 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 1341 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P02 |
| 1368 | Drone4 | team | Drone4 going to P02 |
| 1382 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 1388 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 1391 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P07 |
| 1416 | Drone4 | team | Drone4 going to P13 |
| 1432 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 1438 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 1441 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P07 |
| 1458 | Drone4 | team | Drone4 going to P09 |
| 1477 | Drone4 | team | Drone4 going to P13 |
| 1482 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 1488 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 1491 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P07 |
| 1495 | Drone4 | team | Drone4 going to P12 |
| 1528 | Drone2 | team | Drone2 going to P02 |
| 1531 | Drone3 | team | Drone3 going to P05 |
| 1532 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 1547 | Drone4 | team | Drone4 holding to avoid Drone3 at P01 |
| 1560 | Drone3 | team | Drone3 going to P07 |
| 1580 | Drone2 | team | Drone2 going to P01 |
| 1582 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 1587 | Drone4 | team | Drone4 holding to avoid Drone2 at P02 |
| 1588 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P12 |
| 1620 | Drone2 | team | Drone2 holding to avoid Drone4 at P12 |
| 1627 | Drone4 | team | Drone4 holding to avoid Drone1 at P10 |
| 1628 | Drone3 | team | Drone3 going to P02 |
| 1632 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 1660 | Drone2 | team | Drone2 going to P05 |
| 1667 | Drone4 | team | Drone4 holding to avoid Drone3 at P02 |
| 1674 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P12 |
| 1682 | Drone1 | team | Drone1 holding to avoid Drone3 at P02 |
| 1697 | Drone4 | team | Drone4 going to P07 |
| 1710 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 1714 | Drone3 | team | Drone3 going to P09 |
| 1727 | Drone4 | team | Drone4 going to P01 |
| 1732 | Drone1 | team | Drone1 holding to avoid Drone4 at P07 |
| 1740 | Drone3 | team | Drone3 going to P13 |
| 1750 | Drone2 | team | Drone2 going to P07 |
| 1756 | Drone3 | team | Drone3 going to P09 |
| 1781 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P10 |
| 1782 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 1783 | Drone4 | team | Drone4 holding to avoid Drone2 at P07 |
| 1783 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 1813 | Drone4 | team | Drone4 going to P02 |
| 1831 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P07 |
| 1832 | Drone1 | team | Drone1 holding to avoid Drone4 at P02 |
| 1833 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 1843 | Drone4 | team | Drone4 going to P01 |
| 1871 | Drone3 | team | Drone3 going to P13 |
| 1872 | Drone1 | team | Drone1 going to P02 |
| 1883 | Drone4 | team | Drone4 holding to avoid Drone1 at P02 |
| 1883 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 1887 | Drone3 | team | Drone3 going to P09 |
| 1902 | Drone3 | team | Drone3 going to P10 |
| 1913 | Drone4 | team | Drone4 going to P05 |
| 1930 | Drone1 | team | Drone1 holding to avoid Drone4 at P05 |
| 1933 | Drone2 | team | Drone2 holding to avoid Drone3 at P10 |
| 1938 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P07 |
| 1953 | Drone4 | team | Drone4 going to P01 |
| 1963 | Drone4 | team | Drone4 going home to charge |
| 1980 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 1983 | Drone2 | team | Drone2 holding to avoid Drone3 at P10 |
| 1988 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P07 |
| 2002 | Drone4 | team | Drone4 charging at home |
| 2030 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 2033 | Drone2 | team | Drone2 holding to avoid Drone3 at P10 |
... and 1164 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. The drones waited 18840 s in all, across 4 drones.

The model was asked 1884 times: 17519.0 s in all, median 10.38 s, longest 21.97 s; 11542232 tokens, the largest single choice 12613. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14711 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.6 m in the air, all landed on their pads.
