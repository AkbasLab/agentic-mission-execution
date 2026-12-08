# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T00:44:38, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P24** (180.1, -53.6) (search seed 1), seen within 20 m; what each drone knew of the others: **talk**.

| | |
|---|---|
| Found | Drone2, at 47.3 s |
| Confirmed | Drone1, at 391.1 s |
| Spots searched | 36 of 42 |
| Spots searched more than once | 21 |
| Spots by each drone | Drone1 15, Drone2 4, Drone3 24, Drone4 24 |
| Messages sent | 107 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 0 | 1 | 1138 |
| P02 | 1 | 0 | 0 | 0 | 1 | 1130 |
| P03 | 2 | 1 | 0 | 0 | 1 | 1088 |
| P04 | 2 | 1 | 0 | 0 | 1 | 1118 |
| P05 | 1 | 0 | 0 | 0 | 1 | 1111 |
| P06 | 1 | 0 | 0 | 0 | 1 | 1107 |
| P07 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P08 | 1 | 0 | 0 | 1 | 0 | 1147 |
| P09 | 1 | 0 | 0 | 0 | 1 | 1041 |
| P10 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P11 | 2 | 1 | 0 | 0 | 1 | 844 |
| P12 | 2 | 1 | 0 | 0 | 1 | 1054 |
| P13 | 2 | 1 | 0 | 0 | 1 | 1021 |
| P14 | 3 | 1 | 0 | 1 | 1 | 1014 |
| P15 | 3 | 1 | 0 | 1 | 1 | 1008 |
| P16 | 3 | 1 | 0 | 1 | 1 | 1000 |
| P17 | 3 | 1 | 0 | 1 | 1 | 985 |
| P18 | 3 | 1 | 0 | 1 | 1 | 974 |
| P19 | 4 | 1 | 1 | 1 | 1 | 947 |
| P20 | 5 | 1 | 1 | 1 | 2 | 944 |
| P21 | 3 | 1 | 0 | 1 | 1 | 917 |
| P22 | 2 | 1 | 0 | 1 | 0 | 949 |
| P23 | 2 | 1 | 1 | 0 | 0 | 804 |
| P24 | 1 | 0 | 1 | 0 | 0 | 1145 |
| P25 | 2 | 0 | 0 | 1 | 1 | 862 |
| P26 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P27 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P28 | 2 | 0 | 0 | 1 | 1 | 851 |
| P29 | 2 | 0 | 0 | 1 | 1 | 846 |
| P30 | 2 | 0 | 0 | 1 | 1 | 830 |
| P31 | 2 | 0 | 0 | 1 | 1 | 826 |
| P32 | 2 | 0 | 0 | 1 | 1 | 808 |
| P33 | 1 | 0 | 0 | 1 | 0 | 807 |
| P34 | 1 | 0 | 0 | 1 | 0 | 942 |
| P35 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P36 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P37 | 1 | 0 | 0 | 1 | 0 | 933 |
| P38 | 1 | 0 | 0 | 1 | 0 | 913 |
| P39 | 1 | 0 | 0 | 1 | 0 | 907 |
| P40 | 1 | 0 | 0 | 1 | 0 | 888 |
| P41 | 1 | 0 | 0 | 1 | 0 | 875 |
| P42 | 1 | 0 | 0 | 1 | 0 | 857 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1400 | 81.2 | 1 | 28 | 0 | 0 | 17 | 1 at 3 m/s, 15 at 5 m/s |
| Drone2 | 436 | 85.3 | 1 | 38 | 0 | 0 | 38 | 1 at 3 m/s, 4 at 5 m/s |
| Drone3 | 1819 | 79.3 | 1 | 31 | 0 | 0 | 26 | 1 at 3 m/s, 24 at 5 m/s |
| Drone4 | 1946 | 78.6 | 2 | 36 | 0 | 0 | 26 | 25 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 30. Drones in the air are routed 10 m apart.

## What was said (107 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone3 | team | Drone3 starting search at P08 |
| 8 | Drone2 | team | Drone2 starting search at P19 |
| 11 | Drone1 | team | Drone1 starting search at P03 |
| 15 | Drone4 | team | Drone4 starting search at P01 |
| 21 | Drone4 | team | Drone4 flying to P01 |
| 35 | Drone1 | team | Drone1 flying to P04 |
| 41 | Drone2 | team | Drone2 flying to P20 |
| 44 | Drone2 | team | Drone2 flying to P23 |
| 48 | Drone1 | team | Drone1 flying to P14 |
| 51 | Drone2 | team | Drone2 found the red truck at P24, coming to confirm |
| 56 | Drone2 | team | Drone2 waiting for confirmation at P24 |
| 63 | Drone4 | team | Drone4 flying to P02 |
| 63 | Drone1 | team | Drone1 flying to P13 |
| 65 | Drone3 | team | Drone3 flying to P14 |
| 66 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 70 | Drone4 | team | Drone4 flying to P04 |
| 77 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 80 | Drone3 | team | Drone3 flying to P15 |
| 82 | Drone1 | team | Drone1 flying to P12 |
| 83 | Drone4 | team | Drone4 flying to P05 |
| 86 | Drone3 | team | Drone3 flying to P16 |
| 87 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 89 | Drone1 | team | Drone1 flying to P15 |
| 90 | Drone4 | team | Drone4 flying to P06 |
| 93 | Drone3 | team | Drone3 flying to P17 |
| 94 | Drone4 | team | Drone4 flying to P03 |
| 98 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 107 | Drone3 | team | Drone3 flying to P18 |
| 107 | Drone1 | team | Drone1 flying to P16 |
| 108 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 112 | Drone4 | team | Drone4 flying to P11 |
| 115 | Drone1 | team | Drone1 flying to P17 |
| 118 | Drone3 | team | Drone3 flying to P19 |
| 119 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 129 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 135 | Drone1 | team | Drone1 flying to P18 |
| 140 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 140 | Drone4 | team | Drone4 flying to P12 |
| 144 | Drone3 | team | Drone3 flying to P20 |
| 147 | Drone4 | team | Drone4 flying to P09 |
| 147 | Drone3 | team | Drone3 flying to P21 |
| 150 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 158 | Drone1 | team | Drone1 flying to P19 at 38m |
| 160 | Drone4 | team | Drone4 flying to P13 |
| 161 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 171 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 174 | Drone3 | team | Drone3 flying to P22 |
| 180 | Drone4 | team | Drone4 flying to P14 |
| 182 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 187 | Drone4 | team | Drone4 flying to P15 |
| 192 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 193 | Drone4 | team | Drone4 flying to P16 |
| 201 | Drone4 | team | Drone4 flying to P17 |
| 201 | Drone1 | team | Drone1 flying to P20 |
| 203 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 210 | Drone3 | team | Drone3 flying to P25 |
| 213 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 216 | Drone4 | team | Drone4 flying to P18 |
| 218 | Drone1 | team | Drone1 flying to P21 at 38m |
| 222 | Drone3 | team | Drone3 flying to P28 |
| 224 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 227 | Drone4 | team | Drone4 flying to P19 |
| 233 | Drone3 | team | Drone3 flying to P29 |
| 234 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 238 | Drone3 | team | Drone3 flying to P30 |
| 245 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 246 | Drone3 | team | Drone3 flying to P31 |
| 247 | Drone1 | team | Drone1 flying to P22 |
| 250 | Drone3 | team | Drone3 flying to P34 |
| 254 | Drone4 | team | Drone4 flying to P20 |
| 255 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 257 | Drone4 | team | Drone4 flying to P21 |
| 258 | Drone3 | team | Drone3 flying to P37 |
| 266 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 268 | Drone3 | team | Drone3 flying to P38 |
| 276 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 287 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 287 | Drone3 | team | Drone3 flying to P39 |
| 294 | Drone3 | team | Drone3 flying to P40 |
| 297 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 308 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 313 | Drone3 | team | Drone3 flying to P41 |
| 318 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 325 | Drone3 | team | Drone3 flying to P42 |
| 326 | Drone4 | team | Drone4 flying to P25 |
| 329 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 339 | Drone4 | team | Drone4 flying to P28 |
| 339 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 340 | Drone1 | team | Drone1 flying to P11 |
| 344 | Drone3 | team | Drone3 flying to P32 |
| 350 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 350 | Drone4 | team | Drone4 flying to P29 |
| 353 | Drone3 | team | Drone3 flying to P33 |
| 357 | Drone1 | team | Drone1 flying to P23 at 38m layer |
| 360 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 361 | Drone4 | team | Drone4 flying to P30 at 38m layer |
| 371 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 371 | Drone4 | team | Drone4 flying to P31 at 38m layer |
| 375 | Drone4 | team | Drone4 flying to P32 at 38m layer |
| 381 | Drone2 | team | Drone2 still waiting for confirmation at P24 |
| 392 | Drone2 | team | Drone2 returning home |
| 393 | Drone4 | team | Drone4 returning home |
| 394 | Drone3 | team | Drone3 returning home |
| 397 | Drone1 | team | Drone1 returning home, search over |
| 437 | Drone2 | team | Drone2 finished mission |
| 445 | Drone1 | team | Drone1 finished mission |
| 451 | Drone3 | team | Drone3 finished mission |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 81 s in all, across 4 vehicles.

The model was asked 162 times: 1218.6 s in all, median 7.17 s, longest 44.20 s; 698436 tokens, the largest single choice 10376. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

474 s of the mock's clock.

**Mission: MET** — the red truck found by Drone2 and confirmed by Drone1, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
