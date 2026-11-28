# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-22T14:41:44, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone2 at 2.85 s, Drone1 at 4.11 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 127 | 64 | 63 | 431 |
| P02 | 118 | 58 | 60 | 539 |
| P05 | 105 | 52 | 53 | 626 |
| P07 | 167 | 80 | 87 | 503 |
| P09 | 98 | 48 | 50 | 671 |
| P10 | 158 | 78 | 80 | 558 |
| P12 | 85 | 42 | 43 | 696 |
| P13 | 93 | 45 | 48 | 696 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 56379 | 20.5 | 8 | 546 | 7 | 0 | 545 | 481 at 5 m/s |
| Drone2 | 57484 | 20.6 | 9 | 565 | 7 | 0 | 563 | 497 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1604. Drones in the air are routed 10 m apart.

## What was said (1108 messages)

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
| 1620 | Drone1 | team | Drone1 going home to charge |
| 1664 | Drone1 | team | Drone1 charging at home |
| 1919 | Drone2 | team | Drone2 taking off to start patrol |
| 1924 | Drone2 | team | Drone2 going to P01 |
| 1964 | Drone1 | team | Drone1 taking off to start patrol |
| 1964 | Drone2 | team | Drone2 going to P02 |
| 1969 | Drone1 | team | Drone1 going to P05 |
| 1984 | Drone2 | team | Drone2 going to P07 |
| 1998 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 2025 | Drone2 | team | Drone2 going to P10 |
| 2028 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 2043 | Drone2 | team | Drone2 going to P12 |
| 2055 | Drone2 | team | Drone2 going to P13 |
| 2058 | Drone1 | team | Drone1 going to P07 |
| 2071 | Drone1 | team | Drone1 going to P10 |
| 2087 | Drone2 | team | Drone2 going to P09 |
| 2089 | Drone1 | team | Drone1 going to P12 |
| 2096 | Drone2 | team | Drone2 going to P01 |
| 2102 | Drone1 | team | Drone1 going to P13 |
| 2134 | Drone1 | team | Drone1 going to P09 |
| 2138 | Drone2 | team | Drone2 going to P02 |
| 2142 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 2158 | Drone2 | team | Drone2 going to P05 |
| 2172 | Drone1 | team | Drone1 going to P01 |
| 2195 | Drone2 | team | Drone2 going to P02 |
| 2214 | Drone1 | team | Drone1 going to P05 |
| 2233 | Drone2 | team | Drone2 going to P07 |
| 2244 | Drone1 | team | Drone1 going to P01 |
| 2273 | Drone2 | team | Drone2 going to P10 |
| 2274 | Drone1 | team | Drone1 going to P02 |
| 2291 | Drone2 | team | Drone2 going to P12 |
| 2294 | Drone1 | team | Drone1 going to P07 |
| 2304 | Drone2 | team | Drone2 going to P13 |
| 2335 | Drone1 | team | Drone1 going to P10 |
| 2336 | Drone2 | team | Drone2 going to P09 |
| 2344 | Drone2 | team | Drone2 going to P01 |
| 2353 | Drone1 | team | Drone1 going to P07 |
| 2371 | Drone1 | team | Drone1 going to P10 |
| 2386 | Drone2 | team | Drone2 going to P02 |
| 2389 | Drone1 | team | Drone1 going to P07 |
| 2406 | Drone2 | team | Drone2 going to P05 |
| 2407 | Drone1 | team | Drone1 going to P10 |
| 2425 | Drone1 | team | Drone1 going to P12 |
| 2437 | Drone1 | team | Drone1 going to P13 |
| 2444 | Drone2 | team | Drone2 going to P07 |
| 2457 | Drone2 | team | Drone2 going to P10 |
| 2469 | Drone1 | team | Drone1 going to P09 |
| 2475 | Drone2 | team | Drone2 going to P07 |
| 2478 | Drone1 | team | Drone1 going to P01 |
| 2493 | Drone2 | team | Drone2 going to P10 |
| 2511 | Drone2 | team | Drone2 going to P07 |
| 2520 | Drone1 | team | Drone1 going to P02 |
| 2529 | Drone2 | team | Drone2 going to P10 |
... and 908 more, in the record.

The model was asked 1213 times: 11884.2 s in all, median 10.24 s, longest 18.25 s; 7024767 tokens, the largest single choice 11977. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

14472 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
