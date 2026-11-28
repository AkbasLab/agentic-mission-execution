# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-26T20:11:51, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `agree` False, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` True.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11861, Drone2 at http://127.0.0.1:11871, Car1 at http://127.0.0.1:11901.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **0**: the agents began Drone1 at 0.2 s, Drone2 at 2.63 s, Car1 at 4.93 s.


**Mission `mixed_patrol_30min`:** You are a team of two drones and one car. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. The drones fly anywhere; the car drives on the roads. Each drone's battery charges only on its own pad at home, so a drone comes home to charge when it needs to, and goes on. Divide the town between you as you see fit. When the time is up, come home -- the drones land, the car parks at its depot -- and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 22 | 9 | 5 | 8 | 190 |
| P02 | 21 | 9 | 5 | 7 | 196 |
| P05 | 17 | 7 | 6 | 4 | 226 |
| P07 | 18 | 6 | 8 | 4 | 203 |
| P09 | 16 | 3 | 4 | 9 | 244 |
| P10 | 18 | 4 | 5 | 9 | 215 |
| P12 | 12 | 4 | 3 | 5 | 290 |
| P13 | 14 | 4 | 3 | 7 | 278 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 5427 | 25.7 | 1 | 53 | 0 | 0 | 51 | 1 at 3 m/s, 46 at 5 m/s |
| Drone2 | 5364 | 25.2 | 1 | 50 | 0 | 0 | 49 | 39 at 5 m/s |
| Car1 | 9725 | — (car) | 0 | 56 | 0 | 0 | 54 | 55 at 8 m/s |

## Teamwork

Of 148 choices of a place, 9 (6 %) were of one a teammate was at or going to, 48 at a height it chose. Words: 154 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 5 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 151. Drones in the air are routed 10 m apart.

## What was said (154 messages)

| At s | From | To | Text |
|---|---|---|---|
| 15 | Car1 | team | Car1 going to P01 |
| 16 | Drone1 | team | Drone1 going to P05, then P07 and P01 |
| 19 | Drone2 | team | Drone2 going to P05, then P07, then P01 |
| 40 | Car1 | team | Car1 going to P02 |
| 58 | Drone1 | team | Drone1 going to P07, then P01 and P09 |
| 66 | Car1 | team | Car1 going to P09 |
| 69 | Drone2 | team | Drone2 holding at P05 for 10 seconds |
| 80 | Drone1 | team | Drone1 going to P10, then P12 and P13 |
| 92 | Car1 | team | Car1 going to P10 |
| 99 | Drone2 | team | Drone2 holding at P05 for 10 seconds |
| 108 | Drone1 | team | Drone1 going to P12, then P13 and P01 |
| 119 | Drone2 | team | Drone2 going to P07, then P01, then P02 |
| 123 | Car1 | team | Car1 going to P13 |
| 131 | Drone1 | team | Drone1 going to P13, then P09 and P01 |
| 142 | Drone2 | team | Drone2 going to P10, then P12, then P01 |
| 151 | Car1 | team | Car1 going to P09 |
| 170 | Drone2 | team | Drone2 going to P12, then P01, then P02 |
| 173 | Drone1 | team | Drone1 going to P01, then P02 and P05 |
| 181 | Car1 | team | Car1 going to P01 |
| 192 | Drone2 | team | Drone2 going to P02, then P05, then P07 |
| 221 | Car1 | team | Car1 going to P05 |
| 231 | Drone1 | team | Drone1 going to P02, then P05 and P07 |
| 253 | Car1 | team | Car1 going to P07 |
| 260 | Drone1 | team | Drone1 going to P01, then P05 and P07 |
| 263 | Drone2 | team | Drone2 holding at P02 for 10 seconds to avoid Drone1 |
| 272 | Car1 | team | Car1 going to P10 |
| 283 | Drone2 | team | Drone2 going to P09, then P13, then P01 |
| 298 | Drone1 | team | Drone1 holding at P01 for 10 seconds to avoid collision with Drone2 |
| 304 | Car1 | team | Car1 going to P13 |
| 318 | Drone2 | team | Drone2 going to P13, then P12, then P10 |
| 318 | Drone1 | team | Drone1 going to P05, then P07 and P10 |
| 332 | Car1 | team | Car1 going to P12 |
| 336 | Drone2 | team | Drone2 going to P01, then P02, then P05 |
| 357 | Drone1 | team | Drone1 going to P07, then P02 and P09 |
| 362 | Car1 | team | Car1 going to P09 |
| 379 | Drone1 | team | Drone1 going to P02, then P05 and P10 |
| 397 | Drone2 | team | Drone2 going to P05, then P07, then P10 |
| 398 | Car1 | team | Car1 going to P07 |
| 429 | Drone1 | team | Drone1 going to P09, then P10 and P12 |
| 437 | Drone2 | team | Drone2 going to P07, then P09, then P10 |
| 444 | Car1 | team | Car1 going to P02 |
| 460 | Drone2 | team | Drone2 going to P10, then P12, then P01 |
| 473 | Drone1 | team | Drone1 holding at P09 for 30 seconds to avoid collision with Drone2 |
| 484 | Car1 | team | Car1 going to P01 |
| 488 | Drone2 | team | Drone2 going to P12, then P13, then P01 |
| 510 | Car1 | team | Car1 going to P02 |
| 510 | Drone2 | team | Drone2 going to P13, then P10, then P07 |
| 513 | Drone1 | team | Drone1 going to P13, then P10 and P07 |
| 531 | Drone1 | team | Drone1 going to P10, then P12 and P01 |
| 536 | Car1 | team | Car1 going to P05 |
| 562 | Drone2 | team | Drone2 holding at P13 for 10 seconds to avoid collision with Drone1 |
| 565 | Drone1 | team | Drone1 going to P12, then P07 and P01 |
| 570 | Car1 | team | Car1 going to P07 |
| 587 | Drone1 | team | Drone1 going to P01, then P02 and P05 |
| 588 | Car1 | team | Car1 going to P09 |
| 592 | Drone2 | team | Drone2 holding at P13 for 30 seconds to avoid collision with Drone1 |
| 632 | Drone2 | team | Drone2 going to P02, then P05, then P07 |
| 634 | Car1 | team | Car1 going to P10 |
| 647 | Drone1 | team | Drone1 going to P05, then P07 and P09 |
| 665 | Car1 | team | Car1 going to P09 |
| 675 | Drone2 | team | Drone2 going to P07, then P09, then P01 |
| 695 | Drone1 | team | Drone1 going to P10, then P09 and P07, avoiding Drone2 at P07 |
| 696 | Car1 | team | Car1 going to P10 |
| 725 | Drone2 | team | Drone2 going to P10 at 38m, then P12, then P01 |
| 727 | Car1 | team | Car1 going to P12 |
| 742 | Drone1 | team | Drone1 holding at P10 for 30 seconds to avoid collision with Drone2 |
| 756 | Drone2 | team | Drone2 going to P13 at 38m, then P12, then P09 |
| 760 | Car1 | team | Car1 going to P13 |
| 782 | Drone1 | team | Drone1 going to P07, then P01 and P02 |
| 790 | Drone2 | team | Drone2 going to P01, then P05, then P07 |
| 791 | Car1 | team | Car1 going to P01 |
| 810 | Drone1 | team | Drone1 going to P02, then P05 and P09 |
| 836 | Car1 | team | Car1 going to P05 |
| 849 | Drone2 | team | Drone2 going to P07, then P09, then P10 |
| 860 | Drone1 | team | Drone1 going to P01, then P09 and P10 |
| 868 | Car1 | team | Car1 going to P01 |
| 888 | Drone1 | team | Drone1 going to P02, then P05 and P09 |
| 895 | Drone2 | team | Drone2 going to P09, then P10, then P12 |
| 900 | Car1 | team | Car1 going to P09 |
| 917 | Drone1 | team | Drone1 going to P05, then P07 and P09 |
| 940 | Car1 | team | Car1 going to P10 |
| 946 | Drone2 | team | Drone2 going to P10, then P12, then P01 |
| 964 | Drone1 | team | Drone1 going to P07, then P09 and P10 |
| 971 | Car1 | team | Car1 going to P13 |
| 986 | Drone1 | team | Drone1 going to P12, then P13 and P09 |
| 991 | Drone2 | team | Drone2 holding at P10 for 10 seconds to avoid collision with Drone1 |
| 999 | Car1 | team | Car1 going to P01 |
| 1011 | Drone2 | team | Drone2 holding at P10 for 10 seconds to avoid collision with Drone1 |
| 1016 | Drone1 | team | Drone1 going to P13, then P09 and P01 |
| 1031 | Drone2 | team | Drone2 going to P07, then P05, then P01 |
| 1045 | Car1 | team | Car1 going to P02 |
| 1058 | Drone1 | team | Drone1 going to P09, then P10 and P01 |
| 1059 | Drone2 | team | Drone2 going to P05, then P01, then P02 |
| 1071 | Car1 | team | Car1 going to P09 |
| 1076 | Drone1 | team | Drone1 going to P10, then P12 and P13 |
| 1082 | Drone2 | team | Drone2 going to P01, then P02, then P07 |
| 1096 | Car1 | team | Car1 going to P13 |
| 1111 | Drone1 | team | Drone1 going to P07, then P05 and P02 |
| 1122 | Drone2 | team | Drone2 going to P02, then P05, then P07 |
| 1127 | Car1 | team | Car1 going to P02 |
| 1139 | Drone1 | team | Drone1 going to P05, then P01 and P09 |
| 1152 | Drone2 | team | Drone2 going to P07, then P01, then P09 |
| 1160 | Car1 | team | Car1 going to P09 |
| 1161 | Drone1 | team | Drone1 going to P01, then P09 and P10 |
| 1185 | Car1 | team | Car1 going to P10 |
| 1198 | Drone1 | team | Drone1 going to P02, then P05 and P07 |
| 1212 | Drone2 | team | Drone2 holding at P07 for 10 seconds to avoid collision with Drone1 |
| 1216 | Car1 | team | Car1 going to P13 |
| 1227 | Drone1 | team | Drone1 going to P01, then P05 and P09 |
| 1232 | Drone2 | team | Drone2 going to P05, then P01, then P09 |
| 1244 | Car1 | team | Car1 going to P10 |
| 1255 | Drone2 | team | Drone2 going to P02, then P01, then P09 |
| 1255 | Drone1 | team | Drone1 going to P02, then P07 and P09 |
| 1272 | Car1 | team | Car1 going to P12 |
| 1284 | Drone1 | team | Drone1 going to P05, then P07 and P09 |
| 1303 | Drone2 | team | Drone2 going to P01, then P07, then P09 |
| 1306 | Car1 | team | Car1 going to P07 |
| 1331 | Drone1 | team | Drone1 going to P02, then P07 and P09 |
| 1333 | Drone2 | team | Drone2 going to P02, then P07, then P09 |
| 1353 | Car1 | team | Car1 going to P05 |
| 1363 | Drone2 | team | Drone2 going to P05, then P07, then P09 |
| 1372 | Car1 | team | Car1 going to P01 |
| 1378 | Drone1 | team | Drone1 going to P09, then P10 and P12 |
| 1404 | Car1 | team | Car1 going to P02 |
| 1410 | Drone2 | team | Drone2 going to P07, then P01, then P09 |
| 1422 | Drone1 | team | Drone1 holding at P09 for 10 seconds to avoid collision with Drone2 |
| 1430 | Car1 | team | Car1 going to P10 |
| 1433 | Drone2 | team | Drone2 going to P10, then P12, then P13 |
| 1442 | Drone1 | team | Drone1 going to P13, then P12 and P10 |
| 1461 | Drone2 | team | Drone2 going to P12, then P01, then P07 |
| 1466 | Drone1 | team | Drone1 going to P12, then P09 and P01 |
| 1469 | Car1 | team | Car1 going to P12 |
| 1484 | Drone2 | team | Drone2 going to P01, then P07, then P09 |
| 1502 | Car1 | team | Car1 going to P13 |
| 1508 | Drone1 | team | Drone1 going to P07, then P05 and P01 |
| 1533 | Car1 | team | Car1 going to P09 |
| 1538 | Drone1 | team | Drone1 going to P05, then P01 and P02 |
| 1544 | Drone2 | team | Drone2 going to P05, then P07, then P09 |
| 1560 | Drone1 | team | Drone1 going to P01, then P02 and P07 |
| 1563 | Car1 | team | Car1 going to P01 |
| 1584 | Drone2 | team | Drone2 going to P07, then P09, then P01 |
| 1597 | Drone1 | team | Drone1 going to P02, then P05 and P09 |
| 1603 | Car1 | team | Car1 going to P02 |
| 1607 | Drone2 | team | Drone2 going to P09, then P10, then P12 |
| 1626 | Drone1 | team | Drone1 going to P01, then P05 and P07 |
| 1629 | Car1 | team | Car1 going to P10 |
| 1654 | Drone1 | team | Drone1 going to P02, then P05 and P07 |
| 1668 | Drone2 | team | Drone2 holding for 30 seconds due to Drone1's proximity |
| 1668 | Car1 | team | Car1 going home |
| 1683 | Drone1 | team | Drone1 going to P01, then home |
| 1708 | Drone2 | team | Drone2 going home to charge |
| 1711 | Drone1 | team | Drone1 going home due to low battery |
| 1765 | Car1 | team | Car1 returning home |
| 1793 | Drone2 | team | Drone2 is going home to charge its battery |

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 1740 s in all, across 3 vehicles.

The model was asked 174 times: 1823.7 s in all, median 11.35 s, longest 43.62 s; 771597 tokens, the largest single choice 14259. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

2103 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
