# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T03:09:51, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P26** (209.5, -42.8) (search seed 0), seen within 20 m; what each drone knew of the others: **none**.

| | |
|---|---|
| Found | Drone2, at 88.3 s |
| Confirmed | Drone3, at 209.4 s |
| Spots searched | 24 of 42 |
| Spots searched more than once | 15 |
| Spots by each drone | Drone1 12, Drone2 6, Drone3 14, Drone4 14 |
| Messages sent | 0 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P02 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P03 | 1 | 1 | 0 | 0 | 0 | 1165 |
| P04 | 2 | 1 | 0 | 0 | 1 | 1123 |
| P05 | 1 | 1 | 0 | 0 | 0 | 1138 |
| P06 | 1 | 1 | 0 | 0 | 0 | 1134 |
| P07 | 1 | 1 | 0 | 0 | 0 | 1103 |
| P08 | 3 | 1 | 0 | 1 | 1 | 1055 |
| P09 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P10 | 3 | 1 | 0 | 1 | 1 | 1046 |
| P11 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P12 | 1 | 0 | 0 | 0 | 1 | 1074 |
| P13 | 1 | 0 | 0 | 0 | 1 | 1081 |
| P14 | 3 | 1 | 0 | 1 | 1 | 1030 |
| P15 | 3 | 1 | 0 | 1 | 1 | 1024 |
| P16 | 3 | 1 | 0 | 1 | 1 | 1016 |
| P17 | 3 | 1 | 0 | 1 | 1 | 1001 |
| P18 | 2 | 0 | 0 | 1 | 1 | 1022 |
| P19 | 3 | 1 | 1 | 1 | 0 | 985 |
| P20 | 3 | 0 | 1 | 2 | 0 | 1053 |
| P21 | 2 | 0 | 0 | 1 | 1 | 1015 |
| P22 | 2 | 0 | 0 | 1 | 1 | 1009 |
| P23 | 2 | 0 | 1 | 1 | 0 | 998 |
| P24 | 2 | 0 | 1 | 1 | 0 | 995 |
| P25 | 1 | 0 | 0 | 0 | 1 | 995 |
| P26 | 2 | 0 | 2 | 0 | 0 | 1005 |
| P27 | 2 | 0 | 1 | 1 | 0 | 988 |
| P28 | 1 | 0 | 0 | 0 | 1 | 984 |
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
| Drone1 | 1062 | 88.3 | 1 | 17 | 0 | 0 | 0 | 13 at 5 m/s |
| Drone2 | 512 | 89.8 | 1 | 13 | 0 | 0 | 0 | 7 at 3 m/s, 1 at 5 m/s |
| Drone3 | 1136 | 87.7 | 1 | 16 | 0 | 0 | 0 | 1 at 3 m/s, 14 at 5 m/s |
| Drone4 | 1269 | 87.0 | 2 | 18 | 0 | 0 | 0 | 15 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.7 m (Drone1 and Drone2, at 9 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 10. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 36 s in all, across 4 vehicles.

The model was asked 73 times: 571.6 s in all, median 6.03 s, longest 44.94 s; 270163 tokens, the largest single choice 8562. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

282 s of the mock's clock.

**Mission: MET** — the red truck found by Drone2 and confirmed by Drone3, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.7 m in the air, all landed on their pads.
