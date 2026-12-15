# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-14T04:08:59, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 4 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 76.96 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Car1 at http://127.0.0.1:11741.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `team_command`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 2 | 0 | 0 | 2 | 1335 |
| P02 | 0 | 0 | 0 | 0 | 1800 |
| P05 | 2 | 0 | 2 | 0 | 1714 |
| P07 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 0 | 0 | 0 | 0 | 1800 |
| P10 | 0 | 0 | 0 | 0 | 1800 |
| P12 | 1 | 0 | 0 | 1 | 1494 |
| P13 | 3 | 0 | 2 | 1 | 1455 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1868 | 77.0 | 1 | 15 | 0 | 21 | 15 | 1 at 5 m/s, 12 at 8 m/s |
| Drone2 | 1824 | 77.8 | 1 | 14 | 0 | 22 | 12 | 1 at 5 m/s, 10 at 8 m/s, 2 at 12 m/s |
| Car1 | 2165 | — (car) | 0 | 14 | 0 | 0 | 8 | 8 at 8 m/s |

## Teamwork

Of 4 choices of a place, 0 (0 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 33 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 28 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 15. Drones in the air are routed 10 m apart.

## What was said (35 messages)

| At s | From | To | Text |
|---|---|---|---|
| 257675 | Car1 | team | Car1 is going to P01 |
| 257688 | Drone2 | team | Drone2 is going to P05 at 5 m/s |
| 257694 | Drone1 | team | Drone1 is going to P02 |
| 257711 | Car1 | team | Car1 is going to P12 at 8 m/s to start pursuit of T1 |
| 257718 | Drone2 | team | Drone2 is going to pursue T1 at 8 m/s |
| 257719 | Drone1 | team | Drone1 is going to pursue T1 |
| 257754 | Drone1 | team | Drone1 is going to pursue T1 at 8 m/s |
| 257771 | Drone2 | team | Drone2 is going to T1 ahead 100 m at 8 m/s |
| 257791 | Drone1 | team | Drone1 is following T1 ahead |
| 257824 | Drone2 | team | Drone2 is following T1 behind at 8 m/s |
| 257832 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 257836 | Drone1 | team | Drone1 is following T1 behind at 8 m/s |
| 257858 | Drone1 | team | Drone1 is following T1 ahead at 30 m |
| 257891 | Drone2 | team | Drone2 is following T1 on the right at 8 m/s |
| 257904 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 257905 | Drone1 | team | Drone1 is following T1 on the left at 8 m/s |
| 257923 | Drone2 | team | Drone2 is following T1 on the left at 8 m/s |
| 257937 | Drone1 | team | Drone1 is continuing to follow T1 on the left at 8 m/s |
| 257952 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 257957 | Drone1 | team | Drone1 is following T1 on the right at 8 m/s |
| 257969 | Drone2 | team | Drone2 is following T1 on the right at 8 m/s |
| 257982 | Drone1 | team | Drone1 is following T1 on the right at 8 m/s |
| 258023 | Drone2 | team | Drone2 is following T1 behind at 8 m/s |
| 258024 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 258032 | Drone1 | team | Drone1 is following T1 on the right at 8 m/s |
| 258057 | Drone2 | team | Drone2 will continue following T1 behind at 8 m/s |
| 258078 | Drone1 | team | Drone1 is continuing to follow T1 from behind at 8 m/s |
| 258092 | Drone2 | team | Drone2 will continue following T1 behind at 8 m/s |
| 258097 | Car1 | team | Car1 is following T1 ahead at 8 m/s |
| 258111 | Car1 | team | Car1 is returning home |
| 258118 | Drone2 | team | Drone2 is returning home and landing now. |
| 258127 | Drone1 | team | Drone1 is holding for 10 seconds to let Drone2 clear the route to home |
| 258151 | Drone1 | team | Drone1 is returning home and landing now. |
| 258188 | Drone2 | command | Drone2 has returned home and landed. |
| 258212 | Drone1 | command | Drone1 has returned home and landed as ordered. |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (2)

- 258188 s, Drone2: Drone2 has returned home and landed.
- 258212 s, Drone1: Drone1 has returned home and landed as ordered.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 401 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 13 times; the answer used on arriving 4 times, set aside 9 (the answer cannot be used on arriving: 4; the follow of T1 did not run its time: 3; it did not arrive at P05: 1; a word came that names no place: 1).

The model was asked 67 times: 716.2 s in all, median 12.45 s, longest 21.47 s; 432740 tokens, the largest single choice 20483. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

908 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P02, P07, P09, P10; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1 ended after 542 s of a 1800 s patrol; Drone2 ended after 527 s of a 1800 s patrol.
