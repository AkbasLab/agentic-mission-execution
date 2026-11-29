# 7. Layers, bids and the last fixes

*2026-11-26 to 11-27.* Layers on every start, the clear-at-layer display, bids, the pad area (v19), the battery estimate (v20), the long wait home, and prompts cut by a full context (v21).

[< 6. Cutting the wasted asks](06-cutting-the-wasted-asks.md) · [Account](../README.md) · [8. Bids from the table, the refusal note and phantom bookings >](08-bids-from-the-table-and-phantom-bookings.md)

---

## Starts 1-3, the clear-at-layer display, bids, and freezes v19-v20 (2026-11-26/27)

All four-hour team patrols, a server per drone, thinking 10 s, blocked as of the answer, cruising layers on
(`e3d9710`; `results/nav-team-mock-2026112[67]-*`, printouts `nav-split-*-job*.txt`).

**Layers, then the clear-at-layer display** (`--layer-clear-first`, `03c02b4`: a route blocked at the usual heights
but clear at a layer is shown clear there):

| | 84573 layers, start 1 | 84574 layers, start 2 | 84589 layers, start 3 | 84608 display, start 1 | 84618 display, start 2 | 84647 display, start 3 |
|---|---|---|---|---|---|---|
| Verdict, lowest battery | MET, 20.9 % | MET, 20.8 % | MET, 21.2 % | MET, 20.3 % | MET, 20.6 % | **NOT MET**, 18.8 % |
| Team visits | 902 | 842 | 908 | 932 | 893 | 962 |
| Longest a place waited | P13 893 s | P13 1,390 s | P13 692 s | P13 976 s | P13 675 s | P13 826 s |
| Second answers | 332 (25 %) | 343 (27 %) | 335 (25 %) | 255 (20 %) | **186 (16 %)** | 281 (21 %) |
| Rule fallbacks | 5 | 1 | 4 | 9 | 2 | 5 |
| Holds chosen | 325 | 340 | 322 | 240 | **175** | 267 |
| Closest two drones | 3.8 m | 4.0 m | 3.9 m | 2.3 m | 3.9 m | 2.5 m |
| Median answer; wall time | 11.8 s; 2.78 h | 11.8 s; 2.61 h | 11.9 s; 2.78 h | 11.7 s; 2.74 h | 11.7 s; 2.60 h | 11.9 s; 2.69 h |

**Bids** (`--bid`, `ad06953`: before the claims every drone's model bids, all at once, a number per place; the claims
then see every bid), and the two freezes they led to:

| | 84636 v18, start 1 | 84655 v18, start 2 | 84724 v19, start 2 | 84725 v19, start 3 | **84756 v20, start 2** |
|---|---|---|---|---|---|
| Verdict, lowest battery | MET, 20.5 % | **NOT MET**, 19.1 % | **NOT MET**, 18.8 % | MET, 20.2 % | **MET, 21.1 %** |
| Team visits | 1,003 | 1,011 | 937 | **1,037** | 988 |
| Longest a place waited | P10 698 s | P13 801 s | P12 958 s | **P12 620 s** | P13 843 s |
| Second answers | 245 (18 %) | 220 (16 %) | 227 (17 %) | **179 (13 %)** | 244 (18 %) |
| Rule fallbacks | 78 | 79 | 97 | 75 | 97 |
| Holds chosen | 199 | 185 | 173 | **137** | 192 |
| Closest two drones | 2.2 m | 3.9 m | 4.0 m | 4.0 m | 4.0 m |
| Median answer; wall time | 13.2 s; 3.28 h | 13.3 s; 3.23 h | 13.3 s; 3.28 h | 13.4 s; 3.24 h | 13.2 s; 3.28 h |

- **Layers alone held on every start** (84573, 84574, 84589; with 84550 on start 0, four of four MET), but P13, the
  far corner, waited longest on all four, up to 23 min on start 2.
- **The clear-at-layer display** cut the second answers and the holds by about a quarter and raised the visits, but
  start 3 (84647) was NOT MET, and 84608 and 84647 brought two drones within 2.3-2.5 m (as did the first bidding
  run, 84636: 2.2 m); every run since v19 kept 3.9 m or more.
- **The pad area, found and fixed (freeze v19, `bd7cf30`).** 84647 and 84655 were NOT MET the same way: every way
  home was a slope ending 5 m over the pad -- the height a drone just taken off hovers at over its own pad, 4 m from
  the next -- and the team's check, which keeps a route 3.5 m from where a teammate IS, refused the guardian's way
  home while a teammate hovered there (9 and 11 holds). From v19 a way home flies over the pad at 12 m or its height,
  then straight down its own column. Re-flown (84724, 84725): no hold for a drone over a pad.
- **The battery estimate (freeze v20, `95c02ba`).** 84724 was NOT MET another way: Drone3 was let fly 208 m at
  3 m/s on 27.7 %, the guardian estimating every leg at 5 m/s and the way home as a straight line; then its way home
  was held 61 s behind a teammate flying the same last leg home. v20 counts a slow leg at its own speed and the way
  home's climb and descent. Re-flown on start 2 (84756): MET, every drone 21.1-21.4 %, ways home held twice (84724:
  10), 51 more visits than 84724. One run per setting: the margin over 84618 is not a measured effect.
- **A known limit: a wait on the way home longer than the 40 s kept in hand.** Over the seven start-2 and start-3
  runs the guardian's way home was held in 8 streaks, 3 over 40 s: two from the pad area (fixed by v19) and 84724's
  61 s. The routes home from the far side share one straight 205 m leg into the pads, so the wait behind a teammate on
  it is bounded by that leg, not by a count of holds. Replayed (not built): keeping the last leg's time in hand would
  hold about 0.67 % more battery back on ~85 % of legs and refuse 5-14 more legs a run, against one event costing
  about 0.63 %. Left as it is; watched for.
- **The opening bids were flat.** In all five bidding runs every drone gave one of two near-identical sets (P05 0.4,
  P01 0.5 ... P13 0.8-0.9), at most 0.1 apart for any place: on the pads, 4 m apart and fully charged, every drone is
  equally placed, so honest bids cannot tell them apart. The claims did not divide the places (start 2: P12 and P13
  claimed twice in all three runs; start 3: two drones claimed nothing). Bidding runs did well, but on newer code, so
  it is not credited to the bids. `74a4e33` adds `--rebid`: a drone back on its pad and charged bids again, once per
  landing, and every drone sees each bid's age (`bids_made_s_ago`); flying on start 2 at 16k (84842).
- **The bids raised the rule fallbacks**, 75-97 a run against 1-9 without: the model's `hold` came without
  `duration_s` or outside its 1-30 s range (84756: 58 of 97). The cause: the asks filled the servers' 8,192-token
  context (every drone's bid under every place, and on a correction the first reply too), and the server shifted it,
  discarding the system prompt with the tools' parameters -- 183-231 times in each bidding run, never without bids
  (largest asks 7,100-7,960 tokens). Every bidding result here was flown so. **Freeze v21** (`0e97fb2`):
  `configs/llm/nav16k.toml`, the same pinned model at 16,384 tokens, for these runs; re-flying start 2 with bids
  (84841) and with bids and re-bids (84842).
- `93f8075`: the live progress file now has each parsed bid; it had only the reply text.
- **The drone-car team** (84591, 30 min, two drones and a car, v18, layers; against 83269): MET, 138 visits (126),
  longest wait 290 s (300), second answers 8 % (17 %), lowest battery 25.2 % (28.0 %).



## The 16k context re-flown, and bidding again after charging (2026-11-27)

Start 2 with bids, as 84756, on freeze v21 (`configs/llm/nav16k.toml`, 16,384 tokens): 84841 with bids only, 84842
with `--rebid` too (a drone back on its pad and charged bids again, once per landing; code `0e97fb2`). Both started
19:20, both landed by 22:16 (`results/nav-team-mock-20261127-19*-ctx16k.*`).

| | 84756 bids, 8k (v20) | **84841 bids, 16k** | **84842 bids + re-bids, 16k** |
|---|---|---|---|
| Verdict, lowest battery | MET, 21.07 % | MET, 20.26 % | MET, 20.55 % |
| Prompts cut by the server | 218 | **0** | **0** |
| Largest ask | 8,191 tokens (cut) | 8,829 | 8,879 |
| Rule fallbacks | 97 | **2** | 9 |
| Second answers | 244 (18 %) | 192 (15 %) | 176 (15 %) |
| Team visits | 988 | 972 | 897 |
| Longest a place waited | P13 843 s | P13 1,203 s | P13 1,010 s |
| Holds chosen; ways home held | 192; 2 | 180; 2 | 166; 0 |
| Closest two drones | 4.0 m | 4.0 m | 4.0 m |
| Wall time | 3.28 h | 2.95 h | 2.87 h |

- **The context was the cause of the fallbacks.** With room for the whole ask, nothing was cut, though the asks went
  past 8,192 tokens, and the fallbacks fell from 97 to 2. The second answers fell too, and the runs took 20 minutes
  less wall time.
- **The patrol was not better for it.** Fewer visits and a longer worst wait than 84756; the far places P09, P12 and
  P13 got fewer visits. One run each: not a measured effect, but no sign that the cut prompts had cost the patrol.
- **Bidding again did not tell the drones apart.** 25 re-bids, one after every charge; 25 of the run's 29 bids were
  the same set (P05 0.4, P01 0.5, P02 0.6, P12 0.6, P07 0.7, P10 0.7, P09 0.8, P13 0.8), whatever the drone's place,
  battery or the places' last visits. No drone changed its claim in four hours: Drone2 kept five places, Drone1 and
  Drone4 three each, and six of the eight places were claimed twice. The model's bid reads like a ranking of the map by distance from the
  pads, not a judgement of its own situation.

## A bid the model may change at any time (2026-11-27)

Every bid so far was asked for at a moment the code chose: before take-off, or on the pad after charging. Job 84859
gave the choice to the model: `--bid-anytime` (code `e6d3185`) adds an optional `bid` to every reply, with the rule
"your bid is yours to change ... judged from where you are NOW", and shows each drone's bids with their age
(`bids_made_s_ago`). A bid stands until its drone changes it. Start 2 with bids, freeze v21, 16k context, as 84841;
started 22:47, landed 01:51 (`results/nav-team-mock-20261127-225001-*`).

| | 84841 bids | 84842 bids + re-bids | **84859 bids, changed at will** |
|---|---|---|---|
| Verdict, lowest battery | MET, 20.26 % | MET, 20.55 % | **MET, 21.06 %** |
| Prompts cut; largest ask | 0; 8,829 | 0; 8,879 | **0; 8,964** |
| Rule fallbacks | 2 | 9 | 3 |
| Team visits | 972 | 897 | **989** |
| Longest a place waited | P13 1,203 s | P13 1,010 s | **P12 862 s** |
| Bids made after take-off | -- | 25 (25 of 29 bids one set) | **0** |
| Wall time | 2.95 h | 2.87 h | 3.03 h |

- **Given the freedom, the model never used it.** In 1,345 asks after the opening round, with the rule in every
  system prompt, the `bid` field in every reply's schema and the bids' ages in every prompt, no drone changed its
  bid. The only bids of the run are the four made on the pads, three of them the same numbers to the last digit.
  The claims made at take-off (exactly those of 84842) were never changed either.
- **Why the bids are alike.** Four drones with the same model, the same weights, temperature 0 and seed 0, asked
  near-identical questions, give near-identical answers; their only real differences (place, height, speed,
  battery) come after take-off, and the model does not go back to its bid when they do. A bid, like a claim, is
  treated as settled once made.
- **The patrol was the best of the three**, on visits, lowest battery and worst wait. Since no bid moved, the bids
  are not why: one run each, so a difference of chance, not of the setting.

---

[< 6. Cutting the wasted asks](06-cutting-the-wasted-asks.md) · [Account](../README.md) · [8. Bids from the table, the refusal note and phantom bookings >](08-bids-from-the-table-and-phantom-bookings.md)
