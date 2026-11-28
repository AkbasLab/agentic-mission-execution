# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-27T22:49:56, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` True, `bid` True, `rebid` False, `bid_anytime` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:13001, Drone2 at http://127.0.0.1:13011, Drone3 at http://127.0.0.1:13041, Drone4 at http://127.0.0.1:13061.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 165 | 35 | 40 | 52 | 38 | 281 |
| P02 | 137 | 32 | 30 | 39 | 36 | 478 |
| P05 | 106 | 20 | 26 | 33 | 27 | 518 |
| P07 | 150 | 37 | 37 | 38 | 38 | 505 |
| P09 | 106 | 18 | 36 | 24 | 28 | 674 |
| P10 | 138 | 40 | 30 | 29 | 39 | 552 |
| P12 | 99 | 34 | 24 | 15 | 26 | 862 |
| P13 | 88 | 16 | 33 | 19 | 20 | 830 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 32374 | 21.3 | 8 | 322 | 7 | 0 | 320 | 34 at 3 m/s, 208 at 5 m/s, 1 at 8 m/s |
| Drone2 | 34203 | 21.1 | 10 | 343 | 11 | 2 | 339 | 9 at 3 m/s, 258 at 5 m/s, 1 at 8 m/s |
| Drone3 | 33171 | 21.5 | 11 | 345 | 9 | 0 | 342 | 6 at 3 m/s, 258 at 5 m/s |
| Drone4 | 33399 | 21.4 | 8 | 342 | 7 | 0 | 341 | 8 at 3 m/s, 253 at 5 m/s, 1 at 8 m/s |

## Teamwork

Of 1255 choices of a place, 135 (11 %) were of one a teammate was at or going to, 612 of one it had claimed and 643 of one only a teammate had, 1011 at a height it chose. Words: 1342 to the team, 0 to one teammate.

## The opening bids

Lower: better placed, as each drone's model judged it. — : no usable bid.

| Place | Drone1 | Drone2 | Drone3 | Drone4 |
|---|---|---|---|---|
| P01 | 0.5 | 0.5 | 0.5 | 0.5 |
| P02 | 0.7 | 0.6 | 0.6 | 0.6 |
| P05 | 0.3 | 0.4 | 0.4 | 0.4 |
| P07 | 0.6 | 0.7 | 0.7 | 0.7 |
| P09 | 0.9 | 0.8 | 0.8 | 0.8 |
| P10 | 0.8 | 0.7 | 0.7 | 0.7 |
| P12 | 0.85 | 0.6 | 0.6 | 0.6 |
| P13 | 0.95 | 0.8 | 0.8 | 0.8 |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 11457 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 3192. Drones in the air are routed 10 m apart.

## What was said (1342 messages)

| At s | From | To | Text |
|---|---|---|---|
| 31 | Drone3 | team | Claiming P01, P05, P07. Taking off. |
| 42 | Drone2 | team | Claiming P02, P09, P10, P12, P13. Taking off. |
| 47 | Drone3 | team | Flying to P01 at 5 m/s. |
| 55 | Drone4 | team | Claiming P05, P07, P09. Taking off. |
| 58 | Drone2 | team | Flying to P02 at 5 m/s. |
| 65 | Drone1 | team | Claiming P02, P10, P12. Taking off. |
| 71 | Drone4 | team | Flying to P05 at 5 m/s. |
| 91 | Drone1 | team | Holding for 10 seconds due to blocked route to P07. |
| 97 | Drone3 | team | Flying to P07 at 5 m/s. |
| 110 | Drone4 | team | Flying to P07 at 5 m/s, avoiding Drone3. |
| 111 | Drone1 | team | Flying to P02 at 5 m/s. |
| 128 | Drone2 | team | Flying to P09 at 5 m/s. |
| 138 | Drone4 | team | Flying to P10 at 5 m/s. |
| 153 | Drone3 | team | Holding for 10 seconds due to blocked route to P10. |
| 166 | Drone4 | team | Flying to P12 at 5 m/s. |
| 172 | Drone2 | team | Flying to P13 at 5 m/s, avoiding Drone4. |
| 173 | Drone3 | team | Flying to P10 at 5 m/s, avoiding Drone4. |
| 183 | Drone1 | team | Flying to P07 at 5 m/s, avoiding blocked route to P10 |
| 199 | Drone4 | team | Holding for 10 seconds due to blocked route to P07. |
| 200 | Drone2 | team | Holding for 10 seconds due to blocked route to P12. |
| 202 | Drone3 | team | Flying to P12 at 5 m/s. |
| 219 | Drone4 | team | Flying to P01 at 5 m/s. |
| 220 | Drone2 | team | Flying to P10 at 5 m/s. |
| 224 | Drone3 | team | Flying to P09 at 5 m/s. |
| 233 | Drone1 | team | Flying to P10 at 3 m/s, avoiding blocked route. |
| 256 | Drone2 | team | Flying to P12 at 5 m/s. |
| 270 | Drone3 | team | Flying to P13 at 5 m/s |
| 276 | Drone1 | team | Flying to P12 at 5 m/s. |
| 278 | Drone4 | team | Flying to P02 at 5 m/s. |
| 278 | Drone2 | team | Flying to P07 at 5 m/s. |
| 288 | Drone3 | team | Flying to P05 at 5 m/s. |
| 308 | Drone2 | team | Flying to P05 at 5 m/s. |
| 317 | Drone4 | team | Holding for 10 seconds due to blocked route to P09. |
| 330 | Drone2 | team | Flying to P01 at 5 m/s. |
| 341 | Drone1 | team | Flying to P07 at 5 m/s. |
| 347 | Drone4 | team | Holding for 10 seconds due to blocked route to P01. |
| 355 | Drone3 | team | Holding for 10 seconds due to blocked route to P07. |
| 377 | Drone4 | team | Holding for 30 seconds due to blocked route to P09. |
| 378 | Drone2 | team | Holding for 10 seconds due to blocked route to P09. |
| 385 | Drone3 | team | Holding for 10 seconds due to blocked route to P07. |
| 392 | Drone1 | team | Flying to P10 at 5 m/s. |
| 398 | Drone2 | team | Flying to P09 at 5 m/s. |
| 405 | Drone3 | team | Flying to P07 at 5 m/s. |
| 420 | Drone1 | team | Flying to P12 at 5 m/s. |
| 427 | Drone4 | team | Holding for 10 seconds due to blocked route to P07. |
| 427 | Drone3 | team | Flying to P01 at 5 m/s. |
| 442 | Drone1 | team | Flying to P13 at 5 m/s. |
| 447 | Drone4 | team | Flying to P07 at 5 m/s. |
| 450 | Drone2 | team | Flying to P13 at 5 m/s. |
| 468 | Drone2 | team | Flying to P02 at 5 m/s. |
| 472 | Drone3 | team | Flying to P02 at 5 m/s. |
| 484 | Drone1 | team | Flying to P01 at 5 m/s. |
| 497 | Drone4 | team | Flying to P05 at 5 m/s. |
| 501 | Drone3 | team | Flying to P05 at 5 m/s. |
| 519 | Drone4 | team | Flying to P07 at 5 m/s. |
| 520 | Drone2 | team | Holding for 10 seconds due to blocked route to P07. |
| 548 | Drone3 | team | Flying to P09 at 5 m/s. |
| 550 | Drone2 | team | Holding for 10 seconds due to blocked route to P10. |
| 551 | Drone4 | team | Holding for 20 seconds due to blocked route to P10. |
| 553 | Drone1 | team | Holding for 10 seconds due to blocked route to P09. |
| 570 | Drone2 | team | Flying to P10 at 5 m/s. |
| 573 | Drone1 | team | Flying to P09 at 3 m/s, avoiding blocked route. |
| 581 | Drone4 | team | Flying to P10 at 5 m/s. |
| 611 | Drone4 | team | Flying to P12 at 5 m/s. |
| 613 | Drone3 | team | Holding for 10 seconds due to blocked route to P10. |
| 616 | Drone2 | team | Flying to P12 at 5 m/s. |
| 633 | Drone4 | team | Flying to P13 at 5 m/s. |
| 638 | Drone2 | team | Flying to P13 at 5 m/s. |
| 643 | Drone3 | team | Holding for 10 seconds due to blocked route to P10. |
| 656 | Drone1 | team | Flying to P10 at 5 m/s. |
| 673 | Drone3 | team | Holding for 30 seconds due to blocked route to P10. |
| 675 | Drone4 | team | Flying to P01 at 5 m/s. |
| 680 | Drone2 | team | Flying to P01 at 5 m/s. |
| 691 | Drone1 | team | Flying to P12 at 5 m/s. |
| 713 | Drone3 | team | Flying to P13 at 5 m/s. |
| 723 | Drone1 | team | Holding for 10 seconds due to blocked route to P02. |
| 734 | Drone4 | team | Flying to P02 at 5 m/s. |
| 739 | Drone2 | team | Flying to P07 at 5 m/s. |
| 741 | Drone3 | team | Holding for 30 seconds due to blocked route to P10. |
| 743 | Drone1 | team | Flying to P02 at 5 m/s. |
| 762 | Drone4 | team | Flying to P05 at 5 m/s. |
| 781 | Drone3 | team | Flying to P09 at 5 m/s. |
| 784 | Drone2 | team | Flying to P05 at 5 m/s. |
| 801 | Drone1 | team | Flying to P07 at 5 m/s. |
| 809 | Drone3 | team | Holding for 30 seconds due to blocked route to P10. |
| 809 | Drone4 | team | Flying to P07 at 5 m/s. |
| 816 | Drone2 | team | Holding for 30 seconds due to blocked route to P07. |
| 831 | Drone4 | team | Flying to P10 at 5 m/s. |
| 849 | Drone3 | team | Flying to P10 at 5 m/s. |
| 851 | Drone1 | team | Flying to P01 at 5 m/s. |
| 856 | Drone2 | team | Flying to P09 at 5 m/s. |
| 859 | Drone4 | team | Flying to P12 at 5 m/s. |
| 882 | Drone4 | team | Flying to P13 at 5 m/s. |
| 886 | Drone3 | team | Flying to P12 at 5 m/s. |
| 897 | Drone1 | team | Flying to P05 at 5 m/s. |
| 908 | Drone3 | team | Flying to P01 at 5 m/s. |
| 921 | Drone2 | team | Holding for 30 seconds due to blocked route to P01. |
| 924 | Drone4 | team | Flying to P02 at 5 m/s. |
| 934 | Drone1 | team | Flying to P07 at 5 m/s. |
| 966 | Drone4 | team | Flying to P05 at 5 m/s. |
| 966 | Drone1 | team | Holding for 30 seconds due to blocked route to P10. |
| 968 | Drone3 | team | Flying to P05 at 5 m/s. |
| 971 | Drone2 | team | Holding for 30 seconds due to blocked route to P10. |
| 1005 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1013 | Drone4 | team | Flying to P07 at 5 m/s. |
| 1016 | Drone1 | team | Holding for 30 seconds due to blocked route to P10. |
| 1021 | Drone2 | team | Flying to P13 at 5 m/s to avoid blocked route to P01. |
| 1039 | Drone2 | team | Flying to P02 at 5 m/s. |
| 1045 | Drone4 | team | Holding for 30 seconds due to blocked route to P10. |
| 1053 | Drone3 | team | Holding for 30 seconds due to blocked route to P02. |
| 1056 | Drone1 | team | Flying to P05 at 5 m/s. |
| 1078 | Drone1 | team | Flying to P07 at 5 m/s. |
| 1085 | Drone4 | team | Flying to P10 at 8 m/s. |
| 1091 | Drone2 | team | Holding for 30 seconds due to blocked route to P10. |
| 1093 | Drone3 | team | Flying to P05 at 5 m/s. |
| 1107 | Drone4 | team | Flying to P12 at 5 m/s. |
| 1110 | Drone1 | team | Holding for 30 seconds due to blocked route to P10. |
| 1130 | Drone4 | team | Flying to P13 at 5 m/s. |
| 1131 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1140 | Drone3 | team | Holding for 30 seconds due to blocked route to P07. |
| 1159 | Drone2 | team | Flying to P10 at 5 m/s. |
| 1160 | Drone1 | team | Holding for 30 seconds due to blocked route to P10. |
| 1180 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1182 | Drone4 | team | Holding for 30 seconds due to blocked route to P09. |
| 1208 | Drone2 | team | Flying to P12 at 5 m/s. |
| 1210 | Drone1 | team | Holding for 30 seconds due to blocked route to P10. |
| 1214 | Drone3 | team | Holding for 30 seconds due to blocked route to P10. |
| 1222 | Drone4 | team | Flying to P09 at 5 m/s. |
| 1233 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1240 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1250 | Drone1 | team | Flying to P10 at 5 m/s. |
| 1254 | Drone3 | team | Flying to P10 at 5 m/s. |
| 1278 | Drone1 | team | Flying to P12 at 5 m/s. |
| 1282 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1291 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1292 | Drone2 | team | Flying to P07 at 5 m/s. |
| 1301 | Drone1 | team | Flying to P10 at 5 m/s. |
| 1320 | Drone4 | team | Flying to P05 at 5 m/s. |
| 1323 | Drone1 | team | Flying to P07 at 5 m/s. |
| 1330 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1338 | Drone2 | team | Flying to P09 at 5 m/s. |
| 1351 | Drone1 | team | Flying to P02 at 5 m/s. |
| 1359 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1367 | Drone4 | team | Flying to P07 at 5 m/s. |
| 1387 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1388 | Drone2 | team | Flying to P13 at 5 m/s. |
| 1389 | Drone4 | team | Flying to P10 at 5 m/s. |
| 1401 | Drone1 | team | Flying to P09 at 5 m/s. |
| 1406 | Drone2 | team | Flying to P12 at 5 m/s. |
| 1416 | Drone3 | team | Flying to P05 at 5 m/s. |
| 1417 | Drone4 | team | Flying to P12 at 5 m/s. |
| 1436 | Drone1 | team | Flying to P01 at 5 m/s. |
| 1439 | Drone4 | team | Flying to P13 at 5 m/s. |
| 1454 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1458 | Drone2 | team | Holding for 15 seconds to avoid collision with Drone3. |
| 1483 | Drone2 | team | Flying to P10 at 5 m/s. |
| 1486 | Drone3 | team | Holding for 30 seconds due to blocked route to P10. |
| 1487 | Drone1 | team | Flying to P05 at 5 m/s. |
| 1491 | Drone4 | team | Holding for 15 seconds to avoid collision with Drone1. |
| 1505 | Drone2 | team | Flying to P09 at 5 m/s. |
| 1516 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1525 | Drone1 | team | Flying to P07 at 5 m/s. |
| 1526 | Drone3 | team | Flying to P10 at 5 m/s. |
| 1540 | Drone2 | team | Flying to P13 at 5 m/s. |
| 1554 | Drone3 | team | Flying to P12 at 5 m/s. |
| 1557 | Drone1 | team | Holding for 10 seconds to avoid collision with Drone4. |
| 1558 | Drone2 | team | Flying to P09 at 5 m/s. |
| 1575 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1577 | Drone1 | team | Flying to P10 at 5 m/s. |
| 1579 | Drone3 | team | Flying to P13 at 5 m/s. |
| 1586 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone4. |
| 1603 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1605 | Drone1 | team | Flying to P12 at 5 m/s. |
| 1621 | Drone3 | team | Flying to P09 at 5 m/s. |
| 1627 | Drone1 | team | Flying to P10 at 5 m/s. |
| 1632 | Drone4 | team | Flying to P05 at 5 m/s. |
| 1636 | Drone2 | team | Holding for 30 seconds to wait for a clear route to P10. |
| 1639 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1650 | Drone1 | team | Flying to P07 at 5 m/s. |
| 1673 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1679 | Drone4 | team | Holding for 30 seconds to avoid collision with Drone1 at P07. |
| 1686 | Drone2 | team | Holding for 30 seconds to wait for a clear route to P10. |
| 1688 | Drone1 | team | Holding for 30 seconds to avoid collision with Drone3. |
| 1702 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1719 | Drone4 | team | Flying to P09 at 5 m/s. |
| 1726 | Drone2 | team | Flying to P13 at 5 m/s. |
| 1730 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1738 | Drone1 | team | Holding for 30 seconds to avoid collision with Drone4. |
| 1746 | Drone2 | team | Flying to P10 at 5 m/s. |
| 1759 | Drone3 | team | Flying to P05 at 5 m/s. |
| 1774 | Drone4 | team | Flying to P10 at 5 m/s. |
| 1778 | Drone1 | team | Flying to P12 at 5 m/s. |
| 1782 | Drone2 | team | Flying to P12 at 5 m/s. |
| 1796 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1804 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1808 | Drone1 | team | Flying to P01 at 5 m/s to avoid collision with Drone4. |
| 1809 | Drone4 | team | Flying to P13 at 5 m/s. |
| 1818 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1842 | Drone4 | team | Flying to P09 at 5 m/s. |
| 1860 | Drone4 | team | Flying to P10 at 5 m/s. |
... and 1142 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 16040 s in all, across 4 vehicles.

The model was asked 1604 times: 19801.8 s in all, median 13.25 s, longest 35.61 s; 12944819 tokens, the largest single choice 17695. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14708 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
