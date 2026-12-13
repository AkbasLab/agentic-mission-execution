# Speed test — airsim

Run 2026-12-13T00:46:15, `scripts/speed_test.py`. Test line from the pad at (0, 25) along 190° to (-78.8, 11.1), 80 m, between 10 m and 25 m; clear by the static-obstacle rule with 15 m to spare past each end. 18 legs at 10, 12, 14 m/s.

| Leg | Commanded m/s | Length m | Climb m | Time s | Mean m/s | Cruise m/s | Climb rate m/s | Overshoot m | Sideways m | Settled within m |
|---|---|---|---|---|---|---|---|---|---|---|
| level | 10 | 80.0 | +0.0 | 9.5 | 8.42 | 9.44 | -0.01 | 7.53 | 1.82 | 4.15 |
| level | 10 | 80.0 | +0.0 | 9.3 | 8.62 | 9.45 | 0.00 | 7.43 | 0.79 | 4.10 |
| climb | 10 | 15.0 | +15.0 | 2.9 | 5.19 | 6.44 | 6.43 | 2.81 | 3.79 | 0.53 |
| descent | 10 | 15.0 | -15.0 | 3.4 | 4.44 | 5.64 | -5.63 | 1.96 | 0.63 | 0.49 |
| slant up | 10 | 81.4 | +15.0 | 9.4 | 8.64 | 9.53 | 1.80 | 7.65 | 0.91 | 4.49 |
| slant down | 10 | 81.4 | -15.0 | 9.5 | 8.60 | 9.49 | -1.61 | 7.19 | 1.30 | 4.34 |
| level | 12 | 80.0 | +0.0 | 7.9 | 10.12 | 11.29 | 0.02 | 9.52 | 1.03 | 7.27 |
| level | 12 | 80.0 | +0.0 | 8.2 | 9.77 | 11.32 | -0.02 | 9.17 | 1.14 | 7.03 |
| climb | 12 | 15.0 | +15.0 | 7.1 | 2.11 | 7.20 | 6.73 | 3.16 | 6.78 | 0.53 |
| descent | 12 | 15.0 | -15.0 | 3.5 | 4.34 | 5.67 | -5.66 | 1.83 | 0.23 | 0.38 |
| slant up | 12 | 81.4 | +15.0 | 8.1 | 10.08 | 11.42 | 2.07 | 9.60 | 0.87 | 7.57 |
| slant down | 12 | 81.4 | -15.0 | 8.3 | 9.76 | 11.35 | -1.93 | 8.51 | 1.75 | 6.69 |
| level | 14 | 80.0 | +0.0 | 7.2 | 11.18 | 13.17 | 0.03 | 10.50 | 1.98 | 8.51 |
| level | 14 | 80.0 | +0.0 | 7.3 | 10.94 | 13.18 | -0.05 | 10.40 | 1.81 | 8.53 |
| climb | 14 | 15.0 | +15.0 | 7.5 | 2.00 | 7.33 | 6.27 | 2.97 | 8.29 | 0.57 |
| descent | 14 | 15.0 | -15.0 | 3.3 | 4.55 | 5.96 | -5.93 | 2.74 | 0.84 | 1.43 |
| slant up | 14 | 81.4 | +15.0 | 7.2 | 11.35 | 13.21 | 2.40 | 11.79 | 1.03 | 10.48 |
| slant down | 14 | 81.4 | -15.0 | 7.6 | 10.68 | 13.11 | -2.22 | 10.08 | 2.08 | 8.60 |

| Kind | Commanded m/s | Legs | Mean m/s | Cruise m/s | Climb rate m/s | Worst overshoot m | Worst sideways m |
|---|---|---|---|---|---|---|---|
| level | 10 | 2 | 8.52 | 9.44 | -0.01 | 7.53 | 1.82 |
| level | 12 | 2 | 9.95 | 11.31 | 0.00 | 9.52 | 1.14 |
| level | 14 | 2 | 11.06 | 13.17 | -0.01 | 10.50 | 1.98 |
| climb | 10 | 1 | 5.19 | 6.44 | 6.43 | 2.81 | 3.79 |
| climb | 12 | 1 | 2.11 | 7.20 | 6.73 | 3.16 | 6.78 |
| climb | 14 | 1 | 2.00 | 7.33 | 6.27 | 2.97 | 8.29 |
| descent | 10 | 1 | 4.44 | 5.64 | -5.63 | 1.96 | 0.63 |
| descent | 12 | 1 | 4.34 | 5.67 | -5.66 | 1.83 | 0.23 |
| descent | 14 | 1 | 4.55 | 5.96 | -5.93 | 2.74 | 0.84 |
| slant up | 10 | 1 | 8.64 | 9.53 | 1.80 | 7.65 | 0.91 |
| slant up | 12 | 1 | 10.08 | 11.42 | 2.07 | 9.60 | 0.87 |
| slant up | 14 | 1 | 11.35 | 13.21 | 2.40 | 11.79 | 1.03 |
| slant down | 10 | 1 | 8.60 | 9.49 | -1.61 | 7.19 | 1.30 |
| slant down | 12 | 1 | 9.76 | 11.35 | -1.93 | 8.51 | 1.75 |
| slant down | 14 | 1 | 10.68 | 13.11 | -2.22 | 10.08 | 2.08 |

Position samples: 3175 at 20 Hz, 0 failed.
Worst overshoot on any leg: 11.79 m; the routes' sideways clearance is 2 m — **over the clearance**.
Contacts with anything but the ground: 1.

**Speed test: NOT COMPLETE** — 1 contact(s) with something other than the ground, the first Drone1 with Cube47 at 0.0 s.

