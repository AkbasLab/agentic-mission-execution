# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T04:36:44, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P05** (89.5, -155.9) (search seed 6), seen within 20 m; what each drone knew of the others: **none**.

| | |
|---|---|
| Found | Drone1, at 58.1 s |
| Confirmed | Drone2, at 210.3 s |
| Spots searched | 30 of 42 |
| Spots searched more than once | 20 |
| Spots by each drone | Drone1 5, Drone2 12, Drone3 16, Drone4 18 |
| Messages sent | 0 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 1 | 0 | 1 | 0 | 0 | 1012 |
| P02 | 1 | 0 | 1 | 0 | 0 | 1000 |
| P03 | 2 | 1 | 1 | 0 | 0 | 1045 |
| P04 | 2 | 0 | 1 | 0 | 1 | 1024 |
| P05 | 4 | 3 | 1 | 0 | 0 | 961 |
| P06 | 2 | 1 | 1 | 0 | 0 | 989 |
| P07 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P08 | 2 | 0 | 0 | 1 | 1 | 1103 |
| P09 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P10 | 2 | 0 | 0 | 1 | 1 | 1110 |
| P11 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P12 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P13 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P14 | 3 | 1 | 0 | 1 | 1 | 1092 |
| P15 | 2 | 0 | 1 | 1 | 0 | 1068 |
| P16 | 3 | 1 | 0 | 1 | 1 | 1062 |
| P17 | 2 | 0 | 0 | 1 | 1 | 1085 |
| P18 | 1 | 0 | 0 | 1 | 0 | 1083 |
| P19 | 2 | 0 | 1 | 0 | 1 | 1054 |
| P20 | 2 | 0 | 1 | 0 | 1 | 1072 |
| P21 | 2 | 0 | 0 | 1 | 1 | 988 |
| P22 | 1 | 0 | 0 | 1 | 0 | 1062 |
| P23 | 2 | 0 | 1 | 0 | 1 | 1048 |
| P24 | 2 | 0 | 1 | 0 | 1 | 1045 |
| P25 | 2 | 0 | 0 | 1 | 1 | 1007 |
| P26 | 2 | 0 | 1 | 0 | 1 | 1037 |
| P27 | 2 | 0 | 1 | 0 | 1 | 1035 |
| P28 | 2 | 0 | 0 | 1 | 1 | 996 |
| P29 | 2 | 0 | 0 | 1 | 1 | 1000 |
| P30 | 1 | 0 | 0 | 1 | 0 | 1014 |
| P31 | 1 | 0 | 0 | 1 | 0 | 1010 |
| P32 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P33 | 1 | 0 | 0 | 0 | 1 | 1027 |
| P34 | 1 | 0 | 0 | 1 | 0 | 1002 |
| P35 | 1 | 0 | 0 | 0 | 1 | 1025 |
| P36 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P37 | 1 | 0 | 0 | 1 | 0 | 990 |
| P38 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P39 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P40 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P41 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P42 | 0 | 0 | 0 | 0 | 0 | 1200 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 654 | 89.9 | 1 | 20 | 0 | 0 | 0 | 8 at 5 m/s |
| Drone2 | 832 | 87.6 | 1 | 19 | 0 | 0 | 0 | 12 at 3 m/s, 2 at 5 m/s |
| Drone3 | 1114 | 87.2 | 1 | 20 | 0 | 0 | 0 | 1 at 3 m/s, 16 at 5 m/s |
| Drone4 | 1228 | 87.5 | 2 | 22 | 0 | 0 | 0 | 18 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.7 m (Drone1 and Drone2, at 9 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 16. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 48 s in all, across 4 vehicles.

The model was asked 96 times: 696.6 s in all, median 6.00 s, longest 46.21 s; 352070 tokens, the largest single choice 8562. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

306 s of the mock's clock.

**Mission: MET** — the red truck found by Drone1 and confirmed by Drone2, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.7 m in the air, all landed on their pads.
