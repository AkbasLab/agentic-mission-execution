# tests

[Homepage](../README.md)

Run all: `cd tests && python -m unittest` (about 15 minutes; the mock only, no simulator or model needed).
`test_guardian.py` holds the guardian's helpers the others build on.

| File | What it is |
|---|---|
| [`test_car_team.py`](test_car_team.py) | A car on the roads in the drone team (agentic_nav/roads.py, agentic_nav/car.py, nav_team_flight `cars`), 2026-11-23. |
| [`test_flight_metrics.py`](test_flight_metrics.py) | Tests for measuring a flight from where the drone was: speed, climb, overshoot; and for the speed test's plan. |
| [`test_guardian.py`](test_guardian.py) | Tests for Phase 11's runtime safety guardian: its manifest, each check, the four outcomes, the fallbacks. |
| [`test_guardian_hold.py`](test_guardian_hold.py) | A hold in the air, counted in the guardian's battery check (freeze v13). |
| [`test_mission_feed.py`](test_mission_feed.py) | The top view's mission panel (agentic_nav/mission_feed.py), 2026-11-25: a team flight's live record read into the mission clock, the drones and cars, each one's latest choice and battery, and the message board. |
| [`test_nav_agent.py`](test_nav_agent.py) | Tests for the navigating agent: the places, the tools, the rule navigator, the LLM policy, the closed loop. |
| [`test_nav_finish.py`](test_nav_finish.py) | A patrol is over only when its time is up, and the model sees the mission as Command's orders have it. |
| [`test_nav_priority.py`](test_nav_priority.py) | Command's priority as a fact: an order's `revisit_s`, shown to every drone, and part of the verdict. |
| [`test_nav_team.py`](test_nav_team.py) | A team of navigating agents on one mission (agentic_nav/team.py, nav_team_flight.py, scripts/nav_team.py). |
| [`test_nav_thinking.py`](test_nav_thinking.py) | The model's time, paid: thinking time, asks answered side by side, and asking ahead (2026-11-22). |
| [`test_planner3d.py`](test_planner3d.py) | Tests for routes at any height: over what is low, round what is tall, on a slant where that is quicker. |
| [`test_replay_asks.py`](test_replay_asks.py) | The replay of recorded asks (scripts/replay_asks.py) rebuilds exactly what was asked, or skips it. |
| [`test_static_map_nav.py`](test_static_map_nav.py) | Tests for navigation on the static map: the map file, the height grid, and the A*/Dijkstra planner. |
| [`test_static_nav.py`](test_static_nav.py) | Tests for the static map in the flying code: the manifest, the guardian's check, the mock's town, a flight. |
| [`test_top_view.py`](test_top_view.py) | Tests for the top view: what it is sent, and the small server that sends it. |
| [`test_traffic_battery.py`](test_traffic_battery.py) | Waits kept in hand by the guardian's battery checks: one for a teammate (freeze v15); two, and one choice's thinking time (freeze v16). |
| [`test_traffic_fallback.py`](test_traffic_fallback.py) | The guardian's own routes, checked against where the teammates are going (freeze v14). |
