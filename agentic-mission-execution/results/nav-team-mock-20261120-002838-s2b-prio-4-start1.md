# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-20T00:28:33, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone4 at 1.28 s, Drone3 at 2.45 s, Drone1 at 2.58 s, Drone2 at 3.56 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 29 | 11 | 3 | 7 | 8 | 101 |
| P02 | 25 | 8 | 6 | 7 | 4 | 184 |
| P04 | 13 | 6 | 2 | 4 | 1 | 73 |
| P05 | 22 | 4 | 4 | 7 | 7 | 174 |
| P07 | 30 | 5 | 7 | 10 | 8 | 96 |
| P09 | 19 | 1 | 8 | 5 | 5 | 155 |
| P10 | 33 | 7 | 9 | 7 | 10 | 149 |
| P12 | 20 | 2 | 7 | 5 | 6 | 174 |
| P13 | 17 | 1 | 8 | 3 | 5 | 155 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 5360 | 30.1 | 1 | 86 | 0 | 0 | 86 | 46 at 5 m/s |
| Drone2 | 6224 | 26.6 | 1 | 84 | 0 | 0 | 84 | 53 at 5 m/s |
| Drone3 | 6244 | 25.9 | 1 | 93 | 0 | 0 | 92 | 55 at 5 m/s, 1 at 8 m/s |
| Drone4 | 6349 | 24.8 | 1 | 82 | 0 | 0 | 82 | 55 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 6 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1585. Drones in the air are routed 10 m apart.

## What was said (344 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone4 | team | Drone4 going to P01 |
| 8 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 9 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 10 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 18 | Drone3 | team | Drone3 going to P05 |
| 20 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 24 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 30 | Drone2 | team | Drone2 going to P02 |
| 34 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 44 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 47 | Drone4 | team | Drone4 going to P07 |
| 48 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 54 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 58 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 64 | Drone1 | team | Drone1 going to P01 |
| 83 | Drone4 | team | Drone4 going to P10 |
| 88 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 89 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 98 | Drone3 | team | Drone3 going to P07 |
| 99 | Drone2 | team | Drone2 going to P09 |
| 101 | Drone4 | team | Drone4 going to P12 |
| 103 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 111 | Drone3 | team | Drone3 going to P10 |
| 113 | Drone1 | team | Drone1 going to P02 |
| 113 | Drone4 | team | Drone4 going to P13 |
| 124 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 129 | Drone3 | team | Drone3 going to P12 |
| 133 | Drone1 | team | Drone1 going to P01 |
| 141 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 145 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 151 | Drone3 | team | Drone3 going to P02 |
| 153 | Drone1 | team | Drone1 going to P05 |
| 154 | Drone2 | team | Drone2 holding to avoid Drone4 at P13 |
| 155 | Drone4 | team | Drone4 going to P07 |
| 164 | Drone2 | team | Drone2 holding to avoid Drone4 at P13 |
| 174 | Drone2 | team | Drone2 going to P13 |
| 182 | Drone2 | team | Drone2 going to P10 |
| 183 | Drone1 | team | Drone1 holding to avoid Drone4 at P07 |
| 193 | Drone1 | team | Drone1 going to P09 |
| 196 | Drone4 | team | Drone4 holding to avoid Drone2 at P10 |
| 202 | Drone3 | team | Drone3 going to P01 |
| 206 | Drone2 | team | Drone2 going to P12 |
| 216 | Drone4 | team | Drone4 going to P10 |
| 219 | Drone2 | team | Drone2 going to P13 |
| 222 | Drone3 | team | Drone3 going to P02 |
| 234 | Drone4 | team | Drone4 going to P12 |
| 239 | Drone1 | team | Drone1 holding to avoid Drone4 at P10 |
| 242 | Drone3 | team | Drone3 going to P01 |
| 247 | Drone4 | team | Drone4 holding to avoid Drone2 at P13 |
| 249 | Drone1 | team | Drone1 going to P10 |
| 251 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 257 | Drone4 | team | Drone4 holding to avoid Drone1 at P10 |
| 262 | Drone3 | team | Drone3 going to P05 |
| 274 | Drone1 | team | Drone1 going to P07 |
| 277 | Drone4 | team | Drone4 holding to avoid Drone1 at P10 |
| 281 | Drone2 | team | Drone2 going to P09 |
| 287 | Drone4 | team | Drone4 going to P10 |
| 289 | Drone2 | team | Drone2 going to P13 |
| 292 | Drone3 | team | Drone3 holding to avoid Drone1 at P07 |
| 292 | Drone1 | team | Drone1 going to P01 |
| 298 | Drone2 | team | Drone2 going to P02 |
| 299 | Drone4 | team | Drone4 holding to avoid Drone1 at P07 |
| 302 | Drone3 | team | Drone3 holding to avoid Drone1 at P07 |
| 309 | Drone4 | team | Drone4 going to P07 |
| 312 | Drone3 | team | Drone3 holding to avoid Drone4 at P07 |
| 327 | Drone4 | team | Drone4 going to P10 |
| 328 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 330 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 332 | Drone3 | team | Drone3 holding to avoid Drone4 at P07 |
| 340 | Drone2 | team | Drone2 going to P07 |
| 345 | Drone4 | team | Drone4 holding to avoid Drone2 at P02 |
| 348 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 355 | Drone4 | team | Drone4 going to P02 |
| 358 | Drone1 | team | Drone1 going to P05 |
| 362 | Drone3 | team | Drone3 going to P09 |
| 381 | Drone2 | team | Drone2 going to P10 |
| 388 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 393 | Drone4 | team | Drone4 going to P01 |
| 397 | Drone3 | team | Drone3 going to P13 |
| 398 | Drone1 | team | Drone1 going to P07 |
| 399 | Drone2 | team | Drone2 going to P12 |
| 406 | Drone3 | team | Drone3 going to P09 |
| 411 | Drone1 | team | Drone1 going to P10 |
| 411 | Drone2 | team | Drone2 going to P02 |
| 413 | Drone4 | team | Drone4 going to P05 |
| 414 | Drone3 | team | Drone3 holding to avoid Drone1 at P07 |
| 424 | Drone3 | team | Drone3 going to P07 |
| 429 | Drone1 | team | Drone1 holding to avoid Drone3 at P09 |
| 439 | Drone1 | team | Drone1 going to P12 |
| 443 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 451 | Drone1 | team | Drone1 going to P10 |
| 453 | Drone4 | team | Drone4 going to P01 |
| 462 | Drone2 | team | Drone2 holding to avoid Drone4 at P05 |
| 464 | Drone1 | team | Drone1 going to P12 |
| 464 | Drone3 | team | Drone3 holding to avoid Drone1 at P10 |
| 472 | Drone2 | team | Drone2 going to P05 |
| 474 | Drone3 | team | Drone3 going to P10 |
| 476 | Drone1 | team | Drone1 going to P13 |
| 483 | Drone4 | team | Drone4 going to P02 |
| 492 | Drone3 | team | Drone3 going to P07 |
| 503 | Drone4 | team | Drone4 going to P09 |
| 508 | Drone1 | team | Drone1 going to P10 |
| 509 | Drone2 | team | Drone2 going to P01 |
| 510 | Drone3 | team | Drone3 holding to avoid Drone4 at P02 |
| 520 | Drone3 | team | Drone3 going to P05 |
| 528 | Drone4 | team | Drone4 going to P13 |
| 532 | Drone1 | team | Drone1 going to P07 |
| 533 | Drone3 | team | Drone3 going to P02 |
| 537 | Drone4 | team | Drone4 going to P09 |
| 539 | Drone2 | team | Drone2 going to P12 |
| 545 | Drone4 | team | Drone4 holding to avoid Drone2 at P01 |
| 550 | Drone1 | team | Drone1 going to P10 |
| 555 | Drone4 | team | Drone4 going to P01 |
| 568 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 571 | Drone3 | team | Drone3 going to P09 |
| 578 | Drone1 | team | Drone1 holding to avoid Drone3 at P02 |
| 588 | Drone1 | team | Drone1 going to P07 |
| 589 | Drone2 | team | Drone2 going to P13 |
| 596 | Drone3 | team | Drone3 holding to avoid Drone1 at P07 |
| 597 | Drone4 | team | Drone4 going to P02 |
| 606 | Drone3 | team | Drone3 holding to avoid Drone4 at P01 |
| 606 | Drone1 | team | Drone1 going to P10 |
| 616 | Drone3 | team | Drone3 holding to avoid Drone4 at P01 |
| 617 | Drone4 | team | Drone4 going to P01 |
| 621 | Drone2 | team | Drone2 holding to avoid Drone3 at P09 |
| 624 | Drone1 | team | Drone1 going to P07 |
| 626 | Drone3 | team | Drone3 holding to avoid Drone1 at P07 |
| 631 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 636 | Drone3 | team | Drone3 going to P10 |
| 637 | Drone4 | team | Drone4 going to P02 |
| 641 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 642 | Drone1 | team | Drone1 holding to avoid Drone3 at P10 |
| 651 | Drone2 | team | Drone2 going to P09 |
| 657 | Drone4 | team | Drone4 going to P01 |
| 660 | Drone2 | team | Drone2 going to P13 |
| 661 | Drone3 | team | Drone3 going to P12 |
| 662 | Drone1 | team | Drone1 holding to avoid Drone4 at P02 |
| 668 | Drone2 | team | Drone2 going to P02 |
| 672 | Drone1 | team | Drone1 going to P10 |
| 673 | Drone3 | team | Drone3 holding to avoid Drone2 at P13 |
| 677 | Drone4 | team | Drone4 going to P05 |
| 683 | Drone3 | team | Drone3 going to P07 |
| 690 | Drone1 | team | Drone1 going to P01 to cover priority place |
| 701 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 703 | Drone3 | team | Drone3 going to P10 |
| 707 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 717 | Drone4 | team | Drone4 going to P07 |
| 721 | Drone3 | team | Drone3 going to P12 |
| 730 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 730 | Drone4 | team | Drone4 holding to avoid Drone3 at P10 |
| 731 | Drone2 | team | Drone2 going to P05 |
| 734 | Drone3 | team | Drone3 going to P10 |
| 740 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 740 | Drone4 | team | Drone4 holding to avoid Drone3 at P10 |
| 746 | Drone3 | team | Drone3 going to P02 |
| 750 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 760 | Drone4 | team | Drone4 going to P10 |
| 768 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 770 | Drone1 | team | Drone1 holding to avoid Drone3 at P02 |
| 778 | Drone2 | team | Drone2 going to P07 |
| 778 | Drone4 | team | Drone4 going to P12 |
| 784 | Drone3 | team | Drone3 holding to avoid Drone1 at P01 |
| 790 | Drone1 | team | Drone1 going to P05 |
| 791 | Drone4 | team | Drone4 going to P13 |
| 791 | Drone2 | team | Drone2 going to P10 |
| 794 | Drone3 | team | Drone3 holding to avoid Drone1 at P05 |
| 804 | Drone3 | team | Drone3 going to P01 |
| 809 | Drone2 | team | Drone2 holding to avoid Drone3 at P01 |
| 819 | Drone2 | team | Drone2 going to P07 |
| 820 | Drone1 | team | Drone1 going to P02 to cover priority place |
| 823 | Drone4 | team | Drone4 going to P09 |
| 824 | Drone3 | team | Drone3 holding to avoid Drone1 at P05 |
| 831 | Drone4 | team | Drone4 going to P05 |
| 834 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 837 | Drone2 | team | Drone2 going to P10 |
| 844 | Drone3 | team | Drone3 holding to avoid Drone2 at P07 |
| 854 | Drone3 | team | Drone3 going to P07 |
| 855 | Drone2 | team | Drone2 going to P12 |
| 858 | Drone1 | team | Drone1 holding to avoid Drone3 at P01 |
| 868 | Drone2 | team | Drone2 going to P10 |
| 868 | Drone1 | team | Drone1 going to P01 to cover priority place |
| 877 | Drone4 | team | Drone4 holding to avoid Drone1 at P01 |
| 880 | Drone2 | team | Drone2 going to P02 |
| 888 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 890 | Drone3 | team | Drone3 holding to avoid Drone2 at P10 |
| 900 | Drone3 | team | Drone3 going to P10 |
| 907 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 917 | Drone4 | team | Drone4 going to P07 |
| 918 | Drone1 | team | Drone1 holding to avoid Drone4 at P05 |
| 918 | Drone3 | team | Drone3 going to P12 |
| 918 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 928 | Drone1 | team | Drone1 going to P05 |
| 928 | Drone2 | team | Drone2 holding to avoid Drone1 at P05 |
| 930 | Drone4 | team | Drone4 going to P10 |
| 930 | Drone3 | team | Drone3 going to P13 |
| 938 | Drone2 | team | Drone2 going to P01 |
| 948 | Drone4 | team | Drone4 going to P12 |
| 958 | Drone1 | team | Drone1 going to P02 to cover priority place |
| 958 | Drone2 | team | Drone2 holding to avoid Drone1 at P05 |
| 961 | Drone4 | team | Drone4 going to P10 |
... and 144 more, in the record.

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 85.7 s before the order, 101.2 s after it (19 visits after)
  - P02: longest wait 88.3 s before the order, 184.5 s after it (16 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 20.6 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1916 s, Drone2 1738 s, Drone3 1940 s, Drone4 1662 s

## Reports to Command (4)

- 1663 s, Drone4: Drone4 has completed its patrol and is now back at home with low battery.
- 1741 s, Drone2: Drone2 reporting: patrol completed.
- 1919 s, Drone1: Drone1 has completed its patrol mission and is now back at home with a full battery.
- 1942 s, Drone3: Drone3 reporting: patrol completed.

The model was asked 474 times: 4491.2 s in all, median 10.83 s, longest 13.11 s; 3091348 tokens, the largest single choice 14263. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1942 s of the mock's clock.

**Mission: NOT MET** — P02 waited 184 s after Command's priority (every 180 s).
