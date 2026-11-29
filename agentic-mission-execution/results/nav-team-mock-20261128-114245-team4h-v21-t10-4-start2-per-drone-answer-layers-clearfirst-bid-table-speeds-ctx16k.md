# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-28T11:42:40, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` True, `bid` True, `rebid` False, `bid_anytime` False, `bid_arrival` True, `speed_table` True, `bid_from_table` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:13001, Drone2 at http://127.0.0.1:13011, Drone3 at http://127.0.0.1:13041, Drone4 at http://127.0.0.1:13061.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 45 | 21 | 6 | 7 | 11 | 4308 |
| P02 | 38 | 19 | 5 | 4 | 10 | 4308 |
| P05 | 84 | 33 | 6 | 22 | 23 | 2874 |
| P07 | 151 | 72 | 10 | 30 | 39 | 2483 |
| P09 | 159 | 117 | 31 | 6 | 5 | 2795 |
| P10 | 83 | 47 | 8 | 10 | 18 | 2812 |
| P12 | 47 | 23 | 6 | 4 | 14 | 2977 |
| P13 | 148 | 113 | 28 | 6 | 1 | 2826 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 31260 | 21.4 | 11 | 570 | 17 | 0 | 566 | 11 at 5 m/s, 452 at 8 m/s |
| Drone2 | 7893 | 21.5 | 5 | 191 | 8 | 0 | 185 | 1 at 3 m/s, 3 at 5 m/s, 106 at 8 m/s |
| Drone3 | 8566 | 21.1 | 4 | 212 | 4 | 0 | 201 | 1 at 3 m/s, 2 at 5 m/s, 93 at 8 m/s |
| Drone4 | 12084 | 21.2 | 4 | 224 | 6 | 0 | 218 | 125 at 8 m/s |

## Teamwork

Of 1138 choices of a place, 154 (14 %) were of one a teammate was at or going to, 464 of one it had claimed and 674 of one only a teammate had, 95 at a height it chose. Words: 1170 to the team, 0 to one teammate.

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
| Drone1 | 536 | 141 | P01 28.4, P02 17.4, P05 32.8, P07 27.3, P09 0, P10 16.3, P12 24, P13 5.9 |
| Drone2 | 171 | 117 | P01 24.5, P02 30, P05 9.5, P07 0, P09 28.7, P10 11.8, P12 13, P13 29.4 |
| Drone3 | 191 | 66 | P01 26.2, P02 25.9, P05 0, P07 9.5, P09 33.4, P10 18.7, P12 23.1, P13 36.2 |
| Drone4 | 207 | 126 | P01 34.8, P02 38.3, P05 22.4, P07 13, P09 23.7, P10 8.4, P12 0, P13 20.6 |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone2 and Drone3, at 45 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 3234. Drones in the air are routed 10 m apart.

## What was said (1170 messages)

| At s | From | To | Text |
|---|---|---|---|
| 31 | Drone3 | team | Claiming P05, P01, P07 |
| 42 | Drone2 | team | Claiming P02, P09, P10, P12, P13 |
| 47 | Drone3 | team | Flying to P05 |
| 55 | Drone4 | team | Claiming P01, P07, P09 |
| 58 | Drone2 | team | Flying to P02 |
| 65 | Drone1 | team | Claiming P02, P10, P12 |
| 76 | Drone3 | team | Flying to P07 |
| 81 | Drone4 | team | Holding for 10 seconds to avoid collision with Drone2 |
| 81 | Drone1 | team | Flying to P02 |
| 94 | Drone3 | team | Flying to P10 |
| 101 | Drone4 | team | Flying to P01 |
| 116 | Drone3 | team | Flying to P07 |
| 127 | Drone2 | team | Flying to P09 |
| 137 | Drone3 | team | Flying to P05 |
| 146 | Drone4 | team | Holding for 10 seconds to avoid collision with Drone3 |
| 151 | Drone1 | team | Flying to P10 |
| 155 | Drone3 | team | Flying to P07 |
| 166 | Drone4 | team | Flying to P02 |
| 172 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone4 |
| 183 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone1 |
| 184 | Drone1 | team | Flying to P12 |
| 192 | Drone2 | team | Flying to P13 |
| 198 | Drone4 | team | Holding for 10 seconds to avoid collision with Drone2 at P09 |
| 203 | Drone3 | team | Flying to P05 |
| 208 | Drone2 | team | Flying to P09 |
| 213 | Drone1 | team | Holding for 10 seconds to avoid collision with Drone3 |
| 218 | Drone4 | team | Flying to P01 |
| 221 | Drone3 | team | Flying to P07 |
| 223 | Drone2 | team | Flying to P13 |
| 241 | Drone4 | team | Flying to P02 |
| 243 | Drone1 | team | Holding for 10 seconds to avoid collision |
| 249 | Drone2 | team | Holding for 20 seconds to avoid collision with Drone3 |
| 249 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone4 |
| 263 | Drone1 | team | Flying to P07 |
| 263 | Drone4 | team | Flying to P09 |
| 269 | Drone3 | team | Flying to P05 |
| 286 | Drone1 | team | Flying to P05 |
| 287 | Drone3 | team | Flying to P07 |
| 289 | Drone2 | team | Holding for 20 seconds to avoid collision with Drone1 |
| 299 | Drone4 | team | Holding for 10 seconds to avoid collision with Drone2 at P13 |
| 305 | Drone3 | team | Flying to P10 |
| 313 | Drone1 | team | Flying to P07 |
| 319 | Drone4 | team | Flying to P07 |
| 327 | Drone3 | team | Flying to P12 |
| 329 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone4 at P09 |
| 331 | Drone1 | team | Flying to P09 |
| 345 | Drone3 | team | Flying to P10 |
| 349 | Drone2 | team | Flying to P09 |
| 354 | Drone4 | team | Flying to P05 |
| 366 | Drone1 | team | Flying to P13 |
| 372 | Drone4 | team | Flying to P07 |
| 373 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone2 at P09 |
| 375 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone3 at P10 |
| 381 | Drone1 | team | Flying to P07 |
| 393 | Drone3 | team | Flying to P12 |
| 400 | Drone4 | team | Holding for 10 seconds to avoid collision with Drone2 at P09 |
| 405 | Drone2 | team | Holding for 20 seconds to avoid collision with Drone4 at P07 |
| 416 | Drone1 | team | Flying to P05 |
| 420 | Drone4 | team | Flying to P10 |
| 421 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone1 at P07 |
| 441 | Drone3 | team | Flying to P07 |
| 443 | Drone1 | team | Flying to P07 |
| 445 | Drone2 | team | Holding for 30 seconds to avoid collision |
| 452 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone3 at P07 |
| 461 | Drone1 | team | Flying to P05 |
| 463 | Drone3 | team | Flying to P05 |
| 488 | Drone1 | team | Flying to P07 |
| 491 | Drone3 | team | Holding for 20 seconds to avoid collision with Drone2 at P09 |
| 492 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone2 at P09 |
| 495 | Drone2 | team | Holding for 20 seconds to avoid collision with Drone1 at P05 |
| 506 | Drone1 | team | Flying to P01 |
| 521 | Drone3 | team | Flying to P07 |
| 525 | Drone2 | team | Flying to P13 |
| 532 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone3 at P07 |
| 539 | Drone3 | team | Flying to P05 |
| 542 | Drone2 | team | Flying to P09 |
| 548 | Drone1 | team | Flying to P02 |
| 558 | Drone2 | team | Flying to P13 |
| 562 | Drone4 | team | Flying to P07 |
| 567 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone4 at P10 |
| 569 | Drone1 | team | Flying to P09 |
| 573 | Drone2 | team | Flying to P09 |
| 593 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone2 at P09 |
| 597 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone4 at P07 |
| 598 | Drone2 | team | Holding for 20 seconds to avoid collision with Drone3 at P05 |
| 605 | Drone1 | team | Flying to P13 |
| 620 | Drone1 | team | Flying to P09 |
| 623 | Drone4 | team | Flying to P10 |
| 627 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone4 at P07 |
| 628 | Drone2 | team | Flying to P13 |
| 635 | Drone1 | team | Flying to P07 |
| 645 | Drone4 | team | Flying to P12 |
| 647 | Drone3 | team | Flying to P07 |
| 653 | Drone2 | team | Holding for 30 seconds to avoid collision |
| 673 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone3 at P07 |
| 675 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone4 at P12 |
| 680 | Drone1 | team | Holding for 15 seconds to avoid collision with Drone4 at P12 |
| 695 | Drone3 | team | Flying to P10 |
| 703 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone4 at P12 |
| 705 | Drone1 | team | Flying to P05 |
| 713 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone1 at P07 |
| 717 | Drone3 | team | Flying to P07 |
| 732 | Drone1 | team | Flying to P07 |
| 738 | Drone3 | team | Flying to P10 |
| 743 | Drone2 | team | Flying to P09 |
| 753 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone1 at P07 |
| 758 | Drone2 | team | Flying to P13 |
| 760 | Drone1 | team | Holding for 15 seconds to avoid collision with Drone3 at P10 |
| 760 | Drone3 | team | Flying to P07 |
| 783 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone3 |
| 785 | Drone1 | team | Flying to P05 |
| 791 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone1 at P07 |
| 793 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone1 at P07 |
| 802 | Drone1 | team | Flying to P07 |
| 820 | Drone1 | team | Flying to P10 |
| 821 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone1 at P05 |
| 823 | Drone2 | team | Flying to P09 |
| 833 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone1 at P10 |
| 838 | Drone2 | team | Flying to P13 |
| 841 | Drone1 | team | Flying to P07 |
| 841 | Drone3 | team | Flying to P05 |
| 863 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone3 |
| 869 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone4 at P12 |
| 872 | Drone1 | team | Holding for 15 seconds to avoid collision with Drone3 at P05 |
| 873 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone3 at P05 |
| 889 | Drone3 | team | Flying to P07 |
| 907 | Drone1 | team | Holding for 15 seconds to avoid collision |
| 907 | Drone3 | team | Flying to P05 |
| 913 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone2 at P13 |
| 913 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone1 at P07 |
| 925 | Drone3 | team | Flying to P07 |
| 932 | Drone1 | team | Flying to P10 |
| 953 | Drone1 | team | Flying to P07 |
| 953 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone3 at P07 |
| 953 | Drone3 | team | Holding for 15 seconds to avoid collision with Drone1 at P10 |
| 963 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone3 at P07 |
| 974 | Drone1 | team | Flying to P10 |
| 978 | Drone3 | team | Flying to P10 at 8 m/s |
| 993 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone1 at P10 |
| 995 | Drone1 | team | Flying to P07 at 8 m/s |
| 1000 | Drone3 | team | Flying to P07 |
| 1013 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone1 at P07 |
| 1026 | Drone1 | team | Holding for 15 seconds to avoid collision with Drone3 at P07 |
| 1031 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone4 at P12 |
| 1033 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone3 at P07 |
| 1051 | Drone1 | team | Flying to P10 at 8 m/s |
| 1051 | Drone3 | team | Flying to P10 at 8 m/s |
| 1063 | Drone4 | team | Flying to P07 at 8 m/s |
| 1063 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone4 at P12 |
| 1072 | Drone1 | team | Flying to P07 at 8 m/s |
| 1073 | Drone3 | team | Flying to P12 at 8 m/s |
| 1095 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone1 at P07 |
| 1101 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone1 at P07 |
| 1103 | Drone1 | team | Flying to P05 at 8 m/s |
| 1103 | Drone2 | team | Flying to P09 at 8 m/s |
| 1118 | Drone2 | team | Flying to P13 at 8 m/s |
| 1130 | Drone1 | team | Flying to P07 at 8 m/s |
| 1131 | Drone3 | team | Holding for 15 seconds to avoid collision with Drone1 at P05 |
| 1133 | Drone2 | team | Flying to P09 at 8 m/s |
| 1135 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone1 at P05 |
| 1148 | Drone2 | team | Flying to P10 at 8 m/s |
| 1158 | Drone1 | team | Flying to P05 at 8 m/s |
| 1165 | Drone4 | team | Flying to P05 at 8 m/s |
| 1166 | Drone3 | team | Holding for 15 seconds to avoid collision with Drone2 at P10 |
| 1185 | Drone1 | team | Flying to P01 at 5 m/s |
| 1194 | Drone4 | team | Flying to P07 at 8 m/s |
| 1201 | Drone3 | team | Holding for 15 seconds to avoid collision with Drone4 at P05 |
| 1211 | Drone4 | team | Flying to P05 at 8 m/s |
| 1229 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone4 at P05 |
| 1229 | Drone4 | team | Flying to P07 at 8 m/s |
| 1233 | Drone1 | team | Flying to P07 at 8 m/s |
| 1236 | Drone3 | team | Holding for 15 seconds to avoid collision with Drone4 at P05 |
| 1247 | Drone4 | team | Flying to P05 at 8 m/s |
| 1265 | Drone1 | team | Flying to P10 at 8 m/s |
| 1269 | Drone2 | team | Flying to P02 at 8 m/s |
| 1271 | Drone3 | team | Holding for 15 seconds to avoid collision with Drone1 at P07 |
| 1275 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone1 at P07 |
| 1286 | Drone1 | team | Flying to P07 at 8 m/s |
| 1291 | Drone2 | team | Flying to P01 at 8 m/s |
| 1306 | Drone3 | team | Holding for 20 seconds to avoid collision with Drone4 at P05 |
| 1314 | Drone2 | team | Flying to P02 at 8 m/s |
| 1315 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone2 at P01 |
| 1317 | Drone1 | team | Flying to P10 at 8 m/s |
| 1345 | Drone4 | team | Flying to P07 at 8 m/s |
| 1346 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone4 at P05 |
| 1346 | Drone3 | team | Holding for 15 seconds to avoid collision with Drone4 at P05 |
| 1348 | Drone1 | team | Holding for 15 seconds to avoid collision with Drone4 at P05 |
| 1363 | Drone4 | team | Flying to P05 at 8 m/s |
| 1373 | Drone1 | team | Flying to P12 at 8 m/s |
| 1381 | Drone3 | team | Holding for 15 seconds to avoid collision with Drone1 at P10 |
| 1391 | Drone4 | team | Holding for 20 seconds to avoid collision with Drone1 at P12 |
| 1396 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone1 at P12 |
| 1401 | Drone1 | team | Holding for 15 seconds to avoid collision with Drone2 at P02 |
| 1406 | Drone3 | team | Flying to P07 at 8 m/s |
| 1421 | Drone4 | team | Flying to P01 at 8 m/s |
| 1429 | Drone3 | team | Flying to P10 at 8 m/s |
| 1436 | Drone1 | team | Holding for 15 seconds to avoid collision with Drone3 at P07 |
| 1436 | Drone2 | team | Flying to P09 at 8 m/s |
| 1452 | Drone4 | team | Flying to P02 at 8 m/s |
| 1461 | Drone1 | team | Flying to P07 at 8 m/s |
... and 970 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 15870 s in all, across 4 vehicles.

The model was asked 1587 times: 25166.8 s in all, median 16.74 s, longest 61.47 s; 15001573 tokens, the largest single choice 20643. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14527 s of the mock's clock.

**Mission: NOT MET** — Drone2 ended after 6122 s of a 14400 s patrol; Drone2 ended early: the model gave no reply 3 times in a row; Drone3 ended after 7220 s of a 14400 s patrol; Drone3 ended early: the model gave no reply 3 times in a row; Drone4 ended after 7483 s of a 14400 s patrol; Drone4 ended early: the model gave no reply 3 times in a row.
