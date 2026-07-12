#!/usr/bin/env python3
"""Calibration tab for T-Robot_seer_gui — embeds the full standalone 2D LiDAR
calibration UI (lidar_cal2d), fed by the T-Robot_seer_gui worker's laser stream.

The UI (canvas, ROI regions, ICP, symmetry review, save) is the ported
original from lidar_cal2d/. Instead of the standalone SeerScanBridge (which
owns its own client), a WorkerScanBridge adapter feeds it from the shared
RobotWorker's lasers_raw signal (SEER 1009), and routes "apply" to the model.
"""

import math
import os
import sys

import numpy as np
from PyQt5.QtCore import QObject, pyqtSignal
from PyQt5.QtWidgets import QTabWidget

# make the ported lidar_cal2d modules importable
_CAL2D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lidar_cal2d")
if _CAL2D not in sys.path:
    sys.path.insert(0, _CAL2D)

from tf_calculator import TFTransform2D, transform_points_2d   # noqa: E402
from calibration_window import CalibrationUIWindow             # noqa: E402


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


class WorkerScanBridge(QObject):
    """SeerScanBridge-compatible adapter fed by the T-Robot_seer_gui worker instead of
    owning a client. lasers come from worker.lasers_raw (1009); apply is routed
    to the MainWindow via apply_requested."""

    front_scan_updated = pyqtSignal(object)
    rear_scan_updated = pyqtSignal(object)
    connection_status_changed = pyqtSignal(bool, bool)
    scan_info_updated = pyqtSignal(int, int)
    apply_requested = pyqtSignal(float, float, float)   # x, y, yaw(deg)

    def __init__(self, max_range=40.0):
        super().__init__()
        self._max_range = max_range
        self._front_install = None
        self._rear_install = None
        self.scan_topic_front = "1009[0]"       # display only
        self.scan_topic_rear = "1009[1]"

    @staticmethod
    def transform_points_2d(points, tf):
        return transform_points_2d(points, tf)

    def get_initial_tfs(self):
        if self._front_install is None:
            return None
        jf = _tf_from_install(self._front_install)
        jr = _tf_from_install(self._rear_install)
        return {"merged_to_front": jf, "merged_to_rear": jr,
                "tf_base_front": jf, "tf_base_rear": jr}

    def request_apply_rear(self, x, y, yaw_deg):
        self.apply_requested.emit(x, y, yaw_deg)

    def on_lasers(self, lasers):
        """Slot for worker.lasers_raw: split into front/rear and emit."""
        front = lasers[0] if lasers else None
        rear = lasers[1] if lasers and len(lasers) > 1 else None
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
        self.connection_status_changed.emit(front is not None, rear is not None)
        self.scan_info_updated.emit(fc, rc)


class CalibrationTab(QTabWidget):
    """Calibration tab; the "2D LiDAR" sub-tab is the full ported UI."""

    def __init__(self):
        super().__init__()
        self.bridge = WorkerScanBridge()
        self.window = CalibrationUIWindow(self.bridge)   # full original UI
        self.addTab(self.window, "2D LiDAR")
