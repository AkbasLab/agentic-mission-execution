# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-19T21:37:09, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone4 at 1.28 s, Drone3 at 2.45 s, Drone1 at 2.58 s, Drone2 at 3.56 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 20 | 4 | 6 | 4 | 6 | 193 |
| P02 | 18 | 5 | 4 | 2 | 7 | 281 |
| P04 | 7 | 3 | 2 | 0 | 2 | 158 |
| P05 | 14 | 2 | 5 | 3 | 4 | 243 |
| P07 | 24 | 6 | 4 | 8 | 6 | 200 |
| P09 | 20 | 3 | 5 | 4 | 8 | 217 |
| P10 | 20 | 4 | 4 | 7 | 5 | 329 |
| P12 | 12 | 2 | 2 | 4 | 4 | 578 |
| P13 | 16 | 2 | 4 | 3 | 7 | 234 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 4076 | 35.1 | 2 | 102 | 0 | 0 | 102 | 32 at 5 m/s |
| Drone2 | 4484 | 34.0 | 1 | 65 | 0 | 0 | 65 | 37 at 5 m/s |
| Drone3 | 4530 | 35.6 | 1 | 71 | 0 | 0 | 70 | 36 at 5 m/s |
| Drone4 | 5550 | 31.6 | 1 | 87 | 0 | 0 | 86 | 47 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone1 and Drone2, at 6 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1426. Drones in the air are routed 10 m apart.

## What was said (323 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone4 | team | Drone4 heading to P01 |
| 8 | Drone3 | team | Drone3 waiting for Drone4 to clear the route to P02 |
| 9 | Drone1 | team | Drone1 waiting for Drone2 to clear the route to P05 |
| 10 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P05 |
| 18 | Drone3 | team | Drone3 heading to P05 |
| 19 | Drone1 | team | Drone1 waiting for space to head to P07 |
| 20 | Drone2 | team | Drone2 waiting for space to head to P07 |
| 29 | Drone1 | team | Drone1 waiting for space to head to P07 |
| 30 | Drone2 | team | Drone2 heading to P07 |
| 39 | Drone1 | team | Drone1 heading to P02 |
| 48 | Drone3 | team | Drone3 waiting for Drone2 to clear the route to P07 |
| 68 | Drone2 | team | Drone2 waiting for space to head to P10 |
| 68 | Drone3 | team | Drone3 heading to P09 |
| 73 | Drone4 | team | Drone4 heading to P12 |
| 85 | Drone4 | team | Drone4 heading to P13 |
| 88 | Drone2 | team | Drone2 heading to P10 |
| 98 | Drone1 | team | Drone1 heading to P01 |
| 106 | Drone2 | team | Drone2 heading to P12 |
| 114 | Drone3 | team | Drone3 waiting for Drone4 to clear the route to P13 |
| 117 | Drone4 | team | Drone4 heading to P02 |
| 118 | Drone2 | team | Drone2 waiting for space to head to P13 |
| 118 | Drone1 | team | Drone1 heading to P05 |
| 124 | Drone3 | team | Drone3 heading to P10 instead of P13, due to Drone4's position |
| 128 | Drone2 | team | Drone2 heading to P13 |
| 148 | Drone1 | team | Drone1 heading to P07 |
| 149 | Drone3 | team | Drone3 waiting for space to head to P07 |
| 150 | Drone4 | team | Drone4 heading to P09 |
| 160 | Drone2 | team | Drone2 heading to P01 |
| 161 | Drone1 | team | Drone1 waiting for space to head to P10 |
| 169 | Drone3 | team | Drone3 heading to P12 |
| 171 | Drone1 | team | Drone1 waiting for space to head to P10 |
| 175 | Drone4 | team | Drone4 heading to P13 |
| 181 | Drone1 | team | Drone1 heading to P10 |
| 181 | Drone3 | team | Drone3 waiting for Drone4 to clear the route to P13 |
| 183 | Drone4 | team | Drone4 heading to P09 |
| 192 | Drone4 | team | Drone4 heading to P02 |
| 199 | Drone1 | team | Drone1 waiting for space to head to P12 |
| 201 | Drone3 | team | Drone3 heading to P07 |
| 209 | Drone1 | team | Drone1 waiting for space to head to P12 |
| 211 | Drone2 | team | Drone2 heading to P05 |
| 217 | Drone4 | team | Drone4 holding at P02 to avoid Drone2 |
| 219 | Drone1 | team | Drone1 heading to P12 |
| 221 | Drone3 | team | Drone3 waiting for space to head to P10 |
| 227 | Drone4 | team | Drone4 heading to P01 |
| 232 | Drone1 | team | Drone1 heading to P13 |
| 241 | Drone2 | team | Drone2 heading to P09 |
| 241 | Drone3 | team | Drone3 heading to P10 |
| 247 | Drone4 | team | Drone4 heading to P02 |
| 259 | Drone3 | team | Drone3 heading to P12 |
| 264 | Drone1 | team | Drone1 waiting for space to head to P09 |
| 267 | Drone4 | team | Drone4 heading to P01 |
| 272 | Drone3 | team | Drone3 waiting for space to head to P13 |
| 274 | Drone1 | team | Drone1 waiting for space to head to P09 |
| 287 | Drone2 | team | Drone2 heading to P02 |
| 287 | Drone4 | team | Drone4 heading to P05 |
| 289 | Drone1 | team | Drone1 waiting for space to head to P09 |
| 292 | Drone3 | team | Drone3 waiting for space to head to P01 |
| 299 | Drone1 | team | Drone1 heading to P09 |
| 307 | Drone1 | team | Drone1 heading to P07 |
| 312 | Drone2 | team | Drone2 heading to P01 |
| 312 | Drone3 | team | Drone3 heading to P13 |
| 317 | Drone4 | team | Drone4 holding at P05 to avoid Drone1 |
| 332 | Drone2 | team | Drone2 heading to P02 |
| 344 | Drone3 | team | Drone3 heading to P09 |
| 347 | Drone4 | team | Drone4 holding at P05 to avoid Drone1 |
| 347 | Drone1 | team | Drone1 heading to P10 |
| 352 | Drone2 | team | Drone2 waiting to avoid Drone1 |
| 352 | Drone3 | team | Drone3 heading to P01 |
| 357 | Drone4 | team | Drone4 holding at P05 to avoid Drone1 |
| 362 | Drone2 | team | Drone2 heading to P07 |
| 365 | Drone1 | team | Drone1 waiting for space to head to P02 |
| 367 | Drone4 | team | Drone4 holding at P05 to avoid Drone2 |
| 375 | Drone1 | team | Drone1 heading to P12 |
| 377 | Drone4 | team | Drone4 heading to P02 |
| 388 | Drone1 | team | Drone1 heading to P13 |
| 394 | Drone3 | team | Drone3 heading to P05 |
| 402 | Drone2 | team | Drone2 heading to P10 |
| 414 | Drone4 | team | Drone4 heading to P01 |
| 420 | Drone1 | team | Drone1 heading to P09 |
| 420 | Drone2 | team | Drone2 heading to P12 |
| 424 | Drone3 | team | Drone3 heading to P07 |
| 428 | Drone1 | team | Drone1 heading to P02 |
| 433 | Drone2 | team | Drone2 heading to P13 |
| 434 | Drone4 | team | Drone4 holding at P01 to avoid Drone3 |
| 437 | Drone3 | team | Drone3 heading to P10 |
| 444 | Drone4 | team | Drone4 holding at P01 to avoid Drone3 |
| 453 | Drone1 | team | Drone1 heading to P05 |
| 454 | Drone4 | team | Drone4 heading to P07 |
| 455 | Drone3 | team | Drone3 waiting for space to head to P07 |
| 465 | Drone2 | team | Drone2 heading to P09 |
| 473 | Drone2 | team | Drone2 heading to P01 |
| 475 | Drone3 | team | Drone3 heading to P12 |
| 488 | Drone3 | team | Drone3 heading to P02 |
| 490 | Drone4 | team | Drone4 heading to P10 |
| 491 | Drone1 | team | Drone1 waiting for space to head to P07 |
| 501 | Drone1 | team | Drone1 heading to P07 |
| 508 | Drone4 | team | Drone4 heading to P12 |
| 514 | Drone1 | team | Drone1 waiting for space to head to P09 |
| 515 | Drone2 | team | Drone2 heading to P05 |
| 520 | Drone4 | team | Drone4 heading to P13 |
| 524 | Drone1 | team | Drone1 heading to P09 |
| 538 | Drone3 | team | Drone3 heading to P07 |
| 545 | Drone2 | team | Drone2 heading to P01 |
| 552 | Drone4 | team | Drone4 holding at P13 to avoid Drone1 |
| 565 | Drone1 | team | Drone1 heading to P10 |
| 567 | Drone4 | team | Drone4 holding at P13 to avoid Drone1 |
| 575 | Drone2 | team | Drone2 heading to P02 |
| 577 | Drone4 | team | Drone4 heading to P09 |
| 579 | Drone3 | team | Drone3 waiting for space to head to P10 |
| 586 | Drone4 | team | Drone4 holding at P09 to avoid Drone2 |
| 590 | Drone1 | team | Drone1 heading to P01 |
| 595 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 |
| 596 | Drone4 | team | Drone4 heading to P05 |
| 599 | Drone3 | team | Drone3 waiting for space to head to P10 |
| 619 | Drone3 | team | Drone3 heading to P10 |
| 625 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 |
| 630 | Drone1 | team | Drone1 waiting for space to head to P02 |
| 637 | Drone3 | team | Drone3 heading to P07 |
| 640 | Drone1 | team | Drone1 waiting for space to head to P02 |
| 642 | Drone4 | team | Drone4 holding at P05 to avoid Drone1 |
| 650 | Drone1 | team | Drone1 waiting for space to head to P02 |
| 652 | Drone4 | team | Drone4 holding at P05 to avoid Drone1 |
| 655 | Drone3 | team | Drone3 heading to P10 |
| 655 | Drone2 | team | Drone2 holding at P02 to avoid Drone1 |
| 660 | Drone1 | team | Drone1 waiting for space to head to P02 |
| 662 | Drone4 | team | Drone4 holding at P05 to avoid Drone1 |
| 670 | Drone1 | team | Drone1 waiting for space to head to P02 |
| 672 | Drone4 | team | Drone4 holding at P05 to avoid Drone1 |
| 673 | Drone3 | team | Drone3 heading to P07 |
| 680 | Drone1 | team | Drone1 waiting for space to head to P02 |
| 682 | Drone4 | team | Drone4 holding at P05 to avoid Drone1 |
| 685 | Drone2 | team | Drone2 heading to P09 |
| 690 | Drone1 | team | Drone1 waiting for space to head to P02 |
| 691 | Drone3 | team | Drone3 waiting for space to head to P02 |
| 692 | Drone4 | team | Drone4 holding at P05 to avoid Drone2 |
| 700 | Drone1 | team | Drone1 heading to P02 |
| 702 | Drone4 | team | Drone4 holding at P05 to avoid Drone1 |
| 710 | Drone2 | team | Drone2 holding at P09 to avoid Drone1 |
| 711 | Drone3 | team | Drone3 heading to P01 |
| 712 | Drone4 | team | Drone4 holding at P05 to avoid Drone3 |
| 720 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 722 | Drone4 | team | Drone4 heading to P07 |
| 735 | Drone4 | team | Drone4 heading to P10 |
| 740 | Drone2 | team | Drone2 heading to P13 |
| 746 | Drone3 | team | Drone3 waiting for space to head to P02 |
| 749 | Drone2 | team | Drone2 heading to P09 |
| 750 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 753 | Drone4 | team | Drone4 heading to P07 |
| 757 | Drone2 | team | Drone2 holding at P09 to avoid Drone3 |
| 760 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 766 | Drone3 | team | Drone3 waiting for space to head to P02 |
| 770 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 771 | Drone4 | team | Drone4 holding at P07 to avoid collision |
| 780 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 781 | Drone4 | team | Drone4 heading to P05 |
| 786 | Drone3 | team | Drone3 waiting for space to head to P02 |
| 787 | Drone2 | team | Drone2 holding at P09 to avoid collision |
| 790 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 794 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 800 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 804 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 806 | Drone3 | team | Drone3 waiting for space to head to P02 |
| 810 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 814 | Drone4 | team | Drone4 heading to P07 |
| 817 | Drone2 | team | Drone2 heading to P10 |
| 820 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 826 | Drone3 | team | Drone3 waiting for space to head to P02 |
| 827 | Drone4 | team | Drone4 heading to P12 |
| 830 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 840 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 842 | Drone2 | team | Drone2 heading to P07 |
| 846 | Drone3 | team | Drone3 waiting for space to head to P05 |
| 847 | Drone4 | team | Drone4 heading to P13 |
| 850 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 860 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 860 | Drone2 | team | Drone2 heading to P05 |
| 866 | Drone3 | team | Drone3 waiting for space to head to P07 |
| 870 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 873 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone3 |
| 879 | Drone4 | team | Drone4 heading to P09 |
| 880 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 886 | Drone3 | team | Drone3 heading to P07 |
| 887 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone3 |
| 890 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 897 | Drone4 | team | Drone4 heading to P01 |
| 900 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 903 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone4 |
| 910 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 922 | Drone3 | team | Drone3 heading to P10 |
| 933 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone4 |
| 939 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone1 |
| 940 | Drone1 | team | Drone1 waiting for space to head to P01 |
| 940 | Drone3 | team | Drone3 heading to P12 |
| 949 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone1 |
| 950 | Drone1 | team | Drone1 heading to P07 |
| 952 | Drone3 | team | Drone3 heading to P09 |
| 959 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone1 |
| 963 | Drone2 | team | Drone2 heading to P02 |
| 969 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone2 |
| 988 | Drone3 | team | Drone3 heading to P13 |
... and 123 more, in the record.

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 92.2 s before the order, 192.6 s after it (10 visits after)
  - P02: longest wait 97.7 s before the order, 281.1 s after it (8 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 42.6 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1651 s, Drone2 1904 s, Drone3 1664 s, Drone4 1660 s

## Reports to Command (4)

- 1654 s, Drone1: Drone1 reporting the completion of its patrol
- 1661 s, Drone4: Drone4 reporting the completion of its patrol
- 1666 s, Drone3: Drone3 reporting the completion of its patrol
- 1908 s, Drone2: Drone2 has completed its patrol mission and is now landing at home to report.

The model was asked 490 times: 4307.8 s in all, median 10.37 s, longest 12.93 s; 3131232 tokens, the largest single choice 13927. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1908 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
