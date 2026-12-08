# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T06:42:11, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P06** (89.6, -170.9) (search seed 8), seen within 20 m; what each drone knew of the others: **board**.

| | |
|---|---|
| Found | Drone1, at 52.1 s |
| Confirmed | Drone4, at 149.2 s |
| Spots searched | 32 of 42 |
| Spots searched more than once | 0 |
| Spots by each drone | Drone1 4, Drone2 12, Drone3 8, Drone4 8 |
| Messages sent | 41 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 0 | 1 | 1071 |
| P02 | 1 | 0 | 0 | 0 | 1 | 1064 |
| P03 | 1 | 1 | 0 | 0 | 0 | 1165 |
| P04 | 1 | 1 | 0 | 0 | 0 | 1153 |
| P05 | 1 | 1 | 0 | 0 | 0 | 1146 |
| P06 | 1 | 1 | 0 | 0 | 0 | 1142 |
| P07 | 1 | 0 | 0 | 0 | 1 | 1085 |
| P08 | 1 | 0 | 0 | 1 | 0 | 1147 |
| P09 | 1 | 0 | 0 | 0 | 1 | 1092 |
| P10 | 1 | 0 | 0 | 1 | 0 | 1135 |
| P11 | 1 | 0 | 0 | 0 | 1 | 1099 |
| P12 | 1 | 0 | 0 | 0 | 1 | 1106 |
| P13 | 1 | 0 | 1 | 0 | 0 | 1103 |
| P14 | 1 | 0 | 0 | 1 | 0 | 1096 |
| P15 | 1 | 0 | 0 | 0 | 1 | 1125 |
| P16 | 1 | 0 | 1 | 0 | 0 | 1133 |
| P17 | 1 | 0 | 0 | 1 | 0 | 1107 |
| P18 | 1 | 0 | 1 | 0 | 0 | 1094 |
| P19 | 1 | 0 | 1 | 0 | 0 | 1159 |
| P20 | 1 | 0 | 1 | 0 | 0 | 1157 |
| P21 | 1 | 0 | 0 | 1 | 0 | 1078 |
| P22 | 1 | 0 | 1 | 0 | 0 | 1086 |
| P23 | 1 | 0 | 1 | 0 | 0 | 1149 |
| P24 | 1 | 0 | 1 | 0 | 0 | 1147 |
| P25 | 1 | 0 | 1 | 0 | 0 | 1074 |
| P26 | 1 | 0 | 0 | 0 | 1 | 986 |
| P27 | 1 | 0 | 1 | 0 | 0 | 1059 |
| P28 | 1 | 0 | 0 | 1 | 0 | 1061 |
| P29 | 1 | 0 | 0 | 1 | 0 | 1054 |
| P30 | 1 | 0 | 0 | 1 | 0 | 1041 |
| P31 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P32 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P33 | 1 | 0 | 1 | 0 | 0 | 1052 |
| P34 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P35 | 1 | 0 | 1 | 0 | 0 | 1049 |
| P36 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P37 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P38 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P39 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P40 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P41 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P42 | 0 | 0 | 0 | 0 | 0 | 1200 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 442 | 92.5 | 1 | 9 | 0 | 0 | 9 | 5 at 5 m/s |
| Drone2 | 889 | 90.3 | 1 | 15 | 0 | 0 | 14 | 13 at 5 m/s |
| Drone3 | 796 | 90.1 | 1 | 11 | 0 | 0 | 10 | 7 at 3 m/s, 2 at 5 m/s |
| Drone4 | 972 | 88.4 | 1 | 10 | 0 | 0 | 8 | 2 at 3 m/s, 7 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 5. Drones in the air are routed 10 m apart.

## What was said (41 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone3 | team | Drone3 heading to P08 |
| 8 | Drone2 | team | Drone2 heading to P19 |
| 11 | Drone1 | team | Drone1 heading to P03 |
| 35 | Drone1 | team | Drone1 heading to P04 |
| 41 | Drone2 | team | Drone2 heading to P20 |
| 44 | Drone2 | team | Drone2 heading to P23 |
| 48 | Drone1 | team | Drone1 heading to P05 |
| 51 | Drone2 | team | Drone2 heading to P24 |
| 53 | Drone3 | team | Drone3 heading to P10 |
| 54 | Drone2 | team | Drone2 heading to P16 |
| 55 | Drone1 | team | Drone1 found the red truck at P06 |
| 59 | Drone1 | team | Drone1 waiting for confirmation at P06 |
| 66 | Drone3 | team | Drone3 heading to P17 |
| 76 | Drone4 | team | Drone4 heading to P12 |
| 79 | Drone2 | team | Drone2 heading to P13 |
| 89 | Drone1 | team | Drone1 still waiting for confirmation at P06 |
| 94 | Drone3 | team | Drone3 heading to P14 |
| 95 | Drone4 | team | Drone4 heading to P11 |
| 98 | Drone2 | team | Drone2 heading to P18 |
| 101 | Drone4 | team | Drone4 heading to P09 |
| 105 | Drone3 | team | Drone3 heading to P21 |
| 107 | Drone2 | team | Drone2 heading to P22 |
| 109 | Drone4 | team | Drone4 heading to P07 |
| 114 | Drone2 | team | Drone2 heading to P25 |
| 115 | Drone4 | team | Drone4 heading to P01 |
| 120 | Drone1 | team | Drone1 still waiting for confirmation at P06 |
| 127 | Drone2 | team | Drone2 heading to P27 |
| 128 | Drone3 | team | Drone3 heading to P28 |
| 130 | Drone4 | team | Drone4 heading to P02 |
| 137 | Drone4 | team | Drone4 heading to P26 |
| 139 | Drone3 | team | Drone3 heading to P29 |
| 142 | Drone2 | team | Drone2 heading to P33 |
| 147 | Drone3 | team | Drone3 heading to P30 |
| 149 | Drone2 | team | Drone2 heading to P35 |
| 150 | Drone1 | team | Drone1 heading home |
| 152 | Drone2 | team | Drone2 heading home |
| 159 | Drone3 | team | Drone3 heading home |
| 196 | Drone1 | team | Drone1 finished the mission |
| 208 | Drone2 | team | Drone2 finished the mission |
| 214 | Drone4 | team | Drone4 heading home |
| 227 | Drone3 | team | Drone3 finished the mission |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 25 s in all, across 4 vehicles.

The model was asked 50 times: 485.1 s in all, median 7.20 s, longest 43.98 s; 221091 tokens, the largest single choice 9664. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

266 s of the mock's clock.

**Mission: MET** — the red truck found by Drone1 and confirmed by Drone4, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
