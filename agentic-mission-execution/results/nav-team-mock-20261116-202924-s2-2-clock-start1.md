# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-16T20:29:21, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone2 at 2.85 s, Drone1 at 4.11 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 16 | 8 | 8 | 196 |
| P02 | 15 | 7 | 8 | 237 |
| P05 | 15 | 7 | 8 | 268 |
| P07 | 16 | 7 | 9 | 226 |
| P09 | 13 | 7 | 6 | 270 |
| P10 | 15 | 7 | 8 | 198 |
| P12 | 14 | 7 | 7 | 361 |
| P13 | 14 | 7 | 7 | 287 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 6812 | 20.7 | 1 | 76 | 1 | 0 | 76 | 59 at 5 m/s |
| Drone2 | 8372 | 21.6 | 2 | 68 | 1 | 0 | 67 | 64 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 208. Drones in the air are routed 10 m apart.

## What was said (143 messages)

| At s | From | To | Text |
|---|---|---|---|
| 9 | Drone2 | team | Drone2 heading to P01 |
| 10 | Drone1 | team | Drone1 waiting for Drone2 to clear the route |
| 20 | Drone1 | team | Drone1 heading to P05 |
| 49 | Drone2 | team | Drone2 heading to P07 |
| 49 | Drone1 | team | Drone1 waiting for Drone2 to clear the route |
| 59 | Drone1 | team | Drone1 waiting for Drone2 to clear the route to P07 |
| 84 | Drone2 | team | Drone2 heading to P10 |
| 89 | Drone1 | team | Drone1 waiting for Drone2 to clear the route to P07 |
| 99 | Drone1 | team | Drone1 heading to P07 |
| 102 | Drone2 | team | Drone2 heading to P12 |
| 112 | Drone1 | team | Drone1 waiting for Drone2 to clear the route to P10 |
| 115 | Drone2 | team | Drone2 heading to P13 |
| 122 | Drone1 | team | Drone1 heading to P10 |
| 140 | Drone1 | team | Drone1 heading to P12 |
| 147 | Drone2 | team | Drone2 heading to P09 |
| 153 | Drone1 | team | Drone1 waiting for Drone2 to clear the route to P13 |
| 155 | Drone2 | team | Drone2 heading to P02 |
| 163 | Drone1 | team | Drone1 heading to P13 |
| 180 | Drone2 | team | Drone2 heading to P05 |
| 195 | Drone1 | team | Drone1 heading to P09 |
| 203 | Drone1 | team | Drone1 heading to P01 |
| 218 | Drone2 | team | Drone2 heading to P07 |
| 231 | Drone2 | team | Drone2 heading to P10 instead of P01 due to Drone1's route |
| 245 | Drone1 | team | Drone1 heading to P02 |
| 249 | Drone2 | team | Drone2 holding at P10 to avoid Drone1's route |
| 259 | Drone2 | team | Drone2 heading to P01 |
| 265 | Drone1 | team | Drone1 waiting to avoid Drone2's route |
| 295 | Drone1 | team | Drone1 heading to P05 |
| 299 | Drone2 | team | Drone2 heading to P07 instead of P02 due to Drone1's route |
| 333 | Drone1 | team | Drone1 waiting to avoid Drone2's route to P07 |
| 334 | Drone2 | team | Drone2 heading to P01 |
| 363 | Drone1 | team | Drone1 heading to P07 |
| 370 | Drone2 | team | Drone2 heading to P02 |
| 376 | Drone1 | team | Drone1 heading to P10 |
| 390 | Drone2 | team | Drone2 heading to P05 |
| 394 | Drone1 | team | Drone1 heading to P01 |
| 427 | Drone2 | team | Drone2 heading to P09 |
| 434 | Drone1 | team | Drone1 heading to P02 |
| 454 | Drone1 | team | Drone1 waiting to avoid Drone2's route to P09 |
| 473 | Drone2 | team | Drone2 heading to P13 |
| 482 | Drone2 | team | Drone2 heading to P12 |
| 484 | Drone1 | team | Drone1 heading to P09 |
| 509 | Drone1 | team | Drone1 heading to P13 |
| 514 | Drone2 | team | Drone2 heading to P10 |
| 517 | Drone1 | team | Drone1 waiting to avoid Drone2's route to P10 |
| 526 | Drone2 | team | Drone2 heading to P01 |
| 547 | Drone1 | team | Drone1 heading to P12 |
| 566 | Drone2 | team | Drone2 heading to P07 |
| 579 | Drone1 | team | Drone1 waiting to avoid Drone2's route to P07 |
| 602 | Drone2 | team | Drone2 heading to P10 |
| 609 | Drone1 | team | Drone1 waiting to avoid Drone2's route to P10 |
| 620 | Drone2 | team | Drone2 heading to P02 |
| 639 | Drone1 | team | Drone1 heading to P01 |
| 658 | Drone2 | team | Drone2 heading to P05 |
| 690 | Drone1 | team | Drone1 heading to P02 |
| 695 | Drone2 | team | Drone2 heading to P07 |
| 708 | Drone2 | team | Drone2 heading to P09 |
| 710 | Drone1 | team | Drone1 heading to P05 |
| 747 | Drone1 | team | Drone1 heading to P07 |
| 749 | Drone2 | team | Drone2 heading to P13 |
| 758 | Drone2 | team | Drone2 heading to P12 |
| 760 | Drone1 | team | Drone1 heading to P10 |
| 778 | Drone1 | team | Drone1 waiting to avoid Drone2's route to P12 |
| 790 | Drone2 | team | Drone2 heading to P13 |
| 808 | Drone1 | team | Drone1 heading to P12 |
| 821 | Drone1 | team | Drone1 waiting to avoid Drone2's route to P13 |
| 822 | Drone2 | team | Drone2 heading to P01 |
| 851 | Drone1 | team | Drone1 heading to P13 |
| 872 | Drone2 | team | Drone2 heading to P02 |
| 883 | Drone1 | team | Drone1 heading to P09 |
| 891 | Drone1 | team | Drone1 waiting to avoid Drone2's route to P02 |
| 892 | Drone2 | team | Drone2 heading to P05 |
| 921 | Drone1 | team | Drone1 heading to P01 |
| 930 | Drone2 | team | Drone2 heading to P07 |
| 943 | Drone2 | team | Drone2 heading to P10 |
| 961 | Drone2 | team | Drone2 heading to P12 |
| 963 | Drone1 | team | Drone1 heading to P02 |
| 973 | Drone2 | team | Drone2 heading to P13 |
| 983 | Drone1 | team | Drone1 heading to P05 |
| 1005 | Drone2 | team | Drone2 heading to P09 |
| 1014 | Drone2 | team | Drone2 heading to P01 |
| 1021 | Drone1 | team | Drone1 heading to P07 |
| 1034 | Drone1 | team | Drone1 heading to P10 |
| 1052 | Drone1 | team | Drone1 heading to P12 |
| 1056 | Drone2 | team | Drone2 heading to P02 |
| 1064 | Drone1 | team | Drone1 heading to P13 |
| 1076 | Drone2 | team | Drone2 heading to P05 |
| 1096 | Drone1 | team | Drone1 heading to P09 |
| 1105 | Drone1 | team | Drone1 heading to P01 |
| 1113 | Drone2 | team | Drone2 heading to P07 |
| 1126 | Drone2 | team | Drone2 heading to P10 |
| 1144 | Drone2 | team | Drone2 heading to P12 |
| 1147 | Drone1 | team | Drone1 heading to P02 |
| 1157 | Drone2 | team | Drone2 heading to P13 |
| 1167 | Drone1 | team | Drone1 heading to P05 |
| 1189 | Drone2 | team | Drone2 heading to P09 |
| 1197 | Drone2 | team | Drone2 heading to P01 |
| 1204 | Drone1 | team | Drone1 heading to P07 |
| 1217 | Drone1 | team | Drone1 heading to P10 |
| 1235 | Drone1 | team | Drone1 heading to P12 |
| 1239 | Drone2 | team | Drone2 heading to P02 |
| 1248 | Drone1 | team | Drone1 heading to P13 |
| 1259 | Drone2 | team | Drone2 heading to P05 |
| 1280 | Drone1 | team | Drone1 heading to P09 |
| 1288 | Drone1 | team | Drone1 heading to P01 |
| 1297 | Drone2 | team | Drone2 heading to P07 |
| 1310 | Drone2 | team | Drone2 heading to P10 |
| 1328 | Drone2 | team | Drone2 heading to P12 |
| 1330 | Drone1 | team | Drone1 heading to P02 |
| 1340 | Drone2 | team | Drone2 heading to P13 |
| 1350 | Drone1 | team | Drone1 heading to P05 |
| 1372 | Drone2 | team | Drone2 heading to P09 |
| 1381 | Drone2 | team | Drone2 heading to P01 |
| 1388 | Drone1 | team | Drone1 heading to P07 |
| 1401 | Drone1 | team | Drone1 heading to P10 |
| 1419 | Drone1 | team | Drone1 heading to P12 |
| 1423 | Drone2 | team | Drone2 heading to P02 |
| 1431 | Drone1 | team | Drone1 heading to P13 |
| 1443 | Drone2 | team | Drone2 heading to P05 |
| 1463 | Drone1 | team | Drone1 heading to P09 |
| 1472 | Drone1 | team | Drone1 heading to P01 |
| 1480 | Drone2 | team | Drone2 heading to P07 |
| 1493 | Drone2 | team | Drone2 heading to P10 |
| 1511 | Drone2 | team | Drone2 heading to P12 |
| 1514 | Drone1 | team | Drone1 heading to P02 |
| 1524 | Drone2 | team | Drone2 heading to P13 |
| 1524 | Drone2 | team | Drone2 heading home to charge |
| 1534 | Drone1 | team | Drone1 heading to P05 |
| 1571 | Drone1 | team | Drone1 heading to P07 |
| 1584 | Drone1 | team | Drone1 heading to P10 |
| 1586 | Drone2 | team | Drone2 charging at home |
| 1602 | Drone1 | team | Drone1 heading to P12 |
| 1615 | Drone1 | team | Drone1 heading to P13 |
| 1647 | Drone1 | team | Drone1 heading to P09 |
| 1655 | Drone1 | team | Drone1 heading to P01 |
| 1697 | Drone1 | team | Drone1 heading to P02 |
| 1697 | Drone1 | team | Drone1 heading home to charge |
| 1706 | Drone2 | team | Drone2 taking off to continue patrol |
| 1711 | Drone2 | team | Drone2 heading to P02 |
| 1741 | Drone1 | team | Drone1 charging at home before finishing mission |
| 1770 | Drone2 | team | Drone2 heading to P05 |
| 1808 | Drone2 | team | Drone2 heading home to finish mission |
| 2041 | Drone1 | team | Drone1 finished mission |

The model was asked 162 times: 1468.0 s in all, median 9.80 s, longest 10.30 s; 889490 tokens, the largest single choice 11474. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

2041 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
