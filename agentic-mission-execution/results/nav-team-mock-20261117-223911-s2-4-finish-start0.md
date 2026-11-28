# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-17T22:39:07, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 26 | 9 | 7 | 5 | 5 | 142 |
| P02 | 28 | 5 | 8 | 8 | 7 | 112 |
| P05 | 22 | 3 | 6 | 7 | 6 | 170 |
| P07 | 33 | 9 | 8 | 8 | 8 | 102 |
| P09 | 27 | 6 | 4 | 8 | 9 | 170 |
| P10 | 35 | 9 | 8 | 10 | 8 | 103 |
| P12 | 25 | 6 | 6 | 6 | 7 | 206 |
| P13 | 20 | 6 | 5 | 4 | 5 | 199 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 7196 | 19.6 | 1 | 78 | 2 | 0 | 78 | 55 at 5 m/s |
| Drone2 | 6492 | 20.7 | 1 | 86 | 1 | 0 | 86 | 54 at 5 m/s |
| Drone3 | 6755 | 22.2 | 1 | 86 | 0 | 0 | 86 | 57 at 5 m/s |
| Drone4 | 6113 | 23.0 | 1 | 94 | 0 | 0 | 94 | 53 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone2 and Drone3, at 16 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1498. Drones in the air are routed 10 m apart.

## What was said (344 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone1 | team | Drone1 heading to P01 |
| 6 | Drone2 | team | Drone2 holding due to Drone3 proximity |
| 6 | Drone3 | team | Drone3 holding due to Drone1 proximity |
| 6 | Drone4 | team | Drone4 heading to P05 |
| 16 | Drone2 | team | Drone2 heading to P02 |
| 21 | Drone3 | team | Drone3 heading to P07 |
| 35 | Drone4 | team | Drone4 holding due to Drone3 proximity |
| 46 | Drone1 | team | Drone1 heading to P09 |
| 59 | Drone3 | team | Drone3 heading to P10 |
| 65 | Drone4 | team | Drone4 holding due to Drone3 proximity |
| 75 | Drone2 | team | Drone2 heading to P01 |
| 75 | Drone4 | team | Drone4 heading to P07 |
| 77 | Drone3 | team | Drone3 heading to P12 |
| 88 | Drone4 | team | Drone4 heading to P10 |
| 89 | Drone3 | team | Drone3 heading to P13 |
| 90 | Drone1 | team | Drone1 holding due to Drone3 proximity |
| 95 | Drone2 | team | Drone2 heading to P05 |
| 106 | Drone4 | team | Drone4 heading to P12 |
| 119 | Drone4 | team | Drone4 heading to P01 |
| 120 | Drone1 | team | Drone1 holding due to Drone3 proximity |
| 121 | Drone3 | team | Drone3 holding due to Drone1 proximity |
| 125 | Drone2 | team | Drone2 heading to P07 |
| 130 | Drone1 | team | Drone1 heading to P10 |
| 131 | Drone3 | team | Drone3 holding due to Drone1 proximity |
| 138 | Drone2 | team | Drone2 holding due to Drone1 proximity |
| 141 | Drone3 | team | Drone3 heading to P09 |
| 150 | Drone3 | team | Drone3 heading to P02 |
| 154 | Drone1 | team | Drone1 heading to P12 |
| 158 | Drone2 | team | Drone2 holding due to Drone1 proximity |
| 167 | Drone1 | team | Drone1 heading to P13 |
| 169 | Drone4 | team | Drone4 holding due to Drone3 proximity |
| 175 | Drone3 | team | Drone3 heading to P05 |
| 178 | Drone2 | team | Drone2 heading to P10 |
| 196 | Drone2 | team | Drone2 heading to P12 |
| 199 | Drone1 | team | Drone1 heading to P07 |
| 199 | Drone4 | team | Drone4 heading to P02 |
| 209 | Drone2 | team | Drone2 holding due to Drone1 proximity |
| 212 | Drone3 | team | Drone3 holding due to Drone1 proximity to P07 |
| 219 | Drone4 | team | Drone4 heading to P09 |
| 229 | Drone2 | team | Drone2 heading to P13 |
| 240 | Drone1 | team | Drone1 heading to P10 |
| 242 | Drone3 | team | Drone3 holding due to Drone1 proximity to P07 |
| 244 | Drone4 | team | Drone4 holding due to Drone2 proximity to P13 |
| 252 | Drone3 | team | Drone3 heading to P07 |
| 258 | Drone1 | team | Drone1 heading to P12 |
| 261 | Drone2 | team | Drone2 holding due to Drone4 proximity to route |
| 264 | Drone4 | team | Drone4 holding due to Drone2 proximity to P13 |
| 265 | Drone3 | team | Drone3 holding due to Drone1 proximity to route |
| 270 | Drone1 | team | Drone1 holding due to Drone2 proximity to P13 |
| 274 | Drone4 | team | Drone4 holding due to Drone2 proximity to P13 |
| 275 | Drone3 | team | Drone3 heading to P01 |
| 280 | Drone1 | team | Drone1 heading to P02 |
| 281 | Drone2 | team | Drone2 holding due to Drone1 proximity to route |
| 284 | Drone4 | team | Drone4 holding due to Drone2 proximity to P13 |
| 294 | Drone4 | team | Drone4 holding due to Drone2 proximity to P13 |
| 301 | Drone2 | team | Drone2 heading to P10 |
| 304 | Drone4 | team | Drone4 holding due to Drone2 proximity to P13 |
| 311 | Drone3 | team | Drone3 heading to P05 |
| 314 | Drone4 | team | Drone4 heading to P13 |
| 323 | Drone4 | team | Drone4 heading to P09 |
| 325 | Drone2 | team | Drone2 heading to P07 |
| 331 | Drone1 | team | Drone1 heading to P01 |
| 331 | Drone4 | team | Drone4 holding due to Drone1 proximity to route |
| 341 | Drone3 | team | Drone3 holding due to Drone2 proximity to P07 |
| 341 | Drone4 | team | Drone4 heading to P02 |
| 343 | Drone2 | team | Drone2 heading to P10 |
| 351 | Drone1 | team | Drone1 holding due to Drone2 proximity to route |
| 361 | Drone2 | team | Drone2 heading to P12 |
| 361 | Drone1 | team | Drone1 heading to P07 |
| 366 | Drone4 | team | Drone4 holding due to Drone1 proximity to route |
| 371 | Drone3 | team | Drone3 holding due to Drone1 proximity to route |
| 373 | Drone2 | team | Drone2 heading to P09 |
| 376 | Drone4 | team | Drone4 heading to P01 |
| 381 | Drone3 | team | Drone3 holding due to Drone4 proximity to route |
| 391 | Drone3 | team | Drone3 heading to P02 |
| 396 | Drone4 | team | Drone4 holding due to Drone3 proximity to route |
| 396 | Drone1 | team | Drone1 heading to P10 |
| 406 | Drone4 | team | Drone4 heading to P05 |
| 409 | Drone2 | team | Drone2 heading to P13 |
| 414 | Drone1 | team | Drone1 heading to P07 |
| 417 | Drone2 | team | Drone2 heading to P01 |
| 428 | Drone3 | team | Drone3 heading to P09 |
| 432 | Drone1 | team | Drone1 heading to P10 |
| 436 | Drone4 | team | Drone4 holding due to Drone1 proximity to route |
| 446 | Drone4 | team | Drone4 heading to P07 |
| 450 | Drone1 | team | Drone1 heading to P12 |
| 453 | Drone3 | team | Drone3 holding due to Drone1 proximity to route |
| 459 | Drone4 | team | Drone4 holding due to Drone1 proximity to route |
| 463 | Drone1 | team | Drone1 heading to P13 |
| 463 | Drone3 | team | Drone3 heading to P10 |
| 468 | Drone2 | team | Drone2 heading to P02 |
| 469 | Drone4 | team | Drone4 holding due to Drone3 proximity to route |
| 488 | Drone2 | team | Drone2 heading to P05 |
| 488 | Drone3 | team | Drone3 heading to P12 |
| 489 | Drone4 | team | Drone4 holding due to Drone3 proximity to route |
| 495 | Drone1 | team | Drone1 heading to P09 |
| 499 | Drone4 | team | Drone4 heading to P10 |
| 501 | Drone3 | team | Drone3 holding due to Drone1 proximity to route to P13 |
| 504 | Drone1 | team | Drone1 heading to P13 |
| 511 | Drone3 | team | Drone3 heading to P07 |
| 512 | Drone1 | team | Drone1 heading to P01 |
| 517 | Drone4 | team | Drone4 holding due to Drone3 proximity to route |
| 525 | Drone2 | team | Drone2 heading to P02 |
| 527 | Drone4 | team | Drone4 heading to P12 |
| 531 | Drone3 | team | Drone3 holding due to Drone4 proximity to route to P10 |
| 540 | Drone4 | team | Drone4 heading to P13 |
| 541 | Drone3 | team | Drone3 heading to P10 |
| 559 | Drone3 | team | Drone3 heading to P12 |
| 562 | Drone1 | team | Drone1 heading to P05 |
| 563 | Drone2 | team | Drone2 heading to P07 |
| 571 | Drone3 | team | Drone3 holding due to Drone4 proximity to route to P13 |
| 572 | Drone4 | team | Drone4 heading to P09 |
| 580 | Drone4 | team | Drone4 heading to P01 |
| 581 | Drone3 | team | Drone3 heading to P10 |
| 592 | Drone1 | team | Drone1 heading to P02 |
| 594 | Drone3 | team | Drone3 holding due to Drone1 proximity to route to P05 |
| 603 | Drone2 | team | Drone2 holding at P07 due to Drone3 proximity |
| 604 | Drone3 | team | Drone3 heading to P05 |
| 613 | Drone2 | team | Drone2 holding at P07 due to Drone3 proximity to route to P10 |
| 622 | Drone4 | team | Drone4 holding due to Drone1 proximity to route to P02 |
| 623 | Drone2 | team | Drone2 heading to P10 |
| 630 | Drone1 | team | Drone1 holding at P02 due to Drone2 proximity |
| 631 | Drone3 | team | Drone3 holding due to Drone2 proximity to route to P07 |
| 640 | Drone1 | team | Drone1 heading to P09 |
| 641 | Drone2 | team | Drone2 heading to P12 |
| 641 | Drone3 | team | Drone3 heading to P07 |
| 642 | Drone4 | team | Drone4 holding due to Drone1 proximity to route to P02 |
| 652 | Drone4 | team | Drone4 heading to P02 |
| 654 | Drone2 | team | Drone2 heading to P13 |
| 654 | Drone3 | team | Drone3 holding due to Drone4 proximity to route to P01 |
| 664 | Drone3 | team | Drone3 heading to P10 |
| 665 | Drone1 | team | Drone1 holding at P09 due to Drone4 proximity |
| 672 | Drone4 | team | Drone4 heading to P05 |
| 675 | Drone1 | team | Drone1 heading to P01 |
| 682 | Drone3 | team | Drone3 heading to P07 |
| 686 | Drone2 | team | Drone2 heading to P09 |
| 694 | Drone2 | team | Drone2 holding at P09 due to Drone1 proximity to route to P01 |
| 700 | Drone3 | team | Drone3 heading to P10 |
| 704 | Drone2 | team | Drone2 heading to P02 |
| 710 | Drone4 | team | Drone4 holding due to Drone3 proximity to route to P07 |
| 717 | Drone1 | team | Drone1 heading to P07 |
| 718 | Drone3 | team | Drone3 holding at P10 due to Drone1 proximity to route to P07 |
| 720 | Drone4 | team | Drone4 holding due to Drone1 proximity to route to P01 |
| 728 | Drone3 | team | Drone3 heading to P09 |
| 729 | Drone2 | team | Drone2 heading to P01 |
| 730 | Drone4 | team | Drone4 holding at P05 due to Drone1 proximity to route to P07 |
| 749 | Drone2 | team | Drone2 holding at P01 due to Drone4 proximity to route to P05 |
| 750 | Drone4 | team | Drone4 holding at P05 due to Drone1 proximity to route to P07 |
| 752 | Drone1 | team | Drone1 heading to P10 |
| 753 | Drone3 | team | Drone3 heading to P02 |
| 759 | Drone2 | team | Drone2 holding at P01 due to Drone1 proximity to route to P07 |
| 769 | Drone2 | team | Drone2 heading to P07 |
| 770 | Drone4 | team | Drone4 holding at P05 due to Drone2 proximity to route to P07 |
| 770 | Drone1 | team | Drone1 heading to P12 |
| 778 | Drone3 | team | Drone3 holding at P02 due to Drone2 proximity to route to P01 |
| 783 | Drone1 | team | Drone1 heading to P13 |
| 788 | Drone3 | team | Drone3 heading to P01 |
| 790 | Drone4 | team | Drone4 holding at P05 due to Drone3 proximity to route to P02 |
| 800 | Drone4 | team | Drone4 holding at P05 due to Drone2 proximity to route to P07 |
| 805 | Drone2 | team | Drone2 heading to P10 |
| 808 | Drone3 | team | Drone3 heading to P02 |
| 815 | Drone1 | team | Drone1 heading to P09 |
| 820 | Drone4 | team | Drone4 heading to P01 |
| 823 | Drone2 | team | Drone2 heading to P12 |
| 824 | Drone1 | team | Drone1 holding at P09 due to Drone4 proximity to route to P05 |
| 828 | Drone3 | team | Drone3 holding at P02 due to Drone4 proximity to route to P05 |
| 834 | Drone1 | team | Drone1 heading to P05 |
| 835 | Drone2 | team | Drone2 heading to P13 |
| 838 | Drone3 | team | Drone3 heading to P07 |
| 850 | Drone4 | team | Drone4 heading to P02 |
| 867 | Drone2 | team | Drone2 heading to P09 |
| 870 | Drone4 | team | Drone4 heading to P01 |
| 876 | Drone2 | team | Drone2 holding at P09 due to Drone4 proximity to route to P02 |
| 879 | Drone3 | team | Drone3 heading to P10 |
| 880 | Drone1 | team | Drone1 holding at P05 due to Drone3 proximity to route to P07 |
| 886 | Drone2 | team | Drone2 heading to P02 |
| 890 | Drone1 | team | Drone1 heading to P07 |
| 890 | Drone4 | team | Drone4 holding at P01 due to Drone1 proximity to route to P05 |
| 897 | Drone3 | team | Drone3 heading to P12 |
| 902 | Drone1 | team | Drone1 holding at P07 due to Drone3 proximity to route to P10 |
| 909 | Drone3 | team | Drone3 heading to P13 |
| 910 | Drone4 | team | Drone4 heading to P05 |
| 911 | Drone2 | team | Drone2 holding at P02 due to Drone4 proximity to route to P01 |
| 912 | Drone1 | team | Drone1 heading to P10 |
| 921 | Drone2 | team | Drone2 heading to P01 |
| 930 | Drone1 | team | Drone1 holding at P10 due to Drone2 proximity to route to P02 |
| 940 | Drone4 | team | Drone4 heading to P07 |
| 940 | Drone1 | team | Drone1 heading to P02 |
| 941 | Drone2 | team | Drone2 holding at P01 due to Drone4 proximity to route to P05 |
| 941 | Drone3 | team | Drone3 heading to P09 |
| 950 | Drone3 | team | Drone3 holding at P09 due to Drone1 proximity to route to P10 |
| 951 | Drone2 | team | Drone2 heading to P05 |
| 953 | Drone4 | team | Drone4 heading to P10 |
| 960 | Drone3 | team | Drone3 holding at P09 due to Drone2 proximity to route to P01 |
| 970 | Drone3 | team | Drone3 heading to P01 |
| 971 | Drone4 | team | Drone4 heading to P07 |
| 978 | Drone1 | team | Drone1 holding at P02 due to Drone3 proximity to route to P09 |
| 981 | Drone2 | team | Drone2 holding at P05 due to Drone4 proximity to route to P07 |
| 988 | Drone1 | team | Drone1 heading to P09 |
| 989 | Drone4 | team | Drone4 heading to P10 |
... and 144 more, in the record.

The model was asked 462 times: 4048.1 s in all, median 10.15 s, longest 10.90 s; 2759423 tokens, the largest single choice 12270. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1993 s of the mock's clock.

**Mission: NOT MET** — Drone1 ended after 1720 s of a 1800 s patrol; Drone1's battery fell to 19.6 %, under its 20 % reserve.
