# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T03:32:03, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P42** (271.6, -210.1) (search seed 2), seen within 20 m; what each drone knew of the others: **none**.

| | |
|---|---|
| Found | Drone1, at 309.6 s |
| Confirmed | Drone3, at 326.4 s |
| Spots searched | 35 of 42 |
| Spots searched more than once | 28 |
| Spots by each drone | Drone1 25, Drone2 19, Drone3 23, Drone4 17 |
| Messages sent | 0 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P02 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P03 | 2 | 1 | 0 | 0 | 1 | 1008 |
| P04 | 2 | 1 | 0 | 0 | 1 | 1123 |
| P05 | 1 | 1 | 0 | 0 | 0 | 1138 |
| P06 | 1 | 1 | 0 | 0 | 0 | 1134 |
| P07 | 1 | 1 | 0 | 0 | 0 | 1103 |
| P08 | 3 | 1 | 0 | 1 | 1 | 1055 |
| P09 | 2 | 0 | 1 | 0 | 1 | 938 |
| P10 | 4 | 1 | 1 | 1 | 1 | 1004 |
| P11 | 2 | 0 | 1 | 0 | 1 | 958 |
| P12 | 3 | 1 | 1 | 0 | 1 | 951 |
| P13 | 2 | 0 | 1 | 0 | 1 | 982 |
| P14 | 3 | 0 | 1 | 1 | 1 | 1020 |
| P15 | 3 | 0 | 1 | 1 | 1 | 1032 |
| P16 | 4 | 1 | 1 | 1 | 1 | 1024 |
| P17 | 4 | 1 | 1 | 1 | 1 | 946 |
| P18 | 4 | 1 | 1 | 1 | 1 | 883 |
| P19 | 4 | 1 | 1 | 1 | 1 | 899 |
| P20 | 6 | 1 | 1 | 2 | 2 | 896 |
| P21 | 4 | 1 | 1 | 1 | 1 | 890 |
| P22 | 4 | 1 | 1 | 1 | 1 | 865 |
| P23 | 3 | 1 | 1 | 1 | 0 | 992 |
| P24 | 2 | 0 | 1 | 1 | 0 | 989 |
| P25 | 2 | 0 | 1 | 1 | 0 | 865 |
| P26 | 2 | 0 | 1 | 1 | 0 | 956 |
| P27 | 2 | 0 | 1 | 1 | 0 | 953 |
| P28 | 2 | 1 | 0 | 1 | 0 | 924 |
| P29 | 2 | 1 | 0 | 1 | 0 | 919 |
| P30 | 2 | 1 | 0 | 1 | 0 | 911 |
| P31 | 2 | 1 | 0 | 1 | 0 | 907 |
| P32 | 1 | 0 | 0 | 1 | 0 | 865 |
| P33 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P34 | 2 | 1 | 0 | 1 | 0 | 898 |
| P35 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P36 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P37 | 2 | 1 | 0 | 1 | 0 | 886 |
| P38 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P39 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P40 | 1 | 1 | 0 | 0 | 0 | 918 |
| P41 | 1 | 1 | 0 | 0 | 0 | 906 |
| P42 | 1 | 1 | 0 | 0 | 0 | 887 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1702 | 80.7 | 1 | 31 | 0 | 0 | 0 | 26 at 5 m/s |
| Drone2 | 1382 | 82.8 | 1 | 21 | 0 | 0 | 0 | 12 at 3 m/s, 8 at 5 m/s |
| Drone3 | 1828 | 80.4 | 1 | 26 | 0 | 0 | 0 | 1 at 3 m/s, 23 at 5 m/s |
| Drone4 | 1732 | 81.8 | 2 | 23 | 0 | 0 | 0 | 18 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.7 m (Drone1 and Drone2, at 9 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 17. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 58 s in all, across 4 vehicles.

The model was asked 117 times: 847.6 s in all, median 6.09 s, longest 45.17 s; 439337 tokens, the largest single choice 8562. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

422 s of the mock's clock.

**Mission: MET** — the red truck found by Drone1 and confirmed by Drone3, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.7 m in the air, all landed on their pads.
