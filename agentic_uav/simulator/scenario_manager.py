"""The scene: resetting it, and making sure exactly the right drones are in it.

Moved verbatim from `baseline/open_loop_agent.py` in Phase 2 step 3. Only
calls to the AirSim client were changed, to calls on the adapter;
`tests/test_golden.py` proves the simulator sees the same calls as before.
"""

from __future__ import annotations

import time
from typing import Any, Callable

from ..core.models import Position
from .adapter import SceneAdapter

SPACING = 4.0            # metres between drones at spawn, on X (the navigation team gives its own pads, along y)


def reset_world(scene: SceneAdapter, settle: float = 2.0) -> None:
    """Return every vehicle to its start pose.

    Without this, each run begins wherever the previous one ended -- M01 flies
    25 m forward and lands there, so the next mission arms from a different
    place, at a different ground height, over different terrain. Observed in
    practice: `ground z` moved from 29.25 to 27.27 between runs.

    For a one-off flight that hardly matters. For 1.3, where three repeats of a
    mission are meant to be the same mission, it is the difference between
    repeats and a drift.
    """
    scene.reset()
    time.sleep(settle)                 # physics needs a moment to settle
    scene.confirm_connection()


class ForeignVehicleError(RuntimeError):
    """The scene holds drones this flight does not use. See ensure_vehicles."""


def foreign_vehicles(present: list[str], names: list[str]) -> list[str]:
    """Vehicles in the scene that are not part of this flight, sorted.

    Pure, so the rule can be tested without a simulator.
    """
    wanted = set(names)
    return sorted(v for v in present if v not in wanted)


def ensure_vehicles(adapter: Any, names: list[str],
                    settle: Callable[[float], None] | None = None,
                    pads: dict[str, tuple[float, float]] | None = None) -> dict[str, Any]:
    """Make sure every named drone exists in the RUNNING simulator -- and no other.

    Drones declared in settings.json are created at process start, so changing
    that file means restarting. `simAddVehicle` adds one to a simulator that is
    already running: ask for four drones against a one-drone simulator and the
    other three appear. Going UP in drone count therefore needs no restart.

    Going DOWN does. Consequences of spawning this way:

    * **No cameras.** A runtime drone gets no camera configuration. This agent
      never reads an image -- it is blind by design -- so it costs nothing. A
      later phase that wants vision must declare those vehicles in
      settings.json instead.
    * **They outlive the mission.** A runtime drone stays in the scene until
      the simulator restarts. `client.reset()` does not remove it; it puts it
      back at its spawn pose, and AirSim 1.8.1's Python API has no call that
      removes a vehicle. The same holds for drones declared in settings.json.

    That second point is why this REFUSES when the scene holds a drone the
    flight does not use. Drones sit along +X at SPACING metres, which is the
    direction every forward mission flies, so a leftover Drone2 is parked 4 m
    in front of Drone1. Measured 2026-10-19, flying M01-M09 after M10 without a
    restart: 17 of 27 runs hit the leftover drones, flights stretched to
    61-201 s, and aircraft were left pinned or hanging up to 11 m above ground.
    Nothing warned, and the contacts were recorded as ordinary obstacles. The
    only fix is a simulator restart, so the error says so.

    Spawned along X at SPACING metres, matching the layout settings.json uses,
    because nothing in this stack avoids collisions.

    `settle` waits for the simulator (Phase 3): by default real time, as the
    baseline always has; the mock passes its simulated clock's `sleep`.
    """
    wait = time.sleep if settle is None else settle
    # `adapter` is both a SceneAdapter (spawn, place) and a VehicleAdapter
    # (read back where each drone landed). AirSimAdapter is both.
    existing = adapter.list_vehicles()
    extra = foreign_vehicles(existing, names)
    if extra:
        raise ForeignVehicleError(
            f"the scene holds {', '.join(extra)}, which this flight does not use "
            f"(it flies {', '.join(names)}). Leftover drones sit on the +X "
            f"flight path and are hit as obstacles, and nothing can remove them "
            f"short of a simulator restart. Restart the simulator, and fly "
            f"missions in increasing drone count.")
    added: list[str] = []

    # Two ways (v23, 2026-11-29). A flight that gives its own `pads` -- the
    # navigation team, live -- gets one zero for every drone: AirSim makes the
    # pose a drone is added at THAT DRONE'S OWN ZERO, so drones 2-4, added at
    # x = 4, 8, 12, read every position 4, 8, 12 m short, and placing them at
    # x = 4, 8, 12 put them at 8, 16, 24 (live, Town10HD: Drone4 flew into a
    # building its own position put 13 m away). The earlier flights, which give
    # no pads, keep the calls they always made (the goldens hold them): their
    # drones 2-4 still each have their own zero -- a known limit of those
    # phases' live runs, recorded in the weekly report (item 47).
    #
    # The 2026-10 reading below the adds -- "simAddVehicle IGNORES the pose:
    # asked for x=12, got x=0" -- was wrong: the drone did stand at x=12, and
    # read 0 because that pose became its own zero (measured from the home
    # points and by ray tests in the running sim, 2026-11-29).
    shared = pads is not None

    def off_pad(name: str) -> bool:
        p = adapter.get_state(name).position
        return abs(p.x - pads[name][0]) > 1.0 or abs(p.y - pads[name][1]) > 1.0

    def put_on_pad(name: str) -> None:
        """Place `name` on its pad and see it there, three tries at most."""
        for _ in range(3):
            adapter.place_vehicle(name, Position(pads[name][0], pads[name][1], 0.0), ignore_collision=True)
            wait(1.5)                        # let it fall to the ground
            if not off_pad(name):
                return

    for index, name in enumerate(names):
        if name in existing:
            continue
        at = Position(0.0, 0.0, 0.0) if shared else Position(index * SPACING, 0.0, 0.0)
        if not adapter.add_vehicle(name, "SimpleFlight", at):
            raise RuntimeError(f"simulator refused to add {name}")
        added.append(name)
        if shared:
            # One at a time at the zero (v23, 10:30): three drones added there
            # together stood inside one another, one could not be placed out,
            # and Drone1 was then put on top of it. Each now leaves the zero
            # for its pad before the next is added.
            wait(1.5)                        # let it register
            if name not in adapter.list_vehicles():
                raise RuntimeError(f"added {name} but it is absent")
            put_on_pad(name)
            if off_pad(name):
                p = adapter.get_state(name).position
                raise RuntimeError(f"{name} was added at the zero and could not be placed on its pad "
                                   f"{pads[name]} (it is at ({p.x:.2f}, {p.y:.2f})): relaunch the simulator")

    if added and not shared:
        wait(1.5)                            # let them register and settle
        now = adapter.list_vehicles()
        missing = [n for n in names if n not in now]
        if missing:
            raise RuntimeError(f"added {added} but {missing} are still absent")
        print(f"spawned at runtime: {', '.join(added)}")

    # Place them explicitly. Every drone is positioned, not only the new ones,
    # because a drone that exists may have been left wherever a previous flight
    # ended.
    if not shared:
        placed = []
        for index, name in enumerate(names):
            adapter.place_vehicle(name, Position(index * SPACING, 0.0, 0.0),
                                  ignore_collision=True)
            placed.append(name)
        wait(1.5)                                # let them fall to the ground

        # Verify, because a silent failure here puts drones on top of each other.
        layout = {}
        for index, name in enumerate(names):
            position = adapter.get_state(name).position
            layout[name] = (round(position.x, 2), round(position.y, 2))
            if abs(position.x - index * SPACING) > 1.0:
                raise RuntimeError(
                    f"{name} should be at x={index * SPACING} but is at "
                    f"x={position.x:.2f}; refusing to fly drones that may be stacked"
                )
    else:
        if added:
            print(f"spawned at runtime: {', '.join(added)}")

        # Last first: added at the zero, every drone stands there at once (and
        # again after each reset), and the zero is the first drone's pad. Placed
        # first, Drone1 was put inside Drone4 and the two stuck together in the
        # air (live, 2026-11-29 09:13). The rest leave the zero before the first
        # drone is put on it; one still off its pad is placed again, twice at most.
        todo = list(reversed(names))
        for _ in range(3):
            for name in todo:
                adapter.place_vehicle(name, Position(pads[name][0], pads[name][1], 0.0),
                                      ignore_collision=True)
            wait(1.5)                            # let them fall to the ground
            todo = [n for n in reversed(names) if off_pad(n)]
            if not todo:
                break

        layout = {}
        for name in names:
            position = adapter.get_state(name).position
            layout[name] = (round(position.x, 2), round(position.y, 2))
            x, y = pads[name]
            if abs(position.x - x) > 1.0 or abs(position.y - y) > 1.0:
                raise RuntimeError(
                    f"{name} should be at ({x:g}, {y:g}) but is at "
                    f"({position.x:.2f}, {position.y:.2f}); refusing to fly drones that may be stacked"
                )

        # One zero for all: a drone whose own zero is elsewhere reports every
        # position off by that much, and nothing downstream could tell. Asked of
        # an adapter that can say where a drone's zero is (AirSim: its home point).
        offset = getattr(adapter, "home_offset_m", None)
        if offset is not None and len(names) > 1:
            apart = {n: offset(n, names[0]) for n in names[1:]}
            wrong = {n: d for n, d in apart.items() if max(abs(v) for v in d) > 0.5}
            if wrong:
                raise RuntimeError(
                    "these drones measure positions from a different zero than "
                    f"{names[0]}: " + "; ".join(f"{n} {tuple(round(v, 2) for v in d)} m" for n, d in wrong.items())
                    + ". They were added to the scene elsewhere (before v23): relaunch the simulator.")

    if len(names) > 1:
        print("spawn layout: " + "  ".join(f"{n}{xy}" for n, xy in layout.items()))

    return {"present": existing, "added": added, "layout": layout}
