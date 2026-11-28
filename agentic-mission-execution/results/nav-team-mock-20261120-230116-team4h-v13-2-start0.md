# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-20T23:01:12, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **0**: the agents began Drone2 at 2.2 s, Drone1 at 3.79 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 118 | 62 | 56 | 519 |
| P02 | 114 | 56 | 58 | 526 |
| P05 | 104 | 54 | 50 | 526 |
| P07 | 160 | 79 | 81 | 516 |
| P09 | 107 | 56 | 51 | 652 |
| P10 | 152 | 73 | 79 | 514 |
| P12 | 81 | 39 | 42 | 652 |
| P13 | 93 | 47 | 46 | 668 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 56275 | 20.4 | 8 | 545 | 7 | 0 | 543 | 479 at 5 m/s |
| Drone2 | 55340 | 20.1 | 8 | 564 | 7 | 0 | 564 | 474 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 6 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1653. Drones in the air are routed 10 m apart.

## What was said (1107 messages)

| At s | From | To | Text |
|---|---|---|---|
| 8 | Drone2 | team | Drone2 going to P01 |
| 10 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 20 | Drone1 | team | Drone1 going to P05 |
| 48 | Drone2 | team | Drone2 going to P02 |
| 49 | Drone1 | team | Drone1 going to P07 |
| 62 | Drone1 | team | Drone1 going to P10 |
| 68 | Drone2 | team | Drone2 going to P09 |
| 80 | Drone1 | team | Drone1 going to P12 |
| 92 | Drone1 | team | Drone1 going to P13 |
| 93 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 123 | Drone2 | team | Drone2 going to P10 |
| 124 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 134 | Drone1 | team | Drone1 going to P09 |
| 143 | Drone1 | team | Drone1 going to P01 |
| 148 | Drone2 | team | Drone2 going to P07 |
| 166 | Drone2 | team | Drone2 going to P05 |
| 179 | Drone2 | team | Drone2 going to P02 |
| 185 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 215 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 217 | Drone2 | team | Drone2 going to P13 |
| 245 | Drone1 | team | Drone1 going to P02 |
| 249 | Drone2 | team | Drone2 going to P09 |
| 258 | Drone2 | team | Drone2 going to P10 |
| 265 | Drone1 | team | Drone1 going to P05 |
| 283 | Drone2 | team | Drone2 going to P12 |
| 295 | Drone2 | team | Drone2 going to P13 |
| 302 | Drone1 | team | Drone1 going to P07 |
| 315 | Drone1 | team | Drone1 going to P10 |
| 327 | Drone2 | team | Drone2 going to P01 |
| 333 | Drone1 | team | Drone1 going to P12 |
| 346 | Drone1 | team | Drone1 going to P13 |
| 378 | Drone2 | team | Drone2 going to P02 |
| 378 | Drone1 | team | Drone1 going to P09 |
| 386 | Drone1 | team | Drone1 going to P13 |
| 395 | Drone1 | team | Drone1 holding at P13 to avoid Drone2 |
| 398 | Drone2 | team | Drone2 going to P05 |
| 405 | Drone1 | team | Drone1 going to P01 |
| 435 | Drone2 | team | Drone2 going to P07 |
| 448 | Drone2 | team | Drone2 going to P10 |
| 455 | Drone1 | team | Drone1 going to P02 |
| 466 | Drone2 | team | Drone2 going to P07 |
| 475 | Drone1 | team | Drone1 going to P05 |
| 484 | Drone2 | team | Drone2 going to P10 |
| 502 | Drone2 | team | Drone2 going to P12 |
| 513 | Drone1 | team | Drone1 going to P07 |
| 515 | Drone2 | team | Drone2 going to P13 |
| 526 | Drone1 | team | Drone1 going to P10 |
| 544 | Drone1 | team | Drone1 going to P07 |
| 547 | Drone2 | team | Drone2 going to P09 |
| 555 | Drone2 | team | Drone2 going to P01 |
| 562 | Drone1 | team | Drone1 going to P10 |
| 580 | Drone1 | team | Drone1 going to P07 |
| 597 | Drone2 | team | Drone2 going to P02 |
| 598 | Drone1 | team | Drone1 going to P09 |
| 617 | Drone2 | team | Drone2 going to P05 |
| 639 | Drone1 | team | Drone1 going to P01 |
| 655 | Drone2 | team | Drone2 going to P07 |
| 668 | Drone2 | team | Drone2 going to P10 |
| 681 | Drone1 | team | Drone1 going to P02 |
| 686 | Drone2 | team | Drone2 going to P07 |
| 701 | Drone1 | team | Drone1 going to P05 |
| 704 | Drone2 | team | Drone2 going to P10 |
| 722 | Drone2 | team | Drone2 going to P07 |
| 738 | Drone1 | team | Drone1 going to P09 |
| 740 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 750 | Drone2 | team | Drone2 going to P01 |
| 784 | Drone1 | team | Drone1 going to P13 |
| 785 | Drone2 | team | Drone2 going to P02 |
| 793 | Drone1 | team | Drone1 going to P09 |
| 801 | Drone1 | team | Drone1 going to P10 |
| 805 | Drone2 | team | Drone2 going to P05 |
| 826 | Drone1 | team | Drone1 going to P07 |
| 843 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 844 | Drone1 | team | Drone1 going to P10 |
| 858 | Drone2 | team | Drone2 going to P01 |
| 862 | Drone1 | team | Drone1 going to P12 |
| 875 | Drone1 | team | Drone1 going to P13 |
| 888 | Drone2 | team | Drone2 going to P02 |
| 907 | Drone1 | team | Drone1 going to P09 |
| 908 | Drone2 | team | Drone2 going to P05 |
| 915 | Drone1 | team | Drone1 going to P01 |
| 945 | Drone2 | team | Drone2 going to P07 |
| 957 | Drone1 | team | Drone1 going to P02 |
| 958 | Drone2 | team | Drone2 going to P10 |
| 976 | Drone2 | team | Drone2 going to P07 |
| 977 | Drone1 | team | Drone1 going to P05 |
| 994 | Drone2 | team | Drone2 going to P10 |
| 1012 | Drone2 | team | Drone2 going to P07 |
| 1015 | Drone1 | team | Drone1 going to P09 |
| 1030 | Drone2 | team | Drone2 going to P10 |
| 1048 | Drone2 | team | Drone2 going to P12 |
| 1061 | Drone2 | team | Drone2 going to P13 |
| 1061 | Drone1 | team | Drone1 going to P01 |
| 1093 | Drone2 | team | Drone2 going to P09 |
| 1101 | Drone2 | team | Drone2 going to P13 |
| 1103 | Drone1 | team | Drone1 going to P02 |
| 1110 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 1120 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 1123 | Drone1 | team | Drone1 going to P01 |
| 1130 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 1140 | Drone2 | team | Drone2 going to P02 |
| 1143 | Drone1 | team | Drone1 going to P05 |
| 1172 | Drone2 | team | Drone2 going to P01 |
| 1173 | Drone1 | team | Drone1 going to P07 |
| 1186 | Drone1 | team | Drone1 going to P10 |
| 1192 | Drone2 | team | Drone2 going to P02 |
| 1204 | Drone1 | team | Drone1 going to P12 |
| 1212 | Drone2 | team | Drone2 going to P05 |
| 1216 | Drone1 | team | Drone1 going to P13 |
| 1248 | Drone1 | team | Drone1 going to P09 |
| 1250 | Drone2 | team | Drone2 going to P07 |
| 1257 | Drone1 | team | Drone1 going to P01 |
| 1263 | Drone2 | team | Drone2 going to P10 |
| 1281 | Drone2 | team | Drone2 going to P12 |
| 1293 | Drone2 | team | Drone2 going to P13 |
| 1299 | Drone1 | team | Drone1 going to P02 |
| 1319 | Drone1 | team | Drone1 going to P05 |
| 1325 | Drone2 | team | Drone2 going to P09 |
| 1334 | Drone2 | team | Drone2 going to P01 |
| 1356 | Drone1 | team | Drone1 going to P07 |
| 1369 | Drone1 | team | Drone1 going to P10 |
| 1376 | Drone2 | team | Drone2 going to P02 |
| 1387 | Drone1 | team | Drone1 going to P12 |
| 1396 | Drone2 | team | Drone2 going to P01 |
| 1400 | Drone1 | team | Drone1 going to P13 |
| 1416 | Drone2 | team | Drone2 going to P02 |
| 1432 | Drone1 | team | Drone1 going to P09 |
| 1436 | Drone2 | team | Drone2 going to P05 |
| 1440 | Drone1 | team | Drone1 going to P13 |
| 1449 | Drone1 | team | Drone1 going to P01 |
| 1473 | Drone2 | team | Drone2 going to P07 |
| 1486 | Drone2 | team | Drone2 going to P10 |
| 1499 | Drone1 | team | Drone1 going to P02 |
| 1504 | Drone2 | team | Drone2 going to P07 |
| 1519 | Drone1 | team | Drone1 going to P05 |
| 1522 | Drone2 | team | Drone2 going to P10 |
| 1540 | Drone2 | team | Drone2 going to P07 |
| 1557 | Drone1 | team | Drone1 holding at P05 to avoid Drone2 |
| 1558 | Drone2 | team | Drone2 going to P10 |
| 1572 | Drone1 | team | Drone1 going to P07 |
| 1576 | Drone2 | team | Drone2 going to P12 |
| 1576 | Drone2 | team | Drone2 going home to charge |
| 1585 | Drone1 | team | Drone1 holding at P07 to avoid Drone2 |
| 1600 | Drone1 | team | Drone1 going to P10 |
| 1600 | Drone1 | team | Drone1 going home to charge |
| 1633 | Drone2 | team | Drone2 charging at home |
| 1641 | Drone1 | team | Drone1 charging at home |
| 1933 | Drone2 | team | Drone2 taking off to start patrol |
| 1939 | Drone2 | team | Drone2 going to P01 |
| 1941 | Drone1 | team | Drone1 taking off to start patrol |
| 1947 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 1962 | Drone1 | team | Drone1 going to P02 |
| 1979 | Drone2 | team | Drone2 going to P05 |
| 2009 | Drone2 | team | Drone2 going to P07 |
| 2021 | Drone1 | team | Drone1 going to P05 |
| 2022 | Drone2 | team | Drone2 going to P10 |
| 2040 | Drone2 | team | Drone2 going to P12 |
| 2052 | Drone2 | team | Drone2 going to P13 |
| 2059 | Drone1 | team | Drone1 going to P01 |
| 2084 | Drone2 | team | Drone2 going to P09 |
| 2089 | Drone1 | team | Drone1 going to P07 |
| 2093 | Drone2 | team | Drone2 going to P10 |
| 2118 | Drone2 | team | Drone2 going to P12 |
| 2124 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 2130 | Drone2 | team | Drone2 going to P13 |
| 2139 | Drone1 | team | Drone1 going to P10 |
| 2157 | Drone1 | team | Drone1 going to P12 |
| 2162 | Drone2 | team | Drone2 going to P09 |
| 2170 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 2171 | Drone2 | team | Drone2 going to P13 |
| 2179 | Drone2 | team | Drone2 going to P01 |
| 2185 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 2200 | Drone1 | team | Drone1 going to P02 |
| 2230 | Drone2 | team | Drone2 going to P05 |
| 2250 | Drone1 | team | Drone1 going to P01 |
| 2260 | Drone2 | team | Drone2 going to P07 |
| 2270 | Drone1 | team | Drone1 going to P02 |
| 2273 | Drone2 | team | Drone2 going to P10 |
| 2290 | Drone1 | team | Drone1 going to P05 |
| 2291 | Drone2 | team | Drone2 going to P07 |
| 2309 | Drone2 | team | Drone2 going to P10 |
| 2327 | Drone2 | team | Drone2 going to P07 |
| 2328 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 2345 | Drone2 | team | Drone2 going to P09 |
| 2348 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 2363 | Drone1 | team | Drone1 going to P07 |
| 2376 | Drone1 | team | Drone1 going to P10 |
| 2386 | Drone2 | team | Drone2 going to P01 |
| 2394 | Drone1 | team | Drone1 going to P12 |
| 2406 | Drone1 | team | Drone1 going to P13 |
| 2428 | Drone2 | team | Drone2 going to P02 |
| 2438 | Drone1 | team | Drone1 going to P09 |
| 2447 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 2448 | Drone2 | team | Drone2 going to P05 |
| 2467 | Drone1 | team | Drone1 going to P01 |
| 2485 | Drone2 | team | Drone2 going to P07 |
| 2498 | Drone2 | team | Drone2 going to P10 |
| 2509 | Drone1 | team | Drone1 going to P02 |
| 2516 | Drone2 | team | Drone2 going to P12 |
| 2529 | Drone2 | team | Drone2 going to P13 |
... and 907 more, in the record.

The model was asked 1236 times: 11858.3 s in all, median 10.20 s, longest 21.03 s; 7159505 tokens, the largest single choice 11965. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

14472 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
