# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-26T20:09:22, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `agree` False, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:12841, Drone2 at http://127.0.0.1:12851, Drone3 at http://127.0.0.1:12881, Drone4 at http://127.0.0.1:12901.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone2 at 0.63 s, Drone4 at 1.85 s, Drone1 at 3.12 s, Drone3 at 3.33 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 145 | 41 | 38 | 35 | 31 | 450 |
| P02 | 139 | 35 | 40 | 31 | 33 | 532 |
| P05 | 126 | 36 | 29 | 30 | 31 | 497 |
| P07 | 145 | 37 | 34 | 32 | 42 | 462 |
| P09 | 105 | 28 | 30 | 25 | 22 | 642 |
| P10 | 109 | 25 | 28 | 28 | 28 | 534 |
| P12 | 82 | 19 | 24 | 21 | 18 | 689 |
| P13 | 57 | 14 | 13 | 13 | 17 | 692 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 33185 | 21.4 | 7 | 336 | 7 | 0 | 331 | 2 at 3 m/s, 246 at 5 m/s |
| Drone2 | 32928 | 21.2 | 8 | 335 | 7 | 0 | 327 | 1 at 3 m/s, 238 at 5 m/s, 8 at 8 m/s |
| Drone3 | 30124 | 21.3 | 8 | 331 | 7 | 0 | 325 | 1 at 3 m/s, 226 at 5 m/s |
| Drone4 | 31301 | 21.4 | 7 | 330 | 6 | 0 | 323 | 231 at 5 m/s, 1 at 8 m/s |

## Teamwork

Of 1254 choices of a place, 22 (2 %) were of one a teammate was at or going to, 894 at a height it chose. Words: 1306 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone3, at 11016 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 4210. Drones in the air are routed 10 m apart.

## What was said (1306 messages)

| At s | From | To | Text |
|---|---|---|---|
| 17 | Drone2 | team | Drone2 going to P05 |
| 18 | Drone4 | team | Drone4 starting patrol at P05 |
| 19 | Drone1 | team | Drone1 going to P01 |
| 29 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 49 | Drone3 | team | Drone3 going to P02 |
| 57 | Drone4 | team | Drone4 going to P07 |
| 68 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 79 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 88 | Drone2 | team | Drone2 going to P09 |
| 90 | Drone4 | team | Drone4 holding to avoid collision |
| 99 | Drone1 | team | Drone1 going to P05 to avoid collision with other drones |
| 118 | Drone3 | team | Drone3 going to P01 |
| 120 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 143 | Drone2 | team | Drone2 going to P10 |
| 149 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P07 |
| 150 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 158 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 169 | Drone1 | team | Drone1 going to P07 at 38m to avoid collision with Drone4 |
| 170 | Drone4 | team | Drone4 going to P10 at 38m |
| 178 | Drone2 | team | Drone2 going to P12 |
| 178 | Drone3 | team | Drone3 going to P09 at 28m |
| 200 | Drone2 | team | Drone2 going to P13 |
| 201 | Drone4 | team | Drone4 going to P13 at 38m |
| 207 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P10 |
| 234 | Drone4 | team | Drone4 going to P01 at 38m |
| 237 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P10 |
| 242 | Drone2 | team | Drone2 going to P01 |
| 242 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P13 |
| 257 | Drone1 | team | Drone1 going to P10 |
| 262 | Drone3 | team | Drone3 going to P02 |
| 293 | Drone4 | team | Drone4 going to P05 at 38m |
| 295 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 301 | Drone2 | team | Drone2 going to P07 |
| 307 | Drone3 | team | Drone3 holding to avoid collision with other drones |
| 315 | Drone1 | team | Drone1 going to P12 |
| 327 | Drone3 | team | Drone3 going to P01 |
| 330 | Drone4 | team | Drone4 going to P09 at 38m |
| 346 | Drone2 | team | Drone2 going to P02 |
| 348 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P07 |
| 357 | Drone3 | team | Drone3 going to P05 |
| 368 | Drone1 | team | Drone1 going to P07 |
| 385 | Drone4 | team | Drone4 going to P10 at 38m |
| 396 | Drone2 | team | Drone2 going to P01 |
| 407 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P07 |
| 408 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P01 |
| 420 | Drone4 | team | Drone4 going to P12 at 38m |
| 428 | Drone1 | team | Drone1 going to P02 |
| 437 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P07 |
| 442 | Drone4 | team | Drone4 going to P07 at 38m |
| 457 | Drone3 | team | Drone3 going to P07 |
| 476 | Drone2 | team | Drone2 going to P05 at 28m |
| 480 | Drone1 | team | Drone1 going to P09 |
| 480 | Drone3 | team | Drone3 going to P10 |
| 482 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P02 |
| 502 | Drone4 | team | Drone4 going to P01 at 38m |
| 508 | Drone3 | team | Drone3 going to P12 |
| 515 | Drone1 | team | Drone1 going to P13 |
| 520 | Drone2 | team | Drone2 going to P07 at 28m |
| 531 | Drone3 | team | Drone3 going to P10 |
| 533 | Drone1 | team | Drone1 going to P09 |
| 542 | Drone2 | team | Drone2 going to P12 at 28m |
| 548 | Drone4 | team | Drone4 going to P02 at 38m |
| 553 | Drone3 | team | Drone3 going to P07 |
| 562 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P12 |
| 576 | Drone4 | team | Drone4 going to P01 at 38m |
| 582 | Drone1 | team | Drone1 going to P01 |
| 582 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P09 |
| 591 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 605 | Drone4 | team | Drone4 going to P05 at 38m |
| 611 | Drone3 | team | Drone3 going to P02 |
| 612 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P01 |
| 634 | Drone1 | team | Drone1 going to P07 |
| 642 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 642 | Drone4 | team | Drone4 going to P07 at 38m |
| 664 | Drone4 | team | Drone4 going to P09 at 38m |
| 672 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P02 |
| 673 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P07 |
| 679 | Drone1 | team | Drone1 going to P05 |
| 693 | Drone3 | team | Drone3 going to P01 |
| 702 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P02 |
| 712 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P01 |
| 714 | Drone4 | team | Drone4 going to P13 at 38m |
| 722 | Drone2 | team | Drone2 going to P10 at 28m |
| 723 | Drone3 | team | Drone3 going to P02 |
| 732 | Drone4 | team | Drone4 going to P02 at 38m |
| 742 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P02 |
| 744 | Drone2 | team | Drone2 going to P07 at 28m |
| 762 | Drone1 | team | Drone1 going to P01 |
| 763 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P07 |
| 772 | Drone2 | team | Drone2 going to P05 at 28m |
| 774 | Drone4 | team | Drone4 going to P09 at 38m |
| 783 | Drone3 | team | Drone3 going to P07 |
| 794 | Drone2 | team | Drone2 going to P02 at 28m |
| 802 | Drone1 | team | Drone1 going to P02 |
| 808 | Drone4 | team | Drone4 going to P10 at 38m |
| 834 | Drone3 | team | Drone3 going to P05 |
| 841 | Drone2 | team | Drone2 going to P01 at 28m |
| 842 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 843 | Drone4 | team | Drone4 going to P12 at 38m |
| 866 | Drone4 | team | Drone4 going to P07 at 38m |
| 867 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P12 |
| 870 | Drone2 | team | Drone2 going to P09 at 28m |
| 872 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P12 |
| 887 | Drone3 | team | Drone3 going to P01 |
| 896 | Drone4 | team | Drone4 going to P01 at 38m |
| 902 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P01 |
| 922 | Drone2 | team | Drone2 going to P13 at 28m |
| 922 | Drone1 | team | Drone1 going to P05 |
| 937 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P05 |
| 940 | Drone2 | team | Drone2 going to P07 at 28m |
| 951 | Drone4 | team | Drone4 holding to avoid collision |
| 957 | Drone3 | team | Drone3 going to P09 at 28m |
| 970 | Drone1 | team | Drone1 going to P02 |
| 971 | Drone4 | team | Drone4 going to P02 at 38m |
| 990 | Drone2 | team | Drone2 going to P05 at 28m |
| 1000 | Drone4 | team | Drone4 going to P07 at 38m |
| 1012 | Drone2 | team | Drone2 going to P01 at 28m |
| 1017 | Drone1 | team | Drone1 going to P10 |
| 1021 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P02 |
| 1041 | Drone3 | team | Drone3 going to P13 at 28m |
| 1049 | Drone2 | team | Drone2 going to P02 at 28m |
| 1050 | Drone4 | team | Drone4 going to P02 at 38m |
| 1064 | Drone1 | team | Drone1 going to P07 |
| 1069 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P02 |
| 1078 | Drone2 | team | Drone2 going to P05 at 28m |
| 1089 | Drone3 | team | Drone3 going to P09 at 28m |
| 1100 | Drone4 | team | Drone4 going to P10 at 38m |
| 1102 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P09 |
| 1107 | Drone3 | team | Drone3 going to P10 at 28m |
| 1122 | Drone1 | team | Drone1 going to P09 at 38m |
| 1125 | Drone2 | team | Drone2 going to P01 at 28m |
| 1142 | Drone3 | team | Drone3 going to P12 at 28m |
| 1146 | Drone4 | team | Drone4 going to P12 at 38m |
| 1162 | Drone2 | team | Drone2 going to P02 at 28m |
| 1168 | Drone4 | team | Drone4 going to P07 at 38m |
| 1174 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P02 |
| 1175 | Drone1 | team | Drone1 going to P13 at 38m |
| 1191 | Drone2 | team | Drone2 going to P01 at 28m |
| 1193 | Drone1 | team | Drone1 going to P01 at 38m |
| 1194 | Drone3 | team | Drone3 going to P05 at 28m |
| 1198 | Drone4 | team | Drone4 going to P05 at 38m |
| 1219 | Drone2 | team | Drone2 going to P02 at 28m |
| 1220 | Drone4 | team | Drone4 going to P07 at 38m |
| 1236 | Drone3 | team | Drone3 going to P09 at 28m |
| 1248 | Drone2 | team | Drone2 going to P10 at 28m |
| 1252 | Drone1 | team | Drone1 going to P10 at 38m |
| 1252 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 1272 | Drone4 | team | Drone4 going to P12 at 38m |
| 1291 | Drone3 | team | Drone3 going to P13 at 28m |
| 1301 | Drone1 | team | Drone1 going to P07 at 38m |
| 1302 | Drone4 | team | Drone4 going to P01 at 38m |
| 1304 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone1 |
| 1309 | Drone3 | team | Drone3 going to P01 at 28m |
| 1329 | Drone1 | team | Drone1 going to P05 at 38m |
| 1334 | Drone2 | team | Drone2 going to P02 at 28m |
| 1351 | Drone1 | team | Drone1 going to P02 at 38m |
| 1367 | Drone3 | team | Drone3 going to P07 at 28m |
| 1372 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone1 |
| 1382 | Drone2 | team | Drone2 going to P09 at 28m |
| 1392 | Drone4 | team | Drone4 going to P09 at 38m |
| 1408 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P09 |
| 1413 | Drone3 | team | Drone3 going to P05 at 28m |
| 1417 | Drone2 | team | Drone2 going to P10 at 28m |
| 1428 | Drone1 | team | Drone1 going to P12 at 38m |
| 1435 | Drone3 | team | Drone3 going to P01 at 28m |
| 1444 | Drone4 | team | Drone4 going to P07 at 38m |
| 1452 | Drone2 | team | Drone2 going to P07 at 28m |
| 1472 | Drone3 | team | Drone3 going to P02 at 28m |
| 1480 | Drone2 | team | Drone2 going to P10 at 28m |
| 1486 | Drone1 | team | Drone1 going to P10 at 38m |
| 1493 | Drone4 | team | Drone4 going to P05 at 38m |
| 1501 | Drone3 | team | Drone3 going to P01 at 28m |
| 1508 | Drone2 | team | Drone2 going to P07 at 28m |
| 1508 | Drone1 | team | Drone1 going to P07 at 38m |
| 1515 | Drone4 | team | Drone4 going to P02 at 38m |
| 1529 | Drone3 | team | Drone3 going to P05 at 28m |
| 1536 | Drone1 | team | Drone1 going to P09 at 38m |
| 1546 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone3 |
| 1568 | Drone3 | team | Drone3 going to P10 at 28m |
| 1572 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone1 |
| 1586 | Drone1 | team | Drone1 going to P13 at 38m |
| 1586 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone3 |
| 1592 | Drone4 | team | Drone4 going to P01 at 38m |
| 1604 | Drone1 | team | Drone1 going to P12 at 38m |
| 1604 | Drone3 | team | Drone3 going to P12 at 28m |
| 1616 | Drone2 | team | Drone2 going to P05 at 28m |
| 1621 | Drone4 | team | Drone4 going to P02 at 38m |
| 1627 | Drone3 | team | Drone3 going to P09 at 28m |
| 1638 | Drone2 | team | Drone2 going to P07 at 28m |
| 1646 | Drone1 | team | Drone1 going to P01 at 38m |
| 1659 | Drone4 | team | Drone4 holding at P02 to avoid collision with other drones |
| 1660 | Drone2 | team | Drone2 going to P10 at 28m |
| 1672 | Drone3 | team | Drone3 going to P07 at 28m |
| 1679 | Drone4 | team | Drone4 going to P05 at 38m |
| 1688 | Drone2 | team | Drone2 going to P12 at 28m |
| 1705 | Drone1 | team | Drone1 going to P02 at 38m |
| 1710 | Drone2 | team | Drone2 going to P09 at 28m |
| 1722 | Drone3 | team | Drone3 going to P10 at 28m |
| 1726 | Drone4 | team | Drone4 going to P10 at 38m |
| 1734 | Drone1 | team | Drone1 going to P01 at 38m |
... and 1106 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 16710 s in all, across 4 vehicles.

The model was asked 1671 times: 18036.8 s in all, median 11.76 s, longest 65.56 s; 11642801 tokens, the largest single choice 15342. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14503 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.9 m in the air, all landed on their pads.
