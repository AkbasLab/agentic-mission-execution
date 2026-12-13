# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-12T22:15:33, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 2 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 75.93 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Car1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `team_command`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 2 | 0 | 1 | 1 | 1418 |
| P02 | 0 | 0 | 0 | 0 | 1800 |
| P05 | 1 | 0 | 1 | 0 | 1724 |
| P07 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 0 | 0 | 0 | 0 | 1800 |
| P10 | 1 | 0 | 0 | 1 | 1715 |
| P12 | 1 | 0 | 0 | 1 | 1345 |
| P13 | 1 | 0 | 0 | 1 | 1494 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 2206 | 75.9 | 2 | 14 | 0 | 30 | 13 | 1 at 5 m/s, 9 at 8 m/s |
| Drone2 | 1875 | 78.1 | 4 | 24 | 1 | 19 | 21 | 1 at 5 m/s, 10 at 8 m/s, 2 at 12 m/s |
| Car1 | 2508 | — (car) | 0 | 15 | 0 | 0 | 10 | 10 at 8 m/s |

## Teamwork

Of 5 choices of a place, 0 (0 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 43 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 28 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 20. Drones in the air are routed 10 m apart.

## What was said (44 messages)

| At s | From | To | Text |
|---|---|---|---|
| 149978 | Car1 | team | Car1 is going to P01 |
| 149995 | Drone1 | team | Drone1 is going to P02 |
| 150006 | Drone2 | team | Drone2 is going to P05 |
| 150012 | Car1 | team | Car1 going to P10 to start pursuit of T1 |
| 150023 | Drone1 | team | Drone1 is going to pursue T1 |
| 150059 | Car1 | team | Car1 is following T1 behind at 8 mps |
| 150060 | Drone2 | team | Drone2 is going to pursue T1 |
| 150075 | Drone1 | team | Drone1 is going to pursue T1 |
| 150097 | Drone2 | team | Drone2 is following T1 ahead at 20 m |
| 150115 | Drone1 | team | Drone1 is going to T1 |
| 150131 | Car1 | team | Car1 is following T1 behind |
| 150147 | Drone2 | team | Drone2 is following T1 on the left at 10 m |
| 150154 | Car1 | team | Car1 is following T1 behind |
| 150160 | Drone1 | team | Drone1 is following T1 on the left side |
| 150180 | Drone2 | team | Drone2 is following T1 on the right at 10 m |
| 150222 | Drone1 | team | Drone1 will continue following T1 on the left side |
| 150227 | Drone2 | team | Drone2 is following T1 on the right at 10 m |
| 150231 | Car1 | team | Car1 is following T1 behind |
| 150254 | Car1 | team | Car1 is following T1 behind |
| 150272 | Drone2 | team | Drone2 is following T1 on the right at 10 m |
| 150274 | Drone1 | team | Drone1 is following T1 behind at 10 m |
| 150304 | Drone2 | team | Drone2 is following T1 behind at 10 m |
| 150326 | Car1 | team | Car1 is following T1 ahead |
| 150336 | Drone2 | team | Drone2 will continue following T1 behind at 10 m |
| 150340 | Drone1 | team | Drone1 will follow T1 on the right side |
| 150370 | Drone2 | team | Drone2 will continue following T1 behind at 10 m |
| 150403 | Drone2 | team | Drone2 will continue following T1 behind at 10 m |
| 150404 | Drone1 | team | Drone1 will follow T1 on the left side |
| 150415 | Car1 | team | Car1 will follow T1 ahead |
| 150417 | Drone2 | team | Drone2 is returning home |
| 150426 | Drone1 | team | Drone1 is returning home |
| 150436 | Car1 | command | Car1 is returning home now |
| 150474 | Drone2 | team | Drone2 is taking off to return home |
| 150499 | Drone1 | team | Drone1 is charging before landing |
| 150515 | Drone2 | team | Drone2 is charging before landing |
| 150646 | Drone2 | team | Drone2 is taking off to return home |
| 150670 | Drone2 | team | Drone2 is landing |
| 150681 | Drone2 | team | Drone2 is charging before landing |
| 150811 | Drone1 | team | Drone1 is taking off to return home |
| 150811 | Drone2 | team | Drone2 is taking off to return home |
| 150836 | Drone2 | team | Drone2 is landing |
| 150836 | Drone1 | team | Drone1 is landing |
| 150854 | Drone2 | team | Drone2 is taking off to return home |
| 150878 | Drone2 | team | Drone2 is landing |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (1)

- 150436 s, Car1: Car1 is returning home now

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 467 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 12 times; the answer used on arriving 8 times, set aside 4 (the answer cannot be used on arriving: 2; the follow of T1 did not run its time: 2).

The model was asked 75 times: 836.1 s in all, median 11.31 s, longest 25.76 s; 478753 tokens, the largest single choice 21130. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

918 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P02, P07, P09; Car1 touched vehicle.mitsubishi.fusorosa; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1's agent did not end the mission itself; Drone1 ended after 899 s of a 1800 s patrol; Drone2's agent did not end the mission itself; Drone2 ended after 914 s of a 1800 s patrol.
