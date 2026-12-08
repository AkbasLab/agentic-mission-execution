# Navigation team — mock, 4 drones, policy `rule`

Run 2026-12-05T00:23:22, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` False, `book_flown_only` True, `show_blocked` False, `blocked_at` now, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P02** (59.0, -210.7) (search seed 9), seen within 20 m; what each drone knew of the others: **board**.

| | |
|---|---|
| Found | Drone1, at 46.5 s |
| Confirmed | Drone2, at 54.1 s |
| Spots searched | 24 of 42 |
| Spots searched more than once | 0 |
| Spots by each drone | Drone1 7, Drone2 7, Drone3 6, Drone4 4 |
| Messages sent | 0 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 1 | 1 | 0 | 0 | 0 | 1156 |
| P02 | 1 | 1 | 0 | 0 | 0 | 1151 |
| P03 | 1 | 1 | 0 | 0 | 0 | 1174 |
| P04 | 1 | 1 | 0 | 0 | 0 | 1166 |
| P05 | 1 | 1 | 0 | 0 | 0 | 1162 |
| P06 | 1 | 1 | 0 | 0 | 0 | 1160 |
| P07 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P08 | 1 | 1 | 0 | 0 | 0 | 1179 |
| P09 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P10 | 1 | 0 | 1 | 0 | 0 | 1176 |
| P11 | 1 | 0 | 1 | 0 | 0 | 1153 |
| P12 | 1 | 0 | 1 | 0 | 0 | 1157 |
| P13 | 1 | 0 | 1 | 0 | 0 | 1161 |
| P14 | 1 | 0 | 1 | 0 | 0 | 1165 |
| P15 | 1 | 0 | 1 | 0 | 0 | 1169 |
| P16 | 1 | 0 | 1 | 0 | 0 | 1174 |
| P17 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P18 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P19 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P20 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P21 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P22 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P23 | 1 | 0 | 0 | 1 | 0 | 1169 |
| P24 | 1 | 0 | 0 | 1 | 0 | 1168 |
| P25 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P26 | 1 | 0 | 0 | 0 | 1 | 1166 |
| P27 | 1 | 0 | 0 | 1 | 0 | 1164 |
| P28 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P29 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P30 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P31 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P32 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P33 | 1 | 0 | 0 | 0 | 1 | 1161 |
| P34 | 1 | 0 | 0 | 0 | 1 | 1148 |
| P35 | 1 | 0 | 0 | 1 | 0 | 1160 |
| P36 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P37 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P38 | 1 | 0 | 0 | 0 | 1 | 1157 |
| P39 | 1 | 0 | 0 | 1 | 0 | 1154 |
| P40 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P41 | 1 | 0 | 0 | 1 | 0 | 1150 |
| P42 | 0 | 0 | 0 | 0 | 0 | 1200 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 585 | 94.9 | 1 | 10 | 0 | 0 | 0 | 8 at 8 m/s |
| Drone2 | 638 | 94.8 | 1 | 10 | 0 | 0 | 0 | 9 at 8 m/s |
| Drone3 | 689 | 94.3 | 1 | 9 | 0 | 0 | 0 | 7 at 8 m/s |
| Drone4 | 681 | 94.6 | 1 | 6 | 0 | 0 | 0 | 5 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 3 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 310. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing: the rule navigator says nothing.

99 s of the mock's clock.

**Mission: MET** — the red truck found by Drone1 and confirmed by Drone2, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
