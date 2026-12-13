# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-13T10:39:22, `scripts/nav_team.py`. Map Town02 (19e3d7549d2c…), 13 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 4 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 80.69 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Car1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `live_command_town02`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P03, P06, P07, P08, P09, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 0 | 0 | 0 | 0 | 1800 |
| P03 | 2 | 2 | 0 | 0 | 1734 |
| P06 | 0 | 0 | 0 | 0 | 1800 |
| P07 | 4 | 0 | 2 | 2 | 1241 |
| P08 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 0 | 0 | 0 | 0 | 1800 |
| P12 | 0 | 0 | 0 | 0 | 1800 |
| P13 | 0 | 0 | 0 | 0 | 1800 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1089 | 80.9 | 1 | 16 | 0 | 13 | 15 | 14 at 5 m/s |
| Drone2 | 1123 | 80.7 | 1 | 17 | 1 | 15 | 17 | 15 at 5 m/s, 1 at 8 m/s |
| Car1 | 1092 | — (car) | 0 | 14 | 0 | 0 | 9 | 9 at 8 m/s |

## Teamwork

Of 7 choices of a place, 2 (29 %) were of one a teammate was at or going to. Words: 38 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 3.7 m (Drone1 and Drone2, at 23 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 22. Drones in the air are routed 10 m apart.

## What was said (41 messages)

| At s | From | To | Text |
|---|---|---|---|
| 194622 | Car1 | team | Car1 going to P07 |
| 194629 | Drone2 | team | Drone2 starting patrol at P07 |
| 194640 | Drone1 | team | Drone1 going to P03 instead of P07 |
| 194659 | Drone2 | team | Drone2 going to P01 |
| 194671 | Drone2 | team | Drone2 going to pursue T1 |
| 194676 | Car1 | team | Car1 going to P07 to start pursuit of T1 |
| 194698 | Drone2 | team | Drone2 following T1 |
| 194709 | Drone1 | team | Drone1 going to T1 now |
| 194730 | Drone2 | team | Drone2 continuing to follow T1 |
| 194735 | Drone1 | team | Drone1 following T1 from above |
| 194761 | Drone2 | team | Drone2 continuing to follow T1 |
| 194762 | Car1 | team | Car1 following T1 behind |
| 194775 | Drone1 | team | Drone1 continuing to follow T1 from above |
| 194792 | Drone1 | team | Drone1 following T1 from the left |
| 194802 | Car1 | team | Car1 following T1 ahead |
| 194803 | Drone2 | team | Drone2 following T1 on the left |
| 194822 | Drone1 | team | Drone1 continuing to follow T1 from the left |
| 194833 | Drone2 | team | Drone2 will follow T1 on the right |
| 194853 | Drone1 | team | Drone1 continuing to follow T1 from the left |
| 194864 | Drone2 | team | Drone2 will continue to follow T1 on the right |
| 194874 | Car1 | team | Car1 following T1 from behind |
| 194888 | Drone1 | team | Drone1 continuing to follow T1 from the left |
| 194894 | Drone2 | team | Drone2 continuing to follow T1 on the right |
| 194910 | Car1 | team | Car1 following T1 from behind |
| 194915 | Drone2 | team | Drone2 going to pursue T1 |
| 194924 | Drone1 | team | Drone1 following T1 from behind |
| 194943 | Drone2 | team | Drone2 will follow T1 on the right |
| 194956 | Drone1 | team | Drone1 continuing to follow T1 from behind |
| 194975 | Drone2 | team | Drone2 will follow T1 on the left |
| 194982 | Car1 | team | Car1 closing in on T1 from ahead |
| 194996 | Drone1 | team | Drone1 continuing to follow T1 from behind |
| 195008 | Drone2 | team | Drone2 will continue to follow T1 on the right |
| 195027 | Drone1 | team | Drone1 will continue to follow T1 from behind |
| 195039 | Drone2 | team | Drone2 will follow T1 on the left |
| 195058 | Drone1 | team | Drone1 continuing to follow T1 from behind |
| 195068 | Car1 | team | Car1 will follow T1 ahead |
| 195081 | Drone1 | team | Drone1 returning home and landing |
| 195081 | Drone2 | team | Drone2 returning home |
| 195090 | Car1 | command | Car1 returning home |
| 195118 | Drone2 | command | Drone2 has returned home and landed. |
| 195123 | Drone1 | command | Drone1 has returned home and landed. |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (3)

- 195090 s, Car1: Car1 returning home
- 195118 s, Drone2: Drone2 has returned home and landed.
- 195123 s, Drone1: Drone1 has returned home and landed.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 277 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 20 times; the answer used on arriving 16 times, set aside 4 (the follow of T1 did not run its time: 2; it did not arrive at P03: 1; a word came about P03, the place it chose: 1).

The model was asked 58 times: 759.1 s in all, median 13.14 s, longest 24.91 s; 345982 tokens, the largest single choice 17351. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

908 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P01, P06, P08, P09, P12, P13; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1 ended after 507 s of a 1800 s patrol; Drone2 ended after 511 s of a 1800 s patrol.
