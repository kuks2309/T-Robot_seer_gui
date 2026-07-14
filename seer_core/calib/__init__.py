"""seer_core.calib — 2D LiDAR extrinsic calibration core (Qt-free).

Region-based ICP alignment of the rear lidar onto the front lidar, plus the
TF math and result aggregation. Ported from the former lidar_cal2d/ folder;
the GUI (seer_gui_calib) and any server import the SAME logic from here.

NOTE: this subpackage depends on scipy (KDTree in icp_algorithm), so
seer_core/__init__.py does NOT import it eagerly — consumers that need it
import `seer_core.calib` explicitly, and scipy-free consumers of seer_core
stay scipy-free.

INVARIANT (inherited from seer_core): no Qt imports here, ever. Progress and
result notifications are plain callbacks; Qt signal delivery is the GUI's job.
"""

from seer_core.calib.icp_algorithm import (
    ICPConfig,
    CalibrationResult,
    align_svd_icp,
)
from seer_core.calib.region_manager import (
    Region,
    RegionManager,
    filter_points,
)
from seer_core.calib.tf_calculator import (
    TFTransform2D,
    CalibrationOutput,
    transform_points_2d,
    compute_median,
    compute_full_calibration_merged,
    compute_symmetry_info,
    mirror_front_to_rear,
    apply_symmetric_correction,
    save_calibration_yaml,
)
from seer_core.calib.calibration_engine import CalibrationEngine
