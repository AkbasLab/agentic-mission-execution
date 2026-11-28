# Navigation team — mock, 2 drones, policy `rule`

Run 2026-11-20T07:06:59, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.

**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 146 | 73 | 73 | 362 |
| P02 | 149 | 72 | 77 | 346 |
| P05 | 153 | 73 | 80 | 341 |
| P07 | 152 | 82 | 70 | 326 |
| P09 | 211 | 114 | 97 | 364 |
| P10 | 152 | 67 | 85 | 353 |
| P12 | 150 | 76 | 74 | 341 |
| P13 | 147 | 72 | 75 | 363 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 98462 | 24.9 | 11 | 687 | 0 | 0 | 0 | 618 at 8 m/s |
| Drone2 | 97804 | 24.9 | 11 | 703 | 0 | 0 | 0 | 621 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 3 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 2138. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing: the rule navigator says nothing.

14467 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
