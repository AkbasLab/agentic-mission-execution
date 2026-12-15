# Speed test — airsim

Run 2026-12-14T20:06:15, `scripts/speed_test.py`. Test line from the pad at (0, 0) along 210° to (-69.3, -40.0), 80 m, between 10 m and 25 m; clear by the static-obstacle rule with 15 m to spare past each end. 12 legs at 14, 16 m/s.

| Leg | Commanded m/s | Length m | Climb m | Time s | Mean m/s | Cruise m/s | Climb rate m/s | Overshoot m | Sideways m | Settled within m |
|---|---|---|---|---|---|---|---|---|---|---|
| level | 14 | 80.0 | +0.0 | 7.2 | 11.18 | 13.15 | -0.06 | 9.76 | 2.11 | 6.34 |
| level | 14 | 80.0 | +0.0 | 7.0 | 11.35 | 13.15 | -0.03 | 9.91 | 1.44 | 6.63 |
| climb | 14 | 15.0 | +15.0 | 4.8 | 3.12 | 6.98 | 6.61 | 2.74 | 6.63 | 1.76 |
| descent | 14 | 15.0 | -15.0 | 2.9 | 5.22 | 6.20 | -6.07 | 2.88 | 1.72 | 1.07 |
| slant up | 14 | 81.4 | +15.0 | 7.0 | 11.55 | 13.27 | 2.46 | 11.12 | 0.78 | 7.69 |
| slant down | 14 | 81.4 | -15.0 | 7.2 | 11.35 | 13.19 | -2.18 | 9.18 | 2.04 | 5.45 |
| level | 16 | 80.0 | +0.0 | 6.3 | 12.77 | 14.95 | 0.04 | 12.50 | 0.80 | 10.29 |
| level | 16 | 80.0 | +0.0 | 6.6 | 12.16 | 14.94 | -0.05 | 12.28 | 2.98 | 10.08 |
| climb | 16 | 15.0 | +15.0 | 8.1 | 1.85 | 8.12 | 6.66 | 2.44 | 9.75 | 0.33 |
| descent | 16 | 15.0 | -15.0 | 3.2 | 4.62 | 5.87 | -5.77 | 3.21 | 1.06 | 1.61 |
| slant up | 16 | 81.4 | +15.0 | 6.5 | 12.49 | 15.00 | 2.86 | 13.95 | 0.70 | 11.69 |
| slant down | 16 | 81.4 | -15.0 | 6.7 | 12.09 | 14.92 | -2.42 | 11.53 | 2.80 | 8.91 |

| Kind | Commanded m/s | Legs | Mean m/s | Cruise m/s | Climb rate m/s | Worst overshoot m | Worst sideways m |
|---|---|---|---|---|---|---|---|
| level | 14 | 2 | 11.27 | 13.15 | -0.05 | 9.91 | 2.11 |
| level | 16 | 2 | 12.47 | 14.94 | -0.01 | 12.50 | 2.98 |
| climb | 14 | 1 | 3.12 | 6.98 | 6.61 | 2.74 | 6.63 |
| climb | 16 | 1 | 1.85 | 8.12 | 6.66 | 2.44 | 9.75 |
| descent | 14 | 1 | 5.22 | 6.20 | -6.07 | 2.88 | 1.72 |
| descent | 16 | 1 | 4.62 | 5.87 | -5.77 | 3.21 | 1.06 |
| slant up | 14 | 1 | 11.55 | 13.27 | 2.46 | 11.12 | 0.78 |
| slant up | 16 | 1 | 12.49 | 15.00 | 2.86 | 13.95 | 0.70 |
| slant down | 14 | 1 | 11.35 | 13.19 | -2.18 | 9.18 | 2.04 |
| slant down | 16 | 1 | 12.09 | 14.92 | -2.42 | 11.53 | 2.80 |

Position samples: 2092 at 20 Hz, 0 failed.
Worst overshoot on any leg: 13.95 m; the routes' sideways clearance is 2 m — **over the clearance**.
Contacts with anything but the ground: 0.

**Speed test: MEASURED** — every skill succeeded and nothing was touched but the ground.

