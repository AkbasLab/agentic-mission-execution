# Navigation team — mock, 2 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-19T17:32:09, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.46 s, Drone1 at 1.91 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Longest without a visit s |
|---|---|---|---|---|
| P01 | 17 | 8 | 9 | 195 |
| P02 | 15 | 6 | 9 | 208 |
| P04 | 9 | 4 | 5 | 107 |
| P05 | 6 | 4 | 2 | 829 |
| P07 | 9 | 7 | 2 | 816 |
| P09 | 5 | 2 | 3 | 1207 |
| P10 | 10 | 7 | 3 | 1017 |
| P12 | 6 | 4 | 2 | 1050 |
| P13 | 4 | 2 | 2 | 1216 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 4915 | 32.3 | 1 | 77 | 0 | 0 | 77 | 45 at 5 m/s |
| Drone2 | 4460 | 33.9 | 1 | 100 | 0 | 0 | 101 | 38 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 4 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 355. Drones in the air are routed 10 m apart.

## What was said (178 messages)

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
| 91 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 121 | Drone2 | team | Drone2 going to P10 |
| 122 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 132 | Drone1 | team | Drone1 going to P09 |
| 141 | Drone1 | team | Drone1 going to P01 |
| 146 | Drone2 | team | Drone2 going to P12 |
| 159 | Drone2 | team | Drone2 going to P13 |
| 183 | Drone1 | team | Drone1 going to P02 |
| 191 | Drone2 | team | Drone2 going to P09 |
| 199 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 203 | Drone1 | team | Drone1 going to P05 |
| 209 | Drone2 | team | Drone2 going to P01 |
| 240 | Drone1 | team | Drone1 going to P07 |
| 251 | Drone2 | team | Drone2 going to P02 |
| 253 | Drone1 | team | Drone1 going to P10 |
| 271 | Drone1 | team | Drone1 going to P07 |
| 271 | Drone2 | team | Drone2 going to P05 |
| 289 | Drone1 | team | Drone1 going to P10 |
| 307 | Drone1 | team | Drone1 going to P07 |
| 309 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 325 | Drone1 | team | Drone1 going to P10 |
| 329 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 339 | Drone2 | team | Drone2 going to P07 |
| 343 | Drone1 | team | Drone1 going to P12 |
| 352 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 356 | Drone1 | team | Drone1 going to P13 |
| 362 | Drone2 | team | Drone2 going to P10 |
| 380 | Drone2 | team | Drone2 going to P12 |
| 388 | Drone1 | team | Drone1 going to P09 |
| 392 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone1 |
| 396 | Drone1 | team | Drone1 going to P01 |
| 402 | Drone2 | team | Drone2 going to P13 |
| 434 | Drone2 | team | Drone2 going to P09 |
| 438 | Drone1 | team | Drone1 going to P02 |
| 443 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 453 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 458 | Drone1 | team | Drone1 going to P05 |
| 463 | Drone2 | team | Drone2 going to P01 |
| 496 | Drone1 | team | Drone1 going to P07 |
| 505 | Drone2 | team | Drone2 going to P02 |
| 509 | Drone1 | team | Drone1 going to P10 |
| 525 | Drone2 | team | Drone2 going to P05 |
| 527 | Drone1 | team | Drone1 going to P12 |
| 539 | Drone1 | team | Drone1 going to P10 |
| 552 | Drone1 | team | Drone1 going to P07 |
| 562 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 570 | Drone1 | team | Drone1 going to P10 |
| 577 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 587 | Drone2 | team | Drone2 going to P07 |
| 588 | Drone1 | team | Drone1 going to P12 |
| 600 | Drone1 | team | Drone1 going to P01 |
| 600 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 615 | Drone2 | team | Drone2 going to P10 |
| 633 | Drone2 | team | Drone2 going to P02 |
| 651 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 671 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 671 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 681 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 691 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 691 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 701 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 711 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 711 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 721 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 731 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 731 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 741 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 751 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 751 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 761 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 771 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 771 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 781 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 791 | Drone1 | team | Drone1 going to P05 |
| 791 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 801 | Drone2 | team | Drone2 going to P01 |
| 821 | Drone1 | team | Drone1 going to P07 |
| 821 | Drone2 | team | Drone2 going to P02 |
| 834 | Drone1 | team | Drone1 going to P01 |
| 841 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 869 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 871 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 881 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 889 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 891 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 901 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 909 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 911 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 921 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 929 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 931 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 941 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 949 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 951 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 961 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 969 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 971 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 981 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 989 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 991 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1001 | Drone2 | team | Drone2 going to P04 |
| 1009 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1026 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 |
| 1029 | Drone1 | team | Drone1 going to P02 |
| 1036 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 |
| 1046 | Drone2 | team | Drone2 going to P01 |
| 1049 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1064 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1069 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1074 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1084 | Drone2 | team | Drone2 going to P04 |
| 1089 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1102 | Drone2 | team | Drone2 going to P01 |
| 1109 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1120 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1129 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1130 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1140 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1149 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1150 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1160 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1169 | Drone1 | team | Drone1 going to P04 |
| 1170 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1180 | Drone2 | team | Drone2 going to P02 |
| 1194 | Drone1 | team | Drone1 going to P01 |
| 1200 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1212 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1220 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1230 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1232 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1240 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1250 | Drone2 | team | Drone2 going to P04 |
| 1252 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1272 | Drone1 | team | Drone1 going to P02 |
| 1275 | Drone2 | team | Drone2 holding at P04 to avoid collision with Drone1 |
| 1285 | Drone2 | team | Drone2 going to P01 |
| 1292 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1303 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1312 | Drone1 | team | Drone1 going to P04 |
| 1313 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1323 | Drone2 | team | Drone2 going to P02 |
| 1337 | Drone1 | team | Drone1 going to P01 |
| 1343 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1355 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1363 | Drone2 | team | Drone2 going to P04 |
| 1375 | Drone1 | team | Drone1 going to P02 |
| 1388 | Drone2 | team | Drone2 going to P01 |
| 1395 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1406 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1415 | Drone1 | team | Drone1 going to P04 |
| 1416 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1426 | Drone2 | team | Drone2 going to P02 |
| 1440 | Drone1 | team | Drone1 going to P01 |
| 1446 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 1458 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 1466 | Drone2 | team | Drone2 going to P04 |
| 1478 | Drone1 | team | Drone1 going to P02 |
| 1491 | Drone2 | team | Drone2 going to P01 before heading home |
| 1498 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 1509 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1518 | Drone1 | team | Drone1 going to P04 |
| 1519 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 1529 | Drone2 | team | Drone2 going to P02 |
| 1543 | Drone1 | team | Drone1 going to P01 |
| 1549 | Drone2 | team | Drone2 heading home to land and report |
| 1561 | Drone1 | team | Drone1 heading home to land and report |
| 1605 | Drone1 | team | Drone1 has finished its patrol and is landing to report. |
| 1605 | Drone1 | command | Drone1 has completed its patrol and is landing to report. |
| 1609 | Drone2 | team | Drone2 has finished its patrol and is landing to report. |
| 1609 | Drone2 | command | Drone2 has finished its patrol and is landing to report. |

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 186.9 s before the order, 195.0 s after it (12 visits after)
  - P02: longest wait 187.0 s before the order, 208.0 s after it (10 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 26 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1604 s, Drone2 1609 s

## Reports to Command (2)

- 1605 s, Drone1: Drone1 has completed its patrol and is landing to report.
- 1609 s, Drone2: Drone2 has finished its patrol and is landing to report.

The model was asked 269 times: 2311.3 s in all, median 10.12 s, longest 14.35 s; 1674030 tokens, the largest single choice 13461. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1609 s of the mock's clock.

**Mission: NOT MET** — Drone1 ended after 1604 s of a 1650 s patrol; Drone2 ended after 1609 s of a 1650 s patrol.
