"""Navigation on the simulator's own static map: buildings, trees, poles, lights and bridges known before take-off.

    static_map   the map file exported once from CARLA: every static object as a box with a label and a height
    grid         that file as a grid of obstacle heights, grown by a clearance
    planner      shortest routes on the grid at one height: A* and Dijkstra, one implementation
    planner3d    the same at any height: over what is low, round what is tall, on a slant where that is quicker
    frame        between the map's frame and AirSim's
    carla_export what `scripts/export_map.py` writes, from CARLA's objects (no simulator needed to test it)
    top_view     what `scripts/top_view.py` shows (with top_view.html)

A package of its own beside `agentic_uav/`. From freeze version 7 (2026-11-11) the flying code reads the map through
`agentic_uav/control/static_nav.py`, so the modules it imports -- this file, static_map, grid, planner, planner3d,
frame -- and `maps/` are in the freeze's scope (configs/frozen.toml): a change to any of them needs a new dated
version. carla_export and the top view are not: they read the simulator and draw, and decide no flight.

Written from scratch (the clean-room rule): no third-party planner code.
"""
