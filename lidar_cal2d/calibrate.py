#!/usr/bin/env python3
"""Standalone 2D LiDAR calibration app (no ROS).

The original lidar_calibration_2d UI (regions, symmetry review, ICP, save
YAML) with ROS removed: scans come from the SEER Robokit laser API (1009) via
SeerScanBridge instead of ROS topics, and the calibrated rear pose is written
back into the robot model (1500 -> 4200) instead of a TF broadcast.

Usage:
    python3 calibrate.py <robot_ip>
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)                       # calibration modules
sys.path.insert(0, os.path.dirname(HERE))      # robokit_client

from PyQt5.QtWidgets import QApplication        # noqa: E402

from seer_scan_bridge import SeerScanBridge     # noqa: E402
from calibration_window import CalibrationUIWindow   # noqa: E402


def main(argv):
    if len(argv) < 2 or not argv[1].strip():
        print("usage: python3 calibrate.py <robot_ip>")
        return 1
    ip = argv[1].strip()
    app = QApplication(argv)

    bridge = SeerScanBridge(ip)
    win = CalibrationUIWindow(bridge)
    win.setWindowTitle("2D LiDAR Calibration - %s" % ip)
    bridge.status.connect(lambda m: win.statusbar.showMessage(m, 6000))

    def _cleanup():
        bridge.stop()
        bridge.wait(2000)
    app.aboutToQuit.connect(_cleanup)

    bridge.start()
    win.resize(1280, 800)
    win.show()
    return app.exec_()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
