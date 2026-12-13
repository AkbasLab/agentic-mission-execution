# Navigation team — mock, 3 drones, policy `rule`

Run 2026-12-13T01:05:00, `scripts/nav_team.py`. Map Town05 (85240921b75c…), 64 named places at 60 m spacing. Routes quoted at 8 m/s.
**Stopped at 600 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 36 visits, the longest wait 600.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 66.05 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` False, `book_flown_only` False, `show_blocked` False, `blocked_at` now, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False.


**Mission `live_patrol_town05`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P09, P10, P33, P37, P53, P54 and P64: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 4 | 3 | 1 | 0 | 13899 |
| P09 | 0 | 0 | 0 | 0 | 14400 |
| P10 | 5 | 3 | 2 | 0 | 13868 |
| P33 | 5 | 4 | 1 | 0 | 13839 |
| P37 | 3 | 1 | 2 | 0 | 13894 |
| P53 | 8 | 6 | 2 | 0 | 13810 |
| P54 | 6 | 0 | 6 | 0 | 13931 |
| P64 | 5 | 1 | 4 | 0 | 13961 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 3974 | 66.4 | 0 | 13 | 0 | 1 | 0 | 13 at 8 m/s |
| Drone2 | 4047 | 66.0 | 0 | 15 | 0 | 4 | 0 | 15 at 8 m/s |
| Car1 | 765 | — (car) | 0 | 1 | 0 | 0 | 0 | 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 34. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing: the rule navigator says nothing.

606 s of the mock's clock.

**Mission: NOT MET** — visited by nobody: P09; Car1 touched static.wall; Car1 on the ground 245 m from its pad; Car1's agent did not end the mission itself; Car1 ended after 600 s of a 14400 s patrol; Drone1 still in the air at the end; Drone1's agent did not end the mission itself; Drone1 ended after 600 s of a 14400 s patrol; Drone2 still in the air at the end; Drone2's agent did not end the mission itself; Drone2 ended after 600 s of a 14400 s patrol.
