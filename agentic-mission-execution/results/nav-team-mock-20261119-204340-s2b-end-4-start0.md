# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-19T20:43:34, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 21 | 4 | 6 | 5 | 6 | 146 |
| P02 | 17 | 4 | 6 | 3 | 4 | 228 |
| P04 | 9 | 3 | 2 | 1 | 3 | 121 |
| P05 | 20 | 4 | 4 | 5 | 7 | 141 |
| P07 | 27 | 9 | 4 | 4 | 10 | 134 |
| P09 | 23 | 4 | 5 | 8 | 6 | 194 |
| P10 | 24 | 10 | 2 | 3 | 9 | 280 |
| P12 | 14 | 8 | 2 | 2 | 2 | 284 |
| P13 | 18 | 4 | 3 | 6 | 5 | 185 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 5723 | 30.4 | 1 | 89 | 0 | 0 | 88 | 49 at 5 m/s, 1 at 8 m/s |
| Drone2 | 4781 | 32.9 | 1 | 65 | 0 | 0 | 65 | 34 at 5 m/s |
| Drone3 | 4840 | 32.2 | 1 | 92 | 0 | 0 | 92 | 38 at 5 m/s |
| Drone4 | 5354 | 28.4 | 1 | 100 | 0 | 0 | 100 | 53 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1536. Drones in the air are routed 10 m apart.

## What was said (345 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone1 | team | Drone1 going to P01 |
| 6 | Drone2 | team | Drone2 going to P02 |
| 6 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 6 | Drone4 | team | Drone4 going to P05 |
| 16 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 26 | Drone3 | team | Drone3 going to P07 |
| 35 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 46 | Drone1 | team | Drone1 going to P09 |
| 64 | Drone3 | team | Drone3 going to P10 |
| 65 | Drone2 | team | Drone2 going to P01 |
| 65 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 75 | Drone4 | team | Drone4 going to P07 |
| 82 | Drone3 | team | Drone3 going to P12 |
| 85 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 88 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 90 | Drone1 | team | Drone1 going to P13 |
| 94 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 95 | Drone2 | team | Drone2 going to P05 |
| 98 | Drone1 | team | Drone1 going to P10 |
| 98 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 122 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 124 | Drone3 | team | Drone3 going to P09 |
| 125 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 128 | Drone4 | team | Drone4 holding to avoid Drone1 at P10 |
| 132 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 135 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 138 | Drone4 | team | Drone4 holding to avoid Drone1 at P10 |
| 142 | Drone1 | team | Drone1 going to P12 |
| 145 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 148 | Drone4 | team | Drone4 holding to avoid Drone1 at P10 |
| 154 | Drone1 | team | Drone1 going to P13 |
| 155 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 158 | Drone4 | team | Drone4 going to P10 |
| 160 | Drone3 | team | Drone3 holding to avoid Drone1 at P13 |
| 165 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 175 | Drone2 | team | Drone2 going to P07 |
| 176 | Drone4 | team | Drone4 going to P12 |
| 186 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 188 | Drone2 | team | Drone2 going to P10 |
| 189 | Drone4 | team | Drone4 holding to avoid Drone1 at P13 |
| 190 | Drone3 | team | Drone3 going to P01 |
| 196 | Drone1 | team | Drone1 going to P02 |
| 199 | Drone4 | team | Drone4 holding to avoid collision at P13 |
| 206 | Drone2 | team | Drone2 going to P09 |
| 209 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P10 |
| 219 | Drone4 | team | Drone4 going to P10 |
| 229 | Drone1 | team | Drone1 going to P05 |
| 231 | Drone2 | team | Drone2 going to P13 |
| 231 | Drone4 | team | Drone4 going to P07 |
| 232 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 240 | Drone2 | team | Drone2 going to P02 |
| 242 | Drone3 | team | Drone3 holding to avoid Drone2 at P02 |
| 249 | Drone4 | team | Drone4 going to P10 |
| 266 | Drone1 | team | Drone1 going to P07 |
| 267 | Drone4 | team | Drone4 going to P12 |
| 272 | Drone3 | team | Drone3 holding to avoid Drone1 at P05 |
| 272 | Drone2 | team | Drone2 holding to avoid Drone1 at P05 |
| 280 | Drone1 | team | Drone1 going to P10 |
| 280 | Drone4 | team | Drone4 going to P13 |
| 282 | Drone3 | team | Drone3 going to P05 |
| 282 | Drone2 | team | Drone2 holding to avoid Drone3 at P01 |
| 292 | Drone2 | team | Drone2 going to P01 |
| 298 | Drone1 | team | Drone1 going to P12 |
| 310 | Drone1 | team | Drone1 going to P10 |
| 312 | Drone3 | team | Drone3 going to P07 |
| 312 | Drone4 | team | Drone4 going to P09 |
| 312 | Drone2 | team | Drone2 going to P02 |
| 320 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P01 |
| 322 | Drone1 | team | Drone1 going to P12 |
| 325 | Drone3 | team | Drone3 holding to avoid Drone1 at P10 |
| 330 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P01 |
| 332 | Drone2 | team | Drone2 going to P05 |
| 335 | Drone3 | team | Drone3 going to P10 |
| 335 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 340 | Drone4 | team | Drone4 going to P01 |
| 345 | Drone1 | team | Drone1 going to P07 |
| 353 | Drone3 | team | Drone3 going to P09 |
| 365 | Drone1 | team | Drone1 going to P10 |
| 370 | Drone2 | team | Drone2 going to P02 |
| 378 | Drone3 | team | Drone3 going to P13 |
| 382 | Drone4 | team | Drone4 going to P05 |
| 383 | Drone1 | team | Drone1 going to P07 |
| 386 | Drone3 | team | Drone3 holding to avoid Drone4 at P01 |
| 396 | Drone3 | team | Drone3 going to P01 |
| 401 | Drone1 | team | Drone1 going to P10 |
| 407 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 412 | Drone4 | team | Drone4 going to P07 |
| 417 | Drone2 | team | Drone2 going to P09 |
| 419 | Drone1 | team | Drone1 going to P12 |
| 425 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P10 |
| 432 | Drone1 | team | Drone1 going to P02 |
| 435 | Drone4 | team | Drone4 going to P10 |
| 442 | Drone2 | team | Drone2 going to P13 |
| 447 | Drone3 | team | Drone3 going to P05 |
| 451 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 453 | Drone4 | team | Drone4 going to P07 |
| 461 | Drone2 | team | Drone2 going to P01 |
| 471 | Drone4 | team | Drone4 going to P10 |
| 477 | Drone3 | team | Drone3 holding to avoid Drone4 at P07 |
| 482 | Drone1 | team | Drone1 going to P09 |
| 487 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 489 | Drone4 | team | Drone4 going to P07 |
| 497 | Drone3 | team | Drone3 going to P02 |
| 507 | Drone1 | team | Drone1 going to P13 |
| 507 | Drone4 | team | Drone4 going to P05 |
| 511 | Drone2 | team | Drone2 going to P12 |
| 516 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 520 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 526 | Drone1 | team | Drone1 going to P01 |
| 530 | Drone4 | team | Drone4 going to P07 |
| 534 | Drone3 | team | Drone3 going to P09 |
| 543 | Drone4 | team | Drone4 going to P10 |
| 559 | Drone3 | team | Drone3 going to P13 |
| 561 | Drone2 | team | Drone2 going to P07 |
| 561 | Drone4 | team | Drone4 going to P02 |
| 568 | Drone3 | team | Drone3 going to P09 |
| 576 | Drone1 | team | Drone1 going to P05 |
| 576 | Drone3 | team | Drone3 going to P10 |
| 581 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 591 | Drone2 | team | Drone2 going to P01 |
| 599 | Drone4 | team | Drone4 going to P09 |
| 601 | Drone3 | team | Drone3 holding to avoid Drone4 at P02 |
| 606 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P01 |
| 611 | Drone3 | team | Drone3 going to P02 |
| 624 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P01 |
| 627 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P02 |
| 634 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P01 |
| 636 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P01 |
| 644 | Drone4 | team | Drone4 going to P13 |
| 646 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P01 |
| 649 | Drone3 | team | Drone3 holding to avoid Drone2 at P01 |
| 653 | Drone4 | team | Drone4 going to P09 |
| 656 | Drone1 | team | Drone1 going to P07 |
| 657 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P02 |
| 659 | Drone3 | team | Drone3 holding to avoid Drone2 at P01 |
| 661 | Drone4 | team | Drone4 going to P10 |
| 667 | Drone2 | team | Drone2 going to P05 |
| 669 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 669 | Drone3 | team | Drone3 holding to avoid Drone2 at P01 |
| 679 | Drone1 | team | Drone1 going to P01 |
| 679 | Drone3 | team | Drone3 holding to avoid Drone1 at P01 |
| 686 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P07 |
| 689 | Drone3 | team | Drone3 holding to avoid Drone1 at P01 |
| 696 | Drone4 | team | Drone4 going to P07 |
| 697 | Drone2 | team | Drone2 going to P09 |
| 699 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P01 |
| 714 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P01 |
| 714 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P02 |
| 719 | Drone3 | team | Drone3 holding to avoid Drone1 at P01 |
| 724 | Drone4 | team | Drone4 going to P05 |
| 724 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P02 |
| 729 | Drone3 | team | Drone3 holding to avoid Drone1 at P01 |
| 734 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P02 |
| 737 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P01 |
| 739 | Drone3 | team | Drone3 holding to avoid Drone1 at P01 |
| 743 | Drone2 | team | Drone2 going to P07 |
| 744 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P02 |
| 747 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P07 |
| 749 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P01 |
| 754 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P02 |
| 757 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P01 |
| 759 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P01 |
| 764 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P02 |
| 767 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P01 |
| 769 | Drone3 | team | Drone3 going to P09 |
| 774 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P02 |
| 777 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P02 |
| 783 | Drone2 | team | Drone2 going to P02 |
| 784 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P02 |
| 787 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P01 |
| 794 | Drone3 | team | Drone3 going to P13 |
| 794 | Drone1 | team | Drone1 going to P07 |
| 797 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P01 |
| 803 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 807 | Drone4 | team | Drone4 going to P01 |
| 813 | Drone3 | team | Drone3 going to P12 |
| 825 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P01 |
| 830 | Drone1 | team | Drone1 going to P10 |
| 837 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 845 | Drone3 | team | Drone3 going to P07 |
| 847 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 848 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P12 |
| 855 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P01 |
| 857 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 858 | Drone1 | team | Drone1 going to P12 |
| 865 | Drone3 | team | Drone3 going to P05 |
| 867 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 870 | Drone1 | team | Drone1 going to P10 |
| 877 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 878 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P01 |
| 883 | Drone1 | team | Drone1 going to P07 |
| 885 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P01 |
| 887 | Drone4 | team | Drone4 going to P09 |
| 888 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P01 |
| 898 | Drone3 | team | Drone3 going to P01 |
| 901 | Drone1 | team | Drone1 going to P10 |
| 915 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P01 |
| 919 | Drone1 | team | Drone1 going to P12 |
| 928 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P02 |
| 931 | Drone4 | team | Drone4 going to P13 |
... and 145 more, in the record.

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 146.4 s before the order, 122.9 s after it (13 visits after)
  - P02: longest wait 164.0 s before the order, 228.2 s after it (9 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 29.1 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1858 s, Drone2 1722 s, Drone3 1736 s, Drone4 1674 s

## Reports to Command (4)

- 1675 s, Drone4: Drone4 has completed its patrol and is now back at home with low battery.
- 1722 s, Drone2: Drone2 reporting: patrol completed
- 1736 s, Drone3: Drone3 reporting: patrol completed
- 1858 s, Drone1: Drone1 finished the mission.

The model was asked 511 times: 4629.1 s in all, median 10.66 s, longest 17.07 s; 3283231 tokens, the largest single choice 13941. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1858 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
