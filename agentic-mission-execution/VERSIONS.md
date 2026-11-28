# Every frozen version, v7 to v21

The flying code (the `agentic_uav/` package and `configs/`) is frozen: any change to it is recorded as a new
numbered version, with a note of what changed and why, in [`../configs/frozen.toml`](../configs/frozen.toml),
which also holds a fingerprint of every frozen file. This page is the readable list. v1 to v6 belong to the
21-phase study that came before; Agentic Mission Execution starts at v7.

Almost every version fixes something a run found. The chapter column links to where the story is told.

| Version | Date | What changed | What prompted it | Commit | Chapter |
|---|---|---|---|---|---|
| **v7** | 2026-11-11 | The town reaches the flying code: the guardian's `static_obstacle` check, and obstacles in the mock | Routing on the map, before the first live flight | `bba3506` | [1](chapters/01-the-map-and-the-first-flights.md) |
| **v8** | 2026-11-11 | No leg of a route too short to fly | The first live flights stopped 1.4 m short of the goal | `2695c42` | [1](chapters/01-the-map-and-the-first-flights.md) |
| **v9** | 2026-11-14 | The static-obstacle check allows for the drone running past a waypoint, more the faster it flies | The live speed test: 1.4 m past at 3 m/s, 5.8 m at 8 | `bfaa7ab` | [1](chapters/01-the-map-and-the-first-flights.md) |
| **v10** | 2026-11-15 | An arrival is judged after the drone settles, with one slow corrective move | The 4-hour live patrol: 9 of 309 legs ended 1-3 m short | `9132073` | [2](chapters/02-the-model-flies-the-mission.md) |
| **v11** | 2026-11-16 | The guardian's own way home follows the map's clear route | A low-battery drone held until empty: the straight way home crossed buildings | `ff4f849` | [3](chapters/03-a-team-given-one-mission.md) |
| **v12** | 2026-11-17 | The guardian counts the landing (10 s) in its battery checks | Team drones landed 0.1 % under the reserve | `ea2551d` | [3](chapters/03-a-team-given-one-mission.md) |
| **v13** | 2026-11-20 | The guardian counts a hold in its battery check | The first 4-hour team patrol: one of four MET, every miss under 1 % | `84ae7b3` | [5](chapters/05-four-hour-team-patrols.md) |
| **v14** | 2026-11-21 | The guardian's own routes are checked against the team's | Two drones 1.74 m apart: the guardian's way home skipped the traffic check | `12274cf` | [5](chapters/05-four-hour-team-patrols.md) |
| **v15** | 2026-11-22 | One wait for a teammate kept in hand in every battery check | Three drones landed 0.02-0.17 % under the reserve after a traffic hold | `e0e2ac0` | [5](chapters/05-four-hour-team-patrols.md) |
| **v16** | 2026-11-23 | Two waits and one choice's thinking time in hand; a drone lands only on its own pad | Two traffic holds on one trip home; the model's thinking time paid | `a0c1614` | [5](chapters/05-four-hour-team-patrols.md) |
| **v17** | 2026-11-25 | Map data only: Town01 to Town05 and their frames added, nothing changed | Exported from CarlaAir for later missions | `c167bbe` | -- |
| **v18** | 2026-11-26 | Four traffic waits kept in hand | Job 84369: a drone held four times (40.5 s) on its way home | `5d44d34` | [6](chapters/06-cutting-the-wasted-asks.md) |
| **v19** | 2026-11-27 | Home over the pad, then straight down its own column | Jobs 84647, 84655: ways home held by a drone hovering over the next pad | `bd7cf30` | [7](chapters/07-layers-bids-and-the-last-fixes.md) |
| **v20** | 2026-11-27 | The battery estimate counts slow legs at their own speed, and the climb and descent home | Job 84724: a 3 m/s leg on 27.7 % landed at 18.8 % | `95c02ba` | [7](chapters/07-layers-bids-and-the-last-fixes.md) |
| **v21** | 2026-11-27 | A 16,384-token context for the team runs (`configs/llm/nav16k.toml`) | Every bidding run: prompts cut ~200 times, 75-97 fallbacks | `0e97fb2` | [7](chapters/07-layers-bids-and-the-last-fixes.md) |

The commits are those of the study's own repository, where this work was done; this repository starts from v21.
How the runs did on each version: the charts in the [account](README.md#progress-run-by-run).
