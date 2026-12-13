# Navigation team — mock, 3 drones, policy `rule`

Run 2026-12-13T00:35:19, `scripts/nav_team.py`. Map Town01 (fa83879f6dc6…), 33 named places at 60 m spacing. Routes quoted at 8 m/s.
**Stopped at 600 s on purpose** (`--stop-at-s`): the MET line below is for the full patrol and does not apply. On the stretch flown: 6 visits, the longest wait 600.0 s; 0 answers -- 0 corrected (None %), 0 fallbacks (None %); lowest battery 75.99 %.

Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` False, `book_flown_only` False, `show_blocked` False, `blocked_at` now, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 1, `sectors` False.


**Mission `team_patrol_4h_town01`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P03, P05, P06, P13, P24, P27, P29 and P33: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Car1 | Longest without a visit s |
|---|---|---|---|---|---|
| P03 | 3 | 2 | 0 | 1 | 13971 |
| P05 | 3 | 1 | 0 | 2 | 13815 |
| P06 | 1 | 0 | 0 | 1 | 13939 |
| P13 | 1 | 0 | 0 | 1 | 14257 |
| P24 | 1 | 1 | 0 | 0 | 14298 |
| P27 | 1 | 0 | 0 | 1 | 14193 |
| P29 | 1 | 1 | 0 | 0 | 14162 |
| P33 | 1 | 1 | 0 | 0 | 14277 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1594 | 76.0 | 0 | 14 | 1 | 7 | 0 | 14 at 8 m/s |
| Drone2 | 10 | 99.9 | 1 | 984 | 0 | 986 | 0 | — |
| Car1 | 2138 | — (car) | 0 | 4 | 0 | 0 | 0 | 4 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 9 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 6. Drones in the air are routed 10 m apart.

## What was said (0 messages)

Nothing: the rule navigator says nothing.

606 s of the mock's clock.

**Mission: NOT MET** — Car1 touched static.pole; Car1 on the ground 202 m from its pad; Car1's agent did not end the mission itself; Car1 ended after 600 s of a 14400 s patrol; Drone1 touched ArtificialLight_CityLamp61, Bl_House_AmerSuburb011_N8, Japanese_Maple_04_LOD13; Drone1 still in the air at the end; Drone1's agent did not end the mission itself; Drone1 ended after 598 s of a 14400 s patrol; Drone2's agent did not end the mission itself; Drone2 ended after 600 s of a 14400 s patrol.
