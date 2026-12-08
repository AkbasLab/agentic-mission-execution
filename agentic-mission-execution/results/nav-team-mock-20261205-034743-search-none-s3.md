# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T03:47:40, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P25** (209.4, -120.2) (search seed 3), seen within 20 m; what each drone knew of the others: **none**.

| | |
|---|---|
| Found | Drone3, at 224.4 s |
| Confirmed | Drone4, at 411.7 s |
| Spots searched | 39 of 42 |
| Spots searched more than once | 26 |
| Spots by each drone | Drone1 33, Drone2 26, Drone3 14, Drone4 23 |
| Messages sent | 0 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 1 | 0 | 1 | 0 | 0 | 796 |
| P02 | 2 | 1 | 1 | 0 | 0 | 788 |
| P03 | 3 | 1 | 1 | 0 | 1 | 814 |
| P04 | 3 | 1 | 1 | 0 | 1 | 843 |
| P05 | 2 | 1 | 1 | 0 | 0 | 883 |
| P06 | 2 | 1 | 1 | 0 | 0 | 887 |
| P07 | 2 | 1 | 1 | 0 | 0 | 864 |
| P08 | 4 | 1 | 1 | 1 | 1 | 824 |
| P09 | 3 | 1 | 1 | 0 | 1 | 821 |
| P10 | 4 | 1 | 1 | 1 | 1 | 1004 |
| P11 | 3 | 1 | 1 | 0 | 1 | 814 |
| P12 | 3 | 1 | 1 | 0 | 1 | 951 |
| P13 | 3 | 1 | 1 | 0 | 1 | 801 |
| P14 | 4 | 1 | 1 | 1 | 1 | 794 |
| P15 | 4 | 1 | 1 | 1 | 1 | 788 |
| P16 | 4 | 1 | 1 | 1 | 1 | 1024 |
| P17 | 4 | 1 | 1 | 1 | 1 | 946 |
| P18 | 4 | 1 | 1 | 1 | 1 | 900 |
| P19 | 4 | 1 | 1 | 1 | 1 | 908 |
| P20 | 6 | 1 | 1 | 2 | 2 | 905 |
| P21 | 4 | 1 | 1 | 1 | 1 | 875 |
| P22 | 4 | 1 | 1 | 1 | 1 | 870 |
| P23 | 4 | 1 | 1 | 1 | 1 | 845 |
| P24 | 3 | 0 | 1 | 1 | 1 | 842 |
| P25 | 1 | 0 | 0 | 1 | 0 | 972 |
| P26 | 2 | 0 | 1 | 0 | 1 | 817 |
| P27 | 2 | 0 | 1 | 0 | 1 | 814 |
| P28 | 1 | 1 | 0 | 0 | 0 | 962 |
| P29 | 2 | 1 | 0 | 0 | 1 | 780 |
| P30 | 1 | 1 | 0 | 0 | 0 | 950 |
| P31 | 1 | 1 | 0 | 0 | 0 | 946 |
| P32 | 1 | 1 | 0 | 0 | 0 | 874 |
| P33 | 1 | 0 | 0 | 0 | 1 | 807 |
| P34 | 1 | 1 | 0 | 0 | 0 | 937 |
| P35 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P36 | 1 | 1 | 0 | 0 | 0 | 880 |
| P37 | 1 | 1 | 0 | 0 | 0 | 925 |
| P38 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P39 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P40 | 1 | 1 | 0 | 0 | 0 | 918 |
| P41 | 1 | 1 | 0 | 0 | 0 | 906 |
| P42 | 1 | 1 | 0 | 0 | 0 | 887 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1972 | 78.8 | 1 | 38 | 0 | 0 | 0 | 34 at 5 m/s |
| Drone2 | 1807 | 78.9 | 1 | 28 | 0 | 0 | 0 | 11 at 3 m/s, 16 at 5 m/s |
| Drone3 | 1220 | 80.2 | 1 | 24 | 0 | 0 | 0 | 1 at 3 m/s, 14 at 5 m/s |
| Drone4 | 2096 | 77.7 | 2 | 31 | 0 | 0 | 0 | 24 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.7 m (Drone1 and Drone2, at 9 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 19. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 70 s in all, across 4 vehicles.

The model was asked 139 times: 984.5 s in all, median 6.12 s, longest 43.80 s; 522393 tokens, the largest single choice 8562. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

499 s of the mock's clock.

**Mission: MET** — the red truck found by Drone3 and confirmed by Drone4, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.7 m in the air, all landed on their pads.
