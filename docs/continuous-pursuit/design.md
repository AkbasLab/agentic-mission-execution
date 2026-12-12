# Continuous pursuit control: a design

*2026-12-11. A design, not built.* How a team of drones should pursue a moving vehicle live: the model sets the
intent, a mode graph holds each drone's state, and a fast loop flies it without ever stopping a leg mid-flight; plus
live checks that run before any demo. It follows the live command work of
[chapter 11](../../agentic-mission-execution/chapters/11-live-command-and-pursuit.md).

## 1. Why

The flying code was built for patrols and searches, where **one answer of the model is one leg**: "go to P05", flown
to the end, then the model is asked again. That fits places, which stand still.

A pursued vehicle moves every second. The pursuit of chapter 11 fits it into legs:
- `follow` re-aims by stopping the leg and starting another every 4 s;
- an order from Command stops the leg mid-flight, so that the model can answer at once.

In both live command takes of 12-11 a drone flew into a building just after its leg was stopped: it flew the stopped
leg's route, and the new leg was flown from somewhere it was never planned from. Live probes then showed the stop
itself works (section 4); the fault comes only in the model's flights. Either way, a pursuit made of legs cut short
is fragile, and each fix of 12-11 patched one seam of the same mismatch. This design removes the mismatch.

## 2. Principles

1. **The model decides; the code carries out.** The model chooses whom to track, from which side, how far, how high,
   for how long, and when to stop. Nothing about who does what is written in code.
2. **Nothing is stopped mid-flight.** A track is one long-lived loop whose aim is moved, never a chain of legs cut short.
3. **Every movement is checked before it is flown,** against the town's map and the team's spacing, by the rules the
   safety guardian applies today.
4. **Every command is short.** Each step the loop sends lasts at most 0.5 s: one that is never replaced runs out by
   itself within half a second.
5. **Everything is recorded:** each step of the loop, each change of mode and why.

## 3. Three layers

The split is the three-layer robot architecture (Gat 1998): a slow deliberative layer, a sequencer, and a fast
reactive controller.

| Layer | Here | Runs | Decides |
|---|---|---|---|
| Deliberative | the model (llama3.3:70b) | when asked, 8-15 s an answer | the intent: a mode and its parameters |
| Sequencer | a **mode graph** per drone | on every event | the mode the drone is in, and which changes are allowed |
| Reactive | the **track loop**, a new skill | 5 times a second | where to fly in the next 0.5 s |

### 3.1 The mode graph

An explicit state machine per drone, in the manner of statecharts (Harel 1987): every mode, every transition and its
guard written down and tested. Behaviour trees in robotics (Colledanchise and Ögren 2018) and graph-based agent
frameworks such as LangGraph (state, nodes, edges) rest on the same idea; here it is plain Python.

| Mode | The drone | Ends when |
|---|---|---|
| GROUND | on its pad | the model chooses take_off |
| LEG | flies one planned route (`go_to`, `return_home`) | it arrives, fails, or is refused |
| TRACK | the track loop follows a vehicle | the model changes it, its time is up, the vehicle is lost, the battery needs home, or Command's new order is answered |
| HOLD | hovers | its time is up |
| LANDING | lands | on the pad |

- **Into TRACK** only at the end of a leg, from where the drone is.
- **Within TRACK,** a new answer (another side, distance, height or vehicle) changes the loop's parameters in place.
  Nothing is stopped and restarted, so Command's orders show within one answer without a mid-flight stop.
- **Out of TRACK,** the loop sends a hover. It is never cancelled from another thread.

### 3.2 The track loop

A new skill, `TRACK_TARGET`, beside `FOLLOW_WAYPOINTS`. Each tick (0.2 s):
1. **Where the vehicle is:** from the pursuit's feed, live with eyes on it, otherwise the camera's report carried on
   along its heading.
2. **The aim:** the side and distance the model chose, led ahead along the vehicle's heading by the time the drone
   needs to close, at most 12 s. This is the look-ahead goal point of pure pursuit (Coulter 1992), also called carrot
   chasing in UAV path following (Sujit, Saripalli and Borges Sousa 2014).
3. **The step:** toward the aim for the next 0.5 s, no faster than the chosen speed and never over 8 m/s, at the
   track's cruising layer.
4. **The check, before it flies:** the step's straight segment against the map's clearances (the guardian's
   `static_obstacle` rule); against every teammate's position and current step (10 m apart); inside the town and the
   altitude limits.
5. **Passed:** one short command. **Failed:** hover this tick; after 3 s blocked the model is told ("track blocked
   by ProceduralBuilding_121") and chooses what next. The loop never routes round things itself: that is the planner's
   job, in a leg.

Car1 already drives continuously on CARLA's roads; its follow keeps its road routes but re-aims only at the end of a
road segment.

## 4. The stop, tested live

The first draft of this design proposed a "settled stop" in the frozen executor: stop, wait until the drone is still,
measure where it is, then plan the next leg from there. Live probes on 12-11 (`scripts/live_checks.py`) showed the
stop already works:

| Probe | Stops | Clean |
|---|---|---|
| P1: one drone through the executor, stopped after 4 s or 0.3 s, quiet or with 8 more connections | 5 | 5 |
| P2: the rule team and Car1 live, an order every 20 s, 10 background cars | 20 | 19 |
| P2 with 30 background cars | 24 | 23 |
| The model's take 2 | 2 | 0 |

The settled stop is dropped. What is open is why, in the model's flights, a leg could sit still for 10-14 s after it
started (the two legs whose stops failed); in the probes no leg waited more than 3 s. That is found first (step 1).

## 5. Live checks before a demo

The mock does not model the simulator's timing, so the fault of 12-11 was found during a take. Each check below is a
script that passes or fails on its own record; all pass live before a demo take.

| | Check | Passes when |
|---|---|---|
| P1 | a leg stopped mid-flight, one drone | overrun and distance from the new leg at most 5 m |
| P2 | every stop in a team flight with orders every 20 s | each drone within 5 m of its new leg until its next |
| S2 | track a car driving straight | eyes on at least 90 % of the time; no contact |
| S3 | track a car turning past tall buildings | no contact; a blocked step reaches the model within 3 s |
| S4 | two drones on opposite sides of one car | never nearer than 10 m; both keep eyes on |
| S5 | Command's order while a drone climbs out of a leg | the new mode within one answer; within 3 m of its route |
| S6 | the car hidden under trees, then seen again | the loss, the camera's reports, eyes on again |

P1 and P2 exist. The others come with the track loop, each also run on the mock in the test suite.

## 6. What the model sees

Almost nothing new: `follow` keeps its name and parameters but starts a track; `you.following` adds `blocked_s` when
the loop is held. The facts of chapter 11 (heading, speed, reach, routes to the vehicle) stay.

## 7. What changes where

| Where | Frozen? | Change |
|---|---|---|
| `agentic_uav/control/skills.py` | yes | the `TRACK_TARGET` skill |
| `agentic_uav/control/action_executor.py` | yes | a running track's parameters changed in place |
| `agentic_uav/safety/guardian.py` | yes | the per-step check for a track |
| `agentic_uav/simulator/airsim_adapter.py` | yes | a short position or velocity step |
| `agentic_nav/nav_core.py`, `agentic_nav/pursuit.py` | no | the mode graph; `follow` starts a track |
| `scripts/live_checks.py`, tests | no | S2-S6, and their mock twins |

The frozen changes go in as one new freeze version, with its note, after the tests. Runs of record are unchanged:
the track skill is used only in command flights.

## 8. Plan

| Step | What |
|---|---|
| 1 | A short model flight with P2's orders, timing each leg's start, its first move and the drone's first motion: why a leg can wait 10-14 s |
| 2 | Fix that cause; P2-check passes on a model flight |
| 3 | The track loop and its guardian check, on the mock |
| 4 | The mode graph; `follow` starts a track |
| 5 | S2-S6 on the mock, then live |
| 6 | The freeze version: note, full suite, approval |
| 7 | A rehearsal with the model on the mock, then a live take |

## 9. Open questions

1. Is a 0.5 s step smooth enough on camera? S2 shows it; the step is one constant.
2. The 8 m/s ceiling: town traffic runs at 8-9 m/s, so from behind a drone only keeps pace. Raising it is a separate
   guardian change.
3. Detection stays the 60 m rule. Real sensors (a downward semantic LiDAR per drone, which tags each hit with the
   actor it struck) are a separate design.

## Sources

- Gat, E. (1998). "On Three-Layer Architectures." In D. Kortenkamp, R. P. Bonasso, R. Murphy (eds.), *Artificial
  Intelligence and Mobile Robots*, AAAI Press, pp. 195-210.
  [PDF](https://u.cs.biu.ac.il/~galk/teach/current/intsys/readings/on-three-layer-arch-tla-1998.pdf)
- Harel, D. (1987). "Statecharts: A Visual Formalism for Complex Systems." *Science of Computer Programming* 8,
  231-274. doi:10.1016/0167-6423(87)90035-9
- Colledanchise, M., Ögren, P. (2018). *Behavior Trees in Robotics and AI: An Introduction*. CRC Press.
  doi:10.1201/9780429489105; [arXiv:1709.00084](https://arxiv.org/abs/1709.00084)
- Coulter, R. C. (1992). *Implementation of the Pure Pursuit Path Tracking Algorithm*. CMU-RI-TR-92-01, Carnegie
  Mellon University. [DTIC ADA255524](https://apps.dtic.mil/sti/pdfs/ADA255524.pdf)
- Sujit, P. B., Saripalli, S., Borges Sousa, J. (2014). "Unmanned Aerial Vehicle Path Following: A Survey and
  Analysis of Algorithms for Fixed-Wing Unmanned Aerial Vehicles." *IEEE Control Systems Magazine* 34(1), 42-59.
- LangGraph, Graph API. [docs.langchain.com](https://docs.langchain.com/oss/python/langgraph/graph-api)
- Shah, S., Dey, D., Lovett, C., Kapoor, A. (2017). "AirSim: High-Fidelity Visual and Physical Simulation for
  Autonomous Vehicles." *Field and Service Robotics*. [arXiv:1705.05065](https://arxiv.org/abs/1705.05065)
- Dosovitskiy, A., Ros, G., Codevilla, F., López, A., Koltun, V. (2017). "CARLA: An Open Urban Driving Simulator."
  *CoRL 2017*, PMLR 78:1-16.
