# Navigation team — mock, 3 drones, policy `rule`

Run 2026-12-13T00:50:13, `scripts/nav_team.py`. Map Town02 (19e3d7549d2c…), 13 named places at 60 m spacing. Routes quoted at 8 m/s.
**Stopped at 600 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 77 visits, the longest wait 174.8 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 65.53 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` False, `book_flown_only` False, `show_blocked` False, `blocked_at` now, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False.


**Mission `team_patrol_4h_town02`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P03, P06, P07, P08, P09, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P01 | 10 | 5 | 4 | 1 | 13855 |
| P03 | 8 | 5 | 2 | 1 | 13879 |
| P06 | 9 | 8 | 1 | 0 | 13805 |
| P07 | 10 | 3 | 7 | 0 | 13867 |
| P08 | 12 | 5 | 7 | 0 | 13872 |
| P09 | 7 | 3 | 4 | 0 | 13811 |
| P12 | 11 | 3 | 8 | 0 | 13824 |
| P13 | 12 | 7 | 5 | 0 | 13823 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 4209 | 65.5 | 0 | 36 | 0 | 3 | 0 | 36 at 8 m/s |
| Drone2 | 4136 | 65.7 | 0 | 28 | 0 | 2 | 0 | 28 at 8 m/s |
| Car1 | 612 | — (car) | 0 | 47 | 0 | 0 | 0 | 2 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 93. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing: the rule navigator says nothing.

606 s of the mock's clock.

**Mission: NOT MET** — Car1 on the ground 130 m from its pad; Car1's agent did not end the mission itself; Car1 ended after 600 s of a 14400 s patrol; Drone1 touched Cube47; Drone1 still in the air at the end; Drone1's agent did not end the mission itself; Drone1 ended after 595 s of a 14400 s patrol; Drone2 touched Cube47; Drone2 still in the air at the end; Drone2's agent did not end the mission itself; Drone2 ended after 598 s of a 14400 s patrol.
