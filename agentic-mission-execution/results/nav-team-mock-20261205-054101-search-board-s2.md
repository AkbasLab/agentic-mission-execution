# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T05:40:59, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P42** (271.6, -210.1) (search seed 2), seen within 20 m; what each drone knew of the others: **board**.

| | |
|---|---|
| Found | Drone3, at 162.4 s |
| Confirmed | Drone4, at 217.7 s |
| Spots searched | 42 of 42 |
| Spots searched more than once | 0 |
| Spots by each drone | Drone1 12, Drone2 14, Drone3 8, Drone4 8 |
| Messages sent | 55 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 1 | 1 | 0 | 0 | 0 | 1070 |
| P02 | 1 | 1 | 0 | 0 | 0 | 1063 |
| P03 | 1 | 1 | 0 | 0 | 0 | 1165 |
| P04 | 1 | 1 | 0 | 0 | 0 | 1153 |
| P05 | 1 | 1 | 0 | 0 | 0 | 1146 |
| P06 | 1 | 1 | 0 | 0 | 0 | 1142 |
| P07 | 1 | 1 | 0 | 0 | 0 | 1125 |
| P08 | 1 | 0 | 0 | 1 | 0 | 1147 |
| P09 | 1 | 1 | 0 | 0 | 0 | 1106 |
| P10 | 1 | 0 | 0 | 1 | 0 | 1135 |
| P11 | 1 | 1 | 0 | 0 | 0 | 1114 |
| P12 | 1 | 0 | 0 | 0 | 1 | 1105 |
| P13 | 1 | 0 | 0 | 0 | 1 | 1112 |
| P14 | 1 | 0 | 0 | 1 | 0 | 1095 |
| P15 | 1 | 0 | 0 | 0 | 1 | 1125 |
| P16 | 1 | 0 | 0 | 1 | 0 | 1127 |
| P17 | 1 | 0 | 1 | 0 | 0 | 1117 |
| P18 | 1 | 1 | 0 | 0 | 0 | 1090 |
| P19 | 1 | 0 | 1 | 0 | 0 | 1159 |
| P20 | 1 | 0 | 1 | 0 | 0 | 1157 |
| P21 | 1 | 0 | 0 | 0 | 1 | 1072 |
| P22 | 1 | 0 | 0 | 1 | 0 | 1069 |
| P23 | 1 | 0 | 1 | 0 | 0 | 1149 |
| P24 | 1 | 0 | 1 | 0 | 0 | 1147 |
| P25 | 1 | 0 | 1 | 0 | 0 | 1104 |
| P26 | 1 | 0 | 1 | 0 | 0 | 1139 |
| P27 | 1 | 0 | 1 | 0 | 0 | 1137 |
| P28 | 1 | 0 | 1 | 0 | 0 | 1094 |
| P29 | 1 | 0 | 1 | 0 | 0 | 1088 |
| P30 | 1 | 0 | 1 | 0 | 0 | 1081 |
| P31 | 1 | 0 | 1 | 0 | 0 | 1077 |
| P32 | 1 | 0 | 1 | 0 | 0 | 1058 |
| P33 | 1 | 1 | 0 | 0 | 0 | 1012 |
| P34 | 1 | 0 | 0 | 0 | 1 | 1054 |
| P35 | 1 | 0 | 0 | 0 | 1 | 1019 |
| P36 | 1 | 0 | 0 | 1 | 0 | 1043 |
| P37 | 1 | 0 | 0 | 0 | 1 | 1042 |
| P38 | 1 | 0 | 1 | 0 | 0 | 1009 |
| P39 | 1 | 0 | 0 | 0 | 1 | 1029 |
| P40 | 1 | 0 | 0 | 1 | 0 | 1022 |
| P41 | 1 | 1 | 0 | 0 | 0 | 993 |
| P42 | 1 | 0 | 0 | 1 | 0 | 1011 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1269 | 87.5 | 1 | 14 | 0 | 0 | 12 | 12 at 5 m/s, 1 at 8 m/s |
| Drone2 | 1109 | 87.1 | 1 | 20 | 0 | 0 | 17 | 15 at 5 m/s |
| Drone3 | 939 | 87.4 | 1 | 14 | 0 | 0 | 13 | 7 at 3 m/s, 2 at 5 m/s |
| Drone4 | 1190 | 86.0 | 1 | 15 | 0 | 0 | 13 | 2 at 3 m/s, 8 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 14. Drones in the air are routed 10 m apart.

## What was said (55 messages)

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
| 54 | Drone2 | team | Drone2 heading to P26 |
| 55 | Drone1 | team | Drone1 heading to P06 |
| 59 | Drone1 | team | Drone1 heading to P07 |
| 61 | Drone2 | team | Drone2 heading to P27 |
| 65 | Drone2 | team | Drone2 heading to P17 |
| 66 | Drone3 | team | Drone3 heading to P16 |
| 76 | Drone4 | team | Drone4 heading to P13 |
| 76 | Drone1 | team | Drone1 heading to P11 |
| 83 | Drone2 | team | Drone2 heading to P25 |
| 84 | Drone3 | team | Drone3 heading to P14 |
| 87 | Drone1 | team | Drone1 heading to P09 |
| 89 | Drone4 | team | Drone4 heading to P12 |
| 95 | Drone1 | team | Drone1 heading to P18 |
| 96 | Drone2 | team | Drone2 heading to P28 |
| 102 | Drone4 | team | Drone4 heading to P21 |
| 106 | Drone3 | team | Drone3 heading to P22 |
| 107 | Drone2 | team | Drone2 heading to P29 |
| 111 | Drone1 | team | Drone1 heading to P01 |
| 112 | Drone2 | team | Drone2 heading to P30 |
| 120 | Drone2 | team | Drone2 heading to P31 |
| 124 | Drone2 | team | Drone2 heading to P32 |
| 130 | Drone4 | team | Drone4 heading to P34 |
| 130 | Drone1 | team | Drone1 heading to P02 |
| 132 | Drone3 | team | Drone3 heading to P36 |
| 138 | Drone1 | team | Drone1 heading to P33 |
| 147 | Drone4 | team | Drone4 heading to P37 |
| 154 | Drone2 | team | Drone2 heading to P38 |
| 158 | Drone3 | team | Drone3 heading to P40 |
| 159 | Drone4 | team | Drone4 heading to P39 |
| 172 | Drone4 | team | Drone4 heading to P35 |
| 179 | Drone3 | team | Drone3 found the red truck at P42, coming to confirm |
| 182 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 188 | Drone4 | team | Drone4 heading to confirm at P42 |
| 189 | Drone1 | team | Drone1 heading to P41 at 28m |
| 190 | Drone3 | team | Drone3 waiting for confirmation at P42 |
| 200 | Drone3 | team | Drone3 still waiting for confirmation at P42 |
| 203 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 211 | Drone3 | team | Drone3 still waiting for confirmation at P42 |
| 214 | Drone2 | team | Drone2 holding to avoid Drone4 at P42 confirmation |
| 221 | Drone3 | team | Drone3 heading home |
| 224 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 225 | Drone2 | team | Drone2 heading home |
| 230 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 235 | Drone4 | team | Drone4 heading home |
| 299 | Drone3 | team | Drone3 finished the mission |
| 315 | Drone4 | team | Drone4 finished the mission |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 39 s in all, across 4 vehicles.

The model was asked 78 times: 676.8 s in all, median 7.23 s, longest 44.66 s; 351613 tokens, the largest single choice 11282. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

315 s of the mock's clock.

**Mission: MET** — the red truck found by Drone3 and confirmed by Drone4, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
