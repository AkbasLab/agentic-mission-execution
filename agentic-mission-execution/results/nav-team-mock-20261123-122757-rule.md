# Navigation team — mock, 3 drones, policy `rule`

Run 2026-11-23T12:27:55, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.

**Mission `mixed_patrol_30min`:** You are a team of two drones and one car. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. The drones fly anywhere; the car drives on the roads. Each drone's battery charges only on its own pad at home, so a drone comes home to charge when it needs to, and goes on. Divide the town between you as you see fit. When the time is up, come home -- the drones land, the car parks at its depot -- and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 27 | 10 | 9 | 8 | 200 |
| P02 | 26 | 8 | 11 | 7 | 202 |
| P05 | 27 | 9 | 12 | 6 | 188 |
| P07 | 28 | 5 | 13 | 10 | 180 |
| P09 | 28 | 14 | 6 | 8 | 149 |
| P10 | 29 | 8 | 12 | 9 | 180 |
| P12 | 26 | 11 | 9 | 6 | 174 |
| P13 | 26 | 9 | 5 | 12 | 202 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 12924 | 25.1 | 2 | 90 | 0 | 0 | 0 | 77 at 8 m/s |
| Drone2 | 12892 | 25.0 | 2 | 91 | 0 | 0 | 0 | 81 at 8 m/s |
| Car1 | 14623 | — (car) | 0 | 68 | 0 | 0 | 0 | 67 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 1232 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 276. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing: the rule navigator says nothing.

1866 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
