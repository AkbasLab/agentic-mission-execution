# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-17T00:02:14, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 12 | 3 | 3 | 2 | 4 | 504 |
| P02 | 12 | 3 | 3 | 2 | 4 | 504 |
| P05 | 12 | 3 | 3 | 3 | 3 | 473 |
| P07 | 17 | 3 | 5 | 4 | 5 | 366 |
| P09 | 12 | 4 | 1 | 3 | 4 | 531 |
| P10 | 20 | 4 | 5 | 5 | 6 | 366 |
| P12 | 15 | 3 | 3 | 5 | 4 | 532 |
| P13 | 11 | 4 | 0 | 5 | 2 | 568 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 3282 | 31.0 | 1 | 145 | 0 | 0 | 145 | 23 at 5 m/s, 5 at 8 m/s |
| Drone2 | 2940 | 32.5 | 1 | 151 | 0 | 0 | 150 | 21 at 5 m/s, 3 at 8 m/s |
| Drone3 | 3421 | 29.8 | 1 | 81 | 0 | 0 | 80 | 19 at 5 m/s, 11 at 8 m/s |
| Drone4 | 3788 | 31.7 | 1 | 136 | 0 | 0 | 135 | 23 at 5 m/s, 9 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 6 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 2271. Drones in the air are routed 10 m apart.

## What was said (510 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone1 | team | Drone1 heading to P01 |
| 6 | Drone2 | team | Drone2 waiting for Drone3 to clear |
| 6 | Drone3 | team | Drone3 waiting for Drone4 to clear |
| 6 | Drone4 | team | Drone4 heading to P05 |
| 16 | Drone2 | team | Drone2 waiting for Drone1 to clear |
| 16 | Drone3 | team | Drone3 waiting for Drone1 to clear |
| 26 | Drone2 | team | Drone2 waiting for Drone3 to clear |
| 26 | Drone3 | team | Drone3 waiting for Drone4 to clear |
| 35 | Drone4 | team | Drone4 heading to P07 |
| 36 | Drone2 | team | Drone2 waiting for Drone1 to clear P01 |
| 46 | Drone1 | team | Drone1 heading to P02 |
| 46 | Drone2 | team | Drone2 waiting for Drone3 to clear |
| 48 | Drone4 | team | Drone4 heading to P10 |
| 56 | Drone2 | team | Drone2 heading to P01 |
| 56 | Drone3 | team | Drone3 heading to P05 |
| 66 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone3 |
| 66 | Drone4 | team | Drone4 heading to P12 |
| 79 | Drone4 | team | Drone4 heading to P13 |
| 86 | Drone3 | team | Drone3 heading to P07 |
| 96 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone3 |
| 96 | Drone2 | team | Drone2 waiting for Drone1 to clear P02 |
| 99 | Drone3 | team | Drone3 heading to P10 |
| 106 | Drone2 | team | Drone2 waiting for Drone1 to clear P02 |
| 111 | Drone4 | team | Drone4 heading to P09 |
| 116 | Drone2 | team | Drone2 waiting for Drone4 to clear P09 |
| 117 | Drone3 | team | Drone3 heading to P12 |
| 119 | Drone4 | team | Drone4 holding at P09 to avoid collision |
| 126 | Drone1 | team | Drone1 heading to P05 |
| 126 | Drone2 | team | Drone2 waiting for Drone1 to clear |
| 129 | Drone3 | team | Drone3 heading to P13 |
| 129 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone2 |
| 136 | Drone2 | team | Drone2 heading to P02 |
| 139 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone2 |
| 149 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone2 |
| 156 | Drone2 | team | Drone2 waiting for Drone1 to clear P05 |
| 159 | Drone4 | team | Drone4 heading to P01 |
| 161 | Drone3 | team | Drone3 waiting for Drone4 to clear |
| 163 | Drone1 | team | Drone1 heading to P07 |
| 166 | Drone2 | team | Drone2 waiting for Drone1 to clear P07 |
| 171 | Drone3 | team | Drone3 heading to P09 |
| 176 | Drone1 | team | Drone1 heading to P10 |
| 176 | Drone2 | team | Drone2 waiting for Drone3 to clear P09 |
| 180 | Drone3 | team | Drone3 waiting for Drone4 to clear P01 |
| 190 | Drone3 | team | Drone3 waiting for Drone4 to clear P01 |
| 194 | Drone1 | team | Drone1 heading to P12 |
| 200 | Drone3 | team | Drone3 waiting for Drone4 to clear P01 |
| 201 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone2 |
| 206 | Drone2 | team | Drone2 heading to P05 |
| 206 | Drone1 | team | Drone1 heading to P13 |
| 210 | Drone3 | team | Drone3 waiting for Drone4 to clear P01 |
| 211 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone2 |
| 220 | Drone3 | team | Drone3 heading to P10 |
| 221 | Drone4 | team | Drone4 heading to P02 |
| 238 | Drone1 | team | Drone1 heading to P09 |
| 241 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone2 |
| 244 | Drone2 | team | Drone2 heading to P07 |
| 245 | Drone3 | team | Drone3 waiting for Drone2 to clear P07 |
| 247 | Drone1 | team | Drone1 heading to P01 |
| 251 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone2 |
| 257 | Drone2 | team | Drone2 waiting for Drone3 to clear P10 |
| 261 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone2 |
| 265 | Drone3 | team | Drone3 waiting for Drone2 to clear P07 |
| 267 | Drone2 | team | Drone2 waiting for Drone3 to clear P10 |
| 271 | Drone4 | team | Drone4 heading to P13 |
| 275 | Drone3 | team | Drone3 waiting for Drone2 to clear P07 |
| 277 | Drone2 | team | Drone2 waiting for Drone3 to clear P10 |
| 285 | Drone3 | team | Drone3 heading to P12 |
| 287 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P10 |
| 289 | Drone1 | team | Drone1 heading to P02 |
| 297 | Drone2 | team | Drone2 heading to P10 |
| 297 | Drone3 | team | Drone3 waiting for Drone4 to clear the route to P13 |
| 304 | Drone4 | team | Drone4 heading to P09 |
| 309 | Drone1 | team | Drone1 heading to P05 |
| 312 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone2 |
| 315 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P12 |
| 325 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P12 |
| 327 | Drone3 | team | Drone3 heading to P13 |
| 335 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P12 |
| 342 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone2 |
| 345 | Drone2 | team | Drone2 heading to P12 |
| 346 | Drone1 | team | Drone1 heading to P07 |
| 352 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone2 |
| 357 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P13 |
| 359 | Drone3 | team | Drone3 waiting for safe route to P01 |
| 360 | Drone1 | team | Drone1 heading to P10 |
| 362 | Drone4 | team | Drone4 heading to P01 |
| 367 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P13 |
| 369 | Drone3 | team | Drone3 waiting for safe route to P01 |
| 377 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P13 |
| 378 | Drone1 | team | Drone1 heading to P09 |
| 379 | Drone3 | team | Drone3 waiting for safe route to P09 |
| 387 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 397 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 402 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone4 |
| 404 | Drone4 | team | Drone4 heading to P02 |
| 407 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 409 | Drone3 | team | Drone3 waiting for safe route to P02 |
| 412 | Drone1 | team | Drone1 heading to P10 instead of P13, due to Drone3 |
| 417 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 424 | Drone4 | team | Drone4 heading to P05 |
| 427 | Drone2 | team | Drone2 waiting for safe route to P10 |
| 437 | Drone2 | team | Drone2 waiting for safe route to P10 |
| 438 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone2 |
| 439 | Drone3 | team | Drone3 heading to P09 |
| 447 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 448 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone2 |
| 448 | Drone3 | team | Drone3 heading to P13 |
| 456 | Drone3 | team | Drone3 heading to P01 |
| 457 | Drone2 | team | Drone2 heading to P07 |
| 458 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone2 |
| 462 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone2 |
| 468 | Drone1 | team | Drone1 heading to P12 |
| 470 | Drone2 | team | Drone2 waiting for safe route to P10 |
| 480 | Drone2 | team | Drone2 heading to P10 |
| 480 | Drone1 | team | Drone1 heading to P13 |
| 491 | Drone2 | team | Drone2 heading to P09 |
| 492 | Drone4 | team | Drone4 heading to P07 |
| 505 | Drone4 | team | Drone4 heading to P10 |
| 507 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 507 | Drone3 | team | Drone3 heading to P02 |
| 512 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 517 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 522 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 523 | Drone4 | team | Drone4 heading to P12 |
| 527 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 527 | Drone3 | team | Drone3 heading to P05 |
| 532 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 535 | Drone4 | team | Drone4 heading to P10 instead of P13 due to collision avoidance |
| 537 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 542 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 547 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 548 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone1 at P13 |
| 552 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 557 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 558 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone2 at P09 |
| 562 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 564 | Drone3 | team | Drone3 heading to P07 |
| 567 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 568 | Drone4 | team | Drone4 heading to P01 |
| 572 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 577 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 577 | Drone3 | team | Drone3 waiting for safe route to P10 |
| 582 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 587 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 592 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 597 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 602 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 607 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 607 | Drone3 | team | Drone3 heading to P10 |
| 608 | Drone4 | team | Drone4 heading to P02 |
| 612 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 617 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 622 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 625 | Drone3 | team | Drone3 heading to P12 |
| 627 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 628 | Drone4 | team | Drone4 heading to P05 |
| 632 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 637 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 638 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 642 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 647 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 652 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 657 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 662 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 665 | Drone4 | team | Drone4 heading to P07 |
| 667 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 668 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 672 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 677 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 678 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 at P09 |
| 682 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 687 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 688 | Drone4 | team | Drone4 heading to P10 |
| 692 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 697 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 698 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 702 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 706 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone3 at P12 |
| 707 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 712 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 716 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone2 at P09 |
| 717 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 722 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 726 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone3 at P12 |
| 727 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 728 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 732 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 736 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone3 at P12 |
| 737 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 742 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 746 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone3 at P12 |
| 747 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 752 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 756 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone3 at P12 |
| 757 | Drone2 | team | Drone2 waiting for safe route to P13 |
| 758 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 762 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
| 766 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone3 at P12 |
| 767 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 at P13 |
| 772 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 at P09 |
... and 310 more, in the record.

The model was asked 909 times: 7116.2 s in all, median 9.68 s, longest 12.48 s; 5297696 tokens, the largest single choice 11848. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

2074 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.9 m in the air, all landed on their pads.
