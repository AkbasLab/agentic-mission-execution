# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-22T16:42:25, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_4h`:** You are a team of drones. Patrol the town together for four hours. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 221 | 67 | 60 | 42 | 52 | 207 |
| P02 | 220 | 69 | 61 | 47 | 43 | 206 |
| P05 | 199 | 61 | 46 | 42 | 50 | 183 |
| P07 | 279 | 102 | 57 | 58 | 62 | 168 |
| P09 | 228 | 71 | 48 | 56 | 53 | 354 |
| P10 | 266 | 93 | 50 | 62 | 61 | 246 |
| P12 | 186 | 60 | 42 | 43 | 41 | 303 |
| P13 | 173 | 50 | 36 | 45 | 42 | 337 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 72129 | 22.1 | 15 | 823 | 3 | 0 | 821 | 6 at 5 m/s, 572 at 8 m/s |
| Drone2 | 52402 | 20.3 | 8 | 554 | 7 | 1 | 551 | 404 at 5 m/s |
| Drone3 | 49546 | 20.5 | 8 | 584 | 5 | 0 | 582 | 396 at 5 m/s, 2 at 8 m/s |
| Drone4 | 51238 | 21.0 | 10 | 574 | 2 | 0 | 571 | 403 at 5 m/s, 3 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone3 and Drone4, at 7759 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 9667. Drones in the air are routed 10 m apart.

## What was said (2525 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone3 | team | Drone3 heading to P01 |
| 8 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P05 |
| 10 | Drone4 | team | Drone4 heading to P02 |
| 11 | Drone1 | team | Drone1 waiting for Drone2 to move |
| 18 | Drone2 | team | Drone2 heading to P05 |
| 21 | Drone1 | team | Drone1 waiting for Drone2 to move |
| 31 | Drone1 | team | Drone1 heading to P07 |
| 47 | Drone3 | team | Drone3 heading to P09 |
| 48 | Drone2 | team | Drone2 waiting for Drone1 to clear the route to P07 |
| 55 | Drone1 | team | Drone1 heading to P10 |
| 63 | Drone2 | team | Drone2 heading to P01 |
| 67 | Drone1 | team | Drone1 heading to P12 |
| 69 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone2 |
| 75 | Drone1 | team | Drone1 heading to P13 |
| 79 | Drone4 | team | Drone4 heading to P05 |
| 91 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone1 |
| 93 | Drone2 | team | Drone2 heading to P02 |
| 95 | Drone1 | team | Drone1 waiting for Drone2 to move |
| 101 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone1 |
| 105 | Drone1 | team | Drone1 waiting for Drone2 to move |
| 111 | Drone3 | team | Drone3 heading to P10 |
| 113 | Drone2 | team | Drone2 heading to P07 |
| 115 | Drone1 | team | Drone1 waiting for Drone3 to move |
| 125 | Drone1 | team | Drone1 heading to P09 |
| 130 | Drone1 | team | Drone1 heading to P13 |
| 136 | Drone1 | team | Drone1 heading to P01 |
| 136 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone4 |
| 136 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone2 |
| 146 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone2 |
| 153 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P10 |
| 156 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone3 |
| 163 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P10 |
| 166 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone2 |
| 166 | Drone4 | team | Drone4 heading to P13 |
| 167 | Drone1 | team | Drone1 heading to P02 |
| 173 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P10 |
| 176 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone4 |
| 180 | Drone1 | team | Drone1 heading to P05 |
| 183 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P10 |
| 186 | Drone3 | team | Drone3 heading to P12 |
| 193 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P10 |
| 198 | Drone4 | team | Drone4 heading to P09 |
| 198 | Drone3 | team | Drone3 holding at P12 to avoid collision with Drone4 |
| 203 | Drone1 | team | Drone1 waiting for Drone2 to move |
| 203 | Drone2 | team | Drone2 heading to P10 |
| 207 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone2 |
| 208 | Drone3 | team | Drone3 heading to P13 |
| 213 | Drone1 | team | Drone1 waiting for Drone2 to clear the route to P07 |
| 221 | Drone2 | team | Drone2 heading to P12 |
| 223 | Drone1 | team | Drone1 heading to P07 |
| 231 | Drone1 | team | Drone1 waiting for Drone2 to clear the route to P10 |
| 234 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P13 |
| 237 | Drone4 | team | Drone4 heading to P10 |
| 240 | Drone3 | team | Drone3 holding at P13 to avoid collision with Drone4 |
| 241 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P10 |
| 244 | Drone2 | team | Drone2 heading to P01 |
| 250 | Drone3 | team | Drone3 heading to P02 |
| 261 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P10 |
| 262 | Drone4 | team | Drone4 heading to P12 |
| 271 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P10 |
| 274 | Drone4 | team | Drone4 heading to P13 |
| 281 | Drone1 | team | Drone1 heading to P10 |
| 283 | Drone3 | team | Drone3 heading to P05 |
| 293 | Drone1 | team | Drone1 heading to P07 |
| 294 | Drone2 | team | Drone2 heading to P02 |
| 304 | Drone1 | team | Drone1 heading to P10 |
| 306 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone2 |
| 314 | Drone2 | team | Drone2 heading to P07 |
| 316 | Drone1 | team | Drone1 heading to P12 |
| 316 | Drone4 | team | Drone4 heading to P01 |
| 320 | Drone3 | team | Drone3 heading to P09 |
| 324 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone4 |
| 334 | Drone1 | team | Drone1 heading to P13 |
| 354 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone3 |
| 355 | Drone2 | team | Drone2 heading to P10 |
| 366 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone2 |
| 367 | Drone4 | team | Drone4 heading to P02 |
| 373 | Drone2 | team | Drone2 heading to P12 |
| 374 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone3 |
| 384 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone3 |
| 385 | Drone2 | team | Drone2 waiting for Drone1 to clear the route to P13 |
| 387 | Drone4 | team | Drone4 heading to P05 |
| 394 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone3 |
| 395 | Drone2 | team | Drone2 heading to P01 |
| 396 | Drone3 | team | Drone3 heading to P07 |
| 404 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone3 |
| 414 | Drone1 | team | Drone1 heading to P09 |
| 419 | Drone1 | team | Drone1 heading to P10 |
| 424 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 435 | Drone1 | team | Drone1 heading to P12 |
| 436 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone1 |
| 439 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 443 | Drone1 | team | Drone1 heading to P13 |
| 446 | Drone2 | team | Drone2 heading to P02 |
| 446 | Drone3 | team | Drone3 heading to P10 |
| 449 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 459 | Drone4 | team | Drone4 heading to P07 |
| 463 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 464 | Drone3 | team | Drone3 heading to P12 |
| 466 | Drone2 | team | Drone2 waiting for Drone4 to clear the route to P05 |
| 472 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 473 | Drone1 | team | Drone1 heading to P01 |
| 476 | Drone2 | team | Drone2 heading to P05 |
| 477 | Drone3 | team | Drone3 heading to P10 instead of P13 |
| 482 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 489 | Drone3 | team | Drone3 heading to P09 |
| 502 | Drone4 | team | Drone4 heading to P10 |
| 504 | Drone1 | team | Drone1 heading to P02 |
| 513 | Drone2 | team | Drone2 heading to P07 |
| 514 | Drone3 | team | Drone3 heading to P13 |
| 517 | Drone1 | team | Drone1 heading to P01 |
| 520 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone3 |
| 523 | Drone3 | team | Drone3 holding at P13 to avoid collision with Drone1 |
| 526 | Drone2 | team | Drone2 heading to P09 |
| 529 | Drone1 | team | Drone1 heading to P05 |
| 530 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone2 |
| 533 | Drone3 | team | Drone3 holding at P13 to avoid collision with Drone1 |
| 540 | Drone4 | team | Drone4 heading to P07 |
| 543 | Drone3 | team | Drone3 heading to P01 |
| 548 | Drone1 | team | Drone1 heading to P02 |
| 558 | Drone4 | team | Drone4 heading to P05 |
| 567 | Drone2 | team | Drone2 heading to P13 |
| 571 | Drone4 | team | Drone4 heading to P07 |
| 572 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 576 | Drone2 | team | Drone2 heading to P10 |
| 582 | Drone1 | team | Drone1 heading to P09 |
| 584 | Drone4 | team | Drone4 heading to P12 |
| 593 | Drone3 | team | Drone3 heading to P02 |
| 598 | Drone1 | team | Drone1 heading to P13 |
| 600 | Drone2 | team | Drone2 heading to P07 |
| 603 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone3 |
| 604 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone1 |
| 613 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone3 |
| 613 | Drone3 | team | Drone3 heading to P05 |
| 614 | Drone4 | team | Drone4 heading to P09 |
| 618 | Drone2 | team | Drone2 heading to P01 |
| 623 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone3 |
| 633 | Drone1 | team | Drone1 heading to P02 |
| 650 | Drone4 | team | Drone4 heading to P13 |
| 651 | Drone3 | team | Drone3 heading to P07 |
| 653 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P05 |
| 654 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone3 |
| 658 | Drone4 | team | Drone4 heading to P10 |
| 663 | Drone2 | team | Drone2 heading to P05 |
| 664 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 664 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone4 |
| 674 | Drone1 | team | Drone1 heading to P09 |
| 682 | Drone4 | team | Drone4 heading to P12 |
| 684 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone4 |
| 690 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone4 |
| 693 | Drone2 | team | Drone2 heading to P01 |
| 694 | Drone3 | team | Drone3 heading to P10 |
| 695 | Drone4 | team | Drone4 heading to P02 |
| 700 | Drone1 | team | Drone1 heading to P13 |
| 705 | Drone1 | team | Drone1 heading to P07 |
| 712 | Drone3 | team | Drone3 heading to P12 |
| 723 | Drone2 | team | Drone2 heading to P05 |
| 724 | Drone3 | team | Drone3 heading to P13 |
| 731 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 741 | Drone1 | team | Drone1 heading to P10 |
| 745 | Drone4 | team | Drone4 heading to P01 |
| 752 | Drone1 | team | Drone1 heading to P12 |
| 753 | Drone2 | team | Drone2 waiting for Drone4 to clear the route to P02 |
| 756 | Drone3 | team | Drone3 heading to P09 |
| 760 | Drone1 | team | Drone1 heading to P02 |
| 763 | Drone2 | team | Drone2 heading to P07 |
| 765 | Drone3 | team | Drone3 heading to P10 |
| 765 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone2 |
| 775 | Drone4 | team | Drone4 heading to P05 |
| 776 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P10 |
| 790 | Drone3 | team | Drone3 heading to P12 |
| 792 | Drone1 | team | Drone1 heading to P01 |
| 796 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P10 |
| 802 | Drone3 | team | Drone3 heading to P13 |
| 805 | Drone1 | team | Drone1 heading to P09 |
| 805 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone2 |
| 806 | Drone2 | team | Drone2 heading to P10 |
| 815 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone2 |
| 824 | Drone2 | team | Drone2 heading to P12 |
| 825 | Drone4 | team | Drone4 heading to P07 |
| 832 | Drone1 | team | Drone1 heading to P01 |
| 834 | Drone3 | team | Drone3 holding at P13 to avoid collision with Drone1 |
| 837 | Drone2 | team | Drone2 waiting for route to clear |
| 838 | Drone4 | team | Drone4 heading to P10 |
| 844 | Drone3 | team | Drone3 heading to P02 |
| 847 | Drone2 | team | Drone2 heading to P09 |
| 856 | Drone4 | team | Drone4 heading to P07 |
| 858 | Drone1 | team | Drone1 heading to P05 |
| 874 | Drone4 | team | Drone4 heading to P01 |
| 877 | Drone3 | team | Drone3 holding at P02 to avoid collision with Drone4 |
| 877 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone4 |
| 882 | Drone2 | team | Drone2 heading to P13 |
| 887 | Drone3 | team | Drone3 heading to P07 |
| 887 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone3 |
| 891 | Drone2 | team | Drone2 heading to P10 |
| 897 | Drone1 | team | Drone1 heading to P02 |
| 910 | Drone4 | team | Drone4 heading to P05 |
| 915 | Drone2 | team | Drone2 heading to P12 |
| 921 | Drone1 | team | Drone1 heading to P09 |
| 927 | Drone2 | team | Drone2 heading to P01 |
... and 2325 more, in the record.

The model was asked 3223 times: 29639.6 s in all, median 10.40 s, longest 14.09 s; 19292012 tokens, the largest single choice 12361. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

14676 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
