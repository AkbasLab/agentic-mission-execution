# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-18T00:48:43, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone2 at 0.63 s, Drone4 at 1.85 s, Drone1 at 3.12 s, Drone3 at 3.33 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 31 | 8 | 8 | 10 | 5 | 142 |
| P02 | 30 | 8 | 6 | 10 | 6 | 124 |
| P05 | 24 | 4 | 5 | 9 | 6 | 130 |
| P07 | 39 | 7 | 9 | 13 | 10 | 116 |
| P09 | 34 | 7 | 8 | 11 | 8 | 133 |
| P10 | 36 | 7 | 10 | 10 | 9 | 119 |
| P12 | 24 | 2 | 7 | 8 | 7 | 156 |
| P13 | 23 | 5 | 4 | 7 | 7 | 179 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 6251 | 20.9 | 1 | 94 | 1 | 0 | 94 | 49 at 5 m/s |
| Drone2 | 7199 | 20.1 | 1 | 81 | 1 | 0 | 81 | 59 at 5 m/s |
| Drone3 | 9837 | 20.1 | 3 | 118 | 2 | 0 | 117 | 10 at 5 m/s, 68 at 8 m/s |
| Drone4 | 6506 | 21.9 | 1 | 94 | 1 | 0 | 94 | 56 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone2 and Drone3, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1671. Drones in the air are routed 10 m apart.

## What was said (386 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone2 | team | Drone2 heading to P01 |
| 8 | Drone4 | team | Drone4 heading to P05 |
| 9 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 9 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 19 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 19 | Drone3 | team | Drone3 heading to P07 |
| 29 | Drone1 | team | Drone1 heading to P02 |
| 37 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 43 | Drone3 | team | Drone3 heading to P10 |
| 47 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 52 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 54 | Drone3 | team | Drone3 heading to P12 |
| 62 | Drone4 | team | Drone4 heading to P07 |
| 62 | Drone3 | team | Drone3 heading to P13 |
| 75 | Drone4 | team | Drone4 heading to P10 |
| 77 | Drone2 | team | Drone2 heading to P05 |
| 82 | Drone3 | team | Drone3 heading to P09 |
| 88 | Drone3 | team | Drone3 heading to P01 |
| 89 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 93 | Drone4 | team | Drone4 heading to P12 |
| 99 | Drone1 | team | Drone1 heading to P09 |
| 105 | Drone4 | team | Drone4 heading to P13 |
| 107 | Drone2 | team | Drone2 heading to P07 |
| 114 | Drone3 | team | Drone3 heading to P02 |
| 120 | Drone2 | team | Drone2 heading to P10 |
| 124 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 126 | Drone3 | team | Drone3 heading to P05 |
| 137 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 138 | Drone2 | team | Drone2 heading to P07 |
| 144 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 147 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 150 | Drone3 | team | Drone3 holding to avoid Drone2 at P07 |
| 154 | Drone1 | team | Drone1 holding to avoid Drone4 at P13 |
| 156 | Drone2 | team | Drone2 heading to P10 |
| 157 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 160 | Drone3 | team | Drone3 holding to avoid Drone2 at P07 |
| 164 | Drone1 | team | Drone1 holding to avoid Drone4 at P13 |
| 167 | Drone4 | team | Drone4 holding to avoid Drone1 at P09 |
| 170 | Drone3 | team | Drone3 heading to P07 |
| 174 | Drone1 | team | Drone1 holding to avoid Drone4 at P13 |
| 174 | Drone2 | team | Drone2 heading to P12 |
| 177 | Drone4 | team | Drone4 holding to avoid Drone1 at P09 |
| 178 | Drone3 | team | Drone3 holding to avoid Drone2 at P10 |
| 184 | Drone1 | team | Drone1 holding to avoid Drone4 at P13 |
| 186 | Drone2 | team | Drone2 holding to avoid Drone4 at P13 |
| 187 | Drone4 | team | Drone4 holding to avoid Drone1 at P09 |
| 188 | Drone3 | team | Drone3 heading to P10 |
| 194 | Drone1 | team | Drone1 holding to avoid Drone4 at P13 |
| 196 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 197 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 199 | Drone3 | team | Drone3 heading to P07 |
| 204 | Drone1 | team | Drone1 holding to avoid Drone4 at P13 |
| 206 | Drone2 | team | Drone2 heading to P01 |
| 207 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P09 |
| 211 | Drone3 | team | Drone3 holding to avoid Drone2 at P10 |
| 214 | Drone1 | team | Drone1 heading to P10 |
| 217 | Drone4 | team | Drone4 heading to P02 |
| 221 | Drone3 | team | Drone3 holding to avoid Drone1 at P10 |
| 231 | Drone3 | team | Drone3 heading to P05 |
| 239 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 239 | Drone3 | team | Drone3 heading to P07 |
| 247 | Drone3 | team | Drone3 heading to P09 |
| 249 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 250 | Drone4 | team | Drone4 heading to P05 |
| 257 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 259 | Drone1 | team | Drone1 heading to P07 |
| 267 | Drone2 | team | Drone2 heading to P02 |
| 272 | Drone3 | team | Drone3 heading to P10 |
| 277 | Drone1 | team | Drone1 holding to avoid Drone3 at P10 |
| 287 | Drone2 | team | Drone2 heading to P09 |
| 287 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P07 |
| 288 | Drone3 | team | Drone3 heading to P12 |
| 296 | Drone3 | team | Drone3 heading to P13 |
| 297 | Drone1 | team | Drone1 holding to avoid Drone3 at P12 |
| 297 | Drone4 | team | Drone4 heading to P01 |
| 307 | Drone1 | team | Drone1 heading to P10 |
| 312 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P13 |
| 316 | Drone3 | team | Drone3 heading to P12 |
| 322 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P13 |
| 325 | Drone1 | team | Drone1 heading to P07 |
| 327 | Drone4 | team | Drone4 heading to P02 |
| 332 | Drone2 | team | Drone2 heading to P13 |
| 336 | Drone3 | team | Drone3 heading to P10 |
| 340 | Drone2 | team | Drone2 heading to P09 |
| 343 | Drone1 | team | Drone1 holding to avoid Drone3 at P12 |
| 344 | Drone3 | team | Drone3 heading to P01 |
| 347 | Drone4 | team | Drone4 heading to P05 |
| 349 | Drone2 | team | Drone2 heading to P13 |
| 353 | Drone1 | team | Drone1 holding to avoid Drone3 at P10 |
| 357 | Drone2 | team | Drone2 heading to P09 |
| 363 | Drone1 | team | Drone1 heading to P10 |
| 366 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P10 |
| 369 | Drone3 | team | Drone3 heading to P02 |
| 376 | Drone2 | team | Drone2 heading to P07 |
| 381 | Drone1 | team | Drone1 heading to P12 |
| 381 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 385 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P07 |
| 391 | Drone3 | team | Drone3 heading to P01 |
| 393 | Drone1 | team | Drone1 heading to P13 |
| 395 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P07 |
| 404 | Drone3 | team | Drone3 heading to P02 |
| 416 | Drone2 | team | Drone2 heading to P10 |
| 416 | Drone3 | team | Drone3 heading to P09 |
| 425 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P07 |
| 425 | Drone1 | team | Drone1 holding to avoid Drone3 at P01 |
| 432 | Drone3 | team | Drone3 heading to P01 |
| 434 | Drone2 | team | Drone2 heading to P12 |
| 435 | Drone4 | team | Drone4 heading to P07 |
| 435 | Drone1 | team | Drone1 heading to P02 |
| 446 | Drone2 | team | Drone2 heading to P10 |
| 448 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P10 |
| 458 | Drone3 | team | Drone3 heading to P05 |
| 459 | Drone2 | team | Drone2 heading to P09 |
| 468 | Drone1 | team | Drone1 holding to avoid Drone3 at P01 |
| 477 | Drone3 | team | Drone3 holding to avoid Drone4 at P07 |
| 478 | Drone1 | team | Drone1 heading to P01 |
| 478 | Drone4 | team | Drone4 heading to P10 |
| 484 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 487 | Drone3 | team | Drone3 holding to avoid Drone4 at P07 |
| 494 | Drone2 | team | Drone2 heading to P02 |
| 496 | Drone4 | team | Drone4 heading to P12 |
| 497 | Drone3 | team | Drone3 heading to P07 |
| 498 | Drone1 | team | Drone1 holding to avoid Drone3 at P05 |
| 505 | Drone3 | team | Drone3 holding to avoid Drone4 at P10 |
| 508 | Drone1 | team | Drone1 heading to P05 |
| 508 | Drone4 | team | Drone4 heading to P13 |
| 515 | Drone3 | team | Drone3 heading to P10 |
| 519 | Drone2 | team | Drone2 heading to P01 |
| 527 | Drone3 | team | Drone3 heading to P07 |
| 538 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 538 | Drone3 | team | Drone3 heading to P09 |
| 539 | Drone2 | team | Drone2 heading to P02 |
| 540 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 548 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 550 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 558 | Drone1 | team | Drone1 heading to P07 |
| 559 | Drone2 | team | Drone2 heading to P01 |
| 560 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 564 | Drone3 | team | Drone3 heading to P10 |
| 570 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 571 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P10 |
| 579 | Drone2 | team | Drone2 heading to P02 |
| 579 | Drone3 | team | Drone3 heading to P12 |
| 580 | Drone4 | team | Drone4 heading to P09 |
| 587 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 589 | Drone4 | team | Drone4 heading to P13 |
| 591 | Drone1 | team | Drone1 heading to P10 |
| 597 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P13 |
| 597 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 599 | Drone2 | team | Drone2 heading to P01 |
| 607 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 607 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 609 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 617 | Drone3 | team | Drone3 heading to P07 |
| 617 | Drone4 | team | Drone4 heading to P02 |
| 619 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P12 |
| 619 | Drone2 | team | Drone2 heading to P05 |
| 629 | Drone1 | team | Drone1 heading to P09 |
| 630 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 640 | Drone3 | team | Drone3 heading to P10 |
| 649 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 650 | Drone4 | team | Drone4 heading to P07 |
| 651 | Drone3 | team | Drone3 heading to P12 |
| 654 | Drone1 | team | Drone1 heading to P13 |
| 659 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P07 |
| 659 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P13 |
| 662 | Drone1 | team | Drone1 heading to P01 |
| 679 | Drone3 | team | Drone3 heading to P02 |
| 689 | Drone2 | team | Drone2 heading to P09 |
| 690 | Drone4 | team | Drone4 heading to P10 |
| 708 | Drone4 | team | Drone4 heading to P07 |
| 711 | Drone3 | team | Drone3 heading to P05 |
| 713 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 723 | Drone1 | team | Drone1 heading to P02 |
| 726 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 735 | Drone2 | team | Drone2 heading to P10 |
| 735 | Drone3 | team | Drone3 heading to P01 |
| 736 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 743 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 746 | Drone4 | team | Drone4 heading to P12 |
| 753 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 755 | Drone3 | team | Drone3 heading to P05 |
| 760 | Drone2 | team | Drone2 heading to P07 |
| 763 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 766 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 773 | Drone1 | team | Drone1 heading to P09 |
| 774 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 776 | Drone4 | team | Drone4 heading to P10 |
| 778 | Drone2 | team | Drone2 heading to P13 |
| 784 | Drone3 | team | Drone3 heading to P01 |
| 789 | Drone4 | team | Drone4 heading to P07 |
| 798 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 805 | Drone3 | team | Drone3 heading to P02 |
| 807 | Drone4 | team | Drone4 heading to P05 |
| 817 | Drone3 | team | Drone3 heading to P07 |
| 819 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 820 | Drone4 | team | Drone4 heading to P01 |
| 828 | Drone1 | team | Drone1 heading to P10 |
| 829 | Drone2 | team | Drone2 heading to P12 |
| 843 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
... and 186 more, in the record.

The model was asked 523 times: 4498.3 s in all, median 10.05 s, longest 13.12 s; 3108305 tokens, the largest single choice 12206. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1860 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
