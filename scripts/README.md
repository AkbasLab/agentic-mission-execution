# scripts -- what you run

[Homepage](../README.md)

Each script takes `--help`. The team runs of record are flown with `nav_team.py`, one model server per drone, by the
job script [`docs/vega/nav_team_split.pbs`](../docs/vega/nav_team_split.pbs).

| File | What it is |
|---|---|
| [`export_map.py`](export_map.py) | Read the running simulator's town once and write it as a static map file. |
| [`frame_check.py`](frame_check.py) | Measure where AirSim's zero is on the exported map, by reading the same objects through CARLA and through AirSim. |
| [`nav_agent.py`](nav_agent.py) | One agent navigating the town in a closed loop: it is given a mission in words, and flies it. |
| [`nav_flight.py`](nav_flight.py) | Fly one drone across the town and back on planned routes that keep clear of everything on the static map. |
| [`nav_team.py`](nav_team.py) | A team of agents navigating the town on one mission, each choosing for its own drone. |
| [`plan_route.py`](plan_route.py) | Plan one route on an exported static map: at any height (the default), or level at one height with A* against Dijkstra. |
| [`replay_asks.py`](replay_asks.py) | Ask the model again what a past team flight asked it, and compare with what it answered then. |
| [`replay_variants.py`](replay_variants.py) | Ask the model again what one drone asked in a past team flight, the way it was asked or a variant of it, and measure how long each answer takes and whether it chooses the same. |
| [`speed_test.py`](speed_test.py) | Measure what the drone really does: its speed, its climb and descent, and how far it runs past a waypoint. |
| [`top_view.py`](top_view.py) | The town from above, in a browser: the exported map as a grid, and drones, cars and traffic signals as they are now. |
