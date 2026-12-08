# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-06T05:14:11, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P35** (240.9, -53.4) (search seed 7), seen within 20 m; what each drone knew of the others: **talk_plan**.

| | |
|---|---|
| Found | Drone1, at 387.6 s |
| Confirmed | Drone2, at 434.3 s |
| Spots searched | 36 of 42 |
| Spots searched more than once | 29 |
| Spots by each drone | Drone1 27, Drone2 18, Drone3 22, Drone4 29 |
| Messages sent | 117 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 1 | 0 | 1142 |
| P02 | 1 | 0 | 0 | 1 | 0 | 1135 |
| P03 | 1 | 0 | 0 | 1 | 0 | 1110 |
| P04 | 3 | 0 | 1 | 1 | 1 | 1081 |
| P05 | 4 | 0 | 1 | 1 | 2 | 1063 |
| P06 | 3 | 0 | 1 | 1 | 1 | 1082 |
| P07 | 3 | 0 | 1 | 1 | 1 | 1065 |
| P08 | 3 | 0 | 1 | 1 | 1 | 1027 |
| P09 | 2 | 0 | 1 | 0 | 1 | 1049 |
| P10 | 3 | 1 | 0 | 1 | 1 | 1019 |
| P11 | 3 | 1 | 0 | 1 | 1 | 930 |
| P12 | 3 | 1 | 0 | 1 | 1 | 923 |
| P13 | 3 | 1 | 0 | 1 | 1 | 916 |
| P14 | 3 | 1 | 0 | 1 | 1 | 910 |
| P15 | 3 | 1 | 0 | 1 | 1 | 903 |
| P16 | 3 | 1 | 0 | 1 | 1 | 895 |
| P17 | 3 | 1 | 0 | 1 | 1 | 880 |
| P18 | 3 | 1 | 0 | 1 | 1 | 869 |
| P19 | 3 | 1 | 0 | 1 | 1 | 842 |
| P20 | 6 | 2 | 0 | 2 | 2 | 839 |
| P21 | 4 | 1 | 1 | 1 | 1 | 812 |
| P22 | 4 | 1 | 1 | 1 | 1 | 808 |
| P23 | 4 | 1 | 1 | 1 | 1 | 783 |
| P24 | 3 | 1 | 1 | 0 | 1 | 854 |
| P25 | 3 | 1 | 1 | 0 | 1 | 838 |
| P26 | 3 | 1 | 1 | 0 | 1 | 821 |
| P27 | 3 | 1 | 1 | 0 | 1 | 818 |
| P28 | 3 | 1 | 1 | 0 | 1 | 793 |
| P29 | 3 | 1 | 1 | 0 | 1 | 789 |
| P30 | 3 | 1 | 1 | 0 | 1 | 781 |
| P31 | 3 | 1 | 1 | 0 | 1 | 777 |
| P32 | 3 | 1 | 1 | 0 | 1 | 759 |
| P33 | 1 | 1 | 0 | 0 | 0 | 806 |
| P34 | 1 | 1 | 0 | 0 | 0 | 881 |
| P35 | 1 | 1 | 0 | 0 | 0 | 802 |
| P36 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P37 | 1 | 1 | 0 | 0 | 0 | 869 |
| P38 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P39 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P40 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P41 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P42 | 0 | 0 | 0 | 0 | 0 | 1200 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 2044 | 76.8 | 1 | 32 | 0 | 0 | 32 | 1 at 3 m/s, 27 at 5 m/s |
| Drone2 | 1869 | 75.7 | 1 | 37 | 0 | 0 | 27 | 20 at 5 m/s |
| Drone3 | 1880 | 78.1 | 1 | 33 | 0 | 0 | 27 | 23 at 5 m/s |
| Drone4 | 2357 | 75.2 | 1 | 35 | 0 | 0 | 31 | 29 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone2 and Drone3, at 5 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 29. Drones in the air are routed 10 m apart.

## What was said (117 messages)

| At s | From | To | Text |
|---|---|---|---|
| 1 | Drone3 | team | I plan to search P01, P02, and P03 first. |
| 2 | Drone2 | team | I plan to search P04, P05, and P06 first. |
| 5 | Drone4 | team | I plan to search P07, P08, and P09 first. |
| 9 | Drone2 | team | I am heading to P04, P05, and P06 to start my search. |
| 14 | Drone3 | team | I am heading to P01 to start my search. |
| 15 | Drone1 | team | I plan to search P10, P11, and P12 first. |
| 22 | Drone1 | team | I am heading to P10 to start my search. |
| 33 | Drone4 | team | I am heading to P08 to start my search. |
| 45 | Drone2 | team | I am heading to P05, P06, and P07 to continue my search. |
| 50 | Drone1 | team | I am heading to P11 to continue my search. |
| 52 | Drone2 | team | I am heading to P06, P07, and P08 to continue my search. |
| 56 | Drone2 | team | I am heading to P07, P08, and P09 to continue my search. |
| 58 | Drone3 | team | I am heading to P02 to continue my search. |
| 65 | Drone3 | team | I am heading to P03 to continue my search. |
| 73 | Drone2 | team | I am heading to P08, P09, and P10 to continue my search. |
| 84 | Drone4 | team | I am heading to P07 to continue my search. |
| 84 | Drone1 | team | I am heading to P12 to continue my search. |
| 91 | Drone1 | team | I am heading to P13 to continue my search. |
| 91 | Drone4 | team | I am heading to P06 to continue my search. |
| 91 | Drone3 | team | I am heading to P04 to continue my search. |
| 98 | Drone1 | team | I am heading to P14 to continue my search. |
| 103 | Drone3 | team | I am heading to P05 to continue my search. |
| 105 | Drone1 | team | I am heading to P15 to continue my search. |
| 110 | Drone4 | team | I am heading to P04 to continue my search. |
| 110 | Drone3 | team | I am heading to P06 to continue my search. |
| 111 | Drone1 | team | I am heading to P16 to continue my search. |
| 112 | Drone2 | team | I am heading to P09, P10, and P14 to continue my search. |
| 118 | Drone3 | team | I am heading to P07 to continue my search. |
| 119 | Drone1 | team | I am heading to P17 to continue my search. |
| 130 | Drone4 | team | I am heading to P05 to continue my search. |
| 134 | Drone1 | team | I am heading to P18 to continue my search. |
| 135 | Drone3 | team | I am heading to P08 to continue my search |
| 138 | Drone4 | team | I am heading to P10 to continue my search. |
| 145 | Drone1 | team | I am heading to P19 to continue my search. |
| 163 | Drone4 | team | I am heading to P11 to continue my search. |
| 172 | Drone1 | team | I am heading to P20 to continue my search. |
| 174 | Drone3 | team | I am heading to P10 to continue my search instead. |
| 175 | Drone1 | team | I am heading to P21 to continue my search. |
| 197 | Drone4 | team | I am heading to P12 to continue my search. |
| 202 | Drone1 | team | I am heading to P22 to continue my search. |
| 204 | Drone4 | team | I am heading to P13 to continue my search. |
| 205 | Drone1 | team | I am heading to P23 to continue my search. |
| 211 | Drone4 | team | I am heading to P14 to continue my search. |
| 218 | Drone4 | team | I am heading to P15 to continue my search. |
| 224 | Drone4 | team | I am heading to P16 to continue my search. |
| 231 | Drone1 | team | I am heading to P24 to continue my search. |
| 232 | Drone4 | team | I am heading to P17 to continue my search. |
| 234 | Drone1 | team | I am heading to P25 to continue my search. |
| 237 | Drone3 | team | I am heading to P11 to continue my search. |
| 247 | Drone4 | team | I am heading to P18 to continue my search. |
| 250 | Drone1 | team | I am heading to P26 to continue my search. |
| 251 | Drone2 | team | I am heading to P21 to continue my search. |
| 258 | Drone4 | team | I am heading to P19 to continue my search. |
| 267 | Drone1 | team | I am heading to P27 to continue my search. |
| 270 | Drone1 | team | I am heading to P28 to continue my search. |
| 271 | Drone3 | team | I am heading to P12 to continue my search. |
| 272 | Drone2 | team | I am heading to P22 to continue my search. |
| 276 | Drone2 | team | I am heading to P23 to continue my search. |
| 277 | Drone3 | team | I am heading to P13 to continue my search. |
| 284 | Drone3 | team | I am heading to P14 to continue my search. |
| 285 | Drone4 | team | I am heading to P20 to continue my search. |
| 288 | Drone4 | team | I am heading to P21 to continue my search. |
| 291 | Drone3 | team | I am heading to P15 to continue my search. |
| 294 | Drone1 | team | I am heading to P29 to continue my search. |
| 298 | Drone3 | team | I am heading to P16 to continue my search. |
| 299 | Drone1 | team | I am heading to P30 to continue my search. |
| 301 | Drone2 | team | I am heading to P24 to continue my search. |
| 304 | Drone2 | team | I am heading to P25 to continue my search. |
| 305 | Drone3 | team | I am heading to P17 to continue my search. |
| 307 | Drone1 | team | I am heading to P31 to continue my search. |
| 311 | Drone1 | team | I am heading to P34 to continue my search. |
| 315 | Drone4 | team | I am heading to P22 to continue my search. |
| 318 | Drone4 | team | I am heading to P23 to continue my search. |
| 320 | Drone1 | team | I am heading to P37 to continue my search. |
| 320 | Drone3 | team | I am heading to P18 to continue my search. |
| 321 | Drone2 | team | I am heading to P26 to continue my search. |
| 332 | Drone1 | team | I am heading to P32 to continue my search. |
| 332 | Drone3 | team | I am heading to P19 to continue my search. |
| 337 | Drone2 | team | I am heading to P27 to continue my search. |
| 340 | Drone2 | team | I am heading to P28 to continue my search. |
| 344 | Drone4 | team | I am heading to P24 to continue my search. |
| 347 | Drone4 | team | I am heading to P25 to continue my search. |
| 353 | Drone1 | team | I am heading to P33 to continue my search. |
| 359 | Drone3 | team | I am heading to P20 to continue my search. |
| 362 | Drone3 | team | I am heading to P21 to continue my search. |
| 363 | Drone4 | team | I am heading to P26 to continue my search. |
| 365 | Drone2 | team | I am heading to P29 to continue my search. |
| 370 | Drone2 | team | I am heading to P30 to continue my search. |
| 378 | Drone2 | team | I am heading to P31 to continue my search |
| 380 | Drone4 | team | I am heading to P27 to continue my search. |
| 382 | Drone2 | team | I am heading to P32 to continue my search. |
| 383 | Drone4 | team | I am heading to P28 to continue my search. |
| 388 | Drone3 | team | I am heading to P22 to continue my search. |
| 392 | Drone3 | team | I am heading to P23 to continue my search. |
| 394 | Drone1 | team | I have found the red truck at P35 and am staying with it. |
| 399 | Drone1 | team | I am holding over P35 where I found the red truck. |
| 400 | Drone2 | team | I am heading to a point beside Drone1 to confirm the red truck sighting. |
| 407 | Drone4 | team | I am heading to P29 to continue my search. |
| 412 | Drone4 | team | I am heading to P30 to continue my search. |
| 418 | Drone3 | team | I am holding to avoid collision with Drone1, will try to confirm the red truck sighting later |
| 420 | Drone4 | team | I am heading to P31 to continue my search. |
| 424 | Drone4 | team | I am heading to P32 to continue my search. |
| 429 | Drone3 | team | I am holding to avoid collision with Drone1, will try to confirm the red truck sighting later |
| 429 | Drone1 | team | I am still holding over P35 where I found the red truck, waiting for another drone to confirm. |
| 439 | Drone3 | team | I am heading home as the search is over. |
| 440 | Drone2 | team | I am holding for 10 seconds to avoid collision with Drone1. |
| 442 | Drone4 | team | I am heading home as the search is over. |
| 451 | Drone2 | team | I am holding for 10 seconds to avoid collision with Drone1. |
| 460 | Drone1 | team | I am heading home as the search is over. |
| 462 | Drone2 | team | I am holding for 10 seconds to avoid collision with Drone1. |
| 473 | Drone2 | team | I am holding for 10 seconds to avoid collision with Drone1. |
| 484 | Drone2 | team | I am holding for 10 seconds to avoid collision with Drone1. |
| 484 | Drone3 | team | I am finishing the mission as the search is over. |
| 495 | Drone2 | team | I am holding for 10 seconds to avoid collision with Drone1. |
| 505 | Drone2 | team | I am heading home as the search is over. |
| 516 | Drone1 | team | I am finishing the mission as the search is over. |
| 523 | Drone4 | team | I am finishing the mission as the search is over. |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 83 s in all, across 4 vehicles.

The model was asked 166 times: 1253.1 s in all, median 7.66 s, longest 44.36 s; 743380 tokens, the largest single choice 10062. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

564 s of the mock's clock.

**Mission: MET** — the red truck found by Drone1 and confirmed by Drone2, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
