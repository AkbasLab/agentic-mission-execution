# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T02:33:48, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P35** (240.9, -53.4) (search seed 7), seen within 20 m; what each drone knew of the others: **talk**.

| | |
|---|---|
| Found | Drone3, at 268.4 s |
| Confirmed | Drone2, at 290.8 s |
| Spots searched | 40 of 42 |
| Spots searched more than once | 23 |
| Spots by each drone | Drone1 21, Drone2 24, Drone3 17, Drone4 15 |
| Messages sent | 84 |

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
| P12 | 2 | 1 | 0 | 0 | 1 | 925 |
| P13 | 3 | 1 | 0 | 1 | 1 | 919 |
| P14 | 3 | 1 | 0 | 1 | 1 | 912 |
| P15 | 3 | 1 | 0 | 1 | 1 | 905 |
| P16 | 2 | 1 | 0 | 1 | 0 | 1066 |
| P17 | 3 | 1 | 1 | 1 | 0 | 1051 |
| P18 | 3 | 1 | 1 | 1 | 0 | 959 |
| P19 | 3 | 1 | 1 | 1 | 0 | 1035 |
| P20 | 3 | 1 | 1 | 1 | 0 | 1004 |
| P21 | 3 | 1 | 1 | 1 | 0 | 970 |
| P22 | 3 | 1 | 1 | 1 | 0 | 966 |
| P23 | 3 | 1 | 1 | 1 | 0 | 966 |
| P24 | 3 | 1 | 1 | 1 | 0 | 963 |
| P25 | 3 | 1 | 1 | 1 | 0 | 946 |
| P26 | 3 | 1 | 1 | 1 | 0 | 935 |
| P27 | 2 | 1 | 1 | 0 | 0 | 930 |
| P28 | 2 | 1 | 1 | 0 | 0 | 906 |
| P29 | 1 | 0 | 1 | 0 | 0 | 1062 |
| P30 | 1 | 0 | 1 | 0 | 0 | 1055 |
| P31 | 1 | 0 | 1 | 0 | 0 | 1051 |
| P32 | 1 | 0 | 1 | 0 | 0 | 944 |
| P33 | 1 | 0 | 1 | 0 | 0 | 903 |
| P34 | 1 | 0 | 1 | 0 | 0 | 1042 |
| P35 | 1 | 0 | 1 | 0 | 0 | 890 |
| P36 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P37 | 1 | 0 | 1 | 0 | 0 | 1030 |
| P38 | 2 | 0 | 1 | 1 | 0 | 926 |
| P39 | 1 | 0 | 1 | 0 | 0 | 1004 |
| P40 | 1 | 0 | 1 | 0 | 0 | 986 |
| P41 | 1 | 0 | 1 | 0 | 0 | 973 |
| P42 | 1 | 0 | 1 | 0 | 0 | 954 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1648 | 82.8 | 1 | 23 | 0 | 0 | 21 | 22 at 5 m/s |
| Drone2 | 1640 | 80.9 | 1 | 33 | 0 | 0 | 27 | 26 at 5 m/s |
| Drone3 | 1429 | 83.6 | 1 | 22 | 0 | 0 | 20 | 2 at 3 m/s, 14 at 5 m/s, 2 at 8 m/s |
| Drone4 | 1526 | 84.4 | 2 | 19 | 0 | 0 | 16 | 16 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 15. Drones in the air are routed 10 m apart.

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
| 246 | Drone2 | team | Drone2 flying to P32 |
| 255 | Drone3 | team | Drone3 flying to P26 at 28m |
| 256 | Drone2 | team | Drone2 flying to P33 |
| 269 | Drone4 | team | Drone4 flying to P12 |
| 270 | Drone1 | team | Drone1 flying to P28 |
| 275 | Drone4 | team | Drone4 flying to P13 |
| 275 | Drone3 | team | Drone3 found the red truck at P35, waiting for confirmation |
| 282 | Drone4 | team | Drone4 flying to P14 |
| 286 | Drone3 | team | Drone3 still waiting for confirmation at P35 |
| 289 | Drone4 | team | Drone4 flying to P15 |
| 296 | Drone3 | team | Drone3 returning home |
| 308 | Drone2 | team | Drone2 flying to P35 to confirm |
| 359 | Drone3 | team | Drone3 finished the mission |
| 366 | Drone2 | team | Drone2 returning home |
| 422 | Drone2 | team | Drone2 finished the mission |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 55 s in all, across 4 vehicles.

The model was asked 110 times: 891.4 s in all, median 7.38 s, longest 42.06 s; 463855 tokens, the largest single choice 9871. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

422 s of the mock's clock.

**Mission: MET** — the red truck found by Drone3 and confirmed by Drone2, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
