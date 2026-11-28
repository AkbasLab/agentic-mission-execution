# Navigation flight — airsim

Run 2026-11-14T00:00:10, `scripts/nav_flight.py`. Map Town10HD (a02997590b53…), 78552 obstacles; routes planned, any height; 570 m in all.

| # | Skill | Through (x, y, altitude) |
|---|---|---|
| 0 | TAKE_OFF | (0, 0, 5) |
| 1 | FOLLOW_WAYPOINTS | (23, -6, 13) → (28, -7, 13) → (65, -7, 13) → (84, -26, 13) → (170, -35, 17) → (252, -49, 15) → (264, -54, 8) → (266, -55, 6) |
| 2 | HOLD_POSITION | — |
| 3 | FOLLOW_WAYPOINTS | (199, -45, 17) → (47, -18, 17) → (37, -8, 17) → (6, -3, 9) → (0, 0, 5) |
| 4 | LAND | (0, 0, 0) |

**Static-obstacle check: CLEAR**

| # | Skill | Status | Error | Start s | End s | Final altitude m |
|---|---|---|---|---|---|---|
| 0 | TAKE_OFF | success |  | 0.0 | 10.3 | 5.12 |
| 1 | FOLLOW_WAYPOINTS | success |  | 10.3 | 110.1 | 6.04 |
| 2 | HOLD_POSITION | success |  | 110.1 | 115.1 | 5.95 |
| 3 | FOLLOW_WAYPOINTS | success |  | 115.1 | 212.7 | 5.39 |
| 4 | LAND | success |  | 212.7 | 215.8 | 1.31 |

Contacts with anything but the ground: 0 (polled every 0.1 s while it flew: 1951 samples, 0 failed).

**Flight: MET** — every skill succeeded and nothing was touched but the ground.

