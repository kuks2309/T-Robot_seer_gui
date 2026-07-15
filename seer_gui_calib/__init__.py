"""seer_gui_calib — Qt widgets for the 2D LiDAR calibration tab.

The calibration UI (canvas, ROI regions, jog, symmetry review) lives here as
a proper package; all math/orchestration comes from seer_core.calib. Scans
are supplied by an injected bridge object (calibration_tab.WorkerScanBridge,
fed from the shared RobotWorker's 1009 stream).
"""

from seer_gui_calib.calibration_window import CalibrationUIWindow
