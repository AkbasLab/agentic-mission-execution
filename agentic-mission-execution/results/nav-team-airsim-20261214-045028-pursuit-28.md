# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-14T04:50:21, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 2 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 78.35 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11801, Drone2 at http://127.0.0.1:11811, Car1 at http://127.0.0.1:11841.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `team_command`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 2 | 0 | 2 | 0 | 1615 |
| P02 | 1 | 0 | 0 | 1 | 1688 |
| P05 | 0 | 0 | 0 | 0 | 1800 |
| P07 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 1 | 0 | 0 | 1 | 1660 |
| P10 | 0 | 0 | 0 | 0 | 1800 |
| P12 | 1 | 0 | 0 | 1 | 1031 |
| P13 | 0 | 0 | 0 | 0 | 1800 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1259 | 80.3 | 1 | 16 | 0 | 16 | 16 | 8 at 5 m/s, 2 at 8 m/s, 4 at 12 m/s |
| Drone2 | 1759 | 78.3 | 1 | 13 | 0 | 23 | 10 | 1 at 5 m/s, 8 at 8 m/s, 2 at 12 m/s |
| Car1 | 2446 | — (car) | 0 | 15 | 0 | 0 | 10 | 11 at 8 m/s |

## Teamwork

Of 5 choices of a place, 1 (20 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 32 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 28 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 6. Drones in the air are routed 10 m apart.

## What was said (36 messages)

| At s | From | To | Text |
|---|---|---|---|
| 260062 | Car1 | team | Car1 is going to P01 |
| 260081 | Drone1 | team | Drone1 is going to P02 |
| 260091 | Drone2 | team | Drone2 is going to P05 |
| 260097 | Car1 | team | Car1 is going to P02 to start pursuit of T1 |
| 260105 | Drone1 | team | Drone1 is going to pursue T1 |
| 260124 | Drone1 | team | Drone1 is following T1 |
| 260143 | Drone2 | team | Drone2 is going to T1 ahead 100 m |
| 260155 | Drone1 | team | Drone1 continues following T1 |
| 260169 | Car1 | team | Car1 is going to follow T1 behind |
| 260186 | Drone1 | team | Drone1 continues following T1 |
| 260188 | Drone2 | team | Drone2 is going to T1 now |
| 260219 | Car1 | team | Car1 is following T1 ahead |
| 260231 | Drone1 | team | Drone1 is following T1 on the left side |
| 260247 | Drone2 | team | Drone2 is following T1 on the right side |
| 260262 | Drone1 | team | Drone1 continues following T1 on the left side |
| 260287 | Drone1 | team | Drone1 is following T1 on the left side |
| 260289 | Car1 | team | Car1 is following T1 behind |
| 260308 | Drone2 | team | Drone2 continues following T1 on the right side |
| 260311 | Drone1 | team | Drone1 is following T1 on the left side |
| 260338 | Car1 | team | Car1 is following T1 from behind |
| 260352 | Drone2 | team | Drone2 is following T1 on the left side at 30 m |
| 260358 | Drone1 | team | Drone1 is going to pursue T1 |
| 260398 | Drone1 | team | Drone1 is following T1 on the right side |
| 260410 | Car1 | team | Car1 is closing in on T1 from behind |
| 260415 | Drone2 | team | Drone2 continues following T1 on the left side |
| 260429 | Drone1 | team | Drone1 is going to T1 now to close in |
| 260458 | Drone1 | team | Drone1 is holding for 10 seconds to avoid collision with Drone2 |
| 260476 | Drone2 | team | Drone2 will follow T1 on the right side |
| 260482 | Car1 | team | Car1 is closing in on T1 from behind |
| 260484 | Drone1 | team | Drone1 is following T1 on the right side |
| 260498 | Car1 | command | Car1 is returning home now |
| 260503 | Drone2 | team | Drone2 is returning home |
| 260504 | Drone1 | team | Drone1 is returning home and landing now |
| 260562 | Drone1 | command | Drone1 has returned home and landed, mission finished. |
| 260566 | Drone2 | command | Drone2 has finished the mission. |
| 260824 | Car1 | command | Car1 is returning home and will land now. |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (4)

- 260498 s, Car1: Car1 is returning home now
- 260562 s, Drone1: Drone1 has returned home and landed, mission finished.
- 260566 s, Drone2: Drone2 has finished the mission.
- 260824 s, Car1: Car1 is returning home and will land now.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 335 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 11 times; the answer used on arriving 7 times, set aside 4 (the follow of T1 did not run its time: 2; something else happened: 1; it did not arrive at P01: 1).

The model was asked 60 times: 625.3 s in all, median 12.01 s, longest 15.21 s; 362792 tokens, the largest single choice 20160. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

908 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P05, P07, P10, P13; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1 ended after 506 s of a 1800 s patrol; Drone2 ended after 519 s of a 1800 s patrol.
