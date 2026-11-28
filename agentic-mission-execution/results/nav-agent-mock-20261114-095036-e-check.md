# Navigation agent — mock, policy `llm`

Run 2026-11-14T09:50:21, `scripts/nav_agent.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing.

**Mission `patrol4`:** Visit these four places, in whatever order takes the least time: P01, P05, P12 and P13. Then come home and land.

| Place | x | y | Arrival height m |
|---|---|---|---|
| P01 | 58 | -180 | 18 |
| P05 | 122 | -59 | 5 |
| P12 | 276 | -70 | 18 |
| P13 | 277 | -228 | 18 |

## The choices

| At s | Who | Its plan | Tool | Parameters | The rule would | Asked for s | Problems |
|---|---|---|---|---|---|---|---|
| 6.0 | llm | — | go_to | {"speed_mps": 5.0, "target": "P05"} | the same | 0 |  |
| 35.0 | llm | — | go_to | {"speed_mps": 5.0, "target": "P01"} | the same | 0 |  |
| 65.0 | llm | — | go_to | {"speed_mps": 5.0, "target": "P12"} | the same | 0 |  |
| 115.0 | llm | — | go_to | {"speed_mps": 5.0, "target": "P13"} | the same | 0 |  |
| 147.0 | llm | — | return_home | {"speed_mps": 5.0} | the same | 0 |  |
| 225.5 | llm | — | finish_mission | {"report": "visited P05, P01, P12, P13; every place named; landed at home"} | the same | 0 |  |

## What flew

| # | Skill | How it ended |
|---|---|---|
| 0 | TAKE_OFF | success |
| 1 | FOLLOW_WAYPOINTS | success |
| 2 | FOLLOW_WAYPOINTS | success |
| 3 | FOLLOW_WAYPOINTS | success |
| 4 | FOLLOW_WAYPOINTS | success |
| 5 | FOLLOW_WAYPOINTS | success |
| 6 | LAND | success |

Decisions: 6 llm, 20 procedural. Guardian: 26 decisions approved as proposed, 0 interventions.
Reached, judged from the path: P05, P01, P12, P13. 1088 m flown in 226 s of the mock's clock.

**Mission: MET** — every place reached (P05, P01, P12, P13), nothing touched but the ground, landed at home.
