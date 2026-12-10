# Navigation team — mock, 4 drones, policy `rule`

Run 2026-12-09T22:13:40, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Start seed **2**: the agents began Drone2 at 1.81 s, Drone3 at 3.95 s, Drone4 at 10.24 s, Drone1 at 13.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P26** (209.5, -42.8) (search seed 0), seen within 20 m; what each drone knew of the others: **board**.

| | |
|---|---|
| Found | Drone2, at 52 s |
| Confirmed | Drone4, at 69.6 s |
| Spots searched | 13 of 42 |
| Spots searched more than once | 0 |
| Spots by each drone | Drone1 2, Drone2 6, Drone3 3, Drone4 2 |
| Messages sent | 0 |

In CarlaAir a parked truck (`vehicle.carlamotors.firetruck`) stood on the road at (209.5, -42.8), 0 m from the hidden spot, for the camera. The drones saw the truck by the study's rule, within 20 m of the spot on their polled positions, not by looking.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P02 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P03 | 1 | 1 | 0 | 0 | 0 | 1158 |
| P04 | 1 | 1 | 0 | 0 | 0 | 1148 |
| P05 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P06 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P07 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P08 | 1 | 0 | 1 | 0 | 0 | 1172 |
| P09 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P10 | 1 | 0 | 0 | 1 | 0 | 1167 |
| P11 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P12 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P13 | 1 | 0 | 0 | 1 | 0 | 1146 |
| P14 | 1 | 0 | 0 | 1 | 0 | 1150 |
| P15 | 2 | 0 | 0 | 1 | 1 | 1144 |
| P16 | 2 | 0 | 1 | 1 | 0 | 1161 |
| P17 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P18 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P19 | 1 | 0 | 0 | 0 | 1 | 1155 |
| P20 | 1 | 0 | 1 | 0 | 0 | 1161 |
| P21 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P22 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P23 | 2 | 0 | 1 | 0 | 1 | 1125 |
| P24 | 1 | 0 | 1 | 0 | 0 | 1156 |
| P25 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P26 | 2 | 0 | 2 | 0 | 0 | 1143 |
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
| Drone1 | 399 | 96.6 | 1 | 4 | 0 | 0 | 0 | 3 at 8 m/s |
| Drone2 | 571 | 94.3 | 1 | 12 | 0 | 0 | 0 | 8 at 8 m/s |
| Drone3 | 503 | 95.6 | 1 | 7 | 0 | 1 | 0 | 6 at 8 m/s |
| Drone4 | 588 | 95.0 | 1 | 5 | 0 | 0 | 0 | 4 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone2 and Drone3, at 12 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 187. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing: the rule navigator says nothing.

129 s of the mock's clock.

**Mission: MET** — the red truck found by Drone2 and confirmed by Drone4, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
