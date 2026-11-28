# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-27T19:20:20, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` True, `bid` True, `rebid` False, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:13001, Drone2 at http://127.0.0.1:13011, Drone3 at http://127.0.0.1:13041, Drone4 at http://127.0.0.1:13061.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 171 | 32 | 47 | 42 | 50 | 500 |
| P02 | 162 | 27 | 40 | 43 | 52 | 536 |
| P05 | 126 | 27 | 25 | 36 | 38 | 482 |
| P07 | 160 | 44 | 35 | 47 | 34 | 681 |
| P09 | 92 | 20 | 25 | 21 | 26 | 822 |
| P10 | 120 | 36 | 25 | 32 | 27 | 818 |
| P12 | 76 | 32 | 19 | 12 | 13 | 978 |
| P13 | 65 | 19 | 18 | 10 | 18 | 1203 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 32278 | 20.3 | 11 | 318 | 12 | 2 | 315 | 78 at 3 m/s, 170 at 5 m/s, 6 at 8 m/s |
| Drone2 | 32234 | 20.8 | 11 | 316 | 15 | 0 | 314 | 97 at 3 m/s, 156 at 5 m/s |
| Drone3 | 32541 | 21.2 | 9 | 320 | 8 | 0 | 318 | 68 at 3 m/s, 186 at 5 m/s |
| Drone4 | 36169 | 21.5 | 9 | 339 | 9 | 0 | 338 | 16 at 3 m/s, 259 at 5 m/s, 1 at 8 m/s |

## Teamwork

Of 1190 choices of a place, 68 (6 %) were of one a teammate was at or going to, 560 of one it had claimed and 630 of one only a teammate had, 992 at a height it chose. Words: 1285 to the team, 0 to one teammate.

## The opening bids

Lower: better placed, as each drone's model judged it. — : no usable bid.

| Place | Drone1 | Drone2 | Drone3 | Drone4 |
|---|---|---|---|---|
| P01 | 0.5 | 0.5 | 0.5 | 0.5 |
| P02 | 0.6 | 0.6 | 0.6 | 0.6 |
| P05 | 0.4 | 0.4 | 0.4 | 0.4 |
| P07 | 0.7 | 0.7 | 0.7 | 0.7 |
| P09 | 0.8 | 0.8 | 0.8 | 0.8 |
| P10 | 0.7 | 0.6 | 0.6 | 0.6 |
| P12 | 0.6 | 0.7 | 0.7 | 0.7 |
| P13 | 0.8 | 0.9 | 0.9 | 0.9 |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 6467 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 3139. Drones in the air are routed 10 m apart.

## What was said (1285 messages)

| At s | From | To | Text |
|---|---|---|---|
| 31 | Drone3 | team | Claiming P01, P05, P07 and taking off. |
| 42 | Drone2 | team | Claiming P02, P09, P10, P12, P13 and taking off. |
| 47 | Drone3 | team | Flying to P01 at 5 m/s. |
| 55 | Drone4 | team | Claiming P02, P09, P10 and taking off. |
| 58 | Drone2 | team | Flying to P02 at 5 m/s. |
| 65 | Drone1 | team | Claiming P07, P12, P13 and taking off. |
| 71 | Drone4 | team | Flying to P02 at 5 m/s. |
| 91 | Drone1 | team | Holding for 10 seconds to avoid collision with Drone4. |
| 107 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone4. |
| 111 | Drone1 | team | Flying to P07 at 5 m/s. |
| 127 | Drone3 | team | Flying to P05 at 5 m/s. |
| 128 | Drone2 | team | Flying to P09 at 5 m/s |
| 141 | Drone4 | team | Flying to P10 at 5 m/s. |
| 164 | Drone1 | team | Flying to P12 at 5 m/s. |
| 167 | Drone3 | team | Flying to P07 at 3 m/s. |
| 172 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone4. |
| 187 | Drone4 | team | Flying to P09 at 5 m/s. |
| 192 | Drone2 | team | Flying to P13 at 5 m/s. |
| 204 | Drone1 | team | Holding for 10 seconds to avoid collision with other drones. |
| 208 | Drone3 | team | Flying to P10 at 5 m/s. |
| 220 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone3. |
| 222 | Drone4 | team | Flying to P12 at 5 m/s. |
| 224 | Drone1 | team | Flying to P01 at 5 m/s. |
| 236 | Drone3 | team | Flying to P02 at 5 m/s. |
| 260 | Drone2 | team | Flying to P12 at 5 m/s. |
| 268 | Drone4 | team | Flying to P13 at 5 m/s. |
| 283 | Drone1 | team | Flying to P05 at 5 m/s. |
| 284 | Drone3 | team | Flying to P05 at 5 m/s. |
| 302 | Drone2 | team | Flying to P10 at 5 m/s. |
| 310 | Drone4 | team | Flying to P01 at 5 m/s. |
| 322 | Drone1 | team | Flying to P07 at 5 m/s. |
| 325 | Drone2 | team | Flying to P02 at 5 m/s. |
| 332 | Drone3 | team | Flying to P09 at 5 m/s. |
| 344 | Drone1 | team | Flying to P10 at 5 m/s. |
| 368 | Drone4 | team | Flying to P05 at 5 m/s. |
| 372 | Drone1 | team | Flying to P12 at 5 m/s. |
| 373 | Drone2 | team | Flying to P05 at 5 m/s. |
| 388 | Drone3 | team | Flying to P10 at 3 m/s. |
| 394 | Drone1 | team | Flying to P13 at 5 m/s. |
| 406 | Drone4 | team | Flying to P07 at 5 m/s. |
| 420 | Drone2 | team | Flying to P07 at 5 m/s. |
| 436 | Drone1 | team | Flying to P01 at 5 m/s. |
| 438 | Drone4 | team | Holding for 10 seconds to avoid collision. |
| 442 | Drone2 | team | Flying to P09 at 5 m/s. |
| 442 | Drone3 | team | Flying to P01 at 5 m/s. |
| 458 | Drone4 | team | Flying to P02 at 5 m/s. |
| 492 | Drone3 | team | Flying to P05 at 5 m/s. |
| 495 | Drone1 | team | Flying to P05 at 5 m/s. |
| 502 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone1. |
| 508 | Drone4 | team | Flying to P07 at 5 m/s. |
| 522 | Drone2 | team | Flying to P01 at 5 m/s. |
| 532 | Drone3 | team | Flying to P02 at 5 m/s. |
| 533 | Drone1 | team | Flying to P07 at 5 m/s. |
| 555 | Drone1 | team | Flying to P10 at 5 m/s. |
| 558 | Drone4 | team | Flying to P10 at 5 m/s. |
| 573 | Drone2 | team | Flying to P05 at 5 m/s. |
| 579 | Drone3 | team | Flying to P05 at 5 m/s. |
| 583 | Drone1 | team | Flying to P12 at 5 m/s. |
| 586 | Drone4 | team | Flying to P07 at 5 m/s. |
| 606 | Drone1 | team | Flying to P13 at 5 m/s. |
| 612 | Drone2 | team | Flying to P01 at 5 m/s. |
| 614 | Drone4 | team | Flying to P01 at 5 m/s. |
| 627 | Drone3 | team | Flying to P07 at 5 m/s. |
| 649 | Drone2 | team | Flying to P02 at 5 m/s. |
| 659 | Drone4 | team | Flying to P02 at 5 m/s. |
| 660 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone2. |
| 678 | Drone1 | team | Flying to P10 at 5 m/s. |
| 678 | Drone2 | team | Flying to P01 at 5 m/s. |
| 688 | Drone4 | team | Flying to P01 at 5 m/s. |
| 690 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone2. |
| 706 | Drone2 | team | Flying to P02 at 5 m/s. |
| 711 | Drone1 | team | Flying to P12 at 5 m/s. |
| 716 | Drone4 | team | Flying to P05 at 5 m/s. |
| 720 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone2. |
| 735 | Drone2 | team | Flying to P01 at 5 m/s. |
| 740 | Drone3 | team | Flying to P09 at 5 m/s. |
| 744 | Drone1 | team | Holding for 10 seconds to avoid collision with Drone2. |
| 754 | Drone4 | team | Flying to P07 at 5 m/s. |
| 763 | Drone2 | team | Flying to P02 at 5 m/s. |
| 764 | Drone1 | team | Flying to P07 at 5 m/s. |
| 776 | Drone4 | team | Flying to P10 at 5 m/s. |
| 791 | Drone3 | team | Flying to P01 at 5 m/s. |
| 802 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone3. |
| 804 | Drone1 | team | Holding for 10 seconds to avoid collision. |
| 804 | Drone4 | team | Flying to P12 at 5 m/s. |
| 822 | Drone2 | team | Flying to P09 at 5 m/s. |
| 824 | Drone1 | team | Flying to P05 at 5 m/s. |
| 826 | Drone4 | team | Flying to P09 at 5 m/s. |
| 843 | Drone3 | team | Flying to P02 at 5 m/s. |
| 846 | Drone1 | team | Flying to P02 at 5 m/s. |
| 866 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone4. |
| 873 | Drone3 | team | Flying to P05 at 5 m/s. |
| 882 | Drone4 | team | Holding for 10 seconds to avoid collision with Drone3. |
| 886 | Drone2 | team | Flying to P10 at 5 m/s. |
| 893 | Drone1 | team | Flying to P01 at 5 m/s. |
| 902 | Drone4 | team | Flying to P13 at 5 m/s. |
| 920 | Drone3 | team | Flying to P07 at 5 m/s. |
| 921 | Drone1 | team | Flying to P02 at 5 m/s. |
| 930 | Drone4 | team | Holding for 10 seconds to avoid collision with Drone1. |
| 931 | Drone2 | team | Holding for 20 seconds to avoid collision with Drone3. |
| 943 | Drone3 | team | Flying to P05 at 5 m/s. |
| 950 | Drone1 | team | Flying to P01 at 5 m/s. |
| 950 | Drone4 | team | Flying to P01 at 5 m/s. |
| 961 | Drone2 | team | Flying to P07 at 5 m/s. |
| 966 | Drone3 | team | Flying to P02 at 5 m/s. |
| 978 | Drone1 | team | Flying to P05 at 5 m/s. |
| 989 | Drone2 | team | Flying to P12 at 5 m/s. |
| 1008 | Drone4 | team | Flying to P07 at 5 m/s. |
| 1014 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1019 | Drone2 | team | Flying to P13 at 5 m/s. |
| 1027 | Drone1 | team | Holding for 10 seconds to avoid collision. |
| 1057 | Drone1 | team | Holding for 10 seconds to avoid collision with Drone3. |
| 1064 | Drone4 | team | Holding for 10 seconds to avoid collision with Drone3. |
| 1066 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1071 | Drone2 | team | Holding for 20 seconds to avoid collision with Drone3. |
| 1077 | Drone1 | team | Flying to P01 at 5 m/s. |
| 1084 | Drone4 | team | Flying to P09 at 5 m/s. |
| 1101 | Drone2 | team | Flying to P05 at 5 m/s. |
| 1116 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1124 | Drone1 | team | Holding for 30 seconds to avoid collision with Drone2. |
| 1133 | Drone4 | team | Flying to P10 at 5 m/s. |
| 1158 | Drone2 | team | Flying to P02 at 5 m/s. |
| 1164 | Drone1 | team | Flying to P07 at 3 m/s. |
| 1166 | Drone3 | team | Flying to P09 at 5 m/s. |
| 1168 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1205 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1214 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1216 | Drone3 | team | Flying to P10 at 3 m/s. |
| 1234 | Drone2 | team | Flying to P02 at 5 m/s. |
| 1236 | Drone1 | team | Flying to P12 at 5 m/s. |
| 1243 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1262 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1266 | Drone1 | team | Flying to P13 at 5 m/s. |
| 1267 | Drone3 | team | Flying to P12 at 5 m/s. |
| 1271 | Drone4 | team | Flying to P05 at 5 m/s. |
| 1291 | Drone2 | team | Flying to P02 at 5 m/s. |
| 1300 | Drone3 | team | Holding for 10 seconds due to blocked route to P10. |
| 1308 | Drone1 | team | Flying to P09 at 5 m/s. |
| 1318 | Drone4 | team | Flying to P07 at 5 m/s. |
| 1319 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1320 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1326 | Drone1 | team | Flying to P01 at 5 m/s. |
| 1348 | Drone2 | team | Flying to P02 at 5 m/s. |
| 1350 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone3 at P07. |
| 1360 | Drone3 | team | Holding for 10 seconds due to blocked route to P02. |
| 1378 | Drone1 | team | Flying to P05 at 5 m/s. |
| 1380 | Drone3 | team | Flying to P10 at 5 m/s. |
| 1380 | Drone4 | team | Flying to P10 at 5 m/s. |
| 1386 | Drone2 | team | Holding for 30 seconds due to blocked route to P09. |
| 1408 | Drone3 | team | Flying to P12 at 5 m/s. |
| 1408 | Drone4 | team | Flying to P12 at 3 m/s. |
| 1415 | Drone1 | team | Flying to P07 at 5 m/s. |
| 1426 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1430 | Drone3 | team | Flying to P13 at 5 m/s. |
| 1437 | Drone1 | team | Flying to P05 at 5 m/s. |
| 1439 | Drone4 | team | Flying to P13 at 5 m/s. |
| 1455 | Drone2 | team | Flying to P02 at 5 m/s. |
| 1459 | Drone1 | team | Flying to P02 at 5 m/s. |
| 1472 | Drone3 | team | Flying to P09 at 5 m/s. |
| 1481 | Drone4 | team | Flying to P09 at 5 m/s. |
| 1483 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1499 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1500 | Drone3 | team | Holding for 30 seconds due to blocked route to P01. |
| 1506 | Drone1 | team | Flying to P10 at 5 m/s. |
| 1512 | Drone2 | team | Flying to P05 at 5 m/s. |
| 1540 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1550 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1550 | Drone2 | team | Flying to P07 at 5 m/s. |
| 1552 | Drone1 | team | Flying to P07 at 5 m/s. |
| 1575 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1579 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1580 | Drone1 | team | Flying to P12 at 5 m/s. |
| 1582 | Drone2 | team | Holding for 30 seconds due to blocked route to P10. |
| 1603 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1607 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1610 | Drone1 | team | Flying to P13 at 5 m/s. |
| 1632 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1632 | Drone2 | team | Holding for 30 seconds due to blocked route to P10. |
| 1636 | Drone4 | team | Flying to P05 at 5 m/s. |
| 1652 | Drone1 | team | Flying to P09 at 5 m/s. |
| 1660 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1670 | Drone1 | team | Flying to P02 at 5 m/s. |
| 1672 | Drone2 | team | Flying to P10 at 5 m/s. |
| 1683 | Drone4 | team | Flying to P07 at 5 m/s. |
| 1689 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1705 | Drone1 | team | Flying to P01 at 5 m/s. |
| 1710 | Drone2 | team | Holding for 30 seconds due to blocked route to P12. |
| 1715 | Drone4 | team | Holding for 30 seconds due to blocked route to P01. |
| 1733 | Drone1 | team | Flying to P05 at 5 m/s. |
| 1739 | Drone3 | team | Flying to P05 at 5 m/s. |
| 1750 | Drone2 | team | Flying to P12 at 5 m/s. |
| 1755 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1761 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1771 | Drone1 | team | Flying to P07 at 5 m/s. |
| 1773 | Drone2 | team | Flying to P13 at 5 m/s. |
| 1793 | Drone1 | team | Flying to P02 at 5 m/s. |
| 1798 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1808 | Drone3 | team | Returning home to charge due to low battery |
| 1810 | Drone4 | team | Holding for 30 seconds due to blocked route to P02. |
| 1815 | Drone2 | team | Flying to P09 at 5 m/s. |
... and 1085 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 14870 s in all, across 4 vehicles.

The model was asked 1487 times: 18641.5 s in all, median 13.28 s, longest 35.09 s; 11724415 tokens, the largest single choice 17442. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14526 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
