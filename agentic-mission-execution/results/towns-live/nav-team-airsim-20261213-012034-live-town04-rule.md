# Navigation team — mock, 3 drones, policy `rule`

Run 2026-12-13T01:20:17, `scripts/nav_team.py`. Map Town04 (cf0809d53d85…), 109 named places at 60 m spacing. Routes quoted at 8 m/s.
**Stopped at 600 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 16 visits, the longest wait 600.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 68.6 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` False, `book_flown_only` False, `show_blocked` False, `blocked_at` now, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False.


**Mission `live_patrol_town04`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P12, P14, P27, P39, P68, P81, P97 and P98: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P12 | 2 | 0 | 2 | 0 | 14158 |
| P14 | 2 | 2 | 0 | 0 | 14133 |
| P27 | 0 | 0 | 0 | 0 | 14400 |
| P39 | 1 | 1 | 0 | 0 | 14244 |
| P68 | 2 | 0 | 2 | 0 | 14333 |
| P81 | 3 | 1 | 2 | 0 | 14057 |
| P97 | 4 | 2 | 2 | 0 | 14020 |
| P98 | 2 | 0 | 2 | 0 | 13956 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1655 | 75.5 | 0 | 7 | 0 | 2 | 0 | 7 at 8 m/s |
| Drone2 | 3391 | 68.6 | 0 | 18 | 0 | 2 | 0 | 8 at 8 m/s |
| Car1 | 700 | — (car) | 0 | 1 | 0 | 0 | 0 | 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 22 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 23. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing: the rule navigator says nothing.

607 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P27; Car1 touched static.road, static.roadline, static.wall, vehicle.mercedes.coupe_2020, vehicle.mini.cooper_s_2021; Car1 on the ground 180 m from its pad; Car1's agent did not end the mission itself; Car1 ended after 600 s of a 14400 s patrol; Drone1 still in the air at the end; Drone1's agent did not end the mission itself; Drone1 ended after 595 s of a 14400 s patrol; Drone2 still in the air at the end; Drone2's agent did not end the mission itself; Drone2 ended after 594 s of a 14400 s patrol.
