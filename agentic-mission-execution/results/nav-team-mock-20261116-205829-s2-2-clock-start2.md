# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-16T20:58:27, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.46 s, Drone1 at 1.91 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 16 | 8 | 8 | 196 |
| P02 | 15 | 7 | 8 | 259 |
| P05 | 15 | 8 | 7 | 222 |
| P07 | 17 | 8 | 9 | 209 |
| P09 | 16 | 8 | 8 | 238 |
| P10 | 16 | 8 | 8 | 286 |
| P12 | 15 | 8 | 7 | 273 |
| P13 | 15 | 8 | 7 | 229 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 7434 | 20.4 | 1 | 75 | 1 | 0 | 75 | 65 at 5 m/s |
| Drone2 | 7551 | 20.6 | 3 | 81 | 2 | 0 | 78 | 65 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 4 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 232. Drones in the air are routed 10 m apart.

## What was said (153 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone2 | team | Drone2 heading to P01 |
| 8 | Drone1 | team | Drone1 waiting for Drone2 to clear the route |
| 18 | Drone1 | team | Drone1 heading to P05 |
| 46 | Drone2 | team | Drone2 heading to P07 |
| 47 | Drone1 | team | Drone1 waiting for Drone2 to clear the route |
| 57 | Drone1 | team | Drone1 waiting for Drone2 to clear the route to P07 |
| 82 | Drone2 | team | Drone2 heading to P10 |
| 87 | Drone1 | team | Drone1 waiting for Drone2 to clear the route to P07 |
| 97 | Drone1 | team | Drone1 heading to P07 |
| 100 | Drone2 | team | Drone2 heading to P12 |
| 110 | Drone1 | team | Drone1 waiting for Drone2 to clear the route to P10 |
| 112 | Drone2 | team | Drone2 heading to P13 |
| 120 | Drone1 | team | Drone1 heading to P10 |
| 138 | Drone1 | team | Drone1 heading to P12 |
| 144 | Drone2 | team | Drone2 heading to P09 |
| 150 | Drone1 | team | Drone1 waiting for Drone2 to clear the route to P13 |
| 153 | Drone2 | team | Drone2 heading to P02 |
| 160 | Drone1 | team | Drone1 heading to P13 |
| 178 | Drone2 | team | Drone2 heading to P05 |
| 192 | Drone1 | team | Drone1 heading to P09 |
| 201 | Drone1 | team | Drone1 heading to P01 |
| 215 | Drone2 | team | Drone2 heading to P07 |
| 228 | Drone2 | team | Drone2 heading to P10 instead of P01 due to Drone1's route |
| 243 | Drone1 | team | Drone1 heading to P02 |
| 246 | Drone2 | team | Drone2 holding at P10 to avoid Drone1's route |
| 256 | Drone2 | team | Drone2 heading to P01 |
| 263 | Drone1 | team | Drone1 waiting to avoid Drone2's route |
| 293 | Drone1 | team | Drone1 heading to P05 |
| 296 | Drone2 | team | Drone2 holding at P01 to avoid Drone1's route |
| 306 | Drone2 | team | Drone2 heading to P02 |
| 326 | Drone2 | team | Drone2 holding at P02 to avoid Drone1's route to P05 |
| 330 | Drone1 | team | Drone1 heading to P07 |
| 336 | Drone2 | team | Drone2 holding at P02 to avoid Drone1's route to P07 |
| 343 | Drone1 | team | Drone1 heading to P10 |
| 346 | Drone2 | team | Drone2 heading to P09 |
| 361 | Drone1 | team | Drone1 heading to P12 |
| 371 | Drone2 | team | Drone2 heading to P13 |
| 374 | Drone1 | team | Drone1 waiting to avoid Drone2's route |
| 380 | Drone2 | team | Drone2 holding at P13 to avoid Drone1's position |
| 390 | Drone2 | team | Drone2 heading to P10 |
| 404 | Drone1 | team | Drone1 heading to P13 |
| 414 | Drone2 | team | Drone2 heading to P07 |
| 432 | Drone2 | team | Drone2 heading to P12 |
| 436 | Drone1 | team | Drone1 heading to P09 |
| 444 | Drone1 | team | Drone1 heading to P01 |
| 452 | Drone2 | team | Drone2 holding at P12 to avoid Drone1's route to P01 |
| 462 | Drone2 | team | Drone2 holding at P12 to avoid Drone1's route to P01 |
| 472 | Drone2 | team | Drone2 holding at P12 to avoid Drone1's route to P01 |
| 482 | Drone2 | team | Drone2 holding at P12 to avoid Drone1's route to P01 |
| 486 | Drone1 | team | Drone1 heading to P02 |
| 492 | Drone2 | team | Drone2 holding at P12 to avoid Drone1's route to P02 |
| 502 | Drone2 | team | Drone2 heading to P13 |
| 506 | Drone1 | team | Drone1 heading to P05 |
| 534 | Drone2 | team | Drone2 heading to P09 |
| 542 | Drone2 | team | Drone2 heading to P01 |
| 544 | Drone1 | team | Drone1 heading to P07 |
| 557 | Drone1 | team | Drone1 heading to P10 |
| 575 | Drone1 | team | Drone1 heading to P12 |
| 584 | Drone2 | team | Drone2 heading to P02 |
| 587 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone2 |
| 597 | Drone1 | team | Drone1 heading to P13 |
| 604 | Drone2 | team | Drone2 heading to P05 |
| 629 | Drone1 | team | Drone1 heading to P09 |
| 638 | Drone1 | team | Drone1 heading to P01 |
| 642 | Drone2 | team | Drone2 heading to P07 |
| 655 | Drone2 | team | Drone2 heading to P10 |
| 673 | Drone2 | team | Drone2 heading to P12 |
| 680 | Drone1 | team | Drone1 heading to P02 |
| 685 | Drone2 | team | Drone2 heading to P13 |
| 700 | Drone1 | team | Drone1 heading to P05 |
| 717 | Drone2 | team | Drone2 heading to P09 |
| 726 | Drone2 | team | Drone2 heading to P01 |
| 737 | Drone1 | team | Drone1 heading to P07 |
| 750 | Drone1 | team | Drone1 heading to P10 |
| 768 | Drone2 | team | Drone2 heading to P02 |
| 768 | Drone1 | team | Drone1 heading to P12 |
| 781 | Drone1 | team | Drone1 heading to P13 |
| 788 | Drone2 | team | Drone2 heading to P05 |
| 813 | Drone1 | team | Drone1 heading to P09 |
| 821 | Drone1 | team | Drone1 heading to P01 |
| 825 | Drone2 | team | Drone2 heading to P07 |
| 838 | Drone2 | team | Drone2 heading to P10 |
| 856 | Drone2 | team | Drone2 heading to P12 |
| 863 | Drone1 | team | Drone1 heading to P02 |
| 869 | Drone2 | team | Drone2 heading to P13 |
| 883 | Drone1 | team | Drone1 heading to P05 |
| 901 | Drone2 | team | Drone2 heading to P09 |
| 909 | Drone2 | team | Drone2 heading to P01 |
| 921 | Drone1 | team | Drone1 heading to P07 |
| 934 | Drone1 | team | Drone1 heading to P10 |
| 951 | Drone2 | team | Drone2 heading to P02 |
| 952 | Drone1 | team | Drone1 heading to P12 |
| 964 | Drone1 | team | Drone1 heading to P13 |
| 971 | Drone2 | team | Drone2 heading to P05 |
| 996 | Drone1 | team | Drone1 heading to P09 |
| 1005 | Drone1 | team | Drone1 heading to P01 |
| 1009 | Drone2 | team | Drone2 heading to P07 |
| 1022 | Drone2 | team | Drone2 heading to P10 |
| 1040 | Drone2 | team | Drone2 heading to P12 |
| 1047 | Drone1 | team | Drone1 heading to P02 |
| 1052 | Drone2 | team | Drone2 heading to P09 |
| 1067 | Drone1 | team | Drone1 heading to P05 |
| 1088 | Drone2 | team | Drone2 heading to P13 |
| 1096 | Drone2 | team | Drone2 heading to P01 |
| 1104 | Drone1 | team | Drone1 heading to P07 |
| 1117 | Drone1 | team | Drone1 heading to P10 |
| 1135 | Drone1 | team | Drone1 heading to P12 |
| 1147 | Drone2 | team | Drone2 heading to P02 |
| 1148 | Drone1 | team | Drone1 heading to P09 |
| 1167 | Drone2 | team | Drone2 heading to P05 |
| 1183 | Drone1 | team | Drone1 heading to P13 |
| 1192 | Drone1 | team | Drone1 heading to P01 |
| 1204 | Drone2 | team | Drone2 heading to P07 |
| 1217 | Drone2 | team | Drone2 heading to P10 |
| 1235 | Drone2 | team | Drone2 heading to P12 |
| 1242 | Drone1 | team | Drone1 heading to P02 |
| 1248 | Drone2 | team | Drone2 heading to P09 |
| 1262 | Drone1 | team | Drone1 heading to P05 |
| 1283 | Drone2 | team | Drone2 heading to P01 |
| 1300 | Drone1 | team | Drone1 heading to P07 |
| 1313 | Drone1 | team | Drone1 heading to P10 |
| 1325 | Drone2 | team | Drone2 heading to P02 |
| 1331 | Drone1 | team | Drone1 heading to P12 |
| 1343 | Drone1 | team | Drone1 heading to P13 |
| 1345 | Drone2 | team | Drone2 heading to P05 |
| 1375 | Drone1 | team | Drone1 heading to P09 |
| 1383 | Drone2 | team | Drone2 heading to P07 |
| 1384 | Drone1 | team | Drone1 heading to P01 |
| 1396 | Drone2 | team | Drone2 heading to P10 |
| 1414 | Drone2 | team | Drone2 heading to P12 |
| 1426 | Drone1 | team | Drone1 heading to P02 |
| 1426 | Drone2 | team | Drone2 heading to P09 |
| 1446 | Drone1 | team | Drone1 heading to P05 |
| 1462 | Drone2 | team | Drone2 heading to P13 |
| 1470 | Drone2 | team | Drone2 heading to P01 |
| 1483 | Drone1 | team | Drone1 heading to P07 |
| 1496 | Drone1 | team | Drone1 heading to P10 |
| 1514 | Drone1 | team | Drone1 heading to P12 |
| 1521 | Drone2 | team | Drone2 heading to P02 |
| 1527 | Drone1 | team | Drone1 heading to P09 |
| 1541 | Drone2 | team | Drone2 heading to P05 |
| 1562 | Drone1 | team | Drone1 heading to P13 |
| 1571 | Drone1 | team | Drone1 heading to P01 |
| 1578 | Drone2 | team | Drone2 heading to P07 |
| 1591 | Drone2 | team | Drone2 heading to P10 |
| 1591 | Drone2 | team | Drone2 heading home to charge |
| 1621 | Drone1 | team | Drone1 heading to P02 |
| 1621 | Drone1 | team | Drone1 heading home to charge |
| 1632 | Drone2 | team | Drone2 taking off to continue patrol |
| 1638 | Drone2 | team | Drone2 heading to P09 |
| 1641 | Drone2 | team | Drone2 taking off to continue patrol |
| 1659 | Drone2 | team | Drone2 finished the mission. |
| 1665 | Drone1 | team | Drone1 finished the mission. |

The model was asked 179 times: 1604.7 s in all, median 9.79 s, longest 10.06 s; 989873 tokens, the largest single choice 11483. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1665 s of the mock's clock.

**Mission: NOT MET** — Drone1 ended after 1664 s of a 1800 s patrol; Drone2 ended after 1659 s of a 1800 s patrol.
