# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T03:24:43, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P24** (180.1, -53.6) (search seed 1), seen within 20 m; what each drone knew of the others: **none**.

| | |
|---|---|
| Found | Drone2, at 72.3 s |
| Confirmed | Drone3, at 195.9 s |
| Spots searched | 33 of 42 |
| Spots searched more than once | 12 |
| Spots by each drone | Drone1 11, Drone2 15, Drone3 12, Drone4 11 |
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
| P09 | 1 | 0 | 0 | 0 | 1 | 1048 |
| P10 | 3 | 1 | 0 | 1 | 1 | 1046 |
| P11 | 2 | 1 | 0 | 0 | 1 | 997 |
| P12 | 1 | 0 | 0 | 0 | 1 | 1075 |
| P13 | 2 | 1 | 0 | 0 | 1 | 1010 |
| P14 | 2 | 0 | 0 | 1 | 1 | 1088 |
| P15 | 2 | 0 | 0 | 1 | 1 | 1017 |
| P16 | 3 | 1 | 0 | 1 | 1 | 1009 |
| P17 | 3 | 1 | 0 | 1 | 1 | 995 |
| P18 | 1 | 0 | 0 | 1 | 0 | 1083 |
| P19 | 2 | 0 | 1 | 1 | 0 | 1056 |
| P20 | 3 | 0 | 1 | 2 | 0 | 1053 |
| P21 | 1 | 0 | 0 | 1 | 0 | 1027 |
| P22 | 1 | 0 | 0 | 1 | 0 | 1023 |
| P23 | 2 | 0 | 1 | 1 | 0 | 998 |
| P24 | 1 | 0 | 1 | 0 | 0 | 1117 |
| P25 | 1 | 0 | 1 | 0 | 0 | 1091 |
| P26 | 1 | 0 | 1 | 0 | 0 | 1110 |
| P27 | 1 | 0 | 1 | 0 | 0 | 1107 |
| P28 | 1 | 0 | 1 | 0 | 0 | 1043 |
| P29 | 1 | 0 | 1 | 0 | 0 | 1084 |
| P30 | 1 | 0 | 1 | 0 | 0 | 1037 |
| P31 | 1 | 0 | 1 | 0 | 0 | 1078 |
| P32 | 1 | 0 | 1 | 0 | 0 | 1022 |
| P33 | 1 | 0 | 1 | 0 | 0 | 981 |
| P34 | 1 | 0 | 1 | 0 | 0 | 1070 |
| P35 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P36 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P37 | 1 | 0 | 1 | 0 | 0 | 1057 |
| P38 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P39 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P40 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P41 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P42 | 0 | 0 | 0 | 0 | 0 | 1200 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1064 | 88.1 | 1 | 17 | 0 | 0 | 0 | 12 at 5 m/s |
| Drone2 | 1132 | 87.3 | 1 | 17 | 0 | 0 | 0 | 4 at 3 m/s, 12 at 5 m/s |
| Drone3 | 1068 | 88.4 | 1 | 14 | 0 | 0 | 0 | 1 at 3 m/s, 12 at 5 m/s |
| Drone4 | 1141 | 88.4 | 2 | 15 | 0 | 0 | 0 | 12 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.7 m (Drone1 and Drone2, at 9 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 12. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 37 s in all, across 4 vehicles.

The model was asked 74 times: 592.5 s in all, median 6.00 s, longest 44.00 s; 272947 tokens, the largest single choice 8562. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

275 s of the mock's clock.

**Mission: MET** — the red truck found by Drone2 and confirmed by Drone3, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.7 m in the air, all landed on their pads.
