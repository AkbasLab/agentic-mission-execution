# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T03:03:11, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P02** (59.0, -210.7) (search seed 9), seen within 20 m; what each drone knew of the others: **talk**.

| | |
|---|---|
| Found | Drone4, at 65.7 s |
| Confirmed | Drone1, at 154.6 s |
| Spots searched | 23 of 42 |
| Spots searched more than once | 6 |
| Spots by each drone | Drone1 9, Drone2 10, Drone3 9, Drone4 2 |
| Messages sent | 50 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 2 | 1 | 0 | 0 | 1 | 1066 |
| P02 | 1 | 0 | 0 | 0 | 1 | 1130 |
| P03 | 1 | 1 | 0 | 0 | 0 | 1165 |
| P04 | 1 | 1 | 0 | 0 | 0 | 1153 |
| P05 | 1 | 1 | 0 | 0 | 0 | 1058 |
| P06 | 1 | 1 | 0 | 0 | 0 | 1054 |
| P07 | 1 | 1 | 0 | 0 | 0 | 1037 |
| P08 | 1 | 0 | 0 | 1 | 0 | 1147 |
| P09 | 1 | 0 | 0 | 1 | 0 | 1032 |
| P10 | 2 | 0 | 1 | 1 | 0 | 1042 |
| P11 | 1 | 0 | 0 | 1 | 0 | 1073 |
| P12 | 2 | 1 | 0 | 1 | 0 | 1059 |
| P13 | 2 | 1 | 0 | 1 | 0 | 1052 |
| P14 | 3 | 1 | 1 | 1 | 0 | 1058 |
| P15 | 2 | 0 | 1 | 1 | 0 | 1065 |
| P16 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P17 | 1 | 0 | 1 | 0 | 0 | 1118 |
| P18 | 1 | 0 | 0 | 1 | 0 | 1116 |
| P19 | 1 | 0 | 1 | 0 | 0 | 1159 |
| P20 | 1 | 0 | 1 | 0 | 0 | 1157 |
| P21 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P22 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P23 | 1 | 0 | 1 | 0 | 0 | 1149 |
| P24 | 1 | 0 | 1 | 0 | 0 | 1147 |
| P25 | 0 | 0 | 0 | 0 | 0 | 1200 |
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
| Drone1 | 801 | 90.2 | 1 | 15 | 0 | 0 | 15 | 10 at 5 m/s |
| Drone2 | 648 | 91.8 | 1 | 16 | 0 | 0 | 16 | 11 at 5 m/s |
| Drone3 | 844 | 89.8 | 1 | 14 | 0 | 0 | 11 | 2 at 3 m/s, 6 at 5 m/s, 2 at 8 m/s |
| Drone4 | 533 | 92.0 | 2 | 9 | 0 | 0 | 8 | 3 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 17. Drones in the air are routed 10 m apart.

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
| 70 | Drone4 | team | Drone4 has found the red truck at P02 and is holding position |
| 78 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 83 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 89 | Drone1 | team | Drone1 holding to avoid collision with Drone4, will try to confirm the red truck sighting later |
| 94 | Drone2 | team | Drone2 holding to avoid collision with Drone4, will try to confirm the red truck sighting later |
| 96 | Drone3 | team | Drone3 holding to avoid collision with Drone4, will try to confirm the red truck sighting later |
| 100 | Drone1 | team | Drone1 holding to avoid collision with Drone4, will try to confirm the red truck sighting later |
| 101 | Drone4 | team | Drone4 still holding at P02, waiting for confirmation of the red truck sighting |
| 105 | Drone2 | team | Drone2 holding to avoid collision with Drone4, will try to confirm the red truck sighting later |
| 107 | Drone3 | team | Drone3 holding to avoid collision with Drone4, will try to confirm the red truck sighting later |
| 111 | Drone1 | team | Drone1 holding to avoid collision with Drone4, will try to confirm the red truck sighting later |
| 116 | Drone2 | team | Drone2 holding to avoid collision with Drone4, will try to confirm the red truck sighting later |
| 117 | Drone3 | team | Drone3 flying to P11 |
| 121 | Drone1 | team | Drone1 flying to P01 |
| 127 | Drone2 | team | Drone2 flying to P15 |
| 128 | Drone3 | team | Drone3 flying to P12 |
| 131 | Drone4 | team | Drone4 still holding at P02, waiting for confirmation of the red truck sighting |
| 134 | Drone1 | team | Drone1 flying to P05 |
| 136 | Drone2 | team | Drone2 flying to P14 |
| 142 | Drone3 | team | Drone3 flying to P13 |
| 142 | Drone2 | team | Drone2 flying to P10 |
| 143 | Drone1 | team | Drone1 flying to P06 |
| 147 | Drone1 | team | Drone1 flying to P07 |
| 149 | Drone3 | team | Drone3 flying to P09 |
| 158 | Drone2 | team | Drone2 returning home |
| 162 | Drone4 | team | Drone4 returning home after successful search |
| 164 | Drone1 | team | Drone1 returning home after successful search |
| 168 | Drone3 | team | Drone3 returning home after successful search |
| 190 | Drone2 | team | Drone2 finished the mission |
| 217 | Drone4 | team | Drone4 finished the mission |
| 224 | Drone1 | team | Drone1 finished the mission |
| 233 | Drone3 | team | Drone3 finished the mission |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 34 s in all, across 4 vehicles.

The model was asked 68 times: 585.1 s in all, median 6.96 s, longest 42.25 s; 287380 tokens, the largest single choice 9528. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

233 s of the mock's clock.

**Mission: MET** — the red truck found by Drone4 and confirmed by Drone1, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
