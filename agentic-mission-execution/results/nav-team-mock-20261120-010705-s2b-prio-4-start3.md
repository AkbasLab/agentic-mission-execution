# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-20T01:07:01, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone2 at 0.63 s, Drone4 at 1.85 s, Drone1 at 3.12 s, Drone3 at 3.33 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 27 | 9 | 6 | 6 | 6 | 120 |
| P02 | 25 | 8 | 6 | 6 | 5 | 174 |
| P04 | 10 | 2 | 2 | 4 | 2 | 101 |
| P05 | 23 | 6 | 4 | 7 | 6 | 156 |
| P07 | 30 | 6 | 8 | 6 | 10 | 122 |
| P09 | 32 | 6 | 7 | 11 | 8 | 128 |
| P10 | 29 | 4 | 9 | 5 | 11 | 145 |
| P12 | 15 | 3 | 4 | 2 | 6 | 391 |
| P13 | 21 | 3 | 7 | 7 | 4 | 133 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 5788 | 26.9 | 1 | 78 | 0 | 0 | 78 | 46 at 5 m/s |
| Drone2 | 5993 | 24.9 | 1 | 88 | 0 | 0 | 88 | 54 at 5 m/s |
| Drone3 | 5659 | 26.9 | 1 | 79 | 0 | 0 | 79 | 53 at 5 m/s |
| Drone4 | 6244 | 24.0 | 1 | 89 | 0 | 0 | 89 | 57 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone2 and Drone3, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1508. Drones in the air are routed 10 m apart.

## What was said (334 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone2 | team | Drone2 going to P01 |
| 8 | Drone4 | team | Drone4 going to P05 |
| 9 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 9 | Drone3 | team | Drone3 going to P02 |
| 19 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 29 | Drone1 | team | Drone1 going to P07 |
| 37 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 47 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 67 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 68 | Drone1 | team | Drone1 going to P10 |
| 68 | Drone3 | team | Drone3 going to P09 |
| 77 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 77 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 86 | Drone1 | team | Drone1 going to P12 |
| 87 | Drone2 | team | Drone2 going to P02 |
| 87 | Drone4 | team | Drone4 going to P07 |
| 93 | Drone3 | team | Drone3 going to P13 |
| 98 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 100 | Drone4 | team | Drone4 going to P10 |
| 102 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 107 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 108 | Drone1 | team | Drone1 going to P09 |
| 112 | Drone3 | team | Drone3 going to P01 |
| 117 | Drone2 | team | Drone2 going to P07 |
| 118 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 128 | Drone4 | team | Drone4 going to P12 |
| 140 | Drone4 | team | Drone4 going to P10 |
| 144 | Drone1 | team | Drone1 going to P13 |
| 152 | Drone1 | team | Drone1 going to P02 |
| 153 | Drone4 | team | Drone4 going to P09 |
| 157 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 162 | Drone3 | team | Drone3 going to P05 |
| 167 | Drone2 | team | Drone2 going to P10 |
| 178 | Drone4 | team | Drone4 going to P13 |
| 185 | Drone1 | team | Drone1 going to P01 |
| 185 | Drone2 | team | Drone2 going to P12 |
| 186 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 192 | Drone3 | team | Drone3 going to P07 |
| 196 | Drone4 | team | Drone4 going to P02 |
| 198 | Drone2 | team | Drone2 going to P09 |
| 205 | Drone1 | team | Drone1 going to P05 |
| 205 | Drone3 | team | Drone3 going to P10 |
| 223 | Drone3 | team | Drone3 going to P07 |
| 229 | Drone4 | team | Drone4 going to P01 |
| 233 | Drone2 | team | Drone2 going to P13 |
| 235 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 241 | Drone3 | team | Drone3 going to P10 |
| 242 | Drone2 | team | Drone2 going to P09 |
| 245 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 249 | Drone4 | team | Drone4 going to P02 |
| 250 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 255 | Drone1 | team | Drone1 going to P07 |
| 259 | Drone3 | team | Drone3 going to P12 |
| 260 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 268 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 269 | Drone4 | team | Drone4 going to P01 |
| 270 | Drone2 | team | Drone2 going to P13 |
| 272 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 278 | Drone1 | team | Drone1 going to P10 |
| 279 | Drone2 | team | Drone2 going to P05 |
| 289 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 296 | Drone1 | team | Drone1 going to P07 |
| 302 | Drone3 | team | Drone3 going to P09 |
| 314 | Drone1 | team | Drone1 going to P02 |
| 319 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 327 | Drone2 | team | Drone2 going to P07 |
| 329 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 337 | Drone3 | team | Drone3 going to P13 |
| 339 | Drone4 | team | Drone4 going to P05 |
| 340 | Drone2 | team | Drone2 going to P10 |
| 346 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 356 | Drone1 | team | Drone1 going to P01 |
| 356 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 358 | Drone2 | team | Drone2 going to P07 |
| 366 | Drone3 | team | Drone3 going to P02 |
| 369 | Drone4 | team | Drone4 going to P09 |
| 376 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 376 | Drone2 | team | Drone2 going to P10 |
| 386 | Drone1 | team | Drone1 going to P05 |
| 394 | Drone2 | team | Drone2 going to P12 |
| 398 | Drone3 | team | Drone3 going to P01 |
| 406 | Drone2 | team | Drone2 going to P13 |
| 415 | Drone4 | team | Drone4 going to P10 |
| 416 | Drone1 | team | Drone1 going to P07 |
| 418 | Drone3 | team | Drone3 going to P02 |
| 429 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 438 | Drone2 | team | Drone2 going to P09 |
| 438 | Drone3 | team | Drone3 going to P01 |
| 440 | Drone4 | team | Drone4 going to P12 |
| 447 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 449 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 452 | Drone4 | team | Drone4 going to P13 |
| 457 | Drone2 | team | Drone2 going to P02 |
| 458 | Drone3 | team | Drone3 going to P05 |
| 469 | Drone1 | team | Drone1 going to P10 |
| 482 | Drone2 | team | Drone2 going to P01 |
| 484 | Drone4 | team | Drone4 going to P07 |
| 487 | Drone1 | team | Drone1 going to P12 |
| 488 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 498 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 499 | Drone1 | team | Drone1 going to P09 |
| 502 | Drone2 | team | Drone2 going to P02 |
| 522 | Drone2 | team | Drone2 going to P01 |
| 525 | Drone4 | team | Drone4 going to P10 |
| 528 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 535 | Drone1 | team | Drone1 going to P13 |
| 538 | Drone3 | team | Drone3 going to P07 |
| 542 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 543 | Drone1 | team | Drone1 going to P02 |
| 543 | Drone4 | team | Drone4 going to P12 |
| 551 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 552 | Drone2 | team | Drone2 going to P05 |
| 556 | Drone4 | team | Drone4 going to P09 |
| 561 | Drone3 | team | Drone3 going to P10 |
| 576 | Drone1 | team | Drone1 going to P01 |
| 579 | Drone3 | team | Drone3 going to P12 |
| 582 | Drone2 | team | Drone2 going to P07 |
| 591 | Drone4 | team | Drone4 going to P13 |
| 592 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 595 | Drone2 | team | Drone2 going to P10 |
| 596 | Drone1 | team | Drone1 going to P02 |
| 600 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 610 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 613 | Drone2 | team | Drone2 going to P07 |
| 616 | Drone1 | team | Drone1 going to P01 |
| 620 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 622 | Drone3 | team | Drone3 going to P09 |
| 630 | Drone4 | team | Drone4 going to P02 |
| 631 | Drone2 | team | Drone2 going to P10 |
| 636 | Drone1 | team | Drone1 going to P05 |
| 649 | Drone2 | team | Drone2 going to P07 |
| 657 | Drone3 | team | Drone3 going to P13 |
| 662 | Drone4 | team | Drone4 going to P01 |
| 666 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 666 | Drone3 | team | Drone3 going to P09 |
| 667 | Drone2 | team | Drone2 going to P10 |
| 674 | Drone3 | team | Drone3 going to P02 |
| 676 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 682 | Drone4 | team | Drone4 going to P07 |
| 685 | Drone2 | team | Drone2 going to P09 |
| 686 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 696 | Drone1 | team | Drone1 going to P01 |
| 699 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 710 | Drone2 | team | Drone2 going to P13 |
| 718 | Drone4 | team | Drone4 going to P05 |
| 718 | Drone2 | team | Drone2 going to P12 |
| 726 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 729 | Drone3 | team | Drone3 holding to avoid Drone1 at P01 |
| 731 | Drone4 | team | Drone4 going to P07 |
| 736 | Drone1 | team | Drone1 holding to avoid Drone3 at P02 |
| 744 | Drone4 | team | Drone4 going to P10 |
| 746 | Drone1 | team | Drone1 holding to avoid Drone3 at P02 |
| 750 | Drone2 | team | Drone2 holding at P12 to avoid Drone4 |
| 756 | Drone1 | team | Drone1 going to P05 |
| 759 | Drone3 | team | Drone3 holding to avoid Drone1 at P01 |
| 762 | Drone4 | team | Drone4 going to P07 |
| 765 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone1 |
| 780 | Drone4 | team | Drone4 going to P09 |
| 780 | Drone2 | team | Drone2 going to P01 |
| 786 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 789 | Drone3 | team | Drone3 going to P13 |
| 796 | Drone1 | team | Drone1 holding to avoid Drone3 at P02 |
| 806 | Drone1 | team | Drone1 going to P02 |
| 821 | Drone4 | team | Drone4 going to P10 |
| 822 | Drone3 | team | Drone3 holding to avoid Drone4 at P09 |
| 831 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 843 | Drone1 | team | Drone1 holding to avoid Drone2 at P01 |
| 846 | Drone4 | team | Drone4 going to P07 |
| 851 | Drone2 | team | Drone2 going to P05 |
| 852 | Drone3 | team | Drone3 going to P09 |
| 853 | Drone1 | team | Drone1 holding to avoid Drone2 at P01 |
| 860 | Drone3 | team | Drone3 holding to avoid Drone2 at P01 |
| 863 | Drone1 | team | Drone1 going to P01 |
| 864 | Drone4 | team | Drone4 going to P10 |
| 881 | Drone2 | team | Drone2 going to P02 |
| 882 | Drone4 | team | Drone4 going to P07 |
| 883 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 890 | Drone3 | team | Drone3 going to P13 |
| 893 | Drone1 | team | Drone1 going to P05 |
| 899 | Drone3 | team | Drone3 going to P09 |
| 900 | Drone4 | team | Drone4 going to P10 |
| 907 | Drone3 | team | Drone3 going to P01 |
| 918 | Drone4 | team | Drone4 going to P12 |
| 918 | Drone2 | team | Drone2 going to P07 |
| 923 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 930 | Drone4 | team | Drone4 going to P10 |
| 933 | Drone1 | team | Drone1 going to P02 |
| 943 | Drone4 | team | Drone4 going to P12 |
| 949 | Drone3 | team | Drone3 going to P05 |
| 955 | Drone4 | team | Drone4 going to P10 |
| 959 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone3 |
| 968 | Drone4 | team | Drone4 going to P09 |
| 971 | Drone1 | team | Drone1 going to P01 |
| 974 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone4 |
| 979 | Drone3 | team | Drone3 holding at P05 to avoid Drone1 |
| 989 | Drone2 | team | Drone2 going to P10 |
| 991 | Drone1 | team | Drone1 going to P02 |
| 993 | Drone4 | team | Drone4 going to P13 |
| 1001 | Drone4 | team | Drone4 going to P09 |
| 1007 | Drone2 | team | Drone2 going to P01 |
... and 134 more, in the record.

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 115.5 s before the order, 120.1 s after it (16 visits after)
  - P02: longest wait 86.5 s before the order, 174.4 s after it (14 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 21.8 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1666 s, Drone2 1706 s, Drone3 1685 s, Drone4 1702 s

## Reports to Command (4)

- 1669 s, Drone1: Drone1 reporting mission complete
- 1688 s, Drone3: Drone3 has completed its patrol mission and is now back home
- 1703 s, Drone4: Drone4 reporting mission complete.
- 1707 s, Drone2: Drone2 reporting: patrol mission completed

The model was asked 454 times: 4378.3 s in all, median 11.02 s, longest 12.76 s; 2975960 tokens, the largest single choice 14229. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1707 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
