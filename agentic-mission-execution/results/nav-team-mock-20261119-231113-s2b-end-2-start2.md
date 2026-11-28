# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-19T23:11:10, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.46 s, Drone1 at 1.91 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 26 | 9 | 17 | 173 |
| P02 | 25 | 8 | 17 | 168 |
| P04 | 4 | 2 | 2 | 265 |
| P05 | 9 | 5 | 4 | 397 |
| P07 | 13 | 9 | 4 | 417 |
| P09 | 6 | 3 | 3 | 1018 |
| P10 | 11 | 7 | 4 | 417 |
| P12 | 4 | 2 | 2 | 1058 |
| P13 | 5 | 3 | 2 | 1026 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 5299 | 32.0 | 1 | 77 | 0 | 0 | 75 | 49 at 5 m/s |
| Drone2 | 6126 | 28.6 | 1 | 81 | 0 | 0 | 79 | 56 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 4 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 306. Drones in the air are routed 10 m apart.

## What was said (154 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone2 | team | Drone2 going to P01 |
| 18 | Drone1 | team | Drone1 going to P05 |
| 46 | Drone2 | team | Drone2 going to P02 |
| 47 | Drone1 | team | Drone1 going to P07 |
| 60 | Drone1 | team | Drone1 going to P10 |
| 66 | Drone2 | team | Drone2 going to P09 |
| 78 | Drone1 | team | Drone1 going to P12 |
| 90 | Drone1 | team | Drone1 going to P13 |
| 121 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 122 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 131 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 at P13 |
| 132 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 141 | Drone2 | team | Drone2 going to P10 |
| 142 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 152 | Drone1 | team | Drone1 going to P09 |
| 161 | Drone1 | team | Drone1 going to P13 |
| 166 | Drone2 | team | Drone2 going to P07 |
| 169 | Drone1 | team | Drone1 going to P09 |
| 178 | Drone1 | team | Drone1 going to P01 |
| 184 | Drone2 | team | Drone2 going to P05 |
| 197 | Drone2 | team | Drone2 going to P02 |
| 220 | Drone1 | team | Drone1 going to P05 |
| 235 | Drone2 | team | Drone2 going to P01 |
| 250 | Drone1 | team | Drone1 going to P07 |
| 255 | Drone2 | team | Drone2 going to P02 |
| 263 | Drone1 | team | Drone1 going to P10 |
| 275 | Drone2 | team | Drone2 going to P01 |
| 281 | Drone1 | team | Drone1 going to P07 |
| 295 | Drone2 | team | Drone2 going to P02 |
| 299 | Drone1 | team | Drone1 going to P10 |
| 315 | Drone2 | team | Drone2 going to P01 |
| 317 | Drone1 | team | Drone1 going to P07 |
| 335 | Drone1 | team | Drone1 going to P02 |
| 335 | Drone2 | team | Drone2 going to P05 |
| 365 | Drone2 | team | Drone2 going to P07 |
| 377 | Drone1 | team | Drone1 going to P01 |
| 378 | Drone2 | team | Drone2 going to P10 |
| 396 | Drone2 | team | Drone2 going to P12 |
| 397 | Drone1 | team | Drone1 going to P02 |
| 408 | Drone2 | team | Drone2 going to P13 |
| 417 | Drone1 | team | Drone1 going to P05 |
| 440 | Drone2 | team | Drone2 going to P09 |
| 449 | Drone2 | team | Drone2 going to P01 |
| 454 | Drone1 | team | Drone1 going to P07 |
| 467 | Drone1 | team | Drone1 going to P10 |
| 485 | Drone1 | team | Drone1 going to P12 |
| 491 | Drone2 | team | Drone2 going to P02 |
| 498 | Drone1 | team | Drone1 going to P13 |
| 511 | Drone2 | team | Drone2 going to P05 |
| 530 | Drone1 | team | Drone1 going to P09 |
| 538 | Drone1 | team | Drone1 going to P01 |
| 548 | Drone2 | team | Drone2 going to P07 |
| 561 | Drone2 | team | Drone2 going to P10 |
| 579 | Drone2 | team | Drone2 going to P12 |
| 580 | Drone1 | team | Drone1 going to P02 |
| 592 | Drone2 | team | Drone2 going to P13 |
| 600 | Drone1 | team | Drone1 going to P01 |
| 620 | Drone1 | team | Drone1 going to P02 |
| 624 | Drone2 | team | Drone2 going to P09 |
| 632 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 640 | Drone1 | team | Drone1 going to P01 |
| 642 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 652 | Drone2 | team | Drone2 going to P02 |
| 660 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 677 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 680 | Drone1 | team | Drone1 going to P05 |
| 687 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 697 | Drone2 | team | Drone2 going to P01 |
| 710 | Drone1 | team | Drone1 going to P07 |
| 717 | Drone2 | team | Drone2 going to P02 |
| 723 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 737 | Drone2 | team | Drone2 going to P01 |
| 743 | Drone1 | team | Drone1 going to P10 |
| 757 | Drone2 | team | Drone2 going to P02 |
| 761 | Drone1 | team | Drone1 going to P07 |
| 777 | Drone2 | team | Drone2 going to P01 |
| 779 | Drone1 | team | Drone1 going to P10 |
| 797 | Drone1 | team | Drone1 going to P07 |
| 797 | Drone2 | team | Drone2 going to P02 |
| 815 | Drone1 | team | Drone1 going to P01 |
| 817 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 827 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 851 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 857 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 867 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 871 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 877 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 887 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 891 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 897 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 907 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 911 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 917 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 927 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 931 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 937 | Drone2 | team | Drone2 going to P05 |
| 951 | Drone1 | team | Drone1 going to P02 |
| 971 | Drone1 | team | Drone1 going to P01 |
| 975 | Drone2 | team | Drone2 going to P07 |
| 988 | Drone2 | team | Drone2 going to P10 |
| 991 | Drone1 | team | Drone1 going to P02 |
| 1006 | Drone2 | team | Drone2 going to P01 |
| 1011 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 1031 | Drone1 | team | Drone1 going to P04 |
| 1046 | Drone2 | team | Drone2 going to P02 |
| 1056 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P01 |
| 1066 | Drone2 | team | Drone2 going to P01 |
| 1076 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 1086 | Drone2 | team | Drone2 going to P02 |
| 1096 | Drone1 | team | Drone1 going to P01 |
| 1106 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 1114 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 1126 | Drone2 | team | Drone2 going to P04 |
| 1134 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 1151 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 1154 | Drone1 | team | Drone1 going to P02 |
| 1171 | Drone2 | team | Drone2 going to P01 |
| 1174 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P04 |
| 1189 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P02 |
| 1194 | Drone1 | team | Drone1 going to P04 |
| 1209 | Drone2 | team | Drone2 going to P02 |
| 1219 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P01 |
| 1229 | Drone2 | team | Drone2 going to P01 |
| 1239 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 1249 | Drone2 | team | Drone2 going to P02 |
| 1259 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 1269 | Drone2 | team | Drone2 going to P01 |
| 1279 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 1289 | Drone2 | team | Drone2 going to P02 |
| 1299 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P01 |
| 1309 | Drone2 | team | Drone2 going to P01 |
| 1319 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 1329 | Drone2 | team | Drone2 going to P02 |
| 1339 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P01 |
| 1349 | Drone2 | team | Drone2 going to P01 |
| 1359 | Drone1 | team | Drone1 going to P05 |
| 1369 | Drone2 | team | Drone2 going to P02 |
| 1372 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P01 |
| 1389 | Drone2 | team | Drone2 going to P01 |
| 1392 | Drone1 | team | Drone1 going to P07 |
| 1405 | Drone1 | team | Drone1 going to P10 |
| 1409 | Drone2 | team | Drone2 going to P02 |
| 1423 | Drone1 | team | Drone1 going to P01 |
| 1429 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 1459 | Drone2 | team | Drone2 going to P04 |
| 1463 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 1483 | Drone1 | team | Drone1 going to P02 |
| 1484 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 1494 | Drone2 | team | Drone2 going to P01 before heading home |
| 1503 | Drone1 | team | Drone1 heading home due to low battery. |
| 1512 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1522 | Drone2 | team | Drone2 heading home due to low battery. |
| 1683 | Drone1 | command | Drone1 reporting: the patrol is complete. |
| 1685 | Drone2 | command | Drone2 reporting: the patrol is complete. |

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 173.3 s before the order, 139.9 s after it (18 visits after)
  - P02: longest wait 168.6 s before the order, 153.5 s after it (18 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 55.5 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1681 s, Drone2 1685 s

## Reports to Command (2)

- 1683 s, Drone1: Drone1 reporting: the patrol is complete.
- 1685 s, Drone2: Drone2 reporting: the patrol is complete.

The model was asked 207 times: 1894.3 s in all, median 10.27 s, longest 12.14 s; 1287648 tokens, the largest single choice 13636. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1685 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
