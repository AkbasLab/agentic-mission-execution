# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-23T12:50:18, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11821, Drone2 at http://127.0.0.1:11831, Drone3 at http://127.0.0.1:11861, Drone4 at http://127.0.0.1:11881.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **0**: the agents began Drone3 at 1.29 s, Drone2 at 2.22 s, Drone1 at 2.66 s, Drone4 at 4.22 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 113 | 29 | 25 | 33 | 26 | 591 |
| P02 | 114 | 27 | 32 | 31 | 24 | 651 |
| P05 | 80 | 21 | 16 | 19 | 24 | 867 |
| P07 | 106 | 26 | 32 | 27 | 21 | 526 |
| P09 | 83 | 19 | 16 | 23 | 25 | 939 |
| P10 | 95 | 18 | 33 | 16 | 28 | 856 |
| P12 | 62 | 15 | 15 | 16 | 16 | 923 |
| P13 | 63 | 15 | 14 | 17 | 17 | 1008 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 22707 | 20.9 | 6 | 329 | 6 | 0 | 326 | 176 at 5 m/s |
| Drone2 | 23156 | 20.4 | 7 | 344 | 6 | 0 | 343 | 189 at 5 m/s |
| Drone3 | 24866 | 20.5 | 7 | 321 | 7 | 0 | 316 | 188 at 5 m/s |
| Drone4 | 24270 | 20.7 | 6 | 323 | 6 | 0 | 320 | 186 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 74 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 5698. Drones in the air are routed 10 m apart.

## What was said (1305 messages)

| At s | From | To | Text |
|---|---|---|---|
| 17 | Drone3 | team | Drone3 going to P01 |
| 28 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 30 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 50 | Drone4 | team | Drone4 going to P05 |
| 54 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 58 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 74 | Drone1 | team | Drone1 going to P02 |
| 77 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 88 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 89 | Drone4 | team | Drone4 going to P07 |
| 108 | Drone2 | team | Drone2 going to P05 |
| 122 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 127 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 142 | Drone4 | team | Drone4 going to P10 |
| 153 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 158 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 167 | Drone3 | team | Drone3 going to P07 |
| 170 | Drone4 | team | Drone4 going to P12 |
| 173 | Drone1 | team | Drone1 going to P09 |
| 188 | Drone2 | team | Drone2 holding to avoid Drone3 at P07 |
| 193 | Drone4 | team | Drone4 going to P13 |
| 218 | Drone1 | team | Drone1 holding to avoid Drone4 at P13 |
| 218 | Drone2 | team | Drone2 holding to avoid Drone3 at P07 |
| 223 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 238 | Drone2 | team | Drone2 going to P01 |
| 245 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 258 | Drone1 | team | Drone1 holding to avoid Drone4 at P13 |
| 265 | Drone4 | team | Drone4 going to P02 |
| 273 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 278 | Drone1 | team | Drone1 going to P13 |
| 278 | Drone2 | team | Drone2 going to P05 |
| 297 | Drone1 | team | Drone1 going to P09 |
| 317 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 318 | Drone2 | team | Drone2 going to P10 |
| 323 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 325 | Drone1 | team | Drone1 holding to avoid Drone2 at P05 |
| 347 | Drone4 | team | Drone4 going to P01 |
| 365 | Drone1 | team | Drone1 holding to avoid Drone2 at P10 |
| 366 | Drone2 | team | Drone2 holding to avoid Drone1 at P09 |
| 373 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P10 |
| 377 | Drone4 | team | Drone4 going to P02 |
| 395 | Drone1 | team | Drone1 going to P01 |
| 396 | Drone2 | team | Drone2 holding to avoid Drone1 at P09 |
| 407 | Drone4 | team | Drone4 going to P05 |
| 423 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P10 |
| 426 | Drone2 | team | Drone2 holding to avoid Drone3 at P07 |
| 456 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 457 | Drone1 | team | Drone1 holding to avoid Drone4 at P05 |
| 465 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 473 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P05 |
| 476 | Drone2 | team | Drone2 going to P12 |
| 487 | Drone1 | team | Drone1 going to P02 |
| 498 | Drone2 | team | Drone2 going to P13 |
| 505 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 513 | Drone3 | team | Drone3 going to P10 |
| 517 | Drone1 | team | Drone1 going to P01 |
| 540 | Drone2 | team | Drone2 going to P09 |
| 541 | Drone3 | team | Drone3 going to P07 |
| 545 | Drone4 | team | Drone4 holding to avoid Drone3 at P10 |
| 557 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 559 | Drone2 | team | Drone2 going to P02 |
| 569 | Drone3 | team | Drone3 going to P10 |
| 575 | Drone4 | team | Drone4 going to P09 |
| 587 | Drone1 | team | Drone1 going to P05 |
| 597 | Drone3 | team | Drone3 going to P12 |
| 604 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 619 | Drone3 | team | Drone3 going to P13 |
| 627 | Drone1 | team | Drone1 going to P07 |
| 634 | Drone2 | team | Drone2 holding to avoid Drone1 at P05 |
| 641 | Drone4 | team | Drone4 holding to avoid Drone2 at P02 |
| 654 | Drone2 | team | Drone2 going to P01 |
| 660 | Drone1 | team | Drone1 holding to avoid Drone2 at P10 |
| 671 | Drone4 | team | Drone4 going to P10 |
| 671 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P01 |
| 694 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 700 | Drone1 | team | Drone1 holding to avoid Drone4 at P10 |
| 711 | Drone3 | team | Drone3 going to P09 |
| 714 | Drone2 | team | Drone2 going to P02 |
| 716 | Drone4 | team | Drone4 holding to avoid Drone1 at P07 |
| 730 | Drone3 | team | Drone3 going to P01 |
| 740 | Drone1 | team | Drone1 holding to avoid Drone4 at P10 |
| 746 | Drone4 | team | Drone4 going to P12 |
| 754 | Drone2 | team | Drone2 holding to avoid Drone4 at P10 |
| 768 | Drone4 | team | Drone4 going to P13 |
| 770 | Drone1 | team | Drone1 going to P10 |
| 782 | Drone3 | team | Drone3 going to P05 |
| 784 | Drone2 | team | Drone2 holding to avoid Drone3 at P01 |
| 798 | Drone1 | team | Drone1 going to P07 |
| 814 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 820 | Drone4 | team | Drone4 holding to avoid Drone2 at P02 |
| 832 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P07 |
| 834 | Drone2 | team | Drone2 going to P09 |
| 836 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 850 | Drone4 | team | Drone4 going to P10 |
| 866 | Drone1 | team | Drone1 going to P01 |
| 879 | Drone2 | team | Drone2 holding to avoid Drone3 at P05 |
| 882 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P01 |
| 884 | Drone4 | team | Drone4 going to P07 |
| 899 | Drone2 | team | Drone2 going to P10 |
| 912 | Drone1 | team | Drone1 going to P02 |
| 922 | Drone4 | team | Drone4 holding to avoid Drone1 at P02 |
| 932 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P01 |
| 934 | Drone2 | team | Drone2 going to P12 |
| 952 | Drone1 | team | Drone1 holding to avoid Drone2 at P12 |
| 952 | Drone4 | team | Drone4 going to P09 |
| 956 | Drone2 | team | Drone2 going to P13 |
| 972 | Drone3 | team | Drone3 going to P01 |
| 992 | Drone1 | team | Drone1 holding to avoid Drone3 at P01 |
| 998 | Drone2 | team | Drone2 going to P05 |
| 1012 | Drone3 | team | Drone3 going to P07 |
| 1013 | Drone4 | team | Drone4 holding to avoid Drone3 at P01 |
| 1032 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 1043 | Drone4 | team | Drone4 going to P10 |
| 1066 | Drone2 | team | Drone2 holding to avoid Drone1 at P02 |
| 1067 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P10 |
| 1072 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 1078 | Drone4 | team | Drone4 going to P01 |
| 1096 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 1102 | Drone1 | team | Drone1 going to P09 |
| 1107 | Drone3 | team | Drone3 going to P10 |
| 1116 | Drone2 | team | Drone2 going to P02 |
| 1128 | Drone4 | team | Drone4 going to P05 |
| 1135 | Drone3 | team | Drone3 going to P12 |
| 1137 | Drone1 | team | Drone1 going to P13 |
| 1164 | Drone2 | team | Drone2 going to P07 |
| 1165 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 1168 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P02 |
| 1178 | Drone4 | team | Drone4 holding to avoid Drone2 at P07 |
| 1195 | Drone1 | team | Drone1 going to P01 |
| 1208 | Drone4 | team | Drone4 going to P02 |
| 1218 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P05 |
| 1224 | Drone2 | team | Drone2 holding to avoid Drone3 at P12 |
| 1244 | Drone2 | team | Drone2 going to P10 |
| 1256 | Drone4 | team | Drone4 going to P07 |
| 1266 | Drone1 | team | Drone1 holding to avoid Drone3 at P12 |
| 1268 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P07 |
| 1272 | Drone2 | team | Drone2 going to P09 |
| 1296 | Drone1 | team | Drone1 going to P02 |
| 1308 | Drone3 | team | Drone3 going to P01 |
| 1316 | Drone4 | team | Drone4 holding to avoid Drone3 at P12 |
| 1317 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 1326 | Drone1 | team | Drone1 going to P05 |
| 1337 | Drone2 | team | Drone2 going to P13 |
| 1356 | Drone4 | team | Drone4 holding to avoid Drone2 at P09 |
| 1366 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 1368 | Drone3 | team | Drone3 going to P02 |
| 1383 | Drone1 | team | Drone1 holding to avoid Drone3 at P02 |
| 1386 | Drone4 | team | Drone4 going to P10 |
| 1396 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 1398 | Drone3 | team | Drone3 going to P07 |
| 1423 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 1424 | Drone4 | team | Drone4 holding to avoid Drone1 at P05 |
| 1426 | Drone2 | team | Drone2 holding to avoid Drone1 at P05 |
| 1446 | Drone2 | team | Drone2 going to P12 |
| 1449 | Drone3 | team | Drone3 going to P09 |
| 1453 | Drone1 | team | Drone1 going to P01 |
| 1464 | Drone4 | team | Drone4 holding to avoid Drone3 at P12 |
| 1498 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 1500 | Drone3 | team | Drone3 going to P13 |
| 1503 | Drone1 | team | Drone1 holding to avoid Drone3 at P09 |
| 1504 | Drone4 | team | Drone4 holding to avoid Drone1 at P01 |
| 1518 | Drone2 | team | Drone2 going to P07 |
| 1518 | Drone3 | team | Drone3 going to P09 |
| 1534 | Drone4 | team | Drone4 going to P12 |
| 1537 | Drone3 | team | Drone3 going to P02 |
| 1543 | Drone1 | team | Drone1 holding to avoid Drone4 at P10 |
| 1557 | Drone4 | team | Drone4 going to P05 |
| 1558 | Drone2 | team | Drone2 holding to avoid Drone4 at P12 |
| 1582 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P05 |
| 1583 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 1588 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 1599 | Drone4 | team | Drone4 going to P09 |
| 1608 | Drone2 | team | Drone2 going to P10 |
| 1622 | Drone3 | team | Drone3 going to P07 |
| 1623 | Drone1 | team | Drone1 holding to avoid Drone2 at P10 |
| 1636 | Drone2 | team | Drone2 going to P12 |
| 1653 | Drone1 | team | Drone1 going to P02 |
| 1655 | Drone4 | team | Drone4 going to P13 |
| 1658 | Drone2 | team | Drone2 going to P10 |
| 1682 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P10 |
| 1683 | Drone1 | team | Drone1 going to P01 |
| 1683 | Drone4 | team | Drone4 holding to avoid Drone1 at P02 |
| 1691 | Drone2 | team | Drone2 holding to avoid Drone1 at P02 |
| 1702 | Drone3 | team | Drone3 going to P05 |
| 1713 | Drone1 | team | Drone1 going to P07 |
| 1713 | Drone4 | team | Drone4 going to P02 |
| 1721 | Drone2 | team | Drone2 holding to avoid Drone4 at P13 |
| 1725 | Drone3 | team | Drone3 going to P01 |
| 1741 | Drone2 | team | Drone2 going to P12 |
| 1766 | Drone4 | team | Drone4 holding to avoid Drone3 at P01 |
| 1769 | Drone1 | team | Drone1 holding to avoid Drone2 at P12 |
| 1773 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 1775 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P07 |
| 1796 | Drone4 | team | Drone4 going to P05 |
| 1799 | Drone1 | team | Drone1 going to P10 |
| 1803 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 1815 | Drone3 | team | Drone3 going to P02 |
| 1823 | Drone2 | team | Drone2 going to P07 |
| 1837 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 1853 | Drone4 | team | Drone4 holding to avoid Drone3 at P02 |
... and 1105 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. The drones waited 18440 s in all, across 4 drones.

The model was asked 1844 times: 17185.7 s in all, median 10.44 s, longest 22.59 s; 11306623 tokens, the largest single choice 12708. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14598 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.9 m in the air, all landed on their pads.
