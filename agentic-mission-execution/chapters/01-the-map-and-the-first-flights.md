# 1. The map and the first flights

*2026-11-11 to 11-14.* The town as a map, routes clear of its buildings, the first live flights in CarlaAir, the speed test, and the check that allows for speed (v7-v9).

[Account](../README.md) · [2. The model flies the mission >](02-the-model-flies-the-mission.md)

---

## What exists

| Piece | Where |
|---|---|
| The town as a file: 79,000 static objects of Town10HD, exported 2026-11-11 | `maps/Town10HD.map.json.gz` (`scripts/export_map.py`) |
| Where AirSim's zero is on it: a plain shift, 80 of 80 objects within 5 cm | `maps/Town10HD.frame.json` (`scripts/frame_check.py`) |
| The map as a grid of obstacle heights; routes at one height (A*, Dijkstra) and at any height | `agentic_nav/` (`scripts/plan_route.py`) |
| The map in the mission's own frame; the one rule for a clear path | `agentic_uav/control/static_nav.py`, `configs/staticmap/town10hd.toml` |
| The guardian's 14th check, `static_obstacle` | `agentic_uav/safety/guardian.py` |
| The town in the mock: a drone inside an obstacle records a collision | `agentic_uav/simulator/mock_adapter.py` |
| One drone across the town and back on planned routes | `agentic_uav/experiments/nav_flight.py`, `scripts/nav_flight.py` |
| The top view: the grid map, drones, cars, traffic signals, parked vehicles; search and click for an ID | `scripts/top_view.py` |

Freeze versions 7 and 8 (`configs/frozen.toml`) record the changes to the flying code, each with its note.

## The live flights (2026-11-11 and 2026-11-14)

All flown by the user in CarlaAir on the laptop, Town10HD, a fresh launch each, one drone, at 3 m/s but for the last, at 5:

    python scripts/nav_flight.py --goal 266.4 -54.8 6 --sim airsim --speed 3 --block <label>

From the pad to a road corner on the far side of the town, 6 m up, a 5 s hold, back over the pad, and a landing:
about 570 m in all, at 13–17 m through the town, where buildings and trees reach 34 m. Each plan passed the
static-obstacle check before anything flew. The records are in `results/`, copied unchanged from `runs/nav/`.

| Record | Code | Result |
|---|---|---|
| `nav-flight-airsim-20261111-212635-live1` | `bba3506` | **NOT MET.** Seven of the route's eight legs flown, 285 m, no contact; the eighth, 1 m straight down onto the goal, was not flown: stopped 1.41 m from the target (tolerance 1 m). Safety hold and landing ran |
| `nav-flight-airsim-20261111-212940-live1` | `bba3506` | **NOT MET**, the same way: 1.43 m from the target |
| `nav-flight-airsim-20261111-215959-live1` | `2695c42` | **MET.** Every skill succeeded; nothing touched but the ground |
| `nav-flight-airsim-20261111-221530-live2` | `2695c42` | **MET**, the same |
| `nav-flight-airsim-20261114-000357-live3` | `7fafba2` | **MET**, and the first with collisions polled as it flew: 1,951 samples at 10 Hz, none failed, and the only contact in all of them the pad's own ground mesh, 2.2 s in (the drop when the scene is reset) |

| `nav-flight-airsim-20261114-005611-live5` | `bfaa7ab` | **MET at 5 m/s**, the first flight under the speed rule (freeze version 9): the 585 m route, down onto the goal from 14 m; 142.9 s from take-off to landed, against 215.8 s for `live3` at 3 m/s; 1,294 collision samples, none failed, nothing but the ground. Clean tree |

The fifth was flown on 2026-11-14, the same flight by the same command. Its record says `dirty: true` because the
speed test's files were in the tree, not yet committed; nothing it flew with had changed since `7fafba2`.

Between the second and the third: the planner no longer leaves a leg shorter than 3 m where it can be helped
(`min_leg_m`, commit `2695c42`, freeze version 8). The route's last two points went from (266, −55, 7) → (266, −55, 6)
to (264, −54, 8) → (266, −55, 6). Why CarlaAir did not move on a 1 m leg is not established; the two NOT MET flights
stand as they were flown.

A correction: commit `2695c42`'s message, freeze version 8's note and the comment in `configs/staticmap/town10hd.toml`
name the 21:26 flight and give it 1.43 m. The 21:26 flight stopped 1.41 m short; 1.43 m was the 21:29 flight.

## The speed test (2026-11-14)

    python scripts/speed_test.py --sim airsim --block s2

`results/speed-test-airsim-20261114-001416-s2.*`, flown by the user: one drone over the open ground by its pad, a
40 m line due south between 10 m and 25 m, chosen by the script as clear by the static-obstacle rule with 15 m to
spare past each end. Eighteen legs, each one GO_TO_WAYPOINT followed by a 3 s hold; the drone's true position read
20 times a second (3,479 samples, none failed); collisions polled (1,988 looks, nothing but the ground). What the
drone did, from its positions and not from the command (`agentic_nav/flight_metrics.py`):

| Commanded | Level: cruise | Level: mean over the 40 m | Straight up | Straight down | Runs past the waypoint (level / slant) | Strays sideways |
|---|---|---|---|---|---|---|
| 3 m/s | 2.88 m/s | 2.73 m/s | 3.05 m/s | 3.08 m/s | 1.43 m / 1.22 m | 0.77 m |
| 5 m/s | 4.79 m/s | 4.38 m/s | 5.10 m/s | 5.16 m/s | 2.55 m / 2.40 m | 1.10 m |
| 8 m/s | 7.53 m/s | 6.61 m/s | 6.28 m/s | 5.49 m/s | 5.26 m / 5.76 m | 1.36 m |

What it says:

- **It cruises a little under what it is told** (96 %, 96 %, 94 %), and a leg costs about 0.8 s more than its length
  at that cruise speed, at every speed: speeding up, slowing down, settling. So a 40 m leg is covered at 91 %, 88 %
  and 83 % of the speed commanded; a shorter leg at less.
- **It climbs and descends as fast as it flies, up to 5 m/s.** At 8 m/s commanded it reached 6.3 m/s up and 5.5 m/s
  down over 15 m, which may be the drone's limit or only too short a leg to tell. The manifest's `climb_mps = 5.0`
  ("as the flying speed, until measured") is right at the 3 and 5 m/s the flights have used.
- **It runs past a waypoint it is to stop at, further the faster it flies: 1.4 m at 3 m/s, 2.5 m at 5, 5.3 to 5.8 m
  at 8.** The routes keep 2 m from everything. Only 3 m/s is inside that. The skill reports arrival as the drone
  passes within its 1 m tolerance, still moving (it was 0.5 m from the point at that moment on every level leg);
  the running on comes after, and at 8 m/s it was still 1.2 to 1.8 m off three seconds later.

What it does not say: one flight, one or two legs of each kind at each speed, so these are single measurements and
not distributions; a 40 m line and a 15 m climb only; and a drone STOPPING at a waypoint. What a drone does at a
waypoint it turns at and flies on from, as in FOLLOW_WAYPOINTS, was not measured. The record says `dirty: true`:
the speed test's own files were not yet committed when it was flown.

The first attempt, the same evening, flew all eighteen legs and wrote nothing: the script's position sampler
subclassed `threading.Thread` and kept its stop flag under a name `Thread.join` calls, so stopping it raised after
the flight and before any result was saved. That code runs only against the live simulator, and the mock run that
had tested the script never reached it. Fixed, what was flown is now written the moment the flight ends, and
`tests/test_flight_metrics.py` flies the whole live path offline against the mock on the real clock.

## Speed allowed for (2026-11-14, freeze version 9)

The run-on the speed test measured is now in the rule both the planner and the guardian use
(`agentic_uav/control/static_nav.py`), from a table in the manifest:

    overrun = [[3.0, 1.5], [5.0, 2.6], [8.0, 5.8]]      # m/s commanded, metres run past a waypoint

- **The check.** Each leg of a path is checked as if the drone ran straight on past its end by the table's
  distance for the speed it is flown at (between two rows, the straight line between them; below the first, in
  proportion). At every waypoint, not only the last: the measurement is of a drone stopping, and what it does at a
  waypoint it turns at is not known, so the stop is taken as the worse case. The 2 m clearance is not reduced:
  it is for straying sideways (0.8 to 1.4 m measured), and the run-on is added to it.
- **A speed above the table is refused**, by the planner and the guardian alike: nothing is known about it.
- **The route.** The route keeping the clearance alone is tried first, and kept if it passes at that speed. If
  not, an end with something near enough to run on into is not flown into on a slant but come straight down onto
  (or up off) from a point above it, high enough to be clear by the clearances and the run-on; and between those
  points the route is sought again keeping a metre more from everything, sideways and above, each time.
- **The guardian** applies the speed of the command it is reviewing. A manifest with an empty table, and a guardian
  given no map, behave exactly as before.

On the mock, with the real map, for the flight flown live (`--goal 266.4 -54.8 6`): at 3 m/s the route is the one
already flown (570 m); at 5 m/s it is 585 m and comes down onto the goal from 14 m; at 8 m/s 595 m, from 18 m. All
three MET on the mock, which is not evidence. **Flown live once, at 5 m/s, on 2026-11-14: `live5` above, MET.** Nothing has been flown live at 8 m/s. The table is
one flight's single measurements; `tests/test_static_nav.py` pins that it is not below what that flight recorded.


---

[Account](../README.md) · [2. The model flies the mission >](02-the-model-flies-the-mission.md)
