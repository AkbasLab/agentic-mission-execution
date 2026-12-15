# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-14T03:46:41, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 1 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 68.16 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Car1 at http://127.0.0.1:11741.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `team_command`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 1 | 1649 |
| P02 | 0 | 0 | 0 | 0 | 1800 |
| P05 | 1 | 0 | 1 | 0 | 1722 |
| P07 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 1 | 0 | 0 | 1 | 1314 |
| P10 | 0 | 0 | 0 | 0 | 1800 |
| P12 | 1 | 0 | 0 | 1 | 1208 |
| P13 | 0 | 0 | 0 | 0 | 1800 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1194 | 68.5 | 0 | 17 | 185 | 197 | 15 | 1 at 5 m/s, 1 at 8 m/s, 13 at 12 m/s |
| Drone2 | 1255 | 68.2 | 0 | 12 | 211 | 237 | 10 | 1 at 5 m/s, 8 at 8 m/s, 1 at 12 m/s |
| Car1 | 2913 | — (car) | 0 | 14 | 0 | 0 | 11 | 11 at 8 m/s |

## Teamwork

Of 5 choices of a place, 0 (0 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 34 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 0.4 m (Drone1 and Drone2, at 460 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 368. Drones in the air are routed 10 m apart.

## What was said (36 messages)

| At s | From | To | Text |
|---|---|---|---|
| 256339 | Car1 | team | Car1 is going to P01 |
| 256359 | Drone1 | team | Drone1 is going to P02 |
| 256369 | Drone2 | team | Drone2 is going to P05 |
| 256374 | Car1 | team | Car1 is going to P01 to start the pursuit |
| 256383 | Drone1 | team | Drone1 is going to pursue T1 |
| 256403 | Drone1 | team | Drone1 is following T1 |
| 256425 | Drone2 | team | Drone2 is going to T1 |
| 256433 | Drone1 | team | Drone1 continues following T1 |
| 256466 | Drone2 | team | Drone2 is going to T1 |
| 256470 | Drone1 | team | Drone1 continues following T1 |
| 256485 | Car1 | team | Car1 is going to follow T1 behind |
| 256489 | Drone1 | team | Drone1 continues following T1 |
| 256495 | Car1 | team | Car1 is following T1 ahead |
| 256504 | Drone2 | team | Drone2 is holding for 5 seconds to retry following T1 |
| 256509 | Drone1 | team | Drone1 is following T1 on the right side |
| 256523 | Drone2 | team | Drone2 is following T1 on the left |
| 256533 | Drone1 | team | Drone1 is following T1 on the left side |
| 256556 | Drone1 | team | Drone1 is following T1 on the right side |
| 256566 | Car1 | team | Car1 is following T1 behind |
| 256584 | Drone2 | team | Drone2 continues following T1 on the left |
| 256603 | Drone1 | team | Drone1 is following T1 on the right side |
| 256616 | Car1 | team | Car1 is following T1 from behind |
| 256621 | Drone1 | team | Drone1 is following T1 on the right side |
| 256623 | Drone2 | team | Drone2 is following T1 on the right |
| 256650 | Drone1 | team | Drone1 is going to T1 at a lower speed |
| 256685 | Drone2 | team | Drone2 is following T1 on the left |
| 256687 | Car1 | team | Car1 is closing in on T1 from behind |
| 256688 | Drone1 | team | Drone1 is following T1 on the left side |
| 256712 | Drone1 | team | Drone1 is following T1 from behind |
| 256746 | Drone2 | team | Drone2 will follow T1 on the right side |
| 256759 | Drone1 | team | Drone1 is following T1 from behind |
| 256760 | Car1 | team | Car1 is following T1 from behind |
| 256775 | Car1 | command | Car1 is returning home |
| 256781 | Drone2 | team | Drone2 is returning home |
| 256927 | Car1 | team | Car1 is returning home. |
| 256927 | Car1 | command | Car1 is returning home and will land. |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (2)

- 256775 s, Car1: Car1 is returning home
- 256927 s, Car1: Car1 is returning home and will land.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 377 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 7 times; the answer used on arriving 5 times, set aside 2 (the follow of T1 did not run its time: 1; a word came that names no place: 1).

The model was asked 56 times: 600.9 s in all, median 12.36 s, longest 19.95 s; 350759 tokens, the largest single choice 20195. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

920 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P02, P07, P10, P13; Car1's agent did not end the mission itself; Car1 ended after 900 s of a 1800 s patrol; Drone1 touched Drone2; Drone1 still in the air at the end; Drone1's agent did not end the mission itself; Drone1 ended after 899 s of a 1800 s patrol; Drone2 touched Drone1; Drone2 still in the air at the end; Drone2's agent did not end the mission itself; Drone2 ended after 900 s of a 1800 s patrol; Drone1 and Drone2 came within 0.4 m of each other in the air, at 460 s.
