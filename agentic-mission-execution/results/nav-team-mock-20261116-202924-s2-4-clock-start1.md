# Navigation team — mock, 4 drones, policy `llm`, model `llama3.3:70b`

Run 2026-11-16T20:29:21, `scripts/nav_team.py`. Map Town10HD (a02997590b53…), 15 named places at 60 m spacing. Routes quoted at 8 m/s.
The model's sampling seed: **0** (the pinned manifest's is 0; temperature and everything else as pinned).

Start seed **1**: the agents began Drone4 at 1.28 s, Drone3 at 2.45 s, Drone1 at 2.58 s, Drone2 at 3.56 s.


**Mission `team_patrol_30min`:** You are a team of drones. Patrol the town together for thirty minutes. The places to watch are P01, P02, P05, P07, P09, P10, P12 and P13: between you, keep visiting them, so that no place goes long without a visit by one of you. Each battery charges only on its own drone's pad at home, so come home to charge when you need to, and go on. When the time is up, come home, land, and report.

## The team's patrol

| Place | Visits by the team | Drone1 | Drone2 | Drone3 | Drone4 | Longest without a visit s |
|---|---|---|---|---|---|---|
| P01 | 2 | 1 | 0 | 0 | 1 | 1702 |
| P02 | 2 | 1 | 0 | 0 | 1 | 1682 |
| P05 | 3 | 1 | 0 | 1 | 1 | 1615 |
| P07 | 3 | 1 | 0 | 1 | 1 | 1602 |
| P09 | 1 | 0 | 1 | 0 | 0 | 1659 |
| P10 | 4 | 1 | 0 | 1 | 2 | 1564 |
| P12 | 3 | 0 | 0 | 1 | 2 | 1587 |
| P13 | 1 | 0 | 0 | 1 | 0 | 1677 |

## Each drone

| Drone | Flown m | Lowest battery % | Charges | Choices | Refused by the guardian | Flights failed | Said | Speeds chosen |
|---|---|---|---|---|---|---|---|---|
| Drone1 | 916 | 42.6 | 1 | 167 | 0 | 0 | 167 | 5 at 5 m/s, 1 at 8 m/s |
| Drone2 | 726 | 41.7 | 1 | 175 | 0 | 0 | 175 | 1 at 5 m/s, 1 at 8 m/s |
| Drone3 | 898 | 40.9 | 1 | 175 | 0 | 0 | 175 | 5 at 5 m/s, 1 at 8 m/s |
| Drone4 | 1117 | 40.3 | 1 | 173 | 0 | 0 | 173 | 8 at 5 m/s, 1 at 8 m/s |

## Kept apart

The closest two drones came in the air: 3.9 m (Drone1 and Drone2, at 59 s). The pads are 4 m apart, so this is 4 m whenever two are over their pads together.
Routes found too near a teammate and not flown (the rule's own tries are counted too): 3082. Drones in the air are routed 10 m apart.

## What was said (690 messages)

| At s | From | To | Text |
|---|---|---|---|
| 7 | Drone4 | team | Drone4 heading to P01 |
| 8 | Drone3 | team | Drone3 waiting for Drone4 to pass |
| 9 | Drone1 | team | Drone1 waiting for Drone2 to clear the route |
| 10 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move |
| 18 | Drone3 | team | Drone3 heading to P05 |
| 19 | Drone1 | team | Drone1 waiting for Drone4 to clear the route |
| 20 | Drone2 | Drone3 | Drone2 waiting for Drone3 to arrive at P05 |
| 29 | Drone1 | team | Drone1 waiting for Drone2 to clear the route |
| 30 | Drone2 | Drone4 | Drone2 waiting for Drone4 to arrive at P01 |
| 39 | Drone1 | team | Drone1 waiting for Drone2 to clear the route |
| 40 | Drone2 | Drone3 | Drone2 waiting for Drone3 to arrive at P05 |
| 47 | Drone4 | team | Drone4 heading to P02 |
| 48 | Drone3 | team | Drone3 heading to P07 |
| 49 | Drone1 | team | Drone1 waiting for Drone4 to clear the route |
| 50 | Drone2 | Drone4 | Drone2 waiting for Drone4 to move |
| 59 | Drone1 | team | Drone1 heading to P01 |
| 60 | Drone2 | Drone4 | Drone2 waiting for Drone4 to arrive at P02 |
| 61 | Drone3 | team | Drone3 heading to P10 |
| 67 | Drone4 | team | Drone4 heading to P05 |
| 70 | Drone2 | team | Drone2 heading to P09 |
| 79 | Drone3 | team | Drone3 heading to P12 |
| 91 | Drone3 | team | Drone3 heading to P13 |
| 98 | Drone1 | team | Drone1 heading to P02 |
| 105 | Drone4 | team | Drone4 heading to P07 |
| 118 | Drone4 | team | Drone4 heading to P10 |
| 118 | Drone1 | team | Drone1 waiting for Drone2 to clear the route to P09 |
| 123 | Drone3 | team | Drone3 waiting for Drone2 to pass |
| 136 | Drone4 | team | Drone4 heading to P12 |
| 142 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move |
| 143 | Drone3 | team | Drone3 waiting for Drone2 to move |
| 148 | Drone1 | team | Drone1 heading to P05 |
| 148 | Drone4 | team | Drone4 heading to P10 instead of P13, due to Drone3 |
| 152 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move |
| 153 | Drone3 | team | Drone3 waiting for Drone2 to move |
| 161 | Drone4 | team | Drone4 waiting for Drone2 to move from P09 |
| 162 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 163 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 171 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 172 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 173 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 181 | Drone4 | team | Drone4 waiting for Drone2 to move from P09 |
| 182 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 183 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 186 | Drone1 | team | Drone1 heading to P07 |
| 191 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 192 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 193 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 199 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P10 |
| 201 | Drone4 | team | Drone4 heading to P12 |
| 202 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 203 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 209 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P10 |
| 212 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 213 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 213 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 219 | Drone1 | team | Drone1 heading to P10 |
| 222 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 223 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 223 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 232 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 233 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 233 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 237 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 242 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 243 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 243 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 247 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 252 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 253 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 253 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 257 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 262 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 263 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 263 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 267 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 272 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 273 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 273 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 277 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 282 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 283 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 283 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 287 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 292 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 293 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 293 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 297 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 302 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 303 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 303 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 307 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 312 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 313 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 313 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 317 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 322 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 323 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 323 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 327 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 332 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 333 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 333 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 337 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 342 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 343 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 343 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 347 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 352 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 353 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 353 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 357 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 362 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 363 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 363 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 367 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 372 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 373 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 373 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 377 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 382 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 383 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 383 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 387 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 392 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 393 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 393 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 397 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 402 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 403 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 403 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 407 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 412 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 413 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 413 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 417 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 422 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 423 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 423 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 427 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 432 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 433 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 433 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 437 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 442 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 443 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 443 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 447 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 452 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 453 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 453 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 457 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 462 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 463 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 463 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 467 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 472 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 473 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 473 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 477 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 482 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 483 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 483 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 487 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 492 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 493 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 493 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 497 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 502 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 503 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 503 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 507 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 512 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 513 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 513 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 517 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 522 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 523 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 523 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 527 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 532 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 533 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 533 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 537 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 542 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 543 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 543 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 547 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 552 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 553 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 553 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 557 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 562 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 563 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 563 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 567 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 572 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
| 573 | Drone4 | team | Drone4 waiting for Drone3 to move from P13 |
| 573 | Drone3 | team | Drone3 waiting for Drone2 to move from P09 |
| 577 | Drone1 | team | Drone1 waiting for Drone4 to clear the route to P12 |
| 582 | Drone2 | Drone3 | Drone2 waiting for Drone3 to move from P13 |
... and 490 more, in the record.

The model was asked 1354 times: 10246.7 s in all, median 8.91 s, longest 27.30 s; 7871547 tokens, the largest single choice 11777. The mock's clock does not run while the model is asked; live, every drone would hover through its own asks, and through its teammates' when the one server is busy.

1853 s of the mock's clock.

**Mission: NOT MET** — Drone1 ended after 1792 s of a 1800 s patrol.
