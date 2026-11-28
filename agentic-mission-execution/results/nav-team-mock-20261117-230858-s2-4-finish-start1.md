# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-17T23:08:55, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone4 at 1.28 s, Drone3 at 2.45 s, Drone1 at 2.58 s, Drone2 at 3.56 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 26 | 5 | 7 | 7 | 7 | 127 |
| P02 | 28 | 6 | 5 | 9 | 8 | 129 |
| P05 | 25 | 6 | 7 | 8 | 4 | 116 |
| P07 | 31 | 7 | 8 | 7 | 9 | 183 |
| P09 | 29 | 8 | 6 | 6 | 9 | 168 |
| P10 | 35 | 8 | 9 | 6 | 12 | 115 |
| P12 | 26 | 6 | 8 | 5 | 7 | 152 |
| P13 | 22 | 6 | 4 | 6 | 6 | 196 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 6734 | 20.4 | 1 | 87 | 1 | 0 | 86 | 54 at 5 m/s |
| Drone2 | 6724 | 20.4 | 1 | 91 | 1 | 0 | 91 | 56 at 5 m/s |
| Drone3 | 7083 | 21.2 | 3 | 80 | 1 | 0 | 78 | 55 at 5 m/s |
| Drone4 | 7144 | 20.3 | 1 | 85 | 1 | 0 | 84 | 60 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 29 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1489. Drones in the air are routed 10 m apart.

## What was said (339 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone4 | team | Drone4 heading to P01 |
| 8 | Drone3 | team | Drone3 waiting for Drone4 to pass |
| 9 | Drone1 | team | Drone1 waiting for Drone2 to clear |
| 10 | Drone2 | team | Drone2 waiting for Drone3 to move |
| 18 | Drone3 | team | Drone3 heading to P05 |
| 19 | Drone1 | team | Drone1 waiting for Drone4 to clear |
| 20 | Drone2 | team | Drone2 waiting for Drone4 to move |
| 29 | Drone1 | team | Drone1 heading to P02 |
| 30 | Drone2 | team | Drone2 heading to P07 |
| 47 | Drone4 | team | Drone4 heading to P09 |
| 48 | Drone3 | team | Drone3 heading to P10 |
| 68 | Drone2 | team | Drone2 waiting for Drone3 to pass |
| 75 | Drone3 | team | Drone3 heading to P12 |
| 88 | Drone2 | team | Drone2 heading to P10 |
| 88 | Drone3 | team | Drone3 heading to P13 |
| 88 | Drone1 | team | Drone1 heading to P01 |
| 91 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone3 |
| 106 | Drone2 | team | Drone2 heading to P12 |
| 108 | Drone1 | team | Drone1 heading to P05 |
| 118 | Drone2 | team | Drone2 waiting for Drone3 to move |
| 120 | Drone3 | team | Drone3 heading to P07 |
| 121 | Drone4 | team | Drone4 heading to P10 |
| 128 | Drone2 | team | Drone2 waiting for Drone4 to pass |
| 138 | Drone2 | team | Drone2 heading to P13 |
| 138 | Drone1 | team | Drone1 waiting for Drone3 to clear P07 |
| 146 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone2 |
| 156 | Drone4 | team | Drone4 heading to P12 |
| 161 | Drone3 | team | Drone3 heading to P01 |
| 168 | Drone1 | team | Drone1 waiting for Drone3 to clear |
| 169 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone2 |
| 170 | Drone2 | team | Drone2 heading to P09 |
| 178 | Drone1 | team | Drone1 heading to P07 |
| 179 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 179 | Drone4 | team | Drone4 heading to P13 |
| 191 | Drone1 | team | Drone1 heading to P10 |
| 196 | Drone3 | team | Drone3 heading to P02 |
| 199 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 209 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 209 | Drone1 | team | Drone1 heading to P12 |
| 211 | Drone4 | team | Drone4 heading to P07 |
| 216 | Drone3 | team | Drone3 heading to P05 |
| 219 | Drone2 | team | Drone2 heading to P01 |
| 222 | Drone1 | team | Drone1 heading to P13 |
| 252 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 254 | Drone1 | team | Drone1 heading to P09 |
| 254 | Drone3 | team | Drone3 heading to P02 |
| 261 | Drone2 | team | Drone2 holding to avoid collision with Drone3 |
| 262 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 271 | Drone2 | team | Drone2 heading to P05 |
| 272 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 282 | Drone4 | team | Drone4 heading to P10 |
| 291 | Drone3 | team | Drone3 holding at P02 to avoid collision with Drone4 |
| 292 | Drone1 | team | Drone1 heading to P01 |
| 300 | Drone4 | team | Drone4 heading to P07 |
| 301 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 301 | Drone3 | team | Drone3 holding at P02 to avoid collision with Drone1 |
| 311 | Drone3 | team | Drone3 heading to P09 |
| 318 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 321 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone3 |
| 328 | Drone4 | team | Drone4 heading to P02 |
| 331 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone4 |
| 334 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 336 | Drone3 | team | Drone3 heading to P10 |
| 341 | Drone2 | team | Drone2 heading to P07 |
| 354 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone3 |
| 361 | Drone3 | team | Drone3 heading to P12 |
| 364 | Drone1 | team | Drone1 heading to P05 |
| 370 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone1 |
| 374 | Drone2 | team | Drone2 heading to P10 |
| 374 | Drone3 | team | Drone3 heading to P13 |
| 380 | Drone4 | team | Drone4 heading to P01 |
| 392 | Drone2 | team | Drone2 heading to P02 |
| 394 | Drone1 | team | Drone1 heading to P07 |
| 400 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone1 |
| 406 | Drone3 | team | Drone3 heading to P09 |
| 407 | Drone1 | team | Drone1 heading to P10 |
| 410 | Drone4 | team | Drone4 heading to P05 |
| 414 | Drone3 | team | Drone3 heading to P13 |
| 423 | Drone3 | team | Drone3 heading to P07 |
| 425 | Drone1 | team | Drone1 heading to P12 |
| 430 | Drone2 | team | Drone2 heading to P01 |
| 438 | Drone1 | team | Drone1 heading to P13 |
| 440 | Drone4 | team | Drone4 heading to P02 |
| 450 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone4 |
| 460 | Drone2 | team | Drone2 heading to P05 |
| 464 | Drone3 | team | Drone3 heading to P10 |
| 470 | Drone1 | team | Drone1 heading to P09 |
| 478 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 482 | Drone3 | team | Drone3 heading to P12 |
| 488 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 490 | Drone2 | team | Drone2 heading to P07 |
| 490 | Drone4 | team | Drone4 heading to P02 |
| 494 | Drone3 | team | Drone3 heading to P13 |
| 498 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 503 | Drone2 | team | Drone2 heading to P10 |
| 508 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 510 | Drone4 | team | Drone4 heading to P01 |
| 518 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 521 | Drone2 | team | Drone2 heading to P12 |
| 526 | Drone3 | team | Drone3 heading to P02 |
| 528 | Drone1 | team | Drone1 heading to P05 |
| 530 | Drone4 | team | Drone4 heading to P07 |
| 533 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone1 |
| 543 | Drone2 | team | Drone2 heading to P09 |
| 559 | Drone3 | team | Drone3 heading to P01 |
| 565 | Drone4 | team | Drone4 heading to P10 |
| 574 | Drone1 | team | Drone1 heading to P02 |
| 579 | Drone2 | team | Drone2 heading to P13 |
| 579 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone1 |
| 583 | Drone4 | team | Drone4 heading to P07 |
| 587 | Drone2 | team | Drone2 heading to P09 |
| 589 | Drone3 | team | Drone3 heading to P05 |
| 596 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone3 |
| 601 | Drone4 | team | Drone4 heading to P10 |
| 606 | Drone2 | team | Drone2 heading to P01 |
| 612 | Drone1 | team | Drone1 heading to P07 |
| 619 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone1 |
| 619 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone1 |
| 629 | Drone3 | team | Drone3 heading to P02 |
| 629 | Drone4 | team | Drone4 heading to P12 |
| 642 | Drone4 | team | Drone4 heading to P10 |
| 648 | Drone2 | team | Drone2 heading to P05 |
| 652 | Drone1 | team | Drone1 heading to P09 |
| 654 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone1 |
| 664 | Drone4 | team | Drone4 heading to P07 |
| 666 | Drone3 | team | Drone3 heading to P01 |
| 678 | Drone2 | team | Drone2 heading to P02 |
| 682 | Drone4 | team | Drone4 heading to P10 |
| 686 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone1 |
| 693 | Drone1 | team | Drone1 heading to P13 |
| 696 | Drone3 | team | Drone3 heading to P07 |
| 700 | Drone4 | team | Drone4 heading to P12 |
| 702 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 712 | Drone1 | team | Drone1 heading to P01 |
| 713 | Drone4 | team | Drone4 heading to P10 |
| 715 | Drone2 | team | Drone2 heading to P09 |
| 725 | Drone4 | team | Drone4 heading to P12 |
| 732 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone4 |
| 738 | Drone4 | team | Drone4 heading to P10 |
| 740 | Drone2 | team | Drone2 heading to P13 |
| 742 | Drone3 | team | Drone3 heading to P05 |
| 749 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone3 |
| 750 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone3 |
| 755 | Drone3 | team | Drone3 heading to P02 |
| 759 | Drone2 | team | Drone2 heading to P07 |
| 760 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone3 |
| 762 | Drone1 | team | Drone1 heading to P09 |
| 770 | Drone4 | team | Drone4 heading to P12 |
| 783 | Drone4 | team | Drone4 heading to P13 |
| 792 | Drone3 | team | Drone3 heading to P01 |
| 800 | Drone2 | team | Drone2 heading to P10 |
| 806 | Drone1 | team | Drone1 holding to avoid collision with Drone4 |
| 812 | Drone3 | team | Drone3 heading to P02 |
| 815 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone1 |
| 816 | Drone1 | team | Drone1 holding to avoid collision with Drone3 |
| 818 | Drone2 | team | Drone2 heading to P12 |
| 825 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone1 |
| 826 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone2 |
| 830 | Drone2 | team | Drone2 heading to P01 |
| 832 | Drone3 | team | Drone3 heading to P05 |
| 835 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone3 |
| 836 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone3 |
| 845 | Drone4 | team | Drone4 heading to P02 |
| 846 | Drone1 | team | Drone1 heading to P07 |
| 870 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone1 |
| 877 | Drone4 | team | Drone4 heading to P09 |
| 881 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone4 |
| 886 | Drone1 | team | Drone1 heading to P10 |
| 890 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone1 |
| 891 | Drone2 | team | Drone2 heading to P02 |
| 900 | Drone3 | team | Drone3 heading to P07 |
| 902 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone2 |
| 904 | Drone1 | team | Drone1 heading to P12 |
| 911 | Drone2 | team | Drone2 heading to P05 |
| 912 | Drone4 | team | Drone4 heading to P01 |
| 913 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone1 |
| 917 | Drone1 | team | Drone1 heading to P13 |
| 923 | Drone3 | team | Drone3 heading to P10 |
| 941 | Drone3 | team | Drone3 heading to P12 |
| 948 | Drone2 | team | Drone2 heading to P07 |
| 949 | Drone1 | team | Drone1 heading to P09 |
| 953 | Drone3 | team | Drone3 holding at P12 to avoid collision with Drone1 |
| 954 | Drone4 | team | Drone4 heading to P02 |
| 957 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone4 |
| 961 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone4 |
| 963 | Drone3 | team | Drone3 heading to P13 |
| 967 | Drone1 | team | Drone1 heading to P10 |
| 971 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 974 | Drone4 | team | Drone4 heading to P05 |
| 981 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 992 | Drone1 | team | Drone1 heading to P12 |
| 995 | Drone3 | team | Drone3 heading to P09 |
| 1001 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 1004 | Drone3 | team | Drone3 heading to P01 |
| 1005 | Drone1 | team | Drone1 heading to P02 |
| 1011 | Drone2 | team | Drone2 heading to P10 |
| 1012 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone2 |
| 1022 | Drone4 | team | Drone4 heading to P07 |
| 1029 | Drone2 | team | Drone2 heading to P12 |
| 1035 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
... and 139 more, in the record.

The model was asked 452 times: 3976.4 s in all, median 10.21 s, longest 10.71 s; 2683684 tokens, the largest single choice 12190. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

2062 s of the mock's clock.

**Mission: NOT MET** — Drone4 ended after 1705 s of a 1800 s patrol.
