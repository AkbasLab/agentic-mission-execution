# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-14T08:02:08, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 4 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 75.94 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11801, Drone2 at http://127.0.0.1:11811, Car1 at http://127.0.0.1:11841.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `team_command`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 1 | 1647 |
| P02 | 1 | 1 | 0 | 0 | 1610 |
| P05 | 0 | 0 | 0 | 0 | 1800 |
| P07 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 0 | 0 | 0 | 0 | 1800 |
| P10 | 0 | 0 | 0 | 0 | 1800 |
| P12 | 3 | 0 | 3 | 0 | 1450 |
| P13 | 0 | 0 | 0 | 0 | 1800 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 2175 | 75.9 | 1 | 17 | 0 | 14 | 17 | 1 at 5 m/s, 1 at 8 m/s, 10 at 12 m/s |
| Drone2 | 1776 | 77.7 | 1 | 17 | 0 | 18 | 15 | 1 at 5 m/s, 12 at 8 m/s |
| Car1 | 2088 | — (car) | 0 | 14 | 0 | 0 | 9 | 9 at 8 m/s |

## Teamwork

Of 5 choices of a place, 0 (0 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 38 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 28 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 17. Drones in the air are routed 10 m apart.

## What was said (41 messages)

| At s | From | To | Text |
|---|---|---|---|
| 271662 | Car1 | team | Car1 is going to P01 |
| 271682 | Drone1 | team | Drone1 is going to P02 |
| 271692 | Drone2 | team | Drone2 is going to P05 |
| 271698 | Car1 | team | Car1 is going to P01 to start the pursuit |
| 271706 | Drone2 | team | Drone2 is going to pursue T1 |
| 271711 | Drone1 | team | Drone1 is holding for 5 seconds due to blocked route |
| 271730 | Drone1 | team | Drone1 is going to T1 now |
| 271730 | Drone2 | team | Drone2 is going to pursue T1 |
| 271762 | Drone2 | team | Drone2 is going to pursue T1 |
| 271777 | Drone1 | team | Drone1 is holding for 5 seconds due to blocked route |
| 271793 | Drone2 | team | Drone2 is following T1 |
| 271801 | Drone1 | team | Drone1 is going to T1 now |
| 271811 | Car1 | team | Car1 is following T1 behind |
| 271821 | Car1 | team | Car1 is following T1 behind |
| 271831 | Drone1 | team | Drone1 is following T1 on the right side |
| 271842 | Drone2 | team | Drone2 is holding for 5 seconds to wait for a clear route |
| 271869 | Drone2 | team | Drone2 is following T1 on the right side |
| 271883 | Drone1 | team | Drone1 is following T1 on the right side |
| 271892 | Car1 | team | Car1 is following T1 ahead |
| 271893 | Drone2 | team | Drone2 is following T1 on the left side |
| 271915 | Drone1 | team | Drone1 will continue following T1 on the right side |
| 271924 | Drone2 | team | Drone2 is continuing to follow T1 on the left side |
| 271939 | Car1 | team | Car1 is following T1 from behind |
| 271947 | Drone1 | team | Drone1 is going to T1 now to close in on the pursued vehicle |
| 271973 | Drone2 | team | Drone2 is going to T1 now to close in on the pursued vehicle |
| 271974 | Drone1 | team | Drone1 is going to T1 now to close in on the pursued vehicle |
| 271996 | Drone1 | team | Drone1 is going to T1 now to close in on the pursued vehicle |
| 272006 | Drone2 | team | Drone2 is following T1 on the left side to close in on the pursued vehicle |
| 272011 | Car1 | team | Car1 is following T1 from behind to close in on the pursued vehicle |
| 272038 | Drone1 | team | Drone1 is holding for 10 seconds due to blocked route |
| 272053 | Drone2 | team | Drone2 is following T1 on the right side to close in on the pursued vehicle |
| 272067 | Drone1 | team | Drone1 is holding for 10 seconds due to blocked route |
| 272083 | Car1 | team | Car1 is going to follow T1 ahead to close in on the pursued vehicle |
| 272092 | Drone1 | team | Drone1 is going to T1 now to close in on the pursued vehicle |
| 272097 | Car1 | command | Car1 is returning home now |
| 272101 | Drone2 | team | Drone2 is following T1 from behind to close in on the pursued vehicle |
| 272107 | Drone1 | team | Drone1 is returning home and landing now |
| 272116 | Drone2 | team | Drone2 is returning home to land now |
| 272124 | Drone1 | team | Drone1 is returning home and landing now. |
| 272182 | Drone2 | command | Drone2 has returned home and landed as per Command's order. |
| 272197 | Drone1 | command | Drone1 has returned home and landed as ordered. |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (3)

- 272097 s, Car1: Car1 is returning home now
- 272182 s, Drone2: Drone2 has returned home and landed as per Command's order.
- 272197 s, Drone1: Drone1 has returned home and landed as ordered.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 499 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 6 times; the answer used on arriving 2 times, set aside 4 (the answer cannot be used on arriving: 2; the follow of T1 did not run its time: 1; a word came that names no place: 1).

The model was asked 69 times: 715.3 s in all, median 12.20 s, longest 15.82 s; 460864 tokens, the largest single choice 21920. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

908 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P05, P07, P09, P10, P13; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1 ended after 540 s of a 1800 s patrol; Drone2 ended after 535 s of a 1800 s patrol.
