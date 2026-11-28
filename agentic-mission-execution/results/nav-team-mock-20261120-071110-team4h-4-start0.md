# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-20T07:11:05, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 217 | 56 | 45 | 53 | 63 | 408 |
| P02 | 214 | 52 | 50 | 49 | 63 | 462 |
| P05 | 179 | 40 | 44 | 45 | 50 | 444 |
| P07 | 252 | 57 | 67 | 55 | 73 | 398 |
| P09 | 219 | 54 | 46 | 57 | 62 | 573 |
| P10 | 249 | 63 | 67 | 54 | 65 | 439 |
| P12 | 179 | 42 | 44 | 45 | 48 | 480 |
| P13 | 153 | 36 | 33 | 38 | 46 | 556 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 51089 | 19.8 | 8 | 595 | 8 | 0 | 594 | 409 at 5 m/s |
| Drone2 | 49244 | 20.0 | 8 | 598 | 7 | 0 | 595 | 402 at 5 m/s, 2 at 8 m/s |
| Drone3 | 50590 | 19.9 | 8 | 584 | 9 | 0 | 581 | 404 at 5 m/s, 1 at 8 m/s |
| Drone4 | 60909 | 20.2 | 9 | 695 | 5 | 0 | 694 | 178 at 5 m/s, 301 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone2 and Drone3, at 26 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 10035. Drones in the air are routed 10 m apart.

## What was said (2464 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone1 | team | Drone1 heading to P01 |
| 6 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 6 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 16 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 16 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 21 | Drone4 | team | Drone4 heading to P05 |
| 26 | Drone2 | team | Drone2 heading to P02 |
| 26 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 36 | Drone3 | team | Drone3 heading to P07 |
| 46 | Drone1 | team | Drone1 heading to P09 |
| 50 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 74 | Drone3 | team | Drone3 heading to P10 |
| 80 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 85 | Drone2 | team | Drone2 heading to P07 |
| 90 | Drone1 | team | Drone1 heading to P13 |
| 92 | Drone3 | team | Drone3 heading to P12 |
| 95 | Drone4 | team | Drone4 heading to P01 |
| 98 | Drone1 | team | Drone1 heading to P02 |
| 104 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 114 | Drone3 | team | Drone3 heading to P13 |
| 125 | Drone4 | team | Drone4 heading to P05 |
| 126 | Drone2 | team | Drone2 heading to P10 |
| 130 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 140 | Drone1 | team | Drone1 heading to P07 |
| 144 | Drone2 | team | Drone2 heading to P12 |
| 146 | Drone3 | team | Drone3 heading to P09 |
| 155 | Drone3 | team | Drone3 heading to P01 |
| 155 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 156 | Drone2 | team | Drone2 heading to P13 |
| 181 | Drone1 | team | Drone1 heading to P10 |
| 185 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 188 | Drone2 | team | Drone2 heading to P09 |
| 197 | Drone2 | team | Drone2 heading to P13 |
| 197 | Drone3 | team | Drone3 heading to P02 |
| 199 | Drone1 | team | Drone1 heading to P07 |
| 200 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 205 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 215 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 215 | Drone4 | team | Drone4 heading to P01 |
| 217 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 217 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 225 | Drone2 | team | Drone2 heading to P09 |
| 227 | Drone3 | team | Drone3 heading to P05 |
| 227 | Drone1 | team | Drone1 heading to P10 |
| 234 | Drone2 | team | Drone2 heading to P13 |
| 242 | Drone2 | team | Drone2 heading to P02 |
| 245 | Drone1 | team | Drone1 heading to P07 |
| 245 | Drone4 | team | Drone4 heading to P09 |
| 263 | Drone1 | team | Drone1 heading to P10 |
| 264 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 274 | Drone3 | team | Drone3 heading to P07 |
| 275 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 281 | Drone1 | team | Drone1 heading to P12 |
| 285 | Drone2 | team | Drone2 heading to P05 |
| 287 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 289 | Drone4 | team | Drone4 heading to P13 |
| 294 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 297 | Drone3 | team | Drone3 heading to P10 |
| 298 | Drone4 | team | Drone4 heading to P01 |
| 315 | Drone3 | team | Drone3 heading to P07 |
| 322 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 324 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 333 | Drone3 | team | Drone3 heading to P09 |
| 334 | Drone1 | team | Drone1 heading to P13 |
| 342 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 348 | Drone4 | team | Drone4 heading to P02 |
| 352 | Drone2 | team | Drone2 heading to P07 |
| 365 | Drone2 | team | Drone2 heading to P10 |
| 366 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 368 | Drone4 | team | Drone4 heading to P05 |
| 374 | Drone3 | team | Drone3 holding to avoid Drone1 at P13 |
| 376 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 383 | Drone2 | team | Drone2 heading to P12 |
| 384 | Drone3 | team | Drone3 heading to P01 |
| 386 | Drone1 | team | Drone1 holding to avoid Drone3 at P09 |
| 396 | Drone1 | team | Drone1 heading to P09 |
| 396 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 404 | Drone1 | team | Drone1 heading to P10 |
| 406 | Drone2 | team | Drone2 heading to P02 |
| 406 | Drone4 | team | Drone4 heading to P07 |
| 419 | Drone4 | team | Drone4 holding to avoid Drone1 at P10 |
| 426 | Drone3 | team | Drone3 heading to P05 |
| 429 | Drone1 | team | Drone1 holding to avoid Drone3 at P01 |
| 439 | Drone4 | team | Drone4 holding to avoid Drone1 at P10 |
| 439 | Drone1 | team | Drone1 heading to P01 |
| 456 | Drone2 | team | Drone2 heading to P13 |
| 456 | Drone3 | team | Drone3 holding to avoid Drone2 at P02 |
| 459 | Drone4 | team | Drone4 heading to P10 |
| 466 | Drone3 | team | Drone3 holding to avoid Drone4 at P07 |
| 476 | Drone3 | team | Drone3 heading to P07 |
| 477 | Drone4 | team | Drone4 heading to P12 |
| 479 | Drone1 | team | Drone1 heading to P02 |
| 489 | Drone2 | team | Drone2 heading to P09 |
| 489 | Drone3 | team | Drone3 heading to P10 |
| 489 | Drone4 | team | Drone4 holding to avoid Drone2 at P13 |
| 497 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 499 | Drone1 | team | Drone1 heading to P05 |
| 507 | Drone2 | team | Drone2 heading to P01 |
| 507 | Drone3 | team | Drone3 heading to P07 |
| 509 | Drone4 | team | Drone4 heading to P13 |
| 525 | Drone3 | team | Drone3 heading to P10 |
| 536 | Drone1 | team | Drone1 heading to P07 |
| 541 | Drone4 | team | Drone4 heading to P09 |
| 543 | Drone3 | team | Drone3 heading to P12 |
| 549 | Drone2 | team | Drone2 heading to P02 |
| 550 | Drone1 | team | Drone1 holding to avoid Drone3 at P10 |
| 550 | Drone4 | team | Drone4 heading to P05 |
| 556 | Drone3 | team | Drone3 holding to avoid Drone2 at P02 |
| 560 | Drone1 | team | Drone1 heading to P10 |
| 566 | Drone3 | team | Drone3 heading to P01 |
| 569 | Drone2 | team | Drone2 heading to P13 |
| 578 | Drone1 | team | Drone1 heading to P07 |
| 596 | Drone1 | team | Drone1 heading to P10 |
| 596 | Drone4 | team | Drone4 heading to P02 |
| 602 | Drone2 | team | Drone2 heading to P09 |
| 610 | Drone2 | team | Drone2 heading to P13 |
| 614 | Drone1 | team | Drone1 heading to P07 |
| 616 | Drone3 | team | Drone3 heading to P05 |
| 619 | Drone2 | team | Drone2 heading to P09 |
| 627 | Drone2 | team | Drone2 heading to P01 |
| 632 | Drone1 | team | Drone1 heading to P10 |
| 633 | Drone4 | team | Drone4 holding to avoid Drone1 at P07 |
| 646 | Drone3 | team | Drone3 heading to P07 |
| 650 | Drone1 | team | Drone1 heading to P12 |
| 653 | Drone4 | team | Drone4 heading to P13 |
| 659 | Drone3 | team | Drone3 holding to avoid Drone1 at P10 |
| 662 | Drone1 | team | Drone1 heading to P10 |
| 669 | Drone2 | team | Drone2 heading to P02 |
| 669 | Drone3 | team | Drone3 heading to P09 |
| 674 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 684 | Drone1 | team | Drone1 heading to P07 |
| 686 | Drone4 | team | Drone4 holding to avoid Drone1 at P10 |
| 689 | Drone2 | team | Drone2 heading to P05 |
| 702 | Drone1 | team | Drone1 heading to P12 |
| 706 | Drone4 | team | Drone4 holding to avoid Drone3 at P01 |
| 710 | Drone3 | team | Drone3 heading to P10 |
| 722 | Drone1 | team | Drone1 holding to avoid Drone4 at P13 |
| 726 | Drone4 | team | Drone4 heading to P01 |
| 727 | Drone2 | team | Drone2 heading to P07 |
| 732 | Drone1 | team | Drone1 holding to avoid Drone4 at P13 |
| 735 | Drone3 | team | Drone3 heading to P02 |
| 740 | Drone2 | team | Drone2 holding to avoid Drone3 at P10 |
| 742 | Drone1 | team | Drone1 holding to avoid Drone3 at P10 |
| 750 | Drone2 | team | Drone2 heading to P10 |
| 752 | Drone1 | team | Drone1 holding to avoid Drone2 at P10 |
| 768 | Drone1 | team | Drone1 holding to avoid Drone2 at P10 |
| 768 | Drone2 | team | Drone2 heading to P07 |
| 773 | Drone3 | team | Drone3 heading to P05 |
| 776 | Drone4 | team | Drone4 holding to avoid Drone3 at P02 |
| 778 | Drone1 | team | Drone1 holding to avoid Drone2 at P10 |
| 786 | Drone2 | team | Drone2 heading to P10 |
| 788 | Drone1 | team | Drone1 heading to P13 |
| 796 | Drone4 | team | Drone4 heading to P02 |
| 804 | Drone2 | team | Drone2 heading to P07 |
| 811 | Drone3 | team | Drone3 heading to P01 |
| 816 | Drone4 | team | Drone4 heading to P09 |
| 820 | Drone1 | team | Drone1 holding to avoid Drone4 at P09 |
| 822 | Drone2 | team | Drone2 heading to P10 |
| 840 | Drone2 | team | Drone2 heading to P12 |
| 841 | Drone3 | team | Drone3 heading to P02 |
| 841 | Drone4 | team | Drone4 holding to avoid Drone3 at P01 |
| 850 | Drone1 | team | Drone1 heading to P05 |
| 852 | Drone2 | team | Drone2 holding to avoid Drone1 at P13 |
| 861 | Drone3 | team | Drone3 heading to P07 |
| 861 | Drone4 | team | Drone4 heading to P13 |
| 862 | Drone2 | team | Drone2 heading to P10 |
| 870 | Drone4 | team | Drone4 heading to P09 |
| 875 | Drone2 | team | Drone2 heading to P12 |
| 878 | Drone4 | team | Drone4 holding to avoid Drone2 at P10 |
| 887 | Drone2 | team | Drone2 heading to P01 |
| 898 | Drone1 | team | Drone1 heading to P02 |
| 898 | Drone4 | team | Drone4 heading to P10 |
| 901 | Drone3 | team | Drone3 holding to avoid Drone2 at P10 |
| 911 | Drone3 | team | Drone3 heading to P05 |
| 923 | Drone4 | team | Drone4 heading to P07 |
| 924 | Drone3 | team | Drone3 holding to avoid Drone4 at P07 |
| 935 | Drone1 | team | Drone1 heading to P09 |
| 938 | Drone2 | team | Drone2 holding to avoid Drone1 at P02 |
| 941 | Drone4 | team | Drone4 heading to P10 |
| 944 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 948 | Drone2 | team | Drone2 heading to P02 |
| 954 | Drone3 | team | Drone3 heading to P07 |
| 959 | Drone4 | team | Drone4 heading to P12 |
| 960 | Drone1 | team | Drone1 heading to P13 |
| 967 | Drone3 | team | Drone3 holding to avoid Drone4 at P10 |
| 968 | Drone2 | team | Drone2 heading to P05 |
| 968 | Drone1 | team | Drone1 heading to P09 |
| 972 | Drone4 | team | Drone4 heading to P01 |
| 977 | Drone1 | team | Drone1 heading to P10 |
| 977 | Drone3 | team | Drone3 holding to avoid Drone1 at P10 |
| 1002 | Drone1 | team | Drone1 heading to P02 |
| 1005 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 1007 | Drone3 | team | Drone3 holding to avoid Drone1 at P10 |
| 1015 | Drone2 | team | Drone2 heading to P10 |
| 1017 | Drone3 | team | Drone3 heading to P09 |
| 1022 | Drone4 | team | Drone4 holding to avoid Drone2 at P05 |
| 1032 | Drone4 | team | Drone4 heading to P05 |
| 1040 | Drone1 | team | Drone1 heading to P07 |
| 1043 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 1053 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
... and 2264 more, in the record.

The model was asked 3189 times: 28349.7 s in all, median 10.15 s, longest 14.93 s; 19114329 tokens, the largest single choice 12340. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

14506 s of the mock's clock.

**Mission: NOT MET** — Drone1's battery fell to 19.8 %, under its 20 % reserve; Drone3's battery fell to 19.9 %, under its 20 % reserve.
