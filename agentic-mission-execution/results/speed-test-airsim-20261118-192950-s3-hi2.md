# Speed test — airsim

Run 2026-11-18T19:29:43, `scripts/speed_test.py`. Test line from the pad along 180° to (-60.0, 0.0), 60 m, between 24 m and 39 m; clear by the static-obstacle rule with 15 m to spare past each end. 6 legs at 15 m/s.

| Leg | Commanded m/s | Length m | Climb m | Time s | Mean m/s | Cruise m/s | Climb rate m/s | Overshoot m | Sideways m | Settled within m |
|---|---|---|---|---|---|---|---|---|---|---|
| level | 15 | 60.0 | +0.0 | 5.7 | 10.49 | 12.76 | -1.20 | 15.89 | 2.99 | 15.23 |
| level | 15 | 60.0 | +0.0 | 6.2 | 9.67 | 13.68 | -0.18 | 15.81 | 1.38 | 15.06 |
| climb | 15 | 15.0 | +15.0 | 9.9 | 1.51 | 8.65 | 6.02 | 2.96 | 15.05 | 0.50 |
| descent | 15 | 15.0 | -15.0 | 3.4 | 4.42 | 5.55 | -5.49 | 2.86 | 0.60 | 0.99 |
| slant up | 15 | 61.9 | +15.0 | 5.6 | 10.96 | 14.12 | 3.34 | 17.37 | 0.88 | 17.19 |
| slant down | 15 | 61.9 | -15.0 | 6.6 | 9.34 | 13.82 | -2.81 | 14.21 | 3.72 | 14.12 |

| Kind | Commanded m/s | Legs | Mean m/s | Cruise m/s | Climb rate m/s | Worst overshoot m | Worst sideways m |
|---|---|---|---|---|---|---|---|
| level | 15 | 2 | 10.08 | 13.22 | -0.69 | 15.89 | 2.99 |
| climb | 15 | 1 | 1.51 | 8.65 | 6.02 | 2.96 | 15.05 |
| descent | 15 | 1 | 4.42 | 5.55 | -5.49 | 2.86 | 0.60 |
| slant up | 15 | 1 | 10.96 | 14.12 | 3.34 | 17.37 | 0.88 |
| slant down | 15 | 1 | 9.34 | 13.82 | -2.81 | 14.21 | 3.72 |

Position samples: 1393 at 20 Hz, 0 failed.
Worst overshoot on any leg: 17.37 m; the routes' sideways clearance is 2 m — **over the clearance**.
Contacts with anything but the ground: 0.

**Speed test: MEASURED** — every skill succeeded and nothing was touched but the ground.

