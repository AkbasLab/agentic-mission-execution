# Speed test — airsim

Run 2026-12-13T01:16:10, `scripts/speed_test.py`. Test line from the pad at (-170, 0) along 80° to (-156.1, 78.8), 80 m, between 10 m and 25 m; clear by the static-obstacle rule with 15 m to spare past each end. 18 legs at 10, 12, 14 m/s.

| Leg | Commanded m/s | Length m | Climb m | Time s | Mean m/s | Cruise m/s | Climb rate m/s | Overshoot m | Sideways m | Settled within m |
|---|---|---|---|---|---|---|---|---|---|---|
| level | 10 | 80.0 | +0.0 | 9.5 | 8.41 | 9.47 | 0.01 | 7.39 | 1.84 | 4.20 |
| level | 10 | 80.0 | +0.0 | 9.3 | 8.62 | 9.43 | -0.01 | 7.21 | 0.92 | 3.88 |
| climb | 10 | 15.0 | +15.0 | 2.9 | 5.25 | 6.58 | 6.52 | 2.93 | 3.66 | 0.45 |
| descent | 10 | 15.0 | -15.0 | 3.3 | 4.49 | 5.54 | -5.48 | 1.97 | 0.60 | 0.49 |
| slant up | 10 | 81.4 | +15.0 | 9.4 | 8.64 | 9.52 | 1.78 | 7.45 | 0.87 | 4.39 |
| slant down | 10 | 81.4 | -15.0 | 9.5 | 8.60 | 9.50 | -1.62 | 6.76 | 1.35 | 4.31 |
| level | 12 | 80.0 | +0.0 | 7.9 | 10.12 | 11.34 | 0.01 | 8.52 | 1.78 | 6.69 |
| level | 12 | 80.0 | +0.0 | 8.2 | 9.79 | 11.37 | -0.02 | 7.99 | 2.32 | 5.95 |
| climb | 12 | 15.0 | +15.0 | 2.9 | 5.16 | 6.83 | 6.35 | 3.24 | 5.79 | 0.33 |
| descent | 12 | 15.0 | -15.0 | 3.1 | 4.85 | 6.01 | -5.88 | 2.67 | 0.86 | 0.86 |
| slant up | 12 | 81.4 | +15.0 | 8.1 | 10.02 | 11.35 | 2.07 | 10.19 | 1.03 | 8.52 |
| slant down | 12 | 81.4 | -15.0 | 8.5 | 9.61 | 11.31 | -1.92 | 8.92 | 1.82 | 7.50 |
| level | 14 | 80.0 | +0.0 | 7.3 | 11.01 | 13.15 | -0.02 | 10.68 | 1.77 | 9.37 |
| level | 14 | 80.0 | +0.0 | 7.5 | 10.69 | 13.18 | -0.06 | 10.23 | 2.08 | 8.53 |
| climb | 14 | 15.0 | +15.0 | 7.6 | 1.98 | 7.49 | 6.41 | 3.08 | 8.32 | 0.58 |
| descent | 14 | 15.0 | -15.0 | 3.3 | 4.59 | 6.12 | -6.10 | 2.55 | 0.90 | 1.56 |
| slant up | 14 | 81.4 | +15.0 | 7.2 | 11.35 | 13.23 | 2.34 | 11.52 | 1.05 | 10.42 |
| slant down | 14 | 81.4 | -15.0 | 7.7 | 10.52 | 13.14 | -2.23 | 9.68 | 2.10 | 8.30 |

| Kind | Commanded m/s | Legs | Mean m/s | Cruise m/s | Climb rate m/s | Worst overshoot m | Worst sideways m |
|---|---|---|---|---|---|---|---|
| level | 10 | 2 | 8.51 | 9.45 | -0.00 | 7.39 | 1.84 |
| level | 12 | 2 | 9.95 | 11.36 | -0.01 | 8.52 | 2.32 |
| level | 14 | 2 | 10.85 | 13.17 | -0.04 | 10.68 | 2.08 |
| climb | 10 | 1 | 5.25 | 6.58 | 6.52 | 2.93 | 3.66 |
| climb | 12 | 1 | 5.16 | 6.83 | 6.35 | 3.24 | 5.79 |
| climb | 14 | 1 | 1.98 | 7.49 | 6.41 | 3.08 | 8.32 |
| descent | 10 | 1 | 4.49 | 5.54 | -5.48 | 1.97 | 0.60 |
| descent | 12 | 1 | 4.85 | 6.01 | -5.88 | 2.67 | 0.86 |
| descent | 14 | 1 | 4.59 | 6.12 | -6.10 | 2.55 | 0.90 |
| slant up | 10 | 1 | 8.64 | 9.52 | 1.78 | 7.45 | 0.87 |
| slant up | 12 | 1 | 10.02 | 11.35 | 2.07 | 10.19 | 1.03 |
| slant up | 14 | 1 | 11.35 | 13.23 | 2.34 | 11.52 | 1.05 |
| slant down | 10 | 1 | 8.60 | 9.50 | -1.62 | 6.76 | 1.35 |
| slant down | 12 | 1 | 9.61 | 11.31 | -1.92 | 8.92 | 1.82 |
| slant down | 14 | 1 | 10.52 | 13.14 | -2.23 | 9.68 | 2.10 |

Position samples: 3151 at 20 Hz, 0 failed.
Worst overshoot on any leg: 11.52 m; the routes' sideways clearance is 2 m — **over the clearance**.
Contacts with anything but the ground: 0.

**Speed test: MEASURED** — every skill succeeded and nothing was touched but the ground.

