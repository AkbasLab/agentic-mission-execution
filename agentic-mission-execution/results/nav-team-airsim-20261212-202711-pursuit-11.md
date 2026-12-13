# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-12T20:26:29, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 900 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 5 visits, the longest wait 900.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 77.85 %.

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
| P07 | 2 | 2 | 0 | 0 | 1635 |
| P09 | 0 | 0 | 0 | 0 | 1800 |
| P10 | 2 | 0 | 1 | 1 | 1673 |
| P12 | 2 | 0 | 2 | 0 | 1633 |
| P13 | 0 | 0 | 0 | 0 | 1800 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1448 | 77.8 | 1 | 18 | 0 | 25 | 17 | 1 at 5 m/s, 11 at 8 m/s, 1 at 12 m/s |
| Drone2 | 1596 | 79.1 | 2 | 19 | 0 | 15 | 16 | 1 at 5 m/s, 12 at 8 m/s, 1 at 12 m/s |
| Car1 | 1852 | — (car) | 0 | 15 | 0 | 0 | 9 | 9 at 8 m/s |

## Teamwork

Of 4 choices of a place, 0 (0 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 41 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 26 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 32. Drones in the air are routed 10 m apart.

## What was said (42 messages)

| At s | From | To | Text |
|---|---|---|---|
| 143466 | Car1 | team | Car1 is going to P01 |
| 143477 | Drone2 | team | Drone2 is going to P05 at 5 m/s |
| 143486 | Drone1 | team | Drone1 is going to P02 |
| 143502 | Car1 | team | Car1 is going to P10 at 8 m/s to start pursuit of T1 |
| 143508 | Drone2 | team | Drone2 is going to T1 at 8 m/s |
| 143514 | Drone1 | team | Drone1 is going to pursue T1 |
| 143557 | Drone2 | team | Drone2 is going to T1 at 8 m/s |
| 143571 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 143575 | Drone1 | team | Drone1 is holding for 10 seconds due to blocked route to T1 |
| 143631 | Car1 | team | Car1 is following T1 behind at 8 m/s |
| 143634 | Drone2 | team | Drone2 is following T1 on the right at 8 m/s |
| 143644 | Drone1 | team | Drone1 is following T1 on the left side |
| 143659 | Drone1 | team | Drone1 is following T1 on the left side |
| 143666 | Drone2 | team | Drone2 will follow T1 on the left side |
| 143691 | Drone1 | team | Drone1 will continue following T1 on the left side |
| 143697 | Drone2 | team | Drone2 continues following T1 on the left side |
| 143703 | Car1 | team | Car1 will follow T1 behind at 8 m/s |
| 143722 | Drone1 | team | Drone1 continues following T1 on the left side |
| 143730 | Drone2 | team | Drone2 will continue following T1 on the right side |
| 143744 | Car1 | team | Car1 is following T1 from behind |
| 143750 | Drone2 | team | Drone2 will follow T1 on the right side |
| 143759 | Drone1 | team | Drone1 is following T1 from behind |
| 143780 | Drone2 | team | Drone2 will follow T1 on the left side |
| 143791 | Drone1 | team | Drone1 continues following T1 from behind |
| 143813 | Drone2 | team | Drone2 will follow T1 on the right side |
| 143818 | Car1 | team | Car1 will follow T1 from ahead |
| 143844 | Drone2 | team | Drone2 will follow T1 on the left side |
| 143850 | Drone1 | team | Drone1 will follow T1 from behind |
| 143877 | Drone2 | team | Drone2 will follow T1 on the right side |
| 143882 | Drone1 | team | Drone1 will follow T1 from the right side |
| 143892 | Car1 | team | Car1 will follow T1 ahead |
| 143902 | Car1 | command | Car1 is returning home |
| 143908 | Drone2 | team | Drone2 is returning home and landing now |
| 143920 | Drone1 | team | Drone1 is holding for 30 seconds to avoid collision with Drone2 |
| 143963 | Drone1 | team | Drone1 is returning home and landing now. |
| 144006 | Drone1 | team | Drone1 is returning home and landing now. |
| 144031 | Drone1 | team | Drone1 is charging before landing. |
| 144316 | Drone2 | team | Drone2 is taking off to return home and land now |
| 144341 | Drone2 | team | Drone2 is landing now |
| 144343 | Drone1 | team | Drone1 is taking off to return home and land now. |
| 144354 | Drone2 | team | Drone2 is charging before landing. |
| 144381 | Drone1 | team | Drone1 is landing now. |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (1)

- 143902 s, Car1: Car1 is returning home

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 486 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 14 times; the answer used on arriving 11 times, set aside 3 (news came before it arrived: 1; the answer cannot be used on arriving: 1; it did not arrive at P12: 1).

The model was asked 69 times: 864.7 s in all, median 12.54 s, longest 48.04 s; 430755 tokens, the largest single choice 19666. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

934 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P01, P02, P05, P09, P13; Car1's agent did not end the mission itself; Car1 ended after 926 s of a 1800 s patrol; Drone1's agent did not end the mission itself; Drone1 ended after 920 s of a 1800 s patrol; Drone2's agent did not end the mission itself; Drone2 ended after 903 s of a 1800 s patrol.
