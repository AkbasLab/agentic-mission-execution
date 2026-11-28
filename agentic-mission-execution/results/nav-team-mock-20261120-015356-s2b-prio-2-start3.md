# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-20T01:53:53, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone1 at 0.75 s, Drone2 at 2.96 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 27 | 7 | 20 | 297 |
| P02 | 24 | 3 | 21 | 296 |
| P04 | 5 | 2 | 3 | 226 |
| P05 | 10 | 8 | 2 | 317 |
| P07 | 13 | 11 | 2 | 338 |
| P09 | 12 | 8 | 4 | 360 |
| P10 | 13 | 10 | 3 | 264 |
| P12 | 7 | 5 | 2 | 360 |
| P13 | 11 | 7 | 4 | 360 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 6552 | 26.0 | 1 | 85 | 0 | 0 | 84 | 61 at 5 m/s |
| Drone2 | 6677 | 24.7 | 1 | 79 | 0 | 0 | 78 | 62 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 285. Drones in the air are routed 10 m apart.

## What was said (162 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone1 | team | Drone1 going to P01 |
| 9 | Drone2 | team | Drone2 going to P02 |
| 46 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 56 | Drone1 | team | Drone1 going to P05 |
| 68 | Drone2 | team | Drone2 going to P07 |
| 86 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 108 | Drone2 | team | Drone2 going to P10 |
| 116 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 126 | Drone1 | team | Drone1 going to P07 |
| 126 | Drone2 | team | Drone2 going to P12 |
| 139 | Drone2 | team | Drone2 going to P13 |
| 139 | Drone1 | team | Drone1 going to P10 |
| 157 | Drone1 | team | Drone1 going to P09 |
| 171 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 182 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 186 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 192 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 201 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 202 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 212 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 216 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 222 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 231 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 232 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 242 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 246 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 252 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 261 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 262 | Drone1 | team | Drone1 going to P10 |
| 276 | Drone2 | team | Drone2 going to P09 |
| 284 | Drone2 | team | Drone2 going to P13 |
| 287 | Drone1 | team | Drone1 going to P12 |
| 293 | Drone2 | team | Drone2 going to P01 |
| 300 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone2 |
| 310 | Drone1 | team | Drone1 going to P13 |
| 342 | Drone1 | team | Drone1 going to P09 |
| 343 | Drone2 | team | Drone2 going to P02 |
| 350 | Drone1 | team | Drone1 going to P07 |
| 363 | Drone2 | team | Drone2 going to P01 |
| 383 | Drone2 | team | Drone2 going to P02 |
| 390 | Drone1 | team | Drone1 going to P05 |
| 403 | Drone1 | team | Drone1 going to P01 |
| 403 | Drone2 | team | Drone2 going to P09 |
| 428 | Drone2 | team | Drone2 going to P13 |
| 433 | Drone1 | team | Drone1 going to P02 |
| 437 | Drone2 | team | Drone2 going to P09 |
| 445 | Drone2 | team | Drone2 going to P10 |
| 453 | Drone1 | team | Drone1 going to P07 |
| 470 | Drone2 | team | Drone2 going to P12 |
| 483 | Drone2 | team | Drone2 going to P13 |
| 494 | Drone1 | team | Drone1 going to P10 |
| 512 | Drone1 | team | Drone1 going to P07 |
| 515 | Drone2 | team | Drone2 going to P09 |
| 523 | Drone2 | team | Drone2 going to P10 |
| 530 | Drone1 | team | Drone1 going to P01 |
| 548 | Drone2 | team | Drone2 going to P07 |
| 565 | Drone1 | team | Drone1 going to P02 |
| 566 | Drone2 | team | Drone2 going to P05 |
| 579 | Drone2 | team | Drone2 going to P01 |
| 585 | Drone1 | team | Drone1 holding at P02 to avoid Drone2 |
| 595 | Drone1 | team | Drone1 going to P05 |
| 609 | Drone2 | team | Drone2 going to P02 |
| 629 | Drone2 | team | Drone2 going to P01 |
| 633 | Drone1 | team | Drone1 going to P07 |
| 646 | Drone1 | team | Drone1 going to P10 |
| 649 | Drone2 | team | Drone2 going to P02 |
| 664 | Drone1 | team | Drone1 going to P07 |
| 669 | Drone2 | team | Drone2 going to P01 |
| 682 | Drone1 | team | Drone1 going to P10 |
| 689 | Drone2 | team | Drone2 going to P02 |
| 700 | Drone1 | team | Drone1 going to P01 to fulfill priority |
| 709 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 739 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 740 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 750 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 760 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 769 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 770 | Drone1 | team | Drone1 going to P05 |
| 799 | Drone2 | team | Drone2 going to P01 to fulfill priority |
| 800 | Drone1 | team | Drone1 going to P07 |
| 813 | Drone1 | team | Drone1 going to P10 |
| 819 | Drone2 | team | Drone2 going to P02 to fulfill priority |
| 831 | Drone1 | team | Drone1 going to P12 |
| 839 | Drone2 | team | Drone2 going to P01 to fulfill priority |
| 843 | Drone1 | team | Drone1 going to P13 |
| 859 | Drone2 | team | Drone2 going to P02 to fulfill priority |
| 875 | Drone1 | team | Drone1 going to P09 |
| 879 | Drone2 | team | Drone2 going to P01 to fulfill priority |
| 884 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 894 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 899 | Drone2 | team | Drone2 going to P02 to fulfill priority |
| 904 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 914 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 919 | Drone2 | team | Drone2 going to P01 to fulfill priority |
| 924 | Drone1 | team | Drone1 going to P13 |
| 932 | Drone1 | team | Drone1 going to P09 |
| 939 | Drone2 | team | Drone2 going to P02 to fulfill priority |
| 941 | Drone1 | team | Drone1 going to P10 |
| 959 | Drone2 | team | Drone2 going to P01 to fulfill priority |
| 966 | Drone1 | team | Drone1 going to P07 |
| 979 | Drone2 | team | Drone2 going to P02 to fulfill priority |
| 984 | Drone1 | team | Drone1 going to P05 |
| 997 | Drone1 | team | Drone1 going to P01 |
| 999 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1027 | Drone1 | team | Drone1 going to P04 |
| 1029 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1039 | Drone2 | team | Drone2 going to P01 to fulfill priority |
| 1045 | Drone1 | team | Drone1 going to P05 |
| 1058 | Drone1 | team | Drone1 going to P07 |
| 1059 | Drone2 | team | Drone2 going to P02 to fulfill priority |
| 1071 | Drone1 | team | Drone1 going to P05 |
| 1079 | Drone2 | team | Drone2 going to P01 to fulfill priority |
| 1084 | Drone1 | team | Drone1 going to P07 |
| 1097 | Drone1 | team | Drone1 going to P10 |
| 1099 | Drone2 | team | Drone2 going to P02 to fulfill priority |
| 1115 | Drone1 | team | Drone1 going to P12 |
| 1119 | Drone2 | team | Drone2 going to P01 to fulfill priority |
| 1127 | Drone1 | team | Drone1 going to P13 |
| 1139 | Drone2 | team | Drone2 going to P02 to fulfill priority |
| 1159 | Drone1 | team | Drone1 going to P09 |
| 1159 | Drone2 | team | Drone2 going to P01 to fulfill priority |
| 1168 | Drone1 | team | Drone1 going to P13 |
| 1176 | Drone1 | team | Drone1 going to P02 |
| 1179 | Drone2 | team | Drone2 going to P04 to fulfill priority |
| 1197 | Drone2 | team | Drone2 going to P01 to fulfill priority |
| 1209 | Drone1 | team | Drone1 holding at P02 to avoid Drone2 |
| 1215 | Drone2 | team | Drone2 going to P04 to fulfill priority |
| 1229 | Drone1 | team | Drone1 going to P01 |
| 1233 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 |
| 1243 | Drone2 | team | Drone2 going to P02 to fulfill priority |
| 1249 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 |
| 1268 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1269 | Drone1 | team | Drone1 going to P04 |
| 1278 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1287 | Drone1 | team | Drone1 going to P05 |
| 1288 | Drone2 | team | Drone2 going to P01 to fulfill priority |
| 1300 | Drone1 | team | Drone1 going to P07 |
| 1308 | Drone2 | team | Drone2 going to P02 to fulfill priority |
| 1313 | Drone1 | team | Drone1 going to P09 |
| 1328 | Drone2 | team | Drone2 going to P01 to fulfill priority |
| 1348 | Drone2 | team | Drone2 going to P02 to fulfill priority |
| 1354 | Drone1 | team | Drone1 going to P10 |
| 1368 | Drone2 | team | Drone2 going to P01 to fulfill priority |
| 1379 | Drone1 | team | Drone1 going to P12 |
| 1388 | Drone2 | team | Drone2 going to P02 to fulfill priority |
| 1391 | Drone1 | team | Drone1 going to P13 |
| 1408 | Drone2 | team | Drone2 going to P01 to fulfill priority |
| 1423 | Drone1 | team | Drone1 going to P09 |
| 1428 | Drone2 | team | Drone2 going to P02 to fulfill priority |
| 1432 | Drone1 | team | Drone1 going to P10 |
| 1448 | Drone2 | team | Drone2 going to P01 to fulfill priority |
| 1457 | Drone1 | team | Drone1 going to P12 |
| 1468 | Drone2 | team | Drone2 going to P02 to fulfill priority |
| 1469 | Drone1 | team | Drone1 going to P13 |
| 1488 | Drone2 | team | Drone2 going to P04 to fulfill priority |
| 1501 | Drone1 | team | Drone1 going to P01 to fulfill priority |
| 1513 | Drone2 | team | Drone2 going to P05 to fulfill priority |
| 1526 | Drone2 | team | Drone2 going to P02 to fulfill priority |
| 1552 | Drone1 | team | Drone1 going home to land and report |
| 1564 | Drone2 | team | Drone2 going home to land and report |
| 1744 | Drone2 | command | Drone2 reporting: patrol completed |
| 1896 | Drone1 | command | Drone1 reporting: patrol mission completed |

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 297.2 s before the order, 98.7 s after it (22 visits after)
  - P02: longest wait 295.6 s before the order, 130.0 s after it (19 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 44.6 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1895 s, Drone2 1741 s

## Reports to Command (2)

- 1744 s, Drone2: Drone2 reporting: patrol completed
- 1896 s, Drone1: Drone1 reporting: patrol mission completed

The model was asked 201 times: 2000.9 s in all, median 10.89 s, longest 12.80 s; 1269596 tokens, the largest single choice 13819. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1896 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.9 m in the air, all landed on their pads.
