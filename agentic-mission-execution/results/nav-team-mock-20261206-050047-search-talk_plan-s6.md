# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-06T05:00:44, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P05** (89.5, -155.9) (search seed 6), seen within 20 m; what each drone knew of the others: **talk_plan**.

| | |
|---|---|
| Found | Drone2, at 47.3 s |
| Confirmed | Drone4, at 75.7 s |
| Spots searched | 8 of 42 |
| Spots searched more than once | 0 |
| Spots by each drone | Drone1 2, Drone2 2, Drone3 3, Drone4 1 |
| Messages sent | 21 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 1 | 0 | 1142 |
| P02 | 1 | 0 | 0 | 1 | 0 | 1135 |
| P03 | 1 | 0 | 0 | 1 | 0 | 1110 |
| P04 | 1 | 0 | 1 | 0 | 0 | 1156 |
| P05 | 1 | 0 | 1 | 0 | 0 | 1149 |
| P06 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P07 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P08 | 1 | 0 | 0 | 0 | 1 | 1142 |
| P09 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P10 | 1 | 1 | 0 | 0 | 0 | 1151 |
| P11 | 1 | 1 | 0 | 0 | 0 | 1117 |
| P12 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P13 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P14 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P15 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P16 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P17 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P18 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P19 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P20 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P21 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P22 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P23 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P24 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P25 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P26 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P27 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P28 | 0 | 0 | 0 | 0 | 0 | 1200 |
| P29 | 0 | 0 | 0 | 0 | 0 | 1200 |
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
| Drone1 | 575 | 92.7 | 1 | 9 | 0 | 0 | 5 | 3 at 5 m/s |
| Drone2 | 424 | 94.6 | 1 | 6 | 0 | 0 | 6 | 3 at 5 m/s |
| Drone3 | 531 | 93.7 | 1 | 9 | 0 | 0 | 6 | 4 at 5 m/s |
| Drone4 | 469 | 94.6 | 1 | 7 | 0 | 0 | 4 | 3 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone2 and Drone3, at 5 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 9. Drones in the air are routed 10 m apart.

## What was said (21 messages)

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
| 52 | Drone2 | team | I have found the red truck at P05 and am holding here until another drone confirms it. |
| 58 | Drone4 | team | I am heading to P05 to confirm the red truck. |
| 58 | Drone3 | team | I am heading to P02 to continue my search. |
| 65 | Drone3 | team | I am heading to P03 to continue my search. |
| 79 | Drone4 | team | I have confirmed the red truck at P05 and am heading home. |
| 82 | Drone2 | team | I am heading home after the successful search |
| 112 | Drone3 | team | I am heading home after the successful search |
| 126 | Drone2 | team | I have landed and am finishing the mission. |
| 128 | Drone1 | team | I am heading home after the successful search |
| 144 | Drone3 | team | I have landed and am finishing the mission. |
| 184 | Drone1 | team | I have landed and am finishing the mission. |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 20 s in all, across 4 vehicles.

The model was asked 40 times: 301.8 s in all, median 5.90 s, longest 44.79 s; 156089 tokens, the largest single choice 9564. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

184 s of the mock's clock.

**Mission: MET** — the red truck found by Drone2 and confirmed by Drone4, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
