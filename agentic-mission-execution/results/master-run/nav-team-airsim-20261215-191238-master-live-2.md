# Navigation team — mock, 3 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-15T19:10:59, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 12 m/s.
**Stopped at 1790 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 25 visits, the longest wait 1626.2 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 45.83 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` True, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False, `ahead_news` place.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Car1 at http://127.0.0.1:11741.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone2 at 0.42 s, Car1 at 7.28 s, Drone1 at 9.88 s.


**Mission `team_command`:** You are a team: drones and a car. Patrol the town together until Command gives you other orders. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each drone's battery charges only on its own pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 2 | 1 | 0 | 1 | 1534 |
| P02 | 6 | 5 | 0 | 1 | 702 |
| P05 | 2 | 0 | 2 | 0 | 1334 |
| P07 | 8 | 3 | 2 | 3 | 822 |
| P09 | 3 | 0 | 2 | 1 | 1050 |
| P10 | 3 | 1 | 2 | 0 | 1586 |
| P12 | 5 | 0 | 5 | 0 | 1415 |
| P13 | 2 | 0 | 2 | 0 | 1636 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 4923 | 45.8 | 1 | 33 | 0 | 97 | 33 | 3 at 5 m/s, 27 at 8 m/s |
| Drone2 | 4196 | 48.3 | 1 | 37 | 2 | 74 | 37 | 6 at 5 m/s, 30 at 8 m/s |
| Car1 | 4340 | — (car) | 0 | 20 | 0 | 0 | 20 | 19 at 8 m/s |

## Teamwork

Of 16 choices of a place, 2 (12 %) were of one a teammate was at or going to, 1 at a height it chose. Words: 86 to the team, 0 to one teammate.

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 17 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 82. Drones in the air are routed 10 m apart.

## What was said (90 messages)

| At s | From | To | Text |
|---|---|---|---|
| 398194 | Car1 | team | Car1 going to P01 |
| 398208 | Drone2 | team | Drone2 is going to P05 at 5 m/s |
| 398218 | Drone1 | team | Drone1 holding for 10 seconds due to blocked route to P05 |
| 398243 | Drone1 | team | Drone1 going to P02 at 5 m/s |
| 398243 | Drone2 | team | Drone2 is going to P07 at 5 m/s |
| 398256 | Drone2 | team | Drone2 is going to P10 at 5 m/s |
| 398283 | Drone2 | team | Drone2 is going to P12 at 5 m/s |
| 398298 | Drone2 | team | Drone2 is going to P13 at 5 m/s |
| 398308 | Drone1 | team | Drone1 going to P07 at 5 m/s |
| 398333 | Car1 | team | Car1 is going to P09 at 8 m/s |
| 398355 | Drone2 | team | Drone2 is going to P09 at 5 m/s |
| 398374 | Drone1 | team | Drone1 going to P10 at 5 m/s |
| 398376 | Car1 | team | Car1 going to P01 at 8 m/s to start pursuit of T1 |
| 398384 | Drone2 | team | Drone2 is going to T1 at 8 m/s |
| 398393 | Drone1 | team | Drone1 holding for 10 seconds due to blocked route to T1 |
| 398397 | Car1 | team | Car1 is following T1 at 8 m/s |
| 398399 | Drone2 | team | Drone2 is going to T1 at 8 m/s |
| 398408 | Drone1 | team | Drone1 is following T1 at 8 m/s, behind it, 20 m away |
| 398415 | Drone2 | team | Drone2 is following T1 at 8 m/s |
| 398441 | Drone2 | team | Drone2 is following T1 at 8 m/s, on its right, 20 m away |
| 398441 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, behind it, 20 m away |
| 398470 | Car1 | team | Car1 is following T1 at 8 m/s, behind it |
| 398472 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, behind it, 20 m away |
| 398490 | Drone2 | team | Drone2 will try following T1 at 8 m/s, on its right, 20 m away |
| 398506 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, behind it, 20 m away |
| 398525 | Drone2 | team | Drone2 continues following T1 at 8 m/s, on its right, 20 m away |
| 398537 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, behind it, 20 m away |
| 398543 | Car1 | team | Car1 will follow T1 at 8 m/s, behind it |
| 398558 | Drone2 | team | Drone2 will continue following T1 at 8 m/s, on its right, 20 m away |
| 398569 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, behind it, 20 m away |
| 398592 | Drone2 | team | Drone2 continues following T1 at 8 m/s, on its right, 20 m away |
| 398601 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, behind it, 20 m away |
| 398616 | Car1 | team | Car1 will follow T1 behind at 8 m/s |
| 398631 | Car1 | team | Car1 will follow T1 on its left side, 20 m away, at 8 m/s |
| 398640 | Drone2 | team | Drone2 will try following T1 at 8 m/s, on its left, 20 m away |
| 398647 | Drone1 | team | Drone1 will follow T1 at 8 m/s, on its left, 20 m away |
| 398656 | Drone2 | team | Drone2 will follow T1 on its left at 8 m/s |
| 398682 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, on its left, 20 m away |
| 398691 | Drone2 | team | Drone2 will continue following T1 on its left at 8 m/s |
| 398702 | Car1 | team | Car1 will follow T1 behind at 8 m/s |
| 398733 | Car1 | team | Car1 will follow T1 at 8 m/s, behind it |
| 398734 | Drone1 | team | Drone1 will follow T1 at 8 m/s, on its right, 20 m away |
| 398745 | Drone2 | team | Drone2 will follow T1 over it at 8 m/s |
| 398755 | Drone1 | team | Drone1 will follow T1 at 8 m/s, over it, 20 m away |
| 398777 | Drone2 | team | Drone2 will follow T1 behind at 8 m/s |
| 398786 | Drone1 | team | Drone1 will follow T1 at 8 m/s, on its right, 20 m away |
| 398807 | Car1 | team | Car1 will follow T1 ahead at 8 m/s |
| 398809 | Drone2 | team | Drone2 will follow T1 on its left at 8 m/s |
| 398819 | Drone1 | team | Drone1 will follow T1 at 8 m/s, over it, 20 m away |
| 398843 | Drone2 | team | Drone2 will continue following T1 on its right at 8 m/s |
| 398851 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, behind it, 20 m away |
| 398869 | Drone2 | team | Drone2 will follow T1 on its right at 8 m/s |
| 398881 | Car1 | team | Car1 will follow T1 behind at 8 m/s |
| 398886 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, on its left, 20 m away |
| 398894 | Drone2 | team | Drone2 will follow T1 on its left at 8 m/s |
| 398904 | Car1 | team | Car1 will follow T1 behind at 8 m/s |
| 398913 | Drone2 | team | Drone2 will follow T1 on its left at 8 m/s |
| 398913 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, behind it, 20 m away |
| 398944 | Drone2 | team | Drone2 will continue following T1 on its left at 8 m/s |
| 398946 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, behind it, 20 m away |
| 398978 | Car1 | team | Car1 will follow T1 behind it at 8 m/s |
| 398977 | Drone2 | team | Drone2 will continue following T1 on its right at 8 m/s |
| 398979 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, behind it, 20 m away |
| 399011 | Drone2 | team | Drone2 will continue following T1 on its left at 8 m/s |
| 399011 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, behind it, 20 m away |
| 399045 | Drone2 | team | Drone2 will continue following T1 on its left at 8 m/s |
| 399048 | Car1 | team | Car1 will follow T1 behind at 8 m/s |
| 399046 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, behind it, 20 m away |
| 399081 | Drone1 | team | Drone1 will continue following T1 at 8 m/s, behind it, 20 m away |
| 399081 | Drone2 | team | Drone2 will continue following T1 on its left at 8 m/s |
| 399099 | Car1 | team | Car1 will follow T1 behind at 8 m/s |
| 399107 | Drone1 | team | Drone1 will follow T1 on its right at 8 m/s |
| 399108 | Drone2 | team | Drone2 will follow T1 from above at 8 m/s |
| 399141 | Drone1 | team | Drone1 will continue following T1 on its left at 8 m/s |
| 399142 | Drone2 | team | Drone2 will continue following T1 from behind at 8 m/s |
| 399171 | Car1 | team | Car1 will follow T1 ahead at 8 m/s to surround it. |
| 399175 | Drone1 | team | Drone1 will follow T1 from above at 8 m/s |
| 399177 | Drone2 | team | Drone2 will continue following T1 on its right at 8 m/s |
| 399209 | Drone1 | team | Drone1 will continue following T1 on its left at 8 m/s |
| 399211 | Drone2 | team | Drone2 will continue following T1 on its right at 8 m/s |
| 399242 | Car1 | team | Car1 will follow T1 from behind at 8 m/s |
| 399245 | Drone2 | team | Drone2 will follow T1 ahead at 8 m/s |
| 399271 | Drone1 | team | Drone1 will follow T1 on its right at 8 m/s |
| 399278 | Drone2 | team | Drone2 will continue following T1 on its right at 8 m/s |
| 399295 | Car1 | command | Car1 is returning home now |
| 399302 | Drone1 | team | Drone1 is returning home and landing now |
| 399305 | Drone2 | team | Drone2 is returning home and landing now |
| 399362 | Car1 | command | Car1 has returned home and landed. |
| 399375 | Drone1 | command | Drone1 has finished the mission. |
| 399378 | Drone2 | command | Drone2 has returned home and landed now. |

## Command's orders (1)

- **1 s:** Command is watching the town live. Orders will come while you fly, in words, and may name vehicles in the town for the team to pursue. Until then, patrol.

## Reports to Command (4)

- 399295 s, Car1: Car1 is returning home now
- 399362 s, Car1: Car1 has returned home and landed.
- 399375 s, Drone1: Drone1 has finished the mission.
- 399378 s, Drone2: Drone2 has returned home and landed now.

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 535 s in all, across 3 vehicles.

Asked ahead within 15 s of arriving (`--ahead-s`): 49 times; the answer used on arriving 40 times, set aside 9 (the follow of T1 did not run its time: 5; a word came about P09, the place it chose: 2; the answer cannot be used on arriving: 1; news came before it arrived: 1).

The model was asked 104 times: 1383.8 s in all, median 14.61 s, longest 17.41 s; 789758 tokens, the largest single choice 20714. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

1199 s of the mock's clock.

**Mission: NOT MET** — Car1 touched static.building, static.none, static.pole; Car1 ended after 1176 s of a 1800 s patrol; Drone1 ended after 1186 s of a 1800 s patrol; Drone2 ended after 1198 s of a 1800 s patrol.
