# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-27T02:18:54, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:13021, Drone2 at http://127.0.0.1:13031, Drone3 at http://127.0.0.1:13061, Drone4 at http://127.0.0.1:13081.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone2 at 0.63 s, Drone4 at 1.85 s, Drone1 at 3.12 s, Drone3 at 3.33 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 144 | 35 | 36 | 36 | 37 | 432 |
| P02 | 141 | 33 | 29 | 42 | 37 | 508 |
| P05 | 137 | 33 | 32 | 38 | 34 | 517 |
| P07 | 160 | 36 | 36 | 46 | 42 | 547 |
| P09 | 114 | 28 | 26 | 29 | 31 | 628 |
| P10 | 115 | 27 | 32 | 28 | 28 | 746 |
| P12 | 86 | 22 | 25 | 17 | 22 | 746 |
| P13 | 65 | 17 | 16 | 14 | 18 | 826 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 32866 | 21.4 | 9 | 332 | 6 | 0 | 327 | 12 at 3 m/s, 232 at 5 m/s |
| Drone2 | 32442 | 20.9 | 7 | 335 | 8 | 2 | 330 | 3 at 3 m/s, 236 at 5 m/s, 3 at 8 m/s |
| Drone3 | 34633 | 18.8 | 8 | 334 | 17 | 9 | 328 | 19 at 3 m/s, 236 at 5 m/s, 4 at 8 m/s |
| Drone4 | 35658 | 21.3 | 9 | 338 | 8 | 0 | 333 | 13 at 3 m/s, 248 at 5 m/s, 2 at 8 m/s |

## Teamwork

Of 1255 choices of a place, 51 (4 %) were of one a teammate was at or going to, 958 at a height it chose. Words: 1318 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 2.5 m (Drone3 and Drone4, at 8616 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 3871. Drones in the air are routed 10 m apart.

## What was said (1318 messages)

| At s | From | To | Text |
|---|---|---|---|
| 17 | Drone2 | team | Drone2 going to P05 |
| 19 | Drone1 | team | Drone1 going to P01 |
| 28 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 29 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 48 | Drone4 | team | Drone4 going to P07 |
| 59 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 68 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 69 | Drone1 | team | Drone1 going to P02 |
| 79 | Drone3 | team | Drone3 going to P01 at 28m |
| 99 | Drone1 | team | Drone1 going to P05 |
| 104 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 108 | Drone2 | team | Drone2 going to P10 |
| 124 | Drone4 | team | Drone4 going to P09 |
| 141 | Drone3 | team | Drone3 holding to avoid blocked route |
| 146 | Drone1 | team | Drone1 going to P07 |
| 154 | Drone2 | team | Drone2 holding to avoid collision |
| 161 | Drone3 | team | Drone3 going to P02 at 28m |
| 179 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 185 | Drone4 | team | Drone4 holding to avoid blocked route |
| 190 | Drone3 | team | Drone3 going to P05 at 28m |
| 194 | Drone2 | team | Drone2 going to P12 |
| 205 | Drone4 | team | Drone4 going to P13 |
| 209 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 217 | Drone2 | team | Drone2 going to P13 |
| 224 | Drone4 | team | Drone4 going to P09 |
| 229 | Drone1 | team | Drone1 going to P10 |
| 237 | Drone3 | team | Drone3 going to P07 at 38m |
| 242 | Drone4 | team | Drone4 going to P01 |
| 257 | Drone1 | team | Drone1 going to P02 |
| 259 | Drone2 | team | Drone2 going to P09 at 38m |
| 261 | Drone3 | team | Drone3 going to P05 at 28m |
| 279 | Drone2 | team | Drone2 going to P07 |
| 294 | Drone4 | team | Drone4 going to P10 |
| 295 | Drone3 | team | Drone3 holding to avoid blocked route to P07 |
| 305 | Drone1 | team | Drone1 going to P09 |
| 315 | Drone3 | team | Drone3 going to P01 at 28m |
| 331 | Drone2 | team | Drone2 going to P02 |
| 340 | Drone1 | team | Drone1 going to P12 at 28m |
| 345 | Drone4 | team | Drone4 going to P12 |
| 352 | Drone3 | team | Drone3 going to P05 at 28m |
| 367 | Drone4 | team | Drone4 going to P07 |
| 381 | Drone2 | team | Drone2 going to P01 |
| 386 | Drone1 | team | Drone1 going to P13 at 28m |
| 397 | Drone4 | team | Drone4 going to P02 |
| 401 | Drone3 | team | Drone3 holding to avoid blocked route to P02 |
| 409 | Drone2 | team | Drone2 going to P07 |
| 421 | Drone3 | team | Drone3 going to P09 at 38m |
| 428 | Drone1 | team | Drone1 going to P09 at 28m |
| 446 | Drone1 | team | Drone1 going to P10 at 28m |
| 449 | Drone4 | team | Drone4 going to P01 |
| 455 | Drone2 | team | Drone2 going to P05 |
| 477 | Drone2 | team | Drone2 going to P02 |
| 479 | Drone4 | team | Drone4 going to P02 |
| 481 | Drone1 | team | Drone1 going to P12 at 38m |
| 506 | Drone1 | team | Drone1 going to P13 at 38m |
| 509 | Drone4 | team | Drone4 going to P05 |
| 534 | Drone2 | team | Drone2 holding at P02 to avoid collision |
| 548 | Drone1 | team | Drone1 going to P01 at 28m |
| 554 | Drone3 | team | Drone3 going to P10 at 38m |
| 564 | Drone2 | team | Drone2 holding at P02 to avoid collision |
| 567 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 577 | Drone3 | team | Drone3 going to P12 at 38m |
| 584 | Drone2 | team | Drone2 going to P09 |
| 587 | Drone4 | team | Drone4 going to P07 |
| 599 | Drone3 | team | Drone3 going to P02 at 28m |
| 618 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 618 | Drone2 | team | Drone2 going to P10 |
| 620 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone1 |
| 638 | Drone1 | team | Drone1 going to P05 at 28m |
| 640 | Drone4 | team | Drone4 going to P05 |
| 653 | Drone2 | team | Drone2 going to P12 |
| 660 | Drone3 | team | Drone3 going to P07 at 28m |
| 673 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 676 | Drone2 | team | Drone2 going to P13 |
| 677 | Drone1 | team | Drone1 going to P07 at 38m |
| 693 | Drone4 | team | Drone4 going to P09 |
| 710 | Drone3 | team | Drone3 going to P05 at 28m |
| 711 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone3 |
| 718 | Drone2 | team | Drone2 going to P01 |
| 731 | Drone1 | team | Drone1 going to P10 at 28m |
| 732 | Drone3 | team | Drone3 going to P02 at 28m |
| 749 | Drone4 | team | Drone4 going to P07 |
| 761 | Drone1 | team | Drone1 going to P12 at 28m |
| 776 | Drone2 | team | Drone2 going to P05 |
| 789 | Drone3 | team | Drone3 holding to avoid blocked route to P05 |
| 793 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone2 |
| 809 | Drone3 | team | Drone3 going to P01 at 28m |
| 809 | Drone4 | team | Drone4 holding at P07 to avoid collision with teammates |
| 815 | Drone2 | team | Drone2 going to P09 |
| 823 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone3 |
| 829 | Drone4 | team | Drone4 going to P02 |
| 843 | Drone1 | team | Drone1 going to P07 at 28m |
| 847 | Drone3 | team | Drone3 holding to avoid blocked route to P02 |
| 867 | Drone3 | team | Drone3 going to P05 at 28m |
| 880 | Drone2 | team | Drone2 holding at P09 to avoid collision |
| 883 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone3 |
| 891 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone1 |
| 903 | Drone1 | team | Drone1 going to P01 at 28m |
| 910 | Drone2 | team | Drone2 holding at P09 to avoid collision |
| 916 | Drone3 | team | Drone3 holding to avoid blocked route to P01 |
| 921 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone3 |
| 936 | Drone3 | team | Drone3 going to P10 at 28m |
| 949 | Drone1 | team | Drone1 going to P05 at 28m |
| 950 | Drone2 | team | Drone2 going to P07 at 38m |
| 951 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone3 |
| 971 | Drone4 | team | Drone4 going to P09 at 28m |
| 972 | Drone3 | team | Drone3 going to P12 at 28m |
| 987 | Drone1 | team | Drone1 going to P02 at 28m |
| 990 | Drone3 | team | Drone3 going to P01 at 28m |
| 1001 | Drone2 | team | Drone2 going to P10 at 38m |
| 1007 | Drone4 | team | Drone4 going to P13 at 28m |
| 1025 | Drone4 | team | Drone4 going to P05 at 28m |
| 1029 | Drone2 | team | Drone2 going to P12 at 38m |
| 1034 | Drone1 | team | Drone1 going to P09 at 28m |
| 1050 | Drone3 | team | Drone3 going to P02 at 28m |
| 1052 | Drone2 | team | Drone2 going to P02 at 38m |
| 1069 | Drone1 | team | Drone1 going to P01 at 28m |
| 1082 | Drone4 | team | Drone4 going to P07 at 28m |
| 1088 | Drone3 | team | Drone3 holding to avoid blocked route to P07 |
| 1108 | Drone3 | team | Drone3 going to P09 at 28m |
| 1110 | Drone2 | team | Drone2 going to P09 at 38m |
| 1114 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 1120 | Drone1 | team | Drone1 going to P10 at 28m |
| 1134 | Drone4 | team | Drone4 going to P10 at 38m |
| 1143 | Drone3 | team | Drone3 going to P13 at 28m |
| 1144 | Drone2 | team | Drone2 going to P01 at 38m |
| 1161 | Drone3 | team | Drone3 going to P02 at 28m |
| 1164 | Drone4 | team | Drone4 going to P07 at 38m |
| 1170 | Drone1 | team | Drone1 going to P12 at 28m |
| 1192 | Drone4 | team | Drone4 going to P05 at 28m |
| 1196 | Drone2 | team | Drone2 going to P05 at 38m |
| 1202 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone4 |
| 1203 | Drone3 | team | Drone3 going to P07 at 28m |
| 1216 | Drone4 | team | Drone4 going to P09 at 38m |
| 1222 | Drone1 | team | Drone1 going to P09 at 28m |
| 1233 | Drone2 | team | Drone2 going to P01 at 38m |
| 1253 | Drone3 | team | Drone3 going to P10 at 28m |
| 1268 | Drone1 | team | Drone1 going to P02 at 28m |
| 1273 | Drone4 | team | Drone4 going to P07 at 38m |
| 1281 | Drone2 | team | Drone2 holding at P01 to avoid collision |
| 1281 | Drone3 | team | Drone3 going to P07 at 28m |
| 1309 | Drone3 | team | Drone3 going to P10 at 28m |
| 1311 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 1312 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone3 |
| 1322 | Drone4 | team | Drone4 going to P12 at 38m |
| 1331 | Drone2 | team | Drone2 going to P05 at 38m |
| 1332 | Drone1 | team | Drone1 going to P13 at 28m |
| 1337 | Drone3 | team | Drone3 going to P07 at 28m |
| 1352 | Drone4 | team | Drone4 going to P09 at 38m |
| 1365 | Drone3 | team | Drone3 going to P01 at 28m |
| 1368 | Drone2 | team | Drone2 going to P01 at 38m |
| 1384 | Drone1 | team | Drone1 holding at P13 to avoid collision with other drones |
| 1398 | Drone4 | team | Drone4 going to P02 at 38m |
| 1410 | Drone3 | team | Drone3 going to P05 at 28m |
| 1414 | Drone1 | team | Drone1 holding at P13 to avoid collision with other drones |
| 1416 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone4 |
| 1432 | Drone4 | team | Drone4 going to P07 at 38m |
| 1444 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone4 |
| 1446 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone4 |
| 1449 | Drone3 | team | Drone3 going to P02 at 28m |
| 1464 | Drone1 | team | Drone1 going to P05 at 28m |
| 1466 | Drone2 | team | Drone2 going to P05 at 38m |
| 1482 | Drone4 | team | Drone4 going to P10 at 38m |
| 1496 | Drone3 | team | Drone3 going to P09 at 28m |
| 1503 | Drone2 | team | Drone2 going to P07 at 38m |
| 1510 | Drone4 | team | Drone4 going to P12 at 28m |
| 1525 | Drone2 | team | Drone2 going to P10 at 38m |
| 1530 | Drone3 | team | Drone3 going to P13 at 38m |
| 1531 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 1535 | Drone4 | team | Drone4 going to P01 at 38m |
| 1550 | Drone3 | team | Drone3 going to P02 at 28m |
| 1563 | Drone2 | team | Drone2 holding at P10 to avoid collision |
| 1571 | Drone1 | team | Drone1 going to P07 at 28m |
| 1583 | Drone2 | team | Drone2 going to P12 at 38m |
| 1594 | Drone3 | team | Drone3 going to P05 at 28m |
| 1603 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 1606 | Drone2 | team | Drone2 going to P09 at 38m |
| 1606 | Drone4 | team | Drone4 holding at P01 to avoid collision |
| 1623 | Drone1 | team | Drone1 going to P10 at 28m |
| 1626 | Drone4 | team | Drone4 going to P02 at 38m |
| 1641 | Drone3 | team | Drone3 going to P07 at 28m |
| 1651 | Drone1 | team | Drone1 going to P12 at 28m |
| 1651 | Drone2 | team | Drone2 going to P13 at 38m |
| 1655 | Drone4 | team | Drone4 going to P05 at 28m |
| 1669 | Drone2 | team | Drone2 going to P09 at 38m |
| 1673 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone4 |
| 1674 | Drone1 | team | Drone1 going to P10 at 28m |
| 1687 | Drone2 | team | Drone2 going to P01 at 38m |
| 1693 | Drone3 | team | Drone3 going to P10 at 38m |
| 1704 | Drone4 | team | Drone4 going to P07 at 28m |
| 1706 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone3 and Drone4 |
| 1726 | Drone4 | team | Drone4 going to P02 at 28m |
| 1726 | Drone1 | team | Drone1 going to P12 at 28m |
| 1739 | Drone2 | team | Drone2 going to P05 at 38m |
| 1746 | Drone3 | team | Drone3 holding at P10 to avoid collision with teammates |
| 1749 | Drone1 | team | Drone1 going to P07 at 28m |
| 1766 | Drone3 | team | Drone3 going to P09 at 28m |
| 1776 | Drone2 | team | Drone2 going to P09 at 38m |
| 1779 | Drone1 | team | Drone1 going to P01 at 28m |
| 1786 | Drone4 | team | Drone4 holding at P02 to avoid collision |
... and 1118 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 16250 s in all, across 4 vehicles.

The model was asked 1625 times: 17804.3 s in all, median 11.77 s, longest 65.98 s; 11351658 tokens, the largest single choice 15537. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14479 s of the mock's clock.

**Mission: NOT MET** — Drone3's battery fell to 18.8 %, under its 20 % reserve.
