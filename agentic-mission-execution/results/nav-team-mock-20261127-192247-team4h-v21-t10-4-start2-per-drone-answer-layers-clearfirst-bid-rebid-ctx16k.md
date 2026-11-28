# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-27T19:22:42, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` True, `bid` True, `rebid` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:13101, Drone2 at http://127.0.0.1:13111, Drone3 at http://127.0.0.1:13141, Drone4 at http://127.0.0.1:13161.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 136 | 25 | 37 | 45 | 29 | 478 |
| P02 | 125 | 32 | 29 | 34 | 30 | 568 |
| P05 | 102 | 19 | 24 | 34 | 25 | 792 |
| P07 | 151 | 32 | 34 | 41 | 44 | 501 |
| P09 | 96 | 19 | 33 | 21 | 23 | 919 |
| P10 | 118 | 35 | 25 | 26 | 32 | 689 |
| P12 | 89 | 25 | 20 | 20 | 24 | 833 |
| P13 | 80 | 14 | 25 | 18 | 23 | 1010 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 28327 | 20.6 | 7 | 271 | 6 | 0 | 260 | 172 at 3 m/s, 38 at 5 m/s, 4 at 8 m/s |
| Drone2 | 29626 | 21.1 | 7 | 305 | 6 | 0 | 296 | 127 at 3 m/s, 108 at 5 m/s, 3 at 8 m/s |
| Drone3 | 30952 | 20.6 | 8 | 310 | 6 | 0 | 301 | 124 at 3 m/s, 127 at 5 m/s, 1 at 8 m/s |
| Drone4 | 30735 | 21.5 | 11 | 323 | 10 | 1 | 313 | 80 at 3 m/s, 162 at 5 m/s, 3 at 8 m/s |

## Teamwork

Of 1086 choices of a place, 103 (10 %) were of one a teammate was at or going to, 544 of one it had claimed and 542 of one only a teammate had, 912 at a height it chose. Words: 1170 to the team, 0 to one teammate.

## The opening bids

Lower: better placed, as each drone's model judged it. — : no usable bid.

| Place | Drone1 | Drone2 | Drone3 | Drone4 |
|---|---|---|---|---|
| P01 | 0.5 | 0.5 | 0.5 | 0.5 |
| P02 | 0.6 | 0.6 | 0.6 | 0.6 |
| P05 | 0.4 | 0.4 | 0.4 | 0.4 |
| P07 | 0.7 | 0.5 | 0.7 | 0.7 |
| P09 | 0.8 | 0.7 | 0.8 | 0.8 |
| P10 | 0.7 | 0.6 | 0.6 | 0.7 |
| P12 | 0.6 | 0.6 | 0.7 | 0.9 |
| P13 | 0.8 | 0.7 | 0.9 | 1 |

## Bids again, after charging

Each drone's bids made again on its pad, charged: at what mission time, and the bid per place.

- Drone1 at 2255 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone1 at 4567 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone1 at 6998 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone1 at 9345 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone1 at 11727 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone1 at 14019 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone1 at 14705 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone2 at 2249 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone2 at 4452 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone2 at 6765 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone2 at 9106 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone2 at 11333 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone2 at 13735 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone3 at 2227 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.6, P12 0.7, P13 0.9
- Drone3 at 4431 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone3 at 6685 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone3 at 9089 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone3 at 11401 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone3 at 13769 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone4 at 2231 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone4 at 4493 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone4 at 6682 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone4 at 9385 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone4 at 11683 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8
- Drone4 at 14047 s: P01 0.5, P02 0.6, P05 0.4, P07 0.7, P09 0.8, P10 0.7, P12 0.6, P13 0.8

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 2278 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 2761. Drones in the air are routed 10 m apart.

## What was said (1170 messages)

| At s | From | To | Text |
|---|---|---|---|
| 31 | Drone3 | team | Claiming P01, P05, P07 and taking off. |
| 42 | Drone2 | team | Claiming P02, P09, P10, P12, P13 and taking off. |
| 47 | Drone3 | team | Flying to P01 at 5 m/s. |
| 55 | Drone4 | team | Claiming P05, P07, P09 and taking off. |
| 58 | Drone2 | team | Flying to P02 at 5 m/s. |
| 65 | Drone1 | team | Claiming P02, P10, P12 and taking off. |
| 71 | Drone4 | team | Flying to P05 at 5 m/s. |
| 81 | Drone1 | team | Flying to P02 at 5 m/s. |
| 107 | Drone3 | team | Holding at P01 for 10 seconds. |
| 110 | Drone4 | team | Flying to P07 at 5 m/s. |
| 127 | Drone3 | team | Flying to P05 at 5 m/s. |
| 128 | Drone2 | team | Flying to P09 at 5 m/s. |
| 143 | Drone4 | team | Holding at P07 for 10 seconds to avoid collision with Drone2. |
| 163 | Drone4 | team | Flying to P10 at 5 m/s. |
| 163 | Drone1 | team | Holding at P02 for 10 seconds to wait for a clear route. |
| 172 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone4. |
| 178 | Drone3 | team | Holding at P05 for 10 seconds to avoid collision with Drone4. |
| 183 | Drone1 | team | Flying to P10 at 5 m/s. |
| 198 | Drone3 | team | Flying to P07 at 5 m/s. |
| 202 | Drone4 | team | Holding at P10 for 20 seconds to avoid collision with Drone3. |
| 222 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone1. |
| 229 | Drone1 | team | Flying to P12 at 5 m/s. |
| 230 | Drone3 | team | Holding at P07 for 10 seconds to avoid collision with Drone4. |
| 232 | Drone4 | team | Flying to P12 at 5 m/s. |
| 250 | Drone3 | team | Flying to P10 at 5 m/s. |
| 254 | Drone4 | team | Flying to P13 at 5 m/s. |
| 262 | Drone1 | team | Holding at P12 for 15 seconds to wait for a clear route. |
| 272 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone4. |
| 287 | Drone1 | team | Flying to P01 at 5 m/s. |
| 290 | Drone3 | team | Holding at P10 for 10 seconds to avoid collision with Drone1. |
| 296 | Drone4 | team | Flying to P01 at 5 m/s. |
| 310 | Drone3 | team | Flying to P12 at 5 m/s. |
| 312 | Drone2 | team | Flying to P13 at 5 m/s. |
| 332 | Drone2 | team | Flying to P10 at 5 m/s. |
| 332 | Drone3 | team | Flying to P13 at 5 m/s. |
| 346 | Drone1 | team | Flying to P07 at 5 m/s. |
| 355 | Drone4 | team | Flying to P02 at 5 m/s. |
| 366 | Drone2 | team | Flying to P12 at 5 m/s. |
| 376 | Drone3 | team | Flying to P09 at 5 m/s. |
| 383 | Drone4 | team | Flying to P05 at 5 m/s. |
| 388 | Drone2 | team | Flying to P01 at 5 m/s. |
| 392 | Drone1 | team | Flying to P05 at 5 m/s. |
| 394 | Drone3 | team | Flying to P01 at 5 m/s. |
| 414 | Drone1 | team | Flying to P09 at 5 m/s. |
| 430 | Drone4 | team | Flying to P07 at 5 m/s. |
| 446 | Drone3 | team | Flying to P02 at 5 m/s. |
| 448 | Drone2 | team | Flying to P07 at 5 m/s. |
| 462 | Drone4 | team | Holding at P07 for 20 seconds to avoid collision with Drone1. |
| 468 | Drone1 | team | Flying to P13 at 5 m/s. |
| 474 | Drone3 | team | Flying to P05 at 5 m/s. |
| 486 | Drone1 | team | Flying to P02 at 5 m/s. |
| 492 | Drone4 | team | Flying to P09 at 5 m/s. |
| 493 | Drone2 | team | Flying to P05 at 5 m/s. |
| 515 | Drone2 | team | Flying to P01 at 5 m/s. |
| 521 | Drone3 | team | Flying to P07 at 5 m/s. |
| 528 | Drone1 | team | Flying to P10 at 5 m/s. |
| 543 | Drone3 | team | Flying to P10 at 5 m/s. |
| 552 | Drone4 | team | Holding at P09 for 20 seconds to avoid collision with Drone1. |
| 553 | Drone2 | team | Flying to P02 at 5 m/s. |
| 571 | Drone3 | team | Flying to P12 at 5 m/s. |
| 574 | Drone1 | team | Flying to P12 at 3 m/s. |
| 581 | Drone2 | team | Flying to P09 at 5 m/s. |
| 582 | Drone4 | team | Flying to P01 at 5 m/s. |
| 594 | Drone3 | team | Flying to P02 at 5 m/s. |
| 605 | Drone1 | team | Flying to P07 at 5 m/s. |
| 616 | Drone2 | team | Flying to P13 at 5 m/s. |
| 634 | Drone4 | team | Flying to P05 at 5 m/s. |
| 644 | Drone2 | team | Holding at P13 for 30 seconds to avoid collision with Drone1. |
| 645 | Drone1 | team | Holding at P07 for 30 seconds to avoid collision. |
| 652 | Drone3 | team | Flying to P01 at 5 m/s. |
| 672 | Drone4 | team | Flying to P07 at 5 m/s. |
| 681 | Drone3 | team | Flying to P02 at 5 m/s. |
| 684 | Drone2 | team | Flying to P09 at 5 m/s. |
| 685 | Drone1 | team | Flying to P02 at 5 m/s. |
| 694 | Drone4 | team | Flying to P10 at 5 m/s. |
| 702 | Drone2 | team | Flying to P10 at 5 m/s. |
| 709 | Drone3 | team | Flying to P01 at 5 m/s. |
| 722 | Drone4 | team | Flying to P12 at 5 m/s. |
| 735 | Drone1 | team | Flying to P05 at 5 m/s. |
| 737 | Drone2 | team | Flying to P12 at 5 m/s. |
| 738 | Drone3 | team | Flying to P05 at 5 m/s. |
| 745 | Drone4 | team | Flying to P13 at 5 m/s. |
| 759 | Drone2 | team | Flying to P07 at 5 m/s. |
| 776 | Drone3 | team | Flying to P07 at 5 m/s. |
| 782 | Drone1 | team | Flying to P01 at 5 m/s. |
| 787 | Drone4 | team | Flying to P09 at 5 m/s. |
| 798 | Drone3 | team | Flying to P10 at 5 m/s. |
| 799 | Drone2 | team | Holding at P07 for 30 seconds to avoid collision with Drone1. |
| 805 | Drone4 | team | Flying to P02 at 5 m/s. |
| 819 | Drone1 | team | Flying to P09 at 5 m/s. |
| 826 | Drone3 | team | Flying to P12 at 5 m/s. |
| 839 | Drone4 | team | Flying to P01 at 5 m/s. |
| 839 | Drone2 | team | Flying to P01 at 5 m/s. |
| 849 | Drone3 | team | Flying to P10 at 5 m/s. |
| 868 | Drone4 | team | Flying to P02 at 5 m/s. |
| 871 | Drone1 | team | Flying to P13 at 5 m/s. |
| 871 | Drone3 | team | Flying to P12 at 5 m/s. |
| 885 | Drone2 | team | Flying to P05 at 5 m/s. |
| 896 | Drone3 | team | Flying to P10 at 5 m/s. |
| 896 | Drone4 | team | Flying to P01 at 5 m/s. |
| 899 | Drone1 | team | Holding at P13 for 30 seconds to avoid collision with Drone3. |
| 918 | Drone3 | team | Flying to P07 at 5 m/s. |
| 932 | Drone2 | team | Holding at P05 for 30 seconds to avoid collision with Drone3. |
| 935 | Drone4 | team | Holding at P01 for 30 seconds to avoid collision with Drone3. |
| 939 | Drone1 | team | Flying to P02 at 5 m/s. |
| 956 | Drone3 | team | Holding at P07 for 30 seconds to avoid collision with Drone1. |
| 972 | Drone2 | team | Flying to P09 at 5 m/s. |
| 975 | Drone4 | team | Flying to P09 at 5 m/s. |
| 981 | Drone1 | team | Flying to P10 at 5 m/s. |
| 996 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1027 | Drone4 | team | Flying to P13 at 5 m/s. |
| 1037 | Drone2 | team | Holding at P09 for 30 seconds to avoid collision with Drone1. |
| 1037 | Drone1 | team | Holding at P10 for 30 seconds to avoid collision with Drone2 at P09. |
| 1044 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1045 | Drone4 | team | Flying to P12 at 5 m/s. |
| 1072 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1077 | Drone2 | team | Flying to P13 at 5 m/s. |
| 1077 | Drone1 | team | Flying to P07 at 5 m/s. |
| 1087 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1101 | Drone3 | team | Flying to P05 at 5 m/s. |
| 1105 | Drone2 | team | Holding at P13 for 30 seconds to avoid collision with Drone3. |
| 1115 | Drone1 | team | Holding at P07 for 30 seconds to avoid collision with Drone3. |
| 1139 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1145 | Drone2 | team | Flying to P09 at 5 m/s. |
| 1145 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1155 | Drone1 | team | Flying to P05 at 5 m/s. |
| 1161 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1163 | Drone2 | team | Flying to P10 at 5 m/s. |
| 1174 | Drone4 | team | Flying to P07 at 5 m/s. |
| 1187 | Drone1 | team | Holding at P05 for 30 seconds to avoid collision with Drone4. |
| 1198 | Drone2 | team | Flying to P12 at 5 m/s. |
| 1211 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1220 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1227 | Drone1 | team | Flying to P02 at 5 m/s. |
| 1229 | Drone4 | team | Holding at P07 for 30 seconds to avoid collision with Drone2. |
| 1240 | Drone3 | team | Flying to P09 at 5 m/s. |
| 1269 | Drone4 | team | Flying to P10 at 5 m/s. |
| 1280 | Drone2 | team | Flying to P05 at 5 m/s. |
| 1284 | Drone1 | team | Holding at P02 for 30 seconds to avoid collision with Drone4. |
| 1294 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1297 | Drone4 | team | Flying to P12 at 5 m/s. |
| 1320 | Drone2 | team | Flying to P07 at 5 m/s. |
| 1324 | Drone1 | team | Flying to P01 at 5 m/s. |
| 1330 | Drone4 | team | Holding at P12 for 30 seconds to avoid collision with Drone2. |
| 1344 | Drone2 | team | Flying to P02 at 5 m/s. |
| 1356 | Drone3 | team | Holding at P07 for 30 seconds to avoid collision with Drone1. |
| 1363 | Drone1 | team | Holding at P01 for 30 seconds to avoid collision with Drone2. |
| 1370 | Drone4 | team | Flying to P13 at 5 m/s. |
| 1396 | Drone3 | team | Flying to P10 at 5 m/s. |
| 1403 | Drone1 | team | Flying to P05 at 5 m/s. |
| 1404 | Drone2 | team | Holding at P02 for 30 seconds to avoid collision with Drone1. |
| 1412 | Drone4 | team | Flying to P09 at 5 m/s. |
| 1424 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1440 | Drone4 | team | Holding at P09 for 30 seconds to avoid collision with Drone3. |
| 1440 | Drone1 | team | Flying to P10 at 5 m/s. |
| 1444 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1452 | Drone3 | team | Flying to P05 at 5 m/s. |
| 1473 | Drone2 | team | Flying to P02 at 5 m/s. |
| 1477 | Drone1 | team | Flying to P12 at 5 m/s. |
| 1480 | Drone4 | team | Flying to P07 at 5 m/s. |
| 1484 | Drone3 | team | Holding at P05 for 30 seconds to avoid collision with Drone4. |
| 1499 | Drone1 | team | Flying to P10 at 5 m/s. |
| 1501 | Drone2 | team | Flying to P09 at 5 m/s. |
| 1522 | Drone1 | team | Flying to P01 at 5 m/s. |
| 1524 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1530 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1536 | Drone2 | team | Flying to P10 at 5 m/s. |
| 1548 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1571 | Drone1 | team | Flying to P07 at 5 m/s. |
| 1571 | Drone2 | team | Flying to P12 at 5 m/s. |
| 1575 | Drone4 | team | Flying to P05 at 5 m/s. |
| 1593 | Drone2 | team | Flying to P13 at 5 m/s. |
| 1600 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1614 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1616 | Drone1 | team | Flying to P02 at 5 m/s. |
| 1628 | Drone3 | team | Flying to P05 at 5 m/s. |
| 1645 | Drone2 | team | Holding at P13 for 30 seconds to avoid collision with Drone1. |
| 1661 | Drone4 | team | Flying to P07 at 5 m/s. |
| 1666 | Drone1 | team | Flying to P07 at 5 m/s. |
| 1677 | Drone3 | team | Holding at P05 for 30 seconds to avoid collision with Drone4. |
| 1685 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1716 | Drone1 | team | Flying to P09 at 5 m/s. |
| 1721 | Drone4 | team | Holding at P07 for 30 seconds to avoid collision with Drone3. |
| 1727 | Drone3 | team | Holding at P05 for 30 seconds to avoid collision with Drone1. |
| 1744 | Drone2 | team | Flying to P07 at 3 m/s. |
| 1766 | Drone1 | team | Flying to P13 at 5 m/s. |
| 1767 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1771 | Drone4 | team | Holding at P07 for 30 seconds to avoid collision with Drone3 at P05. |
| 1784 | Drone1 | team | Flying to P09 at 5 m/s. |
| 1802 | Drone1 | team | Flying to P02 at 5 m/s. |
| 1804 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1811 | Drone4 | team | Flying to P10 at 5 m/s. |
| 1812 | Drone2 | team | Flying to P05 at 3 m/s. |
| 1833 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1836 | Drone1 | team | Flying to P07 at 5 m/s. |
| 1839 | Drone4 | team | Flying to P07 at 5 m/s. |
| 1852 | Drone2 | team | Holding at P05 for 30 seconds to avoid collision with Drone1. |
| 1861 | Drone3 | team | Flying to P09 at 5 m/s. |
| 1867 | Drone4 | team | Flying to P09 at 5 m/s. |
| 1871 | Drone3 | team | Returning home to recharge. |
... and 970 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 13940 s in all, across 4 vehicles.

The model was asked 1394 times: 17187.7 s in all, median 13.19 s, longest 35.85 s; 11087028 tokens, the largest single choice 17416. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14725 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
