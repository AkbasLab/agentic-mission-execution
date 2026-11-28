# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-17T13:59:08, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 27 | 7 | 9 | 6 | 5 | 166 |
| P02 | 27 | 5 | 10 | 6 | 6 | 113 |
| P05 | 25 | 6 | 8 | 7 | 4 | 154 |
| P07 | 35 | 6 | 13 | 7 | 9 | 116 |
| P09 | 31 | 7 | 11 | 7 | 6 | 180 |
| P10 | 36 | 6 | 10 | 9 | 11 | 133 |
| P12 | 27 | 6 | 7 | 7 | 7 | 170 |
| P13 | 24 | 5 | 8 | 4 | 7 | 217 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 6809 | 20.9 | 1 | 75 | 1 | 0 | 75 | 49 at 5 m/s |
| Drone2 | 9621 | 21.3 | 2 | 116 | 1 | 0 | 116 | 10 at 5 m/s, 68 at 8 m/s |
| Drone3 | 6953 | 20.5 | 1 | 86 | 1 | 0 | 86 | 55 at 5 m/s |
| Drone4 | 6486 | 23.7 | 1 | 79 | 1 | 0 | 79 | 55 at 5 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 11 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1516. Drones in the air are routed 10 m apart.

## What was said (356 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone3 | team | Drone3 heading to P01 |
| 8 | Drone2 | team | Drone2 waiting for Drone3 to pass |
| 10 | Drone4 | team | Drone4 heading to P05 |
| 11 | Drone1 | team | Drone1 heading to P02 |
| 18 | Drone2 | team | Drone2 heading to P07 |
| 39 | Drone4 | team | Drone4 heading to P10 |
| 42 | Drone2 | team | Drone2 waiting for Drone4 to pass |
| 47 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone1 |
| 57 | Drone3 | team | Drone3 heading to P05 |
| 67 | Drone4 | team | Drone4 heading to P12 |
| 70 | Drone1 | team | Drone1 heading to P09 |
| 72 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone4 |
| 79 | Drone4 | team | Drone4 heading to P13 |
| 82 | Drone2 | team | Drone2 heading to P10 |
| 87 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone2 |
| 93 | Drone2 | team | Drone2 heading to P12 |
| 95 | Drone1 | team | Drone1 holding at P09 to avoid collision with Drone4 |
| 97 | Drone3 | team | Drone3 heading to P07 |
| 101 | Drone2 | team | Drone2 waiting for Drone4 to pass |
| 110 | Drone3 | team | Drone3 heading to P10 |
| 111 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone1 |
| 111 | Drone2 | team | Drone2 waiting for Drone4 to move from P13 |
| 115 | Drone1 | team | Drone1 heading to P01 |
| 121 | Drone4 | team | Drone4 heading to P02 |
| 121 | Drone2 | team | Drone2 waiting for Drone4 to pass |
| 128 | Drone3 | team | Drone3 heading to P09 |
| 131 | Drone2 | team | Drone2 heading to P13 |
| 151 | Drone2 | team | Drone2 waiting for Drone3 to pass |
| 153 | Drone3 | team | Drone3 holding at P09 to avoid collision with Drone2 |
| 154 | Drone4 | team | Drone4 heading to P07 |
| 157 | Drone1 | team | Drone1 heading to P05 |
| 161 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 163 | Drone3 | team | Drone3 heading to P10 |
| 171 | Drone2 | team | Drone2 waiting for Drone3 to pass |
| 181 | Drone2 | team | Drone2 heading to P09 |
| 187 | Drone2 | team | Drone2 heading to P01 |
| 187 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone4 |
| 188 | Drone3 | team | Drone3 heading to P02 |
| 194 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone3 |
| 204 | Drone4 | team | Drone4 heading to P10 |
| 207 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone4 |
| 213 | Drone2 | team | Drone2 waiting for Drone4 to pass |
| 222 | Drone4 | team | Drone4 heading to P07 |
| 223 | Drone2 | team | Drone2 waiting for Drone3 to pass |
| 226 | Drone3 | team | Drone3 heading to P09 |
| 227 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone4 |
| 233 | Drone2 | team | Drone2 waiting for Drone3 to pass |
| 240 | Drone4 | team | Drone4 heading to P10 |
| 243 | Drone2 | team | Drone2 heading to P02 |
| 247 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone4 |
| 251 | Drone3 | team | Drone3 heading to P13 |
| 255 | Drone2 | team | Drone2 heading to P07 |
| 258 | Drone4 | team | Drone4 heading to P12 |
| 259 | Drone3 | team | Drone3 heading to P01 |
| 267 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 271 | Drone4 | team | Drone4 heading to P09 |
| 281 | Drone2 | team | Drone2 heading to P02 |
| 287 | Drone1 | team | Drone1 holding at P05 to avoid collision with Drone2 |
| 306 | Drone4 | team | Drone4 heading to P13 |
| 307 | Drone1 | team | Drone1 heading to P07 |
| 307 | Drone2 | team | Drone2 waiting for Drone1 to pass |
| 310 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone1 |
| 315 | Drone4 | team | Drone4 heading to P09 |
| 317 | Drone2 | team | Drone2 heading to P05 |
| 320 | Drone3 | team | Drone3 holding at P01 to avoid collision with Drone2 |
| 320 | Drone1 | team | Drone1 heading to P10 |
| 323 | Drone4 | team | Drone4 heading to P13 |
| 330 | Drone3 | team | Drone3 heading to P02 |
| 332 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 338 | Drone1 | team | Drone1 heading to P12 |
| 341 | Drone2 | team | Drone2 heading to P07 |
| 342 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 349 | Drone2 | team | Drone2 heading to P01 |
| 350 | Drone3 | team | Drone3 holding at P02 to avoid collision with Drone2 |
| 351 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone4 |
| 352 | Drone4 | team | Drone4 heading to P05 |
| 360 | Drone3 | team | Drone3 heading to P07 |
| 371 | Drone1 | team | Drone1 heading to P13 |
| 371 | Drone2 | team | Drone2 heading to P09 |
| 399 | Drone2 | team | Drone2 heading to P10 |
| 400 | Drone4 | team | Drone4 heading to P01 |
| 400 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone2 |
| 403 | Drone1 | team | Drone1 heading to P02 |
| 414 | Drone2 | team | Drone2 heading to P12 |
| 420 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone2 |
| 422 | Drone2 | team | Drone2 heading to P13 |
| 430 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 430 | Drone3 | team | Drone3 heading to P10 |
| 435 | Drone1 | team | Drone1 heading to P05 |
| 442 | Drone2 | team | Drone2 holding at P13 to avoid collision with Drone1 |
| 448 | Drone3 | team | Drone3 heading to P12 |
| 450 | Drone4 | team | Drone4 heading to P02 |
| 452 | Drone2 | team | Drone2 heading to P07 |
| 461 | Drone3 | team | Drone3 heading to P09 |
| 470 | Drone4 | team | Drone4 heading to P10 |
| 473 | Drone1 | team | Drone1 heading to P01 |
| 478 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone1 |
| 488 | Drone2 | team | Drone2 heading to P05 |
| 496 | Drone2 | team | Drone2 heading to P02 |
| 496 | Drone3 | team | Drone3 heading to P13 |
| 503 | Drone1 | team | Drone1 heading to P07 |
| 505 | Drone3 | team | Drone3 holding at P13 to avoid collision with Drone1 |
| 507 | Drone4 | team | Drone4 heading to P12 |
| 515 | Drone3 | team | Drone3 heading to P01 |
| 519 | Drone4 | team | Drone4 heading to P10 |
| 519 | Drone2 | team | Drone2 heading to P09 |
| 532 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 535 | Drone2 | team | Drone2 heading to P13 |
| 538 | Drone1 | team | Drone1 holding at P07 to avoid collision with Drone2 |
| 541 | Drone2 | team | Drone2 heading to P12 |
| 548 | Drone1 | team | Drone1 heading to P09 |
| 552 | Drone4 | team | Drone4 holding at P10 to avoid collision with Drone1 |
| 561 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone4 |
| 565 | Drone3 | team | Drone3 heading to P05 |
| 571 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone3 |
| 572 | Drone4 | team | Drone4 heading to P07 |
| 581 | Drone2 | team | Drone2 heading to P01 |
| 589 | Drone1 | team | Drone1 heading to P10 |
| 590 | Drone4 | team | Drone4 heading to P02 |
| 595 | Drone3 | team | Drone3 holding at P05 to avoid collision with Drone4 |
| 605 | Drone3 | team | Drone3 heading to P07 |
| 613 | Drone2 | team | Drone2 holding at P01 to avoid collision with Drone3 |
| 614 | Drone1 | team | Drone1 heading to P12 |
| 618 | Drone3 | team | Drone3 holding at P07 to avoid collision with Drone1 |
| 623 | Drone2 | team | Drone2 heading to P05 |
| 627 | Drone1 | team | Drone1 heading to P13 |
| 628 | Drone3 | team | Drone3 heading to P10 |
| 632 | Drone4 | team | Drone4 holding at P02 to avoid collision with Drone2 |
| 642 | Drone2 | team | Drone2 heading to P07 |
| 646 | Drone3 | team | Drone3 heading to P12 |
| 650 | Drone2 | team | Drone2 holding at P07 to avoid collision with Drone3 |
| 652 | Drone4 | team | Drone4 heading to P09 |
| 659 | Drone1 | team | Drone1 heading to P01 |
| 659 | Drone3 | team | Drone3 holding at P12 to avoid collision with Drone4 |
| 660 | Drone2 | team | Drone2 heading to P10 |
| 669 | Drone3 | team | Drone3 holding at P12 to avoid collision with Drone2 |
| 671 | Drone2 | team | Drone2 heading to P07 |
| 677 | Drone4 | team | Drone4 heading to P13 |
| 679 | Drone3 | team | Drone3 heading to P02 |
| 683 | Drone2 | team | Drone2 heading to P05 |
| 685 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone2 |
| 691 | Drone2 | team | Drone2 heading to P07 |
| 699 | Drone2 | team | Drone2 heading to P10 |
| 705 | Drone4 | team | Drone4 holding at P13 to avoid collision with Drone2 |
| 709 | Drone1 | team | Drone1 heading to P05 |
| 710 | Drone2 | team | Drone2 heading to P07 |
| 722 | Drone2 | team | Drone2 heading to P09 |
| 725 | Drone4 | team | Drone4 heading to P01 |
| 729 | Drone3 | team | Drone3 holding at P02 to avoid collision with Drone2 |
| 739 | Drone1 | team | Drone1 heading to P07 |
| 739 | Drone3 | team | Drone3 holding at P02 to avoid collision with Drone1 |
| 747 | Drone2 | team | Drone2 heading to P13 |
| 749 | Drone3 | team | Drone3 heading to P05 |
| 752 | Drone1 | team | Drone1 heading to P10 |
| 753 | Drone2 | team | Drone2 heading to P12 |
| 770 | Drone1 | team | Drone1 heading to P02 |
| 773 | Drone2 | team | Drone2 holding to avoid collision with Drone1 |
| 776 | Drone4 | team | Drone4 heading to P07 |
| 783 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 787 | Drone3 | team | Drone3 heading to P09 |
| 793 | Drone2 | team | Drone2 holding at P12 to avoid collision with Drone4 |
| 803 | Drone2 | team | Drone2 heading to P10 |
| 808 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone4 |
| 811 | Drone2 | team | Drone2 heading to P01 |
| 811 | Drone4 | team | Drone4 holding at P07 to avoid collision with Drone2 |
| 818 | Drone1 | team | Drone1 holding at P02 to avoid collision with Drone3 |
| 831 | Drone4 | team | Drone4 heading to P10 |
| 833 | Drone3 | team | Drone3 heading to P13 |
| 836 | Drone2 | team | Drone2 heading to P05 |
| 841 | Drone3 | team | Drone3 holding at P13 to avoid collision with Drone2 |
| 848 | Drone1 | team | Drone1 heading to P09 |
| 849 | Drone4 | team | Drone4 heading to P12 |
| 851 | Drone3 | team | Drone3 heading to P01 |
| 855 | Drone2 | team | Drone2 heading to P07 |
| 862 | Drone4 | team | Drone4 heading to P02 |
| 863 | Drone2 | team | Drone2 holding to avoid collision with Drone4 |
| 873 | Drone2 | team | Drone2 heading to P10 |
| 873 | Drone1 | team | Drone1 heading to P12 |
| 884 | Drone2 | team | Drone2 heading to P07 |
| 896 | Drone2 | team | Drone2 heading to P10 |
| 902 | Drone3 | team | Drone3 heading to P05 |
| 907 | Drone2 | team | Drone2 heading to P09 |
| 909 | Drone1 | team | Drone1 holding at P12 to avoid collision with Drone3 |
| 912 | Drone4 | team | Drone4 heading to P01 |
| 919 | Drone1 | team | Drone1 heading to P13 |
| 923 | Drone2 | team | Drone2 heading to P02 |
| 932 | Drone3 | team | Drone3 heading to P07 |
| 932 | Drone4 | team | Drone4 holding at P01 to avoid collision with Drone3 |
| 939 | Drone2 | team | Drone2 holding at P02 to avoid collision with Drone3 |
| 945 | Drone3 | team | Drone3 heading to P10 |
| 949 | Drone2 | team | Drone2 heading to P05 |
| 951 | Drone1 | team | Drone1 holding at P13 to avoid collision with Drone3 |
| 952 | Drone4 | team | Drone4 heading to P09 |
| 961 | Drone1 | team | Drone1 heading to P07 |
| 963 | Drone3 | team | Drone3 heading to P12 |
| 972 | Drone2 | team | Drone2 heading to P01 |
| 975 | Drone3 | team | Drone3 holding at P12 to avoid collision with Drone4 |
| 985 | Drone3 | team | Drone3 heading to P10 |
| 993 | Drone2 | team | Drone2 heading to P02 |
| 996 | Drone4 | team | Drone4 holding at P09 to avoid collision with Drone2 |
... and 156 more, in the record.

The model was asked 466 times: 4116.2 s in all, median 10.12 s, longest 12.59 s; 2753481 tokens, the largest single choice 12170. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

2036 s of the mock's clock.

**Mission: MET** — every place visited, every drone to the end with its battery above its reserve, nothing touched but the ground, no two drones nearer than 3.9 m in the air, all landed on their pads.
