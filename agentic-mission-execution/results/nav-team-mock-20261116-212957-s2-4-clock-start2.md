# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-16T21:29:55, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 13 | 3 | 3 | 3 | 4 | 619 |
| P02 | 13 | 4 | 2 | 3 | 4 | 599 |
| P05 | 10 | 3 | 2 | 2 | 3 | 706 |
| P07 | 17 | 4 | 5 | 3 | 5 | 470 |
| P09 | 13 | 6 | 3 | 2 | 2 | 611 |
| P10 | 20 | 6 | 5 | 4 | 5 | 331 |
| P12 | 17 | 5 | 4 | 4 | 4 | 356 |
| P13 | 15 | 5 | 3 | 4 | 3 | 596 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 4391 | 26.3 | 1 | 156 | 0 | 0 | 154 | 7 at 5 m/s, 30 at 8 m/s |
| Drone2 | 3861 | 31.4 | 1 | 87 | 0 | 0 | 86 | 23 at 5 m/s, 5 at 8 m/s |
| Drone3 | 3432 | 29.5 | 1 | 88 | 0 | 0 | 88 | 22 at 5 m/s, 4 at 8 m/s |
| Drone4 | 3803 | 28.9 | 1 | 87 | 0 | 0 | 87 | 29 at 5 m/s, 2 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone3 and Drone4, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1791. Drones in the air are routed 10 m apart.

## What was said (415 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone3 | team | Drone3 heading to P01 |
| 8 | Drone2 | team | Drone2 waiting for Drone3 to pass |
| 10 | Drone4 | team | Drone4 heading to P05 |
| 18 | Drone2 | team | Drone2 waiting for Drone3 to pass |
| 28 | Drone2 | team | Drone2 waiting for Drone1 to pass |
| 38 | Drone2 | team | Drone2 waiting for Drone3 to pass |
| 39 | Drone4 | team | Drone4 heading to P07 |
| 47 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 48 | Drone2 | team | Drone2 waiting for Drone4 to pass |
| 52 | Drone4 | team | Drone4 heading to P10 |
| 53 | Drone1 | team | Drone1 heading to P05 |
| 58 | Drone2 | team | Drone2 heading to P09 |
| 67 | Drone3 | team | Drone3 heading to P02 |
| 70 | Drone4 | team | Drone4 heading to P12 |
| 76 | Drone1 | team | Drone1 heading to P07 |
| 83 | Drone4 | team | Drone4 heading to P13 |
| 84 | Drone1 | team | Drone1 heading to P10 |
| 87 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 96 | Drone1 | team | Drone1 heading to P12 |
| 104 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 107 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 114 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 115 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 124 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 130 | Drone2 | team | Drone2 heading to P10 |
| 137 | Drone3 | team | Drone3 heading to P07 |
| 145 | Drone4 | team | Drone4 heading to P01 |
| 154 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 155 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 164 | Drone1 | team | Drone1 heading to P13 |
| 165 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 175 | Drone2 | team | Drone2 heading to P12 |
| 177 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 184 | Drone1 | team | Drone1 heading to P09 |
| 187 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 189 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 195 | Drone4 | team | Drone4 heading to P02 |
| 197 | Drone2 | team | Drone2 heading to P13 |
| 197 | Drone3 | team | Drone3 heading to P10 |
| 199 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 209 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 215 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 215 | Drone3 | team | Drone3 heading to P12 |
| 219 | Drone1 | team | Drone1 heading to P01 |
| 225 | Drone4 | team | Drone4 heading to P05 |
| 228 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 229 | Drone2 | team | Drone2 heading to P07 |
| 245 | Drone1 | team | Drone1 heading to P02 |
| 248 | Drone3 | team | Drone3 heading to P13 |
| 258 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 263 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 270 | Drone2 | team | Drone2 heading to P01 |
| 280 | Drone3 | team | Drone3 heading to P09 |
| 283 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 288 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 288 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 298 | Drone1 | team | Drone1 heading to P10 |
| 303 | Drone4 | team | Drone4 heading to P07 |
| 306 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 308 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 316 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 316 | Drone2 | team | Drone2 heading to P02 |
| 321 | Drone1 | team | Drone1 heading to P12 |
| 328 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 329 | Drone1 | team | Drone1 heading to P13 |
| 336 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 336 | Drone2 | team | Drone2 heading to P05 |
| 348 | Drone3 | team | Drone3 heading to P01 |
| 349 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 356 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 359 | Drone1 | team | Drone1 heading to P09 |
| 364 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 373 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 374 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 376 | Drone4 | team | Drone4 heading to P10 |
| 383 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 384 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 390 | Drone3 | team | Drone3 heading to P02 |
| 393 | Drone2 | team | Drone2 heading to P07 |
| 394 | Drone4 | team | Drone4 heading to P12 |
| 394 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 404 | Drone1 | team | Drone1 heading to P10 |
| 406 | Drone4 | team | Drone4 heading to P13 |
| 406 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 410 | Drone3 | team | Drone3 heading to P05 |
| 416 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 420 | Drone1 | team | Drone1 heading to P12 |
| 428 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 436 | Drone2 | team | Drone2 heading to P09 |
| 438 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 438 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 448 | Drone1 | team | Drone1 heading to P07 |
| 448 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 458 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 460 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 468 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 470 | Drone1 | team | Drone1 heading to P01 |
| 477 | Drone2 | team | Drone2 heading to P10 |
| 478 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 488 | Drone3 | team | Drone3 heading to P07 |
| 493 | Drone1 | team | Drone1 heading to P02 |
| 498 | Drone4 | team | Drone4 heading to P09 |
| 501 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 502 | Drone2 | team | Drone2 heading to P12 |
| 505 | Drone1 | team | Drone1 heading to P05 |
| 507 | Drone4 | team | Drone4 heading to P01 |
| 515 | Drone2 | team | Drone2 heading to P13 |
| 521 | Drone3 | team | Drone3 heading to P10 |
| 529 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 539 | Drone1 | team | Drone1 heading to P07 |
| 539 | Drone3 | team | Drone3 heading to P12 |
| 547 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 547 | Drone2 | team | Drone2 heading to P05 |
| 549 | Drone4 | team | Drone4 heading to P02 |
| 551 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 557 | Drone1 | team | Drone1 heading to P10 |
| 568 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 569 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 571 | Drone3 | team | Drone3 heading to P13 |
| 578 | Drone1 | team | Drone1 heading to P09 |
| 589 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 594 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 595 | Drone2 | team | Drone2 heading to P01 |
| 603 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 604 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 609 | Drone4 | team | Drone4 heading to P07 |
| 614 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 623 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 624 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 625 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 634 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 643 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 644 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 645 | Drone2 | team | Drone2 heading to P02 |
| 649 | Drone4 | team | Drone4 heading to P10 |
| 654 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 663 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 665 | Drone2 | team | Drone2 heading to P07 |
| 667 | Drone4 | team | Drone4 heading to P12 |
| 674 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 680 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 683 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 684 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 694 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 700 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 703 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 704 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 705 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P09 |
| 714 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 720 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P13 |
| 723 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 724 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 725 | Drone2 | team | Drone2 heading to P10 |
| 734 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P10 |
| 740 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P13 |
| 743 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P09 |
| 743 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 754 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 760 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P13 |
| 763 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P09 |
| 763 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 764 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 774 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 780 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P13 |
| 783 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P12 |
| 783 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 784 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 794 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 800 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P13 |
| 803 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P12 |
| 803 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 804 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 814 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 820 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P13 |
| 823 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P12 |
| 823 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P10 |
| 824 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 834 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 840 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P13 |
| 843 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P12 |
| 843 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 844 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 854 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 860 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P10 |
| 863 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P12 |
| 863 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 864 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 874 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 880 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P13 |
| 883 | Drone2 | team | Drone2 heading to P07 |
| 883 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 884 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 894 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 900 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P13 |
| 901 | Drone2 | team | Drone2 heading to P10 |
| 903 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 904 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 914 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P13 |
| 919 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P12 |
| 920 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P13 |
... and 215 more, in the record.

The model was asked 710 times: 5575.7 s in all, median 9.71 s, longest 21.77 s; 4109042 tokens, the largest single choice 11781. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

2075 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
