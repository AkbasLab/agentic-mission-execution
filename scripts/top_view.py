#!/usr/bin/env python3
"""The town from above, in a browser: the exported map as a grid, and drones, cars and traffic signals as they are now.

    python scripts/top_view.py                        # then open http://127.0.0.1:8765
    python scripts/top_view.py --offline              # the map only; the simulator is not contacted
    python scripts/top_view.py --carla-port 2100 --airsim-port 41500

A window of its own, outside CARLA. It reads `maps/<Town>.map.json.gz` and, if
it is there, `maps/<Town>.frame.json` (scripts/export_map.py and
scripts/frame_check.py write them). Everything on it can be searched for and
clicked: a drone by its name, a car by its id, make, model or colour, a
traffic light by its id, a parked vehicle (part of the town) by its name.

READS ONLY. Unless --offline is given it asks AirSim where each drone is
(`simGetGroundTruthKinematics`) and CARLA where each vehicle and walker is and
what each traffic light shows and for how long, a few times a second. It
takes no API control and sends no command, so it can be opened and closed
while a flight is running; with no simulator it says so and keeps trying. It
listens on this machine only (127.0.0.1).

It is one more client asking the simulator questions. For a flight that is to
be study data, either leave it closed or note that it was open.

THE MISSION PANEL (2026-11-25). A team mission on the mock -- on this laptop or
on Vega -- writes its record as it goes (`<stem>.progress.jsonl`). The viewer
follows the newest one being written: under `runs/` here, and with --vega (an
SSH key login, read-only: it lists our jobs and reads the record, nothing else)
in the nav-team results folder on Vega. The page shows where it runs, the
mission clock, the drones and cars, and every message between the agents
(`agentic_nav/mission_feed.py`).
"""

from __future__ import annotations

import argparse
import glob
import inspect
import json
import subprocess
import math
import os
import sys
import threading
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO not in sys.path:
    sys.path.insert(0, REPO)

from agentic_nav.frame import Frame  # noqa: E402
from agentic_nav.static_map import digest, find_map, frame_path, load_map  # noqa: E402
from agentic_nav.mission_feed import MissionFeed, compact  # noqa: E402
from agentic_nav.top_view import View, state_payload  # noqa: E402
from agentic_nav.pursuit import COMMAND_FILE, PURSUIT_FILE, write_command  # noqa: E402

PAGE = os.path.join(REPO, "agentic_nav", "top_view.html")
CARVIEW = os.path.join(REPO, "runs", "live", "carview", "latest.jpg")   # written by a live car's camera (car_live.py)


class Poller(threading.Thread):
    """Asks the simulator where everything is, on its own thread; the latest answer is `self.latest`."""

    def __init__(self, view: View, host: str, carla_port: int, airsim_port: int, period_s: float) -> None:
        super().__init__(daemon=True)
        self.view, self.host, self.carla_port, self.airsim_port, self.period_s = view, host, carla_port, airsim_port, period_s
        self.latest = state_payload(view.frame, [], [], {"carla": False, "airsim": False}, time.time(),
                                    view.road_level, ["connecting to the simulator"])
        self._carla = self._airsim = None
        self._retry_at = {"carla": 0.0, "airsim": 0.0}

    def _drones(self) -> list[dict]:
        import airsim
        if self._airsim is None:
            self._airsim = airsim.VehicleClient(ip=self.host, port=self.airsim_port, timeout_value=3)
        out = []
        for name in self._airsim.listVehicles():
            k = self._airsim.simGetGroundTruthKinematics(vehicle_name=name)
            p, v = k.position, k.linear_velocity
            yaw = math.degrees(airsim.to_eularian_angles(k.orientation)[2])
            out.append({"id": name, "ned": (p.x_val, p.y_val, p.z_val), "yaw": yaw,
                        "speed": math.sqrt(v.x_val ** 2 + v.y_val ** 2 + v.z_val ** 2)})
        return out

    def _actors(self) -> tuple[list[dict], list[dict], str]:
        """CARLA's vehicles and walkers, and its traffic lights with what each is showing and for how long."""
        import carla
        if self._carla is None:
            self._carla = carla.Client(self.host, self.carla_port)
            self._carla.set_timeout(3.0)
        world = self._carla.get_world()
        actors, lights = [], []
        for actor in world.get_actors():
            kind = "car" if actor.type_id.startswith("vehicle.") else "walker" if actor.type_id.startswith("walker.") else None
            if kind is not None:
                t, v = actor.get_transform(), actor.get_velocity()
                actors.append({"id": actor.id, "kind": kind, "type": actor.type_id, "attributes": dict(actor.attributes),
                               "x": t.location.x, "y": t.location.y, "z": t.location.z, "yaw": t.rotation.yaw,
                               "speed": math.sqrt(v.x ** 2 + v.y ** 2 + v.z ** 2)})
            elif actor.type_id == "traffic.traffic_light":
                where = actor.get_transform().location
                lights.append({"id": actor.id, "x": where.x, "y": where.y, "state": str(actor.get_state()).split(".")[-1],
                               "elapsed_s": actor.get_elapsed_time(), "frozen": actor.is_frozen(),
                               "durations": {"Green": actor.get_green_time(), "Yellow": actor.get_yellow_time(),
                                             "Red": actor.get_red_time()}})
        return actors, lights, world.get_map().name.split("/")[-1]

    def run(self) -> None:
        while True:
            began = time.time()
            connected, notes, drones, actors, lights = {"carla": False, "airsim": False}, [], [], [], []
            for side in ("airsim", "carla"):
                if began < self._retry_at[side]:
                    continue
                try:
                    if side == "airsim":
                        drones = self._drones()
                    else:
                        actors, lights, loaded = self._actors()
                        if loaded.lower() != self.view.town.name.lower():
                            notes.append(f"the simulator has {loaded} loaded; this map is {self.view.town.name}")
                    connected[side] = True
                except Exception as exc:                         # the simulator is not there, or went away
                    setattr(self, "_" + side, None)
                    self._retry_at[side] = began + 3.0
                    notes.append(f"{side}: not reachable ({type(exc).__name__})")
            if not connected["airsim"] and not connected["carla"]:
                notes = ["the simulator is not running, or not on these ports; trying again every 3 s"]
            self.latest = state_payload(self.view.frame, drones, actors, connected, began, self.view.road_level, notes,
                                        lights)
            time.sleep(max(0.05, self.period_s - (time.time() - began)))


LIVE_S = 180.0            # a record written to within this long ago is a mission still running

# Run on Vega with python3: the newest progress record there (or the one named), from a byte offset, each line cut to
# the fields the panel uses (`compact`), and our jobs. One JSON object per line; the first is the header.
REMOTE = "from __future__ import annotations\nfrom typing import Any\n" + inspect.getsource(compact) + r"""
import glob, json, os, subprocess, sys, time
RECENT = 8
folder, name, offset = sys.argv[1], sys.argv[2], int(sys.argv[3])
files = sorted(glob.glob(os.path.join(folder, "*.progress.jsonl")), key=os.path.getmtime)
path = os.path.join(folder, name) if name != "-" and os.path.exists(os.path.join(folder, name)) else (files[-1] if files else "")
newest = max((os.path.basename(f) for f in files), default=None)   # the latest STARTED: names begin with the start time
recent = [{"name": os.path.basename(f), "age_s": time.time() - os.path.getmtime(f)} for f in files[-RECENT:]][::-1]
jobs = []
try:
    out = subprocess.run(["qstat", "-u", os.environ.get("USER", "")], capture_output=True, text=True, timeout=20).stdout
    for row in out.splitlines():
        cols = row.split()
        if len(cols) >= 10 and cols[0][:1].isdigit():
            jobs.append({"id": cols[0].split(".")[0], "name": cols[3], "state": cols[9]})
    for j in jobs:
        if j["state"] == "R":
            info = subprocess.run(["qstat", "-f", j["id"]], capture_output=True, text=True, timeout=20).stdout
            for line in info.splitlines():
                if "exec_host" in line:
                    j["node"] = line.split("=")[1].strip().split("/")[0]
except Exception:
    pass
if not path:
    print(json.dumps({"file": None, "newest": newest, "recent": recent, "jobs": jobs})); sys.exit(0)
size, mtime = os.path.getsize(path), os.path.getmtime(path)
if offset > size:
    offset = 0
print(json.dumps({"file": os.path.basename(path), "newest": newest, "size": size, "age_s": time.time() - mtime,
                  "recent": recent, "jobs": jobs}))
with open(path, "rb") as f:
    f.seek(offset)
    data = f.read()
end = data.rfind(b"\n") + 1
for line in data[:end].splitlines():
    try:
        print(json.dumps(compact(json.loads(line))))
    except ValueError:
        pass
print(json.dumps({"offset": offset + end}))
"""


class MissionWatcher(threading.Thread):
    """Follows a team mission record being written, here or on Vega; the panel's data is `self.latest`.

    By default (`pin` None) the newest one; the page can PIN one (`select`), from the recent records listed in
    `latest["options"]`, and it is followed until the page picks another or Auto again (2026-11-25)."""

    RECENT = 8

    def __init__(self, source: str, local_runs: str, vega: str | None, key: str | None, vega_dir: str,
                 period_s: float = 3.0, vega_python: str = "python3") -> None:
        super().__init__(daemon=True)
        self.vega_python = vega_python
        self.source, self.local_runs, self.vega, self.key, self.vega_dir = source, local_runs, vega, key, vega_dir
        self.period_s = period_s
        self.feed, self.where, self.file, self.offset = MissionFeed(), None, None, 0
        self.latest: dict = {"source": None, "running": False, "note": "looking for a mission"}
        self.vega_head: dict = {}
        self.pin: tuple[str, str] | None = None                  # ("vega" | "laptop", file) chosen on the page
        self._vega_next = 0.0
        self._lock = threading.Lock()

    # ------------------------------------------------------------ the page's choice
    def select(self, ident: str) -> bool:
        """Follow `ident` ("vega:<file>" or "laptop:<path>"), or the newest ("auto"). False if it is not offered."""
        with self._lock:
            if ident == "auto":
                self.pin = None
            else:
                offered = {o["id"] for o in self.latest.get("options", [])}
                if ident not in offered:
                    return False
                where, name = ident.split(":", 1)
                self.pin = (where, name)
                self._follow(where, name)
            self._vega_next = 0.0                                  # read it now, not in ten seconds
        return True

    def _follow(self, where: str, name: str) -> None:
        if (where, name) != (self.where, self.file):          # a new mission: start its board afresh
            self.feed, self.where, self.file, self.offset = MissionFeed(), where, name, 0

    # ------------------------------------------------------------ the laptop's records
    def _laptop_files(self) -> list[tuple[str, float]]:
        files = glob.glob(os.path.join(self.local_runs, "**", "*.progress.jsonl"), recursive=True)
        now = time.time()
        return sorted(((f, now - os.path.getmtime(f)) for f in files), key=lambda fa: fa[1])[:self.RECENT]

    def _read_laptop(self, path: str) -> None:
        self._follow("laptop", path)
        with open(path, "rb") as f:
            f.seek(self.offset)
            data = f.read()
        end = data.rfind(b"\n") + 1
        for line in data[:end].splitlines():
            self.feed.add(line.decode("utf-8", "replace"))
        self.offset += end

    # ------------------------------------------------------------ Vega's records
    def _ssh(self, name: str, offset: int) -> list[dict]:
        cmd = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15"] + (["-i", self.key] if self.key else []) + \
              [self.vega, self.vega_python, "-", self.vega_dir, name, str(offset)]
        out = subprocess.run(cmd, input=REMOTE, capture_output=True, text=True, timeout=120).stdout
        return [json.loads(x) for x in out.splitlines() if x.startswith("{")]

    def _read_vega(self, pinned: str | None = None) -> None:
        mine = pinned or (os.path.basename(self.file) if self.where == "vega" and self.file else "-")
        lines = self._ssh(mine, self.offset if mine != "-" and self.where == "vega" and self.file == mine else 0)
        if not lines:
            raise RuntimeError("no answer from Vega")
        head = lines[0]
        if pinned is None and head.get("newest") and head["newest"] != mine:   # a newer mission: follow it from its start
            self._follow("vega", head["newest"])
            lines = self._ssh(head["newest"], 0)
            head = lines[0]
        elif head.get("file"):
            self._follow("vega", head["file"])
        self.vega_head = head
        for rec in lines[1:]:
            if set(rec) == {"offset"}:
                self.offset = rec["offset"]
            else:
                self.feed.add(rec)

    def _options(self, local: list[tuple[str, float]]) -> list[dict]:
        out = [{"id": "vega:" + r["name"], "source": "vega", "file": r["name"], "age_s": round(r["age_s"]),
                "running": r["age_s"] < LIVE_S} for r in self.vega_head.get("recent", [])]
        out += [{"id": "laptop:" + path, "source": "laptop", "file": os.path.basename(path), "age_s": round(age),
                 "running": age < LIVE_S} for path, age in local]
        return out

    def _vega_latest(self) -> dict:
        h = self.vega_head
        return {"source": "vega", "running": h.get("age_s", 1e9) < LIVE_S, "file": self.file,
                "updated_s_ago": round(h.get("age_s", 0)), "jobs": h.get("jobs", []), **self.feed.snapshot()}

    def run(self) -> None:
        while True:
            began = time.time()
            try:
                with self._lock:
                    pin = self.pin
                local = self._laptop_files() if self.source in ("auto", "laptop") else []
                if pin and pin[0] == "vega" and self.vega:
                    if began >= self._vega_next:
                        self._vega_next = began + 10.0
                        self._read_vega(pin[1])
                    latest = self._vega_latest()
                elif pin and pin[0] == "laptop":
                    self._read_laptop(pin[1])
                    age = time.time() - os.path.getmtime(pin[1])
                    latest = {"source": "laptop", "running": age < LIVE_S, "file": os.path.basename(pin[1]),
                              "updated_s_ago": round(age), **self.feed.snapshot()}
                else:
                    newest = local[0] if local else None
                    local_live = bool(newest and newest[1] < LIVE_S)
                    use_vega = self.source == "vega" or (self.source == "auto" and self.vega and not local_live)
                    if use_vega and self.vega and began >= self._vega_next:
                        self._vega_next = began + 10.0
                        self._read_vega()
                    if use_vega and self.vega and self.where == "vega":
                        latest = self._vega_latest()
                    elif newest:
                        self._read_laptop(newest[0])
                        latest = {"source": "laptop", "running": local_live, "file": os.path.basename(newest[0]),
                                  "updated_s_ago": round(newest[1]), **self.feed.snapshot()}
                    else:
                        latest = {"source": None, "running": False, "note": "no mission record found"}
                latest["options"] = self._options(local)
                latest["selected"] = "auto" if pin is None else f"{pin[0]}:{pin[1]}"
                self.latest = latest
            except Exception as exc:                                     # Vega unreachable, a file moved: say so
                self.latest = dict(self.latest, note=f"could not read the mission: {type(exc).__name__}: {exc}"[:200])
            time.sleep(max(0.5, self.period_s - (time.time() - began)))


class MapShelf:
    """Every town exported to the maps folder (scripts/export_map.py), each built for the page the first time it is
    asked for and kept. The page picks one; the simulator poller and the mission stay on the town they were started on."""

    def __init__(self, folder: str, cell_m: float, first: View, first_bytes: bytes) -> None:
        self.folder, self.cell_m = folder, cell_m
        self.default = first.town.name
        self._built: dict[str, bytes] = {first.town.name: first_bytes}
        self._lock = threading.Lock()

    def names(self) -> list[str]:
        found = {os.path.basename(p).split(".map.json")[0]
                 for p in glob.glob(os.path.join(self.folder, "*.map.json*"))}
        return sorted(found | set(self._built))

    def payload(self, name: str) -> bytes | None:
        if name not in self.names():
            return None
        with self._lock:
            if name not in self._built:
                path = find_map(self.folder, name)
                view = build(path, frame_path(path), self.cell_m)
                self._built[name] = json.dumps(view.map_payload()).encode("utf-8")
            return self._built[name]


def make_handler(view: View, poller: Poller | None, map_bytes: bytes, watcher: "MissionWatcher | None" = None,
                 shelf: "MapShelf | None" = None):
    offline = state_payload(view.frame, [], [], {"carla": False, "airsim": False}, 0.0, view.road_level,
                            ["offline: started with --offline, the simulator is not contacted"])

    class Handler(BaseHTTPRequestHandler):
        def _send(self, body: bytes, kind: str, status: int = 200) -> None:
            self.send_response(status)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _json(self, data, status: int = 200) -> None:
            self._send(json.dumps(data).encode("utf-8"), "application/json", status)

        def do_GET(self) -> None:                                # noqa: N802 (the base class's name)
            url = urllib.parse.urlparse(self.path)
            if url.path in ("/", "/index.html"):
                with open(PAGE, "rb") as handle:
                    self._send(handle.read(), "text/html; charset=utf-8")
            elif url.path == "/map.json":
                name = (urllib.parse.parse_qs(url.query).get("name") or [None])[0]
                if name is None or shelf is None or name == view.town.name:
                    self._send(map_bytes, "application/json")
                else:
                    body = shelf.payload(name)
                    self._send(body, "application/json") if body is not None else self._json({"error": "no such map"}, 404)
            elif url.path == "/maps.json":
                self._json({"maps": shelf.names() if shelf else [view.town.name], "default": view.town.name,
                            "mission_map": view.town.name})
            elif url.path == "/mission/select":
                ident = (urllib.parse.parse_qs(url.query).get("id") or ["auto"])[0]
                ok = watcher is not None and watcher.select(ident)
                self._json({"ok": ok}, 200 if ok else 404)
            elif url.path == "/mission.json":
                self._json(watcher.latest if watcher is not None else {"source": None, "note": "the mission panel is off"})
            elif url.path == "/carview.json":                      # the car's latest picture: when, how fast
                try:
                    with open(os.path.splitext(CARVIEW)[0] + ".json", encoding="utf-8") as handle:
                        info = json.load(handle)
                    self._json(dict(info, age_s=round(time.time() - info.get("time", 0.0), 1)))
                except (OSError, ValueError):
                    self._json({"age_s": None})
            elif url.path == "/carview.jpg":
                try:
                    with open(CARVIEW, "rb") as handle:
                        self._send(handle.read(), "image/jpeg")
                except OSError:
                    self._json({"error": "no picture from a car"}, 404)
            elif url.path == "/pursuit.json":                       # a live command flight's pursuit, as it goes
                try:
                    with open(PURSUIT_FILE, encoding="utf-8") as handle:
                        info = json.load(handle)
                    self._json(dict(info, age_s=round(time.time() - info.get("time", 0.0), 1)))
                except (OSError, ValueError):
                    self._json({"age_s": None, "quarries": {}})
            elif url.path == "/state.json":
                self._json(dict(offline, time=time.time()) if poller is None else poller.latest)
            else:
                self._json({"error": "not found"}, 404)

        def do_POST(self) -> None:                               # noqa: N802 (the base class's name)
            """LIVE COMMAND (2026-12-11): the one thing this viewer writes -- what the user asks of a flying team, to
            the command file a `nav_team.py --command` flight reads (agentic_nav/pursuit.py). The simulator is still
            only read: the flight, not this viewer, acts on it."""
            if urllib.parse.urlparse(self.path).path != "/command":
                self._json({"error": "not found"}, 404)
                return
            try:
                length = min(int(self.headers.get("Content-Length", "0")), 20000)
                entry = json.loads(self.rfile.read(length).decode("utf-8"))
            except (ValueError, UnicodeDecodeError):
                self._json({"error": "not JSON"}, 400)
                return
            kinds = ("order", "pursue", "drop", "camera")
            if not isinstance(entry, dict) or entry.get("kind") not in kinds:
                self._json({"error": f"kind is one of {list(kinds)}"}, 400)
                return
            keep = {k: entry[k] for k in ("kind", "text", "actor", "looks_like", "type", "target", "camera") if k in entry}
            if isinstance(keep.get("text"), str):
                keep["text"] = keep["text"][:600]
            self._json({"ok": True, "written": write_command(keep, COMMAND_FILE)})

        def log_message(self, *args) -> None:                    # a poll twice a second is not worth a line each
            pass

    return Handler


def build(map_path: str, frame_path: str | None, cell_m: float = 1.0) -> View:
    frame = None
    if frame_path and os.path.isfile(frame_path):
        with open(frame_path, encoding="utf-8") as handle:
            frame = Frame(*json.load(handle)["airsim_zero_on_map"])
    return View(load_map(map_path), frame, digest(map_path), cell_m)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--map", default=find_map(os.path.join(REPO, "maps"), "Town10HD"))
    parser.add_argument("--frame", help="the frame file (default: the map's name with .frame.json)")
    parser.add_argument("--port", type=int, default=8765, help="where the page is served (default 8765)")
    parser.add_argument("--host", default="127.0.0.1", help="where the simulator is (default this machine)")
    parser.add_argument("--carla-port", type=int, default=2000)
    parser.add_argument("--airsim-port", type=int, default=41451)
    parser.add_argument("--period", type=float, default=0.25, help="seconds between looks at the simulator (default 0.25)")
    parser.add_argument("--cell", type=float, default=1.0, help="grid cell size in metres (default 1)")
    parser.add_argument("--offline", action="store_true", help="the map only; no simulator")
    parser.add_argument("--mission", choices=("auto", "laptop", "vega", "off"), default="auto",
                        help="follow a running team mission: on this laptop (runs/), on Vega (--vega), or both (auto)")
    parser.add_argument("--vega", metavar="USER@HOST", help="Vega's SSH login (a key login: --vega-key)")
    parser.add_argument("--vega-key", metavar="PATH", help="the SSH key for --vega")
    parser.add_argument("--vega-dir", default="/scratch/chikhala/auv-runs/nav-team", help="where Vega's team records are")
    parser.add_argument("--vega-python", default="/scratch/chikhala/auv-venv/bin/python",
                        help="a Python 3.9 or newer on Vega (the system's python3 is older)")
    args = parser.parse_args(argv)

    print(f"reading {args.map} ...", flush=True)
    view = build(args.map, args.frame or frame_path(args.map), args.cell)
    map_bytes = json.dumps(view.map_payload()).encode("utf-8")
    print(f"map {view.town.name}: {len(view.town.obstacles())} obstacles, grid {view.grid.shape[0]} x {view.grid.shape[1]}; "
          f"frame {'read' if view.frame else 'NOT FOUND (drones will not be shown)'}", flush=True)
    poller = None
    if not args.offline:
        poller = Poller(view, args.host, args.carla_port, args.airsim_port, args.period)
        poller.start()
    watcher = None
    if args.mission != "off":
        watcher = MissionWatcher(args.mission, os.path.join(REPO, "runs"), args.vega, args.vega_key, args.vega_dir,
                                 vega_python=args.vega_python)
        watcher.start()
    shelf = MapShelf(os.path.dirname(os.path.abspath(args.map)), args.cell, view, map_bytes)
    print(f"maps in {shelf.folder}: {', '.join(shelf.names())}", flush=True)
    server = ThreadingHTTPServer(("127.0.0.1", args.port), make_handler(view, poller, map_bytes, watcher, shelf))
    print(f"top view: http://127.0.0.1:{args.port}   ({'offline' if args.offline else 'reading the simulator, read-only'}; "
          "Ctrl+C here stops only this viewer)", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
