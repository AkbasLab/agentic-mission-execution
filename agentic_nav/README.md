# agentic_nav -- the navigating agents

[Homepage](../README.md) · [The story](../agentic-mission-execution/README.md#the-story-chapter-by-chapter)

Everything an agent needs to navigate the town and work in a team: the map and routing, the agent's tools and
procedure, the model's asks, the team radio, and the runners that fly one agent or a team on the mock. The safety
guardian and the simulator live in [`agentic_uav/`](../agentic_uav/).

**Start with:** [`nav_core.py`](nav_core.py) (what an agent can do), [`nav_policy.py`](nav_policy.py) (the model
as navigator), [`team.py`](team.py) (the team), [`nav_team_flight.py`](nav_team_flight.py) (a team flown on the mock).

| File | What it is |
|---|---|
| [`battery.py`](battery.py) | A battery that charges on the pad: the reading a patrol's agent, and its guardian, are given. |
| [`car.py`](car.py) | A ground vehicle in the team: a car on the town's roads, with its own navigator (2026-11-23). |
| [`car_live.py`](car_live.py) | The team car driving a real CARLA vehicle: the one-way lane network, the drive loop, and what held it back (v27, 2026-11-29). |
| [`carla_export.py`](carla_export.py) | What the map file holds, made from CARLA's own objects. No `import carla` here, so it is tested without one. |
| [`flight_metrics.py`](flight_metrics.py) | What a drone actually did on a leg, from where it was at each moment: its speed, its climb, how far it overshot. |
| [`frame.py`](frame.py) | Between the map file's frame (CARLA's: metres, z up) and AirSim's NED, in which the drones are flown. |
| [`lookups.py`](lookups.py) | Two read-only look-ups a drone's model may make before it answers, served over MCP: points within sight of something, and the route to anything (NAV-04 arm C, 2026-12-07). |
| [`mcp_lite.py`](mcp_lite.py) | The small part of the Model Context Protocol the look-ups need (2025-11-25: initialize, tools/list, tools/call, ping), written from the specification. |
| [`grid.py`](grid.py) | The static map as a grid: for each square of ground, how high the tallest thing on it reaches. |
| [`mission_feed.py`](mission_feed.py) | A running mission, as the top view shows it: its clock, its vehicles, and every word between them (2026-11-25). |
| [`nav_agent_flight.py`](nav_agent_flight.py) | One navigating agent flown on the mock town: the closed loop, end to end, and what it is judged on. |
| [`nav_ask.py`](nav_ask.py) | The real model behind the navigation policy: the study's pinned model on an Ollama server. |
| [`nav_llm.py`](nav_llm.py) | The map track's model manifests: a temperature above 0 only with a declared exception to the phases' rule (v28, 2026-12-07). |
| [`nav_core.py`](nav_core.py) | What a navigating agent can do, whoever chooses: the tools, the procedure, and the book it keeps. |
| [`nav_mission.py`](nav_mission.py) | A navigation mission for one agent, and the scenario its guardian and sensors need. |
| [`nav_policy.py`](nav_policy.py) | An LLM as one drone's navigator, in a closed loop: it chooses, the town answers, it chooses again. |
| [`nav_rule.py`](nav_rule.py) | The rule navigator: nearest place first, then home. The baseline, and what flies when the model cannot. |
| [`nav_team_flight.py`](nav_team_flight.py) | A team of navigating agents flown on the mock town, and what the team is judged on. |
| [`places.py`](places.py) | Named places in the town: where an agent may be told, or may choose, to go. |
| [`planner.py`](planner.py) | Shortest routes over the grid: A* and Dijkstra, the same search with and without a guess of what is left. |
| [`planner3d.py`](planner3d.py) | Routes at any height: over what is low, round what is tall, on a slant where a slant is quicker. |
| [`roads.py`](roads.py) | The town's roads as a network a ground vehicle can be routed on (2026-11-23). |
| [`search.py`](search.py) | A team search: a truck hidden at one of the spots, found and confirmed together, in five ways of knowing about each other (2026-12-04 to 12-07). |
| [`static_map.py`](static_map.py) | The static map: every fixed object of a CARLA town as a box, read from one file. |
| [`team.py`](team.py) | Several navigating agents on one mission: what they tell each other, and how they are kept apart. |
| [`top_view.py`](top_view.py) | What the top view shows: the town as a grid seen from above, and who is where on it, each with a name. |

**`missions/`**: the missions, each the words given to the drones plus their facts (places, battery, patrol time,
Command's orders): `patrol4`, `patrol_30min`, `patrol_4h` (one drone), `team_patrol_30min`,
`team_patrol_30min_orders`, `team_patrol_4h` (a team), `team_patrol_4h_town01..05` (the same in every other town),
`mixed_patrol_30min` (drones and a car), `team_search` (the team search in Town10HD), `team_search_town01..05` (in
the other towns) and `team_search_town01|03|04_near` (the finder told to wait near the truck, NAV-04 arm A).
