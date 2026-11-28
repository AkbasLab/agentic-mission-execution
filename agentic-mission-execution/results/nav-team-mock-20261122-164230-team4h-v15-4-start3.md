# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-22T16:42:25, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone2 at 0.63 s, Drone4 at 1.85 s, Drone1 at 3.12 s, Drone3 at 3.33 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 229 | 55 | 56 | 68 | 50 | 255 |
| P02 | 221 | 48 | 58 | 68 | 47 | 276 |
| P05 | 200 | 40 | 49 | 62 | 49 | 311 |
| P07 | 277 | 60 | 53 | 103 | 61 | 207 |
| P09 | 237 | 55 | 53 | 72 | 57 | 345 |
| P10 | 272 | 68 | 57 | 87 | 60 | 235 |
| P12 | 181 | 38 | 39 | 59 | 45 | 365 |
| P13 | 176 | 36 | 35 | 59 | 46 | 408 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 50137 | 19.9 | 8 | 601 | 10 | 0 | 600 | 405 at 5 m/s, 1 at 8 m/s |
| Drone2 | 50987 | 20.4 | 8 | 586 | 14 | 0 | 582 | 403 at 5 m/s, 3 at 8 m/s |
| Drone3 | 73198 | 20.5 | 10 | 791 | 3 | 0 | 786 | 9 at 5 m/s, 571 at 8 m/s |
| Drone4 | 51997 | 20.6 | 8 | 591 | 7 | 0 | 587 | 413 at 5 m/s, 3 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.7 m (Drone2 and Drone3, at 1680 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 10072. Drones in the air are routed 10 m apart.

## What was said (2555 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone2 | team | Drone2 going to P01 |
| 8 | Drone4 | team | Drone4 going to P05 |
| 9 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 9 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 19 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 19 | Drone3 | team | Drone3 going to P07 |
| 29 | Drone1 | team | Drone1 going to P02 |
| 37 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 43 | Drone3 | team | Drone3 going to P10 |
| 47 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 52 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 54 | Drone3 | team | Drone3 going to P12 |
| 62 | Drone4 | team | Drone4 going to P07 |
| 62 | Drone3 | team | Drone3 going to P13 |
| 75 | Drone4 | team | Drone4 going to P10 |
| 77 | Drone2 | team | Drone2 going to P05 |
| 82 | Drone3 | team | Drone3 going to P09 |
| 88 | Drone3 | team | Drone3 going to P01 |
| 89 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 93 | Drone4 | team | Drone4 going to P12 |
| 99 | Drone1 | team | Drone1 going to P09 |
| 105 | Drone4 | team | Drone4 going to P13 |
| 107 | Drone2 | team | Drone2 going to P07 |
| 114 | Drone3 | team | Drone3 going to P02 |
| 120 | Drone2 | team | Drone2 going to P10 |
| 124 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 126 | Drone3 | team | Drone3 going to P05 |
| 137 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 138 | Drone2 | team | Drone2 going to P12 |
| 144 | Drone1 | team | Drone1 holding to avoid Drone4 at P13 |
| 147 | Drone4 | team | Drone4 holding to avoid Drone1 at P09 |
| 150 | Drone3 | team | Drone3 going to P07 |
| 150 | Drone2 | team | Drone2 holding to avoid Drone4 at P13 |
| 154 | Drone1 | team | Drone1 holding to avoid Drone4 at P13 |
| 157 | Drone4 | team | Drone4 holding to avoid Drone1 at P01 |
| 158 | Drone3 | team | Drone3 going to P10 |
| 160 | Drone2 | team | Drone2 going to P01 |
| 164 | Drone1 | team | Drone1 holding to avoid Drone4 at P13 |
| 167 | Drone4 | team | Drone4 going to P02 |
| 169 | Drone3 | team | Drone3 holding at P10 to avoid Drone2 |
| 174 | Drone1 | team | Drone1 holding to avoid Drone4 at P13 |
| 179 | Drone3 | team | Drone3 going to P07 |
| 184 | Drone1 | team | Drone1 going to P13 |
| 191 | Drone3 | team | Drone3 going to P10 |
| 192 | Drone1 | team | Drone1 going to P12 |
| 200 | Drone4 | team | Drone4 going to P05 |
| 202 | Drone3 | team | Drone3 holding at P10 to avoid Drone1 |
| 211 | Drone2 | team | Drone2 going to P02 |
| 224 | Drone1 | team | Drone1 going to P07 |
| 231 | Drone2 | team | Drone2 going to P09 |
| 232 | Drone3 | team | Drone3 holding at P10 to avoid Drone1 |
| 237 | Drone4 | team | Drone4 holding at P05 to avoid Drone1 at P07 |
| 242 | Drone3 | team | Drone3 going to P12 |
| 244 | Drone1 | team | Drone1 holding at P07 to avoid Drone3 |
| 250 | Drone3 | team | Drone3 going to P13 |
| 252 | Drone4 | team | Drone4 going to P01 |
| 254 | Drone1 | team | Drone1 going to P10 |
| 256 | Drone2 | team | Drone2 holding at P09 to avoid Drone3 at P13 |
| 270 | Drone3 | team | Drone3 going to P02 |
| 272 | Drone1 | team | Drone1 going to P12 |
| 276 | Drone2 | team | Drone2 holding at P09 to avoid Drone3 at P13 |
| 282 | Drone4 | team | Drone4 going to P07 |
| 285 | Drone1 | team | Drone1 going to P10 |
| 286 | Drone2 | team | Drone2 going to P13 |
| 291 | Drone3 | team | Drone3 holding at P02 to avoid Drone4 |
| 294 | Drone2 | team | Drone2 going to P01 |
| 297 | Drone1 | team | Drone1 going to P12 |
| 301 | Drone3 | team | Drone3 going to P05 |
| 310 | Drone1 | team | Drone1 holding at P12 to avoid Drone3 |
| 318 | Drone4 | team | Drone4 going to P10 |
| 320 | Drone1 | team | Drone1 holding at P12 to avoid Drone4 |
| 324 | Drone3 | team | Drone3 going to P09 |
| 335 | Drone1 | team | Drone1 holding at P12 to avoid Drone4 |
| 336 | Drone4 | team | Drone4 going to P07 |
| 345 | Drone1 | team | Drone1 going to P02 |
| 345 | Drone2 | team | Drone2 going to P05 |
| 354 | Drone3 | team | Drone3 going to P13 |
| 354 | Drone4 | team | Drone4 going to P10 |
| 359 | Drone3 | team | Drone3 going to P01 |
| 372 | Drone4 | team | Drone4 going to P12 |
| 375 | Drone2 | team | Drone2 going to P07 |
| 384 | Drone4 | team | Drone4 going to P09 |
| 388 | Drone2 | team | Drone2 going to P10 |
| 391 | Drone3 | team | Drone3 holding at P01 to avoid Drone2 |
| 395 | Drone1 | team | Drone1 going to P05 |
| 401 | Drone3 | team | Drone3 holding at P01 to avoid Drone1 |
| 406 | Drone2 | team | Drone2 going to P07 |
| 411 | Drone3 | team | Drone3 going to P02 |
| 420 | Drone4 | team | Drone4 going to P13 |
| 423 | Drone3 | team | Drone3 going to P01 |
| 424 | Drone2 | team | Drone2 going to P10 |
| 428 | Drone4 | team | Drone4 holding at P13 to avoid Drone3 |
| 433 | Drone1 | team | Drone1 holding at P05 to avoid Drone2 |
| 436 | Drone3 | team | Drone3 going to P07 |
| 438 | Drone4 | team | Drone4 holding at P13 to avoid Drone3 |
| 442 | Drone2 | team | Drone2 going to P12 |
| 443 | Drone1 | team | Drone1 holding at P05 to avoid Drone3 |
| 448 | Drone4 | team | Drone4 going to P01 |
| 453 | Drone1 | team | Drone1 holding at P05 to avoid Drone3 |
| 454 | Drone2 | team | Drone2 going to P09 |
| 458 | Drone3 | team | Drone3 going to P10 |
| 468 | Drone1 | team | Drone1 holding at P05 to avoid Drone3 |
| 470 | Drone3 | team | Drone3 going to P12 |
| 478 | Drone1 | team | Drone1 going to P07 |
| 478 | Drone3 | team | Drone3 going to P02 |
| 490 | Drone2 | team | Drone2 going to P13 |
| 491 | Drone1 | team | Drone1 going to P10 |
| 498 | Drone2 | team | Drone2 going to P05 |
| 499 | Drone4 | team | Drone4 holding at P01 to avoid Drone3 |
| 509 | Drone1 | team | Drone1 going to P12 |
| 510 | Drone3 | team | Drone3 going to P07 |
| 519 | Drone4 | team | Drone4 holding at P01 to avoid Drone3 |
| 521 | Drone1 | team | Drone1 going to P09 |
| 529 | Drone4 | team | Drone4 going to P02 |
| 536 | Drone3 | team | Drone3 going to P10 |
| 546 | Drone2 | team | Drone2 going to P07 |
| 547 | Drone3 | team | Drone3 going to P12 |
| 549 | Drone4 | team | Drone4 holding at P02 to avoid Drone2 |
| 555 | Drone3 | team | Drone3 going to P13 |
| 557 | Drone1 | team | Drone1 holding at P09 to avoid Drone3 |
| 559 | Drone4 | team | Drone4 going to P01 |
| 559 | Drone2 | team | Drone2 going to P10 |
| 575 | Drone3 | team | Drone3 going to P05 |
| 577 | Drone1 | team | Drone1 holding at P09 to avoid Drone3 |
| 577 | Drone2 | team | Drone2 going to P12 |
| 579 | Drone4 | team | Drone4 going to P07 |
| 587 | Drone1 | team | Drone1 going to P13 |
| 590 | Drone2 | team | Drone2 going to P10 |
| 595 | Drone1 | team | Drone1 going to P01 |
| 602 | Drone2 | team | Drone2 going to P02 |
| 614 | Drone4 | team | Drone4 going to P10 |
| 632 | Drone4 | team | Drone4 going to P12 |
| 636 | Drone3 | team | Drone3 going to P09 |
| 640 | Drone2 | team | Drone2 going to P05 |
| 642 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 645 | Drone4 | team | Drone4 going to P13 |
| 646 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 |
| 652 | Drone3 | team | Drone3 going to P10 |
| 656 | Drone1 | team | Drone1 going to P02 |
| 667 | Drone3 | team | Drone3 going to P07 |
| 676 | Drone1 | team | Drone1 holding at P02 to avoid Drone3 |
| 677 | Drone4 | team | Drone4 going to P09 |
| 678 | Drone2 | team | Drone2 going to P01 |
| 679 | Drone3 | team | Drone3 going to P10 |
| 685 | Drone4 | team | Drone4 going to P13 |
| 690 | Drone3 | team | Drone3 going to P12 |
| 694 | Drone4 | team | Drone4 going to P05 |
| 696 | Drone1 | team | Drone1 going to P07 |
| 698 | Drone3 | team | Drone3 going to P09 |
| 708 | Drone2 | team | Drone2 going to P02 |
| 721 | Drone3 | team | Drone3 going to P13 |
| 726 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 728 | Drone2 | team | Drone2 going to P01 |
| 736 | Drone1 | team | Drone1 going to P10 |
| 736 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 742 | Drone4 | team | Drone4 going to P02 |
| 746 | Drone3 | team | Drone3 going to P07 |
| 748 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 754 | Drone1 | team | Drone1 going to P12 |
| 758 | Drone2 | team | Drone2 going to P05 |
| 767 | Drone1 | team | Drone1 going to P09 |
| 772 | Drone3 | team | Drone3 going to P10 |
| 779 | Drone4 | team | Drone4 going to P01 |
| 783 | Drone3 | team | Drone3 going to P12 |
| 788 | Drone2 | team | Drone2 going to P07 |
| 791 | Drone3 | team | Drone3 going to P02 |
| 799 | Drone4 | team | Drone4 going to P05 |
| 801 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 802 | Drone1 | team | Drone1 going to P13 |
| 811 | Drone1 | team | Drone1 going to P01 |
| 811 | Drone2 | team | Drone2 going to P10 |
| 823 | Drone3 | team | Drone3 going to P07 |
| 829 | Drone2 | team | Drone2 going to P12 |
| 829 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 841 | Drone2 | team | Drone2 going to P09 |
| 849 | Drone3 | team | Drone3 going to P10 |
| 859 | Drone4 | team | Drone4 going to P02 |
| 861 | Drone3 | team | Drone3 going to P07 |
| 861 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone4 |
| 872 | Drone3 | team | Drone3 going to P05 |
| 877 | Drone2 | team | Drone2 going to P13 |
| 880 | Drone3 | team | Drone3 going to P07 |
| 881 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone3 |
| 885 | Drone2 | team | Drone2 going to P10 |
| 888 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 897 | Drone4 | team | Drone4 going to P09 |
| 901 | Drone1 | team | Drone1 going to P12 |
| 909 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 916 | Drone3 | team | Drone3 going to P01 |
| 919 | Drone2 | team | Drone2 going to P02 |
| 922 | Drone4 | team | Drone4 going to P13 |
| 930 | Drone4 | team | Drone4 going to P07 |
| 937 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 951 | Drone1 | team | Drone1 going to P10 |
| 957 | Drone3 | team | Drone3 going to P09 |
| 957 | Drone2 | team | Drone2 going to P05 |
| 964 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone4 |
| 971 | Drone4 | team | Drone4 going to P12 |
| 984 | Drone1 | team | Drone1 going to P07 |
| 984 | Drone3 | team | Drone3 going to P13 |
... and 2355 more, in the record.

The model was asked 3280 times: 29626.9 s in all, median 10.26 s, longest 11.93 s; 19622408 tokens, the largest single choice 12393. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

14466 s of the mock's clock.

**Mission: NOT MET** — Drone1's battery fell to 19.9 %, under its 20 % reserve.
