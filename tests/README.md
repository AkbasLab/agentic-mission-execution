# tests

[Homepage](../README.md)

Run all: `cd tests && python -m unittest` (about 25 minutes; the mock only, no simulator or model needed).
`test_guardian.py` holds the guardian's helpers the others build on.

| File | What it is |
|---|---|
| [`test_car_team.py`](test_car_team.py) | A car on the roads in the drone team (agentic_nav/roads.py, agentic_nav/car.py, nav_team_flight `cars`), 2026-11-23. |
| [`test_car_live.py`](test_car_live.py) | The live car's driving on a simple car model without CARLA: it follows a road route, slows for bends, stops at the end, and brakes for traffic and red lights (v27). |
| [`test_flight_metrics.py`](test_flight_metrics.py) | Tests for measuring a flight from where the drone was: speed, climb, overshoot; and for the speed test's plan. |
| [`test_guardian.py`](test_guardian.py) | Tests for Phase 11's runtime safety guardian: its manifest, each check, the four outcomes, the fallbacks. |
| [`test_guardian_hold.py`](test_guardian_hold.py) | A hold in the air, counted in the guardian's battery check (freeze v13). |
| [`test_live_frames.py`](test_live_frames.py) | What the first live four-drone flights found: take-off at the map's climb rate, and every drone added at the zero, one at a time, then placed on its pad (v23, v24). |
| [`test_mcp_lite.py`](test_mcp_lite.py) | The Model Context Protocol as the look-ups speak it: the handshake, tools, failures, ids, stdio, another process over a pipe, an Ollama round. |
| [`test_mission_feed.py`](test_mission_feed.py) | The top view's mission panel (agentic_nav/mission_feed.py), 2026-11-25: a team flight's live record read into the mission clock, the drones and cars, each one's latest choice and battery, and the message board. |
| [`test_nav04_analysis.py`](test_nav04_analysis.py) | The confirmation study's analysis: the exact tests against values worked by hand, the pairing, the plan's cells only, the report on the run index. |
| [`test_nav_agent.py`](test_nav_agent.py) | Tests for the navigating agent: the places, the tools, the rule navigator, the LLM policy, the closed loop. |
| [`test_nav_finish.py`](test_nav_finish.py) | A patrol is over only when its time is up, and the model sees the mission as Command's orders have it. |
| [`test_nav_llm.py`](test_nav_llm.py) | The temperature study's manifests: above 0 only with a declared exception; the frozen loader unchanged (v28). |
| [`test_nav_priority.py`](test_nav_priority.py) | Command's priority as a fact: an order's `revisit_s`, shown to every drone, and part of the verdict. |
| [`test_nav_team.py`](test_nav_team.py) | A team of navigating agents on one mission (agentic_nav/team.py, nav_team_flight.py, scripts/nav_team.py), the live runner included: a search flown live, with its truck shown (real time with AUV_SLOW_TESTS=1). |
| [`test_nav_thinking.py`](test_nav_thinking.py) | The model's time, paid: thinking time, asks answered side by side, and asking ahead (2026-11-22). |
| [`test_planner3d.py`](test_planner3d.py) | Tests for routes at any height: over what is low, round what is tall, on a slant where that is quicker. |
| [`test_planner_compiled.py`](test_planner_compiled.py) | The compiled 3D planner (Numba) finds exactly the plain planner's routes; skipped without Numba (v26). |
| [`test_replay_asks.py`](test_replay_asks.py) | The replay of recorded asks (scripts/replay_asks.py) rebuilds exactly what was asked, or skips it. |
| [`test_search.py`](test_search.py) | The team search: the mission, the hiding place, the five modes, the rule team, and NAV-04's three arms (with the defaults, every earlier run's instructions byte for byte). |
| [`test_static_map_nav.py`](test_static_map_nav.py) | Tests for navigation on the static map: the map file, the height grid, and the A*/Dijkstra planner. |
| [`test_static_nav.py`](test_static_nav.py) | Tests for the static map in the flying code: the manifest, the guardian's check, the mock's town, a flight. |
| [`test_towns.py`](test_towns.py) | Patrols in every exported town: each town's manifest, frame and four-hour patrol, and the backdrop rule (v22). |
| [`test_top_view.py`](test_top_view.py) | Tests for the top view: what it is sent, and the small server that sends it. |
| [`test_traffic_battery.py`](test_traffic_battery.py) | Waits kept in hand by the guardian's battery checks: one for a teammate (freeze v15); two, and one choice's thinking time (freeze v16). |
| [`test_traffic_fallback.py`](test_traffic_fallback.py) | The guardian's own routes, checked against where the teammates are going (freeze v14). |
