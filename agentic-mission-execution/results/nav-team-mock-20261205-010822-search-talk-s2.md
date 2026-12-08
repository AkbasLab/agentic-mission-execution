# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T01:08:19, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P42** (271.6, -210.1) (search seed 2), seen within 20 m; what each drone knew of the others: **talk**.

| | |
|---|---|
| Found | Drone2, at 242.3 s |
| Confirmed | Drone1, at 399.1 s |
| Spots searched | 42 of 42 |
| Spots searched more than once | 30 |
| Spots by each drone | Drone1 31, Drone2 22, Drone3 22, Drone4 21 |
| Messages sent | 114 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 0 | 1 | 1138 |
| P02 | 1 | 0 | 0 | 0 | 1 | 1130 |
| P03 | 2 | 1 | 0 | 0 | 1 | 1041 |
| P04 | 2 | 1 | 0 | 0 | 1 | 1118 |
| P05 | 1 | 0 | 0 | 0 | 1 | 1111 |
| P06 | 1 | 0 | 0 | 0 | 1 | 1107 |
| P07 | 1 | 0 | 0 | 0 | 1 | 1089 |
| P08 | 2 | 0 | 0 | 1 | 1 | 1050 |
| P09 | 1 | 0 | 0 | 0 | 1 | 1007 |
| P10 | 3 | 1 | 0 | 1 | 1 | 966 |
| P11 | 2 | 1 | 0 | 0 | 1 | 932 |
| P12 | 2 | 1 | 0 | 0 | 1 | 927 |
| P13 | 3 | 1 | 0 | 1 | 1 | 922 |
| P14 | 3 | 1 | 0 | 1 | 1 | 893 |
| P15 | 3 | 1 | 0 | 1 | 1 | 887 |
| P16 | 3 | 1 | 0 | 1 | 1 | 879 |
| P17 | 4 | 1 | 1 | 1 | 1 | 864 |
| P18 | 4 | 1 | 1 | 1 | 1 | 853 |
| P19 | 4 | 1 | 1 | 1 | 1 | 826 |
| P20 | 5 | 1 | 1 | 1 | 2 | 823 |
| P21 | 4 | 1 | 1 | 1 | 1 | 796 |
| P22 | 3 | 1 | 1 | 1 | 0 | 966 |
| P23 | 3 | 1 | 1 | 1 | 0 | 966 |
| P24 | 3 | 1 | 1 | 1 | 0 | 963 |
| P25 | 3 | 1 | 1 | 1 | 0 | 946 |
| P26 | 2 | 1 | 1 | 0 | 0 | 1017 |
| P27 | 3 | 1 | 1 | 1 | 0 | 877 |
| P28 | 3 | 1 | 1 | 1 | 0 | 841 |
| P29 | 3 | 1 | 1 | 1 | 0 | 836 |
| P30 | 3 | 1 | 1 | 1 | 0 | 826 |
| P31 | 3 | 1 | 1 | 1 | 0 | 822 |
| P32 | 2 | 1 | 0 | 1 | 0 | 805 |
| P33 | 2 | 1 | 0 | 1 | 0 | 764 |
| P34 | 2 | 1 | 1 | 0 | 0 | 819 |
| P35 | 1 | 1 | 0 | 0 | 0 | 914 |
| P36 | 1 | 1 | 0 | 0 | 0 | 792 |
| P37 | 1 | 0 | 1 | 0 | 0 | 1030 |
| P38 | 2 | 1 | 1 | 0 | 0 | 906 |
| P39 | 2 | 1 | 1 | 0 | 0 | 901 |
| P40 | 1 | 0 | 1 | 0 | 0 | 986 |
| P41 | 1 | 0 | 1 | 0 | 0 | 973 |
| P42 | 1 | 0 | 1 | 0 | 0 | 954 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 2228 | 76.6 | 1 | 35 | 0 | 0 | 31 | 28 at 5 m/s, 4 at 8 m/s |
| Drone2 | 1490 | 79.0 | 1 | 30 | 0 | 0 | 30 | 23 at 5 m/s |
| Drone3 | 1813 | 78.1 | 1 | 31 | 0 | 0 | 30 | 2 at 3 m/s, 21 at 5 m/s |
| Drone4 | 2057 | 78.4 | 2 | 27 | 0 | 0 | 23 | 20 at 5 m/s, 2 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 27. Drones in the air are routed 10 m apart.

## What was said (114 messages)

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
| 51 | Drone2 | team | Drone2 flying to P24 |
| 53 | Drone3 | team | Drone3 flying to P10 |
| 54 | Drone2 | team | Drone2 flying to P26 |
| 61 | Drone3 | team | Drone3 flying to P15 |
| 61 | Drone2 | team | Drone2 flying to P27 |
| 63 | Drone4 | team | Drone4 flying to P02 |
| 63 | Drone1 | team | Drone1 flying to P13 |
| 64 | Drone2 | team | Drone2 flying to P17 |
| 70 | Drone1 | team | Drone1 flying to P12 |
| 70 | Drone4 | team | Drone4 flying to P04 |
| 71 | Drone3 | team | Drone3 flying to P16 |
| 77 | Drone1 | team | Drone1 flying to P11 |
| 78 | Drone3 | team | Drone3 flying to P19 |
| 83 | Drone2 | team | Drone2 flying to P25 |
| 83 | Drone4 | team | Drone4 flying to P05 |
| 84 | Drone1 | team | Drone1 flying to P10 |
| 86 | Drone3 | team | Drone3 flying to P14 |
| 90 | Drone4 | team | Drone4 flying to P06 |
| 94 | Drone4 | team | Drone4 flying to P07 |
| 96 | Drone2 | team | Drone2 flying to P21 |
| 109 | Drone2 | team | Drone2 flying to P22 |
| 112 | Drone4 | team | Drone4 flying to P08 |
| 113 | Drone2 | team | Drone2 flying to P18 |
| 117 | Drone3 | team | Drone3 flying to P17 |
| 118 | Drone1 | team | Drone1 flying to P15 |
| 120 | Drone2 | team | Drone2 flying to P28 |
| 124 | Drone3 | team | Drone3 flying to P13 |
| 128 | Drone1 | team | Drone1 flying to P16 |
| 133 | Drone2 | team | Drone2 flying to P29 |
| 134 | Drone3 | team | Drone3 flying to P18 |
| 135 | Drone1 | team | Drone1 flying to P17 |
| 138 | Drone2 | team | Drone2 flying to P30 |
| 146 | Drone2 | team | Drone2 flying to P31 |
| 150 | Drone1 | team | Drone1 flying to P19 |
| 150 | Drone4 | team | Drone4 flying to P03 |
| 150 | Drone2 | team | Drone2 flying to P34 |
| 154 | Drone3 | team | Drone3 flying to P20 at 38m |
| 159 | Drone2 | team | Drone2 flying to P37 |
| 160 | Drone4 | team | Drone4 flying to P09 |
| 167 | Drone1 | team | Drone1 flying to P23 |
| 171 | Drone2 | team | Drone2 flying to P38 |
| 174 | Drone1 | team | Drone1 flying to P24 |
| 177 | Drone1 | team | Drone1 flying to P26 |
| 180 | Drone3 | team | Drone3 flying to P21 |
| 184 | Drone1 | team | Drone1 flying to P20 |
| 190 | Drone2 | team | Drone2 flying to P39 |
| 194 | Drone4 | team | Drone4 flying to P10 |
| 196 | Drone2 | team | Drone2 flying to P40 |
| 197 | Drone1 | team | Drone1 flying to P25 |
| 206 | Drone3 | team | Drone3 flying to P22 |
| 209 | Drone3 | team | Drone3 flying to P23 |
| 215 | Drone2 | team | Drone2 flying to P41 |
| 217 | Drone1 | team | Drone1 flying to P21 |
| 228 | Drone2 | team | Drone2 flying to P42 |
| 231 | Drone1 | team | Drone1 flying to P22 |
| 234 | Drone1 | team | Drone1 flying to P18 |
| 235 | Drone4 | team | Drone4 flying to P11 |
| 235 | Drone3 | team | Drone3 flying to P24 |
| 238 | Drone3 | team | Drone3 flying to P25 |
| 242 | Drone1 | team | Drone1 flying to P27 |
| 246 | Drone2 | team | Drone2 has found the red truck at P42 and is holding over it. Another drone needs to confirm. |
| 255 | Drone3 | team | Drone3 waiting before flying to P42 to confirm |
| 266 | Drone3 | team | Drone3 waiting before flying to confirm at P42 |
| 271 | Drone1 | team | Drone1 waiting before flying to confirm at P42 |
| 277 | Drone1 | team | Drone1 waiting before flying to confirm at P42 |
| 277 | Drone2 | team | Drone2 still holding over the red truck at P42, waiting for confirmation. |
| 277 | Drone3 | team | Drone3 waiting before flying to confirm at P42 |
| 279 | Drone4 | team | Drone4 waiting before flying to confirm at P42 |
| 288 | Drone3 | team | Drone3 waiting before flying to confirm at P42 |
| 290 | Drone4 | team | Drone4 waiting before flying to confirm at P42 |
| 299 | Drone3 | team | Drone3 waiting before flying to confirm at P42 |
| 300 | Drone1 | team | Drone1 flying to P28 |
| 301 | Drone4 | team | Drone4 flying to P14 |
| 307 | Drone2 | team | Drone2 still holding over the red truck at P42, waiting for confirmation. |
| 308 | Drone4 | team | Drone4 flying to P15 |
| 309 | Drone3 | team | Drone3 flying to P27 |
| 314 | Drone4 | team | Drone4 flying to P16 |
| 322 | Drone1 | team | Drone1 flying to P29 |
| 322 | Drone4 | team | Drone4 flying to P17 |
| 324 | Drone3 | team | Drone3 waiting before flying to P28 |
| 327 | Drone1 | team | Drone1 flying to P30 |
| 335 | Drone1 | team | Drone1 flying to P31 |
| 335 | Drone3 | team | Drone3 flying to P28 |
| 337 | Drone4 | team | Drone4 flying to P18 |
| 338 | Drone2 | team | Drone2 still holding over the red truck at P42, waiting for confirmation. |
| 339 | Drone1 | team | Drone1 flying to P32 |
| 348 | Drone4 | team | Drone4 flying to P19 |
| 357 | Drone1 | team | Drone1 flying to P34 |
| 359 | Drone3 | team | Drone3 flying to P29 |
| 364 | Drone3 | team | Drone3 flying to P30 |
| 368 | Drone2 | team | Drone2 still holding over the red truck at P42, waiting for confirmation. |
| 374 | Drone3 | team | Drone3 flying to P31 |
| 375 | Drone4 | team | Drone4 flying to P20 |
| 378 | Drone3 | team | Drone3 flying to P32 |
| 378 | Drone4 | team | Drone4 flying to P21 |
| 382 | Drone1 | team | Drone1 flying to P36 |
| 396 | Drone3 | team | Drone3 flying to P33 |
| 399 | Drone2 | team | Drone2 still holding over the red truck at P42, waiting for confirmation. |
| 405 | Drone4 | team | Drone4 returning home |
| 409 | Drone1 | team | Drone1 returning home |
| 429 | Drone2 | team | Drone2 returning home after successful search and confirmation. |
| 437 | Drone3 | team | Drone3 returning home after successful search and confirmation |
| 489 | Drone1 | team | Drone1 finished the mission. |
| 493 | Drone3 | team | Drone3 finished the mission |
| 507 | Drone2 | team | Drone2 finished the mission. |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 72 s in all, across 4 vehicles.

The model was asked 143 times: 1147.4 s in all, median 7.50 s, longest 44.80 s; 617333 tokens, the largest single choice 9172. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

507 s of the mock's clock.

**Mission: MET** — the red truck found by Drone2 and confirmed by Drone1, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
