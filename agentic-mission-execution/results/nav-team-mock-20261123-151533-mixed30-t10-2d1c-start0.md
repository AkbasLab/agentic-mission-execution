# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-23T15:15:28, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11861, Drone2 at http://127.0.0.1:11871, Car1 at http://127.0.0.1:11901.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **0**: the agents began Drone1 at 0.2 s, Drone2 at 2.63 s, Car1 at 4.93 s.


**Mission `mixed_patrol_30min`:** You are a team of two drones and one car. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. The drones fly anywhere; the car drives on the roads. Each drone's battery charges only on its own pad at home, so a drone comes home to charge when it needs to, and goes on. Divide the town between you as you see fit. When the time is up, come home -- the drones land, the car parks at its depot -- and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 18 | 6 | 5 | 7 | 300 |
| P02 | 17 | 4 | 4 | 9 | 281 |
| P05 | 12 | 3 | 4 | 5 | 259 |
| P07 | 17 | 5 | 8 | 4 | 264 |
| P09 | 19 | 3 | 3 | 13 | 163 |
| P10 | 18 | 6 | 5 | 7 | 271 |
| P12 | 12 | 5 | 3 | 4 | 296 |
| P13 | 13 | 2 | 3 | 8 | 240 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 4641 | 28.0 | 1 | 48 | 0 | 0 | 47 | 34 at 5 m/s, 1 at 8 m/s |
| Drone2 | 3874 | 31.3 | 2 | 53 | 0 | 0 | 52 | 35 at 5 m/s |
| Car1 | 10411 | — (car) | 0 | 58 | 0 | 0 | 56 | 57 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 16 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 197. Drones in the air are routed 10 m apart.

## What was said (155 messages)

| At s | From | To | Text |
|---|---|---|---|
| 15 | Car1 | team | Car1 going to P01 |
| 16 | Drone1 | team | Drone1 going to P01 |
| 29 | Drone2 | Drone1 | Drone2 waiting for you to move |
| 40 | Car1 | team | Car1 going to P02 |
| 49 | Drone2 | team | Drone2 going to P05 |
| 66 | Drone1 | team | Drone1 going to P07 |
| 66 | Car1 | team | Car1 going to P09 |
| 92 | Car1 | team | Car1 going to P10 |
| 99 | Drone2 | Drone1 | Drone2 waiting for you to pass |
| 111 | Drone1 | team | Drone1 going to P10 |
| 123 | Car1 | team | Car1 going to P13 |
| 124 | Drone2 | team | Drone2 going to P07 |
| 149 | Drone1 | Drone2 | Drone1 waiting for you to move |
| 151 | Car1 | team | Car1 going to P12 |
| 157 | Drone2 | Drone1 | Drone2 waiting for you to move from P10 |
| 181 | Car1 | team | Car1 going to P09 |
| 184 | Drone1 | Drone2 | Drone1 waiting for you to move from P07 |
| 187 | Drone2 | Drone1 | Drone2 waiting for you to move from P10 |
| 207 | Drone2 | team | Drone2 going to P01 |
| 209 | Drone1 | team | Drone1 going to P12 |
| 217 | Car1 | team | Car1 going to P13 |
| 232 | Drone1 | team | Drone1 going to P13 |
| 248 | Car1 | team | Car1 going to P02 |
| 252 | Drone2 | team | Drone2 going to P02 |
| 274 | Drone1 | team | Drone1 going to P09 |
| 281 | Car1 | team | Car1 going to P01 |
| 282 | Drone2 | team | Drone2 going to P05 |
| 302 | Drone1 | Drone2 | Drone1 waiting for you to move from P05 |
| 307 | Car1 | team | Car1 going to P07 |
| 327 | Drone1 | team | Drone1 going to P01 |
| 340 | Drone2 | Drone1 | Drone2 waiting for you to pass P01 |
| 346 | Car1 | team | Car1 going to P09 |
| 360 | Drone2 | team | Drone2 going to P07 |
| 379 | Drone1 | team | Drone1 going to P02 |
| 383 | Drone2 | team | Drone2 going to P10 |
| 391 | Car1 | team | Car1 going to P10 |
| 409 | Drone1 | team | Drone1 going to P05 |
| 411 | Drone2 | team | Drone2 going to P12 |
| 422 | Car1 | team | Car1 going to P13 |
| 433 | Drone2 | team | Drone2 going to P10 |
| 450 | Car1 | team | Car1 going to P02 |
| 456 | Drone2 | team | Drone2 going to P07 |
| 467 | Drone1 | Drone2 | Drone1 waiting for you to move from P10 |
| 483 | Car1 | team | Car1 going to P09 |
| 484 | Drone2 | team | Drone2 going to P09 |
| 497 | Drone1 | team | Drone1 going to P01 |
| 509 | Car1 | team | Car1 going to P13 |
| 535 | Drone2 | team | Drone2 going to P13 |
| 537 | Drone1 | team | Drone1 going to P02 |
| 539 | Car1 | team | Car1 going to P10 |
| 563 | Drone2 | Drone1 | Drone2 waiting for you to pass |
| 567 | Drone1 | team | Drone1 going to P01 |
| 567 | Car1 | team | Car1 going to P05 |
| 583 | Drone2 | team | Drone2 going to P02 |
| 597 | Drone1 | team | Drone1 going to P07 |
| 601 | Car1 | team | Car1 going to P07 |
| 619 | Car1 | team | Car1 going to P09 |
| 626 | Drone2 | team | Drone2 going to P01 |
| 642 | Drone1 | team | Drone1 going to P10 |
| 656 | Drone2 | team | Drone2 going to P02 |
| 665 | Car1 | team | Car1 going to P02 |
| 670 | Drone1 | team | Drone1 going to P12 |
| 686 | Drone2 | team | Drone2 going to P05 |
| 690 | Car1 | team | Car1 going to P01 |
| 693 | Drone1 | team | Drone1 going to P13 |
| 716 | Car1 | team | Car1 going to P02 |
| 733 | Drone2 | team | Drone2 going to P07 |
| 735 | Drone1 | team | Drone1 going to P09 |
| 742 | Car1 | team | Car1 going to P01 |
| 753 | Drone1 | team | Drone1 going to P10 |
| 766 | Drone2 | Drone1 | Drone2 waiting for you to pass |
| 768 | Car1 | team | Car1 going to P02 |
| 788 | Drone1 | team | Drone1 going to P12 |
| 794 | Car1 | team | Car1 going to P01 |
| 816 | Drone2 | Drone1 | Drone2 waiting for you to pass |
| 820 | Car1 | team | Car1 going to P05 |
| 821 | Drone1 | Drone2 | Drone1 waiting for you to move |
| 852 | Car1 | team | Car1 going to P07 |
| 866 | Drone2 | Drone1 | Drone2 waiting for you to move |
| 871 | Drone1 | Drone2 | Drone1 waiting for you to move |
| 871 | Car1 | team | Car1 going to P09 |
| 916 | Drone2 | Drone1 | Drone2 waiting for you to move |
| 916 | Car1 | team | Car1 going to P10 |
| 921 | Drone1 | Drone2 | Drone1 waiting for you to move |
| 947 | Car1 | team | Car1 going to P13 |
| 966 | Drone2 | Drone1 | Drone2 waiting for you to move |
| 971 | Drone1 | Drone2 | Drone1 waiting for you to move |
| 975 | Car1 | team | Car1 going to P09 |
| 1006 | Car1 | team | Car1 going to P10 |
| 1011 | Drone1 | team | Drone1 going to P01 |
| 1016 | Drone2 | Drone1 | Drone2 waiting for you to move |
| 1037 | Car1 | team | Car1 going to P02 |
| 1056 | Drone2 | team | Drone2 going to P10 |
| 1071 | Drone1 | team | Drone1 going to P05 |
| 1076 | Car1 | team | Car1 going to P12 |
| 1084 | Drone2 | team | Drone2 going to P12 |
| 1107 | Drone2 | team | Drone2 going to P13 |
| 1111 | Drone1 | team | Drone1 going to P07 |
| 1127 | Car1 | team | Car1 going to P09 |
| 1134 | Drone1 | team | Drone1 going to P09 |
| 1159 | Drone2 | Drone1 | Drone2 waiting for you to pass |
| 1163 | Car1 | team | Car1 going to P10 |
| 1194 | Car1 | team | Car1 going to P02 |
| 1195 | Drone1 | Drone2 | Drone1 waiting for you to move |
| 1209 | Drone2 | Drone1 | Drone2 waiting for you to move |
| 1233 | Car1 | team | Car1 going to P05 |
| 1235 | Drone1 | team | Drone1 going to P10 |
| 1249 | Drone2 | team | Drone2 going to P09 |
| 1267 | Car1 | team | Car1 going to P07 |
| 1267 | Drone2 | team | Drone2 going to P13 |
| 1270 | Drone1 | team | Drone1 going to P07 |
| 1285 | Car1 | team | Car1 going to P09 |
| 1286 | Drone2 | team | Drone2 going to P12 |
| 1298 | Drone1 | team | Drone1 going to P10 |
| 1326 | Drone1 | team | Drone1 going to P07 |
| 1331 | Car1 | team | Car1 going to P01 |
| 1338 | Drone2 | Drone1 | Drone2 waiting for you to pass |
| 1354 | Drone1 | team | Drone1 going to P02 |
| 1371 | Car1 | team | Car1 going to P05 |
| 1378 | Drone2 | team | Drone2 going to P07 |
| 1403 | Car1 | team | Car1 going to P01 |
| 1406 | Drone1 | team | Drone1 going to P05 |
| 1408 | Drone2 | team | Drone2 going to P10 |
| 1435 | Car1 | team | Car1 going to P09 |
| 1436 | Drone2 | team | Drone2 going to P07 |
| 1454 | Drone1 | team | Drone1 going to P01 |
| 1464 | Drone2 | team | Drone2 going to P10 |
| 1475 | Car1 | team | Car1 going to P13 |
| 1492 | Drone2 | team | Drone2 going to P07 |
| 1494 | Drone1 | team | Drone1 going to P02 |
| 1505 | Car1 | team | Car1 going to P09 |
| 1520 | Drone2 | team | Drone2 going to P05 |
| 1536 | Car1 | team | Car1 going to P10 |
| 1543 | Drone2 | team | Drone2 going to P01 |
| 1567 | Car1 | team | Car1 going to P13 |
| 1583 | Drone2 | team | Drone2 going to P02 |
| 1584 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone2 |
| 1595 | Car1 | team | Car1 going to P09 |
| 1613 | Drone2 | team | Drone2 going to P01 |
| 1624 | Drone1 | team | Drone1 going to P10 |
| 1625 | Car1 | team | Car1 going to P02 |
| 1643 | Drone2 | team | Drone2 going to P07 |
| 1651 | Car1 | team | Car1 going to P05 |
| 1657 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone2 |
| 1685 | Car1 | team | Car1 going to P09 |
| 1688 | Drone2 | team | Drone2 going to P01 |
| 1697 | Drone1 | team | Drone1 going to P12 |
| 1719 | Drone1 | team | Drone1 returning home due to low battery |
| 1731 | Car1 | team | Car1 returning home |
| 1734 | Drone2 | team | Drone2 returning home due to patrol time being up |
| 1787 | Drone2 | team | Drone2 taking off to return home and report |
| 1792 | Drone1 | team | Drone1 charging at home |
| 1826 | Drone2 | team | Drone2 finished its mission and is reporting |
| 1852 | Car1 | team | Car1 returning home to report |
| 2103 | Drone1 | team | Drone1 finished its mission and is reporting |

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 1880 s in all, across 3 vehicles.

The model was asked 188 times: 1699.7 s in all, median 10.02 s, longest 16.03 s; 784343 tokens, the largest single choice 12635. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

2103 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
