# 6. Cutting the wasted asks

*2026-11-25 to 11-26.* Telling the model which routes are blocked, the prompt's order, a wait tool, shared plans, cruising layers and the opening agreement (v18).

[< 5. Four-hour team patrols](05-four-hour-team-patrols.md) · [Account](../README.md) · [7. Layers, bids and the last fixes >](07-layers-bids-and-the-last-fixes.md)

---

## Cutting the wasted asks: telling the model which routes are blocked; the prompt's order (2026-11-25)

In the v16 set 39 % of the model's choices needed a second answer, 88 % of them a go_to refused by the team's route
check, and the retry was a hold almost every time. Two changes were flown against 83256 (v16, start 0, a server per
drone, thinking 10 s), each alone (`results/nav-team-mock-20261125-*`):

| | 83256 baseline | 84169 `--show-blocked` | 84194 `--prompt-order static-first` |
|---|---|---|---|
| Verdict, lowest battery | MET, 20.35 % | MET, 20.47 % | MET, 20.65 % |
| Team visits | 716 | **792 (+11 %)** | 605 (-15 %) |
| Longest a place waited | 1,008 s | **932 s** | **2,302 s** |
| Second answers | 524 (40 %) | **419 (32 %)** | 519 (42 %) |
| Rule fallbacks | 3 | 3 | **27** |
| Holds chosen | 527 | **415** | 528 |
| Median answer; wall time | 10.4 s; 2.38 h | 11.0 s; 2.49 h | **8.0 s; 1.80 h** |

- **`--show-blocked` helps**: each place's route says, by speed, whether the team's check would refuse it now
  (`blocked_now`). Fewer second answers and holds, more visits, shorter waits. Of the 419 second answers left, 295
  were for a route shown clear that was refused when the answer came 10 s later (teammates had moved or reserved
  meanwhile); 112 were the model choosing a route shown blocked. Next: check the routes as they will be when the
  answer arrives.
- **The prompt's order matters.** Replayed (job 84171), the same facts with the unchanging parts first made each
  answer 24 % faster (the server reuses the prompt's start) but changed a third of the choices; flown, the decisions
  were worse: fewer visits, a place left 38 min, nine times the fallbacks. Kept sorted. The speed only shortens the
  wall time: the mission pays a fixed 10 s per answer either way.

## Blocked routes as of the answer, v18, and cruising layers (2026-11-26)

All flown on start 0, a server per drone, thinking 10 s, `--show-blocked` (`results/nav-team-mock-20261126-*`):

| | 84356 `--blocked-at answer` | 84369 + `--wait-tool` | 84390 + `--share-plans` | 84508 v18 + `--agree --layers` | 84550 v18 + `--layers` |
|---|---|---|---|---|---|
| Verdict, lowest battery | MET, 20.5 % | **NOT MET**, 20.0 % | MET, 20.5 % | MET, 20.9 % | MET, **21.1 %** |
| Team visits | 805 | 784 | 773 | **905** | 886 |
| Longest a place waited | 850 s | 1,020 s | 837 s | 1,631 s | **730 s** |
| Second answers | 451 (34 %) | 428 (33 %) | 495 (37 %) | **285 (22 %)** | 337 (26 %) |
| Rule fallbacks | 12 | 11 | **4** | 5 | 8 |
| Holds chosen | 442 | 424 | 488 | **288** | 330 |
| Median answer; wall time | 11.0 s; 2.56 h | 11.0 s; 2.52 h | 11.3 s; 2.57 h | 13.1 s; 3.01 h | 11.7 s; 2.73 h |

- **Blocked as of the answer** (84356): routes are checked as they will be when the answer arrives (the
  thinking time ahead). More visits and a shorter worst wait than `--show-blocked` alone (84169: 792, 932 s).
- **A wait-until-clear tool** (84369) did not help, and its miss was a trip home that met four traffic holds,
  more than the guardian's margin kept (v16: two). **Freeze v18** keeps four waits in hand
  (`TRAFFIC_WAITS = 4`, 50 s at hold 10 s and thinking 10 s).
- **Shared plans** (84390) changed little and raised the second answers.
- **Cruising layers** (`--layers`, 28 m and 38 m): a drone may climb straight up to a layer and cruise there, and
  the route check is 3D, so two drones share a street at different heights. Flown alone (84550) it gave the best run so
  far: +10 % visits, the shortest worst wait yet (730 s), a quarter fewer holds, and the widest battery margin. The
  model chose a layer on 614 of 907 flights.
- **The opening agreement** (`--agree`, with layers, 84508): each drone claims places and a layer before take-off.
  Fewest second answers and holds, most visits, but lopsided: the first two drones claimed all eight places, the
  other two claimed places not on the patrol, then settled on P01/P07 with P09 or P10. P12 and P13 were left to
  Drone2 alone and waited up to 27 min. No claim was changed in four hours. `ed75374` gives the opening the team's
  size, the places, who has claimed and who is still to claim, and tells a drone back when its claim names places
  that are not to be watched; it is not flown yet.
- Next: layers alone on starts 1-3 (below).


---

[< 5. Four-hour team patrols](05-four-hour-team-patrols.md) · [Account](../README.md) · [7. Layers, bids and the last fixes >](07-layers-bids-and-the-last-fixes.md)
