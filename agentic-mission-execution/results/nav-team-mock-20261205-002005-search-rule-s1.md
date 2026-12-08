# Navigation team — mock, 4 drones, policy `rule`

Run 2026-12-05T00:20:02, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` False, `book_flown_only` True, `show_blocked` False, `blocked_at` now, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P24** (180.1, -53.6) (search seed 1), seen within 20 m; what each drone knew of the others: **board**.

| | |
|---|---|
| Found | Drone3, at 29.7 s |
| Confirmed | Drone4, at 30.3 s |
| Spots searched | 8 of 42 |
| Spots searched more than once | 0 |
| Spots by each drone | Drone1 3, Drone2 3, Drone3 1, Drone4 1 |
| Messages sent | 0 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P02 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P03 | 1 | 1 | 0 | 0 | 0 | 1174 |
| P04 | 1 | 1 | 0 | 0 | 0 | 1166 |
| P05 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P06 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P07 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P08 | 1 | 1 | 0 | 0 | 0 | 1179 |
| P09 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P10 | 1 | 0 | 1 | 0 | 0 | 1176 |
| P11 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P12 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P13 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P14 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P15 | 1 | 0 | 1 | 0 | 0 | 1169 |
| P16 | 1 | 0 | 1 | 0 | 0 | 1174 |
| P17 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P18 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P19 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P20 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P21 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P22 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P23 | 1 | 0 | 0 | 1 | 0 | 1169 |
| P24 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P25 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P26 | 1 | 0 | 0 | 0 | 1 | 1166 |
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
| Drone1 | 416 | 96.5 | 1 | 5 | 0 | 0 | 0 | 4 at 8 m/s |
| Drone2 | 384 | 96.8 | 1 | 5 | 0 | 0 | 0 | 4 at 8 m/s |
| Drone3 | 422 | 96.6 | 1 | 3 | 0 | 0 | 0 | 2 at 8 m/s |
| Drone4 | 487 | 96.1 | 1 | 3 | 0 | 0 | 0 | 2 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 3 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 123. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing: the rule navigator says nothing.

67 s of the mock's clock.

**Mission: MET** — the red truck found by Drone3 and confirmed by Drone4, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
