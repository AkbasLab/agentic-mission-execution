# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T21:18:05, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P24** (180.1, -53.6) (search seed 1), seen within 20 m; what each drone knew of the others: **talk_points**.

| | |
|---|---|
| Found | Drone2, at 92.8 s |
| Confirmed | Drone1, at 121.1 s |
| Spots searched | 22 of 42 |
| Spots searched more than once | 6 |
| Spots by each drone | Drone1 8, Drone2 6, Drone3 7, Drone4 7 |
| Messages sent | 34 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 0 | 1 | 1138 |
| P02 | 1 | 0 | 0 | 0 | 1 | 1130 |
| P03 | 1 | 1 | 0 | 0 | 0 | 1165 |
| P04 | 2 | 1 | 0 | 0 | 1 | 1118 |
| P05 | 1 | 0 | 0 | 0 | 1 | 1111 |
| P06 | 1 | 0 | 0 | 0 | 1 | 1107 |
| P07 | 1 | 0 | 0 | 0 | 1 | 1089 |
| P08 | 2 | 0 | 0 | 1 | 1 | 1050 |
| P09 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P10 | 1 | 0 | 0 | 1 | 0 | 1140 |
| P11 | 1 | 1 | 0 | 0 | 0 | 1117 |
| P12 | 1 | 1 | 0 | 0 | 0 | 1124 |
| P13 | 1 | 1 | 0 | 0 | 0 | 1131 |
| P14 | 1 | 1 | 0 | 0 | 0 | 1138 |
| P15 | 2 | 1 | 0 | 1 | 0 | 1093 |
| P16 | 1 | 0 | 0 | 1 | 0 | 1122 |
| P17 | 1 | 0 | 0 | 1 | 0 | 1099 |
| P18 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P19 | 2 | 0 | 1 | 1 | 0 | 1115 |
| P20 | 2 | 0 | 1 | 1 | 0 | 1074 |
| P21 | 1 | 0 | 1 | 0 | 0 | 1130 |
| P22 | 1 | 0 | 1 | 0 | 0 | 1126 |
| P23 | 2 | 1 | 1 | 0 | 0 | 1075 |
| P24 | 1 | 0 | 1 | 0 | 0 | 1098 |
| P25 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P26 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P27 | 0 | 0 | 0 | 0 | 0 | 1200 |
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
| Drone1 | 764 | 92.0 | 1 | 10 | 0 | 0 | 9 | 9 at 5 m/s |
| Drone2 | 672 | 92.1 | 1 | 9 | 0 | 0 | 8 | 7 at 5 m/s |
| Drone3 | 626 | 92.6 | 1 | 10 | 0 | 0 | 8 | 1 at 3 m/s, 7 at 5 m/s |
| Drone4 | 794 | 92.0 | 2 | 11 | 0 | 0 | 9 | 8 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 3. Drones in the air are routed 10 m apart.

## What was said (34 messages)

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
| 100 | Drone2 | team | Drone2 found the red truck at P24, holding there for confirmation |
| 103 | Drone2 | team | Drone2 still holding at P24, waiting for confirmation |
| 108 | Drone1 | team | Drone1 flying to P23 to confirm the red truck |
| 112 | Drone4 | team | Drone4 flying to P08 |
| 113 | Drone3 | team | Drone3 flying to P20 |
| 126 | Drone1 | team | Drone1 returning home, search is over |
| 126 | Drone3 | team | Drone3 returning home |
| 133 | Drone2 | team | Drone2 returning home, search is over |
| 150 | Drone4 | team | Drone4 returning home, search is over |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 21 s in all, across 4 vehicles.

The model was asked 42 times: 435.8 s in all, median 7.20 s, longest 44.14 s; 171215 tokens, the largest single choice 9059. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

181 s of the mock's clock.

**Mission: MET** — the red truck found by Drone2 and confirmed by Drone1, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
