# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-20T00:28:33, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 24 | 10 | 14 | 156 |
| P02 | 22 | 10 | 12 | 136 |
| P04 | 5 | 4 | 1 | 404 |
| P05 | 9 | 4 | 5 | 390 |
| P07 | 11 | 5 | 6 | 403 |
| P09 | 11 | 6 | 5 | 517 |
| P10 | 11 | 6 | 5 | 487 |
| P12 | 7 | 5 | 2 | 859 |
| P13 | 10 | 6 | 4 | 595 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 6323 | 27.8 | 2 | 78 | 0 | 0 | 79 | 57 at 5 m/s |
| Drone2 | 6208 | 28.0 | 1 | 68 | 0 | 0 | 67 | 54 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 3 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 261. Drones in the air are routed 10 m apart.

## What was said (146 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 6 | Drone2 | team | Drone2 going to P01 |
| 16 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 26 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 36 | Drone1 | team | Drone1 going to P05 |
| 46 | Drone2 | team | Drone2 going to P02 |
| 65 | Drone1 | team | Drone1 going to P07 |
| 66 | Drone2 | team | Drone2 going to P09 |
| 78 | Drone1 | team | Drone1 going to P10 |
| 91 | Drone2 | team | Drone2 going to P13 |
| 96 | Drone1 | team | Drone1 going to P12 |
| 108 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 118 | Drone1 | team | Drone1 going to P13 |
| 131 | Drone2 | team | Drone2 going to P02 |
| 150 | Drone1 | team | Drone1 going to P09 |
| 151 | Drone2 | team | Drone2 going to P05 |
| 159 | Drone1 | team | Drone1 going to P13 |
| 168 | Drone1 | team | Drone1 going to P01 |
| 189 | Drone2 | team | Drone2 going to P07 |
| 202 | Drone2 | team | Drone2 going to P10 |
| 218 | Drone1 | team | Drone1 going to P02 |
| 220 | Drone2 | team | Drone2 going to P12 |
| 232 | Drone2 | team | Drone2 going to P13 |
| 238 | Drone1 | team | Drone1 going to P05 |
| 264 | Drone2 | team | Drone2 going to P09 |
| 273 | Drone2 | team | Drone2 going to P01 |
| 276 | Drone1 | team | Drone1 going to P07 |
| 288 | Drone1 | team | Drone1 going to P10 |
| 306 | Drone1 | team | Drone1 going to P12 |
| 315 | Drone2 | team | Drone2 going to P02 |
| 319 | Drone1 | team | Drone1 going to P13 |
| 335 | Drone2 | team | Drone2 going to P05 |
| 351 | Drone1 | team | Drone1 going to P09 |
| 360 | Drone1 | team | Drone1 going to P01 |
| 372 | Drone2 | team | Drone2 going to P07 |
| 385 | Drone2 | team | Drone2 going to P10 |
| 402 | Drone1 | team | Drone1 going to P02 |
| 403 | Drone2 | team | Drone2 going to P12 |
| 416 | Drone2 | team | Drone2 going to P13 |
| 422 | Drone1 | team | Drone1 going to P07 |
| 448 | Drone2 | team | Drone2 going to P09 |
| 456 | Drone2 | team | Drone2 going to P01 |
| 462 | Drone1 | team | Drone1 going to P10 |
| 480 | Drone1 | team | Drone1 going to P12 |
| 492 | Drone1 | team | Drone1 going to P13 |
| 498 | Drone2 | team | Drone2 going to P02 |
| 518 | Drone2 | team | Drone2 going to P05 |
| 524 | Drone1 | team | Drone1 going to P09 |
| 533 | Drone1 | team | Drone1 going to P01 |
| 556 | Drone2 | team | Drone2 going to P07 |
| 569 | Drone2 | team | Drone2 going to P10 |
| 575 | Drone1 | team | Drone1 going to P02 |
| 587 | Drone2 | team | Drone2 going to P07 |
| 595 | Drone1 | team | Drone1 going to P05 |
| 605 | Drone2 | team | Drone2 going to P10 |
| 623 | Drone2 | team | Drone2 going to P07 |
| 632 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 641 | Drone2 | team | Drone2 going to P01 |
| 648 | Drone1 | team | Drone1 going to P02 |
| 676 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 685 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 700 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 706 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 715 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 730 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 736 | Drone2 | team | Drone2 going to P09 |
| 745 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 760 | Drone1 | team | Drone1 going to P01 |
| 780 | Drone1 | team | Drone1 going to P02 |
| 780 | Drone2 | team | Drone2 going to P13 |
| 789 | Drone2 | team | Drone2 going to P09 |
| 797 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 800 | Drone1 | team | Drone1 going to P01 |
| 820 | Drone1 | team | Drone1 going to P02 |
| 827 | Drone2 | team | Drone2 going to P10 |
| 840 | Drone1 | team | Drone1 going to P01 for priority visit |
| 852 | Drone2 | team | Drone2 going to P07 |
| 860 | Drone1 | team | Drone1 going to P02 |
| 870 | Drone2 | team | Drone2 going to P05 |
| 880 | Drone1 | team | Drone1 going to P01 for priority visit |
| 883 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 900 | Drone1 | team | Drone1 going to P02 |
| 913 | Drone2 | team | Drone2 going to P01 |
| 920 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 943 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 950 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 973 | Drone2 | team | Drone2 going to P05 |
| 980 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1003 | Drone2 | team | Drone2 going to P04 |
| 1010 | Drone1 | team | Drone1 going to P01 |
| 1016 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 |
| 1030 | Drone1 | team | Drone1 going to P02 |
| 1046 | Drone2 | team | Drone2 going to P01 |
| 1050 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1064 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1080 | Drone1 | team | Drone1 going to P04 |
| 1094 | Drone2 | team | Drone2 going to P02 |
| 1105 | Drone1 | team | Drone1 going to P01 |
| 1114 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1123 | Drone1 | team | Drone1 going to P04 |
| 1141 | Drone1 | team | Drone1 going to P01 |
| 1144 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1159 | Drone1 | team | Drone1 going to P04 |
| 1174 | Drone2 | team | Drone2 going to P01 |
| 1177 | Drone1 | team | Drone1 holding at P04 to avoid collision with Drone2 |
| 1187 | Drone1 | team | Drone1 going to P02 |
| 1194 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1212 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1222 | Drone1 | team | Drone1 going to P04 |
| 1224 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1247 | Drone1 | team | Drone1 going to P05 |
| 1254 | Drone2 | team | Drone2 going to P02 |
| 1260 | Drone1 | team | Drone1 going to P07 |
| 1273 | Drone1 | team | Drone1 going to P09 |
| 1274 | Drone2 | team | Drone2 going to P01 |
| 1294 | Drone2 | team | Drone2 going to P02 |
| 1314 | Drone1 | team | Drone1 going to P10 |
| 1314 | Drone2 | team | Drone2 going to P01 |
| 1334 | Drone2 | team | Drone2 going to P02 |
| 1339 | Drone1 | team | Drone1 going to P12 |
| 1352 | Drone1 | team | Drone1 going to P13 |
| 1354 | Drone2 | team | Drone2 going to P01 |
| 1374 | Drone2 | team | Drone2 going to P02 |
| 1384 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 1394 | Drone1 | team | Drone1 going to P09 |
| 1394 | Drone2 | team | Drone2 going to P01 |
| 1402 | Drone1 | team | Drone1 going to P10 |
| 1414 | Drone2 | team | Drone2 going to P02 |
| 1427 | Drone1 | team | Drone1 going to P12 |
| 1434 | Drone2 | team | Drone2 going to P01 |
| 1440 | Drone1 | team | Drone1 going to P13 |
| 1454 | Drone2 | team | Drone2 going to P02 |
| 1472 | Drone1 | team | Drone1 going to P09 |
| 1474 | Drone2 | team | Drone2 going to P01 |
| 1480 | Drone1 | team | Drone1 going to P10 |
| 1494 | Drone2 | team | Drone2 going to P02 |
| 1505 | Drone1 | team | Drone1 going to P07 |
| 1514 | Drone2 | team | Drone2 returning home to land and report |
| 1523 | Drone1 | team | Drone1 returning home to land and report |
| 1564 | Drone1 | team | Drone1 taking off to return home and land |
| 1570 | Drone1 | team | Drone1 landing at home |
| 1573 | Drone1 | team | Drone1 returning home to charge and land |
| 1574 | Drone2 | team | Drone2 charging at home before finishing the mission |
| 1873 | Drone1 | team | Drone1 finished the mission and is landing at home |
| 1873 | Drone1 | command | Drone1 finished the mission and is landing at home |
| 1874 | Drone2 | command | Drone2 finished the mission and is landing at home |

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 96.6 s before the order, 156.1 s after it (17 visits after)
  - P02: longest wait 96.6 s before the order, 136.0 s after it (15 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 15.6 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1873 s, Drone2 1874 s

## Reports to Command (2)

- 1873 s, Drone1: Drone1 finished the mission and is landing at home
- 1874 s, Drone2: Drone2 finished the mission and is landing at home

The model was asked 176 times: 1722.6 s in all, median 10.64 s, longest 12.87 s; 1109742 tokens, the largest single choice 13801. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1874 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
