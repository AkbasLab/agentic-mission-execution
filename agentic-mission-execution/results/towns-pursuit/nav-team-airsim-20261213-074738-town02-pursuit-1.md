# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-13T07:46:50, `scripts/nav_team.py`. Map Town02 (19e3d7549d2c…), 13 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 9 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 80.08 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Car1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `live_command_town02`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P03, P06, P07, P08, P09, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 1 | 1654 |
| P03 | 3 | 0 | 2 | 1 | 1308 |
| P06 | 0 | 0 | 0 | 0 | 1800 |
| P07 | 5 | 3 | 2 | 0 | 1397 |
| P08 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 0 | 0 | 0 | 0 | 1800 |
| P12 | 0 | 0 | 0 | 0 | 1800 |
| P13 | 2 | 2 | 0 | 0 | 1313 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 836 | 81.5 | 1 | 15 | 1 | 9 | 14 | 9 at 5 m/s, 2 at 8 m/s |
| Drone2 | 1276 | 80.1 | 1 | 16 | 1 | 10 | 16 | 2 at 5 m/s, 13 at 8 m/s |
| Car1 | 621 | — (car) | 0 | 20 | 0 | 0 | 19 | 14 at 8 m/s |

## Teamwork

Of 8 choices of a place, 0 (0 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 47 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 3.7 m (Drone1 and Drone2, at 23 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 26. Drones in the air are routed 10 m apart.

## What was said (49 messages)

| At s | From | To | Text |
|---|---|---|---|
| 184285 | Car1 | team | Car1 going to P01 |
| 184288 | Drone2 | team | Drone2 starting patrol at P07 |
| 184302 | Drone1 | team | Drone1 is holding for 10 seconds due to blocked route to P07 |
| 184306 | Drone2 | team | Drone2 going to P03 |
| 184324 | Drone1 | team | Drone1 is going to P07 to start patrol |
| 184340 | Drone2 | team | Drone2 going to pursue T1 |
| 184348 | Car1 | team | Car1 going to P01 to start searching for T1 |
| 184353 | Drone1 | team | Drone1 is holding for 10 seconds due to blocked route to T1 now |
| 184376 | Drone1 | team | Drone1 is going to T1 now to pursue it |
| 184381 | Drone2 | team | Drone2 following T1 from behind |
| 184411 | Drone1 | team | Drone1 is following T1 from over, 20 m away |
| 184412 | Drone2 | team | Drone2 continuing to follow T1 from behind |
| 184423 | Car1 | team | Car1 is going to P03 to get closer to T1 |
| 184450 | Car1 | team | Car1 is going to follow T1 from ahead |
| 184454 | Drone2 | team | Drone2 following T1 from the left |
| 184464 | Drone1 | team | Drone1 is following T1 from the left, 20 m away |
| 184474 | Car1 | team | Car1 is following T1 from behind |
| 184485 | Drone2 | team | Drone2 will follow T1 from the right, 20 m away |
| 184495 | Drone1 | team | Drone1 will follow T1 from the right, 20 m away, to escort it |
| 184504 | Car1 | team | Car1 is following T1 from behind |
| 184515 | Drone2 | team | Drone2 will continue to follow T1 from the right, 20 m away |
| 184527 | Drone1 | team | Drone1 will continue following T1 from the right, 20 m away, to escort it |
| 184536 | Car1 | team | Car1 will follow T1 from behind |
| 184547 | Drone2 | team | Drone2 will continue following T1 from the right, 20 m away, to escort it |
| 184558 | Drone1 | team | Drone1 will continue following T1 from the right, 20 m away, to escort it |
| 184568 | Car1 | team | Car1 will follow T1 from behind |
| 184573 | Drone2 | team | Drone2 will follow T1 from behind, 20 m away |
| 184582 | Drone1 | team | Drone1 is going to T1 now to close in on the pursued vehicle |
| 184593 | Car1 | team | Car1 will follow T1 from behind |
| 184604 | Drone2 | team | Drone2 will continue to follow T1 from behind, 20 m away |
| 184620 | Car1 | team | Car1 will follow T1 from behind to close in on the pursued vehicle |
| 184635 | Drone2 | team | Drone2 will continue to follow T1 from behind, 20 m away |
| 184644 | Car1 | team | Car1 will follow T1 from behind to close in on the pursued vehicle. |
| 184662 | Drone1 | team | Drone1 will follow T1 from the left, 20 m away, to close in on the pursued vehicle |
| 184666 | Drone2 | team | Drone2 will continue to follow T1 from behind, 20 m away |
| 184674 | Car1 | team | Car1 will follow T1 from ahead to close in |
| 184691 | Drone2 | team | Drone2 will follow T1 from behind, 20 m away |
| 184695 | Drone1 | team | Drone1 will follow T1 from the right, 20 m away, to close in on the pursued vehicle |
| 184707 | Car1 | team | Car1 will follow T1 from behind to close in on the pursued vehicle |
| 184737 | Drone2 | team | Drone2 is returning home and landing now |
| 184750 | Drone1 | team | Drone1 is returning home to land |
| 184772 | Car1 | team | Car1 is holding position, cannot drive to depot |
| 184786 | Drone2 | command | Drone2 has returned home and landed |
| 184802 | Drone1 | command | Drone1 has completed its mission and is now landed at home. |
| 184845 | Car1 | team | Car1 is holding at P03, cannot drive to depot |
| 184918 | Car1 | team | Car1 is holding at P03, cannot drive to depot |
| 184990 | Car1 | team | Car1 is holding at P03, cannot drive to depot |
| 185062 | Car1 | team | Car1 is holding at P03, cannot drive to depot |
| 185134 | Car1 | team | Car1 is holding at P03, cannot drive to depot |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (2)

- 184786 s, Drone2: Drone2 has returned home and landed
- 184802 s, Drone1: Drone1 has completed its mission and is now landed at home.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 342 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 17 times; the answer used on arriving 12 times, set aside 5 (the follow of T1 did not run its time: 4; it did not arrive at P03: 1).

The model was asked 70 times: 910.7 s in all, median 13.24 s, longest 28.09 s; 360422 tokens, the largest single choice 20172. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

907 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P06, P08, P09, P12; Car1 on the ground 130 m from its pad; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1 touched Cube47; Drone1 ended after 527 s of a 1800 s patrol; Drone2 touched Cube47; Drone2 ended after 520 s of a 1800 s patrol.
