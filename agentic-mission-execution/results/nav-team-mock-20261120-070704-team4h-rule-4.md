# Navigation team — mock, 4 drones, policy `rule`

Run 2026-11-20T07:06:59, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.

**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 272 | 69 | 77 | 68 | 58 | 314 |
| P02 | 286 | 53 | 74 | 86 | 73 | 306 |
| P05 | 298 | 64 | 69 | 88 | 77 | 315 |
| P07 | 306 | 78 | 82 | 67 | 79 | 304 |
| P09 | 433 | 96 | 109 | 118 | 110 | 312 |
| P10 | 322 | 104 | 77 | 72 | 69 | 305 |
| P12 | 304 | 75 | 74 | 63 | 92 | 307 |
| P13 | 284 | 71 | 66 | 75 | 72 | 329 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 97796 | 25.0 | 11 | 693 | 0 | 0 | 0 | 611 at 8 m/s |
| Drone2 | 97391 | 24.5 | 11 | 700 | 0 | 0 | 0 | 608 at 8 m/s |
| Drone3 | 97651 | 24.9 | 11 | 696 | 0 | 0 | 0 | 608 at 8 m/s |
| Drone4 | 97356 | 24.9 | 11 | 710 | 0 | 0 | 0 | 619 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.4 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 11712. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing: the rule navigator says nothing.

14455 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.4 m in the air, all landed on their pads.
