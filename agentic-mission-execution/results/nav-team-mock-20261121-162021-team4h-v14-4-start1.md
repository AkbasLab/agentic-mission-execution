# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-21T16:19:25, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone4 at 1.28 s, Drone3 at 2.45 s, Drone1 at 2.58 s, Drone2 at 3.56 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 209 | 51 | 55 | 53 | 50 | 457 |
| P02 | 206 | 52 | 52 | 48 | 54 | 461 |
| P05 | 178 | 43 | 45 | 43 | 47 | 506 |
| P07 | 237 | 49 | 67 | 57 | 64 | 418 |
| P09 | 209 | 51 | 50 | 53 | 55 | 550 |
| P10 | 229 | 54 | 61 | 59 | 55 | 461 |
| P12 | 170 | 40 | 48 | 42 | 40 | 493 |
| P13 | 152 | 35 | 37 | 36 | 44 | 580 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 50576 | 20.4 | 8 | 552 | 6 | 0 | 552 | 387 at 5 m/s |
| Drone2 | 52399 | 20.0 | 8 | 582 | 8 | 0 | 582 | 419 at 5 m/s |
| Drone3 | 51469 | 20.0 | 9 | 570 | 7 | 0 | 566 | 396 at 5 m/s, 1 at 8 m/s |
| Drone4 | 50430 | 19.8 | 8 | 598 | 11 | 0 | 597 | 416 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 29 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 9306. Drones in the air are routed 10 m apart.

## What was said (2297 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone4 | team | Drone4 heading to P01 |
| 8 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 9 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 10 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 18 | Drone3 | team | Drone3 heading to P05 |
| 19 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 20 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 29 | Drone1 | team | Drone1 heading to P02 |
| 30 | Drone2 | team | Drone2 heading to P07 |
| 47 | Drone4 | team | Drone4 heading to P09 |
| 48 | Drone3 | team | Drone3 heading to P10 |
| 68 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 75 | Drone3 | team | Drone3 heading to P12 |
| 88 | Drone2 | team | Drone2 heading to P10 |
| 88 | Drone3 | team | Drone3 heading to P13 |
| 88 | Drone1 | team | Drone1 heading to P01 |
| 91 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 106 | Drone2 | team | Drone2 heading to P12 |
| 108 | Drone1 | team | Drone1 heading to P05 |
| 118 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 120 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 121 | Drone4 | team | Drone4 heading to P10 |
| 128 | Drone2 | team | Drone2 holding to avoid Drone3 at P13 |
| 130 | Drone3 | team | Drone3 heading to P01 |
| 138 | Drone2 | team | Drone2 holding to avoid Drone3 at P13 |
| 138 | Drone1 | team | Drone1 heading to P07 |
| 146 | Drone4 | team | Drone4 holding to avoid Drone2 at P12 |
| 148 | Drone2 | team | Drone2 heading to P13 |
| 151 | Drone1 | team | Drone1 holding to avoid Drone4 at P10 |
| 156 | Drone4 | team | Drone4 holding to avoid Drone2 at P12 |
| 161 | Drone1 | team | Drone1 heading to P02 |
| 166 | Drone4 | team | Drone4 holding to avoid Drone1 at P07 |
| 176 | Drone4 | team | Drone4 heading to P07 |
| 180 | Drone2 | team | Drone2 heading to P09 |
| 180 | Drone3 | team | Drone3 heading to P05 |
| 189 | Drone2 | team | Drone2 heading to P10 |
| 194 | Drone4 | team | Drone4 holding to avoid Drone2 at P10 |
| 203 | Drone1 | team | Drone1 heading to P09 |
| 210 | Drone3 | team | Drone3 holding to avoid Drone4 at P07 |
| 214 | Drone2 | team | Drone2 heading to P12 |
| 214 | Drone4 | team | Drone4 holding to avoid Drone2 at P10 |
| 220 | Drone3 | team | Drone3 heading to P02 |
| 224 | Drone4 | team | Drone4 holding to avoid Drone3 at P05 |
| 226 | Drone2 | team | Drone2 heading to P01 |
| 228 | Drone1 | team | Drone1 heading to P10 |
| 234 | Drone4 | team | Drone4 heading to P05 |
| 247 | Drone4 | team | Drone4 heading to P07 |
| 253 | Drone1 | team | Drone1 heading to P12 |
| 258 | Drone3 | team | Drone3 holding to avoid Drone2 at P07 |
| 260 | Drone4 | team | Drone4 holding to avoid Drone1 at P10 |
| 266 | Drone1 | team | Drone1 heading to P13 |
| 268 | Drone3 | team | Drone3 heading to P09 |
| 270 | Drone4 | team | Drone4 holding to avoid Drone3 at P09 |
| 277 | Drone2 | team | Drone2 holding to avoid Drone3 at P02 |
| 280 | Drone4 | team | Drone4 heading to P02 |
| 287 | Drone2 | team | Drone2 heading to P05 |
| 293 | Drone3 | team | Drone3 heading to P07 |
| 298 | Drone1 | team | Drone1 holding to avoid Drone3 at P09 |
| 308 | Drone1 | team | Drone1 heading to P09 |
| 316 | Drone1 | team | Drone1 heading to P01 |
| 317 | Drone2 | team | Drone2 holding to avoid Drone3 at P07 |
| 322 | Drone4 | team | Drone4 heading to P12 |
| 333 | Drone3 | team | Drone3 holding to avoid Drone4 at P10 |
| 337 | Drone2 | team | Drone2 heading to P02 |
| 358 | Drone1 | team | Drone1 heading to P05 |
| 363 | Drone3 | team | Drone3 heading to P10 |
| 371 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 374 | Drone2 | team | Drone2 heading to P07 |
| 381 | Drone4 | team | Drone4 heading to P13 |
| 381 | Drone3 | team | Drone3 holding to avoid Drone4 at P12 |
| 388 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 391 | Drone3 | team | Drone3 heading to P01 |
| 413 | Drone4 | team | Drone4 heading to P09 |
| 415 | Drone2 | team | Drone2 heading to P10 |
| 418 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 421 | Drone4 | team | Drone4 heading to P02 |
| 428 | Drone1 | team | Drone1 heading to P07 |
| 431 | Drone3 | team | Drone3 holding to avoid Drone1 at P07 |
| 433 | Drone2 | team | Drone2 heading to P12 |
| 441 | Drone3 | team | Drone3 heading to P05 |
| 441 | Drone1 | team | Drone1 holding to avoid Drone2 at P10 |
| 445 | Drone2 | team | Drone2 heading to P09 |
| 446 | Drone4 | team | Drone4 holding to avoid Drone3 at P01 |
| 451 | Drone1 | team | Drone1 heading to P10 |
| 456 | Drone4 | team | Drone4 holding to avoid Drone1 at P07 |
| 466 | Drone4 | team | Drone4 heading to P07 |
| 469 | Drone1 | team | Drone1 heading to P12 |
| 471 | Drone3 | team | Drone3 heading to P01 |
| 481 | Drone2 | team | Drone2 heading to P13 |
| 482 | Drone1 | team | Drone1 holding to avoid Drone2 at P13 |
| 489 | Drone2 | team | Drone2 heading to P02 |
| 501 | Drone3 | team | Drone3 heading to P09 |
| 507 | Drone4 | team | Drone4 heading to P10 |
| 512 | Drone1 | team | Drone1 heading to P01 |
| 522 | Drone2 | team | Drone2 heading to P05 |
| 525 | Drone4 | team | Drone4 heading to P12 |
| 537 | Drone4 | team | Drone4 heading to P13 |
| 545 | Drone3 | team | Drone3 holding to avoid Drone4 at P13 |
| 559 | Drone2 | team | Drone2 heading to P07 |
| 562 | Drone1 | team | Drone1 heading to P02 |
| 569 | Drone4 | team | Drone4 holding to avoid Drone1 at P01 |
| 572 | Drone2 | team | Drone2 holding at P07 to avoid Drone1 |
| 575 | Drone3 | team | Drone3 heading to P10 |
| 579 | Drone4 | team | Drone4 holding to avoid Drone3 at P10 |
| 582 | Drone2 | team | Drone2 heading to P01 |
| 582 | Drone1 | team | Drone1 heading to P05 |
| 589 | Drone4 | team | Drone4 heading to P09 |
| 598 | Drone4 | team | Drone4 heading to P02 |
| 600 | Drone3 | team | Drone3 heading to P07 |
| 618 | Drone2 | team | Drone2 heading to P09 |
| 618 | Drone3 | team | Drone3 heading to P12 |
| 620 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 623 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 630 | Drone1 | team | Drone1 heading to P07 |
| 633 | Drone4 | team | Drone4 heading to P01 |
| 638 | Drone3 | team | Drone3 heading to P13 |
| 643 | Drone1 | team | Drone1 heading to P10 |
| 653 | Drone4 | team | Drone4 heading to P02 |
| 661 | Drone1 | team | Drone1 heading to P12 |
| 662 | Drone2 | team | Drone2 holding at P09 to avoid Drone1 |
| 670 | Drone3 | team | Drone3 holding to avoid Drone2 at P09 |
| 672 | Drone2 | team | Drone2 heading to P10 |
| 673 | Drone4 | team | Drone4 heading to P05 |
| 673 | Drone1 | team | Drone1 holding to avoid Drone3 at P13 |
| 680 | Drone3 | team | Drone3 holding to avoid Drone2 at P09 |
| 683 | Drone1 | team | Drone1 holding to avoid Drone3 at P13 |
| 690 | Drone3 | team | Drone3 heading to P09 |
| 693 | Drone1 | team | Drone1 holding to avoid Drone3 at P09 |
| 697 | Drone2 | team | Drone2 heading to P07 |
| 698 | Drone3 | team | Drone3 heading to P01 |
| 703 | Drone1 | team | Drone1 holding to avoid Drone2 at P10 |
| 710 | Drone4 | team | Drone4 holding to avoid Drone2 at P07 |
| 713 | Drone1 | team | Drone1 heading to P10 |
| 715 | Drone2 | team | Drone2 heading to P02 |
| 725 | Drone4 | team | Drone4 heading to P07 |
| 726 | Drone1 | team | Drone1 heading to P12 |
| 738 | Drone1 | team | Drone1 heading to P13 |
| 738 | Drone4 | team | Drone4 heading to P10 |
| 740 | Drone3 | team | Drone3 heading to P05 |
| 756 | Drone4 | team | Drone4 heading to P07 |
| 757 | Drone2 | team | Drone2 heading to P01 |
| 770 | Drone1 | team | Drone1 heading to P09 |
| 770 | Drone3 | team | Drone3 heading to P02 |
| 774 | Drone4 | team | Drone4 heading to P10 |
| 777 | Drone2 | team | Drone2 holding at P01 to avoid Drone3 |
| 779 | Drone1 | team | Drone1 heading to P13 |
| 787 | Drone2 | team | Drone2 heading to P05 |
| 787 | Drone1 | team | Drone1 heading to P07 |
| 792 | Drone4 | team | Drone4 heading to P12 |
| 805 | Drone4 | team | Drone4 heading to P09 |
| 808 | Drone3 | team | Drone3 heading to P10 |
| 817 | Drone2 | team | Drone2 heading to P01 |
| 828 | Drone1 | team | Drone1 heading to P05 |
| 840 | Drone4 | team | Drone4 heading to P13 |
| 841 | Drone1 | team | Drone1 heading to P02 |
| 845 | Drone3 | team | Drone3 heading to P07 |
| 847 | Drone2 | team | Drone2 heading to P12 |
| 849 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 859 | Drone4 | team | Drone4 heading to P01 |
| 863 | Drone3 | team | Drone3 heading to P05 |
| 876 | Drone3 | team | Drone3 heading to P07 |
| 879 | Drone1 | team | Drone1 heading to P09 |
| 889 | Drone3 | team | Drone3 heading to P10 |
| 897 | Drone2 | team | Drone2 heading to P13 |
| 904 | Drone1 | team | Drone1 heading to P02 |
| 907 | Drone3 | team | Drone3 heading to P12 |
| 909 | Drone4 | team | Drone4 heading to P05 |
| 919 | Drone3 | team | Drone3 heading to P09 |
| 929 | Drone2 | team | Drone2 holding at P13 to avoid Drone3 |
| 929 | Drone1 | team | Drone1 heading to P07 |
| 939 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 944 | Drone2 | team | Drone2 heading to P10 |
| 955 | Drone3 | team | Drone3 heading to P01 |
| 968 | Drone2 | team | Drone2 heading to P12 |
| 969 | Drone1 | team | Drone1 holding at P07 to avoid Drone2 |
| 969 | Drone4 | team | Drone4 heading to P02 |
| 979 | Drone1 | team | Drone1 heading to P10 |
| 980 | Drone2 | team | Drone2 holding at P12 to avoid Drone1 |
| 990 | Drone2 | team | Drone2 heading to P07 |
| 997 | Drone3 | team | Drone3 heading to P05 |
| 997 | Drone1 | team | Drone1 holding at P10 to avoid Drone2 |
| 1007 | Drone4 | team | Drone4 heading to P09 |
| 1007 | Drone1 | team | Drone1 heading to P12 |
| 1010 | Drone2 | team | Drone2 holding at P07 to avoid Drone1 |
| 1020 | Drone1 | team | Drone1 heading to P13 |
| 1020 | Drone2 | team | Drone2 heading to P10 |
| 1027 | Drone3 | team | Drone3 heading to P01 |
| 1032 | Drone4 | team | Drone4 heading to P02 |
| 1038 | Drone2 | team | Drone2 heading to P12 |
| 1051 | Drone2 | team | Drone2 heading to P07 |
| 1052 | Drone1 | team | Drone1 heading to P09 |
| 1057 | Drone4 | team | Drone4 heading to P05 |
| 1057 | Drone3 | team | Drone3 holding at P01 to avoid Drone4 |
| 1060 | Drone1 | team | Drone1 heading to P10 |
| 1067 | Drone3 | team | Drone3 heading to P02 |
| 1071 | Drone2 | team | Drone2 heading to P09 |
| 1085 | Drone1 | team | Drone1 heading to P07 |
| 1087 | Drone3 | team | Drone3 holding at P02 to avoid Drone1 |
| 1094 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 1097 | Drone3 | team | Drone3 heading to P12 |
... and 2097 more, in the record.

The model was asked 2927 times: 26639.7 s in all, median 10.25 s, longest 53.86 s; 17521938 tokens, the largest single choice 12434. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

14581 s of the mock's clock.

**Mission: NOT MET** — Drone2's battery fell to 20.0 %, under its 20 % reserve; Drone3's battery fell to 20.0 %, under its 20 % reserve; Drone4's battery fell to 19.8 %, under its 20 % reserve.
