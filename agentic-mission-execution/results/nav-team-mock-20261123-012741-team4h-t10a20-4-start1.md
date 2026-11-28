# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-23T01:27:36, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone4 at 1.28 s, Drone3 at 2.45 s, Drone1 at 2.58 s, Drone2 at 3.56 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 118 | 23 | 34 | 30 | 31 | 399 |
| P02 | 119 | 29 | 34 | 27 | 29 | 388 |
| P05 | 95 | 23 | 22 | 25 | 25 | 516 |
| P07 | 128 | 24 | 29 | 45 | 30 | 473 |
| P09 | 112 | 29 | 27 | 32 | 24 | 485 |
| P10 | 126 | 25 | 31 | 44 | 26 | 436 |
| P12 | 80 | 18 | 19 | 28 | 15 | 835 |
| P13 | 85 | 20 | 19 | 29 | 17 | 533 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 23972 | 19.7 | 6 | 339 | 6 | 0 | 337 | 198 at 5 m/s |
| Drone2 | 27508 | 19.6 | 7 | 358 | 6 | 0 | 349 | 214 at 5 m/s, 5 at 8 m/s |
| Drone3 | 32862 | 20.3 | 7 | 368 | 3 | 0 | 367 | 266 at 5 m/s |
| Drone4 | 24797 | 20.1 | 7 | 351 | 6 | 0 | 351 | 206 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 44 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 5842. Drones in the air are routed 10 m apart.

## What was said (1404 messages)

| At s | From | To | Text |
|---|---|---|---|
| 17 | Drone4 | team | Drone4 going to P01 |
| 28 | Drone3 | team | Drone3 going to P05 instead |
| 44 | Drone1 | team | Drone1 going to P02 |
| 67 | Drone4 | team | Drone4 going to P07 |
| 78 | Drone3 | team | Drone3 holding at P05 to avoid collision |
| 98 | Drone3 | team | Drone3 going to P09 |
| 99 | Drone2 | team | Drone2 going to P12 |
| 123 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone1 |
| 123 | Drone1 | team | Drone1 holding at P02 to avoid collision |
| 129 | Drone2 | team | Drone2 holding at P12 to avoid collision |
| 143 | Drone1 | team | Drone1 going to P01 |
| 154 | Drone3 | team | Drone3 going to P13 |
| 159 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone3 |
| 163 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 172 | Drone3 | team | Drone3 going to P10 |
| 173 | Drone1 | team | Drone1 going to P02 |
| 193 | Drone1 | team | Drone1 going to P13 |
| 199 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone3 |
| 203 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 206 | Drone3 | team | Drone3 going to P01 |
| 219 | Drone2 | team | Drone2 going to P10 |
| 236 | Drone1 | team | Drone1 going to P09 |
| 243 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 249 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone1 |
| 254 | Drone1 | team | Drone1 going to P13 |
| 256 | Drone3 | team | Drone3 going to P02 |
| 283 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone4 |
| 283 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 289 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone4 |
| 296 | Drone3 | team | Drone3 holding at P02 to avoid collision with Drone2 |
| 303 | Drone1 | team | Drone1 going to P05 |
| 319 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone4 |
| 323 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 326 | Drone3 | team | Drone3 holding at P02 to avoid collision with Drone2 |
| 346 | Drone3 | team | Drone3 going to P01 |
| 349 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone3 |
| 361 | Drone1 | team | Drone1 going to P02 |
| 363 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 376 | Drone3 | team | Drone3 going to P05 |
| 389 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone4 |
| 393 | Drone4 | team | Drone4 going to P12 |
| 408 | Drone1 | team | Drone1 going to P07 |
| 426 | Drone3 | team | Drone3 holding at P05 to avoid collision with another drone |
| 429 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone1 |
| 433 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone2 |
| 469 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone4 |
| 469 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone1 |
| 473 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone1 |
| 476 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone2 |
| 489 | Drone1 | team | Drone1 going to P01 |
| 503 | Drone4 | team | Drone4 going to P07 |
| 509 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone1 |
| 516 | Drone3 | team | Drone3 going to P09 |
| 534 | Drone1 | team | Drone1 going to P02 |
| 543 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 574 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone4 |
| 579 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone3 |
| 582 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone1 |
| 583 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 594 | Drone1 | team | Drone1 going to P01 |
| 602 | Drone3 | team | Drone3 going to P13 |
| 609 | Drone2 | team | Drone2 going to P02 |
| 613 | Drone4 | team | Drone4 going to P05 |
| 621 | Drone3 | team | Drone3 going to P09 |
| 624 | Drone1 | team | Drone1 going to P07 |
| 636 | Drone4 | team | Drone4 going to P10 |
| 649 | Drone3 | team | Drone3 holding at P09 to avoid collision with another drone |
| 657 | Drone2 | team | Drone2 going to P13 |
| 680 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone4 |
| 683 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone1 |
| 689 | Drone3 | team | Drone3 going to P12 |
| 710 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone3 |
| 710 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone4 |
| 713 | Drone4 | team | Drone4 going to P01 |
| 735 | Drone3 | team | Drone3 going to P10 |
| 740 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 750 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 758 | Drone3 | team | Drone3 going to P02 |
| 770 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone4 |
| 773 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone3 |
| 780 | Drone2 | team | Drone2 going to P09 |
| 790 | Drone2 | team | Drone2 going to P13 |
| 790 | Drone1 | team | Drone1 going to P10 |
| 806 | Drone3 | team | Drone3 going to P05 |
| 813 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone3 |
| 818 | Drone1 | team | Drone1 going to P12 |
| 818 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone4 |
| 840 | Drone1 | team | Drone1 going to P02 |
| 848 | Drone2 | team | Drone2 going to P07 |
| 853 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone1 |
| 863 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone2 |
| 883 | Drone4 | team | Drone4 going to P09 |
| 899 | Drone2 | team | Drone2 going to P10 |
| 901 | Drone1 | team | Drone1 going to P01 |
| 913 | Drone3 | team | Drone3 holding at P05 to avoid collision with another drone |
| 931 | Drone1 | team | Drone1 going to P02 |
| 937 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone1 |
| 937 | Drone4 | team | Drone4 going to P13 |
| 947 | Drone4 | team | Drone4 going to P07 |
| 961 | Drone1 | team | Drone1 going to P01 |
| 963 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone4 |
| 967 | Drone2 | team | Drone2 going to P12 |
| 980 | Drone2 | team | Drone2 going to P10 |
| 992 | Drone2 | team | Drone2 going to P12 |
| 1001 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone4 |
| 1003 | Drone3 | team | Drone3 going to P02 |
| 1008 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 1021 | Drone1 | team | Drone1 going to P05 |
| 1025 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone1 |
| 1038 | Drone4 | team | Drone4 going to P10 |
| 1061 | Drone1 | team | Drone1 going to P07 |
| 1061 | Drone3 | team | Drone3 holding at P02 to avoid collision with Drone1 |
| 1065 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone1 |
| 1076 | Drone4 | team | Drone4 holding at P10 to avoid collision with another drone |
| 1084 | Drone1 | team | Drone1 going to P09 |
| 1095 | Drone2 | team | Drone2 going to P01 |
| 1106 | Drone4 | team | Drone4 going to P07 |
| 1111 | Drone3 | team | Drone3 holding at P02 to avoid collision with Drone2 |
| 1134 | Drone4 | team | Drone4 going to P05 |
| 1135 | Drone1 | team | Drone1 going to P13 |
| 1145 | Drone1 | team | Drone1 going to P09 |
| 1155 | Drone1 | team | Drone1 going to P13 |
| 1157 | Drone4 | team | Drone4 going to P07 |
| 1161 | Drone3 | team | Drone3 holding at P02 to avoid collision with Drone4 |
| 1165 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone4 |
| 1173 | Drone1 | team | Drone1 going to P09 |
| 1180 | Drone4 | team | Drone4 going to P10 |
| 1192 | Drone1 | team | Drone1 going to P13 |
| 1195 | Drone2 | team | Drone2 going to P05 |
| 1201 | Drone3 | team | Drone3 going to P07 |
| 1218 | Drone4 | team | Drone4 holding at P10 to avoid collision with another drone |
| 1220 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone4 |
| 1235 | Drone2 | team | Drone2 going to P02 |
| 1248 | Drone4 | team | Drone4 going to P12 |
| 1261 | Drone4 | team | Drone4 going to P10 |
| 1261 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone4 |
| 1270 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone3 |
| 1283 | Drone2 | team | Drone2 going to P09 |
| 1283 | Drone4 | team | Drone4 going to P01 |
| 1300 | Drone1 | team | Drone1 holding at P13 to avoid collision with another drone |
| 1301 | Drone3 | team | Drone3 going to P10 |
| 1318 | Drone2 | team | Drone2 going to P02 |
| 1329 | Drone3 | team | Drone3 going to P12 |
| 1333 | Drone4 | team | Drone4 going to P05 |
| 1350 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone4 |
| 1352 | Drone3 | team | Drone3 going to P01 |
| 1353 | Drone2 | team | Drone2 going to P07 |
| 1373 | Drone4 | team | Drone4 going to P02 |
| 1390 | Drone1 | team | Drone1 going to P09 |
| 1400 | Drone1 | team | Drone1 going to P13 |
| 1410 | Drone1 | team | Drone1 going to P09 |
| 1413 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone3 |
| 1422 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone4 |
| 1429 | Drone1 | team | Drone1 going to P10 |
| 1431 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone3 |
| 1453 | Drone2 | team | Drone2 going to P05 |
| 1464 | Drone1 | team | Drone1 going to P07 |
| 1471 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone1 |
| 1472 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone2 |
| 1476 | Drone2 | team | Drone2 going to P10 |
| 1492 | Drone1 | team | Drone1 going to P05 |
| 1501 | Drone4 | team | Drone4 going to P09 |
| 1512 | Drone3 | team | Drone3 going to P02 |
| 1514 | Drone2 | team | Drone2 going to P12 |
| 1525 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone3 |
| 1536 | Drone4 | team | Drone4 going to P13 |
| 1542 | Drone3 | team | Drone3 going to P07 |
| 1546 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone3 |
| 1554 | Drone4 | team | Drone4 going to P01 |
| 1565 | Drone1 | team | Drone1 going to P02 |
| 1586 | Drone2 | team | Drone2 going to P09 |
| 1593 | Drone3 | team | Drone3 going to P10 |
| 1615 | Drone4 | team | Drone4 going to P05 |
| 1621 | Drone3 | team | Drone3 going to P07 |
| 1622 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone3 |
| 1632 | Drone2 | team | Drone2 going to P01 |
| 1655 | Drone4 | team | Drone4 going to P09 |
| 1659 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone4 |
| 1662 | Drone1 | team | Drone1 going to P12 |
| 1684 | Drone2 | team | Drone2 going to P02 |
| 1699 | Drone3 | team | Drone3 going to P05 |
| 1721 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone2 |
| 1722 | Drone3 | team | Drone3 going to P01 |
| 1724 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1731 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone2 |
| 1751 | Drone4 | team | Drone4 going to P10 |
| 1771 | Drone1 | team | Drone1 going to P07 |
| 1772 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone2 |
| 1774 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1786 | Drone4 | team | Drone4 going to P12 |
| 1811 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone4 |
| 1812 | Drone3 | team | Drone3 going to P09 |
| 1818 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone1 |
| 1824 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone3 |
| 1861 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone4 |
| 1864 | Drone2 | team | Drone2 going to P05 |
| 1866 | Drone3 | team | Drone3 going to P13 |
| 1868 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone3 |
| 1884 | Drone3 | team | Drone3 going to P10 |
| 1898 | Drone4 | team | Drone4 going to P01 |
... and 1204 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the server answered one ask at a time. The drones waited 17314 s in all, across 4 drones.

Asked ahead within 20 s of arriving (`--ahead-s`): 857 times; the answer used on arriving 172 times, set aside 685 (news came before it arrived: 616; the answer cannot be used on arriving: 55; something else happened: 6; news came while the answer was awaited: 5; it did not arrive at P07: 2; it did not arrive at P12: 1).

The model was asked 2580 times: 67787.9 s in all, median 26.13 s, longest 78.95 s; 15670083 tokens, the largest single choice 12481. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14711 s of the mock's clock.

**Mission: NOT MET** — Drone1's battery fell to 19.7 %, under its 20 % reserve; Drone2's battery fell to 19.6 %, under its 20 % reserve.
