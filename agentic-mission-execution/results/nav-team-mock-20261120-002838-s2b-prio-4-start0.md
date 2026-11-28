# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-20T00:28:33, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 27 | 8 | 11 | 4 | 4 | 108 |
| P02 | 27 | 8 | 8 | 5 | 6 | 121 |
| P04 | 14 | 2 | 4 | 4 | 4 | 65 |
| P05 | 25 | 8 | 4 | 7 | 6 | 117 |
| P07 | 33 | 8 | 5 | 13 | 7 | 99 |
| P09 | 29 | 7 | 11 | 7 | 4 | 121 |
| P10 | 30 | 6 | 7 | 12 | 5 | 131 |
| P12 | 20 | 3 | 6 | 6 | 5 | 157 |
| P13 | 24 | 6 | 9 | 6 | 3 | 125 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 6621 | 21.5 | 1 | 84 | 0 | 0 | 83 | 55 at 5 m/s, 1 at 8 m/s |
| Drone2 | 6888 | 22.7 | 1 | 89 | 0 | 0 | 90 | 64 at 5 m/s |
| Drone3 | 6905 | 21.2 | 1 | 89 | 0 | 0 | 89 | 64 at 5 m/s |
| Drone4 | 5280 | 29.6 | 2 | 79 | 0 | 0 | 79 | 45 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 6 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1535. Drones in the air are routed 10 m apart.

## What was said (341 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone1 | team | Drone1 going to P01 |
| 6 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 6 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 6 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 16 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 26 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 36 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 36 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 36 | Drone4 | team | Drone4 going to P05 |
| 46 | Drone1 | team | Drone1 going to P02 |
| 46 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 46 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 56 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 56 | Drone3 | team | Drone3 going to P07 |
| 65 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 66 | Drone1 | team | Drone1 going to P09 |
| 66 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 76 | Drone2 | team | Drone2 going to P10 |
| 94 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 95 | Drone4 | team | Drone4 going to P01 |
| 96 | Drone1 | team | Drone1 going to P09 |
| 104 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 104 | Drone1 | team | Drone1 holding at P09 to avoid Drone2 |
| 125 | Drone4 | team | Drone4 going to P02 |
| 131 | Drone2 | team | Drone2 going to P12 |
| 134 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 134 | Drone1 | team | Drone1 going to P13 |
| 143 | Drone1 | team | Drone1 going to P10 |
| 144 | Drone2 | team | Drone2 going to P01 |
| 144 | Drone3 | team | Drone3 going to P05 |
| 145 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 157 | Drone3 | team | Drone3 going to P07 |
| 167 | Drone1 | team | Drone1 going to P12 |
| 170 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 175 | Drone4 | team | Drone4 going to P09 |
| 180 | Drone1 | team | Drone1 going to P05 |
| 180 | Drone3 | team | Drone3 going to P10 |
| 194 | Drone2 | team | Drone2 going to P02 |
| 198 | Drone3 | team | Drone3 going to P07 |
| 200 | Drone4 | team | Drone4 going to P13 |
| 209 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 212 | Drone1 | team | Drone1 holding at P05 to avoid Drone3 |
| 214 | Drone2 | team | Drone2 going to P01 |
| 216 | Drone3 | team | Drone3 going to P10 |
| 234 | Drone3 | team | Drone3 going to P12 |
| 234 | Drone2 | team | Drone2 going to P02 |
| 239 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 242 | Drone1 | team | Drone1 going to P07 |
| 246 | Drone3 | team | Drone3 going to P09 |
| 254 | Drone2 | team | Drone2 going to P05 |
| 254 | Drone1 | team | Drone1 going to P10 |
| 269 | Drone4 | team | Drone4 going to P07 |
| 272 | Drone1 | team | Drone1 going to P12 |
| 282 | Drone3 | team | Drone3 going to P13 |
| 285 | Drone1 | team | Drone1 going to P01 |
| 290 | Drone3 | team | Drone3 going to P02 |
| 292 | Drone2 | team | Drone2 going to P09 |
| 310 | Drone4 | team | Drone4 going to P10 |
| 323 | Drone3 | team | Drone3 going to P05 |
| 328 | Drone4 | team | Drone4 going to P12 |
| 336 | Drone1 | team | Drone1 going to P02 |
| 338 | Drone2 | team | Drone2 going to P13 |
| 340 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 346 | Drone2 | team | Drone2 going to P07 |
| 356 | Drone1 | team | Drone1 going to P09 |
| 360 | Drone3 | team | Drone3 going to P01 |
| 370 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 380 | Drone1 | team | Drone1 going to P13 |
| 387 | Drone2 | team | Drone2 going to P10 |
| 389 | Drone1 | team | Drone1 going to P02 |
| 390 | Drone3 | team | Drone3 going to P05 |
| 400 | Drone4 | team | Drone4 going to P07 |
| 405 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 415 | Drone2 | team | Drone2 going to P12 |
| 420 | Drone3 | team | Drone3 going to P01 |
| 420 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 422 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 428 | Drone2 | team | Drone2 going to P09 |
| 432 | Drone1 | team | Drone1 going to P05 |
| 450 | Drone3 | team | Drone3 going to P02 |
| 450 | Drone4 | team | Drone4 going to P10 |
| 463 | Drone2 | team | Drone2 going to P13 |
| 468 | Drone4 | team | Drone4 going to P12 |
| 469 | Drone1 | team | Drone1 going to P07 |
| 470 | Drone3 | team | Drone3 going to P01 |
| 472 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 481 | Drone4 | team | Drone4 going to P02 |
| 482 | Drone2 | team | Drone2 going to P09 |
| 482 | Drone1 | team | Drone1 going to P10 |
| 490 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 490 | Drone3 | team | Drone3 going to P05 |
| 500 | Drone1 | team | Drone1 going to P07 |
| 500 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 510 | Drone2 | team | Drone2 going to P01 |
| 518 | Drone1 | team | Drone1 going to P10 |
| 520 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 530 | Drone3 | team | Drone3 going to P07 |
| 531 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 536 | Drone1 | team | Drone1 going to P12 |
| 543 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 548 | Drone1 | team | Drone1 going to P13 |
| 552 | Drone2 | team | Drone2 going to P05 |
| 553 | Drone3 | team | Drone3 going to P10 |
| 561 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 571 | Drone3 | team | Drone3 going to P07 |
| 580 | Drone1 | team | Drone1 going to P09 |
| 582 | Drone2 | team | Drone2 going to P01 |
| 589 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 589 | Drone3 | team | Drone3 going to P10 |
| 591 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 599 | Drone1 | team | Drone1 going to P13 |
| 607 | Drone3 | team | Drone3 going to P07 |
| 608 | Drone1 | team | Drone1 going to P05 |
| 612 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 621 | Drone4 | team | Drone4 going to P09 |
| 622 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 625 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 632 | Drone2 | team | Drone2 going to P02 to cover priority place |
| 635 | Drone3 | team | Drone3 going to P10 |
| 646 | Drone4 | team | Drone4 going to P13 |
| 652 | Drone2 | team | Drone2 going to P01 to cover priority place |
| 653 | Drone3 | team | Drone3 going to P07 |
| 655 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 656 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 666 | Drone1 | team | Drone1 going to P02 to cover priority place |
| 671 | Drone3 | team | Drone3 going to P10 |
| 672 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 682 | Drone2 | team | Drone2 going to P05 |
| 685 | Drone4 | team | Drone4 going to P07 |
| 689 | Drone3 | team | Drone3 going to P12 |
| 702 | Drone3 | team | Drone3 going to P10 |
| 703 | Drone1 | team | Drone1 going to P01 to cover priority place |
| 712 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 714 | Drone3 | team | Drone3 going to P12 |
| 722 | Drone2 | team | Drone2 going to P02 to cover priority place |
| 723 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 726 | Drone4 | team | Drone4 going to P10 |
| 727 | Drone3 | team | Drone3 going to P13 |
| 733 | Drone1 | team | Drone1 going to P05 |
| 744 | Drone4 | team | Drone4 going to P07 |
| 759 | Drone3 | team | Drone3 going to P09 |
| 760 | Drone2 | team | Drone2 going to P01 to cover priority place |
| 762 | Drone4 | team | Drone4 going to P12 |
| 763 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 767 | Drone3 | team | Drone3 going to P10 |
| 773 | Drone1 | team | Drone1 going to P07 |
| 780 | Drone2 | team | Drone2 going to P02 to cover priority place |
| 782 | Drone4 | team | Drone4 going to P09 |
| 786 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 792 | Drone3 | team | Drone3 going to P12 |
| 800 | Drone2 | team | Drone2 going to P01 to cover priority place |
| 805 | Drone3 | team | Drone3 going to P13 |
| 806 | Drone1 | team | Drone1 going to P10 |
| 817 | Drone4 | team | Drone4 going to P02 |
| 820 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 824 | Drone1 | team | Drone1 going to P07 |
| 837 | Drone3 | team | Drone3 going to P09 |
| 842 | Drone1 | team | Drone1 going to P10 |
| 842 | Drone4 | team | Drone4 going to P05 |
| 845 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 850 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 855 | Drone3 | team | Drone3 going to P02 |
| 860 | Drone2 | team | Drone2 going to P07 |
| 860 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 870 | Drone1 | team | Drone1 going to P09 |
| 880 | Drone4 | team | Drone4 going to P01 |
| 880 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 890 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 895 | Drone1 | team | Drone1 going to P13 |
| 895 | Drone2 | team | Drone2 going to P10 |
| 904 | Drone1 | team | Drone1 going to P05 |
| 910 | Drone4 | team | Drone4 holding to avoid Drone3 at P02 |
| 910 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 913 | Drone2 | team | Drone2 going to P07 |
| 920 | Drone4 | team | Drone4 holding to avoid Drone3 at P02 |
| 930 | Drone4 | team | Drone4 holding to avoid Drone3 at P02 |
| 930 | Drone3 | team | Drone3 going to P09 |
| 931 | Drone2 | team | Drone2 going to P10 |
| 940 | Drone4 | team | Drone4 holding to avoid Drone3 at P02 |
| 949 | Drone2 | team | Drone2 going to P12 |
| 950 | Drone4 | team | Drone4 going to P02 |
| 952 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 955 | Drone3 | team | Drone3 going to P13 |
| 962 | Drone1 | team | Drone1 going to P01 |
| 962 | Drone2 | team | Drone2 going to P10 |
| 964 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 970 | Drone4 | team | Drone4 holding to avoid Drone1 at P01 |
| 974 | Drone3 | team | Drone3 going to P07 |
| 974 | Drone2 | team | Drone2 going to P12 |
| 980 | Drone4 | team | Drone4 going to P05 |
| 987 | Drone2 | team | Drone2 going to P09 |
| 992 | Drone1 | team | Drone1 going to P02 |
| 1012 | Drone1 | team | Drone1 going to P01 |
| 1015 | Drone3 | team | Drone3 going to P10 |
| 1017 | Drone4 | team | Drone4 holding to avoid Drone1 at P02 |
| 1022 | Drone2 | team | Drone2 going to P13 |
| 1027 | Drone4 | team | Drone4 going to P04 |
| 1031 | Drone2 | team | Drone2 going to P02 |
| 1032 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 1033 | Drone3 | team | Drone3 going to P07 |
... and 141 more, in the record.

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 101.3 s before the order, 108.4 s after it (18 visits after)
  - P02: longest wait 79.8 s before the order, 107.9 s after it (17 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 39.8 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1734 s, Drone2 1660 s, Drone3 1706 s, Drone4 1653 s

## Reports to Command (3)

- 1661 s, Drone2: Drone2 has finished its mission and is reporting
- 1707 s, Drone3: Drone3 has finished its mission and is reporting
- 1734 s, Drone1: Drone1 has finished its mission and is reporting

The model was asked 449 times: 4268.3 s in all, median 10.74 s, longest 12.74 s; 2923637 tokens, the largest single choice 14191. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1734 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.9 m in the air, all landed on their pads.
