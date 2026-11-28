# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-19T21:37:09, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 24 | 5 | 6 | 5 | 8 | 146 |
| P02 | 21 | 5 | 4 | 4 | 8 | 212 |
| P04 | 8 | 3 | 2 | 1 | 2 | 122 |
| P05 | 20 | 4 | 4 | 5 | 7 | 137 |
| P07 | 29 | 8 | 4 | 12 | 5 | 137 |
| P09 | 22 | 8 | 7 | 3 | 4 | 176 |
| P10 | 23 | 6 | 4 | 9 | 4 | 175 |
| P12 | 16 | 3 | 4 | 6 | 3 | 426 |
| P13 | 17 | 5 | 6 | 3 | 3 | 183 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 5522 | 27.5 | 2 | 101 | 0 | 0 | 101 | 48 at 5 m/s |
| Drone2 | 4912 | 32.8 | 1 | 93 | 0 | 0 | 92 | 39 at 5 m/s, 1 at 8 m/s |
| Drone3 | 5800 | 25.8 | 1 | 91 | 0 | 0 | 91 | 48 at 5 m/s |
| Drone4 | 5452 | 29.4 | 1 | 88 | 0 | 0 | 88 | 45 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone3 and Drone4, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1701. Drones in the air are routed 10 m apart.

## What was said (372 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone3 | team | Drone3 heading to P01 |
| 8 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 10 | Drone4 | team | Drone4 heading to P02 |
| 11 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 18 | Drone2 | team | Drone2 heading to P05 |
| 21 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 31 | Drone1 | team | Drone1 heading to P07 |
| 47 | Drone3 | team | Drone3 heading to P09 |
| 48 | Drone2 | team | Drone2 heading to P10 |
| 69 | Drone4 | team | Drone4 heading to P01 |
| 69 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 75 | Drone2 | team | Drone2 heading to P12 |
| 88 | Drone2 | team | Drone2 heading to P13 |
| 89 | Drone4 | team | Drone4 heading to P02 |
| 89 | Drone1 | team | Drone1 heading to P10 |
| 91 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 107 | Drone1 | team | Drone1 heading to P12 |
| 109 | Drone4 | team | Drone4 heading to P05 |
| 120 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 120 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 121 | Drone3 | team | Drone3 holding to avoid Drone2 at P13 |
| 130 | Drone1 | team | Drone1 heading to P01 |
| 130 | Drone2 | team | Drone2 heading to P07 |
| 131 | Drone3 | team | Drone3 holding to avoid Drone2 at P13 |
| 141 | Drone3 | team | Drone3 heading to P13 |
| 146 | Drone4 | team | Drone4 holding to avoid Drone2 at P07 |
| 149 | Drone3 | team | Drone3 heading to P02 |
| 171 | Drone2 | team | Drone2 heading to P10 |
| 176 | Drone4 | team | Drone4 holding to avoid Drone2 at P07 |
| 180 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 182 | Drone3 | team | Drone3 heading to P07 |
| 186 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 189 | Drone2 | team | Drone2 heading to P12 |
| 190 | Drone1 | team | Drone1 heading to P09 |
| 196 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 201 | Drone2 | team | Drone2 heading to P01 |
| 222 | Drone3 | team | Drone3 heading to P10 |
| 226 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 234 | Drone1 | team | Drone1 heading to P13 |
| 236 | Drone4 | team | Drone4 heading to P07 |
| 240 | Drone3 | team | Drone3 heading to P12 |
| 243 | Drone1 | team | Drone1 heading to P02 |
| 249 | Drone4 | team | Drone4 holding to avoid Drone3 at P10 |
| 252 | Drone2 | team | Drone2 heading to P05 |
| 253 | Drone3 | team | Drone3 holding to avoid Drone2 at P01 |
| 259 | Drone4 | team | Drone4 heading to P10 |
| 263 | Drone3 | team | Drone3 holding to avoid Drone4 at P07 |
| 273 | Drone3 | team | Drone3 heading to P07 |
| 275 | Drone1 | team | Drone1 heading to P01 |
| 277 | Drone4 | team | Drone4 holding to avoid Drone3 at P12 |
| 287 | Drone4 | team | Drone4 heading to P12 |
| 293 | Drone3 | team | Drone3 holding to avoid Drone4 at P10 |
| 295 | Drone1 | team | Drone1 heading to P05 |
| 300 | Drone4 | team | Drone4 heading to P13 |
| 303 | Drone3 | team | Drone3 heading to P10 |
| 311 | Drone2 | team | Drone2 heading to P01 |
| 321 | Drone3 | team | Drone3 heading to P12 |
| 325 | Drone1 | team | Drone1 heading to P07 |
| 332 | Drone4 | team | Drone4 heading to P09 |
| 333 | Drone3 | team | Drone3 holding to avoid Drone4 at P13 |
| 338 | Drone1 | team | Drone1 heading to P10 |
| 340 | Drone4 | team | Drone4 heading to P02 |
| 343 | Drone3 | team | Drone3 holding to avoid Drone1 at P07 |
| 353 | Drone2 | team | Drone2 heading to P05 |
| 353 | Drone3 | team | Drone3 heading to P07 |
| 356 | Drone1 | team | Drone1 holding to avoid Drone2 at P01 |
| 365 | Drone4 | team | Drone4 heading to P01 |
| 366 | Drone1 | team | Drone1 heading to P12 |
| 373 | Drone3 | team | Drone3 holding to avoid Drone1 at P10 |
| 379 | Drone1 | team | Drone1 heading to P09 |
| 383 | Drone2 | team | Drone2 heading to P02 |
| 383 | Drone3 | team | Drone3 holding to avoid Drone2 at P05 |
| 385 | Drone4 | team | Drone4 holding to avoid Drone2 at P05 |
| 393 | Drone3 | team | Drone3 heading to P10 |
| 395 | Drone4 | team | Drone4 heading to P05 |
| 411 | Drone3 | team | Drone3 heading to P07 |
| 414 | Drone1 | team | Drone1 holding to avoid Drone3 at P10 |
| 421 | Drone2 | team | Drone2 heading to P13 |
| 424 | Drone1 | team | Drone1 heading to P10 |
| 425 | Drone4 | team | Drone4 heading to P01 |
| 429 | Drone3 | team | Drone3 holding to avoid Drone4 at P05 |
| 439 | Drone3 | team | Drone3 heading to P05 |
| 449 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 452 | Drone3 | team | Drone3 heading to P07 |
| 453 | Drone2 | team | Drone2 heading to P09 |
| 455 | Drone4 | team | Drone4 heading to P02 |
| 459 | Drone1 | team | Drone1 holding to avoid Drone4 at P01 |
| 462 | Drone2 | team | Drone2 heading to P13 |
| 465 | Drone3 | team | Drone3 heading to P01 |
| 469 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 470 | Drone2 | team | Drone2 heading to P12 |
| 475 | Drone4 | team | Drone4 heading to P05 |
| 479 | Drone1 | team | Drone1 heading to P07 |
| 497 | Drone1 | team | Drone1 heading to P02 |
| 501 | Drone3 | team | Drone3 holding to avoid Drone1 at P07 |
| 502 | Drone2 | team | Drone2 holding at P12 to avoid Drone1 |
| 511 | Drone3 | team | Drone3 heading to P07 |
| 512 | Drone2 | team | Drone2 heading to P10 |
| 513 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 523 | Drone4 | team | Drone4 heading to P01 |
| 525 | Drone2 | team | Drone2 holding at P10 to avoid Drone4 |
| 535 | Drone2 | team | Drone2 heading to P12 |
| 539 | Drone1 | team | Drone1 heading to P09 |
| 546 | Drone3 | team | Drone3 heading to P10 |
| 547 | Drone2 | team | Drone2 holding at P12 to avoid Drone3 |
| 553 | Drone4 | team | Drone4 heading to P02 |
| 557 | Drone2 | team | Drone2 heading to P07 |
| 564 | Drone1 | team | Drone1 holding to avoid Drone4 at P01 |
| 564 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone2 |
| 573 | Drone4 | team | Drone4 heading to P05 |
| 574 | Drone1 | team | Drone1 heading to P13 |
| 574 | Drone3 | team | Drone3 heading to P12 |
| 577 | Drone2 | team | Drone2 holding at P07 to avoid Drone3 |
| 583 | Drone1 | team | Drone1 heading to P09 |
| 587 | Drone3 | team | Drone3 heading to P01 |
| 587 | Drone2 | team | Drone2 holding at P07 to avoid Drone3 |
| 591 | Drone1 | team | Drone1 heading to P10 |
| 602 | Drone2 | team | Drone2 heading to P02 |
| 610 | Drone4 | team | Drone4 holding to avoid Drone2 at P07 |
| 616 | Drone1 | team | Drone1 heading to P07 |
| 620 | Drone4 | team | Drone4 holding at P05 to avoid Drone3 at P01 |
| 634 | Drone1 | team | Drone1 holding at P07 to avoid Drone3 |
| 637 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone2 |
| 644 | Drone1 | team | Drone1 holding at P07 to avoid Drone3 at P01 |
| 644 | Drone2 | team | Drone2 holding at P02 to avoid Drone3 at P01 |
| 650 | Drone4 | team | Drone4 heading to P09 |
| 654 | Drone1 | team | Drone1 holding at P07 to avoid Drone4 |
| 654 | Drone2 | team | Drone2 holding at P02 to avoid Drone3 at P01 |
| 657 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone2 at P02 |
| 664 | Drone1 | team | Drone1 heading to P10 |
| 664 | Drone2 | team | Drone2 holding at P02 to avoid Drone3 at P01 |
| 667 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone2 at P02 |
| 674 | Drone2 | team | Drone2 holding at P02 to avoid Drone3 at P01 |
| 677 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone2 at P02 |
| 682 | Drone1 | team | Drone1 heading to P07 |
| 684 | Drone2 | team | Drone2 holding at P02 to avoid Drone3 at P01 |
| 687 | Drone3 | team | Drone3 heading to P05 |
| 694 | Drone2 | team | Drone2 holding at P02 to avoid Drone3 |
| 696 | Drone4 | team | Drone4 heading to P10 instead of P01, due to Drone3's position |
| 700 | Drone1 | team | Drone1 heading to P01 |
| 704 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 717 | Drone3 | team | Drone3 heading to P07 |
| 721 | Drone4 | team | Drone4 heading to P12 |
| 730 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone4 |
| 734 | Drone4 | team | Drone4 heading to P13 |
| 734 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 736 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 740 | Drone3 | team | Drone3 heading to P10 |
| 746 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 756 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 758 | Drone3 | team | Drone3 heading to P07 |
| 764 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 at P01 |
| 766 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 766 | Drone4 | team | Drone4 heading to P09 |
| 774 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone1 at P01 |
| 774 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 at P01 |
| 776 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 776 | Drone3 | team | Drone3 heading to P10 |
| 784 | Drone4 | team | Drone4 heading to P13 |
| 784 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 at P01 |
| 786 | Drone1 | team | Drone1 holding at P01 to avoid Drone2 at P02 |
| 793 | Drone4 | team | Drone4 heading to P07 |
| 794 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 at P01 |
| 794 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone4 at P07 |
| 796 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 at P02 |
| 804 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 at P01 |
| 804 | Drone3 | team | Drone3 heading to P05 |
| 806 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 at P02 |
| 814 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 at P01 |
| 816 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 at P02 |
| 824 | Drone2 | team | Drone2 heading to P09 |
| 826 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 832 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone2 |
| 834 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 836 | Drone1 | team | Drone1 heading to P02 |
| 842 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone1 |
| 844 | Drone4 | team | Drone4 heading to P10 |
| 849 | Drone2 | team | Drone2 heading to P13 |
| 852 | Drone3 | team | Drone3 heading to P01 |
| 856 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone3 |
| 858 | Drone2 | team | Drone2 heading to P09 |
| 862 | Drone4 | team | Drone4 heading to P07 |
| 866 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone4 |
| 876 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone3 |
| 880 | Drone4 | team | Drone4 heading to P05 |
| 882 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone1 at P02 |
| 886 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone3 at P01 |
| 886 | Drone2 | team | Drone2 heading to P13 |
| 892 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone1 at P02 |
| 893 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 at P01 |
| 895 | Drone2 | team | Drone2 heading to P07 |
| 896 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone3 at P01 |
| 902 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone1 at P02 |
| 903 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 at P01 |
| 906 | Drone1 | team | Drone1 heading to P09 |
| 912 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone1 |
| 913 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone1 |
| 922 | Drone3 | team | Drone3 heading to P02 |
| 923 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 931 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone3 |
... and 172 more, in the record.

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 91.3 s before the order, 146.5 s after it (14 visits after)
  - P02: longest wait 93.2 s before the order, 211.5 s after it (12 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 35.4 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1692 s, Drone2 1888 s, Drone3 1701 s, Drone4 1689 s

## Reports to Command (4)

- 1693 s, Drone4: Drone4 reporting: patrol completed.
- 1696 s, Drone1: Drone1 reporting: patrol completed.
- 1702 s, Drone3: Drone3 has completed its patrol and is now back at home.
- 1889 s, Drone2: Drone2 reporting: patrol mission completed.

The model was asked 560 times: 5051.7 s in all, median 10.63 s, longest 13.01 s; 3625619 tokens, the largest single choice 13930. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1889 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
