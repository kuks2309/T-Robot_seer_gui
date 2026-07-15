#!/usr/bin/env python3
"""Offscreen tests for seer_gui: smap parsing, transforms, SIL data loading."""

import json
import math
import os
import tempfile
import time
import unittest
from unittest import mock

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt5.QtWidgets import QApplication

from seer_core import client as seer
from seer_sim import SimRobot, SimServer
import seer_gui


def _grant_control(obj):
    """Stand in for the user pressing Seize Control.

    The GUI now refuses to command a robot it has not seized (the robot only
    enforces its lock when someone holds it, so this is our own policy). Tests
    that drive the robot therefore have to hold control, exactly like a user.

    This really seizes it (4005) rather than just flipping the flag: the ~5 s
    1060 poll is authoritative and would otherwise reset the flag back to
    False. The queue is FIFO, so the seize is handled before any command the
    test enqueues afterwards.
    """
    worker = getattr(obj, "worker", obj)
    worker.request_seize_control()            # 4005 -- not itself gated
    worker._has_control = True                # ...and before the first poll
    if hasattr(obj, "have_control"):          # MainWindow
        obj.have_control = True
        obj._apply_control_gate()
    return obj


_app = QApplication.instance() or QApplication([])


def _quiet(*_a, **_k):
    pass


class ParseSmapTest(unittest.TestCase):
    def test_parse_sim_smap(self):
        robot = SimRobot(log=_quiet)
        smap = robot.handle(seer.API_DOWNLOAD_MAP, {"map_name": "sim_map"})
        points, curves, stations, graph = seer_gui.parse_smap(smap)
        self.assertGreater(len(points), 100)              # wall point cloud
        self.assertEqual(len(curves), len(robot.stations))
        self.assertEqual({s["id"] for s in stations}, set(robot.stations))
        self.assertTrue(graph)                            # edges present

    def test_parse_defensive_on_garbage(self):
        points, curves, stations, graph = seer_gui.parse_smap(
            {"normalPosList": [{"x": 1}, "junk", {"x": 0, "y": 0}],
             "advancedPointList": [{"noName": True}, 3],
             "advancedCurveList": [{"startPos": {}}, None]})
        self.assertEqual(points, [(1, 0.0), (0, 0)])  # missing coord -> 0.0
        self.assertEqual(curves, [])
        self.assertEqual(stations, [])
        self.assertEqual(graph, {})

    def test_edit_param_writeback(self):
        path = os.path.join(os.path.dirname(__file__), "maps",
                            "Foil_A082.model.json")
        if not os.path.exists(path):
            self.skipTest("real model file not present")
        with open(path, encoding="utf-8") as f:
            model = json.load(f)
        # edit a laser yaw and a chassis width; both must reflect in the model
        self.assertTrue(seer_gui._set_model_param(model, "laser", 0, "yaw", "-90"))
        self.assertAlmostEqual(seer_gui.lidar_from_model(model)[0]["yaw"], -90.0)
        self.assertTrue(seer_gui._set_model_param(model, "chassis", 0,
                                                "width", "1.6"))
        self.assertAlmostEqual(seer_gui.chassis_geometry(model)["width"], 1.6)
        # unknown key fails cleanly
        self.assertFalse(seer_gui._set_model_param(model, "chassis", 0,
                                                 "nope", "1"))

    def test_wheels_from_model_real(self):
        path = os.path.join(os.path.dirname(__file__), "maps",
                            "Foil_A082.model.json")
        if not os.path.exists(path):
            self.skipTest("real model file not present")
        with open(path, encoding="utf-8") as f:
            model = json.load(f)
        wheels = seer_gui.wheels_from_model(model)
        names = {w["name"] for w in wheels}
        self.assertEqual(names, {"FrontWalk", "RearWalk",
                                 "FrontSteer", "RearSteer"})
        front = next(w for w in wheels if w["name"] == "FrontWalk")
        rear = next(w for w in wheels if w["name"] == "RearWalk")
        self.assertAlmostEqual(front["x"], 0.6039, places=4)
        self.assertAlmostEqual(rear["x"], -0.5961, places=4)

    def test_wheel_edit_writes_back(self):
        path = os.path.join(os.path.dirname(__file__), "maps",
                            "Foil_A082.model.json")
        if not os.path.exists(path):
            self.skipTest("real model file not present")
        with open(path, encoding="utf-8") as f:
            model = json.load(f)
        # move FrontWalk (motor device 0) and confirm it reflects in the model
        self.assertTrue(seer_gui._set_model_param(model, "motor", 0, "x", "0.75"))
        front = next(w for w in seer_gui.wheels_from_model(model)
                     if w["name"] == "FrontWalk")
        self.assertAlmostEqual(front["x"], 0.75, places=6)

    def test_chassis_geometry_real_model(self):
        path = os.path.join(os.path.dirname(__file__), "maps",
                            "Foil_A082.model.json")
        if not os.path.exists(path):
            self.skipTest("real model file not present")
        with open(path, encoding="utf-8") as f:
            model = json.load(f)
        g = seer_gui.chassis_geometry(model)
        self.assertAlmostEqual(g["width"], 1.4, places=6)
        self.assertAlmostEqual(g["head"], 1.0, places=6)
        self.assertAlmostEqual(g["tail"], 1.0, places=6)
        self.assertAlmostEqual(g["rot_radius"], math.hypot(1.0, 0.7), places=6)

    def test_parse_real_smap_zero_omission(self):
        """Real robot map (260709_test.smap): zero-valued fields are omitted."""
        path = os.path.join(os.path.dirname(__file__), "maps",
                            "260709_test.smap")
        if not os.path.exists(path):
            self.skipTest("real smap not present")
        with open(path, encoding="utf-8") as f:
            m = json.load(f)
        points, curves, stations, graph = seer_gui.parse_smap(m)
        self.assertEqual(len(points), 19744)
        self.assertEqual(len(curves), 12)
        by_id = {s["id"]: s for s in stations}
        self.assertEqual(set(by_id), {"LM1", "LM2", "LM3", "LM4", "LM5", "LM6"})
        self.assertEqual((by_id["LM1"]["x"], by_id["LM1"]["y"]), (0.0, 0.0))
        self.assertEqual((by_id["LM2"]["x"], by_id["LM2"]["y"]), (5, 0.0))
        self.assertAlmostEqual(by_id["LM5"]["r"], -1.5707963, places=5)
        # graph preview: LM2 -> LM5 must route through LM3
        self.assertEqual(seer_gui.preview_route(graph, "LM2", "LM5"),
                         ["LM2", "LM3", "LM5"])


class LaserTransformTest(unittest.TestCase):
    def test_beam_to_world(self):
        # robot at origin facing +x; a beam straight ahead (angle 0, dist 2)
        pts = seer_gui.laser_world_points(
            (0.0, 0.0, 0.0),
            [{"beams": [{"angle": 0, "dist": 2.0, "valid": True}],
              "install_info": {"x": 0.0, "y": 0.0, "yaw": 0.0}}])
        self.assertEqual(len(pts), 1)
        self.assertAlmostEqual(pts[0][0], 2.0, places=6)
        self.assertAlmostEqual(pts[0][1], 0.0, places=6)
        self.assertEqual(pts[0][2], 0)          # lidar index for colouring

    def test_points_tagged_by_lidar_index(self):
        pts = seer_gui.laser_world_points(
            (0.0, 0.0, 0.0),
            [{"beams": [{"angle": 0, "dist": 1.0, "valid": True}]},
             {"beams": [{"angle": 0, "dist": 1.0, "valid": True}]}])
        self.assertEqual([p[2] for p in pts], [0, 1])   # front=0, rear=1

    def test_robot_rotation_and_pose_applied(self):
        # robot at (1,1) facing +y (90 deg); beam ahead dist 2 -> (1, 3)
        pts = seer_gui.laser_world_points(
            (1.0, 1.0, math.pi / 2),
            [{"beams": [{"angle": 0, "dist": 2.0, "valid": True}]}])
        self.assertAlmostEqual(pts[0][0], 1.0, places=6)
        self.assertAlmostEqual(pts[0][1], 3.0, places=6)

    def test_invalid_beams_skipped(self):
        pts = seer_gui.laser_world_points(
            (0, 0, 0),
            [{"beams": [{"angle": 0, "dist": 2.0, "valid": False},
                        {"angle": 0, "valid": True}]}])  # missing dist
        self.assertEqual(pts, [])

    def test_install_yaw_is_degrees(self):
        # install yaw is in degrees; a 90deg-mounted laser turns a forward
        # beam (angle 0, dist 2) into +y at the mount offset
        pts = seer_gui.laser_world_points(
            (0.0, 0.0, 0.0),
            [{"install_info": {"x": 0.0, "y": 0.0, "yaw": 90.0},
              "beams": [{"angle": 0, "dist": 2.0, "valid": True}]}])
        self.assertAlmostEqual(pts[0][0], 0.0, places=6)
        self.assertAlmostEqual(pts[0][1], 2.0, places=6)

    def test_upside_mirrors_scan(self):
        # upside-down laser: a +90deg beam should mirror to -y instead of +y
        up = seer_gui.laser_world_points(
            (0, 0, 0),
            [{"install_info": {"upside": True},
              "beams": [{"angle": 90, "dist": 2.0, "valid": True}]}])
        self.assertAlmostEqual(up[0][1], -2.0, places=6)
        down = seer_gui.laser_world_points(
            (0, 0, 0),
            [{"install_info": {"upside": False},
              "beams": [{"angle": 90, "dist": 2.0, "valid": True}]}])
        self.assertAlmostEqual(down[0][1], 2.0, places=6)

    def test_no_return_beams_skipped(self):
        # dist <= 0 and dist at/over max_range are dropped (empty rays)
        pts = seer_gui.laser_world_points(
            (0, 0, 0),
            [{"device_info": {"max_range": 20},
              "beams": [{"angle": 0, "dist": 0.0, "valid": True},
                        {"angle": 10, "dist": 20.0, "valid": True},
                        {"angle": 20, "dist": 3.0, "valid": True}]}])
        self.assertEqual(len(pts), 1)   # only the 3.0 m hit remains


class MapViewTest(unittest.TestCase):
    def setUp(self):
        self.view = seer_gui.MapView()
        self.view.resize(800, 600)
        self.view.set_map({"points": [(-1.0, -1.0), (3.0, 3.0)],
                           "curves": [],
                           "stations": [{"id": "LM1", "type": "LocationMark",
                                         "x": 0.0, "y": 0.0, "r": 0.0}]})

    def test_w2s_s2w_roundtrip(self):
        for wx, wy in ((0.0, 0.0), (2.5, -1.0), (-0.3, 1.7)):
            px, py = self.view.w2s(wx, wy)
            bx, by = self.view.s2w(px, py)
            self.assertAlmostEqual(bx, wx, places=6)
            self.assertAlmostEqual(by, wy, places=6)

    def test_station_hit_test(self):
        px, py = self.view.w2s(0.0, 0.0)
        self.assertEqual(self.view.station_at(px + 3, py - 3)["id"], "LM1")
        self.assertIsNone(self.view.station_at(px + 100, py))

    def test_resize_keeps_user_zoom(self):
        # user zooms in, then a layout change resizes the view (e.g. the edit
        # panel appearing) -> the zoom must NOT reset back to fit
        self.view._scale *= 4.0
        zoomed = self.view._scale
        self.view.resizeEvent(None)         # a resize after the first fit
        self.assertAlmostEqual(self.view._scale, zoomed)

    def test_explicit_set_map_still_refits(self):
        # loading a fresh robot map (refit=True) should re-fit regardless
        self.view._scale = 999.0
        self.view.set_map({"points": [(-2.0, -2.0), (2.0, 2.0)],
                           "curves": [], "stations": []}, refit=True)
        self.assertNotAlmostEqual(self.view._scale, 999.0)


class ModelViewClickTest(unittest.TestCase):
    """Clicking a drawn element on the Model view emits element_clicked."""

    def setUp(self):
        self.view = seer_gui.ModelView()
        self.view.resize(400, 400)
        self.view.set_model(
            {"head": 1.0, "tail": 1.0, "width": 1.4, "height": 0.5,
             "rot_radius": 1.22},
            [{"name": "Front", "x": 0.4, "y": -0.25, "yaw": -45.0,
              "minAngle": -130, "maxAngle": 130},
             {"name": "RearL", "x": -0.4, "y": 0.25, "yaw": 135.0,
              "minAngle": -130, "maxAngle": 130}],
            [{"name": "FrontWalk", "x": 0.3, "y": 0.0, "yaw": 0.0},
             {"name": "RearWalk", "x": -0.3, "y": 0.0, "yaw": 0.0}])
        self.got = []
        self.view.element_clicked.connect(lambda k, i: self.got.append((k, i)))

    def _click(self, rx, ry):
        from PyQt5.QtGui import QMouseEvent
        from PyQt5.QtCore import Qt, QPoint, QEvent
        to_s = self.view._transform()[-1]
        sx, sy = to_s(rx, ry)
        self.got.clear()
        self.view.mousePressEvent(QMouseEvent(
            QEvent.MouseButtonPress, QPoint(int(sx), int(sy)),
            Qt.LeftButton, Qt.LeftButton, Qt.NoModifier))
        return self.got[0] if self.got else None

    def test_click_chassis_center(self):
        self.assertEqual(self._click(0.0, 0.3), ("chassis", 0))

    def test_click_wheels(self):
        self.assertEqual(self._click(0.3, 0.0), ("wheel", 0))
        self.assertEqual(self._click(-0.3, 0.0), ("wheel", 1))

    def test_click_laser_fan_selects_laser(self):
        # somewhere in the front laser's fan (outside the body) selects it
        hit = None
        for rx in [i * 0.1 for i in range(-15, 16)]:
            for ry in [j * 0.1 for j in range(-15, 16)]:
                if self._click(rx, ry) == ("laser", 0):
                    hit = (rx, ry)
                    break
            if hit:
                break
        self.assertIsNotNone(hit, "front laser fan not clickable anywhere")


class ModelTabClickTest(unittest.TestCase):
    """A view click routes to the matching device-list row."""

    def test_view_click_selects_tree_row(self):
        tab = seer_gui.ModelTab()
        tab._lasers = [{"name": "Front"}, {"name": "RearL"}]
        # dev_idx as wheels_from_model() emits it — _on_select reads it to
        # address the motor device on write-back
        tab._wheels = [{"name": "FrontWalk", "dev_idx": 0},
                       {"name": "RearWalk", "dev_idx": 1}]
        tab._geom = {"head": 1.0, "tail": 1.0, "width": 1.4}
        tab._rebuild_tree()
        tab._on_view_click("laser", 1)
        self.assertEqual(tab.tree.currentRow(), 2)          # 1 + idx
        tab._on_view_click("wheel", 0)
        self.assertEqual(tab.tree.currentRow(), 3)          # 1 + n_laser + idx
        tab._on_view_click("chassis", 0)
        self.assertEqual(tab.tree.currentRow(), 0)

    def test_panels_have_fixed_width(self):
        # fixed widths keep the centre model view from rescaling when the
        # selection changes the property panel's longest label
        tab = seer_gui.ModelTab()
        self.assertEqual(tab.prop_box.minimumWidth(),
                         tab.prop_box.maximumWidth())
        self.assertEqual(tab.tree.minimumWidth(), tab.tree.maximumWidth())


class WorkerSilTest(unittest.TestCase):
    """RobotWorker against the simulator: map + pose + click-to-goto."""

    def setUp(self):
        self.robot = SimRobot(speed=50.0, reloc_time=0.05, log=_quiet)
        self.server = SimServer(self.robot, ports={
            "status": 0, "control": 0, "nav": 0, "config": 0}).start()

    def tearDown(self):
        self.server.close()

    def test_worker_loads_map_and_navigates(self):
        got = {"map": None, "pose": None, "done": None, "path": None}
        worker = seer_gui.RobotWorker("127.0.0.1", ports=self.server.bound,
                                    poll=0.02)
        _grant_control(worker)
        worker.map_loaded.connect(lambda d: got.__setitem__("map", d))
        worker.pose.connect(lambda x, y, a, s: got.__setitem__("pose", (x, y)))
        worker.nav_path.connect(
            lambda p: got.__setitem__("path", p) if p else None)
        worker.nav_status.connect(
            lambda s, t: got.__setitem__("done", t)
            if s == seer.TASK_COMPLETED and t else None)
        worker.start()

        deadline = time.monotonic() + 5
        while time.monotonic() < deadline and got["map"] is None:
            _app.processEvents()
            time.sleep(0.01)
        self.assertIsNotNone(got["map"], "map_loaded not emitted")
        self.assertEqual(got["map"]["name"], "sim_map")
        self.assertEqual({s["id"] for s in got["map"]["stations"]},
                         set(self.robot.stations))
        self.assertGreater(len(got["map"]["points"]), 100)
        self.assertTrue(got["map"]["graph"])          # edges for routing

        worker.request_goto("LM3")
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline and got["done"] != "LM3":
            _app.processEvents()
            time.sleep(0.01)
        self.assertEqual(got["done"], "LM3", "navigation did not complete")
        self.assertIsNotNone(got["pose"])
        # the live route highlight came from the robot's reported path (1020)
        self.assertTrue(got["path"], "nav_path (route highlight) never emitted")
        self.assertIn("LM3", got["path"])

        worker.stop()
        worker.wait(2000)


class TaskChainSilTest(unittest.TestCase):
    """Designated path (3066) through a real map's nodes, in exact order."""

    def setUp(self):
        path = os.path.join(os.path.dirname(__file__), "maps",
                            "260709_test.smap")
        if not os.path.exists(path):
            self.skipTest("real smap not present")
        with open(path, encoding="utf-8") as f:
            smap = json.load(f)
        self.robot = SimRobot(smap=smap, speed=50.0, reloc_time=0.05,
                              log=_quiet)
        self.server = SimServer(self.robot, ports={
            "status": 0, "control": 0, "nav": 0, "config": 0}).start()
        self.client = seer.RobokitClient("127.0.0.1", ports=self.server.bound)
        seer.POLL_INTERVAL = 0.02

    def tearDown(self):
        self.client.close()
        self.server.close()

    def test_designated_path_follows_exact_order(self):
        self.robot.at_station = "LM2"
        passed = []
        self.robot.log = lambda m: passed.append(m.split()[-1]) \
            if "passed" in m else None
        resp = self.client.goto_list(["LM2", "LM3", "LM5", "LM6"],
                                     timeout=10, log=_quiet)
        self.assertEqual(resp["task_status"], seer.TASK_COMPLETED)
        # visited the chosen nodes in the given order
        self.assertEqual([n for n in passed if n in
                          ("LM3", "LM5", "LM6")], ["LM3", "LM5", "LM6"])

    def test_jump_rejected(self):
        self.robot.at_station = "LM2"
        # LM2 -> LM5 is a jump (not directly connected) -> FAILED
        with self.assertRaises(seer.RobokitError):
            self.client.goto_list(["LM2", "LM5"], timeout=5, log=_quiet)

    def test_duration_makes_robot_dwell_before_completing(self):
        # speed=50 m/s makes the move near-instant; a 400 ms duration must
        # still hold the task RUNNING for at least that long before COMPLETED.
        self.robot.at_station = "LM2"
        t0 = time.monotonic()
        resp = self.client.goto_list(["LM2", "LM3"],
                                     per_options=[{"duration": 400}],
                                     timeout=10, log=_quiet)
        elapsed = time.monotonic() - t0
        self.assertEqual(resp["task_status"], seer.TASK_COMPLETED)
        self.assertGreaterEqual(elapsed, 0.35, "dwell was not honored")


class ControlEstopSilTest(unittest.TestCase):
    """Seize/release control (4005/4006/1060), soft e-stop (6004/1012),
    and relocation (2002 x/y/angle) against the simulator."""

    def setUp(self):
        self.robot = SimRobot(speed=50.0, reloc_time=0.05, log=_quiet)
        self.server = SimServer(self.robot, ports={
            "status": 0, "control": 0, "nav": 0, "config": 0,
            "other": 0}).start()
        self.client = seer.RobokitClient("127.0.0.1", ports=self.server.bound)
        seer.POLL_INTERVAL = 0.02

    def tearDown(self):
        self.client.close()
        self.server.close()

    def test_seize_and_release_control(self):
        self.assertFalse(self.client.control_owner()["locked"])
        self.client.seize_control("jsy-ui")
        owner = self.client.control_owner()
        self.assertTrue(owner["locked"])
        self.assertEqual(owner["nick_name"], "jsy-ui")
        self.client.release_control()
        self.assertFalse(self.client.control_owner()["locked"])

    def test_soft_estop_halts_and_recovers(self):
        self.client.call("nav", seer.API_GOTARGET,
                         {"id": "LM3", "source_id": "SELF_POSITION",
                          "task_id": "t"})
        time.sleep(0.05)
        self.client.soft_estop(True)
        self.assertEqual(self.client.call("status", seer.API_NAV_STATUS)
                         ["task_status"], seer.TASK_CANCELED)
        self.assertTrue(self.client.estop_status()["soft_emc"])
        # new nav rejected while estopped
        self.client.call("nav", seer.API_GOTARGET,
                         {"id": "LM2", "source_id": "SELF_POSITION",
                          "task_id": "t2"})
        self.assertEqual(self.client.call("status", seer.API_NAV_STATUS)
                         ["task_status"], seer.TASK_FAILED)
        # recover -> can move again
        self.client.soft_estop(False)
        self.assertFalse(self.client.estop_status()["soft_emc"])
        self.client.goto("LM2", timeout=5, log=_quiet)

    def test_relocation_sets_pose(self):
        self.client.call("control", seer.API_RELOC,
                         {"x": 3.0, "y": 1.5, "angle": 1.5707963})
        loc = self.client.call("status", 1004)
        self.assertAlmostEqual(loc["x"], 3.0, places=5)
        self.assertAlmostEqual(loc["y"], 1.5, places=5)

    def test_robot_info_and_model(self):
        info = self.client.robot_info()
        self.assertEqual(info["model"], "SIM-100")
        self.assertIn("vehicle_id", info)
        model = self.client.robot_model()
        self.assertIn("deviceTypes", model)

    def test_model_geometry_and_apply(self):
        model = self.client.robot_model()
        geom = seer_gui.chassis_geometry(model)
        self.assertAlmostEqual(geom["width"], 0.6, places=6)
        self.assertAlmostEqual(geom["head"], 0.45, places=6)
        self.assertIn("rot_radius", geom)
        self.assertGreater(geom["rot_radius"], 0.0)
        # apply (4200) succeeds
        self.assertEqual(self.client.upload_model(model).get("ret_code", 0), 0)

    def test_reconnect_recovers_after_drop(self):
        # a broken socket must not wedge the client: reconnect() drops it and
        # the next call opens a fresh connection
        self.client.robot_info()
        self.client.reconnect()
        self.assertEqual(self.client.robot_info()["model"], "SIM-100")

    def test_call_drops_socket_on_error(self):
        # force a transport error, then a normal call must still work
        self.client._conn("status").close()   # break the cached socket
        try:
            self.client.robot_info()
        except (seer.RobokitError, OSError):
            pass                                # first call may fail
        # socket was dropped; a fresh one is opened and works
        self.assertEqual(self.client.robot_info()["model"], "SIM-100")


class WorkerMapPushPullTest(unittest.TestCase):
    """RobotWorker pull_map (4011 -> file) and push_map (file -> 4010)."""

    def setUp(self):
        self.robot = SimRobot(speed=50.0, reloc_time=0.05, log=_quiet)
        self.server = SimServer(self.robot, ports={
            "status": 0, "control": 0, "nav": 0, "config": 0}).start()
        self.tmp = os.path.join(
            os.environ.get("TMPDIR", "/tmp"), "T-Robot_seer_gui_pull_test.smap")

    def tearDown(self):
        self.server.close()
        if os.path.exists(self.tmp):
            os.remove(self.tmp)

    def _start_worker(self):
        logs = []
        worker = seer_gui.RobotWorker("127.0.0.1", ports=self.server.bound,
                                    poll=0.02)
        _grant_control(worker)
        worker.log_line.connect(lambda s: logs.append(s))
        worker.start()
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline and not any("map loaded" in x
                                                      for x in logs):
            _app.processEvents(); time.sleep(0.01)
        return worker, logs

    def test_pull_map_writes_file(self):
        worker, logs = self._start_worker()
        worker.request_pull_map(self.tmp)
        # poll until the file is fully written (valid JSON), not just created
        saved = None
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline and saved is None:
            _app.processEvents(); time.sleep(0.01)
            if os.path.exists(self.tmp):
                try:
                    with open(self.tmp, encoding="utf-8") as f:
                        saved = json.load(f)
                except (ValueError, OSError):
                    saved = None
        self.assertIsNotNone(saved, "pulled map file not written")
        self.assertIn("advancedPointList", saved)
        worker.stop(); worker.wait(2000)

    def test_pull_map_reflects_on_screen(self):
        # pulling must also redraw the map (emit map_loaded), not just save
        worker, _logs = self._start_worker()
        got = []
        worker.map_loaded.connect(lambda d: got.append(d))
        worker.request_pull_map(self.tmp)
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline and not got:
            _app.processEvents(); time.sleep(0.01)
        self.assertTrue(got, "pull did not emit map_loaded (no screen refresh)")
        self.assertIn("raw", got[-1])
        self.assertIn("stations", got[-1])
        worker.stop(); worker.wait(2000)

    def test_push_map_uploads_and_stores(self):
        worker, logs = self._start_worker()
        pushed = {
            "mapName": "worker_pushed",
            "advancedPointList": [
                {"instanceName": "QA", "pos": {"x": 0.0, "y": 0.0}},
                {"instanceName": "QB", "pos": {"x": 5.0, "y": 0.0}}],
            "advancedCurveList": [
                {"startPos": {"instanceName": "QA"},
                 "endPos": {"instanceName": "QB"}}],
        }
        worker.request_push_map(pushed)
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline and \
                self.robot.map_name != "worker_pushed":
            _app.processEvents(); time.sleep(0.01)
        self.assertEqual(self.robot.map_name, "worker_pushed")
        self.assertEqual(set(self.robot.stations), {"QA", "QB"})
        worker.stop(); worker.wait(2000)


class WorkerControlLogTest(unittest.TestCase):
    """RobotWorker: seize control command and the log signal."""

    def setUp(self):
        self.robot = SimRobot(speed=50.0, reloc_time=0.05, log=_quiet)
        self.server = SimServer(self.robot, ports={
            "status": 0, "control": 0, "nav": 0, "config": 0,
            "other": 0}).start()

    def tearDown(self):
        self.server.close()

    def test_worker_seizes_control_and_logs(self):
        logs = []
        control = {"v": None}
        worker = seer_gui.RobotWorker("127.0.0.1", ports=self.server.bound,
                                    poll=0.02, nick_name="jsy-ui")
        _grant_control(worker)
        worker.log_line.connect(lambda s: logs.append(s))
        worker.control.connect(lambda c: control.__setitem__("v", c))
        worker.start()
        # wait for connection/map
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline and not any("map loaded" in x
                                                      for x in logs):
            _app.processEvents(); time.sleep(0.01)
        worker.request_seize_control()
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline and not (
                self.robot.locked and any("seize control" in x for x in logs)):
            _app.processEvents(); time.sleep(0.01)
        self.assertTrue(self.robot.locked)
        self.assertEqual(self.robot.owner, "jsy-ui")
        self.assertTrue(any("seize control" in x for x in logs),
                        "seize not logged")
        worker.stop(); worker.wait(2000)


class MapPushPullSilTest(unittest.TestCase):
    """Map push (4010) / pull (4011) round-trip against the simulator."""

    def setUp(self):
        self.robot = SimRobot(speed=50.0, reloc_time=0.05, log=_quiet)
        self.server = SimServer(self.robot, ports={
            "status": 0, "control": 0, "nav": 0, "config": 0}).start()
        self.client = seer.RobokitClient("127.0.0.1", ports=self.server.bound)

    def tearDown(self):
        self.client.close()
        self.server.close()

    def _sample_map(self):
        return {
            "mapName": "pushed_map",
            "advancedPointList": [
                {"instanceName": "PA", "pos": {"x": 1.0, "y": 2.0}},
                {"instanceName": "PB", "pos": {"x": 3.0, "y": 4.0}},
            ],
            "advancedCurveList": [
                {"startPos": {"instanceName": "PA"},
                 "endPos": {"instanceName": "PB"}},
            ],
        }

    def test_push_then_pull_round_trips(self):
        smap = self._sample_map()
        resp = self.client.upload_map(smap)
        self.assertEqual(resp.get("ret_code", 0), 0)
        # the pushed map becomes the robot's current map (1300)
        self.assertEqual(self.client.loaded_map()["current_map"], "pushed_map")
        # and a download (4011) returns exactly what we pushed
        back = self.client.download_map("pushed_map")
        self.assertEqual(back["advancedPointList"], smap["advancedPointList"])
        # stations (1301) now reflect the pushed nodes
        names = {s["id"] for s in self.client.stations()}
        self.assertEqual(names, {"PA", "PB"})

    def test_push_rejects_non_object(self):
        with self.assertRaises(seer.RobokitError):
            self.client.upload_map("not-a-map")


class SlamSilTest(unittest.TestCase):
    """SLAM mapping (6100 start / 6101 end / 1025 status+resultmap)."""

    def setUp(self):
        self.robot = SimRobot(speed=50.0, reloc_time=0.05, log=_quiet)
        self.server = SimServer(self.robot, ports={
            "status": 0, "control": 0, "nav": 0, "config": 0,
            "other": 0}).start()
        self.client = seer.RobokitClient("127.0.0.1", ports=self.server.bound)

    def tearDown(self):
        self.client.close()
        self.server.close()

    def test_loc_reports_localization_confidence(self):
        # 1004 carries a [0,1] confidence -- the "map quality" readout
        loc = self.client.call("status", 1004)
        self.assertIn("confidence", loc)
        self.assertTrue(0.0 <= loc["confidence"] <= 1.0)
        # high once relocated
        self.robot.reloc_status = seer.RELOC_SUCCESS
        self.robot._reloc_done_at = 0.0
        self.assertGreater(self.client.call("status", 1004)["confidence"], 0.9)

    def test_start_status_end_returns_map(self):
        self.assertEqual(self.client.slam_status()["slam_status"], 0)
        self.assertEqual(self.client.start_slam(slam_type=1).get("ret_code"), 0)
        self.assertEqual(self.client.slam_status()["slam_status"], 1)
        # extra RoboShop params must not break the call
        self.assertEqual(self.client.start_slam(
            slam_type=1, params={"resolution": 0.02}).get("ret_code"), 0)
        end = self.client.end_slam()
        self.assertEqual(end.get("ret_code"), 0)
        self.assertEqual(self.client.slam_status()["slam_status"], 0)
        # after ending, the built map is available via 1025
        st = self.client.slam_status(return_resultmap=True)
        self.assertIn("resultmap", st)
        self.assertIn("advancedPointList", st["resultmap"])


class SlamWorkerTest(unittest.TestCase):
    """RobotWorker mapping commands emit slam status and the built map."""

    def setUp(self):
        self.robot = SimRobot(speed=50.0, reloc_time=0.05, log=_quiet)
        self.server = SimServer(self.robot, ports={
            "status": 0, "control": 0, "nav": 0, "config": 0,
            "other": 0}).start()

    def tearDown(self):
        self.server.close()

    def test_worker_mapping_flow_emits_scanned_map(self):
        got = {"slam": None, "map": None}
        logs = []
        worker = seer_gui.RobotWorker("127.0.0.1", ports=self.server.bound,
                                    poll=0.02)
        _grant_control(worker)
        worker.log_line.connect(lambda s: logs.append(s))
        worker.slam.connect(lambda s: got.__setitem__("slam", s))
        worker.map_scanned.connect(lambda m: got.__setitem__("map", m))
        worker.start()
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline and not any("map loaded" in x
                                                      for x in logs):
            _app.processEvents(); time.sleep(0.01)
        worker.request_start_mapping(slam_type=1, params={"resolution": 0.02})
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline and got["slam"] != 1:
            _app.processEvents(); time.sleep(0.01)
        self.assertEqual(got["slam"], 1, "slam start not reported")
        worker.request_stop_mapping()
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline and got["map"] is None:
            _app.processEvents(); time.sleep(0.01)
        self.assertIsNotNone(got["map"], "scanned map never emitted")
        self.assertIn("advancedPointList", got["map"])
        worker.stop(); worker.wait(2000)


class SimRoutingTest(unittest.TestCase):
    """The sim plans from the robot's ACTUAL position (like the real robot):
    off the route it returns to the nearest node first, no diagonal cutting."""

    def _robot(self):
        from seer_sim import SimRobot
        return SimRobot(stations={"A": (0.0, 0.0), "B": (10.0, 0.0),
                                  "C": (20.0, 0.0)}, speed=50.0, log=_quiet)

    def test_goto_off_node_returns_to_nearest_first(self):
        r = self._robot()
        r.x, r.y = 10.0, 3.0          # jogged off the line, nearest to B
        r.at_station = "A"            # stale current_station
        r.handle(seer.API_GOTARGET, {"id": "C"})
        # first waypoint is the nearest node B (return to route), not straight C
        self.assertEqual(r._route[0], "B")

    def test_goto_on_node_skips_zero_leg(self):
        r = self._robot()
        r.x, r.y = 0.0, 0.0           # exactly on A
        r.at_station = "A"
        r.handle(seer.API_GOTARGET, {"id": "B"})
        # already on A -> first leg is straight to B, no zero-length A leg
        self.assertEqual(r._route[0], "B")

    def test_jog_updates_current_station_to_nearest(self):
        r = self._robot()
        r.at_station = "A"
        r.handle(seer.API_OPEN_LOOP, {"vx": 0.0, "vy": 0.0, "w": 0.0})
        r.x, r.y = 19.0, 0.0          # drove near C
        r.handle(seer.API_STOP_MOTION, {})
        self.assertEqual(r.at_station, "C")


class JogSilTest(unittest.TestCase):
    """Open-loop jog (2010/2000) against the simulator."""

    def setUp(self):
        self.robot = SimRobot(speed=50.0, reloc_time=0.05, log=_quiet)
        self.server = SimServer(self.robot, ports={
            "status": 0, "control": 0, "nav": 0, "config": 0}).start()
        self.client = seer.RobokitClient("127.0.0.1", ports=self.server.bound)

    def tearDown(self):
        self.client.close()
        self.server.close()

    def test_open_loop_moves_forward_then_stops(self):
        self.robot.x, self.robot.y, self.robot.angle = 0.0, 0.0, 0.0
        # a forward jog with a short duration; integrate by polling loc a bit
        self.assertEqual(self.client.open_loop(vx=0.5, duration=1000)
                         .get("ret_code", 0), 0)
        x_before = self.client.call("status", 1004)["x"]
        time.sleep(0.15)
        x_after = self.client.call("status", 1004)["x"]
        self.assertGreater(x_after, x_before, "jog did not move the robot +x")
        self.client.stop_motion()
        x_stop = self.client.call("status", 1004)["x"]
        time.sleep(0.1)
        self.assertAlmostEqual(self.client.call("status", 1004)["x"], x_stop,
                               places=3)

    def test_open_loop_cancels_navigation(self):
        # start a nav task, then a jog must cancel it
        self.robot.at_station = "LM2" if "LM2" in self.robot.stations \
            else list(self.robot.stations)[0]
        target = [s for s in self.robot.stations
                  if s != self.robot.at_station][0]
        self.robot.task_status = seer.TASK_RUNNING
        self.client.open_loop(vx=0.2, duration=500)
        self.assertEqual(self.robot.task_status, seer.TASK_CANCELED)


class JogKeyboardGuardTest(unittest.TestCase):
    """Keyboard jog is handled by the map view, so it fires ONLY when the map
    itself has focus (never a text field or another tab) and Jog mode is on."""

    def setUp(self):
        self.robot = SimRobot(speed=50.0, reloc_time=0.05, log=_quiet)
        self.server = SimServer(self.robot, ports={
            "status": 0, "control": 0, "nav": 0, "config": 0}).start()
        self.win = seer_gui.MainWindow("127.0.0.1", ports=self.server.bound)
        _grant_control(self.win)
        self.view = self.win.map_tab.view

    def tearDown(self):
        self.win.worker.stop()
        self.win.worker.wait(2000)
        self.server.close()

    def _key(self, kind, key):
        from PyQt5.QtGui import QKeyEvent
        from PyQt5.QtCore import QEvent, Qt
        ev = QKeyEvent(kind, key, Qt.NoModifier)
        (self.view.keyPressEvent if kind == QEvent.KeyPress
         else self.view.keyReleaseEvent)(ev)

    def _press_w(self):
        from PyQt5.QtCore import QEvent, Qt
        self._key(QEvent.KeyPress, Qt.Key_W)

    def _release_w(self):
        from PyQt5.QtCore import QEvent, Qt
        self._key(QEvent.KeyRelease, Qt.Key_W)

    def test_jog_key_drives_when_enabled(self):
        self.win.map_tab.jog_mode.setChecked(True)
        self.win.worker._jog = None
        self._press_w()
        self.assertEqual(self.win.worker._jog, (0.2, 0.0, 0.0))

    def test_release_stops_jog(self):
        self.win.map_tab.jog_mode.setChecked(True)
        self._press_w()
        self._release_w()
        self.assertEqual(self.win.worker._jog, "stop")

    def test_jog_key_blocked_when_disabled(self):
        self.win.map_tab.jog_mode.setChecked(False)
        self.win.worker._jog = None
        self._press_w()
        self.assertIsNone(self.win.worker._jog, "jog fired while mode was off")

    def test_focus_out_stops_jog(self):
        # clicking away / switching tab drops the map's focus -> must halt
        from PyQt5.QtGui import QFocusEvent
        from PyQt5.QtCore import QEvent
        self.win.map_tab.jog_mode.setChecked(True)
        self._press_w()
        self.view.focusOutEvent(QFocusEvent(QEvent.FocusOut))
        self.assertEqual(self.win.worker._jog, "stop")

    def test_focus_out_while_idle_does_not_stop(self):
        # no jog running -> focus-out must NOT queue a redundant 2000 stop
        # (this was spamming "jog stop (2000)" into the log)
        from PyQt5.QtGui import QFocusEvent
        from PyQt5.QtCore import QEvent
        self.win.map_tab.jog_mode.setChecked(True)
        self.win.worker._jog = None            # idle, nothing held
        self.view.focusOutEvent(QFocusEvent(QEvent.FocusOut))
        self.assertIsNone(self.win.worker._jog)

    def test_non_jog_key_ignored(self):
        self.win.map_tab.jog_mode.setChecked(True)
        self.win.worker._jog = None
        from PyQt5.QtCore import QEvent, Qt
        self._key(QEvent.KeyPress, Qt.Key_P)   # not a jog key
        self.assertIsNone(self.win.worker._jog)


class _FakeWorker:
    """Captures request_goto_list args instead of hitting the network."""

    def __init__(self):
        self.sent = None
        self.pushed = None
        self.free_goto = None
        self.goto = None

    def request_goto_list(self, segments, loop=False, count=0):
        self.sent = (segments, loop, count)

    def request_cancel(self):
        pass

    def request_push_map(self, smap):
        self.pushed = smap

    def request_free_goto(self, x, y, r, speed=None, wspeed=None):
        self.free_goto = (x, y, r, speed, wspeed)

    def request_goto(self, target, speed=None, wspeed=None):
        self.goto = (target, speed, wspeed)

    def set_jog(self, *a):
        pass

    def stop_jog(self):
        pass

    def set_laser(self, *a):
        pass


class SmapEditorModelTest(unittest.TestCase):
    """Pure smap edit helpers: add / move / delete / toggle path."""

    def _map(self):
        s = {"advancedPointList": [], "advancedCurveList": [],
             "normalPosList": []}
        seer_gui.smap_add_station(s, "LM1", 0.0, 0.0)
        seer_gui.smap_add_station(s, "LM2", 5.0, 0.0)
        return s

    def test_names_and_next(self):
        s = self._map()
        self.assertEqual(seer_gui.smap_station_names(s), ["LM1", "LM2"])
        self.assertEqual(seer_gui.smap_next_name(s), "LM3")

    def test_toggle_edge_is_bidirectional(self):
        s = self._map()
        self.assertTrue(seer_gui.smap_toggle_edge(s, "LM1", "LM2"))
        self.assertTrue(seer_gui.smap_has_edge(s, "LM1", "LM2"))
        self.assertTrue(seer_gui.smap_has_edge(s, "LM2", "LM1"))
        self.assertFalse(seer_gui.smap_toggle_edge(s, "LM2", "LM1"))  # removes
        self.assertFalse(seer_gui.smap_has_edge(s, "LM1", "LM2"))

    def test_move_drags_edge_endpoints(self):
        s = self._map()
        seer_gui.smap_toggle_edge(s, "LM1", "LM2")
        seer_gui.smap_move_station(s, "LM2", 7.0, 1.0)
        ends = [c["endPos"]["pos"] for c in s["advancedCurveList"]
                if c["endPos"]["instanceName"] == "LM2"]
        self.assertEqual(ends[0], {"x": 7.0, "y": 1.0})

    def test_delete_removes_node_and_edges(self):
        s = self._map()
        seer_gui.smap_toggle_edge(s, "LM1", "LM2")
        seer_gui.smap_delete_station(s, "LM2")
        self.assertEqual(seer_gui.smap_station_names(s), ["LM1"])
        self.assertEqual(s["advancedCurveList"], [])

    def test_rename_updates_edges(self):
        s = self._map()
        seer_gui.smap_toggle_edge(s, "LM1", "LM2")
        self.assertTrue(seer_gui.smap_rename_station(s, "LM2", "DOCK"))
        self.assertIn("DOCK", seer_gui.smap_station_names(s))
        self.assertTrue(seer_gui.smap_has_edge(s, "LM1", "DOCK"))
        self.assertTrue(seer_gui.smap_has_edge(s, "DOCK", "LM1"))

    def test_station_angle_and_props(self):
        s = self._map()
        self.assertTrue(seer_gui.smap_set_station_dir(s, "LM1", 1.57))
        self.assertAlmostEqual(seer_gui._smap_station(s, "LM1")["dir"], 1.57)

    def test_edge_props_per_direction(self):
        s = self._map()
        seer_gui.smap_toggle_edge(s, "LM1", "LM2")
        # both directions exist and each carries its own default properties
        self.assertEqual([p for p in seer_gui.smap_edge_pairs(s)], [("LM1", "LM2")])
        keys = [k for k, _t, _v in seer_gui.smap_edge_props(s, "LM1", "LM2")]
        self.assertEqual(keys, ["direction", "movestyle", "maxspeed"])
        # editing one direction does not touch the other
        self.assertTrue(seer_gui.smap_set_edge_prop(s, "LM1", "LM2",
                                                  "maxspeed", "0.8"))
        fwd = dict((k, v) for k, _t, v in seer_gui.smap_edge_props(s, "LM1", "LM2"))
        rev = dict((k, v) for k, _t, v in seer_gui.smap_edge_props(s, "LM2", "LM1"))
        self.assertAlmostEqual(fwd["maxspeed"], 0.8)
        self.assertAlmostEqual(rev["maxspeed"], 0.0)

    def test_edge_length(self):
        s = self._map()
        self.assertAlmostEqual(seer_gui.smap_edge_length(s, "LM1", "LM2"), 5.0)


class MapLoadFileTest(unittest.TestCase):
    """Load Map opens a local .smap and displays it (no robot upload)."""

    def _tab(self):
        return seer_gui.MapTab(_FakeWorker(),
                               {"graph": {}, "station": "", "mapview": None})

    def test_load_local_smap_emits_map_without_push(self):
        import tempfile
        tab = self._tab()
        raw = {"header": {"mapName": "local_test"},
               "advancedPointList": [], "advancedCurveList": [],
               "normalPosList": []}
        seer_gui.smap_add_station(raw, "LM1", 0.0, 0.0)
        seer_gui.smap_add_station(raw, "LM2", 5.0, 0.0)
        seer_gui.smap_toggle_edge(raw, "LM1", "LM2")
        path = os.path.join(tempfile.gettempdir(), "seer_load_test.smap")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(raw, f)
        got = []
        tab.local_map_loaded.connect(lambda d: got.append(d))
        try:
            with mock.patch("PyQt5.QtWidgets.QFileDialog.getOpenFileName",
                            return_value=(path, "")):
                tab._load_map_file()
        finally:
            os.remove(path)
        self.assertTrue(got, "no local_map_loaded emitted")
        d = got[-1]
        self.assertEqual(d["name"], "local_test")
        self.assertEqual([s["id"] for s in d["stations"]], ["LM1", "LM2"])
        self.assertIn("raw", d)
        self.assertIsNone(tab.worker.pushed)     # never uploaded to the robot

    def test_load_cancel_is_noop(self):
        tab = self._tab()
        got = []
        tab.local_map_loaded.connect(lambda d: got.append(d))
        with mock.patch("PyQt5.QtWidgets.QFileDialog.getOpenFileName",
                        return_value=("", "")):
            tab._load_map_file()
        self.assertFalse(got)


class EstopClearsJogTest(unittest.TestCase):
    """E-STOP must also kill a held jog: no 2010 re-sends after the 6004.

    Previously request_estop() only cleared the command queue, so a key held
    down kept the worker's _jog tuple alive and the loop kept re-sending 2010
    right after the estop -- the robot only stopped because the firmware
    rejected it. The drop/disconnect path already did _jog = None; the estop
    path did not.
    """

    def setUp(self):
        self.robot = SimRobot(speed=50.0, reloc_time=0.05, log=_quiet)
        self.server = SimServer(self.robot, ports={
            "status": 0, "control": 0, "nav": 0, "config": 0,
            "other": 0}).start()
        self.win = seer_gui.MainWindow("127.0.0.1", ports=self.server.bound)
        _grant_control(self.win)

    def tearDown(self):
        self.win.worker.stop()
        self.win.worker.wait(2000)
        self.server.close()

    def test_engaging_estop_clears_held_jog(self):
        w = self.win.worker
        w.set_jog(0.2, 0.0, 0.0)                 # key held down
        self.assertIsInstance(w._jog, tuple)
        w.request_estop(True)
        self.assertIsNone(w._jog, "estop left a held jog armed -> 2010 spam")

    def test_releasing_estop_does_not_clear_jog(self):
        w = self.win.worker
        w.set_jog(0.2, 0.0, 0.0)
        w.request_estop(False)                   # release only guards on `on`
        self.assertIsInstance(w._jog, tuple)

    def test_estop_button_disarms_jog_mode(self):
        # UI side: while estopped a re-pressed key must not re-arm the jog
        self.win.map_tab.jog_mode.setChecked(True)
        self.win._toggle_estop()                 # press EMERGENCY STOP
        self.assertTrue(self.win.estop_on)
        self.assertFalse(self.win.map_tab.jog_mode.isChecked())
        self.assertIsNone(self.win.worker._jog)


class ControlGateTest(unittest.TestCase):
    """We refuse to command a robot we have not seized.

    The robot only enforces its lock when SOMEONE holds it -- an unlocked
    robot lets anyone drive -- so this gate is our own policy. It lives in the
    worker, not just on the buttons, because keyboard jog and map clicks would
    otherwise slip past a disabled button.
    """

    def setUp(self):
        self.robot = SimRobot(speed=50.0, reloc_time=0.05, log=_quiet)
        self.server = SimServer(self.robot, ports={
            "status": 0, "control": 0, "nav": 0, "config": 0,
            "other": 0}).start()
        self.win = seer_gui.MainWindow("127.0.0.1", ports=self.server.bound)
        # deliberately NOT granting control here

    def tearDown(self):
        self.win.worker.stop()
        self.win.worker.wait(2000)
        self.server.close()

    def _drain(self, seconds=1.0):
        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            _app.processEvents()
            time.sleep(0.02)

    def test_motion_command_not_sent_without_control(self):
        # _pos_now() is the live pose; robot.x/y only commit on leg completion
        w = self.win.worker
        self.assertFalse(w._has_control)
        start = self.robot._pos_now()
        w.request_goto("LM3", 0.5, None)
        self._drain(1.2)
        self.assertEqual(self.robot._pos_now(), start,
                         "goto was sent without control")
        self.assertNotEqual(self.robot.task_status, seer.TASK_RUNNING)

    def test_jog_not_sent_without_control(self):
        w = self.win.worker
        w.set_jog(0.2, 0.0, 0.0)
        self._drain(0.8)
        self.assertIsNone(w._jog, "jog stayed armed without control")

    def test_command_allowed_after_seizing(self):
        w = self.win.worker
        w.request_seize_control()
        self._drain(0.8)
        self.assertTrue(w._has_control, "seize did not open the gate")
        start = self.robot._pos_now()
        w.request_goto("LM3", 0.5, None)
        self._drain(1.2)
        self.assertNotEqual(self.robot._pos_now(), start,
                            "goto was still blocked after seizing")
        self.assertEqual(self.robot.task_status, seer.TASK_RUNNING)

    def test_estop_is_never_gated(self):
        # stopping is always the safe direction; the UI confirms instead
        self.assertNotIn("estop", seer_gui.RobotWorker.NEEDS_CONTROL)
        self.assertTrue(seer_gui.RobotWorker._estop_needs_control(False))   # release
        self.assertFalse(seer_gui.RobotWorker._estop_needs_control(True))   # engage

    def test_estop_engage_without_control_asks_first(self):
        with mock.patch.object(seer_gui.QMessageBox, "question",
                               return_value=seer_gui.QMessageBox.No) as q:
            self.win._toggle_estop()
        self.assertEqual(q.call_count, 1)          # confirmed, not silent
        self.assertFalse(self.win.estop_on)        # declined -> not engaged

    def test_estop_release_without_control_refused(self):
        self.win.estop_on = True                   # someone stopped it
        self.win._toggle_estop()                   # try to release
        self.assertTrue(self.win.estop_on,
                        "released the e-stop without control")

    def test_command_buttons_disabled_without_control(self):
        m = self.win.map_tab
        for b in (m.nav_path, m.nav_free, m.jog_mode, m.reloc_mode,
                  m.push_map, m.map_start, self.win.btn_pause,
                  self.win.btn_cancel):
            self.assertFalse(b.isEnabled(), "%s usable without control" % b)
        self.assertTrue(m.pull_map.isEnabled())    # read-only: always allowed
        self.assertTrue(m.load_map.isEnabled())
        self.assertTrue(self.win.btn_estop.isEnabled())   # never disabled


class SigintShutdownTest(unittest.TestCase):
    """Ctrl+C must close the window (-> closeEvent -> worker.stop())."""

    def test_sigint_handler_closes_window(self):
        import signal as _signal

        class _Win:
            closed = False

            def close(self):
                self.closed = True

        win = _Win()
        prev = _signal.getsignal(_signal.SIGINT)
        try:
            # QTimer needs a real QObject parent; patch it out for this check
            with mock.patch.object(seer_gui, "QTimer"):
                seer_gui.install_sigint(win)
            handler = _signal.getsignal(_signal.SIGINT)
            self.assertTrue(callable(handler))
            self.assertIsNot(handler, prev)          # our handler is installed
            handler(_signal.SIGINT, None)            # simulate Ctrl+C
            self.assertTrue(win.closed)              # -> window closed
        finally:
            _signal.signal(_signal.SIGINT, prev)     # restore for other tests

    def test_timer_started_so_python_can_run(self):
        # without a periodic timer the handler would never fire under Qt's loop
        win = seer_gui.QWidget()
        prev = __import__("signal").getsignal(__import__("signal").SIGINT)
        try:
            tick = seer_gui.install_sigint(win)
            self.assertTrue(tick.isActive())
            self.assertGreater(tick.interval(), 0)
        finally:
            __import__("signal").signal(
                __import__("signal").SIGINT, prev)


class FreeNavWarnOnceTest(unittest.TestCase):
    """Free Nav warns once per app session, then proceeds silently."""

    def _tab(self):
        tab = seer_gui.MapTab(_FakeWorker(),
                              {"graph": {}, "station": "", "mapview": None})
        raw = {"advancedPointList": [], "advancedCurveList": [],
               "normalPosList": []}
        seer_gui.smap_add_station(raw, "LM1", 1.0, 2.0)
        tab.set_raw_smap(raw)
        tab.view.set_map({"points": [], "curves": [],
                          "stations": [{"id": "LM1", "type": "LocationMark",
                                        "x": 1.0, "y": 2.0, "r": 0.0}]})
        tab.nav_free.setChecked(True)
        return tab

    def test_free_nav_warns_once_then_proceeds(self):
        tab = self._tab()
        with mock.patch.object(seer_gui.QMessageBox, "warning",
                               return_value=seer_gui.QMessageBox.Yes) as warn:
            tab._on_click("LM1")
            tab._on_click("LM1")
            tab._on_click("LM1")
        self.assertEqual(warn.call_count, 1)             # warned only once
        self.assertIsNotNone(tab.worker.free_goto)

    def test_declined_warning_does_not_move_and_re_warns(self):
        tab = self._tab()
        with mock.patch.object(seer_gui.QMessageBox, "warning",
                               return_value=seer_gui.QMessageBox.No):
            tab._on_click("LM1")
        self.assertIsNone(tab.worker.free_goto)          # declined -> no move
        # not acknowledged yet -> the warning appears again next time
        with mock.patch.object(seer_gui.QMessageBox, "warning",
                               return_value=seer_gui.QMessageBox.Yes) as warn:
            tab._on_click("LM1")
        self.assertEqual(warn.call_count, 1)
        self.assertIsNotNone(tab.worker.free_goto)


class RelocateToggleTest(unittest.TestCase):
    """Relocate is a colored toggle button; one gesture disarms it."""

    def _tab(self):
        return seer_gui.MapTab(_FakeWorker(),
                               {"graph": {}, "station": "", "mapview": None})

    def test_reloc_is_checkable_colored_button(self):
        from PyQt5.QtWidgets import QPushButton
        tab = self._tab()
        self.assertIsInstance(tab.reloc_mode, QPushButton)
        self.assertTrue(tab.reloc_mode.isCheckable())
        self.assertEqual(tab.reloc_mode.text(), "Relocate")
        tab.reloc_mode.setChecked(True)
        self.assertTrue(tab.view.relocate_mode)
        self.assertTrue(tab.reloc_mode.styleSheet())     # amber while armed
        tab.reloc_mode.setChecked(False)
        self.assertFalse(tab.view.relocate_mode)
        self.assertEqual(tab.reloc_mode.styleSheet(), "")

    def test_one_relocate_gesture_disarms_toggle(self):
        tab = self._tab()
        tab.reloc_mode.setChecked(True)
        self.assertTrue(tab.reloc_mode.isChecked())
        tab.view.relocate_pose.emit(1.0, 2.0, 0.5)       # a completed gesture
        self.assertFalse(tab.reloc_mode.isChecked())     # auto-disarmed
        self.assertFalse(tab.view.relocate_mode)

    def test_reloc_mutually_exclusive_with_edit_and_jog(self):
        tab = self._tab()
        tab.set_raw_smap({"advancedPointList": [], "advancedCurveList": [],
                          "normalPosList": []})
        tab.edit_mode.setChecked(True)
        tab.reloc_mode.setChecked(True)                  # arming reloc drops edit
        self.assertFalse(tab.edit_mode.isChecked())
        tab.jog_mode.setChecked(True)                    # jog drops reloc
        self.assertFalse(tab.reloc_mode.isChecked())


class MapEditIntegrationTest(unittest.TestCase):
    """MapTab editor handlers mutate the working smap."""

    def setUp(self):
        self.worker = _FakeWorker()
        self.shared = {"graph": {}, "station": "", "mapview": None}
        self.tab = seer_gui.MapTab(self.worker, self.shared)
        self.tab.set_has_control(True)      # as if Seize Control were pressed
        raw = {"advancedPointList": [], "advancedCurveList": [],
               "normalPosList": []}
        seer_gui.smap_add_station(raw, "LM1", 0.0, 0.0)
        self.tab.set_raw_smap(raw)
        self.tab.edit_mode.setChecked(True)     # deep-copies raw -> _edit_smap

    def test_edit_mode_disables_other_controls(self):
        # entering edit locks out pull/push/nav/mapping/relocate/jog
        for w in (self.tab.pull_map, self.tab.push_map, self.tab.nav_path,
                  self.tab.nav_free, self.tab.map_start, self.tab.reloc_mode,
                  self.tab.jog_mode):
            self.assertFalse(w.isEnabled(), "%s not disabled in edit mode" % w)
        # leaving edit restores them
        with mock.patch.object(seer_gui.QMessageBox, "question",
                               return_value=seer_gui.QMessageBox.Discard):
            self.tab.edit_mode.setChecked(False)
        for w in (self.tab.pull_map, self.tab.push_map, self.tab.nav_path,
                  self.tab.nav_free, self.tab.map_start, self.tab.reloc_mode,
                  self.tab.jog_mode):
            self.assertTrue(w.isEnabled(), "%s not restored after edit" % w)

    def test_apply_pushes_and_exits_edit_mode(self):
        self.tab._edit_add_node(1.0, 1.0)       # make an edit -> LM2
        with mock.patch.object(seer_gui.QMessageBox, "question",
                               return_value=seer_gui.QMessageBox.Yes):
            self.tab._apply_edited()
        # pushed to the robot AND edit mode turned off (no lingering prompt)
        self.assertIsNotNone(self.worker.pushed)
        self.assertIn("LM2", seer_gui.smap_station_names(self.worker.pushed))
        self.assertFalse(self.tab.edit_mode.isChecked())
        self.assertFalse(self.tab.view.edit_mode)

    def test_edit_toggle_is_a_checkable_button(self):
        # Edit is now a colored toggle button, not a checkbox
        from PyQt5.QtWidgets import QPushButton
        self.assertIsInstance(self.tab.edit_mode, QPushButton)
        self.assertTrue(self.tab.edit_mode.isCheckable())
        self.assertTrue(self.tab.edit_mode.styleSheet())   # green while active
        # label toggles Edit <-> Exit Edit (setUp left it in edit mode)
        self.assertEqual(self.tab.edit_mode.text(), "Exit Edit")
        with mock.patch.object(seer_gui.QMessageBox, "question",
                               return_value=seer_gui.QMessageBox.Discard):
            self.tab.edit_mode.setChecked(False)
        self.assertEqual(self.tab.edit_mode.text(), "Edit")

    def test_add_move_link_delete_and_apply(self):
        self.tab._edit_add_node(2.0, 3.0)       # -> LM2
        self.assertIn("LM2", seer_gui.smap_station_names(self.tab._edit_smap))
        self.tab._edit_move_node("LM2", 4.0, 5.0)
        self.assertEqual(
            seer_gui._smap_station(self.tab._edit_smap, "LM2")["pos"],
            {"x": 4.0, "y": 5.0})
        self.tab._edit_link_node("LM1", "LM2")
        self.assertTrue(seer_gui.smap_has_edge(self.tab._edit_smap, "LM1", "LM2"))
        self.tab._edit_delete_node("LM2")
        self.assertNotIn("LM2",
                         seer_gui.smap_station_names(self.tab._edit_smap))
        # apply pushes the edited map
        self.tab._edit_smap = {"advancedPointList": [], "advancedCurveList": []}
        seer_gui.smap_add_station(self.tab._edit_smap, "X1", 1.0, 1.0)
        self.worker.request_push_map(self.tab._edit_smap)
        self.assertEqual(seer_gui.smap_station_names(self.worker.pushed), ["X1"])

    def test_node_panel_populates_on_select(self):
        seer_gui.smap_add_station(self.tab._edit_smap, "LM2", 3.0, 4.0)
        self.tab.on_node_selected("LM2")
        self.assertEqual(self.tab._sel_node, "LM2")
        self.assertEqual(self.tab.node_fields["x"].text(), "3.000")
        self.assertEqual(self.tab.node_fields["y"].text(), "4.000")

    def test_fields_readonly_outside_edit_mode(self):
        seer_gui.smap_add_station(self.tab._edit_smap, "LM2", 1.0, 1.0)
        # in edit mode (setUp enabled it): inputs are editable
        self.tab.on_node_selected("LM2")
        self.assertFalse(self.tab.node_fields["x"].isReadOnly())
        self.assertTrue(self.tab.node_type.isEnabled())
        # leaving edit mode locks the inputs (view-only); the dirty edit added
        # above triggers a save/discard prompt -> answer Discard
        with mock.patch.object(seer_gui.QMessageBox, "question",
                               return_value=seer_gui.QMessageBox.Discard):
            self.tab.edit_mode.setChecked(False)
        self.assertTrue(self.tab.node_fields["x"].isReadOnly())
        self.assertFalse(self.tab.node_type.isEnabled())

    def test_right_panel_has_fixed_width(self):
        # fixed width keeps the map from resizing/jumping when a panel appears
        self.assertEqual(self.tab.prop_panel.minimumWidth(), 240)
        self.assertEqual(self.tab.prop_panel.maximumWidth(), 240)

    def test_edge_panel_per_direction_tabs(self):
        seer_gui.smap_add_station(self.tab._edit_smap, "LM2", 5.0, 0.0)
        seer_gui.smap_toggle_edge(self.tab._edit_smap, "LM1", "LM2")
        self.tab._refresh_edit_view()
        self.tab.on_edge_selected("LM1", "LM2")
        self.assertEqual(self.tab._sel_edge, ("LM1", "LM2"))
        self.assertEqual(self.tab.edge_tabs.count(), 2)   # LM1→LM2, LM2→LM1
        # editing the current direction's maxspeed only touches that curve
        self.tab._on_edge_tab(0)                          # LM1→LM2
        self.tab._set_edge_value("maxspeed", "0.9")
        fwd = dict((k, v) for k, _t, v in
                   seer_gui.smap_edge_props(self.tab._edit_smap, "LM1", "LM2"))
        rev = dict((k, v) for k, _t, v in
                   seer_gui.smap_edge_props(self.tab._edit_smap, "LM2", "LM1"))
        self.assertAlmostEqual(fwd["maxspeed"], 0.9)
        self.assertAlmostEqual(rev["maxspeed"], 0.0)

    def test_edge_attr_enable_checkbox(self):
        # unchecking an attribute removes it (default); checking re-adds it
        seer_gui.smap_add_station(self.tab._edit_smap, "LM2", 5.0, 0.0)
        seer_gui.smap_toggle_edge(self.tab._edit_smap, "LM1", "LM2")
        self.tab._refresh_edit_view()
        self.tab.on_edge_selected("LM1", "LM2")
        self.tab._on_edge_tab(0)                          # LM1→LM2
        # maxspeed comes from the default props -> present
        self.assertIsNotNone(seer_gui.smap_edge_prop(
            self.tab._edit_smap, "LM1", "LM2", "maxspeed"))
        self.tab._toggle_edge_prop("maxspeed", "double", False)   # uncheck
        self.assertIsNone(seer_gui.smap_edge_prop(
            self.tab._edit_smap, "LM1", "LM2", "maxspeed"))
        self.tab._toggle_edge_prop("maxspeed", "double", True)    # re-check
        self.assertIsNotNone(seer_gui.smap_edge_prop(
            self.tab._edit_smap, "LM1", "LM2", "maxspeed"))


class MultiSelectBatchTest(unittest.TestCase):
    """Ctrl/box multi-selection is node/edge exclusive; batch edits all."""

    def setUp(self):
        self.worker = _FakeWorker()
        self.shared = {"graph": {}, "station": "", "mapview": None}
        self.tab = seer_gui.MapTab(self.worker, self.shared)
        raw = {"advancedPointList": [], "advancedCurveList": [],
               "normalPosList": []}
        seer_gui.smap_add_station(raw, "LM1", 0.0, 0.0)
        seer_gui.smap_add_station(raw, "LM2", 5.0, 0.0)
        seer_gui.smap_add_station(raw, "LM3", 5.0, 5.0)
        seer_gui.smap_toggle_edge(raw, "LM1", "LM2")
        seer_gui.smap_toggle_edge(raw, "LM2", "LM3")
        self.tab.set_raw_smap(raw)
        self.tab.edit_mode.setChecked(True)     # deep-copies raw -> _edit_smap

    def test_selecting_edge_clears_selected_nodes(self):
        # "노드랑 경로 둘다 선택되는일이 없어야함" — mutually exclusive sets
        view = self.tab.view
        view._toggle_sel_node("LM1")
        view._toggle_sel_node("LM2")
        self.assertEqual(view.edit_sel_nodes, {"LM1", "LM2"})
        view._toggle_sel_edge(("LM1", "LM2"))
        self.assertEqual(view.edit_sel_nodes, set())          # nodes cleared
        self.assertEqual(view.edit_sel_edges, {("LM1", "LM2")})

    def test_selecting_node_clears_selected_edges(self):
        view = self.tab.view
        view._toggle_sel_edge(("LM1", "LM2"))
        view._toggle_sel_node("LM3")
        self.assertEqual(view.edit_sel_edges, set())          # edges cleared
        self.assertEqual(view.edit_sel_nodes, {"LM3"})

    def test_batch_edge_sets_maxspeed_both_directions(self):
        self.tab._show_batch("edge", [], [("LM1", "LM2"), ("LM2", "LM3")])
        chk, w, _k = self.tab._batch_widgets["maxspeed"]
        chk.setChecked(True)
        w.setText("0.7")
        self.tab._apply_batch()
        for a, b in (("LM1", "LM2"), ("LM2", "LM1"),
                     ("LM2", "LM3"), ("LM3", "LM2")):
            d = dict((k, v) for k, _t, v in
                     seer_gui.smap_edge_props(self.tab._edit_smap, a, b))
            self.assertAlmostEqual(d["maxspeed"], 0.7)

    def test_batch_edge_skips_unchecked_fields(self):
        self.tab._show_batch("edge", [], [("LM1", "LM2")])
        # nothing checked -> apply is a no-op, maxspeed stays default 0.0
        self.tab._apply_batch()
        d = dict((k, v) for k, _t, v in
                 seer_gui.smap_edge_props(self.tab._edit_smap, "LM1", "LM2"))
        self.assertAlmostEqual(d["maxspeed"], 0.0)

    def test_batch_node_sets_angle(self):
        self.tab._show_batch("node", ["LM1", "LM3"], [])
        chk, w, _k = self.tab._batch_widgets["angle"]
        chk.setChecked(True)
        w.setText("90")
        self.tab._apply_batch()
        for name in ("LM1", "LM3"):
            st = seer_gui._smap_station(self.tab._edit_smap, name)
            self.assertAlmostEqual(st.get("dir", 0.0), math.radians(90), 3)

    def test_plain_click_node_shows_panel(self):
        # plain (non-Ctrl) click must open the node panel, not stay hidden
        self.tab.view._select("LM1")            # what a plain click emits
        self.tab.on_node_selected("LM1")
        self.assertFalse(self.tab.node_box.isHidden())
        self.assertTrue(self.tab.batch_box.isHidden())
        self.assertEqual(self.tab._sel_node, "LM1")

    def test_plain_click_edge_shows_panel(self):
        self.tab.on_edge_selected("LM1", "LM2")
        self.assertFalse(self.tab.edge_box.isHidden())
        self.assertTrue(self.tab.batch_box.isHidden())
        self.assertEqual(self.tab._sel_edge, ("LM1", "LM2"))

    def test_single_click_after_batch_hides_batch(self):
        # switching from a batch selection to a single click hides the batch box
        self.tab.on_selection_changed(["LM1", "LM2"], [])
        self.assertFalse(self.tab.batch_box.isHidden())
        self.tab.on_edge_selected("LM1", "LM2")
        self.assertTrue(self.tab.batch_box.isHidden())
        self.assertFalse(self.tab.edge_box.isHidden())

    def test_routing_single_vs_batch(self):
        # >1 nodes -> batch panel shown; 1 node -> batch hidden.
        # isHidden() reflects the explicit visibility flag (isVisible() would
        # be False here because the top-level window is never shown offscreen).
        self.tab.on_selection_changed(["LM1", "LM2"], [])
        self.assertFalse(self.tab.batch_box.isHidden())
        self.assertEqual(self.tab._batch_kind, "node")
        self.tab.on_selection_changed(["LM1"], [])
        self.assertTrue(self.tab.batch_box.isHidden())


class TaskChainSendTest(unittest.TestCase):
    """TaskChainTab._send: per-node dwell, standalone Wait, loop plumbing."""

    def setUp(self):
        # linear map LM1 - LM2 - LM3, robot standing at LM1
        graph = {"LM1": ["LM2"], "LM2": ["LM1", "LM3"], "LM3": ["LM2"]}
        self.worker = _FakeWorker()
        self.shared = {"graph": graph, "station": "LM1", "mapview": None}
        self.tab = seer_gui.TaskChainTab(self.worker, self.shared)

    def test_per_node_dwell_becomes_duration_ms(self):
        self.tab.chain = [{"kind": "node", "id": "LM2", "dwell": 3.0}]
        self.tab._send()
        segs, loop, count = self.worker.sent
        self.assertEqual(segs, [{"source_id": "LM1", "id": "LM2",
                                 "duration": 3000}])
        self.assertFalse(loop)

    def test_standalone_wait_folds_into_current_node(self):
        self.tab.chain = [{"kind": "node", "id": "LM2", "dwell": 0.0},
                          {"kind": "wait", "secs": 5.0}]
        self.tab._send()
        segs, _, _ = self.worker.sent
        self.assertEqual(segs, [{"source_id": "LM1", "id": "LM2",
                                 "duration": 5000}])

    def test_leading_wait_becomes_in_place_segment(self):
        self.tab.chain = [{"kind": "wait", "secs": 4.0},
                          {"kind": "node", "id": "LM2", "dwell": 0.0}]
        self.tab._send()
        segs, _, _ = self.worker.sent
        self.assertEqual(segs[0], {"source_id": "SELF_POSITION",
                                   "id": "SELF_POSITION", "duration": 4000})
        self.assertEqual(segs[1], {"source_id": "LM1", "id": "LM2"})

    def test_dwell_at_start_node_is_in_place_wait(self):
        # a dwell on the node the robot already stands on -> in-place pause
        self.tab.chain = [{"kind": "node", "id": "LM1", "dwell": 2.0}]
        self.tab._send()
        segs, _, _ = self.worker.sent
        self.assertEqual(segs, [{"source_id": "SELF_POSITION",
                                 "id": "SELF_POSITION", "duration": 2000}])

    def test_loop_flag_and_count_passed_through(self):
        self.tab.chain = [{"kind": "node", "id": "LM2", "dwell": 0.0}]
        self.tab.loop.setChecked(True)
        self.tab.loop_count.setValue(3)
        self.tab._send()
        _, loop, count = self.worker.sent
        self.assertTrue(loop)
        self.assertEqual(count, 3)


class MapNodesAndVerifyTest(unittest.TestCase):
    """맵 기준 노드 렌더(LandMark 포함) + LandMark 네비 가드 + Verify Map."""

    SMAP = os.path.join(os.path.dirname(__file__), "maps", "sim",
                        "pulled_260709_test.smap")

    def setUp(self):
        if not os.path.isfile(self.SMAP):
            self.skipTest("real smap fixture not available")
        with open(self.SMAP, encoding="utf-8") as f:
            smap = json.load(f)
        self.robot = SimRobot(smap=smap, speed=50.0, reloc_time=0.05,
                              log=_quiet)
        self.server = SimServer(self.robot, ports={
            "status": 0, "control": 0, "nav": 0, "config": 0}).start()
        self.win = seer_gui.MainWindow("127.0.0.1", ports=self.server.bound)
        # 맵 로드(map_loaded 시그널 처리) 대기
        deadline = time.monotonic() + 10.0
        while time.monotonic() < deadline:
            _app.processEvents()
            if self.win.map_tab.view.stations:
                break
            time.sleep(0.02)

    def tearDown(self):
        self.win.worker.stop()
        self.win.worker.wait(2000)
        self.server.close()

    def test_nodes_come_from_downloaded_map(self):
        """1301 에 없는 LandMark(LM7/LM8)도 받아온 맵대로 그려진다."""
        by_id = self.win.map_tab.view.by_id
        self.assertIn("LM7", by_id)                    # LandMark
        self.assertIn("LM8", by_id)
        self.assertIn("landmark", by_id["LM7"]["type"].lower())
        self.assertIn("LM1", by_id)                    # LocationMark 도 유지
        # 스테이션 목록(1301)은 6개뿐 — 맵 기준이므로 8개가 그려져야 한다
        self.assertGreaterEqual(len(by_id), 8)

    def test_landmark_click_does_not_navigate(self):
        self.win.map_tab.nav_path.setChecked(True)
        before = self.win.worker._cmds.qsize()
        self.win.map_tab._on_click("LM7")
        _app.processEvents()
        self.assertEqual(self.win.worker._cmds.qsize(), before)  # goto 없음
        self.assertIn("LandMark", self.win.map_tab.hint.text())

    def test_verify_map_matches_after_pull(self):
        """로봇에서 받아온 맵은 Verify Map 에서 이름·내용 일치."""
        got = []
        self.win.worker.map_verified.disconnect(self.win._on_map_verified)
        self.win.worker.map_verified.connect(got.append)
        self.win.map_tab._verify_map()
        deadline = time.monotonic() + 10.0
        while not got and time.monotonic() < deadline:
            _app.processEvents()
            time.sleep(0.02)
        self.assertTrue(got, "map_verified 미수신")
        r = got[0]
        self.assertTrue(r["match_name"], r)
        self.assertTrue(r["match_content"], r)
        self.assertTrue(r.get("robot_md5"))            # 1302 지문 수신


class LogTabSaveTest(unittest.TestCase):
    """Log 탭 Save 버튼: 내용을 지정 파일로 저장한다."""

    def test_save_writes_file(self):
        tab = seer_gui.LogTab()
        tab.append("line-1")
        tab.append("line-2")
        fd, path = tempfile.mkstemp(suffix=".log")
        os.close(fd)
        os.unlink(path)
        with mock.patch.object(seer_gui.QFileDialog, "getSaveFileName",
                               return_value=(path, "")):
            tab._save()
        try:
            with open(path, encoding="utf-8") as f:
                text = f.read()
            self.assertIn("line-1", text)
            self.assertIn("line-2", text)
        finally:
            if os.path.isfile(path):
                os.unlink(path)


class WheelGuardTest(unittest.TestCase):
    """앱 전역 휠 가드: 스핀박스 위 휠이 값을 바꾸지 않는다."""

    def _wheel(self, widget):
        from PyQt5.QtCore import QPoint, QPointF, Qt
        from PyQt5.QtGui import QWheelEvent
        ev = QWheelEvent(QPointF(5, 5), QPointF(5, 5), QPoint(),
                         QPoint(0, 120), Qt.NoButton, Qt.NoModifier,
                         Qt.ScrollUpdate, False)
        _app.sendEvent(widget, ev)

    def test_wheel_blocked_on_spinbox(self):
        import scroll_guard
        from PyQt5.QtWidgets import QSpinBox
        sb = QSpinBox()
        sb.setRange(0, 100)
        sb.setValue(50)
        self._wheel(sb)
        self.assertEqual(sb.value(), 51)   # 가드 전: 휠이 값을 올린다
        guard = scroll_guard.install(_app)
        try:
            self._wheel(sb)
            self.assertEqual(sb.value(), 51)   # 가드 후: 그대로
        finally:
            _app.removeEventFilter(guard)      # 다른 테스트에 영향 없게


if __name__ == "__main__":
    unittest.main()
