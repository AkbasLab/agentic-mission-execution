# Navigation flight — airsim

Run 2026-11-14T00:53:39, `scripts/nav_flight.py`. Map Town10HD (a02997590b53…), 78552 obstacles; routes planned, any height; 585 m in all.

| # | Skill | Through (x, y, altitude) |
|---|---|---|
| 0 | TAKE_OFF | (0, 0, 5) |
| 1 | FOLLOW_WAYPOINTS | (23, -6, 13) → (28, -7, 13) → (65, -7, 13) → (84, -26, 13) → (170, -35, 17) → (266, -55, 14) → (266, -55, 6) |
| 2 | HOLD_POSITION | — |
| 3 | FOLLOW_WAYPOINTS | (266, -55, 14) → (145, -54, 17) → (37, -8, 17) → (6, -3, 9) → (0, 0, 5) |
| 4 | LAND | (0, 0, 0) |

**Static-obstacle check: CLEAR**

| # | Skill | Status | Error | Start s | End s | Final altitude m |
|---|---|---|---|---|---|---|
| 0 | TAKE_OFF | success |  | 0.0 | 10.1 | 5.28 |
| 1 | FOLLOW_WAYPOINTS | success |  | 10.1 | 72.9 | 5.96 |
| 2 | HOLD_POSITION | success |  | 72.9 | 77.9 | 5.88 |
| 3 | FOLLOW_WAYPOINTS | success |  | 77.9 | 139.5 | 5.12 |
| 4 | LAND | success |  | 139.5 | 142.9 | 1.34 |

Contacts with anything but the ground: 0 (polled every 0.1 s while it flew: 1294 samples, 0 failed).

**Flight: MET** — every skill succeeded and nothing was touched but the ground.

