# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-23T01:27:38, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11741, Drone2 at http://127.0.0.1:11741, Drone3 at http://127.0.0.1:11751, Drone4 at http://127.0.0.1:11751.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **0**: the agents began Drone3 at 1.29 s, Drone2 at 2.22 s, Drone1 at 2.66 s, Drone4 at 4.22 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 118 | 29 | 30 | 31 | 28 | 364 |
| P02 | 114 | 32 | 27 | 28 | 27 | 406 |
| P05 | 105 | 28 | 23 | 29 | 25 | 356 |
| P07 | 124 | 32 | 28 | 31 | 33 | 432 |
| P09 | 123 | 35 | 31 | 25 | 32 | 561 |
| P10 | 107 | 30 | 28 | 23 | 26 | 574 |
| P12 | 80 | 23 | 21 | 21 | 15 | 564 |
| P13 | 83 | 25 | 21 | 19 | 18 | 579 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 30851 | 19.1 | 7 | 353 | 6 | 0 | 346 | 230 at 5 m/s, 2 at 8 m/s |
| Drone2 | 25773 | 19.8 | 7 | 353 | 6 | 0 | 351 | 217 at 5 m/s |
| Drone3 | 26819 | 18.2 | 7 | 337 | 12 | 5 | 331 | 211 at 5 m/s, 1 at 8 m/s |
| Drone4 | 28264 | 19.8 | 7 | 344 | 8 | 0 | 341 | 211 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 14378 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 5626. Drones in the air are routed 10 m apart.

## What was said (1369 messages)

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
| 102 | Drone4 | team | Drone4 going to P10 |
| 108 | Drone2 | team | Drone2 going to P05 |
| 127 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 130 | Drone4 | team | Drone4 going to P12 |
| 143 | Drone1 | team | Drone1 going to P07 |
| 153 | Drone4 | team | Drone4 going to P13 |
| 158 | Drone2 | team | Drone2 holding to avoid other drones |
| 167 | Drone3 | team | Drone3 going to P02 |
| 185 | Drone4 | team | Drone4 going to P09 |
| 188 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 194 | Drone1 | team | Drone1 going to P10 |
| 207 | Drone3 | team | Drone3 holding to avoid collision with another drone |
| 208 | Drone2 | team | Drone2 going to P07 |
| 213 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 222 | Drone1 | team | Drone1 going to P12 |
| 233 | Drone4 | team | Drone4 going to P01 |
| 241 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 244 | Drone1 | team | Drone1 going to P13 |
| 247 | Drone3 | team | Drone3 going to P05 |
| 261 | Drone2 | team | Drone2 going to P10 |
| 275 | Drone4 | team | Drone4 going to P02 |
| 295 | Drone3 | team | Drone3 going to P07 |
| 296 | Drone1 | team | Drone1 holding to avoid Drone2 at P10 |
| 299 | Drone2 | team | Drone2 holding to avoid Drone1 at P13 |
| 315 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 318 | Drone3 | team | Drone3 going to P09 |
| 326 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 329 | Drone2 | team | Drone2 holding to avoid Drone1 at P13 |
| 335 | Drone4 | team | Drone4 going to P07 |
| 356 | Drone1 | team | Drone1 holding to avoid Drone3 at P09 |
| 359 | Drone2 | team | Drone2 holding to avoid Drone1 at P13 |
| 379 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P10 |
| 379 | Drone2 | team | Drone2 going to P12 |
| 386 | Drone4 | team | Drone4 going to P01 |
| 386 | Drone1 | team | Drone1 holding to avoid Drone2 at P10 |
| 402 | Drone2 | team | Drone2 going to P10 |
| 406 | Drone1 | team | Drone1 going to P05 |
| 419 | Drone3 | team | Drone3 going to P13 |
| 431 | Drone4 | team | Drone4 going to P02 |
| 434 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 439 | Drone3 | team | Drone3 going to P09 |
| 449 | Drone3 | team | Drone3 going to P13 |
| 461 | Drone4 | team | Drone4 going to P07 |
| 464 | Drone2 | team | Drone2 holding to avoid Drone4 at P02 |
| 474 | Drone1 | team | Drone1 holding to avoid Drone4 at P07 |
| 479 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P07 |
| 494 | Drone1 | team | Drone1 going to P01 |
| 514 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 519 | Drone3 | team | Drone3 going to P02 |
| 522 | Drone4 | team | Drone4 holding to avoid Drone3 at P13 |
| 542 | Drone4 | team | Drone4 going to P05 |
| 544 | Drone1 | team | Drone1 holding to avoid Drone2 at P10 |
| 544 | Drone2 | team | Drone2 holding to avoid Drone1 at P12 |
| 565 | Drone4 | team | Drone4 going to P07 |
| 571 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P07 |
| 574 | Drone1 | team | Drone1 holding to avoid Drone2 at P10 |
| 574 | Drone2 | team | Drone2 holding to avoid Drone4 at P05 |
| 588 | Drone4 | team | Drone4 going to P09 |
| 604 | Drone1 | team | Drone1 holding to avoid Drone4 at P09 |
| 621 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P10 |
| 624 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 634 | Drone1 | team | Drone1 holding to avoid Drone4 at P09 |
| 639 | Drone4 | team | Drone4 going to P13 |
| 649 | Drone4 | team | Drone4 going to P09 |
| 654 | Drone1 | team | Drone1 going to P05 |
| 667 | Drone4 | team | Drone4 going to P01 |
| 671 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P05 |
| 674 | Drone2 | team | Drone2 holding to avoid Drone3 at P02 |
| 694 | Drone1 | team | Drone1 going to P07 |
| 709 | Drone4 | team | Drone4 going to P05 |
| 714 | Drone2 | team | Drone2 going to P12 |
| 717 | Drone1 | team | Drone1 going to P09 |
| 721 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P05 |
| 737 | Drone2 | team | Drone2 going to P07 |
| 749 | Drone4 | team | Drone4 going to P10 |
| 771 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 777 | Drone2 | team | Drone2 holding to avoid Drone4 at P10 |
| 778 | Drone1 | team | Drone1 holding to avoid Drone3 at P02 |
| 787 | Drone4 | team | Drone4 going to P12 |
| 798 | Drone1 | team | Drone1 going to P13 |
| 818 | Drone1 | team | Drone1 going to P01 |
| 819 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 821 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P13 |
| 827 | Drone2 | team | Drone2 holding to avoid Drone1 at P13 |
| 859 | Drone4 | team | Drone4 going to P09 |
| 861 | Drone3 | team | Drone3 going to P10 |
| 867 | Drone2 | team | Drone2 going to P05 |
| 879 | Drone1 | team | Drone1 going to P02 |
| 890 | Drone2 | team | Drone2 going to P01 |
| 905 | Drone4 | team | Drone4 going to P13 |
| 909 | Drone1 | team | Drone1 going to P07 |
| 918 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P02 |
| 923 | Drone4 | team | Drone4 going to P02 |
| 940 | Drone2 | team | Drone2 holding to avoid collision with another drone |
| 956 | Drone4 | team | Drone4 going to P05 |
| 968 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P07 |
| 969 | Drone1 | team | Drone1 holding to avoid Drone3 at P10 |
| 980 | Drone2 | team | Drone2 going to P02 |
| 999 | Drone1 | team | Drone1 holding to avoid collision with Drone4 and possibly Drone2 |
| 1003 | Drone4 | team | Drone4 going to P01 |
| 1008 | Drone3 | team | Drone3 going to P12 |
| 1019 | Drone1 | team | Drone1 going to P10 |
| 1020 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 1031 | Drone3 | team | Drone3 going to P07 |
| 1043 | Drone4 | team | Drone4 going to P05 |
| 1047 | Drone1 | team | Drone1 going to P12 |
| 1060 | Drone1 | team | Drone1 going to P10 |
| 1070 | Drone2 | team | Drone2 holding to avoid Drone3 at P07 |
| 1071 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P10 |
| 1082 | Drone1 | team | Drone1 going to P09 |
| 1093 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P09 |
| 1110 | Drone2 | team | Drone2 going to P01 |
| 1117 | Drone1 | team | Drone1 going to P13 |
| 1121 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 1133 | Drone4 | team | Drone4 going to P02 |
| 1146 | Drone1 | team | Drone1 holding to avoid Drone4 at P02 |
| 1150 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P02 |
| 1166 | Drone1 | team | Drone1 going to P09 |
| 1171 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P13 |
| 1181 | Drone4 | team | Drone4 going to P10 |
| 1184 | Drone1 | team | Drone1 going to P05 |
| 1200 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P05 |
| 1211 | Drone3 | team | Drone3 going to P12 |
| 1228 | Drone4 | team | Drone4 going to P07 |
| 1241 | Drone3 | team | Drone3 going to P10 |
| 1250 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P05 |
| 1250 | Drone1 | team | Drone1 holding to avoid Drone4 at P07 |
| 1256 | Drone4 | team | Drone4 going to P09 |
| 1263 | Drone3 | team | Drone3 going to P12 |
| 1275 | Drone1 | team | Drone1 going to P02 |
| 1286 | Drone3 | team | Drone3 going to P13 |
| 1290 | Drone2 | team | Drone2 going to P05 |
| 1307 | Drone4 | team | Drone4 going to P01 |
| 1328 | Drone3 | team | Drone3 going to P09 |
| 1330 | Drone2 | team | Drone2 going to P07 |
| 1333 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 1346 | Drone3 | team | Drone3 going to P05 |
| 1358 | Drone1 | team | Drone1 going to P09 |
| 1359 | Drone4 | team | Drone4 going to P10 |
| 1363 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P10 |
| 1383 | Drone1 | team | Drone1 going to P13 |
| 1393 | Drone1 | team | Drone1 going to P09 |
| 1403 | Drone1 | team | Drone1 going to P13 |
| 1412 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P10 |
| 1413 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P10 |
| 1419 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P05 |
| 1423 | Drone1 | team | Drone1 going to P01 |
| 1452 | Drone3 | team | Drone3 going to P02 |
| 1463 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P02 |
| 1469 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P02 |
| 1483 | Drone1 | team | Drone1 going to P05 |
| 1500 | Drone3 | team | Drone3 going to P01 |
| 1513 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P10 |
| 1519 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P07 |
| 1523 | Drone1 | team | Drone1 going to P02 |
| 1540 | Drone3 | team | Drone3 holding to avoid collision with another drone at P02 |
| 1559 | Drone4 | team | Drone4 going to P12 |
| 1563 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P10 |
| 1571 | Drone1 | team | Drone1 going to P05 |
| 1590 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P05 |
| 1592 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P01 |
| 1603 | Drone2 | team | Drone2 going to P10 |
| 1618 | Drone1 | team | Drone1 going to P07 |
| 1630 | Drone3 | team | Drone3 going to P02 |
| 1631 | Drone2 | team | Drone2 going to P09 |
| 1642 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P07 |
| 1651 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 1660 | Drone3 | team | Drone3 going to P01 |
| 1666 | Drone2 | team | Drone2 going to P13 |
| 1671 | Drone1 | team | Drone1 going to P10 |
| 1682 | Drone4 | team | Drone4 going to P07 |
| 1694 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P01 |
| 1700 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P07 |
| 1709 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P01 |
| 1722 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P10 |
| 1734 | Drone2 | team | Drone2 going to P12 |
| 1739 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P13 |
| 1740 | Drone3 | team | Drone3 going to P02 |
| 1759 | Drone1 | team | Drone1 going to P05 |
| 1772 | Drone4 | team | Drone4 holding to avoid collision with another drone at P05 |
| 1776 | Drone2 | team | Drone2 going to P10 |
| 1780 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P07 |
| 1797 | Drone1 | team | Drone1 going to P09 |
| 1799 | Drone2 | team | Drone2 going to P12 |
| 1820 | Drone3 | team | Drone3 going to P01 |
| 1822 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P02 |
| 1831 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P01 |
| 1850 | Drone3 | team | Drone3 going to P02 |
| 1853 | Drone1 | team | Drone1 going to P13 |
| 1871 | Drone2 | team | Drone2 going to P01 |
... and 1169 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. The drones waited 17186 s in all, across 4 drones.

Asked ahead within 20 s of arriving (`--ahead-s`): 846 times; the answer used on arriving 144 times, set aside 702 (news came before it arrived: 626; the answer cannot be used on arriving: 58; news came while the answer was awaited: 7; something else happened: 6; it did not arrive at P09: 2; it did not arrive at P13: 1; it did not arrive at P02: 1; it did not arrive at P01: 1).

The model was asked 2557 times: 39021.2 s in all, median 15.00 s, longest 52.65 s; 15515834 tokens, the largest single choice 12522. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14702 s of the mock's clock.

**Mission: NOT MET** — Drone1's battery fell to 19.1 %, under its 20 % reserve; Drone2's battery fell to 19.8 %, under its 20 % reserve; Drone3's battery fell to 18.2 %, under its 20 % reserve; Drone4's battery fell to 19.8 %, under its 20 % reserve.
