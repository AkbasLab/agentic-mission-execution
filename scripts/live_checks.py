"""Live checks before a demo (NAV-08, 5.1). One scenario so far: P1, the probe.

P1 asks one question: when a leg is stopped mid-flight, does the drone stop? In the two live command takes of
2026-12-11 a leg stopped by Command's order went on being flown, and the new leg -- planned from where the drone was
when it was stopped -- was flown from somewhere else, into a building (weekly items 87 and 88).

The probe flies Drone1 alone, through the same frozen executor as a live flight (a skill thread with its own
connection, the stop sent on another connection), at 30 m over the pads' end of Town10HD:

  1. take off, climb to 30 m over the pad;
  2. trial "as-live": a planned route toward P05 at 5 m/s, stopped after 4 s exactly as the agent stops one
     (abort, then wait for the skill to end); the drone's position read; a new route home planned from there,
     and flown;
  3. trial "settled": the same, but after the stop it waits until the drone is at rest before reading where it is;
  4. land on the pad.

Its position is read 10 times a second on a connection of its own. For each trial it measures:
  - start_delay_s: from the start of the leg to the first 0.5 m of movement (12-11: 14 s);
  - overrun_m: how far the drone went from where it was stopped, before the new leg began;
  - off_route_m: how far the drone strayed from the new route while flying it;
  - old_route_m: the nearest it came, after the stop, to the stopped route's later waypoints.
A trial passes with overrun_m <= 5 and off_route_m <= 5. The record goes to runs/live-checks/.

    python scripts/live_checks.py P1                 # CarlaAir up, Town10HD, nothing else flying
    python scripts/live_checks.py P1 --sim mock      # the same on the mock (a check of the script itself)

P2 asks it of a whole team flight. P1 passed live on 12-11 (every trial, quiet or busy, stopped early or late), so
the stop itself works; P2 looks for what a team flight adds round it (the agent, the guardian, the periodic asks,
Command's orders). The flight is the rule team -- no model, so no Vega -- flown live with --command, and P2's
orders cut its legs every 20 s, as Command's did:

    python scripts/nav_team.py --sim airsim --drones 2 --cars 1 --car-view none --command --policy rule ...
    python scripts/live_checks.py P2-orders                      # in a second tab, once the drones are up
    python scripts/live_checks.py P2-check <the flight's .jsonl>   # afterwards: every stop, judged

P2-check reads each drone's decisions and its track (every 0.1 s) and, for every leg stopped and replaced, the
greatest distance the drone went from its new leg in the 25 s after (more than 5 m: FAILED), and the nearest it came
to the stopped leg's waypoints not yet reached.
"""
from __future__ import annotations

import argparse
import contextlib
import json
import math
import os
import sys
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)

from agentic_uav.control.action_executor import ActionExecutor  # noqa: E402
from agentic_uav.control.navigation import Waypoint  # noqa: E402
from agentic_uav.control.skills import FollowWaypointsCommand, LandCommand, SkillRunner, TakeOffCommand  # noqa: E402
from agentic_uav.control.static_nav import StaticNav, parse_static_map  # noqa: E402
from agentic_uav.core.models import Position  # noqa: E402
from agentic_uav.experiments.runner import load_toml  # noqa: E402

DRONE = "Drone1"
ALT_M = 30.0
SPEED_MPS = 5.0
STOP_AFTER_S = 4.0
GOAL = (121.6, -59.0)          # P05, as the first leg of the 12-11 take; 30 m up, the way there is open
HOME = (0.0, 0.0)
SAMPLE_S = 0.1
SETTLE_MPS = 0.3
SETTLE_MAX_S = 5.0
LEG_MAX_S = 120.0
PASS_M = 5.0
TRIALS = (                     # name, settled stop?, stopped after s, extra busy connections
    ("as-live", False, STOP_AFTER_S, 0),
    ("settled", True, STOP_AFTER_S, 0),
    ("early", False, 0.3, 0),           # stopped before it moves: on 12-11 the leg had not moved for 14 s
    ("early-busy", False, 0.3, 8),      # the same, with the simulator busy as in a team flight
    ("busy", False, STOP_AFTER_S, 8),
)
WAYPOINT_EVERY_M = 15.0        # the route cut into waypoints this far apart: on 12-11 the legs that went on were
                               # several waypoints long, each flown as its own move


def densify(start: tuple[float, float, float], route: list[tuple[float, float, float]],
            every_m: float = WAYPOINT_EVERY_M) -> list[tuple[float, float, float]]:
    """The same route, with a waypoint at least every `every_m` along each straight piece."""
    out, a = [], start
    for b in route:
        n = max(1, math.ceil(math.dist(a, b) / every_m))
        out += [tuple(a[i] + (b[i] - a[i]) * k / n for i in range(3)) for k in range(1, n + 1)]
        a = b
    return out


def dist_to_polyline(p: tuple[float, float, float], line: list[tuple[float, float, float]]) -> float:
    best = math.inf
    for a, b in zip(line, line[1:]):
        ab = [b[i] - a[i] for i in range(3)]
        n = sum(v * v for v in ab)
        t = 0.0 if n == 0 else max(0.0, min(1.0, sum((p[i] - a[i]) * ab[i] for i in range(3)) / n))
        best = min(best, math.dist(p, [a[i] + t * ab[i] for i in range(3)]))
    return best if len(line) > 1 else math.dist(p, line[0])


class Probe:
    def __init__(self, sim: str, host: str, port: int) -> None:
        manifest = os.path.join(REPO, "configs", "staticmap", "town10hd.toml")
        self.nav = StaticNav(parse_static_map(load_toml(manifest), manifest), traffic=True)
        if sim == "mock":
            from agentic_nav.nav_team_flight import mock_ground
            from agentic_uav.simulator.mock_adapter import MockVehicleAdapter, MockWorld
            world = MockWorld(declared=[DRONE], obstacle_at=self.nav.hit, ground_z=mock_ground(self.nav))
            MockVehicleAdapter(world).place_vehicle(DRONE, Position(0.0, 0.0, world.ground_z))
            self.clock = world.clock
            self.eyes = MockVehicleAdapter(world)
            self.executor = ActionExecutor(SkillRunner(MockVehicleAdapter(world), DRONE, self.clock))
            self.context = self.clock.participate
            self.connect = None
        else:
            from agentic_uav.core.clock import RealClock
            from agentic_uav.simulator.airsim_adapter import AirSimAdapter

            def connect():
                return AirSimAdapter.connect(host, port)
            self.clock = RealClock()
            self.connect = connect
            self.eyes = connect()
            # Exactly as a live flight builds it (nav_team_flight.fly_nav_team_live).
            self.executor = ActionExecutor(SkillRunner(connect(), DRONE, self.clock), self.clock,
                                           abort_via=connect(), connect=connect)
            self.context = contextlib.nullcontext
        self.ground_z = self.eyes.get_pose(DRONE).z
        self.samples: list[list[float]] = []
        self.t0 = self.clock.now()

    def here(self) -> tuple[float, float, float]:
        p = self.eyes.get_pose(DRONE)
        return (p.x, p.y, self.ground_z - p.z)

    def sample(self) -> tuple[float, float, float]:
        xyz = self.here()
        self.samples.append([round(self.clock.now() - self.t0, 2), *(round(v, 2) for v in xyz)])
        return xyz

    def watch(self, seconds: float) -> None:
        end = self.clock.now() + seconds
        while self.clock.now() < end:
            self.sample()
            self.clock.sleep(SAMPLE_S)

    def until_done(self, max_s: float = LEG_MAX_S) -> str:
        end = self.clock.now() + max_s
        while self.executor.busy and self.clock.now() < end:
            self.sample()
            self.clock.sleep(SAMPLE_S)
        latest = self.executor.current()
        return "timeout" if self.executor.busy else (latest.result.status.value if latest.result else "error")

    def fly(self, route: list[tuple[float, float, float]]) -> None:
        self.executor.start(FollowWaypointsCommand(tuple(Waypoint(x, y, a) for x, y, a in route),
                                                   speed_mps=SPEED_MPS))

    def load(self, connections: int):
        """Busy the simulator as a team flight does: `connections` more connections, each reading the drone's
        position 10 times a second (a team flight has an observer, a monitor, a car and a skill thread each)."""
        import threading
        stop = threading.Event()
        if self.connect is None or connections <= 0:
            return stop

        def poll() -> None:
            c = self.connect()
            while not stop.is_set():
                c.get_pose(DRONE)
                time.sleep(SAMPLE_S)
        for _ in range(connections):
            threading.Thread(target=poll, daemon=True).start()
        return stop

    def trial(self, name: str, settle: bool, stop_after_s: float = STOP_AFTER_S, busy: int = 0) -> dict:
        loading = self.load(busy)
        start = self.sample()
        out_route = densify(start, self.nav.route(start, (GOAL[0], GOAL[1], ALT_M), SPEED_MPS)[1:])
        began = self.clock.now()
        first_move = None
        self.fly(out_route)
        while self.clock.now() - began < stop_after_s:
            p = self.sample()
            if first_move is None and math.dist(p[:2], start[:2]) > 0.5:
                first_move = self.clock.now() - began
            self.clock.sleep(SAMPLE_S)
        stopped_at = self.sample()
        stop_t = self.clock.now() - self.t0
        self.executor.abort()                   # as the agent does: abort, then wait for the skill to end
        while self.executor.busy:
            self.sample()
            self.clock.sleep(SAMPLE_S)
        if settle:                              # the settled stop (NAV-08 4.2), done here from outside
            quiet_since, end = None, self.clock.now() + SETTLE_MAX_S
            last = self.sample()
            while self.clock.now() < end:
                self.clock.sleep(SAMPLE_S)
                p = self.sample()
                speed = math.dist(p, last) / SAMPLE_S
                last = p
                quiet_since = (quiet_since or self.clock.now()) if speed < SETTLE_MPS else None
                if quiet_since is not None and self.clock.now() - quiet_since >= 0.5:
                    break
        measured = self.sample()
        new_t = self.clock.now() - self.t0
        back = self.nav.route(measured, (HOME[0], HOME[1], ALT_M), SPEED_MPS)
        self.fly(back[1:])
        status = self.until_done()
        loading.set()
        end_t = self.clock.now() - self.t0
        between = [s[1:] for s in self.samples if stop_t <= s[0] <= new_t]
        during = [s[1:] for s in self.samples if new_t <= s[0] <= end_t]
        later_wps = [w for w in out_route if math.dist(w, start) > math.dist(stopped_at, start) + WAYPOINT_EVERY_M]
        result = {
            "trial": name, "settle": settle, "stop_after_s": stop_after_s, "busy_connections": busy,
            "out_route": [[round(v, 1) for v in w] for w in out_route],
            "start_delay_s": None if first_move is None else round(first_move, 2),
            "stopped_at": [round(v, 2) for v in stopped_at], "measured_at": [round(v, 2) for v in measured],
            "stop_to_new_leg_s": round(new_t - stop_t, 2),
            "overrun_m": round(max((math.dist(p, stopped_at) for p in between), default=0.0), 2),
            "off_route_m": round(max((dist_to_polyline(tuple(p), back) for p in during), default=0.0), 2),
            "old_route_m": round(min((math.dist(p, w) for p in between + during for w in later_wps),
                                     default=math.inf), 2),
            "new_leg": status,
        }
        result["passed"] = result["overrun_m"] <= PASS_M and result["off_route_m"] <= PASS_M
        return result

    def run(self) -> dict:
        record = {"check": "P1", "drone": DRONE, "alt_m": ALT_M, "speed_mps": SPEED_MPS,
                  "stop_after_s": STOP_AFTER_S, "started": time.strftime("%Y-%m-%dT%H:%M:%S"), "trials": []}
        with self.context():
            if self.eyes.has_control(DRONE):    # landed by an earlier probe and still held: hand it back first
                self.eyes.release(DRONE)
            self.executor.start(TakeOffCommand(altitude_m=5.0, speed_mps=2.0))
            record["take_off"] = self.until_done()
            self.fly([(HOME[0], HOME[1], ALT_M)])
            record["climb"] = self.until_done()
            for name, settle, after, busy in TRIALS:
                print(f"trial {name} ...", flush=True)
                result = self.trial(name, settle, after, busy)
                record["trials"].append(result)
                print("  " + json.dumps({k: result[k] for k in ("start_delay_s", "overrun_m", "off_route_m",
                                                               "old_route_m", "new_leg", "passed")}), flush=True)
            self.fly([(HOME[0], HOME[1], ALT_M)])
            self.until_done()
            self.executor.start(LandCommand())
            record["land"] = self.until_done()
            self.eyes.release(DRONE)            # disarmed and handed back: the next probe can take off again
        record["samples"] = self.samples
        return record


def orders(every_s: float, count: int) -> int:
    """P2's Command: an order every `every_s`, `count` times, each one cutting the legs in flight."""
    from agentic_nav.pursuit import write_command
    for i in range(count):
        time.sleep(every_s)
        entry = write_command({"kind": "order", "text": f"Probe order {i + 1} of {count}: carry on with the patrol."})
        print(f"{time.strftime('%H:%M:%S')} order {i + 1} of {count} sent", flush=True)
    return 0


def check(path: str, window_s: float = 25.0) -> int:
    """P2's verdict on a team flight's record: each leg stopped and replaced, and where the drone went after."""
    with open(path, encoding="utf-8") as handle:
        record = json.loads(handle.readline())
    failed, rows = 0, []
    for drone, each in sorted(record["each"].items()):
        trace, track = each.get("trace") or [], each.get("path") or []
        if not trace or not track:
            continue
        # The track is timed from the flight's start, the trace on the clock: the offset that best lays one on
        # the other, from the trace's own positions while the drone moves.
        offsets = []
        for x in trace:
            pos = x["belief"]["self"]["position"]
            moving = math.hypot(*x["belief"]["self"].get("velocity", [0, 0, 0])[:2]) > 1.0
            if moving:
                best = min(track, key=lambda s: math.dist(s[1:4], pos))
                if math.dist(best[1:4], pos) < 1.5:
                    offsets.append(x["at"] - best[0])
        if not offsets:
            continue
        offsets.sort()
        offset = offsets[len(offsets) // 2]
        starts = [x["at"] for x in trace if "started" in x["action"]]
        last_start = None
        for x in trace:
            command = (x.get("decision") or {}).get("command") or {}
            wps = [(w["x"], w["y"], w["altitude_m"]) for w in command.get("waypoints", [])]
            if x["action"].startswith("aborted") and wps:
                # The new leg starts when the model's answer comes (decided_at), 10-15 s after the ask in a model
                # flight; the drone flies its old leg till then, by right. Measured from there, from where it is.
                dec = min(each["decisions"]["log"], key=lambda y: abs(y.get("at", 0.0) - x["at"]))
                t = (dec.get("decided_at") or x["at"]) - offset
                here = tuple(min(track, key=lambda s: abs(s[0] - t))[1:4])
                # Up to the drone's next leg, which flies somewhere else by right.
                nxt = min((a for a in starts if a > x["at"] + 0.01), default=math.inf) - offset
                after = [s for s in track if t <= s[0] <= min(t + window_s, nxt)]
                new_leg = [here] + wps
                off = max((dist_to_polyline(tuple(s[1:4]), new_leg) for s in after), default=0.0)
                old = [w for w in (last_start or []) if math.dist(w, here) > WAYPOINT_EVERY_M
                       and dist_to_polyline(w, new_leg) > PASS_M]          # not also on the new leg
                near_old = min((math.dist(s[1:4], w) for s in after for w in old), default=math.inf)
                bad = off > PASS_M
                failed += bad
                rows.append({"drone": drone, "at_s": round(t, 1), "action": x["action"],
                             "answer_after_s": round(t - (x["at"] - offset), 1),
                             "watched_s": round(min(window_s, nxt - t), 1),
                             "off_new_leg_m": round(off, 1), "nearest_old_waypoint_m": round(near_old, 1),
                             "passed": not bad})
            if wps:
                last_start = wps
    for r in rows:
        print(json.dumps(r))
    print(f"{len(rows)} stops; " + ("PASSED" if not failed else f"FAILED: {failed}"))
    return 1 if failed else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("check", choices=["P1", "P2-orders", "P2-check"])
    parser.add_argument("record", nargs="?", help="P2-check: the team flight's .jsonl")
    parser.add_argument("--every", type=float, default=20.0, help="P2-orders: seconds between orders")
    parser.add_argument("--count", type=int, default=12, help="P2-orders: how many")
    parser.add_argument("--sim", choices=["airsim", "mock"], default="airsim")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=41451)
    args = parser.parse_args(argv)
    if args.check == "P2-orders":
        return orders(args.every, args.count)
    if args.check == "P2-check":
        if not args.record:
            parser.error("P2-check needs the flight's .jsonl")
        return check(args.record)
    record = Probe(args.sim, args.host, args.port).run()
    folder = os.path.join(REPO, "runs", "live-checks")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"{args.check}-{args.sim}-{time.strftime('%Y%m%d-%H%M%S')}.json")
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(record, handle)
    passed = all(t["passed"] for t in record["trials"])
    print(("PASSED" if passed else "FAILED") + f": {path}")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
