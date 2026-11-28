# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-19T17:11:10, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 20 | 6 | 4 | 5 | 5 | 215 |
| P02 | 17 | 3 | 4 | 5 | 5 | 569 |
| P04 | 8 | 2 | 3 | 2 | 1 | 126 |
| P05 | 21 | 5 | 3 | 6 | 7 | 154 |
| P07 | 28 | 6 | 5 | 5 | 12 | 136 |
| P09 | 20 | 5 | 3 | 7 | 5 | 192 |
| P10 | 22 | 3 | 7 | 4 | 8 | 225 |
| P12 | 11 | 2 | 3 | 3 | 3 | 339 |
| P13 | 14 | 2 | 2 | 7 | 3 | 263 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 4514 | 33.5 | 1 | 97 | 0 | 0 | 97 | 34 at 5 m/s |
| Drone2 | 3988 | 32.8 | 1 | 114 | 0 | 0 | 112 | 34 at 5 m/s, 1 at 8 m/s |
| Drone3 | 5370 | 29.0 | 1 | 87 | 0 | 0 | 87 | 43 at 5 m/s |
| Drone4 | 6050 | 28.4 | 1 | 78 | 0 | 0 | 79 | 50 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone3 and Drone4, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1705. Drones in the air are routed 10 m apart.

## What was said (375 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone3 | team | Drone3 going to P01 |
| 10 | Drone4 | team | Drone4 going to P02 |
| 11 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 18 | Drone2 | team | Drone2 going to P05 |
| 21 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 31 | Drone1 | team | Drone1 going to P07 |
| 47 | Drone3 | team | Drone3 going to P09 |
| 48 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 69 | Drone4 | team | Drone4 going to P01 |
| 69 | Drone1 | team | Drone1 going to P10 |
| 78 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 87 | Drone1 | team | Drone1 going to P12 |
| 88 | Drone2 | team | Drone2 going to P07 |
| 89 | Drone4 | team | Drone4 going to P02 |
| 91 | Drone3 | team | Drone3 going to P13 |
| 99 | Drone3 | team | Drone3 going to P10 |
| 100 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 101 | Drone2 | team | Drone2 holding to avoid Drone3 at P10 |
| 109 | Drone4 | team | Drone4 going to P05 |
| 110 | Drone1 | team | Drone1 going to P09 |
| 123 | Drone3 | team | Drone3 going to P12 |
| 131 | Drone2 | team | Drone2 holding to avoid Drone3 at P10 |
| 136 | Drone3 | team | Drone3 going to P13 |
| 141 | Drone2 | team | Drone2 going to P10 |
| 145 | Drone1 | team | Drone1 holding to avoid Drone3 at P13 |
| 146 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 156 | Drone4 | team | Drone4 going to P07 |
| 159 | Drone2 | team | Drone2 going to P12 |
| 168 | Drone3 | team | Drone3 holding to avoid Drone1 at P01 |
| 169 | Drone4 | team | Drone4 going to P10 |
| 171 | Drone2 | team | Drone2 holding to avoid Drone3 at P13 |
| 175 | Drone1 | team | Drone1 going to P01 |
| 178 | Drone3 | team | Drone3 going to P02 |
| 181 | Drone2 | team | Drone2 holding to avoid Drone3 at P13 |
| 187 | Drone4 | team | Drone4 going to P07 |
| 191 | Drone2 | team | Drone2 holding to avoid Drone4 at P10 |
| 201 | Drone2 | team | Drone2 going to P10 |
| 205 | Drone4 | team | Drone4 going to P09 |
| 210 | Drone3 | team | Drone3 going to P05 |
| 214 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 217 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 224 | Drone2 | team | Drone2 going to P07 |
| 227 | Drone1 | team | Drone1 going to P02 |
| 242 | Drone2 | team | Drone2 going to P10 |
| 246 | Drone4 | team | Drone4 going to P13 |
| 247 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 248 | Drone3 | team | Drone3 holding to avoid Drone2 at P07 |
| 255 | Drone4 | team | Drone4 going to P12 |
| 257 | Drone1 | team | Drone1 going to P07 |
| 258 | Drone3 | team | Drone3 going to P01 |
| 260 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 270 | Drone2 | team | Drone2 going to P09 |
| 287 | Drone4 | team | Drone4 going to P02 |
| 288 | Drone3 | team | Drone3 holding to avoid Drone1 at P07 |
| 295 | Drone2 | team | Drone2 going to P13 |
| 298 | Drone1 | team | Drone1 going to P05 |
| 298 | Drone3 | team | Drone3 holding to avoid Drone1 at P07 |
| 303 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 308 | Drone3 | team | Drone3 going to P07 |
| 311 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 313 | Drone2 | team | Drone2 going to P09 |
| 321 | Drone1 | team | Drone1 going to P01 |
| 322 | Drone2 | team | Drone2 going to P10 |
| 337 | Drone4 | team | Drone4 going to P05 |
| 343 | Drone3 | team | Drone3 holding to avoid Drone2 at P10 |
| 347 | Drone2 | team | Drone2 going to P12 |
| 351 | Drone1 | team | Drone1 going to P02 |
| 359 | Drone2 | team | Drone2 going to P13 |
| 363 | Drone3 | team | Drone3 going to P10 |
| 371 | Drone1 | team | Drone1 going to P01 |
| 375 | Drone4 | team | Drone4 going to P07 |
| 381 | Drone3 | team | Drone3 going to P12 |
| 388 | Drone4 | team | Drone4 holding to avoid Drone3 at P10 |
| 391 | Drone1 | team | Drone1 going to P09 |
| 391 | Drone2 | team | Drone2 holding to avoid Drone1 at P09 |
| 394 | Drone3 | team | Drone3 holding to avoid Drone1 at P09 |
| 398 | Drone4 | team | Drone4 going to P10 |
| 401 | Drone2 | team | Drone2 going to P01 |
| 414 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 416 | Drone4 | team | Drone4 holding to avoid Drone1 at P09 |
| 424 | Drone3 | team | Drone3 holding to avoid Drone4 at P10 |
| 426 | Drone4 | team | Drone4 going to P02 |
| 435 | Drone1 | team | Drone1 holding to avoid Drone4 at P10 |
| 444 | Drone3 | team | Drone3 going to P10 |
| 445 | Drone1 | team | Drone1 going to P05 |
| 452 | Drone2 | team | Drone2 going to P07 |
| 456 | Drone3 | team | Drone3 going to P09 |
| 464 | Drone4 | team | Drone4 going to P01 |
| 481 | Drone3 | team | Drone3 going to P13 |
| 484 | Drone4 | team | Drone4 going to P02 |
| 487 | Drone2 | team | Drone2 going to P10 |
| 490 | Drone3 | team | Drone3 holding to avoid Drone4 at P01 |
| 491 | Drone1 | team | Drone1 holding to avoid Drone2 at P07 |
| 500 | Drone3 | team | Drone3 holding to avoid Drone4 at P01 |
| 501 | Drone1 | team | Drone1 going to P07 |
| 504 | Drone4 | team | Drone4 going to P01 |
| 505 | Drone2 | team | Drone2 holding to avoid Drone4 at P02 |
| 510 | Drone3 | team | Drone3 holding to avoid Drone4 at P02 |
| 514 | Drone1 | team | Drone1 going to P09 |
| 515 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 520 | Drone3 | team | Drone3 going to P02 |
| 524 | Drone4 | team | Drone4 going to P05 |
| 525 | Drone2 | team | Drone2 going to P07 |
| 543 | Drone2 | team | Drone2 going to P10 |
| 552 | Drone3 | team | Drone3 going to P01 |
| 554 | Drone4 | team | Drone4 going to P07 |
| 555 | Drone1 | team | Drone1 going to P13 |
| 561 | Drone2 | team | Drone2 going to P12 |
| 563 | Drone1 | team | Drone1 going to P02 |
| 567 | Drone4 | team | Drone4 holding to avoid Drone2 at P10 |
| 572 | Drone3 | team | Drone3 going to P05 |
| 574 | Drone2 | team | Drone2 going to P09 |
| 577 | Drone4 | team | Drone4 going to P10 |
| 595 | Drone4 | team | Drone4 going to P07 |
| 596 | Drone1 | team | Drone1 going to P01 |
| 602 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 609 | Drone2 | team | Drone2 going to P02 |
| 612 | Drone3 | team | Drone3 holding to avoid Drone1 at P01 |
| 613 | Drone4 | team | Drone4 going to P10 |
| 616 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 631 | Drone4 | team | Drone4 going to P07 |
| 634 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 636 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 642 | Drone3 | team | Drone3 going to P09 |
| 644 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 646 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 649 | Drone4 | team | Drone4 holding to avoid Drone3 at P05 |
| 654 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 656 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 659 | Drone4 | team | Drone4 going to P10 |
| 664 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 666 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 674 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 676 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 677 | Drone4 | team | Drone4 going to P07 |
| 684 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 686 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 688 | Drone3 | team | Drone3 going to P13 |
| 694 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 695 | Drone4 | team | Drone4 going to P05 |
| 696 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 697 | Drone3 | team | Drone3 holding to avoid Drone4 at P07 |
| 704 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 706 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 707 | Drone3 | team | Drone3 going to P07 |
| 708 | Drone4 | team | Drone4 holding to avoid Drone1 at P01 |
| 714 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 716 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 718 | Drone4 | team | Drone4 going to P09 |
| 724 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 726 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 734 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 736 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 744 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 746 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 748 | Drone3 | team | Drone3 going to P10 |
| 754 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 756 | Drone1 | team | Drone1 going to P05 |
| 764 | Drone4 | team | Drone4 holding to avoid Drone1 at P05 |
| 764 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 766 | Drone3 | team | Drone3 going to P12 |
| 774 | Drone4 | team | Drone4 going to P01 |
| 774 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 778 | Drone3 | team | Drone3 going to P13 |
| 784 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 786 | Drone1 | team | Drone1 holding to avoid Drone4 at P01 |
| 794 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 810 | Drone3 | team | Drone3 going to P09 |
| 816 | Drone1 | team | Drone1 holding to avoid Drone4 at P01 |
| 816 | Drone4 | team | Drone4 holding to avoid Drone2 at P02 |
| 819 | Drone3 | team | Drone3 going to P13 |
| 824 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 826 | Drone1 | team | Drone1 holding to avoid Drone4 at P01 |
| 826 | Drone4 | team | Drone4 holding to avoid Drone2 at P02 |
| 827 | Drone3 | team | Drone3 going to P07 |
| 834 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 836 | Drone1 | team | Drone1 holding to avoid Drone4 at P01 |
| 836 | Drone4 | team | Drone4 holding to avoid Drone2 at P02 |
| 844 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 846 | Drone1 | team | Drone1 going to P10 |
| 846 | Drone4 | team | Drone4 holding to avoid Drone1 at P05 |
| 854 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 856 | Drone4 | team | Drone4 holding to avoid Drone2 at P02 |
| 864 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 866 | Drone4 | team | Drone4 holding to avoid Drone2 at P02 |
| 868 | Drone3 | team | Drone3 going to P05 |
| 873 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 874 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 876 | Drone4 | team | Drone4 holding to avoid Drone2 at P02 |
| 881 | Drone3 | team | Drone3 holding to avoid Drone4 at P01 |
| 883 | Drone1 | team | Drone1 going to P07 |
| 884 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 886 | Drone4 | team | Drone4 going to P09 |
| 891 | Drone3 | team | Drone3 holding to avoid collision at P01 |
| 894 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 901 | Drone1 | team | Drone1 going to P01 |
| 901 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P01 |
| 904 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 911 | Drone3 | team | Drone3 holding to avoid collision with Drone1 at P01 |
| 930 | Drone4 | team | Drone4 going to P13 |
... and 175 more, in the record.

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 128.2 s before the order, 215.2 s after it (10 visits after)
  - P02: longest wait 101.6 s before the order, 569.2 s after it (7 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 22.3 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1738 s, Drone2 1710 s, Drone3 1652 s, Drone4 1582 s

## Reports to Command (4)

- 1586 s, Drone4: Drone4 has completed its patrol and is now landing to report.
- 1653 s, Drone3: Drone3 has finished its mission and is reporting.
- 1712 s, Drone2: Drone2 has finished its mission and is landing to report.
- 1742 s, Drone1: Drone1 has finished its mission and is landing to report.

The model was asked 586 times: 5012.8 s in all, median 10.27 s, longest 13.56 s; 3737289 tokens, the largest single choice 13769. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1742 s of the mock's clock.

**Mission: NOT MET** — Drone4 ended after 1582 s of a 1650 s patrol.
