# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-12-05T01:42:24, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 42 named places at 30 m spacing. Routes quoted at 8 m/s.
Settings: `layers` True, `layer_clear_first` True, `agree` False, `bid` False, `rebid` False, `bid_anytime` False, `bid_arrival` False, `speed_table` False, `bid_from_table` False, `refusal_options` True, `book_flown_only` True, `show_blocked` True, `blocked_at` answer, `wait_tool` False, `share_plans` False, `prompt_order` sorted, `cars` 0, `sectors` False.

Each drone asked its own server, each answering one ask at a time: Drone1 at http://127.0.0.1:11701, Drone2 at http://127.0.0.1:11711, Drone3 at http://127.0.0.1:11741, Drone4 at http://127.0.0.1:11761.

The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **2**: the agents began Drone3 at 0.95 s, Drone2 at 1.81 s, Drone4 at 4.24 s, Drone1 at 4.57 s.


**Mission `team_search`:** You are a team of drones. A red truck has been reported somewhere in town: find it. Each of you can see it only from close by, within 20 m. Between you, search the town until one of you finds it. The one who finds it stays with it and tells the team; one other drone comes to confirm it; then everyone comes home and lands. Each battery charges only on its own drone's pad at home, so come home to charge if you need to, and go on.

## The search

The red truck hidden at **P39** (270.9, -89.3) (search seed 4), seen within 20 m; what each drone knew of the others: **talk**.

| | |
|---|---|
| Found | Drone2, at 179.8 s |
| Confirmed | Drone4, at 642.7 s |
| Spots searched | 42 of 42 |
| Spots searched more than once | 32 |
| Spots by each drone | Drone1 29, Drone2 19, Drone3 32, Drone4 34 |
| Messages sent | 180 |

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 1 | 0 | 0 | 0 | 1 | 1138 |
| P02 | 1 | 0 | 0 | 0 | 1 | 1130 |
| P03 | 2 | 1 | 0 | 0 | 1 | 1041 |
| P04 | 2 | 1 | 0 | 0 | 1 | 1118 |
| P05 | 1 | 0 | 0 | 0 | 1 | 1111 |
| P06 | 1 | 0 | 0 | 0 | 1 | 1107 |
| P07 | 2 | 0 | 0 | 1 | 1 | 654 |
| P08 | 2 | 0 | 0 | 1 | 1 | 1050 |
| P09 | 2 | 0 | 0 | 1 | 1 | 647 |
| P10 | 3 | 1 | 0 | 1 | 1 | 796 |
| P11 | 3 | 1 | 0 | 1 | 1 | 640 |
| P12 | 3 | 1 | 0 | 1 | 1 | 633 |
| P13 | 3 | 1 | 0 | 1 | 1 | 903 |
| P14 | 3 | 1 | 0 | 1 | 1 | 898 |
| P15 | 3 | 1 | 0 | 1 | 1 | 871 |
| P16 | 3 | 1 | 0 | 1 | 1 | 866 |
| P17 | 3 | 1 | 1 | 1 | 0 | 1051 |
| P18 | 3 | 1 | 1 | 1 | 0 | 616 |
| P19 | 4 | 1 | 1 | 1 | 1 | 780 |
| P20 | 4 | 1 | 1 | 1 | 1 | 777 |
| P21 | 4 | 1 | 1 | 1 | 1 | 623 |
| P22 | 4 | 1 | 1 | 1 | 1 | 609 |
| P23 | 4 | 1 | 1 | 1 | 1 | 602 |
| P24 | 4 | 1 | 1 | 1 | 1 | 598 |
| P25 | 4 | 1 | 1 | 1 | 1 | 582 |
| P26 | 4 | 1 | 1 | 1 | 1 | 565 |
| P27 | 4 | 1 | 1 | 1 | 1 | 562 |
| P28 | 4 | 1 | 1 | 1 | 1 | 636 |
| P29 | 4 | 1 | 1 | 1 | 1 | 631 |
| P30 | 4 | 1 | 1 | 1 | 1 | 596 |
| P31 | 4 | 1 | 1 | 1 | 1 | 592 |
| P32 | 3 | 1 | 0 | 1 | 1 | 562 |
| P33 | 3 | 1 | 0 | 1 | 1 | 555 |
| P34 | 4 | 1 | 1 | 1 | 1 | 537 |
| P35 | 2 | 1 | 0 | 0 | 1 | 566 |
| P36 | 1 | 0 | 0 | 1 | 0 | 800 |
| P37 | 4 | 1 | 1 | 1 | 1 | 545 |
| P38 | 1 | 0 | 1 | 0 | 0 | 1011 |
| P39 | 1 | 0 | 1 | 0 | 0 | 1000 |
| P40 | 1 | 0 | 0 | 1 | 0 | 810 |
| P41 | 1 | 0 | 0 | 1 | 0 | 865 |
| P42 | 1 | 0 | 0 | 1 | 0 | 805 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 1987 | 70.1 | 1 | 59 | 0 | 0 | 57 | 29 at 5 m/s, 1 at 8 m/s |
| Drone2 | 1190 | 72.4 | 1 | 37 | 0 | 0 | 35 | 2 at 3 m/s, 18 at 5 m/s |
| Drone3 | 1967 | 71.2 | 1 | 58 | 0 | 0 | 46 | 2 at 3 m/s, 20 at 5 m/s, 11 at 8 m/s |
| Drone4 | 2528 | 68.6 | 2 | 56 | 0 | 0 | 42 | 22 at 5 m/s, 13 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.8 m (Drone1 and Drone2, at 8 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 126. Drones in the air are routed 10 m apart.

## What was said (180 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone3 | team | Drone3 starting search at P08 |
| 8 | Drone2 | team | Drone2 starting search at P19 |
| 11 | Drone1 | team | Drone1 starting search at P03 |
| 15 | Drone4 | team | Drone4 starting search at P01 |
| 21 | Drone4 | team | Drone4 flying to P01 |
| 35 | Drone1 | team | Drone1 flying to P04 |
| 41 | Drone2 | team | Drone2 flying to P20 |
| 44 | Drone2 | team | Drone2 flying to P23 |
| 48 | Drone1 | team | Drone1 flying to P14 |
| 51 | Drone2 | team | Drone2 flying to P24 |
| 53 | Drone3 | team | Drone3 flying to P10 |
| 54 | Drone2 | team | Drone2 flying to P26 |
| 61 | Drone3 | team | Drone3 flying to P15 |
| 61 | Drone2 | team | Drone2 flying to P27 |
| 63 | Drone4 | team | Drone4 flying to P02 |
| 63 | Drone1 | team | Drone1 flying to P13 |
| 64 | Drone2 | team | Drone2 flying to P17 |
| 70 | Drone1 | team | Drone1 flying to P12 |
| 70 | Drone4 | team | Drone4 flying to P04 |
| 71 | Drone3 | team | Drone3 flying to P16 |
| 77 | Drone1 | team | Drone1 flying to P11 |
| 78 | Drone3 | team | Drone3 flying to P19 |
| 83 | Drone2 | team | Drone2 flying to P25 |
| 83 | Drone4 | team | Drone4 flying to P05 |
| 84 | Drone1 | team | Drone1 flying to P10 |
| 86 | Drone3 | team | Drone3 flying to P14 |
| 90 | Drone4 | team | Drone4 flying to P06 |
| 94 | Drone4 | team | Drone4 flying to P07 |
| 96 | Drone2 | team | Drone2 flying to P21 |
| 109 | Drone2 | team | Drone2 flying to P22 |
| 112 | Drone4 | team | Drone4 flying to P08 |
| 113 | Drone2 | team | Drone2 flying to P18 |
| 117 | Drone3 | team | Drone3 flying to P17 |
| 118 | Drone1 | team | Drone1 flying to P15 |
| 120 | Drone2 | team | Drone2 flying to P28 |
| 124 | Drone3 | team | Drone3 flying to P13 |
| 128 | Drone1 | team | Drone1 flying to P16 |
| 133 | Drone2 | team | Drone2 flying to P29 |
| 134 | Drone3 | team | Drone3 flying to P18 |
| 135 | Drone1 | team | Drone1 flying to P17 |
| 138 | Drone2 | team | Drone2 flying to P30 |
| 146 | Drone2 | team | Drone2 flying to P31 |
| 150 | Drone1 | team | Drone1 flying to P19 |
| 150 | Drone4 | team | Drone4 flying to P03 |
| 150 | Drone2 | team | Drone2 flying to P34 |
| 154 | Drone3 | team | Drone3 flying to P20 at 38m |
| 159 | Drone2 | team | Drone2 flying to P37 |
| 160 | Drone4 | team | Drone4 flying to P09 |
| 167 | Drone1 | team | Drone1 flying to P23 |
| 171 | Drone2 | team | Drone2 flying to P38 |
| 174 | Drone1 | team | Drone1 flying to P24 |
| 177 | Drone1 | team | Drone1 flying to P26 |
| 180 | Drone3 | team | Drone3 flying to P21 |
| 184 | Drone1 | team | Drone1 flying to P20 |
| 190 | Drone2 | team | Drone2 found the red truck at P39, staying with it |
| 200 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 200 | Drone2 | team | Drone2 still with the red truck at P39, waiting for confirmation |
| 206 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 211 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 217 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 222 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 228 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 231 | Drone2 | team | Drone2 still with the red truck at P39, waiting for confirmation |
| 232 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 233 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 239 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 243 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 244 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 250 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 254 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 255 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 261 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 261 | Drone2 | team | Drone2 still with the red truck at P39, waiting for confirmation |
| 265 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 266 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 272 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 276 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 277 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 283 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 287 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 292 | Drone2 | team | Drone2 still with the red truck at P39, waiting for confirmation |
| 294 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 298 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 303 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 305 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 309 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 314 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 316 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 320 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 322 | Drone2 | team | Drone2 still with the red truck at P39, waiting for confirmation |
| 327 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 336 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 336 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 338 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 347 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 347 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 349 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 353 | Drone2 | team | Drone2 still with the red truck at P39, waiting for confirmation |
| 358 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 358 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 360 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 369 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 369 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 371 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 380 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 382 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 383 | Drone2 | team | Drone2 still with the red truck at P39, waiting for confirmation |
| 391 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 393 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 401 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 404 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 406 | Drone4 | team | Drone4 holding to avoid collision, will try to confirm the red truck at P39 later |
| 412 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 414 | Drone2 | team | Drone2 still with the red truck at P39, waiting for confirmation |
| 415 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 423 | Drone3 | team | Drone3 holding to avoid collision, will try to confirm the red truck at P39 later |
| 424 | Drone4 | team | Drone4 heading to P23 to search for the red truck |
| 426 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 433 | Drone4 | team | Drone4 heading to P24 to search for the red truck |
| 434 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P39 |
| 436 | Drone4 | team | Drone4 heading to P25 to search for the red truck |
| 437 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P39, will try to confirm the red truck later |
| 444 | Drone2 | team | Drone2 still with the red truck at P39, waiting for confirmation |
| 445 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P39, will try to confirm the red truck later |
| 448 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 452 | Drone4 | team | Drone4 holding to avoid collision with Drone2 at P39, will try to confirm the red truck later |
| 456 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P39, will try to confirm the red truck later |
| 459 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 467 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P39, will try to confirm the red truck later |
| 470 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 475 | Drone2 | team | Drone2 still waiting for confirmation of the red truck at P39 |
| 478 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P39, will try to confirm the red truck later |
| 479 | Drone4 | team | Drone4 heading to P21 to search for the red truck |
| 481 | Drone1 | team | Drone1 holding to avoid collision, will try to confirm the red truck at P39 later |
| 489 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P39, will try to confirm the red truck later |
| 492 | Drone1 | team | Drone1 holding to avoid collision with Drone2 at P39 |
| 493 | Drone4 | team | Drone4 heading to P22 to search for the red truck |
| 497 | Drone4 | team | Drone4 heading to P26 at 38m layer to search for the red truck |
| 500 | Drone3 | team | Drone3 holding to avoid collision with Drone2 at P39, will try to confirm the red truck later |
| 502 | Drone1 | team | Drone1 heading to P25 to search for the red truck |
| 505 | Drone2 | team | Drone2 still waiting for confirmation of the red truck at P39 |
| 510 | Drone3 | team | Drone3 heading to P07 to search for the red truck |
| 518 | Drone1 | team | Drone1 heading to P33 to search for the red truck |
| 523 | Drone4 | team | Drone4 heading to P27 to search for the red truck |
| 526 | Drone4 | team | Drone4 heading to P32 to search for the red truck |
| 536 | Drone2 | team | Drone2 still waiting for confirmation of the red truck at P39 |
| 536 | Drone1 | team | Drone1 heading to P35 to search for the red truck |
| 539 | Drone1 | team | Drone1 heading to P28 to search for the red truck |
| 547 | Drone3 | team | Drone3 heading to P09 to search for the red truck |
| 554 | Drone3 | team | Drone3 heading to P11 to search for the red truck |
| 561 | Drone3 | team | Drone3 heading to P12 to search for the red truck |
| 565 | Drone1 | team | Drone1 heading to P29 to search for the red truck |
| 565 | Drone4 | team | Drone4 heading to P33 to search for the red truck |
| 566 | Drone2 | team | Drone2 still waiting for confirmation of the red truck at P39 |
| 568 | Drone3 | team | Drone3 heading to P23 to search for the red truck |
| 570 | Drone1 | team | Drone1 heading to P21 to search for the red truck |
| 578 | Drone1 | team | Drone1 heading to P18 to search for the red truck |
| 585 | Drone1 | team | Drone1 heading to P22 to search for the red truck |
| 592 | Drone1 | team | Drone1 heading to P30 to search for the red truck |
| 597 | Drone2 | team | Drone2 still waiting for confirmation of the red truck at P39 |
| 599 | Drone3 | team | Drone3 heading to P24 to search for the red truck |
| 602 | Drone3 | team | Drone3 heading to P25 to search for the red truck |
| 605 | Drone1 | team | Drone1 heading to P31 to search for the red truck |
| 606 | Drone4 | team | Drone4 heading to P34 to search for the red truck |
| 609 | Drone1 | team | Drone1 heading to P37 to search for the red truck |
| 617 | Drone1 | team | Drone1 heading to P32 to search for the red truck |
| 619 | Drone3 | team | Drone3 heading to P26 to search for the red truck |
| 621 | Drone4 | team | Drone4 heading to P35 to search for the red truck |
| 627 | Drone2 | team | Drone2 still waiting for confirmation of the red truck at P39 |
| 635 | Drone4 | team | Drone4 heading to P37 to search for the red truck |
| 635 | Drone3 | team | Drone3 heading to P27 to search for the red truck |
| 638 | Drone3 | team | Drone3 heading to P33 to search for the red truck |
| 639 | Drone1 | team | Drone1 heading to P34 to search for the red truck |
| 645 | Drone3 | team | Drone3 heading home |
| 656 | Drone4 | team | Drone4 heading home, search is over |
| 658 | Drone2 | team | Drone2 waiting for clear route home |
| 675 | Drone1 | team | Drone1 heading home, search is over |
| 701 | Drone3 | team | Drone3 finished the mission |
| 729 | Drone4 | team | Drone4 finished the mission |
| 737 | Drone1 | team | Drone1 finished the mission |

## The model's time

Each answer took 0.5 s of mission time (`--think-s`), the drone waiting for it; the asks of drones waiting at once were made together. They waited 156 s in all, across 4 vehicles.

The model was asked 311 times: 2183.2 s in all, median 7.35 s, longest 42.62 s; 1379743 tokens, the largest single choice 9481. The seconds here are the server's, measured; the mission paid the fixed thinking time above.

766 s of the mock's clock.

**Mission: MET** — the red truck found by Drone2 and confirmed by Drone4, every drone's battery above its reserve, nothing touched but the ground, no two drones nearer than 3.8 m in the air, all landed on their pads.
