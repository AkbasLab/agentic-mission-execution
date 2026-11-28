# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-21T04:21:08, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **0**: the agents began Drone3 at 1.29 s, Drone2 at 2.22 s, Drone1 at 2.66 s, Drone4 at 4.22 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 229 | 75 | 56 | 47 | 51 | 184 |
| P02 | 235 | 80 | 56 | 48 | 51 | 184 |
| P05 | 195 | 60 | 48 | 44 | 43 | 227 |
| P07 | 281 | 102 | 53 | 72 | 54 | 184 |
| P09 | 245 | 80 | 54 | 51 | 60 | 288 |
| P10 | 283 | 94 | 64 | 67 | 58 | 184 |
| P12 | 180 | 53 | 42 | 43 | 42 | 292 |
| P13 | 173 | 53 | 34 | 38 | 48 | 292 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 72949 | 20.9 | 9 | 781 | 4 | 0 | 780 | 48 at 5 m/s, 548 at 8 m/s |
| Drone2 | 52483 | 20.5 | 8 | 556 | 4 | 0 | 555 | 412 at 5 m/s |
| Drone3 | 52388 | 20.1 | 8 | 556 | 4 | 0 | 554 | 411 at 5 m/s, 2 at 8 m/s |
| Drone4 | 49833 | 20.1 | 8 | 610 | 6 | 0 | 606 | 404 at 5 m/s, 3 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 5 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 9499. Drones in the air are routed 10 m apart.

## What was said (2495 messages)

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
| 212 | Drone4 | team | Drone4 heading to P01 |
| 212 | Drone2 | team | Drone2 heading to P02 |
| 219 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 221 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P09 |
| 229 | Drone1 | team | Drone1 heading to P05 |
| 231 | Drone3 | team | Drone3 heading to P09 |
| 237 | Drone1 | team | Drone1 holding to avoid collision with Drone4 at P01 |
| 237 | Drone2 | team | Drone2 heading to P07 |
| 239 | Drone3 | team | Drone3 heading to P13 |
| 248 | Drone3 | team | Drone3 heading to P02 |
| 263 | Drone4 | team | Drone4 heading to P09 |
| 267 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 277 | Drone1 | team | Drone1 heading to P01 |
| 278 | Drone2 | team | Drone2 heading to P10 |
| 280 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P05 |
| 290 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P05 |
| 296 | Drone2 | team | Drone2 heading to P12 |
| 297 | Drone1 | team | Drone1 heading to P07 |
| 300 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P01 |
| 307 | Drone4 | team | Drone4 heading to P13 |
| 308 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P13 |
| 310 | Drone3 | team | Drone3 heading to P01 |
| 315 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P02 |
| 320 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 325 | Drone4 | team | Drone4 heading to P02 |
| 330 | Drone1 | team | Drone1 heading to P10 |
| 330 | Drone3 | team | Drone3 heading to P05 |
| 338 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P07 |
| 341 | Drone1 | team | Drone1 heading to P07 |
| 348 | Drone2 | team | Drone2 heading to P09 |
| 353 | Drone1 | team | Drone1 heading to P01 |
| 358 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P07 |
| 360 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P07 |
| 368 | Drone4 | team | Drone4 heading to P07 |
| 370 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P07 |
| 375 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 380 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P07 |
| 384 | Drone2 | team | Drone2 heading to P10 |
| 385 | Drone1 | team | Drone1 heading to P02 |
| 398 | Drone1 | team | Drone1 heading to P09 |
| 408 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P10 |
| 409 | Drone2 | team | Drone2 heading to P12 |
| 410 | Drone3 | team | Drone3 heading to P01 |
| 414 | Drone1 | team | Drone1 heading to P13 |
| 418 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P05 |
| 419 | Drone1 | team | Drone1 heading to P02 |
| 421 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P13 |
| 428 | Drone4 | team | Drone4 heading to P10 |
| 431 | Drone2 | team | Drone2 heading to P13 |
| 440 | Drone1 | team | Drone1 heading to P05 |
| 440 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P02 |
| 446 | Drone4 | team | Drone4 heading to P12 |
| 450 | Drone3 | team | Drone3 heading to P02 |
| 459 | Drone4 | team | Drone4 heading to P09 |
| 463 | Drone1 | team | Drone1 heading to P07 |
| 463 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 470 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P07 |
| 471 | Drone1 | team | Drone1 heading to P10 |
| 473 | Drone2 | team | Drone2 heading to P01 |
| 480 | Drone3 | team | Drone3 heading to P05 |
| 483 | Drone1 | team | Drone1 heading to P07 |
| 494 | Drone1 | team | Drone1 heading to P10 |
| 494 | Drone4 | team | Drone4 heading to P13 |
| 503 | Drone4 | team | Drone4 heading to P02 |
| 506 | Drone1 | team | Drone1 heading to P07 |
| 517 | Drone1 | team | Drone1 heading to P09 |
| 518 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P07 |
| 524 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P07 |
| 528 | Drone3 | team | Drone3 heading to P07 |
| 534 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P05 |
| 535 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P05 |
| 541 | Drone3 | team | Drone3 heading to P10 |
| 543 | Drone1 | team | Drone1 heading to P13 |
| 544 | Drone2 | team | Drone2 heading to P05 |
| 545 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P01 |
| 548 | Drone1 | team | Drone1 heading to P12 |
| 555 | Drone4 | team | Drone4 heading to P01 |
| 559 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P12 |
| 568 | Drone1 | team | Drone1 heading to P07 |
| 574 | Drone2 | team | Drone2 heading to P02 |
| 574 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P12 |
| 575 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P05 |
| 581 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 584 | Drone3 | team | Drone3 heading to P12 |
| 585 | Drone4 | team | Drone4 heading to P05 |
| 596 | Drone3 | team | Drone3 heading to P13 |
| 611 | Drone2 | team | Drone2 heading to P07 |
| 615 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P07 |
| 616 | Drone1 | team | Drone1 heading to P10 |
| 625 | Drone4 | team | Drone4 heading to P01 |
| 628 | Drone3 | team | Drone3 heading to P09 |
| 632 | Drone1 | team | Drone1 heading to P12 |
| 637 | Drone3 | team | Drone3 heading to P02 |
| 640 | Drone1 | team | Drone1 heading to P05 |
| 652 | Drone2 | team | Drone2 heading to P10 |
| 655 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P07 |
| 660 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 662 | Drone3 | team | Drone3 heading to P07 |
| 665 | Drone4 | team | Drone4 heading to P09 |
| 670 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone4 |
| 670 | Drone2 | team | Drone2 heading to P12 |
| 680 | Drone1 | team | Drone1 heading to P01 |
| 682 | Drone2 | team | Drone2 heading to P13 |
| 700 | Drone1 | team | Drone1 heading to P02 |
| 702 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P01 |
| 709 | Drone4 | team | Drone4 heading to P10 |
| 712 | Drone3 | team | Drone3 heading to P05 |
| 713 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone3 |
| 714 | Drone2 | team | Drone2 heading to P01 |
| 723 | Drone1 | team | Drone1 heading to P07 |
| 725 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P02 |
| 734 | Drone4 | team | Drone4 heading to P12 |
| 735 | Drone3 | team | Drone3 heading to P02 |
| 747 | Drone4 | team | Drone4 heading to P13 |
| 749 | Drone1 | team | Drone1 heading to P10 |
| 760 | Drone1 | team | Drone1 heading to P07 |
| 765 | Drone2 | team | Drone2 heading to P09 |
| 772 | Drone1 | team | Drone1 heading to P10 |
| 773 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P01 |
| 779 | Drone4 | team | Drone4 heading to P01 |
| 783 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P01 |
| 783 | Drone1 | team | Drone1 heading to P12 |
| 791 | Drone1 | team | Drone1 heading to P05 |
| 793 | Drone3 | team | Drone3 heading to P07 |
| 809 | Drone2 | team | Drone2 heading to P02 |
| 811 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 821 | Drone1 | team | Drone1 heading to P09 |
| 829 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P05 |
| 833 | Drone3 | team | Drone3 heading to P10 |
| 834 | Drone2 | team | Drone2 heading to P05 |
| 839 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 849 | Drone4 | team | Drone4 heading to P02 |
| 851 | Drone1 | team | Drone1 heading to P13 |
| 851 | Drone3 | team | Drone3 heading to P12 |
| 856 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone4 |
| 864 | Drone3 | team | Drone3 heading to P01 |
| 866 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone3 |
| 869 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone3 |
| 871 | Drone2 | team | Drone2 heading to P07 |
| 884 | Drone2 | team | Drone2 heading to P10 |
| 886 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 896 | Drone1 | team | Drone1 heading to P09 |
| 899 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone3 |
| 902 | Drone1 | team | Drone1 heading to P13 |
| 902 | Drone2 | team | Drone2 heading to P12 |
| 907 | Drone1 | team | Drone1 heading to P07 |
| 909 | Drone4 | team | Drone4 heading to P05 |
| 914 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone4 |
| 915 | Drone2 | team | Drone2 heading to P09 |
| 924 | Drone3 | team | Drone3 heading to P02 |
| 933 | Drone1 | team | Drone1 heading to P10 |
| 944 | Drone1 | team | Drone1 heading to P12 |
| 944 | Drone3 | team | Drone3 heading to P01 |
| 947 | Drone4 | team | Drone4 heading to P07 |
| 950 | Drone2 | team | Drone2 heading to P13 |
... and 2295 more, in the record.

The model was asked 3127 times: 28686.6 s in all, median 10.25 s, longest 15.03 s; 18796656 tokens, the largest single choice 12328. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

14566 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
