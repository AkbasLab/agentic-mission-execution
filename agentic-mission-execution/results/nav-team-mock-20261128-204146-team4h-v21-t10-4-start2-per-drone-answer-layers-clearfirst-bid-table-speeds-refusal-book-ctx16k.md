# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-28T20:41:41, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` True, `bid` True, `rebid` False, `bid_anytime` False, `bid_arrival` True, `speed_table` True, `bid_from_table` True, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:13301, Drone2 at http://127.0.0.1:13311, Drone3 at http://127.0.0.1:13341, Drone4 at http://127.0.0.1:13361.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 94 | 6 | 2 | 58 | 28 | 662 |
| P02 | 85 | 7 | 3 | 50 | 25 | 684 |
| P05 | 122 | 20 | 5 | 54 | 43 | 683 |
| P07 | 251 | 60 | 7 | 91 | 93 | 611 |
| P09 | 202 | 17 | 7 | 59 | 119 | 943 |
| P10 | 155 | 50 | 3 | 48 | 54 | 1170 |
| P12 | 107 | 36 | 3 | 32 | 36 | 959 |
| P13 | 190 | 19 | 6 | 52 | 113 | 942 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 19857 | 21.3 | 5 | 240 | 4 | 0 | 226 | 4 at 3 m/s, 12 at 5 m/s, 206 at 8 m/s |
| Drone2 | 3321 | 51.4 | 1 | 47 | 0 | 0 | 40 | 1 at 3 m/s, 8 at 5 m/s, 28 at 8 m/s |
| Drone3 | 42408 | 21.1 | 13 | 507 | 18 | 0 | 492 | 5 at 3 m/s, 81 at 5 m/s, 382 at 8 m/s |
| Drone4 | 41270 | 21.4 | 12 | 572 | 14 | 0 | 562 | 4 at 3 m/s, 52 at 5 m/s, 476 at 8 m/s |

## Teamwork

Of 1288 choices of a place, 111 (9 %) were of one a teammate was at or going to, 607 of one it had claimed and 681 of one only a teammate had, 341 at a height it chose. Words: 1320 to the team, 0 to one teammate.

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
| Drone1 | 213 | 173 | P01 24.5, P02 30, P05 9.5, P07 0, P09 28.7, P10 11.8, P12 13, P13 29.4 |
| Drone2 | 38 | 118 | P01 38.8, P02 23.4, P05 35.6, P07 28.7, P09 5.9, P10 16.3, P12 20.6, P13 0 |
| Drone3 | 460 | 72 | P01 24.5, P02 23.1, P05 33.8, P07 37.9, P09 47.9, P10 45.1, P12 53, P13 53.3 |
| Drone4 | 532 | 100 | P01 23, P02 0, P05 25, P07 29.1, P09 18.1, P10 26.9, P12 35.1, P13 23.3 |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone3 and Drone4, at 9276 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 134. Drones in the air are routed 10 m apart.

## What was said (1320 messages)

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
| 111 | Drone1 | team | Flying to P02 at 5 m/s. |
| 115 | Drone3 | team | Flying to P10 at 8 m/s. |
| 128 | Drone2 | team | Flying to P09 at 5 m/s. |
| 136 | Drone3 | team | Flying to P12 at 8 m/s. |
| 141 | Drone4 | team | Flying to P05 at 8 m/s. |
| 154 | Drone3 | team | Flying to P07 at 8 m/s. |
| 162 | Drone2 | team | Flying to P13 at 8 m/s. |
| 170 | Drone4 | team | Flying to P07 at 5 m/s, 38m layer. |
| 177 | Drone3 | team | Flying to P01 at 8 m/s. |
| 178 | Drone2 | team | Flying to P09 at 5 m/s. |
| 193 | Drone1 | team | Flying to P10 at 8 m/s. |
| 196 | Drone2 | team | Flying to P13 at 8 m/s. |
| 209 | Drone3 | team | Flying to P02 at 8 m/s. |
| 212 | Drone2 | team | Flying to P09 at 5 m/s. |
| 226 | Drone1 | team | Flying to P12 at 8 m/s. |
| 228 | Drone4 | team | Flying to P12 at 8 m/s. |
| 230 | Drone2 | team | Flying to P13 at 8 m/s. |
| 232 | Drone3 | team | Flying to P01 at 8 m/s. |
| 244 | Drone1 | team | Flying to P07 at 8 m/s. |
| 246 | Drone2 | team | Flying to P09 at 8 m/s. |
| 251 | Drone4 | team | Flying to P07 at 8 m/s. |
| 254 | Drone3 | team | Flying to P02 at 8 m/s. |
| 261 | Drone2 | team | Flying to P13 at 8 m/s. |
| 266 | Drone1 | team | Flying to P10 at 8 m/s. |
| 273 | Drone4 | team | Flying to P09 at 8 m/s. |
| 277 | Drone3 | team | Flying to P05 at 8 m/s. |
| 287 | Drone2 | team | Flying to P12 at 8 m/s. |
| 287 | Drone1 | team | Flying to P07 at 8 m/s. |
| 309 | Drone4 | team | Flying to P13 at 8 m/s. |
| 310 | Drone3 | team | Flying to P07 at 8 m/s. |
| 317 | Drone2 | team | Flying to P10 at 8 m/s. |
| 324 | Drone4 | team | Flying to P09 at 8 m/s. |
| 328 | Drone3 | team | Flying to P05 at 8 m/s. |
| 335 | Drone2 | team | Flying to P12 at 8 m/s. |
| 340 | Drone4 | team | Flying to P13 at 8 m/s. |
| 346 | Drone3 | team | Flying to P07 at 8 m/s. |
| 351 | Drone1 | team | Flying to P02 at 8 m/s. |
| 355 | Drone4 | team | Flying to P09 at 8 m/s. |
| 363 | Drone2 | team | Flying to P07 at 3 m/s, 38m layer. |
| 364 | Drone3 | team | Flying to P05 at 8 m/s. |
| 371 | Drone4 | team | Flying to P13 at 8 m/s. |
| 375 | Drone1 | team | Flying to P10 at 8 m/s. |
| 382 | Drone3 | team | Flying to P07 at 8 m/s. |
| 386 | Drone4 | team | Flying to P09 at 8 m/s. |
| 400 | Drone3 | team | Flying to P10 at 8 m/s. |
| 402 | Drone4 | team | Flying to P13 at 8 m/s. |
| 407 | Drone1 | team | Flying to P12 at 8 m/s. |
| 412 | Drone2 | team | Flying to P05 at 8 m/s. |
| 417 | Drone4 | team | Flying to P09 at 8 m/s. |
| 422 | Drone3 | team | Flying to P07 at 8 m/s. |
| 425 | Drone1 | team | Flying to P07 at 8 m/s. |
| 433 | Drone4 | team | Flying to P13 at 8 m/s. |
| 441 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone3. |
| 443 | Drone3 | team | Flying to P10 at 8 m/s. |
| 448 | Drone4 | team | Flying to P09 at 8 m/s. |
| 461 | Drone2 | team | Flying to P07 at 8 m/s. |
| 464 | Drone4 | team | Flying to P13 at 8 m/s. |
| 465 | Drone3 | team | Flying to P12 at 8 m/s. |
| 479 | Drone2 | team | Flying to P10 at 8 m/s. |
| 479 | Drone4 | team | Flying to P09 at 8 m/s. |
| 490 | Drone1 | team | Flying to P07 at 8 m/s. |
| 493 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone2. |
| 495 | Drone4 | team | Flying to P13 at 8 m/s. |
| 510 | Drone4 | team | Flying to P09 at 8 m/s. |
| 513 | Drone3 | team | Flying to P05 at 8 m/s. |
| 526 | Drone4 | team | Flying to P13 at 8 m/s. |
| 533 | Drone1 | team | Flying to P05 at 8 m/s, 28 m layer. |
| 541 | Drone4 | team | Flying to P09 at 8 m/s. |
| 543 | Drone3 | team | Flying to P07 at 8 m/s. |
| 554 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone4. |
| 557 | Drone4 | team | Flying to P13 at 8 m/s. |
| 561 | Drone3 | team | Flying to P10 at 8 m/s. |
| 572 | Drone4 | team | Flying to P09 at 8 m/s. |
| 584 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone4. |
| 588 | Drone4 | team | Flying to P13 at 8 m/s. |
| 591 | Drone1 | team | Flying to P07 at 8 m/s. |
| 592 | Drone3 | team | Flying to P12 at 5 m/s, 28 m layer. |
| 603 | Drone4 | team | Flying to P09 at 8 m/s. |
| 614 | Drone1 | team | Flying to P10 at 8 m/s. |
| 614 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone4. |
| 619 | Drone4 | team | Flying to P13 at 8 m/s. |
| 625 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone1. |
| 634 | Drone4 | team | Flying to P09 at 8 m/s. |
| 635 | Drone1 | team | Flying to P07 at 8 m/s. |
| 644 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone4. |
| 650 | Drone4 | team | Flying to P13 at 8 m/s. |
| 655 | Drone3 | team | Flying to P07 at 5 m/s, 38 m layer. |
| 657 | Drone1 | team | Flying to P10 at 8 m/s. |
| 664 | Drone2 | team | Flying to P01 at 8 m/s. |
| 665 | Drone4 | team | Flying to P09 at 8 m/s. |
| 678 | Drone1 | team | Flying to P12 at 8 m/s. |
| 681 | Drone4 | team | Flying to P13 at 8 m/s. |
| 687 | Drone2 | team | Flying to P05 at 8 m/s. |
| 696 | Drone1 | team | Flying to P10 at 8 m/s. |
| 696 | Drone4 | team | Flying to P09 at 8 m/s. |
| 712 | Drone4 | team | Flying to P13 at 8 m/s. |
| 714 | Drone1 | team | Flying to P07 at 8 m/s. |
| 726 | Drone2 | team | Flying to P07 at 5 m/s, 38 m layer. |
| 727 | Drone4 | team | Flying to P09 at 8 m/s. |
| 736 | Drone1 | team | Flying to P10 at 8 m/s. |
| 742 | Drone3 | team | Holding for 10 seconds to avoid collision. |
| 743 | Drone4 | team | Flying to P13 at 8 m/s. |
| 757 | Drone1 | team | Flying to P12 at 8 m/s. |
| 758 | Drone4 | team | Flying to P09 at 8 m/s. |
| 764 | Drone2 | team | Flying to P05 at 8 m/s. |
| 772 | Drone3 | team | Holding for 10 seconds to avoid collision. |
| 774 | Drone4 | team | Flying to P13 at 8 m/s. |
| 775 | Drone1 | team | Flying to P10 at 8 m/s. |
| 783 | Drone2 | team | Flying to P07 at 8 m/s. |
| 789 | Drone4 | team | Flying to P09 at 8 m/s. |
| 792 | Drone3 | team | Flying to P01 at 5 m/s. |
| 793 | Drone1 | team | Flying to P12 at 8 m/s. |
| 801 | Drone2 | team | Flying to P05 at 8 m/s. |
| 805 | Drone4 | team | Flying to P13 at 8 m/s. |
| 811 | Drone1 | team | Flying to P10 at 8 m/s. |
| 819 | Drone2 | team | Flying to P07 at 8 m/s. |
| 820 | Drone4 | team | Flying to P09 at 8 m/s. |
| 822 | Drone3 | team | Flying to P02 at 8 m/s. |
| 829 | Drone1 | team | Flying to P12 at 8 m/s. |
| 836 | Drone4 | team | Flying to P13 at 8 m/s. |
| 837 | Drone2 | team | Flying to P05 at 8 m/s. |
| 845 | Drone3 | team | Flying to P01 at 5 m/s. |
| 847 | Drone1 | team | Flying to P07 at 8 m/s. |
| 851 | Drone4 | team | Flying to P09 at 8 m/s. |
| 865 | Drone2 | team | Flying to P07 at 5 m/s, 38 m layer. |
| 867 | Drone4 | team | Flying to P13 at 8 m/s. |
| 870 | Drone1 | team | Flying to P10 at 8 m/s. |
| 875 | Drone3 | team | Flying to P02 at 8 m/s. |
| 882 | Drone4 | team | Flying to P09 at 8 m/s. |
| 891 | Drone1 | team | Flying to P07 at 8 m/s. |
| 893 | Drone2 | team | Flying to P12 at 8 m/s. |
| 897 | Drone3 | team | Flying to P01 at 5 m/s. |
| 898 | Drone4 | team | Flying to P13 at 8 m/s. |
| 913 | Drone1 | team | Flying to P05 at 8 m/s. |
| 913 | Drone4 | team | Flying to P09 at 8 m/s. |
| 916 | Drone2 | team | Flying to P10 at 8 m/s. |
| 927 | Drone3 | team | Flying to P02 at 8 m/s. |
| 929 | Drone4 | team | Flying to P13 at 8 m/s. |
| 931 | Drone1 | team | Flying to P07 at 8 m/s. |
| 944 | Drone2 | team | Flying to P07 at 5 m/s, 38 m layer. |
| 944 | Drone4 | team | Flying to P09 at 8 m/s. |
| 949 | Drone1 | team | Flying to P05 at 8 m/s. |
| 960 | Drone4 | team | Flying to P13 at 8 m/s. |
| 960 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone4 at P09. |
| 967 | Drone1 | team | Flying to P07 at 8 m/s. |
| 973 | Drone2 | team | Flying to P09 at 8 m/s. |
| 985 | Drone1 | team | Flying to P10 at 8 m/s. |
| 985 | Drone4 | team | Holding for 10 seconds to avoid collision with Drone2. |
| 990 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone4 at P09. |
| 1006 | Drone1 | team | Flying to P07 at 8 m/s. |
| 1010 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1015 | Drone4 | team | Holding for 10 seconds to avoid collision with Drone2 at P09. |
| 1018 | Drone2 | team | Flying to P13 at 5 m/s, 28 m layer. |
| 1028 | Drone1 | team | Flying to P05 at 8 m/s. |
| 1035 | Drone4 | team | Flying to P09 at 8 m/s. |
| 1040 | Drone3 | team | Flying to P02 at 8 m/s. |
| 1046 | Drone1 | team | Flying to P07 at 8 m/s. |
| 1047 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone4 at P09. |
| 1061 | Drone4 | team | Flying to P13 at 8 m/s, 38 m layer. |
| 1064 | Drone1 | team | Flying to P10 at 8 m/s. |
| 1067 | Drone2 | team | Flying to P09 at 8 m/s. |
| 1085 | Drone1 | team | Flying to P12 at 8 m/s. |
| 1092 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1103 | Drone1 | team | Flying to P07 at 8 m/s. |
| 1107 | Drone4 | team | Flying to P10 at 8 m/s. |
| 1112 | Drone2 | team | Flying to P13 at 8 m/s. |
| 1126 | Drone1 | team | Flying to P05 at 8 m/s. |
| 1127 | Drone2 | team | Flying to P09 at 8 m/s. |
| 1132 | Drone4 | team | Flying to P12 at 8 m/s. |
| 1132 | Drone3 | team | Flying to P07 at 5 m/s, 38 m layer. |
| 1144 | Drone1 | team | Flying to P07 at 8 m/s. |
| 1150 | Drone4 | team | Flying to P10 at 8 m/s. |
| 1162 | Drone1 | team | Flying to P05 at 8 m/s. |
| 1168 | Drone4 | team | Flying to P12 at 8 m/s. |
| 1180 | Drone1 | team | Flying to P07 at 8 m/s. |
| 1186 | Drone4 | team | Flying to P10 at 8 m/s. |
| 1198 | Drone1 | team | Flying to P09 at 8 m/s. |
| 1204 | Drone4 | team | Flying to P12 at 8 m/s. |
| 1222 | Drone4 | team | Flying to P07 at 8 m/s. |
| 1237 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone1 at P09. |
| 1243 | Drone1 | team | Flying to P13 at 5 m/s, 28 m layer. |
| 1245 | Drone4 | team | Flying to P05 at 8 m/s. |
| 1257 | Drone3 | team | Flying to P09 at 5 m/s. |
| 1263 | Drone4 | team | Flying to P07 at 8 m/s. |
| 1272 | Drone1 | team | Holding for 10 seconds to avoid collision with Drone3. |
| 1276 | Drone3 | team | Flying to P13 at 8 m/s, 38 m layer. |
| 1281 | Drone4 | team | Flying to P05 at 8 m/s. |
| 1292 | Drone1 | team | Flying to P09 at 8 m/s. |
| 1299 | Drone4 | team | Flying to P07 at 8 m/s. |
| 1302 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone1 at P09. |
... and 1120 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 15860 s in all, across 4 vehicles.

The model was asked 1586 times: 25529.3 s in all, median 16.97 s, longest 60.90 s; 14833626 tokens, the largest single choice 20000. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14472 s of the mock's clock.

**Mission: NOT MET** — Drone1 ended after 6440 s of a 14400 s patrol; Drone1 ended early: the model gave no reply 3 times in a row; Drone2 ended after 1218 s of a 14400 s patrol; Drone2 ended early: the model gave no reply 3 times in a row.
