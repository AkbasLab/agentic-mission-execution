# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-14T19:43:49, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 2 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 76.59 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Car1 at http://127.0.0.1:11741.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `team_command`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 1 | 1642 |
| P02 | 0 | 0 | 0 | 0 | 1800 |
| P05 | 1 | 1 | 0 | 0 | 1573 |
| P07 | 0 | 0 | 0 | 0 | 1800 |
| P09 | 0 | 0 | 0 | 0 | 1800 |
| P10 | 1 | 1 | 0 | 0 | 1411 |
| P12 | 0 | 0 | 0 | 0 | 1800 |
| P13 | 0 | 0 | 0 | 0 | 1800 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1680 | 78.1 | 1 | 17 | 0 | 21 | 14 | 1 at 5 m/s, 12 at 8 m/s |
| Drone2 | 1694 | 76.6 | 1 | 19 | 0 | 22 | 15 | 1 at 5 m/s, 13 at 8 m/s |
| Car1 | 2622 | — (car) | 0 | 10 | 0 | 0 | 9 | 9 at 8 m/s |

## Teamwork

Of 5 choices of a place, 0 (0 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 35 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 28 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 43. Drones in the air are routed 10 m apart.

## What was said (38 messages)

| At s | From | To | Text |
|---|---|---|---|
| 313672 | Car1 | team | Car1 is going to P01 |
| 313688 | Drone1 | team | Drone1 is going to P02 |
| 313698 | Drone2 | team | Drone2 is going to P05 |
| 313708 | Car1 | team | Car1 is going to P01 to start pursuit of T1 |
| 313715 | Drone1 | team | Drone1 is going to pursue T1 |
| 313716 | Drone2 | team | Drone2 is going to T1 |
| 313743 | Drone2 | team | Drone2 is following T1 |
| 313750 | Drone1 | team | Drone1 is following T1 |
| 313772 | Drone1 | team | Drone1 is going to follow T1 from the left |
| 313774 | Drone2 | team | Drone2 continues following T1 |
| 313805 | Drone2 | team | Drone2 continues following T1 |
| 313815 | Drone1 | team | Drone1 is going to follow T1 from the right |
| 313824 | Car1 | team | Car1 is going to follow T1 behind |
| 313835 | Car1 | team | Car1 is following T1 behind |
| 313835 | Drone1 | team | Drone1 is following T1 from the left |
| 313836 | Drone2 | team | Drone2 is following T1 from the left |
| 313859 | Drone2 | team | Drone2 is following T1 from the right |
| 313867 | Drone1 | team | Drone1 will follow T1 from the right |
| 313890 | Drone2 | team | Drone2 is following T1 from the left |
| 313898 | Drone1 | team | Drone1 will follow T1 from the left |
| 313906 | Car1 | team | Car1 will follow T1 from behind |
| 313930 | Drone1 | team | Drone1 will follow T1 from the right |
| 313935 | Drone2 | team | Drone2 is following T1 from the right |
| 313948 | Car1 | team | Car1 is following T1 from behind |
| 313991 | Drone2 | team | Drone2 is going to T1 |
| 314020 | Car1 | team | Car1 is following T1 from behind, going ahead now |
| 314031 | Drone2 | team | Drone2 is following T1 from behind |
| 314040 | Drone1 | team | Drone1 is going to T1 |
| 314062 | Drone2 | team | Drone2 will follow T1 from above |
| 314083 | Drone1 | team | Drone1 will follow T1 from behind |
| 314092 | Car1 | team | Car1 is following T1 from behind |
| 314094 | Drone2 | team | Drone2 will follow T1 from behind |
| 314107 | Car1 | command | Car1 is returning home |
| 314113 | Drone1 | team | Drone1 will follow T1 from the left |
| 314128 | Drone1 | team | Drone1 is going home |
| 314169 | Drone2 | team | Drone2 is going home |
| 314197 | Drone1 | command | Drone1 has returned home and landed. |
| 314235 | Drone2 | command | Drone2 has returned home and landed. |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (3)

- 314107 s, Car1: Car1 is returning home
- 314197 s, Drone1: Drone1 has returned home and landed.
- 314235 s, Drone2: Drone2 has returned home and landed.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 419 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 10 times; the answer used on arriving 8 times, set aside 2 (the follow of T1 did not run its time: 2).

The model was asked 58 times: 648.3 s in all, median 12.61 s, longest 15.06 s; 437399 tokens, the largest single choice 20782. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

579 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P02, P07, P09, P12, P13; Car1 ended after 524 s of a 1800 s patrol; Drone1 ended after 531 s of a 1800 s patrol; Drone2 ended after 578 s of a 1800 s patrol.
