# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-28T22:33:19, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
**Stopped at 6000 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 535 visits, the longest wait 1114.5 s; 718 answers -- 122 corrected (17.0 %), 5 fallbacks (0.7 %); lowest battery 21.3 %.

Settings: `layers` True, `layer_clear_first` True, `agree` True, `bid` True, `rebid` False, `bid_anytime` False, `bid_arrival` True, `speed_table` True, `bid_from_table` False, `refusal_options` False, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:13401, Drone2 at http://127.0.0.1:13411, Drone3 at http://127.0.0.1:13441, Drone4 at http://127.0.0.1:13461.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 61 | 11 | 13 | 26 | 11 | 8468 |
| P02 | 56 | 16 | 14 | 18 | 8 | 8444 |
| P05 | 56 | 9 | 18 | 19 | 10 | 8398 |
| P07 | 113 | 29 | 33 | 24 | 27 | 8438 |
| P09 | 75 | 14 | 29 | 12 | 20 | 8366 |
| P10 | 79 | 29 | 11 | 12 | 27 | 8394 |
| P12 | 39 | 19 | 7 | 2 | 11 | 8412 |
| P13 | 56 | 11 | 19 | 7 | 19 | 8475 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 15584 | 21.4 | 4 | 184 | 7 | 0 | 181 | 37 at 5 m/s, 104 at 8 m/s |
| Drone2 | 18386 | 21.4 | 6 | 184 | 12 | 0 | 182 | 88 at 5 m/s, 70 at 8 m/s |
| Drone3 | 15420 | 21.5 | 4 | 166 | 6 | 0 | 163 | 79 at 5 m/s, 49 at 8 m/s |
| Drone4 | 14098 | 21.3 | 4 | 184 | 8 | 0 | 182 | 82 at 5 m/s, 60 at 8 m/s |

## Teamwork

Of 675 choices of a place, 73 (11 %) were of one a teammate was at or going to, 350 of one it had claimed and 325 of one only a teammate had, 344 at a height it chose. Words: 708 to the team, 0 to one teammate.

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
| Drone1 | 167 | 141 | P01 242.4, P02 254.9, P05 159.4, P07 0, P09 176.7, P10 61.2, P12 97.8, P13 158.7 |
| Drone2 | 164 | 120 | P01 242.4, P02 0, P05 159.4, P07 198.9, P09 120.7, P10 180.8, P12 243.9, P13 162.6 |
| Drone3 | 152 | 72 | P01 0, P02 242.4, P05 186, P07 198.9, P09 120.7, P10 180.8, P12 243.9, P13 162.6 |
| Drone4 | 170 | 89 | P01 242.4, P02 254.9, P05 159.4, P07 97.8, P09 176.7, P10 61.2, P12 0, P13 162.6 |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 2010 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 122. Drones in the air are routed 10 m apart.

## What was said (708 messages)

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
| 130 | Drone2 | team | Flying to P09 at 5 m/s. |
| 146 | Drone3 | team | Holding at P10 for 10 seconds to avoid collision with Drone4. |
| 157 | Drone4 | team | Holding at P07 for 10 seconds to avoid collision with Drone2. |
| 161 | Drone1 | team | Holding at P02 for 10 seconds to avoid collision with Drone3 at P10. |
| 164 | Drone2 | team | Flying to P13 at 8 m/s. |
| 166 | Drone3 | team | Flying to P12 at 8 m/s. |
| 177 | Drone4 | team | Flying to P10 at 8 m/s. |
| 189 | Drone2 | team | Holding at P13 for 10 seconds to avoid collision with Drone4. |
| 191 | Drone1 | team | Holding at P02 for 10 seconds to avoid collision with Drone4. |
| 194 | Drone3 | team | Holding at P12 for 10 seconds to avoid collision with Drone4. |
| 209 | Drone4 | team | Holding at P10 for 10 seconds to avoid collision with Drone3 at P12. |
| 209 | Drone2 | team | Flying to P12 at 8 m/s. |
| 211 | Drone1 | team | Flying to P13 at 8 m/s. |
| 214 | Drone3 | team | Flying to P09 at 8 m/s. |
| 239 | Drone4 | team | Holding at P10 for 10 seconds to reassess route to P12. |
| 239 | Drone2 | team | Flying to P07 at 8 m/s. |
| 247 | Drone3 | team | Flying to P01 at 8 m/s. |
| 251 | Drone1 | team | Holding at P13 for 10 seconds to avoid collision with Drone3 at P09. |
| 259 | Drone4 | team | Flying to P12 at 8 m/s. |
| 262 | Drone2 | team | Flying to P05 at 8 m/s. |
| 271 | Drone1 | team | Flying to P09 at 8 m/s. |
| 277 | Drone4 | team | Flying to P07 at 8 m/s. |
| 279 | Drone2 | team | Flying to P01 at 5 m/s. |
| 293 | Drone3 | team | Holding at P01 for 30 seconds to avoid collision with Drone4. |
| 297 | Drone1 | team | Holding at P09 for 30 seconds to avoid collision with Drone4. |
| 299 | Drone4 | team | Flying to P05 at 8 m/s. |
| 317 | Drone2 | team | Flying to P07 at 8 m/s. |
| 317 | Drone4 | team | Flying to P07 at 8 m/s. |
| 333 | Drone3 | team | Flying to P05 at 8 m/s. |
| 335 | Drone4 | team | Flying to P10 at 8 m/s. |
| 337 | Drone1 | team | Flying to P13 at 8 m/s. |
| 349 | Drone2 | team | Flying to P09 at 5 m/s. |
| 357 | Drone4 | team | Flying to P07 at 8 m/s. |
| 362 | Drone1 | team | Holding at P13 for 30 seconds to avoid collision with Drone2. |
| 372 | Drone3 | team | Holding at P05 for 10 seconds to avoid collision with Drone4. |
| 378 | Drone4 | team | Flying to P10 at 8 m/s. |
| 392 | Drone3 | team | Flying to P07 at 8 m/s. |
| 398 | Drone2 | team | Flying to P01 at 8 m/s. |
| 402 | Drone1 | team | Flying to P09 at 8 m/s. |
| 410 | Drone4 | team | Holding at P10 for 10 seconds to reassess route. |
| 410 | Drone3 | team | Flying to P02 at 8 m/s. |
| 418 | Drone1 | team | Flying to P13 at 8 m/s. |
| 430 | Drone4 | team | Flying to P07 at 8 m/s. |
| 433 | Drone1 | team | Flying to P09 at 8 m/s. |
| 444 | Drone2 | team | Holding at P01 for 10 seconds to avoid collision with Drone1. |
| 446 | Drone3 | team | Flying to P05 at 8 m/s. |
| 449 | Drone1 | team | Flying to P13 at 8 m/s. |
| 451 | Drone4 | team | Flying to P10 at 8 m/s. |
| 464 | Drone1 | team | Flying to P09 at 8 m/s. |
| 464 | Drone2 | team | Flying to P07 at 8 m/s. |
| 473 | Drone4 | team | Flying to P07 at 8 m/s. |
| 479 | Drone3 | team | Flying to P01 at 8 m/s. |
| 481 | Drone1 | team | Flying to P13 at 8 m/s. |
| 494 | Drone4 | team | Flying to P09 at 8 m/s. |
| 506 | Drone1 | team | Holding at P13 for 30 seconds to avoid collision with Drone4. |
| 506 | Drone2 | team | Holding at P07 for 10 seconds to avoid collision with Drone4. |
| 510 | Drone3 | team | Flying to P02 at 8 m/s. |
| 526 | Drone2 | team | Flying to P10 at 8 m/s. |
| 532 | Drone3 | team | Flying to P01 at 8 m/s. |
| 540 | Drone4 | team | Holding at P09 for 10 seconds to reassess route. |
| 546 | Drone1 | team | Flying to P02 at 8 m/s. |
| 547 | Drone2 | team | Flying to P02 at 5 m/s. |
| 560 | Drone4 | team | Flying to P13 at 8 m/s. |
| 565 | Drone3 | team | Holding at P01 for 10 seconds to avoid collision with Drone1. |
| 575 | Drone4 | team | Flying to P09 at 8 m/s. |
| 577 | Drone1 | team | Flying to P05 at 8 m/s. |
| 591 | Drone4 | team | Flying to P13 at 8 m/s. |
| 593 | Drone2 | team | Flying to P07 at 8 m/s. |
| 595 | Drone3 | team | Holding at P01 for 20 seconds to avoid collision with Drone1. |
| 606 | Drone4 | team | Flying to P09 at 8 m/s. |
| 610 | Drone1 | team | Flying to P02 at 8 m/s. |
| 622 | Drone4 | team | Flying to P13 at 8 m/s. |
| 625 | Drone3 | team | Flying to P05 at 8 m/s. |
| 628 | Drone2 | team | Flying to P05 at 8 m/s. |
| 637 | Drone4 | team | Flying to P09 at 8 m/s. |
| 646 | Drone2 | team | Flying to P07 at 8 m/s. |
| 653 | Drone4 | team | Flying to P13 at 8 m/s. |
| 654 | Drone1 | team | Holding at P02 for 30 seconds to avoid collision with Drone4. |
| 654 | Drone3 | team | Flying to P07 at 8 m/s. |
| 663 | Drone2 | team | Flying to P09 at 8 m/s. |
| 678 | Drone4 | team | Holding at P13 for 20 seconds to avoid collision with Drone2. |
| 682 | Drone3 | team | Holding at P07 for 30 seconds to avoid collision with Drone2. |
| 694 | Drone1 | team | Flying to P10 at 8 m/s. |
| 698 | Drone2 | team | Flying to P13 at 8 m/s. |
| 708 | Drone4 | team | Flying to P09 at 8 m/s. |
| 713 | Drone2 | team | Flying to P12 at 8 m/s. |
| 722 | Drone3 | team | Flying to P09 at 8 m/s. |
| 725 | Drone4 | team | Flying to P13 at 8 m/s. |
| 727 | Drone1 | team | Flying to P12 at 8 m/s. |
| 740 | Drone4 | team | Flying to P10 at 8 m/s. |
| 753 | Drone2 | team | Holding at P12 for 20 seconds to avoid collision with Drone1. |
| 755 | Drone1 | team | Holding at P12 for 30 seconds to avoid collision with Drone4. |
| 759 | Drone3 | team | Flying to P13 at 8 m/s. |
| 775 | Drone3 | team | Flying to P09 at 8 m/s. |
| 783 | Drone2 | team | Flying to P07 at 8 m/s. |
| 791 | Drone3 | team | Flying to P13 at 8 m/s. |
| 795 | Drone1 | team | Flying to P10 at 8 m/s. |
| 806 | Drone2 | team | Flying to P09 at 8 m/s. |
| 810 | Drone4 | team | Flying to P02 at 8 m/s. |
| 813 | Drone1 | team | Flying to P07 at 8 m/s. |
| 817 | Drone3 | team | Holding at P13 for 30 seconds to avoid collision with Drone2. |
| 832 | Drone4 | team | Flying to P05 at 8 m/s. |
| 834 | Drone1 | team | Flying to P05 at 8 m/s. |
| 841 | Drone2 | team | Flying to P13 at 8 m/s. |
| 852 | Drone1 | team | Flying to P07 at 8 m/s. |
| 856 | Drone2 | team | Flying to P09 at 8 m/s. |
| 857 | Drone3 | team | Flying to P09 at 8 m/s. |
| 870 | Drone1 | team | Flying to P10 at 8 m/s. |
| 873 | Drone3 | team | Flying to P13 at 8 m/s. |
| 877 | Drone4 | team | Holding at P05 for 20 seconds to avoid collision with Drone1. |
| 881 | Drone2 | team | Flying to P13 at 8 m/s. |
| 888 | Drone3 | team | Flying to P07 at 8 m/s. |
| 896 | Drone2 | team | Flying to P09 at 8 m/s. |
| 902 | Drone1 | team | Holding at P10 for 30 seconds to avoid collision with Drone3. |
| 911 | Drone2 | team | Flying to P01 at 8 m/s. |
| 917 | Drone4 | team | Holding at P05 for 20 seconds to avoid collision with Drone3. |
| 923 | Drone3 | team | Flying to P02 at 8 m/s. |
| 942 | Drone1 | team | Flying to P07 at 8 m/s. |
| 947 | Drone2 | team | Flying to P07 at 8 m/s. |
| 957 | Drone4 | team | Holding at P05 for 20 seconds to avoid collision with Drone1. |
| 958 | Drone3 | team | Flying to P01 at 8 m/s. |
| 963 | Drone1 | team | Flying to P09 at 8 m/s. |
| 979 | Drone2 | team | Flying to P10 at 8 m/s. |
| 981 | Drone3 | team | Flying to P02 at 8 m/s. |
| 997 | Drone4 | team | Holding at P05 for 20 seconds to avoid collision with Drone3. |
| 999 | Drone1 | team | Flying to P07 at 8 m/s. |
| 1000 | Drone2 | team | Flying to P07 at 8 m/s. |
| 1013 | Drone3 | team | Holding at P02 for 30 seconds to avoid collision with Drone1. |
| 1021 | Drone2 | team | Flying to P10 at 8 m/s. |
| 1027 | Drone4 | team | Flying to P01 at 8 m/s. |
| 1034 | Drone1 | team | Flying to P10 at 8 m/s. |
| 1042 | Drone2 | team | Flying to P12 at 8 m/s. |
| 1053 | Drone3 | team | Flying to P05 at 8 m/s. |
| 1055 | Drone4 | team | Flying to P07 at 8 m/s. |
| 1060 | Drone2 | team | Flying to P07 at 8 m/s. |
| 1066 | Drone1 | team | Holding at P10 for 30 seconds to avoid collision with Drone4. |
| 1082 | Drone2 | team | Flying to P09 at 8 m/s. |
| 1087 | Drone3 | team | Flying to P01 at 8 m/s. |
| 1097 | Drone4 | team | Holding at P07 for 30 seconds to avoid collision with Drone2. |
| 1106 | Drone1 | team | Flying to P12 at 8 m/s. |
| 1117 | Drone2 | team | Flying to P13 at 8 m/s. |
| 1117 | Drone3 | team | Flying to P10 at 8 m/s. |
| 1132 | Drone2 | team | Flying to P01 at 8 m/s. |
| 1134 | Drone1 | team | Holding at P12 for 30 seconds to avoid collision with Drone3. |
| 1137 | Drone4 | team | Flying to P10 at 8 m/s. |
| 1153 | Drone3 | team | Flying to P07 at 8 m/s. |
| 1170 | Drone4 | team | Holding at P10 for 20 seconds to avoid collision with Drone3. |
| 1173 | Drone2 | team | Flying to P02 at 8 m/s. |
| 1174 | Drone1 | team | Flying to P02 at 8 m/s. |
| 1174 | Drone3 | team | Flying to P10 at 8 m/s. |
| 1194 | Drone2 | team | Flying to P05 at 8 m/s. |
| 1196 | Drone3 | team | Flying to P07 at 8 m/s. |
| 1210 | Drone4 | team | Holding at P10 for 20 seconds to avoid collision with Drone3. |
| 1216 | Drone1 | team | Flying to P01 at 8 m/s. |
| 1217 | Drone3 | team | Flying to P01 at 8 m/s. |
| 1227 | Drone2 | team | Flying to P02 at 8 m/s. |
| 1240 | Drone4 | team | Flying to P07 at 8 m/s. |
| 1248 | Drone1 | team | Holding at P01 for 30 seconds to avoid collision with Drone3. |
| 1250 | Drone3 | team | Flying to P05 at 8 m/s. |
| 1260 | Drone2 | team | Flying to P05 at 8 m/s. |
| 1262 | Drone4 | team | Flying to P10 at 8 m/s. |
| 1279 | Drone3 | team | Flying to P07 at 8 m/s. |
| 1293 | Drone4 | team | Holding at P10 for 20 seconds to avoid collision with Drone3. |
| 1293 | Drone2 | team | Flying to P02 at 8 m/s. |
| 1297 | Drone3 | team | Flying to P09 at 8 m/s. |
| 1298 | Drone1 | team | Holding at P01 for 30 seconds to avoid collision with Drone3. |
| 1323 | Drone4 | team | Flying to P07 at 8 m/s. |
| 1326 | Drone2 | team | Flying to P07 at 8 m/s. |
| 1332 | Drone3 | team | Flying to P13 at 8 m/s. |
| 1338 | Drone1 | team | Flying to P10 at 8 m/s. |
| 1348 | Drone3 | team | Flying to P09 at 8 m/s. |
| 1355 | Drone4 | team | Holding at P07 for 20 seconds to avoid collision with Drone1. |
| 1363 | Drone3 | team | Flying to P13 at 8 m/s. |
| 1371 | Drone2 | team | Holding at P07 for 30 seconds to avoid collision with Drone3. |
| 1374 | Drone1 | team | Flying to P12 at 8 m/s. |
| 1379 | Drone3 | team | Flying to P01 at 8 m/s. |
| 1385 | Drone4 | team | Flying to P10 at 8 m/s. |
| 1402 | Drone1 | team | Holding at P12 for 30 seconds to avoid collision with Drone4. |
| 1411 | Drone2 | team | Flying to P09 at 8 m/s. |
| 1416 | Drone4 | team | Holding at P10 for 20 seconds to avoid collision with Drone1. |
| 1420 | Drone3 | team | Flying to P02 at 8 m/s. |
| 1442 | Drone1 | team | Flying to P07 at 8 m/s. |
| 1443 | Drone3 | team | Flying to P01 at 8 m/s. |
| 1446 | Drone2 | team | Flying to P13 at 8 m/s. |
| 1456 | Drone4 | team | Flying to P12 at 8 m/s. |
| 1461 | Drone2 | team | Flying to P09 at 8 m/s. |
| 1464 | Drone1 | team | Flying to P02 at 8 m/s. |
| 1474 | Drone4 | team | Flying to P07 at 8 m/s. |
... and 508 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 8450 s in all, across 4 vehicles.

The model was asked 845 times: 13480.0 s in all, median 16.94 s, longest 34.70 s; 7635662 tokens, the largest single choice 19531. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

6035 s of the mock's clock.

**Mission: NOT MET** — Drone1 still in the air at the end; Drone1's agent did not end the mission itself; Drone1 ended after 5998 s of a 14400 s patrol; Drone2 still in the air at the end; Drone2's agent did not end the mission itself; Drone2 ended after 5994 s of a 14400 s patrol; Drone3 still in the air at the end; Drone3's agent did not end the mission itself; Drone3 ended after 5992 s of a 14400 s patrol; Drone4 still in the air at the end; Drone4's agent did not end the mission itself; Drone4 ended after 5994 s of a 14400 s patrol.
