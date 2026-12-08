# 8. Bids from the table, the refusal note and phantom bookings

*2026-11-28 to 11-29.* Bids in seconds, bids taken from the route table, a note of what is clear when a route is
refused, a bug that reserved routes no drone flew, and short runs to test a change in two hours instead of five.
The best setting yet: the refusal note with the fix, 772 visits in the first 6,000 s (85151).

[< 7. Layers, bids and the last fixes](07-layers-bids-and-the-last-fixes.md) · [Account](../README.md) · [9. Six towns, live teams and the car >](09-live-teams-and-the-car.md)

---

All runs: four drones, a model server per drone on Vega, start 2, thinking 10 s, cruising layers with the
clear-at-layer display, 16k context (freeze v21). Records `results/nav-team-mock-2026112[89]-*`, printouts
`nav-split-*-job*.txt`.

## Bids in seconds, then bids from the table

- **Arrival bids** (`--bid-arrival`, `190f392`): a bid is the seconds the drone needs to reach each place, and every
  route is shown at every allowed speed. **84920: MET**, 1,135 visits, the longest wait 838 s, 22.5 % of answers
  corrected, 0.7 % rule fallbacks.
- **Bids from the table** (`--bid-from-table`, `9394fd8`): each bid must be one of the drone's own route times. Every
  bid was then one of the table's numbers, but the drones flew almost every leg at 8 m/s; fast routes cross more of
  the map, so more routes were refused for a teammate, and the drone held. **85095: MET but the weakest full run**:
  878 visits, the longest wait 1,406 s, 45.0 % corrected, 722 holds.
- **85035**, the first flight of this setting, was lost to hardware: gpu01's GPU2 failed at 13:41, three servers
  reloaded on the CPU, their asks timed out and three drones stopped (NOT MET). 85095 re-flew it on gpu02.

## The refusal note

`--refusal-options` (`6076df6`): when a go_to is refused because it would come too near a teammate, the correction
says what *is* clear for the same place when the next answer is acted on: at which speeds, at the usual heights or
at which layer. Facts only; the choice stays the model's.

**85055: MET, 1,361 visits, the most of any run that pays the model's thinking time.** With the note the drones used 5 and 3 m/s again (240 and 28
legs). When a clear way was offered they flew it 95 times and held 51. But "nothing to P is clear at any speed or
height" was told 316 times, and that led to the next finding.

## Phantom bookings

Before every ask the code worked out the rule's own choice, as a fallback. That check reserved the rule's route on
the team board. The model then chose something else, or held, and the reservation stayed: a drone holding in place
never posted a new status, so nothing cleared it. Teammates were kept away from a route nobody was flying. 139 of
85055's 316 "nothing clear" refusals blamed a teammate standing still more than 10 m from the straight path.

The fix, `--book-flown-only` (`b74b966`): the rule's choice is worked out quietly, and a reservation left after a
step that flies nothing is dropped. Only a route that will be flown stays reserved.

- **85107** (85055's setting plus the fix) was hit by the same gpu01 card again (~21:00): Drone2 stopped at 1,218 s
  and Drone1 at 6,440 s, so its later numbers are from fewer drones. Over the first 1,100 s, with all four up:

  | First 1,100 s | Corrected | Holds | "Nothing clear" blaming a still teammate |
  |---|---|---|---|
  | 85055, with the bug | 44.7 % | 48 | 39 |
  | 85107, fixed | **15.6 %** | **19** | **5** |

## Short runs

A four-hour patrol takes about five hours to fly; its first 6,000 s already show how a change does. `--stop-at-s`
(`f825cd4`) stops the patrol there and judges the stretch flown (visits and longest wait to the cut, answers,
lowest battery); the full patrol's MET does not apply. **85145** flew 84920's setting plus the fix, and **85151**
85107's again (85055's setting plus the fix) on gpu02, both cut at 6,000 s:

| First 6,000 s | Visits | Longest wait | Corrected | Fallbacks | Holds | Lowest battery |
|---|---|---|---|---|---|---|
| 84920, arrival bids, with the bug | 459 | 753 s | 24.0 % | 0.3 % | 156 | 21.3 % |
| 85145, arrival bids, fixed | 532 | 1,114 s | 17.0 % | 0.7 % | 112 | 21.4 % |
| 85055, refusal note, with the bug | 540 | 1,181 s | 36.2 % | 5.5 % | 167 | 21.4 % |
| 85095, table bids only, with the bug | 380 | 722 s | 43.4 % | 1.5 % | 292 | 21.2 % |
| **85151, refusal note, fixed** | **772** | 911 s | 19.8 % | 3.5 % | **75** | 20.7 % |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../figures/first6000-dark.svg">
  <img alt="Team visits in the first 6,000 s of the five settings" src="../figures/first6000-light.svg" width="100%">
</picture>

- **The fix helps either setting**: more visits and fewer corrections and holds than the same setting with the bug.
- **With the refusal note it helps most.** The note and the fix each gave 530-540 visits; together, 772 -- 43 %
  more than any other setting -- with half the holds, and the longest wait down from 1,181 s to 911 s. Its cost:
  rule fallbacks of 3.5 % against under 1 % with arrival bids, and the tightest battery margin (20.66 %, above the
  20 % reserve, within the 20.3-21.3 % of every MET run since v20).
- One run each, so a few percent is not a measured effect; a 43 % lead in visits is not one of those. 85151's
  setting (refusal note, booking fix) is the one carried forward: to the other towns, and to the live runs.

---

[< 7. Layers, bids and the last fixes](07-layers-bids-and-the-last-fixes.md) · [Account](../README.md) · [9. Six towns, live teams and the car >](09-live-teams-and-the-car.md)
