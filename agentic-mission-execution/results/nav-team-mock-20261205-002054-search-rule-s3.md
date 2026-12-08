# Navigation team — mock, 4 drones, policy `rule`

Run 2026-12-05T00:20:51, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` False, `book_flown_only` True, `show_blocked` False, `blocked_at` now, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P25** (209.4, -120.2) (search seed 3), seen within 20 m; what each drone knew of the others: **board**.

| | |
|---|---|
| Found | Drone4, at 67.8 s |
| Confirmed | Drone2, at 80.1 s |
| Spots searched | 40 of 42 |
| Spots searched more than once | 0 |
| Spots by each drone | Drone1 9, Drone2 11, Drone3 11, Drone4 9 |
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
| P07 | 1 | 1 | 0 | 0 | 0 | 1146 |
| P08 | 1 | 1 | 0 | 0 | 0 | 1179 |
| P09 | 1 | 0 | 1 | 0 | 0 | 1149 |
| P10 | 1 | 0 | 1 | 0 | 0 | 1176 |
| P11 | 1 | 0 | 1 | 0 | 0 | 1153 |
| P12 | 1 | 0 | 1 | 0 | 0 | 1157 |
| P13 | 1 | 0 | 1 | 0 | 0 | 1161 |
| P14 | 1 | 0 | 1 | 0 | 0 | 1165 |
| P15 | 1 | 0 | 1 | 0 | 0 | 1169 |
| P16 | 1 | 0 | 1 | 0 | 0 | 1174 |
| P17 | 1 | 0 | 1 | 0 | 0 | 1126 |
| P18 | 1 | 0 | 1 | 0 | 0 | 1139 |
| P19 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P20 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P21 | 1 | 1 | 0 | 0 | 0 | 1129 |
| P22 | 1 | 0 | 1 | 0 | 0 | 1134 |
| P23 | 1 | 0 | 0 | 1 | 0 | 1169 |
| P24 | 1 | 0 | 0 | 1 | 0 | 1168 |
| P25 | 1 | 0 | 0 | 0 | 1 | 1130 |
| P26 | 1 | 0 | 0 | 0 | 1 | 1166 |
| P27 | 1 | 0 | 0 | 1 | 0 | 1164 |
| P28 | 1 | 0 | 0 | 0 | 1 | 1138 |
| P29 | 1 | 0 | 0 | 0 | 1 | 1135 |
| P30 | 1 | 0 | 0 | 0 | 1 | 1141 |
| P31 | 1 | 0 | 0 | 0 | 1 | 1143 |
| P32 | 1 | 0 | 0 | 1 | 0 | 1129 |
| P33 | 1 | 0 | 0 | 0 | 1 | 1161 |
| P34 | 1 | 0 | 0 | 0 | 1 | 1148 |
| P35 | 1 | 0 | 0 | 1 | 0 | 1160 |
| P36 | 1 | 0 | 0 | 1 | 0 | 1133 |
| P37 | 1 | 0 | 0 | 1 | 0 | 1145 |
| P38 | 1 | 0 | 0 | 0 | 1 | 1157 |
| P39 | 1 | 0 | 0 | 1 | 0 | 1154 |
| P40 | 1 | 0 | 0 | 1 | 0 | 1141 |
| P41 | 1 | 0 | 0 | 1 | 0 | 1150 |
| P42 | 1 | 0 | 0 | 1 | 0 | 1137 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 786 | 93.6 | 1 | 11 | 0 | 0 | 0 | 10 at 8 m/s |
| Drone2 | 838 | 92.9 | 1 | 16 | 0 | 0 | 0 | 13 at 8 m/s |
| Drone3 | 903 | 92.8 | 1 | 13 | 0 | 0 | 0 | 12 at 8 m/s |
| Drone4 | 788 | 92.4 | 1 | 18 | 0 | 0 | 0 | 10 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 3 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 368. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing: the rule navigator says nothing.

152 s of the mock's clock.

**Mission: MET** — the red truck found by Drone4 and confirmed by Drone2, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
