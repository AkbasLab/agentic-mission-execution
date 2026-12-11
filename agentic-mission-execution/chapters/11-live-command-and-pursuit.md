# 11. Live command and pursuit

*2026-12-10 to 12-11.* The top view becomes a command console for an air-ground team:
- two drones and a car, flown live in CarlaAir on the laptop with the 70B on Vega;
- the user picks any vehicle in the town, and the team finds it, follows it and keeps the camera on it;
- orders in the user's own words, sent while the team flies, such as "a show of force from opposite directions";
- two rehearsals with the real model on the mock, and what they show.

Built and tested on the mock 12-11. **Not yet flown live with the command console.**

[< 10. The team search](10-the-team-search.md) · [Account](../README.md)

---

## The live rehearsals before it (12-10)

Two drones and Car1, flown live in CarlaAir (Town10HD) on the laptop, a `llama3.3:70b` server for each on Vega's gpu01
(job 89530), reached through SSH tunnels.

- **The graphics card set the pace.** CarlaAir's launcher starts at Epic quality, 1920x1080, with 30 autopilot cars and
  50 walkers. With our car's camera on top, a 4 GB RTX 3050 lagged, and at the low frame rate CARLA's background cars
  ran into each other. Low quality was too poor to show, and Medium still lagged. **Epic without the car's camera**
  (`--car-view none`) was the setting kept.
- **The 12:17 rehearsal (600 s):**
  - the drones: 37 visits, closest 4.0 m (at the pads), only ground contacts;
  - Car1 ran into roadside vegetation at 111 s and never got free: 528 s slow with no cause, and only 3 choices from
    its model in that time. Nothing in the car's loop treats "not moving and not blocked" as a reason to ask again.
    **Open**, and it matters here, where the car is the ground pursuer.

## The idea

**An order goes to every vehicle's model word for word**, as an order from Command, through the orders channel built
in [chapter 4](04-commands-orders.md). Nothing about how to carry it out is written in code: "show of force from
opposite directions" is done however the models agree between them. The code gives the models what they need to
know about the vehicle, and one new action.

## What the team knows about a pursued vehicle

Every vehicle's context gains `"pursuit"`:

| Situation | What the model is told |
|---|---|
| A teammate within **20 m** across, at any height ("eyes on") | its position, heading and speed every step, and who sees it |
| Just lost | where the team last saw it, and who saw it |
| Lost for longer | a **traffic camera's report** of where it was, every **15 s**, with its age |

20 m is the sighting rule of the team search ([chapter 10](10-the-team-search.md)), measured on the polled
positions.

## The one new action: `follow`

- **Drones:** `follow(target, speed_mps, side, distance_m, max_s, altitude_m?)`, `side` one of behind, ahead, left,
  right or over (left and right are the vehicle's own), 8-40 m off, for 5-60 s.
- **The car:** `follow(target, speed_mps, side, max_s)`, behind (12 m back) or ahead (40 m on, to cut it off), by road.
- **How it is flown.** The code carries out the model's choice between its answers, as `wait_for` does:
  - every 4 s it re-aims at where the vehicle will be on arrival, looking at most 12 s ahead;
  - a leg is re-aimed only if the point has moved 5 m or more (8 m for the car);
  - a leg the separation check refuses is not flown: a 4 s hold, then it tries again.
- **The model is asked again** when `max_s` is up, when the vehicle is no longer known, or when Command gives a new
  order.
- **Why it is needed.** An answer takes 4-15 s through the tunnel, and a car at 30 km/h moves 30-120 m in that time.
  Choosing places alone, the drones would always arrive where the car used to be.

`follow` is offered only while something is pursued. Every other mission's tools, and the frozen flying code, are
unchanged.

## Real time

- The flight reads the command file twice a second, and an order is given to every vehicle at once.
- Each drone looks every 2 s (it was 10 s) and is **asked at once, even mid-leg**: a new order interrupts a follow,
  a wait or a charge.
- An order shows in the flying within about **5-15 s**: one look plus one answer.

## The camera

The simulator's window is locked behind and above the pursued vehicle (14 m back, 9 m up, pitched 25° down), moved
five times a second through CARLA's spectator ([CARLA Python API](https://carla.readthedocs.io/en/latest/python_api/)).
The first pick locks it; the top view can move it to another vehicle or free it. It costs no extra rendering, unlike
the car's camera. Turning the drones' noses to the vehicle is **not built**: it needs the frozen executor.

## The Command panel

- Selecting a car or a walker in the top view shows **Pursue** (then **Stop pursuing T1**). A pursued vehicle wears a
  ring: green with who has eyes on it, red when lost, dashed while the camera is on it.
- **Presets** fill the text box: Follow, Show of force, Surround, Escort, Break off, Return home. Any order can be
  typed; Ctrl+Enter sends it.
- The viewer writes only `runs/live/command.jsonl`; the flight acts on it.

## The code

| File | What |
|---|---|
| [`agentic_nav/pursuit.py`](../../agentic_nav/pursuit.py) | Pursued vehicles, sightings, camera reports, the command file, the CARLA feed and camera |
| [`agentic_nav/nav_core.py`](../../agentic_nav/nav_core.py) | The drones' `follow`, and a new order asked at once |
| [`agentic_nav/car.py`](../../agentic_nav/car.py) | The car's `follow` by road |
| [`agentic_nav/team.py`](../../agentic_nav/team.py) | `TeamRadio.give`: an order added mid-flight |
| [`agentic_nav/nav_team_flight.py`](../../agentic_nav/nav_team_flight.py) | The command listener, live and on the mock |
| [`agentic_nav/missions/team_command.toml`](../../agentic_nav/missions/team_command.toml) | The mission: patrol until Command gives other orders |
| [`scripts/top_view.py`](../../scripts/top_view.py), [`agentic_nav/top_view.html`](../../agentic_nav/top_view.html) | The Command panel |
| [`scripts/nav_team.py`](../../scripts/nav_team.py) | `--command` |
| [`tests/test_pursuit.py`](../../tests/test_pursuit.py) | 19 tests |

## Tests

`tests/test_pursuit.py`, 19 tests, all pass. The end-to-end one, on the mock with the rule standing in for the
model: 2 drones and the car patrol; a truck driving the roads at 3 m/s is picked at 120 s, an order follows at 200 s.
- Every vehicle followed it: Drone1 on its left, Drone2 on its right, the car behind.
- First seen 9 s after the pick; eyes on for 198 of the ~210 s left.
- The order was heard by all three within 2 s. Closest two drones: 4.0 m. No contacts.

Three faults were found by these tests before any flight, and fixed: a follow ending mid-leg was not put to the model
until the leg ended; event times read 0 on a clock starting at 0; a just-lost vehicle was reported where the camera
last saw it rather than where the team did.

The full suite (1897 tests) found one older test listing every tool name without `follow`; it was updated.

## Two rehearsals with the real model, on the mock (12-11)

**Not study data**: checks before the live demo. The mock town, the real `llama3.3:70b` on the three gpu01 servers.
- **The team:** 2 drones and Car1, the `team_command` mission, the demo's settings.
- **The pursued vehicle:** a red fire truck on an 808 m loop of the roads at 6 m/s.
- **The script:** the pick at 90 s; at 270 s "Show of force: close in on the pursued vehicle from opposite
  directions, all at once."; at 420 s "Break off the pursuit and go back to the patrol."; the end at 540 s.

| | 1: the pick as built | 2: the pick + "This replaces the patrol until Command says otherwise" |
|---|---|---|
| First seen after the pick | 21 s (Car1) | 21 s (Car1) |
| Eyes on, of the 450 s after the pick | **184 s** | 77.5 s |
| How long the pursuit held (the models' reason codes) | ~40 s, then back to the patrol; again from 270 s | **until the break-off**, all three |
| `follow` chosen | 5 (after the show-of-force order) | **0** |
| Holds (blocked routes) | 9 | 34 |
| Answers / corrected / fallbacks | 86 / 12 / 0 | 131 / 36 / 0 |
| Break-off | obeyed at once by all three | the same |
| Closest two drones; contacts | 4.0 m; none | 4.0 m; none |

Median answer: 10.1-10.6 s.

**What they show:**
1. **Command is heard and obeyed in real time.** Every pick and order changed what all three were doing within one
   answer; the break-off was obeyed at once, both times.
2. **The wording matters.** As built, the pick did not outweigh the patrol: the models went back to it within ~40 s.
   One added sentence held all three on the pursuit for 330 s.
3. **The models chase places, not the vehicle.** Most pursuit moves were `go_to` a patrol place near the last
   report. All three crowded the same few places, so routes were refused and holds rose from 9 to 34, which is why
   eyes on fell though the intent held longer.
4. **The car never chose `follow`.**

**Likely why, to check:** every patrol place comes with a computed route, time and battery cost, and the model
chooses by those numbers; a pursued vehicle gets only a position and a distance, and `follow` is described in a rule
at the end of the instructions, not in the tools list at the top. Two changes are proposed, each giving the model
facts or tools and neither making its choices: routes to the points on each side of a pursued vehicle, and `follow`
listed with the drones' other tools. **Neither is built**; both wait on a decision.

## How to fly it

All three tabs in the `carlaAir` environment (the base Python has no `ollama`, `airsim` or `carla`):
1. CarlaAir: `.\CarlaAir.ps1 Town10HD`.
2. The top view: `python scripts/top_view.py`, at http://127.0.0.1:8765.
3. The flight:
   ```
   python scripts/nav_team.py --sim airsim --drones 2 --cars 1 --car-view none --command --policy ollama --ollama-host http://127.0.0.1:11701,http://127.0.0.1:11711,http://127.0.0.1:11741 --llm nav16k --think-s 0.5 --parallel --start-seed 2 --layers --layer-clear-first --book-flown-only --show-blocked --blocked-at answer --refusal-options --mission agentic_nav/missions/team_command.toml --stop-at-s 900 --block demo-command-1
   ```
4. Click a moving car, press **Pursue**, and send orders. As built, send "This replaces the patrol until Command says
   otherwise: every vehicle, drones and car, works on the pursuit now." right after the pick.

The record keeps every command (`live.command.commands`) and the pursuit: picks, first sightings, eyes on, losses,
the seconds each vehicle had eyes on it, the camera reports, and its track (`live.command.pursuit`).

## Sources

- CARLA: A. Dosovitskiy, G. Ros, F. Codevilla, A. López, V. Koltun, "CARLA: An Open Urban Driving Simulator,"
  *CoRL 2017*, PMLR 78:1-16. The spectator and actors: [CARLA Python API](https://carla.readthedocs.io/en/latest/python_api/).
- AirSim: S. Shah, D. Dey, C. Lovett, A. Kapoor, "AirSim: High-Fidelity Visual and Physical Simulation for
  Autonomous Vehicles," *Field and Service Robotics*, 2017 ([arXiv:1705.05065](https://arxiv.org/abs/1705.05065)).
- The model: Llama Team, AI @ Meta, "The Llama 3 Herd of Models," 2024
  ([arXiv:2407.21783](https://arxiv.org/abs/2407.21783)); served with [Ollama](https://ollama.com).

---

[< 10. The team search](10-the-team-search.md) · [Account](../README.md)
