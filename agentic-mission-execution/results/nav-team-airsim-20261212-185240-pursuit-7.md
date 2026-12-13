# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-12T18:52:33, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 2 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 77.62 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Car1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `team_command`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 2 | 2 | 0 | 0 | 1362 |
| P02 | 0 | 0 | 0 | 0 | 1800 |
| P05 | 0 | 0 | 0 | 0 | 1800 |
| P07 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 0 | 0 | 0 | 0 | 1800 |
| P10 | 1 | 0 | 0 | 1 | 1710 |
| P12 | 0 | 0 | 0 | 0 | 1800 |
| P13 | 0 | 0 | 0 | 0 | 1800 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1732 | 77.6 | 2 | 17 | 2 | 12 | 15 | 1 at 5 m/s, 11 at 8 m/s |
| Drone2 | 1702 | 78.7 | 2 | 19 | 0 | 25 | 17 | 1 at 5 m/s, 11 at 8 m/s, 3 at 12 m/s |
| Car1 | 1835 | — (car) | 0 | 15 | 0 | 0 | 9 | 9 at 8 m/s |

## Teamwork

Of 4 choices of a place, 0 (0 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 40 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 18 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 7. Drones in the air are routed 10 m apart.

## What was said (41 messages)

| At s | From | To | Text |
|---|---|---|---|
| 137796 | Car1 | team | Car1 is going to P01 |
| 137809 | Drone2 | team | Drone2 is going to P05 at 5 m/s |
| 137816 | Drone1 | team | Drone1 is going to P02 |
| 137831 | Car1 | team | Car1 is going to P10 at 8 m/s to start the pursuit |
| 137839 | Drone2 | team | Drone2 is going to T1 at 12 m/s |
| 137843 | Drone1 | team | Drone1 is going to pursue T1 |
| 137859 | Drone2 | team | Drone2 is going to T1 at 8 m/s, altitude 28 m |
| 137882 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 137886 | Drone2 | team | Drone2 is going to T1 at 12 m/s |
| 137899 | Drone1 | team | Drone1 is going to pursue T1 |
| 137911 | Drone2 | team | Drone2 is following T1 behind at 8 m/s |
| 137941 | Drone1 | team | Drone1 is following T1 ahead at 8 m/s |
| 137954 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 137958 | Drone2 | team | Drone2 is following T1 on the right at 8 m/s |
| 137968 | Drone1 | team | Drone1 is following T1 on the left at 8 m/s |
| 137990 | Drone2 | team | Drone2 will continue following T1 on the right at 8 m/s |
| 138010 | Drone1 | team | Drone1 is following T1 on the left at 8 m/s |
| 138023 | Drone2 | team | Drone2 will continue following T1 on the right at 8 m/s |
| 138027 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 138056 | Drone1 | team | Drone1 is following T1 on the left at 8 m/s |
| 138069 | Drone2 | team | Drone2 will follow T1 on the left at 8 m/s |
| 138073 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 138086 | Drone2 | team | Drone2 will follow T1 on the left at 8 m/s |
| 138094 | Drone1 | team | Drone1 is following T1 on the right at 8 m/s |
| 138125 | Drone1 | team | Drone1 will continue following T1 on the right at 8 m/s |
| 138135 | Drone2 | team | Drone2 is going to T1 at 12 m/s, altitude 28 m |
| 138148 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 138158 | Drone2 | team | Drone2 will follow T1 on the left at 8 m/s |
| 138162 | Drone1 | team | Drone1 will follow T1 from behind at 8 m/s |
| 138190 | Drone2 | team | Drone2 will follow T1 on the right at 8 m/s |
| 138199 | Drone1 | team | Drone1 continues following T1 from behind at 8 m/s |
| 138223 | Car1 | team | Car1 will follow T1 from behind at 8 m/s |
| 138237 | Drone2 | team | Drone2 is returning home and landing now. |
| 138247 | Car1 | command | Car1 is returning home now |
| 138252 | Drone2 | team | Drone2 is returning home and landing now. |
| 138266 | Drone1 | team | Drone1 is holding for 10 seconds to avoid collision with Drone2 |
| 138290 | Drone2 | team | Drone2 is taking off to return home and land now. |
| 138290 | Drone1 | team | Drone1 is returning home and landing now. |
| 138327 | Drone2 | team | Drone2 is charging before landing. |
| 138333 | Drone1 | team | Drone1 is taking off to return home and land now. |
| 138368 | Drone1 | team | Drone1 is charging before landing. |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (1)

- 138247 s, Car1: Car1 is returning home now

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 507 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 13 times; the answer used on arriving 6 times, set aside 7 (the answer cannot be used on arriving: 3; the follow of T1 did not run its time: 2; something else happened: 1; news came before it arrived: 1).

The model was asked 72 times: 861.2 s in all, median 12.44 s, longest 43.73 s; 454302 tokens, the largest single choice 20439. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

910 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P02, P05, P07, P09, P12, P13; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1's agent did not end the mission itself; Drone1 ended after 899 s of a 1800 s patrol; Drone2's agent did not end the mission itself; Drone2 ended after 900 s of a 1800 s patrol.
