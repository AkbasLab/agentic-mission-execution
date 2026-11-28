# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-16T23:24:15, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone2 at 0.63 s, Drone4 at 1.85 s, Drone1 at 3.12 s, Drone3 at 3.33 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 13 | 3 | 2 | 4 | 4 | 906 |
| P02 | 13 | 3 | 2 | 4 | 4 | 907 |
| P05 | 13 | 3 | 2 | 4 | 4 | 897 |
| P07 | 21 | 3 | 4 | 7 | 7 | 393 |
| P09 | 12 | 3 | 3 | 3 | 3 | 958 |
| P10 | 21 | 4 | 4 | 7 | 6 | 307 |
| P12 | 18 | 4 | 4 | 6 | 4 | 405 |
| P13 | 13 | 4 | 3 | 3 | 3 | 971 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 3735 | 28.5 | 1 | 141 | 0 | 0 | 140 | 28 at 5 m/s |
| Drone2 | 3225 | 33.8 | 1 | 134 | 0 | 0 | 133 | 24 at 5 m/s, 1 at 8 m/s |
| Drone3 | 4404 | 27.5 | 1 | 154 | 0 | 0 | 153 | 6 at 5 m/s, 33 at 8 m/s |
| Drone4 | 4512 | 25.5 | 1 | 127 | 0 | 0 | 127 | 34 at 5 m/s, 2 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone2 and Drone3, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 2473. Drones in the air are routed 10 m apart.

## What was said (553 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone2 | team | Drone2 heading to P01 |
| 8 | Drone4 | team | Drone4 heading to P05 |
| 9 | Drone3 | team | Drone3 waiting for Drone4 to pass |
| 14 | Drone1 | team | Drone1 waiting for Drone2 to pass |
| 24 | Drone1 | team | Drone1 waiting for Drone2 to pass |
| 34 | Drone1 | team | Drone1 waiting for Drone2 to pass |
| 37 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 43 | Drone3 | team | Drone3 heading to P10 |
| 44 | Drone1 | team | Drone1 waiting for Drone2 to pass |
| 47 | Drone2 | team | Drone2 heading to P02 |
| 52 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 54 | Drone1 | team | Drone1 waiting for Drone2 to pass |
| 54 | Drone3 | team | Drone3 heading to P12 |
| 62 | Drone4 | team | Drone4 heading to P07 |
| 62 | Drone3 | team | Drone3 heading to P13 |
| 64 | Drone1 | team | Drone1 heading to P01 |
| 67 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 75 | Drone4 | team | Drone4 heading to P10 |
| 77 | Drone2 | team | Drone2 heading to P05 |
| 82 | Drone3 | team | Drone3 heading to P09 |
| 88 | Drone3 | team | Drone3 waiting for Drone1 to pass |
| 93 | Drone4 | team | Drone4 heading to P12 |
| 104 | Drone1 | team | Drone1 heading to P02 |
| 105 | Drone4 | team | Drone4 heading to P13 |
| 114 | Drone2 | team | Drone2 heading to P07 |
| 118 | Drone3 | team | Drone3 waiting for Drone1 to pass |
| 124 | Drone1 | team | Drone1 waiting for Drone2 to pass |
| 127 | Drone2 | team | Drone2 heading to P10 |
| 128 | Drone3 | team | Drone3 heading to P01 |
| 134 | Drone1 | team | Drone1 waiting for Drone3 to pass |
| 137 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 144 | Drone1 | team | Drone1 heading to P05 |
| 145 | Drone2 | team | Drone2 heading to P12 |
| 147 | Drone4 | team | Drone4 heading to P09 |
| 154 | Drone3 | team | Drone3 heading to P02 |
| 156 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 158 | Drone2 | team | Drone2 heading to P13 |
| 166 | Drone4 | team | Drone4 heading to P01 |
| 166 | Drone3 | team | Drone3 waiting for Drone1 to pass |
| 176 | Drone3 | team | Drone3 waiting for Drone1 to pass |
| 181 | Drone1 | team | Drone1 heading to P07 |
| 186 | Drone3 | team | Drone3 waiting for Drone1 to pass |
| 190 | Drone2 | team | Drone2 heading to P09 |
| 194 | Drone1 | team | Drone1 heading to P10 |
| 198 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 208 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 208 | Drone2 | team | Drone2 heading to P13 |
| 212 | Drone1 | team | Drone1 heading to P12 |
| 216 | Drone3 | team | Drone3 heading to P05 |
| 217 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 218 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 225 | Drone1 | team | Drone1 waiting for Drone2 to move from P13 |
| 227 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 228 | Drone4 | team | Drone4 heading to P02 |
| 235 | Drone1 | team | Drone1 waiting for Drone2 to move from P13 |
| 237 | Drone2 | team | Drone2 heading to P07 |
| 240 | Drone3 | team | Drone3 waiting for Drone2 to pass |
| 245 | Drone1 | team | Drone1 waiting for Drone2 to move |
| 248 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 255 | Drone1 | team | Drone1 heading to P09 |
| 258 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 268 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 270 | Drone3 | team | Drone3 waiting for Drone2 to pass |
| 278 | Drone2 | team | Drone2 heading to P10 |
| 278 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 280 | Drone3 | team | Drone3 waiting for Drone2 to pass |
| 290 | Drone3 | team | Drone3 heading to P07 |
| 290 | Drone1 | team | Drone1 heading to P13 |
| 296 | Drone2 | team | Drone2 heading to P12 |
| 298 | Drone3 | team | Drone3 waiting for Drone2 to pass |
| 299 | Drone1 | team | Drone1 heading to P01 |
| 308 | Drone3 | team | Drone3 heading to P10 |
| 308 | Drone4 | team | Drone4 heading to P09 |
| 308 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 319 | Drone3 | team | Drone3 waiting for safe route to P12 |
| 329 | Drone3 | team | Drone3 heading to P12 |
| 333 | Drone4 | team | Drone4 heading to P13 |
| 337 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 338 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 341 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 349 | Drone1 | team | Drone1 heading to P02 |
| 351 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 361 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 367 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 368 | Drone2 | team | Drone2 heading to P01 |
| 369 | Drone1 | team | Drone1 waiting for safe route to P05 |
| 371 | Drone4 | team | Drone4 heading to P07 |
| 377 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 379 | Drone1 | team | Drone1 heading to P05 |
| 387 | Drone3 | team | Drone3 heading to P13 |
| 398 | Drone2 | team | Drone2 heading to P02 |
| 407 | Drone3 | team | Drone3 heading to P09 |
| 412 | Drone4 | team | Drone4 heading to P10 |
| 413 | Drone3 | team | Drone3 waiting for safe route to P01 |
| 417 | Drone1 | team | Drone1 waiting for safe route to P07 |
| 418 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 423 | Drone3 | team | Drone3 heading to P01 |
| 427 | Drone1 | team | Drone1 heading to P07 |
| 428 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 430 | Drone4 | team | Drone4 heading to P12 |
| 438 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 440 | Drone1 | team | Drone1 waiting for safe route to P10 |
| 443 | Drone4 | team | Drone4 heading to P13 |
| 448 | Drone2 | team | Drone2 heading to P09 |
| 449 | Drone3 | team | Drone3 waiting for safe route to P02 |
| 450 | Drone1 | team | Drone1 heading to P10 |
| 459 | Drone3 | team | Drone3 heading to P02 |
| 468 | Drone1 | team | Drone1 heading to P12 |
| 471 | Drone3 | team | Drone3 heading to P05 |
| 473 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 475 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 480 | Drone1 | team | Drone1 waiting for safe route to P13 |
| 483 | Drone2 | team | Drone2 heading to P10 |
| 485 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 490 | Drone1 | team | Drone1 waiting for safe route to P13 |
| 495 | Drone3 | team | Drone3 heading to P07 |
| 495 | Drone4 | team | Drone4 heading to P01 |
| 500 | Drone1 | team | Drone1 waiting for safe route to P13 |
| 503 | Drone3 | team | Drone3 waiting for safe route to P10 |
| 508 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 510 | Drone1 | team | Drone1 heading to P13 |
| 518 | Drone3 | team | Drone3 waiting for safe route to P10 |
| 518 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 528 | Drone3 | team | Drone3 waiting for safe route to P10 |
| 528 | Drone2 | team | Drone2 heading to P12 |
| 538 | Drone3 | team | Drone3 waiting for safe route to P10 |
| 541 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 542 | Drone1 | team | Drone1 heading to P09 |
| 545 | Drone4 | team | Drone4 heading to P02 |
| 548 | Drone3 | team | Drone3 heading to P10 |
| 551 | Drone1 | team | Drone1 waiting for safe route to P01 |
| 551 | Drone2 | team | Drone2 heading to P13 |
| 559 | Drone3 | team | Drone3 waiting for safe route to P12 |
| 561 | Drone1 | team | Drone1 waiting for safe route to P01 |
| 565 | Drone4 | team | Drone4 heading to P05 |
| 569 | Drone3 | team | Drone3 heading to P12 |
| 571 | Drone1 | team | Drone1 waiting for safe route to P10 |
| 577 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 581 | Drone1 | team | Drone1 heading to P10 |
| 583 | Drone2 | team | Drone2 heading to P07 |
| 587 | Drone3 | team | Drone3 heading to P01 |
| 603 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 606 | Drone1 | team | Drone1 waiting for safe route to P07 |
| 619 | Drone3 | team | Drone3 heading to P02 |
| 624 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 626 | Drone1 | team | Drone1 heading to P12 |
| 632 | Drone3 | team | Drone3 waiting for safe route to P05 |
| 633 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 634 | Drone2 | team | Drone2 heading to P09 |
| 638 | Drone1 | team | Drone1 heading to P13 |
| 642 | Drone3 | team | Drone3 waiting for safe route to P05 |
| 643 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 652 | Drone3 | team | Drone3 waiting for safe route to P05 |
| 653 | Drone4 | team | Drone4 heading to P07 |
| 662 | Drone3 | team | Drone3 waiting for safe route to P05 |
| 666 | Drone4 | team | Drone4 heading to P10 |
| 670 | Drone1 | team | Drone1 waiting for safe route to P01 |
| 672 | Drone3 | team | Drone3 heading to P05 |
| 675 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 680 | Drone1 | team | Drone1 waiting for safe route to P01 |
| 684 | Drone4 | team | Drone4 heading to P01 |
| 690 | Drone1 | team | Drone1 waiting for safe route to P01 |
| 695 | Drone3 | team | Drone3 heading to P07 |
| 700 | Drone1 | team | Drone1 waiting for safe route to P01 |
| 703 | Drone3 | team | Drone3 waiting for safe route to P09 |
| 705 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 710 | Drone1 | team | Drone1 waiting for safe route to P09 |
| 713 | Drone3 | team | Drone3 heading to P10 |
| 715 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 720 | Drone1 | team | Drone1 waiting for safe route to P09 |
| 724 | Drone4 | team | Drone4 heading to P02 |
| 725 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 725 | Drone3 | team | Drone3 heading to P12 |
| 730 | Drone1 | team | Drone1 waiting for safe route to P09 |
| 733 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 735 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 740 | Drone1 | team | Drone1 waiting for safe route to P09 |
| 743 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 744 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P09 |
| 745 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P13 |
| 750 | Drone1 | team | Drone1 waiting for safe route to P09 |
| 753 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 754 | Drone4 | team | Drone4 heading to P05 |
| 755 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P13 |
| 760 | Drone1 | team | Drone1 waiting for safe route to P09 |
| 763 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 765 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P13 |
| 770 | Drone1 | team | Drone1 waiting for safe route to P09 |
| 773 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 775 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P13 |
| 780 | Drone1 | team | Drone1 waiting for safe route to P09 |
| 783 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 785 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P13 |
| 790 | Drone1 | team | Drone1 waiting for safe route to P09 |
| 791 | Drone4 | team | Drone4 heading to P07 |
| 793 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 795 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P13 |
| 800 | Drone1 | team | Drone1 waiting for safe route to P09 |
| 803 | Drone3 | team | Drone3 waiting for safe route to P13 |
| 804 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P09 |
... and 353 more, in the record.

The model was asked 982 times: 7646.2 s in all, median 9.94 s, longest 12.98 s; 5715042 tokens, the largest single choice 11860. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

2077 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
