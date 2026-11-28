# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-26T23:04:03, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:12781, Drone2 at http://127.0.0.1:12791, Drone3 at http://127.0.0.1:12821, Drone4 at http://127.0.0.1:12841.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 133 | 32 | 42 | 27 | 32 | 304 |
| P02 | 127 | 31 | 36 | 27 | 33 | 386 |
| P05 | 118 | 30 | 40 | 21 | 27 | 423 |
| P07 | 145 | 31 | 41 | 34 | 39 | 454 |
| P09 | 97 | 19 | 26 | 21 | 31 | 630 |
| P10 | 114 | 25 | 34 | 25 | 30 | 589 |
| P12 | 90 | 18 | 27 | 17 | 28 | 666 |
| P13 | 69 | 16 | 15 | 16 | 22 | 675 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 29258 | 20.6 | 7 | 258 | 9 | 4 | 252 | 158 at 3 m/s, 52 at 5 m/s, 1 at 8 m/s |
| Drone2 | 36493 | 21.8 | 7 | 337 | 6 | 0 | 331 | 7 at 3 m/s, 265 at 5 m/s, 2 at 8 m/s |
| Drone3 | 26754 | 21.3 | 7 | 251 | 5 | 1 | 247 | 196 at 3 m/s, 1 at 5 m/s |
| Drone4 | 33794 | 21.5 | 7 | 319 | 6 | 0 | 315 | 56 at 3 m/s, 195 at 5 m/s, 3 at 8 m/s |

## Teamwork

Of 1090 choices of a place, 53 (5 %) were of one a teammate was at or going to, 895 at a height it chose. Words: 1145 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 21 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 2879. Drones in the air are routed 10 m apart.

## What was said (1145 messages)

| At s | From | To | Text |
|---|---|---|---|
| 17 | Drone3 | team | Drone3 going to P05 |
| 21 | Drone1 | team | Drone1 going to P01 |
| 28 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 30 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 48 | Drone2 | team | Drone2 going to P07 |
| 60 | Drone4 | team | Drone4 holding to avoid blocked route to P07 |
| 70 | Drone1 | team | Drone1 going to P02 |
| 77 | Drone3 | team | Drone3 going to P07 |
| 80 | Drone4 | team | Drone4 going to P09 |
| 99 | Drone2 | team | Drone2 going to P05 |
| 100 | Drone1 | team | Drone1 going to P05 |
| 110 | Drone3 | team | Drone3 going to P10 |
| 121 | Drone2 | team | Drone2 going to P01 |
| 148 | Drone1 | team | Drone1 going to P07 |
| 150 | Drone3 | team | Drone3 going to P12 |
| 159 | Drone2 | team | Drone2 going to P02 |
| 174 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 180 | Drone3 | team | Drone3 going to P13 |
| 187 | Drone2 | team | Drone2 going to P01 |
| 194 | Drone4 | team | Drone4 going to P10 |
| 211 | Drone1 | team | Drone1 going to P09 |
| 216 | Drone2 | team | Drone2 going to P09 |
| 229 | Drone4 | team | Drone4 going to P12 |
| 243 | Drone3 | team | Drone3 going to P01 |
| 252 | Drone4 | team | Drone4 going to P13 |
| 264 | Drone1 | team | Drone1 going to P10 |
| 268 | Drone2 | team | Drone2 going to P02 |
| 294 | Drone4 | team | Drone4 going to P07 |
| 302 | Drone2 | team | Drone2 going to P05 |
| 309 | Drone1 | team | Drone1 holding at P10 to avoid collision |
| 334 | Drone3 | team | Drone3 going to P02 |
| 339 | Drone1 | team | Drone1 going to P12 |
| 344 | Drone4 | team | Drone4 going to P02 |
| 349 | Drone2 | team | Drone2 going to P01 |
| 361 | Drone1 | team | Drone1 going to P13 |
| 376 | Drone3 | team | Drone3 going to P09 |
| 387 | Drone2 | team | Drone2 going to P07 |
| 394 | Drone4 | team | Drone4 going to P05 |
| 403 | Drone1 | team | Drone1 going to P05 |
| 433 | Drone3 | team | Drone3 going to P01 |
| 441 | Drone4 | team | Drone4 going to P01 |
| 459 | Drone1 | team | Drone1 going to P02 |
| 472 | Drone2 | team | Drone2 going to P10 |
| 478 | Drone4 | team | Drone4 going to P09 |
| 500 | Drone2 | team | Drone2 going to P07 |
| 506 | Drone1 | team | Drone1 going to P07 |
| 511 | Drone3 | team | Drone3 going to P05 |
| 528 | Drone2 | team | Drone2 going to P10 |
| 530 | Drone4 | team | Drone4 going to P13 |
| 550 | Drone4 | team | Drone4 going to P10 |
| 556 | Drone1 | team | Drone1 going to P01 |
| 556 | Drone2 | team | Drone2 going to P12 |
| 567 | Drone3 | team | Drone3 going to P02 |
| 579 | Drone2 | team | Drone2 going to P09 |
| 584 | Drone4 | team | Drone4 going to P07 |
| 602 | Drone1 | team | Drone1 going to P10 |
| 614 | Drone4 | team | Drone4 going to P05 |
| 624 | Drone2 | team | Drone2 going to P13 |
| 636 | Drone4 | team | Drone4 going to P01 |
| 638 | Drone3 | team | Drone3 going to P07 |
| 649 | Drone2 | team | Drone2 going to P12 |
| 653 | Drone1 | team | Drone1 going to P02 |
| 673 | Drone4 | team | Drone4 going to P09 |
| 701 | Drone1 | team | Drone1 going to P01 |
| 714 | Drone3 | team | Drone3 going to P10 |
| 727 | Drone4 | team | Drone4 going to P02 |
| 742 | Drone1 | team | Drone1 holding at P01 due to blocked route to P02 |
| 754 | Drone3 | team | Drone3 going to P07 |
| 764 | Drone4 | team | Drone4 going to P05 |
| 771 | Drone2 | team | Drone2 going to P10 |
| 792 | Drone1 | team | Drone1 holding at P01 due to blocked route to P09 |
| 793 | Drone3 | team | Drone3 going to P09 |
| 794 | Drone2 | team | Drone2 going to P12 |
| 811 | Drone4 | team | Drone4 going to P02 |
| 826 | Drone2 | team | Drone2 holding at P12 due to blocked route to P02 |
| 832 | Drone1 | team | Drone1 going to P05 |
| 856 | Drone2 | team | Drone2 going to P07 |
| 868 | Drone4 | team | Drone4 holding at P02 due to blocked routes |
| 869 | Drone3 | team | Drone3 going to P13 |
| 871 | Drone1 | team | Drone1 going to P07 at 38m |
| 886 | Drone2 | team | Drone2 going to P05 |
| 888 | Drone4 | team | Drone4 going to P01 |
| 893 | Drone3 | team | Drone3 going to P09 |
| 908 | Drone2 | team | Drone2 going to P02 |
| 916 | Drone3 | team | Drone3 going to P02 |
| 922 | Drone1 | team | Drone1 holding at P07 due to blocked route to P10 |
| 926 | Drone4 | team | Drone4 holding at P01 due to blocked route to P10 |
| 946 | Drone4 | team | Drone4 going to P10 |
| 955 | Drone2 | team | Drone2 going to P05 |
| 962 | Drone1 | team | Drone1 going to P10 at 38m |
| 967 | Drone3 | team | Drone3 going to P01 |
| 996 | Drone4 | team | Drone4 going to P07 |
| 1001 | Drone1 | team | Drone1 going to P12 at 38m |
| 1002 | Drone2 | team | Drone2 going to P02 |
| 1007 | Drone3 | team | Drone3 going to P12 at 28m |
| 1024 | Drone4 | team | Drone4 going to P10 |
| 1032 | Drone1 | team | Drone1 going to P13 at 38m |
| 1049 | Drone2 | team | Drone2 going to P09 |
| 1062 | Drone4 | team | Drone4 holding at P10 due to blocked route to P12 |
| 1082 | Drone4 | team | Drone4 going to P12 at 38m |
| 1084 | Drone2 | team | Drone2 going to P01 |
| 1095 | Drone1 | team | Drone1 going to P09 at 38m |
| 1103 | Drone3 | team | Drone3 going to P02 |
| 1106 | Drone4 | team | Drone4 going to P13 at 38m |
| 1118 | Drone1 | team | Drone1 going to P05 at 38m |
| 1135 | Drone2 | team | Drone2 going to P07 |
| 1148 | Drone4 | team | Drone4 going to P09 at 38m |
| 1166 | Drone4 | team | Drone4 going to P01 at 28m |
| 1181 | Drone2 | team | Drone2 going to P10 |
| 1202 | Drone1 | team | Drone1 going to P07 at 38m |
| 1205 | Drone3 | team | Drone3 holding at P02 to avoid blockage |
| 1209 | Drone2 | team | Drone2 going to P07 |
| 1220 | Drone4 | team | Drone4 going to P05 |
| 1225 | Drone3 | team | Drone3 going to P09 at 38m |
| 1232 | Drone1 | team | Drone1 going to P10 at 38m |
| 1247 | Drone2 | team | Drone2 holding at P07 to avoid blockage |
| 1253 | Drone1 | team | Drone1 going to P12 at 38m |
| 1258 | Drone4 | team | Drone4 going to P02 |
| 1284 | Drone1 | team | Drone1 going to P13 at 38m |
| 1287 | Drone2 | team | Drone2 holding at P07 to avoid blockage |
| 1289 | Drone3 | team | Drone3 holding at P09 to avoid blockage |
| 1305 | Drone4 | team | Drone4 going to P01 |
| 1309 | Drone3 | team | Drone3 going to P10 at 38m |
| 1317 | Drone2 | team | Drone2 going to P10 |
| 1334 | Drone4 | team | Drone4 going to P07 at 28m |
| 1347 | Drone1 | team | Drone1 going to P01 at 38m |
| 1355 | Drone2 | team | Drone2 holding at P10 to avoid blockage |
| 1360 | Drone3 | team | Drone3 going to P12 at 38m |
| 1379 | Drone4 | team | Drone4 going to P02 at 28m |
| 1391 | Drone3 | team | Drone3 going to P07 at 28m |
| 1395 | Drone2 | team | Drone2 holding at P10 to avoid blockage |
| 1425 | Drone2 | team | Drone2 going to P12 |
| 1429 | Drone4 | team | Drone4 going to P05 at 28m |
| 1437 | Drone1 | team | Drone1 going to P05 at 38m |
| 1447 | Drone3 | team | Drone3 holding at P07 to avoid blockage |
| 1447 | Drone2 | team | Drone2 going to P13 at 38m |
| 1476 | Drone4 | team | Drone4 going to P07 at 38m |
| 1477 | Drone3 | team | Drone3 holding at P07 to avoid blockage |
| 1493 | Drone1 | team | Drone1 going to P02 at 38m |
| 1497 | Drone3 | team | Drone3 going to P10 at 28m |
| 1500 | Drone4 | team | Drone4 going to P09 at 38m |
| 1501 | Drone2 | team | Drone2 holding at P13 to avoid blockage |
| 1531 | Drone2 | team | Drone2 going to P01 at 28m |
| 1536 | Drone3 | team | Drone3 going to P12 at 28m |
| 1550 | Drone4 | team | Drone4 going to P10 at 38m |
| 1564 | Drone1 | team | Drone1 going to P05 at 38m |
| 1567 | Drone3 | team | Drone3 going to P07 at 28m |
| 1585 | Drone4 | team | Drone4 going to P12 at 38m |
| 1592 | Drone2 | team | Drone2 going to P02 at 28m |
| 1607 | Drone4 | team | Drone4 going to P13 at 38m |
| 1610 | Drone3 | team | Drone3 going to P01 at 28m |
| 1630 | Drone2 | team | Drone2 holding at P02 to avoid blockage |
| 1635 | Drone1 | team | Drone1 going to P07 at 38m |
| 1649 | Drone4 | team | Drone4 going to P09 at 38m |
| 1660 | Drone2 | team | Drone2 going to P05 at 28m |
| 1667 | Drone4 | team | Drone4 going to P01 at 38m |
| 1675 | Drone1 | team | Drone1 holding at P07 to avoid blockage |
| 1678 | Drone3 | team | Drone3 going to P02 at 28m |
| 1695 | Drone1 | team | Drone1 going to P10 at 38m |
| 1707 | Drone2 | team | Drone2 going to P07 at 28m |
| 1719 | Drone4 | team | Drone4 going to P05 at 28m |
| 1729 | Drone3 | team | Drone3 holding at P02 to avoid blockage |
| 1729 | Drone2 | team | Drone2 going to P09 at 28m |
| 1735 | Drone1 | team | Drone1 going to P09 at 38m |
| 1749 | Drone3 | team | Drone3 going to P12 at 38m |
| 1769 | Drone4 | team | Drone4 holding at P05 for 10s to avoid blockage |
| 1779 | Drone2 | team | Drone2 going to P01 at 28m |
| 1786 | Drone1 | team | Drone1 going to P13 at 38m |
| 1789 | Drone4 | team | Drone4 going to P07 at 28m |
| 1799 | Drone4 | team | Drone4 going home to charge |
| 1810 | Drone1 | team | Drone1 going to P02 at 38m |
| 1831 | Drone2 | team | Drone2 going to P05 at 28m |
| 1842 | Drone3 | team | Drone3 going to P10 at 38m |
| 1869 | Drone2 | team | Drone2 going to P07 at 28m |
| 1872 | Drone3 | team | Drone3 going to P07 at 38m |
| 1873 | Drone1 | team | Drone1 going to P01 at 38m |
| 1879 | Drone2 | team | Drone2 going home to charge |
| 1912 | Drone3 | team | Drone3 going to P02 at 38m |
| 1913 | Drone1 | team | Drone1 going to P02 at 38m |
| 1922 | Drone3 | team | Drone3 going home to charge |
| 1965 | Drone1 | team | Drone1 charging at home |
| 2149 | Drone4 | team | Drone4 taking off to start patrol |
| 2165 | Drone4 | team | Drone4 going to P01 at 28m |
| 2217 | Drone4 | team | Drone4 going to P02 at 28m |
| 2230 | Drone2 | team | Drone2 taking off to start patrol |
| 2245 | Drone4 | team | Drone4 going to P05 at 28m |
| 2256 | Drone2 | team | Drone2 holding for 30 seconds to avoid collision with Drone4 |
| 2276 | Drone1 | team | Drone1 taking off to start patrol |
| 2292 | Drone1 | team | Drone1 going to P07 at 28m |
| 2302 | Drone4 | team | Drone4 holding at P05 for 30s to avoid blockage |
| 2306 | Drone2 | team | Drone2 holding for 30 seconds to avoid collision with other drones |
| 2308 | Drone3 | team | Drone3 taking off to start patrol |
| 2323 | Drone3 | team | Drone3 going to P01 at 38m |
| 2342 | Drone4 | team | Drone4 going to P07 at 38m |
| 2346 | Drone2 | team | Drone2 going to P02 at 28m |
| 2366 | Drone4 | team | Drone4 going to P09 at 38m |
| 2372 | Drone1 | team | Drone1 going to P05 at 28m |
| 2402 | Drone1 | team | Drone1 going to P10 at 28m |
| 2407 | Drone3 | team | Drone3 going to P07 at 38m |
| 2415 | Drone2 | team | Drone2 going to P12 at 38m |
... and 945 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 13530 s in all, across 4 vehicles.

The model was asked 1353 times: 14790.4 s in all, median 11.65 s, longest 70.10 s; 9348908 tokens, the largest single choice 15309. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14615 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.9 m in the air, all landed on their pads.
