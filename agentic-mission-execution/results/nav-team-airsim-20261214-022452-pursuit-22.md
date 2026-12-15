# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-14T02:22:45, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 4 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 77.16 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Car1 at http://127.0.0.1:11741.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `team_command`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 1 | 1285 |
| P02 | 1 | 0 | 1 | 0 | 1542 |
| P05 | 2 | 2 | 0 | 0 | 1509 |
| P07 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 0 | 0 | 0 | 0 | 1800 |
| P10 | 1 | 1 | 0 | 0 | 1427 |
| P12 | 1 | 0 | 0 | 1 | 1010 |
| P13 | 0 | 0 | 0 | 0 | 1800 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1781 | 78.4 | 1 | 16 | 0 | 23 | 16 | 1 at 5 m/s, 13 at 8 m/s, 1 at 12 m/s |
| Drone2 | 1841 | 77.2 | 1 | 17 | 0 | 36 | 17 | 1 at 5 m/s, 14 at 8 m/s |
| Car1 | 2786 | — (car) | 0 | 14 | 0 | 0 | 9 | 10 at 8 m/s |

## Teamwork

Of 4 choices of a place, 0 (0 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 38 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 28 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 27. Drones in the air are routed 10 m apart.

## What was said (42 messages)

| At s | From | To | Text |
|---|---|---|---|
| 251326 | Car1 | team | Car1 is going to P01 |
| 251344 | Drone2 | team | Drone2 flying to P05 at 28m to avoid Drone1 |
| 251345 | Drone1 | team | Drone1 is going to P02 |
| 251362 | Car1 | team | Car1 going to P12 to start pursuit of T1 |
| 251370 | Drone1 | team | Drone1 is going to pursue T1 |
| 251370 | Drone2 | team | Drone2 flying to T1 at 8 m/s to pursue the brown Volkswagen T2 |
| 251396 | Drone1 | team | Drone1 is going to pursue T1 at 12 m/s |
| 251398 | Drone2 | team | Drone2 following T1 at 8 m/s, 30 m to its right |
| 251424 | Drone1 | team | Drone1 is following T1 at 8 m/s, 20 m behind |
| 251431 | Drone2 | team | Drone2 continuing to follow T1 at 8 m/s, 30 m to its right |
| 251460 | Drone2 | team | Drone2 following T1 at 8 m/s, 10 m behind |
| 251470 | Drone1 | team | Drone1 is continuing to pursue T1 at 8 m/s, 20 m behind |
| 251483 | Car1 | team | Car1 is following T1 ahead at 8 m/s |
| 251495 | Drone2 | team | Drone2 following T1 at 8 m/s, 10 m to its left |
| 251496 | Drone1 | team | Drone1 is following T1 at 8 m/s, 10 m to its right |
| 251528 | Drone1 | team | Drone1 is following T1 at 8 m/s, 10 m to its left |
| 251542 | Drone2 | team | Drone2 following T1 at 8 m/s, 10 m to its left |
| 251555 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 251561 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, 10 m to its left |
| 251566 | Drone2 | team | Drone2 following T1 at 8 m/s, 10 m to its right |
| 251603 | Car1 | team | Car1 following T1 behind at 8 m/s |
| 251611 | Drone1 | team | Drone1 is following T1 at 8 m/s, 10 m behind |
| 251612 | Drone2 | team | Drone2 following T1 at 8 m/s, 10 m behind |
| 251627 | Drone1 | team | Drone1 is following T1 at 8 m/s, 10 m behind |
| 251644 | Drone2 | team | Drone2 will follow T1 ahead at 8 m/s, 10 m ahead |
| 251652 | Drone1 | team | Drone1 is following T1 at 8 m/s, 10 m to its right |
| 251676 | Car1 | team | Car1 will follow T1 behind at 8 m/s |
| 251676 | Drone2 | team | Drone2 will follow T1 behind at 8 m/s, 10 m behind |
| 251685 | Drone1 | team | Drone1 will follow T1 at 8 m/s, 10 m behind |
| 251709 | Drone2 | team | Drone2 will follow T1 ahead at 8 m/s, 10 m ahead |
| 251710 | Drone1 | team | Drone1 will follow T1 at 8 m/s, 10 m to its right |
| 251740 | Drone1 | team | Drone1 will follow T1 at 8 m/s, 10 m behind |
| 251743 | Drone2 | team | Drone2 will follow T1 behind at 8 m/s, 10 m behind, at 38 m altitude |
| 251748 | Car1 | team | Car1 will follow T1 behind at 8 m/s |
| 251762 | Car1 | command | Car1 is returning home now |
| 251766 | Drone1 | team | Drone1 is returning home and landing now |
| 251769 | Drone2 | team | Drone2 returning home and landing now |
| 251823 | Drone2 | team | Drone2 returning home and landing now |
| 251831 | Drone1 | command | Drone1 has returned home and landed as ordered. |
| 251851 | Drone2 | team | Drone2 is charging before landing |
| 252110 | Car1 | command | Car1 is returning home and landing now |
| 252196 | Drone2 | command | Drone2 has returned home and landed as per Command's order. |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (4)

- 251762 s, Car1: Car1 is returning home now
- 251831 s, Drone1: Drone1 has returned home and landed as ordered.
- 252110 s, Car1: Car1 is returning home and landing now
- 252196 s, Drone2: Drone2 has returned home and landed as per Command's order.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 407 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 13 times; the answer used on arriving 9 times, set aside 4 (the follow of T1 did not run its time: 3; news came before it arrived: 1).

The model was asked 62 times: 729.2 s in all, median 12.97 s, longest 43.23 s; 392324 tokens, the largest single choice 18832. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

908 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P07, P09, P13; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1 ended after 510 s of a 1800 s patrol; Drone2 ended after 885 s of a 1800 s patrol.
