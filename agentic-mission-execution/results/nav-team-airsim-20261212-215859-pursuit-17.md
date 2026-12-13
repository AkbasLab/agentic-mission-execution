# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-12T21:58:20, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 6 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 77.81 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Car1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `team_command`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 0 | 0 | 0 | 0 | 1800 |
| P02 | 2 | 2 | 0 | 0 | 1590 |
| P05 | 1 | 1 | 0 | 0 | 1719 |
| P07 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 1 | 0 | 0 | 1 | 1535 |
| P10 | 3 | 0 | 1 | 2 | 1367 |
| P12 | 0 | 0 | 0 | 0 | 1800 |
| P13 | 2 | 0 | 2 | 0 | 1615 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1814 | 78.7 | 2 | 16 | 0 | 7 | 15 | 1 at 5 m/s, 5 at 8 m/s, 5 at 12 m/s |
| Drone2 | 1647 | 77.8 | 3 | 25 | 0 | 14 | 20 | 1 at 5 m/s, 5 at 8 m/s, 6 at 12 m/s |
| Car1 | 1727 | — (car) | 0 | 15 | 0 | 0 | 9 | 9 at 8 m/s |

## Teamwork

Of 5 choices of a place, 0 (0 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 43 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 28 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 14. Drones in the air are routed 10 m apart.

## What was said (44 messages)

| At s | From | To | Text |
|---|---|---|---|
| 148975 | Car1 | team | Car1 is going to P01 |
| 148994 | Drone1 | team | Drone1 is going to P02 |
| 149005 | Drone2 | team | Drone2 is going to P05 |
| 149010 | Car1 | team | Car1 going to P10 to start pursuit of T1 |
| 149022 | Drone1 | team | Drone1 is going to pursue T1 |
| 149047 | Drone2 | team | Drone2 is going to pursue T1 |
| 149059 | Drone1 | team | Drone1 is going to pursue T1 |
| 149077 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 149095 | Drone1 | team | Drone1 is following T1 behind at 8 m/s |
| 149101 | Drone2 | team | Drone2 is going to pursue T1 |
| 149135 | Car1 | team | Car1 is going to follow T1 ahead |
| 149161 | Drone2 | team | Drone2 is going to follow T1 on the left side |
| 149184 | Drone1 | team | Drone1 is going to follow T1 on the right side |
| 149193 | Drone2 | team | Drone2 is going to follow T1 on the right side |
| 149207 | Car1 | team | Car1 is following T1 behind |
| 149226 | Drone2 | team | Drone2 is going to follow T1 on the left side |
| 149236 | Drone1 | team | Drone1 is going to follow T1 on the left side |
| 149253 | Car1 | team | Car1 is going to follow T1 behind |
| 149266 | Drone1 | team | Drone1 is going to pursue T1 |
| 149275 | Drone2 | team | Drone2 is holding to avoid collision with Drone1 |
| 149295 | Drone2 | team | Drone2 is going to T1 |
| 149306 | Drone1 | team | Drone1 is going to pursue T1 |
| 149314 | Drone2 | team | Drone2 is going to T1 |
| 149326 | Car1 | team | Car1 is following T1 from behind |
| 149345 | Drone2 | team | Drone2 is going to T1 |
| 149349 | Drone1 | team | Drone1 is holding to reassess pursuit of T1 |
| 149374 | Drone1 | team | Drone1 is going to pursue T1 |
| 149383 | Drone2 | team | Drone2 is going to follow T1 on the left side |
| 149400 | Car1 | team | Car1 is following T1 from behind |
| 149410 | Car1 | command | Car1 is returning home now |
| 149423 | Drone1 | team | Drone1 is returning home and landing |
| 149459 | Drone2 | team | Drone2 is returning home and landing |
| 149467 | Drone1 | team | Drone1 is charging before landing |
| 149512 | Drone2 | team | Drone2 is charging before landing |
| 149641 | Drone2 | team | Drone2 is taking off to return home and land |
| 149664 | Drone2 | team | Drone2 is landing |
| 149681 | Drone2 | team | Drone2 is charging before landing |
| 149779 | Drone1 | team | Drone1 is taking off to return home and land |
| 149804 | Drone1 | team | Drone1 is landing |
| 149810 | Drone2 | team | Drone2 is taking off to return home and land |
| 149815 | Drone1 | team | Drone1 is charging before landing |
| 149834 | Drone2 | team | Drone2 is landing |
| 149851 | Drone2 | team | Drone2 is taking off to return home and land |
| 149873 | Drone2 | team | Drone2 is landing |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (1)

- 149410 s, Car1: Car1 is returning home now

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 588 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 8 times; the answer used on arriving 2 times, set aside 6 (the follow of T1 did not run its time: 3; a word came that names no place: 1; the answer cannot be used on arriving: 1; it did not arrive at P13: 1).

The model was asked 81 times: 852.5 s in all, median 11.56 s, longest 23.87 s; 524130 tokens, the largest single choice 19016. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

917 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P01, P07, P12; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1's agent did not end the mission itself; Drone1 ended after 899 s of a 1800 s patrol; Drone2's agent did not end the mission itself; Drone2 ended after 914 s of a 1800 s patrol.
