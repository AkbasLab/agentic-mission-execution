# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-23T01:27:36, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **0**: the agents began Drone3 at 1.29 s, Drone2 at 2.22 s, Drone1 at 2.66 s, Drone4 at 4.22 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 122 | 31 | 34 | 32 | 25 | 550 |
| P02 | 113 | 28 | 25 | 31 | 29 | 491 |
| P05 | 107 | 29 | 29 | 21 | 28 | 435 |
| P07 | 126 | 33 | 28 | 30 | 35 | 470 |
| P09 | 116 | 24 | 29 | 36 | 27 | 634 |
| P10 | 118 | 27 | 29 | 29 | 33 | 431 |
| P12 | 74 | 14 | 23 | 19 | 18 | 675 |
| P13 | 77 | 16 | 19 | 26 | 16 | 751 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 27307 | 19.8 | 7 | 345 | 6 | 0 | 340 | 207 at 5 m/s, 1 at 8 m/s |
| Drone2 | 28598 | 19.6 | 7 | 352 | 9 | 0 | 350 | 225 at 5 m/s |
| Drone3 | 28950 | 19.9 | 7 | 349 | 7 | 0 | 347 | 228 at 5 m/s, 2 at 8 m/s |
| Drone4 | 26471 | 19.7 | 7 | 345 | 6 | 0 | 342 | 215 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 74 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 5888. Drones in the air are routed 10 m apart.

## What was said (1379 messages)

| At s | From | To | Text |
|---|---|---|---|
| 17 | Drone3 | team | Drone3 going to P01 |
| 30 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 50 | Drone4 | team | Drone4 going to P05 |
| 54 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 58 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 74 | Drone1 | team | Drone1 going to P02 |
| 77 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 88 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 89 | Drone4 | team | Drone4 going to P07 |
| 102 | Drone4 | team | Drone4 going to P10 |
| 108 | Drone2 | team | Drone2 going to P05 |
| 127 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 130 | Drone4 | team | Drone4 going to P12 |
| 143 | Drone4 | team | Drone4 going to P07 |
| 153 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 158 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 167 | Drone3 | team | Drone3 going to P09 |
| 183 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 183 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 188 | Drone2 | team | Drone2 going to P10 |
| 203 | Drone1 | team | Drone1 going to P01 |
| 213 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 221 | Drone3 | team | Drone3 going to P13 |
| 231 | Drone3 | team | Drone3 going to P09 |
| 236 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 243 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 243 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 250 | Drone3 | team | Drone3 going to P13 |
| 263 | Drone1 | team | Drone1 going to P05 |
| 273 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 276 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 280 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 293 | Drone4 | team | Drone4 going to P02 |
| 306 | Drone2 | team | Drone2 going to P07 |
| 313 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 320 | Drone3 | team | Drone3 going to P09 |
| 330 | Drone3 | team | Drone3 going to P13 |
| 334 | Drone2 | team | Drone2 going to P10 |
| 343 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 345 | Drone4 | team | Drone4 going to P01 |
| 348 | Drone3 | team | Drone3 going to P07 |
| 362 | Drone2 | team | Drone2 going to P12 |
| 385 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 393 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 394 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 399 | Drone3 | team | Drone3 going to P10 |
| 413 | Drone1 | team | Drone1 going to P07 |
| 425 | Drone4 | team | Drone4 going to P09 |
| 434 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 437 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 446 | Drone1 | team | Drone1 holding to avoid Drone3 at P10 |
| 464 | Drone2 | team | Drone2 going to P13 |
| 476 | Drone1 | team | Drone1 holding to avoid Drone3 at P10 |
| 477 | Drone3 | team | Drone3 going to P12 |
| 489 | Drone4 | team | Drone4 holding to avoid Drone2 at P13 |
| 500 | Drone3 | team | Drone3 going to P01 |
| 506 | Drone1 | team | Drone1 holding to avoid Drone3 at P12 |
| 516 | Drone2 | team | Drone2 holding to avoid Drone3 at P01 |
| 536 | Drone1 | team | Drone1 going to P10 |
| 539 | Drone4 | team | Drone4 holding to avoid Drone1 at P07 |
| 546 | Drone2 | team | Drone2 going to P02 |
| 560 | Drone3 | team | Drone3 going to P05 |
| 564 | Drone1 | team | Drone1 going to P12 |
| 577 | Drone1 | team | Drone1 going to P07 |
| 579 | Drone4 | team | Drone4 going to P13 |
| 589 | Drone2 | team | Drone2 going to P09 |
| 607 | Drone1 | team | Drone1 going to P01 |
| 609 | Drone4 | team | Drone4 holding to avoid Drone3 at P05 |
| 610 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P07 |
| 630 | Drone3 | team | Drone3 going to P02 |
| 634 | Drone2 | team | Drone2 holding to avoid Drone3 at P05 |
| 652 | Drone1 | team | Drone1 going to P05 |
| 659 | Drone4 | team | Drone4 holding to avoid Drone1 at P01 |
| 664 | Drone2 | team | Drone2 going to P07 |
| 678 | Drone3 | team | Drone3 going to P09 |
| 699 | Drone4 | team | Drone4 going to P10 |
| 702 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 714 | Drone2 | team | Drone2 going to P01 |
| 723 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P10 |
| 732 | Drone1 | team | Drone1 going to P02 |
| 733 | Drone4 | team | Drone4 going to P07 |
| 749 | Drone2 | team | Drone2 going to P05 |
| 763 | Drone3 | team | Drone3 going to P10 |
| 771 | Drone4 | team | Drone4 holding to avoid Drone3 at P09 |
| 780 | Drone1 | team | Drone1 going to P09 |
| 789 | Drone2 | team | Drone2 going to P01 |
| 808 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P01 |
| 811 | Drone4 | team | Drone4 going to P02 |
| 815 | Drone1 | team | Drone1 going to P13 |
| 829 | Drone2 | team | Drone2 going to P05 |
| 835 | Drone1 | team | Drone1 going to P12 |
| 848 | Drone3 | team | Drone3 going to P07 |
| 863 | Drone4 | team | Drone4 going to P09 |
| 869 | Drone2 | team | Drone2 going to P01 |
| 877 | Drone1 | team | Drone1 going to P10 |
| 886 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P01 |
| 898 | Drone4 | team | Drone4 going to P13 |
| 899 | Drone1 | team | Drone1 going to P02 |
| 909 | Drone2 | team | Drone2 going to P05 |
| 916 | Drone4 | team | Drone4 going to P09 |
| 926 | Drone3 | team | Drone3 going to P10 |
| 936 | Drone4 | team | Drone4 going to P13 |
| 946 | Drone4 | team | Drone4 going to P09 |
| 947 | Drone1 | team | Drone1 going to P07 |
| 959 | Drone2 | team | Drone2 holding to avoid Drone3 at P07 |
| 964 | Drone3 | team | Drone3 holding to avoid collision with another drone at P07 |
| 965 | Drone4 | team | Drone4 going to P01 |
| 989 | Drone2 | team | Drone2 going to P02 |
| 1004 | Drone3 | team | Drone3 going to P12 |
| 1008 | Drone1 | team | Drone1 holding to avoid Drone3 at P10 |
| 1017 | Drone4 | team | Drone4 going to P05 |
| 1028 | Drone1 | team | Drone1 going to P10 |
| 1036 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P07 |
| 1037 | Drone2 | team | Drone2 going to P09 |
| 1057 | Drone4 | team | Drone4 going to P07 |
| 1066 | Drone1 | team | Drone1 holding to avoid Drone4 at P05 |
| 1076 | Drone3 | team | Drone3 going to P13 |
| 1080 | Drone4 | team | Drone4 going to P01 |
| 1082 | Drone2 | team | Drone2 holding to avoid Drone3 at P12 |
| 1096 | Drone1 | team | Drone1 going to P07 |
| 1108 | Drone3 | team | Drone3 going to P02 |
| 1112 | Drone2 | team | Drone2 going to P10 |
| 1125 | Drone4 | team | Drone4 going to P05 |
| 1134 | Drone1 | team | Drone1 holding to avoid Drone4 at P01 |
| 1147 | Drone2 | team | Drone2 going to P12 |
| 1151 | Drone3 | team | Drone3 going to P01 |
| 1165 | Drone4 | team | Drone4 going to P02 |
| 1174 | Drone1 | team | Drone1 holding to avoid Drone2 at P12 |
| 1179 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 1181 | Drone3 | team | Drone3 going to P05 |
| 1203 | Drone4 | team | Drone4 going to P09 |
| 1214 | Drone1 | team | Drone1 holding to avoid Drone4 at P09 |
| 1219 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 1221 | Drone3 | team | Drone3 going to P01 |
| 1238 | Drone4 | team | Drone4 going to P13 |
| 1248 | Drone4 | team | Drone4 going to P02 |
| 1254 | Drone1 | team | Drone1 holding to avoid Drone2 at P12 |
| 1259 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 1261 | Drone3 | team | Drone3 going to P10 |
| 1280 | Drone4 | team | Drone4 going to P01 |
| 1294 | Drone1 | team | Drone1 holding to avoid Drone2 at P12 |
| 1299 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 1310 | Drone4 | team | Drone4 going to P05 |
| 1311 | Drone3 | team | Drone3 going to P02 |
| 1324 | Drone1 | team | Drone1 going to P10 |
| 1339 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 1360 | Drone4 | team | Drone4 holding to avoid Drone3 at P02 |
| 1362 | Drone1 | team | Drone1 holding to avoid Drone3 at P02 |
| 1369 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P12 |
| 1379 | Drone2 | team | Drone2 holding to avoid Drone3 at P02 |
| 1392 | Drone1 | team | Drone1 going to P07 |
| 1409 | Drone2 | team | Drone2 going to P10 |
| 1410 | Drone4 | team | Drone4 holding to avoid Drone1 at P07 |
| 1419 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P05 |
| 1420 | Drone1 | team | Drone1 going to P09 |
| 1432 | Drone2 | team | Drone2 going to P07 |
| 1450 | Drone2 | team | Drone2 going to P01 |
| 1459 | Drone3 | team | Drone3 going to P12 |
| 1460 | Drone4 | team | Drone4 holding to avoid Drone2 at P01 |
| 1471 | Drone1 | team | Drone1 going to P13 |
| 1481 | Drone1 | team | Drone1 going to P02 |
| 1495 | Drone2 | team | Drone2 going to P09 |
| 1500 | Drone4 | team | Drone4 going to P07 |
| 1523 | Drone1 | team | Drone1 going to P01 |
| 1523 | Drone4 | team | Drone4 going to P10 |
| 1528 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P02 |
| 1549 | Drone2 | team | Drone2 going to P13 |
| 1551 | Drone4 | team | Drone4 going to P02 |
| 1563 | Drone1 | team | Drone1 holding to avoid Drone4 at P02 |
| 1568 | Drone2 | team | Drone2 going to P05 |
| 1568 | Drone3 | team | Drone3 going to P07 |
| 1588 | Drone3 | team | Drone3 going to P10 |
| 1593 | Drone1 | team | Drone1 going to P09 |
| 1609 | Drone4 | team | Drone4 holding to avoid Drone1 at P09 |
| 1616 | Drone3 | team | Drone3 going to P12 |
| 1626 | Drone2 | team | Drone2 going to P07 |
| 1638 | Drone3 | team | Drone3 going to P13 |
| 1649 | Drone4 | team | Drone4 going to P01 |
| 1657 | Drone1 | team | Drone1 going to P10 instead of P13 due to proximity to Drone3 |
| 1659 | Drone2 | team | Drone2 holding to avoid Drone4 at P02 |
| 1670 | Drone3 | team | Drone3 going to P09 |
| 1679 | Drone4 | team | Drone4 going to P02 |
| 1699 | Drone2 | team | Drone2 holding to avoid Drone4 at P02 |
| 1700 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P02 |
| 1702 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 1709 | Drone4 | team | Drone4 going to P05 |
| 1720 | Drone3 | team | Drone3 going to P01 |
| 1739 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 1742 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 1757 | Drone4 | team | Drone4 going to P02 |
| 1772 | Drone1 | team | Drone1 going to P12 |
| 1772 | Drone3 | team | Drone3 going to P05 |
| 1779 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 1805 | Drone1 | team | Drone1 holding to avoid Drone4 at P02 |
| 1814 | Drone4 | team | Drone4 holding to avoid Drone3 at P05 |
| 1819 | Drone2 | team | Drone2 holding to avoid Drone4 at P02 |
| 1822 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P07 |
| 1835 | Drone1 | team | Drone1 going to P13 |
| 1852 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P07 |
| 1859 | Drone2 | team | Drone2 holding to avoid Drone3 at P05 |
... and 1179 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the server answered one ask at a time. The drones waited 17310 s in all, across 4 drones.

Asked ahead within 20 s of arriving (`--ahead-s`): 841 times; the answer used on arriving 132 times, set aside 709 (news came before it arrived: 636; the answer cannot be used on arriving: 56; something else happened: 7; news came while the answer was awaited: 6; it did not arrive at P01: 2; it did not arrive at P07: 2).

The model was asked 2565 times: 68125.4 s in all, median 26.11 s, longest 125.09 s; 15546430 tokens, the largest single choice 12552. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14538 s of the mock's clock.

**Mission: NOT MET** — Drone1's battery fell to 19.8 %, under its 20 % reserve; Drone2's battery fell to 19.6 %, under its 20 % reserve; Drone3's battery fell to 19.9 %, under its 20 % reserve; Drone4's battery fell to 19.7 %, under its 20 % reserve.
