# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-17T13:42:12, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone2 at 2.85 s, Drone1 at 4.11 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 16 | 9 | 7 | 242 |
| P02 | 16 | 9 | 7 | 222 |
| P05 | 13 | 6 | 7 | 312 |
| P07 | 25 | 10 | 15 | 246 |
| P09 | 14 | 8 | 6 | 297 |
| P10 | 22 | 8 | 14 | 350 |
| P12 | 10 | 5 | 5 | 338 |
| P13 | 13 | 6 | 7 | 306 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 7672 | 20.3 | 1 | 72 | 1 | 0 | 72 | 63 at 5 m/s |
| Drone2 | 7743 | 21.3 | 1 | 72 | 1 | 0 | 71 | 69 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 216. Drones in the air are routed 10 m apart.

## What was said (143 messages)

| At s | From | To | Text |
|---|---|---|---|
| 9 | Drone2 | team | Drone2 going to P05 |
| 10 | Drone1 | team | Drone1 going to P01 |
| 39 | Drone2 | team | Drone2 going to P07 |
| 50 | Drone1 | team | Drone1 going to P02 |
| 52 | Drone2 | team | Drone2 going to P10 |
| 70 | Drone1 | team | Drone1 going to P05 |
| 70 | Drone2 | team | Drone2 going to P12 |
| 82 | Drone2 | team | Drone2 going to P13 |
| 107 | Drone1 | team | Drone1 going to P07 |
| 114 | Drone2 | team | Drone2 going to P09 |
| 120 | Drone1 | team | Drone1 going to P10 |
| 123 | Drone2 | team | Drone2 going to P01 |
| 138 | Drone1 | team | Drone1 going to P12 |
| 151 | Drone1 | team | Drone1 going to P13 |
| 165 | Drone2 | team | Drone2 going to P02 |
| 183 | Drone1 | team | Drone1 going to P09 |
| 185 | Drone2 | team | Drone2 going to P05 |
| 191 | Drone1 | team | Drone1 going to P01 |
| 222 | Drone2 | team | Drone2 going to P07 |
| 233 | Drone1 | team | Drone1 going to P02 |
| 235 | Drone2 | team | Drone2 going to P10 |
| 253 | Drone1 | team | Drone1 going to P05 |
| 253 | Drone2 | team | Drone2 going to P07 |
| 271 | Drone2 | team | Drone2 going to P10 |
| 289 | Drone2 | team | Drone2 going to P12 |
| 291 | Drone1 | team | Drone1 going to P07 |
| 302 | Drone2 | team | Drone2 going to P13 |
| 304 | Drone1 | team | Drone1 going to P09 |
| 345 | Drone1 | team | Drone1 going to P10 |
| 349 | Drone2 | team | Drone2 going to P01 |
| 370 | Drone1 | team | Drone1 going to P07 |
| 388 | Drone1 | team | Drone1 going to P10 |
| 399 | Drone2 | team | Drone2 going to P02 |
| 406 | Drone1 | team | Drone1 going to P07 |
| 419 | Drone2 | team | Drone2 going to P05 |
| 424 | Drone1 | team | Drone1 going to P01 |
| 457 | Drone2 | team | Drone2 going to P07 |
| 459 | Drone1 | team | Drone1 going to P02 |
| 470 | Drone2 | team | Drone2 going to P10 |
| 479 | Drone1 | team | Drone1 going to P05 |
| 488 | Drone2 | team | Drone2 going to P07 |
| 506 | Drone2 | team | Drone2 going to P10 |
| 517 | Drone1 | team | Drone1 going to P07 |
| 524 | Drone2 | team | Drone2 going to P09 |
| 530 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 540 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 549 | Drone2 | team | Drone2 going to P13 |
| 550 | Drone1 | team | Drone1 going to P12 |
| 557 | Drone2 | team | Drone2 going to P01 |
| 570 | Drone1 | team | Drone1 going to P13 |
| 602 | Drone1 | team | Drone1 going to P10 |
| 608 | Drone2 | team | Drone2 going to P02 |
| 626 | Drone1 | team | Drone1 going to P09 |
| 628 | Drone2 | team | Drone2 going to P05 |
| 651 | Drone1 | team | Drone1 going to P01 |
| 665 | Drone2 | team | Drone2 going to P07 |
| 678 | Drone2 | team | Drone2 going to P10 |
| 693 | Drone1 | team | Drone1 going to P02 |
| 696 | Drone2 | team | Drone2 going to P07 |
| 713 | Drone1 | team | Drone1 going to P05 |
| 714 | Drone2 | team | Drone2 going to P10 |
| 732 | Drone2 | team | Drone2 going to P07 |
| 750 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 750 | Drone2 | team | Drone2 going to P10 |
| 760 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 768 | Drone2 | team | Drone2 going to P12 |
| 770 | Drone1 | team | Drone1 going to P01 |
| 781 | Drone2 | team | Drone2 going to P13 |
| 800 | Drone1 | team | Drone1 going to P02 |
| 813 | Drone2 | team | Drone2 going to P09 |
| 820 | Drone1 | team | Drone1 going to P07 |
| 821 | Drone2 | team | Drone2 going to P01 |
| 861 | Drone1 | team | Drone1 going to P10 |
| 863 | Drone2 | team | Drone2 going to P02 |
| 879 | Drone1 | team | Drone1 going to P12 |
| 883 | Drone2 | team | Drone2 going to P05 |
| 891 | Drone1 | team | Drone1 going to P13 |
| 921 | Drone2 | team | Drone2 going to P07 |
| 923 | Drone1 | team | Drone1 going to P09 |
| 932 | Drone1 | team | Drone1 going to P01 |
| 934 | Drone2 | team | Drone2 going to P10 |
| 952 | Drone2 | team | Drone2 going to P07 |
| 970 | Drone2 | team | Drone2 going to P10 |
| 974 | Drone1 | team | Drone1 going to P02 |
| 988 | Drone2 | team | Drone2 going to P07 |
| 994 | Drone1 | team | Drone1 going to P05 |
| 1006 | Drone2 | team | Drone2 going to P10 |
| 1024 | Drone2 | team | Drone2 going to P07 |
| 1031 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 1042 | Drone2 | team | Drone2 going to P10 |
| 1046 | Drone1 | team | Drone1 going to P09 |
| 1060 | Drone2 | team | Drone2 going to P12 |
| 1072 | Drone2 | team | Drone2 going to P13 |
| 1092 | Drone1 | team | Drone1 going to P01 |
| 1104 | Drone2 | team | Drone2 going to P09 |
| 1113 | Drone2 | team | Drone2 going to P13 |
| 1121 | Drone2 | team | Drone2 going to P02 |
| 1134 | Drone1 | team | Drone1 going to P07 |
| 1154 | Drone2 | team | Drone2 going to P05 |
| 1170 | Drone1 | team | Drone1 going to P10 |
| 1188 | Drone1 | team | Drone1 going to P12 |
| 1191 | Drone2 | team | Drone2 going to P01 |
| 1200 | Drone1 | team | Drone1 going to P13 |
| 1221 | Drone2 | team | Drone2 going to P02 |
| 1232 | Drone1 | team | Drone1 going to P09 |
| 1241 | Drone1 | team | Drone1 going to P13 |
| 1241 | Drone2 | team | Drone2 going to P07 |
| 1249 | Drone1 | team | Drone1 going to P09 |
| 1258 | Drone1 | team | Drone1 going to P01 |
| 1282 | Drone2 | team | Drone2 going to P10 |
| 1300 | Drone1 | team | Drone1 going to P02 |
| 1300 | Drone2 | team | Drone2 going to P07 |
| 1318 | Drone2 | team | Drone2 going to P10 |
| 1320 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1330 | Drone1 | team | Drone1 going to P07 |
| 1336 | Drone2 | team | Drone2 going to P12 |
| 1348 | Drone2 | team | Drone2 going to P13 |
| 1370 | Drone1 | team | Drone1 going to P10 |
| 1380 | Drone2 | team | Drone2 going to P09 |
| 1388 | Drone1 | team | Drone1 going to P07 |
| 1389 | Drone2 | team | Drone2 going to P01 |
| 1406 | Drone1 | team | Drone1 going to P05 |
| 1419 | Drone1 | team | Drone1 going to P07 |
| 1431 | Drone2 | team | Drone2 going to P02 |
| 1432 | Drone1 | team | Drone1 going to P10 |
| 1450 | Drone1 | team | Drone1 going to P12 |
| 1451 | Drone2 | team | Drone2 going to P05 |
| 1463 | Drone1 | team | Drone1 going to P13 |
| 1488 | Drone2 | team | Drone2 going to P01 |
| 1495 | Drone1 | team | Drone1 going to P09 |
| 1503 | Drone1 | team | Drone1 going to P02 |
| 1518 | Drone2 | team | Drone2 going to P07 |
| 1528 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1538 | Drone1 | team | Drone1 going to P01 |
| 1554 | Drone2 | team | Drone2 going to P10 |
| 1554 | Drone2 | team | Drone2 going home to charge |
| 1558 | Drone1 | team | Drone1 going to P02 |
| 1578 | Drone1 | team | Drone1 going to P05 |
| 1578 | Drone1 | team | Drone1 going home to charge |
| 1595 | Drone2 | team | Drone2 charging at home |
| 1638 | Drone1 | team | Drone1 is going home to charge and finish the mission |
| 1715 | Drone2 | team | Drone2 finishing the mission |
| 1938 | Drone1 | team | Drone1 finishing the mission |

The model was asked 152 times: 1466.3 s in all, median 10.13 s, longest 10.44 s; 865646 tokens, the largest single choice 11772. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1938 s of the mock's clock.

**Mission: NOT MET** — Drone2 ended after 1712 s of a 1800 s patrol.
