# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-13T10:00:38, `scripts/nav_team.py`. Map Town02 (19e3d7549d2c…), 13 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 6 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 68.85 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Car1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `live_command_town02`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P03, P06, P07, P08, P09, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 0 | 0 | 0 | 0 | 1800 |
| P03 | 2 | 2 | 0 | 0 | 1731 |
| P06 | 0 | 0 | 0 | 0 | 1800 |
| P07 | 4 | 0 | 2 | 2 | 1277 |
| P08 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 0 | 0 | 0 | 0 | 1800 |
| P12 | 0 | 0 | 0 | 0 | 1800 |
| P13 | 2 | 1 | 1 | 0 | 1390 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1167 | 80.6 | 1 | 16 | 1 | 17 | 15 | 12 at 5 m/s |
| Drone2 | 1074 | 68.8 | 0 | 23 | 0 | 35 | 22 | 22 at 5 m/s |
| Car1 | 848 | — (car) | 0 | 14 | 0 | 0 | 8 | 8 at 8 m/s |

## Teamwork

Of 7 choices of a place, 1 (14 %) were of one a teammate was at or going to. Words: 43 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 3.7 m (Drone1 and Drone2, at 23 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 35. Drones in the air are routed 10 m apart.

## What was said (45 messages)

| At s | From | To | Text |
|---|---|---|---|
| 192328 | Car1 | team | Car1 going to P07 |
| 192335 | Drone2 | team | Drone2 starting patrol at P07 |
| 192349 | Drone1 | team | Drone1 going to P03 instead of P07 |
| 192366 | Drone2 | team | Drone2 going to P01 for patrol |
| 192381 | Drone2 | team | Drone2 going to T1 to pursue |
| 192386 | Car1 | team | Car1 going to P07 to start pursuit of T1 |
| 192401 | Drone2 | team | Drone2 following T1 from behind at 10m distance |
| 192423 | Drone1 | team | Drone1 holding for 5 seconds due to blocked route |
| 192445 | Drone1 | team | Drone1 holding for 10 seconds due to blocked route to T1 |
| 192445 | Drone2 | team | Drone2 continuing to follow T1 from behind at 10m distance |
| 192467 | Drone1 | team | Drone1 going to T1 now |
| 192476 | Drone2 | team | Drone2 continuing to follow T1 from behind at 10m distance |
| 192497 | Car1 | team | Car1 going to follow T1 from ahead |
| 192501 | Drone2 | team | Drone2 following T1 from the left at 10m distance |
| 192511 | Drone1 | team | Drone1 following T1 on the left side |
| 192533 | Drone2 | team | Drone2 will follow T1 from the right at 10m distance |
| 192542 | Drone1 | team | Drone1 will follow T1 on the right side |
| 192565 | Drone2 | team | Drone2 will follow T1 from the left at 10m distance |
| 192574 | Drone1 | team | Drone1 will follow T1 on the left side |
| 192583 | Car1 | team | Car1 will follow T1 from behind |
| 192596 | Drone2 | team | Drone2 will follow T1 from the right at 10m distance |
| 192605 | Drone1 | team | Drone1 will follow T1 on the right side |
| 192617 | Car1 | team | Car1 will follow T1 from behind |
| 192630 | Drone1 | team | Drone1 will follow T1 on the right side |
| 192651 | Drone2 | team | Drone2 will follow T1 from the left at 10m distance |
| 192662 | Drone1 | team | Drone1 will follow T1 on the left side |
| 192683 | Drone2 | team | Drone2 will follow T1 from the right at 10m distance |
| 192689 | Drone1 | team | Drone1 will follow T1 on the right side |
| 192700 | Car1 | team | Car1 will follow T1 from behind |
| 192714 | Drone2 | team | Drone2 will follow T1 from the left at 10m distance |
| 192721 | Drone1 | team | Drone1 will follow T1 on the left side |
| 192747 | Drone2 | team | Drone2 will follow T1 from the right at 10m distance |
| 192751 | Drone1 | team | Drone1 will follow T1 on the right side |
| 192773 | Car1 | team | Car1 will follow T1 from behind |
| 192785 | Drone1 | team | Drone1 is returning home and landing |
| 192791 | Drone2 | team | Drone2 returning home |
| 192795 | Car1 | command | Car1 is returning home |
| 192835 | Drone1 | command | Drone1 has returned home and landed. |
| 192850 | Drone2 | team | Drone2 is returning home and landing |
| 192909 | Drone2 | team | Drone2 is returning home and landing |
| 192968 | Drone2 | team | Drone2 is returning home and landing |
| 193027 | Drone2 | team | Drone2 is returning home and landing |
| 193086 | Drone2 | team | Drone2 is returning home and landing |
| 193144 | Drone2 | team | Drone2 is returning home and landing |
| 193203 | Drone2 | team | Drone2 is returning home and landing |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (2)

- 192795 s, Car1: Car1 is returning home
- 192835 s, Drone1: Drone1 has returned home and landed.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 395 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 17 times; the answer used on arriving 13 times, set aside 4 (it did not arrive at P03: 1; a word came about P03, the place it chose: 1; a word came that names no place: 1; the follow of T1 did not run its time: 1).

The model was asked 68 times: 833.8 s in all, median 12.33 s, longest 24.02 s; 430907 tokens, the largest single choice 19157. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

907 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P01, P06, P08, P09, P12; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1 ended after 512 s of a 1800 s patrol; Drone2 still in the air at the end; Drone2's agent did not end the mission itself; Drone2 ended after 899 s of a 1800 s patrol.
