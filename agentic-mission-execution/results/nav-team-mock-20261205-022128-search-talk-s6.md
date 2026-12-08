# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T02:21:26, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P05** (89.5, -155.9) (search seed 6), seen within 20 m; what each drone knew of the others: **talk**.

| | |
|---|---|
| Found | Drone4, at 85.7 s |
| Confirmed | Drone3, at 263.4 s |
| Spots searched | 28 of 42 |
| Spots searched more than once | 16 |
| Spots by each drone | Drone1 14, Drone2 21, Drone3 15, Drone4 4 |
| Messages sent | 70 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 2 | 0 | 0 | 1 | 1 | 961 |
| P02 | 2 | 0 | 0 | 1 | 1 | 953 |
| P03 | 1 | 1 | 0 | 0 | 0 | 1165 |
| P04 | 3 | 1 | 0 | 1 | 1 | 940 |
| P05 | 1 | 0 | 0 | 0 | 1 | 1111 |
| P06 | 1 | 0 | 0 | 1 | 0 | 932 |
| P07 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P08 | 3 | 1 | 1 | 1 | 0 | 932 |
| P09 | 2 | 1 | 0 | 1 | 0 | 981 |
| P10 | 3 | 1 | 1 | 1 | 0 | 940 |
| P11 | 2 | 1 | 1 | 0 | 0 | 978 |
| P12 | 3 | 1 | 1 | 1 | 0 | 986 |
| P13 | 2 | 1 | 1 | 0 | 0 | 966 |
| P14 | 3 | 1 | 1 | 1 | 0 | 959 |
| P15 | 3 | 1 | 1 | 1 | 0 | 952 |
| P16 | 3 | 1 | 1 | 1 | 0 | 945 |
| P17 | 3 | 1 | 1 | 1 | 0 | 972 |
| P18 | 3 | 1 | 1 | 1 | 0 | 960 |
| P19 | 3 | 1 | 1 | 1 | 0 | 933 |
| P20 | 3 | 1 | 1 | 1 | 0 | 936 |
| P21 | 1 | 0 | 1 | 0 | 0 | 1026 |
| P22 | 1 | 0 | 1 | 0 | 0 | 1022 |
| P23 | 1 | 0 | 1 | 0 | 0 | 1149 |
| P24 | 1 | 0 | 1 | 0 | 0 | 1147 |
| P25 | 1 | 0 | 1 | 0 | 0 | 1105 |
| P26 | 1 | 0 | 1 | 0 | 0 | 1139 |
| P27 | 1 | 0 | 1 | 0 | 0 | 1137 |
| P28 | 1 | 0 | 1 | 0 | 0 | 1014 |
| P29 | 1 | 0 | 1 | 0 | 0 | 1100 |
| P30 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P31 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P32 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P33 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P34 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P35 | 0 | 0 | 0 | 0 | 0 | 1200 |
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
| Drone1 | 1411 | 85.4 | 1 | 16 | 0 | 0 | 15 | 15 at 5 m/s |
| Drone2 | 1018 | 87.1 | 1 | 29 | 0 | 0 | 26 | 1 at 3 m/s, 20 at 5 m/s, 1 at 8 m/s |
| Drone3 | 1293 | 85.5 | 1 | 17 | 0 | 0 | 16 | 3 at 3 m/s, 13 at 5 m/s |
| Drone4 | 584 | 87.3 | 2 | 18 | 0 | 0 | 13 | 5 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 16. Drones in the air are routed 10 m apart.

## What was said (70 messages)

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
| 90 | Drone4 | team | Drone4 has found the red truck at P05, waiting for confirmation. |
| 112 | Drone2 | team | Drone2 holding to avoid Drone4 at P05 |
| 117 | Drone3 | team | Drone3 flying to P17 |
| 118 | Drone1 | team | Drone1 flying to P09 |
| 121 | Drone4 | team | Drone4 still waiting for confirmation of the red truck at P05 |
| 123 | Drone2 | team | Drone2 holding to avoid Drone1, will try to confirm the red truck at P05 later |
| 124 | Drone3 | team | Drone3 flying to P12 at 28m layer |
| 145 | Drone2 | team | Drone2 holding to avoid Drone4 at P05, will try to confirm the red truck later |
| 148 | Drone3 | team | Drone3 flying to P18 |
| 151 | Drone4 | team | Drone4 still waiting for confirmation of the red truck at P05 |
| 155 | Drone3 | team | Drone3 flying to P20 |
| 156 | Drone2 | team | Drone2 holding to avoid Drone4 at P05, will try to confirm the red truck later |
| 158 | Drone1 | team | Drone1 flying to P08 |
| 167 | Drone2 | team | Drone2 flying to P21 |
| 175 | Drone2 | team | Drone2 flying to P22 |
| 179 | Drone2 | team | Drone2 flying to P28 |
| 180 | Drone3 | team | Drone3 flying to P09 |
| 182 | Drone4 | team | Drone4 still waiting for confirmation of the red truck at P05 |
| 186 | Drone2 | team | Drone2 flying to P18 |
| 197 | Drone1 | team | Drone1 flying to P15 |
| 200 | Drone2 | team | Drone2 flying to P12 at 38m layer |
| 207 | Drone1 | team | Drone1 flying to P16 |
| 212 | Drone4 | team | Drone4 still waiting for confirmation of the red truck at P05 |
| 214 | Drone1 | team | Drone1 flying to P17 |
| 214 | Drone2 | team | Drone2 flying to P11 |
| 219 | Drone3 | team | Drone3 flying to P01 |
| 222 | Drone2 | team | Drone2 flying to P13 |
| 229 | Drone1 | team | Drone1 flying to P18 |
| 235 | Drone2 | team | Drone2 flying to P14 |
| 240 | Drone3 | team | Drone3 flying to P02 |
| 241 | Drone1 | team | Drone1 flying to P19 |
| 242 | Drone2 | team | Drone2 flying to P15 |
| 243 | Drone4 | team | Drone4 still waiting for confirmation of the red truck at P05 |
| 247 | Drone3 | team | Drone3 flying to P04 |
| 248 | Drone2 | team | Drone2 flying to P16 |
| 256 | Drone2 | team | Drone2 flying to P10 |
| 260 | Drone3 | team | Drone3 flying to P06 |
| 261 | Drone2 | team | Drone2 flying to P08 |
| 268 | Drone2 | team | Drone2 returning home |
| 268 | Drone3 | team | Drone3 returning home |
| 299 | Drone2 | team | Drone2 finished the mission. |
| 306 | Drone1 | team | Drone1 finished the mission. |
| 317 | Drone4 | team | Drone4 returning home after successful search. |
| 364 | Drone4 | team | Drone4 finished the mission. |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 47 s in all, across 4 vehicles.

The model was asked 94 times: 805.0 s in all, median 7.21 s, longest 44.09 s; 397477 tokens, the largest single choice 10974. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

364 s of the mock's clock.

**Mission: MET** — the red truck found by Drone4 and confirmed by Drone3, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
