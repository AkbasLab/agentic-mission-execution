# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-26T14:32:06, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:12781, Drone2 at http://127.0.0.1:12791, Drone3 at http://127.0.0.1:12821, Drone4 at http://127.0.0.1:12841.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **0**: the agents began Drone3 at 1.29 s, Drone2 at 2.22 s, Drone1 at 2.66 s, Drone4 at 4.22 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 145 | 35 | 46 | 37 | 27 | 386 |
| P02 | 154 | 33 | 48 | 39 | 34 | 418 |
| P05 | 126 | 30 | 38 | 29 | 29 | 442 |
| P07 | 132 | 27 | 35 | 32 | 38 | 525 |
| P09 | 102 | 30 | 20 | 26 | 26 | 600 |
| P10 | 96 | 28 | 18 | 21 | 29 | 486 |
| P12 | 71 | 20 | 14 | 20 | 17 | 730 |
| P13 | 60 | 16 | 12 | 14 | 18 | 722 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 31076 | 21.4 | 7 | 330 | 6 | 0 | 328 | 228 at 5 m/s |
| Drone2 | 34232 | 21.1 | 7 | 324 | 7 | 0 | 318 | 3 at 3 m/s, 235 at 5 m/s |
| Drone3 | 31934 | 21.4 | 8 | 327 | 6 | 0 | 320 | 3 at 3 m/s, 225 at 5 m/s, 2 at 8 m/s |
| Drone4 | 30659 | 21.3 | 7 | 330 | 6 | 0 | 322 | 1 at 3 m/s, 224 at 5 m/s, 1 at 8 m/s |

## Teamwork

Of 1235 choices of a place, 28 (2 %) were of one a teammate was at or going to, 609 at a height it chose. Words: 1288 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 3.8 m (Drone2 and Drone3, at 14408 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 4558. Drones in the air are routed 10 m apart.

## What was said (1288 messages)

| At s | From | To | Text |
|---|---|---|---|
| 17 | Drone3 | team | Drone3 going to P01 |
| 18 | Drone2 | team | Drone2 going to P05 at 28m |
| 29 | Drone1 | team | Drone1 holding to avoid collision |
| 30 | Drone4 | team | Drone4 holding to avoid collision |
| 49 | Drone1 | team | Drone1 going to P02 |
| 59 | Drone2 | team | Drone2 going to P07 at 28m |
| 60 | Drone4 | team | Drone4 holding to avoid collision |
| 77 | Drone3 | team | Drone3 holding to avoid collision |
| 80 | Drone4 | team | Drone4 going to P09 |
| 97 | Drone3 | team | Drone3 going to P05 |
| 118 | Drone1 | team | Drone1 going to P10 |
| 121 | Drone2 | team | Drone2 holding to avoid collision |
| 141 | Drone2 | team | Drone2 going to P12 at 28m |
| 147 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 162 | Drone4 | team | Drone4 going to P13 |
| 165 | Drone1 | team | Drone1 going to P07 |
| 171 | Drone2 | team | Drone2 going to P13 at 28m |
| 180 | Drone4 | team | Drone4 going to P01 |
| 193 | Drone1 | team | Drone1 going to P09 |
| 197 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 213 | Drone2 | team | Drone2 going to P02 at 28m |
| 217 | Drone3 | team | Drone3 going to P02 |
| 241 | Drone4 | team | Drone4 going to P07 |
| 244 | Drone1 | team | Drone1 going to P10 |
| 255 | Drone2 | team | Drone2 going to P01 at 28m |
| 265 | Drone3 | team | Drone3 going to P09 |
| 284 | Drone2 | team | Drone2 going to P05 at 28m |
| 286 | Drone4 | team | Drone4 going to P02 |
| 289 | Drone1 | team | Drone1 holding to avoid collision |
| 300 | Drone3 | team | Drone3 going to P13 |
| 309 | Drone1 | team | Drone1 going to P07 |
| 328 | Drone3 | team | Drone3 holding to avoid collision |
| 332 | Drone2 | team | Drone2 holding to avoid collision |
| 337 | Drone1 | team | Drone1 going to P01 |
| 338 | Drone4 | team | Drone4 going to P10 |
| 348 | Drone3 | team | Drone3 going to P12 |
| 352 | Drone2 | team | Drone2 going to P07 at 28m |
| 383 | Drone1 | team | Drone1 going to P09 |
| 384 | Drone2 | team | Drone2 holding to avoid collision |
| 395 | Drone4 | team | Drone4 holding to avoid collision |
| 400 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 404 | Drone2 | team | Drone2 going to P01 at 28m |
| 415 | Drone4 | team | Drone4 going to P02 |
| 437 | Drone1 | team | Drone1 going to P05 |
| 450 | Drone3 | team | Drone3 holding to avoid collision |
| 460 | Drone2 | team | Drone2 holding to avoid collision |
| 463 | Drone4 | team | Drone4 going to P09 |
| 480 | Drone2 | team | Drone2 going to P02 at 28m |
| 498 | Drone4 | team | Drone4 going to P07 |
| 500 | Drone3 | team | Drone3 holding to avoid collision |
| 503 | Drone1 | team | Drone1 holding to avoid collision |
| 508 | Drone2 | team | Drone2 going to P07 at 38m |
| 520 | Drone3 | team | Drone3 going to P10 |
| 533 | Drone1 | team | Drone1 holding to avoid collision |
| 548 | Drone4 | team | Drone4 going to P01 |
| 553 | Drone1 | team | Drone1 going to P12 at 28m |
| 553 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 560 | Drone2 | team | Drone2 going to P02 at 28m |
| 573 | Drone3 | team | Drone3 going to P07 |
| 594 | Drone4 | team | Drone4 going to P05 |
| 609 | Drone1 | team | Drone1 holding to avoid collision |
| 611 | Drone3 | team | Drone3 holding to avoid collision |
| 612 | Drone2 | team | Drone2 going to P09 at 28m |
| 629 | Drone1 | team | Drone1 going to P10 |
| 634 | Drone4 | team | Drone4 going to P01 |
| 647 | Drone2 | team | Drone2 going to P13 at 28m |
| 651 | Drone1 | team | Drone1 going to P02 |
| 661 | Drone3 | team | Drone3 holding to avoid collision |
| 665 | Drone2 | team | Drone2 going to P10 at 28m |
| 674 | Drone4 | team | Drone4 going to P05 |
| 698 | Drone2 | team | Drone2 going to P12 at 28m |
| 699 | Drone1 | team | Drone1 going to P01 |
| 711 | Drone3 | team | Drone3 holding to avoid collision |
| 721 | Drone2 | team | Drone2 going to P10 at 28m |
| 724 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P07 |
| 729 | Drone1 | team | Drone1 going to P09 |
| 743 | Drone2 | team | Drone2 going to P12 at 28m |
| 744 | Drone4 | team | Drone4 going to P01 |
| 761 | Drone3 | team | Drone3 holding to avoid collision |
| 766 | Drone2 | team | Drone2 going to P13 at 28m |
| 783 | Drone1 | team | Drone1 going to P02 |
| 794 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P02 |
| 801 | Drone3 | team | Drone3 going to P05 |
| 808 | Drone2 | team | Drone2 going to P09 at 28m |
| 814 | Drone4 | team | Drone4 going to P07 |
| 826 | Drone2 | team | Drone2 going to P01 at 28m |
| 828 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P07 |
| 834 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 848 | Drone1 | team | Drone1 going to P09 |
| 859 | Drone4 | team | Drone4 going to P10 |
| 864 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 877 | Drone2 | team | Drone2 going to P02 at 28m |
| 887 | Drone4 | team | Drone4 going to P07 |
| 893 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 904 | Drone3 | team | Drone3 going to P01 |
| 915 | Drone4 | team | Drone4 going to P05 |
| 916 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 923 | Drone1 | team | Drone1 holding to avoid collision with other drones |
| 943 | Drone1 | team | Drone1 going to P07 |
| 948 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P09 |
| 954 | Drone3 | team | Drone3 holding to avoid collision |
| 956 | Drone2 | team | Drone2 going to P09 at 38m |
| 968 | Drone4 | team | Drone4 going to P10 |
| 992 | Drone2 | team | Drone2 going to P02 at 28m |
| 994 | Drone3 | team | Drone3 going to P02 |
| 1003 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P01 |
| 1006 | Drone4 | team | Drone4 going to P12 |
| 1029 | Drone2 | team | Drone2 going to P05 at 28m |
| 1033 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 1034 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P02 |
| 1038 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P07 |
| 1054 | Drone3 | team | Drone3 going to P01 |
| 1068 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P07 |
| 1073 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P01 |
| 1076 | Drone2 | team | Drone2 going to P02 at 28m |
| 1084 | Drone3 | team | Drone3 going to P02 |
| 1088 | Drone4 | team | Drone4 going to P13 |
| 1093 | Drone1 | team | Drone1 going to P05 |
| 1116 | Drone1 | team | Drone1 going to P07 |
| 1123 | Drone2 | team | Drone2 going to P07 at 38m |
| 1124 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P05 |
| 1130 | Drone4 | team | Drone4 going to P09 |
| 1149 | Drone4 | team | Drone4 going to P01 |
| 1149 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P09 |
| 1164 | Drone3 | team | Drone3 going to P05 |
| 1175 | Drone2 | team | Drone2 going to P09 at 38m |
| 1179 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P05 |
| 1199 | Drone1 | team | Drone1 going to P10 |
| 1201 | Drone4 | team | Drone4 going to P02 |
| 1211 | Drone3 | team | Drone3 going to P07 |
| 1224 | Drone2 | team | Drone2 going to P01 at 28m |
| 1227 | Drone1 | team | Drone1 going to P12 |
| 1231 | Drone4 | team | Drone4 going to P05 at 28m |
| 1234 | Drone3 | team | Drone3 going to P09 |
| 1250 | Drone1 | team | Drone1 going to P13 |
| 1278 | Drone2 | team | Drone2 going to P02 at 28m |
| 1290 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P09 |
| 1295 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P05 |
| 1302 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P09 |
| 1306 | Drone2 | team | Drone2 going to P01 at 28m |
| 1310 | Drone4 | team | Drone4 going to P07 |
| 1322 | Drone1 | team | Drone1 going to P02 |
| 1335 | Drone2 | team | Drone2 going to P05 at 28m |
| 1335 | Drone3 | team | Drone3 going to P10 |
| 1342 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P01 |
| 1364 | Drone1 | team | Drone1 going to P01 |
| 1370 | Drone3 | team | Drone3 going to P12 |
| 1372 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P02 |
| 1373 | Drone2 | team | Drone2 going to P01 at 28m |
| 1392 | Drone4 | team | Drone4 going to P02 |
| 1393 | Drone3 | team | Drone3 going to P13 at 28m |
| 1404 | Drone1 | team | Drone1 holding to avoid collision |
| 1411 | Drone2 | team | Drone2 going to P05 at 28m |
| 1424 | Drone1 | team | Drone1 going to P07 |
| 1437 | Drone3 | team | Drone3 going to P09 at 28m |
| 1454 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P09 |
| 1455 | Drone3 | team | Drone3 going to P01 at 28m |
| 1459 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 1474 | Drone4 | team | Drone4 going to P10 |
| 1480 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P02 |
| 1499 | Drone2 | team | Drone2 going to P02 at 28m |
| 1506 | Drone3 | team | Drone3 going to P02 |
| 1510 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P10 |
| 1530 | Drone1 | team | Drone1 going to P05 |
| 1531 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P07 |
| 1545 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P02 |
| 1546 | Drone2 | team | Drone2 going to P07 at 28m |
| 1561 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P07 |
| 1563 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P07 |
| 1585 | Drone3 | team | Drone3 going to P01 |
| 1591 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P05 |
| 1593 | Drone1 | team | Drone1 holding to avoid collision |
| 1596 | Drone2 | team | Drone2 going to P09 at 28m |
| 1613 | Drone1 | team | Drone1 going to P02 |
| 1621 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P05 |
| 1625 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P02 |
| 1641 | Drone4 | team | Drone4 going to P07 |
| 1646 | Drone2 | team | Drone2 going to P05 at 28m |
| 1660 | Drone1 | team | Drone1 going to P09 at 28m |
| 1669 | Drone4 | team | Drone4 going to P10 |
| 1675 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P07 |
| 1697 | Drone1 | team | Drone1 going to P13 at 28m |
| 1697 | Drone4 | team | Drone4 going to P12 |
| 1702 | Drone2 | team | Drone2 going to P02 at 28m |
| 1715 | Drone1 | team | Drone1 going to P05 |
| 1719 | Drone4 | team | Drone4 going to P10 |
| 1725 | Drone3 | team | Drone3 holding to avoid collision with other drones |
| 1742 | Drone4 | team | Drone4 going to P07 |
| 1759 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P07 |
| 1765 | Drone3 | team | Drone3 going to P09 at 28m |
| 1773 | Drone1 | team | Drone1 going to P10 |
| 1780 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P09 |
| 1799 | Drone2 | team | Drone2 going to P01 at 28m |
| 1800 | Drone4 | team | Drone4 going to P05 |
| 1809 | Drone2 | team | Drone2 returning home to charge due to low battery |
| 1810 | Drone1 | team | Drone1 going to P07 at 28m |
| 1819 | Drone3 | team | Drone3 going to P01 at 28m |
| 1823 | Drone4 | team | Drone4 going to P01 |
| 1838 | Drone1 | team | Drone1 going to P02 |
| 1863 | Drone4 | team | Drone4 going to P05 |
... and 1088 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 16560 s in all, across 4 vehicles.

The model was asked 1656 times: 17765.0 s in all, median 11.69 s, longest 70.15 s; 11547360 tokens, the largest single choice 15258. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14520 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
