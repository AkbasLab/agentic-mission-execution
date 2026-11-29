# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-29T00:43:14, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
**Stopped at 6000 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 775 visits, the longest wait 910.6 s; 905 answers -- 179 corrected (19.8 %), 32 fallbacks (3.5 %); lowest battery 20.66 %.

Settings: `layers` True, `layer_clear_first` True, `agree` True, `bid` True, `rebid` False, `bid_anytime` False, `bid_arrival` True, `speed_table` True, `bid_from_table` True, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:13501, Drone2 at http://127.0.0.1:13511, Drone3 at http://127.0.0.1:13541, Drone4 at http://127.0.0.1:13561.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 55 | 10 | 8 | 18 | 19 | 8371 |
| P02 | 48 | 8 | 11 | 13 | 16 | 8401 |
| P05 | 84 | 13 | 17 | 32 | 22 | 8406 |
| P07 | 160 | 36 | 29 | 60 | 35 | 8388 |
| P09 | 136 | 32 | 57 | 8 | 39 | 8376 |
| P10 | 102 | 35 | 16 | 29 | 22 | 8419 |
| P12 | 64 | 25 | 11 | 15 | 13 | 8437 |
| P13 | 126 | 32 | 51 | 7 | 36 | 8473 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 16314 | 20.7 | 3 | 228 | 6 | 0 | 218 | 8 at 3 m/s, 9 at 5 m/s, 182 at 8 m/s |
| Drone2 | 15682 | 21.1 | 3 | 231 | 5 | 0 | 224 | 3 at 3 m/s, 21 at 5 m/s, 182 at 8 m/s |
| Drone3 | 17393 | 21.5 | 3 | 213 | 4 | 0 | 205 | 6 at 3 m/s, 24 at 5 m/s, 158 at 8 m/s |
| Drone4 | 16873 | 21.6 | 4 | 233 | 3 | 0 | 220 | 1 at 3 m/s, 14 at 5 m/s, 193 at 8 m/s |

## Teamwork

Of 869 choices of a place, 101 (12 %) were of one a teammate was at or going to, 470 of one it had claimed and 399 of one only a teammate had, 269 at a height it chose. Words: 867 to the team, 0 to one teammate.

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
| Drone1 | 207 | 173 | P01 26.2, P02 25.9, P05 0, P07 9.5, P09 33.4, P10 18.7, P12 23.1, P13 36.2 |
| Drone2 | 214 | 118 | P01 24.1, P02 27.1, P05 10.2, P07 4, P09 26.6, P10 11.8, P12 13.3, P13 27.2 |
| Drone3 | 196 | 72 | P01 23, P02 0, P05 38.7, P07 42.9, P09 27.1, P10 40.8, P12 53.2, P13 35.4 |
| Drone4 | 209 | 100 | P01 27, P02 25.4, P05 19.1, P07 11.9, P09 16.3, P10 2.6, P12 8.7, P13 15.6 |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 4615 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 168. Drones in the air are routed 10 m apart.

## What was said (867 messages)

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
| 1143 | Drone2 | team | Flying to P13 at 8 m/s. |
| 1144 | Drone1 | team | Flying to P07 at 8 m/s. |
| 1150 | Drone4 | team | Flying to P10 at 8 m/s. |
| 1158 | Drone2 | team | Flying to P09 at 8 m/s. |
| 1168 | Drone4 | team | Flying to P12 at 8 m/s. |
| 1172 | Drone1 | team | Holding for 10 seconds due to blocked route to P10. |
| 1174 | Drone2 | team | Flying to P13 at 8 m/s. |
| 1186 | Drone4 | team | Flying to P10 at 8 m/s. |
| 1189 | Drone2 | team | Flying to P09 at 8 m/s. |
| 1202 | Drone1 | team | Holding for 10 seconds due to blocked route to P10. |
| 1204 | Drone4 | team | Flying to P12 at 8 m/s. |
| 1205 | Drone2 | team | Flying to P13 at 8 m/s. |
| 1220 | Drone2 | team | Flying to P09 at 8 m/s. |
| 1222 | Drone1 | team | Flying to P10 at 8 m/s. |
| 1227 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1232 | Drone4 | team | Holding for 10 seconds due to blocked route to P10. |
| 1236 | Drone2 | team | Flying to P13 at 8 m/s. |
| 1243 | Drone1 | team | Flying to P07 at 8 m/s. |
| 1251 | Drone2 | team | Flying to P09 at 8 m/s. |
| 1257 | Drone3 | team | Flying to P07 at 8 m/s, 38 m layer. |
... and 667 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 11160 s in all, across 4 vehicles.

The model was asked 1116 times: 18011.4 s in all, median 17.17 s, longest 49.34 s; 10627897 tokens, the largest single choice 20268. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

6029 s of the mock's clock.

**Mission: NOT MET** — Drone1 still in the air at the end; Drone1's agent did not end the mission itself; Drone1 ended after 6000 s of a 14400 s patrol; Drone2 still in the air at the end; Drone2's agent did not end the mission itself; Drone2 ended after 5998 s of a 14400 s patrol; Drone3 still in the air at the end; Drone3's agent did not end the mission itself; Drone3 ended after 6008 s of a 14400 s patrol; Drone4 still in the air at the end; Drone4's agent did not end the mission itself; Drone4 ended after 5998 s of a 14400 s patrol.
