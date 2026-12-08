# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T00:44:46, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P26** (209.5, -42.8) (search seed 0), seen within 20 m; what each drone knew of the others: **talk**.

| | |
|---|---|
| Found | Drone2, at 57.3 s |
| Confirmed | Drone3, at 180.9 s |
| Spots searched | 29 of 42 |
| Spots searched more than once | 15 |
| Spots by each drone | Drone1 9, Drone2 14, Drone3 14, Drone4 7 |
| Messages sent | 62 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 0 | 1 | 1138 |
| P02 | 1 | 0 | 0 | 0 | 1 | 1086 |
| P03 | 2 | 1 | 0 | 0 | 1 | 1044 |
| P04 | 2 | 1 | 0 | 0 | 1 | 1074 |
| P05 | 1 | 0 | 0 | 0 | 1 | 1067 |
| P06 | 1 | 0 | 0 | 0 | 1 | 1063 |
| P07 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P08 | 1 | 0 | 0 | 1 | 0 | 1147 |
| P09 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P10 | 1 | 0 | 0 | 1 | 0 | 1140 |
| P11 | 2 | 1 | 0 | 0 | 1 | 1016 |
| P12 | 1 | 1 | 0 | 0 | 0 | 1056 |
| P13 | 1 | 1 | 0 | 0 | 0 | 1100 |
| P14 | 1 | 1 | 0 | 0 | 0 | 1138 |
| P15 | 2 | 1 | 0 | 1 | 0 | 1087 |
| P16 | 2 | 1 | 0 | 1 | 0 | 1031 |
| P17 | 2 | 1 | 0 | 1 | 0 | 1016 |
| P18 | 2 | 0 | 1 | 1 | 0 | 1018 |
| P19 | 2 | 0 | 1 | 1 | 0 | 1095 |
| P20 | 2 | 0 | 1 | 1 | 0 | 1092 |
| P21 | 2 | 0 | 1 | 1 | 0 | 1029 |
| P22 | 2 | 0 | 1 | 1 | 0 | 1025 |
| P23 | 2 | 0 | 1 | 1 | 0 | 1085 |
| P24 | 2 | 0 | 1 | 1 | 0 | 1082 |
| P25 | 2 | 0 | 1 | 1 | 0 | 1032 |
| P26 | 2 | 0 | 1 | 1 | 0 | 1016 |
| P27 | 1 | 0 | 1 | 0 | 0 | 1076 |
| P28 | 1 | 0 | 1 | 0 | 0 | 1036 |
| P29 | 1 | 0 | 1 | 0 | 0 | 1053 |
| P30 | 1 | 0 | 1 | 0 | 0 | 1043 |
| P31 | 1 | 0 | 1 | 0 | 0 | 1046 |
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
| Drone1 | 908 | 88.9 | 1 | 16 | 0 | 0 | 14 | 9 at 5 m/s, 1 at 8 m/s |
| Drone2 | 784 | 89.8 | 1 | 18 | 0 | 0 | 17 | 15 at 5 m/s |
| Drone3 | 900 | 89.1 | 1 | 19 | 0 | 0 | 17 | 1 at 3 m/s, 13 at 5 m/s, 1 at 8 m/s |
| Drone4 | 882 | 89.8 | 2 | 15 | 0 | 0 | 14 | 8 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 19. Drones in the air are routed 10 m apart.

## What was said (62 messages)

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
| 61 | Drone2 | team | Drone2 found the red truck at P26, holding position |
| 63 | Drone4 | team | Drone4 holding to avoid collision with Drone1, will try to fly to P26 later |
| 64 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P26 |
| 71 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P26, will try to confirm the red truck sighting later |
| 74 | Drone4 | team | Drone4 holding to avoid collision with Drone1, will try to fly to P26 later |
| 75 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P26, will try to confirm the red truck sighting later |
| 82 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P26, will try to confirm the red truck sighting later |
| 85 | Drone4 | team | Drone4 holding to avoid collision with Drone1, will try to fly to P26 later to confirm the red truck sighting |
| 86 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P26, will try to confirm the red truck sighting later |
| 92 | Drone2 | team | Drone2 still holding at P26, waiting for confirmation of the red truck sighting |
| 96 | Drone4 | team | Drone4 holding to avoid collision with Drone1, will try to fly to P26 later to confirm the red truck sighting |
| 98 | Drone3 | team | Drone3 flying to P19 |
| 101 | Drone1 | team | Drone1 flying to P15 |
| 106 | Drone3 | team | Drone3 flying to P20 |
| 107 | Drone4 | team | Drone4 flying to P02 |
| 109 | Drone3 | team | Drone3 flying to P23 |
| 114 | Drone1 | team | Drone1 flying to P11 |
| 114 | Drone4 | team | Drone4 flying to P04 |
| 116 | Drone3 | team | Drone3 flying to P24 |
| 119 | Drone3 | team | Drone3 flying to P17 |
| 122 | Drone2 | team | Drone2 still holding at P26, waiting for confirmation of the red truck sighting |
| 125 | Drone2 | team | Drone2 flying to P25 to continue search |
| 127 | Drone4 | team | Drone4 flying to P05 |
| 134 | Drone4 | team | Drone4 flying to P06 |
| 134 | Drone3 | team | Drone3 flying to P18 |
| 138 | Drone1 | team | Drone1 flying to P12 |
| 138 | Drone4 | team | Drone4 flying to P03 |
| 141 | Drone2 | team | Drone2 flying to P29 to continue search |
| 145 | Drone1 | team | Drone1 flying to P16 |
| 146 | Drone3 | team | Drone3 flying to P21 |
| 148 | Drone2 | team | Drone2 flying to P31 to continue search |
| 152 | Drone3 | team | Drone3 flying to P22 |
| 154 | Drone2 | team | Drone2 flying to P30 to continue search |
| 156 | Drone3 | team | Drone3 flying to P25 |
| 156 | Drone4 | team | Drone4 flying to P11 |
| 158 | Drone2 | team | Drone2 flying to P28 to continue search |
| 165 | Drone2 | team | Drone2 flying to P21 to continue search |
| 168 | Drone3 | team | Drone3 flying to P26 |
| 170 | Drone1 | team | Drone1 flying to P17 |
| 172 | Drone2 | team | Drone2 flying to P22 to continue search |
| 175 | Drone2 | team | Drone2 flying to P18 to continue search |
| 183 | Drone2 | team | Drone2 returning home, search is over |
| 184 | Drone4 | team | Drone4 returning home, search is over |
| 185 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 196 | Drone3 | team | Drone3 returning home, search is over |
| 196 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 207 | Drone1 | team | Drone1 returning home, search is over |
| 243 | Drone4 | team | Drone4 has landed and finished the mission. |
| 246 | Drone3 | team | Drone3 has landed and finished the mission. |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 42 s in all, across 4 vehicles.

The model was asked 84 times: 711.4 s in all, median 7.10 s, longest 42.73 s; 353443 tokens, the largest single choice 9000. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

254 s of the mock's clock.

**Mission: MET** — the red truck found by Drone2 and confirmed by Drone3, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
