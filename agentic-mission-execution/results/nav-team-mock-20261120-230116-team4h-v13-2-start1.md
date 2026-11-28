# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-20T23:01:12, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone2 at 2.85 s, Drone1 at 4.11 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 132 | 69 | 63 | 449 |
| P02 | 122 | 63 | 59 | 468 |
| P05 | 106 | 51 | 55 | 679 |
| P07 | 166 | 85 | 81 | 565 |
| P09 | 102 | 52 | 50 | 711 |
| P10 | 149 | 78 | 71 | 565 |
| P12 | 84 | 38 | 46 | 669 |
| P13 | 91 | 45 | 46 | 789 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 57179 | 20.2 | 8 | 555 | 7 | 0 | 554 | 496 at 5 m/s |
| Drone2 | 57756 | 20.2 | 8 | 548 | 10 | 0 | 546 | 485 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1663. Drones in the air are routed 10 m apart.

## What was said (1100 messages)

| At s | From | To | Text |
|---|---|---|---|
| 9 | Drone2 | team | Drone2 going to P01 |
| 10 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 20 | Drone1 | team | Drone1 going to P05 |
| 49 | Drone2 | team | Drone2 going to P02 |
| 49 | Drone1 | team | Drone1 going to P07 |
| 62 | Drone1 | team | Drone1 going to P10 |
| 69 | Drone2 | team | Drone2 going to P09 |
| 80 | Drone1 | team | Drone1 going to P12 |
| 93 | Drone1 | team | Drone1 going to P13 |
| 94 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 124 | Drone2 | team | Drone2 going to P10 |
| 125 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 135 | Drone1 | team | Drone1 going to P09 |
| 143 | Drone1 | team | Drone1 going to P13 |
| 149 | Drone2 | team | Drone2 going to P07 |
| 152 | Drone1 | team | Drone1 going to P01 |
| 167 | Drone2 | team | Drone2 going to P05 |
| 180 | Drone2 | team | Drone2 going to P02 |
| 202 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 217 | Drone2 | team | Drone2 going to P07 |
| 222 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 232 | Drone1 | team | Drone1 going to P02 |
| 252 | Drone1 | team | Drone1 going to P05 |
| 258 | Drone2 | team | Drone2 going to P10 |
| 276 | Drone2 | team | Drone2 going to P07 |
| 290 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 294 | Drone2 | team | Drone2 going to P09 |
| 310 | Drone1 | team | Drone1 going to P07 |
| 323 | Drone1 | team | Drone1 going to P10 |
| 335 | Drone2 | team | Drone2 going to P13 |
| 341 | Drone1 | team | Drone1 going to P12 |
| 343 | Drone2 | team | Drone2 going to P01 |
| 353 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 363 | Drone1 | team | Drone1 going to P13 |
| 394 | Drone2 | team | Drone2 going to P02 |
| 395 | Drone1 | team | Drone1 going to P09 |
| 404 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 414 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 414 | Drone2 | team | Drone2 going to P05 |
| 424 | Drone1 | team | Drone1 going to P01 |
| 451 | Drone2 | team | Drone2 going to P07 |
| 464 | Drone2 | team | Drone2 going to P10 |
| 466 | Drone1 | team | Drone1 going to P02 |
| 482 | Drone2 | team | Drone2 going to P07 |
| 486 | Drone1 | team | Drone1 going to P05 |
| 500 | Drone2 | team | Drone2 going to P10 |
| 518 | Drone2 | team | Drone2 going to P07 |
| 523 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 536 | Drone2 | team | Drone2 going to P09 |
| 543 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 553 | Drone1 | team | Drone1 going to P07 |
| 566 | Drone1 | team | Drone1 going to P10 |
| 577 | Drone2 | team | Drone2 going to P01 |
| 584 | Drone1 | team | Drone1 going to P12 |
| 597 | Drone1 | team | Drone1 going to P13 |
| 619 | Drone2 | team | Drone2 going to P02 |
| 629 | Drone1 | team | Drone1 going to P09 |
| 637 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 639 | Drone2 | team | Drone2 going to P05 |
| 657 | Drone1 | team | Drone1 going to P01 |
| 677 | Drone2 | team | Drone2 going to P07 |
| 690 | Drone2 | team | Drone2 going to P10 |
| 699 | Drone1 | team | Drone1 going to P02 |
| 708 | Drone2 | team | Drone2 going to P12 |
| 719 | Drone1 | team | Drone1 going to P05 |
| 720 | Drone2 | team | Drone2 going to P13 |
| 752 | Drone2 | team | Drone2 going to P09 |
| 757 | Drone1 | team | Drone1 going to P07 |
| 761 | Drone2 | team | Drone2 going to P01 |
| 770 | Drone1 | team | Drone1 going to P10 |
| 788 | Drone1 | team | Drone1 going to P12 |
| 800 | Drone1 | team | Drone1 going to P13 |
| 803 | Drone2 | team | Drone2 going to P02 |
| 823 | Drone2 | team | Drone2 going to P05 |
| 832 | Drone1 | team | Drone1 going to P09 |
| 841 | Drone1 | team | Drone1 going to P01 |
| 860 | Drone2 | team | Drone2 going to P07 |
| 873 | Drone2 | team | Drone2 going to P10 |
| 883 | Drone1 | team | Drone1 going to P02 |
| 891 | Drone2 | team | Drone2 going to P12 |
| 903 | Drone1 | team | Drone1 going to P01 |
| 904 | Drone2 | team | Drone2 going to P13 |
| 923 | Drone1 | team | Drone1 going to P05 |
| 936 | Drone2 | team | Drone2 going to P09 |
| 944 | Drone2 | team | Drone2 going to P01 |
| 953 | Drone1 | team | Drone1 going to P07 |
| 966 | Drone1 | team | Drone1 going to P10 |
| 984 | Drone1 | team | Drone1 going to P12 |
| 986 | Drone2 | team | Drone2 going to P02 |
| 996 | Drone1 | team | Drone1 going to P13 |
| 1006 | Drone2 | team | Drone2 going to P05 |
| 1028 | Drone1 | team | Drone1 going to P09 |
| 1037 | Drone1 | team | Drone1 going to P01 |
| 1044 | Drone2 | team | Drone2 going to P07 |
| 1057 | Drone2 | team | Drone2 going to P10 |
| 1075 | Drone2 | team | Drone2 going to P12 |
| 1079 | Drone1 | team | Drone1 going to P02 |
| 1087 | Drone2 | team | Drone2 going to P13 |
| 1099 | Drone1 | team | Drone1 going to P01 |
| 1119 | Drone1 | team | Drone1 going to P05 |
| 1119 | Drone2 | team | Drone2 going to P09 |
| 1128 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1138 | Drone2 | team | Drone2 going to P01 |
| 1149 | Drone1 | team | Drone1 going to P07 |
| 1162 | Drone1 | team | Drone1 going to P10 |
| 1180 | Drone1 | team | Drone1 going to P02 |
| 1180 | Drone2 | team | Drone2 going to P05 |
| 1210 | Drone2 | team | Drone2 going to P07 |
| 1218 | Drone1 | team | Drone1 going to P09 |
| 1223 | Drone2 | team | Drone2 going to P10 |
| 1241 | Drone2 | team | Drone2 going to P12 |
| 1243 | Drone1 | team | Drone1 going to P13 |
| 1251 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 1253 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1263 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1273 | Drone2 | team | Drone2 going to P01 |
| 1281 | Drone1 | team | Drone1 going to P09 |
| 1290 | Drone1 | team | Drone1 going to P13 |
| 1298 | Drone1 | team | Drone1 going to P12 |
| 1324 | Drone2 | team | Drone2 going to P02 |
| 1330 | Drone1 | team | Drone1 going to P10 |
| 1343 | Drone1 | team | Drone1 going to P07 |
| 1344 | Drone2 | team | Drone2 going to P05 |
| 1361 | Drone1 | team | Drone1 going to P01 |
| 1381 | Drone2 | team | Drone2 going to P07 |
| 1394 | Drone2 | team | Drone2 going to P10 |
| 1396 | Drone1 | team | Drone1 going to P02 |
| 1412 | Drone2 | team | Drone2 going to P12 |
| 1416 | Drone1 | team | Drone1 going to P05 |
| 1425 | Drone2 | team | Drone2 going to P13 |
| 1454 | Drone1 | team | Drone1 going to P07 |
| 1457 | Drone2 | team | Drone2 going to P09 |
| 1465 | Drone2 | team | Drone2 going to P01 |
| 1467 | Drone1 | team | Drone1 going to P10 |
| 1485 | Drone1 | team | Drone1 going to P12 |
| 1497 | Drone1 | team | Drone1 going to P13 |
| 1507 | Drone2 | team | Drone2 going to P02 |
| 1527 | Drone2 | team | Drone2 going to P05 |
| 1529 | Drone1 | team | Drone1 going to P09 |
| 1538 | Drone1 | team | Drone1 going to P01 |
| 1565 | Drone2 | team | Drone2 going to P07 |
| 1578 | Drone2 | team | Drone2 going to P10 |
| 1578 | Drone2 | team | Drone2 going home to charge |
| 1580 | Drone1 | team | Drone1 going to P02 |
| 1600 | Drone1 | team | Drone1 going to P01 |
| 1619 | Drone2 | team | Drone2 charging at home |
| 1620 | Drone1 | team | Drone1 going to P05 |
| 1650 | Drone1 | team | Drone1 going to P07 |
| 1650 | Drone1 | team | Drone1 going home to charge |
| 1681 | Drone1 | team | Drone1 charging at home |
| 1919 | Drone2 | team | Drone2 taking off to start patrol |
| 1924 | Drone2 | team | Drone2 going to P09 |
| 1981 | Drone1 | team | Drone1 taking off to start patrol |
| 1987 | Drone1 | team | Drone1 going to P01 |
| 1996 | Drone2 | team | Drone2 going to P10 |
| 2021 | Drone2 | team | Drone2 going to P12 |
| 2026 | Drone1 | team | Drone1 going to P02 |
| 2034 | Drone2 | team | Drone2 going to P13 |
| 2046 | Drone1 | team | Drone1 going to P05 |
| 2066 | Drone2 | team | Drone2 going to P09 |
| 2074 | Drone2 | team | Drone2 going to P01 |
| 2084 | Drone1 | team | Drone1 going to P07 |
| 2097 | Drone1 | team | Drone1 going to P10 |
| 2115 | Drone1 | team | Drone1 going to P12 |
| 2116 | Drone2 | team | Drone2 going to P02 |
| 2127 | Drone1 | team | Drone1 going to P13 |
| 2136 | Drone2 | team | Drone2 going to P05 |
| 2159 | Drone1 | team | Drone1 going to P09 |
| 2168 | Drone1 | team | Drone1 going to P01 |
| 2174 | Drone2 | team | Drone2 going to P07 |
| 2187 | Drone2 | team | Drone2 going to P10 |
| 2205 | Drone2 | team | Drone2 going to P12 |
| 2210 | Drone1 | team | Drone1 going to P02 |
| 2217 | Drone2 | team | Drone2 going to P13 |
| 2230 | Drone1 | team | Drone1 going to P05 |
| 2249 | Drone2 | team | Drone2 going to P09 |
| 2258 | Drone2 | team | Drone2 going to P01 |
| 2267 | Drone1 | team | Drone1 going to P07 |
| 2280 | Drone1 | team | Drone1 going to P10 |
| 2298 | Drone1 | team | Drone1 going to P07 |
| 2300 | Drone2 | team | Drone2 going to P02 |
| 2316 | Drone1 | team | Drone1 going to P10 |
| 2320 | Drone2 | team | Drone2 going to P01 |
| 2334 | Drone1 | team | Drone1 going to P07 |
| 2340 | Drone2 | team | Drone2 going to P05 |
| 2352 | Drone1 | team | Drone1 going to P10 |
| 2370 | Drone2 | team | Drone2 going to P07 |
| 2370 | Drone1 | team | Drone1 going to P12 |
| 2383 | Drone1 | team | Drone1 going to P13 |
| 2383 | Drone2 | team | Drone2 going to P10 |
| 2401 | Drone2 | team | Drone2 going to P07 |
| 2415 | Drone1 | team | Drone1 going to P09 |
| 2419 | Drone2 | team | Drone2 going to P10 |
| 2423 | Drone1 | team | Drone1 going to P01 |
| 2437 | Drone2 | team | Drone2 going to P12 |
| 2449 | Drone2 | team | Drone2 going to P13 |
| 2465 | Drone1 | team | Drone1 going to P02 |
| 2481 | Drone2 | team | Drone2 going to P09 |
| 2485 | Drone1 | team | Drone1 going to P05 |
| 2490 | Drone2 | team | Drone2 going to P01 |
... and 900 more, in the record.

The model was asked 1197 times: 11517.1 s in all, median 10.13 s, longest 12.41 s; 6929153 tokens, the largest single choice 11967. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

14513 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
