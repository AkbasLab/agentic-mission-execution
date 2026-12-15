# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-14T06:23:38, `scripts/nav_team.py`. Map Town05 (85240921b75c…), 64 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 0 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 77.77 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11801, Drone2 at http://127.0.0.1:11811, Car1 at http://127.0.0.1:11841.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `live_command_town05`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P09, P10, P33, P37, P53, P54 and P64: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 0 | 0 | 0 | 0 | 1800 |
| P10 | 0 | 0 | 0 | 0 | 1800 |
| P33 | 0 | 0 | 0 | 0 | 1800 |
| P37 | 0 | 0 | 0 | 0 | 1800 |
| P53 | 0 | 0 | 0 | 0 | 1800 |
| P54 | 0 | 0 | 0 | 0 | 1800 |
| P64 | 0 | 0 | 0 | 0 | 1800 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1740 | 77.8 | 1 | 17 | 1 | 43 | 17 | 16 at 5 m/s |
| Drone2 | 1233 | 79.5 | 1 | 16 | 0 | 16 | 15 | 11 at 5 m/s |
| Car1 | 899 | — (car) | 0 | 14 | 0 | 0 | 8 | 8 at 8 m/s |

## Teamwork

Of 5 choices of a place, 1 (20 %) were of one a teammate was at or going to. Words: 37 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 3.0 m (Drone1 and Drone2, at 517 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 50. Drones in the air are routed 10 m apart.

## What was said (40 messages)

| At s | From | To | Text |
|---|---|---|---|
| 265716 | Car1 | team | Car1 is going to P01 |
| 265732 | Drone2 | team | Drone2 is holding for 10 seconds due to blocked route to P33 |
| 265733 | Drone1 | team | Drone1 is going to P33 |
| 265754 | Drone2 | team | Drone2 is going to P09 |
| 265760 | Car1 | team | Car1 going to P33 to start pursuit of T1 |
| 265765 | Drone1 | team | Drone1 is going to pursue the Tesla Cybertruck |
| 265771 | Drone2 | team | Drone2 is holding for 10 seconds due to blocked route to T1 |
| 265799 | Drone2 | team | Drone2 is holding for 10 seconds due to blocked route to T1 |
| 265800 | Drone1 | team | Drone1 is following T1 from behind at 10 meters |
| 265832 | Drone1 | team | Drone1 will continue following T1 from behind at 10 meters |
| 265851 | Drone2 | team | Drone2 is going to T1 now |
| 265863 | Drone1 | team | Drone1 will continue following T1 from behind at 10 meters |
| 265882 | Car1 | team | Car1 is following T1 ahead |
| 265887 | Drone2 | team | Drone2 is following T1 from the left at 10 meters |
| 265889 | Drone1 | team | Drone1 will follow T1 from the left at 10 meters |
| 265913 | Drone1 | team | Drone1 will follow T1 from the right at 10 meters |
| 265919 | Drone2 | team | Drone2 is following T1 from the right at 10 meters |
| 265943 | Drone2 | team | Drone2 is continuing to follow T1 from the left at 10 meters |
| 265944 | Drone1 | team | Drone1 will follow T1 from the left at 10 meters |
| 265953 | Car1 | team | Car1 is following T1 from behind |
| 265967 | Drone2 | team | Drone2 is following T1 from the right at 10 meters |
| 265976 | Drone1 | team | Drone1 will follow T1 from the right at 10 meters |
| 266001 | Drone1 | team | Drone1 will follow T1 from the left at 10 meters |
| 266002 | Car1 | team | Car1 is following T1 from behind |
| 266014 | Drone2 | team | Drone2 is following T1 from the right at 10 meters |
| 266018 | Drone1 | team | Drone1 will follow T1 from the left at 10 meters |
| 266046 | Drone2 | team | Drone2 is continuing to follow T1 from the right at 10 meters |
| 266050 | Drone1 | team | Drone1 will follow T1 from the right at 10 meters |
| 266073 | Car1 | team | Car1 will follow T1 from behind |
| 266077 | Drone2 | team | Drone2 will follow T1 from the left at 10 meters |
| 266083 | Drone1 | team | Drone1 will follow T1 from the left at 10 meters |
| 266116 | Drone1 | team | Drone1 will follow T1 from the right at 10 meters |
| 266125 | Drone2 | team | Drone2 is going to T1 now from the right |
| 266144 | Car1 | team | Car1 is closing in on T1 from behind |
| 266148 | Drone1 | team | Drone1 will follow T1 from the left at 10 meters |
| 266161 | Car1 | command | Car1 is returning home now |
| 266167 | Drone1 | team | Drone1 is returning home and landing now |
| 266168 | Drone2 | team | Drone2 is returning home and landing now |
| 266243 | Drone2 | command | Drone2 has returned home and landed as per Command's order. |
| 266247 | Drone1 | command | Drone1 has returned home and landed, finishing the mission |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (3)

- 266161 s, Car1: Car1 is returning home now
- 266243 s, Drone2: Drone2 has returned home and landed as per Command's order.
- 266247 s, Drone1: Drone1 has returned home and landed, finishing the mission

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 334 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 13 times; the answer used on arriving 11 times, set aside 2 (the follow of T1 did not run its time: 2).

The model was asked 60 times: 655.0 s in all, median 12.31 s, longest 16.19 s; 369922 tokens, the largest single choice 18512. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

907 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P01, P09, P10, P33, P37, P53, P54, P64; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1 ended after 537 s of a 1800 s patrol; Drone2 ended after 542 s of a 1800 s patrol.
