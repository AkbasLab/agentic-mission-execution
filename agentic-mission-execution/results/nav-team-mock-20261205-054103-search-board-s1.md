# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T05:41:01, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P24** (180.1, -53.6) (search seed 1), seen within 20 m; what each drone knew of the others: **board**.

| | |
|---|---|
| Found | Drone2, at 47.3 s |
| Confirmed | Drone3, at 87.5 s |
| Spots searched | 13 of 42 |
| Spots searched more than once | 0 |
| Spots by each drone | Drone1 4, Drone2 4, Drone3 3, Drone4 2 |
| Messages sent | 20 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P02 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P03 | 1 | 1 | 0 | 0 | 0 | 1165 |
| P04 | 1 | 1 | 0 | 0 | 0 | 1153 |
| P05 | 1 | 1 | 0 | 0 | 0 | 1146 |
| P06 | 1 | 1 | 0 | 0 | 0 | 1111 |
| P07 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P08 | 1 | 0 | 0 | 1 | 0 | 1147 |
| P09 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P10 | 1 | 0 | 0 | 1 | 0 | 1135 |
| P11 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P12 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P13 | 1 | 0 | 0 | 0 | 1 | 1111 |
| P14 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P15 | 1 | 0 | 0 | 0 | 1 | 1125 |
| P16 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P17 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P18 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P19 | 1 | 0 | 1 | 0 | 0 | 1159 |
| P20 | 1 | 0 | 1 | 0 | 0 | 1157 |
| P21 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P22 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P23 | 1 | 0 | 1 | 0 | 0 | 1149 |
| P24 | 1 | 0 | 1 | 0 | 0 | 1145 |
| P25 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P26 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P27 | 1 | 0 | 0 | 1 | 0 | 1097 |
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
| Drone1 | 442 | 94.3 | 1 | 7 | 0 | 0 | 6 | 5 at 5 m/s |
| Drone2 | 436 | 93.5 | 1 | 8 | 0 | 0 | 8 | 1 at 3 m/s, 4 at 5 m/s |
| Drone3 | 554 | 93.2 | 1 | 5 | 0 | 0 | 4 | 3 at 3 m/s, 1 at 5 m/s |
| Drone4 | 502 | 94.1 | 1 | 4 | 0 | 0 | 2 | 1 at 3 m/s, 2 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 3. Drones in the air are routed 10 m apart.

## What was said (20 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone3 | team | Drone3 heading to P08 |
| 8 | Drone2 | team | Drone2 heading to P19 |
| 11 | Drone1 | team | Drone1 heading to P03 |
| 35 | Drone1 | team | Drone1 heading to P04 |
| 41 | Drone2 | team | Drone2 heading to P20 |
| 44 | Drone2 | team | Drone2 heading to P23 |
| 48 | Drone1 | team | Drone1 heading to P05 |
| 51 | Drone2 | team | Drone2 found the red truck at P24, coming to confirm |
| 53 | Drone3 | team | Drone3 heading to P10 |
| 55 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 56 | Drone2 | team | Drone2 waiting at P24 for confirmation |
| 66 | Drone3 | team | Drone3 heading to P27 to confirm |
| 86 | Drone1 | team | Drone1 heading to P06 |
| 86 | Drone2 | team | Drone2 still waiting at P24 for confirmation |
| 89 | Drone4 | team | Drone4 heading home |
| 90 | Drone1 | team | Drone1 heading home |
| 103 | Drone3 | team | Drone3 heading home |
| 117 | Drone2 | team | Drone2 heading home |
| 137 | Drone4 | team | Drone4 finished mission |
| 162 | Drone2 | team | Drone2 finished mission |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 14 s in all, across 4 vehicles.

The model was asked 27 times: 306.9 s in all, median 6.42 s, longest 42.92 s; 109160 tokens, the largest single choice 9095. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

162 s of the mock's clock.

**Mission: MET** — the red truck found by Drone2 and confirmed by Drone3, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
