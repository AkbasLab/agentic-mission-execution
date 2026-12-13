# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-12T21:00:27, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 2 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 68.12 %.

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
| P05 | 2 | 0 | 2 | 0 | 1558 |
| P07 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 1 | 0 | 0 | 1 | 1337 |
| P10 | 1 | 0 | 0 | 1 | 1713 |
| P12 | 0 | 0 | 0 | 0 | 1800 |
| P13 | 0 | 0 | 0 | 0 | 1800 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1202 | 68.1 | 0 | 28 | 0 | 15 | 11 | 1 at 5 m/s, 10 at 8 m/s |
| Drone2 | 1962 | 77.2 | 2 | 18 | 0 | 29 | 17 | 1 at 5 m/s, 12 at 8 m/s, 1 at 12 m/s |
| Car1 | 2318 | — (car) | 0 | 13 | 0 | 0 | 9 | 9 at 8 m/s |

## Teamwork

Of 4 choices of a place, 0 (0 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 36 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 26 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 8. Drones in the air are routed 10 m apart.

## What was said (37 messages)

| At s | From | To | Text |
|---|---|---|---|
| 145473 | Car1 | team | Car1 is going to P01 |
| 145484 | Drone2 | team | Drone2 is going to P05 at 5 m/s |
| 145490 | Drone1 | team | Drone1 is going to P02 |
| 145507 | Car1 | team | Car1 going to P10 at 8 m/s to start pursuit of T1 |
| 145514 | Drone2 | team | Drone2 is going to T1 at 8 m/s |
| 145519 | Drone1 | team | Drone1 is going to pursue T1 |
| 145544 | Drone2 | team | Drone2 is going to T1 at 8 m/s |
| 145556 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 145574 | Drone1 | team | Drone1 is going to pursue T1 at 8 m/s, 28 m altitude |
| 145585 | Drone2 | team | Drone2 is following T1 ahead at 8 m/s |
| 145614 | Drone1 | team | Drone1 is following T1 behind at 8 m/s |
| 145617 | Drone2 | team | Drone2 continues following T1 ahead at 8 m/s |
| 145628 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 145633 | Drone2 | team | Drone2 is following T1 on the right at 8 m/s |
| 145642 | Drone1 | team | Drone1 is following T1 on the right at 8 m/s |
| 145653 | Car1 | team | Car1 is following T1 ahead at 8 m/s |
| 145687 | Drone1 | team | Drone1 is following T1 on the left at 8 m/s |
| 145719 | Drone1 | team | Drone1 will follow T1 on the right at 8 m/s |
| 145721 | Drone2 | team | Drone2 is following T1 on the right at 8 m/s |
| 145730 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 145761 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 145767 | Drone2 | team | Drone2 is going to T1 at 8 m/s |
| 145775 | Drone1 | team | Drone1 is going to follow T1 on the left at 8 m/s |
| 145792 | Drone2 | team | Drone2 is following T1 on the right at 8 m/s |
| 145807 | Drone1 | team | Drone1 will follow T1 on the right at 8 m/s |
| 145824 | Drone2 | team | Drone2 will follow T1 behind at 8 m/s |
| 145848 | Car1 | team | Car1 is following T1 from behind at 8 m/s |
| 145856 | Drone2 | team | Drone2 continues following T1 behind at 8 m/s |
| 145861 | Drone1 | team | Drone1 will follow T1 on the left at 8 m/s |
| 145889 | Drone2 | team | Drone2 will continue following T1 behind at 8 m/s |
| 145891 | Drone1 | team | Drone1 will follow T1 on the right at 8 m/s |
| 145909 | Car1 | command | Car1 is returning home now |
| 145914 | Drone2 | team | Drone2 is returning home and landing now |
| 145984 | Drone2 | team | Drone2 is taking off to return home and land now |
| 146007 | Drone2 | team | Drone2 is landing now |
| 146018 | Drone2 | team | Drone2 is charging before landing |
| 146374 | Drone2 | team | Drone2 is charging before landing |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (1)

- 145909 s, Car1: Car1 is returning home now

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 695 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 13 times; the answer used on arriving 7 times, set aside 6 (the answer cannot be used on arriving: 3; the follow of T1 did not run its time: 2; it did not arrive at P05: 1).

The model was asked 90 times: 1106.9 s in all, median 11.88 s, longest 52.73 s; 647605 tokens, the largest single choice 19263. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

928 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P01, P02, P07, P12, P13; Car1 touched vehicle.mitsubishi.fusorosa; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1 still in the air at the end; Drone1's agent did not end the mission itself; Drone1 ended after 908 s of a 1800 s patrol; Drone2's agent did not end the mission itself; Drone2 ended after 916 s of a 1800 s patrol.
