# Speed test — airsim

Run 2026-11-14T00:14:09, `scripts/speed_test.py`. Test line from the pad along 180° to (-40.0, 0.0), 40 m, between 10 m and 25 m; clear by the static-obstacle rule with 15 m to spare past each end. 18 legs at 3, 5, 8 m/s.

| Leg | Commanded m/s | Length m | Climb m | Time s | Mean m/s | Cruise m/s | Climb rate m/s | Overshoot m | Sideways m | Settled within m |
|---|---|---|---|---|---|---|---|---|---|---|
| level | 3 | 40.0 | +0.0 | 14.7 | 2.73 | 2.89 | -0.00 | 1.43 | 0.50 | 0.53 |
| level | 3 | 40.0 | +0.0 | 14.6 | 2.73 | 2.88 | -0.02 | 1.37 | 0.77 | 0.53 |
| climb | 3 | 15.0 | +15.0 | 5.1 | 2.96 | 3.05 | 3.05 | 0.40 | 0.16 | 0.09 |
| descent | 3 | 15.0 | -15.0 | 5.3 | 2.84 | 3.08 | -3.08 | 0.21 | 0.01 | 0.10 |
| slant up | 3 | 42.7 | +15.0 | 15.3 | 2.78 | 2.95 | 1.04 | 1.22 | 0.39 | 0.31 |
| slant down | 3 | 42.7 | -15.0 | 15.3 | 2.79 | 2.98 | -1.03 | 1.12 | 0.47 | 0.51 |
| level | 5 | 40.0 | +0.0 | 9.2 | 4.35 | 4.79 | -0.05 | 2.52 | 1.10 | 0.58 |
| level | 5 | 40.0 | +0.0 | 9.1 | 4.41 | 4.79 | -0.06 | 2.55 | 1.07 | 0.58 |
| climb | 5 | 15.0 | +15.0 | 3.3 | 4.49 | 5.10 | 5.09 | 1.59 | 0.35 | 0.30 |
| descent | 5 | 15.0 | -15.0 | 3.7 | 4.10 | 5.16 | -5.16 | 1.20 | 0.10 | 0.31 |
| slant up | 5 | 42.7 | +15.0 | 9.5 | 4.51 | 4.90 | 1.73 | 2.40 | 0.51 | 0.08 |
| slant down | 5 | 42.7 | -15.0 | 9.6 | 4.46 | 4.92 | -1.71 | 2.09 | 0.27 | 0.35 |
| level | 8 | 40.0 | +0.0 | 6.1 | 6.51 | 7.48 | -0.08 | 5.26 | 1.36 | 1.20 |
| level | 8 | 40.0 | +0.0 | 6.0 | 6.70 | 7.58 | -0.07 | 5.26 | 1.13 | 1.17 |
| climb | 8 | 15.0 | +15.0 | 2.7 | 5.49 | 6.28 | 6.28 | 2.86 | 0.82 | 0.55 |
| descent | 8 | 15.0 | -15.0 | 3.5 | 4.34 | 5.49 | -5.49 | 1.68 | 0.10 | 0.37 |
| slant up | 8 | 42.7 | +15.0 | 6.3 | 6.77 | 7.74 | 2.59 | 5.76 | 0.66 | 1.81 |
| slant down | 8 | 42.7 | -15.0 | 6.3 | 6.75 | 7.67 | -2.57 | 3.82 | 0.60 | 0.38 |

| Kind | Commanded m/s | Legs | Mean m/s | Cruise m/s | Climb rate m/s | Worst overshoot m | Worst sideways m |
|---|---|---|---|---|---|---|---|
| level | 3 | 2 | 2.73 | 2.88 | -0.01 | 1.43 | 0.77 |
| level | 5 | 2 | 4.38 | 4.79 | -0.06 | 2.55 | 1.10 |
| level | 8 | 2 | 6.61 | 7.53 | -0.08 | 5.26 | 1.36 |
| climb | 3 | 1 | 2.96 | 3.05 | 3.05 | 0.40 | 0.16 |
| climb | 5 | 1 | 4.49 | 5.10 | 5.09 | 1.59 | 0.35 |
| climb | 8 | 1 | 5.49 | 6.28 | 6.28 | 2.86 | 0.82 |
| descent | 3 | 1 | 2.84 | 3.08 | -3.08 | 0.21 | 0.01 |
| descent | 5 | 1 | 4.10 | 5.16 | -5.16 | 1.20 | 0.10 |
| descent | 8 | 1 | 4.34 | 5.49 | -5.49 | 1.68 | 0.10 |
| slant up | 3 | 1 | 2.78 | 2.95 | 1.04 | 1.22 | 0.39 |
| slant up | 5 | 1 | 4.51 | 4.90 | 1.73 | 2.40 | 0.51 |
| slant up | 8 | 1 | 6.77 | 7.74 | 2.59 | 5.76 | 0.66 |
| slant down | 3 | 1 | 2.79 | 2.98 | -1.03 | 1.12 | 0.47 |
| slant down | 5 | 1 | 4.46 | 4.92 | -1.71 | 2.09 | 0.27 |
| slant down | 8 | 1 | 6.75 | 7.67 | -2.57 | 3.82 | 0.60 |

Position samples: 3479 at 20 Hz, 0 failed.
Worst overshoot on any leg: 5.76 m; the routes' sideways clearance is 2 m — **over the clearance**.
Contacts with anything but the ground: 0.

**Speed test: MEASURED** — every skill succeeded and nothing was touched but the ground.

