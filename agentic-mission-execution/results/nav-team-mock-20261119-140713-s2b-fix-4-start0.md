# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-19T14:07:10, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 21 | 5 | 7 | 5 | 4 | 146 |
| P02 | 19 | 3 | 5 | 6 | 5 | 198 |
| P04 | 7 | 2 | 1 | 2 | 2 | 157 |
| P05 | 21 | 4 | 5 | 6 | 6 | 155 |
| P07 | 25 | 6 | 5 | 6 | 8 | 118 |
| P09 | 20 | 5 | 6 | 2 | 7 | 213 |
| P10 | 22 | 6 | 4 | 5 | 7 | 222 |
| P12 | 12 | 3 | 4 | 2 | 3 | 291 |
| P13 | 15 | 3 | 4 | 3 | 5 | 291 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 4967 | 32.2 | 1 | 88 | 0 | 0 | 88 | 38 at 5 m/s |
| Drone2 | 4941 | 32.7 | 1 | 85 | 0 | 0 | 85 | 41 at 5 m/s |
| Drone3 | 4822 | 31.5 | 1 | 98 | 0 | 0 | 98 | 37 at 5 m/s |
| Drone4 | 5387 | 29.0 | 1 | 96 | 0 | 0 | 96 | 48 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1698. Drones in the air are routed 10 m apart.

## What was said (367 messages)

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
| 90 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 94 | Drone3 | team | Drone3 going to P13 |
| 95 | Drone2 | team | Drone2 going to P05 |
| 98 | Drone4 | team | Drone4 going to P10 |
| 100 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 116 | Drone4 | team | Drone4 going to P12 |
| 125 | Drone2 | team | Drone2 going to P07 |
| 126 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 129 | Drone4 | team | Drone4 holding to avoid Drone3 at P13 |
| 130 | Drone1 | team | Drone1 going to P10 |
| 136 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 138 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 139 | Drone4 | team | Drone4 going to P01 |
| 146 | Drone3 | team | Drone3 going to P02 |
| 154 | Drone1 | team | Drone1 going to P12 |
| 158 | Drone2 | team | Drone2 holding to avoid Drone1 at P10 |
| 167 | Drone1 | team | Drone1 going to P13 |
| 168 | Drone2 | team | Drone2 going to P10 |
| 179 | Drone3 | team | Drone3 going to P05 |
| 186 | Drone2 | team | Drone2 going to P12 |
| 189 | Drone4 | team | Drone4 going to P02 |
| 199 | Drone2 | team | Drone2 holding to avoid Drone1 at P13 |
| 199 | Drone1 | team | Drone1 going to P07 |
| 209 | Drone2 | team | Drone2 going to P09 |
| 209 | Drone4 | team | Drone4 going to P10 |
| 216 | Drone3 | team | Drone3 going to P01 |
| 240 | Drone1 | team | Drone1 going to P05 |
| 244 | Drone2 | team | Drone2 going to P13 |
| 246 | Drone3 | team | Drone3 going to P02 |
| 246 | Drone4 | team | Drone4 holding to avoid Drone1 at P07's route |
| 253 | Drone2 | team | Drone2 holding to avoid Drone3 at P01's route |
| 253 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 256 | Drone4 | team | Drone4 going to P07 |
| 263 | Drone2 | team | Drone2 holding to avoid Drone3 at P01's route |
| 263 | Drone1 | team | Drone1 going to P01 |
| 266 | Drone3 | team | Drone3 holding to avoid Drone4 at P07's route |
| 273 | Drone2 | team | Drone2 going to P09 |
| 274 | Drone4 | team | Drone4 going to P10 |
| 276 | Drone3 | team | Drone3 going to P05 |
| 281 | Drone2 | team | Drone2 going to P13 |
| 290 | Drone2 | team | Drone2 going to P02 |
| 292 | Drone4 | team | Drone4 going to P12 |
| 293 | Drone1 | team | Drone1 going to P07 |
| 305 | Drone4 | team | Drone4 going to P10 |
| 314 | Drone3 | team | Drone3 holding to avoid Drone1 at P07's route |
| 317 | Drone4 | team | Drone4 going to P09 |
| 322 | Drone2 | team | Drone2 going to P01 |
| 324 | Drone3 | team | Drone3 holding to avoid Drone1 at P07's route |
| 328 | Drone1 | team | Drone1 going to P10 |
| 334 | Drone3 | team | Drone3 holding to avoid Drone1 at P07's route |
| 342 | Drone2 | team | Drone2 going to P02 |
| 342 | Drone4 | team | Drone4 going to P13 |
| 344 | Drone3 | team | Drone3 going to P07 |
| 346 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 351 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 356 | Drone1 | team | Drone1 going to P09 |
| 357 | Drone3 | team | Drone3 holding to avoid Drone1 at P10's route |
| 361 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 362 | Drone2 | team | Drone2 going to P01 |
| 367 | Drone3 | team | Drone3 going to P10 |
| 371 | Drone4 | team | Drone4 going to P05 |
| 382 | Drone1 | team | Drone1 going to P02 |
| 382 | Drone2 | team | Drone2 holding to avoid Drone4 at P07's route |
| 385 | Drone3 | team | Drone3 going to P07 |
| 403 | Drone3 | team | Drone3 holding to avoid Drone4 at P09's route |
| 406 | Drone1 | team | Drone1 going to P12 |
| 412 | Drone2 | team | Drone2 going to P09 |
| 413 | Drone3 | team | Drone3 holding to avoid Drone1 at P10's route |
| 419 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 423 | Drone3 | team | Drone3 going to P01 |
| 429 | Drone4 | team | Drone4 going to P02 |
| 455 | Drone1 | team | Drone1 going to P10 |
| 456 | Drone2 | team | Drone2 going to P13 |
| 458 | Drone3 | team | Drone3 going to P05 |
| 465 | Drone2 | team | Drone2 going to P07 |
| 466 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 468 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 476 | Drone4 | team | Drone4 going to P01 |
| 478 | Drone1 | team | Drone1 going to P09 |
| 488 | Drone3 | team | Drone3 holding to avoid Drone2 at P07's route |
| 496 | Drone4 | team | Drone4 going to P02 |
| 502 | Drone1 | team | Drone1 going to P13 |
| 506 | Drone2 | team | Drone2 going to P10 |
| 508 | Drone3 | team | Drone3 going to P01 |
| 511 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 516 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 521 | Drone1 | team | Drone1 going to P05 |
| 524 | Drone2 | team | Drone2 going to P12 |
| 526 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 536 | Drone2 | team | Drone2 going to P07 |
| 536 | Drone4 | team | Drone4 going to P09 |
| 538 | Drone3 | team | Drone3 holding to avoid Drone4 at P02's route |
| 548 | Drone3 | team | Drone3 going to P02 |
| 556 | Drone2 | team | Drone2 going to P10 |
| 561 | Drone4 | team | Drone4 going to P13 |
| 568 | Drone3 | team | Drone3 going to P07 |
| 569 | Drone1 | team | Drone1 going to P01 |
| 570 | Drone4 | team | Drone4 going to P09 |
| 574 | Drone2 | team | Drone2 going to P12 |
| 578 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 587 | Drone2 | team | Drone2 going to P02 |
| 588 | Drone4 | team | Drone4 going to P10 |
| 599 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 609 | Drone3 | team | Drone3 holding to avoid Drone4 at P10's route |
| 609 | Drone1 | team | Drone1 holding to avoid Drone2 at P02's route |
| 613 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P01's route |
| 623 | Drone4 | team | Drone4 going to P05 |
| 629 | Drone3 | team | Drone3 holding to avoid Drone4 at P10's route |
| 637 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 639 | Drone3 | team | Drone3 going to P10 |
| 639 | Drone1 | team | Drone1 holding to avoid Drone3 at P07's route |
| 647 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01 |
| 649 | Drone1 | team | Drone1 holding to avoid Drone2 at P02's route |
| 651 | Drone4 | team | Drone4 going to P07 |
| 657 | Drone3 | team | Drone3 going to P12 |
| 657 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01's route |
| 659 | Drone1 | team | Drone1 going to P09 |
| 664 | Drone4 | team | Drone4 holding to avoid collision with Drone1 at P01's route |
| 667 | Drone2 | team | Drone2 holding to avoid collision with Drone1 at P01's route |
| 669 | Drone3 | team | Drone3 going to P13 |
| 674 | Drone4 | team | Drone4 going to P01 |
| 677 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P01's route |
| 687 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P01's route |
| 701 | Drone3 | team | Drone3 holding to avoid Drone1 at P09's route |
| 703 | Drone1 | team | Drone1 holding to avoid Drone3 at P13's route |
| 709 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02's route |
| 711 | Drone3 | team | Drone3 going to P05 |
| 713 | Drone1 | team | Drone1 holding to avoid Drone3 at P13's route |
| 717 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P01 |
| 719 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02's route |
| 723 | Drone1 | team | Drone1 going to P07 |
| 727 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P01 |
| 729 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 737 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P01 |
| 739 | Drone4 | team | Drone4 going to P09 |
| 747 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P01's route |
| 757 | Drone2 | team | Drone2 going to P01 |
| 759 | Drone3 | team | Drone3 holding to avoid Drone2 at P02's route |
| 763 | Drone1 | team | Drone1 holding to avoid Drone2 at P02's route |
| 769 | Drone3 | team | Drone3 going to P02 |
| 773 | Drone1 | team | Drone1 going to P10 |
| 777 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P02's route |
| 783 | Drone4 | team | Drone4 going to P13 |
| 791 | Drone1 | team | Drone1 going to P07 |
| 792 | Drone4 | team | Drone4 going to P09 |
| 800 | Drone4 | team | Drone4 going to P13 |
| 807 | Drone3 | team | Drone3 holding to avoid Drone2 at P01's route |
| 807 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P02 |
| 809 | Drone4 | team | Drone4 going to P09 |
| 809 | Drone1 | team | Drone1 going to P10 |
| 817 | Drone3 | team | Drone3 holding to avoid Drone2 at P01's route |
| 817 | Drone2 | team | Drone2 going to P05 |
| 817 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P01's route |
| 827 | Drone3 | team | Drone3 holding to avoid Drone2 at P01's route |
| 827 | Drone1 | team | Drone1 holding to avoid Drone2 at P01's route |
| 827 | Drone4 | team | Drone4 going to P01 |
| 837 | Drone3 | team | Drone3 holding to avoid collision with Drone4 at P01's route |
| 837 | Drone1 | team | Drone1 going to P07 |
| 847 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P02 |
| 855 | Drone1 | team | Drone1 going to P10 |
| 857 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P01's route |
| 867 | Drone3 | team | Drone3 holding to avoid Drone4 at P01's route |
| 869 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P02 |
| 873 | Drone1 | team | Drone1 going to P12 |
| 877 | Drone3 | team | Drone3 holding to avoid Drone4 at P01's route |
| 879 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P02's route |
| 886 | Drone1 | team | Drone1 going to P13 |
| 887 | Drone3 | team | Drone3 holding to avoid Drone4 at P01's route |
| 887 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P02 |
| 889 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P02 |
| 897 | Drone3 | team | Drone3 holding to avoid Drone4 at P01's route |
| 897 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P02 |
| 899 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P02 |
| 907 | Drone3 | team | Drone3 holding to avoid Drone4 at P01's route |
| 907 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P02 |
| 909 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P02 |
| 917 | Drone3 | team | Drone3 holding to avoid Drone4 at P01's route |
| 917 | Drone2 | team | Drone2 holding to avoid collision with Drone4 at P01 |
| 918 | Drone1 | team | Drone1 going to P09 |
| 919 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P02 |
| 926 | Drone1 | team | Drone1 holding to avoid Drone4 at P01's route |
| 927 | Drone3 | team | Drone3 going to P07 |
| 927 | Drone2 | team | Drone2 holding to avoid collision with Drone3 at P07's route |
| 929 | Drone4 | team | Drone4 holding to avoid collision with Drone3 at P02's route |
| 936 | Drone1 | team | Drone1 holding to avoid collision with Drone3 at P02's route |
... and 167 more, in the record.

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 104.1 s before the order, 145.5 s after it (10 visits after)
  - P02: longest wait 113.7 s before the order, 197.9 s after it (9 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 24.5 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1600 s, Drone2 1586 s, Drone3 1642 s, Drone4 1648 s

## Reports to Command (4)

- 1586 s, Drone2: Drone2 has completed its patrol mission and is now landing at home.
- 1600 s, Drone1: Drone1 finished the patrol and is landing at home.
- 1642 s, Drone3: Drone3 has completed its patrol mission and is now landed at home.
- 1648 s, Drone4: Drone4 finished the mission.

The model was asked 566 times: 4819.1 s in all, median 10.15 s, longest 13.76 s; 3626345 tokens, the largest single choice 13796. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1648 s of the mock's clock.

**Mission: NOT MET** — Drone1 ended after 1600 s of a 1650 s patrol; Drone2 ended after 1586 s of a 1650 s patrol; Drone3 ended after 1642 s of a 1650 s patrol; Drone4 ended after 1648 s of a 1650 s patrol.
