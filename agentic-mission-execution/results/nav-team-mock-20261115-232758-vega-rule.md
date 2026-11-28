# Navigation team — mock, 2 drones, policy `rule`

Run 2026-11-15T23:27:56, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.

**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 19 | 9 | 10 | 330 |
| P02 | 19 | 11 | 8 | 327 |
| P05 | 20 | 8 | 12 | 330 |
| P07 | 19 | 12 | 7 | 328 |
| P09 | 22 | 14 | 8 | 296 |
| P10 | 19 | 8 | 11 | 330 |
| P12 | 19 | 7 | 12 | 330 |
| P13 | 18 | 9 | 9 | 358 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 12952 | 24.9 | 2 | 84 | 0 | 0 | 0 | 78 at 8 m/s |
| Drone2 | 12872 | 24.4 | 2 | 97 | 0 | 0 | 0 | 81 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 3 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 289. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing: the rule navigator says nothing.

1881 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
