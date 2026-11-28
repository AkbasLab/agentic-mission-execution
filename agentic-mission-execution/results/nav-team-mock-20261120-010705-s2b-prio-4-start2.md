# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-20T01:07:01, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 33 | 10 | 10 | 7 | 6 | 92 |
| P02 | 28 | 11 | 5 | 6 | 6 | 92 |
| P04 | 14 | 6 | 4 | 2 | 2 | 76 |
| P05 | 26 | 6 | 8 | 5 | 7 | 100 |
| P07 | 31 | 5 | 7 | 6 | 13 | 102 |
| P09 | 25 | 5 | 7 | 8 | 5 | 188 |
| P10 | 28 | 5 | 7 | 6 | 10 | 242 |
| P12 | 17 | 5 | 4 | 4 | 4 | 233 |
| P13 | 18 | 3 | 4 | 7 | 4 | 209 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 6874 | 21.3 | 1 | 88 | 0 | 0 | 87 | 55 at 5 m/s, 1 at 8 m/s |
| Drone2 | 6548 | 22.8 | 1 | 92 | 0 | 0 | 92 | 56 at 5 m/s |
| Drone3 | 5844 | 25.1 | 1 | 80 | 0 | 0 | 80 | 50 at 5 m/s |
| Drone4 | 6724 | 23.1 | 1 | 79 | 0 | 0 | 79 | 57 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone3 and Drone4, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1530. Drones in the air are routed 10 m apart.

## What was said (338 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone3 | team | Drone3 going to P01 |
| 8 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 10 | Drone4 | team | Drone4 going to P02 |
| 11 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 18 | Drone2 | team | Drone2 going to P05 |
| 21 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 31 | Drone1 | team | Drone1 going to P07 |
| 47 | Drone3 | team | Drone3 going to P09 |
| 48 | Drone2 | team | Drone2 going to P10 |
| 69 | Drone4 | team | Drone4 going to P01 |
| 69 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 75 | Drone2 | team | Drone2 going to P12 |
| 88 | Drone2 | team | Drone2 going to P13 |
| 89 | Drone4 | team | Drone4 going to P02 |
| 89 | Drone1 | team | Drone1 going to P10 |
| 91 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 107 | Drone1 | team | Drone1 going to P12 |
| 109 | Drone4 | team | Drone4 going to P05 |
| 120 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 120 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 121 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 130 | Drone1 | team | Drone1 going to P01 |
| 130 | Drone2 | team | Drone2 going to P07 |
| 131 | Drone3 | team | Drone3 holding to avoid Drone2 |
| 141 | Drone3 | team | Drone3 going to P13 |
| 146 | Drone4 | team | Drone4 holding to avoid Drone2 |
| 149 | Drone3 | team | Drone3 going to P09 |
| 158 | Drone3 | team | Drone3 going to P10 |
| 171 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 176 | Drone4 | team | Drone4 going to P09 |
| 180 | Drone1 | team | Drone1 going to P02 |
| 183 | Drone3 | team | Drone3 going to P12 |
| 191 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 195 | Drone3 | team | Drone3 going to P13 |
| 200 | Drone1 | team | Drone1 going to P05 |
| 201 | Drone2 | team | Drone2 going to P10 |
| 219 | Drone2 | team | Drone2 going to P07 |
| 222 | Drone4 | team | Drone4 holding to avoid Drone3 |
| 227 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 232 | Drone4 | team | Drone4 going to P10 |
| 237 | Drone2 | team | Drone2 going to P01 |
| 237 | Drone3 | team | Drone3 going to P02 |
| 238 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 248 | Drone1 | team | Drone1 going to P07 |
| 257 | Drone4 | team | Drone4 going to P12 |
| 261 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 270 | Drone4 | team | Drone4 going to P13 |
| 270 | Drone3 | team | Drone3 going to P05 |
| 271 | Drone1 | team | Drone1 going to P09 |
| 272 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 282 | Drone2 | team | Drone2 going to P02 |
| 302 | Drone4 | team | Drone4 going to P07 |
| 302 | Drone2 | team | Drone2 going to P01 |
| 307 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 312 | Drone1 | team | Drone1 going to P10 |
| 317 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 322 | Drone2 | team | Drone2 going to P09 |
| 337 | Drone1 | team | Drone1 going to P12 |
| 343 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 347 | Drone3 | team | Drone3 going to P01 |
| 349 | Drone1 | team | Drone1 going to P13 |
| 353 | Drone4 | team | Drone4 going to P02 |
| 366 | Drone2 | team | Drone2 going to P10 instead of P13 due to Drone1 |
| 377 | Drone3 | team | Drone3 going to P05 |
| 381 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 391 | Drone1 | team | Drone1 going to P01 |
| 391 | Drone2 | team | Drone2 going to P07 |
| 395 | Drone4 | team | Drone4 going to P09 |
| 407 | Drone3 | team | Drone3 going to P02 |
| 409 | Drone2 | team | Drone2 going to P12 |
| 420 | Drone4 | team | Drone4 going to P13 |
| 428 | Drone4 | team | Drone4 going to P05 |
| 429 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 439 | Drone2 | team | Drone2 going to P10 |
| 442 | Drone1 | team | Drone1 going to P07 |
| 445 | Drone3 | team | Drone3 holding to avoid Drone1 |
| 452 | Drone2 | team | Drone2 going to P09 |
| 455 | Drone3 | team | Drone3 going to P01 |
| 475 | Drone3 | team | Drone3 going to P02 |
| 476 | Drone4 | team | Drone4 holding to avoid collision |
| 477 | Drone2 | team | Drone2 going to P13 |
| 477 | Drone1 | team | Drone1 going to P10 |
| 485 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 486 | Drone4 | team | Drone4 going to P01 |
| 495 | Drone3 | team | Drone3 going to P07 |
| 495 | Drone1 | team | Drone1 going to P12 |
| 495 | Drone2 | team | Drone2 holding to avoid Drone3 |
| 505 | Drone2 | team | Drone2 going to P02 |
| 508 | Drone1 | team | Drone1 going to P10 |
| 516 | Drone4 | team | Drone4 going to P05 |
| 520 | Drone1 | team | Drone1 going to P09 |
| 535 | Drone3 | team | Drone3 going to P10 |
| 538 | Drone2 | team | Drone2 going to P01 |
| 545 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 546 | Drone4 | team | Drone4 going to P07 |
| 553 | Drone3 | team | Drone3 going to P12 |
| 555 | Drone1 | team | Drone1 going to P02 |
| 558 | Drone2 | team | Drone2 going to P05 |
| 559 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 566 | Drone3 | team | Drone3 going to P13 |
| 569 | Drone4 | team | Drone4 going to P10 |
| 580 | Drone1 | team | Drone1 going to P07 |
| 587 | Drone4 | team | Drone4 going to P12 |
| 588 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 598 | Drone2 | team | Drone2 going to P01 |
| 598 | Drone3 | team | Drone3 going to P09 |
| 600 | Drone4 | team | Drone4 going to P02 |
| 606 | Drone3 | team | Drone3 going to P10 |
| 621 | Drone1 | team | Drone1 going to P05 |
| 628 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 631 | Drone3 | team | Drone3 going to P07 |
| 634 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 638 | Drone2 | team | Drone2 going to P09 |
| 644 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 649 | Drone3 | team | Drone3 going to P10 |
| 650 | Drone4 | team | Drone4 going to P01 |
| 654 | Drone1 | team | Drone1 holding to avoid Drone4 |
| 664 | Drone1 | team | Drone1 going to P02 |
| 667 | Drone3 | team | Drone3 going to P07 |
| 670 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 680 | Drone4 | team | Drone4 going to P05 |
| 682 | Drone2 | team | Drone2 holding to avoid Drone4 |
| 685 | Drone3 | team | Drone3 holding to avoid Drone4 |
| 692 | Drone2 | team | Drone2 going to P01 |
| 695 | Drone3 | team | Drone3 going to P10 |
| 701 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 710 | Drone4 | team | Drone4 going to P07 |
| 711 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 713 | Drone3 | team | Drone3 holding to avoid collision with Drone4 |
| 721 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 723 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 733 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 733 | Drone3 | team | Drone3 going to P05 |
| 734 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 741 | Drone1 | team | Drone1 going to P09 |
| 743 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 744 | Drone2 | team | Drone2 holding to avoid Drone1 |
| 753 | Drone4 | team | Drone4 going to P10 |
| 754 | Drone2 | team | Drone2 going to P02 |
| 761 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 766 | Drone1 | team | Drone1 going to P13 |
| 771 | Drone4 | team | Drone4 going to P07 |
| 774 | Drone2 | team | Drone2 going to P01 |
| 775 | Drone1 | team | Drone1 going to P09 |
| 781 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 783 | Drone1 | team | Drone1 going to P13 |
| 789 | Drone4 | team | Drone4 going to P10 |
| 792 | Drone1 | team | Drone1 going to P02 |
| 794 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 801 | Drone3 | team | Drone3 going to P12 |
| 804 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 807 | Drone4 | team | Drone4 going to P07 |
| 814 | Drone2 | team | Drone2 going to P05 |
| 824 | Drone1 | team | Drone1 going to P01 |
| 825 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 833 | Drone3 | team | Drone3 going to P13 |
| 835 | Drone4 | team | Drone4 going to P10 |
| 844 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 844 | Drone1 | team | Drone1 going to P02 |
| 853 | Drone4 | team | Drone4 going to P07 |
| 854 | Drone2 | team | Drone2 going to P09 |
| 864 | Drone1 | team | Drone1 going to P01 |
| 865 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 871 | Drone4 | team | Drone4 going to P10 |
| 884 | Drone1 | team | Drone1 going to P02 |
| 885 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 889 | Drone4 | team | Drone4 going to P07 |
| 900 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 904 | Drone1 | team | Drone1 going to P01 |
| 905 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 907 | Drone4 | team | Drone4 going to P05 |
| 910 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 920 | Drone2 | team | Drone2 going to P02 |
| 920 | Drone4 | team | Drone4 going to P07 |
| 924 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 925 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 933 | Drone4 | team | Drone4 going to P10 |
| 934 | Drone1 | team | Drone1 going to P05 |
| 945 | Drone2 | team | Drone2 going to P01 |
| 945 | Drone3 | team | Drone3 going to P09 |
| 951 | Drone4 | team | Drone4 going to P07 |
| 953 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 964 | Drone1 | team | Drone1 going to P02 |
| 965 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 969 | Drone4 | team | Drone4 going to P10 |
| 973 | Drone3 | team | Drone3 going to P13 |
| 975 | Drone2 | team | Drone2 going to P05 |
| 982 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 987 | Drone4 | team | Drone4 going to P07 |
| 1002 | Drone1 | team | Drone1 going to P01 |
| 1002 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 1005 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1005 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 1015 | Drone2 | team | Drone2 going to P04 |
| 1015 | Drone4 | team | Drone4 going to P02 |
| 1022 | Drone3 | team | Drone3 holding to avoid collision with Drone1 |
| 1028 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 1038 | Drone2 | team | Drone2 going to P01 |
| 1042 | Drone3 | team | Drone3 holding to avoid collision with Drone2 |
| 1053 | Drone1 | team | Drone1 going to P04 |
... and 138 more, in the record.

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 92.4 s before the order, 72.9 s after it (23 visits after)
  - P02: longest wait 92.1 s before the order, 78.9 s after it (18 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 27.3 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: keep patrolling until then, then come home, land and report.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1708 s, Drone2 1702 s, Drone3 1718 s, Drone4 1669 s

## Reports to Command (4)

- 1673 s, Drone4: Drone4 reporting: the patrol mission has been completed.
- 1703 s, Drone2: Drone2 has completed its patrol mission and is now landed at home.
- 1712 s, Drone1: Drone1 reporting mission complete
- 1719 s, Drone3: Drone3 has completed its patrol mission and is now landed and reporting.

The model was asked 457 times: 4307.9 s in all, median 10.72 s, longest 12.61 s; 2997924 tokens, the largest single choice 14210. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1719 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 4.0 m in the air, all landed on their pads.
