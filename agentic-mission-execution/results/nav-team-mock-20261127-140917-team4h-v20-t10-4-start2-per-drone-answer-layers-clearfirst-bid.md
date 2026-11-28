# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-27T14:09:12, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` True, `bid` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:13001, Drone2 at http://127.0.0.1:13011, Drone3 at http://127.0.0.1:13041, Drone4 at http://127.0.0.1:13061.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 142 | 26 | 40 | 38 | 38 | 614 |
| P02 | 136 | 30 | 34 | 35 | 37 | 492 |
| P05 | 125 | 24 | 30 | 30 | 41 | 459 |
| P07 | 149 | 29 | 38 | 44 | 38 | 554 |
| P09 | 116 | 33 | 26 | 28 | 29 | 706 |
| P10 | 137 | 38 | 31 | 32 | 36 | 617 |
| P12 | 93 | 33 | 25 | 19 | 16 | 758 |
| P13 | 90 | 30 | 22 | 16 | 22 | 843 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 33520 | 21.1 | 12 | 348 | 14 | 2 | 328 | 3 at 3 m/s, 243 at 5 m/s, 14 at 8 m/s |
| Drone2 | 36287 | 21.4 | 16 | 354 | 13 | 0 | 317 | 1 at 3 m/s, 245 at 5 m/s, 26 at 8 m/s |
| Drone3 | 36686 | 21.4 | 18 | 339 | 11 | 0 | 311 | 14 at 3 m/s, 236 at 5 m/s, 14 at 8 m/s |
| Drone4 | 37392 | 21.2 | 15 | 347 | 10 | 0 | 321 | 15 at 3 m/s, 238 at 5 m/s, 23 at 8 m/s |

## Teamwork

Of 1171 choices of a place, 92 (8 %) were of one a teammate was at or going to, 477 of one it had claimed and 437 of one only a teammate had, 888 at a height it chose. Words: 1194 to the team, 83 to one teammate.

## The opening bids

Lower: better placed, as each drone's model judged it. — : no usable bid.

| Place | Drone1 | Drone2 | Drone3 | Drone4 |
|---|---|---|---|---|
| P01 | 0.5 | 0.5 | 0.5 | 0.5 |
| P02 | 0.6 | 0.6 | 0.6 | 0.6 |
| P05 | 0.4 | 0.4 | 0.4 | 0.4 |
| P07 | 0.7 | 0.7 | 0.7 | 0.7 |
| P09 | 0.8 | 0.8 | 0.8 | 0.8 |
| P10 | 0.7 | 0.6 | 0.6 | 0.6 |
| P12 | 0.6 | 0.7 | 0.7 | 0.7 |
| P13 | 0.8 | 0.9 | 0.9 | 0.9 |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 2003 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 3802. Drones in the air are routed 10 m apart.

## What was said (1277 messages)

| At s | From | To | Text |
|---|---|---|---|
| 31 | Drone3 | team | Claiming P01, P05, P07 and taking off. |
| 42 | Drone2 | team | Claiming P02, P09, P10, P12, P13 and taking off. |
| 47 | Drone3 | team | Flying to P01 at 5 m/s. |
| 55 | Drone4 | team | Claiming P02, P09, P10 and taking off. |
| 58 | Drone2 | team | Flying to P02 at 5 m/s. |
| 65 | Drone1 | team | Claiming P07, P12, P13 and taking off. |
| 71 | Drone4 | team | Flying to P02 at 5 m/s. |
| 91 | Drone1 | team | Holding for 10 seconds to avoid collision with Drone4. |
| 107 | Drone3 | team | Holding for 10 seconds to avoid collision with Drone4. |
| 111 | Drone1 | team | Flying to P07 at 5 m/s. |
| 127 | Drone3 | team | Flying to P05 at 5 m/s. |
| 128 | Drone2 | team | Flying to P09 at 5 m/s |
| 141 | Drone4 | team | Flying to P10 at 5 m/s. |
| 164 | Drone1 | team | Flying to P12 at 5 m/s. |
| 167 | Drone3 | team | Flying to P07 at 3 m/s. |
| 172 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone4. |
| 187 | Drone4 | team | Flying to P09 at 5 m/s. |
| 192 | Drone2 | team | Flying to P13 at 5 m/s. |
| 204 | Drone1 | team | Holding for 10 seconds to avoid collision with other drones. |
| 208 | Drone3 | team | Flying to P10 at 5 m/s. |
| 220 | Drone2 | team | Holding for 30 seconds to avoid collision with Drone3. |
| 222 | Drone4 | team | Flying to P12 at 5 m/s. |
| 224 | Drone1 | team | Flying to P01 at 5 m/s. |
| 236 | Drone3 | team | Flying to P02 at 5 m/s. |
| 260 | Drone2 | team | Flying to P12 at 5 m/s. |
| 268 | Drone4 | team | Flying to P13 at 5 m/s. |
| 283 | Drone1 | team | Flying to P05 at 5 m/s. |
| 284 | Drone3 | team | Flying to P05 at 5 m/s. |
| 302 | Drone2 | team | Flying to P10 at 5 m/s. |
| 310 | Drone4 | team | Flying to P01 at 5 m/s. |
| 322 | Drone1 | team | Flying to P07 at 5 m/s. |
| 325 | Drone2 | team | Flying to P02 at 5 m/s. |
| 332 | Drone3 | team | Flying to P09 at 5 m/s. |
| 344 | Drone1 | team | Flying to P10 at 5 m/s. |
| 368 | Drone4 | team | Flying to P05 at 5 m/s. |
| 372 | Drone1 | team | Flying to P12 at 5 m/s. |
| 373 | Drone2 | team | Flying to P05 at 5 m/s. |
| 388 | Drone3 | team | Flying to P10 at 3 m/s. |
| 394 | Drone1 | team | Flying to P13 at 5 m/s. |
| 406 | Drone4 | Drone1 | I'm heading to P07 |
| 406 | Drone4 | Drone2 | I'm heading to P07 |
| 420 | Drone2 | team | Flying to P07 at 5 m/s. |
| 428 | Drone4 | team | Flying to P01 at 5 m/s. |
| 436 | Drone1 | team | Flying to P01 at 5 m/s. |
| 442 | Drone2 | team | Flying to P09 at 5 m/s. |
| 442 | Drone3 | team | Flying to P12 at 5 m/s. |
| 465 | Drone3 | team | Flying to P10 at 5 m/s. |
| 487 | Drone3 | team | Flying to P07 at 5 m/s. |
| 495 | Drone1 | team | Flying to P02 at 5 m/s. |
| 502 | Drone2 | team | Holding for 10 seconds due to Drone1 at P01. |
| 503 | Drone4 | team | Flying to P02 at 5 m/s. |
| 515 | Drone3 | team | Flying to P01 at 5 m/s. |
| 523 | Drone1 | team | Flying to P05 at 5 m/s. |
| 532 | Drone4 | Drone1 | I am going to P10. |
| 532 | Drone4 | Drone2 | I am going to P10. |
| 532 | Drone2 | team | Holding for 10 seconds to avoid collision with Drone1 and Drone4. |
| 552 | Drone2 | team | Flying to P13 at 5 m/s. |
| 561 | Drone3 | team | Flying to P02 at 5 m/s. |
| 570 | Drone2 | team | Flying to P12 at 5 m/s. |
| 570 | Drone1 | team | Flying to P07 at 5 m/s. |
| 588 | Drone4 | team | Waiting for 20 seconds due to blocked route to P07 |
| 590 | Drone3 | team | Flying to P05 at 5 m/s. |
| 592 | Drone1 | team | Flying to P01 at 5 m/s. |
| 612 | Drone2 | team | Flying to P07 at 5 m/s. |
| 648 | Drone3 | team | Holding due to Drone2 at P07 |
| 652 | Drone2 | team | Claiming P01, P02, P05 |
| 688 | Drone3 | team | Flying to P07 at 5 m/s. |
| 698 | Drone1 | team | Holding for 10 seconds due to blocked route to P07. |
| 718 | Drone1 | team | Flying to P10 at 5 m/s. |
| 726 | Drone3 | team | Holding for 30 seconds due to blocked route to P09. |
| 735 | Drone4 | team | Waiting for 30 seconds due to blocked route to P10 |
| 740 | Drone2 | team | Flying to P01 at 5 m/s. |
| 753 | Drone1 | team | Flying to P12 at 5 m/s. |
| 766 | Drone3 | team | Flying to P02 at 5 m/s. |
| 775 | Drone4 | team | Flying to P13 at 5 m/s. |
| 776 | Drone1 | team | Flying to P13 at 5 m/s. |
| 786 | Drone2 | team | Flying to P05 at 5 m/s. |
| 795 | Drone4 | team | Flying to P05 at 5 m/s. |
| 816 | Drone3 | team | Flying to P01 at 5 m/s. |
| 818 | Drone1 | team | Flying to P09 at 5 m/s. |
| 825 | Drone2 | team | Flying to P07 at 5 m/s. |
| 836 | Drone1 | team | Flying to P02 at 5 m/s. |
| 845 | Drone3 | team | Flying to P07 at 5 m/s. |
| 847 | Drone2 | team | Flying to P09 at 5 m/s. |
| 861 | Drone4 | team | Starting patrol, covering P01, P02, P03 |
| 880 | Drone1 | team | Holding for 20s due to Drone4's route to P01. |
| 890 | Drone3 | team | Flying to P10 at 5 m/s. |
| 899 | Drone4 | team | Flying to P05 at 5 m/s. |
| 907 | Drone2 | team | Flying to P13 at 5 m/s. |
| 935 | Drone2 | team | Starting patrol, covering P01, P02, P05 |
| 949 | Drone4 | team | Holding for 10 seconds due to proximity to Drone3. |
| 950 | Drone3 | team | Flying to P09 at 5 m/s. |
| 961 | Drone1 | team | Flying to P07 at 5 m/s. |
| 979 | Drone4 | team | Waiting to avoid collision with Drone1. |
| 993 | Drone1 | team | Flying to P10 at 5 m/s. |
| 994 | Drone2 | Drone1 | I am flying to P02. |
| 1003 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1009 | Drone4 | team | Flying to P07 at 5 m/s. |
| 1021 | Drone1 | team | Flying to P12 at 5 m/s. |
| 1035 | Drone4 | team | Flying to P10 at 5 m/s. |
| 1043 | Drone1 | team | Flying to P10 at 5 m/s. |
| 1047 | Drone3 | team | Starting patrol at P01 |
| 1065 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1071 | Drone2 | team | Flying to P02 at 5 m/s. |
| 1086 | Drone3 | team | Holding for 30 seconds due to blocked route to P07. |
| 1097 | Drone1 | team | Flying to P09 at 5 m/s. |
| 1111 | Drone4 | team | Flying to P05 at 5 m/s. |
| 1118 | Drone2 | team | Flying to P05 at 5 m/s. |
| 1126 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1148 | Drone1 | team | Flying to P13 at 5 m/s. |
| 1158 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1165 | Drone2 | team | Flying to P09 at 5 m/s. |
| 1176 | Drone1 | team | Holding for 20s due to blocked route to P09. |
| 1176 | Drone3 | team | Flying to P10 at 5 m/s. |
| 1204 | Drone3 | team | Flying to P09 at 3 m/s. |
| 1216 | Drone1 | team | Holding due to proximity to Drone3. |
| 1230 | Drone2 | team | Holding for 15s to avoid collision with Drone3. |
| 1234 | Drone4 | team | Flying to P05 at 5 m/s. |
| 1246 | Drone1 | team | Flying to P01 at 5 m/s. |
| 1255 | Drone2 | team | Flying to P10 at 5 m/s. |
| 1271 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1290 | Drone2 | team | Flying to P12 at 5 m/s. |
| 1304 | Drone1 | team | Flying to P05 at 5 m/s. |
| 1318 | Drone4 | team | Flying to P09 at 5 m/s. |
| 1347 | Drone3 | team | Holding for 30 seconds due to blocked route to P10. |
| 1363 | Drone2 | Drone1 | Waiting for you to pass. |
| 1380 | Drone1 | team | Flying to P02 at 5 m/s. |
| 1428 | Drone1 | team | Flying to P07 at 3 m/s. |
| 1438 | Drone3 | team | Flying to P10 at 5 m/s. |
| 1463 | Drone2 | team | Flying to P09 at 5 m/s. |
| 1473 | Drone3 | team | Flying to P12 at 5 m/s. |
| 1475 | Drone4 | team | Flying to P01 at 5 m/s. |
| 1497 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1507 | Drone1 | team | Flying to P05 at 5 m/s. |
| 1519 | Drone4 | team | Flying to P07 at 5 m/s. |
| 1529 | Drone2 | team | Flying to P09 at 5 m/s. |
| 1541 | Drone1 | team | Holding for 20s due to blocked route to P09. |
| 1555 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1564 | Drone4 | team | Flying to P10 at 5 m/s. |
| 1571 | Drone1 | team | Flying to P02 at 5 m/s. |
| 1583 | Drone2 | team | Flying to P07 at 5 m/s. |
| 1584 | Drone3 | team | Flying to P05 at 5 m/s. |
| 1602 | Drone4 | team | Going to P12 |
| 1625 | Drone4 | Drone1 | I'm heading to P09 |
| 1625 | Drone4 | Drone2 | I'm heading to P09 |
| 1628 | Drone1 | team | Holding for 20s due to blocked route to P09. |
| 1651 | Drone3 | team | Flying to P07 at 5 m/s. |
| 1661 | Drone2 | team | Flying to P12 at 5 m/s. |
| 1681 | Drone4 | Drone2 | Waiting for you to pass. |
| 1690 | Drone1 | team | Flying to P02 at 5 m/s. |
| 1703 | Drone3 | Drone1 | I am flying to P10 |
| 1703 | Drone3 | Drone2 | I am flying to P10 |
| 1711 | Drone4 | team | Holding for 30 seconds due to blocked route to P10. |
| 1714 | Drone2 | team | Flying to P13 at 5 m/s. |
| 1731 | Drone3 | team | Flying to P01 at 5 m/s. |
| 1751 | Drone4 | team | Flying to P10 at 5 m/s. |
| 1764 | Drone1 | team | Flying to P09 at 3 m/s. |
| 1766 | Drone2 | team | Holding for 30s due to blocked route to P10. |
| 1780 | Drone3 | team | Flying to P09 at 3 m/s. |
| 1786 | Drone4 | team | Flying to P02 at 5 m/s. |
| 1790 | Drone3 | team | Returning home to charge. |
| 1806 | Drone2 | team | Flying to P01 at 5 m/s. |
| 1816 | Drone2 | team | Flying to P10 at 5 m/s. |
| 1834 | Drone4 | team | Flying to P05 at 5 m/s. |
| 1844 | Drone4 | team | Flying to P07 at 5 m/s. |
| 1847 | Drone3 | team | Taking off to continue patrol. |
| 1860 | Drone1 | team | Flying to P10 at 5 m/s. |
| 1863 | Drone3 | team | Flying to P02 at 5 m/s. |
| 1905 | Drone2 | team | Taking off to continue patrol. |
| 1915 | Drone4 | team | Taking off to continue patrol. |
| 1921 | Drone2 | team | Flying to P05 at 5 m/s. |
| 1934 | Drone3 | team | Flying to P13 at 5 m/s. |
| 1940 | Drone4 | team | Holding for 10 seconds due to blocked route to P05. |
| 1944 | Drone3 | team | Returning home to charge. |
| 1948 | Drone1 | team | Taking off to continue patrol. |
| 1962 | Drone2 | team | Flying to P07 at 5 m/s. |
| 1964 | Drone1 | team | Flying to P07 at 3 m/s. |
| 1970 | Drone4 | team | Holding for 10 seconds due to blocked route to P07. |
| 1972 | Drone2 | team | Returning home to charge due to low battery |
| 1984 | Drone1 | team | Starting patrol, covering P01, P02, P03 |
| 1990 | Drone4 | team | Flying to P09 at 3 m/s. |
| 2016 | Drone2 | team | Charging for 5 minutes due to low battery. |
| 2017 | Drone1 | team | Taking off to continue patrol, covering P09, P10, P12. |
| 2018 | Drone3 | team | Charging for 5 minutes to ensure sufficient battery for the next leg of the patrol. |
| 2023 | Drone4 | team | Taking off to continue patrol, covering P01 and P02. |
| 2032 | Drone1 | team | Flying to P10 at 5 m/s. |
| 2039 | Drone4 | team | Flying to P05 at 3 m/s. |
| 2093 | Drone4 | team | Flying to P07 at 5 m/s. |
| 2101 | Drone1 | team | Flying to P12 at 5 m/s. |
| 2116 | Drone4 | team | Flying to P10 at 3 m/s. |
| 2123 | Drone1 | team | Flying to P13 at 5 m/s. |
| 2126 | Drone4 | team | Returning home to charge due to low battery |
| 2133 | Drone1 | team | Flying to P10 at 5 m/s. |
| 2143 | Drone1 | team | Returning home to charge due to low battery |
| 2204 | Drone4 | team | Charging for 5 minutes due to low battery. |
| 2218 | Drone1 | team | Charging for 5 minutes due to low battery. |
| 2326 | Drone2 | team | Taking off to start patrol. |
| 2329 | Drone3 | team | Taking off to continue patrol. |
| 2342 | Drone2 | Drone1 | I am flying to P01. |
| 2342 | Drone2 | Drone3 | I am flying to P01. |
... and 1077 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 17290 s in all, across 4 vehicles.

The model was asked 1729 times: 21442.5 s in all, median 13.09 s, longest 35.33 s; 12511332 tokens, the largest single choice 16443. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14559 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
