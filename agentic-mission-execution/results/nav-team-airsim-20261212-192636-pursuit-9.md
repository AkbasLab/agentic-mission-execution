# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-12T19:26:28, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 4 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 69.44 %.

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
| P07 | 3 | 2 | 1 | 0 | 1678 |
| P09 | 0 | 0 | 0 | 0 | 1800 |
| P10 | 1 | 0 | 0 | 1 | 1712 |
| P12 | 0 | 0 | 0 | 0 | 1800 |
| P13 | 1 | 0 | 1 | 0 | 1676 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 941 | 69.4 | 0 | 9 | 215 | 220 | 8 | 1 at 5 m/s, 5 at 8 m/s, 2 at 12 m/s |
| Drone2 | 1737 | 78.8 | 7 | 31 | 0 | 30 | 31 | 1 at 5 m/s, 14 at 8 m/s |
| Car1 | 1176 | — (car) | 0 | 16 | 0 | 0 | 10 | 10 at 8 m/s |

## Teamwork

Of 4 choices of a place, 0 (0 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 48 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 26 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 15. Drones in the air are routed 10 m apart.

## What was said (49 messages)

| At s | From | To | Text |
|---|---|---|---|
| 139833 | Car1 | team | Car1 is going to P01 |
| 139844 | Drone2 | team | Drone2 is going to P05 at 5 m/s |
| 139850 | Drone1 | team | Drone1 is going to P02 |
| 139868 | Car1 | team | Car1 is going to P10 at 8 m/s to start pursuit of T1 |
| 139875 | Drone2 | team | Drone2 is going to T1 at 8 m/s |
| 139880 | Drone1 | team | Drone1 is going to pursue T1 |
| 139898 | Drone2 | team | Drone2 is following T1 |
| 139916 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 139930 | Drone2 | team | Drone2 continues following T1 |
| 139947 | Drone1 | team | Drone1 is going to pursue T1 |
| 139982 | Drone2 | team | Drone2 is following T1 ahead |
| 139989 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 140002 | Drone1 | team | Drone1 is following T1 on the left at 20 m |
| 140004 | Drone2 | team | Drone2 is following T1 on the left side |
| 140013 | Car1 | team | Car1 is following T1 behind |
| 140026 | Drone1 | team | Drone1 is following T1 on the right at 20 m |
| 140036 | Drone2 | team | Drone2 will follow T1 on the right side |
| 140067 | Drone2 | team | Drone2 continues following T1 on the right side |
| 140080 | Drone1 | team | Drone1 is following T1 on the left at 10 m |
| 140091 | Car1 | team | Car1 will follow T1 behind |
| 140098 | Drone2 | team | Drone2 continues following T1 on the right side |
| 140115 | Drone2 | team | Drone2 will follow T1 on the right side |
| 140121 | Car1 | team | Car1 is following T1 behind |
| 140140 | Drone1 | team | Drone1 is going to T1 now at 12 m/s and 38 m altitude |
| 140148 | Drone2 | team | Drone2 continues following T1 on the right side, switching to behind |
| 140180 | Drone2 | team | Drone2 continues following T1 behind |
| 140195 | Car1 | team | Car1 will follow T1 ahead to close in |
| 140211 | Drone2 | team | Drone2 continues following T1 behind |
| 140243 | Drone2 | team | Drone2 continues following T1 behind |
| 140268 | Car1 | team | Car1 is closing in on T1 from ahead |
| 140273 | Drone2 | team | Drone2 is returning home and landing now |
| 140290 | Car1 | command | Car1 is returning home now |
| 140295 | Drone1 | team | Drone1 is holding for 10 seconds to reassess route to home |
| 140335 | Drone2 | team | Drone2 is charging its battery. |
| 140404 | Drone2 | team | Drone2 is taking off to return home and land now |
| 140428 | Drone2 | team | Drone2 is landing now |
| 140439 | Drone2 | team | Drone2 is taking off to return home and land now |
| 140463 | Drone2 | team | Drone2 is landing now |
| 140475 | Drone2 | team | Drone2 is charging its battery before landing. |
| 140544 | Drone2 | team | Drone2 is taking off to return home and land now |
| 140569 | Drone2 | team | Drone2 is landing now |
| 140581 | Drone2 | team | Drone2 is taking off to return home and land now |
| 140605 | Drone2 | team | Drone2 is landing now |
| 140622 | Drone2 | team | Drone2 is taking off to return home and land now |
| 140645 | Drone2 | team | Drone2 is landing now |
| 140662 | Drone2 | team | Drone2 is taking off to return home and land now |
| 140686 | Drone2 | team | Drone2 is landing now |
| 140697 | Drone2 | team | Drone2 is taking off to return home and land now |
| 140722 | Drone2 | team | Drone2 is landing now |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (1)

- 140290 s, Car1: Car1 is returning home now

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 497 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 12 times; the answer used on arriving 9 times, set aside 3 (the answer cannot be used on arriving: 2; the follow of T1 did not run its time: 1).

The model was asked 78 times: 853.8 s in all, median 11.08 s, longest 29.64 s; 487776 tokens, the largest single choice 20612. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

919 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P01, P02, P05, P09, P12; Car1 touched vehicle.audi.etron, vehicle.mitsubishi.fusorosa; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1 still in the air at the end; Drone1's agent did not end the mission itself; Drone1 ended after 899 s of a 1800 s patrol; Drone2's agent did not end the mission itself; Drone2 ended after 904 s of a 1800 s patrol.
