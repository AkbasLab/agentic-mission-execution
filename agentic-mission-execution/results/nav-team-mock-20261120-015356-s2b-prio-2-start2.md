# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-20T01:53:53, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.46 s, Drone1 at 1.91 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 30 | 9 | 21 | 162 |
| P02 | 27 | 10 | 17 | 172 |
| P04 | 7 | 2 | 5 | 145 |
| P05 | 8 | 6 | 2 | 399 |
| P07 | 17 | 13 | 4 | 240 |
| P09 | 8 | 5 | 3 | 611 |
| P10 | 18 | 13 | 5 | 222 |
| P12 | 8 | 5 | 3 | 611 |
| P13 | 8 | 5 | 3 | 611 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 7135 | 24.6 | 1 | 78 | 0 | 0 | 77 | 68 at 5 m/s |
| Drone2 | 6828 | 24.2 | 1 | 79 | 0 | 0 | 78 | 64 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 4 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 264. Drones in the air are routed 10 m apart.

## What was said (155 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone2 | team | Drone2 going to P01 |
| 18 | Drone1 | team | Drone1 going to P05 |
| 46 | Drone2 | team | Drone2 going to P02 |
| 47 | Drone1 | team | Drone1 going to P07 |
| 60 | Drone1 | team | Drone1 going to P10 |
| 66 | Drone2 | team | Drone2 going to P09 |
| 78 | Drone1 | team | Drone1 going to P12 |
| 90 | Drone1 | team | Drone1 going to P13 |
| 121 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 122 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 131 | Drone2 | team | Drone2 going to P10 |
| 132 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 142 | Drone1 | team | Drone1 going to P09 |
| 151 | Drone1 | team | Drone1 going to P01 |
| 156 | Drone2 | team | Drone2 going to P07 |
| 174 | Drone2 | team | Drone2 going to P12 |
| 193 | Drone1 | team | Drone1 going to P02 |
| 194 | Drone2 | team | Drone2 going to P13 |
| 213 | Drone1 | team | Drone1 going to P05 |
| 226 | Drone2 | team | Drone2 going to P09 |
| 235 | Drone2 | team | Drone2 going to P10 |
| 250 | Drone1 | team | Drone1 going to P07 |
| 260 | Drone2 | team | Drone2 going to P12 |
| 263 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 272 | Drone2 | team | Drone2 going to P13 |
| 273 | Drone1 | team | Drone1 going to P10 |
| 291 | Drone1 | team | Drone1 going to P12 |
| 304 | Drone1 | team | Drone1 going to P10 instead of P13, due to Drone2's proximity |
| 304 | Drone2 | team | Drone2 going to P01 |
| 316 | Drone1 | team | Drone1 going to P07 |
| 334 | Drone1 | team | Drone1 going to P05 |
| 347 | Drone1 | team | Drone1 going to P02 |
| 355 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 365 | Drone2 | team | Drone2 going to P05 |
| 385 | Drone1 | team | Drone1 going to P01 |
| 395 | Drone2 | team | Drone2 going to P07 |
| 405 | Drone1 | team | Drone1 going to P09 |
| 408 | Drone2 | team | Drone2 going to P10 |
| 426 | Drone2 | team | Drone2 going to P07 |
| 444 | Drone2 | team | Drone2 going to P10 |
| 449 | Drone1 | team | Drone1 going to P13 |
| 457 | Drone1 | team | Drone1 going to P12 |
| 462 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone1 |
| 489 | Drone1 | team | Drone1 going to P01 |
| 492 | Drone2 | team | Drone2 going to P02 |
| 530 | Drone2 | team | Drone2 going to P05 |
| 540 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 550 | Drone1 | team | Drone1 going to P02 |
| 567 | Drone2 | team | Drone2 going to P07 |
| 570 | Drone1 | team | Drone1 going to P01 |
| 580 | Drone2 | team | Drone2 going to P10 |
| 590 | Drone1 | team | Drone1 going to P02 |
| 598 | Drone2 | team | Drone2 going to P12 |
| 610 | Drone1 | team | Drone1 going to P01 |
| 611 | Drone2 | team | Drone2 going to P13 |
| 630 | Drone1 | team | Drone1 going to P02 |
| 643 | Drone2 | team | Drone2 going to P09 |
| 650 | Drone1 | team | Drone1 going to P01 |
| 651 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 670 | Drone1 | team | Drone1 going to P02 |
| 681 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 690 | Drone1 | team | Drone1 going to P01 |
| 710 | Drone1 | team | Drone1 going to P02 |
| 711 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 730 | Drone1 | team | Drone1 going to P01 |
| 741 | Drone2 | team | Drone2 going to P02 |
| 750 | Drone1 | team | Drone1 going to P05 |
| 766 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 780 | Drone1 | team | Drone1 going to P07 |
| 786 | Drone2 | team | Drone2 going to P02 to fulfill priority visit |
| 793 | Drone1 | team | Drone1 going to P10 |
| 806 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 811 | Drone1 | team | Drone1 going to P07 |
| 826 | Drone2 | team | Drone2 going to P02 to fulfill priority visit |
| 829 | Drone1 | team | Drone1 going to P10 |
| 846 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 847 | Drone1 | team | Drone1 going to P07 |
| 865 | Drone1 | team | Drone1 going to P10 |
| 866 | Drone2 | team | Drone2 going to P02 to fulfill priority visit |
| 883 | Drone1 | team | Drone1 going to P07 |
| 886 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 901 | Drone1 | team | Drone1 going to P10 |
| 906 | Drone2 | team | Drone2 going to P02 |
| 919 | Drone1 | team | Drone1 going to P07 |
| 926 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 937 | Drone1 | team | Drone1 going to P10 |
| 946 | Drone2 | team | Drone2 going to P02 |
| 955 | Drone1 | team | Drone1 going to P07 |
| 966 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 973 | Drone1 | team | Drone1 going to P10 |
| 986 | Drone2 | team | Drone2 going to P02 |
| 991 | Drone1 | team | Drone1 going to P07 |
| 1006 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 1009 | Drone1 | team | Drone1 going to P10 |
| 1026 | Drone2 | team | Drone2 going to P02 |
| 1027 | Drone1 | team | Drone1 going to P07 |
| 1045 | Drone1 | team | Drone1 going to P10 |
| 1046 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 1063 | Drone1 | team | Drone1 going to P02 |
| 1066 | Drone2 | team | Drone2 going to P04 |
| 1084 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 1101 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1102 | Drone2 | team | Drone2 going to P04 |
| 1120 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 1121 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1138 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 1141 | Drone1 | team | Drone1 going to P04 |
| 1148 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P04 |
| 1158 | Drone2 | team | Drone2 going to P02 |
| 1166 | Drone1 | team | Drone1 going to P05 |
| 1178 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 1179 | Drone1 | team | Drone1 going to P07 |
| 1192 | Drone1 | team | Drone1 going to P10 |
| 1198 | Drone2 | team | Drone2 going to P02 |
| 1210 | Drone1 | team | Drone1 going to P12 |
| 1218 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 1222 | Drone1 | team | Drone1 going to P13 |
| 1238 | Drone2 | team | Drone2 going to P02 |
| 1254 | Drone1 | team | Drone1 going to P09 to fulfill priority visit |
| 1258 | Drone2 | team | Drone2 going to P01 |
| 1263 | Drone1 | team | Drone1 going to P13 |
| 1271 | Drone1 | team | Drone1 going to P02 to fulfill priority visit |
| 1278 | Drone2 | team | Drone2 going to P04 |
| 1296 | Drone2 | team | Drone2 going to P01 |
| 1304 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1314 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1324 | Drone1 | team | Drone1 going to P04 |
| 1324 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1334 | Drone2 | team | Drone2 going to P02 |
| 1349 | Drone1 | team | Drone1 going to P01 to fulfill priority visit |
| 1354 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1364 | Drone2 | team | Drone2 going to P04 |
| 1367 | Drone1 | team | Drone1 going to P05 |
| 1389 | Drone2 | team | Drone2 going to P01 |
| 1397 | Drone1 | team | Drone1 going to P07 |
| 1407 | Drone2 | team | Drone2 going to P02 |
| 1410 | Drone1 | team | Drone1 going to P10 to fulfill patrol mission |
| 1427 | Drone2 | team | Drone2 going to P01 |
| 1428 | Drone1 | team | Drone1 going to P12 |
| 1440 | Drone1 | team | Drone1 going to P13 to fulfill patrol mission |
| 1447 | Drone2 | team | Drone2 going to P02 |
| 1467 | Drone2 | team | Drone2 going to P01 |
| 1472 | Drone1 | team | Drone1 going to P09 to fulfill patrol mission |
| 1481 | Drone1 | team | Drone1 going to P02 to fulfill priority visit |
| 1487 | Drone2 | team | Drone2 going to P04 |
| 1505 | Drone2 | team | Drone2 going to P01 |
| 1506 | Drone1 | team | Drone1 returning home to land and report |
| 1523 | Drone2 | team | Drone2 going to P02 |
| 1543 | Drone2 | team | Drone2 waiting for Drone1 to clear the route to home |
| 1553 | Drone2 | team | Drone2 going to P01 |
| 1566 | Drone1 | team | Drone1 is going to charge before finishing the mission |
| 1573 | Drone2 | team | Drone2 returning home to land and report |
| 1617 | Drone2 | team | Drone2 is charging before taking off again |
| 1866 | Drone1 | command | Drone1 mission complete: all places visited. |
| 1917 | Drone2 | command | Drone2 reporting: patrol mission completed. |

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 162.0 s before the order, 76.7 s after it (24 visits after)
  - P02: longest wait 172.0 s before the order, 106.7 s after it (22 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 84.3 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1864 s, Drone2 1916 s

## Reports to Command (2)

- 1866 s, Drone1: Drone1 mission complete: all places visited.
- 1917 s, Drone2: Drone2 reporting: patrol mission completed.

The model was asked 179 times: 1842.3 s in all, median 10.89 s, longest 13.08 s; 1134677 tokens, the largest single choice 13861. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1917 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
