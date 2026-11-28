# Navigation team — mock, 4 drones, policy `llm`

Run 2026-11-22T21:17:05, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.

**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 24 | 5 | 9 | 6 | 4 | 227 |
| P02 | 25 | 11 | 5 | 4 | 5 | 247 |
| P05 | 24 | 13 | 4 | 2 | 5 | 278 |
| P07 | 21 | 5 | 7 | 5 | 4 | 217 |
| P09 | 27 | 5 | 8 | 7 | 7 | 264 |
| P10 | 23 | 4 | 8 | 6 | 5 | 219 |
| P12 | 21 | 1 | 3 | 9 | 8 | 203 |
| P13 | 17 | 3 | 2 | 7 | 5 | 278 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 7832 | 25.0 | 2 | 63 | 0 | 0 | 0 | 46 at 8 m/s |
| Drone2 | 6510 | 25.2 | 2 | 68 | 0 | 0 | 0 | 46 at 8 m/s |
| Drone3 | 6419 | 25.0 | 2 | 71 | 0 | 0 | 0 | 46 at 8 m/s |
| Drone4 | 6971 | 25.3 | 2 | 66 | 0 | 0 | 0 | 44 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.7 m (Drone3 and Drone4, at 16 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1336. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the server answered one ask at a time. The drones waited 2763 s in all, across 4 drones.

Asked ahead within 20 s of arriving (`--ahead-s`): 173 times; the answer used on arriving 67 times, set aside 106 (the answer cannot be used on arriving: 35; Drone3 has taken P13, the place it chose, since it was asked: 5; Drone2 has taken P10, the place it chose, since it was asked: 5; Drone3 has taken P01, the place it chose, since it was asked: 5; Drone2 has taken P07, the place it chose, since it was asked: 4; Drone4 has taken P05, the place it chose, since it was asked: 4; Drone3 has taken P07, the place it chose, since it was asked: 4; Drone1 has taken P05, the place it chose, since it was asked: 4; Drone1 has taken P07, the place it chose, since it was asked: 4; Drone3 has taken P05, the place it chose, since it was asked: 3; Drone2 has taken P09, the place it chose, since it was asked: 3; Drone3 has taken P09, the place it chose, since it was asked: 3; Drone3 has taken P10, the place it chose, since it was asked: 3; Drone1 has taken P01, the place it chose, since it was asked: 3; Drone2 has taken P01, the place it chose, since it was asked: 2; Drone4 has taken P01, the place it chose, since it was asked: 2; Drone2 has taken P12, the place it chose, since it was asked: 2; Drone4 has taken P09, the place it chose, since it was asked: 2; Drone1 has taken P02, the place it chose, since it was asked: 2; Drone1 has taken P09, the place it chose, since it was asked: 2; Drone1 has taken P10, the place it chose, since it was asked: 2; Drone4 has taken P12, the place it chose, since it was asked: 2; Drone3 has taken P12, the place it chose, since it was asked: 1; Drone3 has taken P02, the place it chose, since it was asked: 1; something else happened: 1; Drone4 has taken P13, the place it chose, since it was asked: 1; Drone1 has taken P13, the place it chose, since it was asked: 1).

1893 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.7 m in the air, all landed on their pads.
