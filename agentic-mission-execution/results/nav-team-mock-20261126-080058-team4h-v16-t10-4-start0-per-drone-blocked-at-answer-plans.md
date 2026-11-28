# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-26T08:00:53, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:12741, Drone2 at http://127.0.0.1:12751, Drone3 at http://127.0.0.1:12781, Drone4 at http://127.0.0.1:12801.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **0**: the agents began Drone3 at 1.29 s, Drone2 at 2.22 s, Drone1 at 2.66 s, Drone4 at 4.22 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 117 | 33 | 23 | 31 | 30 | 420 |
| P02 | 121 | 28 | 33 | 27 | 33 | 512 |
| P05 | 104 | 22 | 21 | 31 | 30 | 603 |
| P07 | 120 | 24 | 30 | 34 | 32 | 584 |
| P09 | 103 | 22 | 25 | 24 | 32 | 622 |
| P10 | 98 | 26 | 27 | 22 | 23 | 548 |
| P12 | 58 | 20 | 10 | 13 | 15 | 797 |
| P13 | 52 | 12 | 13 | 7 | 20 | 837 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 25132 | 20.6 | 6 | 329 | 6 | 0 | 324 | 191 at 5 m/s, 1 at 8 m/s |
| Drone2 | 26142 | 20.5 | 7 | 325 | 7 | 0 | 320 | 189 at 5 m/s, 1 at 8 m/s |
| Drone3 | 27178 | 20.8 | 7 | 325 | 6 | 0 | 321 | 1 at 3 m/s, 192 at 5 m/s |
| Drone4 | 28812 | 20.6 | 7 | 350 | 6 | 0 | 343 | 212 at 5 m/s, 3 at 8 m/s |

## Teamwork

Of 1263 choices of a place, 15 (1 %) were of one a teammate was at or going to, 760 of one in a teammate's plan. Words: 1308 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 99 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 6130. Drones in the air are routed 10 m apart.

## What was said (1308 messages)

| At s | From | To | Text |
|---|---|---|---|
| 19 | Drone1 | team | Holding for 10 seconds to let teammates move. |
| 20 | Drone4 | team | Drone4 going to P01 |
| 27 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 47 | Drone3 | team | Drone3 going to P05 |
| 49 | Drone1 | team | Drone1 holding for 10 seconds to let teammates move. |
| 58 | Drone2 | team | Drone2 holding for 10 seconds to let teammates move. |
| 70 | Drone4 | team | Drone4 going to P07 |
| 79 | Drone1 | team | Drone1 holding for 10 seconds to let teammates move. |
| 88 | Drone2 | team | Drone2 holding for 10 seconds to let teammates move. |
| 97 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 99 | Drone1 | team | Drone1 going to P01 |
| 116 | Drone4 | team | Drone4 going to P10 |
| 118 | Drone2 | team | Drone2 holding for 10 seconds to let teammates move. |
| 127 | Drone3 | team | Drone3 going to P07 |
| 138 | Drone2 | team | Drone2 going to P02 |
| 154 | Drone4 | team | Drone4 holding for 10 seconds to avoid blockage |
| 158 | Drone1 | team | Drone1 holding for 10 seconds to let teammates move. |
| 160 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 178 | Drone1 | team | Drone1 going to P05 |
| 184 | Drone4 | team | Drone4 holding for 10 seconds to avoid blockage |
| 190 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 207 | Drone2 | team | Drone2 going to P09 |
| 214 | Drone4 | team | Drone4 holding for 10 seconds to avoid blockage |
| 220 | Drone3 | team | Drone3 holding to avoid blockage |
| 228 | Drone1 | team | Drone1 holding for 10 seconds to let Drone3 move from P07 |
| 240 | Drone3 | team | Drone3 going to P12 |
| 244 | Drone4 | team | Drone4 holding for 10 seconds to avoid blockage |
| 248 | Drone1 | team | Drone1 going to P01 |
| 252 | Drone2 | team | Drone2 holding for 10 seconds to let teammates move. |
| 274 | Drone4 | team | Drone4 holding for 10 seconds to avoid blockage |
| 280 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 282 | Drone2 | team | Drone2 holding for 10 seconds to let teammates move. |
| 288 | Drone1 | team | Drone1 going to P02 |
| 294 | Drone4 | team | Drone4 going to P07 |
| 302 | Drone2 | team | Drone2 going to P13 |
| 318 | Drone1 | team | Drone1 going to P09 |
| 320 | Drone3 | team | Drone3 holding to avoid blockage |
| 322 | Drone4 | team | Drone4 going to P05 |
| 328 | Drone2 | team | Drone2 holding for 10 seconds to let teammates move. |
| 348 | Drone2 | team | Drone2 going to P07 |
| 355 | Drone4 | team | Drone4 holding for 10 seconds to avoid blockage |
| 360 | Drone3 | team | Drone3 holding to avoid blockage |
| 363 | Drone1 | team | Drone1 holding for 10 seconds to let teammates move. |
| 383 | Drone1 | team | Drone1 going to P10 |
| 385 | Drone4 | team | Drone4 holding for 10 seconds to avoid blockage |
| 399 | Drone2 | team | Drone2 going to P01 |
| 400 | Drone3 | team | Drone3 holding to avoid Drone1 at P10 |
| 415 | Drone4 | team | Drone4 holding for 10 seconds to avoid blockage |
| 418 | Drone1 | team | Drone1 going to P07 |
| 430 | Drone3 | team | Drone3 going to P02 |
| 445 | Drone4 | team | Drone4 holding for 10 seconds to avoid blockage |
| 446 | Drone1 | team | Drone1 going to P12 |
| 454 | Drone2 | team | Drone2 holding for 10 seconds to let teammates move. |
| 465 | Drone4 | team | Drone4 going to P07 |
| 476 | Drone1 | team | Drone1 going to P13 |
| 484 | Drone2 | team | Drone2 holding for 10 seconds to let teammates move. |
| 488 | Drone4 | team | Drone4 going to P10 |
| 490 | Drone3 | team | Drone3 going to P05 |
| 504 | Drone2 | team | Drone2 going to P02 |
| 516 | Drone4 | team | Drone4 going to P12 |
| 518 | Drone1 | team | Drone1 going to P07 |
| 534 | Drone2 | team | Drone2 going to P09 |
| 548 | Drone3 | team | Drone3 holding to avoid blockage |
| 548 | Drone4 | team | Drone4 holding for 10 seconds to avoid blockage |
| 578 | Drone3 | team | Drone3 going to P01 |
| 578 | Drone4 | team | Drone4 holding for 10 seconds to avoid blockage |
| 579 | Drone1 | team | Drone1 holding for 10 seconds to let teammates move. |
| 579 | Drone2 | team | Drone2 holding for 10 seconds to let teammates move. |
| 599 | Drone2 | team | Drone2 going to P02 |
| 608 | Drone4 | team | Drone4 holding for 10 seconds to avoid blockage |
| 609 | Drone1 | team | Drone1 holding for 10 seconds to let teammates move. |
| 618 | Drone3 | team | Drone3 going to P09 |
| 634 | Drone2 | team | Drone2 going to P05 |
| 638 | Drone4 | team | Drone4 holding for 10 seconds to avoid blockage |
| 639 | Drone1 | team | Drone1 holding for 20 seconds to let teammates move. |
| 658 | Drone4 | team | Drone4 going to P10 |
| 669 | Drone1 | team | Drone1 going to P01 |
| 682 | Drone2 | team | Drone2 going to P07 |
| 682 | Drone3 | team | Drone3 holding to avoid blockage |
| 691 | Drone4 | team | Drone4 holding for 10 seconds to avoid blockage |
| 711 | Drone4 | team | Drone4 going to P12 |
| 715 | Drone1 | team | Drone1 going to P02 |
| 715 | Drone2 | team | Drone2 holding for 20 seconds to let teammates move. |
| 722 | Drone3 | team | Drone3 holding to avoid blockage |
| 733 | Drone4 | team | Drone4 going to P10 |
| 755 | Drone1 | team | Drone1 holding for 20 seconds to let teammates move. |
| 755 | Drone2 | team | Drone2 holding for 20 seconds to let teammates move. |
| 762 | Drone3 | team | Drone3 holding to avoid blockage |
| 766 | Drone4 | team | Drone4 holding for 20 seconds to avoid blockage |
| 785 | Drone2 | team | Drone2 going to P01 |
| 795 | Drone1 | team | Drone1 holding for 20 seconds to let teammates move. |
| 796 | Drone4 | team | Drone4 going to P07 |
| 802 | Drone3 | team | Drone3 holding to avoid blockage |
| 834 | Drone4 | team | Drone4 holding for 20 seconds to avoid blockage |
| 835 | Drone1 | team | Drone1 holding for 20 seconds to let teammates move. |
| 840 | Drone2 | team | Drone2 holding for 20 seconds to let teammates move. |
| 842 | Drone3 | team | Drone3 holding to avoid blockage |
| 874 | Drone4 | team | Drone4 holding for 20 seconds to avoid blockage |
| 875 | Drone1 | team | Drone1 holding for 20 seconds to let teammates move. |
| 880 | Drone2 | team | Drone2 holding for 20 seconds to let teammates move. |
| 882 | Drone3 | team | Drone3 holding to avoid blockage |
| 914 | Drone4 | team | Drone4 holding for 20 seconds to avoid blockage |
| 915 | Drone1 | team | Drone1 holding for 20 seconds to let teammates move. |
| 920 | Drone2 | team | Drone2 holding for 20 seconds to let teammates move. |
| 922 | Drone3 | team | Drone3 holding to avoid blockage |
| 954 | Drone4 | team | Drone4 holding for 30 seconds to avoid blockage |
| 955 | Drone1 | team | Drone1 holding for 20 seconds to let teammates move. |
| 960 | Drone2 | team | Drone2 holding for 20 seconds to let teammates move. |
| 962 | Drone3 | team | Drone3 holding to avoid blockage |
| 992 | Drone3 | team | Drone3 going to P10 |
| 994 | Drone4 | team | Drone4 going to P05 |
| 995 | Drone1 | team | Drone1 holding for 20 seconds to let teammates move. |
| 1000 | Drone2 | team | Drone2 holding for 20 seconds to let teammates move. |
| 1017 | Drone4 | team | Drone4 going to P07 |
| 1027 | Drone3 | team | Drone3 going to P12 |
| 1030 | Drone2 | team | Drone2 going to P09 |
| 1035 | Drone1 | team | Drone1 holding for 20 seconds to let teammates move. |
| 1040 | Drone4 | team | Drone4 going to P10 |
| 1049 | Drone3 | team | Drone3 going to P13 |
| 1065 | Drone1 | team | Drone1 going to P01 |
| 1078 | Drone4 | team | Drone4 holding for 20 seconds to avoid blockage |
| 1091 | Drone3 | team | Drone3 going to P02 |
| 1094 | Drone2 | team | Drone2 holding for 20 seconds to let teammates move. |
| 1105 | Drone1 | team | Drone1 holding for 20 seconds to let teammates move. |
| 1108 | Drone4 | team | Drone4 going to P12 |
| 1124 | Drone2 | team | Drone2 going to P13 |
| 1130 | Drone4 | team | Drone4 going to P10 |
| 1135 | Drone1 | team | Drone1 going to P05 |
| 1143 | Drone2 | team | Drone2 going to P12 |
| 1144 | Drone3 | team | Drone3 holding to avoid blockage |
| 1153 | Drone4 | team | Drone4 going to P07 |
| 1175 | Drone1 | team | Drone1 going to P10 |
| 1184 | Drone3 | team | Drone3 holding to avoid blockage |
| 1191 | Drone4 | team | Drone4 holding for 20 seconds to avoid blockage |
| 1195 | Drone2 | team | Drone2 holding for 20 seconds to let teammates move. |
| 1212 | Drone1 | team | Drone1 going to P01 |
| 1224 | Drone3 | team | Drone3 holding to avoid blockage |
| 1225 | Drone2 | team | Drone2 going to P10 |
| 1231 | Drone4 | team | Drone4 holding for 20 seconds to avoid blockage |
| 1247 | Drone2 | team | Drone2 going to P05 |
| 1254 | Drone3 | team | Drone3 going to P09 |
| 1271 | Drone4 | team | Drone4 holding for 20 seconds to avoid blockage |
| 1272 | Drone1 | team | Drone1 holding for 20 seconds to let teammates move. |
| 1285 | Drone2 | team | Drone2 going to P02 |
| 1289 | Drone3 | team | Drone3 going to P10 |
| 1301 | Drone4 | team | Drone4 going to P05 |
| 1302 | Drone1 | team | Drone1 going to P13 |
| 1332 | Drone2 | team | Drone2 going to P07 |
| 1334 | Drone4 | team | Drone4 holding for 20 seconds to avoid blockage |
| 1334 | Drone3 | team | Drone3 holding to avoid blockage |
| 1364 | Drone4 | team | Drone4 going to P01 |
| 1371 | Drone1 | team | Drone1 holding for 20 seconds to let teammates move. |
| 1374 | Drone3 | team | Drone3 holding to avoid blockage |
| 1383 | Drone2 | team | Drone2 going to P02 |
| 1404 | Drone3 | team | Drone3 going to P07 |
| 1411 | Drone1 | team | Drone1 holding for 20 seconds to let teammates move. |
| 1414 | Drone4 | team | Drone4 holding for 20 seconds to avoid blockage |
| 1432 | Drone3 | team | Drone3 going to P05 |
| 1441 | Drone1 | team | Drone1 going to P09 |
| 1444 | Drone4 | team | Drone4 going to P12 |
| 1445 | Drone2 | team | Drone2 holding for 20 seconds to let teammates move. |
| 1455 | Drone3 | team | Drone3 going to P07 |
| 1469 | Drone1 | team | Drone1 holding for 20 seconds to let teammates move. |
| 1475 | Drone2 | team | Drone2 going to P01 |
| 1488 | Drone3 | team | Drone3 holding to avoid blockage |
| 1499 | Drone1 | team | Drone1 going to P02 |
| 1504 | Drone4 | team | Drone4 going to P10 |
| 1515 | Drone2 | team | Drone2 holding for 20 seconds to let teammates move. |
| 1518 | Drone3 | team | Drone3 going to P09 |
| 1534 | Drone1 | team | Drone1 going to P05 |
| 1536 | Drone4 | team | Drone4 holding for 20 seconds to avoid blockage |
| 1545 | Drone2 | team | Drone2 going to P07 |
| 1566 | Drone4 | team | Drone4 going to P01 |
| 1579 | Drone3 | team | Drone3 holding to avoid blockage |
| 1582 | Drone1 | team | Drone1 going to P02 |
| 1590 | Drone2 | team | Drone2 going to P10 |
| 1609 | Drone3 | team | Drone3 going to P05 |
| 1626 | Drone4 | team | Drone4 holding for 20 seconds to avoid blockage |
| 1628 | Drone2 | team | Drone2 holding for 20 seconds to let teammates move. |
| 1629 | Drone1 | team | Drone1 going to P07 |
| 1658 | Drone2 | team | Drone2 going to P09 |
| 1665 | Drone3 | team | Drone3 going to P02 |
| 1666 | Drone4 | team | Drone4 holding for 20 seconds to avoid blockage |
| 1680 | Drone1 | team | Drone1 going to P10 |
| 1693 | Drone2 | team | Drone2 going to P13 |
| 1696 | Drone4 | team | Drone4 going to P05 |
| 1712 | Drone3 | team | Drone3 going to P01 |
| 1718 | Drone1 | team | Drone1 holding for 20 seconds to let teammates move. |
| 1722 | Drone2 | team | Drone2 holding for 20 seconds to let teammates move. |
| 1736 | Drone4 | team | Drone4 going to P02 |
| 1748 | Drone1 | team | Drone1 going to P12 |
| 1752 | Drone2 | team | Drone2 going to P07 |
| 1752 | Drone3 | team | Drone3 holding to avoid blockage |
| 1770 | Drone1 | team | Drone1 going to P10 |
| 1784 | Drone4 | team | Drone4 going to P09 |
| 1792 | Drone3 | team | Drone3 holding to avoid blockage |
| 1793 | Drone1 | team | Drone1 going to P12 |
| 1813 | Drone2 | team | Drone2 holding for 20 seconds to let teammates move. |
| 1815 | Drone1 | team | Drone1 going to P10 |
| 1819 | Drone4 | team | Drone4 going to P13 |
... and 1108 more, in the record.

## The model's time

Each answer took 10 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 18280 s in all, across 4 vehicles.

The model was asked 1828 times: 18441.5 s in all, median 11.33 s, longest 48.97 s; 12477157 tokens, the largest single choice 14929. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

14527 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.9 m in the air, all landed on their pads.
