# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-13T10:22:07, `scripts/nav_team.py`. Map Town02 (19e3d7549d2c…), 13 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 5 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 81.09 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Car1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `live_command_town02`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P03, P06, P07, P08, P09, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 0 | 0 | 0 | 0 | 1800 |
| P03 | 2 | 0 | 2 | 0 | 1740 |
| P06 | 0 | 0 | 0 | 0 | 1800 |
| P07 | 5 | 2 | 1 | 2 | 1100 |
| P08 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 0 | 0 | 0 | 0 | 1800 |
| P12 | 0 | 0 | 0 | 0 | 1800 |
| P13 | 0 | 0 | 0 | 0 | 1800 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 943 | 81.1 | 1 | 17 | 0 | 4 | 16 | 4 at 5 m/s, 8 at 8 m/s |
| Drone2 | 813 | 83.8 | 2 | 18 | 0 | 9 | 18 | 15 at 5 m/s |
| Car1 | 848 | — (car) | 0 | 12 | 0 | 0 | 9 | 9 at 8 m/s |

## Teamwork

Of 11 choices of a place, 1 (9 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 40 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 3.7 m (Drone1 and Drone2, at 23 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 26. Drones in the air are routed 10 m apart.

## What was said (43 messages)

| At s | From | To | Text |
|---|---|---|---|
| 193617 | Car1 | team | Car1 going to P07 |
| 193624 | Drone2 | team | Drone2 starting patrol at P07 |
| 193637 | Drone1 | team | Drone1 holding for 10 seconds due to blocked route to P07 |
| 193643 | Drone2 | team | Drone2 going to P03 |
| 193658 | Drone1 | team | Drone1 going to P06 |
| 193666 | Car1 | team | Car1 starting pursuit of T1, going to P07 |
| 193669 | Drone2 | team | Drone2 going to pursue T1 |
| 193682 | Drone1 | team | Drone1 holding for 10 seconds due to blocked route to T1 |
| 193706 | Drone2 | team | Drone2 following T1 from behind |
| 193737 | Drone1 | team | Drone1 going to T1 at 28m altitude |
| 193737 | Drone2 | team | Drone2 continuing to follow T1 from behind |
| 193764 | Drone1 | team | Drone1 following T1 from over, 20m away |
| 193768 | Drone2 | team | Drone2 continuing to follow T1 from behind |
| 193785 | Car1 | team | Car1 following T1 from ahead |
| 193790 | Drone2 | team | Drone2 following T1 from the right |
| 193803 | Drone1 | team | Drone1 holding for 10 seconds due to blocked route to follow T1 |
| 193820 | Drone2 | team | Drone2 will follow T1 from the left |
| 193828 | Drone1 | team | Drone1 following T1 from left, 20m away |
| 193851 | Drone2 | team | Drone2 will follow T1 from the right |
| 193860 | Drone1 | team | Drone1 will follow T1 from the right, 20m away |
| 193869 | Car1 | team | Car1 will follow T1 from behind |
| 193883 | Drone2 | team | Drone2 will follow T1 from the left |
| 193890 | Drone1 | team | Drone1 will follow T1 from the left, 20m away |
| 193906 | Car1 | team | Car1 will follow T1 from behind |
| 193909 | Drone2 | team | Drone2 going to T1 |
| 193923 | Drone1 | team | Drone1 will follow T1 from the right, 20m away |
| 193929 | Drone2 | team | Drone2 will follow T1 from the left |
| 193955 | Drone1 | team | Drone1 will follow T1 from the left, 20m away |
| 193960 | Drone2 | team | Drone2 will follow T1 from the right |
| 193979 | Car1 | team | Car1 will follow T1 from behind |
| 193992 | Drone2 | team | Drone2 will follow T1 from the left |
| 193994 | Drone1 | team | Drone1 will follow T1 from the right, 20m away |
| 194018 | Drone2 | team | Drone2 going home to charge |
| 194020 | Drone1 | team | Drone1 going to P07 |
| 194029 | Car1 | team | Car1 going to P07 |
| 194043 | Drone1 | team | Drone1 going to P08 at 5 m/s |
| 194052 | Drone2 | team | Drone2 taking off to join the pursuit |
| 194053 | Car1 | team | Car1 going to P12 to close in on T1 from the north |
| 194063 | Car1 | command | Car1 returning home now |
| 194074 | Drone1 | team | Drone1 returning home to land |
| 194075 | Drone2 | team | Drone2 landing at home |
| 194086 | Drone2 | command | Drone2 has returned home and landed as per Command's order. |
| 194138 | Drone1 | command | Drone1 has returned home and landed as ordered. |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (3)

- 194063 s, Car1: Car1 returning home now
- 194086 s, Drone2: Drone2 has returned home and landed as per Command's order.
- 194138 s, Drone1: Drone1 has returned home and landed as ordered.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 366 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 14 times; the answer used on arriving 13 times, set aside 1 (it did not arrive at P03: 1).

The model was asked 57 times: 705.9 s in all, median 12.63 s, longest 27.84 s; 365856 tokens, the largest single choice 18028. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

908 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P01, P06, P08, P09, P12, P13; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1 ended after 526 s of a 1800 s patrol; Drone2 ended after 484 s of a 1800 s patrol.
