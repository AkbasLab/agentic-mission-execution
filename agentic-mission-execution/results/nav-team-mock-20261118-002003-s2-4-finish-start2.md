# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-18T00:20:00, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 28 | 6 | 8 | 8 | 6 | 121 |
| P02 | 28 | 6 | 6 | 7 | 9 | 129 |
| P05 | 24 | 6 | 6 | 7 | 5 | 111 |
| P07 | 33 | 8 | 10 | 9 | 6 | 93 |
| P09 | 30 | 9 | 8 | 6 | 7 | 125 |
| P10 | 31 | 8 | 10 | 7 | 6 | 174 |
| P12 | 23 | 6 | 7 | 5 | 5 | 152 |
| P13 | 19 | 5 | 5 | 3 | 6 | 147 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 6218 | 22.8 | 1 | 83 | 1 | 0 | 83 | 52 at 5 m/s |
| Drone2 | 7278 | 20.2 | 1 | 79 | 1 | 0 | 78 | 60 at 5 m/s |
| Drone3 | 7038 | 20.6 | 1 | 79 | 1 | 0 | 78 | 54 at 5 m/s |
| Drone4 | 6377 | 20.6 | 1 | 77 | 1 | 0 | 77 | 52 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone3 and Drone4, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1359. Drones in the air are routed 10 m apart.

## What was said (316 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone3 | team | Drone3 heading to P01 |
| 8 | Drone2 | team | Drone2 waiting for Drone3 to clear the route to P05 |
| 10 | Drone4 | team | Drone4 heading to P02 |
| 11 | Drone1 | team | Drone1 waiting for Drone2 to move |
| 18 | Drone2 | team | Drone2 heading to P05 |
| 21 | Drone1 | team | Drone1 waiting for Drone2 to move |
| 31 | Drone1 | team | Drone1 heading to P07 |
| 47 | Drone3 | team | Drone3 heading to P09 |
| 48 | Drone2 | team | Drone2 heading to P10 |
| 69 | Drone4 | team | Drone4 heading to P01 |
| 69 | Drone1 | team | Drone1 waiting for Drone2 to clear the route to P10 |
| 75 | Drone2 | team | Drone2 heading to P12 |
| 88 | Drone2 | team | Drone2 heading to P13 |
| 89 | Drone4 | team | Drone4 heading to P02 |
| 89 | Drone1 | team | Drone1 heading to P10 |
| 91 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone2 |
| 107 | Drone1 | team | Drone1 heading to P12 |
| 109 | Drone4 | team | Drone4 heading to P05 |
| 120 | Drone1 | team | Drone1 waiting for Drone2 to move |
| 120 | Drone2 | team | Drone2 waiting for safe route to P01 |
| 121 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone2 |
| 130 | Drone1 | team | Drone1 heading to P01 |
| 130 | Drone2 | team | Drone2 heading to P02 |
| 131 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone2 |
| 141 | Drone3 | team | Drone3 heading to P13 |
| 146 | Drone4 | team | Drone4 heading to P07 |
| 149 | Drone3 | team | Drone3 heading to P10 |
| 159 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 162 | Drone2 | team | Drone2 heading to P09 |
| 173 | Drone3 | team | Drone3 heading to P12 |
| 179 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 180 | Drone1 | team | Drone1 heading to P02 |
| 186 | Drone3 | team | Drone3 heading to P05 |
| 187 | Drone2 | team | Drone2 waiting for safe route to P01 |
| 197 | Drone2 | team | Drone2 waiting for safe route to P01 |
| 199 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 200 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 207 | Drone2 | team | Drone2 heading to P01 |
| 218 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone4 |
| 219 | Drone4 | team | Drone4 heading to P10 |
| 220 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 228 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone4 |
| 237 | Drone4 | team | Drone4 heading to P09 |
| 238 | Drone3 | team | Drone3 heading to P07 |
| 240 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 249 | Drone2 | team | Drone2 heading to P05 |
| 251 | Drone3 | team | Drone3 heading to P10 |
| 260 | Drone1 | team | Drone1 heading to P13 |
| 262 | Drone4 | team | Drone4 heading to P12 |
| 269 | Drone3 | team | Drone3 heading to P07 |
| 279 | Drone2 | team | Drone2 heading to P01 |
| 287 | Drone3 | team | Drone3 heading to P02 |
| 293 | Drone1 | team | Drone1 heading to P09 |
| 298 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone1 |
| 301 | Drone1 | team | Drone1 heading to P10 |
| 309 | Drone2 | team | Drone2 heading to P07 |
| 318 | Drone4 | team | Drone4 heading to P13 |
| 326 | Drone1 | team | Drone1 holding to avoid collision with Drone2 |
| 329 | Drone3 | team | Drone3 heading to P01 |
| 345 | Drone2 | team | Drone2 waiting for safe route to P10 |
| 346 | Drone1 | team | Drone1 heading to P12 |
| 349 | Drone3 | team | Drone3 heading to P02 |
| 350 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone3 |
| 355 | Drone2 | team | Drone2 waiting for safe route to P10 |
| 359 | Drone1 | team | Drone1 heading to P05 |
| 365 | Drone2 | team | Drone2 heading to P10 |
| 369 | Drone3 | team | Drone3 holding at P02 to avoid collision with Drone2 |
| 370 | Drone4 | team | Drone4 heading to P01 |
| 379 | Drone3 | team | Drone3 heading to P07 |
| 383 | Drone2 | team | Drone2 waiting for safe route to P02 |
| 391 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 393 | Drone2 | team | Drone2 heading to P09 |
| 418 | Drone2 | team | Drone2 heading to P13 |
| 419 | Drone3 | team | Drone3 heading to P02 |
| 421 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone3 |
| 421 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone3 |
| 426 | Drone2 | team | Drone2 waiting for safe route to P07 |
| 436 | Drone2 | team | Drone2 heading to P12 |
| 441 | Drone1 | team | Drone1 heading to P07 |
| 441 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone3 |
| 454 | Drone1 | team | Drone1 heading to P10 |
| 461 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone3 |
| 461 | Drone3 | team | Drone3 heading to P05 |
| 468 | Drone2 | team | Drone2 heading to P07 |
| 472 | Drone1 | team | Drone1 heading to P09 |
| 481 | Drone4 | team | Drone4 heading to P02 |
| 488 | Drone2 | team | Drone2 heading to P10 |
| 497 | Drone1 | team | Drone1 heading to P13 |
| 499 | Drone3 | team | Drone3 heading to P07 |
| 501 | Drone4 | team | Drone4 heading to P01 |
| 505 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone4 |
| 506 | Drone2 | team | Drone2 waiting for safe route to P02 |
| 512 | Drone3 | team | Drone3 heading to P09 |
| 516 | Drone2 | team | Drone2 waiting for safe route to P07 |
| 521 | Drone4 | team | Drone4 heading to P02 |
| 525 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 526 | Drone2 | team | Drone2 heading to P07 |
| 541 | Drone4 | team | Drone4 heading to P05 |
| 544 | Drone2 | team | Drone2 heading to P10 |
| 545 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone3 |
| 553 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone2 |
| 562 | Drone2 | team | Drone2 heading to P01 |
| 565 | Drone1 | team | Drone1 heading to P02 |
| 578 | Drone4 | team | Drone4 heading to P07 |
| 583 | Drone3 | team | Drone3 heading to P10 |
| 591 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 598 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone3 |
| 602 | Drone2 | team | Drone2 heading to P05 |
| 608 | Drone3 | team | Drone3 heading to P12 |
| 611 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 618 | Drone1 | team | Drone1 heading to P01 |
| 620 | Drone3 | team | Drone3 heading to P13 |
| 631 | Drone4 | team | Drone4 heading to P10 |
| 632 | Drone2 | team | Drone2 heading to P02 |
| 638 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 649 | Drone4 | team | Drone4 heading to P07 |
| 652 | Drone3 | team | Drone3 heading to P09 |
| 658 | Drone1 | team | Drone1 heading to P05 |
| 661 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone1 |
| 667 | Drone4 | team | Drone4 heading to P12 |
| 670 | Drone2 | team | Drone2 heading to P01 |
| 671 | Drone3 | team | Drone3 heading to P10 |
| 687 | Drone4 | team | Drone4 heading to P13 |
| 688 | Drone1 | team | Drone1 heading to P07 |
| 690 | Drone2 | team | Drone2 heading to P02 |
| 696 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone4 |
| 701 | Drone1 | team | Drone1 heading to P09 |
| 706 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone1 |
| 710 | Drone2 | team | Drone2 heading to P01 |
| 716 | Drone3 | team | Drone3 heading to P07 |
| 719 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone2 |
| 730 | Drone2 | team | Drone2 heading to P02 |
| 734 | Drone3 | team | Drone3 heading to P05 |
| 739 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone1 |
| 742 | Drone1 | team | Drone1 heading to P10 |
| 747 | Drone3 | team | Drone3 heading to P01 |
| 750 | Drone2 | team | Drone2 heading to P07 |
| 759 | Drone4 | team | Drone4 heading to P09 |
| 767 | Drone1 | team | Drone1 heading to P12 |
| 768 | Drone4 | team | Drone4 heading to P02 |
| 777 | Drone3 | team | Drone3 heading to P05 |
| 779 | Drone1 | team | Drone1 heading to P10 |
| 790 | Drone2 | team | Drone2 heading to P09 |
| 792 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone2 |
| 793 | Drone4 | team | Drone4 heading to P01 |
| 802 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone2 |
| 807 | Drone3 | team | Drone3 heading to P07 |
| 812 | Drone1 | team | Drone1 heading to P12 |
| 813 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone3 |
| 820 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone1 |
| 824 | Drone1 | team | Drone1 heading to P13 |
| 830 | Drone3 | team | Drone3 heading to P10 |
| 831 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 833 | Drone4 | team | Drone4 heading to P02 |
| 848 | Drone3 | team | Drone3 heading to P12 |
| 853 | Drone4 | team | Drone4 heading to P05 |
| 856 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 860 | Drone3 | team | Drone3 heading to P01 |
| 861 | Drone2 | team | Drone2 heading to P10 |
| 866 | Drone1 | team | Drone1 heading to P02 |
| 886 | Drone2 | team | Drone2 heading to P07 |
| 890 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone2 |
| 899 | Drone1 | team | Drone1 heading to P09 |
| 904 | Drone2 | team | Drone2 heading to P12 |
| 910 | Drone4 | team | Drone4 heading to P02 |
| 911 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone4 |
| 921 | Drone3 | team | Drone3 heading to P05 |
| 924 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone3 |
| 924 | Drone2 | team | Drone2 heading to P13 |
| 934 | Drone1 | team | Drone1 heading to P01 |
| 948 | Drone4 | team | Drone4 heading to P07 |
| 951 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone4 |
| 956 | Drone2 | team | Drone2 heading to P09 |
| 961 | Drone3 | team | Drone3 heading to P02 |
| 965 | Drone2 | team | Drone2 heading to P10 |
| 976 | Drone1 | team | Drone1 heading to P05 |
| 988 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 990 | Drone2 | team | Drone2 heading to P01 |
| 998 | Drone3 | team | Drone3 heading to P09 |
| 1006 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone3 |
| 1008 | Drone4 | team | Drone4 heading to P10 |
| 1016 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone4 |
| 1023 | Drone3 | team | Drone3 heading to P13 |
| 1026 | Drone1 | team | Drone1 heading to P07 |
| 1026 | Drone4 | team | Drone4 heading to P12 |
| 1030 | Drone2 | team | Drone2 heading to P02 |
| 1032 | Drone3 | team | Drone3 holding at P13 to avoid collision with Drone2 |
| 1039 | Drone1 | team | Drone1 heading to P10 |
| 1039 | Drone4 | team | Drone4 heading to P09 |
| 1042 | Drone3 | team | Drone3 holding at P13 to avoid collision with Drone4 |
| 1050 | Drone2 | team | Drone2 heading to P05 |
| 1052 | Drone3 | team | Drone3 heading to P01 |
| 1057 | Drone1 | team | Drone1 heading to P12 |
| 1069 | Drone1 | team | Drone1 heading to P13 |
| 1074 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone1 |
| 1087 | Drone2 | team | Drone2 heading to P07 |
| 1100 | Drone2 | team | Drone2 heading to P10 |
| 1101 | Drone1 | team | Drone1 heading to P02 |
| 1102 | Drone3 | team | Drone3 heading to P05 |
| 1104 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone3 |
... and 116 more, in the record.

The model was asked 412 times: 3680.9 s in all, median 10.28 s, longest 10.64 s; 2449608 tokens, the largest single choice 12197. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1991 s of the mock's clock.

**Mission: NOT MET** — Drone1 ended after 1744 s of a 1800 s patrol; Drone4 ended after 1796 s of a 1800 s patrol.
