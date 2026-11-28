# Navigation team — mock, 2 drones, policy `rule`

Run 2026-11-18T16:57:00, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.

**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 17 | 7 | 10 | 310 |
| P02 | 17 | 11 | 6 | 314 |
| P04 | 5 | 0 | 5 | 310 |
| P05 | 17 | 9 | 8 | 323 |
| P07 | 18 | 10 | 8 | 330 |
| P09 | 18 | 11 | 7 | 314 |
| P10 | 17 | 7 | 10 | 315 |
| P12 | 16 | 8 | 8 | 312 |
| P13 | 17 | 8 | 9 | 325 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 11770 | 24.9 | 2 | 79 | 0 | 0 | 0 | 72 at 8 m/s |
| Drone2 | 11633 | 25.0 | 2 | 84 | 0 | 0 | 0 | 75 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 3 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 275. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing: the rule navigator says nothing.

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 85.9 s before the order, 310.0 s after it (10 visits after)
  - P02: longest wait 85.9 s before the order, 313.9 s after it (10 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 41.6 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: come home, land and report by then.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1694 s, Drone2 1688 s

## Reports to Command (0)

None.

1694 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
