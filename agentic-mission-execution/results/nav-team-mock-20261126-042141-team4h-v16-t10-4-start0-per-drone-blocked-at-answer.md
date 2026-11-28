# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-26T04:21:32, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:12621, Drone2 at http://127.0.0.1:12631, Drone3 at http://127.0.0.1:12661, Drone4 at http://127.0.0.1:12681.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **0**: the agents began Drone3 at 1.29 s, Drone2 at 2.22 s, Drone1 at 2.66 s, Drone4 at 4.22 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 123 | 34 | 31 | 28 | 30 | 335 |
| P02 | 119 | 32 | 37 | 26 | 24 | 518 |
| P05 | 108 | 28 | 24 | 26 | 30 | 424 |
| P07 | 122 | 24 | 31 | 36 | 31 | 395 |
| P09 | 114 | 32 | 31 | 20 | 31 | 543 |
| P10 | 105 | 23 | 38 | 18 | 26 | 414 |
| P12 | 60 | 21 | 11 | 11 | 17 | 707 |
| P13 | 54 | 16 | 13 | 10 | 15 | 850 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 28923 | 20.6 | 7 | 332 | 6 | 0 | 328 | 210 at 5 m/s, 3 at 8 m/s |
| Drone2 | 30392 | 20.7 | 7 | 337 | 6 | 0 | 334 | 221 at 5 m/s, 2 at 8 m/s |
| Drone3 | 25629 | 20.7 | 7 | 326 | 6 | 0 | 323 | 180 at 5 m/s, 2 at 8 m/s |
| Drone4 | 28256 | 20.5 | 9 | 340 | 9 | 0 | 334 | 211 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8955 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 5698. Drones in the air are routed 10 m apart.

## What was said (1319 messages)

| At s | From | To | Text |
|---|---|---|---|
| 19 | Drone1 | team | Drone1 going to P01 |
| 27 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 30 | Drone4 | team | Drone4 holding to avoid collision |
| 50 | Drone4 | team | Drone4 going to P05 |
| 57 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 58 | Drone2 | team | Drone2 holding to avoid Drone3 at P05 |
| 68 | Drone1 | team | Drone1 going to P02 |
| 87 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 88 | Drone2 | team | Drone2 holding to avoid Drone3 at P07 |
| 89 | Drone4 | team | Drone4 going to P07 |
| 108 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 108 | Drone2 | team | Drone2 going to P01 |
| 112 | Drone4 | team | Drone4 going to P10 |
| 117 | Drone3 | team | Drone3 holding to avoid collision |
| 128 | Drone1 | team | Drone1 going to P09 |
| 137 | Drone3 | team | Drone3 going to P05 |
| 140 | Drone4 | team | Drone4 going to P12 |
| 158 | Drone2 | team | Drone2 going to P02 |
| 163 | Drone4 | team | Drone4 going to P10 |
| 163 | Drone1 | team | Drone1 going to P13 |
| 177 | Drone3 | team | Drone3 going to P07 |
| 188 | Drone2 | team | Drone2 going to P05 |
| 192 | Drone1 | team | Drone1 going to P09 |
| 195 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 210 | Drone1 | team | Drone1 going to P13 |
| 215 | Drone4 | team | Drone4 going to P12 |
| 238 | Drone4 | team | Drone4 going to P07 |
| 239 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 242 | Drone3 | team | Drone3 going to P02 |
| 246 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P07 |
| 269 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P01 |
| 276 | Drone2 | team | Drone2 holding to avoid collision at P01 |
| 278 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 282 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 296 | Drone2 | team | Drone2 going to P10 |
| 298 | Drone4 | team | Drone4 going to P09 |
| 299 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P05 |
| 312 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 319 | Drone1 | team | Drone1 going to P07 |
| 332 | Drone3 | team | Drone3 going to P01 |
| 333 | Drone2 | team | Drone2 going to P12 |
| 349 | Drone4 | team | Drone4 going to P13 |
| 356 | Drone2 | team | Drone2 going to P10 |
| 370 | Drone1 | team | Drone1 going to P02 |
| 372 | Drone3 | team | Drone3 holding to avoid collision |
| 377 | Drone4 | team | Drone4 holding to avoid collision with teammates |
| 388 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P02 |
| 392 | Drone3 | team | Drone3 going to P05 |
| 407 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 408 | Drone2 | team | Drone2 going to P07 |
| 432 | Drone1 | team | Drone1 holding to avoid collision |
| 437 | Drone4 | team | Drone4 holding to avoid collision with teammates |
| 442 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 446 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P13 |
| 452 | Drone1 | team | Drone1 going to P09 |
| 462 | Drone3 | team | Drone3 going to P10 |
| 466 | Drone2 | team | Drone2 going to P01 |
| 467 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 487 | Drone1 | team | Drone1 going to P12 |
| 487 | Drone4 | team | Drone4 going to P02 |
| 500 | Drone3 | team | Drone3 going to P07 |
| 512 | Drone2 | team | Drone2 going to P05 |
| 528 | Drone3 | team | Drone3 going to P09 |
| 533 | Drone1 | team | Drone1 going to P01 |
| 540 | Drone4 | team | Drone4 holding to avoid collision with teammates |
| 552 | Drone2 | team | Drone2 going to P07 |
| 570 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 579 | Drone3 | team | Drone3 going to P13 |
| 585 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P09 |
| 590 | Drone4 | team | Drone4 going to P10 |
| 597 | Drone3 | team | Drone3 going to P12 |
| 603 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P10 |
| 605 | Drone2 | team | Drone2 going to P02 |
| 623 | Drone1 | team | Drone1 going to P05 |
| 637 | Drone4 | team | Drone4 going to P07 |
| 649 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 657 | Drone2 | team | Drone2 going to P13 |
| 663 | Drone1 | team | Drone1 going to P01 |
| 675 | Drone4 | team | Drone4 holding to avoid collision with teammates |
| 679 | Drone3 | team | Drone3 holding to avoid collision with teammates |
| 699 | Drone2 | team | Drone2 going to P09 |
| 699 | Drone3 | team | Drone3 going to P05 |
| 703 | Drone1 | team | Drone1 going to P02 |
| 705 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 718 | Drone2 | team | Drone2 going to P10 |
| 725 | Drone4 | team | Drone4 going to P01 |
| 741 | Drone3 | team | Drone3 going to P07 |
| 743 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 753 | Drone2 | team | Drone2 going to P12 |
| 764 | Drone3 | team | Drone3 going to P10 |
| 770 | Drone4 | team | Drone4 going to P05 |
| 773 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P01 |
| 775 | Drone2 | team | Drone2 going to P07 |
| 793 | Drone1 | team | Drone1 going to P09 |
| 802 | Drone3 | team | Drone3 holding to avoid collision with teammates |
| 805 | Drone2 | team | Drone2 going to P02 |
| 820 | Drone4 | team | Drone4 holding to avoid collision with teammates |
| 828 | Drone1 | team | Drone1 going to P07 |
| 832 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 840 | Drone4 | team | Drone4 going to P09 |
| 852 | Drone3 | team | Drone3 going to P12 |
| 857 | Drone2 | team | Drone2 going to P01 |
| 878 | Drone1 | team | Drone1 going to P02 |
| 885 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 887 | Drone2 | team | Drone2 going to P05 |
| 905 | Drone3 | team | Drone3 going to P07 |
| 906 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 930 | Drone1 | team | Drone1 going to P10 |
| 935 | Drone3 | team | Drone3 going to P01 |
| 936 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 937 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 956 | Drone4 | team | Drone4 going to P13 |
| 980 | Drone3 | team | Drone3 going to P02 |
| 985 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 987 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P05 |
| 987 | Drone2 | team | Drone2 holding to avoid collision with teammates |
| 1005 | Drone4 | team | Drone4 going to P07 |
| 1010 | Drone3 | team | Drone3 going to P01 |
| 1017 | Drone1 | team | Drone1 going to P12 |
| 1027 | Drone2 | team | Drone2 going to P09 |
| 1040 | Drone3 | team | Drone3 going to P02 |
| 1050 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P01 |
| 1056 | Drone4 | team | Drone4 going to P05 |
| 1080 | Drone1 | team | Drone1 going to P07 |
| 1080 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 1089 | Drone4 | team | Drone4 holding to avoid collision with teammates |
| 1093 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P07 |
| 1110 | Drone1 | team | Drone1 going to P10 |
| 1110 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P07 |
| 1119 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P07 |
| 1130 | Drone3 | team | Drone3 going to P01 |
| 1138 | Drone1 | team | Drone1 going to P07 |
| 1143 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P10 |
| 1159 | Drone4 | team | Drone4 going to P02 |
| 1170 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 1176 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P02 |
| 1183 | Drone2 | team | Drone2 going to P13 |
| 1190 | Drone3 | team | Drone3 going to P05 |
| 1206 | Drone1 | team | Drone1 going to P01 |
| 1206 | Drone4 | team | Drone4 going to P09 |
| 1212 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P02 |
| 1230 | Drone3 | team | Drone3 going to P07 |
| 1251 | Drone4 | team | Drone4 holding to avoid collision with teammates |
| 1261 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P07 |
| 1262 | Drone2 | team | Drone2 holding to avoid collision with teammates |
| 1263 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P01 |
| 1271 | Drone4 | team | Drone4 going to P10 |
| 1283 | Drone3 | team | Drone3 going to P02 |
| 1301 | Drone1 | team | Drone1 holding to avoid collision with teammates |
| 1306 | Drone4 | team | Drone4 going to P07 |
| 1312 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P10 |
| 1331 | Drone1 | team | Drone1 going to P05 |
| 1334 | Drone4 | team | Drone4 going to P12 |
| 1345 | Drone3 | team | Drone3 holding to avoid collision with teammates |
| 1352 | Drone2 | team | Drone2 going to P10 |
| 1364 | Drone4 | team | Drone4 going to P13 |
| 1365 | Drone3 | team | Drone3 going to P07 |
| 1371 | Drone1 | team | Drone1 going to P01 |
| 1386 | Drone2 | team | Drone2 going to P12 |
| 1406 | Drone4 | team | Drone4 going to P09 |
| 1416 | Drone3 | team | Drone3 going to P02 |
| 1418 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P07 |
| 1421 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P07 |
| 1435 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P02 |
| 1458 | Drone2 | team | Drone2 going to P07 |
| 1461 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P12 |
| 1465 | Drone4 | team | Drone4 holding to avoid collision with teammates |
| 1468 | Drone3 | team | Drone3 going to P05 |
| 1491 | Drone1 | team | Drone1 going to P02 |
| 1495 | Drone4 | team | Drone4 holding to avoid collision with teammates |
| 1498 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 1521 | Drone1 | team | Drone1 going to P10 |
| 1525 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P02 |
| 1525 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P02 |
| 1545 | Drone4 | team | Drone4 going to P01 |
| 1548 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P05 |
| 1555 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P01 |
| 1575 | Drone3 | team | Drone3 going to P02 |
| 1578 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P05 |
| 1588 | Drone2 | team | Drone2 going to P09 |
| 1597 | Drone4 | team | Drone4 going to P05 |
| 1608 | Drone1 | team | Drone1 going to P12 |
| 1623 | Drone3 | team | Drone3 going to P07 |
| 1641 | Drone1 | team | Drone1 going to P10 |
| 1647 | Drone4 | team | Drone4 holding to avoid collision with teammates |
| 1649 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P05 |
| 1667 | Drone4 | team | Drone4 going to P01 |
| 1673 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P05 |
| 1683 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 1689 | Drone2 | team | Drone2 going to P02 |
| 1713 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P01 |
| 1713 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P01 |
| 1717 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P10 |
| 1724 | Drone2 | team | Drone2 going to P05 |
| 1743 | Drone1 | team | Drone1 going to P09 |
| 1743 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P05 |
| 1747 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P10 |
| 1767 | Drone4 | team | Drone4 going to P02 |
| 1772 | Drone2 | team | Drone2 going to P10 |
| 1773 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P10 |
... and 1119 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 17980 s in all, across 4 vehicles.

The model was asked 1798 times: 17880.5 s in all, median 11.03 s, longest 49.40 s; 11872949 tokens, the largest single choice 14725. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14469 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
