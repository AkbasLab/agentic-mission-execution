# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-17T14:09:12, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.46 s, Drone1 at 1.91 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 17 | 10 | 7 | 244 |
| P02 | 18 | 9 | 9 | 224 |
| P05 | 14 | 7 | 7 | 306 |
| P07 | 22 | 10 | 12 | 210 |
| P09 | 14 | 8 | 6 | 303 |
| P10 | 20 | 8 | 12 | 228 |
| P12 | 10 | 4 | 6 | 343 |
| P13 | 13 | 6 | 7 | 294 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 7627 | 20.6 | 1 | 71 | 1 | 0 | 71 | 63 at 5 m/s |
| Drone2 | 7667 | 20.3 | 1 | 74 | 1 | 0 | 73 | 67 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 4 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 225. Drones in the air are routed 10 m apart.

## What was said (144 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone2 | team | Drone2 going to P05 |
| 8 | Drone1 | team | Drone1 going to P01 |
| 36 | Drone2 | team | Drone2 going to P07 |
| 47 | Drone1 | team | Drone1 going to P02 |
| 49 | Drone2 | team | Drone2 going to P10 |
| 67 | Drone1 | team | Drone1 going to P05 |
| 67 | Drone2 | team | Drone2 going to P12 |
| 80 | Drone2 | team | Drone2 going to P13 |
| 105 | Drone1 | team | Drone1 going to P07 |
| 112 | Drone2 | team | Drone2 going to P09 |
| 118 | Drone1 | team | Drone1 going to P10 |
| 120 | Drone2 | team | Drone2 going to P01 |
| 136 | Drone1 | team | Drone1 going to P12 |
| 148 | Drone1 | team | Drone1 going to P13 |
| 162 | Drone2 | team | Drone2 going to P02 |
| 180 | Drone1 | team | Drone1 going to P09 |
| 182 | Drone2 | team | Drone2 going to P05 |
| 189 | Drone1 | team | Drone1 going to P01 |
| 220 | Drone2 | team | Drone2 going to P07 |
| 231 | Drone1 | team | Drone1 going to P02 |
| 233 | Drone2 | team | Drone2 going to P10 |
| 251 | Drone1 | team | Drone1 going to P05 |
| 251 | Drone2 | team | Drone2 going to P07 |
| 269 | Drone2 | team | Drone2 going to P10 |
| 287 | Drone2 | team | Drone2 going to P12 |
| 288 | Drone1 | team | Drone1 going to P07 |
| 299 | Drone2 | team | Drone2 going to P13 |
| 301 | Drone1 | team | Drone1 going to P09 |
| 342 | Drone1 | team | Drone1 going to P10 |
| 346 | Drone2 | team | Drone2 going to P01 |
| 367 | Drone1 | team | Drone1 going to P07 |
| 385 | Drone1 | team | Drone1 going to P10 |
| 397 | Drone2 | team | Drone2 going to P02 |
| 403 | Drone1 | team | Drone1 going to P07 |
| 417 | Drone2 | team | Drone2 going to P05 |
| 421 | Drone1 | team | Drone1 going to P01 |
| 454 | Drone2 | team | Drone2 going to P07 |
| 457 | Drone1 | team | Drone1 going to P02 |
| 467 | Drone2 | team | Drone2 going to P10 |
| 477 | Drone1 | team | Drone1 going to P05 |
| 485 | Drone2 | team | Drone2 going to P07 |
| 503 | Drone2 | team | Drone2 going to P10 |
| 514 | Drone1 | team | Drone1 going to P07 |
| 521 | Drone2 | team | Drone2 going to P09 |
| 527 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 537 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 546 | Drone2 | team | Drone2 going to P13 |
| 547 | Drone1 | team | Drone1 going to P12 |
| 555 | Drone2 | team | Drone2 going to P01 |
| 567 | Drone1 | team | Drone1 going to P13 |
| 599 | Drone1 | team | Drone1 going to P10 |
| 605 | Drone2 | team | Drone2 going to P02 |
| 623 | Drone1 | team | Drone1 going to P09 |
| 625 | Drone2 | team | Drone2 going to P05 |
| 648 | Drone1 | team | Drone1 going to P01 |
| 663 | Drone2 | team | Drone2 going to P07 |
| 676 | Drone2 | team | Drone2 going to P10 |
| 690 | Drone1 | team | Drone1 going to P02 |
| 694 | Drone2 | team | Drone2 going to P07 |
| 710 | Drone1 | team | Drone1 going to P05 |
| 712 | Drone2 | team | Drone2 going to P10 |
| 730 | Drone2 | team | Drone2 going to P07 |
| 748 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 748 | Drone2 | team | Drone2 going to P10 |
| 758 | Drone1 | team | Drone1 going to P01 |
| 766 | Drone2 | team | Drone2 going to P12 |
| 778 | Drone2 | team | Drone2 going to P13 |
| 788 | Drone1 | team | Drone1 going to P02 |
| 808 | Drone1 | team | Drone1 going to P01 |
| 810 | Drone2 | team | Drone2 going to P09 |
| 819 | Drone2 | team | Drone2 going to P02 |
| 828 | Drone1 | team | Drone1 going to P05 |
| 844 | Drone2 | team | Drone2 going to P01 |
| 858 | Drone1 | team | Drone1 going to P07 |
| 864 | Drone2 | team | Drone2 going to P02 |
| 871 | Drone1 | team | Drone1 going to P10 |
| 884 | Drone2 | team | Drone2 going to P05 |
| 889 | Drone1 | team | Drone1 going to P07 |
| 907 | Drone1 | team | Drone1 going to P09 |
| 921 | Drone2 | team | Drone2 going to P07 |
| 934 | Drone2 | team | Drone2 going to P10 |
| 948 | Drone1 | team | Drone1 going to P13 |
| 952 | Drone2 | team | Drone2 going to P12 |
| 956 | Drone1 | team | Drone1 going to P01 |
| 965 | Drone2 | team | Drone2 going to P10 |
| 977 | Drone2 | team | Drone2 going to P07 |
| 995 | Drone2 | team | Drone2 going to P02 |
| 1007 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1037 | Drone1 | team | Drone1 going to P05 |
| 1037 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1047 | Drone2 | team | Drone2 going to P01 |
| 1067 | Drone1 | team | Drone1 going to P02 |
| 1067 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1077 | Drone2 | team | Drone2 going to P05 |
| 1104 | Drone1 | team | Drone1 going to P07 |
| 1107 | Drone2 | team | Drone2 going to P09 |
| 1145 | Drone1 | team | Drone1 going to P10 |
| 1153 | Drone2 | team | Drone2 going to P13 |
| 1162 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 1163 | Drone1 | team | Drone1 going to P12 |
| 1172 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 1175 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone2 |
| 1185 | Drone1 | team | Drone1 going to P01 |
| 1202 | Drone2 | team | Drone2 going to P02 |
| 1234 | Drone2 | team | Drone2 going to P07 |
| 1236 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1246 | Drone1 | team | Drone1 going to P02 |
| 1266 | Drone1 | team | Drone1 going to P13 |
| 1275 | Drone2 | team | Drone2 going to P10 |
| 1293 | Drone2 | team | Drone2 going to P12 |
| 1298 | Drone1 | team | Drone1 going to P09 |
| 1305 | Drone2 | team | Drone2 going to P01 |
| 1307 | Drone1 | team | Drone1 going to P13 |
| 1315 | Drone1 | team | Drone1 going to P09 |
| 1324 | Drone1 | team | Drone1 going to P10 |
| 1349 | Drone1 | team | Drone1 going to P12 |
| 1356 | Drone2 | team | Drone2 going to P02 |
| 1361 | Drone1 | team | Drone1 going to P13 |
| 1376 | Drone2 | team | Drone2 going to P05 |
| 1393 | Drone1 | team | Drone1 going to P09 |
| 1402 | Drone1 | team | Drone1 going to P01 |
| 1413 | Drone2 | team | Drone2 going to P07 |
| 1426 | Drone2 | team | Drone2 going to P10 |
| 1444 | Drone1 | team | Drone1 going to P02 |
| 1444 | Drone2 | team | Drone2 going to P12 |
| 1457 | Drone2 | team | Drone2 going to P13 |
| 1464 | Drone1 | team | Drone1 going to P01 |
| 1484 | Drone1 | team | Drone1 going to P02 |
| 1489 | Drone2 | team | Drone2 going to P09 |
| 1497 | Drone2 | team | Drone2 going to P13 |
| 1504 | Drone1 | team | Drone1 going to P05 |
| 1506 | Drone2 | team | Drone2 going to P01 |
| 1541 | Drone1 | team | Drone1 going to P07 |
| 1554 | Drone1 | team | Drone1 going to P10 |
| 1556 | Drone2 | team | Drone2 going to P02 |
| 1572 | Drone1 | team | Drone1 going to P07 |
| 1576 | Drone2 | team | Drone2 going to P05 |
| 1576 | Drone2 | team | Drone2 going home to charge |
| 1590 | Drone1 | team | Drone1 going to P10 |
| 1590 | Drone1 | team | Drone1 going home to charge |
| 1632 | Drone1 | team | Drone1 is going home to charge |
| 1636 | Drone2 | team | Drone2 is going home to charge and finish the mission |
| 1932 | Drone1 | team | Drone1 finished the mission |
| 1936 | Drone2 | team | Drone2 finished the mission |

The model was asked 157 times: 1492.1 s in all, median 10.11 s, longest 10.51 s; 895489 tokens, the largest single choice 11812. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1936 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
