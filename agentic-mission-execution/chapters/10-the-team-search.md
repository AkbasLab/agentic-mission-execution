# 10. The team search

*2026-12-04 to 12-07.* A mission that needs teamwork:
- find a hidden truck, and have a second drone confirm it;
- five ways for the drones to know about each other;
- the same search in five more towns;
- why some trucks are found but never confirmed;
- two studies planned before any run: the model's temperature, and three changes meant to make confirming deliberate.

The five-town search and the temperature study were still running when this was written (12-07 evening). Their
numbers here are partial and dated.

[< 9. Six towns, live teams and the car](09-live-teams-and-the-car.md) · [Account](../README.md) · [11. Live command and pursuit >](11-live-command-and-pursuit.md)

---

## Why a search

A patrol is a problem a plain rule already solves well, so the model has little room to plan: in six towns it made
58-99 % of the rule's visits ([finding 18](../FINDINGS.md#across-towns)). A search needs the team to do three things:
- divide the town;
- say what it has covered;
- converge when one drone finds the thing.

This is where teamwork shows.

## The mission and the five modes

A red truck is hidden at one of 42 spots, 30 m apart ([`team_search.toml`](../../agentic_nav/missions/team_search.toml),
`agentic_nav/search.py`, `bac96b4`). The scenario (the search seed) picks the spot from one fixed shuffle. A drone
sees the truck within 20 m. The search is over when a **second** drone has seen it, and MET also needs every
battery above its reserve and no contact.

The one thing varied is what each drone knows of the others:

| Mode | What a drone knows of its teammates |
|---|---|
| **board** | A shared board: every spot searched, every sighting, and points beside the truck to confirm it from |
| **talk** | Only where they are and what they *say* |
| **none** | Only where they are; no messages |
| **talk_points** | Talk, plus a few clear points within sight of any teammate hovering in the air (`4907ac3`) |
| **talk_plan** | Talk_points, after a planning round before take-off: each drone in turn says its plan (`6de9ec9`) |

The model is never told which spot to search or who should confirm.

The results in Town10HD (ten scenarios per mode, the 70B on Ollama, all MET) are tabled in the
[account](../README.md#a-team-search):
- **The board** confirmed in about half a minute, and no spot was searched twice.
- **Talk** was no better than silence.
- **Talk_points** closed talk's gap: the drones already understood the find, and lacked a place to stand.
- **The planning round** made the search slower: the model split the spots by number, not by area.

These are findings [19-21](../FINDINGS.md#in-the-search).

The same 30 board/talk/none searches were also flown on vLLM on a separate branch, not published here. All MET, with
answers 2.5 times faster, but 29.5 % of answers corrected against Ollama's 17.5 %. The work stays on Ollama.

## Five more towns (running)

Does what held in Town10HD hold elsewhere? `68e7c03` adds a search for each of Town01-Town05. Each takes the 42
places nearest the pads at the same 30 m (34 in Town02), so only the streets differ
(`scripts/make_town_searches.py`). It flies all five modes and scenarios 0-9 in every town: **250 runs**, one job at a
time on ERAU's Vega.

**At 12-07 20:00: 144 of 250 done, 135 MET.** Every miss is the same kind, a truck **found but never confirmed**:

| Town | Misses (mode, scenario) |
|---|---|
| Town01 | none s0, s1, s2, s5; talk s2; talk_plan s2 |
| Town03 | talk s2; talk_plan s2 |
| Town04 | talk_plan s2 |

Board and talk_points have none. Scenario s2 holds 6 of the 9.

## Why found trucks go unconfirmed

Every miss so far is one deadlock (finding [22](../FINDINGS.md#in-the-search)):

1. **The finder holds over the truck.** It does what the mission says, "stays with it".
2. **That makes the truck's spot unflyable.** The rule that keeps drones 10 m apart in the air refuses every route
   to the spot while the finder is over it.
3. **The teammates keep asking for it anyway.**
   - In the 11 misses (the 9 above, and 2 in the temperature study), they gave 4,691 answers after the find.
   - 1,292 of those aimed at the truck's spot, and every one was refused (*"the route passes 0 m from where Drone1 is
     now (holding): too near"*).
   - 101 aimed at a point beside it, and those were refused too; the ones whose reason was recorded were too near the finder.
4. **No other spot is close enough.** Spots are 30 m apart and the truck is seen only within 20 m. The nearest any
   teammate came was 23-30 m.

How the 175 MET runs (five towns and the temperature study) got their confirmation, from the confirmer's last
destination flown before it saw the truck:

| How the second drone came within 20 m | Runs | board | talk | none | talk_plan | talk_points |
|---|---|---|---|---|---|---|
| Passing on the way to another spot (chance) | 74 | 8 | 22 | 24 | 12 | 8 |
| Flying to a point beside the truck | 71 | 26 | 2 | 0 | 17 | 26 |
| Flying to the truck's spot, the finder gone | 30 | 4 | 11 | 8 | 4 | 3 |

- **About four confirmations in ten are chance.**
- **The deliberate move**, a point beside the truck, is made almost only where such points are shown.
- **talk_plan is the exception.** Its teammates were shown the points in 696 of their 706 choices after the find, and
  still kept asking for the blocked spot.

The counts come from [`results/search_index.csv`](../results/search_index.csv): one row per search run, its
conditions, outcome and how it was confirmed (`scripts/search_index.py`).

## The model's temperature (running)

Every run so far asked the model at temperature 0. Would a little randomness help the team, for example by spreading
the drones out, or hurt it, by making them forget to confirm?

The study was planned before any run, with a fixed rule for picking:
- **Stage 1** tunes temperatures 0.3 and 0.7 on Town01 and Town03, scenarios s0-s2, with sampling seeds 1 and 2:
  120 runs, compared with the same cells at 0.
- A temperature goes on **only if** its share of missions met is above temperature 0's **and** its median time to
  find is at most 20 % longer.
- **Stage 2** confirms on towns and scenarios stage 1 never saw.

The phases' rule that the model runs at temperature 0 stays enforced in the frozen loader. The map track declares
its exception in its own manifests, `nav16k-t03` and `nav16k-t07` (`agentic_nav/nav_llm.py`, **v28**, `3bd7916`).

**At 12-07 20:00: 42 of 120 done, 40 MET.** At 0.3: 20 of 22 MET. At 0.7: 20 of 20. Both misses are at 0.3, and are
the same deadlock. So far these are mostly scenario s0, so nothing is judged yet.

## Three changes to make confirming deliberate (built, not yet run)

Planned before any run, one change per arm, each compared with the temperature-0 run of the same cell (Town01,
Town03 and Town04, all ten scenarios). The model still makes every choice.

| Arm | The one change | Code |
|---|---|---|
| **A** | The mission says the finder "stays **within sight** of it, leaving its spot free for the one who confirms"; where it waits is its own choice | `finder = "near"`, `team_search_town01/03/04_near.toml` (`8848f5f`) |
| **B** | The points beside a teammate get a planned route, time and battery cost, as a spot has | `--point-routes` (`8848f5f`) |
| **C** | Before answering, the drone may look things up: clear points within sight of a spot, teammate or point, and the route to any target | `--lookups`: two read-only tools served over the Model Context Protocol |

**Arm C uses MCP.** The tools are served over the Model Context Protocol (version 2025-11-25):
- `agentic_nav/mcp_lite.py` speaks the small part needed: `initialize`, `tools/list`, `tools/call` and `ping`. It is
  written from the specification, with no third-party code.
- `agentic_nav/lookups.py` holds the two tools.
- The model calls them through Ollama's tool calling, at most 3 per choice.
- Each look-up costs the same thinking time as an answer. Its answer times are reported apart from the team's.

With the defaults, every earlier run's instructions are unchanged, byte for byte (tested against `68e7c03`).

**Arm C's plumbing, checked with a real model** (12-09). On the laptop's own GPU (an RTX 3050, 4 GB) a small model, `llama3.2:3b`, flew two short mock searches with the look-ups on. It is not study data: a 3B model's choices say nothing about the 70B's. Every look-up went through MCP and back, and every round was paid its thinking time.
- **One fault found:** offered tools, the model wrote its *answers* as tool calls (`{"name": "go_to", ...}`). That text was taken as the answer, and 28 of 30 choices fell back to the rule.
- **The fix:** an answer is now taken only in the drone's own answer form; anything else is asked once more with the answer schema. Re-run: 20 of 57 choices were the model's own (2 of 30 before), and 102 look-ups were served.
- **To watch with the 70B:** the small model sometimes wrote a looked-up point as text (`"[103.5, -155.9]"`), which is refused. The general answer rules stay as they are, so the arms and baselines share them.

**The analysis was written before any of its runs** (`scripts/nav04_analysis.py`, 12-07):
- **Pairing:** each arm's run is paired with the temperature-0 run of the same town, scenario and mode.
- **Tests:** missions met and deliberate confirmations by exact McNemar tests; find-to-confirm time by an exact Wilcoxon signed-rank test. Standard library only.
- **Kept apart:** how often teammates asked for the blocked spot, corrections, and the model's time.
- **Only the plan's cells are scored:** Town01, Town03 and Town04, scenarios 0-9, and each arm's own modes. Anything else, like arm C's first check in Town02, is listed and never scored.
- **On the index as it stands,** it reports "no paired runs yet" for all three arms.

## Why the teammates keep asking, and a fourth study (planned)

Reading every answer the teammates gave in the 12 misses (12-07): 1,452 times an answer for the truck's spot was refused. Each refusal ended *"Nothing to P96 is clear when your next answer is acted on … hold a few seconds, or choose another place"*. In **98 %** of cases the next answer was a **hold**, and then the spot again.

- **Why holding never helps:** a finder holding over the truck never moves, so the drone that asks again is refused again.
- **Successful runs have the same reflex** (90 %); something breaks the loop early, a chance pass or a real point beside the truck.
- **The "points":** 88 of the 101 points the teammates chose after a find were the **truck's own coordinates**, where the finder hovers.

A fourth study, planned on 12-08 before any run of it or of the three arms above: the refusal at a spot a teammate holds says **how long it has held there** (*"Drone4 has been holding there for 212 s"*), in place of "hold a few seconds".
- **The cells:** Town01, Town03 and Town04, scenarios 0-9, in none, talk and talk_plan: 90 runs.
- **Measured:** the loop itself (refusals at the spot, and holds after them), missions met and deliberate confirmations.
- **Status:** nothing built yet.

## The search, flown live (built 12-08, for a demo)

A search can now be flown **live in CarlaAir** (`scripts/nav_team.py --sim airsim`, Town10HD), the same as on the mock:
- the truck hidden at the seed's spot, seen by the study's rule on the drones' polled positions;
- the sightings in the team's log, the planning round for talk_plan, the search's verdict and record.

With CARLA's world connected, a parked **red truck** is put on the road at the hidden spot, for the camera (`car_live.place_truck`, `--show-truck`, on by default), and taken away at the end. The drones still see the truck **by position**, within 20 m, not by looking; the record says where the truck stood.

**Tested:** on the mock standing in for CarlaAir, in real time (a two-drone rule search, MET, the stand-in world given the truck and had it taken away). Then **flown live** in CarlaAir on the laptop, 12-09 22:13, the rule team, four drones, board, scenario 0 (`rehearse-rule-search-s0`, the demo's rehearsal without the model):
- the fire truck stood exactly at P26;
- found by Drone2 at 52 s, confirmed by Drone4 at 69.6 s;
- 13 of 42 spots searched, none twice;
- all four landed on their pads at 129 s, with nothing touched but the ground;
- the closest two drones came was 4.0 m, by the pads at take-off.

**MET.** One of Drone3's legs stopped 1.5 s after it began; the drone chose its next spot at once. The model-driven takes need Vega's GPUs.

---

[< 9. Six towns, live teams and the car](09-live-teams-and-the-car.md) · [Account](../README.md) · [11. Live command and pursuit >](11-live-command-and-pursuit.md)
