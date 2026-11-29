# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-28T12:57:59, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` True, `bid` True, `rebid` False, `bid_anytime` False, `bid_arrival` True, `speed_table` True, `bid_from_table` True, `refusal_options` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:13101, Drone2 at http://127.0.0.1:13111, Drone3 at http://127.0.0.1:13141, Drone4 at http://127.0.0.1:13161.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 146 | 40 | 30 | 47 | 29 | 443 |
| P02 | 133 | 42 | 34 | 33 | 24 | 519 |
| P05 | 171 | 29 | 32 | 49 | 61 | 812 |
| P07 | 251 | 47 | 45 | 73 | 86 | 785 |
| P09 | 241 | 64 | 76 | 52 | 49 | 840 |
| P10 | 126 | 32 | 23 | 33 | 38 | 868 |
| P12 | 83 | 25 | 19 | 17 | 22 | 1181 |
| P13 | 210 | 54 | 65 | 47 | 44 | 916 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 32593 | 21.4 | 15 | 466 | 18 | 0 | 433 | 4 at 3 m/s, 72 at 5 m/s, 278 at 8 m/s |
| Drone2 | 31527 | 21.0 | 19 | 491 | 21 | 2 | 463 | 4 at 3 m/s, 47 at 5 m/s, 299 at 8 m/s |
| Drone3 | 34426 | 21.3 | 21 | 501 | 32 | 0 | 470 | 15 at 3 m/s, 84 at 5 m/s, 291 at 8 m/s |
| Drone4 | 34122 | 21.4 | 18 | 499 | 20 | 0 | 464 | 5 at 3 m/s, 51 at 5 m/s, 328 at 8 m/s |

## Teamwork

Of 1816 choices of a place, 227 (12 %) were of one a teammate was at or going to, 928 of one it had claimed and 888 of one only a teammate had, 820 at a height it chose. Words: 1830 to the team, 0 to one teammate.

## The opening bids

Lower: better placed, as each drone's model judged it. — : no usable bid.

| Place | Drone1 | Drone2 | Drone3 | Drone4 |
|---|---|---|---|---|
| P01 | 28.3 | 28.2 | 28.2 | 43 |
| P02 | 41.7 | 41.4 | 41.1 | 63.2 |
| P05 | 23.6 | 23.8 | 23.9 | 32.6 |
| P07 | 27.5 | 27.1 | 26.7 | 40.3 |
| P09 | 52 | 52.3 | 52.6 | 78.7 |
| P10 | 37.1 | 37.3 | 37.5 | 56 |
| P12 | 41.6 | 41.2 | 40.8 | 61.9 |
| P13 | 52.4 | 52.6 | 52.9 | 80.2 |

## Bids changed in a reply

Each drone's model changed its bid when it judged it should: how often, and its last bid.

| Drone | Bids changed | First at s | Last bid |
|---|---|---|---|
| Drone1 | 399 | 201 | P01 34.8, P02 38.3, P05 22.4, P07 13, P09 23.7, P10 8.4, P12 0, P13 20.6 |
| Drone2 | 417 | 118 | P01 34.8, P02 27.1, P05 22.4, P07 4, P09 26.6, P10 11.8, P12 13.3, P13 27.2 |
| Drone3 | 421 | 72 | P01 0, P02 34.8, P05 22.4, P07 13, P09 23.7, P10 8.4, P12 0, P13 20.6 |
| Drone4 | 420 | 100 | P01 28.9, P02 17.3, P05 34.4, P07 27.1, P09 2.6, P10 16.3, P12 24.5, P13 6.3 |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone3 and Drone4, at 7444 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 6166. Drones in the air are routed 10 m apart.

## What was said (1830 messages)

| At s | From | To | Text |
|---|---|---|---|
| 31 | Drone3 | team | Claiming P01, P05, P07. Taking off. |
| 42 | Drone2 | team | Claiming P02, P09, P10, P12, P13. Taking off. |
| 47 | Drone3 | team | Flying to P01 at 8 m/s. |
| 55 | Drone4 | team | Claiming P05, P07, P09. Taking off. |
| 58 | Drone2 | team | Flying to P02 at 5 m/s. |
| 65 | Drone1 | team | Claiming P02, P10, P12. Taking off. |
| 71 | Drone4 | team | Flying to P05 at 5 m/s. |
| 82 | Drone3 | team | Flying to P07 at 8 m/s. |
| 91 | Drone1 | team | Holding for 10 seconds due to blocked route to P07. |
| 110 | Drone4 | team | Flying to P07 at 8 m/s. |
| 121 | Drone1 | team | Holding for 10 seconds due to blocked route to P10. |
| 125 | Drone3 | team | Flying to P10 at 8 m/s. |
| 128 | Drone2 | team | Flying to P09 at 5 m/s. |
| 131 | Drone4 | team | Flying to P09 at 8 m/s. |
| 141 | Drone1 | team | Flying to P02 at 5 m/s. |
| 146 | Drone3 | team | Flying to P07 at 8 m/s. |
| 162 | Drone2 | team | Flying to P13 at 8 m/s. |
| 168 | Drone3 | team | Flying to P05 at 8 m/s. |
| 186 | Drone3 | team | Flying to P07 at 8 m/s. |
| 187 | Drone2 | team | Holding for 10 seconds due to blocked route to P10. |
| 214 | Drone3 | team | Flying to P05 at 8 m/s, using the 28 m layer. |
| 217 | Drone2 | team | Holding for 10 seconds due to blocked route to P10. |
| 219 | Drone4 | team | Flying to P13 at 8 m/s. |
| 221 | Drone1 | team | Holding for 10 seconds due to blocked route to P09. |
| 237 | Drone2 | team | Flying to P10 at 8 m/s. |
| 241 | Drone1 | team | Flying to P09 at 5 m/s. |
| 242 | Drone3 | team | Flying to P01 at 8 m/s. |
| 259 | Drone4 | team | Flying to P01 at 5 m/s, using the 28 m layer. |
| 262 | Drone2 | team | Flying to P12 at 8 m/s. |
| 280 | Drone3 | team | Flying to P02 at 8 m/s, using the 28 m layer. |
| 286 | Drone1 | team | Holding for 10 seconds due to blocked route to P13. |
| 290 | Drone2 | team | Holding for 10 seconds due to blocked route to P07. |
| 306 | Drone1 | team | Flying to P13 at 8 m/s. |
| 310 | Drone2 | team | Flying to P07 at 8 m/s. |
| 313 | Drone3 | team | Holding for 10 seconds due to blocked route to P09. |
| 321 | Drone1 | team | Flying to P09 at 5 m/s. |
| 333 | Drone2 | team | Flying to P05 at 8 m/s. |
| 340 | Drone1 | team | Flying to P13 at 8 m/s. |
| 343 | Drone3 | team | Flying to P05 at 8 m/s. |
| 355 | Drone1 | team | Flying to P09 at 8 m/s. |
| 360 | Drone4 | team | Flying to P07 at 8 m/s. |
| 371 | Drone1 | team | Flying to P13 at 8 m/s. |
| 377 | Drone3 | team | Flying to P07 at 8 m/s, using the 38 m layer. |
| 386 | Drone1 | team | Flying to P09 at 8 m/s. |
| 392 | Drone4 | team | Flying to P05 at 8 m/s, using the 28 m layer. |
| 397 | Drone2 | team | Holding for 10 seconds due to blocked route to P12. |
| 408 | Drone3 | team | Flying to P05 at 8 m/s, using the 38 m layer. |
| 412 | Drone1 | team | Holding for 10 seconds due to blocked route to P13. |
| 417 | Drone2 | team | Flying to P12 at 8 m/s. |
| 419 | Drone4 | team | Flying to P07 at 8 m/s, using the 28 m layer. |
| 436 | Drone2 | team | Flying to P10 at 8 m/s. |
| 442 | Drone1 | team | Flying to P13 at 3 m/s, using the 28 m layer. |
| 447 | Drone4 | team | Flying to P10 at 5 m/s, using the 28 m layer. |
| 454 | Drone2 | team | Flying to P12 at 8 m/s. |
| 469 | Drone3 | team | Flying to P09 at 8 m/s, using the 28 m layer. |
| 472 | Drone2 | team | Flying to P07 at 8 m/s. |
| 475 | Drone4 | team | Flying to P07 at 8 m/s, using the 28 m layer. |
| 475 | Drone1 | team | Holding for 10 seconds due to blocked route to P09. |
| 496 | Drone4 | team | Flying to P05 at 8 m/s, using the 28 m layer. |
| 496 | Drone3 | team | Flying to P01 at 8 m/s, using the 28 m layer. |
| 505 | Drone2 | team | Flying to P05 at 8 m/s, using the 38 m layer. |
| 505 | Drone1 | team | Flying to P09 at 3 m/s, using the 38 m layer. |
| 532 | Drone2 | team | Flying to P07 at 8 m/s, using the 38 m layer. |
| 542 | Drone1 | team | Flying to P13 at 8 m/s, using the 38 m layer. |
| 553 | Drone4 | team | Flying to P10 at 8 m/s, using the 28 m layer. |
| 557 | Drone1 | team | Flying to P09 at 8 m/s, using the 38 m layer. |
| 560 | Drone2 | team | Flying to P05 at 8 m/s, using the 38 m layer. |
| 572 | Drone1 | team | Flying to P13 at 8 m/s, using the 38 m layer. |
| 574 | Drone3 | team | Holding for 10 seconds due to blocked route to P09. |
| 582 | Drone4 | team | Holding for 10 seconds due to blocked route to P07. |
| 587 | Drone2 | team | Flying to P01 at 8 m/s, using the 38 m layer. |
| 594 | Drone3 | team | Flying to P09 at 8 m/s, using the 28 m layer. |
| 597 | Drone1 | team | Holding for 10 seconds due to blocked route to P09. |
| 602 | Drone4 | team | Flying to P07 at 8 m/s, using the 28 m layer. |
| 625 | Drone2 | team | Flying to P02 at 5 m/s, using the 38 m layer. |
| 627 | Drone1 | team | Holding for 10 seconds due to blocked route to P10. |
| 630 | Drone3 | team | Holding for 10 seconds due to blocked route to P13. |
| 633 | Drone4 | team | Holding for 10 seconds due to blocked route to P10. |
| 650 | Drone3 | team | Flying to P13 at 8 m/s, using the 28 m layer. |
| 653 | Drone4 | team | Flying to P05 at 8 m/s, using the 28 m layer. |
| 653 | Drone2 | team | Flying to P09 at 8 m/s, using the 38 m layer. |
| 657 | Drone1 | team | Holding for 10 seconds due to blocked route to P10. |
| 675 | Drone3 | team | Holding for 10 seconds due to blocked route to P10. |
| 679 | Drone2 | team | Flying to P07 at 8 m/s, using the 38 m layer. |
| 687 | Drone1 | team | Flying to P12 at 8 m/s, using the 38 m layer. |
| 695 | Drone3 | team | Flying to P09 at 8 m/s, using the 28 m layer. |
| 710 | Drone3 | team | Flying to P13 at 8 m/s, using the 28 m layer. |
| 714 | Drone2 | team | Flying to P09 at 8 m/s, using the 38 m layer. |
| 718 | Drone4 | team | Holding for 10 seconds due to blocked route to P12. |
| 725 | Drone3 | team | Flying to P09 at 8 m/s, using the 28 m layer. |
| 727 | Drone1 | team | Holding for 10 seconds due to blocked route to P10. |
| 740 | Drone3 | team | Flying to P13 at 8 m/s, using the 28 m layer. |
| 749 | Drone2 | team | Flying to P13 at 8 m/s, using the 38 m layer. |
| 757 | Drone1 | team | Holding for 10 seconds due to blocked route to P10. |
| 764 | Drone2 | team | Flying to P09 at 8 m/s, using the 38 m layer. |
| 765 | Drone3 | team | Holding for 10 seconds due to blocked route to P09. |
| 777 | Drone1 | team | Flying to P07 at 8 m/s, using the 38 m layer. |
| 778 | Drone4 | team | Holding for 10 seconds due to blocked route to P12. |
| 789 | Drone2 | team | Holding for 10 seconds due to blocked route to P07. |
| 795 | Drone3 | team | Flying to P09 at 8 m/s, using the 28 m layer. |
| 808 | Drone4 | team | Holding for 10 seconds due to blocked route to P12. |
| 809 | Drone2 | team | Flying to P13 at 8 m/s, using the 38 m layer. |
| 809 | Drone1 | team | Flying to P05 at 8 m/s, using the 38 m layer. |
| 810 | Drone3 | team | Flying to P13 at 8 m/s, using the 28 m layer. |
| 828 | Drone4 | team | Flying to P12 at 8 m/s, using the 38 m layer. |
| 834 | Drone2 | team | Holding for 10 seconds due to blocked route to P09. |
| 835 | Drone3 | team | Holding for 10 seconds due to blocked route to P09. |
| 837 | Drone1 | team | Flying to P01 at 8 m/s, using the 38 m layer. |
| 847 | Drone4 | team | Flying to P07 at 8 m/s, using the 28 m layer. |
| 855 | Drone3 | team | Flying to P09 at 8 m/s, using the 28 m layer. |
| 864 | Drone2 | team | Holding for 10 seconds due to blocked route to P09. |
| 870 | Drone4 | team | Flying to P10 at 5 m/s, using the 28 m layer. |
| 870 | Drone3 | team | Flying to P13 at 8 m/s, using the 28 m layer. |
| 874 | Drone1 | team | Flying to P02 at 8 m/s, using the 38 m layer. |
| 884 | Drone2 | team | Flying to P09 at 8 m/s, using the 38 m layer. |
| 885 | Drone3 | team | Flying to P09 at 8 m/s, using the 28 m layer. |
| 896 | Drone1 | team | Flying to P10 at 8 m/s, using the 38 m layer. |
| 898 | Drone4 | team | Flying to P12 at 8 m/s, using the 38 m layer. |
| 899 | Drone2 | team | Flying to P13 at 8 m/s, using the 38 m layer. |
| 900 | Drone3 | team | Flying to P13 at 8 m/s, using the 28 m layer. |
| 924 | Drone2 | team | Holding for 10 seconds due to blocked route to P09. |
| 925 | Drone3 | team | Holding for 10 seconds due to blocked route to P09. |
| 927 | Drone4 | team | Holding for 10 seconds due to blocked route to P13. |
| 938 | Drone1 | team | Holding for 10 seconds due to blocked route to P12. |
| 947 | Drone4 | team | Flying to P07 at 8 m/s, using the 28 m layer. |
| 954 | Drone2 | team | Holding for 10 seconds due to blocked route to P09. |
| 955 | Drone3 | team | Holding for 10 seconds due to blocked route to P09. |
| 958 | Drone1 | team | Flying to P12 at 8 m/s, using the 38 m layer. |
| 981 | Drone4 | team | Holding for 10 seconds due to blocked route to P10. |
| 984 | Drone2 | team | Holding for 10 seconds due to blocked route to P09. |
| 985 | Drone3 | team | Holding for 10 seconds due to blocked route to P09. |
| 986 | Drone1 | team | Holding for 10 seconds due to blocked route to P10. |
| 1001 | Drone4 | team | Flying to P05 at 8 m/s, using the 28 m layer. |
| 1014 | Drone2 | team | Holding for 10 seconds due to blocked route to P09. |
| 1015 | Drone3 | team | Holding for 10 seconds due to blocked route to P09. |
| 1016 | Drone1 | team | Holding for 10 seconds due to blocked route to P10. |
| 1028 | Drone4 | team | Flying to P07 at 8 m/s, using the 28 m layer. |
| 1036 | Drone1 | team | Flying to P07 at 8 m/s, using the 38 m layer. |
| 1044 | Drone2 | team | Holding for 10 seconds due to blocked route to P09. |
| 1045 | Drone3 | team | Holding for 10 seconds due to blocked route to P09. |
| 1046 | Drone4 | team | Flying to P05 at 8 m/s, using the 28 m layer. |
| 1064 | Drone2 | team | Flying to P09 at 8 m/s, using the 38 m layer. |
| 1065 | Drone3 | team | Flying to P09 at 8 m/s, using the 28 m layer. |
| 1069 | Drone1 | team | Holding for 10 seconds due to blocked route to P10. |
| 1073 | Drone4 | team | Flying to P10 at 8 m/s, using the 28 m layer. |
| 1079 | Drone2 | team | Flying to P13 at 8 m/s, using the 38 m layer. |
| 1080 | Drone3 | team | Flying to P13 at 8 m/s, using the 28 m layer. |
| 1089 | Drone1 | team | Flying to P10 at 8 m/s, using the 38 m layer. |
| 1104 | Drone2 | team | Holding for 10 seconds due to blocked route to P09. |
| 1105 | Drone3 | team | Holding for 10 seconds due to blocked route to P01. |
| 1110 | Drone1 | team | Flying to P07 at 8 m/s, using the 38 m layer. |
| 1110 | Drone4 | team | Holding for 10 seconds due to blocked route to P07. |
| 1130 | Drone4 | team | Flying to P09 at 8 m/s, using the 28 m layer. |
| 1134 | Drone2 | team | Holding for 10 seconds due to blocked route to P09. |
| 1135 | Drone3 | team | Holding for 10 seconds due to blocked route to P09. |
| 1141 | Drone1 | team | Flying to P05 at 8 m/s, using the 38 m layer. |
| 1154 | Drone2 | team | Flying to P09 at 8 m/s, using the 38 m layer. |
| 1165 | Drone3 | team | Flying to P07 at 5 m/s, using the 38 m layer. |
| 1166 | Drone4 | team | Holding for 10 seconds due to blocked route to P07. |
| 1168 | Drone1 | team | Flying to P01 at 8 m/s, using the 38 m layer. |
| 1179 | Drone2 | team | Flying to P13 at 8 m/s, using the 38 m layer. |
| 1186 | Drone4 | team | Flying to P13 at 8 m/s, using the 28 m layer. |
| 1194 | Drone2 | team | Flying to P09 at 8 m/s, using the 38 m layer. |
| 1201 | Drone4 | team | Flying to P09 at 8 m/s, using the 28 m layer. |
| 1206 | Drone1 | team | Flying to P02 at 8 m/s, using the 38 m layer. |
| 1209 | Drone2 | team | Flying to P13 at 8 m/s, using the 38 m layer. |
| 1216 | Drone4 | team | Flying to P13 at 8 m/s, using the 28 m layer. |
| 1224 | Drone2 | team | Flying to P09 at 8 m/s, using the 38 m layer. |
| 1227 | Drone1 | team | Flying to P01 at 5 m/s, using the 38 m layer. |
| 1227 | Drone3 | team | Flying to P05 at 8 m/s. |
| 1231 | Drone4 | team | Flying to P09 at 8 m/s, using the 28 m layer. |
| 1239 | Drone2 | team | Flying to P07 at 8 m/s, using the 38 m layer. |
| 1246 | Drone3 | team | Flying to P07 at 8 m/s. |
| 1246 | Drone4 | team | Flying to P13 at 8 m/s, using the 28 m layer. |
| 1261 | Drone4 | team | Flying to P09 at 8 m/s, using the 28 m layer. |
| 1264 | Drone3 | team | Flying to P10 at 8 m/s. |
| 1266 | Drone1 | team | Flying to P02 at 8 m/s, using the 38 m layer. |
| 1276 | Drone4 | team | Flying to P01 at 8 m/s, using the 28 m layer. |
| 1284 | Drone2 | team | Flying to P05 at 8 m/s, using the 38 m layer. |
| 1285 | Drone3 | team | Flying to P12 at 8 m/s, using the 38 m layer. |
| 1287 | Drone1 | team | Flying to P09 at 8 m/s, using the 38 m layer. |
| 1304 | Drone3 | team | Flying to P07 at 8 m/s. |
| 1311 | Drone2 | team | Flying to P07 at 8 m/s, using the 38 m layer. |
| 1313 | Drone1 | team | Flying to P13 at 8 m/s, using the 38 m layer. |
| 1327 | Drone3 | team | Flying to P05 at 8 m/s. |
| 1339 | Drone2 | team | Flying to P05 at 8 m/s, using the 38 m layer. |
| 1345 | Drone3 | team | Flying to P07 at 8 m/s. |
| 1366 | Drone2 | team | Flying to P07 at 8 m/s, using the 38 m layer. |
| 1368 | Drone1 | team | Holding for 10 seconds due to blocked route to P09. |
| 1384 | Drone2 | team | Flying to P05 at 8 m/s, using the 38 m layer. |
| 1393 | Drone3 | team | Flying to P05 at 8 m/s. |
| 1398 | Drone1 | team | Flying to P09 at 8 m/s, using the 38 m layer. |
| 1411 | Drone3 | team | Flying to P07 at 8 m/s. |
| 1411 | Drone2 | team | Flying to P01 at 8 m/s, using the 38 m layer. |
| 1413 | Drone1 | team | Flying to P07 at 8 m/s, using the 38 m layer. |
| 1414 | Drone4 | team | Holding for 10 seconds due to blocked route to P09. |
| 1434 | Drone4 | team | Flying to P09 at 8 m/s, using the 28 m layer. |
| 1439 | Drone3 | team | Holding for 10 seconds due to blocked route to P10. |
| 1449 | Drone2 | team | Flying to P09 at 8 m/s, using the 38 m layer. |
| 1458 | Drone1 | team | Flying to P05 at 8 m/s, using the 38 m layer. |
... and 1630 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 27400 s in all, across 4 vehicles.

The model was asked 2740 times: 42731.1 s in all, median 17.38 s, longest 60.07 s; 26642594 tokens, the largest single choice 20980. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14484 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
