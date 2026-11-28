# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-20T07:25:17, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 121 | 64 | 57 | 472 |
| P02 | 115 | 59 | 56 | 478 |
| P05 | 102 | 50 | 52 | 519 |
| P07 | 168 | 80 | 88 | 546 |
| P09 | 98 | 49 | 49 | 623 |
| P10 | 156 | 76 | 80 | 533 |
| P12 | 81 | 41 | 40 | 636 |
| P13 | 85 | 39 | 46 | 656 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 56819 | 20.7 | 8 | 541 | 7 | 0 | 540 | 470 at 5 m/s, 1 at 8 m/s |
| Drone2 | 56281 | 20.1 | 8 | 559 | 6 | 0 | 557 | 481 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1656. Drones in the air are routed 10 m apart.

## What was said (1097 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone1 | team | Drone1 going to P01 |
| 6 | Drone2 | team | Drone2 going to P02 |
| 46 | Drone1 | team | Drone1 going to P05 |
| 65 | Drone2 | team | Drone2 going to P07 |
| 76 | Drone1 | team | Drone1 holding due to Drone2 proximity |
| 106 | Drone1 | team | Drone1 holding due to Drone2 proximity |
| 106 | Drone2 | team | Drone2 going to P10 |
| 116 | Drone1 | team | Drone1 holding due to Drone2 proximity |
| 124 | Drone2 | team | Drone2 going to P12 |
| 126 | Drone1 | team | Drone1 going to P09 |
| 136 | Drone2 | team | Drone2 going to P13 |
| 168 | Drone2 | team | Drone2 holding due to Drone1 proximity |
| 172 | Drone1 | team | Drone1 going to P10 |
| 178 | Drone2 | team | Drone2 holding due to Drone1 proximity |
| 188 | Drone2 | team | Drone2 going to P09 |
| 196 | Drone1 | team | Drone1 going to P12 |
| 197 | Drone2 | team | Drone2 going to P13 |
| 205 | Drone2 | team | Drone2 going to P01 |
| 209 | Drone1 | team | Drone1 holding due to Drone2 proximity |
| 219 | Drone1 | team | Drone1 going to P13 |
| 251 | Drone1 | team | Drone1 going to P07 |
| 256 | Drone2 | team | Drone2 going to P02 |
| 276 | Drone2 | team | Drone2 going to P05 |
| 292 | Drone1 | team | Drone1 going to P10 |
| 310 | Drone1 | team | Drone1 going to P07 |
| 313 | Drone2 | team | Drone2 holding due to Drone1 proximity |
| 328 | Drone1 | team | Drone1 going to P10 |
| 333 | Drone2 | team | Drone2 holding due to Drone1 proximity |
| 343 | Drone2 | team | Drone2 going to P07 |
| 346 | Drone1 | team | Drone1 going to P12 |
| 356 | Drone2 | team | Drone2 going to P10 |
| 358 | Drone1 | team | Drone1 going to P13 |
| 374 | Drone2 | team | Drone2 going to P01 |
| 390 | Drone1 | team | Drone1 going to P09 |
| 399 | Drone1 | team | Drone1 going to P10 |
| 414 | Drone2 | team | Drone2 going to P02 |
| 424 | Drone1 | team | Drone1 going to P12 |
| 434 | Drone2 | team | Drone2 going to P05 |
| 436 | Drone1 | team | Drone1 going to P13 |
| 468 | Drone1 | team | Drone1 going to P01 |
| 472 | Drone2 | team | Drone2 going to P07 |
| 485 | Drone2 | team | Drone2 going to P10 |
| 503 | Drone2 | team | Drone2 going to P12 |
| 515 | Drone2 | team | Drone2 going to P13 |
| 519 | Drone1 | team | Drone1 going to P02 |
| 539 | Drone1 | team | Drone1 going to P05 |
| 547 | Drone2 | team | Drone2 going to P09 |
| 556 | Drone2 | team | Drone2 going to P01 |
| 576 | Drone1 | team | Drone1 going to P07 |
| 590 | Drone1 | team | Drone1 going to P10 |
| 598 | Drone2 | team | Drone2 going to P02 |
| 608 | Drone1 | team | Drone1 going to P07 |
| 618 | Drone2 | team | Drone2 going to P05 |
| 626 | Drone1 | team | Drone1 going to P10 |
| 644 | Drone1 | team | Drone1 going to P12 |
| 655 | Drone2 | team | Drone2 going to P07 |
| 656 | Drone1 | team | Drone1 going to P13 |
| 668 | Drone2 | team | Drone2 going to P10 |
| 686 | Drone2 | team | Drone2 going to P09 |
| 688 | Drone1 | team | Drone1 holding due to Drone2 proximity |
| 711 | Drone2 | team | Drone2 going to P10 |
| 718 | Drone1 | team | Drone1 going to P01 |
| 736 | Drone2 | team | Drone2 going to P07 |
| 754 | Drone2 | team | Drone2 going to P02 |
| 768 | Drone1 | team | Drone1 going to P05 |
| 796 | Drone2 | team | Drone2 going to P01 |
| 798 | Drone1 | team | Drone1 going to P07 |
| 812 | Drone1 | team | Drone1 going to P10 |
| 816 | Drone2 | team | Drone2 going to P02 |
| 830 | Drone1 | team | Drone1 going to P07 |
| 836 | Drone2 | team | Drone2 going to P05 |
| 848 | Drone1 | team | Drone1 going to P10 |
| 866 | Drone1 | team | Drone1 going to P07 |
| 874 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 884 | Drone1 | team | Drone1 going to P01 |
| 889 | Drone2 | team | Drone2 going to P02 |
| 919 | Drone1 | team | Drone1 going to P09 |
| 926 | Drone2 | team | Drone2 going to P07 |
| 963 | Drone1 | team | Drone1 going to P10 |
| 967 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 988 | Drone1 | team | Drone1 going to P12 |
| 997 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 1000 | Drone1 | team | Drone1 going to P13 |
| 1012 | Drone2 | team | Drone2 going to P10 |
| 1030 | Drone2 | team | Drone2 going to P12 |
| 1032 | Drone1 | team | Drone1 going to P01 |
| 1042 | Drone2 | team | Drone2 holding to avoid Drone1 at P13 |
| 1057 | Drone2 | team | Drone2 going to P13 |
| 1083 | Drone1 | team | Drone1 going to P02 |
| 1089 | Drone2 | team | Drone2 going to P09 |
| 1098 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 1103 | Drone1 | team | Drone1 going to P05 |
| 1113 | Drone2 | team | Drone2 going to P01 |
| 1140 | Drone1 | team | Drone1 going to P07 |
| 1154 | Drone1 | team | Drone1 going to P10 |
| 1155 | Drone2 | team | Drone2 going to P02 |
| 1172 | Drone1 | team | Drone1 going to P07 |
| 1175 | Drone2 | team | Drone2 going to P05 |
| 1190 | Drone1 | team | Drone1 going to P10 |
| 1208 | Drone1 | team | Drone1 going to P07 |
| 1212 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 1226 | Drone1 | team | Drone1 going to P10 |
| 1227 | Drone2 | team | Drone2 going to P01 |
| 1244 | Drone1 | team | Drone1 going to P07 |
| 1257 | Drone2 | team | Drone2 going to P02 |
| 1262 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 1272 | Drone1 | team | Drone1 going to P05 |
| 1277 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 1284 | Drone1 | team | Drone1 going to P07 |
| 1292 | Drone2 | team | Drone2 going to P09 |
| 1298 | Drone1 | team | Drone1 going to P10 |
| 1316 | Drone1 | team | Drone1 going to P12 |
| 1317 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 1328 | Drone1 | team | Drone1 going to P13 |
| 1332 | Drone2 | team | Drone2 going to P10 |
| 1357 | Drone2 | team | Drone2 going to P07 |
| 1360 | Drone1 | team | Drone1 going to P09 |
| 1368 | Drone1 | team | Drone1 going to P01 |
| 1375 | Drone2 | team | Drone2 going to P10 |
| 1393 | Drone2 | team | Drone2 going to P07 |
| 1410 | Drone1 | team | Drone1 going to P02 |
| 1411 | Drone2 | team | Drone2 going to P05 |
| 1424 | Drone2 | team | Drone2 going to P07 |
| 1430 | Drone1 | team | Drone1 going to P01 |
| 1437 | Drone2 | team | Drone2 going to P10 |
| 1450 | Drone1 | team | Drone1 going to P02 |
| 1455 | Drone2 | team | Drone2 going to P07 |
| 1470 | Drone1 | team | Drone1 going to P05 |
| 1473 | Drone2 | team | Drone2 going to P10 |
| 1491 | Drone2 | team | Drone2 going to P07 |
| 1508 | Drone1 | team | Drone1 holding at P05 due to Drone2 proximity |
| 1509 | Drone2 | team | Drone2 going to P10 |
| 1523 | Drone1 | team | Drone1 going to P01 |
| 1527 | Drone2 | team | Drone2 going to P12 |
| 1540 | Drone2 | team | Drone2 going to P13 |
| 1553 | Drone1 | team | Drone1 going to P02 |
| 1572 | Drone2 | team | Drone2 going to P09 |
| 1573 | Drone1 | team | Drone1 going to P05 |
| 1580 | Drone2 | team | Drone2 going to P13 |
| 1589 | Drone2 | team | Drone2 going to P01 |
| 1610 | Drone1 | team | Drone1 going to P07 |
| 1610 | Drone1 | team | Drone1 returning home to charge |
| 1639 | Drone2 | team | Drone2 going to P02 |
| 1639 | Drone2 | team | Drone2 returning home to charge |
| 1642 | Drone1 | team | Drone1 charging at home |
| 1683 | Drone2 | team | Drone2 charging at home |
| 1942 | Drone1 | team | Drone1 taking off to start patrol |
| 1948 | Drone1 | team | Drone1 going to P07 |
| 1983 | Drone2 | team | Drone2 taking off to start patrol |
| 1986 | Drone1 | team | Drone1 going to P10 |
| 1988 | Drone2 | team | Drone2 going to P01 |
| 2004 | Drone1 | team | Drone1 going to P12 |
| 2016 | Drone1 | team | Drone1 going to P13 |
| 2028 | Drone2 | team | Drone2 going to P02 |
| 2048 | Drone2 | team | Drone2 going to P05 |
| 2048 | Drone1 | team | Drone1 going to P09 |
| 2057 | Drone1 | team | Drone1 going to P10 |
| 2082 | Drone1 | team | Drone1 going to P12 |
| 2086 | Drone2 | team | Drone2 going to P07 |
| 2094 | Drone1 | team | Drone1 going to P13 |
| 2099 | Drone2 | team | Drone2 going to P10 |
| 2117 | Drone2 | team | Drone2 going to P12 |
| 2126 | Drone1 | team | Drone1 going to P09 |
| 2129 | Drone2 | team | Drone2 holding at P12 to avoid Drone1 |
| 2135 | Drone1 | team | Drone1 going to P01 |
| 2139 | Drone2 | team | Drone2 going to P13 |
| 2171 | Drone2 | team | Drone2 going to P09 |
| 2177 | Drone1 | team | Drone1 going to P02 |
| 2180 | Drone2 | team | Drone2 going to P10 |
| 2197 | Drone1 | team | Drone1 going to P05 |
| 2205 | Drone2 | team | Drone2 going to P07 |
| 2223 | Drone2 | team | Drone2 going to P01 |
| 2234 | Drone1 | team | Drone1 going to P07 |
| 2248 | Drone1 | team | Drone1 going to P10 |
| 2258 | Drone2 | team | Drone2 going to P02 |
| 2266 | Drone1 | team | Drone1 going to P07 |
| 2278 | Drone2 | team | Drone2 going to P05 |
| 2284 | Drone1 | team | Drone1 going to P01 |
| 2316 | Drone2 | team | Drone2 going to P07 |
| 2319 | Drone1 | team | Drone1 going to P02 |
| 2329 | Drone2 | team | Drone2 going to P10 |
| 2339 | Drone1 | team | Drone1 going to P05 |
| 2347 | Drone2 | team | Drone2 going to P07 |
| 2365 | Drone2 | team | Drone2 going to P09 |
| 2376 | Drone1 | team | Drone1 going to P07 |
| 2390 | Drone1 | team | Drone1 going to P10 |
| 2406 | Drone2 | team | Drone2 going to P13 |
| 2408 | Drone1 | team | Drone1 going to P12 |
| 2414 | Drone2 | team | Drone2 going to P01 |
| 2420 | Drone1 | team | Drone1 holding at P12 |
| 2430 | Drone1 | team | Drone1 going to P13 |
| 2462 | Drone1 | team | Drone1 going to P09 |
| 2465 | Drone2 | team | Drone2 going to P02 |
| 2470 | Drone1 | team | Drone1 holding at P09 |
| 2480 | Drone1 | team | Drone1 holding at P09 to avoid Drone2 |
| 2485 | Drone2 | team | Drone2 going to P05 |
| 2490 | Drone1 | team | Drone1 going to P01 |
| 2522 | Drone2 | team | Drone2 going to P07 |
| 2532 | Drone1 | team | Drone1 going to P02 |
| 2535 | Drone2 | team | Drone2 going to P10 |
... and 897 more, in the record.

The model was asked 1221 times: 11679.0 s in all, median 10.18 s, longest 13.33 s; 7068000 tokens, the largest single choice 11900. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

14474 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
