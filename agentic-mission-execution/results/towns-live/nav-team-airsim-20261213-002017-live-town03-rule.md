# Navigation team — mock, 3 drones, policy `rule`

Run 2026-12-13T00:20:12, `scripts/nav_team.py`. Map Town03 (1b55dd1ed1ed…), 48 named places at 60 m spacing. Routes quoted at 8 m/s.
**Stopped at 600 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 47 visits, the longest wait 407.6 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 65.67 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` False, `book_flown_only` False, `show_blocked` False, `blocked_at` now, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False.


**Mission `live_patrol_town03`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P04, P05, P15, P21, P31, P43, P44 and P45: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P04 | 6 | 0 | 5 | 1 | 13842 |
| P05 | 5 | 0 | 5 | 0 | 13923 |
| P15 | 6 | 0 | 6 | 0 | 13811 |
| P21 | 6 | 5 | 0 | 1 | 13902 |
| P31 | 4 | 0 | 3 | 1 | 13880 |
| P43 | 11 | 11 | 0 | 0 | 13799 |
| P44 | 11 | 11 | 0 | 0 | 13823 |
| P45 | 3 | 0 | 2 | 1 | 14016 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 4145 | 65.7 | 0 | 23 | 0 | 0 | 0 | 23 at 8 m/s |
| Drone2 | 4124 | 65.8 | 0 | 17 | 0 | 4 | 0 | 17 at 8 m/s |
| Car1 | 2391 | — (car) | 0 | 5 | 0 | 0 | 0 | 5 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 58. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing: the rule navigator says nothing.

606 s of the mock's clock.

**Mission: NOT MET** — Car1 on the ground 150 m from its pad; Car1's agent did not end the mission itself; Car1 ended after 600 s of a 14400 s patrol; Drone1 still in the air at the end; Drone1's agent did not end the mission itself; Drone1 ended after 597 s of a 14400 s patrol; Drone2 still in the air at the end; Drone2's agent did not end the mission itself; Drone2 ended after 596 s of a 14400 s patrol.
