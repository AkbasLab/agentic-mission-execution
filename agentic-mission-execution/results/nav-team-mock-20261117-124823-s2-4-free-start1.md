# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-17T12:48:20, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone4 at 1.28 s, Drone3 at 2.45 s, Drone1 at 2.58 s, Drone2 at 3.56 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 27 | 8 | 4 | 7 | 8 | 104 |
| P02 | 29 | 9 | 8 | 8 | 4 | 137 |
| P05 | 21 | 7 | 5 | 4 | 5 | 142 |
| P07 | 31 | 5 | 6 | 10 | 10 | 172 |
| P09 | 34 | 7 | 10 | 11 | 6 | 177 |
| P10 | 31 | 6 | 8 | 7 | 10 | 165 |
| P12 | 22 | 4 | 6 | 5 | 7 | 188 |
| P13 | 26 | 6 | 7 | 7 | 6 | 171 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 6331 | 21.6 | 1 | 95 | 1 | 0 | 95 | 53 at 5 m/s |
| Drone2 | 6770 | 21.8 | 1 | 84 | 1 | 0 | 84 | 53 at 5 m/s |
| Drone3 | 7061 | 20.4 | 1 | 84 | 1 | 0 | 84 | 58 at 5 m/s |
| Drone4 | 7870 | 21.3 | 2 | 77 | 1 | 0 | 76 | 57 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 6 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1484. Drones in the air are routed 10 m apart.

## What was said (339 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone4 | team | Drone4 heading to P01 |
| 8 | Drone3 | team | Drone3 waiting for Drone4 to pass |
| 9 | Drone1 | team | Drone1 waiting for Drone4 to pass |
| 10 | Drone2 | team | Drone2 waiting for Drone3 to move |
| 18 | Drone3 | team | Drone3 heading to P05 |
| 20 | Drone2 | team | Drone2 waiting for Drone4 to pass |
| 24 | Drone1 | team | Drone1 waiting for Drone4 to pass |
| 30 | Drone2 | team | Drone2 heading to P02 |
| 34 | Drone1 | team | Drone1 waiting for Drone2 to pass |
| 44 | Drone1 | team | Drone1 waiting for space to head to P07 |
| 47 | Drone4 | team | Drone4 heading to P07 |
| 48 | Drone3 | team | Drone3 waiting for Drone4 to pass |
| 54 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 58 | Drone3 | team | Drone3 waiting for Drone4 to pass |
| 64 | Drone1 | team | Drone1 heading to P01 |
| 83 | Drone4 | team | Drone4 heading to P10 |
| 88 | Drone3 | team | Drone3 waiting for Drone4 to pass |
| 89 | Drone2 | team | Drone2 waiting for Drone4 to pass |
| 98 | Drone3 | team | Drone3 heading to P07 |
| 99 | Drone2 | team | Drone2 waiting for Drone3 to move |
| 101 | Drone4 | team | Drone4 heading to P12 |
| 103 | Drone1 | team | Drone1 waiting for space to head to P05 |
| 109 | Drone2 | team | Drone2 heading to P05 |
| 111 | Drone3 | team | Drone3 heading to P10 |
| 113 | Drone1 | team | Drone1 waiting for space to head to P02 |
| 113 | Drone4 | team | Drone4 heading to P13 |
| 123 | Drone1 | team | Drone1 heading to P02 |
| 129 | Drone3 | team | Drone3 heading to P12 |
| 141 | Drone3 | team | Drone3 heading to P09 |
| 143 | Drone1 | team | Drone1 heading to P07 |
| 146 | Drone2 | team | Drone2 waiting for space to head to P07 |
| 156 | Drone2 | team | Drone2 waiting for space to head to P07 |
| 177 | Drone4 | team | Drone4 heading to P02 |
| 177 | Drone3 | team | Drone3 heading to P13 |
| 184 | Drone1 | team | Drone1 heading to P10 |
| 185 | Drone3 | team | Drone3 waiting for space to head to P01 |
| 186 | Drone2 | team | Drone2 waiting for space to head to P07 |
| 195 | Drone3 | team | Drone3 waiting for space to head to P01 |
| 196 | Drone2 | team | Drone2 heading to P07 |
| 197 | Drone4 | team | Drone4 waiting to avoid collision with Drone2 |
| 202 | Drone1 | team | Drone1 heading to P12 |
| 205 | Drone3 | team | Drone3 heading to P01 |
| 207 | Drone4 | team | Drone4 heading to P05 |
| 209 | Drone2 | team | Drone2 waiting for space to head to P10 |
| 214 | Drone1 | team | Drone1 waiting for space to continue patrol |
| 219 | Drone2 | team | Drone2 heading to P10 |
| 224 | Drone1 | team | Drone1 heading to P13 |
| 237 | Drone2 | team | Drone2 heading to P12 |
| 244 | Drone4 | team | Drone4 heading to P09 |
| 250 | Drone2 | team | Drone2 waiting for space to head to P13 |
| 256 | Drone3 | team | Drone3 heading to P02 |
| 256 | Drone1 | team | Drone1 waiting for space to head to P09 |
| 260 | Drone2 | team | Drone2 waiting for space to head to P13 |
| 266 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 270 | Drone2 | team | Drone2 waiting for space to head to P13 |
| 276 | Drone3 | team | Drone3 heading to P07 |
| 276 | Drone1 | team | Drone1 waiting for space to continue patrol |
| 280 | Drone2 | team | Drone2 waiting for space to head to P13 |
| 286 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 290 | Drone2 | team | Drone2 heading to P01 |
| 290 | Drone4 | team | Drone4 heading to P10 |
| 296 | Drone1 | team | Drone1 waiting for space to head to P09 |
| 306 | Drone1 | team | Drone1 heading to P09 |
| 315 | Drone1 | team | Drone1 heading to P13 |
| 315 | Drone4 | team | Drone4 heading to P12 |
| 316 | Drone3 | team | Drone3 heading to P05 |
| 323 | Drone1 | team | Drone1 heading to P09 |
| 328 | Drone4 | team | Drone4 heading to P07 |
| 329 | Drone3 | team | Drone3 heading to P02 |
| 332 | Drone1 | team | Drone1 heading to P13 |
| 340 | Drone2 | team | Drone2 heading to P05 |
| 340 | Drone1 | team | Drone1 heading to P09 |
| 348 | Drone4 | team | Drone4 heading to P10 |
| 349 | Drone1 | team | Drone1 waiting for space to head to P07 |
| 359 | Drone1 | team | Drone1 heading to P01 |
| 366 | Drone4 | team | Drone4 heading to P07 |
| 367 | Drone3 | team | Drone3 waiting for space to head to P09 |
| 370 | Drone2 | team | Drone2 waiting for space to head to P07 |
| 377 | Drone3 | team | Drone3 heading to P09 |
| 384 | Drone4 | team | Drone4 heading to P10 |
| 390 | Drone2 | team | Drone2 waiting for space to head to P07 |
| 400 | Drone2 | team | Drone2 heading to P07 |
| 401 | Drone1 | team | Drone1 heading to P02 |
| 402 | Drone4 | team | Drone4 heading to P12 |
| 402 | Drone3 | team | Drone3 heading to P13 |
| 410 | Drone3 | team | Drone3 waiting for space to head to P01 |
| 413 | Drone2 | team | Drone2 heading to P10 |
| 414 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone3 |
| 420 | Drone3 | team | Drone3 waiting for space to head to P01 |
| 421 | Drone1 | team | Drone1 heading to P05 |
| 424 | Drone4 | team | Drone4 heading to P01 |
| 430 | Drone3 | team | Drone3 waiting for space to head to P02 |
| 431 | Drone2 | team | Drone2 waiting for space to head to P07 |
| 440 | Drone3 | team | Drone3 heading to P02 |
| 441 | Drone2 | team | Drone2 heading to P07 |
| 458 | Drone1 | team | Drone1 waiting for space to head to P07 |
| 459 | Drone2 | team | Drone2 heading to P10 |
| 468 | Drone1 | team | Drone1 waiting for space to head to P07 |
| 473 | Drone3 | team | Drone3 heading to P07 |
| 475 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone3 |
| 477 | Drone2 | team | Drone2 heading to P12 |
| 478 | Drone1 | team | Drone1 waiting for space to head to P02 |
| 485 | Drone4 | team | Drone4 heading to P09 |
| 488 | Drone1 | team | Drone1 waiting for space to head to P07 |
| 490 | Drone2 | team | Drone2 heading to P13 |
| 498 | Drone1 | team | Drone1 heading to P01 |
| 513 | Drone3 | team | Drone3 heading to P10 |
| 522 | Drone2 | team | Drone2 heading to P02 |
| 528 | Drone1 | team | Drone1 heading to P05 |
| 529 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone2 |
| 531 | Drone3 | team | Drone3 heading to P12 |
| 539 | Drone4 | team | Drone4 heading to P13 |
| 544 | Drone3 | team | Drone3 heading to P01 |
| 547 | Drone4 | team | Drone4 heading to P07 |
| 554 | Drone2 | team | Drone2 heading to P09 |
| 558 | Drone1 | team | Drone1 waiting for space to head to P07 |
| 579 | Drone2 | team | Drone2 heading to P10 |
| 588 | Drone1 | team | Drone1 heading to P02 |
| 588 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 594 | Drone3 | team | Drone3 waiting for space to head to P05 |
| 604 | Drone2 | team | Drone2 heading to P12 |
| 604 | Drone3 | team | Drone3 heading to P05 |
| 608 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 617 | Drone2 | team | Drone2 heading to P13 |
| 618 | Drone4 | team | Drone4 heading to P10 |
| 626 | Drone1 | team | Drone1 waiting for space to head to P07 |
| 634 | Drone3 | team | Drone3 heading to P07 |
| 636 | Drone1 | team | Drone1 heading to P01 |
| 636 | Drone4 | team | Drone4 heading to P12 |
| 647 | Drone3 | team | Drone3 heading to P10 |
| 649 | Drone2 | team | Drone2 heading to P09 |
| 649 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone3 |
| 656 | Drone1 | team | Drone1 heading to P02 |
| 657 | Drone2 | team | Drone2 heading to P13 |
| 665 | Drone3 | team | Drone3 heading to P07 |
| 666 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 669 | Drone4 | team | Drone4 heading to P01 |
| 676 | Drone2 | team | Drone2 heading to P10 |
| 676 | Drone1 | team | Drone1 heading to P05 |
| 683 | Drone3 | team | Drone3 waiting for space to head to P02 |
| 693 | Drone3 | team | Drone3 heading to P02 |
| 700 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone3 |
| 710 | Drone2 | team | Drone2 heading to P07 |
| 713 | Drone1 | team | Drone1 waiting for space to head to P07 |
| 719 | Drone4 | team | Drone4 heading to P09 |
| 728 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone4 |
| 735 | Drone3 | team | Drone3 heading to P01 |
| 738 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone3 |
| 743 | Drone1 | team | Drone1 waiting for space to head to P07 |
| 748 | Drone2 | team | Drone2 heading to P02 |
| 753 | Drone1 | team | Drone1 waiting for space to head to P07 |
| 755 | Drone3 | team | Drone3 waiting for space to head to P07 |
| 763 | Drone1 | team | Drone1 heading to P07 |
| 763 | Drone4 | team | Drone4 heading to P13 |
| 765 | Drone3 | team | Drone3 waiting for space to head to P05 |
| 772 | Drone4 | team | Drone4 heading to P10 |
| 775 | Drone3 | team | Drone3 heading to P05 |
| 776 | Drone1 | team | Drone1 waiting for space to head to P10 |
| 790 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone4 |
| 796 | Drone4 | team | Drone4 heading to P01 |
| 796 | Drone1 | team | Drone1 waiting for space to head to P10 |
| 800 | Drone2 | team | Drone2 heading to P09 |
| 805 | Drone3 | team | Drone3 waiting for space to head to P02 |
| 806 | Drone1 | team | Drone1 heading to P10 |
| 815 | Drone3 | team | Drone3 waiting for space to head to P02 |
| 824 | Drone1 | team | Drone1 heading to P12 |
| 825 | Drone2 | team | Drone2 heading to P13 |
| 825 | Drone3 | team | Drone3 heading to P07 |
| 833 | Drone2 | team | Drone2 heading to P09 |
| 836 | Drone4 | team | Drone4 heading to P02 |
| 837 | Drone1 | team | Drone1 waiting for space to head to P13 |
| 838 | Drone3 | team | Drone3 heading to P10 |
| 842 | Drone2 | team | Drone2 heading to P13 |
| 847 | Drone1 | team | Drone1 waiting for space to head to P13 |
| 850 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone4 |
| 856 | Drone4 | team | Drone4 heading to P05 |
| 856 | Drone3 | team | Drone3 heading to P09 |
| 860 | Drone2 | team | Drone2 heading to P01 |
| 867 | Drone1 | team | Drone1 heading to P02 |
| 881 | Drone3 | team | Drone3 heading to P13 |
| 890 | Drone3 | team | Drone3 heading to P12 |
| 893 | Drone4 | team | Drone4 heading to P07 |
| 906 | Drone4 | team | Drone4 heading to P10 |
| 911 | Drone2 | team | Drone2 heading to P05 |
| 917 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 922 | Drone3 | team | Drone3 heading to P01 |
| 924 | Drone4 | team | Drone4 heading to P07 |
| 927 | Drone1 | team | Drone1 heading to P09 |
| 941 | Drone2 | team | Drone2 heading to P02 |
| 942 | Drone4 | team | Drone4 heading to P10 |
| 952 | Drone1 | team | Drone1 heading to P13 |
| 960 | Drone4 | team | Drone4 heading to P12 |
| 961 | Drone1 | team | Drone1 heading to P05 |
| 972 | Drone3 | team | Drone3 waiting for space to head to P07 |
| 973 | Drone4 | team | Drone4 heading to P13 |
| 978 | Drone2 | team | Drone2 heading to P07 |
| 1002 | Drone3 | team | Drone3 heading to P02 |
| 1005 | Drone4 | team | Drone4 heading to P09 |
| 1009 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 1013 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
... and 139 more, in the record.

The model was asked 451 times: 3903.1 s in all, median 10.02 s, longest 14.40 s; 2653425 tokens, the largest single choice 12120. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1896 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
