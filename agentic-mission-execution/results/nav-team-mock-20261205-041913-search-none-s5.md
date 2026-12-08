# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T04:19:10, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P14** (120.1, -119.2) (search seed 5), seen within 20 m; what each drone knew of the others: **none**.

| | |
|---|---|
| Found | Drone3, at 73.5 s |
| Confirmed | Drone1, at 259.1 s |
| Spots searched | 33 of 42 |
| Spots searched more than once | 18 |
| Spots by each drone | Drone1 12, Drone2 18, Drone3 4, Drone4 22 |
| Messages sent | 0 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P02 | 1 | 1 | 0 | 0 | 0 | 974 |
| P03 | 2 | 1 | 1 | 0 | 0 | 1036 |
| P04 | 3 | 1 | 1 | 0 | 1 | 1023 |
| P05 | 2 | 1 | 1 | 0 | 0 | 1016 |
| P06 | 2 | 1 | 1 | 0 | 0 | 1012 |
| P07 | 2 | 1 | 1 | 0 | 0 | 995 |
| P08 | 3 | 1 | 1 | 1 | 0 | 1045 |
| P09 | 2 | 1 | 1 | 0 | 0 | 966 |
| P10 | 3 | 0 | 1 | 1 | 1 | 1052 |
| P11 | 2 | 1 | 1 | 0 | 0 | 960 |
| P12 | 2 | 1 | 1 | 0 | 0 | 954 |
| P13 | 2 | 1 | 1 | 0 | 0 | 923 |
| P14 | 1 | 0 | 0 | 1 | 0 | 1123 |
| P15 | 3 | 0 | 1 | 1 | 1 | 1062 |
| P16 | 2 | 0 | 1 | 0 | 1 | 1090 |
| P17 | 3 | 1 | 1 | 0 | 1 | 936 |
| P18 | 1 | 0 | 0 | 0 | 1 | 1009 |
| P19 | 2 | 0 | 1 | 0 | 1 | 1081 |
| P20 | 2 | 0 | 1 | 0 | 1 | 1084 |
| P21 | 1 | 0 | 0 | 0 | 1 | 1016 |
| P22 | 1 | 0 | 0 | 0 | 1 | 1020 |
| P23 | 2 | 0 | 1 | 0 | 1 | 1074 |
| P24 | 2 | 0 | 1 | 0 | 1 | 1071 |
| P25 | 1 | 0 | 0 | 0 | 1 | 1044 |
| P26 | 1 | 0 | 0 | 0 | 1 | 1063 |
| P27 | 1 | 0 | 0 | 0 | 1 | 1061 |
| P28 | 1 | 0 | 0 | 0 | 1 | 996 |
| P29 | 1 | 0 | 0 | 0 | 1 | 992 |
| P30 | 1 | 0 | 0 | 0 | 1 | 984 |
| P31 | 1 | 0 | 0 | 0 | 1 | 980 |
| P32 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P33 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P34 | 1 | 0 | 0 | 0 | 1 | 971 |
| P35 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P36 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P37 | 1 | 0 | 0 | 0 | 1 | 959 |
| P38 | 1 | 0 | 0 | 0 | 1 | 940 |
| P39 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P40 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P41 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P42 | 0 | 0 | 0 | 0 | 0 | 1200 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1202 | 86.0 | 1 | 22 | 0 | 0 | 0 | 13 at 5 m/s |
| Drone2 | 1184 | 85.6 | 1 | 23 | 0 | 0 | 0 | 5 at 3 m/s, 13 at 5 m/s, 1 at 8 m/s |
| Drone3 | 469 | 89.1 | 1 | 12 | 0 | 0 | 0 | 1 at 3 m/s, 4 at 5 m/s |
| Drone4 | 1442 | 85.1 | 2 | 26 | 0 | 0 | 0 | 23 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.7 m (Drone1 and Drone2, at 9 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 21. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 52 s in all, across 4 vehicles.

The model was asked 103 times: 732.2 s in all, median 6.03 s, longest 45.39 s; 387457 tokens, the largest single choice 8571. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

326 s of the mock's clock.

**Mission: MET** — the red truck found by Drone3 and confirmed by Drone1, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.7 m in the air, all landed on their pads.
