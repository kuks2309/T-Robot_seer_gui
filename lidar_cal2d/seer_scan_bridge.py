#!/usr/bin/env python3
"""SEER Robokit scan source for the 2D LiDAR calibration UI (no ROS).

Drop-in replacement for ros_scan_bridge.RosScanBridge: instead of subscribing
to ROS scan topics, it polls the SEER Robokit laser API (1009) in a background
thread and emits the same Qt signals the calibration window expects. Front is
lasers[0], rear is lasers[1]. Initial transforms come from each laser's
install_info; results can be written back into the robot model (1500 -> 4200).
"""

import math
import os
import queue
import sys

import numpy as np
from PyQt5.QtCore import QThread, pyqtSignal

from tf_calculator import TFTransform2D, transform_points_2d

# seer_client lives in the parent T-Robot_seer_gui directory
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from seer_core import client as seer     # noqa: E402


def _beams_to_points(beams, max_range=40.0):
    pts = []
    for b in beams or []:
        d = b.get("dist", 0.0)
        if d <= 0.0 or d >= max_range * 0.999:
            continue
        a = math.radians(b.get("angle", 0.0))
        pts.append((d * math.cos(a), d * math.sin(a)))
    return np.array(pts, dtype=float) if pts else np.zeros((0, 2))


def _tf_from_install(ii):
    ii = ii or {}
    return TFTransform2D(tx=ii.get("x", 0.0), ty=ii.get("y", 0.0),
                         yaw=math.radians(ii.get("yaw", 0.0)),
                         flipped=bool(ii.get("upside", False)))


class SeerScanBridge(QThread):
    """Polls 1009 for front/rear scans; applies calibrated rear to the model."""

    front_scan_updated = pyqtSignal(object)      # (N,2) sensor-local points
    rear_scan_updated = pyqtSignal(object)
    connection_status_changed = pyqtSignal(bool, bool)
    scan_info_updated = pyqtSignal(int, int)
    status = pyqtSignal(str)

    def __init__(self, ip, max_range=40.0):
        super().__init__()
        self._ip = ip
        self._max_range = max_range
        self._stop = False
        self._cmds = queue.Queue()
        self._front_install = None
        self._rear_install = None
        self.scan_topic_front = "1009[0]"        # display only (no ROS topics)
        self.scan_topic_rear = "1009[1]"

    # -- ros_scan_bridge-compatible API ------------------------------------

    @staticmethod
    def transform_points_2d(points, tf):
        return transform_points_2d(points, tf)

    def get_initial_tfs(self):
        """Initial merged->front / merged->rear from each laser's install_info
        (1009). Returns None until the first scan has arrived."""
        if self._front_install is None:
            return None
        jf = _tf_from_install(self._front_install)
        jr = _tf_from_install(self._rear_install)
        return {"merged_to_front": jf, "merged_to_rear": jr,
                "tf_base_front": jf, "tf_base_rear": jr}

    def request_apply_rear(self, x, y, yaw_deg):
        self._cmds.put((x, y, yaw_deg))

    def stop(self):
        self._stop = True

    # -- thread ------------------------------------------------------------

    def run(self):
        try:
            client = seer.RobokitClient(self._ip)
        except (seer.RobokitError, OSError) as exc:
            self.status.emit("connect failed: %s" % exc)
            self.connection_status_changed.emit(False, False)
            return
        self.status.emit("connected to %s" % self._ip)
        while not self._stop:
            try:
                lasers = client.laser().get("lasers") or []
            except (seer.RobokitError, OSError) as exc:
                self.status.emit("laser (1009) failed: %s" % exc)
                self.connection_status_changed.emit(False, False)
                self.msleep(300)
                continue
            front = lasers[0] if len(lasers) > 0 else None
            rear = lasers[1] if len(lasers) > 1 else None
            fc = rc = 0
            if front is not None:
                self._front_install = front.get("install_info")
                fp = _beams_to_points(front.get("beams"), self._max_range)
                fc = len(fp)
                self.front_scan_updated.emit(fp)
            if rear is not None:
                self._rear_install = rear.get("install_info")
                rp = _beams_to_points(rear.get("beams"), self._max_range)
                rc = len(rp)
                self.rear_scan_updated.emit(rp)
            self.connection_status_changed.emit(front is not None,
                                                rear is not None)
            self.scan_info_updated.emit(fc, rc)
            try:
                cmd = self._cmds.get_nowait()
            except queue.Empty:
                cmd = None
            if cmd is not None:
                self._apply_to_model(client, *cmd)
            self.msleep(300)
        client.close()

    def _apply_to_model(self, client, x, y, yaw_deg):
        try:
            model = client.robot_model()          # 1500
        except (seer.RobokitError, OSError) as exc:
            self.status.emit("model download (1500) failed: %s" % exc)
            return
        idx, dev_i = self._find_rear_laser(model)
        if idx is None:
            self.status.emit("no 'rear' lidar found in the model")
            return
        if not self._set_laser_pose(model, dev_i, x, y, yaw_deg):
            self.status.emit("could not set rear lidar params")
            return
        try:
            resp = client.upload_model(model)     # 4200
        except (seer.RobokitError, OSError) as exc:
            self.status.emit("model upload (4200) failed: %s" % exc)
            return
        if resp.get("ret_code", 0) == 0:
            self.status.emit("rear lidar calibrated & uploaded (4200): "
                             "x=%.4f y=%.4f yaw=%.2f" % (x, y, yaw_deg))
        else:
            self.status.emit("upload rejected: ret_code=%s"
                             % resp.get("ret_code"))

    @staticmethod
    def _find_rear_laser(model):
        """(list_index, device_index) of the rear laser in the model, or None."""
        for dt in model.get("deviceTypes", []) or []:
            if not (isinstance(dt, dict) and dt.get("name") == "laser"):
                continue
            for i, dev in enumerate(dt.get("devices", []) or []):
                if "rear" in str(dev.get("name", "")).lower():
                    return i, i
        return None, None

    @staticmethod
    def _set_laser_pose(model, dev_idx, x, y, yaw_deg):
        VAL = {"double": "doubleValue", "float": "floatValue"}
        wanted = {"x": float(x), "y": float(y), "yaw": float(yaw_deg)}
        done = set()

        def walk(o):
            if isinstance(o, dict):
                k = o.get("key")
                if k in wanted and o.get("type") in VAL:
                    o[VAL[o["type"]]] = wanted[k]
                    done.add(k)
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for it in o:
                    walk(it)

        for dt in model.get("deviceTypes", []) or []:
            if isinstance(dt, dict) and dt.get("name") == "laser":
                devs = dt.get("devices", []) or []
                if dev_idx < len(devs):
                    walk(devs[dev_idx].get("deviceParams", []))
                break
        return {"x", "y", "yaw"}.issubset(done)
