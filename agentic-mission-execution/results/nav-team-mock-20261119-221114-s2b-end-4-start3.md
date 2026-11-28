# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-19T22:11:10, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone2 at 0.63 s, Drone4 at 1.85 s, Drone1 at 3.12 s, Drone3 at 3.33 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 23 | 4 | 7 | 6 | 6 | 214 |
| P02 | 19 | 5 | 4 | 4 | 6 | 300 |
| P04 | 7 | 2 | 2 | 1 | 2 | 181 |
| P05 | 23 | 3 | 7 | 6 | 7 | 140 |
| P07 | 25 | 7 | 7 | 4 | 7 | 179 |
| P09 | 18 | 4 | 4 | 6 | 4 | 185 |
| P10 | 24 | 4 | 7 | 4 | 9 | 206 |
| P12 | 15 | 3 | 4 | 4 | 4 | 266 |
| P13 | 18 | 4 | 4 | 6 | 4 | 229 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 4148 | 35.2 | 1 | 90 | 0 | 0 | 90 | 36 at 5 m/s |
| Drone2 | 5854 | 25.6 | 1 | 96 | 0 | 0 | 95 | 46 at 5 m/s, 1 at 8 m/s |
| Drone3 | 5367 | 30.2 | 1 | 90 | 0 | 0 | 90 | 42 at 5 m/s |
| Drone4 | 6126 | 26.0 | 1 | 83 | 0 | 0 | 83 | 49 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone2 and Drone3, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1647. Drones in the air are routed 10 m apart.

## What was said (358 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone2 | team | Drone2 going to P01 |
| 8 | Drone4 | team | Drone4 going to P05 |
| 9 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 9 | Drone3 | team | Drone3 going to P02 |
| 19 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 29 | Drone1 | team | Drone1 going to P07 |
| 37 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 47 | Drone2 | team | Drone2 going to P09 |
| 67 | Drone4 | team | Drone4 going to P10 |
| 68 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 68 | Drone3 | team | Drone3 going to P01 |
| 88 | Drone3 | team | Drone3 going to P02 |
| 91 | Drone2 | team | Drone2 going to P13 |
| 94 | Drone4 | team | Drone4 going to P12 |
| 98 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 99 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 107 | Drone4 | team | Drone4 going to P01 |
| 108 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 108 | Drone3 | team | Drone3 going to P05 |
| 109 | Drone2 | team | Drone2 holding to avoid collision |
| 118 | Drone1 | team | Drone1 going to P10 |
| 119 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 129 | Drone2 | team | Drone2 going to P07 |
| 136 | Drone1 | team | Drone1 going to P12 |
| 146 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 148 | Drone1 | team | Drone1 going to P09 |
| 157 | Drone4 | team | Drone4 going to P02 |
| 170 | Drone2 | team | Drone2 going to P10 |
| 176 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 177 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 184 | Drone1 | team | Drone1 going to P13 |
| 186 | Drone3 | team | Drone3 going to P07 |
| 187 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 188 | Drone2 | team | Drone2 going to P12 |
| 192 | Drone1 | team | Drone1 going to P01 |
| 197 | Drone4 | team | Drone4 going to P05 |
| 199 | Drone3 | team | Drone3 going to P10 |
| 201 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 211 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 217 | Drone3 | team | Drone3 going to P09 |
| 221 | Drone2 | team | Drone2 going to P02 |
| 235 | Drone4 | team | Drone4 going to P07 |
| 242 | Drone3 | team | Drone3 going to P13 |
| 243 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 248 | Drone4 | team | Drone4 going to P10 |
| 250 | Drone3 | team | Drone3 going to P12 |
| 253 | Drone1 | team | Drone1 going to P05 |
| 266 | Drone4 | team | Drone4 going to P07 |
| 271 | Drone2 | team | Drone2 going to P09 |
| 282 | Drone3 | team | Drone3 going to P01 |
| 283 | Drone1 | team | Drone1 going to P02 |
| 284 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 296 | Drone2 | team | Drone2 going to P13 |
| 299 | Drone4 | team | Drone4 going to P10 |
| 305 | Drone2 | team | Drone2 going to P05 |
| 317 | Drone4 | team | Drone4 going to P07 |
| 320 | Drone1 | team | Drone1 going to P09 |
| 333 | Drone3 | team | Drone3 going to P02 |
| 335 | Drone4 | team | Drone4 going to P10 |
| 345 | Drone1 | team | Drone1 going to P13 |
| 353 | Drone2 | team | Drone2 going to P07 |
| 353 | Drone3 | team | Drone3 going to P01 |
| 353 | Drone4 | team | Drone4 going to P12 |
| 354 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 364 | Drone1 | team | Drone1 going to P02 |
| 365 | Drone4 | team | Drone4 going to P09 |
| 366 | Drone2 | team | Drone2 going to P10 |
| 373 | Drone3 | team | Drone3 going to P05 |
| 384 | Drone2 | team | Drone2 going to P07 |
| 396 | Drone1 | team | Drone1 going to P01 |
| 401 | Drone4 | team | Drone4 going to P10 |
| 402 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 403 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 412 | Drone2 | team | Drone2 going to P12 |
| 413 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 416 | Drone1 | team | Drone1 going to P02 |
| 423 | Drone3 | team | Drone3 going to P07 |
| 426 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 432 | Drone2 | team | Drone2 going to P01 |
| 436 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 436 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 436 | Drone1 | team | Drone1 going to P05 |
| 446 | Drone3 | team | Drone3 going to P09 |
| 446 | Drone4 | team | Drone4 going to P12 |
| 458 | Drone4 | team | Drone4 going to P13 |
| 474 | Drone1 | team | Drone1 going to P07 |
| 482 | Drone2 | team | Drone2 going to P02 |
| 487 | Drone1 | team | Drone1 going to P10 |
| 487 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 490 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 497 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 500 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 502 | Drone2 | team | Drone2 going to P01 |
| 505 | Drone1 | team | Drone1 going to P12 |
| 507 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 510 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 517 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 517 | Drone1 | team | Drone1 going to P07 |
| 520 | Drone4 | team | Drone4 going to P02 |
| 522 | Drone2 | team | Drone2 going to P05 |
| 527 | Drone3 | team | Drone3 going to P10 |
| 537 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 552 | Drone3 | team | Drone3 going to P12 |
| 552 | Drone2 | team | Drone2 going to P09 |
| 553 | Drone4 | team | Drone4 going to P01 |
| 557 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 564 | Drone3 | team | Drone3 going to P13 |
| 573 | Drone4 | team | Drone4 going to P02 |
| 577 | Drone1 | team | Drone1 going to P10 |
| 593 | Drone4 | team | Drone4 going to P05 |
| 595 | Drone1 | team | Drone1 going to P07 |
| 596 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 598 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 606 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 608 | Drone2 | team | Drone2 going to P01 |
| 613 | Drone1 | team | Drone1 going to P02 |
| 616 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 626 | Drone3 | team | Drone3 going to P09 |
| 630 | Drone4 | team | Drone4 going to P07 |
| 635 | Drone3 | team | Drone3 going to P13 |
| 643 | Drone3 | team | Drone3 going to P09 |
| 643 | Drone4 | team | Drone4 going to P10 |
| 650 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 652 | Drone3 | team | Drone3 going to P13 |
| 655 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 660 | Drone3 | team | Drone3 going to P05 |
| 661 | Drone4 | team | Drone4 going to P07 |
| 670 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 675 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 679 | Drone4 | team | Drone4 going to P10 |
| 680 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 690 | Drone2 | team | Drone2 going to P07 |
| 695 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 697 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 707 | Drone4 | team | Drone4 going to P01 |
| 708 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 715 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 718 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 726 | Drone2 | team | Drone2 going to P10 |
| 735 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 744 | Drone2 | team | Drone2 going to P07 |
| 747 | Drone4 | team | Drone4 going to P09 |
| 748 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 755 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 758 | Drone3 | team | Drone3 going to P01 |
| 762 | Drone2 | team | Drone2 going to P10 |
| 775 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 780 | Drone2 | team | Drone2 going to P12 |
| 788 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 791 | Drone4 | team | Drone4 going to P13 |
| 792 | Drone2 | team | Drone2 going to P10 |
| 795 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 798 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 800 | Drone4 | team | Drone4 going to P05 |
| 805 | Drone2 | team | Drone2 going to P07 |
| 808 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 815 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 818 | Drone3 | team | Drone3 going to P09 |
| 823 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 833 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 835 | Drone1 | team | Drone1 going to P01 |
| 843 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 848 | Drone4 | team | Drone4 going to P02 |
| 853 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 855 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 862 | Drone3 | team | Drone3 going to P13 |
| 863 | Drone2 | team | Drone2 going to P05 |
| 871 | Drone3 | team | Drone3 going to P10 |
| 876 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 885 | Drone1 | team | Drone1 going to P07 |
| 885 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 886 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 895 | Drone3 | team | Drone3 going to P12 |
| 895 | Drone4 | team | Drone4 going to P01 |
| 896 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 906 | Drone2 | team | Drone2 going to P02 |
| 907 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 915 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 917 | Drone3 | team | Drone3 going to P05 |
| 921 | Drone1 | team | Drone1 going to P10 |
| 939 | Drone1 | team | Drone1 going to P12 |
| 943 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P01 |
| 945 | Drone4 | team | Drone4 going to P07 |
| 949 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 951 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 953 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 959 | Drone3 | team | Drone3 going to P01 |
| 963 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P01 |
| 971 | Drone1 | team | Drone1 going to P13 |
| 981 | Drone4 | team | Drone4 going to P10 |
| 989 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P02 |
| 993 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P01 |
| 999 | Drone4 | team | Drone4 going to P05 |
| 999 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P02 |
| 1003 | Drone1 | team | Drone1 going to P09 |
| 1003 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P01 |
| 1009 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P02 |
| 1012 | Drone1 | team | Drone1 going to P13 |
| 1013 | Drone2 | team | Drone2 going to P04 |
| 1019 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P02 |
... and 158 more, in the record.

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 90.3 s before the order, 213.6 s after it (12 visits after)
  - P02: longest wait 93.6 s before the order, 300.2 s after it (8 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 37.7 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1906 s, Drone2 1701 s, Drone3 1732 s, Drone4 1650 s

## Reports to Command (4)

- 1652 s, Drone4: Drone4 reporting: the team has completed the patrol mission.
- 1702 s, Drone2: Drone2 has completed its patrol mission and is now back home with low battery
- 1735 s, Drone3: Drone3 finished the mission
- 1910 s, Drone1: Drone1 finished the mission.

The model was asked 539 times: 4912.9 s in all, median 10.90 s, longest 12.59 s; 3505311 tokens, the largest single choice 13947. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1910 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
