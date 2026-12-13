# Speed test — airsim

Run 2026-12-12T14:09:06, `scripts/speed_test.py`. Test line from the pad along 210° to (-69.3, -40.0), 80 m, between 10 m and 25 m; clear by the static-obstacle rule with 15 m to spare past each end. 18 legs at 10, 12, 14 m/s.

| Leg | Commanded m/s | Length m | Climb m | Time s | Mean m/s | Cruise m/s | Climb rate m/s | Overshoot m | Sideways m | Settled within m |
|---|---|---|---|---|---|---|---|---|---|---|
| level | 10 | 80.0 | +0.0 | 9.3 | 8.61 | 9.61 | -0.00 | 5.86 | 1.47 | 1.38 |
| level | 10 | 80.0 | +0.0 | 9.1 | 8.77 | 9.54 | -0.07 | 5.48 | 1.63 | 1.30 |
| climb | 10 | 15.0 | +15.0 | 2.8 | 5.42 | 6.31 | 6.28 | 2.84 | 1.25 | 0.54 |
| descent | 10 | 15.0 | -15.0 | 3.4 | 4.40 | 5.63 | -5.61 | 1.92 | 0.36 | 0.43 |
| slant up | 10 | 81.4 | +15.0 | 9.3 | 8.76 | 9.71 | 1.78 | 5.82 | 0.51 | 1.25 |
| slant down | 10 | 81.4 | -15.0 | 9.3 | 8.76 | 9.57 | -1.75 | 5.25 | 0.94 | 1.21 |
| level | 12 | 80.0 | +0.0 | 7.8 | 10.26 | 11.37 | -0.04 | 7.49 | 1.64 | 2.56 |
| level | 12 | 80.0 | +0.0 | 7.8 | 10.28 | 11.23 | -0.05 | 7.47 | 1.63 | 2.37 |
| climb | 12 | 15.0 | +15.0 | 2.6 | 5.68 | 6.46 | 6.41 | 2.67 | 2.09 | 0.54 |
| descent | 12 | 15.0 | -15.0 | 3.1 | 4.78 | 6.13 | -6.05 | 2.57 | 1.08 | 0.87 |
| slant up | 12 | 81.4 | +15.0 | 8.0 | 10.21 | 11.40 | 2.12 | 8.35 | 0.65 | 4.14 |
| slant down | 12 | 81.4 | -15.0 | 8.0 | 10.13 | 11.52 | -1.98 | 7.19 | 1.20 | 3.26 |
| level | 14 | 80.0 | +0.0 | 6.9 | 11.56 | 13.10 | 0.01 | 9.86 | 1.80 | 6.07 |
| level | 14 | 80.0 | +0.0 | 7.0 | 11.46 | 13.08 | -0.01 | 9.94 | 1.04 | 6.92 |
| climb | 14 | 15.0 | +15.0 | 4.8 | 3.12 | 7.02 | 6.63 | 2.74 | 6.63 | 1.74 |
| descent | 14 | 15.0 | -15.0 | 2.9 | 5.25 | 6.68 | -6.32 | 3.00 | 1.71 | 0.97 |
| slant up | 14 | 81.4 | +15.0 | 7.1 | 11.47 | 13.29 | 2.47 | 11.14 | 0.73 | 7.61 |
| slant down | 14 | 81.4 | -15.0 | 7.1 | 11.40 | 13.05 | -2.17 | 9.32 | 2.11 | 5.43 |

| Kind | Commanded m/s | Legs | Mean m/s | Cruise m/s | Climb rate m/s | Worst overshoot m | Worst sideways m |
|---|---|---|---|---|---|---|---|
| level | 10 | 2 | 8.69 | 9.58 | -0.03 | 5.86 | 1.63 |
| level | 12 | 2 | 10.27 | 11.30 | -0.05 | 7.49 | 1.64 |
| level | 14 | 2 | 11.51 | 13.09 | 0.00 | 9.94 | 1.80 |
| climb | 10 | 1 | 5.42 | 6.31 | 6.28 | 2.84 | 1.25 |
| climb | 12 | 1 | 5.68 | 6.46 | 6.41 | 2.67 | 2.09 |
| climb | 14 | 1 | 3.12 | 7.02 | 6.63 | 2.74 | 6.63 |
| descent | 10 | 1 | 4.40 | 5.63 | -5.61 | 1.92 | 0.36 |
| descent | 12 | 1 | 4.78 | 6.13 | -6.05 | 2.57 | 1.08 |
| descent | 14 | 1 | 5.25 | 6.68 | -6.32 | 3.00 | 1.71 |
| slant up | 10 | 1 | 8.76 | 9.71 | 1.78 | 5.82 | 0.51 |
| slant up | 12 | 1 | 10.21 | 11.40 | 2.12 | 8.35 | 0.65 |
| slant up | 14 | 1 | 11.47 | 13.29 | 2.47 | 11.14 | 0.73 |
| slant down | 10 | 1 | 8.76 | 9.57 | -1.75 | 5.25 | 0.94 |
| slant down | 12 | 1 | 10.13 | 11.52 | -1.98 | 7.19 | 1.20 |
| slant down | 14 | 1 | 11.40 | 13.05 | -2.17 | 9.32 | 2.11 |

Position samples: 3044 at 20 Hz, 0 failed.
Worst overshoot on any leg: 11.14 m; the routes' sideways clearance is 2 m — **over the clearance**.
Contacts with anything but the ground: 0.

**Speed test: MEASURED** — every skill succeeded and nothing was touched but the ground.

