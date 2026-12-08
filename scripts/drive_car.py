#!/usr/bin/env python3
"""The live car's first drive (2026-11-29): one CARLA vehicle, driven on our own road route to a place and back.

    python scripts/drive_car.py --to P05                 # from the depot (the road nearest the pads) to P05 and back
    python scripts/drive_car.py --to P05 --speed 5 --one-way
    python scripts/drive_car.py --patrol 300               # the team car's own brain (its rule) patrols for 300 s

Routes keep to each lane's direction (agentic_nav/car_live.LaneGraph, the lanes read from CARLA's map by
scripts/export_lanes.py), and are checked against CARLA's lanes again before driving.

No model and no drones: this checks the body alone (agentic_nav/car_live.py) -- that it holds its lane, slows for
bends, stops for traffic and red lights, and arrives. It prints a line a second (where, speed, how far to go, what
is braking it), then a summary, and removes the car at the end (also on Ctrl+C). CarlaAir must be running.
"""

from __future__ import annotations

import argparse
import math
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav.car import CarAgent, CarCore, CarPolicy, CarRule  # noqa: E402
from agentic_nav.car_live import HeadingRoads, LaneGraph, LiveCarBody  # noqa: E402
from agentic_nav.team import TeamRadio  # noqa: E402
from agentic_nav.nav_mission import load_mission  # noqa: E402
from agentic_nav.places import make_places  # noqa: E402
from agentic_nav.team import team_pads  # noqa: E402
from agentic_uav.control.static_nav import StaticNav, parse_static_map  # noqa: E402
from agentic_uav.core.clock import RealClock  # noqa: E402
from agentic_uav.experiments.runner import load_toml  # noqa: E402

MAP = os.path.join(ROOT, "configs", "staticmap", "town10hd.toml")
MISSION = os.path.join(ROOT, "agentic_nav", "missions", "team_patrol_30min.toml")
CARVIEW_FILE = os.path.join(ROOT, "runs", "live", "carview", "latest.jpg")      # the dashboard's Car view


def wrong_way_share(world, nav, path: list[tuple[float, float]]) -> float:
    """How much of a route (by length) runs against its lane's direction, as CARLA's map has the lanes (read only)."""
    import carla
    amap, against, total = world.get_map(), 0.0, 0.0
    for a, b in zip(path, path[1:]):
        seg = math.dist(a, b)
        if seg < 0.1:
            continue
        mx, my, _ = nav.to_map((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0.0)
        wp = amap.get_waypoint(carla.Location(mx, my, nav.town.ground_near(mx, my)), project_to_road=True)
        lane = math.radians(wp.transform.rotation.yaw)
        mine = math.atan2(b[1] - a[1], b[0] - a[0])
        total += seg
        if math.cos(mine - lane) < 0:
            against += seg
    return against / total if total else 0.0


def leg(body: LiveCarBody, clock: RealClock, path: list[tuple[float, float]], speed: float, label: str,
        timeout_s: float) -> dict:
    body.drive(path, speed)
    began, top, stops, last = clock.now(), 0.0, 0, -1.0
    braked_for = {"traffic": 0.0, "nothing": 0.0}
    while body.driving() and clock.now() - began < timeout_s:
        time.sleep(0.2)
        s = body.state()
        top = max(top, s.speed)
        d = body.driver
        if d is not None and d.blocked_m is not None:
            braked_for["traffic"] += 0.2
        if clock.now() - last >= 1.0:
            last = clock.now()
            left = math.dist((s.x, s.y), path[-1])
            why = f"  traffic {d.blocked_m:.0f} m ahead" if d is not None and d.blocked_m is not None else ""
            print(f"[{clock.now() - began:5.0f} s] {label}: at ({s.x:6.1f}, {s.y:6.1f})  {s.speed * 3.6:4.0f} km/h  "
                  f"{left:5.0f} m to go{why}", flush=True)
    s = body.state()
    return {"leg": label, "arrived": not body.driving(), "s": round(clock.now() - began, 1),
            "top_kmh": round(top * 3.6), "end_off_m": round(math.dist((s.x, s.y), path[-1]), 1),
            "braked_for_traffic_s": round(braked_for["traffic"], 1)}


def patrol(args, nav, places, roads, depot, lane_heading, world) -> int:
    """The team car alone, live: its own core, rule and loop (car.py) driving the real car, on the real clock."""
    mission = load_mission(MISSION)
    clock = RealClock()
    ahead = (depot[0] + 5 * math.cos(lane_heading), depot[1] + 5 * math.sin(lane_heading))
    body = LiveCarBody.spawn(world, nav, depot, ahead, clock, args.blueprint)
    if args.view != "none" or args.frames:
        body.watch(args.view if args.view != "none" else "chase", follow=args.view != "none", frames_dir=args.frames,
                   live_file=CARVIEW_FILE)
    print(f"car spawned at the depot; patrolling {', '.join(mission.targets)} for {args.patrol:g} s by its rule",
          flush=True)
    began = clock.now()

    def said(entry: dict) -> None:
        d = entry.get("decision", {})
        print(f"[{clock.now() - began:5.0f} s] Car1 {entry.get('kind')} {entry.get('tool') or d.get('kind')} "
              f"{entry.get('parameters') or ''}", flush=True)
    radio = TeamRadio(["Car1"], mission.orders, pads={"Car1": depot})
    core = CarCore(mission, places, HeadingRoads(roads, body), depot, "Car1")
    core.join(radio.link("Car1"))
    policy = CarPolicy(core, CarRule(core), None, sink=said)
    agent = CarAgent("Car1", clock, core, policy, body)
    try:
        time.sleep(2.0)
        agent.run(args.patrol)
    except KeyboardInterrupt:
        print("stopped (Ctrl+C)")
    finally:
        body.park()
        time.sleep(0.5)
        knots = list(body.knots)
        body.destroy()
        print("car removed")
    book = core.as_json()
    metres = sum(math.dist(a[1:], b[1:]) for a, b in zip(knots, knots[1:]))
    print(f"patrol: {sum(book['visits'].values())} visits in {clock.now() - began:.0f} s, {metres:.0f} m driven; "
          f"by place: {book['visits']}")
    print("while driving: " + ", ".join(f"{k} {v:.0f} s" for k, v in body.held.items()))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--to", default="P05", help="the place to drive to (default P05)")
    parser.add_argument("--speed", type=float, default=8.0, help="cruise, m/s (5, 8 or 12 as the team's car)")
    parser.add_argument("--one-way", action="store_true")
    parser.add_argument("--blueprint", default="vehicle.tesla.model3")
    parser.add_argument("--timeout", type=float, default=240.0, help="give up on a leg after this many seconds")
    parser.add_argument("--patrol", type=float, metavar="S", help="instead of one drive: the team car's own core, "
                        "rule navigator and loop (agentic_nav/car.py) patrol the mission's places for S seconds")
    parser.add_argument("--view", choices=("chase", "driver", "above", "none"), default="chase",
                        help="the CarlaAir window follows the car: from behind (default), at the wheel, from above")
    parser.add_argument("--frames", metavar="DIR", help="a camera on the car saves a picture a second here")
    parser.add_argument("--wrong-way-ok", action="store_true", help="drive a route against its lanes anyway "
                        "(only on an empty town)")
    args = parser.parse_args(argv)

    import carla
    print("reading the static map and the roads ...", flush=True)
    nav = StaticNav(parse_static_map(load_toml(MAP), MAP))
    places = make_places(nav, load_mission(MISSION).place_spacing_m)
    if args.to not in places:
        print(f"no place {args.to}: {', '.join(sorted(places))}")
        return 2
    roads = LaneGraph(nav)                                     # one way: each lane's direction, from CARLA's map
    pads = team_pads(["Drone1", "Drone2", "Drone3", "Drone4"])
    centre = (sum(p[0] for p in pads.values()) / 4, sum(p[1] for p in pads.values()) / 4)
    start = roads.nearest(centre)
    depot = roads.points[start]
    lane_heading = math.radians(roads.lanes[start]["yaw"])
    goal = (places[args.to].x, places[args.to].y)
    out, out_m = roads.route(depot, goal, lane_heading)
    print(f"depot {depot} -> {args.to} {goal}: {out_m:.0f} m of road, keeping to the lanes", flush=True)

    client = carla.Client("127.0.0.1", 2000)
    client.set_timeout(20.0)
    world = client.get_world()
    clock = RealClock()
    if args.patrol:
        return patrol(args, nav, places, roads, depot, lane_heading, world)
    share = wrong_way_share(world, nav, out)
    print(f"the route runs against its lane's direction for {100 * share:.0f} % of its length", flush=True)
    if share > 0.05 and not args.wrong_way_ok:
        print("NOT DRIVEN: this route would run against a lane's traffic (the lanes file may be out of date: "
              "scripts/export_lanes.py). --wrong-way-ok drives it anyway, only on an empty town.")
        return 3
    ahead = (depot[0] + 5 * math.cos(lane_heading), depot[1] + 5 * math.sin(lane_heading))
    body = LiveCarBody.spawn(world, nav, depot, ahead, clock, args.blueprint)   # facing its lane's way
    if args.view != "none" or args.frames:
        body.watch(args.view if args.view != "none" else "chase", follow=args.view != "none", frames_dir=args.frames,
                   live_file=CARVIEW_FILE)
    print(f"car spawned at the depot ({args.blueprint}, wheelbase {body.wheelbase:.2f} m, "
          f"steering up to {math.degrees(body.max_steer):.0f} deg)", flush=True)
    results = []
    try:
        time.sleep(2.0)                                         # let it settle on its wheels
        results.append(leg(body, clock, out, args.speed, f"to {args.to}", args.timeout))
        if not args.one_way:
            back, back_m = roads.route(body.where(), depot, body.state().yaw)
            print(f"{args.to} -> depot: {back_m:.0f} m of road", flush=True)
            results.append(leg(body, clock, back, args.speed, "back to the depot", args.timeout))
    except KeyboardInterrupt:
        print("stopped (Ctrl+C)")
    finally:
        body.park()
        time.sleep(0.5)
        body.destroy()
        print("car removed")
    for r in results:
        print(f"{r['leg']}: {'ARRIVED' if r['arrived'] else 'NOT ARRIVED'} in {r['s']} s, top {r['top_kmh']} km/h, "
              f"ended {r['end_off_m']} m from the point, braked for traffic {r['braked_for_traffic_s']} s")
    return 0 if results and all(r["arrived"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
