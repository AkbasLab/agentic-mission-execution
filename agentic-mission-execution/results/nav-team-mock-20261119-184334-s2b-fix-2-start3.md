# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-19T18:43:31, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone1 at 0.75 s, Drone2 at 2.96 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 26 | 10 | 16 | 175 |
| P02 | 24 | 10 | 14 | 174 |
| P04 | 5 | 2 | 3 | 278 |
| P05 | 7 | 4 | 3 | 408 |
| P07 | 13 | 5 | 8 | 394 |
| P09 | 9 | 6 | 3 | 513 |
| P10 | 12 | 5 | 7 | 380 |
| P12 | 8 | 4 | 4 | 726 |
| P13 | 7 | 4 | 3 | 530 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 5614 | 29.2 | 1 | 85 | 0 | 0 | 85 | 49 at 5 m/s, 1 at 8 m/s |
| Drone2 | 7186 | 25.0 | 1 | 70 | 0 | 0 | 70 | 61 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 285. Drones in the air are routed 10 m apart.

## What was said (155 messages)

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
| 157 | Drone1 | team | Drone1 going to P12 |
| 170 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone2 |
| 171 | Drone2 | team | Drone2 going to P09 |
| 179 | Drone2 | team | Drone2 going to P01 |
| 180 | Drone1 | team | Drone1 going to P13 |
| 212 | Drone1 | team | Drone1 going to P09 |
| 220 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 221 | Drone2 | team | Drone2 going to P02 |
| 230 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 240 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 241 | Drone2 | team | Drone2 going to P05 |
| 250 | Drone1 | team | Drone1 going to P01 |
| 279 | Drone2 | team | Drone2 going to P07 |
| 292 | Drone2 | team | Drone2 going to P10 |
| 292 | Drone1 | team | Drone1 going to P02 |
| 310 | Drone2 | team | Drone2 going to P07 |
| 312 | Drone1 | team | Drone1 going to P05 |
| 328 | Drone2 | team | Drone2 going to P10 |
| 346 | Drone2 | team | Drone2 going to P12 |
| 350 | Drone1 | team | Drone1 going to P07 |
| 358 | Drone2 | team | Drone2 going to P13 |
| 363 | Drone1 | team | Drone1 going to P10 |
| 381 | Drone1 | team | Drone1 going to P12 |
| 390 | Drone2 | team | Drone2 going to P09 |
| 393 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone2 |
| 399 | Drone2 | team | Drone2 going to P01 |
| 403 | Drone1 | team | Drone1 going to P10 |
| 416 | Drone1 | team | Drone1 going to P12 |
| 428 | Drone1 | team | Drone1 going to P07 |
| 441 | Drone2 | team | Drone2 going to P02 |
| 448 | Drone1 | team | Drone1 going to P09 |
| 461 | Drone2 | team | Drone2 going to P05 |
| 489 | Drone1 | team | Drone1 going to P01 |
| 498 | Drone2 | team | Drone2 going to P07 |
| 511 | Drone2 | team | Drone2 going to P10 |
| 529 | Drone2 | team | Drone2 going to P12 |
| 531 | Drone1 | team | Drone1 going to P02 |
| 542 | Drone2 | team | Drone2 going to P13 |
| 551 | Drone1 | team | Drone1 going to P05 |
| 574 | Drone2 | team | Drone2 going to P09 |
| 582 | Drone2 | team | Drone2 going to P01 |
| 589 | Drone1 | team | Drone1 going to P07 |
| 602 | Drone1 | team | Drone1 going to P10 |
| 620 | Drone1 | team | Drone1 going to P02 |
| 656 | Drone2 | team | Drone2 going to P01 |
| 658 | Drone1 | team | Drone1 holding to avoid Drone2 at P01 |
| 688 | Drone1 | team | Drone1 going to P09 |
| 697 | Drone1 | team | Drone1 holding to avoid Drone2 at P01 |
| 706 | Drone2 | team | Drone2 going to P02 |
| 707 | Drone1 | team | Drone1 holding to avoid Drone2 at P01 |
| 717 | Drone1 | team | Drone1 holding to avoid Drone2 at P01 |
| 726 | Drone2 | team | Drone2 going to P01 |
| 727 | Drone1 | team | Drone1 holding to avoid Drone2 at P01 |
| 737 | Drone1 | team | Drone1 holding to avoid Drone2 at P01 |
| 746 | Drone2 | team | Drone2 going to P02 |
| 747 | Drone1 | team | Drone1 holding to avoid Drone2 at P01 |
| 757 | Drone1 | team | Drone1 holding to avoid Drone2 at P01 |
| 766 | Drone2 | team | Drone2 going to P01 |
| 767 | Drone1 | team | Drone1 going to P13 |
| 775 | Drone1 | team | Drone1 going to P09 |
| 784 | Drone1 | team | Drone1 holding to avoid Drone2 at P01 |
| 786 | Drone2 | team | Drone2 going to P02 |
| 794 | Drone1 | team | Drone1 holding to avoid Drone2 at P01 |
| 804 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 806 | Drone2 | team | Drone2 going to P01 |
| 814 | Drone1 | team | Drone1 holding to avoid Drone2 at P01 |
| 824 | Drone1 | team | Drone1 going to P02 |
| 826 | Drone2 | team | Drone2 holding to avoid Drone1 at P02 |
| 849 | Drone1 | team | Drone1 holding to avoid Drone2 at P01 |
| 856 | Drone2 | team | Drone2 going to P05 |
| 859 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 869 | Drone1 | team | Drone1 going to P01 |
| 886 | Drone2 | team | Drone2 going to P07 |
| 889 | Drone1 | team | Drone1 going to P02 |
| 899 | Drone2 | team | Drone2 going to P10 |
| 909 | Drone1 | team | Drone1 going to P01 |
| 917 | Drone2 | team | Drone2 going to P07 |
| 929 | Drone1 | team | Drone1 going to P02 |
| 935 | Drone2 | team | Drone2 going to P10 |
| 949 | Drone1 | team | Drone1 going to P01 |
| 953 | Drone2 | team | Drone2 going to P07 |
| 969 | Drone1 | team | Drone1 going to P02 |
| 971 | Drone2 | team | Drone2 going to P10 |
| 989 | Drone1 | team | Drone1 going to P01 |
| 989 | Drone2 | team | Drone2 going to P07 |
| 1007 | Drone2 | team | Drone2 going to P02 |
| 1009 | Drone1 | team | Drone1 going to P04 |
| 1027 | Drone1 | team | Drone1 going to P01 |
| 1045 | Drone1 | team | Drone1 holding at P01 due to Drone2 proximity |
| 1049 | Drone2 | team | Drone2 going to P04 |
| 1065 | Drone1 | team | Drone1 going to P02 |
| 1074 | Drone2 | team | Drone2 holding at P04 due to Drone1 proximity |
| 1084 | Drone2 | team | Drone2 going to P01 |
| 1085 | Drone1 | team | Drone1 holding at P02 due to Drone2 proximity |
| 1102 | Drone2 | team | Drone2 holding at P01 due to Drone1 proximity |
| 1105 | Drone1 | team | Drone1 going to P04 |
| 1112 | Drone2 | team | Drone2 holding at P01 due to Drone1 proximity |
| 1122 | Drone2 | team | Drone2 going to P02 |
| 1130 | Drone1 | team | Drone1 holding at P04 due to Drone2 proximity |
| 1142 | Drone2 | team | Drone2 going to P01 |
| 1150 | Drone1 | team | Drone1 holding at P04 due to Drone2 proximity |
| 1162 | Drone2 | team | Drone2 going to P02 |
| 1170 | Drone1 | team | Drone1 holding at P04 due to Drone2 proximity |
| 1182 | Drone2 | team | Drone2 going to P01 |
| 1190 | Drone1 | team | Drone1 holding at P04 due to Drone2 proximity |
| 1202 | Drone2 | team | Drone2 going to P02 |
| 1210 | Drone1 | team | Drone1 holding at P04 due to Drone2 proximity |
| 1222 | Drone2 | team | Drone2 going to P01 |
| 1230 | Drone1 | team | Drone1 going to P05 |
| 1242 | Drone2 | team | Drone2 going to P02 |
| 1243 | Drone1 | team | Drone1 going to P07 |
| 1256 | Drone1 | team | Drone1 going to P09 |
| 1262 | Drone2 | team | Drone2 going to P01 |
| 1282 | Drone2 | team | Drone2 going to P02 |
| 1297 | Drone1 | team | Drone1 going to P13 |
| 1302 | Drone2 | team | Drone2 going to P01 |
| 1305 | Drone1 | team | Drone1 holding at P13 due to Drone2 proximity |
| 1322 | Drone2 | team | Drone2 going to P02 |
| 1325 | Drone1 | team | Drone1 holding at P13 due to Drone2 proximity |
| 1342 | Drone2 | team | Drone2 going to P01 |
| 1345 | Drone1 | team | Drone1 going to P10 |
| 1362 | Drone2 | team | Drone2 going to P02 |
| 1369 | Drone1 | team | Drone1 going to P12 |
| 1382 | Drone1 | team | Drone1 going to P01 |
| 1382 | Drone2 | team | Drone2 going to P04 |
| 1407 | Drone2 | team | Drone2 holding at P04 due to Drone1 proximity |
| 1432 | Drone1 | team | Drone1 going to P02 |
| 1437 | Drone2 | team | Drone2 holding at P04 due to Drone1 proximity |
| 1447 | Drone2 | team | Drone2 going to P01 |
| 1452 | Drone1 | team | Drone1 holding at P02 due to Drone2 proximity |
| 1465 | Drone2 | team | Drone2 going to P04 |
| 1472 | Drone1 | team | Drone1 holding at P02 due to Drone2 proximity |
| 1483 | Drone2 | team | Drone2 going to P01 |
| 1492 | Drone1 | team | Drone1 holding at P02 due to Drone2 proximity |
| 1501 | Drone2 | team | Drone2 going home to land and report |
| 1512 | Drone1 | team | Drone1 going to P01 |
| 1532 | Drone1 | team | Drone1 going to P02 |
| 1545 | Drone2 | team | Drone2 is going to charge before finishing the mission |
| 1552 | Drone1 | team | Drone1 going home to land and report |
| 1612 | Drone1 | team | Drone1 has finished the mission and is reporting. |
| 1612 | Drone1 | command | Drone1 has completed its patrol and is landing to report. |
| 1845 | Drone2 | team | Drone2 has finished the mission and is reporting. |
| 1845 | Drone2 | command | Drone2 has completed the patrol mission. |

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 175.3 s before the order, 117.9 s after it (21 visits after)
  - P02: longest wait 173.6 s before the order, 100.0 s after it (19 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 26.6 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1612 s, Drone2 1842 s

## Reports to Command (2)

- 1612 s, Drone1: Drone1 has completed its patrol and is landing to report.
- 1845 s, Drone2: Drone2 has completed the patrol mission.

The model was asked 197 times: 1809.1 s in all, median 10.18 s, longest 11.99 s; 1209674 tokens, the largest single choice 13439. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1845 s of the mock's clock.

**Mission: NOT MET** — Drone1 ended after 1612 s of a 1650 s patrol.
