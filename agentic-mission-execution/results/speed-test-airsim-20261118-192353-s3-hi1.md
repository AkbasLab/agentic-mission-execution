# Speed test — airsim

Run 2026-11-18T19:23:46, `scripts/speed_test.py`. Test line from the pad along 180° to (-60.0, 0.0), 60 m, between 10 m and 25 m; clear by the static-obstacle rule with 15 m to spare past each end. 12 legs at 10, 12 m/s.

| Leg | Commanded m/s | Length m | Climb m | Time s | Mean m/s | Cruise m/s | Climb rate m/s | Overshoot m | Sideways m | Settled within m |
|---|---|---|---|---|---|---|---|---|---|---|
| level | 10 | 60.0 | +0.0 | 7.4 | 8.08 | 9.39 | -0.02 | 7.85 | 1.86 | 4.63 |
| level | 10 | 60.0 | +0.0 | 7.2 | 8.29 | 9.46 | 0.00 | 7.86 | 0.77 | 4.72 |
| climb | 10 | 15.0 | +15.0 | 2.9 | 5.16 | 6.68 | 6.56 | 2.89 | 4.41 | 0.54 |
| descent | 10 | 15.0 | -15.0 | 3.4 | 4.44 | 5.59 | -5.58 | 1.97 | 0.64 | 0.50 |
| slant up | 10 | 61.9 | +15.0 | 7.4 | 8.40 | 9.55 | 2.25 | 8.47 | 0.94 | 5.85 |
| slant down | 10 | 61.9 | -15.0 | 7.5 | 8.20 | 9.57 | -2.09 | 7.20 | 1.65 | 4.42 |
| level | 12 | 60.0 | +0.0 | 6.2 | 9.65 | 11.11 | 0.05 | 10.93 | 0.63 | 9.09 |
| level | 12 | 60.0 | +0.0 | 6.6 | 9.04 | 11.20 | -0.05 | 10.88 | 0.96 | 8.95 |
| climb | 12 | 15.0 | +15.0 | 8.0 | 1.87 | 7.46 | 6.55 | 3.24 | 8.68 | 0.55 |
| descent | 12 | 15.0 | -15.0 | 3.5 | 4.34 | 5.68 | -5.67 | 1.96 | 0.28 | 0.45 |
| slant up | 12 | 61.9 | +15.0 | 6.4 | 9.61 | 11.24 | 2.50 | 11.93 | 1.08 | 10.55 |
| slant down | 12 | 61.9 | -15.0 | 7.0 | 8.80 | 11.23 | -2.35 | 9.90 | 2.54 | 8.26 |

| Kind | Commanded m/s | Legs | Mean m/s | Cruise m/s | Climb rate m/s | Worst overshoot m | Worst sideways m |
|---|---|---|---|---|---|---|---|
| level | 10 | 2 | 8.19 | 9.43 | -0.01 | 7.86 | 1.86 |
| level | 12 | 2 | 9.34 | 11.15 | 0.00 | 10.93 | 0.96 |
| climb | 10 | 1 | 5.16 | 6.68 | 6.56 | 2.89 | 4.41 |
| climb | 12 | 1 | 1.87 | 7.46 | 6.55 | 3.24 | 8.68 |
| descent | 10 | 1 | 4.44 | 5.59 | -5.58 | 1.97 | 0.64 |
| descent | 12 | 1 | 4.34 | 5.68 | -5.67 | 1.96 | 0.28 |
| slant up | 10 | 1 | 8.40 | 9.55 | 2.25 | 8.47 | 0.94 |
| slant up | 12 | 1 | 9.61 | 11.24 | 2.50 | 11.93 | 1.08 |
| slant down | 10 | 1 | 8.20 | 9.57 | -2.09 | 7.20 | 1.65 |
| slant down | 12 | 1 | 8.80 | 11.23 | -2.35 | 9.90 | 2.54 |

Position samples: 2072 at 20 Hz, 0 failed.
Worst overshoot on any leg: 11.93 m; the routes' sideways clearance is 2 m — **over the clearance**.
Contacts with anything but the ground: 0.

**Speed test: MEASURED** — every skill succeeded and nothing was touched but the ground.

