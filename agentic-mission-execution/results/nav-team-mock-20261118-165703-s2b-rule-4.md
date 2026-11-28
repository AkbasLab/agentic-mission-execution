# Navigation team — mock, 4 drones, policy `rule`

Run 2026-11-18T16:57:00, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.

**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 31 | 9 | 8 | 9 | 5 | 297 |
| P02 | 31 | 6 | 12 | 9 | 4 | 306 |
| P04 | 8 | 1 | 0 | 1 | 6 | 296 |
| P05 | 35 | 6 | 5 | 16 | 8 | 304 |
| P07 | 35 | 7 | 10 | 8 | 10 | 298 |
| P09 | 49 | 12 | 10 | 16 | 11 | 310 |
| P10 | 37 | 11 | 10 | 6 | 10 | 302 |
| P12 | 33 | 11 | 8 | 3 | 11 | 298 |
| P13 | 32 | 8 | 7 | 5 | 12 | 323 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 11800 | 25.1 | 2 | 83 | 0 | 0 | 0 | 72 at 8 m/s |
| Drone2 | 11626 | 24.9 | 2 | 84 | 0 | 0 | 0 | 68 at 8 m/s |
| Drone3 | 11627 | 25.0 | 2 | 79 | 0 | 0 | 0 | 69 at 8 m/s |
| Drone4 | 11465 | 25.1 | 2 | 89 | 0 | 0 | 0 | 79 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.4 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1429. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing: the rule navigator says nothing.

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 53.7 s before the order, 296.6 s after it (16 visits after)
  - P02: longest wait 49.6 s before the order, 306.5 s after it (16 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 25.7 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: come home, land and report by then.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1716 s, Drone2 1719 s, Drone3 1688 s, Drone4 1672 s

## Reports to Command (0)

None.

1719 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.4 m in the air, all landed on their pads.
