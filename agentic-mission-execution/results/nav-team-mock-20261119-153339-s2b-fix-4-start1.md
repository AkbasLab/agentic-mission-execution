# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-19T15:33:34, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone4 at 1.28 s, Drone3 at 2.45 s, Drone1 at 2.58 s, Drone2 at 3.56 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 22 | 6 | 4 | 5 | 7 | 237 |
| P02 | 19 | 4 | 5 | 4 | 6 | 262 |
| P04 | 8 | 2 | 2 | 3 | 1 | 150 |
| P05 | 20 | 6 | 6 | 5 | 3 | 165 |
| P07 | 24 | 7 | 5 | 6 | 6 | 170 |
| P09 | 23 | 6 | 6 | 5 | 6 | 192 |
| P10 | 23 | 8 | 6 | 5 | 4 | 245 |
| P12 | 14 | 4 | 4 | 3 | 3 | 232 |
| P13 | 19 | 6 | 5 | 4 | 4 | 200 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 5330 | 27.9 | 1 | 98 | 0 | 0 | 98 | 50 at 5 m/s |
| Drone2 | 4767 | 34.2 | 11 | 115 | 0 | 0 | 115 | 43 at 5 m/s |
| Drone3 | 5194 | 31.0 | 1 | 89 | 0 | 0 | 90 | 41 at 5 m/s |
| Drone4 | 5265 | 31.1 | 3 | 89 | 0 | 0 | 89 | 40 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 29 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1731. Drones in the air are routed 10 m apart.

## What was said (392 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone4 | team | Drone4 going to P01 |
| 8 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 9 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 10 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 18 | Drone3 | team | Drone3 going to P05 |
| 19 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 20 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 29 | Drone1 | team | Drone1 going to P02 |
| 30 | Drone2 | team | Drone2 going to P07 |
| 47 | Drone4 | team | Drone4 going to P09 |
| 48 | Drone3 | team | Drone3 going to P10 |
| 68 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 75 | Drone3 | team | Drone3 going to P12 |
| 88 | Drone2 | team | Drone2 going to P10 |
| 88 | Drone3 | team | Drone3 going to P13 |
| 88 | Drone1 | team | Drone1 going to P01 |
| 91 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 106 | Drone2 | team | Drone2 going to P12 |
| 108 | Drone1 | team | Drone1 going to P05 |
| 118 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 120 | Drone3 | team | Drone3 going to P07 |
| 121 | Drone4 | team | Drone4 going to P10 |
| 128 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 138 | Drone2 | team | Drone2 going to P13 |
| 138 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 146 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 156 | Drone4 | team | Drone4 going to P12 |
| 161 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 168 | Drone1 | team | Drone1 going to P01 |
| 169 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 170 | Drone2 | team | Drone2 going to P09 |
| 171 | Drone3 | team | Drone3 going to P10 |
| 179 | Drone2 | team | Drone2 going to P02 |
| 179 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 189 | Drone4 | team | Drone4 going to P07 |
| 189 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 198 | Drone1 | team | Drone1 going to P05 |
| 199 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 204 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 209 | Drone4 | team | Drone4 going to P01 |
| 209 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 214 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 219 | Drone3 | team | Drone3 going to P07 |
| 224 | Drone2 | team | Drone2 going to P09 |
| 228 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 237 | Drone3 | team | Drone3 going to P10 |
| 238 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 244 | Drone4 | team | Drone4 going to P02 |
| 248 | Drone1 | team | Drone1 going to P07 |
| 249 | Drone2 | team | Drone2 going to P13 |
| 255 | Drone3 | team | Drone3 going to P12 |
| 257 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 261 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 264 | Drone4 | team | Drone4 going to P01 |
| 267 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 267 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 271 | Drone1 | team | Drone1 going to P10 |
| 277 | Drone2 | team | Drone2 going to P02 |
| 277 | Drone3 | team | Drone3 going to P05 |
| 284 | Drone4 | team | Drone4 going to P07 |
| 289 | Drone1 | team | Drone1 going to P12 |
| 302 | Drone1 | team | Drone1 going to P13 |
| 309 | Drone3 | team | Drone3 going to P09 |
| 310 | Drone2 | team | Drone2 going to P01 |
| 320 | Drone4 | team | Drone4 going to P10 |
| 330 | Drone2 | team | Drone2 going to P02 |
| 334 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 338 | Drone4 | team | Drone4 going to P07 |
| 344 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 350 | Drone2 | team | Drone2 going to P05 |
| 354 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 355 | Drone3 | team | Drone3 going to P01 |
| 356 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 364 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 366 | Drone4 | team | Drone4 going to P02 |
| 374 | Drone1 | team | Drone1 going to P09 |
| 382 | Drone1 | team | Drone1 going to P13 |
| 387 | Drone2 | team | Drone2 going to P07 |
| 391 | Drone1 | team | Drone1 going to P10 |
| 397 | Drone3 | team | Drone3 going to P05 |
| 400 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 408 | Drone4 | team | Drone4 going to P09 |
| 415 | Drone1 | team | Drone1 going to P01 |
| 420 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 427 | Drone3 | team | Drone3 going to P02 |
| 430 | Drone2 | team | Drone2 going to P10 |
| 433 | Drone4 | team | Drone4 going to P13 |
| 441 | Drone4 | team | Drone4 going to P12 |
| 448 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 455 | Drone1 | team | Drone1 going to P05 |
| 465 | Drone3 | team | Drone3 going to P07 |
| 473 | Drone4 | team | Drone4 going to P01 |
| 478 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 485 | Drone1 | team | Drone1 going to P02 |
| 488 | Drone2 | team | Drone2 going to P12 |
| 501 | Drone2 | team | Drone2 going to P13 |
| 505 | Drone3 | team | Drone3 going to P10 |
| 522 | Drone1 | team | Drone1 going to P05 |
| 523 | Drone3 | team | Drone3 going to P07 |
| 524 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 533 | Drone2 | team | Drone2 going to P09 |
| 534 | Drone4 | team | Drone4 going to P02 |
| 541 | Drone2 | team | Drone2 going to P10 |
| 541 | Drone3 | team | Drone3 going to P12 |
| 554 | Drone4 | team | Drone4 going to P13 |
| 560 | Drone1 | team | Drone1 going to P07 |
| 561 | Drone3 | team | Drone3 going to P01 |
| 566 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 573 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 576 | Drone2 | team | Drone2 going to P12 |
| 586 | Drone4 | team | Drone4 going to P09 |
| 589 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 589 | Drone1 | team | Drone1 going to P10 |
| 595 | Drone4 | team | Drone4 going to P13 |
| 599 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 603 | Drone4 | team | Drone4 going to P02 |
| 607 | Drone1 | team | Drone1 going to P07 |
| 609 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 612 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 619 | Drone2 | team | Drone2 going to P10 |
| 625 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 631 | Drone2 | team | Drone2 going to P05 |
| 636 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 642 | Drone3 | team | Drone3 going to P09 |
| 645 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 646 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 656 | Drone4 | team | Drone4 going to P01 |
| 659 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 665 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 669 | Drone2 | team | Drone2 going to P02 |
| 676 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 685 | Drone1 | team | Drone1 going to P10 |
| 686 | Drone3 | team | Drone3 going to P13 |
| 694 | Drone3 | team | Drone3 going to P09 |
| 703 | Drone1 | team | Drone1 going to P07 |
| 703 | Drone3 | team | Drone3 going to P13 |
| 706 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 706 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 711 | Drone3 | team | Drone3 going to P09 |
| 716 | Drone4 | team | Drone4 going to P05 |
| 716 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 720 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 721 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 726 | Drone2 | team | Drone2 going to P01 |
| 730 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 740 | Drone3 | team | Drone3 going to P02 |
| 741 | Drone1 | team | Drone1 going to P10 |
| 746 | Drone4 | team | Drone4 holding to avoid Drone1 at P07 |
| 746 | Drone2 | team | Drone2 holding to avoid Drone3 at P02 |
| 756 | Drone4 | team | Drone4 going to P07 |
| 759 | Drone1 | team | Drone1 going to P12 |
| 765 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P01 |
| 766 | Drone2 | team | Drone2 going to P05 |
| 769 | Drone4 | team | Drone4 going to P10 |
| 771 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 775 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P01 |
| 785 | Drone3 | team | Drone3 going to P01 |
| 787 | Drone4 | team | Drone4 holding to avoid Drone3 at P01 |
| 791 | Drone1 | team | Drone1 going to P07 |
| 796 | Drone2 | team | Drone2 holding to avoid Drone3 at P01 |
| 797 | Drone4 | team | Drone4 going to P02 |
| 805 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P02 |
| 811 | Drone1 | team | Drone1 going to P10 |
| 826 | Drone2 | team | Drone2 going to P07 |
| 829 | Drone1 | team | Drone1 going to P12 |
| 835 | Drone4 | team | Drone4 holding to avoid Drone3 at P01 |
| 835 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 839 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 842 | Drone1 | team | Drone1 going to P09 |
| 845 | Drone4 | team | Drone4 holding to avoid Drone3 at P01 |
| 845 | Drone3 | team | Drone3 going to P05 |
| 849 | Drone2 | team | Drone2 going to P10 |
| 855 | Drone4 | team | Drone4 holding to avoid Drone3 at P01 |
| 865 | Drone4 | team | Drone4 going to P01 |
| 867 | Drone2 | team | Drone2 going to P07 |
| 875 | Drone3 | team | Drone3 going to P02 |
| 877 | Drone1 | team | Drone1 going to P13 |
| 885 | Drone4 | team | Drone4 holding to avoid Drone3 at P02 |
| 885 | Drone2 | team | Drone2 going to P05 |
| 886 | Drone1 | team | Drone1 going to P09 |
| 894 | Drone1 | team | Drone1 going to P13 |
| 898 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 903 | Drone1 | team | Drone1 holding to avoid Drone4 at P01 |
| 908 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 912 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P01 |
| 913 | Drone1 | team | Drone1 going to P07 |
| 915 | Drone4 | team | Drone4 going to P09 |
| 918 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 922 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P01 |
| 928 | Drone2 | team | Drone2 going to P01 |
| 932 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P01 |
| 954 | Drone1 | team | Drone1 going to P10 |
| 958 | Drone2 | team | Drone2 holding to avoid Drone3 at P02 |
| 959 | Drone4 | team | Drone4 going to P13 |
| 962 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P01 |
| 967 | Drone4 | team | Drone4 going to P07 |
| 968 | Drone2 | team | Drone2 holding to avoid Drone3 at P02 |
| 972 | Drone1 | team | Drone1 going to P12 |
| 972 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P01 |
| 978 | Drone2 | team | Drone2 holding to avoid Drone3 at P02 |
... and 192 more, in the record.

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 90.2 s before the order, 236.9 s after it (12 visits after)
  - P02: longest wait 115.7 s before the order, 261.4 s after it (10 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 27 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1694 s, Drone2 1647 s, Drone3 1607 s, Drone4 1734 s

## Reports to Command (4)

- 1609 s, Drone3: Drone3 finished the mission and is reporting.
- 1652 s, Drone1: Drone1 finished the mission and is reporting.
- 1696 s, Drone1: Drone1 finished the mission and is reporting.
- 1735 s, Drone4: Drone4 finished the mission and is reporting.

The model was asked 592 times: 5078.2 s in all, median 10.28 s, longest 13.87 s; 3770393 tokens, the largest single choice 13715. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1735 s of the mock's clock.

**Mission: NOT MET** — Drone2 ended after 1647 s of a 1650 s patrol; Drone3 ended after 1607 s of a 1650 s patrol.
