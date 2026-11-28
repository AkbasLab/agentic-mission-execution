# agentic_uav -- the library the agents run on

[Homepage](../README.md) · [Every frozen version](../agentic-mission-execution/VERSIONS.md)

The package of the 21-phase study this work grew from (records in AkbasLab/FICSAgenticDroneSim), carried here
because the agents run on it. It is **frozen**: every change made to it for this work is a numbered version with its
note, listed in [`VERSIONS.md`](../agentic-mission-execution/VERSIONS.md).

**The files this work changed most:** [`safety/guardian.py`](safety/guardian.py) (the safety guardian: the
static-obstacle and team-traffic checks, the battery checks, its own way home),
[`control/static_nav.py`](control/static_nav.py) (the town map in the mission's frame, routes, the way home over the
pad), [`agents/validation.py`](agents/validation.py) (the battery estimate), [`simulator/mock_adapter.py`](simulator/mock_adapter.py)
(the town's obstacles in the mock), [`control/skills.py`](control/skills.py) (arrivals).

| Folder | What it is |
|---|---|
| [`agents/`](agents/) | The agents: a drone that decides its own next step (AUV-06, Phases 5 and 6). |
| [`control/`](control/) | Executing plans: the open-loop runner, the team flight, and what they measure. |
| [`coordination/`](coordination/) | Coordination: how drones divide a team mission between themselves (AUV-08, Phase 8). |
| [`core/`](core/) | Plain data shared by every layer. No simulator, no model, no I/O. |
| [`experiments/`](experiments/) | Running experiments: the mission runner, the agent log, provenance. |
| [`planners/`](planners/) | Planners: everything that turns an instruction into a validated plan. |
| [`safety/`](safety/) | The runtime safety guardian (AUV-11, Phase 11). |
| [`simulator/`](simulator/) | The only code that talks to a simulator (AUV-03, 2.2). |
