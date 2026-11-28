# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-19T22:11:10, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone2 at 2.85 s, Drone1 at 4.11 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 24 | 11 | 13 | 173 |
| P02 | 21 | 10 | 11 | 168 |
| P04 | 8 | 4 | 4 | 141 |
| P05 | 7 | 3 | 4 | 744 |
| P07 | 12 | 6 | 6 | 731 |
| P09 | 6 | 4 | 2 | 1023 |
| P10 | 11 | 6 | 5 | 713 |
| P12 | 4 | 3 | 1 | 1063 |
| P13 | 5 | 4 | 1 | 1031 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 5363 | 30.5 | 1 | 95 | 0 | 0 | 94 | 52 at 5 m/s |
| Drone2 | 5546 | 29.6 | 1 | 92 | 0 | 0 | 91 | 48 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 386. Drones in the air are routed 10 m apart.

## What was said (185 messages)

| At s | From | To | Text |
|---|---|---|---|
| 9 | Drone2 | team | Drone2 going to P01 |
| 20 | Drone1 | team | Drone1 going to P05 |
| 49 | Drone2 | team | Drone2 going to P02 |
| 49 | Drone1 | team | Drone1 going to P07 |
| 62 | Drone1 | team | Drone1 going to P10 |
| 69 | Drone2 | team | Drone2 going to P09 |
| 80 | Drone1 | team | Drone1 going to P12 |
| 93 | Drone1 | team | Drone1 going to P13 |
| 124 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 125 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 134 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 at P13 |
| 135 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 144 | Drone2 | team | Drone2 going to P10 |
| 145 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 155 | Drone1 | team | Drone1 going to P09 |
| 163 | Drone1 | team | Drone1 going to P13 |
| 169 | Drone2 | team | Drone2 going to P07 |
| 172 | Drone1 | team | Drone1 going to P09 |
| 180 | Drone1 | team | Drone1 going to P01 |
| 187 | Drone2 | team | Drone2 going to P05 |
| 200 | Drone2 | team | Drone2 going to P02 |
| 222 | Drone1 | team | Drone1 going to P05 |
| 237 | Drone2 | team | Drone2 going to P01 |
| 252 | Drone1 | team | Drone1 going to P07 |
| 257 | Drone2 | team | Drone2 going to P02 |
| 265 | Drone1 | team | Drone1 going to P10 |
| 277 | Drone2 | team | Drone2 going to P01 |
| 283 | Drone1 | team | Drone1 going to P07 |
| 297 | Drone2 | team | Drone2 going to P02 |
| 301 | Drone1 | team | Drone1 going to P10 |
| 317 | Drone2 | team | Drone2 going to P01 |
| 319 | Drone1 | team | Drone1 going to P12 |
| 332 | Drone1 | team | Drone1 going to P13 |
| 337 | Drone2 | team | Drone2 going to P02 |
| 357 | Drone2 | team | Drone2 going to P07 |
| 364 | Drone1 | team | Drone1 going to P09 |
| 372 | Drone1 | team | Drone1 going to P01 |
| 398 | Drone2 | team | Drone2 going to P10 |
| 414 | Drone1 | team | Drone1 going to P02 |
| 416 | Drone2 | team | Drone2 going to P12 |
| 428 | Drone2 | team | Drone2 going to P13 |
| 434 | Drone1 | team | Drone1 going to P05 |
| 460 | Drone2 | team | Drone2 going to P09 |
| 469 | Drone2 | team | Drone2 going to P01 |
| 472 | Drone1 | team | Drone1 going to P07 |
| 485 | Drone1 | team | Drone1 going to P10 |
| 503 | Drone1 | team | Drone1 going to P07 |
| 511 | Drone2 | team | Drone2 going to P02 |
| 521 | Drone1 | team | Drone1 going to P10 |
| 531 | Drone2 | team | Drone2 going to P01 |
| 539 | Drone1 | team | Drone1 going to P07 |
| 551 | Drone2 | team | Drone2 going to P05 |
| 557 | Drone1 | team | Drone1 going to P10 |
| 575 | Drone1 | team | Drone1 going to P12 |
| 581 | Drone2 | team | Drone2 going to P07 |
| 587 | Drone1 | team | Drone1 going to P13 |
| 594 | Drone2 | team | Drone2 going to P10 |
| 612 | Drone2 | team | Drone2 going to P01 |
| 619 | Drone1 | team | Drone1 going to P09 |
| 628 | Drone1 | team | Drone1 going to P02 |
| 652 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 653 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 at P01 |
| 662 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 663 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 at P01 |
| 672 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 673 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 at P01 |
| 682 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 683 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 at P01 |
| 692 | Drone2 | team | Drone2 going to P05 |
| 693 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 703 | Drone1 | team | Drone1 going to P01 |
| 722 | Drone2 | team | Drone2 going to P07 |
| 723 | Drone1 | team | Drone1 going to P02 |
| 735 | Drone2 | team | Drone2 going to P10 |
| 743 | Drone1 | team | Drone1 going to P01 |
| 753 | Drone2 | team | Drone2 going to P07 |
| 763 | Drone1 | team | Drone1 going to P02 |
| 771 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 781 | Drone2 | team | Drone2 going to P01 |
| 783 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 793 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 816 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 823 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 at P01 |
| 826 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 833 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 at P01 |
| 836 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 843 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 at P01 |
| 846 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 853 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 at P01 |
| 856 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 863 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 at P01 |
| 866 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 873 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 at P01 |
| 876 | Drone2 | team | Drone2 going to P05 |
| 883 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 893 | Drone1 | team | Drone1 going to P01 |
| 906 | Drone2 | team | Drone2 going to P07 |
| 913 | Drone1 | team | Drone1 going to P02 |
| 919 | Drone2 | team | Drone2 going to P10 |
| 933 | Drone1 | team | Drone1 going to P01 |
| 937 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone1 |
| 947 | Drone2 | team | Drone2 going to P02 |
| 953 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 963 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 985 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 at P01 |
| 993 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 at P02 |
| 995 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 at P01 |
| 1003 | Drone1 | team | Drone1 going to P04 |
| 1005 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1015 | Drone2 | team | Drone2 going to P01 |
| 1021 | Drone1 | team | Drone1 holding at P04 to avoid collision with Drone2 |
| 1035 | Drone2 | team | Drone2 going to P02 |
| 1051 | Drone1 | team | Drone1 going to P01 |
| 1055 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1065 | Drone2 | team | Drone2 going to P04 |
| 1069 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1079 | Drone1 | team | Drone1 going to P02 |
| 1090 | Drone2 | team | Drone2 going to P01 |
| 1099 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1108 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 1118 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 1128 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 1129 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 at P01 |
| 1138 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 1139 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 at P01 |
| 1148 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 1149 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 at P01 |
| 1158 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 1159 | Drone1 | team | Drone1 going to P04 |
| 1168 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P04 |
| 1178 | Drone2 | team | Drone2 going to P02 |
| 1184 | Drone1 | team | Drone1 holding at P04 to avoid collision with Drone2 |
| 1194 | Drone1 | team | Drone1 going to P01 |
| 1198 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 at P01 |
| 1212 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 at P02 |
| 1218 | Drone2 | team | Drone2 going to P04 |
| 1222 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1232 | Drone1 | team | Drone1 going to P02 |
| 1243 | Drone2 | team | Drone2 going to P01 |
| 1252 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1261 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 1271 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 1272 | Drone1 | team | Drone1 going to P04 |
| 1281 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1291 | Drone2 | team | Drone2 going to P02 |
| 1297 | Drone1 | team | Drone1 holding at P04 to avoid collision with Drone2 |
| 1307 | Drone1 | team | Drone1 going to P01 |
| 1311 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1321 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1325 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 at P02 |
| 1335 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 at P02 |
| 1341 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 at P01 |
| 1345 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 at P02 |
| 1351 | Drone2 | team | Drone2 going to P04 |
| 1355 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1365 | Drone1 | team | Drone1 going to P02 |
| 1376 | Drone2 | team | Drone2 going to P01 |
| 1385 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1394 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 1404 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 at P02 |
| 1405 | Drone1 | team | Drone1 going to P04 |
| 1414 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1424 | Drone2 | team | Drone2 going to P02 |
| 1430 | Drone1 | team | Drone1 holding at P04 to avoid collision with Drone2 |
| 1440 | Drone1 | team | Drone1 going to P01 |
| 1444 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1458 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 at P02 |
| 1464 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 at P01 |
| 1468 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 at P02 |
| 1474 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 at P01 |
| 1478 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 at P02 |
| 1484 | Drone2 | team | Drone2 going to P04 |
| 1488 | Drone1 | team | Drone1 going to P02 |
| 1508 | Drone1 | team | Drone1 going to P01 |
| 1509 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 |
| 1528 | Drone1 | team | Drone1 going to P02 |
| 1529 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 |
| 1539 | Drone2 | team | Drone2 going to P01 |
| 1548 | Drone1 | team | Drone1 returning home to land and report |
| 1557 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1567 | Drone2 | team | Drone2 returning home to land and report |
| 1608 | Drone1 | team | Drone1 is going to land and charge before the patrol ends |
| 1611 | Drone2 | team | Drone2 is going to land and charge before the patrol ends |
| 1908 | Drone1 | command | Drone1 is landing and reporting: the patrol is complete. |
| 1911 | Drone2 | command | Drone2 has completed its patrol and is now landed and ready to report. |

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 173.1 s before the order, 103.3 s after it (16 visits after)
  - P02: longest wait 168.6 s before the order, 150.0 s after it (14 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 20.5 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1904 s, Drone2 1908 s

## Reports to Command (2)

- 1908 s, Drone1: Drone1 is landing and reporting: the patrol is complete.
- 1911 s, Drone2: Drone2 has completed its patrol and is now landed and ready to report.

The model was asked 270 times: 2501.0 s in all, median 10.60 s, longest 13.11 s; 1708994 tokens, the largest single choice 13658. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1911 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
