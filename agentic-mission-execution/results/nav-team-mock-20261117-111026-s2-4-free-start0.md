# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-17T11:10:22, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 27 | 8 | 5 | 6 | 8 | 145 |
| P02 | 27 | 5 | 8 | 5 | 9 | 185 |
| P05 | 24 | 6 | 5 | 6 | 7 | 193 |
| P07 | 34 | 10 | 7 | 10 | 7 | 127 |
| P09 | 31 | 6 | 8 | 9 | 8 | 151 |
| P10 | 34 | 13 | 7 | 7 | 7 | 145 |
| P12 | 21 | 7 | 5 | 4 | 5 | 212 |
| P13 | 22 | 5 | 5 | 7 | 5 | 150 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 6722 | 22.6 | 5 | 98 | 2 | 0 | 95 | 62 at 5 m/s |
| Drone2 | 6523 | 22.4 | 4 | 76 | 3 | 0 | 72 | 51 at 5 m/s |
| Drone3 | 6952 | 19.9 | 1 | 83 | 2 | 0 | 82 | 54 at 5 m/s |
| Drone4 | 6958 | 21.3 | 1 | 83 | 1 | 0 | 83 | 57 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone2 and Drone3, at 16 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1429. Drones in the air are routed 10 m apart.

## What was said (332 messages)

| At s | From | To | Text |
|---|---|---|---|
| 6 | Drone1 | team | Drone1 heading to P01 |
| 6 | Drone4 | team | Drone4 heading to P05 |
| 16 | Drone2 | team | Drone2 heading to P02 |
| 16 | Drone3 | team | Drone3 waiting for Drone4 to pass |
| 26 | Drone3 | team | Drone3 heading to P07 |
| 35 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 46 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 64 | Drone3 | team | Drone3 heading to P10 |
| 65 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 75 | Drone2 | team | Drone2 heading to P09 |
| 75 | Drone4 | team | Drone4 heading to P07 |
| 76 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone2 |
| 82 | Drone3 | team | Drone3 heading to P12 |
| 86 | Drone1 | team | Drone1 heading to P02 |
| 88 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 94 | Drone3 | team | Drone3 heading to P13 |
| 98 | Drone4 | team | Drone4 heading to P10 |
| 100 | Drone2 | team | Drone2 holding at P09 to avoid collision with Drone3 |
| 106 | Drone1 | team | Drone1 heading to P05 |
| 116 | Drone4 | team | Drone4 heading to P12 |
| 126 | Drone3 | team | Drone3 holding at P13 to avoid collision with Drone2 |
| 129 | Drone4 | team | Drone4 heading to P01 |
| 130 | Drone2 | team | Drone2 heading to P10 |
| 136 | Drone3 | team | Drone3 heading to P02 |
| 143 | Drone1 | team | Drone1 heading to P07 |
| 155 | Drone2 | team | Drone2 heading to P12 |
| 156 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 166 | Drone1 | team | Drone1 heading to P10 |
| 168 | Drone2 | team | Drone2 heading to P13 |
| 169 | Drone3 | team | Drone3 heading to P05 |
| 179 | Drone4 | team | Drone4 heading to P02 |
| 184 | Drone1 | team | Drone1 heading to P12 |
| 196 | Drone1 | team | Drone1 heading to P07 |
| 199 | Drone4 | team | Drone4 heading to P09 |
| 200 | Drone2 | team | Drone2 heading to P01 |
| 206 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone1 |
| 216 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone4 |
| 221 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone4 |
| 224 | Drone4 | team | Drone4 heading to P13 |
| 226 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone4 |
| 233 | Drone4 | team | Drone4 heading to P09 |
| 236 | Drone3 | team | Drone3 heading to P02 |
| 236 | Drone1 | team | Drone1 heading to P10 |
| 241 | Drone4 | team | Drone4 heading to P13 |
| 250 | Drone4 | team | Drone4 heading to P12 |
| 250 | Drone2 | team | Drone2 heading to P05 |
| 254 | Drone1 | team | Drone1 heading to P09 |
| 274 | Drone3 | team | Drone3 heading to P07 |
| 280 | Drone1 | team | Drone1 heading to P13 |
| 280 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone3 |
| 282 | Drone4 | team | Drone4 heading to P10 |
| 288 | Drone1 | team | Drone1 heading to P01 |
| 294 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone3 |
| 310 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone3 |
| 314 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone4 |
| 314 | Drone4 | team | Drone4 heading to P02 |
| 324 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone4 |
| 334 | Drone3 | team | Drone3 heading to P10 |
| 338 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone3 |
| 340 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone3 |
| 348 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone4 |
| 352 | Drone3 | team | Drone3 heading to P07 |
| 352 | Drone4 | team | Drone4 heading to P09 |
| 368 | Drone1 | team | Drone1 heading to P02 |
| 370 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone3 |
| 370 | Drone3 | team | Drone3 heading to P10 |
| 377 | Drone4 | team | Drone4 heading to P13 |
| 386 | Drone4 | team | Drone4 heading to P07 |
| 388 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone4 |
| 388 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone2 |
| 398 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone3 |
| 400 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone4 |
| 403 | Drone3 | team | Drone3 heading to P01 |
| 418 | Drone1 | team | Drone1 heading to P09 |
| 427 | Drone4 | team | Drone4 heading to P10 |
| 430 | Drone2 | team | Drone2 heading to P02 |
| 443 | Drone3 | team | Drone3 heading to P05 |
| 444 | Drone1 | team | Drone1 heading to P13 |
| 445 | Drone4 | team | Drone4 heading to P07 |
| 452 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone3 |
| 462 | Drone1 | team | Drone1 heading to P01 |
| 463 | Drone4 | team | Drone4 heading to P10 |
| 468 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone4 |
| 473 | Drone3 | team | Drone3 heading to P07 |
| 481 | Drone4 | team | Drone4 heading to P12 |
| 486 | Drone3 | team | Drone3 heading to P09 |
| 493 | Drone4 | team | Drone4 heading to P05 |
| 498 | Drone2 | team | Drone2 heading to P07 |
| 512 | Drone1 | team | Drone1 heading to P02 |
| 525 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone2 |
| 527 | Drone3 | team | Drone3 heading to P13 |
| 532 | Drone1 | team | Drone1 heading to P01 |
| 536 | Drone3 | team | Drone3 holding at P13 to avoid collision with Drone1 |
| 538 | Drone2 | team | Drone2 heading to P10 |
| 540 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone1 |
| 546 | Drone3 | team | Drone3 heading to P02 |
| 550 | Drone4 | team | Drone4 heading to P07 |
| 552 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone4 |
| 556 | Drone2 | team | Drone2 heading to P12 |
| 562 | Drone1 | team | Drone1 heading to P05 |
| 563 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 569 | Drone2 | team | Drone2 heading to P09 |
| 573 | Drone4 | team | Drone4 heading to P01 |
| 578 | Drone3 | team | Drone3 holding at P02 to avoid collision with Drone4 |
| 588 | Drone3 | team | Drone3 heading to P07 |
| 592 | Drone1 | team | Drone1 heading to P10 |
| 604 | Drone2 | team | Drone2 heading to P13 |
| 609 | Drone4 | team | Drone4 heading to P02 |
| 613 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone4 |
| 620 | Drone1 | team | Drone1 heading to P12 |
| 629 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone1 |
| 629 | Drone4 | team | Drone4 heading to P01 |
| 632 | Drone1 | team | Drone1 heading to P10 |
| 639 | Drone3 | team | Drone3 heading to P05 |
| 643 | Drone2 | team | Drone2 heading to P02 |
| 645 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone3 |
| 649 | Drone4 | team | Drone4 heading to P09 |
| 652 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone4 |
| 655 | Drone1 | team | Drone1 heading to P07 |
| 662 | Drone3 | team | Drone3 heading to P01 |
| 673 | Drone1 | team | Drone1 heading to P05 |
| 675 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone1 |
| 686 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone4 |
| 692 | Drone3 | team | Drone3 heading to P07 |
| 693 | Drone4 | team | Drone4 heading to P13 |
| 696 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone3 |
| 701 | Drone4 | team | Drone4 heading to P09 |
| 705 | Drone2 | team | Drone2 heading to P01 |
| 706 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 710 | Drone4 | team | Drone4 heading to P10 |
| 716 | Drone1 | team | Drone1 heading to P02 |
| 725 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone1 |
| 727 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone4 |
| 735 | Drone4 | team | Drone4 heading to P12 |
| 747 | Drone3 | team | Drone3 heading to P10 |
| 747 | Drone4 | team | Drone4 holding at P12 to avoid collision with Drone3 |
| 754 | Drone1 | team | Drone1 heading to P09 |
| 755 | Drone2 | team | Drone2 heading to P05 |
| 757 | Drone4 | team | Drone4 heading to P07 |
| 765 | Drone3 | team | Drone3 holding at P10 to avoid collision with Drone4 |
| 775 | Drone3 | team | Drone3 heading to P12 |
| 777 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 778 | Drone1 | team | Drone1 heading to P13 |
| 785 | Drone2 | team | Drone2 holding at P05 to avoid collision with Drone4 |
| 787 | Drone1 | team | Drone1 heading to P01 |
| 787 | Drone4 | team | Drone4 heading to P02 |
| 788 | Drone3 | team | Drone3 holding at P12 to avoid collision with Drone1 |
| 798 | Drone3 | team | Drone3 heading to P10 |
| 810 | Drone3 | team | Drone3 heading to P07 |
| 815 | Drone2 | team | Drone2 heading to P09 |
| 828 | Drone3 | team | Drone3 heading to P05 |
| 829 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone1 |
| 838 | Drone1 | team | Drone1 holding at P01 to avoid collision with Drone3 |
| 839 | Drone4 | team | Drone4 heading to P07 |
| 841 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone4 |
| 848 | Drone1 | team | Drone1 heading to P10 |
| 851 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone1 |
| 861 | Drone2 | team | Drone2 heading to P13 |
| 861 | Drone3 | team | Drone3 heading to P01 |
| 870 | Drone2 | team | Drone2 heading to P02 |
| 880 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone1 |
| 888 | Drone1 | team | Drone1 heading to P12 |
| 891 | Drone3 | team | Drone3 heading to P09 |
| 900 | Drone4 | team | Drone4 heading to P10 |
| 900 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone4 |
| 902 | Drone2 | team | Drone2 heading to P01 |
| 910 | Drone1 | team | Drone1 heading to P07 |
| 918 | Drone4 | team | Drone4 heading to P02 |
| 922 | Drone2 | team | Drone2 heading to P05 |
| 930 | Drone1 | team | Drone1 heading to P10 |
| 935 | Drone3 | team | Drone3 heading to P13 |
| 944 | Drone3 | team | Drone3 heading to P07 |
| 948 | Drone1 | team | Drone1 holding at P10 to avoid collision with Drone3 |
| 952 | Drone2 | team | Drone2 heading to P01 |
| 956 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone2 |
| 958 | Drone1 | team | Drone1 heading to P12 |
| 966 | Drone4 | team | Drone4 heading to P05 |
| 971 | Drone1 | team | Drone1 heading to P09 |
| 982 | Drone2 | team | Drone2 heading to P02 |
| 985 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone2 |
| 995 | Drone3 | team | Drone3 heading to P10 |
| 1002 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone3 |
| 1003 | Drone4 | team | Drone4 holding at P05 to avoid collision with Drone3 |
| 1006 | Drone1 | team | Drone1 heading to P13 |
| 1012 | Drone2 | team | Drone2 heading to P07 |
| 1013 | Drone3 | team | Drone3 heading to P12 |
| 1013 | Drone4 | team | Drone4 heading to P01 |
| 1015 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone2 |
| 1025 | Drone1 | team | Drone1 heading to P02 |
| 1025 | Drone3 | team | Drone3 heading to P09 |
| 1043 | Drone4 | team | Drone4 heading to P05 |
| 1053 | Drone2 | team | Drone2 heading to P10 |
| 1058 | Drone1 | team | Drone1 heading to P01 |
| 1061 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone1 |
| 1071 | Drone2 | team | Drone2 heading to P12 |
| 1071 | Drone3 | team | Drone3 heading to P02 |
| 1073 | Drone4 | team | Drone4 heading to P07 |
| 1078 | Drone1 | team | Drone1 heading to P05 |
| 1083 | Drone2 | team | Drone2 heading to P09 |
| 1086 | Drone4 | team | Drone4 heading to P10 |
... and 132 more, in the record.

The model was asked 445 times: 3878.9 s in all, median 10.08 s, longest 12.37 s; 2622447 tokens, the largest single choice 12195. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1818 s of the mock's clock.

**Mission: NOT MET** — Drone1 ended after 1720 s of a 1800 s patrol; Drone2 ended after 1743 s of a 1800 s patrol; Drone3 ended after 1746 s of a 1800 s patrol; Drone3's battery fell to 19.9 %, under its 20 % reserve.
