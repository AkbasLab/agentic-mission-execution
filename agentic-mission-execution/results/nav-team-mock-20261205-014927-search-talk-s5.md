# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T01:49:24, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P14** (120.1, -119.2) (search seed 5), seen within 20 m; what each drone knew of the others: **talk**.

| | |
|---|---|
| Found | Drone1, at 58.1 s |
| Confirmed | Drone2, at 351.8 s |
| Spots searched | 36 of 42 |
| Spots searched more than once | 29 |
| Spots by each drone | Drone1 3, Drone2 25, Drone3 29, Drone4 22 |
| Messages sent | 102 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 2 | 0 | 0 | 1 | 1 | 876 |
| P02 | 2 | 0 | 0 | 1 | 1 | 932 |
| P03 | 3 | 1 | 0 | 1 | 1 | 907 |
| P04 | 4 | 1 | 1 | 1 | 1 | 827 |
| P05 | 2 | 0 | 0 | 1 | 1 | 952 |
| P06 | 2 | 0 | 0 | 1 | 1 | 956 |
| P07 | 2 | 0 | 0 | 1 | 1 | 973 |
| P08 | 2 | 0 | 0 | 1 | 1 | 982 |
| P09 | 2 | 0 | 0 | 1 | 1 | 980 |
| P10 | 2 | 0 | 0 | 1 | 1 | 975 |
| P11 | 3 | 0 | 1 | 1 | 1 | 932 |
| P12 | 3 | 0 | 1 | 1 | 1 | 926 |
| P13 | 3 | 0 | 1 | 1 | 1 | 919 |
| P14 | 1 | 1 | 0 | 0 | 0 | 1138 |
| P15 | 3 | 0 | 1 | 1 | 1 | 856 |
| P16 | 2 | 0 | 0 | 1 | 1 | 945 |
| P17 | 3 | 0 | 1 | 1 | 1 | 870 |
| P18 | 3 | 0 | 1 | 1 | 1 | 919 |
| P19 | 3 | 0 | 1 | 1 | 1 | 892 |
| P20 | 4 | 0 | 1 | 1 | 2 | 889 |
| P21 | 3 | 0 | 1 | 1 | 1 | 862 |
| P22 | 3 | 0 | 1 | 1 | 1 | 859 |
| P23 | 3 | 0 | 1 | 1 | 1 | 834 |
| P24 | 2 | 0 | 1 | 1 | 0 | 1078 |
| P25 | 2 | 0 | 1 | 1 | 0 | 1052 |
| P26 | 2 | 0 | 1 | 1 | 0 | 1071 |
| P27 | 2 | 0 | 1 | 1 | 0 | 1068 |
| P28 | 2 | 0 | 1 | 1 | 0 | 968 |
| P29 | 2 | 0 | 1 | 1 | 0 | 1046 |
| P30 | 1 | 0 | 1 | 0 | 0 | 962 |
| P31 | 2 | 0 | 1 | 1 | 0 | 828 |
| P32 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P33 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P34 | 1 | 0 | 1 | 0 | 0 | 1069 |
| P35 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P36 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P37 | 1 | 0 | 1 | 0 | 0 | 1057 |
| P38 | 1 | 0 | 1 | 0 | 0 | 1038 |
| P39 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P40 | 1 | 0 | 1 | 0 | 0 | 1013 |
| P41 | 1 | 0 | 1 | 0 | 0 | 1001 |
| P42 | 0 | 0 | 0 | 0 | 0 | 1200 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 459 | 86.4 | 1 | 15 | 0 | 0 | 15 | 3 at 5 m/s, 1 at 8 m/s |
| Drone2 | 1521 | 81.6 | 1 | 37 | 0 | 0 | 32 | 3 at 3 m/s, 23 at 5 m/s |
| Drone3 | 1882 | 79.3 | 1 | 34 | 0 | 0 | 31 | 1 at 3 m/s, 29 at 5 m/s |
| Drone4 | 1833 | 80.9 | 2 | 28 | 0 | 0 | 24 | 23 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 19. Drones in the air are routed 10 m apart.

## What was said (102 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone3 | team | Drone3 starting search at P08 |
| 8 | Drone2 | team | Drone2 starting search at P19 |
| 11 | Drone1 | team | Drone1 starting search at P03 |
| 15 | Drone4 | team | Drone4 starting search at P01 |
| 21 | Drone4 | team | Drone4 flying to P01 |
| 35 | Drone1 | team | Drone1 flying to P04 |
| 41 | Drone2 | team | Drone2 flying to P20 |
| 44 | Drone2 | team | Drone2 flying to P23 |
| 48 | Drone1 | team | Drone1 flying to P14 |
| 51 | Drone2 | team | Drone2 flying to P24 |
| 53 | Drone3 | team | Drone3 flying to P10 |
| 54 | Drone2 | team | Drone2 flying to P26 |
| 61 | Drone3 | team | Drone3 flying to P15 |
| 61 | Drone2 | team | Drone2 flying to P27 |
| 63 | Drone4 | team | Drone4 flying to P02 |
| 63 | Drone1 | team | Drone1 has found the red truck at P14, holding for confirmation |
| 65 | Drone2 | team | Drone2 holding to avoid collision at P14 |
| 70 | Drone4 | team | Drone4 flying to P04 |
| 71 | Drone2 | team | Drone2 holding to avoid collision near P14 |
| 71 | Drone3 | team | Drone3 flying to P16 |
| 77 | Drone2 | team | Drone2 holding to avoid collision near P14 |
| 78 | Drone3 | team | Drone3 flying to P19 |
| 83 | Drone2 | team | Drone2 holding before flying to P14 to confirm the red truck |
| 83 | Drone4 | team | Drone4 flying to P05 |
| 86 | Drone3 | team | Drone3 flying to P20 |
| 89 | Drone2 | team | Drone2 holding before flying to P14 to confirm the red truck |
| 89 | Drone3 | team | Drone3 flying to P17 |
| 90 | Drone4 | team | Drone4 flying to P06 |
| 94 | Drone1 | team | Drone1 still holding at P14, waiting for confirmation of the red truck |
| 94 | Drone4 | team | Drone4 flying to P03 |
| 94 | Drone2 | team | Drone2 flying to P25 |
| 102 | Drone3 | team | Drone3 flying to P23 |
| 110 | Drone2 | team | Drone2 flying to P29 |
| 112 | Drone4 | team | Drone4 flying to P11 |
| 117 | Drone2 | team | Drone2 flying to P31 |
| 119 | Drone3 | team | Drone3 flying to P24 |
| 122 | Drone3 | team | Drone3 flying to P26 |
| 123 | Drone2 | team | Drone2 flying to P34 |
| 124 | Drone1 | team | Drone1 still holding at P14, waiting for confirmation of the red truck |
| 129 | Drone3 | team | Drone3 flying to P27 |
| 132 | Drone2 | team | Drone2 flying to P37 |
| 132 | Drone3 | team | Drone3 flying to P25 |
| 140 | Drone4 | team | Drone4 flying to P12 |
| 144 | Drone2 | team | Drone2 flying to P38 |
| 147 | Drone4 | team | Drone4 flying to P13 |
| 148 | Drone3 | team | Drone3 flying to P29 |
| 154 | Drone4 | team | Drone4 flying to P09 |
| 155 | Drone1 | team | Drone1 still holding at P14, waiting for confirmation of the red truck |
| 155 | Drone3 | team | Drone3 flying to P28 |
| 160 | Drone3 | team | Drone3 flying to P21 |
| 163 | Drone2 | team | Drone2 flying to P40 |
| 167 | Drone3 | team | Drone3 flying to P22 |
| 170 | Drone3 | team | Drone3 flying to P18 |
| 173 | Drone4 | team | Drone4 flying to P07 |
| 178 | Drone3 | team | Drone3 flying to P11 |
| 180 | Drone4 | team | Drone4 flying to P08 |
| 185 | Drone1 | team | Drone1 still holding at P14, waiting for confirmation of the red truck |
| 187 | Drone2 | team | Drone2 flying to P41 |
| 188 | Drone3 | team | Drone3 flying to P12 |
| 195 | Drone3 | team | Drone3 flying to P13 |
| 200 | Drone2 | team | Drone2 flying to P21 |
| 202 | Drone3 | team | Drone3 flying to P09 |
| 216 | Drone1 | team | Drone1 still holding at P14, waiting for confirmation of the red truck |
| 218 | Drone4 | team | Drone4 flying to P10 |
| 221 | Drone2 | team | Drone2 flying to P22 |
| 221 | Drone3 | team | Drone3 flying to P07 |
| 225 | Drone2 | team | Drone2 flying to P28 |
| 228 | Drone3 | team | Drone3 flying to P06 |
| 232 | Drone2 | team | Drone2 flying to P30 |
| 238 | Drone4 | team | Drone4 flying to P15 |
| 239 | Drone2 | team | Drone2 flying to P18 |
| 245 | Drone3 | team | Drone3 flying to P05 |
| 246 | Drone1 | team | Drone1 still holding at P14, waiting for confirmation of the red truck |
| 248 | Drone4 | team | Drone4 flying to P16 |
| 249 | Drone3 | team | Drone3 flying to P04 |
| 255 | Drone4 | team | Drone4 flying to P17 |
| 256 | Drone3 | team | Drone3 flying to P02 |
| 258 | Drone2 | team | Drone2 flying to P11 |
| 268 | Drone2 | team | Drone2 flying to P12 |
| 269 | Drone3 | team | Drone3 flying to P03 |
| 270 | Drone4 | team | Drone4 flying to P18 |
| 275 | Drone2 | team | Drone2 flying to P13 |
| 277 | Drone1 | team | Drone1 still holding at P14, waiting for confirmation of the red truck |
| 282 | Drone4 | team | Drone4 flying to P19 |
| 306 | Drone3 | team | Drone3 flying to P01 |
| 307 | Drone1 | team | Drone1 still holding at P14, waiting for confirmation of the red truck |
| 309 | Drone4 | team | Drone4 flying to P20 |
| 312 | Drone4 | team | Drone4 flying to P21 |
| 312 | Drone2 | team | Drone2 flying to P17 at 28m |
| 331 | Drone3 | team | Drone3 flying to P31 at 38m |
| 331 | Drone2 | team | Drone2 flying to P15 at 28m |
| 338 | Drone1 | team | Drone1 still holding at P14, waiting for confirmation of the red truck |
| 338 | Drone4 | team | Drone4 flying to P22 |
| 342 | Drone4 | team | Drone4 flying to P23 |
| 345 | Drone2 | team | Drone2 flying to P04 at 28m |
| 367 | Drone4 | team | Drone4 returning home |
| 368 | Drone1 | team | Drone1 returning home, search is over |
| 372 | Drone3 | team | Drone3 returning home |
| 374 | Drone2 | team | Drone2 returning home |
| 397 | Drone1 | team | Drone1 finished the mission |
| 415 | Drone2 | team | Drone2 finished the mission |
| 441 | Drone3 | team | Drone3 finished the mission |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 66 s in all, across 4 vehicles.

The model was asked 132 times: 1041.3 s in all, median 7.40 s, longest 42.93 s; 567572 tokens, the largest single choice 10357. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

441 s of the mock's clock.

**Mission: MET** — the red truck found by Drone1 and confirmed by Drone2, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
