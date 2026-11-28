#!/usr/bin/env python3
"""Tests for the top view: what it is sent, and the small server that sends it.

    python -m unittest discover -s tests -p test_top_view.py

WHY THESE EXIST
---------------
The top view is where a person checks by eye what the drones and cars are
doing, so what it shows must be what is there: the same grid the planner
plans on, the frame the drones fly in, and each thing under a name that stays
its own. These pin the numbers the page is sent (heights in tenths of a metre
above the road, never rounded down; the kind of each cell), that a drone's
AirSim position lands on the map where the frame says, that a car is
described by its make, model and colour and a traffic light by when it
changes, that a vehicle which is part of the town is told apart from one
being driven, and that the server answers with no simulator at all -- it must
never need one to show the map.
"""

import base64
import importlib.util
import json
import math
import os
import sys
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav.frame import Frame  # noqa: E402
from agentic_nav.static_map import FORMAT, FRAME, parse_map  # noqa: E402
from agentic_nav.top_view import (  # noqa: E402
    KINDS, View, colour_name, describe_vehicle, forecast, state_payload, tenths)

_spec = importlib.util.spec_from_file_location("top_view_script", os.path.join(ROOT, "scripts", "top_view.py"))
script = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(script)


def town():
    def thing(label, name, x, y, hx, hy, top, yaw=0.0):
        return {"label": label, "name": name, "center": [x, y, 5.0 + top / 2], "extent": [hx, hy, top / 2],
                "rotation": [0, yaw, 0]}
    return parse_map({"format": FORMAT, "frame": FRAME, "map": "Small",
                      "roads": [[0, 0, 5.0], [100, 0, 5.0], [0, 100, 5.0], [100, 100, 5.0], [50, 50, 5.0]],
                      "objects": [thing("Buildings", "house", 50, 30, 10, 20, 30.0),
                                  thing("Vegetation", "tree", 80, 80, 3, 3, 12.04),
                                  thing("Poles", "pole", 20, 80, 0.2, 0.2, 8.0),
                                  thing("Car", "SM_Tesla_2502_SM_0", 20, 20, 2.4, 1.1, 1.5, yaw=90.0),
                                  thing("Truck", "SM_Truck_SM_0", 30, 20, 3.5, 1.2, 3.0),
                                  thing("Other", "bench", 70, 20, 1, 0.5, 1.0),
                                  thing("Roads", "road", 50, 50, 60, 60, 0.1)]})


def grid_of(payload, key, dtype="<u2"):
    return np.frombuffer(base64.b64decode(payload[key]), dtype=dtype).reshape(payload["nx"], payload["ny"])


class PayloadTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.view = View(town(), Frame(10.0, 20.0, 30.0), "abc123")
        cls.payload = cls.view.map_payload()

    def cell(self, x, y):
        return self.view.grid.cell_of(x, y)

    def test_heights_are_above_the_road_and_never_rounded_down(self):
        self.assertEqual(self.payload["road_level"], 5.0)
        top = grid_of(self.payload, "top")
        self.assertEqual(top[self.cell(50, 30)], 300 + 1)              # 30.0 m above the road
        self.assertEqual(top[self.cell(80, 80)], 121 + 1)              # 12.04 m is sent as 12.1, not 12.0
        self.assertEqual(top[self.cell(5, 5)], 0)                      # nothing there
        self.assertTrue(np.array_equal(tenths(np.array([-math.inf, 4.0, 5.0, 5.01]), 5.0), [0, 1, 1, 2]))

    def test_each_cell_has_the_kind_of_its_tallest_obstacle(self):
        kind = grid_of(self.payload, "kind", "u1")
        self.assertEqual(KINDS[kind[self.cell(50, 30)]], "building")
        self.assertEqual(KINDS[kind[self.cell(80, 80)]], "vegetation")
        self.assertEqual(KINDS[kind[self.cell(20, 80)]], "pole")
        self.assertEqual(KINDS[kind[self.cell(20, 20)]], "parked vehicle")     # still on the map, as its own kind
        self.assertEqual(KINDS[kind[self.cell(70, 20)]], "other")
        self.assertEqual(KINDS[kind[self.cell(5, 5)]], "nothing")              # and the road is not an obstacle
        self.assertEqual((kind != 0).tolist(), (grid_of(self.payload, "top") != 0).tolist())

    def test_the_towns_own_vehicles_are_listed_to_be_found_and_told_apart(self):
        parked = self.payload["parked"]
        self.assertEqual([p["key"] for p in parked], ["parked:SM_Tesla_2502_SM_0", "parked:SM_Truck_SM_0"])
        tesla = parked[0]
        self.assertEqual((tesla["label"], tesla["x"], tesla["y"], tesla["hx"], tesla["hy"], tesla["yaw"], tesla["height_m"]),
                         ("Car", 20.0, 20.0, 2.4, 1.1, 90.0, 1.5))
        self.assertEqual(self.payload["obstacles"], 6)

    def test_what_else_the_page_is_told(self):
        p = self.payload
        self.assertEqual((p["name"], p["sha256"], p["frame"]), ("Small", "abc123", [10.0, 20.0, 30.0]))
        self.assertEqual(len(p["roads"]), 10)
        self.assertEqual(View(town()).map_payload()["frame"], None)
        self.assertNotIn("grown", p)                                   # no flight height on the page: nothing to shade
        json.dumps(p)                                                  # nothing in it that JSON cannot carry


class DescriptionTests(unittest.TestCase):
    def test_a_car_by_make_model_and_colour(self):
        d = describe_vehicle("vehicle.tesla.model3", {"color": "180,10,12", "role_name": "hero", "number_of_wheels": "4"})
        self.assertEqual((d["make"], d["model"], d["colour"], d["colour_name"], d["role"]),
                         ("tesla", "model3", [180, 10, 12], "red", "hero"))
        self.assertEqual(describe_vehicle("vehicle.ford.mustang.gt", {})["model"], "mustang.gt")
        for odd in ({"color": "blue"}, {"color": "1,2"}, {"color": "300,0,0"}, {}):
            d = describe_vehicle("walker.pedestrian.0012", odd)
            self.assertEqual((d["colour"], d["colour_name"], d["make"], d["model"]), (None, "", "pedestrian", "0012"))

    def test_colours_have_plain_names(self):
        cases = {(0, 0, 0): "black", (250, 250, 250): "white", (17, 37, 103): "blue", (220, 30, 30): "red",
                 (120, 120, 125): "grey", (40, 160, 60): "green", (245, 215, 40): "yellow"}
        for rgb, name in cases.items():
            self.assertEqual(colour_name(rgb), name, rgb)

    def test_a_signal_says_when_it_changes_and_to_what(self):
        times = {"Green": 10.0, "Yellow": 3.0, "Red": 20.0}
        self.assertEqual(forecast("Green", 4.0, times, False), {"state": "Green", "seconds_left": 6.0, "next": "Yellow", "frozen": False})
        self.assertEqual(forecast("Yellow", 2.5, times, False)["next"], "Red")
        self.assertEqual(forecast("Red", 19.96, times, False), {"state": "Red", "seconds_left": 0.0, "next": "Green", "frozen": False})
        self.assertEqual(forecast("Red", 25.0, times, False)["seconds_left"], 0.0)             # overdue, never negative
        self.assertEqual(forecast("Red", 4.0, times, True), {"state": "Red", "seconds_left": None, "next": None, "frozen": True})
        self.assertEqual(forecast("Off", 4.0, times, False)["seconds_left"], None)


class StateTests(unittest.TestCase):
    def test_everything_lands_on_the_map_under_a_key_of_its_own(self):
        frame = Frame(-172.197, 183.859, 27.638)
        drones = [{"id": "Drone1", "ned": (8.0, -2.0, 0.0), "yaw": 90.0, "speed": 5.0}]
        actors = [{"id": 7, "kind": "car", "type": "vehicle.tesla.model3", "attributes": {"color": "17,37,103"},
                   "x": 1.0, "y": 2.0, "z": 0.3, "yaw": 10.0, "speed": 3.0},
                  {"id": 9, "kind": "walker", "type": "walker.pedestrian.0003", "attributes": {}, "x": 4.0, "y": 5.0, "z": 1.0}]
        lights = [{"id": 95, "x": 10.0, "y": 11.0, "state": "Green", "elapsed_s": 1.0, "frozen": False,
                   "durations": {"Green": 10.0, "Yellow": 3.0, "Red": 20.0}}]
        s = state_payload(frame, drones, actors, {"carla": True, "airsim": True}, 12.5, 0.0, None, lights)
        d = s["drones"][0]
        self.assertEqual((d["key"], d["x"], d["y"], d["height_m"]), ("drone:Drone1", -164.2, 181.86, 27.64))
        self.assertEqual(d["ned"], [8.0, -2.0, 0.0])
        car, walker = s["actors"]
        self.assertEqual((car["key"], car["make"], car["model"], car["colour_name"], car["height_m"]),
                         ("car:7", "tesla", "model3", "blue", 0.3))
        self.assertEqual((walker["key"], walker["colour"]), ("walker:9", None))
        self.assertEqual(s["lights"], [{"key": "light:95", "id": 95, "x": 10.0, "y": 11.0, "state": "Green",
                                        "seconds_left": 9.0, "next": "Yellow", "frozen": False}])
        self.assertEqual(s["notes"], [])
        self.assertEqual(len({d["key"], car["key"], walker["key"], s["lights"][0]["key"]}), 4)
        json.dumps(s)

    def test_without_a_frame_drones_are_left_out_and_it_says_so(self):
        s = state_payload(None, [{"id": "Drone1", "ned": (0, 0, 0)}], [], {"carla": False, "airsim": True}, 0.0)
        self.assertEqual((s["drones"], s["lights"]), ([], []))
        self.assertIn("frame", s["notes"][0])


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.view = View(town(), Frame(10.0, 20.0, 30.0), "abc123")
        body = json.dumps(cls.view.map_payload()).encode("utf-8")
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), script.make_handler(cls.view, None, body))
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def get(self, path):
        with urllib.request.urlopen(self.base + path, timeout=10) as response:
            return response.status, response.headers["Content-Type"], response.read()

    def test_it_serves_the_page_the_map_and_a_state_with_no_simulator(self):
        status, kind, body = self.get("/")
        self.assertEqual(status, 200)
        self.assertIn("text/html", kind)
        self.assertIn(b"<canvas", body)
        self.assertEqual(json.loads(self.get("/map.json")[2])["name"], "Small")
        state = json.loads(self.get("/state.json")[2])
        self.assertEqual(state["connected"], {"carla": False, "airsim": False})
        self.assertEqual((state["drones"], state["actors"], state["lights"]), ([], [], []))
        self.assertIn("offline", state["notes"][0])

    def test_it_answers_nothing_else(self):
        for gone in ("/route.json?sx=50&sy=2&gx=50&gy=70&h=10", "/nothing", "/../scripts/top_view.py"):
            with self.assertRaises(urllib.error.HTTPError) as caught:
                self.get(gone)
            self.assertEqual(caught.exception.code, 404)

    def test_the_page_never_writes_what_the_simulator_names_as_markup(self):
        with open(os.path.join(ROOT, "agentic_nav", "top_view.html"), encoding="utf-8") as handle:
            page = handle.read()
        self.assertNotIn("innerHTML", page)                # an actor's name is data from the simulator
        self.assertNotIn("http://", page)
        self.assertNotIn("https://", page)                 # nothing fetched from anywhere but this machine
        for gone in ("route.json", "Plan a route", "Flight height"):
            self.assertNotIn(gone, page)                   # route planning and the height slider are not this page's


if __name__ == "__main__":
    unittest.main()
