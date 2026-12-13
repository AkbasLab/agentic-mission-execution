# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-12T20:43:58, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 2 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 75.31 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Car1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `team_command`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 0 | 0 | 0 | 0 | 1800 |
| P02 | 0 | 0 | 0 | 0 | 1800 |
| P05 | 0 | 0 | 0 | 0 | 1800 |
| P07 | 2 | 1 | 0 | 1 | 1601 |
| P09 | 1 | 0 | 0 | 1 | 1433 |
| P10 | 2 | 0 | 0 | 2 | 1363 |
| P12 | 1 | 0 | 1 | 0 | 1694 |
| P13 | 0 | 0 | 0 | 0 | 1800 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 2371 | 75.3 | 4 | 21 | 1 | 19 | 18 | 1 at 5 m/s, 7 at 8 m/s, 5 at 12 m/s |
| Drone2 | 981 | 81.5 | 2 | 18 | 0 | 11 | 16 | 1 at 5 m/s, 1 at 8 m/s, 11 at 12 m/s |
| Car1 | 1878 | — (car) | 0 | 14 | 0 | 0 | 9 | 9 at 8 m/s |

## Teamwork

Of 5 choices of a place, 0 (0 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 42 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 18 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 4. Drones in the air are routed 10 m apart.

## What was said (43 messages)

| At s | From | To | Text |
|---|---|---|---|
| 144482 | Car1 | team | Car1 is going to P01 |
| 144499 | Drone1 | team | Drone1 is going to P02 |
| 144510 | Drone2 | team | Drone2 is going to P05 |
| 144517 | Car1 | team | Car1 going to P10 to start pursuit of T1 |
| 144525 | Drone2 | team | Drone2 is going to pursue T1 |
| 144529 | Drone1 | team | Drone1 is going to pursue T1 |
| 144554 | Drone2 | team | Drone2 is going to pursue T1 |
| 144562 | Car1 | team | Car1 is following T1 |
| 144577 | Drone1 | team | Drone1 is going to follow T1 on the left |
| 144587 | Drone2 | team | Drone2 is following T1 |
| 144618 | Drone2 | team | Drone2 continues following T1 |
| 144619 | Drone1 | team | Drone1 is going to follow T1 on the left |
| 144634 | Car1 | team | Car1 is following T1 behind |
| 144645 | Drone2 | team | Drone2 is following T1 on the right |
| 144648 | Drone1 | team | Drone1 is going to follow T1 on the right |
| 144659 | Car1 | team | Car1 is following T1 behind |
| 144692 | Drone2 | team | Drone2 is following T1 on the left |
| 144700 | Drone1 | team | Drone1 is going to follow T1 on the left at 10m |
| 144737 | Drone2 | team | Drone2 is going to follow T1 on the right |
| 144742 | Car1 | team | Car1 is following T1 behind |
| 144756 | Drone1 | team | Drone1 is going to follow T1 on the right |
| 144766 | Drone2 | team | Drone2 is going to follow T1 from behind |
| 144767 | Car1 | team | Car1 is following T1 from behind |
| 144781 | Drone1 | team | Drone1 is going to follow T1 on the left |
| 144798 | Drone2 | team | Drone2 is going to follow T1 on the right |
| 144813 | Drone1 | team | Drone1 is going to follow T1 on the right |
| 144845 | Drone1 | team | Drone1 is going to T1 to close in |
| 144851 | Drone2 | team | Drone2 is going to follow T1 from behind |
| 144854 | Car1 | team | Car1 is closing in on T1 from ahead |
| 144874 | Drone1 | team | Drone1 is going to T1 to close in |
| 144883 | Drone2 | team | Drone2 is going to follow T1 from ahead |
| 144914 | Drone1 | team | Drone1 is going to T1 to close in |
| 144923 | Car1 | command | Car1 is returning home now |
| 144931 | Drone2 | team | Drone2 is going home |
| 144936 | Drone1 | team | Drone1 is going home to land |
| 144978 | Drone2 | team | Drone2 is taking off to go home |
| 145012 | Drone1 | team | Drone1 is taking off to go home and land |
| 145020 | Drone2 | team | Drone2 is charging before landing |
| 145188 | Drone1 | team | Drone1 is taking off to go home and land |
| 145231 | Drone1 | team | Drone1 is taking off to go home and land |
| 145256 | Drone1 | team | Drone1 is landing |
| 145268 | Drone1 | team | Drone1 is charging before landing |
| 145363 | Drone2 | team | Drone2 is taking off to go home and land |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (1)

- 144923 s, Car1: Car1 is returning home now

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 528 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 12 times; the answer used on arriving 5 times, set aside 7 (the answer cannot be used on arriving: 5; something else happened: 1; the follow of T1 did not run its time: 1).

The model was asked 73 times: 917.9 s in all, median 13.28 s, longest 41.24 s; 475078 tokens, the largest single choice 20955. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

910 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P01, P02, P05, P13; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1's agent did not end the mission itself; Drone1 ended after 899 s of a 1800 s patrol; Drone2 still in the air at the end; Drone2's agent did not end the mission itself; Drone2 ended after 900 s of a 1800 s patrol.
