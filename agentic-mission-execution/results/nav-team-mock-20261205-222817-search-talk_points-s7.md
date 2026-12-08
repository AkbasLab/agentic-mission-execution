# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T22:28:14, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P35** (240.9, -53.4) (search seed 7), seen within 20 m; what each drone knew of the others: **talk_points**.

| | |
|---|---|
| Found | Drone1, at 273.6 s |
| Confirmed | Drone2, at 321.8 s |
| Spots searched | 41 of 42 |
| Spots searched more than once | 24 |
| Spots by each drone | Drone1 20, Drone2 21, Drone3 19, Drone4 16 |
| Messages sent | 84 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 0 | 1 | 1138 |
| P02 | 1 | 0 | 0 | 0 | 1 | 1130 |
| P03 | 1 | 1 | 0 | 0 | 0 | 1165 |
| P04 | 2 | 1 | 0 | 0 | 1 | 1118 |
| P05 | 1 | 0 | 0 | 0 | 1 | 1111 |
| P06 | 1 | 0 | 0 | 0 | 1 | 1107 |
| P07 | 2 | 0 | 0 | 1 | 1 | 969 |
| P08 | 3 | 1 | 0 | 1 | 1 | 992 |
| P09 | 2 | 1 | 0 | 1 | 0 | 987 |
| P10 | 3 | 1 | 0 | 1 | 1 | 1042 |
| P11 | 3 | 1 | 0 | 1 | 1 | 980 |
| P12 | 3 | 1 | 0 | 1 | 1 | 988 |
| P13 | 3 | 1 | 0 | 1 | 1 | 981 |
| P14 | 3 | 1 | 0 | 1 | 1 | 974 |
| P15 | 3 | 1 | 0 | 1 | 1 | 968 |
| P16 | 3 | 1 | 0 | 1 | 1 | 960 |
| P17 | 3 | 1 | 0 | 1 | 1 | 934 |
| P18 | 2 | 0 | 0 | 1 | 1 | 923 |
| P19 | 3 | 1 | 1 | 1 | 0 | 976 |
| P20 | 3 | 1 | 1 | 1 | 0 | 973 |
| P21 | 2 | 0 | 1 | 1 | 0 | 1024 |
| P22 | 2 | 0 | 1 | 1 | 0 | 1010 |
| P23 | 2 | 1 | 1 | 0 | 0 | 943 |
| P24 | 2 | 1 | 1 | 0 | 0 | 940 |
| P25 | 2 | 0 | 1 | 1 | 0 | 929 |
| P26 | 2 | 1 | 1 | 0 | 0 | 933 |
| P27 | 2 | 1 | 1 | 0 | 0 | 930 |
| P28 | 2 | 0 | 1 | 1 | 0 | 918 |
| P29 | 2 | 0 | 1 | 1 | 0 | 900 |
| P30 | 1 | 0 | 1 | 0 | 0 | 1025 |
| P31 | 1 | 0 | 1 | 0 | 0 | 1021 |
| P32 | 1 | 0 | 1 | 0 | 0 | 914 |
| P33 | 1 | 1 | 0 | 0 | 0 | 925 |
| P34 | 1 | 0 | 1 | 0 | 0 | 1012 |
| P35 | 1 | 1 | 0 | 0 | 0 | 920 |
| P36 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P37 | 1 | 0 | 1 | 0 | 0 | 1000 |
| P38 | 1 | 0 | 1 | 0 | 0 | 981 |
| P39 | 1 | 0 | 1 | 0 | 0 | 974 |
| P40 | 1 | 0 | 1 | 0 | 0 | 956 |
| P41 | 1 | 0 | 1 | 0 | 0 | 943 |
| P42 | 1 | 0 | 1 | 0 | 0 | 924 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1495 | 82.2 | 1 | 25 | 0 | 0 | 24 | 1 at 3 m/s, 19 at 5 m/s, 1 at 8 m/s |
| Drone2 | 1804 | 81.3 | 1 | 24 | 0 | 0 | 23 | 23 at 5 m/s |
| Drone3 | 1522 | 83.1 | 1 | 23 | 0 | 0 | 20 | 1 at 3 m/s, 19 at 5 m/s |
| Drone4 | 1403 | 84.6 | 2 | 23 | 0 | 0 | 17 | 17 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 11. Drones in the air are routed 10 m apart.

## What was said (84 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone3 | team | Drone3 starting search at P08 |
| 8 | Drone2 | team | Drone2 starting search at P19 |
| 11 | Drone1 | team | Drone1 starting search at P03 |
| 15 | Drone4 | team | Drone4 starting search at P01 |
| 21 | Drone4 | team | Drone4 flying to P01 |
| 35 | Drone1 | team | Drone1 flying to P04 |
| 41 | Drone2 | team | Drone2 flying to P20 |
| 44 | Drone2 | team | Drone2 flying to P21 |
| 48 | Drone1 | team | Drone1 flying to P14 |
| 53 | Drone3 | team | Drone3 flying to P10 |
| 61 | Drone3 | team | Drone3 flying to P15 |
| 63 | Drone4 | team | Drone4 flying to P02 |
| 63 | Drone1 | team | Drone1 flying to P13 |
| 70 | Drone1 | team | Drone1 flying to P12 |
| 70 | Drone4 | team | Drone4 flying to P04 |
| 71 | Drone2 | team | Drone2 flying to P22 |
| 71 | Drone3 | team | Drone3 flying to P16 |
| 74 | Drone2 | team | Drone2 flying to P23 |
| 77 | Drone1 | team | Drone1 flying to P11 |
| 78 | Drone3 | team | Drone3 flying to P19 |
| 83 | Drone4 | team | Drone4 flying to P05 |
| 84 | Drone1 | team | Drone1 flying to P15 |
| 86 | Drone3 | team | Drone3 flying to P17 |
| 90 | Drone4 | team | Drone4 flying to P06 |
| 94 | Drone4 | team | Drone4 flying to P07 |
| 100 | Drone2 | team | Drone2 flying to P24 |
| 102 | Drone3 | team | Drone3 flying to P14 |
| 103 | Drone2 | team | Drone2 flying to P25 |
| 108 | Drone1 | team | Drone1 flying to P10 |
| 109 | Drone3 | team | Drone3 flying to P20 |
| 112 | Drone4 | team | Drone4 flying to P08 |
| 118 | Drone1 | team | Drone1 flying to P09 |
| 119 | Drone2 | team | Drone2 flying to P26 |
| 124 | Drone3 | team | Drone3 flying to P18 |
| 136 | Drone2 | team | Drone2 flying to P27 |
| 139 | Drone2 | team | Drone2 flying to P28 |
| 148 | Drone3 | team | Drone3 flying to P12 |
| 151 | Drone4 | team | Drone4 flying to P10 |
| 155 | Drone3 | team | Drone3 flying to P13 |
| 162 | Drone3 | team | Drone3 flying to P21 |
| 163 | Drone2 | team | Drone2 flying to P29 |
| 168 | Drone2 | team | Drone2 flying to P30 |
| 170 | Drone1 | team | Drone1 flying to P08 |
| 170 | Drone4 | team | Drone4 flying to P11 at 28m layer |
| 176 | Drone2 | team | Drone2 flying to P31 |
| 180 | Drone2 | team | Drone2 flying to P34 |
| 187 | Drone3 | team | Drone3 flying to P22 |
| 189 | Drone2 | team | Drone2 flying to P37 |
| 191 | Drone3 | team | Drone3 flying to P09 |
| 201 | Drone2 | team | Drone2 flying to P38 |
| 206 | Drone4 | team | Drone4 flying to P12 |
| 209 | Drone1 | team | Drone1 flying to P16 |
| 213 | Drone4 | team | Drone4 flying to P13 |
| 213 | Drone3 | team | Drone3 flying to P11 |
| 217 | Drone1 | team | Drone1 flying to P19 |
| 220 | Drone4 | team | Drone4 flying to P14 |
| 220 | Drone2 | team | Drone2 flying to P39 |
| 221 | Drone3 | team | Drone3 flying to P07 |
| 225 | Drone1 | team | Drone1 flying to P20 |
| 226 | Drone2 | team | Drone2 flying to P40 |
| 227 | Drone4 | team | Drone4 flying to P15 |
| 228 | Drone1 | team | Drone1 flying to P17 |
| 232 | Drone3 | team | Drone3 flying to P25 |
| 233 | Drone4 | team | Drone4 flying to P16 |
| 241 | Drone1 | team | Drone1 flying to P23 |
| 245 | Drone2 | team | Drone2 flying to P41 |
| 252 | Drone4 | team | Drone4 flying to P17 |
| 258 | Drone2 | team | Drone2 flying to P42 |
| 258 | Drone1 | team | Drone1 flying to P24 |
| 261 | Drone1 | team | Drone1 flying to P26 |
| 267 | Drone4 | team | Drone4 flying to P18 |
| 268 | Drone1 | team | Drone1 flying to P27 |
| 271 | Drone1 | team | Drone1 flying to P33 |
| 272 | Drone3 | team | Drone3 flying to P28 |
| 276 | Drone1 | team | Drone1 has found the red truck at P35, coming to confirm |
| 276 | Drone2 | team | Drone2 flying to P32 |
| 281 | Drone1 | team | Drone1 waiting for confirmation at P35 |
| 287 | Drone2 | team | Drone2 confirming the red truck at P35, approaching from beside |
| 294 | Drone3 | team | Drone3 flying to P29 |
| 301 | Drone3 | team | Drone3 returning home |
| 311 | Drone1 | team | Drone1 still waiting for confirmation at P35 |
| 327 | Drone2 | team | Drone2 returning home |
| 342 | Drone1 | team | Drone1 returning home |
| 398 | Drone1 | team | Drone1 finished the mission |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 52 s in all, across 4 vehicles.

The model was asked 105 times: 890.4 s in all, median 7.54 s, longest 42.38 s; 454505 tokens, the largest single choice 9498. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

398 s of the mock's clock.

**Mission: MET** — the red truck found by Drone1 and confirmed by Drone2, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
