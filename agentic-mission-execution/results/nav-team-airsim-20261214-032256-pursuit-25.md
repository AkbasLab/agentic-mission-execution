# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-14T03:21:48, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 1 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 77.78 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Car1 at http://127.0.0.1:11741.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `team_command`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 1 | 1621 |
| P02 | 0 | 0 | 0 | 0 | 1800 |
| P05 | 0 | 0 | 0 | 0 | 1800 |
| P07 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 1 | 0 | 1 | 0 | 1412 |
| P10 | 0 | 0 | 0 | 0 | 1800 |
| P12 | 0 | 0 | 0 | 0 | 1800 |
| P13 | 0 | 0 | 0 | 0 | 1800 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1902 | 77.8 | 1 | 14 | 0 | 38 | 14 | 1 at 5 m/s, 12 at 8 m/s |
| Drone2 | 1812 | 78.4 | 1 | 16 | 0 | 12 | 14 | 1 at 5 m/s, 6 at 8 m/s, 6 at 12 m/s |
| Car1 | 2266 | — (car) | 0 | 16 | 0 | 0 | 10 | 10 at 8 m/s |

## Teamwork

Of 5 choices of a place, 0 (0 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 35 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 28 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 27. Drones in the air are routed 10 m apart.

## What was said (38 messages)

| At s | From | To | Text |
|---|---|---|---|
| 254811 | Car1 | team | Car1 is going to P01 |
| 254830 | Drone1 | team | Drone1 is going to P02 |
| 254840 | Drone2 | team | Drone2 is going to P05 |
| 254846 | Car1 | team | Car1 is going to P01 to start pursuit of T1 |
| 254853 | Drone1 | team | Drone1 is going to pursue T1 |
| 254853 | Drone2 | team | Drone2 is going to T1 |
| 254882 | Drone1 | team | Drone1 is following T1 |
| 254905 | Drone2 | team | Drone2 is going to T1 |
| 254943 | Drone1 | team | Drone1 is following T1 |
| 254951 | Drone2 | team | Drone2 is going to T1 |
| 254967 | Car1 | team | Car1 is following T1 ahead |
| 254975 | Drone1 | team | Drone1 is following T1 on the right side |
| 254975 | Drone2 | team | Drone2 is following T1 on its left side |
| 255006 | Drone1 | team | Drone1 will continue following T1 on the right side |
| 255007 | Drone2 | team | Drone2 will continue following T1 on its left side |
| 255008 | Car1 | team | Car1 is following T1 behind |
| 255050 | Car1 | team | Car1 is following T1 behind |
| 255050 | Drone1 | team | Drone1 is following T1 on the right side |
| 255054 | Drone2 | team | Drone2 is following T1 on its right side |
| 255084 | Drone2 | team | Drone2 is following T1 behind |
| 255087 | Car1 | team | Car1 is following T1 from behind |
| 255096 | Drone1 | team | Drone1 is following T1 from behind |
| 255105 | Drone2 | team | Drone2 is following T1 behind |
| 255128 | Drone1 | team | Drone1 will continue following T1 from behind |
| 255130 | Car1 | team | Car1 is closing in on T1 from ahead |
| 255152 | Drone2 | team | Drone2 is going to T1 from the opposite direction |
| 255159 | Drone1 | team | Drone1 will continue following T1 from behind |
| 255173 | Car1 | team | Car1 is closing in on T1 from the opposite direction |
| 255182 | Drone2 | team | Drone2 is going to T1 from the opposite direction |
| 255190 | Drone1 | team | Drone1 will continue following T1 from behind |
| 255216 | Car1 | team | Car1 is following T1 behind |
| 255222 | Drone1 | team | Drone1 will continue following T1 from behind |
| 255226 | Drone2 | team | Drone2 is going to T1 from the opposite direction |
| 255246 | Car1 | command | Car1 is returning home |
| 255252 | Drone2 | team | Drone2 is returning home |
| 255253 | Drone1 | team | Drone1 is returning home and landing now. |
| 255298 | Drone2 | command | Drone2 has returned home and landed as per Command's order. |
| 255311 | Drone1 | command | Drone1 has returned home and landed as per Command's order. |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (3)

- 255246 s, Car1: Car1 is returning home
- 255298 s, Drone2: Drone2 has returned home and landed as per Command's order.
- 255311 s, Drone1: Drone1 has returned home and landed as per Command's order.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 352 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 11 times; the answer used on arriving 6 times, set aside 5 (the follow of T1 did not run its time: 3; the answer cannot be used on arriving: 2).

The model was asked 62 times: 653.5 s in all, median 11.96 s, longest 15.60 s; 364296 tokens, the largest single choice 19384. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

910 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P02, P05, P07, P10, P12, P13; Car1 touched static.vegetation; Car1's agent did not end the mission itself; Car1 ended after 902 s of a 1800 s patrol; Drone1 ended after 505 s of a 1800 s patrol; Drone2 ended after 502 s of a 1800 s patrol.
