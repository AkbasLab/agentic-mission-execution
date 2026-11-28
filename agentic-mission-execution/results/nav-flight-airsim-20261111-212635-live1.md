# Navigation flight — airsim

Run 2026-11-11T21:24:34, `scripts/nav_flight.py`. Map Town10HD (a02997590b53…), 78552 obstacles; routes planned, any height; 570 m in all.

| # | Skill | Through (x, y, altitude) |
|---|---|---|
| 0 | TAKE_OFF | (0, 0, 5) |
| 1 | FOLLOW_WAYPOINTS | (23, -6, 13) → (28, -7, 13) → (65, -7, 13) → (84, -26, 13) → (170, -35, 17) → (252, -49, 15) → (266, -55, 7) → (266, -55, 6) |
| 2 | HOLD_POSITION | — |
| 3 | FOLLOW_WAYPOINTS | (199, -45, 17) → (47, -18, 17) → (37, -8, 17) → (6, -3, 9) → (0, 0, 5) |
| 4 | LAND | (0, 0, 0) |

**Static-obstacle check: CLEAR**

| # | Skill | Status | Error | Start s | End s | Final altitude m |
|---|---|---|---|---|---|---|
| 0 | TAKE_OFF | success |  | 0.0 | 10.3 | 5.12 |
| 1 | FOLLOW_WAYPOINTS | failed | NOT_REACHED | 10.3 | 109.7 | 7.39 |
| 2 | HOLD_POSITION | skipped | | | | |
| 3 | FOLLOW_WAYPOINTS | skipped | | | | |
| 4 | LAND | skipped | | | | |
| 5 | EMERGENCY_HOLD (safety) | success |  | 109.7 | 109.7 | 7.39 |
| 6 | LAND (safety) | success |  | 109.7 | 113.3 | 2.00 |

Contacts with anything but the ground: 0.

**Flight: NOT MET** — Drone1: FOLLOW_WAYPOINTS failed (NOT_REACHED) stopped 1.41 m from the target (tolerance 1.0 m); Drone1: HOLD_POSITION skipped after a failure; Drone1: FOLLOW_WAYPOINTS skipped after a failure; Drone1: LAND skipped after a failure.

