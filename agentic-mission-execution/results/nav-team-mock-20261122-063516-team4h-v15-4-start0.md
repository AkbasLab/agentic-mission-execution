# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-22T06:35:11, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **0**: the agents began Drone3 at 1.29 s, Drone2 at 2.22 s, Drone1 at 2.66 s, Drone4 at 4.22 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 218 | 57 | 55 | 49 | 57 | 252 |
| P02 | 217 | 56 | 50 | 53 | 58 | 225 |
| P05 | 185 | 51 | 45 | 43 | 46 | 334 |
| P07 | 245 | 63 | 66 | 62 | 54 | 409 |
| P09 | 217 | 52 | 47 | 57 | 61 | 451 |
| P10 | 244 | 63 | 57 | 66 | 58 | 433 |
| P12 | 166 | 45 | 37 | 44 | 40 | 552 |
| P13 | 163 | 43 | 34 | 43 | 43 | 488 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 54275 | 20.9 | 8 | 585 | 3 | 0 | 585 | 373 at 5 m/s, 61 at 8 m/s |
| Drone2 | 50690 | 20.4 | 8 | 549 | 4 | 0 | 547 | 397 at 5 m/s |
| Drone3 | 51840 | 20.9 | 8 | 577 | 5 | 0 | 574 | 419 at 5 m/s, 2 at 8 m/s |
| Drone4 | 52057 | 20.3 | 8 | 591 | 4 | 0 | 590 | 418 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 5 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 8836. Drones in the air are routed 10 m apart.

## What was said (2296 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone3 | team | Drone3 heading to P01 |
| 9 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 10 | Drone4 | team | Drone4 heading to P02 |
| 18 | Drone2 | team | Drone2 heading to P05 |
| 19 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 29 | Drone1 | team | Drone1 heading to P07 |
| 47 | Drone3 | team | Drone3 heading to P09 |
| 48 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 53 | Drone1 | team | Drone1 heading to P10 |
| 63 | Drone2 | team | Drone2 heading to P07 |
| 65 | Drone1 | team | Drone1 heading to P12 |
| 69 | Drone4 | team | Drone4 heading to P01 |
| 73 | Drone1 | team | Drone1 heading to P13 |
| 76 | Drone2 | team | Drone2 heading to P10 |
| 89 | Drone4 | team | Drone4 heading to P05 |
| 91 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 93 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 94 | Drone2 | team | Drone2 heading to P12 |
| 101 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 103 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 107 | Drone2 | team | Drone2 holding to avoid Drone1 at P13 |
| 111 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P13 |
| 113 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 117 | Drone2 | team | Drone2 heading to P01 |
| 119 | Drone4 | team | Drone4 heading to P07 |
| 121 | Drone3 | team | Drone3 heading to P10 |
| 123 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 132 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P10 |
| 133 | Drone1 | team | Drone1 heading to P09 |
| 138 | Drone1 | team | Drone1 heading to P02 |
| 146 | Drone3 | team | Drone3 heading to P12 |
| 152 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P10 |
| 154 | Drone1 | team | Drone1 heading to P05 |
| 159 | Drone3 | team | Drone3 heading to P13 |
| 162 | Drone4 | team | Drone4 heading to P10 |
| 167 | Drone2 | team | Drone2 heading to P02 |
| 178 | Drone1 | team | Drone1 heading to P07 |
| 180 | Drone4 | team | Drone4 heading to P12 |
| 186 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P10 |
| 187 | Drone2 | team | Drone2 heading to P09 |
| 191 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P09 |
| 192 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P13 |
| 196 | Drone1 | team | Drone1 heading to P10 |
| 202 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P13 |
| 207 | Drone1 | team | Drone1 heading to P07 |
| 212 | Drone2 | team | Drone2 heading to P01 |
| 212 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P13 |
| 219 | Drone1 | team | Drone1 heading to P10 |
| 221 | Drone3 | team | Drone3 heading to P02 |
| 222 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P13 |
| 230 | Drone1 | team | Drone1 heading to P07 |
| 232 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P10 |
| 242 | Drone1 | team | Drone1 heading to P09 |
| 242 | Drone4 | team | Drone4 heading to P10 |
| 253 | Drone3 | team | Drone3 heading to P07 |
| 254 | Drone2 | team | Drone2 heading to P05 |
| 255 | Drone4 | team | Drone4 heading to P13 |
| 267 | Drone1 | team | Drone1 heading to P10 |
| 279 | Drone4 | team | Drone4 heading to P09 |
| 283 | Drone1 | team | Drone1 heading to P12 |
| 284 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P07 |
| 287 | Drone4 | team | Drone4 heading to P01 |
| 291 | Drone1 | team | Drone1 heading to P02 |
| 294 | Drone3 | team | Drone3 heading to P10 |
| 299 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P07 |
| 309 | Drone2 | team | Drone2 heading to P07 |
| 312 | Drone3 | team | Drone3 heading to P12 |
| 322 | Drone2 | team | Drone2 heading to P10 |
| 323 | Drone1 | team | Drone1 heading to P05 |
| 324 | Drone3 | team | Drone3 heading to P13 |
| 329 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 339 | Drone4 | team | Drone4 heading to P02 |
| 340 | Drone2 | team | Drone2 heading to P07 |
| 346 | Drone1 | team | Drone1 heading to P09 |
| 356 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P09 |
| 358 | Drone2 | team | Drone2 heading to P05 |
| 359 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P07 |
| 369 | Drone4 | team | Drone4 heading to P07 |
| 371 | Drone2 | team | Drone2 heading to P01 |
| 376 | Drone1 | team | Drone1 heading to P10 |
| 386 | Drone3 | team | Drone3 heading to P09 |
| 391 | Drone1 | team | Drone1 heading to P12 |
| 395 | Drone3 | team | Drone3 heading to P02 |
| 399 | Drone1 | team | Drone1 heading to P13 |
| 401 | Drone2 | team | Drone2 heading to P05 |
| 410 | Drone4 | team | Drone4 heading to P10 |
| 419 | Drone1 | team | Drone1 heading to P01 |
| 420 | Drone3 | team | Drone3 heading to P07 |
| 428 | Drone4 | team | Drone4 heading to P12 |
| 431 | Drone2 | team | Drone2 heading to P02 |
| 440 | Drone4 | team | Drone4 heading to P10 |
| 451 | Drone1 | team | Drone1 heading to P05 |
| 453 | Drone4 | team | Drone4 heading to P09 |
| 460 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 469 | Drone2 | team | Drone2 heading to P01 |
| 470 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone3 |
| 470 | Drone3 | team | Drone3 heading to P10 |
| 478 | Drone4 | team | Drone4 heading to P13 |
| 480 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone3 |
| 486 | Drone4 | team | Drone4 heading to P02 |
| 488 | Drone3 | team | Drone3 heading to P07 |
| 489 | Drone2 | team | Drone2 heading to P09 |
| 490 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone3 |
| 506 | Drone3 | team | Drone3 heading to P01 |
| 510 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone3 |
| 519 | Drone4 | team | Drone4 heading to P07 |
| 520 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone4 |
| 530 | Drone1 | team | Drone1 heading to P02 |
| 533 | Drone2 | team | Drone2 heading to P10 |
| 542 | Drone3 | team | Drone3 heading to P05 |
| 553 | Drone1 | team | Drone1 heading to P09 |
| 558 | Drone2 | team | Drone2 heading to P12 |
| 559 | Drone4 | team | Drone4 heading to P01 |
| 569 | Drone1 | team | Drone1 heading to P13 |
| 570 | Drone2 | team | Drone2 heading to P07 |
| 572 | Drone3 | team | Drone3 heading to P02 |
| 575 | Drone1 | team | Drone1 heading to P10 |
| 590 | Drone1 | team | Drone1 heading to P12 |
| 590 | Drone2 | team | Drone2 holding at P07 to avoid Drone1 |
| 595 | Drone4 | team | Drone4 heading to P05 |
| 598 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone4 |
| 600 | Drone2 | team | Drone2 heading to P09 |
| 608 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone2 |
| 609 | Drone3 | team | Drone3 heading to P01 |
| 618 | Drone1 | team | Drone1 heading to P07 |
| 625 | Drone4 | team | Drone4 heading to P02 |
| 629 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone4 |
| 630 | Drone1 | team | Drone1 heading to P10 |
| 639 | Drone3 | team | Drone3 heading to P05 |
| 641 | Drone2 | team | Drone2 heading to P13 |
| 642 | Drone1 | team | Drone1 heading to P07 |
| 650 | Drone2 | team | Drone2 heading to P09 |
| 653 | Drone1 | team | Drone1 heading to P01 |
| 658 | Drone2 | team | Drone2 heading to P10 |
| 662 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 669 | Drone3 | team | Drone3 heading to P07 |
| 672 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 676 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone3 |
| 682 | Drone4 | team | Drone4 heading to P13 |
| 682 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone4 |
| 683 | Drone2 | team | Drone2 heading to P12 |
| 686 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone4 |
| 692 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone2 |
| 696 | Drone1 | team | Drone1 heading to P02 |
| 696 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone1 |
| 702 | Drone3 | team | Drone3 heading to P10 |
| 706 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone3 |
| 708 | Drone1 | team | Drone1 heading to P05 |
| 715 | Drone4 | team | Drone4 heading to P09 |
| 716 | Drone2 | team | Drone2 heading to P07 |
| 720 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone2 |
| 723 | Drone4 | team | Drone4 heading to P01 |
| 730 | Drone3 | team | Drone3 heading to P12 |
| 732 | Drone1 | team | Drone1 heading to P02 |
| 736 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 743 | Drone3 | team | Drone3 heading to P13 |
| 746 | Drone2 | team | Drone2 heading to P05 |
| 755 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 759 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone4 |
| 765 | Drone1 | team | Drone1 heading to P07 |
| 765 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone1 |
| 769 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 775 | Drone3 | team | Drone3 heading to P09 |
| 775 | Drone4 | team | Drone4 heading to P02 |
| 779 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 783 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone4 |
| 789 | Drone2 | team | Drone2 heading to P10 |
| 791 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 793 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone4 |
| 795 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone2 |
| 803 | Drone3 | team | Drone3 heading to P01 |
| 805 | Drone4 | team | Drone4 heading to P05 |
| 816 | Drone2 | team | Drone2 heading to P02 |
| 821 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 831 | Drone1 | team | Drone1 heading to P10 |
| 843 | Drone1 | team | Drone1 heading to P12 |
| 843 | Drone4 | team | Drone4 heading to P07 |
| 845 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone4 |
| 851 | Drone1 | team | Drone1 heading to P13 |
| 854 | Drone2 | team | Drone2 heading to P09 |
| 855 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone2 |
| 856 | Drone4 | team | Drone4 heading to P10 |
| 865 | Drone3 | team | Drone3 heading to P02 |
| 871 | Drone1 | team | Drone1 heading to P05 |
| 874 | Drone4 | team | Drone4 heading to P07 |
| 879 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 885 | Drone3 | team | Drone3 holding at P02 to avoid collision with Drone1 |
| 889 | Drone2 | team | Drone2 heading to P13 |
| 892 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 895 | Drone3 | team | Drone3 heading to P01 |
| 898 | Drone2 | team | Drone2 heading to P12 |
| 901 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone3 |
| 902 | Drone4 | team | Drone4 heading to P10 |
| 911 | Drone1 | team | Drone1 heading to P02 |
| 915 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone1 |
| 920 | Drone4 | team | Drone4 heading to P07 |
| 925 | Drone3 | team | Drone3 heading to P05 |
| 930 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone3 |
| 934 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone3 |
| 938 | Drone4 | team | Drone4 heading to P09 |
... and 2096 more, in the record.

The model was asked 2879 times: 26008.3 s in all, median 10.15 s, longest 31.51 s; 17216417 tokens, the largest single choice 12351. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

14481 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
