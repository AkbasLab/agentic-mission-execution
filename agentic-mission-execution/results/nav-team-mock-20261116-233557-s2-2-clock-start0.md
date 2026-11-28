# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-16T23:35:55, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 16 | 8 | 8 | 331 |
| P02 | 16 | 8 | 8 | 310 |
| P05 | 17 | 8 | 9 | 273 |
| P07 | 17 | 8 | 9 | 260 |
| P09 | 16 | 8 | 8 | 261 |
| P10 | 18 | 8 | 10 | 242 |
| P12 | 16 | 8 | 8 | 301 |
| P13 | 16 | 8 | 8 | 269 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 7833 | 20.3 | 1 | 70 | 1 | 0 | 69 | 66 at 5 m/s |
| Drone2 | 7935 | 19.9 | 1 | 72 | 1 | 0 | 71 | 70 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 3 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 214. Drones in the air are routed 10 m apart.

## What was said (140 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone1 | team | Drone1 heading to P01 |
| 6 | Drone2 | team | Drone2 heading to P05 |
| 36 | Drone2 | team | Drone2 heading to P07 |
| 46 | Drone1 | team | Drone1 heading to P02 |
| 49 | Drone2 | team | Drone2 heading to P10 |
| 66 | Drone1 | team | Drone1 heading to P05 |
| 67 | Drone2 | team | Drone2 heading to P12 |
| 80 | Drone2 | team | Drone2 heading to P13 |
| 103 | Drone1 | team | Drone1 heading to P07 |
| 112 | Drone2 | team | Drone2 heading to P09 |
| 116 | Drone1 | team | Drone1 heading to P10 |
| 120 | Drone2 | team | Drone2 heading to P01 |
| 134 | Drone1 | team | Drone1 heading to P12 |
| 146 | Drone1 | team | Drone1 heading to P13 |
| 162 | Drone2 | team | Drone2 heading to P02 |
| 178 | Drone1 | team | Drone1 heading to P09 |
| 182 | Drone2 | team | Drone2 heading to P05 |
| 187 | Drone1 | team | Drone1 heading to P01 |
| 220 | Drone2 | team | Drone2 heading to P07 |
| 229 | Drone1 | team | Drone1 heading to P02 |
| 233 | Drone2 | team | Drone2 heading to P10 |
| 249 | Drone1 | team | Drone1 heading to P05 |
| 251 | Drone2 | team | Drone2 heading to P12 |
| 263 | Drone2 | team | Drone2 heading to P13 |
| 286 | Drone1 | team | Drone1 heading to P07 |
| 295 | Drone2 | team | Drone2 heading to P09 |
| 300 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 304 | Drone2 | team | Drone2 heading to P01 |
| 310 | Drone1 | team | Drone1 heading to P10 |
| 328 | Drone1 | team | Drone1 heading to P12 |
| 340 | Drone1 | team | Drone1 heading to P13 |
| 346 | Drone2 | team | Drone2 heading to P02 |
| 366 | Drone2 | team | Drone2 heading to P05 |
| 372 | Drone1 | team | Drone1 heading to P09 |
| 380 | Drone1 | team | Drone1 heading to P01 |
| 403 | Drone2 | team | Drone2 heading to P07 |
| 416 | Drone2 | team | Drone2 heading to P10 |
| 422 | Drone1 | team | Drone1 heading to P02 |
| 434 | Drone2 | team | Drone2 heading to P12 |
| 442 | Drone1 | team | Drone1 heading to P05 |
| 447 | Drone2 | team | Drone2 heading to P13 |
| 479 | Drone2 | team | Drone2 heading to P09 |
| 480 | Drone1 | team | Drone1 heading to P07 |
| 487 | Drone2 | team | Drone2 heading to P01 |
| 493 | Drone1 | team | Drone1 heading to P10 |
| 511 | Drone1 | team | Drone1 heading to P12 |
| 524 | Drone1 | team | Drone1 heading to P13 |
| 529 | Drone2 | team | Drone2 heading to P02 |
| 549 | Drone2 | team | Drone2 heading to P05 |
| 556 | Drone1 | team | Drone1 heading to P09 |
| 564 | Drone1 | team | Drone1 heading to P01 |
| 587 | Drone2 | team | Drone2 heading to P07 |
| 600 | Drone2 | team | Drone2 heading to P10 |
| 606 | Drone1 | team | Drone1 heading to P02 |
| 618 | Drone2 | team | Drone2 heading to P12 |
| 626 | Drone1 | team | Drone1 heading to P05 |
| 630 | Drone2 | team | Drone2 heading to P13 |
| 662 | Drone2 | team | Drone2 heading to P09 |
| 664 | Drone1 | team | Drone1 heading to P07 |
| 671 | Drone2 | team | Drone2 heading to P01 |
| 676 | Drone1 | team | Drone1 heading to P10 |
| 694 | Drone1 | team | Drone1 heading to P12 |
| 707 | Drone1 | team | Drone1 heading to P13 |
| 713 | Drone2 | team | Drone2 heading to P02 |
| 733 | Drone2 | team | Drone2 heading to P05 |
| 739 | Drone1 | team | Drone1 heading to P09 |
| 748 | Drone1 | team | Drone1 heading to P01 |
| 770 | Drone2 | team | Drone2 heading to P07 |
| 783 | Drone2 | team | Drone2 heading to P10 |
| 790 | Drone1 | team | Drone1 heading to P02 |
| 801 | Drone2 | team | Drone2 heading to P12 |
| 810 | Drone1 | team | Drone1 heading to P05 |
| 814 | Drone2 | team | Drone2 heading to P13 |
| 846 | Drone2 | team | Drone2 heading to P09 |
| 847 | Drone1 | team | Drone1 heading to P07 |
| 854 | Drone2 | team | Drone2 heading to P01 |
| 860 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 870 | Drone1 | team | Drone1 heading to P10 |
| 888 | Drone1 | team | Drone1 heading to P12 |
| 896 | Drone2 | team | Drone2 heading to P02 |
| 900 | Drone1 | team | Drone1 heading to P13 |
| 916 | Drone2 | team | Drone2 heading to P05 |
| 932 | Drone1 | team | Drone1 heading to P09 |
| 941 | Drone1 | team | Drone1 heading to P01 |
| 954 | Drone2 | team | Drone2 heading to P07 |
| 967 | Drone2 | team | Drone2 heading to P10 |
| 983 | Drone1 | team | Drone1 heading to P02 |
| 985 | Drone2 | team | Drone2 heading to P12 |
| 997 | Drone2 | team | Drone2 heading to P13 |
| 1003 | Drone1 | team | Drone1 heading to P05 |
| 1029 | Drone2 | team | Drone2 heading to P09 |
| 1038 | Drone2 | team | Drone2 heading to P01 |
| 1040 | Drone1 | team | Drone1 heading to P07 |
| 1054 | Drone1 | team | Drone1 heading to P10 |
| 1072 | Drone1 | team | Drone1 heading to P12 |
| 1080 | Drone2 | team | Drone2 heading to P02 |
| 1084 | Drone1 | team | Drone1 heading to P13 |
| 1100 | Drone2 | team | Drone2 heading to P05 |
| 1116 | Drone1 | team | Drone1 heading to P09 |
| 1124 | Drone1 | team | Drone1 heading to P01 |
| 1137 | Drone2 | team | Drone2 heading to P07 |
| 1150 | Drone2 | team | Drone2 heading to P10 |
| 1166 | Drone1 | team | Drone1 heading to P02 |
| 1168 | Drone2 | team | Drone2 heading to P12 |
| 1181 | Drone2 | team | Drone2 heading to P13 |
| 1186 | Drone1 | team | Drone1 heading to P05 |
| 1213 | Drone2 | team | Drone2 heading to P09 |
| 1221 | Drone2 | team | Drone2 heading to P01 |
| 1224 | Drone1 | team | Drone1 heading to P07 |
| 1237 | Drone1 | team | Drone1 heading to P09 |
| 1263 | Drone2 | team | Drone2 heading to P02 |
| 1278 | Drone1 | team | Drone1 heading to P10 |
| 1283 | Drone2 | team | Drone2 heading to P05 |
| 1303 | Drone1 | team | Drone1 heading to P12 |
| 1316 | Drone1 | team | Drone1 heading to P13 |
| 1321 | Drone2 | team | Drone2 heading to P07 |
| 1334 | Drone2 | team | Drone2 heading to P10 |
| 1348 | Drone1 | team | Drone1 heading to P01 |
| 1352 | Drone2 | team | Drone2 heading to P12 |
| 1364 | Drone2 | team | Drone2 heading to P13 |
| 1396 | Drone2 | team | Drone2 heading to P09 |
| 1398 | Drone1 | team | Drone1 heading to P02 |
| 1405 | Drone2 | team | Drone2 heading to P10 |
| 1418 | Drone1 | team | Drone1 heading to P05 |
| 1430 | Drone2 | team | Drone2 heading to P01 |
| 1456 | Drone1 | team | Drone1 heading to P07 |
| 1468 | Drone1 | team | Drone1 heading to P10 |
| 1470 | Drone2 | team | Drone2 heading to P02 |
| 1486 | Drone1 | team | Drone1 heading to P12 |
| 1490 | Drone2 | team | Drone2 heading to P05 |
| 1499 | Drone1 | team | Drone1 heading to P13 |
| 1527 | Drone2 | team | Drone2 heading to P07 |
| 1531 | Drone1 | team | Drone1 heading to P09 |
| 1540 | Drone1 | team | Drone1 heading to P01 |
| 1540 | Drone1 | team | Drone1 heading home to charge |
| 1540 | Drone2 | team | Drone2 heading to P10 |
| 1558 | Drone2 | team | Drone2 heading to P12 |
| 1558 | Drone2 | team | Drone2 heading home to charge |
| 1614 | Drone1 | team | Drone1 charging at home |
| 1615 | Drone2 | team | Drone2 charging at home |

The model was asked 145 times: 1398.6 s in all, median 9.98 s, longest 10.23 s; 798592 tokens, the largest single choice 11407. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1915 s of the mock's clock.

**Mission: NOT MET** — Drone2's battery fell to 19.9 %, under its 20 % reserve.
