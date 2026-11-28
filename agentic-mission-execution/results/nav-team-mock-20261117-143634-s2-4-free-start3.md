# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-17T14:36:31, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone2 at 0.63 s, Drone4 at 1.85 s, Drone1 at 3.12 s, Drone3 at 3.33 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 27 | 8 | 7 | 6 | 6 | 130 |
| P02 | 26 | 8 | 5 | 7 | 6 | 162 |
| P05 | 25 | 6 | 5 | 6 | 8 | 154 |
| P07 | 29 | 5 | 7 | 9 | 8 | 188 |
| P09 | 34 | 10 | 10 | 7 | 7 | 137 |
| P10 | 31 | 7 | 8 | 10 | 6 | 113 |
| P12 | 24 | 5 | 7 | 7 | 5 | 170 |
| P13 | 21 | 4 | 6 | 6 | 5 | 195 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 6816 | 20.2 | 1 | 87 | 1 | 0 | 87 | 53 at 5 m/s |
| Drone2 | 7222 | 20.6 | 1 | 75 | 1 | 0 | 75 | 55 at 5 m/s |
| Drone3 | 6760 | 21.2 | 1 | 88 | 2 | 0 | 88 | 60 at 5 m/s |
| Drone4 | 6408 | 22.1 | 1 | 77 | 1 | 0 | 77 | 52 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone2 and Drone3, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1424. Drones in the air are routed 10 m apart.

## What was said (327 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone2 | team | Drone2 heading to P01 |
| 8 | Drone4 | team | Drone4 heading to P05 |
| 9 | Drone1 | team | Drone1 waiting for Drone2 to clear the route to P02 |
| 9 | Drone3 | team | Drone3 waiting for clearance to head to P07 |
| 19 | Drone1 | team | Drone1 waiting for Drone3 to clear the route to P07 |
| 19 | Drone3 | team | Drone3 heading to P07 |
| 29 | Drone1 | team | Drone1 heading to P02 |
| 37 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 47 | Drone2 | team | Drone2 heading to P09 |
| 57 | Drone3 | team | Drone3 heading to P10 |
| 57 | Drone4 | team | Drone4 heading to P01 |
| 75 | Drone3 | team | Drone3 heading to P12 |
| 87 | Drone4 | team | Drone4 heading to P05 |
| 87 | Drone3 | team | Drone3 heading to P13 |
| 89 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P01 |
| 91 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone3 |
| 99 | Drone1 | team | Drone1 heading to P01 |
| 117 | Drone4 | team | Drone4 heading to P07 |
| 119 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P05 |
| 119 | Drone3 | team | Drone3 heading to P02 |
| 121 | Drone2 | team | Drone2 heading to P10 |
| 129 | Drone1 | team | Drone1 heading to P05 |
| 130 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 146 | Drone2 | team | Drone2 heading to P12 |
| 150 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 152 | Drone3 | team | Drone3 heading to P09 |
| 158 | Drone2 | team | Drone2 heading to P13 |
| 159 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P07 |
| 169 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P07 |
| 170 | Drone4 | team | Drone4 heading to P10 |
| 177 | Drone3 | team | Drone3 heading to P01 |
| 179 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P07 |
| 188 | Drone4 | team | Drone4 heading to P12 |
| 189 | Drone1 | team | Drone1 heading to P07 |
| 190 | Drone2 | team | Drone2 heading to P02 |
| 200 | Drone4 | team | Drone4 heading to P13 |
| 202 | Drone1 | team | Drone1 heading to P10 |
| 219 | Drone3 | team | Drone3 heading to P05 |
| 220 | Drone1 | team | Drone1 heading to P12 |
| 223 | Drone2 | team | Drone2 heading to P07 |
| 232 | Drone1 | team | Drone1 heading to P09 |
| 232 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone1 |
| 249 | Drone3 | team | Drone3 heading to P01 |
| 252 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone1 |
| 263 | Drone2 | team | Drone2 heading to P05 |
| 268 | Drone1 | team | Drone1 heading to P10 instead of P13 due to Drone4's presence |
| 272 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone1 |
| 276 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone3 |
| 279 | Drone3 | team | Drone3 heading to P02 |
| 286 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone3 |
| 292 | Drone4 | team | Drone4 heading to P09 |
| 293 | Drone1 | team | Drone1 heading to P07 |
| 296 | Drone2 | team | Drone2 heading to P01 |
| 299 | Drone3 | team | Drone3 holding at P02 to avoid collision with Drone4 |
| 301 | Drone4 | team | Drone4 heading to P13 |
| 309 | Drone3 | team | Drone3 heading to P05 |
| 309 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone3 |
| 311 | Drone1 | team | Drone1 waiting for Drone3 to clear the route to P02 |
| 321 | Drone1 | team | Drone1 heading to P02 |
| 326 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 329 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone1 |
| 336 | Drone2 | team | Drone2 heading to P07 |
| 346 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone2 |
| 349 | Drone4 | team | Drone4 heading to P01 |
| 363 | Drone1 | team | Drone1 heading to P09 |
| 372 | Drone2 | team | Drone2 heading to P10 |
| 376 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone2 |
| 386 | Drone3 | team | Drone3 heading to P07 |
| 388 | Drone1 | team | Drone1 heading to P13 |
| 390 | Drone2 | team | Drone2 heading to P12 |
| 396 | Drone1 | team | Drone1 heading to P09 |
| 399 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone2 |
| 400 | Drone4 | team | Drone4 heading to P02 |
| 402 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone1 |
| 405 | Drone1 | team | Drone1 heading to P10 |
| 409 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone1 |
| 412 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone1 |
| 420 | Drone4 | team | Drone4 heading to P05 |
| 422 | Drone2 | team | Drone2 heading to P09 |
| 430 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone2 |
| 439 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone1 |
| 440 | Drone1 | team | Drone1 heading to P12 |
| 449 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone1 |
| 452 | Drone1 | team | Drone1 heading to P13 |
| 457 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 458 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone1 |
| 459 | Drone3 | team | Drone3 heading to P10 |
| 477 | Drone3 | team | Drone3 heading to P12 |
| 477 | Drone4 | team | Drone4 heading to P07 |
| 484 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 488 | Drone2 | team | Drone2 heading to P01 |
| 490 | Drone3 | team | Drone3 holding at P12 to avoid collision with Drone1 |
| 490 | Drone4 | team | Drone4 heading to P10 |
| 494 | Drone1 | team | Drone1 heading to P02 |
| 500 | Drone3 | team | Drone3 holding at P12 to avoid collision with Drone1 |
| 508 | Drone4 | team | Drone4 heading to P07 |
| 510 | Drone3 | team | Drone3 holding at P12 to avoid collision with Drone4 |
| 520 | Drone3 | team | Drone3 heading to P10 |
| 526 | Drone4 | team | Drone4 heading to P05 |
| 527 | Drone1 | team | Drone1 heading to P09 |
| 530 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 532 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone4 |
| 539 | Drone4 | team | Drone4 heading to P02 |
| 540 | Drone2 | team | Drone2 heading to P07 |
| 542 | Drone3 | team | Drone3 heading to P12 |
| 552 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone3 |
| 555 | Drone3 | team | Drone3 heading to P13 |
| 562 | Drone1 | team | Drone1 heading to P01 |
| 575 | Drone2 | team | Drone2 heading to P10 |
| 577 | Drone4 | team | Drone4 heading to P09 |
| 587 | Drone3 | team | Drone3 holding at P13 to avoid collision with Drone4 |
| 593 | Drone2 | team | Drone2 heading to P12 |
| 597 | Drone3 | team | Drone3 holding at P13 to avoid collision with Drone4 |
| 602 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone3 |
| 604 | Drone1 | team | Drone1 heading to P02 |
| 606 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone1 |
| 607 | Drone3 | team | Drone3 holding at P13 to avoid collision with Drone1 |
| 616 | Drone2 | team | Drone2 heading to P05 |
| 617 | Drone3 | team | Drone3 heading to P07 |
| 622 | Drone4 | team | Drone4 heading to P10 |
| 624 | Drone1 | team | Drone1 heading to P01 |
| 644 | Drone1 | team | Drone1 heading to P02 |
| 647 | Drone4 | team | Drone4 heading to P09 |
| 648 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone1 |
| 658 | Drone2 | team | Drone2 heading to P01 |
| 658 | Drone3 | team | Drone3 heading to P10 |
| 664 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 672 | Drone4 | team | Drone4 heading to P13 |
| 674 | Drone1 | team | Drone1 heading to P05 |
| 676 | Drone3 | team | Drone3 heading to P12 |
| 680 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone1 |
| 688 | Drone2 | team | Drone2 heading to P02 |
| 688 | Drone3 | team | Drone3 holding at P12 to avoid collision with Drone2 |
| 698 | Drone3 | team | Drone3 heading to P01 |
| 700 | Drone4 | team | Drone4 heading to P07 |
| 708 | Drone2 | team | Drone2 heading to P09 |
| 711 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone4 |
| 733 | Drone2 | team | Drone2 heading to P13 |
| 741 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone4 |
| 741 | Drone2 | team | Drone2 heading to P10 |
| 741 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 749 | Drone3 | team | Drone3 heading to P02 |
| 751 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone4 |
| 761 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone4 |
| 761 | Drone4 | team | Drone4 heading to P12 |
| 765 | Drone2 | team | Drone2 holding at P10 to avoid collision with Drone4 |
| 769 | Drone3 | team | Drone3 heading to P09 |
| 771 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone4 |
| 775 | Drone2 | team | Drone2 heading to P07 |
| 781 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 781 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone2 |
| 793 | Drone2 | team | Drone2 heading to P01 |
| 794 | Drone3 | team | Drone3 heading to P13 |
| 801 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 801 | Drone4 | team | Drone4 heading to P10 |
| 802 | Drone3 | team | Drone3 heading to P09 |
| 811 | Drone3 | team | Drone3 heading to P13 |
| 811 | Drone1 | team | Drone1 heading to P02 |
| 814 | Drone4 | team | Drone4 heading to P07 |
| 819 | Drone3 | team | Drone3 holding at P13 to avoid collision with Drone1 |
| 829 | Drone2 | team | Drone2 heading to P05 |
| 829 | Drone3 | team | Drone3 heading to P09 |
| 832 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 838 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone2 |
| 848 | Drone3 | team | Drone3 heading to P10 |
| 849 | Drone1 | team | Drone1 heading to P01 |
| 852 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone1 |
| 859 | Drone2 | team | Drone2 heading to P02 |
| 869 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 872 | Drone4 | team | Drone4 heading to P05 |
| 873 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone4 |
| 879 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone4 |
| 883 | Drone3 | team | Drone3 heading to P07 |
| 885 | Drone4 | team | Drone4 heading to P09 |
| 889 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone4 |
| 896 | Drone2 | team | Drone2 heading to P13 |
| 899 | Drone1 | team | Drone1 heading to P05 |
| 901 | Drone3 | team | Drone3 heading to P10 |
| 919 | Drone3 | team | Drone3 heading to P12 |
| 929 | Drone1 | team | Drone1 heading to P07 |
| 929 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone4 |
| 931 | Drone4 | team | Drone4 heading to P01 |
| 931 | Drone3 | team | Drone3 heading to P02 |
| 939 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone4 |
| 942 | Drone1 | team | Drone1 heading to P10 |
| 949 | Drone2 | team | Drone2 heading to P09 |
| 957 | Drone2 | team | Drone2 heading to P13 |
| 960 | Drone1 | team | Drone1 heading to P12 |
| 966 | Drone2 | team | Drone2 heading to P07 |
| 972 | Drone1 | team | Drone1 heading to P09 |
| 973 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone3 |
| 982 | Drone3 | team | Drone3 heading to P05 |
| 993 | Drone4 | team | Drone4 heading to P02 |
| 1007 | Drone2 | team | Drone2 heading to P10 |
| 1008 | Drone1 | team | Drone1 heading to P13 |
| 1013 | Drone4 | team | Drone4 heading to P01 |
| 1016 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone4 |
| 1019 | Drone3 | team | Drone3 heading to P07 |
| 1025 | Drone2 | team | Drone2 heading to P12 |
| 1026 | Drone1 | team | Drone1 heading to P02 |
... and 127 more, in the record.

The model was asked 429 times: 3831.3 s in all, median 10.27 s, longest 13.62 s; 2540686 tokens, the largest single choice 12261. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

2057 s of the mock's clock.

**Mission: NOT MET** — Drone3 ended after 1726 s of a 1800 s patrol; Drone4 ended after 1743 s of a 1800 s patrol.
