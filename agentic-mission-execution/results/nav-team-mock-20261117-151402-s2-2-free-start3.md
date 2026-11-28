# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-17T15:13:54, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone1 at 0.75 s, Drone2 at 2.96 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 17 | 7 | 10 | 388 |
| P02 | 16 | 7 | 9 | 386 |
| P05 | 16 | 6 | 10 | 405 |
| P07 | 23 | 9 | 14 | 366 |
| P09 | 15 | 8 | 7 | 234 |
| P10 | 22 | 9 | 13 | 275 |
| P12 | 10 | 5 | 5 | 301 |
| P13 | 13 | 8 | 5 | 289 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 6613 | 21.0 | 1 | 97 | 1 | 0 | 95 | 60 at 5 m/s |
| Drone2 | 9813 | 25.9 | 2 | 103 | 0 | 0 | 102 | 5 at 5 m/s, 70 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 336. Drones in the air are routed 10 m apart.

## What was said (197 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone1 | team | Drone1 going to P01 |
| 9 | Drone2 | team | Drone2 going to P02 |
| 46 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 56 | Drone1 | team | Drone1 going to P05 |
| 68 | Drone2 | team | Drone2 going to P07 |
| 86 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 108 | Drone2 | team | Drone2 going to P10 |
| 116 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 126 | Drone1 | team | Drone1 going to P07 |
| 126 | Drone2 | team | Drone2 going to P12 |
| 139 | Drone2 | team | Drone2 going to P13 |
| 139 | Drone1 | team | Drone1 going to P10 |
| 157 | Drone1 | team | Drone1 going to P09 |
| 171 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 182 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 186 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 192 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 201 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 202 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 212 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 216 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 222 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 231 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 232 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 242 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 246 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 252 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 261 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 262 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 272 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 276 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 282 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 291 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 292 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 302 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 306 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 312 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 321 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 322 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 332 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 336 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 342 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 351 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 352 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 362 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 366 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 372 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 381 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 382 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 392 | Drone1 | team | Drone1 going to P01 |
| 396 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 411 | Drone2 | team | Drone2 going to P09 |
| 416 | Drone2 | team | Drone2 going to P10 |
| 432 | Drone2 | team | Drone2 going to P12 |
| 434 | Drone1 | team | Drone1 going to P02 |
| 440 | Drone2 | team | Drone2 going to P13 |
| 454 | Drone1 | team | Drone1 going to P05 |
| 460 | Drone2 | team | Drone2 going to P01 |
| 491 | Drone2 | team | Drone2 going to P02 |
| 492 | Drone1 | team | Drone1 going to P07 |
| 504 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 505 | Drone1 | team | Drone1 going to P10 |
| 519 | Drone2 | team | Drone2 going to P05 |
| 523 | Drone1 | team | Drone1 going to P07 |
| 541 | Drone1 | team | Drone1 going to P10 |
| 542 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 557 | Drone2 | team | Drone2 going to P07 |
| 559 | Drone1 | team | Drone1 going to P12 |
| 565 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 571 | Drone1 | team | Drone1 going to P13 |
| 580 | Drone2 | team | Drone2 going to P10 |
| 592 | Drone2 | team | Drone2 going to P09 |
| 603 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 607 | Drone2 | team | Drone2 going to P01 |
| 613 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 623 | Drone1 | team | Drone1 going to P09 |
| 632 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 633 | Drone2 | team | Drone2 going to P02 |
| 642 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 646 | Drone2 | team | Drone2 going to P05 |
| 652 | Drone1 | team | Drone1 going to P01 |
| 669 | Drone2 | team | Drone2 going to P07 |
| 677 | Drone2 | team | Drone2 going to P10 |
| 689 | Drone2 | team | Drone2 going to P12 |
| 694 | Drone1 | team | Drone1 going to P02 |
| 697 | Drone2 | team | Drone2 going to P13 |
| 714 | Drone1 | team | Drone1 going to P05 |
| 717 | Drone2 | team | Drone2 going to P09 |
| 722 | Drone2 | team | Drone2 going to P01 |
| 748 | Drone2 | team | Drone2 going to P02 |
| 751 | Drone1 | team | Drone1 going to P07 |
| 761 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 764 | Drone1 | team | Drone1 going to P10 |
| 782 | Drone1 | team | Drone1 going to P12 |
| 791 | Drone2 | team | Drone2 going to P05 |
| 795 | Drone1 | team | Drone1 going to P13 |
| 814 | Drone2 | team | Drone2 going to P07 |
| 822 | Drone2 | team | Drone2 going to P10 |
| 827 | Drone1 | team | Drone1 going to P09 |
| 834 | Drone2 | team | Drone2 going to P01 |
| 835 | Drone1 | team | Drone1 going to P13 |
| 844 | Drone1 | team | Drone1 going to P02 |
| 859 | Drone2 | team | Drone2 going to P05 |
| 876 | Drone1 | team | Drone1 going to P01 |
| 878 | Drone2 | team | Drone2 going to P07 |
| 886 | Drone2 | team | Drone2 going to P10 |
| 896 | Drone1 | team | Drone1 going to P02 |
| 897 | Drone2 | team | Drone2 going to P07 |
| 909 | Drone2 | team | Drone2 going to P10 |
| 916 | Drone1 | team | Drone1 going to P05 |
| 920 | Drone2 | team | Drone2 going to P07 |
| 932 | Drone2 | team | Drone2 going to P10 |
| 943 | Drone2 | team | Drone2 going to P12 |
| 951 | Drone2 | team | Drone2 going to P13 |
| 954 | Drone1 | team | Drone1 going to P07 |
| 967 | Drone1 | team | Drone1 going to P10 |
| 971 | Drone2 | team | Drone2 going to P09 |
| 977 | Drone2 | team | Drone2 going to P01 |
| 985 | Drone1 | team | Drone1 going to P07 |
| 1003 | Drone1 | team | Drone1 going to P10 |
| 1003 | Drone2 | team | Drone2 going to P02 |
| 1015 | Drone2 | team | Drone2 going to P05 |
| 1021 | Drone1 | team | Drone1 going to P07 |
| 1039 | Drone1 | team | Drone1 going to P10 |
| 1039 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 1049 | Drone2 | team | Drone2 going to P07 |
| 1057 | Drone1 | team | Drone1 going to P12 |
| 1057 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 1067 | Drone2 | team | Drone2 going to P10 |
| 1069 | Drone1 | team | Drone1 going to P13 |
| 1078 | Drone2 | team | Drone2 going to P07 |
| 1090 | Drone2 | team | Drone2 going to P09 |
| 1101 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 1115 | Drone2 | team | Drone2 going to P01 |
| 1116 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 1131 | Drone1 | team | Drone1 going to P09 |
| 1140 | Drone1 | team | Drone1 going to P13 |
| 1141 | Drone2 | team | Drone2 going to P02 |
| 1148 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 1154 | Drone2 | team | Drone2 going to P05 |
| 1163 | Drone1 | team | Drone1 going to P01 |
| 1177 | Drone2 | team | Drone2 going to P07 |
| 1185 | Drone2 | team | Drone2 going to P10 |
| 1197 | Drone2 | team | Drone2 going to P07 |
| 1208 | Drone2 | team | Drone2 going to P10 |
| 1214 | Drone1 | team | Drone1 going to P02 |
| 1220 | Drone2 | team | Drone2 going to P07 |
| 1231 | Drone2 | team | Drone2 going to P05 |
| 1234 | Drone1 | team | Drone1 going to P09 |
| 1239 | Drone2 | team | Drone2 going to P01 |
| 1259 | Drone1 | team | Drone1 going to P10 |
| 1260 | Drone2 | team | Drone2 going to P02 |
| 1272 | Drone2 | team | Drone2 going to P05 |
| 1284 | Drone1 | team | Drone1 going to P07 |
| 1296 | Drone2 | team | Drone2 going to P01 |
| 1302 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 1316 | Drone2 | team | Drone2 going to P09 |
| 1317 | Drone1 | team | Drone1 going to P12 |
| 1337 | Drone1 | team | Drone1 going to P13 |
| 1344 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 1369 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 1374 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 1384 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 1384 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 1394 | Drone2 | team | Drone2 returning home to charge |
| 1399 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 1414 | Drone1 | team | Drone1 going to P09 |
| 1422 | Drone1 | team | Drone1 going to P01 |
| 1442 | Drone2 | team | Drone2 charging at home |
| 1464 | Drone1 | team | Drone1 going to P02 |
| 1484 | Drone1 | team | Drone1 going to P05 |
| 1522 | Drone1 | team | Drone1 going to P07 |
| 1535 | Drone1 | team | Drone1 going to P10 |
| 1553 | Drone1 | team | Drone1 going to P12 |
| 1562 | Drone2 | team | Drone2 taking off to patrol P01, P02, P05 |
| 1565 | Drone1 | team | Drone1 going to P13 |
| 1567 | Drone2 | team | Drone2 going to P01 |
| 1592 | Drone2 | team | Drone2 going to P02 |
| 1597 | Drone1 | team | Drone1 going to P09 |
| 1605 | Drone2 | team | Drone2 going to P05 |
| 1606 | Drone1 | team | Drone1 going to P13 |
| 1614 | Drone1 | team | Drone1 going to P01 |
| 1628 | Drone2 | team | Drone2 going to P07 |
| 1636 | Drone2 | team | Drone2 going to P10 |
| 1648 | Drone2 | team | Drone2 going to P09 |
| 1663 | Drone2 | team | Drone2 going to P12 |
| 1665 | Drone1 | team | Drone1 going to P02 |
| 1685 | Drone1 | team | Drone1 going to P05 |
| 1686 | Drone2 | team | Drone2 going to P13 |
| 1706 | Drone2 | team | Drone2 going to P01 |
| 1722 | Drone1 | team | Drone1 going to P02 |
| 1722 | Drone1 | team | Drone1 going home to charge |
| 1737 | Drone2 | team | Drone2 going to P02 |
| 1750 | Drone2 | team | Drone2 going to P05 |
| 1773 | Drone2 | team | Drone2 going to P07 |
| 1781 | Drone2 | team | Drone2 going to P10 |
| 1793 | Drone2 | team | Drone2 going home, patrol over |

The model was asked 260 times: 2284.5 s in all, median 10.04 s, longest 11.29 s; 1499024 tokens, the largest single choice 11856. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

2054 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.9 m in the air, all landed on their pads.
