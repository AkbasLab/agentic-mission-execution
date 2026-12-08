# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-06T02:54:28, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P24** (180.1, -53.6) (search seed 1), seen within 20 m; what each drone knew of the others: **talk_plan**.

| | |
|---|---|
| Found | Drone1, at 223.6 s |
| Confirmed | Drone4, at 519.2 s |
| Spots searched | 32 of 42 |
| Spots searched more than once | 26 |
| Spots by each drone | Drone1 15, Drone2 14, Drone3 22, Drone4 27 |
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
| P11 | 2 | 1 | 0 | 0 | 1 | 1004 |
| P12 | 3 | 1 | 0 | 1 | 1 | 893 |
| P13 | 3 | 1 | 0 | 1 | 1 | 886 |
| P14 | 3 | 1 | 0 | 1 | 1 | 879 |
| P15 | 3 | 1 | 0 | 1 | 1 | 943 |
| P16 | 3 | 1 | 0 | 1 | 1 | 949 |
| P17 | 3 | 1 | 0 | 1 | 1 | 872 |
| P18 | 3 | 1 | 0 | 1 | 1 | 859 |
| P19 | 3 | 1 | 0 | 1 | 1 | 832 |
| P20 | 5 | 2 | 0 | 1 | 2 | 829 |
| P21 | 4 | 1 | 1 | 1 | 1 | 755 |
| P22 | 3 | 1 | 1 | 1 | 0 | 707 |
| P23 | 2 | 1 | 0 | 0 | 1 | 678 |
| P24 | 1 | 1 | 0 | 0 | 0 | 967 |
| P25 | 3 | 0 | 1 | 1 | 1 | 712 |
| P26 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P27 | 1 | 0 | 0 | 0 | 1 | 687 |
| P28 | 3 | 0 | 1 | 1 | 1 | 701 |
| P29 | 2 | 0 | 1 | 0 | 1 | 696 |
| P30 | 2 | 0 | 1 | 0 | 1 | 688 |
| P31 | 2 | 0 | 1 | 0 | 1 | 684 |
| P32 | 2 | 0 | 1 | 0 | 1 | 666 |
| P33 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P34 | 1 | 0 | 0 | 0 | 1 | 713 |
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
| Drone1 | 1216 | 77.7 | 1 | 29 | 0 | 0 | 28 | 15 at 5 m/s, 1 at 8 m/s |
| Drone2 | 1467 | 75.8 | 1 | 37 | 0 | 0 | 28 | 15 at 5 m/s |
| Drone3 | 1810 | 75.4 | 1 | 40 | 0 | 0 | 32 | 21 at 5 m/s, 2 at 8 m/s |
| Drone4 | 2101 | 74.8 | 1 | 42 | 0 | 0 | 29 | 27 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone2 and Drone3, at 5 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 54. Drones in the air are routed 10 m apart.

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
| 231 | Drone1 | team | I have found the red truck at spot P24 and will stay with it until another drone confirms it. |
| 232 | Drone4 | team | I am heading to P17 to continue my search |
| 234 | Drone1 | team | I am holding over P24, waiting for another drone to confirm the red truck. |
| 237 | Drone3 | team | I will wait before heading to P24 to confirm the red truck |
| 247 | Drone4 | team | I am heading to P18 to continue my search |
| 251 | Drone2 | team | I am heading to P21 to continue my search |
| 258 | Drone3 | team | I will wait before heading to confirm the red truck at P24. |
| 258 | Drone4 | team | I am heading to P19 to continue my search. |
| 264 | Drone1 | team | I am still holding over P24, waiting for another drone to confirm the red truck. |
| 272 | Drone2 | team | I will wait before heading to confirm the red truck at P24 |
| 274 | Drone3 | team | I will wait before heading to confirm the red truck at P24. |
| 285 | Drone4 | team | I am heading to P20 to continue my search |
| 289 | Drone3 | team | I am heading to P12 to continue my search. |
| 295 | Drone1 | team | I am still holding over P24, waiting for another drone to confirm the red truck. |
| 303 | Drone2 | team | I am heading to P22 to continue my search for the red truck. |
| 307 | Drone2 | team | I will wait before heading to P23 to avoid Drone1. |
| 308 | Drone3 | team | I am heading to P13 to continue my search for the red truck. |
| 310 | Drone4 | team | I am heading to P21 to continue my search for the red truck. |
| 315 | Drone3 | team | I am heading to P14 to continue my search for the red truck. |
| 318 | Drone2 | team | I will wait before heading to P23 to avoid Drone1. |
| 322 | Drone3 | team | I am heading to P17 to continue my search for the red truck. |
| 325 | Drone1 | team | I am still holding over P24, waiting for another drone to confirm the red truck. |
| 329 | Drone2 | team | I will wait before heading to P23 to avoid Drone1. |
| 329 | Drone3 | team | I am heading to P18 to continue my search for the red truck. |
| 340 | Drone2 | team | I will wait before heading to P23 to avoid Drone1. |
| 342 | Drone3 | team | I am heading to P19 to continue my search for the red truck. |
| 351 | Drone2 | team | I will wait before heading to P23 to avoid Drone1. |
| 356 | Drone1 | team | I am still holding over P24, waiting for another drone to confirm the red truck. |
| 362 | Drone2 | team | I will wait before heading to P23 to avoid Drone1. |
| 368 | Drone3 | team | I am heading to P20 to continue my search for the red truck. |
| 372 | Drone3 | team | I will wait before heading to another spot to avoid collision with Drone4. |
| 386 | Drone1 | team | I am still holding over P24, waiting for another drone to confirm the red truck. |
| 388 | Drone3 | team | I will wait before heading to another spot to avoid collision with Drone4. |
| 393 | Drone2 | team | I will wait before heading to P23 to avoid collision with Drone1. |
| 403 | Drone4 | team | I am heading to P25 to continue my search for the red truck. |
| 404 | Drone2 | team | I will wait before heading to P23 to avoid collision with Drone1. |
| 404 | Drone3 | team | I will wait before heading to another spot to avoid collision with Drone4. |
| 416 | Drone4 | team | I am heading to P28 to continue my search for the red truck. |
| 417 | Drone1 | team | I am still holding over P24, waiting for another drone to confirm the red truck. |
| 419 | Drone3 | team | I am heading to P21 to continue my search for the red truck. |
| 427 | Drone4 | team | I am heading to P29 to continue my search for the red truck. |
| 432 | Drone4 | team | I am heading to P30 to continue my search for the red truck. |
| 435 | Drone2 | team | I will wait before heading to P23 to avoid collision with Drone1. |
| 440 | Drone4 | team | I am heading to P31 to continue my search for the red truck. |
| 444 | Drone4 | team | I am heading to P32 to continue my search for the red truck. |
| 446 | Drone3 | team | I will wait before heading to another spot to avoid collision with Drone2. |
| 447 | Drone1 | team | I am still holding over P24, waiting for another drone to confirm the red truck. |
| 462 | Drone3 | team | I am heading to P25 to continue my search for the red truck. |
| 462 | Drone4 | team | I am heading to P34 to continue my search for the red truck. |
| 466 | Drone2 | team | I will wait before heading to another spot to avoid collision with Drone3. |
| 475 | Drone3 | team | I am heading to P28 to continue my search for the red truck. |
| 476 | Drone2 | team | I am heading to P25 to continue my search for the red truck. |
| 478 | Drone1 | team | I am still holding over P24, waiting for another drone to confirm the red truck. |
| 486 | Drone3 | team | I am heading to P22 to continue my search for the red truck. |
| 489 | Drone2 | team | I am heading to P28 to continue my search for the red truck. |
| 494 | Drone3 | team | I will wait before heading to another spot to avoid collision with Drone1. |
| 499 | Drone4 | team | I am heading to P27 to continue my search for the red truck. |
| 500 | Drone2 | team | I am heading to P29 to continue my search for the red truck. |
| 505 | Drone2 | team | I am heading to P30 to continue my search for the red truck. |
| 508 | Drone1 | team | I am still holding over P24, waiting for another drone to confirm the red truck. |
| 510 | Drone3 | team | I will wait before heading to another spot to avoid collision with Drone1. |
| 513 | Drone2 | team | I am heading to P31 to continue my search for the red truck. |
| 514 | Drone4 | team | I am heading to P23 to continue my search for the red truck. |
| 516 | Drone2 | team | I am heading to P32 to continue my search for the red truck. |
| 523 | Drone4 | team | I am heading home after confirming the red truck. |
| 526 | Drone3 | team | I am heading home after the red truck has been found and confirmed. |
| 534 | Drone2 | team | I am heading home after the red truck has been found and confirmed |
| 569 | Drone4 | team | I have landed and finished the mission |
| 570 | Drone1 | team | I am heading home after the red truck has been found and confirmed |
| 584 | Drone3 | team | I have finished the mission. |
| 599 | Drone1 | team | I have finished the mission. |
| 614 | Drone2 | team | I have finished the mission. |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 100 s in all, across 4 vehicles.

The model was asked 200 times: 1449.6 s in all, median 7.66 s, longest 43.14 s; 920613 tokens, the largest single choice 11239. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

614 s of the mock's clock.

**Mission: MET** — the red truck found by Drone1 and confirmed by Drone4, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
