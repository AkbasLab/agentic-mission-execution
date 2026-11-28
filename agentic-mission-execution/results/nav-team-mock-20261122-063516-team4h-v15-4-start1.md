# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-22T06:35:11, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone4 at 1.28 s, Drone3 at 2.45 s, Drone1 at 2.58 s, Drone2 at 3.56 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 214 | 52 | 53 | 53 | 56 | 309 |
| P02 | 212 | 57 | 55 | 55 | 45 | 309 |
| P05 | 182 | 47 | 47 | 49 | 39 | 309 |
| P07 | 246 | 63 | 56 | 70 | 57 | 320 |
| P09 | 201 | 54 | 54 | 37 | 56 | 426 |
| P10 | 243 | 60 | 59 | 64 | 60 | 356 |
| P12 | 165 | 38 | 43 | 44 | 40 | 391 |
| P13 | 163 | 41 | 45 | 37 | 40 | 381 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 50721 | 20.6 | 8 | 568 | 5 | 0 | 567 | 413 at 5 m/s, 1 at 8 m/s |
| Drone2 | 52306 | 20.5 | 9 | 570 | 3 | 0 | 568 | 415 at 5 m/s, 2 at 8 m/s |
| Drone3 | 52296 | 20.2 | 8 | 596 | 15 | 0 | 593 | 419 at 5 m/s, 1 at 8 m/s |
| Drone4 | 50593 | 20.7 | 9 | 544 | 1 | 0 | 543 | 396 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 29 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 8552. Drones in the air are routed 10 m apart.

## What was said (2271 messages)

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
| 210 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 214 | Drone2 | team | Drone2 heading to P12 |
| 214 | Drone4 | team | Drone4 heading to P01 |
| 220 | Drone3 | team | Drone3 holding to avoid Drone4 at P07 |
| 226 | Drone2 | team | Drone2 heading to P13 |
| 228 | Drone1 | team | Drone1 heading to P10 |
| 230 | Drone3 | team | Drone3 heading to P07 |
| 243 | Drone3 | team | Drone3 heading to P02 |
| 250 | Drone4 | team | Drone4 heading to P05 |
| 253 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 258 | Drone2 | team | Drone2 heading to P09 |
| 263 | Drone1 | team | Drone1 heading to P07 |
| 267 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 277 | Drone2 | team | Drone2 heading to P01 |
| 280 | Drone4 | team | Drone4 holding to avoid Drone1 at P07 |
| 281 | Drone1 | team | Drone1 heading to P12 |
| 285 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 295 | Drone3 | team | Drone3 heading to P09 |
| 300 | Drone4 | team | Drone4 holding to avoid Drone3 at P09 |
| 301 | Drone1 | team | Drone1 heading to P13 |
| 310 | Drone4 | team | Drone4 heading to P02 |
| 319 | Drone2 | team | Drone2 holding to avoid Drone4 at P05 |
| 320 | Drone3 | team | Drone3 holding to avoid Drone1 at P13 |
| 329 | Drone2 | team | Drone2 heading to P05 |
| 333 | Drone1 | team | Drone1 heading to P10 |
| 335 | Drone3 | team | Drone3 holding to avoid Drone1 at P13 |
| 345 | Drone3 | team | Drone3 heading to P13 |
| 347 | Drone4 | team | Drone4 heading to P01 |
| 354 | Drone3 | team | Drone3 holding to avoid Drone4 at P02 |
| 357 | Drone1 | team | Drone1 heading to P12 |
| 359 | Drone2 | team | Drone2 heading to P07 |
| 364 | Drone3 | team | Drone3 heading to P02 |
| 367 | Drone4 | team | Drone4 heading to P09 |
| 370 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 372 | Drone2 | team | Drone2 heading to P10 |
| 380 | Drone1 | team | Drone1 heading to P13 |
| 390 | Drone2 | team | Drone2 holding to avoid Drone1 at P12 |
| 396 | Drone3 | team | Drone3 heading to P05 |
| 400 | Drone2 | team | Drone2 heading to P12 |
| 411 | Drone4 | team | Drone4 heading to P10 |
| 412 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 412 | Drone2 | team | Drone2 heading to P01 |
| 422 | Drone1 | team | Drone1 heading to P02 |
| 434 | Drone3 | team | Drone3 heading to P07 |
| 436 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 447 | Drone3 | team | Drone3 heading to P09 |
| 454 | Drone1 | team | Drone1 heading to P05 |
| 456 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 463 | Drone2 | team | Drone2 holding to avoid Drone1 at P02 |
| 473 | Drone2 | team | Drone2 heading to P02 |
| 476 | Drone4 | team | Drone4 heading to P07 |
| 488 | Drone3 | team | Drone3 heading to P10 |
| 492 | Drone1 | team | Drone1 holding to avoid Drone4 at P07 |
| 493 | Drone2 | team | Drone2 heading to P01 |
| 494 | Drone4 | team | Drone4 heading to P12 |
| 507 | Drone1 | team | Drone1 heading to P07 |
| 513 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 513 | Drone3 | team | Drone3 holding to avoid Drone4 at P12 |
| 514 | Drone4 | team | Drone4 heading to P13 |
| 520 | Drone1 | team | Drone1 heading to P09 |
| 523 | Drone2 | team | Drone2 heading to P05 |
| 528 | Drone3 | team | Drone3 holding to avoid Drone1 at P07 |
| 538 | Drone3 | team | Drone3 heading to P12 |
| 546 | Drone4 | team | Drone4 holding to avoid Drone3 at P12 |
| 550 | Drone3 | team | Drone3 heading to P07 |
| 553 | Drone2 | team | Drone2 heading to P01 |
| 561 | Drone1 | team | Drone1 heading to P10 |
| 566 | Drone4 | team | Drone4 holding to avoid Drone1 at P09 |
| 570 | Drone3 | team | Drone3 heading to P02 |
| 583 | Drone2 | team | Drone2 heading to P07 |
| 586 | Drone1 | team | Drone1 heading to P12 |
| 586 | Drone4 | team | Drone4 heading to P09 |
| 595 | Drone4 | team | Drone4 heading to P01 |
| 598 | Drone1 | team | Drone1 heading to P13 |
| 612 | Drone3 | team | Drone3 heading to P05 |
| 618 | Drone2 | team | Drone2 heading to P10 |
| 630 | Drone1 | team | Drone1 heading to P09 |
| 636 | Drone2 | team | Drone2 heading to P07 |
| 637 | Drone4 | team | Drone4 heading to P02 |
| 639 | Drone1 | team | Drone1 holding to avoid Drone4 at P01 |
| 650 | Drone3 | team | Drone3 heading to P01 |
| 654 | Drone1 | team | Drone1 heading to P10 |
| 654 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 657 | Drone4 | team | Drone4 holding to avoid Drone1 at P10 |
| 677 | Drone4 | team | Drone4 heading to P05 |
| 679 | Drone1 | team | Drone1 heading to P12 |
| 680 | Drone3 | team | Drone3 holding to avoid Drone4 at P05 |
| 684 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 691 | Drone1 | team | Drone1 heading to P13 |
| 694 | Drone2 | team | Drone2 heading to P02 |
| 695 | Drone3 | team | Drone3 heading to P09 |
| 714 | Drone4 | team | Drone4 heading to P07 |
| 723 | Drone1 | team | Drone1 heading to P01 |
| 727 | Drone4 | team | Drone4 heading to P10 |
| 736 | Drone2 | team | Drone2 heading to P05 |
| 739 | Drone3 | team | Drone3 heading to P13 |
| 745 | Drone4 | team | Drone4 heading to P07 |
| 747 | Drone3 | team | Drone3 heading to P09 |
| 756 | Drone3 | team | Drone3 heading to P10 |
| 763 | Drone4 | team | Drone4 heading to P02 |
| 774 | Drone2 | team | Drone2 heading to P07 |
| 774 | Drone1 | team | Drone1 holding to avoid Drone2 at P05 |
| 781 | Drone3 | team | Drone3 heading to P12 |
| 787 | Drone2 | team | Drone2 holding to avoid Drone3 at P10 |
| 789 | Drone1 | team | Drone1 heading to P05 |
| 793 | Drone3 | team | Drone3 heading to P13 |
| 797 | Drone2 | team | Drone2 heading to P10 |
| 805 | Drone4 | team | Drone4 heading to P01 |
| 815 | Drone2 | team | Drone2 heading to P07 |
| 819 | Drone1 | team | Drone1 heading to P02 |
| 825 | Drone4 | team | Drone4 heading to P09 |
| 825 | Drone3 | team | Drone3 holding to avoid Drone4 at P01 |
| 833 | Drone2 | team | Drone2 heading to P05 |
| 840 | Drone3 | team | Drone3 heading to P10 |
| 846 | Drone2 | team | Drone2 heading to P01 |
| 856 | Drone1 | team | Drone1 holding to avoid Drone4 at P09 |
| 864 | Drone3 | team | Drone3 heading to P07 |
| 869 | Drone4 | team | Drone4 heading to P13 |
| 876 | Drone2 | team | Drone2 heading to P05 |
| 878 | Drone4 | team | Drone4 heading to P12 |
| 882 | Drone3 | team | Drone3 holding to avoid Drone2 at P05 |
| 886 | Drone1 | team | Drone1 heading to P01 |
| 892 | Drone3 | team | Drone3 holding to avoid Drone1 at P01 |
| 902 | Drone3 | team | Drone3 heading to P10 |
| 906 | Drone2 | team | Drone2 holding to avoid Drone3 at P07 |
| 906 | Drone1 | team | Drone1 heading to P02 |
| 910 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 916 | Drone2 | team | Drone2 heading to P07 |
| 920 | Drone4 | team | Drone4 heading to P01 |
| 920 | Drone3 | team | Drone3 holding to avoid Drone4 at P12 |
| 926 | Drone1 | team | Drone1 heading to P05 |
| 929 | Drone2 | team | Drone2 holding to avoid Drone3 at P10 |
| 930 | Drone3 | team | Drone3 heading to P12 |
| 939 | Drone2 | team | Drone2 holding to avoid Drone3 at P10 |
| 943 | Drone3 | team | Drone3 heading to P13 |
| 949 | Drone2 | team | Drone2 heading to P10 |
| 964 | Drone1 | team | Drone1 heading to P02 |
| 967 | Drone2 | team | Drone2 heading to P07 |
| 970 | Drone4 | team | Drone4 holding to avoid Drone1 at P05 |
| 975 | Drone3 | team | Drone3 heading to P09 |
| 980 | Drone4 | team | Drone4 heading to P05 |
| 983 | Drone3 | team | Drone3 holding to avoid Drone4 at P01 |
| 985 | Drone2 | team | Drone2 heading to P10 |
| 993 | Drone3 | team | Drone3 heading to P01 |
| 1001 | Drone1 | team | Drone1 heading to P07 |
| 1003 | Drone2 | team | Drone2 heading to P12 |
| 1010 | Drone4 | team | Drone4 holding to avoid Drone1 at P07 |
| 1015 | Drone2 | team | Drone2 heading to P13 |
| 1020 | Drone4 | team | Drone4 heading to P02 |
| 1035 | Drone3 | team | Drone3 heading to P05 |
| 1042 | Drone1 | team | Drone1 heading to P10 |
| 1047 | Drone2 | team | Drone2 heading to P09 |
| 1056 | Drone2 | team | Drone2 heading to P01 |
| 1058 | Drone4 | team | Drone4 heading to P07 |
| 1060 | Drone1 | team | Drone1 heading to P12 |
| 1065 | Drone3 | team | Drone3 holding to avoid Drone4 at P02 |
| 1072 | Drone1 | team | Drone1 heading to P10 |
| 1075 | Drone3 | team | Drone3 heading to P02 |
| 1085 | Drone1 | team | Drone1 heading to P09 |
| 1098 | Drone2 | team | Drone2 heading to P05 |
| 1098 | Drone4 | team | Drone4 heading to P10 |
| 1110 | Drone1 | team | Drone1 heading to P13 |
... and 2071 more, in the record.

The model was asked 2851 times: 26369.2 s in all, median 10.43 s, longest 16.06 s; 17056597 tokens, the largest single choice 12516. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

14698 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.9 m in the air, all landed on their pads.
