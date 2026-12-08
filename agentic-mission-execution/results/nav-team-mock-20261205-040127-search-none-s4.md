# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T04:01:25, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P39** (270.9, -89.3) (search seed 4), seen within 20 m; what each drone knew of the others: **none**.

| | |
|---|---|
| Found | Drone2, at 456.8 s |
| Confirmed | Drone4, at 471.7 s |
| Spots searched | 39 of 42 |
| Spots searched more than once | 35 |
| Spots by each drone | Drone1 37, Drone2 29, Drone3 32, Drone4 29 |
| Messages sent | 0 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P02 | 1 | 1 | 0 | 0 | 0 | 834 |
| P03 | 2 | 1 | 0 | 0 | 1 | 1008 |
| P04 | 3 | 1 | 0 | 1 | 1 | 759 |
| P05 | 2 | 1 | 0 | 1 | 0 | 766 |
| P06 | 2 | 1 | 0 | 1 | 0 | 751 |
| P07 | 2 | 1 | 0 | 1 | 0 | 800 |
| P08 | 3 | 1 | 0 | 1 | 1 | 1055 |
| P09 | 4 | 1 | 1 | 1 | 1 | 792 |
| P10 | 4 | 1 | 1 | 1 | 1 | 1004 |
| P11 | 4 | 1 | 1 | 1 | 1 | 820 |
| P12 | 4 | 1 | 1 | 1 | 1 | 832 |
| P13 | 4 | 1 | 1 | 1 | 1 | 773 |
| P14 | 4 | 1 | 1 | 1 | 1 | 800 |
| P15 | 4 | 1 | 1 | 1 | 1 | 794 |
| P16 | 4 | 1 | 1 | 1 | 1 | 1024 |
| P17 | 4 | 1 | 1 | 1 | 1 | 946 |
| P18 | 4 | 1 | 1 | 1 | 1 | 883 |
| P19 | 4 | 1 | 1 | 1 | 1 | 899 |
| P20 | 6 | 1 | 1 | 2 | 2 | 896 |
| P21 | 4 | 1 | 1 | 1 | 1 | 890 |
| P22 | 4 | 1 | 1 | 1 | 1 | 865 |
| P23 | 4 | 1 | 1 | 1 | 1 | 840 |
| P24 | 4 | 1 | 1 | 1 | 1 | 779 |
| P25 | 4 | 1 | 1 | 1 | 1 | 762 |
| P26 | 4 | 1 | 1 | 1 | 1 | 746 |
| P27 | 4 | 1 | 1 | 1 | 1 | 743 |
| P28 | 4 | 1 | 1 | 1 | 1 | 776 |
| P29 | 4 | 1 | 1 | 1 | 1 | 771 |
| P30 | 4 | 1 | 1 | 1 | 1 | 763 |
| P31 | 4 | 1 | 1 | 1 | 1 | 759 |
| P32 | 4 | 2 | 1 | 1 | 0 | 703 |
| P33 | 2 | 0 | 1 | 1 | 0 | 708 |
| P34 | 4 | 1 | 1 | 1 | 1 | 751 |
| P35 | 2 | 0 | 1 | 0 | 1 | 716 |
| P36 | 2 | 1 | 1 | 0 | 0 | 711 |
| P37 | 4 | 1 | 1 | 1 | 1 | 738 |
| P38 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P39 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P40 | 1 | 1 | 0 | 0 | 0 | 918 |
| P41 | 1 | 1 | 0 | 0 | 0 | 906 |
| P42 | 1 | 1 | 0 | 0 | 0 | 887 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 2574 | 72.6 | 1 | 42 | 0 | 0 | 0 | 38 at 5 m/s |
| Drone2 | 2228 | 73.8 | 1 | 32 | 0 | 0 | 0 | 12 at 3 m/s, 18 at 5 m/s |
| Drone3 | 2404 | 74.0 | 1 | 35 | 0 | 0 | 0 | 2 at 3 m/s, 31 at 5 m/s |
| Drone4 | 2419 | 74.7 | 2 | 35 | 0 | 0 | 0 | 30 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.7 m (Drone1 and Drone2, at 9 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 21. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 82 s in all, across 4 vehicles.

The model was asked 164 times: 1139.0 s in all, median 6.17 s, longest 45.13 s; 619674 tokens, the largest single choice 8562. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

581 s of the mock's clock.

**Mission: MET** — the red truck found by Drone2 and confirmed by Drone4, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.7 m in the air, all landed on their pads.
