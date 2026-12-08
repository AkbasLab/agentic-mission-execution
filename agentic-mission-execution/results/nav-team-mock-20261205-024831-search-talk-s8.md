# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T02:48:29, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P06** (89.6, -170.9) (search seed 8), seen within 20 m; what each drone knew of the others: **talk**.

| | |
|---|---|
| Found | Drone4, at 87.7 s |
| Confirmed | Drone1, at 156.1 s |
| Spots searched | 26 of 42 |
| Spots searched more than once | 10 |
| Spots by each drone | Drone1 10, Drone2 10, Drone3 11, Drone4 5 |
| Messages sent | 50 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 0 | 1 | 1138 |
| P02 | 1 | 0 | 0 | 0 | 1 | 1130 |
| P03 | 1 | 1 | 0 | 0 | 0 | 1165 |
| P04 | 2 | 1 | 0 | 0 | 1 | 1118 |
| P05 | 1 | 0 | 0 | 0 | 1 | 1111 |
| P06 | 1 | 0 | 0 | 0 | 1 | 1105 |
| P07 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P08 | 2 | 1 | 0 | 1 | 0 | 1064 |
| P09 | 1 | 1 | 0 | 0 | 0 | 1024 |
| P10 | 2 | 1 | 0 | 1 | 0 | 1083 |
| P11 | 1 | 1 | 0 | 0 | 0 | 1117 |
| P12 | 2 | 1 | 0 | 1 | 0 | 1062 |
| P13 | 2 | 1 | 0 | 1 | 0 | 1046 |
| P14 | 2 | 1 | 0 | 1 | 0 | 1084 |
| P15 | 2 | 1 | 0 | 1 | 0 | 1073 |
| P16 | 1 | 0 | 0 | 1 | 0 | 1122 |
| P17 | 2 | 0 | 1 | 1 | 0 | 1077 |
| P18 | 1 | 0 | 0 | 1 | 0 | 1055 |
| P19 | 2 | 0 | 1 | 1 | 0 | 1115 |
| P20 | 2 | 0 | 1 | 1 | 0 | 1026 |
| P21 | 1 | 0 | 1 | 0 | 0 | 1046 |
| P22 | 1 | 0 | 1 | 0 | 0 | 1042 |
| P23 | 1 | 0 | 1 | 0 | 0 | 1149 |
| P24 | 1 | 0 | 1 | 0 | 0 | 1147 |
| P25 | 1 | 0 | 1 | 0 | 0 | 1105 |
| P26 | 1 | 0 | 1 | 0 | 0 | 1139 |
| P27 | 1 | 0 | 1 | 0 | 0 | 1137 |
| P28 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P29 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P30 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P31 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P32 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P33 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P34 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P35 | 0 | 0 | 0 | 0 | 0 | 1200 |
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
| Drone1 | 1098 | 88.6 | 1 | 12 | 0 | 0 | 10 | 11 at 5 m/s |
| Drone2 | 769 | 90.5 | 1 | 18 | 0 | 0 | 17 | 11 at 5 m/s |
| Drone3 | 847 | 90.3 | 1 | 13 | 0 | 0 | 13 | 2 at 3 m/s, 10 at 5 m/s |
| Drone4 | 608 | 92.0 | 2 | 11 | 0 | 0 | 10 | 1 at 3 m/s, 5 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 8. Drones in the air are routed 10 m apart.

## What was said (50 messages)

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
| 90 | Drone4 | team | Drone4 found the red truck at P06, staying with it |
| 96 | Drone4 | team | Drone4 waiting for confirmation at P06 |
| 102 | Drone2 | team | Drone2 holding to avoid collision at P06 |
| 108 | Drone2 | team | Drone2 holding to avoid collision at P25, will try to confirm at P06 later |
| 114 | Drone2 | team | Drone2 holding to avoid collision at P06, will try to confirm later |
| 117 | Drone3 | team | Drone3 flying to P17 |
| 118 | Drone1 | team | Drone1 flying to P15 |
| 120 | Drone2 | team | Drone2 holding to avoid collision, will try to confirm at P06 later |
| 124 | Drone3 | team | Drone3 flying to P12 |
| 127 | Drone4 | team | Drone4 still waiting for confirmation at P06 |
| 128 | Drone1 | team | Drone1 flying to P08 |
| 131 | Drone2 | team | Drone2 holding to avoid collision, will try to confirm at P06 later |
| 137 | Drone1 | team | Drone1 flying to P09 |
| 139 | Drone3 | team | Drone3 flying to P18 |
| 142 | Drone2 | team | Drone2 flying to P21 |
| 146 | Drone3 | team | Drone3 flying to P13 |
| 154 | Drone3 | team | Drone3 flying to P20 |
| 155 | Drone2 | team | Drone2 flying to P22 |
| 157 | Drone4 | team | Drone4 returning home |
| 159 | Drone2 | team | Drone2 returning home |
| 175 | Drone3 | team | Drone3 returning home |
| 206 | Drone4 | team | Drone4 finished the mission |
| 214 | Drone3 | team | Drone3 finished the mission |
| 216 | Drone2 | team | Drone2 finished the mission |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 30 s in all, across 4 vehicles.

The model was asked 61 times: 547.4 s in all, median 7.08 s, longest 43.42 s; 252992 tokens, the largest single choice 8958. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

240 s of the mock's clock.

**Mission: MET** — the red truck found by Drone4 and confirmed by Drone1, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
