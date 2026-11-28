# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-21T16:19:25, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **0**: the agents began Drone3 at 1.29 s, Drone2 at 2.22 s, Drone1 at 2.66 s, Drone4 at 4.22 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 211 | 59 | 50 | 48 | 54 | 329 |
| P02 | 213 | 56 | 52 | 48 | 57 | 317 |
| P05 | 182 | 45 | 45 | 42 | 50 | 373 |
| P07 | 244 | 69 | 53 | 61 | 61 | 311 |
| P09 | 219 | 54 | 52 | 64 | 49 | 430 |
| P10 | 242 | 65 | 54 | 60 | 63 | 385 |
| P12 | 163 | 41 | 40 | 42 | 40 | 487 |
| P13 | 158 | 37 | 37 | 45 | 39 | 442 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 52732 | 20.3 | 8 | 620 | 6 | 0 | 620 | 370 at 5 m/s, 62 at 8 m/s |
| Drone2 | 50182 | 20.1 | 8 | 551 | 8 | 0 | 546 | 388 at 5 m/s, 2 at 8 m/s |
| Drone3 | 51885 | 20.2 | 8 | 573 | 6 | 0 | 570 | 412 at 5 m/s, 3 at 8 m/s |
| Drone4 | 51347 | 20.0 | 8 | 603 | 7 | 0 | 601 | 420 at 5 m/s, 2 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.7 m (Drone2 and Drone4, at 1776 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 9439. Drones in the air are routed 10 m apart.

## What was said (2337 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone3 | team | Drone3 heading to P01 |
| 9 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 10 | Drone4 | team | Drone4 heading to P02 |
| 18 | Drone2 | team | Drone2 heading to P05 |
| 19 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 29 | Drone1 | team | Drone1 heading to P07 |
| 47 | Drone3 | team | Drone3 heading to P09 |
| 53 | Drone1 | team | Drone1 heading to P10 |
| 63 | Drone2 | team | Drone2 heading to P07 |
| 65 | Drone1 | team | Drone1 heading to P12 |
| 69 | Drone4 | team | Drone4 heading to P01 |
| 73 | Drone1 | team | Drone1 heading to P13 |
| 76 | Drone2 | team | Drone2 heading to P10 |
| 89 | Drone4 | team | Drone4 heading to P05 |
| 91 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone1 |
| 93 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 94 | Drone2 | team | Drone2 heading to P12 |
| 101 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone2 |
| 103 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 107 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone1 |
| 111 | Drone3 | team | Drone3 heading to P10 |
| 113 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 117 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone1 |
| 119 | Drone4 | team | Drone4 heading to P07 |
| 123 | Drone1 | team | Drone1 heading to P01 |
| 127 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone1 |
| 132 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 136 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone2 |
| 137 | Drone2 | team | Drone2 heading to P13 |
| 146 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone2 |
| 152 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 154 | Drone1 | team | Drone1 heading to P02 |
| 156 | Drone3 | team | Drone3 heading to P12 |
| 167 | Drone1 | team | Drone1 heading to P05 |
| 169 | Drone2 | team | Drone2 heading to P09 |
| 169 | Drone3 | team | Drone3 holding at P12 to avoid collision with Drone1 |
| 172 | Drone4 | team | Drone4 heading to P10 |
| 177 | Drone2 | team | Drone2 heading to P01 |
| 179 | Drone3 | team | Drone3 heading to P13 |
| 190 | Drone4 | team | Drone4 heading to P12 |
| 190 | Drone1 | team | Drone1 heading to P07 |
| 198 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 202 | Drone4 | team | Drone4 heading to P09 |
| 208 | Drone1 | team | Drone1 heading to P10 |
| 211 | Drone3 | team | Drone3 heading to P02 |
| 219 | Drone2 | team | Drone2 heading to P05 |
| 220 | Drone1 | team | Drone1 heading to P07 |
| 231 | Drone1 | team | Drone1 heading to P10 |
| 238 | Drone4 | team | Drone4 heading to P13 |
| 243 | Drone1 | team | Drone1 heading to P07 |
| 243 | Drone3 | team | Drone3 heading to P01 |
| 246 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone3 |
| 249 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone3 |
| 254 | Drone1 | team | Drone1 heading to P09 |
| 259 | Drone2 | team | Drone2 heading to P02 |
| 263 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone2 |
| 266 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone1 |
| 273 | Drone3 | team | Drone3 heading to P05 |
| 280 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone3 |
| 286 | Drone4 | team | Drone4 heading to P07 |
| 290 | Drone1 | team | Drone1 heading to P01 |
| 297 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 303 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone4 |
| 307 | Drone2 | team | Drone2 heading to P09 |
| 316 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 326 | Drone1 | team | Drone1 heading to P02 |
| 327 | Drone4 | team | Drone4 heading to P10 |
| 332 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone4 |
| 333 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone4 |
| 338 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone4 |
| 342 | Drone2 | team | Drone2 heading to P13 |
| 343 | Drone3 | team | Drone3 heading to P07 |
| 345 | Drone4 | team | Drone4 heading to P12 |
| 350 | Drone2 | team | Drone2 heading to P01 |
| 356 | Drone3 | team | Drone3 heading to P10 |
| 358 | Drone4 | team | Drone4 heading to P05 |
| 368 | Drone1 | team | Drone1 heading to P07 |
| 374 | Drone3 | team | Drone3 heading to P12 |
| 387 | Drone3 | team | Drone3 heading to P09 |
| 390 | Drone4 | team | Drone4 heading to P02 |
| 394 | Drone1 | team | Drone1 heading to P10 |
| 401 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 406 | Drone1 | team | Drone1 heading to P12 |
| 411 | Drone2 | team | Drone2 heading to P07 |
| 414 | Drone1 | team | Drone1 heading to P13 |
| 422 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone1 |
| 427 | Drone4 | team | Drone4 heading to P01 |
| 434 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone3 |
| 444 | Drone1 | team | Drone1 heading to P05 |
| 446 | Drone2 | team | Drone2 heading to P10 |
| 447 | Drone4 | team | Drone4 heading to P02 |
| 452 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone1 |
| 462 | Drone3 | team | Drone3 heading to P13 |
| 464 | Drone2 | team | Drone2 heading to P12 |
| 467 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone1 |
| 471 | Drone3 | team | Drone3 heading to P07 |
| 474 | Drone1 | team | Drone1 heading to P01 |
| 477 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone3 |
| 477 | Drone4 | team | Drone4 heading to P09 |
| 487 | Drone2 | team | Drone2 heading to P13 |
| 494 | Drone1 | team | Drone1 heading to P02 |
| 502 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone2 |
| 507 | Drone1 | team | Drone1 heading to P01 |
| 512 | Drone3 | team | Drone3 heading to P10 |
| 519 | Drone2 | team | Drone2 heading to P02 |
| 519 | Drone1 | team | Drone1 heading to P05 |
| 522 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone2 |
| 530 | Drone3 | team | Drone3 heading to P07 |
| 532 | Drone4 | team | Drone4 heading to P13 |
| 538 | Drone1 | team | Drone1 heading to P01 |
| 541 | Drone4 | team | Drone4 heading to P09 |
| 548 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone1 |
| 549 | Drone4 | team | Drone4 heading to P10 |
| 551 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 558 | Drone3 | team | Drone3 heading to P05 |
| 559 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone3 |
| 561 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone3 |
| 569 | Drone1 | team | Drone1 heading to P07 |
| 571 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone1 |
| 571 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 574 | Drone4 | team | Drone4 heading to P12 |
| 581 | Drone3 | team | Drone3 heading to P01 |
| 581 | Drone2 | team | Drone2 heading to P09 |
| 587 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone2 |
| 591 | Drone1 | team | Drone1 heading to P10 |
| 597 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone1 |
| 603 | Drone1 | team | Drone1 heading to P07 |
| 606 | Drone2 | team | Drone2 heading to P13 |
| 611 | Drone3 | team | Drone3 heading to P02 |
| 614 | Drone1 | team | Drone1 heading to P10 |
| 615 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone3 |
| 617 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone1 |
| 625 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone3 |
| 626 | Drone1 | team | Drone1 heading to P09 |
| 627 | Drone4 | team | Drone4 heading to P07 |
| 631 | Drone3 | team | Drone3 heading to P01 |
| 635 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 641 | Drone1 | team | Drone1 heading to P10 |
| 645 | Drone2 | team | Drone2 heading to P02 |
| 647 | Drone4 | team | Drone4 heading to P05 |
| 651 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone1 |
| 657 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone4 |
| 660 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 661 | Drone3 | team | Drone3 heading to P07 |
| 667 | Drone1 | team | Drone1 heading to P12 |
| 670 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 675 | Drone1 | team | Drone1 heading to P10 |
| 677 | Drone2 | team | Drone2 heading to P01 |
| 680 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 683 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone2 |
| 690 | Drone4 | team | Drone4 heading to P02 |
| 693 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone4 |
| 696 | Drone3 | team | Drone3 heading to P09 |
| 697 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone4 |
| 703 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone3 |
| 707 | Drone2 | team | Drone2 heading to P05 |
| 713 | Drone1 | team | Drone1 heading to P07 |
| 724 | Drone1 | team | Drone1 heading to P10 |
| 727 | Drone4 | team | Drone4 heading to P01 |
| 736 | Drone1 | team | Drone1 heading to P12 |
| 737 | Drone2 | team | Drone2 heading to P07 |
| 737 | Drone3 | team | Drone3 heading to P13 |
| 744 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone3 |
| 746 | Drone3 | team | Drone3 heading to P10 |
| 747 | Drone4 | team | Drone4 heading to P02 |
| 750 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone3 |
| 764 | Drone1 | team | Drone1 heading to P01 |
| 767 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone1 |
| 770 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone1 |
| 770 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone3 |
| 780 | Drone3 | team | Drone3 heading to P12 |
| 780 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone3 |
| 787 | Drone4 | team | Drone4 heading to P09 |
| 792 | Drone3 | team | Drone3 holding at P12 to avoid collision with Drone4 |
| 796 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone4 |
| 800 | Drone2 | team | Drone2 heading to P10 |
| 802 | Drone3 | team | Drone3 heading to P13 |
| 806 | Drone1 | team | Drone1 heading to P02 |
| 812 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone3 |
| 818 | Drone1 | team | Drone1 heading to P05 |
| 818 | Drone2 | team | Drone2 heading to P12 |
| 831 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone3 |
| 832 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone3 |
| 834 | Drone3 | team | Drone3 heading to P07 |
| 842 | Drone1 | team | Drone1 heading to P01 |
| 851 | Drone2 | team | Drone2 heading to P13 |
| 852 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone2 |
| 862 | Drone1 | team | Drone1 heading to P02 |
| 875 | Drone1 | team | Drone1 heading to P05 |
| 875 | Drone3 | team | Drone3 heading to P10 |
| 882 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone2 |
| 883 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone4 |
| 893 | Drone3 | team | Drone3 heading to P01 |
| 898 | Drone1 | team | Drone1 heading to P07 |
| 902 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone3 |
| 903 | Drone2 | team | Drone2 heading to P02 |
| 906 | Drone1 | team | Drone1 heading to P10 |
| 918 | Drone1 | team | Drone1 heading to P07 |
| 922 | Drone4 | team | Drone4 heading to P13 |
| 929 | Drone1 | team | Drone1 heading to P10 |
... and 2137 more, in the record.

The model was asked 2987 times: 27606.0 s in all, median 10.48 s, longest 53.62 s; 17888784 tokens, the largest single choice 12373. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

14479 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.7 m in the air, all landed on their pads.
