# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-19T00:18:33, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **3**: the agents began Drone2 at 0.63 s, Drone4 at 1.85 s, Drone1 at 3.12 s, Drone3 at 3.33 s.


**Mission `team_patrol_30min_orders`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report. Command may send the team further orders during the patrol.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 20 | 4 | 5 | 6 | 5 | 220 |
| P02 | 18 | 4 | 6 | 4 | 4 | 563 |
| P04 | 6 | 2 | 2 | 1 | 1 | 218 |
| P05 | 20 | 3 | 4 | 6 | 7 | 178 |
| P07 | 29 | 6 | 5 | 9 | 9 | 138 |
| P09 | 20 | 6 | 6 | 5 | 3 | 250 |
| P10 | 24 | 8 | 1 | 7 | 8 | 225 |
| P12 | 12 | 3 | 1 | 3 | 5 | 523 |
| P13 | 13 | 3 | 3 | 3 | 4 | 258 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 4338 | 34.9 | 2 | 101 | 0 | 0 | 101 | 39 at 5 m/s |
| Drone2 | 4599 | 30.9 | 2 | 102 | 0 | 0 | 100 | 32 at 5 m/s, 1 at 8 m/s |
| Drone3 | 5273 | 30.5 | 1 | 87 | 0 | 0 | 87 | 45 at 5 m/s |
| Drone4 | 5743 | 28.1 | 2 | 91 | 0 | 0 | 91 | 47 at 5 m/s |

## Kept apart

The closest two drones came in the air: 4.0 m (Drone2 and Drone3, at 7 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 1742. Drones in the air are routed 10 m apart.

## What was said (379 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone2 | team | Drone2 going to P01 |
| 8 | Drone4 | team | Drone4 going to P05 |
| 9 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 9 | Drone3 | team | Drone3 going to P02 |
| 19 | Drone1 | team | Drone1 holding to avoid Drone3 |
| 29 | Drone1 | team | Drone1 going to P07 |
| 37 | Drone4 | team | Drone4 holding to avoid Drone1 |
| 47 | Drone2 | team | Drone2 going to P09 |
| 67 | Drone4 | team | Drone4 going to P10 |
| 68 | Drone1 | team | Drone1 holding to avoid Drone4 at P10 |
| 68 | Drone3 | team | Drone3 going to P01 |
| 88 | Drone3 | team | Drone3 going to P02 |
| 91 | Drone2 | team | Drone2 going to P13 |
| 94 | Drone4 | team | Drone4 going to P12 |
| 98 | Drone1 | team | Drone1 holding to avoid Drone4 at P10 |
| 99 | Drone2 | team | Drone2 holding to avoid Drone4 at P10 |
| 107 | Drone4 | team | Drone4 holding to avoid Drone2 at P13 |
| 108 | Drone1 | team | Drone1 going to P10 |
| 108 | Drone3 | team | Drone3 going to P05 |
| 109 | Drone2 | team | Drone2 holding to avoid Drone1 at P07 |
| 117 | Drone4 | team | Drone4 going to P01 |
| 119 | Drone2 | team | Drone2 going to P02 |
| 126 | Drone1 | team | Drone1 holding to avoid Drone4 at P12 |
| 136 | Drone1 | team | Drone1 going to P07 |
| 146 | Drone3 | team | Drone3 holding to avoid Drone1 at P07 |
| 152 | Drone2 | team | Drone2 going to P13 |
| 154 | Drone1 | team | Drone1 going to P10 |
| 161 | Drone3 | team | Drone3 holding to avoid Drone1 at P07 |
| 167 | Drone4 | team | Drone4 going to P02 |
| 171 | Drone3 | team | Drone3 going to P07 |
| 172 | Drone1 | team | Drone1 going to P12 |
| 184 | Drone3 | team | Drone3 going to P10 |
| 184 | Drone1 | team | Drone1 holding to avoid Drone3 at P10 |
| 184 | Drone2 | team | Drone2 going to P09 |
| 187 | Drone4 | team | Drone4 holding to avoid Drone3 at P07 |
| 193 | Drone2 | team | Drone2 going to P01 |
| 197 | Drone4 | team | Drone4 going to P05 |
| 199 | Drone1 | team | Drone1 holding to avoid Drone3 at P02 |
| 202 | Drone3 | team | Drone3 going to P07 |
| 214 | Drone1 | team | Drone1 going to P10 |
| 220 | Drone3 | team | Drone3 going to P09 |
| 227 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 235 | Drone2 | team | Drone2 going to P02 |
| 235 | Drone4 | team | Drone4 going to P07 |
| 237 | Drone1 | team | Drone1 going to P12 |
| 248 | Drone4 | team | Drone4 going to P10 |
| 249 | Drone1 | team | Drone1 going to P13 |
| 255 | Drone2 | team | Drone2 going to P05 |
| 261 | Drone3 | team | Drone3 holding to avoid Drone1 at P13 |
| 266 | Drone4 | team | Drone4 going to P07 |
| 281 | Drone3 | team | Drone3 holding to avoid Drone1 at P13 |
| 281 | Drone1 | team | Drone1 holding to avoid Drone3 at P09 |
| 284 | Drone4 | team | Drone4 going to P10 |
| 291 | Drone3 | team | Drone3 going to P01 |
| 291 | Drone1 | team | Drone1 going to P02 |
| 292 | Drone2 | team | Drone2 holding to avoid Drone4 at P07 |
| 302 | Drone4 | team | Drone4 going to P12 |
| 302 | Drone2 | team | Drone2 going to P07 |
| 314 | Drone4 | team | Drone4 going to P10 |
| 315 | Drone2 | team | Drone2 holding to avoid Drone4 at P10 |
| 324 | Drone1 | team | Drone1 going to P09 |
| 327 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 333 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 335 | Drone2 | team | Drone2 going to P02 |
| 337 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 343 | Drone3 | team | Drone3 going to P05 |
| 347 | Drone4 | team | Drone4 going to P07 |
| 349 | Drone1 | team | Drone1 holding to avoid Drone2 |
| 365 | Drone4 | team | Drone4 going to P10 |
| 373 | Drone3 | team | Drone3 going to P01 |
| 377 | Drone2 | team | Drone2 holding to avoid Drone3 at P05 |
| 379 | Drone1 | team | Drone1 holding to avoid Drone3 at P05 |
| 383 | Drone4 | team | Drone4 going to P12 |
| 387 | Drone2 | team | Drone2 going to P05 |
| 389 | Drone1 | team | Drone1 holding to avoid Drone4 at P10 |
| 395 | Drone4 | team | Drone4 going to P13 |
| 399 | Drone1 | team | Drone1 going to P10 |
| 403 | Drone3 | team | Drone3 going to P02 |
| 423 | Drone3 | team | Drone3 going to P07 |
| 424 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 425 | Drone2 | team | Drone2 holding to avoid Drone3 at P07 |
| 427 | Drone4 | team | Drone4 going to P09 |
| 434 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 436 | Drone4 | team | Drone4 going to P01 |
| 445 | Drone2 | team | Drone2 going to P02 |
| 463 | Drone3 | team | Drone3 holding to avoid Drone1 at P10 |
| 464 | Drone1 | team | Drone1 going to P05 |
| 473 | Drone3 | team | Drone3 holding to avoid Drone1 at P10 |
| 478 | Drone4 | team | Drone4 going to P09 |
| 482 | Drone2 | team | Drone2 holding to avoid Drone4 at P10 |
| 483 | Drone3 | team | Drone3 going to P10 |
| 491 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 501 | Drone1 | team | Drone1 going to P07 |
| 501 | Drone3 | team | Drone3 going to P12 |
| 502 | Drone2 | team | Drone2 going to P01 |
| 514 | Drone3 | team | Drone3 going to P13 |
| 514 | Drone1 | team | Drone1 going to P10 |
| 522 | Drone4 | team | Drone4 going to P02 |
| 522 | Drone2 | team | Drone2 going to P05 |
| 532 | Drone1 | team | Drone1 going to P07 |
| 546 | Drone3 | team | Drone3 going to P09 |
| 547 | Drone4 | team | Drone4 going to P01 |
| 550 | Drone1 | team | Drone1 holding to avoid Drone4 at P02 |
| 552 | Drone2 | team | Drone2 going to P10 |
| 554 | Drone3 | team | Drone3 holding to avoid Drone2 at P05 |
| 560 | Drone1 | team | Drone1 going to P12 |
| 564 | Drone3 | team | Drone3 going to P02 |
| 567 | Drone4 | team | Drone4 going to P05 |
| 580 | Drone2 | team | Drone2 going to P07 |
| 580 | Drone1 | team | Drone1 holding to avoid Drone2 at P10 |
| 589 | Drone3 | team | Drone3 going to P01 |
| 590 | Drone1 | team | Drone1 going to P10 |
| 597 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 598 | Drone2 | team | Drone2 going to P09 |
| 603 | Drone1 | team | Drone1 going to P02 |
| 607 | Drone4 | team | Drone4 holding to avoid collision with Drone2 |
| 609 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 617 | Drone4 | team | Drone4 going to P07 |
| 619 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 630 | Drone4 | team | Drone4 going to P10 |
| 639 | Drone2 | team | Drone2 going to P13 |
| 641 | Drone1 | team | Drone1 holding to avoid Drone3 at P01 |
| 647 | Drone2 | team | Drone2 going to P12 |
| 648 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P12 |
| 649 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 651 | Drone1 | team | Drone1 holding to avoid Drone3 at P01 |
| 658 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P12 |
| 659 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 661 | Drone1 | team | Drone1 holding to avoid Drone3 at P01 |
| 668 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P12 |
| 669 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 671 | Drone1 | team | Drone1 holding to avoid Drone3 at P01 |
| 679 | Drone2 | team | Drone2 going to P07 |
| 679 | Drone3 | team | Drone3 holding to avoid Drone1 at P02 |
| 681 | Drone1 | team | Drone1 holding to avoid Drone3 at P01 |
| 683 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P12 |
| 689 | Drone3 | team | Drone3 going to P05 |
| 691 | Drone1 | team | Drone1 holding to avoid Drone3 at P01 |
| 693 | Drone4 | team | Drone4 holding to avoid collision with Drone3 |
| 701 | Drone1 | team | Drone1 going to P01 |
| 703 | Drone4 | team | Drone4 going to P12 |
| 715 | Drone4 | team | Drone4 going to P13 |
| 719 | Drone3 | team | Drone3 holding to avoid Drone1 at P01 |
| 721 | Drone1 | team | Drone1 going to P02 |
| 725 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 735 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 741 | Drone1 | team | Drone1 going to P01 |
| 745 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 747 | Drone4 | team | Drone4 holding to avoid collision with Drone1 |
| 749 | Drone3 | team | Drone3 holding to avoid Drone1 at P01 |
| 755 | Drone2 | team | Drone2 going to P02 |
| 757 | Drone4 | team | Drone4 going to P07 |
| 761 | Drone1 | team | Drone1 holding to avoid Drone2 at P02 |
| 779 | Drone3 | team | Drone3 holding to avoid Drone4 at P07 |
| 780 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 781 | Drone1 | team | Drone1 going to P09 |
| 790 | Drone2 | team | Drone2 holding to avoid Drone1 at P01 |
| 798 | Drone4 | team | Drone4 going to P01 |
| 800 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 809 | Drone3 | team | Drone3 going to P07 |
| 810 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 822 | Drone3 | team | Drone3 going to P10 |
| 825 | Drone1 | team | Drone1 going to P13 |
| 833 | Drone1 | team | Drone1 going to P09 |
| 834 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 840 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 840 | Drone3 | team | Drone3 going to P07 |
| 842 | Drone1 | team | Drone1 holding to avoid Drone3 at P10 |
| 844 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 850 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 852 | Drone1 | team | Drone1 going to P05 |
| 854 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 858 | Drone3 | team | Drone3 going to P10 |
| 860 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 864 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 870 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 874 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 876 | Drone3 | team | Drone3 going to P07 |
| 880 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 884 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 890 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 894 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 894 | Drone3 | team | Drone3 going to P09 |
| 898 | Drone1 | team | Drone1 holding to avoid Drone3 at P07 |
| 900 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 904 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 908 | Drone1 | team | Drone1 holding to avoid Drone4 at P01 |
| 910 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 914 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 918 | Drone1 | team | Drone1 going to P07 |
| 920 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 924 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P02 |
| 930 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 931 | Drone1 | team | Drone1 going to P10 |
| 934 | Drone4 | team | Drone4 going to P05 |
| 935 | Drone3 | team | Drone3 holding to avoid Drone4 at P01 |
| 940 | Drone2 | team | Drone2 holding to avoid Drone4 at P01 |
| 945 | Drone3 | team | Drone3 going to P01 |
| 949 | Drone1 | team | Drone1 holding to avoid Drone3 at P01 |
| 950 | Drone2 | team | Drone2 holding to avoid Drone3 at P01 |
... and 179 more, in the record.

## Command's orders (3)

- **600 s:** P01 and P02 have priority from now on: visit each of them at least every three minutes.
  - P01: longest wait 98.2 s before the order, 220.0 s after it (10 visits after)
  - P02: longest wait 68.9 s before the order, 562.7 s after it (7 visits after)
- **1000 s:** Add P04 to the places to watch, from now on.
  - P04 added: first visited 16.4 s after the order
- **1400 s:** The patrol now ends at 1,650 s instead of 1,800 s: come home, land and report by then.
  - the patrol now ends at 1650 s; each drone ended at: Drone1 1602 s, Drone2 1702 s, Drone3 1615 s, Drone4 1640 s

## Reports to Command (7)

- 1575 s, Drone3: Drone3 returning home due to low patrol time.
- 1602 s, Drone1: Drone1 has landed and finished the mission.
- 1605 s, Drone1: Drone1 has landed and finished the mission.
- 1618 s, Drone3: Drone3 has completed its patrol mission and is now landed at home.
- 1639 s, Drone4: Drone4 has landed at home and finished the mission.
- 1642 s, Drone4: Drone4 has landed at home and finished the mission.
- 1702 s, Drone2: Drone2 has completed its patrol mission and is now landed at home.

The model was asked 592 times: 4974.0 s in all, median 10.15 s, longest 12.10 s; 3786216 tokens, the largest single choice 13725. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1702 s of the mock's clock.

**Mission: NOT MET** — Drone1 ended after 1602 s of a 1650 s patrol; Drone3 ended after 1615 s of a 1650 s patrol; Drone4 ended after 1640 s of a 1650 s patrol.
