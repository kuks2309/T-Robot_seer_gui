"""seer_core — Qt-free logic shared by the GUI and the web bridge.

The GUI (seer_gui.py) and any server (seer_web_bridge) import the SAME logic
from here, so smap parsing, model parsing, coordinate transforms and route
planning exist in exactly one place and cannot drift apart.

INVARIANT: this package must never import PyQt (or any GUI toolkit).
Everything here is pure Python + math. Qt lives only in seer_gui.py.

Layers:
  client    - SEER Robokit TCP/IP protocol (16-byte header + JSON)
  smap      - .smap map parsing and editing (stations, edges, properties)
  model     - robot model (1500): chassis, lidars, wheels
  geometry  - coordinate transforms (laser beams -> world points)
  routing   - route preview over the map's path graph
  calib     - 2D lidar extrinsic calibration (region ICP, TF math)
              NOT imported eagerly here: it needs scipy, so import it
              explicitly (`from seer_core.calib import ...`) only where used.
"""

NAV_STATUS_NAMES = {0: "NONE", 1: "WAITING", 2: "RUNNING", 3: "SUSPENDED",
                    4: "COMPLETED", 5: "FAILED", 6: "CANCELED"}

from seer_core.smap import (            # noqa: E402
    parse_smap,
    smap_metadata,
    _smap_station,
    smap_station_names,
    smap_next_name,
    smap_add_station,
    smap_move_station,
    smap_delete_station,
    smap_set_station_dir,
    smap_set_station_class,
    smap_set_station_text,
    smap_station_props,
    smap_set_station_prop,
    smap_rename_station,
    smap_has_edge,
    smap_edge,
    smap_edge_pairs,
    smap_edge_length,
    smap_edge_props,
    smap_edge_prop,
    smap_remove_edge_prop,
    smap_add_edge_prop,
    smap_set_edge_prop,
    smap_toggle_edge,
)
from seer_core.model import (           # noqa: E402
    lidar_config_from_lasers,
    chassis_geometry,
    lidar_from_model,
    wheels_from_model,
    _set_model_param,
    chassis_from_model,
)
from seer_core.geometry import laser_world_points        # noqa: E402
from seer_core.routing import preview_route              # noqa: E402

__all__ = [
    "NAV_STATUS_NAMES",
    # smap
    "parse_smap", "smap_metadata", "_smap_station", "smap_station_names",
    "smap_next_name", "smap_add_station", "smap_move_station",
    "smap_delete_station", "smap_set_station_dir", "smap_set_station_class",
    "smap_set_station_text", "smap_station_props", "smap_set_station_prop",
    "smap_rename_station", "smap_has_edge", "smap_edge", "smap_edge_pairs",
    "smap_edge_length", "smap_edge_props", "smap_edge_prop",
    "smap_remove_edge_prop", "smap_add_edge_prop", "smap_set_edge_prop",
    "smap_toggle_edge",
    # model
    "lidar_config_from_lasers", "chassis_geometry", "lidar_from_model",
    "wheels_from_model", "_set_model_param", "chassis_from_model",
    # geometry / routing
    "laser_world_points", "preview_route",
]
