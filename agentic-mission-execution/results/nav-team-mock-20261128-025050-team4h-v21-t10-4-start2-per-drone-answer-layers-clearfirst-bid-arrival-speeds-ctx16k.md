# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-28T02:50:45, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` True, `bid` True, `rebid` False, `bid_anytime` False, `bid_arrival` True, `speed_table` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:13001, Drone2 at http://127.0.0.1:13011, Drone3 at http://127.0.0.1:13041, Drone4 at http://127.0.0.1:13061.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 155 | 27 | 55 | 49 | 24 | 345 |
| P02 | 139 | 39 | 44 | 38 | 18 | 838 |
| P05 | 115 | 19 | 21 | 43 | 32 | 597 |
| P07 | 218 | 36 | 53 | 52 | 77 | 515 |
| P09 | 152 | 42 | 66 | 17 | 27 | 720 |
| P10 | 143 | 43 | 32 | 20 | 48 | 605 |
| P12 | 81 | 35 | 20 | 6 | 20 | 802 |
| P13 | 132 | 38 | 56 | 17 | 21 | 753 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 32414 | 21.2 | 10 | 414 | 19 | 2 | 408 | 103 at 5 m/s, 195 at 8 m/s |
| Drone2 | 39675 | 21.4 | 7 | 441 | 10 | 0 | 435 | 1 at 3 m/s, 99 at 5 m/s, 264 at 8 m/s |
| Drone3 | 30463 | 21.1 | 9 | 383 | 19 | 2 | 378 | 184 at 5 m/s, 77 at 8 m/s |
| Drone4 | 31516 | 21.1 | 10 | 409 | 15 | 0 | 403 | 58 at 5 m/s, 227 at 8 m/s |

## Teamwork

Of 1556 choices of a place, 166 (11 %) were of one a teammate was at or going to, 862 of one it had claimed and 694 of one only a teammate had, 907 at a height it chose. Words: 1624 to the team, 0 to one teammate.

## The opening bids

Lower: better placed, as each drone's model judged it. — : no usable bid.

| Place | Drone1 | Drone2 | Drone3 | Drone4 |
|---|---|---|---|---|
| P01 | 189 | 189 | 189 | 189 |
| P02 | 270 | 270 | 270 | 270 |
| P05 | 135 | 135 | 135 | 135 |
| P07 | 188 | 188 | 188 | 188 |
| P09 | 340 | 340 | 340 | 340 |
| P10 | 267 | 267 | 267 | 267 |
| P12 | 285 | 285 | 285 | 285 |
| P13 | 359 | 359 | 359 | 359 |

## Bids changed in a reply

Each drone's model changed its bid when it judged it should: how often, and its last bid.

| Drone | Bids changed | First at s | Last bid |
|---|---|---|---|
| Drone1 | 384 | 141 | P01 199.1, P02 192.1, P05 139.9, P07 87.9, P09 123.9, P10 1, P12 61, P13 117.8 |
| Drone2 | 417 | 120 | P01 248.8, P02 242, P05 159.9, P07 99, P09 175.8, P10 60.8, P12 20, P13 160 |
| Drone3 | 354 | 72 | P01 199.1, P02 192.1, P05 139.9, P07 87.9, P09 123.9, P10 1, P12 61, P13 117.8 |
| Drone4 | 375 | 89 | P01 245.8, P02 241.6, P05 162.9, P07 6, P09 197.7, P10 87.7, P12 98.2, P13 203.3 |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 4420 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 4733. Drones in the air are routed 10 m apart.

## What was said (1624 messages)

| At s | From | To | Text |
|---|---|---|---|
| 31 | Drone3 | team | Claiming P01, P05, P07. Taking off. |
| 42 | Drone2 | team | Claiming P02, P09, P10, P12, P13. Taking off. |
| 47 | Drone3 | team | Flying to P01 at 8 m/s. |
| 55 | Drone4 | team | Claiming P05, P07, P09. Taking off. |
| 58 | Drone2 | team | Flying to P02 at 5 m/s. |
| 65 | Drone1 | team | Claiming P02, P10, P12. Taking off. |
| 71 | Drone4 | team | Flying to P05 at 8 m/s. |
| 81 | Drone1 | team | Flying to P02 at 5 m/s. |
| 82 | Drone3 | team | Flying to P07 at 8 m/s. |
| 109 | Drone4 | team | Holding at P05 for 10 seconds. |
| 115 | Drone3 | team | Flying to P10 at 8 m/s. |
| 129 | Drone4 | team | Flying to P07 at 8 m/s. |
| 140 | Drone2 | team | Holding at P02 for 30 seconds to avoid collision. |
| 146 | Drone3 | team | Holding at P10 for 15 seconds to avoid collision. |
| 147 | Drone4 | team | Flying to P09 at 8 m/s. |
| 161 | Drone1 | team | Holding at P02 for 30 seconds to avoid collision with Drone3 at P10. |
| 181 | Drone3 | team | Holding at P10 for 30 seconds to avoid collision with Drone2. |
| 183 | Drone4 | team | Flying to P13 at 8 m/s. |
| 190 | Drone2 | team | Holding at P02 for 30 seconds to avoid collision with Drone4 at P09. |
| 199 | Drone4 | team | Flying to P12 at 8 m/s. |
| 201 | Drone1 | team | Flying to P05 at 8 m/s. |
| 221 | Drone3 | team | Flying to P07 at 8 m/s. |
| 229 | Drone4 | team | Flying to P01 at 8 m/s. |
| 230 | Drone2 | team | Flying to P09 at 5 m/s. |
| 234 | Drone1 | team | Flying to P07 at 8 m/s. |
| 243 | Drone3 | team | Flying to P10 at 8 m/s. |
| 264 | Drone2 | team | Flying to P13 at 8 m/s. |
| 264 | Drone3 | team | Flying to P12 at 8 m/s. |
| 266 | Drone1 | team | Holding at P07 for 30 seconds to avoid collision with Drone3 at P10. |
| 271 | Drone4 | team | Flying to P02 at 8 m/s. |
| 282 | Drone3 | team | Flying to P10 at 8 m/s. |
| 289 | Drone2 | team | Holding at P13 for 30 seconds to avoid collision with Drone3 at P12. |
| 293 | Drone4 | team | Flying to P01 at 8 m/s. |
| 310 | Drone3 | team | Holding at P10 for 30 seconds to avoid collision with Drone1 at P07. |
| 316 | Drone1 | team | Holding at P07 for 30 seconds to avoid collision with Drone3 at P10. |
| 317 | Drone4 | team | Flying to P02 at 8 m/s. |
| 329 | Drone2 | team | Flying to P01 at 5 m/s. |
| 339 | Drone4 | team | Flying to P05 at 8 m/s. |
| 350 | Drone3 | team | Flying to P07 at 8 m/s. |
| 356 | Drone1 | team | Flying to P09 at 8 m/s. |
| 372 | Drone3 | team | Flying to P10 at 8 m/s. |
| 373 | Drone4 | team | Flying to P07 at 8 m/s. |
| 388 | Drone2 | team | Flying to P05 at 5 m/s. |
| 391 | Drone1 | team | Flying to P13 at 8 m/s. |
| 394 | Drone4 | team | Flying to P05 at 8 m/s. |
| 403 | Drone3 | team | Holding at P10 for 30 seconds to avoid collision and reassess route to P12. |
| 406 | Drone1 | team | Flying to P12 at 8 m/s. |
| 413 | Drone4 | team | Flying to P07 at 8 m/s. |
| 425 | Drone2 | team | Flying to P02 at 5 m/s. |
| 431 | Drone4 | team | Flying to P09 at 8 m/s. |
| 443 | Drone3 | team | Flying to P07 at 8 m/s. |
| 446 | Drone1 | team | Holding at P12 for 30 seconds to avoid collision with Drone3 at P10. |
| 472 | Drone2 | team | Flying to P10 at 5 m/s. |
| 475 | Drone3 | team | Holding at P07 for 30 seconds to avoid collision with Drone2. |
| 486 | Drone1 | team | Flying to P10 at 8 m/s. |
| 515 | Drone1 | team | Holding at P10 for 30 seconds to avoid collision with Drone2. |
| 518 | Drone2 | team | Flying to P12 at 5 m/s. |
| 522 | Drone4 | team | Holding at P01 for 20 seconds to avoid collision with Drone2. |
| 525 | Drone3 | team | Holding at P07 for 30 seconds to avoid collision with Drone2. |
| 541 | Drone2 | team | Flying to P07 at 8 m/s. |
| 552 | Drone4 | team | Flying to P02 at 8 m/s. |
| 555 | Drone1 | team | Flying to P02 at 8 m/s. |
| 563 | Drone2 | team | Flying to P05 at 5 m/s. |
| 565 | Drone3 | team | Flying to P09 at 8 m/s. |
| 585 | Drone4 | team | Holding at P02 for 20 seconds to avoid collision. |
| 585 | Drone2 | team | Flying to P01 at 5 m/s. |
| 589 | Drone1 | team | Flying to P01 at 8 m/s. |
| 601 | Drone3 | team | Flying to P13 at 8 m/s. |
| 611 | Drone1 | team | Flying to P07 at 8 m/s. |
| 615 | Drone4 | team | Flying to P05 at 8 m/s. |
| 626 | Drone3 | team | Holding at P13 for 30 seconds to avoid collision with Drone1. |
| 633 | Drone2 | team | Holding at P01 for 30 seconds to avoid collision with Drone3. |
| 648 | Drone4 | team | Flying to P07 at 8 m/s. |
| 653 | Drone1 | team | Holding at P07 for 30 seconds to avoid collision with Drone4. |
| 670 | Drone4 | team | Flying to P10 at 8 m/s. |
| 676 | Drone3 | team | Holding at P13 for 30 seconds to avoid collision with Drone2. |
| 683 | Drone2 | team | Holding at P01 for 30 seconds to avoid collision with Drone4. |
| 691 | Drone4 | team | Flying to P12 at 8 m/s. |
| 693 | Drone1 | team | Flying to P12 at 8 m/s. |
| 709 | Drone4 | team | Flying to P10 at 8 m/s. |
| 723 | Drone2 | team | Flying to P07 at 8 m/s. |
| 726 | Drone1 | team | Holding at P12 for 30 seconds to avoid collision with Drone4. |
| 726 | Drone3 | team | Holding at P13 for 30 seconds to avoid collision with Drone1. |
| 737 | Drone4 | team | Flying to P12 at 8 m/s. |
| 755 | Drone2 | team | Flying to P10 at 5 m/s. |
| 766 | Drone1 | team | Flying to P10 at 5 m/s. |
| 766 | Drone4 | team | Holding at P12 for 20 seconds to avoid collision with Drone2. |
| 766 | Drone3 | team | Flying to P01 at 5 m/s. |
| 783 | Drone2 | team | Flying to P07 at 8 m/s. |
| 789 | Drone1 | team | Flying to P12 at 8 m/s. |
| 796 | Drone4 | team | Flying to P09 at 8 m/s. |
| 807 | Drone1 | team | Flying to P10 at 8 m/s. |
| 814 | Drone2 | team | Holding at P07 for 30 seconds to avoid collision with Drone4. |
| 827 | Drone3 | team | Flying to P02 at 8 m/s. |
| 828 | Drone4 | team | Flying to P13 at 8 m/s. |
| 835 | Drone1 | team | Holding at P10 for 30 seconds to avoid collision with Drone3. |
| 843 | Drone4 | team | Flying to P01 at 8 m/s. |
| 854 | Drone2 | team | Flying to P09 at 8 m/s. |
| 858 | Drone3 | team | Holding at P02 for 30 seconds to avoid collision. |
| 875 | Drone1 | team | Flying to P07 at 8 m/s. |
| 889 | Drone2 | team | Flying to P13 at 8 m/s. |
| 894 | Drone4 | team | Holding at P01 for 30 seconds to avoid collision with Drone2. |
| 896 | Drone1 | team | Flying to P05 at 8 m/s. |
| 904 | Drone2 | team | Flying to P10 at 8 m/s. |
| 908 | Drone3 | team | Holding at P02 for 30 seconds to avoid collision with Drone1. |
| 913 | Drone1 | team | Flying to P01 at 8 m/s. |
| 929 | Drone2 | team | Flying to P12 at 8 m/s. |
| 934 | Drone4 | team | Flying to P05 at 8 m/s. |
| 941 | Drone1 | team | Flying to P07 at 8 m/s. |
| 957 | Drone2 | team | Holding at P12 for 30 seconds to avoid collision with Drone1. |
| 958 | Drone3 | team | Holding at P02 for 30 seconds to avoid collision with Drone1. |
| 963 | Drone4 | team | Flying to P07 at 8 m/s. |
| 973 | Drone1 | team | Flying to P01 at 8 m/s. |
| 985 | Drone4 | team | Flying to P10 at 8 m/s. |
| 997 | Drone2 | team | Flying to P07 at 8 m/s. |
| 1005 | Drone1 | team | Flying to P05 at 8 m/s. |
| 1008 | Drone3 | team | Holding at P02 for 30 seconds to avoid collision with Drone1. |
| 1016 | Drone4 | team | Holding at P10 for 20 seconds to avoid collision with Drone2. |
| 1019 | Drone2 | team | Flying to P01 at 8 m/s. |
| 1033 | Drone1 | team | Flying to P07 at 8 m/s. |
| 1046 | Drone4 | team | Flying to P05 at 8 m/s. |
| 1048 | Drone3 | team | Flying to P05 at 5 m/s. |
| 1060 | Drone1 | team | Holding at P07 for 30 seconds to avoid collision with Drone3. |
| 1061 | Drone2 | team | Holding at P01 for 30 seconds to avoid collision with Drone4. |
| 1073 | Drone4 | team | Flying to P02 at 8 m/s. |
| 1105 | Drone3 | team | Holding at P05 for 30 seconds to avoid collision with Drone1. |
| 1106 | Drone4 | team | Flying to P09 at 8 m/s. |
| 1110 | Drone1 | team | Holding at P07 for 30 seconds to avoid collision. |
| 1111 | Drone2 | team | Holding at P01 for 30 seconds to avoid collision with Drone4. |
| 1131 | Drone4 | team | Flying to P13 at 8 m/s. |
| 1145 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1150 | Drone1 | team | Flying to P02 at 8 m/s. |
| 1151 | Drone2 | team | Flying to P02 at 8 m/s. |
| 1156 | Drone4 | team | Holding at P13 for 30 seconds to avoid collision. |
| 1169 | Drone3 | team | Flying to P09 at 5 m/s. |
| 1183 | Drone2 | team | Holding at P02 for 30 seconds to avoid collision with Drone3. |
| 1185 | Drone1 | team | Flying to P01 at 8 m/s. |
| 1196 | Drone4 | team | Flying to P07 at 8 m/s. |
| 1207 | Drone1 | team | Flying to P09 at 5 m/s. |
| 1219 | Drone3 | team | Flying to P13 at 5 m/s. |
| 1223 | Drone2 | team | Flying to P01 at 8 m/s. |
| 1231 | Drone4 | team | Flying to P05 at 8 m/s. |
| 1237 | Drone3 | team | Flying to P10 at 5 m/s. |
| 1244 | Drone2 | team | Flying to P07 at 8 m/s. |
| 1259 | Drone4 | team | Holding at P05 for 20 seconds to avoid collision with Drone2. |
| 1269 | Drone1 | team | Holding at P09 for 30 seconds to avoid collision with Drone4. |
| 1270 | Drone3 | team | Flying to P12 at 5 m/s. |
| 1276 | Drone2 | team | Flying to P09 at 8 m/s. |
| 1289 | Drone4 | team | Flying to P07 at 8 m/s. |
| 1303 | Drone3 | team | Holding at P12 for 30 seconds to avoid collision with Drone4. |
| 1306 | Drone4 | team | Flying to P10 at 8 m/s. |
| 1309 | Drone1 | team | Flying to P13 at 8 m/s. |
| 1311 | Drone2 | team | Flying to P13 at 8 m/s. |
| 1324 | Drone1 | team | Flying to P09 at 8 m/s. |
| 1326 | Drone2 | team | Flying to P09 at 8 m/s. |
| 1327 | Drone4 | team | Flying to P12 at 5 m/s. |
| 1339 | Drone1 | team | Flying to P13 at 8 m/s. |
| 1341 | Drone2 | team | Flying to P13 at 8 m/s. |
| 1343 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1356 | Drone2 | team | Flying to P01 at 8 m/s. |
| 1362 | Drone4 | team | Holding at P12 for 30 seconds to avoid collision. |
| 1364 | Drone1 | team | Holding at P13 for 30 seconds to avoid collision with Drone2. |
| 1373 | Drone3 | team | Flying to P10 at 5 m/s. |
| 1397 | Drone2 | team | Flying to P02 at 8 m/s. |
| 1411 | Drone3 | team | Holding at P10 for 30 seconds to avoid collision with Drone2. |
| 1412 | Drone4 | team | Holding at P12 for 20 seconds to avoid collision with Drone1. |
| 1414 | Drone1 | team | Holding at P13 for 30 seconds to avoid collision with Drone2. |
| 1418 | Drone2 | team | Flying to P09 at 8 m/s. |
| 1442 | Drone4 | team | Flying to P07 at 8 m/s. |
| 1444 | Drone2 | team | Flying to P13 at 8 m/s. |
| 1451 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1459 | Drone2 | team | Flying to P09 at 8 m/s. |
| 1464 | Drone1 | team | Holding at P13 for 30 seconds to avoid collision with Drone4. |
| 1464 | Drone4 | team | Flying to P10 at 8 m/s. |
| 1474 | Drone2 | team | Flying to P13 at 8 m/s. |
| 1485 | Drone4 | team | Flying to P07 at 8 m/s. |
| 1489 | Drone2 | team | Flying to P02 at 8 m/s. |
| 1500 | Drone3 | team | Flying to P05 at 5 m/s. |
| 1504 | Drone1 | team | Flying to P09 at 5 m/s. |
| 1516 | Drone4 | team | Holding at P07 for 30 seconds to avoid collision with Drone1. |
| 1519 | Drone2 | team | Flying to P01 at 8 m/s. |
| 1522 | Drone1 | team | Flying to P13 at 8 m/s. |
| 1537 | Drone1 | team | Flying to P09 at 8 m/s. |
| 1537 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1550 | Drone2 | team | Holding at P01 for 30 seconds to avoid collision with Drone3. |
| 1552 | Drone1 | team | Flying to P13 at 8 m/s. |
| 1556 | Drone4 | team | Flying to P05 at 8 m/s. |
| 1567 | Drone1 | team | Flying to P09 at 8 m/s. |
| 1582 | Drone1 | team | Flying to P13 at 8 m/s. |
| 1584 | Drone4 | team | Holding at P05 for 30 seconds to avoid collision with Drone1 at P09. |
| 1584 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1597 | Drone1 | team | Flying to P02 at 8 m/s. |
| 1600 | Drone2 | team | Holding at P01 for 30 seconds to avoid collision with Drone3. |
| 1624 | Drone4 | team | Flying to P09 at 8 m/s. |
| 1627 | Drone1 | team | Flying to P10 at 5 m/s. |
| 1634 | Drone3 | team | Flying to P10 at 5 m/s. |
| 1640 | Drone2 | team | Flying to P12 at 8 m/s. |
| 1663 | Drone4 | team | Flying to P13 at 8 m/s. |
| 1672 | Drone3 | team | Holding at P10 for 30 seconds to avoid collision with Drone2 at P12. |
| 1681 | Drone2 | team | Flying to P07 at 8 m/s. |
... and 1424 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 20300 s in all, across 4 vehicles.

The model was asked 2030 times: 32737.8 s in all, median 17.21 s, longest 58.28 s; 18695665 tokens, the largest single choice 20255. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14527 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
