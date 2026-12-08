# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T01:21:30, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P25** (209.4, -120.2) (search seed 3), seen within 20 m; what each drone knew of the others: **talk**.

| | |
|---|---|
| Found | Drone2, at 91.8 s |
| Confirmed | Drone3, at 296.4 s |
| Spots searched | 30 of 42 |
| Spots searched more than once | 20 |
| Spots by each drone | Drone1 14, Drone2 8, Drone3 19, Drone4 19 |
| Messages sent | 85 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 0 | 1 | 1138 |
| P02 | 1 | 0 | 0 | 0 | 1 | 1130 |
| P03 | 1 | 1 | 0 | 0 | 0 | 1165 |
| P04 | 2 | 1 | 0 | 0 | 1 | 1118 |
| P05 | 1 | 0 | 0 | 0 | 1 | 1111 |
| P06 | 1 | 0 | 0 | 0 | 1 | 1107 |
| P07 | 1 | 0 | 0 | 0 | 1 | 1089 |
| P08 | 2 | 1 | 0 | 1 | 0 | 1030 |
| P09 | 2 | 1 | 0 | 0 | 1 | 991 |
| P10 | 2 | 1 | 0 | 1 | 0 | 1083 |
| P11 | 2 | 1 | 0 | 0 | 1 | 1031 |
| P12 | 2 | 1 | 0 | 0 | 1 | 1024 |
| P13 | 3 | 1 | 0 | 1 | 1 | 1014 |
| P14 | 3 | 1 | 0 | 1 | 1 | 1006 |
| P15 | 3 | 1 | 0 | 1 | 1 | 999 |
| P16 | 3 | 1 | 0 | 1 | 1 | 951 |
| P17 | 4 | 1 | 1 | 1 | 1 | 937 |
| P18 | 3 | 1 | 0 | 1 | 1 | 926 |
| P19 | 3 | 1 | 1 | 1 | 0 | 899 |
| P20 | 3 | 0 | 1 | 1 | 1 | 940 |
| P21 | 2 | 0 | 0 | 1 | 1 | 911 |
| P22 | 2 | 0 | 0 | 1 | 1 | 906 |
| P23 | 3 | 0 | 1 | 1 | 1 | 881 |
| P24 | 2 | 0 | 1 | 1 | 0 | 942 |
| P25 | 1 | 0 | 1 | 0 | 0 | 1105 |
| P26 | 2 | 0 | 1 | 1 | 0 | 929 |
| P27 | 2 | 0 | 1 | 1 | 0 | 926 |
| P28 | 1 | 0 | 0 | 1 | 0 | 891 |
| P29 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P30 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P31 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P32 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P33 | 1 | 0 | 0 | 1 | 0 | 919 |
| P34 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P35 | 1 | 0 | 0 | 1 | 0 | 916 |
| P36 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P37 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P38 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P39 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P40 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P41 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P42 | 0 | 0 | 0 | 0 | 0 | 1200 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1422 | 84.3 | 1 | 19 | 0 | 0 | 18 | 15 at 5 m/s |
| Drone2 | 689 | 86.4 | 1 | 17 | 0 | 0 | 17 | 9 at 5 m/s |
| Drone3 | 1425 | 83.0 | 1 | 26 | 0 | 0 | 24 | 2 at 3 m/s, 18 at 5 m/s |
| Drone4 | 1440 | 83.9 | 2 | 27 | 0 | 0 | 26 | 20 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 16. Drones in the air are routed 10 m apart.

## What was said (85 messages)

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
| 63 | Drone1 | team | Drone1 flying to P13 |
| 64 | Drone2 | team | Drone2 flying to P17 |
| 70 | Drone1 | team | Drone1 flying to P12 |
| 70 | Drone4 | team | Drone4 flying to P04 |
| 71 | Drone3 | team | Drone3 flying to P16 |
| 77 | Drone1 | team | Drone1 flying to P11 |
| 78 | Drone3 | team | Drone3 flying to P19 |
| 83 | Drone2 | team | Drone2 flying to P25 |
| 83 | Drone4 | team | Drone4 flying to P05 |
| 84 | Drone1 | team | Drone1 flying to P10 |
| 86 | Drone3 | team | Drone3 flying to P14 |
| 90 | Drone4 | team | Drone4 flying to P06 |
| 94 | Drone4 | team | Drone4 flying to P07 |
| 96 | Drone2 | team | Drone2 has found the red truck at P25, holding for confirmation |
| 112 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P25 |
| 118 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P25 |
| 118 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P25 |
| 123 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P25 |
| 126 | Drone2 | team | Drone2 still holding at P25 for confirmation of the red truck |
| 129 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P25 |
| 129 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P25 |
| 134 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P25 |
| 140 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P25 |
| 140 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P25 |
| 145 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P25 |
| 150 | Drone3 | team | Drone3 flying to P17 |
| 151 | Drone1 | team | Drone1 flying to P15 |
| 156 | Drone4 | team | Drone4 flying to P09 |
| 157 | Drone2 | team | Drone2 still holding at P25 for confirmation of the red truck |
| 157 | Drone3 | team | Drone3 flying to P13 |
| 161 | Drone1 | team | Drone1 flying to P08 |
| 162 | Drone4 | team | Drone4 flying to P11 |
| 167 | Drone3 | team | Drone3 flying to P18 |
| 170 | Drone4 | team | Drone4 flying to P12 |
| 170 | Drone1 | team | Drone1 flying to P09 |
| 175 | Drone3 | team | Drone3 flying to P20 |
| 176 | Drone4 | team | Drone4 flying to P13 |
| 187 | Drone4 | team | Drone4 flying to P14 |
| 187 | Drone2 | team | Drone2 still holding at P25 for confirmation of the red truck |
| 195 | Drone4 | team | Drone4 flying to P15 |
| 200 | Drone3 | team | Drone3 flying to P21 |
| 202 | Drone4 | team | Drone4 flying to P16 |
| 209 | Drone4 | team | Drone4 flying to P17 |
| 211 | Drone1 | team | Drone1 flying to P16 at 28m |
| 218 | Drone2 | team | Drone2 still holding at P25 for confirmation of the red truck |
| 224 | Drone4 | team | Drone4 flying to P18 |
| 226 | Drone3 | team | Drone3 flying to P22 |
| 230 | Drone3 | team | Drone3 flying to P23 |
| 236 | Drone4 | team | Drone4 flying to P20 |
| 248 | Drone2 | team | Drone2 still holding at P25 for confirmation of the red truck |
| 250 | Drone1 | team | Drone1 flying to P17 at 28m |
| 255 | Drone3 | team | Drone3 flying to P24 |
| 261 | Drone4 | team | Drone4 flying to P21 at 38m |
| 264 | Drone1 | team | Drone1 flying to P18 at 28m |
| 264 | Drone3 | team | Drone3 flying to P26 |
| 271 | Drone3 | team | Drone3 flying to P27 |
| 274 | Drone3 | team | Drone3 flying to P33 |
| 275 | Drone1 | team | Drone1 flying to P19 at 28m |
| 279 | Drone2 | team | Drone2 still holding at P25 for confirmation of the red truck |
| 281 | Drone3 | team | Drone3 flying to P35 |
| 284 | Drone3 | team | Drone3 flying to P28 |
| 290 | Drone4 | team | Drone4 flying to P22 |
| 294 | Drone4 | team | Drone4 flying to P23 |
| 301 | Drone1 | team | Drone1 returning home |
| 309 | Drone2 | team | Drone2 returning home, search is over |
| 316 | Drone3 | team | Drone3 returning home, search is over |
| 320 | Drone4 | team | Drone4 returning home, search is over |
| 365 | Drone4 | team | Drone4 finished the mission |
| 366 | Drone2 | team | Drone2 finished the mission |
| 381 | Drone3 | team | Drone3 finished the mission |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 52 s in all, across 4 vehicles.

The model was asked 104 times: 849.9 s in all, median 7.21 s, longest 42.84 s; 444717 tokens, the largest single choice 10237. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

381 s of the mock's clock.

**Mission: MET** — the red truck found by Drone2 and confirmed by Drone3, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
