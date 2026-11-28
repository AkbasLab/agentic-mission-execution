# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-20T00:28:33, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone2 at 2.85 s, Drone1 at 4.11 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 28 | 6 | 22 | 165 |
| P02 | 27 | 9 | 18 | 154 |
| P04 | 3 | 1 | 2 | 440 |
| P05 | 8 | 6 | 2 | 427 |
| P07 | 19 | 11 | 8 | 414 |
| P09 | 8 | 6 | 2 | 830 |
| P10 | 20 | 12 | 8 | 185 |
| P12 | 8 | 5 | 3 | 495 |
| P13 | 7 | 5 | 2 | 881 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 7076 | 24.0 | 1 | 77 | 0 | 0 | 76 | 62 at 5 m/s |
| Drone2 | 7500 | 21.5 | 1 | 79 | 0 | 0 | 75 | 68 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 273. Drones in the air are routed 10 m apart.

## What was said (151 messages)

| At s | From | To | Text |
|---|---|---|---|
| 9 | Drone2 | team | Drone2 going to P01 |
| 20 | Drone1 | team | Drone1 going to P05 |
| 49 | Drone2 | team | Drone2 going to P02 |
| 49 | Drone1 | team | Drone1 going to P07 |
| 62 | Drone1 | team | Drone1 going to P10 |
| 69 | Drone2 | team | Drone2 going to P09 |
| 80 | Drone1 | team | Drone1 going to P12 |
| 93 | Drone1 | team | Drone1 going to P13 |
| 124 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 125 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 134 | Drone2 | team | Drone2 going to P10 |
| 135 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 145 | Drone1 | team | Drone1 going to P09 |
| 153 | Drone1 | team | Drone1 going to P01 |
| 159 | Drone2 | team | Drone2 going to P07 |
| 177 | Drone2 | team | Drone2 going to P12 |
| 195 | Drone1 | team | Drone1 going to P02 |
| 197 | Drone2 | team | Drone2 going to P13 |
| 215 | Drone1 | team | Drone1 going to P05 |
| 229 | Drone2 | team | Drone2 going to P09 |
| 237 | Drone2 | team | Drone2 going to P10 |
| 253 | Drone1 | team | Drone1 going to P07 |
| 262 | Drone2 | team | Drone2 going to P12 |
| 266 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 275 | Drone2 | team | Drone2 going to P13 |
| 276 | Drone1 | team | Drone1 going to P10 |
| 294 | Drone1 | team | Drone1 going to P07 |
| 307 | Drone2 | team | Drone2 going to P01 |
| 312 | Drone1 | team | Drone1 going to P02 |
| 354 | Drone1 | team | Drone1 going to P05 |
| 357 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 367 | Drone2 | team | Drone2 going to P02 |
| 387 | Drone2 | team | Drone2 going to P07 |
| 391 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 401 | Drone1 | team | Drone1 going to P09 |
| 428 | Drone2 | team | Drone2 going to P10 |
| 446 | Drone2 | team | Drone2 going to P07 |
| 447 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 457 | Drone1 | team | Drone1 going to P13 |
| 464 | Drone2 | team | Drone2 going to P10 |
| 466 | Drone1 | team | Drone1 going to P12 |
| 482 | Drone2 | team | Drone2 going to P01 |
| 498 | Drone1 | team | Drone1 going to P10 |
| 510 | Drone1 | team | Drone1 going to P07 |
| 522 | Drone2 | team | Drone2 going to P02 |
| 528 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 538 | Drone1 | team | Drone1 going to P01 |
| 542 | Drone2 | team | Drone2 going to P05 |
| 574 | Drone1 | team | Drone1 going to P02 |
| 579 | Drone2 | team | Drone2 going to P07 |
| 592 | Drone2 | team | Drone2 going to P10 |
| 594 | Drone1 | team | Drone1 going to P05 |
| 610 | Drone2 | team | Drone2 going to P07 |
| 628 | Drone2 | team | Drone2 going to P01 |
| 631 | Drone1 | team | Drone1 going to P02 |
| 664 | Drone2 | team | Drone2 going to P05 |
| 669 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 679 | Drone1 | team | Drone1 going to P01 |
| 694 | Drone2 | team | Drone2 going to P07 |
| 699 | Drone1 | team | Drone1 going to P02 |
| 707 | Drone2 | team | Drone2 going to P10 |
| 719 | Drone1 | team | Drone1 going to P01 |
| 725 | Drone2 | team | Drone2 going to P07 |
| 739 | Drone1 | team | Drone1 going to P02 |
| 743 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 753 | Drone2 | team | Drone2 going to P10 |
| 759 | Drone1 | team | Drone1 going to P01 |
| 771 | Drone2 | team | Drone2 going to P07 |
| 779 | Drone1 | team | Drone1 going to P02 |
| 789 | Drone2 | team | Drone2 going to P10 |
| 799 | Drone1 | team | Drone1 going to P01 |
| 807 | Drone2 | team | Drone2 going to P12 |
| 819 | Drone1 | team | Drone1 going to P02 |
| 819 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone1 |
| 829 | Drone2 | team | Drone2 going to P01 |
| 839 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 869 | Drone1 | team | Drone1 going to P05 |
| 880 | Drone2 | team | Drone2 going to P02 |
| 900 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 906 | Drone1 | team | Drone1 going to P07 |
| 919 | Drone1 | team | Drone1 going to P10 |
| 920 | Drone2 | team | Drone2 going to P02 |
| 937 | Drone1 | team | Drone1 going to P07 |
| 940 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 955 | Drone1 | team | Drone1 going to P10 |
| 960 | Drone2 | team | Drone2 going to P02 |
| 973 | Drone1 | team | Drone1 going to P07 |
| 980 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 991 | Drone1 | team | Drone1 going to P10 |
| 1000 | Drone2 | team | Drone2 going to P02 |
| 1009 | Drone1 | team | Drone1 going to P07 |
| 1020 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 1027 | Drone1 | team | Drone1 going to P10 |
| 1040 | Drone2 | team | Drone2 going to P02 |
| 1045 | Drone1 | team | Drone1 going to P07 |
| 1060 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 1063 | Drone1 | team | Drone1 going to P10 |
| 1080 | Drone2 | team | Drone2 going to P02 |
| 1081 | Drone1 | team | Drone1 going to P07 |
| 1099 | Drone1 | team | Drone1 going to P10 |
| 1100 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 1117 | Drone1 | team | Drone1 going to P02 |
| 1120 | Drone2 | team | Drone2 going to P04 |
| 1138 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 1155 | Drone1 | team | Drone1 holding at P02 to avoid Drone2 |
| 1156 | Drone2 | team | Drone2 going to P04 |
| 1165 | Drone1 | team | Drone1 holding at P02 to avoid Drone2 |
| 1174 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 1175 | Drone1 | team | Drone1 holding at P02 to avoid Drone2 |
| 1185 | Drone1 | team | Drone1 going to P04 |
| 1192 | Drone2 | team | Drone2 holding at P01 to avoid Drone1 |
| 1202 | Drone2 | team | Drone2 going to P02 to fulfill priority visit |
| 1210 | Drone1 | team | Drone1 going to P05 |
| 1222 | Drone2 | team | Drone2 going to P01 |
| 1223 | Drone1 | team | Drone1 going to P07 |
| 1236 | Drone1 | team | Drone1 going to P09 |
| 1242 | Drone2 | team | Drone2 going to P02 |
| 1262 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 1277 | Drone1 | team | Drone1 going to P10 |
| 1282 | Drone2 | team | Drone2 going to P02 |
| 1302 | Drone2 | team | Drone2 going to P01 |
| 1302 | Drone1 | team | Drone1 going to P12 |
| 1315 | Drone1 | team | Drone1 going to P13 |
| 1322 | Drone2 | team | Drone2 going to P02 to fulfill priority visit |
| 1342 | Drone2 | team | Drone2 going to P01 to fulfill priority visit |
| 1347 | Drone1 | team | Drone1 going to P09 |
| 1355 | Drone1 | team | Drone1 going to P10 |
| 1362 | Drone2 | team | Drone2 going to P02 |
| 1380 | Drone1 | team | Drone1 going to P12 |
| 1382 | Drone2 | team | Drone2 going to P01 |
| 1393 | Drone1 | team | Drone1 going to P13 |
| 1402 | Drone2 | team | Drone2 going to P02 |
| 1422 | Drone2 | team | Drone2 going to P01 |
| 1425 | Drone1 | team | Drone1 holding at P13 due to Drone2 proximity |
| 1435 | Drone1 | team | Drone1 going to P09 |
| 1442 | Drone2 | team | Drone2 going to P02 |
| 1443 | Drone1 | team | Drone1 going to P10 |
| 1462 | Drone2 | team | Drone2 going to P01 |
| 1468 | Drone1 | team | Drone1 going to P12 |
| 1481 | Drone1 | team | Drone1 going to P13 |
| 1482 | Drone2 | team | Drone2 going to P02 |
| 1502 | Drone2 | team | Drone2 going to P01 before returning home due to low battery |
| 1513 | Drone1 | team | Drone1 going to P09 before returning home due to low battery |
| 1521 | Drone1 | team | Drone1 returning home to charge due to low battery |
| 1537 | Drone2 | team | Drone2 going to P02 before returning home due to low battery |
| 1557 | Drone2 | team | Drone2 going to P01 before returning home due to low battery |
| 1577 | Drone2 | team | Drone2 returning home to charge due to low battery |
| 1595 | Drone1 | team | Drone1 is charging its battery at home. |
| 1620 | Drone2 | team | Drone2 is charging its battery at home. |
| 1715 | Drone1 | command | Drone1 reporting: the patrol is complete. |
| 1920 | Drone2 | command | Drone2 reporting: patrol mission complete. |

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 164.8 s before the order, 73.3 s after it (23 visits after)
  - P02: longest wait 154.5 s before the order, 93.3 s after it (21 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 137.7 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1711 s, Drone2 1918 s

## Reports to Command (2)

- 1715 s, Drone1: Drone1 reporting: the patrol is complete.
- 1920 s, Drone2: Drone2 reporting: patrol mission complete.

The model was asked 178 times: 1850.6 s in all, median 11.11 s, longest 13.73 s; 1127626 tokens, the largest single choice 13892. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1920 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
