# 9. Six towns, live teams and the car

*2026-11-29 to 12-04.* Patrols in every exported town, the four-drone team flown live in CarlaAir, the faults only the
live simulator showed, a car driven on the roads with the drones, and the 3 m rule that came from a drone pulled up
into another (v22-v27).

[< 8. Bids from the table, the refusal note and phantom bookings](08-bids-from-the-table-and-phantom-bookings.md) · [Account](../README.md) · [10. The team search >](10-the-team-search.md)

---

## Every town (v22)

**v22** (`98d9fb4`) gives Town01-Town05 their maps beside Town10HD (`configs/staticmap/town01-05.toml`: each town's
map, its digest and the measured frame). Three things the other towns needed:
- a box wider than 500 m both ways is backdrop, not an obstacle (Town01's terrain);
- a mission says where its pads are (`pads_at`), since other towns' spawn points stand among street furniture;
- the mock's ground comes from each town's frame (Town10HD unchanged).

Five four-hour patrols were added, one per town. With the rule driving, all five towns were MET. The model against
the rule in all six towns is [finding 18](../FINDINGS.md#across-towns) and the [six towns](../README.md#six-towns).

## The team flown live (v23, v24, v26)

The live runner (`bc3d97e`) flies the same team as the mock in CarlaAir (`scripts/nav_team.py --sim airsim`):
- the same books and choosers;
- thinking time on the real clock;
- a model server per drone answering side by side;
- everything the mock runs carry: layers, bids, the refusal note, the booking fix, and the guardian's waits kept in hand.

The first four-drone flights (Town10HD, rule-driven) found faults the mock cannot show:

- **Take-off at 8 m/s stopped at 1.53 m** of the 5 m asked, every time; at 5 m/s all four took off. Fixed in
  **v23** (`edb36f6`): take-off climbs at the map's climb rate.
- **AirSim measures a drone's position from the pose it was added at.** Drones 2-4, added at x = 4, 8 and 12, read
  every position 4, 8 or 12 m short, and Drone4 flew into a building that its position put 13 m away. Checked with
  home points and ray tests in the running simulator: the map was right. Since **v23**, every drone is added at the
  zero, then placed on its pad.
  - Added at the zero together, they stood inside one another. Since **v24** (`2602019`), each drone is added,
    placed and seen on its pad before the next is added.
- **The drones hovered 80-100 s after take-off** while four route searches ran in plain Python. **v26** (`a59700b`)
  builds the tables a search reads once per grid, not once per search. Where Numba is installed, the A* search runs
  compiled, with the same moves in the same order: 18-39 times quicker, with the same routes.

## The traffic's room over the roads (v25)

Live in Town10HD, one of CarlaAir's buses hit Drone1 hovering 2.6 m over the road: the static map holds the
buildings, not what drives the roads. **v25** (`429017f`) adds over every road point a box a lane wide and 4.5 m tall,
above CARLA's tallest truck. The planner, the guardian and the visit heights keep clear of it as of a building. It
is on by default live, and off on the mock, which has no traffic, so every mock result stays as it was.

## A car on the roads (v27)

The team car drives a real CARLA vehicle. **v27** (`d1df35f`) makes it keep to the lanes:
- `scripts/export_lanes.py` reads, for each of Town10HD's 2,996 road points, the driving lane CARLA's map has there;
- `car_live.LaneGraph` joins a point to the next only in its lane's direction.

All 210 place-to-place routes are reachable and none runs against its lane.

- **Alone** (`f5da8de`, rule, full traffic): 150 s, 3 places visited, 681 m. The car was moving 108 s, at red
  lights 30 s, and slow with no cause 11 s; it keeps a tally of what held it back.
- **With the drones** (`8d07308`, rule, 2 drones and 1 car, 180 s): every place visited, no contact for anyone. The
  car was moving 118 s and at red lights 60 s.

## The first live flights with the model, and the 3 m rule

Four drones in CarlaAir with the 70B, on four H100s through tunnels to the laptop (job 85456, 11-29 to 11-30):

| Run | Thinking time | What happened |
|---|---|---|
| `live-demo-4d` | 10 s | Stopped at 342 s: two pairs had parked one over the other |
| `live-demo-4d-fast` | 0.5 s | 600 s, 32 visits; the summary crashed |
| `live-demo-4d-fast2` | 0.5 s | 600 s, 55 visits, answers a median 14.6 s; Drone2 was pulled up into Drone1, which passed 0.5 m overhead |

Fixes:
- **No drone waits over a teammate** (`cd67b6e`, outside the freeze): a route may not end within 10 m across of
  where a teammate waits, at any height.
- **The pull-up, measured** (`scripts/overhead_test.py`, `ae634d0`). A drone passing within about 0.3-0.6 m
  across over another snaps the lower one up into it, at 10, 25 and 40 m above alike; nothing happens at 1 m or more.
  Since `7e161f3`, no route passes or ends within 3 m across of a teammate, at any height. Flown live as
  `live-demo-4d-across3` (job 87417): 600 s, 82 visits, no contact.

Live arrivals ran 8-9 s behind the route's time, so asking the model ahead of arrival stays off live.

---

[< 8. Bids from the table, the refusal note and phantom bookings](08-bids-from-the-table-and-phantom-bookings.md) · [Account](../README.md) · [10. The team search >](10-the-team-search.md)
