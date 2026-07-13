#!/usr/bin/env python3
"""Standalone PyQt5 control app for SEER Robokit robots (tabbed).

Three tabs, all fed by one background worker thread:
  - Map:        downloaded map (1300 -> 4011) + station nodes (1301) + live
                robot pose (1004); click a node to path-navigate (3051), with
                the planned route highlighted.
  - Task Chain: pick an ordered sequence of nodes and send it as a designated
                path / task chain (3066) that the robot follows exactly.
  - Status:     battery (1007), pose, navigation and localization status.

Usage:
    python3 seer_gui.py            # asks for the robot IP
    python3 seer_gui.py <robot_ip>

Sockets are not shared between threads; the UI talks to the worker via Qt
signals/queue only.
"""

import math
import queue
import signal
import sys
import time

from PyQt5.QtCore import Qt, QThread, QTimer, pyqtSignal, QPointF, QRectF
from PyQt5.QtGui import QColor, QPainter, QPen, QPolygonF, QFont, QKeySequence
from PyQt5.QtWidgets import (QApplication, QButtonGroup, QCheckBox, QComboBox,
                             QDoubleSpinBox, QHBoxLayout, QInputDialog, QLabel,
                             QLineEdit, QListWidget, QMainWindow, QMessageBox,
                             QPlainTextEdit, QPushButton, QSpinBox, QTabBar,
                             QTabWidget, QVBoxLayout, QWidget, QGridLayout,
                             QGroupBox, QShortcut)

import seer_client as seer
from calibration_tab import CalibrationTab

NAV_STATUS_NAMES = {0: "NONE", 1: "WAITING", 2: "RUNNING", 3: "SUSPENDED",
                    4: "COMPLETED", 5: "FAILED", 6: "CANCELED"}


def parse_smap(m):
    """Extract (points, curves, stations, graph) from a downloaded map JSON.

    Field names verified against a real robot map (260709_test.smap,
    header version 1.0.6): normalPosList / advancedPointList /
    advancedCurveList. NOTE: the serializer omits zero-valued fields —
    e.g. a station at the origin has "pos": {} and "dir" sits next to
    "pos", not inside it — so every coordinate defaults to 0.0.

    `graph` is {src: [dst, ...]} from the edges' instanceName, used ONLY to
    preview (highlight) the route the robot will take; the robot still does
    its own path planning when it receives the single 3051 target.
    """
    points = [(p.get("x", 0.0), p.get("y", 0.0))
              for p in m.get("normalPosList", [])
              if isinstance(p, dict) and ("x" in p or "y" in p)]

    stations = []
    for ap in m.get("advancedPointList", []):
        if not isinstance(ap, dict):
            continue
        pos = ap.get("pos") if isinstance(ap.get("pos"), dict) else ap
        name = ap.get("instanceName") or ap.get("name")
        if name:
            stations.append({"id": name, "type": ap.get("className", ""),
                             "x": pos.get("x", 0.0), "y": pos.get("y", 0.0),
                             "r": ap.get("dir", pos.get("dir", 0.0))})

    curves, graph = [], {}
    for c in m.get("advancedCurveList", []):
        if not isinstance(c, dict):
            continue
        try:
            sp = c["startPos"].get("pos", {})
            ep = c["endPos"].get("pos", {})
        except (KeyError, TypeError, AttributeError):
            continue
        curves.append((sp.get("x", 0.0), sp.get("y", 0.0),
                       ep.get("x", 0.0), ep.get("y", 0.0)))
        src = (c.get("startPos") or {}).get("instanceName")
        dst = (c.get("endPos") or {}).get("instanceName")
        if src and dst:
            graph.setdefault(src, []).append(dst)
    return points, curves, stations, graph


def smap_metadata(smap):
    """Read-only map metadata (name, version, bounds, counts) from a smap."""
    h = smap.get("header") or {}
    name = h.get("mapName") or smap.get("mapDirectory") or ""
    version = h.get("version", "")
    resolution = h.get("resolution", "")
    pts = [(p.get("x", 0.0), p.get("y", 0.0))
           for p in smap.get("normalPosList", []) or []
           if isinstance(p, dict) and ("x" in p or "y" in p)]
    mn = h.get("minPos") if isinstance(h.get("minPos"), dict) else None
    mx = h.get("maxPos") if isinstance(h.get("maxPos"), dict) else None
    if mn and mx:
        min_x, min_y = mn.get("x", 0.0), mn.get("y", 0.0)
        max_x, max_y = mx.get("x", 0.0), mx.get("y", 0.0)
    elif pts:
        xs = [x for x, _ in pts]
        ys = [y for _, y in pts]
        min_x, min_y, max_x, max_y = min(xs), min(ys), max(xs), max(ys)
    else:
        min_x = min_y = max_x = max_y = 0.0
    width = max_x - min_x
    height = max_y - min_y
    return {"name": name, "version": version, "resolution": resolution,
            "min_x": min_x, "min_y": min_y, "max_x": max_x, "max_y": max_y,
            "width": width, "height": height, "area": width * height,
            "spots": len(smap.get("normalPosList", []) or []),
            "locations": len(smap.get("advancedPointList", []) or []),
            "paths": len(smap.get("advancedCurveList", []) or [])}


def _smap_station(smap, name):
    """The advancedPointList entry with instanceName == name, or None."""
    for ap in smap.get("advancedPointList", []) or []:
        if isinstance(ap, dict) and (ap.get("instanceName") or
                                     ap.get("name")) == name:
            return ap
    return None


def smap_station_names(smap):
    return [ap.get("instanceName") or ap.get("name")
            for ap in smap.get("advancedPointList", []) or []
            if isinstance(ap, dict) and (ap.get("instanceName") or
                                         ap.get("name"))]


def smap_next_name(smap, prefix="LM"):
    """First free 'LM<n>' name not already used."""
    used = set(smap_station_names(smap))
    n = 1
    while "%s%d" % (prefix, n) in used:
        n += 1
    return "%s%d" % (prefix, n)


def smap_add_station(smap, name, x, y, class_name="LandMark"):
    """Add a station (node) to the smap in place. Returns the new entry."""
    smap.setdefault("advancedPointList", [])
    ap = {"className": class_name, "instanceName": name,
          "pos": {"x": x, "y": y}}
    smap["advancedPointList"].append(ap)
    return ap


def smap_move_station(smap, name, x, y):
    """Move a station and drag any connected edge endpoints with it."""
    ap = _smap_station(smap, name)
    if ap is None:
        return False
    ap["pos"] = {"x": x, "y": y}
    for c in smap.get("advancedCurveList", []) or []:
        for end in ("startPos", "endPos"):
            e = c.get(end) or {}
            if e.get("instanceName") == name:
                e["pos"] = {"x": x, "y": y}
    return True


def smap_delete_station(smap, name):
    """Remove a station and every edge that references it."""
    aps = smap.get("advancedPointList", []) or []
    smap["advancedPointList"] = [
        ap for ap in aps
        if (ap.get("instanceName") or ap.get("name")) != name]
    smap["advancedCurveList"] = [
        c for c in smap.get("advancedCurveList", []) or []
        if (c.get("startPos") or {}).get("instanceName") != name
        and (c.get("endPos") or {}).get("instanceName") != name]
    return True


def smap_set_station_dir(smap, name, dir_rad):
    """Set a station's heading angle (dir, radians) in place."""
    ap = _smap_station(smap, name)
    if ap is None:
        return False
    ap["dir"] = dir_rad
    return True


def smap_set_station_class(smap, name, class_name):
    """Set a station's type (className) in place."""
    ap = _smap_station(smap, name)
    if ap is None:
        return False
    ap["className"] = class_name
    return True


def smap_set_station_text(smap, name, field, text):
    """Set a free-text field (e.g. label / desc) on a station in place."""
    ap = _smap_station(smap, name)
    if ap is None:
        return False
    ap[field] = text
    return True


def smap_station_props(smap, name):
    """List a station's boolean attributes as (key, value) (spin, pgv*, ...)."""
    ap = _smap_station(smap, name)
    out = []
    if ap:
        for p in ap.get("property", []) or []:
            if isinstance(p, dict) and p.get("type") == "bool":
                out.append((p.get("key"), bool(p.get("boolValue"))))
    return out


def smap_set_station_prop(smap, name, key, value):
    """Toggle a boolean attribute of a station in place (spin, pgv*, ...)."""
    import base64
    ap = _smap_station(smap, name)
    if ap is None:
        return False
    for p in ap.get("property", []) or []:
        if isinstance(p, dict) and p.get("key") == key:
            p["type"] = "bool"
            p["boolValue"] = bool(value)
            p["value"] = base64.b64encode(
                b"true" if value else b"false").decode("ascii")
            return True
    return False


def smap_rename_station(smap, old, new):
    """Rename a station and update every edge that references it."""
    if old == new or not new:
        return False
    if _smap_station(smap, new) is not None:
        return False                        # name already taken
    ap = _smap_station(smap, old)
    if ap is None:
        return False
    ap["instanceName"] = new
    for c in smap.get("advancedCurveList", []) or []:
        for end in ("startPos", "endPos"):
            e = c.get(end) or {}
            if e.get("instanceName") == old:
                e["instanceName"] = new
    return True


def smap_has_edge(smap, a, b):
    for c in smap.get("advancedCurveList", []) or []:
        if ((c.get("startPos") or {}).get("instanceName") == a
                and (c.get("endPos") or {}).get("instanceName") == b):
            return True
    return False


def smap_edge(smap, a, b):
    """The a->b curve dict, or None."""
    for c in smap.get("advancedCurveList", []) or []:
        if ((c.get("startPos") or {}).get("instanceName") == a
                and (c.get("endPos") or {}).get("instanceName") == b):
            return c
    return None


def smap_edge_pairs(smap):
    """Unique undirected (a, b) pairs present as edges (a<b lexical)."""
    seen = set()
    for c in smap.get("advancedCurveList", []) or []:
        a = (c.get("startPos") or {}).get("instanceName")
        b = (c.get("endPos") or {}).get("instanceName")
        if a and b:
            seen.add((a, b) if a <= b else (b, a))
    return sorted(seen)


def smap_edge_length(smap, a, b):
    pa, pb = _smap_station(smap, a), _smap_station(smap, b)
    if pa is None or pb is None:
        return 0.0
    ax, ay = pa.get("pos", {}).get("x", 0.0), pa.get("pos", {}).get("y", 0.0)
    bx, by = pb.get("pos", {}).get("x", 0.0), pb.get("pos", {}).get("y", 0.0)
    return math.hypot(bx - ax, by - ay)


def smap_edge_props(smap, a, b):
    """List a curve's editable properties as (key, type, value)."""
    c = smap_edge(smap, a, b)
    out = []
    if c:
        for p in c.get("property", []) or []:
            if not isinstance(p, dict):
                continue
            t = p.get("type")
            if t in ("int", "int32", "uint"):
                out.append((p.get("key"), "int", p.get("int32Value",
                            p.get("intValue", 0))))
            elif t in ("double", "float"):
                out.append((p.get("key"), "double",
                            p.get("doubleValue", 0.0)))
            elif t == "bool":
                out.append((p.get("key"), "bool", bool(p.get("boolValue"))))
    return out


def smap_edge_prop(smap, a, b, key):
    """(type, value) of one curve property, or None if the property is absent
    (i.e. the robot uses its default for that attribute)."""
    c = smap_edge(smap, a, b)
    if c:
        for p in c.get("property", []) or []:
            if not (isinstance(p, dict) and p.get("key") == key):
                continue
            t = p.get("type")
            if t in ("int", "int32", "uint"):
                return ("int", p.get("int32Value", p.get("intValue", 0)))
            if t in ("double", "float"):
                return ("double", p.get("doubleValue", 0.0))
            if t == "bool":
                return ("bool", bool(p.get("boolValue")))
    return None


def smap_remove_edge_prop(smap, a, b, key):
    """Remove a curve property (use the robot's default for it)."""
    c = smap_edge(smap, a, b)
    if c is None:
        return False
    c["property"] = [p for p in (c.get("property", []) or [])
                     if not (isinstance(p, dict) and p.get("key") == key)]
    return True


def smap_add_edge_prop(smap, a, b, key, typ, value):
    """Add a curve property (so its value is used). No-op if already present."""
    c = smap_edge(smap, a, b)
    if c is None:
        return False
    c.setdefault("property", [])
    if any(isinstance(p, dict) and p.get("key") == key for p in c["property"]):
        return smap_set_edge_prop(smap, a, b, key, value)
    c["property"].append({"key": key, "type": typ})
    return smap_set_edge_prop(smap, a, b, key, value)


def smap_set_edge_prop(smap, a, b, key, value):
    """Set a curve property (int/double/bool) in place, keeping value b64."""
    import base64
    c = smap_edge(smap, a, b)
    if c is None:
        return False
    for p in c.get("property", []) or []:
        if isinstance(p, dict) and p.get("key") == key:
            t = p.get("type")
            if t in ("int", "int32", "uint"):
                iv = int(float(value))
                p["int32Value"] = iv
                p["value"] = base64.b64encode(
                    str(iv).encode()).decode("ascii")
            elif t in ("double", "float"):
                dv = float(value)
                p["doubleValue"] = dv
                p["value"] = base64.b64encode(
                    ("%g" % dv).encode()).decode("ascii")
            elif t == "bool":
                bv = bool(value)
                p["boolValue"] = bv
                p["value"] = base64.b64encode(
                    b"true" if bv else b"false").decode("ascii")
            return True
    return False


def smap_toggle_edge(smap, a, b):
    """Toggle a bidirectional path between two stations. Returns True if the
    edge now exists (was added), False if it was removed."""
    if a == b:
        return False
    smap.setdefault("advancedCurveList", [])
    if smap_has_edge(smap, a, b) or smap_has_edge(smap, b, a):
        smap["advancedCurveList"] = [
            c for c in smap["advancedCurveList"]
            if not (((c.get("startPos") or {}).get("instanceName"),
                     (c.get("endPos") or {}).get("instanceName"))
                    in ((a, b), (b, a)))]
        return False
    pa, pb = _smap_station(smap, a), _smap_station(smap, b)
    if pa is None or pb is None:
        return False
    xa, ya = pa.get("pos", {}).get("x", 0.0), pa.get("pos", {}).get("y", 0.0)
    xb, yb = pb.get("pos", {}).get("x", 0.0), pb.get("pos", {}).get("y", 0.0)
    import base64

    def _default_props():
        z = base64.b64encode(b"0").decode("ascii")
        return [{"key": "direction", "type": "int", "int32Value": 0,
                 "value": z},
                {"key": "movestyle", "type": "int", "int32Value": 0,
                 "value": z},
                {"key": "maxspeed", "type": "double", "doubleValue": 0.0,
                 "value": z}]

    for (s, sp), (e, ep) in (((a, (xa, ya)), (b, (xb, yb))),
                             ((b, (xb, yb)), (a, (xa, ya)))):
        smap["advancedCurveList"].append({
            "className": "StraightPath", "instanceName": "%s-%s" % (s, e),
            "startPos": {"instanceName": s, "pos": {"x": sp[0], "y": sp[1]}},
            "endPos": {"instanceName": e, "pos": {"x": ep[0], "y": ep[1]}},
            "property": _default_props()})
    return True


def lidar_config_from_lasers(lasers):
    """Per-lidar mounting/config from a 1009 response: id, x, y, z, yaw, step."""
    out = []
    for i, la in enumerate(lasers or []):
        inst = la.get("install_info", {}) or {}
        dev = la.get("device_info", {}) or {}
        out.append({
            "id": dev.get("id", i),
            "name": dev.get("device_name", ""),
            "x": inst.get("x"), "y": inst.get("y"), "z": inst.get("z"),
            "yaw": inst.get("yaw"),
            "step": dev.get("pub_step", dev.get("real_step")),
        })
    return out


def chassis_geometry(model):
    """Robot footprint + rotation radius from a 1500 model file.

    Verified against a real Foil_A082 model: the 'chassis' deviceType holds
    double params width (left-right), head (centre->front), tail
    (centre->back), height, radius, deep inside nested param arrays. Returns
    {"width","head","tail","height","radius","rot_radius"} in metres; the
    rotation radius (in-place turning sweep) is derived from the footprint.
    """
    want = ("width", "head", "tail", "height", "radius")
    found = {}

    def walk(o):
        if isinstance(o, dict):
            if (o.get("key") in want and o.get("type") == "double"
                    and "doubleValue" in o and o["key"] not in found):
                found[o["key"]] = o["doubleValue"]
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for it in o:
                walk(it)

    for dt in model.get("deviceTypes", []) or []:
        if isinstance(dt, dict) and dt.get("name") == "chassis":
            walk(dt)
            break
    if "head" in found or "tail" in found or "width" in found:
        halfw = (found.get("width", 0.0) or 0.0) / 2.0
        reach = max(found.get("head", 0.0) or 0.0, found.get("tail", 0.0) or 0.0)
        found["rot_radius"] = math.hypot(reach, halfw)
    return found


def lidar_from_model(model):
    """Per-lidar full config from a 1500 model file's 'laser' deviceType.

    Verified against Foil_A082: each laser device carries x, y, z, yaw, step,
    minAngle, maxAngle, upside, useForLocalization plus string params
    (ip/port/brand). Returns a list of flat dicts.
    """
    import base64

    def flat(dev):
        out = {"name": dev.get("name", "")}
        try:
            out["name_txt"] = base64.b64decode(dev.get("desc", "")).decode(
                "utf-8", "ignore")
        except Exception:
            pass

        def walk(o):
            if isinstance(o, dict):
                k, t = o.get("key"), o.get("type")
                if k and t in ("double", "int", "float", "uint"):
                    out.setdefault(k, o.get("doubleValue", o.get("intValue",
                                   o.get("floatValue", o.get("uintValue")))))
                elif k and t == "bool":
                    out.setdefault(k, o.get("boolValue"))
                elif k and t == "string":
                    out.setdefault(k, o.get("stringValue"))
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for it in o:
                    walk(it)
        walk(dev.get("deviceParams", []))
        return out

    for dt in model.get("deviceTypes", []) or []:
        if isinstance(dt, dict) and dt.get("name") == "laser":
            return [flat(d) for d in dt.get("devices", []) or []
                    if isinstance(d, dict)]
    return []


def wheels_from_model(model):
    """Wheel positions from a 1500 model file's 'motor' deviceType.

    Verified against Foil_A082: drive/steer motors (FrontWalk, RearWalk,
    FrontSteer, RearSteer, ...) carry x, y, yaw inside their 'basic' array
    param. Returns flat dicts {name, dev_idx, x, y, yaw}; dev_idx is the index
    within the motor devices list so edits can be written back via
    _set_model_param(model, "motor", dev_idx, ...).
    """
    WHEELISH = ("walk", "steer", "wheel", "drive")
    out = []
    for dt in model.get("deviceTypes", []) or []:
        if not (isinstance(dt, dict) and dt.get("name") == "motor"):
            continue
        for i, dev in enumerate(dt.get("devices", []) or []):
            if not isinstance(dev, dict):
                continue
            name = dev.get("name", "")
            if not any(t in name.lower() for t in WHEELISH):
                continue
            vals = {}

            def walk(o):
                if isinstance(o, dict):
                    if o.get("key") in ("x", "y", "yaw") and "doubleValue" in o:
                        vals.setdefault(o["key"], o["doubleValue"])
                    for v in o.values():
                        walk(v)
                elif isinstance(o, list):
                    for it in o:
                        walk(it)

            walk(dev.get("deviceParams", []))
            if "x" in vals or "y" in vals:
                out.append({"name": name, "dev_idx": i,
                            "x": vals.get("x"), "y": vals.get("y"),
                            "yaw": vals.get("yaw", 0.0)})
        break
    return out


def _set_model_param(model, dtype_name, dev_idx, key, text):
    """Write a typed value into a model's nested param (in place).

    Finds the deviceType named `dtype_name`, its device #dev_idx, and the
    first param with matching `key`, then sets the typed value from `text`.
    Returns True on success. Used so property-panel edits reach the uploaded
    model.
    """
    VAL = {"double": "doubleValue", "float": "floatValue", "int": "intValue",
           "uint": "uintValue", "bool": "boolValue", "string": "stringValue"}
    done = [False]

    def apply(node):
        t = node.get("type")
        vkey = VAL.get(t)
        if not vkey:
            return
        try:
            if t in ("double", "float"):
                node[vkey] = float(text)
            elif t in ("int", "uint"):
                node[vkey] = int(float(text))
            elif t == "bool":
                node[vkey] = str(text).strip().lower() in ("1", "true", "yes")
            else:
                node[vkey] = str(text)
            done[0] = True
        except ValueError:
            pass

    def walk(o):
        if done[0]:
            return
        if isinstance(o, dict):
            if o.get("key") == key and o.get("type") in VAL:
                apply(o)
                return
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for it in o:
                walk(it)

    for dt in model.get("deviceTypes", []) or []:
        if isinstance(dt, dict) and dt.get("name") == dtype_name:
            devs = dt.get("devices", []) or []
            if dev_idx < len(devs):
                walk(devs[dev_idx].get("deviceParams", []))
            break
    return done[0]


def chassis_from_model(model):
    """Best-effort chassis size / turning radius from a 1500 model file.

    The model schema is robot-specific, so this searches recursively for the
    first numeric field whose key matches known names; missing values stay
    absent. Refine the key lists once a real model file's fields are known.
    """
    want = {
        "width": ("width",),
        "length": ("length",),
        "height": ("height",),
        "turn_radius": ("minturnradius", "turnradius", "minturningradius",
                        "turningradius", "min_turn_radius", "turn_radius",
                        "minradius", "min_turning_radius"),
    }
    found = {}

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                kl = str(k).lower()
                if isinstance(v, (int, float)) and not isinstance(v, bool):
                    for cat, keys in want.items():
                        if cat not in found and kl in keys:
                            found[cat] = v
                else:
                    walk(v)
        elif isinstance(o, list):
            for it in o:
                walk(it)

    walk(model)
    return found


def laser_world_points(pose, lasers):
    """Transform laser beams (1009) into world (x, y) points for drawing.

    pose = (robot_x, robot_y, robot_angle) in world coords (from 1004).
    Each laser's beams carry angle (degrees) and dist (m) in the laser frame;
    install_info gives the laser's mount offset (x, y, yaw) on the robot.
    Beams with no return (dist <= 0 or at/over the sensor's max_range) are
    skipped so "empty" rays don't paint radial streaks across the map.
    """
    rx, ry, ra = pose
    ca, sa = math.cos(ra), math.sin(ra)
    pts = []
    for i, laser in enumerate(lasers or []):
        inst = laser.get("install_info", {}) or {}
        ix, iy = inst.get("x", 0.0), inst.get("y", 0.0)
        # install yaw is in DEGREES on the robot (e.g. -45.57), same as the
        # beam angle; convert both to radians together
        iyaw = math.radians(inst.get("yaw", 0.0))
        # an upside-down laser mirrors the scan (angle direction flips)
        sign = -1.0 if inst.get("upside") else 1.0
        maxr = (laser.get("device_info", {}) or {}).get("max_range")
        for b in laser.get("beams", []) or []:
            if not b.get("valid", True):
                continue
            d, a = b.get("dist"), b.get("angle")
            if d is None or a is None or d <= 0.0:
                continue
            if maxr and d >= maxr * 0.999:          # no return on this ray
                continue
            ang = sign * math.radians(a) + iyaw     # laser-frame bearing
            lx = ix + d * math.cos(ang)             # point in robot frame
            ly = iy + d * math.sin(ang)
            pts.append((rx + lx * ca - ly * sa,     # robot -> world
                        ry + lx * sa + ly * ca, i))  # + which laser (colour)
    return pts


def preview_route(graph, start, goal):
    """BFS (Breadth-First Search) shortest hop path start->goal (inclusive).

    Display-only preview of the robot's likely route; returns [] if either
    endpoint is unknown or the goal is unreachable in the edge graph.
    """
    if not start or not goal or start == goal:
        return []
    from collections import deque
    prev = {start: None}
    q = deque([start])
    while q:
        node = q.popleft()
        for nxt in graph.get(node, []):
            if nxt not in prev:
                prev[nxt] = node
                if nxt == goal:
                    path = [goal]
                    while prev[path[-1]] is not None:
                        path.append(prev[path[-1]])
                    return path[::-1]
                q.append(nxt)
    return []


class RobotWorker(QThread):
    """Owns the RobokitClient; all network I/O happens on this thread."""

    map_loaded = pyqtSignal(dict)     # name, points, curves, stations, graph
    pose = pyqtSignal(float, float, float, str)   # x, y, angle, current_station
    nav_status = pyqtSignal(int, str)             # task_status, target_id
    nav_path = pyqtSignal(list)                   # station ids of the live path
    battery = pyqtSignal(dict)                    # full 1007 response
    reloc = pyqtSignal(int)                       # reloc_status
    estop = pyqtSignal(dict)                      # full 1012 response
    control = pyqtSignal(dict)                    # full 1060 response
    robot_info = pyqtSignal(dict)                 # full 1000 response
    model_geometry = pyqtSignal(dict)             # chassis footprint + rot radius
    model_loaded = pyqtSignal(dict)               # full 1500 model file
    lidar_config = pyqtSignal(list)               # per-lidar id/x/y/z/yaw/step
    laser = pyqtSignal(list)                      # world (x, y) laser points
    log_line = pyqtSignal(str)                    # human-readable log line
    connected = pyqtSignal(bool)                  # True=connected, False=failed
    slam = pyqtSignal(int)                        # slam_status (1025)
    map_scanned = pyqtSignal(dict)                # built map after end SLAM
    confidence = pyqtSignal(float)                # localization confidence (1004)
    lasers_raw = pyqtSignal(list)                 # raw 1009 lasers for calib
    error = pyqtSignal(str)

    def __init__(self, ip, ports=None, poll=0.2, nick_name="jsy-ui"):
        super().__init__()
        self._ip = ip
        self._ports = ports
        self._poll = poll
        self._nick = nick_name
        self._cmds = queue.Queue()
        self._stop = False
        self._show_laser = False
        self._laser_logged = False
        self._loop_segs = None       # segments to resend when looping
        self._loop_remaining = 0     # -1 = infinite, N = times left
        self._jog = None             # (vx, vy, w) active, "stop" once, else None
        self._mapping = False        # SLAM scan in progress
        self._calib = False          # emit raw lasers for calibration

    def set_laser(self, on):
        self._show_laser = bool(on)
        if not on:
            self._laser_logged = False   # re-log mounting on next enable

    def set_calib(self, on):
        """Emit raw lasers (1009) each cycle while a calibration tab is open."""
        self._calib = bool(on)

    def set_jog(self, vx, vy, w):
        """Set the current open-loop jog velocity (repeated by the loop)."""
        self._jog = (float(vx), float(vy), float(w))

    def stop_jog(self):
        """Request an open-loop stop (2000 sent once, then idle). Only acts
        when a jog is actually running, so focus-out / tab-switch / mode-off
        while idle don't spam redundant 2000 stops into the log."""
        if isinstance(self._jog, tuple):
            self._jog = "stop"

    def request_goto(self, target, speed=None, wspeed=None):
        self._cmds.put(("goto", (target, speed, wspeed)))

    def request_free_goto(self, x, y, theta, speed=None, wspeed=None):
        self._cmds.put(("free_goto",
                        (float(x), float(y), float(theta), speed, wspeed)))

    def request_goto_list(self, segments, loop=False, count=0):
        # segments: list of {"source_id", "id", optional "duration"} (no task_id).
        # loop: resend the whole chain after it completes; count 0 = forever.
        self._cmds.put(("goto_list", (list(segments), bool(loop), int(count))))

    def request_cancel(self):
        self._cmds.put(("cancel", None))

    def request_pause(self):
        self._cmds.put(("pause", None))

    def request_resume(self):
        self._cmds.put(("resume", None))

    def request_seize_control(self):
        self._cmds.put(("seize", None))

    def request_release_control(self):
        self._cmds.put(("release", None))

    def request_reloc(self, x, y, angle):
        self._cmds.put(("reloc", (x, y, angle)))

    def request_reconnect(self):
        with self._cmds.mutex:
            self._cmds.queue.clear()
        self._cmds.put(("reconnect", None))

    def request_apply_model(self, model):
        self._cmds.put(("apply_model", model))

    def request_download_model(self):
        self._cmds.put(("download_model", None))

    def request_pull_map(self, path):
        self._cmds.put(("pull_map", path))

    def request_push_map(self, smap):
        self._cmds.put(("push_map", smap))

    def request_apply_calib_rear(self, x, y, yaw_deg):
        self._cmds.put(("apply_calib_rear", (float(x), float(y),
                                             float(yaw_deg))))

    def request_start_mapping(self, slam_type=1, real_time=False, params=None):
        self._cmds.put(("start_mapping",
                        (int(slam_type), bool(real_time), params or {})))

    def request_stop_mapping(self):
        self._cmds.put(("stop_mapping", None))

    def request_refresh(self):
        self._cmds.put(("refresh", None))

    def request_estop(self, on):
        # jump the queue so an emergency stop is sent before anything else
        with self._cmds.mutex:
            self._cmds.queue.clear()
        if on:
            # an estop must also kill a held jog, or the loop would keep
            # re-sending 2010 right after the 6004 and the robot would only
            # stop because the firmware rejects it (same as the drop path)
            self._jog = None
        self._cmds.put(("estop", bool(on)))

    def stop(self):
        self._stop = True

    def _log(self, msg):
        self.log_line.emit("[%s] %s" % (time.strftime("%H:%M:%S"), msg))

    def _emit_slow_status(self, client):
        """Re-read the slow-changing status (battery, reloc, e-stop, control,
        robot info) and emit it. Runs on the ~5 s tick and on Refresh."""
        try:
            self.battery.emit(client.battery())
            self.reloc.emit(client.reloc_status() or 0)
            self.estop.emit(client.estop_status())
            self.control.emit(client.control_owner())
            self.robot_info.emit(client.robot_info())
        except (seer.RobokitError, OSError) as exc:
            self._log("status refresh failed: %s" % exc)

    def _fetch_model(self, client):
        """Download the model (1500) + lidar config (1009) and emit them.

        Used at connect and by the Model tab's Download button so pressing
        Download actually re-reads the robot's current model (reverting local
        edits, or picking up an uploaded change).
        """
        try:
            model = client.robot_model()
            geom = chassis_geometry(model)
            self.model_geometry.emit(geom)
            self.model_loaded.emit(model)
            self._log("model downloaded (1500): width=%s head=%s rot_radius=%.2f"
                      % (geom.get("width"), geom.get("head"),
                         geom.get("rot_radius", 0.0)))
        except (seer.RobokitError, OSError) as exc:
            self._log("model file (1500) failed: %s" % exc)
        try:
            cfg = lidar_config_from_lasers(client.laser().get("lasers"))
            self.lidar_config.emit(cfg)
        except (seer.RobokitError, OSError) as exc:
            self._log("lidar config (1009) failed: %s" % exc)

    def _load_map(self, client):
        name = client.loaded_map().get("current_map", "")
        points, curves, map_stations, graph = [], [], [], {}
        raw = None
        try:
            raw = client.download_map(name)
            points, curves, map_stations, graph = parse_smap(raw)
        except (seer.RobokitError, ValueError) as exc:
            self.error.emit("map download failed (drawing stations only): %s" % exc)
        stations = client.stations() or map_stations  # 1301 is authoritative
        self.map_loaded.emit({"name": name, "points": points, "curves": curves,
                              "stations": stations, "graph": graph,
                              "raw": raw})   # full smap for the node/path editor

    def _cmd(self, client, label, role, api_no, data=None):
        """Send a command, log the request and the response (or error)."""
        self._log("→ %s (%d) %s" % (label, api_no, data if data else ""))
        resp = client.call(role, api_no, data)
        rc = resp.get("ret_code", 0)
        if rc:
            self._log("← %s ERROR ret_code=%s %s"
                      % (label, rc, resp.get("err_msg", "")))
        else:
            self._log("← %s ok %s" % (label, resp if resp else ""))
        return resp

    def _send_chain(self, client, segments, seq):
        """Assemble a 3066 move_task_list from segments and send it.

        Each segment already carries source_id/id and an optional duration
        (dwell in ms); we only stamp a fresh unique task_id per leg. Returns
        the bumped seq counter so task_ids stay unique across loop iterations.
        """
        seq += 1
        segs = []
        for i, s in enumerate(segments):
            leg = {"source_id": s["source_id"], "id": s["id"],
                   "task_id": "chain-%d-%d" % (seq, i)}
            if s.get("duration"):
                leg["duration"] = int(s["duration"])
            segs.append(leg)
        self._cmd(client, "task chain", "nav", seer.API_GOTARGETLIST,
                  {"move_task_list": segs})
        return seq

    def run(self):
        seq = 0
        try:
            client = seer.RobokitClient(self._ip, ports=self._ports)
            self._log("connected to %s" % self._ip)
            try:
                info = client.robot_info()
                self.robot_info.emit(info)
                self._log("robot: model=%s name=%s version=%s"
                          % (info.get("model"), info.get("vehicle_id"),
                             info.get("version")))
            except (seer.RobokitError, OSError) as exc:
                self._log("robot info (1000) failed: %s" % exc)
            self._fetch_model(client)
            self._load_map(client)
            self._log("map loaded")
            self.connected.emit(True)
        except (seer.RobokitError, OSError) as exc:
            self._log("CONNECTION FAILED: %s" % exc)
            self.error.emit("connection failed: %s" % exc)
            self.connected.emit(False)
            return
        tick = 0
        last_status = None
        last_reloc = None
        while not self._stop:
            try:
                loc = client.call("status", 1004)
                self.pose.emit(loc.get("x", 0.0), loc.get("y", 0.0),
                               loc.get("angle", 0.0),
                               loc.get("current_station", "") or "")
                # localization confidence (1004): how well the laser scan
                # matches the map, [0,1] -- the "map quality" readout
                if "confidence" in loc:
                    self.confidence.emit(float(loc.get("confidence") or 0.0))
                if self._show_laser and tick % 3 == 0:  # laser ~1.7 Hz
                    try:
                        pose = (loc.get("x", 0.0), loc.get("y", 0.0),
                                loc.get("angle", 0.0))
                        lasers = client.laser().get("lasers") or []
                        if not self._laser_logged and lasers:
                            self._laser_logged = True
                            for i, la in enumerate(lasers):
                                self._log("laser[%d] install=%s device=%s"
                                          % (i, la.get("install_info"),
                                             la.get("device_info")))
                        self.laser.emit(laser_world_points(pose, lasers))
                    except (seer.RobokitError, OSError) as exc:
                        self._log("laser query failed: %s" % exc)
                st = client.call("status", seer.API_NAV_STATUS)
                ts = st.get("task_status", 0)
                self.nav_status.emit(ts, st.get("target_id", "") or "")
                # the robot's actual planned path (valid during path nav)
                path = (st.get("finished_path") or []) + \
                       (st.get("unfinished_path") or [])
                tgt = st.get("target_id") or ""
                if tgt and tgt not in path:
                    path = path + [tgt]
                self.nav_path.emit(path if ts == seer.TASK_RUNNING else [])
                if ts != last_status:   # log only transitions, not every poll
                    self._log("nav status = %s" % NAV_STATUS_NAMES.get(ts, ts))
                    if ts == seer.TASK_COMPLETED and self._loop_segs:
                        if self._loop_remaining > 0:
                            self._loop_remaining -= 1
                        if self._loop_remaining == 0:
                            self._log("loop finished")
                            self._loop_segs = None
                        else:
                            left = ("forever" if self._loop_remaining < 0
                                    else "%d left" % self._loop_remaining)
                            self._log("loop: restarting chain (%s)" % left)
                            seq = self._send_chain(client, self._loop_segs, seq)
                    if ts in (seer.TASK_FAILED, seer.TASK_CANCELED):
                        if self._loop_segs:
                            self._loop_segs = None
                            self._loop_remaining = 0
                            self._log("loop disarmed (task %s)"
                                      % NAV_STATUS_NAMES.get(ts, ts))
                        # dump the reason fields so failures are diagnosable
                        detail = {k: st[k] for k in
                                  ("err_msg", "move_status_info", "target_id",
                                   "finished_path", "unfinished_path")
                                  if st.get(k) not in (None, "", [])}
                        self._log("  reason: %s" % (detail or st))
                        try:
                            al = client.call("status", 1050)  # alarm status
                            alarms = al.get("alarm") or al.get("fatals") \
                                or al.get("errors")
                            if alarms:
                                self._log("  alarms(1050): %s" % alarms)
                        except (seer.RobokitError, OSError):
                            pass
                    last_status = ts
                # log localization state changes (helps diagnose bad relocation)
                rs = client.reloc_status()
                if rs != last_reloc:
                    names = {0: "INIT", 1: "SUCCESS", 2: "RELOCING", 3: "COMPLETED"}
                    self._log("reloc status = %s" % names.get(rs, rs))
                    last_reloc = rs
                if tick % 25 == 0:  # slow status every ~5 s
                    self._emit_slow_status(client)
                if self._mapping and tick % 5 == 0:   # ~1 s while scanning
                    try:
                        self.slam.emit(client.slam_status().get("slam_status", 0))
                    except (seer.RobokitError, OSError):
                        pass
                if self._calib and tick % 3 == 0:      # raw lasers for calib
                    try:
                        self.lasers_raw.emit(client.laser().get("lasers") or [])
                    except (seer.RobokitError, OSError):
                        pass
                # open-loop jog: re-send the held velocity each cycle so the
                # robot's duration-bounded motion keeps going; releasing the
                # button sets "stop" which sends 2000 once. If the UI dies the
                # robot halts on its own once `duration` (400 ms) elapses.
                if self._jog == "stop":
                    self._jog = None
                    try:
                        client.stop_motion()
                        self._log("jog stop (2000)")
                    except (seer.RobokitError, OSError) as exc:
                        self._log("jog stop failed: %s" % exc)
                elif isinstance(self._jog, tuple):
                    vx, vy, w = self._jog
                    try:
                        client.open_loop(vx, vy, w, duration=400)
                    except (seer.RobokitError, OSError) as exc:
                        self._log("jog failed: %s" % exc)
                        self._jog = None
                try:
                    cmd, arg = self._cmds.get(timeout=self._poll)
                except queue.Empty:
                    tick += 1
                    continue
                if cmd == "goto":
                    seq += 1
                    target, speed, wspeed = arg
                    req = {"id": target, "source_id": "SELF_POSITION",
                           "task_id": "ui-%d" % seq}
                    if speed:
                        req["max_speed"] = float(speed)
                    if wspeed:
                        req["max_wspeed"] = float(wspeed)
                    self._cmd(client, "goto", "nav", seer.API_GOTARGET, req)
                elif cmd == "free_goto":
                    seq += 1
                    x, y, theta, speed, wspeed = arg
                    req = {"freeGo": {"x": x, "y": y, "theta": theta},
                           "id": "SELF_POSITION", "task_id": "ui-%d" % seq}
                    if speed:
                        req["max_speed"] = float(speed)
                    if wspeed:
                        req["max_wspeed"] = float(wspeed)
                    self._cmd(client, "free goto", "nav", seer.API_GOTARGET, req)
                elif cmd == "goto_list":
                    segments, loop, count = arg
                    if loop:
                        self._loop_segs = segments
                        self._loop_remaining = -1 if count <= 0 else count
                        self._log("loop armed: %s"
                                  % ("forever" if count <= 0 else "%d times" % count))
                    else:
                        self._loop_segs = None
                        self._loop_remaining = 0
                    seq = self._send_chain(client, segments, seq)
                elif cmd == "cancel":
                    if self._loop_segs:
                        self._loop_segs = None
                        self._loop_remaining = 0
                        self._log("loop disarmed (cancel)")
                    self._cmd(client, "cancel", "nav", 3003)
                elif cmd == "pause":
                    self._cmd(client, "pause", "nav", 3001)
                elif cmd == "resume":
                    self._cmd(client, "resume", "nav", 3002)
                elif cmd == "seize":
                    self._cmd(client, "seize control", "config",
                              seer.API_LOCK, {"nick_name": self._nick})
                elif cmd == "release":
                    self._cmd(client, "release control", "config", seer.API_UNLOCK)
                elif cmd == "reloc":
                    x, y, angle = arg
                    self._cmd(client, "relocation", "control", seer.API_RELOC,
                              {"x": x, "y": y, "angle": angle})
                elif cmd == "estop":
                    self._cmd(client, "soft e-stop=%s" % arg, "other",
                              seer.API_SOFT_ESTOP, {"status": bool(arg)})
                elif cmd == "reconnect":
                    client.reconnect()
                    self._log("reconnect: all sockets dropped, "
                              "reconnecting on next poll")
                elif cmd == "apply_model":
                    resp = self._cmd(client, "apply model", "config",
                                     seer.API_UPLOAD_MODEL, arg)
                    if resp.get("ret_code", 0) == 0:
                        self.model_geometry.emit(chassis_geometry(arg))
                        self.model_loaded.emit(arg)
                elif cmd == "download_model":
                    self._log("→ download model (1500)")
                    self._fetch_model(client)
                elif cmd == "apply_calib_rear":
                    x, y, yaw_deg = arg
                    self._log("→ apply calibration to rear lidar "
                              "(x=%.4f y=%.4f yaw=%.2f)" % (x, y, yaw_deg))
                    model = client.robot_model()          # 1500
                    lasers = lidar_from_model(model)
                    idx = next((i for i, la in enumerate(lasers)
                                if "rear" in str(la.get("name", "")).lower()),
                               None)
                    if idx is None:
                        self._log("  no 'rear' lidar in the model")
                    elif (_set_model_param(model, "laser", idx, "x", str(x))
                          and _set_model_param(model, "laser", idx, "y", str(y))
                          and _set_model_param(model, "laser", idx, "yaw",
                                               str(yaw_deg))):
                        resp = self._cmd(client, "apply calib", "config",
                                         seer.API_UPLOAD_MODEL, model)
                        if resp.get("ret_code", 0) == 0:
                            self.model_loaded.emit(model)
                            self._log("  rear lidar calibrated & uploaded (4200)")
                    else:
                        self._log("  could not set rear lidar params")
                elif cmd == "pull_map":
                    import json as _json
                    name = client.loaded_map().get("current_map", "") or ""
                    self._log("→ pull map '%s' (4011)" % name)
                    smap = client.download_map(name)
                    with open(arg, "w", encoding="utf-8") as f:
                        _json.dump(smap, f, ensure_ascii=False, indent=2)
                    self._log("← map '%s' saved to %s" % (name, arg))
                    # reflect the pulled map on screen too (not just to file)
                    try:
                        points, curves, map_stations, graph = parse_smap(smap)
                    except ValueError:
                        points, curves, map_stations, graph = [], [], [], {}
                    stations = client.stations() or map_stations
                    self.map_loaded.emit({"name": name, "points": points,
                                          "curves": curves, "stations": stations,
                                          "graph": graph, "raw": smap})
                    self._log("map refreshed on screen")
                elif cmd == "push_map":
                    resp = self._cmd(client, "push map", "config",
                                     seer.API_UPLOAD_MAP, arg)
                    if resp.get("ret_code", 0) == 0:
                        # 4010 only STORES the map; switch (2022) so the robot's
                        # navigation actually uses it (else new nodes are "not
                        # found"). Switch to the pushed map's own name.
                        name = (arg.get("mapName") or arg.get("map_name")
                                or client.loaded_map().get("current_map", ""))
                        if name:
                            sw = self._cmd(client, "switch map", "control",
                                           seer.API_SWITCH_MAP,
                                           {"map_name": name})
                            if sw.get("ret_code", 0) == 0:
                                self._log("active map switched (2022): %s"
                                          % name)
                        self._load_map(client)   # redraw from the robot's map
                        self._log("map pushed, switched and reloaded")
                elif cmd == "start_mapping":
                    slam_type, real_time, params = arg
                    body = {"slam_type": slam_type, "real_time": real_time}
                    body.update(params)
                    resp = self._cmd(client, "start mapping", "other",
                                     seer.API_SLAM_START, body)
                    if resp.get("ret_code", 0) == 0:
                        self._mapping = True
                        self.slam.emit(slam_type)
                elif cmd == "stop_mapping":
                    self._mapping = False
                    self._cmd(client, "end mapping", "other", seer.API_SLAM_END)
                    self.slam.emit(0)
                    # poll 1025 for the built map (may be empty at first)
                    smap = None
                    for _ in range(30):
                        if self._stop:
                            break
                        try:
                            st = client.slam_status(return_resultmap=True)
                        except (seer.RobokitError, OSError) as exc:
                            self._log("slam status failed: %s" % exc)
                            break
                        rm = st.get("resultmap")
                        if rm:
                            smap = rm
                            break
                        self.msleep(300)
                    if smap:
                        self._log("scanned map received (%d pts)"
                                  % len(smap.get("normalPosList") or
                                        smap.get("points") or []))
                        self.map_scanned.emit(smap)
                    else:
                        self._log("no scanned map returned")
                elif cmd == "refresh":
                    self._emit_slow_status(client)
            except (seer.RobokitError, OSError) as exc:
                self._log("ERROR: %s" % exc)
                self.error.emit(str(exc))
                self.msleep(500)
            tick += 1
        client.close()


class MapView(QWidget):
    """World-coordinate map canvas: point cloud, paths, stations, robot."""

    station_clicked = pyqtSignal(str)
    relocate_pose = pyqtSignal(float, float, float)   # world x, y, angle(rad)
    # node/path editor intents (handled by MapTab against the raw smap)
    edit_add_node = pyqtSignal(float, float, float)   # new node x, y, angle(rad)
    edit_move_node = pyqtSignal(str, float, float)    # name, world x, y
    edit_link_node = pyqtSignal(str, str)             # toggle edge a<->b
    edit_delete_node = pyqtSignal(str)                # delete node
    edit_gesture_end = pyqtSignal()                   # a mouse edit gesture ended
    edit_cancel = pyqtSignal()                        # Esc: back to select tool
    node_selected = pyqtSignal(str)                   # selected node ("" = none)
    edge_selected = pyqtSignal(str, str)              # selected edge a,b ("","")
    selection_changed = pyqtSignal(list, list)        # multi: nodes, edges

    BG = QColor("#1a1c20")
    PT = QColor("#6a7078")
    PATH = QColor("#3d4450")
    STATION = QColor("#3b82f6")
    CHARGER = QColor("#f59e0b")
    ROBOT = QColor("#ef4444")
    TEXT = QColor("#e5e7eb")

    ROUTE = QColor("#22c55e")
    CHAIN = QColor("#a855f7")
    LASER = QColor("#22d3ee")
    UNLINKED = QColor(249, 115, 22, 90)         # fill for edge-less nodes
    # per-lidar soft colours (front / rear / ...), like RoboShop
    LASER_COLORS = [QColor(244, 170, 170, 150),   # front: light salmon/pink
                    QColor(150, 210, 205, 150),    # rear: light teal/cyan
                    QColor(200, 190, 150, 150)]     # extra lidars

    def __init__(self):
        super().__init__()
        self.points, self.curves, self.stations = [], [], []
        self.laser = []
        self.by_id = {}
        self.geom = {}                          # chassis footprint + rot radius
        self.robot = None                       # (x, y, angle)
        self.target = ""
        self.route = []                         # station ids to highlight (green)
        self.chain = []                         # task-chain preview ids (purple)
        self._scale, self._cx, self._cy = 50.0, 0.0, 0.0
        self._fitted = False        # auto-fit only once; then keep user's zoom
        self._drag = None
        self.relocate_mode = False
        self._reloc_drag = None                 # (wx, wy, cur_wx, cur_wy)
        self.edit_mode = False                  # node/path editor active
        self.edit_tool = "select"               # "select"|"node"|"path"|"delete"
        self.edit_selected = None               # selected node name
        self._node_drag = None                  # name of node being dragged
        self._node_place = None                 # (wx,wy,cur_wx,cur_wy) node being placed
        self._path_from = None                  # source node during path drag
        self._path_cursor = None                # (wx, wy) rubber-band end
        self.edit_edges = []                    # [(a, b)] name pairs for hit-test
        self.edit_sel_edge = None               # selected edge (a, b)
        self.edit_sel_edges = set()             # box-selected edges {(a, b), ...}
        self.edit_sel_nodes = set()             # multi-selected nodes {name, ...}
        self._box_drag = None                   # (x0, y0, x1, y1) screen box-select
        self._box_additive = False              # Ctrl held when box started
        self.jog_key = None                     # callback(qt_key, pressed)->bool
        self.jog_stop = None                    # callback() to halt jog
        self.setMinimumSize(640, 480)
        self.setMouseTracking(True)
        # focusable so keyboard jog only fires while the MAP has focus; a text
        # field or another tab holding focus can never drive the robot
        self.setFocusPolicy(Qt.StrongFocus)

    # -- data --------------------------------------------------------------

    def set_map(self, data, refit=True):
        self.points = data["points"]
        self.curves = data["curves"]
        self.stations = data["stations"]
        self.by_id = {s["id"]: s for s in self.stations}
        if refit:                       # editor updates keep the current view
            self.fit()
        self.update()

    def set_robot(self, x, y, angle, _station=""):
        self.robot = (x, y, angle)
        self.update()

    def set_laser(self, pts):
        self.laser = pts or []
        self.update()

    def set_geometry(self, geom):
        self.geom = geom or {}
        self.update()

    def set_route(self, ids):
        self.route = list(ids or [])
        self.update()

    def set_chain(self, ids):
        self.chain = list(ids or [])
        self.update()

    def _draw_route(self, p, ids, color, width):
        pts = [self.by_id[i] for i in ids if i in self.by_id]
        if len(pts) < 2:
            return
        p.setPen(QPen(color, width))
        for a, b in zip(pts, pts[1:]):
            p.drawLine(QPointF(*self.w2s(a["x"], a["y"])),
                       QPointF(*self.w2s(b["x"], b["y"])))

    def fit(self):
        if self.width() <= 1 or self.height() <= 1:
            return                      # not laid out yet; retry on next resize
        xs = [p[0] for p in self.points] + [s["x"] for s in self.stations]
        ys = [p[1] for p in self.points] + [s["y"] for s in self.stations]
        if not xs:
            return
        self._cx, self._cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        spanx = max(max(xs) - min(xs), 1e-3)
        spany = max(max(ys) - min(ys), 1e-3)
        self._scale = 0.9 * min(self.width() / spanx, self.height() / spany)
        self._fitted = True

    # -- world <-> screen ----------------------------------------------------

    def w2s(self, x, y):
        return ((x - self._cx) * self._scale + self.width() / 2,
                (self._cy - y) * self._scale + self.height() / 2)  # y up

    def s2w(self, px, py):
        return ((px - self.width() / 2) / self._scale + self._cx,
                self._cy - (py - self.height() / 2) / self._scale)

    def station_at(self, px, py, radius=14):
        for s in self.stations:
            sx, sy = self.w2s(s["x"], s["y"])
            if math.hypot(sx - px, sy - py) <= radius:
                return s
        return None

    def edge_at(self, px, py, tol=6):
        """Return the (a, b) edge whose line is within `tol` px of (px, py)."""
        for a, b in self.edit_edges:
            sa, sb = self.by_id.get(a), self.by_id.get(b)
            if not sa or not sb:
                continue
            ax, ay = self.w2s(sa["x"], sa["y"])
            bx, by = self.w2s(sb["x"], sb["y"])
            dx, dy = bx - ax, by - ay
            seg2 = dx * dx + dy * dy
            if seg2 < 1e-6:
                continue
            t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / seg2))
            cx, cy = ax + t * dx, ay + t * dy
            if math.hypot(px - cx, py - cy) <= tol:
                return (a, b)
        return None

    # -- events --------------------------------------------------------------

    def mousePressEvent(self, ev):
        # middle-button drag = pan the map in any mode (edit / relocate / view)
        if ev.button() == Qt.MiddleButton:
            self._drag = (ev.x(), ev.y(), self._cx, self._cy)
            self.setCursor(Qt.ClosedHandCursor)
            return
        if ev.button() != Qt.LeftButton:
            return
        if self.edit_mode:
            s = self.station_at(ev.x(), ev.y())
            if self.edit_tool == "path":
                # press on a node starts a path drag (rubber-band to target)
                if s:
                    self._path_from = s["id"]
                    self._path_cursor = (s["x"], s["y"])
                    self.update()
                return
            if self.edit_tool == "node":
                if s:                           # click a node -> select it
                    self._select(s["id"])
                    self._node_drag = s["id"]
                else:                           # empty -> start placement drag
                    wx, wy = self.s2w(ev.x(), ev.y())
                    self._node_place = (wx, wy, wx, wy)
                    self.update()
                    return
                self.update()
                return
            if self.edit_tool == "delete":
                if s:                           # delete the node under cursor
                    self.edit_delete_node.emit(s["id"])
                else:                           # else delete the edge under cursor
                    edge = self.edge_at(ev.x(), ev.y())
                    if edge:
                        self.edit_link_node.emit(edge[0], edge[1])
                self.update()
                return
            # select tool. Selection is EITHER nodes OR edges, never both.
            #  - plain click node -> single node (+drag); plain empty -> box
            #    select edges fully inside; Ctrl+click node/edge -> toggle into
            #    the multi-selection of that kind (clears the other kind).
            ctrl = bool(ev.modifiers() & Qt.ControlModifier)
            if s:
                if ctrl:
                    self._toggle_sel_node(s["id"])
                else:
                    self.edit_sel_edge = None
                    self.edit_sel_edges = set()
                    self.edit_sel_nodes = set()
                    self._select(s["id"])   # -> node_selected -> shows panel
                    self._node_drag = s["id"]
                self.update()
                return
            if ctrl:
                edge = self.edge_at(ev.x(), ev.y())
                if edge:                        # Ctrl+click a path -> toggle it
                    self._toggle_sel_edge(edge)
                    self.update()
                    return
            self._box_additive = ctrl
            self._box_drag = (ev.x(), ev.y(), ev.x(), ev.y())
            self.update()
            return
        if self.relocate_mode:
            wx, wy = self.s2w(ev.x(), ev.y())
            self._reloc_drag = (wx, wy, wx, wy)   # start pose, heading = start
            self.update()
            return
        s = self.station_at(ev.x(), ev.y())
        if s:
            self.station_clicked.emit(s["id"])
            return
        self._drag = (ev.x(), ev.y(), self._cx, self._cy)

    def _select(self, name):
        self.edit_selected = name
        self.node_selected.emit(name or "")

    def _emit_selection(self):
        self.selection_changed.emit(
            sorted(self.edit_sel_nodes),
            [list(e) for e in sorted(self.edit_sel_edges)])

    def _toggle_sel_node(self, name):
        # nodes and edges are mutually exclusive
        self.edit_sel_edges = set()
        self.edit_sel_edge = None
        self.edit_selected = None
        if name in self.edit_sel_nodes:
            self.edit_sel_nodes.discard(name)
        else:
            self.edit_sel_nodes.add(name)
        self._emit_selection()

    def _toggle_sel_edge(self, edge):
        self.edit_sel_nodes = set()
        self.edit_selected = None
        self.edit_sel_edge = None
        if edge in self.edit_sel_edges:
            self.edit_sel_edges.discard(edge)
        else:
            self.edit_sel_edges.add(edge)
        self._emit_selection()

    def mouseMoveEvent(self, ev):
        if self._box_drag is not None:
            self._box_drag = (self._box_drag[0], self._box_drag[1],
                              ev.x(), ev.y())
            self.update()
            return
        if self._node_place is not None:
            wx, wy = self.s2w(ev.x(), ev.y())
            self._node_place = (self._node_place[0], self._node_place[1],
                                wx, wy)
            self.update()
            return
        if self._path_from is not None:
            # rubber-band end snaps to a hovered node's centre, else the cursor
            s = self.station_at(ev.x(), ev.y())
            self._path_cursor = (s["x"], s["y"]) if s else self.s2w(ev.x(),
                                                                    ev.y())
            self.update()
            return
        if self._node_drag:
            wx, wy = self.s2w(ev.x(), ev.y())
            self.edit_move_node.emit(self._node_drag, wx, wy)
        elif self._reloc_drag:
            wx, wy = self.s2w(ev.x(), ev.y())
            self._reloc_drag = (self._reloc_drag[0], self._reloc_drag[1], wx, wy)
            self.update()
        elif self._drag:
            x0, y0, cx0, cy0 = self._drag
            self._cx = cx0 - (ev.x() - x0) / self._scale
            self._cy = cy0 + (ev.y() - y0) / self._scale
            self.update()

    def mouseReleaseEvent(self, ev):
        if self._box_drag is not None:
            x0, y0, x1, y1 = self._box_drag
            self._box_drag = None
            if abs(x1 - x0) < 4 and abs(y1 - y0) < 4:
                # tiny drag == click -> single edge select (or clear)
                edge = self.edge_at(x1, y1)
                self._select(None)
                self.edit_sel_nodes = set()
                self.edit_sel_edges = set()
                self.edit_sel_edge = edge
                if edge:                    # -> edge_selected -> shows panel
                    self.edge_selected.emit(edge[0], edge[1])
                else:
                    self.edge_selected.emit("", "")
            else:
                # box-select edges whose BOTH endpoints are inside the box
                # (edges only; never mixes node selection)
                lo_x, hi_x = sorted((x0, x1))
                lo_y, hi_y = sorted((y0, y1))
                sel = set()
                for a, b in self.edit_edges:
                    sa, sb = self.by_id.get(a), self.by_id.get(b)
                    if not sa or not sb:
                        continue
                    ax, ay = self.w2s(sa["x"], sa["y"])
                    bx, by = self.w2s(sb["x"], sb["y"])
                    if (lo_x <= ax <= hi_x and lo_y <= ay <= hi_y
                            and lo_x <= bx <= hi_x and lo_y <= by <= hi_y):
                        sel.add((a, b))
                if self._box_additive:
                    self.edit_sel_edges |= sel
                else:
                    self.edit_sel_edges = sel
                self.edit_sel_nodes = set()
                self._select(None)
                self.edit_sel_edge = None
                self.edge_selected.emit("", "")
                self._emit_selection()
            self.update()
            self.edit_gesture_end.emit()
            return
        if self._node_place is not None:
            x0, y0, x1, y1 = self._node_place
            angle = math.atan2(y1 - y0, x1 - x0)   # drag direction = heading
            self._node_place = None
            self.update()
            self.edit_add_node.emit(x0, y0, angle)
            return
        if self._path_from is not None:
            s = self.station_at(ev.x(), ev.y())
            if s and s["id"] != self._path_from:
                self.edit_link_node.emit(self._path_from, s["id"])
            self._path_from = None
            self._path_cursor = None
            self.update()
            return
        self._node_drag = None
        if self._reloc_drag:
            x0, y0, x1, y1 = self._reloc_drag
            angle = math.atan2(y1 - y0, x1 - x0)   # drag direction = heading
            self._reloc_drag = None
            self.update()
            self.relocate_pose.emit(x0, y0, angle)
        if self._drag:
            self.unsetCursor()
        self._drag = None
        self.edit_gesture_end.emit()

    def wheelEvent(self, ev):
        # wheel DOWN zooms in, wheel UP zooms out
        factor = 1.25 if ev.angleDelta().y() < 0 else 0.8
        self._scale = max(2.0, min(2000.0, self._scale * factor))
        self.update()

    # -- keyboard jog (only while the map itself has focus) ----------------

    def keyPressEvent(self, ev):
        if self.edit_mode and ev.key() == Qt.Key_Escape:
            # cancel any in-progress drag and fall back to the select tool
            self._node_place = None
            self._path_from = None
            self._path_cursor = None
            self._node_drag = None
            self._box_drag = None
            self.edit_sel_edges = set()
            self.edit_sel_nodes = set()
            self.update()
            self.edit_cancel.emit()
            ev.accept()
            return
        if self.edit_mode and ev.key() in (Qt.Key_Delete, Qt.Key_Backspace):
            if self.edit_sel_nodes:             # multi-selected nodes -> delete
                for nm in list(self.edit_sel_nodes):
                    self.edit_delete_node.emit(nm)
                self.edit_sel_nodes = set()
                self._emit_selection()
                ev.accept()
                return
            if self.edit_selected:              # selected node -> delete it
                self.edit_delete_node.emit(self.edit_selected)
                ev.accept()
                return
            if self.edit_sel_edges:             # box-selected paths -> delete all
                for a, b in list(self.edit_sel_edges):
                    self.edit_link_node.emit(a, b)   # toggle off = remove edge
                self.edit_sel_edges = set()
                self.edit_sel_edge = None
                self._emit_selection()
                ev.accept()
                return
            if self.edit_sel_edge:              # selected path -> delete it
                a, b = self.edit_sel_edge
                self.edit_link_node.emit(a, b)  # toggle off = remove edge
                ev.accept()
                return
        if (not ev.isAutoRepeat() and self.jog_key
                and self.jog_key(ev.key(), True)):
            ev.accept()
            return
        super().keyPressEvent(ev)

    def keyReleaseEvent(self, ev):
        if (not ev.isAutoRepeat() and self.jog_key
                and self.jog_key(ev.key(), False)):
            ev.accept()
            return
        super().keyReleaseEvent(ev)

    def focusOutEvent(self, ev):
        # losing focus (clicked away, switched tab) must halt any held jog
        if self.jog_stop:
            self.jog_stop()
        super().focusOutEvent(ev)

    def resizeEvent(self, _ev):
        # only auto-fit the very first time we get a real size; after that a
        # resize (e.g. the edit panel appearing) must keep the user's zoom/pan
        if not self._fitted:
            self.fit()

    # -- painting --------------------------------------------------------------

    def paintEvent(self, _ev):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.fillRect(self.rect(), self.BG)

        p.setPen(QPen(self.PT, 2))
        for x, y in self.points:
            sx, sy = self.w2s(x, y)
            p.drawPoint(QPointF(sx, sy))

        p.setPen(QPen(self.PATH, 2))
        for x0, y0, x1, y1 in self.curves:
            a, b = self.w2s(x0, y0), self.w2s(x1, y1)
            p.drawLine(QPointF(*a), QPointF(*b))
        # highlight selected edges (single click + box-selected multi)
        if self.edit_mode:
            hl = set(self.edit_sel_edges)
            if self.edit_sel_edge:
                hl.add(self.edit_sel_edge)
            p.setPen(QPen(QColor("#facc15"), 3))
            for a, b in hl:
                sa, sb = self.by_id.get(a), self.by_id.get(b)
                if sa and sb:
                    p.drawLine(QPointF(*self.w2s(sa["x"], sa["y"])),
                               QPointF(*self.w2s(sb["x"], sb["y"])))
            # the box-select rubber-band
            if self._box_drag is not None:
                x0, y0, x1, y1 = self._box_drag
                p.setPen(QPen(QColor("#facc15"), 1, Qt.DashLine))
                p.setBrush(QColor(250, 204, 21, 30))
                p.drawRect(QRectF(min(x0, x1), min(y0, y1),
                                  abs(x1 - x0), abs(y1 - y0)))
                p.setBrush(Qt.NoBrush)

        # live laser scan (1009): each lidar drawn as a soft translucent fan
        # (apex at the robot, sweeping through its beam endpoints) plus the
        # brighter endpoint dots on top -- matching RoboShop's map view.
        if self.laser:
            # split into contiguous per-lidar groups (points arrive grouped
            # by lidar index and in scan-angle order)
            groups, cur, buf = [], None, []
            for pt in self.laser:
                idx = pt[2] if len(pt) > 2 else 0
                if idx != cur:
                    if buf:
                        groups.append((cur, buf))
                    cur, buf = idx, []
                buf.append(pt)
            if buf:
                groups.append((cur, buf))

            apex = None
            if self.robot:
                apex = QPointF(*self.w2s(self.robot[0], self.robot[1]))

            for idx, pts in groups:
                col = self.LASER_COLORS[idx % len(self.LASER_COLORS)]
                if apex is not None and len(pts) >= 2:
                    poly = QPolygonF([apex])
                    for pt in pts:
                        poly.append(QPointF(*self.w2s(pt[0], pt[1])))
                    p.setPen(Qt.NoPen)
                    p.setBrush(QColor(col.red(), col.green(), col.blue(), 45))
                    p.drawPolygon(poly)
                p.setBrush(Qt.NoBrush)
                p.setPen(QPen(col, 3))
                for pt in pts:
                    p.drawPoint(QPointF(*self.w2s(pt[0], pt[1])))

        # highlighted routes on top of the base paths
        self._draw_route(p, self.route, self.ROUTE, 3)
        self._draw_route(p, self.chain, self.CHAIN, 3)

        chain_order = {sid: i for i, sid in enumerate(self.chain, 1)}
        font = QFont()
        font.setPointSize(9)
        p.setFont(font)
        # node footprint from the robot model (outline only, so nodes read as
        # distinct from the filled red robot); each node oriented by its own r
        head = self.geom.get("head")
        tail = self.geom.get("tail")
        width = self.geom.get("width")
        rot = self.geom.get("rot_radius")
        have_geom = bool(head and tail and width)
        connected = set()                       # nodes touched by at least 1 edge
        for a, b in self.edit_edges:
            connected.add(a)
            connected.add(b)
        for s in self.stations:
            sx, sy = self.w2s(s["x"], s["y"])
            charger = "charge" in s.get("type", "").lower()
            color = self.CHARGER if charger else self.STATION
            if s["id"] in chain_order:
                color = self.CHAIN
            elif s["id"] == self.target or s["id"] in self.route:
                color = self.ROUTE
            # in the editor, flag nodes with no path so they stand out
            unlinked = self.edit_mode and s["id"] not in connected

            if have_geom:
                ang = s.get("r", 0.0) or 0.0
                ca, sa = math.cos(ang), math.sin(ang)
                hw = width / 2.0
                poly = []
                for fx, fy in ((head, hw), (head, -hw), (-tail, -hw),
                               (-tail, hw)):
                    wx = s["x"] + fx * ca - fy * sa
                    wy = s["y"] + fx * sa + fy * ca
                    poly.append(QPointF(*self.w2s(wx, wy)))
                # rotation-radius circle (same style as the robot's)
                if rot:
                    rp = rot * self._scale
                    p.setPen(QPen(QColor("#94a3b8"), 1, Qt.DashLine))
                    p.setBrush(Qt.NoBrush)
                    p.drawEllipse(QPointF(sx, sy), rp, rp)
                # footprint outline + heading tick (filled amber if unlinked)
                p.setPen(QPen(color, 2))
                p.setBrush(self.UNLINKED if unlinked else Qt.NoBrush)
                p.drawPolygon(QPolygonF(poly))
                p.drawLine(QPointF(sx, sy),
                           QPointF(*self.w2s(s["x"] + head * 0.7 * ca,
                                             s["y"] + head * 0.7 * sa)))
                p.setBrush(color)
                p.setPen(Qt.NoPen)
                p.drawEllipse(QPointF(sx, sy), 3, 3)
            else:
                p.setPen(QPen(color.darker(130), 1))
                p.setBrush(self.UNLINKED if unlinked else color)
                p.drawEllipse(QPointF(sx, sy), 8, 8)

            if self.edit_mode and (s["id"] == self.edit_selected
                                   or s["id"] in self.edit_sel_nodes):
                p.setPen(QPen(QColor("#facc15"), 2))
                p.setBrush(Qt.NoBrush)
                p.drawEllipse(QPointF(sx, sy), 13, 13)

            p.setPen(self.TEXT)
            label = s["id"]
            if s["id"] in chain_order:
                label = "%d. %s" % (chain_order[s["id"]], s["id"])
            p.drawText(QPointF(sx + 10, sy - 8), label)

        # path-tool rubber-band: line from the source node centre to the cursor
        # (snapped to a hovered node's centre)
        if self._path_from and self._path_cursor:
            fp = self.by_id.get(self._path_from)
            if fp:
                p.setPen(QPen(QColor("#facc15"), 2, Qt.DashLine))
                p.drawLine(QPointF(*self.w2s(fp["x"], fp["y"])),
                           QPointF(*self.w2s(*self._path_cursor)))

        if self.robot:
            x, y, ang = self.robot
            sx, sy = self.w2s(x, y)
            ca, sa = math.cos(ang), math.sin(ang)
            head = self.geom.get("head")
            tail = self.geom.get("tail")
            width = self.geom.get("width")
            if head and tail and width:
                # draw the actual robot footprint (metres -> screen via scale)
                hw = width / 2.0
                corners = [(head, hw), (head, -hw), (-tail, -hw), (-tail, hw)]
                poly = []
                for fx, fy in corners:               # robot frame -> world -> screen
                    wx, wy = x + fx * ca - fy * sa, y + fx * sa + fy * ca
                    poly.append(QPointF(*self.w2s(wx, wy)))
                p.setPen(QPen(self.ROBOT.darker(120), 2))
                p.setBrush(QColor(239, 68, 68, 70))  # translucent red fill
                p.drawPolygon(QPolygonF(poly))
                # heading arrow to the front
                fx, fy = x + head * ca, y + head * sa
                p.setPen(QPen(self.ROBOT, 2))
                p.drawLine(QPointF(sx, sy), QPointF(*self.w2s(fx, fy)))
                # rotation-radius circle (in-place turning sweep)
                rr = self.geom.get("rot_radius")
                if rr:
                    r_px = rr * self._scale
                    pen = QPen(QColor("#94a3b8"), 1, Qt.DashLine)
                    p.setPen(pen)
                    p.setBrush(Qt.NoBrush)
                    p.drawEllipse(QPointF(sx, sy), r_px, r_px)
            else:
                # no model geometry yet: fall back to a small triangle
                p.setPen(QPen(self.ROBOT.darker(120), 1))
                p.setBrush(self.ROBOT)
                tri = [QPointF(sx + r * math.cos(ang + da),
                               sy - r * math.sin(ang + da))
                       for da, r in ((0, 14), (2.5, 10), (-2.5, 10))]
                p.drawPolygon(QPolygonF(tri))

        # relocation pose preview (drag): a yellow arrow at the click point
        if self._reloc_drag:
            x0, y0, x1, y1 = self._reloc_drag
            sx, sy = self.w2s(x0, y0)
            ang = math.atan2(y1 - y0, x1 - x0)
            tip = (sx + 30 * math.cos(ang), sy - 30 * math.sin(ang))
            p.setPen(QPen(QColor("#facc15"), 3))
            p.drawEllipse(QPointF(sx, sy), 6, 6)
            p.drawLine(QPointF(sx, sy), QPointF(*tip))
            for da in (2.6, -2.6):
                p.drawLine(QPointF(*tip),
                           QPointF(tip[0] + 10 * math.cos(ang + da),
                                   tip[1] - 10 * math.sin(ang + da)))

        # new-node placement preview (drag): a green heading arrow
        if self._node_place:
            x0, y0, x1, y1 = self._node_place
            sx, sy = self.w2s(x0, y0)
            ang = math.atan2(y1 - y0, x1 - x0)
            tip = (sx + 30 * math.cos(ang), sy - 30 * math.sin(ang))
            p.setPen(QPen(QColor("#22c55e"), 3))
            p.drawEllipse(QPointF(sx, sy), 6, 6)
            p.drawLine(QPointF(sx, sy), QPointF(*tip))
            for da in (2.6, -2.6):
                p.drawLine(QPointF(*tip),
                           QPointF(tip[0] + 10 * math.cos(ang + da),
                                   tip[1] - 10 * math.sin(ang + da)))


class MapTab(QWidget):
    """Map view + click-a-node to path-navigate (3051), route highlighted.

    A "Relocate" mode turns left-drag into a relocation pose: press at the
    robot's real position, drag toward its heading, release -> 2002.
    """

    relocate_requested = pyqtSignal(float, float, float)   # x, y, angle(rad)
    local_map_loaded = pyqtSignal(dict)   # a local .smap file loaded to display

    def __init__(self, worker, shared):
        super().__init__()
        self.worker = worker
        self.shared = shared            # {"graph": {...}, "station": "LMx"}
        self._free_nav_warned = False   # Free Nav warns once per app session
        self.view = MapView()

        self.speed = QDoubleSpinBox()
        self.speed.setRange(0.0, 3.0)
        self.speed.setSingleStep(0.1)
        self.speed.setValue(0.5)
        self.speed.setSuffix(" m/s")
        self.speed.setToolTip("max linear speed for the next move; "
                              "0 = use the map's configured speed")
        self.wspeed = QDoubleSpinBox()
        self.wspeed.setRange(0.0, 180.0)
        self.wspeed.setSingleStep(5.0)
        self.wspeed.setValue(30.0)
        self.wspeed.setSuffix(" deg/s")
        self.wspeed.setToolTip("max angular (rotation) speed for the next "
                               "move; 0 = use the map's configured speed")
        # Free / Path nav mode toggles: at most one active, both may be off.
        # When both are off, clicking a node does nothing (no navigation).
        self.nav_path = QPushButton("Path Nav")
        self.nav_path.setCheckable(True)
        self.nav_path.setToolTip("toggle: click a node to path-navigate along "
                                 "the map (3051)")
        self.nav_free = QPushButton("Free Nav")
        self.nav_free.setCheckable(True)
        self.nav_free.setToolTip("toggle: click a node to free-navigate "
                                 "straight to it (3051 freeGo, diff-drive only)")
        # mutual exclusion without forcing one on: turning one on turns the
        # other off; turning the active one off leaves both off
        self.nav_path.toggled.connect(
            lambda on: on and self.nav_free.setChecked(False))
        self.nav_free.toggled.connect(
            lambda on: on and self.nav_path.setChecked(False))
        self.reloc_mode = QPushButton("Relocate")
        self.reloc_mode.setCheckable(True)      # colored toggle
        self.reloc_mode.setToolTip("toggle on, then press at the robot's real "
                                   "position and drag toward its heading, "
                                   "release to relocate (2002)")
        self.reloc_mode.setStyleSheet(self._reloc_btn_style(False))
        self.reloc_mode.toggled.connect(self._set_reloc_mode)
        self.show_laser = QCheckBox("Show laser")
        self.show_laser.setToolTip("overlay the robot's live laser scan (1009)")
        self.show_laser.toggled.connect(self._set_show_laser)
        self.show_laser.setChecked(True)        # laser overlay on by default
        self.pull_map = QPushButton("Pull Map")
        self.pull_map.setToolTip("download the robot's current map (4011), "
                                 "save it as a local .smap file, and redraw "
                                 "it on screen")
        self.push_map = QPushButton("Push Map")
        self.push_map.setToolTip("upload a local .smap file to the robot "
                                 "and apply it (4010)")
        self.load_map = QPushButton("Load Map")
        self.load_map.setToolTip("open a local .smap file and display it "
                                 "(does not upload to the robot)")
        self.map_start = QPushButton("Start Mapping")
        self.map_start.setToolTip("start SLAM map scanning (6100); a mapping-"
                                  "parameters dialog opens, then drive with jog")
        self.map_save = QPushButton("Save")
        self.map_save.setToolTip("save the built map to a local .smap file")
        self.map_save.setEnabled(False)
        self.map_complete = QPushButton("Complete Scan")
        self.map_complete.setToolTip("finish scanning: end SLAM (6101) and "
                                     "generate the final map (1025) to save/push")
        self.map_complete.setEnabled(False)
        self._scanned = None                    # last built map (for Save)
        # --- manual jog (open-loop 2010) driven by the keyboard ------------
        self.jog_mode = QCheckBox("Jog mode")
        self.jog_mode.setToolTip(
            "drive the robot by keyboard while watching the map:\n"
            "  W/↑ forward   S/↓ back   A/← turn left   D/→ turn right\n"
            "  Q strafe left   E strafe right   (release to stop)\n"
            "only works on this tab and never while typing in a field")
        self.jog_mode.toggled.connect(self._set_jog_mode)
        self.jog_lin = QDoubleSpinBox()
        self.jog_lin.setRange(0.0, 1.5)
        self.jog_lin.setSingleStep(0.05)
        self.jog_lin.setValue(0.2)
        self.jog_lin.setSuffix(" m/s")
        self.jog_lin.setToolTip("jog linear speed")
        self.jog_ang = QDoubleSpinBox()
        self.jog_ang.setRange(0.0, 90.0)
        self.jog_ang.setSingleStep(5.0)
        self.jog_ang.setValue(30.0)
        self.jog_ang.setSuffix(" deg/s")
        self.jog_ang.setToolTip("jog rotation speed")

        top = QHBoxLayout()
        top.addWidget(QLabel("max speed:"))
        top.addWidget(self.speed)
        top.addWidget(QLabel("max rot:"))
        top.addWidget(self.wspeed)
        top.addWidget(self.reloc_mode)
        top.addWidget(self.nav_path)
        top.addWidget(self.nav_free)
        top.addWidget(self.show_laser)
        top.addWidget(self.push_map)
        top.addWidget(self.pull_map)
        top.addWidget(self.load_map)
        top.addStretch(1)
        top.addWidget(self.map_start)
        top.addWidget(self.map_save)
        top.addWidget(self.map_complete)
        jogrow = QHBoxLayout()
        jogrow.addWidget(self.jog_mode)
        jogrow.addWidget(QLabel("jog speed:"))
        jogrow.addWidget(self.jog_lin)
        jogrow.addWidget(QLabel("jog rot:"))
        jogrow.addWidget(self.jog_ang)
        self.hint = QLabel("click a node to move (auto-routed); "
                           "wheel = zoom, drag = pan")
        self.hint.setWordWrap(True)
        jogrow.addWidget(self.hint, 1)

        # --- node/path editor ---------------------------------------------
        self._raw_smap = None                   # last downloaded map
        self._edit_smap = None                  # working copy being edited
        self._sel_node = None                   # selected node name (panel)
        self._undo_stack = []                   # snapshots for Undo (Ctrl+Z)
        self._redo_stack = []                   # snapshots for Redo (Ctrl+Y)
        self._move_gesture = False              # a node-move drag is in progress
        self.edit_mode = QPushButton("Edit")
        self.edit_mode.setCheckable(True)       # colored toggle (like Seize)
        self.edit_mode.setToolTip("enter map editing (nodes / paths)")
        self.edit_mode.setMinimumHeight(34)
        self.edit_mode.setMinimumWidth(96)
        self.edit_mode.setStyleSheet(self._edit_btn_style(False))
        self.edit_mode.toggled.connect(self._set_edit_mode)
        # S/N/P/D icon tool palette (RoboShop-style), sits in the edit row
        self.tool_select = QPushButton("S")
        self.tool_select.setToolTip("Select / move")
        self.tool_node = QPushButton("N")
        self.tool_node.setToolTip("Add node — click-drag sets heading")
        self.tool_path = QPushButton("P")
        self.tool_path.setToolTip("Connect path")
        self.tool_delete = QPushButton("D")
        self.tool_delete.setToolTip("Delete node / path (or select + Del key)")
        self.tool_group = QButtonGroup(self)
        self.tool_group.setExclusive(True)
        for b in (self.tool_select, self.tool_node, self.tool_path,
                  self.tool_delete):
            b.setCheckable(True)
            b.setFixedSize(36, 36)
            self.tool_group.addButton(b)
        self.edit_undo = QPushButton("↶ Undo")
        self.edit_undo.setToolTip("undo the last map edit (Ctrl+Z)")
        self.edit_redo = QPushButton("↷ Redo")
        self.edit_redo.setToolTip("redo the last undone edit (Ctrl+Y)")
        self.edit_save = QPushButton("Save Map")
        self.edit_save.setToolTip("save the edited map to a local .smap file")
        self.edit_apply = QPushButton("Apply (Push)")
        self.edit_apply.setToolTip("push the edited map to the robot (4010)")
        for b in (self.tool_select, self.tool_node, self.tool_path,
                  self.tool_delete, self.edit_undo, self.edit_redo,
                  self.edit_save, self.edit_apply):
            b.setEnabled(False)
        editrow = QHBoxLayout()
        editrow.addWidget(self.edit_mode)
        editrow.addWidget(self.edit_undo)
        editrow.addWidget(self.edit_redo)
        editrow.addWidget(self.edit_save)
        editrow.addWidget(self.edit_apply)
        editrow.addSpacing(28)              # gap before the S/N/P/D tool palette
        editrow.addWidget(self.tool_select)
        editrow.addWidget(self.tool_node)
        editrow.addWidget(self.tool_path)
        editrow.addWidget(self.tool_delete)
        editrow.addStretch(1)

        # right-side map property panel (RoboShop-style), read-only metadata
        self.map_box = QGroupBox("Map Property")
        self.map_box.setMaximumWidth(230)
        mgrid = QGridLayout()
        mgrid.setVerticalSpacing(3)
        self.map_prop_labels = {}
        map_rows = ["Name", "Version", "Resolution", "Width", "Height",
                    "Min Pos", "Max Pos", "Area", "Spots", "Locations",
                    "Paths"]
        for i, key in enumerate(map_rows):
            mgrid.addWidget(QLabel(key + ":"), i, 0)
            val = QLabel("-")
            val.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            self.map_prop_labels[key] = val
            mgrid.addWidget(val, i, 1)
        self.map_box.setLayout(mgrid)

        # right-side node property panel (RoboShop-style), shown on selection
        self.node_box = QGroupBox("Node")
        self.node_box.setMaximumWidth(230)
        self.node_type = QComboBox()
        self.node_type.addItems(["LocationMark", "LandMark", "ChargePoint",
                                 "ParkPoint"])
        self.node_type.setEditable(True)
        self.node_type.currentTextChanged.connect(
            lambda t: self._edit_node_field("type", t))
        ngrid = QGridLayout()
        ngrid.setVerticalSpacing(3)
        ngrid.addWidget(QLabel("Type:"), 0, 0)
        ngrid.addWidget(self.node_type, 0, 1)
        self.node_fields = {}
        text_rows = [("Name", "name"), ("Label", "label"),
                     ("Description", "desc"), ("X (m)", "x"), ("Y (m)", "y"),
                     ("Angle (deg)", "angle")]
        for i, (label, key) in enumerate(text_rows, start=1):
            ngrid.addWidget(QLabel(label + ":"), i, 0)
            box = QLineEdit()
            box.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            box.editingFinished.connect(
                lambda k=key, w=box: self._edit_node_field(k, w.text()))
            self.node_fields[key] = box
            ngrid.addWidget(box, i, 1)
        # dynamic boolean attributes (spin, pgv*, ...) from the node's property
        self.attr_box = QGroupBox("Attributes")
        self.attr_layout = QVBoxLayout(self.attr_box)
        self.attr_layout.setSpacing(2)
        nbl = QVBoxLayout(self.node_box)
        nbl.addLayout(ngrid)
        nbl.addWidget(self.attr_box)
        nbl.addStretch(1)
        self.node_box.setVisible(False)

        # right-side path (edge) property panel, shown when an edge is selected
        self._sel_edge = None
        self.edge_box = QGroupBox("Path")
        self.edge_box.setMaximumWidth(230)
        self.edge_type_lbl = QLabel("-")
        self.edge_dir_lbl = QLabel("-")
        self.edge_form = QGridLayout()
        self.edge_form.setVerticalSpacing(3)
        _edge_inner = QWidget()
        _edge_inner.setLayout(self.edge_form)
        self.edge_tabs = QTabBar()              # per-direction tabs (a→b, b→a)
        self.edge_tabs.currentChanged.connect(self._on_edge_tab)
        self._edge_dirs = []                    # (a, b) per tab index
        self._sel_edge_dir = None               # currently shown (a, b)
        ebl = QVBoxLayout(self.edge_box)
        ebl.addWidget(QLabel("Type:"))
        ebl.addWidget(self.edge_type_lbl)
        ebl.addWidget(QLabel("Direction:"))
        ebl.addWidget(self.edge_dir_lbl)
        ebl.addWidget(self.edge_tabs)
        ebl.addWidget(QLabel("Attributes:"))
        ebl.addWidget(_edge_inner)
        ebl.addStretch(1)
        self.edge_box.setVisible(False)

        # batch panel: shown when multiple nodes OR paths are selected, to set
        # a property (e.g. maxspeed) on all of them at once
        self._batch_kind = None
        self._batch_nodes = []
        self._batch_edges = []
        self._batch_widgets = {}
        self.batch_box = QGroupBox("Batch")
        self.batch_box.setMaximumWidth(230)
        self.batch_form = QGridLayout()
        self.batch_form.setVerticalSpacing(3)
        _bw = QWidget()
        _bw.setLayout(self.batch_form)
        self.btn_batch_apply = QPushButton("Apply to selected")
        self.btn_batch_apply.clicked.connect(self._apply_batch)
        bbl = QVBoxLayout(self.batch_box)
        bbl.addWidget(QLabel("check a field + set value → Apply"))
        bbl.addWidget(_bw)
        bbl.addWidget(self.btn_batch_apply)
        bbl.addStretch(1)
        self.batch_box.setVisible(False)

        # fixed-width right panel so showing/hiding a property box never
        # resizes the map view (which would re-fit and make the map jump)
        self.prop_panel = QWidget()
        self.prop_panel.setFixedWidth(240)
        ppl = QVBoxLayout(self.prop_panel)
        ppl.setContentsMargins(0, 0, 0, 0)
        ppl.addWidget(self.map_box)
        ppl.addWidget(self.node_box)
        ppl.addWidget(self.edge_box)
        ppl.addWidget(self.batch_box)
        ppl.addStretch(1)

        body = QHBoxLayout()
        body.addWidget(self.view, 1)
        body.addWidget(self.prop_panel)

        lay = QVBoxLayout(self)
        lay.addLayout(top)
        lay.addLayout(jogrow)
        lay.addLayout(editrow)
        lay.addLayout(body, 1)
        self.view.station_clicked.connect(self._on_click)
        self.view.relocate_pose.connect(self.relocate_requested)
        # one relocate gesture disarms the toggle (single-shot relocate)
        self.view.relocate_pose.connect(
            lambda *_: self.reloc_mode.setChecked(False))
        self.pull_map.clicked.connect(self._pull_map)
        self.push_map.clicked.connect(self._push_map)
        self.load_map.clicked.connect(self._load_map_file)
        self.map_start.clicked.connect(self._start_mapping)
        self.map_save.clicked.connect(self._save_map)
        self.map_complete.clicked.connect(self._complete_scan)
        self.edit_save.clicked.connect(self._save_edited)
        self.edit_apply.clicked.connect(self._apply_edited)
        self.edit_undo.clicked.connect(self._undo)
        self.edit_redo.clicked.connect(self._redo)
        self.view.edit_gesture_end.connect(self._end_move_gesture)
        self.view.edit_cancel.connect(self._cancel_to_select)
        # Ctrl+Z / Ctrl+Y trigger undo/redo (only fire while editing)
        QShortcut(QKeySequence.Undo, self, activated=self._undo)
        QShortcut(QKeySequence.Redo, self, activated=self._redo)
        QShortcut(QKeySequence("Ctrl+Y"), self, activated=self._redo)
        self.tool_select.toggled.connect(self._set_edit_tool)
        self.tool_node.toggled.connect(self._set_edit_tool)
        self.tool_path.toggled.connect(self._set_edit_tool)
        self.tool_delete.toggled.connect(self._set_edit_tool)
        self.view.edit_add_node.connect(self._edit_add_node)
        self.view.edit_move_node.connect(self._edit_move_node)
        self.view.edit_link_node.connect(self._edit_link_node)
        self.view.edit_delete_node.connect(self._edit_delete_node)
        self.view.node_selected.connect(self.on_node_selected)
        self.view.edge_selected.connect(self.on_edge_selected)
        self.view.selection_changed.connect(self.on_selection_changed)
        # keyboard jog is handled by the map view, but only while IT has focus
        self.view.jog_key = self._on_jog_key
        self.view.jog_stop = self.worker.stop_jog

    def _set_jog_mode(self, on):
        # safety: leaving jog mode must halt any held motion immediately
        if not on:
            self.worker.stop_jog()
        else:
            self.edit_mode.setChecked(False)   # modes are mutually exclusive
            self.reloc_mode.setChecked(False)
            self.view.setFocus()      # so WASD works right after checking
        self.hint.setText(
            "JOG (map focused): W/↑ fwd  S/↓ back  A/← turn L  D/→ turn R  "
            "Q/E strafe  (release = stop; click map to re-focus)" if on else
            "click a node to move (auto-routed); wheel = zoom, drag = pan")

    def _on_jog_key(self, key, pressed):
        """Called by the map view on key press/release. Returns True if the
        key was a jog key and was consumed. Only acts when Jog mode is on."""
        if not self.jog_mode.isChecked():
            return False
        vel = self.jog_velocity_for(key)
        if vel is None:
            return False
        if pressed:
            self.worker.set_jog(*vel)
        else:
            self.worker.stop_jog()
        return True

    def jog_velocity_for(self, key):
        """Map a Qt key to a jog velocity (vx, vy, w), or None if not a jog key."""
        lin = self.jog_lin.value()
        ang = math.radians(self.jog_ang.value())
        table = {
            Qt.Key_W: (lin, 0.0, 0.0), Qt.Key_Up: (lin, 0.0, 0.0),
            Qt.Key_S: (-lin, 0.0, 0.0), Qt.Key_Down: (-lin, 0.0, 0.0),
            Qt.Key_A: (0.0, 0.0, ang), Qt.Key_Left: (0.0, 0.0, ang),
            Qt.Key_D: (0.0, 0.0, -ang), Qt.Key_Right: (0.0, 0.0, -ang),
            Qt.Key_Q: (0.0, lin, 0.0),
            Qt.Key_E: (0.0, -lin, 0.0),
        }
        return table.get(key)

    def _set_reloc_mode(self, on):
        if on:
            self.edit_mode.setChecked(False)   # modes are mutually exclusive
            self.jog_mode.setChecked(False)
        self.view.relocate_mode = on
        self.reloc_mode.setStyleSheet(self._reloc_btn_style(on))
        self.hint.setText(
            "RELOCATE: press at robot position, drag toward heading, release"
            if on else "click a node to move (auto-routed); "
                       "wheel = zoom, drag = pan")

    def _set_show_laser(self, on):
        self.worker.set_laser(on)
        if not on:
            self.view.set_laser([])

    def _pull_map(self):
        from PyQt5.QtWidgets import QFileDialog
        name = self.shared.get("map_name") or "map"
        path, _ = QFileDialog.getSaveFileName(
            self, "Pull map from robot (4011)", name + ".smap",
            "SEER map (*.smap *.json);;All (*)")
        if not path:
            return
        self.worker.request_pull_map(path)
        self.hint.setText("pulling map (4011) -> %s (also redrawing)" % path)

    def _push_map(self):
        from PyQt5.QtWidgets import QFileDialog
        path, _ = QFileDialog.getOpenFileName(
            self, "Push map file to robot (4010)", "",
            "SEER map (*.smap *.json);;All (*)")
        if not path:
            return
        try:
            import json as _json
            with open(path, encoding="utf-8") as f:
                smap = _json.load(f)
        except (OSError, ValueError) as exc:
            self.hint.setText("push aborted, cannot read file: %s" % exc)
            return
        if QMessageBox.question(
                self, "Push map",
                "Upload this map to the robot and apply it (4010)?\n%s\n"
                "The robot stores/switches to this map — make sure it is safe."
                % path,
                QMessageBox.Yes | QMessageBox.No) != QMessageBox.Yes:
            return
        self.worker.request_push_map(smap)
        self.hint.setText("push requested (4010): %s" % path)

    def _load_map_file(self):
        """Open a local .smap file and display it (no upload to the robot)."""
        import os
        from PyQt5.QtWidgets import QFileDialog
        path, _ = QFileDialog.getOpenFileName(
            self, "Load map file (local)", "",
            "SEER map (*.smap *.json);;All (*)")
        if not path:
            return
        try:
            import json as _json
            with open(path, encoding="utf-8") as f:
                raw = _json.load(f)
            points, curves, stations, graph = parse_smap(raw)
        except (OSError, ValueError) as exc:
            self.hint.setText("load aborted, cannot read map: %s" % exc)
            return
        name = smap_metadata(raw).get("name") or os.path.basename(path)
        self.local_map_loaded.emit({"name": name, "points": points,
                                    "curves": curves, "stations": stations,
                                    "graph": graph, "raw": raw})
        self.hint.setText("loaded local map: %s" % path)

    # -- SLAM mapping ------------------------------------------------------

    def _mapping_params_dialog(self):
        """RoboShop-style 'Configure Mapping Parameters'. Returns a params dict
        or None if cancelled. Only slam_type/real_time are in the 6100 doc; the
        rest mirror RoboShop and are sent best-effort (robot may ignore them)."""
        from PyQt5.QtWidgets import QDialog, QDialogButtonBox, QFormLayout
        dlg = QDialog(self)
        dlg.setWindowTitle("Configure Mapping Parameters")
        form = QFormLayout(dlg)
        # (label, key, default, min, max, step, decimals)
        specs = [
            ("Laser distance (m)", "laser_range", 40.0, 0.0, 100.0, 1.0, 2),
            ("Laser angle (deg)", "laser_angle", 520.0, 0.0, 720.0, 1.0, 2),
            ("Map resolution (m)", "resolution", 0.02, 0.005, 1.0, 0.005, 3),
            ("Distance update step (m)", "update_dist", 0.20, 0.0, 5.0, 0.05, 2),
            ("Angle update step (deg)", "update_angle", 2.86, 0.0, 90.0, 0.1, 2),
            ("Reflection intensity threshold", "intensity", 150.0, 0.0, 255.0,
             1.0, 2),
            ("LoopClosure score", "loop_closure", 0.60, 0.0, 1.0, 0.05, 2),
        ]
        boxes = {}
        for label, key, val, lo, hi, step, dec in specs:
            sb = QDoubleSpinBox()
            sb.setRange(lo, hi)
            sb.setSingleStep(step)
            sb.setDecimals(dec)
            sb.setValue(val)
            form.addRow(label + ":", sb)
            boxes[key] = sb
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(dlg.accept)
        buttons.rejected.connect(dlg.reject)
        form.addRow(buttons)
        if dlg.exec_() != QDialog.Accepted:
            return None
        return {k: sb.value() for k, sb in boxes.items()}

    def _start_mapping(self):
        params = self._mapping_params_dialog()
        if params is None:
            return
        self.worker.request_start_mapping(slam_type=1, real_time=False,
                                          params=params)
        self.map_start.setEnabled(False)
        self.map_complete.setEnabled(True)
        self.map_save.setEnabled(False)
        self._scanned = None
        self.jog_mode.setChecked(True)          # so the user can drive at once
        self.hint.setText("MAPPING: drive with jog (WASD) to scan; "
                          "Complete Scan when done")

    def _complete_scan(self):
        self.worker.request_stop_mapping()
        self.map_complete.setEnabled(False)
        self.hint.setText("mapping: finishing, generating the final map...")

    def _save_map(self):
        if not self._scanned:
            self.hint.setText("no built map yet — Complete Scan first")
            return
        from PyQt5.QtWidgets import QFileDialog
        path, _ = QFileDialog.getSaveFileName(
            self, "Save built map", "scanned.smap",
            "SEER map (*.smap *.json);;All (*)")
        if not path:
            return
        try:
            import json as _json
            with open(path, "w", encoding="utf-8") as f:
                _json.dump(self._scanned, f, ensure_ascii=False, indent=2)
            self.hint.setText("built map saved to %s" % path)
        except OSError as exc:
            self.hint.setText("save failed: %s" % exc)

    def on_slam(self, status):
        names = {0: "idle", 1: "2D", 2: "2D real-time", 3: "3D",
                 4: "real-time"}
        if status:
            self.hint.setText("MAPPING (%s): drive with jog to scan; "
                              "Complete Scan when done"
                              % names.get(status, status))

    def on_map_scanned(self, smap):
        # scan finalized -> keep it for Save, offer to save now, then to push
        self._scanned = smap
        self.map_start.setEnabled(True)
        self.map_complete.setEnabled(False)
        self.map_save.setEnabled(True)
        self.hint.setText("scan complete — map built. Save and/or Push it.")
        self._save_map()
        if QMessageBox.question(
                self, "Push scanned map",
                "Push the scanned map to the robot and apply it now (4010)?",
                QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            self.worker.request_push_map(smap)
            self.hint.setText("scanned map pushed (4010)")

    # -- node/path editor --------------------------------------------------

    def set_raw_smap(self, raw):
        self._raw_smap = raw
        self._refresh_map_props()

    @staticmethod
    def _edit_btn_style(active):
        # green filled when editing (mirrors the Seize/Pause colored toggles)
        if active:
            return ("QPushButton{background:#16a34a;color:#fff;font-weight:bold;"
                    "border:2px solid #14532d;border-radius:4px;"
                    "padding:3px 12px;}")
        return ""

    @staticmethod
    def _reloc_btn_style(active):
        # amber filled while relocate mode is armed (distinct from Edit green)
        if active:
            return ("QPushButton{background:#f59e0b;color:#111;font-weight:bold;"
                    "border:2px solid #b45309;border-radius:4px;"
                    "padding:3px 12px;}")
        return ""

    def _set_nonedit_controls(self, enabled):
        """Enable/disable everything else so Edit is the only active mode:
        no Pull/Push, no navigation, no mapping, no relocate/jog while editing."""
        for w in (self.pull_map, self.push_map, self.load_map, self.nav_path,
                  self.nav_free, self.map_start, self.reloc_mode, self.jog_mode):
            w.setEnabled(enabled)

    def _set_edit_mode(self, on):
        if on:
            if not self._raw_smap:
                self.edit_mode.setChecked(False)
                self.hint.setText("no map to edit — connect / load a map first")
                return
            import copy
            self._edit_smap = copy.deepcopy(self._raw_smap)
            self._undo_stack.clear()            # fresh history per edit session
            self._redo_stack.clear()
            self._move_gesture = False
            self.jog_mode.setChecked(False)
            self.reloc_mode.setChecked(False)
            self._set_nonedit_controls(False)   # lock out non-edit actions
            self.view.edit_mode = True
            self.view.edit_selected = None
            for b in (self.tool_select, self.tool_node, self.tool_path,
                      self.tool_delete, self.edit_save, self.edit_apply):
                b.setEnabled(True)
            self.tool_select.setChecked(True)
            self.view.edit_tool = "select"
            self.edit_mode.setText("Exit Edit")
            self.edit_mode.setStyleSheet(self._edit_btn_style(True))
            self._refresh_edit_view()           # populate edit_edges (links) now
            self.view.setFocus()
            self.hint.setText("EDIT — pick Node (click to add) or Path "
                              "(drag node→node); drag to move, Delete to remove")
        else:
            dirty = (self._edit_smap is not None
                     and self._raw_smap is not None
                     and self._edit_smap != self._raw_smap)
            if dirty:
                btn = QMessageBox.question(
                    self, "Unsaved map edits",
                    "You have unsaved map edits. Save them to the current "
                    "map?",
                    QMessageBox.Save | QMessageBox.Discard
                    | QMessageBox.Cancel,
                    QMessageBox.Save)
                if btn == QMessageBox.Cancel:
                    # stay in edit mode without re-triggering this handler
                    self.edit_mode.blockSignals(True)
                    self.edit_mode.setChecked(True)
                    self.edit_mode.blockSignals(False)
                    return
                if btn == QMessageBox.Save:
                    # commit the working copy; user still uses Save/Apply to
                    # persist to disk / push to the robot
                    self._raw_smap = self._edit_smap
                # Discard: leave self._raw_smap as the original
            self.view.edit_mode = False
            self.tool_group.setExclusive(False)
            for b in (self.tool_select, self.tool_node, self.tool_path,
                      self.tool_delete):
                b.setChecked(False)
            self.tool_group.setExclusive(True)
            self.view.edit_tool = "select"
            for b in (self.tool_select, self.tool_node, self.tool_path,
                      self.tool_delete, self.edit_save, self.edit_apply):
                b.setEnabled(False)
            self._edit_smap = None
            # re-render from the committed/original map so discarded edits
            # vanish and saved edits show cleanly
            if self._raw_smap:
                pts, curves, stations, graph = parse_smap(self._raw_smap)
                self.view.set_map({"points": pts, "curves": curves,
                                   "stations": stations}, refit=False)
                self.view.edit_edges = smap_edge_pairs(self._raw_smap)
                self.shared["graph"] = graph
            self.node_box.setVisible(False)
            self.edge_box.setVisible(False)
            self._sel_node = None
            self.view.edit_selected = None
            self.view.edit_sel_edge = None
            self._set_nonedit_controls(True)    # restore non-edit actions
            self.edit_mode.setText("Edit")
            self.edit_mode.setStyleSheet(self._edit_btn_style(False))
            self._refresh_map_props()
            self._undo_stack.clear()
            self._redo_stack.clear()
            self.view.update()
            self.hint.setText("click a node to view its properties; "
                              "wheel = zoom, drag = pan")
        self._update_undo_buttons()             # enable/disable Undo/Redo
        # re-lock/unlock the property inputs for the new mode
        self._apply_panel_editable()

    def _set_edit_tool(self, _checked=False):
        if self.tool_node.isChecked():
            self.view.edit_tool = "node"
            self.hint.setText("NODE tool: click-drag on the map to add a node "
                              "(drag direction = heading)")
        elif self.tool_path.isChecked():
            self.view.edit_tool = "path"
            self.hint.setText("PATH tool: press a node and drag onto another "
                              "node to connect (straight path)")
        elif self.tool_delete.isChecked():
            self.view.edit_tool = "delete"
            self.hint.setText("DELETE tool: click a node or path to delete it")
        else:
            self.view.edit_tool = "select"
            self.hint.setText("SELECT: click a node to edit it, drag to move")
        self.view.setFocus()

    def _refresh_edit_view(self):
        if not self._edit_smap:
            return
        pts, curves, stations, graph = parse_smap(self._edit_smap)
        self.view.set_map({"points": pts, "curves": curves,
                           "stations": stations}, refit=False)
        self.view.edit_edges = smap_edge_pairs(self._edit_smap)
        self.shared["graph"] = graph            # keep route preview in sync
        self._refresh_map_props()

    def _edit_add_node(self, x, y, angle=0.0):
        self._push_undo()
        name = smap_next_name(self._edit_smap)
        smap_add_station(self._edit_smap, name, x, y)
        if angle:
            smap_set_station_dir(self._edit_smap, name, angle)
        self.view.edit_selected = name
        self._refresh_edit_view()
        self.on_node_selected(name)             # show it in the property panel
        self.hint.setText("added node %s at (%.2f, %.2f) heading %.0f°"
                          % (name, x, y, math.degrees(angle)))

    def _edit_move_node(self, name, x, y):
        if not self._move_gesture:              # snapshot once per drag, not per px
            self._push_undo()
            self._move_gesture = True
        smap_move_station(self._edit_smap, name, x, y)
        self._refresh_edit_view()
        if name == self._sel_node:              # keep the panel in sync
            self.node_fields["x"].setText("%.3f" % x)
            self.node_fields["y"].setText("%.3f" % y)

    def _edit_link_node(self, a, b):
        self._push_undo()
        added = smap_toggle_edge(self._edit_smap, a, b)
        if not added:                           # edge removed -> drop stale sel
            self._clear_edge_selection_if({a, b})
        self._refresh_edit_view()
        self.hint.setText("%s path %s <-> %s"
                          % ("added" if added else "removed", a, b))

    def _clear_edge_selection_if(self, gone_nodes):
        """Clear the selected-edge highlight/panel if it touches gone_nodes."""
        sel = self._sel_edge or self.view.edit_sel_edge
        if sel and set(sel) & set(gone_nodes):
            self.view.edit_sel_edge = None
            self._sel_edge = None
            self.edge_box.setVisible(False)

    # -- undo / redo (edit mode only) --------------------------------------
    _UNDO_LIMIT = 50

    def _push_undo(self):
        """Snapshot the working map before a mutation; drops the redo history."""
        if self._edit_smap is None:
            return
        import copy
        self._undo_stack.append(copy.deepcopy(self._edit_smap))
        if len(self._undo_stack) > self._UNDO_LIMIT:
            self._undo_stack.pop(0)
        self._redo_stack.clear()
        self._update_undo_buttons()

    def _end_move_gesture(self):
        self._move_gesture = False              # next move drag snapshots again

    def _cancel_to_select(self):
        """Esc in the editor: revert the active tool to Select (S)."""
        if not self.tool_select.isChecked():
            self.tool_select.setChecked(True)   # fires _set_edit_tool -> "select"
        else:
            self.view.edit_tool = "select"
        self.view.setFocus()

    def _undo(self):
        if not self.edit_mode.isChecked() or not self._undo_stack:
            return
        import copy
        self._redo_stack.append(copy.deepcopy(self._edit_smap))
        self._edit_smap = self._undo_stack.pop()
        self._after_undo_redo("undo")

    def _redo(self):
        if not self.edit_mode.isChecked() or not self._redo_stack:
            return
        import copy
        self._undo_stack.append(copy.deepcopy(self._edit_smap))
        self._edit_smap = self._redo_stack.pop()
        self._after_undo_redo("redo")

    def _after_undo_redo(self, what):
        # the restored map may not contain the previously selected item
        self.view.edit_selected = None
        self._sel_node = None
        self.node_box.setVisible(False)
        self.view.edit_sel_edge = None
        self._sel_edge = None
        self.edge_box.setVisible(False)
        self._refresh_edit_view()
        self._update_undo_buttons()
        self.hint.setText("%s (%d undo / %d redo left)"
                          % (what, len(self._undo_stack),
                             len(self._redo_stack)))

    def _update_undo_buttons(self):
        editing = self.edit_mode.isChecked()
        self.edit_undo.setEnabled(editing and bool(self._undo_stack))
        self.edit_redo.setEnabled(editing and bool(self._redo_stack))

    def _edit_delete_node(self, name):
        self._push_undo()
        smap_delete_station(self._edit_smap, name)
        if self.view.edit_selected == name:
            self.view.edit_selected = None
        if self._sel_node == name:
            self._sel_node = None
            self.node_box.setVisible(False)
        self._clear_edge_selection_if({name})   # its edges are gone too
        self._refresh_edit_view()
        self.hint.setText("deleted node %s" % name)

    def _refresh_map_props(self):
        """Fill the read-only Map Property panel from the current map."""
        smap = self._cur_smap()
        if not smap:
            for lbl in self.map_prop_labels.values():
                lbl.setText("-")
            return
        md = smap_metadata(smap)
        res = md["resolution"]
        L = self.map_prop_labels
        L["Name"].setText(str(md["name"]) or "-")
        L["Version"].setText(str(md["version"]) or "-")
        L["Resolution"].setText(
            "%.3f" % res if isinstance(res, (int, float)) else str(res) or "-")
        L["Width"].setText("%.3f m" % md["width"])
        L["Height"].setText("%.3f m" % md["height"])
        L["Min Pos"].setText("%.3f, %.3f" % (md["min_x"], md["min_y"]))
        L["Max Pos"].setText("%.3f, %.3f" % (md["max_x"], md["max_y"]))
        L["Area"].setText("%.3f m²" % md["area"])
        L["Spots"].setText("%d" % md["spots"])
        L["Locations"].setText("%d" % md["locations"])
        L["Paths"].setText("%d" % md["paths"])

    def _cur_smap(self):
        """The map to read properties from: the edit copy if editing, else the
        last downloaded map (so the panel can show values read-only too)."""
        return self._edit_smap if self._edit_smap else self._raw_smap

    def _apply_panel_editable(self):
        """Inputs are editable only in edit mode; otherwise read-only."""
        editable = self.edit_mode.isChecked()
        for w in self.node_fields.values():
            w.setReadOnly(not editable)
        self.node_type.setEnabled(editable)
        for i in range(self.attr_layout.count()):
            w = self.attr_layout.itemAt(i).widget()
            if w:
                w.setEnabled(editable)
        # edge attributes: enable checkbox works in edit mode; its value widget
        # is usable only when edit mode AND the attribute is enabled (checked)
        for chk, w in getattr(self, "_edge_widgets", {}).values():
            chk.setEnabled(editable)
            on = editable and chk.isChecked()
            if isinstance(w, QLineEdit):
                w.setReadOnly(not on)
            else:
                w.setEnabled(on)

    # -- multi-selection batch editing ------------------------------------

    def on_selection_changed(self, nodes, edges):
        """Route multi-selection: 1 -> single panel, >1 -> batch panel."""
        edges = [tuple(e) for e in edges]
        if len(nodes) > 1:
            self._show_batch("node", nodes, [])
        elif len(nodes) == 1 and not edges:
            self.batch_box.setVisible(False)
            self.on_node_selected(nodes[0])
        elif len(edges) > 1:
            self._show_batch("edge", [], edges)
        elif len(edges) == 1 and not nodes:
            self.batch_box.setVisible(False)
            self.on_edge_selected(*edges[0])
        else:
            self.node_box.setVisible(False)
            self.edge_box.setVisible(False)
            self.batch_box.setVisible(False)

    def _show_batch(self, kind, nodes, edges):
        from PyQt5.QtWidgets import QLineEdit
        self.node_box.setVisible(False)
        self.edge_box.setVisible(False)
        while self.batch_form.count():
            w = self.batch_form.takeAt(0).widget()
            if w:
                w.deleteLater()
        self._batch_kind = kind
        self._batch_nodes = list(nodes)
        self._batch_edges = list(edges)
        self._batch_widgets = {}
        if kind == "edge":
            self.batch_box.setTitle("Batch — %d paths" % len(edges))
            specs = [("direction", "enum"), ("movestyle", "int"),
                     ("maxspeed", "double"), ("holdDir", "double")]
        else:
            self.batch_box.setTitle("Batch — %d nodes" % len(nodes))
            specs = [("type", "class"), ("angle", "double")]
        for r, (key, kind2) in enumerate(specs):
            chk = QCheckBox(key)
            self.batch_form.addWidget(chk, r, 0)
            if kind2 == "enum":
                w = QComboBox()
                w.addItems(["forward", "backward"])
            elif kind2 == "class":
                w = QComboBox()
                w.addItems(["LandMark", "LocationMark", "ChargePoint",
                            "ParkPoint"])
            else:
                w = QLineEdit()
                w.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            self.batch_form.addWidget(w, r, 1)
            self._batch_widgets[key] = (chk, w, kind2)
        self.batch_box.setVisible(True)

    def _apply_batch(self):
        if not self._edit_smap or not self._batch_kind:
            return
        for key, (chk, w, kind2) in self._batch_widgets.items():
            if not chk.isChecked():
                continue
            try:
                if self._batch_kind == "edge":
                    typ = "int" if kind2 in ("enum", "int") else "double"
                    if kind2 == "enum":
                        value = w.currentIndex()
                    elif kind2 == "int":
                        value = int(float(w.text()))
                    else:
                        value = float(w.text())
                    for a, b in self._batch_edges:
                        smap_add_edge_prop(self._edit_smap, a, b, key, typ, value)
                        smap_add_edge_prop(self._edit_smap, b, a, key, typ, value)
                else:                            # node batch
                    for name in self._batch_nodes:
                        if key == "type":
                            smap_set_station_class(self._edit_smap, name,
                                                   w.currentText())
                        elif key == "angle":
                            smap_set_station_dir(self._edit_smap, name,
                                                 math.radians(float(w.text())))
            except ValueError:
                continue
        self._refresh_edit_view()

    def on_node_selected(self, name):
        """Populate (or hide) the right-side node property panel."""
        smap = self._cur_smap()
        self.batch_box.setVisible(False)        # single select hides batch
        if not name or not smap:
            self._sel_node = None
            self.node_box.setVisible(False)
            return
        self.edge_box.setVisible(False)         # one panel at a time
        self._sel_edge = None
        ap = _smap_station(smap, name)
        if ap is None:
            self.node_box.setVisible(False)
            return
        self._sel_node = name
        pos = ap.get("pos", {}) if isinstance(ap.get("pos"), dict) else {}
        dir_rad = ap.get("dir", pos.get("dir", 0.0)) or 0.0
        self.node_type.blockSignals(True)
        self.node_type.setCurrentText(ap.get("className", "LocationMark"))
        self.node_type.blockSignals(False)
        self.node_fields["name"].setText(name)
        self.node_fields["label"].setText(str(ap.get("label", "") or ""))
        self.node_fields["desc"].setText(
            str(ap.get("desc", "") or "") if isinstance(ap.get("desc"), str)
            else "")
        self.node_fields["x"].setText("%.3f" % (pos.get("x", 0.0)))
        self.node_fields["y"].setText("%.3f" % (pos.get("y", 0.0)))
        self.node_fields["angle"].setText("%.1f" % math.degrees(dir_rad))
        # rebuild boolean attribute checkboxes from the node's property list
        while self.attr_layout.count():
            w = self.attr_layout.takeAt(0).widget()
            if w:
                w.deleteLater()
        for key, val in smap_station_props(smap, name):
            cb = QCheckBox(key)
            cb.setChecked(val)
            cb.toggled.connect(lambda on, k=key: self._edit_node_prop(k, on))
            self.attr_layout.addWidget(cb)
        self.attr_box.setVisible(self.attr_layout.count() > 0)
        self.node_box.setVisible(True)
        self._apply_panel_editable()

    def _edit_node_field(self, key, text):
        if not self._sel_node or not self._edit_smap:
            return
        self._push_undo()
        name = self._sel_node
        try:
            if key == "type":
                smap_set_station_class(self._edit_smap, name, text)
            elif key == "name":
                new = text.strip()
                if new and new != name and smap_rename_station(
                        self._edit_smap, name, new):
                    self._sel_node = new
                    self.view.edit_selected = new
            elif key in ("label", "desc"):
                smap_set_station_text(self._edit_smap, name, key, text)
            elif key in ("x", "y"):
                x = float(self.node_fields["x"].text())
                y = float(self.node_fields["y"].text())
                smap_move_station(self._edit_smap, name, x, y)
            elif key == "angle":
                smap_set_station_dir(self._edit_smap, name,
                                     math.radians(float(text)))
        except ValueError:
            return
        self._refresh_edit_view()

    def _edit_node_prop(self, key, value):
        if not self._sel_node or not self._edit_smap:
            return
        smap_set_station_prop(self._edit_smap, self._sel_node, key, value)
        self._refresh_edit_view()

    def on_edge_selected(self, a, b):
        """Populate (or hide) the right-side path panel. Each direction
        (a->b, b->a) is a separate curve with its own attributes."""
        smap = self._cur_smap()
        self.batch_box.setVisible(False)        # single select hides batch
        if not a or not b or not smap:
            self._sel_edge = None
            self.edge_box.setVisible(False)
            return
        self.node_box.setVisible(False)
        self._sel_node = None
        self._sel_edge = (a, b)
        self.edge_type_lbl.setText(
            "StraightPath, %.3f m" % smap_edge_length(smap, a, b))
        fwd = smap_has_edge(smap, a, b)
        rev = smap_has_edge(smap, b, a)
        self.edge_dir_lbl.setText("bidirectional" if fwd and rev else "one-way")
        # one tab per existing direction (like RoboShop's a→b / b→a tabs)
        self._edge_dirs = ([(a, b)] if fwd else []) + ([(b, a)] if rev else [])
        self.edge_tabs.blockSignals(True)
        while self.edge_tabs.count():
            self.edge_tabs.removeTab(0)
        for s, e in self._edge_dirs:
            self.edge_tabs.addTab("%s→%s" % (s, e))
        self.edge_tabs.setCurrentIndex(0)
        self.edge_tabs.blockSignals(False)
        if self._edge_dirs:
            self._show_edge_dir(*self._edge_dirs[0])
        self.edge_box.setVisible(True)

    def _on_edge_tab(self, idx):
        if 0 <= idx < len(self._edge_dirs):
            self._show_edge_dir(*self._edge_dirs[idx])

    # path attributes verified present in real SEER maps; each has an "enable"
    # checkbox — checked = the value is used, unchecked = the robot's default
    EDGE_CATALOG = [("direction", "enum"), ("movestyle", "int"),
                    ("maxspeed", "double"), ("holdDir", "double")]
    EDGE_DEFAULTS = {"direction": 0, "movestyle": 0, "maxspeed": 0.0,
                     "holdDir": 0.0}

    def _show_edge_dir(self, a, b):
        """Show the attributes of one directed curve (a->b). Each attribute has
        an enable checkbox: checked = value applied, unchecked = default."""
        self._sel_edge_dir = (a, b)
        while self.edge_form.count():
            w = self.edge_form.takeAt(0).widget()
            if w:
                w.deleteLater()
        smap = self._cur_smap()
        self._edge_widgets = {}                 # key -> (checkbox, value widget)
        for r, (key, kind) in enumerate(self.EDGE_CATALOG):
            cur = smap_edge_prop(smap, a, b, key) if smap else None
            present = cur is not None
            val = cur[1] if present else self.EDGE_DEFAULTS[key]
            chk = QCheckBox(key)                 # enable/use this attribute
            chk.setChecked(present)
            chk.toggled.connect(
                lambda on, k=key, ki=kind: self._toggle_edge_prop(k, ki, on))
            self.edge_form.addWidget(chk, r, 0)
            if kind == "enum":                   # direction: forward/backward
                w = QComboBox()
                w.addItems(["forward", "backward"])
                w.setCurrentIndex(1 if int(val or 0) else 0)
                w.currentIndexChanged.connect(
                    lambda idx, k=key: self._set_edge_value(k, idx))
            else:
                w = QLineEdit(str(val))
                w.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                w.editingFinished.connect(
                    lambda k=key, ww=w: self._set_edge_value(k, ww.text()))
            self.edge_form.addWidget(w, r, 1)
            self._edge_widgets[key] = (chk, w)
        self._apply_panel_editable()

    def _toggle_edge_prop(self, key, kind, on):
        """Enable checkbox: add the property (use value) or remove it (default)."""
        if not self._sel_edge_dir or not self._edit_smap:
            return
        self._push_undo()
        a, b = self._sel_edge_dir
        if on:
            typ = "int" if kind == "enum" else kind
            chk, w = self._edge_widgets.get(key, (None, None))
            value = (w.currentIndex() if kind == "enum"
                     else (w.text() if w else self.EDGE_DEFAULTS[key]))
            smap_add_edge_prop(self._edit_smap, a, b, key, typ, value)
        else:
            smap_remove_edge_prop(self._edit_smap, a, b, key)
        self._apply_panel_editable()
        self._refresh_edit_view()

    def _set_edge_value(self, key, value):
        """Value edited: only applies when its enable checkbox is checked."""
        if not self._sel_edge_dir or not self._edit_smap:
            return
        chk, _w = self._edge_widgets.get(key, (None, None))
        if chk is None or not chk.isChecked():
            return
        self._push_undo()
        a, b = self._sel_edge_dir
        smap_set_edge_prop(self._edit_smap, a, b, key, value)
        self._refresh_edit_view()

    def _save_edited(self):
        if not self._edit_smap:
            return
        from PyQt5.QtWidgets import QFileDialog
        path, _ = QFileDialog.getSaveFileName(
            self, "Save edited map", "edited.smap",
            "SEER map (*.smap *.json);;All (*)")
        if not path:
            return
        try:
            import json as _json
            with open(path, "w", encoding="utf-8") as f:
                _json.dump(self._edit_smap, f, ensure_ascii=False, indent=2)
            self.hint.setText("edited map saved to %s" % path)
        except OSError as exc:
            self.hint.setText("save failed: %s" % exc)

    def _apply_edited(self):
        if not self._edit_smap:
            return
        if QMessageBox.question(
                self, "Apply edited map",
                "Push the edited map to the robot and apply it (4010)?\n"
                "The robot switches to this edited map — make sure it is safe.",
                QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            self.worker.request_push_map(self._edit_smap)
            self.hint.setText("edited map pushed (4010) — leaving edit mode")
            # the pushed map is now authoritative: commit it so leaving edit
            # mode doesn't re-prompt about "unsaved edits", then exit edit mode
            self._raw_smap = self._edit_smap
            self.edit_mode.setChecked(False)

    def _on_click(self, station_id):
        # show the clicked node's properties (read-only unless in edit mode)
        self.on_node_selected(station_id)
        # no nav mode selected -> clicking a node just shows it, never moves
        if not (self.nav_free.isChecked() or self.nav_path.isChecked()):
            return
        speed = self.speed.value()
        wspeed_deg = self.wspeed.value()
        # API wants max_wspeed in rad/s; the UI takes deg/s
        wspeed = math.radians(wspeed_deg) if wspeed_deg else None
        if self.nav_free.isChecked():
            # Free Nav is risky (straight line to the target, ignoring the path
            # network). Warn ONCE per app session, then go straight through.
            if not self._free_nav_warned:
                if QMessageBox.warning(
                        self, "Free Nav",
                        "Free Nav drives the robot straight to the target, "
                        "ignoring the path network.\n"
                        "This warning is shown only once this session.\n\n"
                        "Continue with Free Nav?",
                        QMessageBox.Yes | QMessageBox.No) != QMessageBox.Yes:
                    return
                self._free_nav_warned = True
            s = self.view.by_id.get(station_id)
            if not s:
                return
            # free nav goes straight to the world coordinate — no path preview
            self.view.set_route([])
            self.worker.request_free_goto(s["x"], s["y"], s.get("r", 0.0),
                                          speed or None, wspeed)
            self.hint.setText("free-navigating to %s" % station_id)
            return
        # Path Nav: confirm each click (an accidental click must not launch it)
        limits = []
        if speed:
            limits.append("%.1f m/s" % speed)
        if wspeed_deg:
            limits.append("%.0f deg/s" % wspeed_deg)
        if QMessageBox.question(
                self, "Navigate",
                "Move to '%s' via Path Nav%s?"
                % (station_id,
                   " at " + ", ".join(limits) if limits else ""),
                QMessageBox.Yes | QMessageBox.No) != QMessageBox.Yes:
            return
        # Path Nav: the robot reports its real path (1020) while running; this
        # is just a first guess until that arrives
        route = preview_route(self.shared.get("graph", {}),
                              self.shared.get("station", ""), station_id)
        self.view.set_route(route or [station_id])
        self.worker.request_goto(station_id, speed if speed else None, wspeed)
        self.hint.setText("navigating to %s" % station_id)


class TaskChainTab(QWidget):
    """Build an ordered node sequence and send it as a task chain (3066)."""

    def __init__(self, worker, shared):
        super().__init__()
        self.worker = worker
        self.shared = shared
        self.chain = []                 # ordered [{"id", "dwell"(seconds)}, ...]

        self.combo = QComboBox()
        self.dwell = QDoubleSpinBox()   # per-node wait after arrival, seconds
        self.dwell.setRange(0.0, 3600.0)
        self.dwell.setSingleStep(0.5)
        self.dwell.setDecimals(1)
        self.dwell.setSuffix(" s")
        add = QPushButton("Add")
        add_wait = QPushButton("Wait")          # standalone in-place pause step
        rm = QPushButton("Remove")
        up = QPushButton("Up")
        down = QPushButton("Down")
        clear = QPushButton("Clear")
        self.send = QPushButton("Send Task Chain (3066)")
        self.cancel = QPushButton("Cancel")
        self.listw = QListWidget()
        self.loop = QCheckBox("Loop")           # repeat the whole chain
        self.loop_count = QSpinBox()            # 0 = forever
        self.loop_count.setRange(0, 9999)
        self.loop_count.setSpecialValueText("∞")
        self.loop_count.setSuffix(" x")
        self.status = QLabel("pick nodes in the order you want the robot to go")
        self.status.setWordWrap(True)

        top = QHBoxLayout()
        top.addWidget(QLabel("node:"))
        top.addWidget(self.combo, 1)
        top.addWidget(QLabel("wait:"))
        top.addWidget(self.dwell)
        top.addWidget(add)
        top.addWidget(add_wait)
        top.addWidget(rm)
        top.addWidget(up)
        top.addWidget(down)
        top.addWidget(clear)
        bottom = QHBoxLayout()
        bottom.addWidget(self.loop)
        bottom.addWidget(self.loop_count)
        bottom.addWidget(self.send, 1)
        bottom.addWidget(self.cancel)
        lay = QVBoxLayout(self)
        lay.addLayout(top)
        lay.addWidget(self.listw, 1)
        lay.addLayout(bottom)
        lay.addWidget(self.status)

        add.clicked.connect(self._add)
        add_wait.clicked.connect(self._add_wait)
        rm.clicked.connect(self._remove)
        up.clicked.connect(lambda: self._move(-1))
        down.clicked.connect(lambda: self._move(1))
        clear.clicked.connect(self._clear)
        self.send.clicked.connect(self._send)
        self.cancel.clicked.connect(self.worker.request_cancel)

    def set_stations(self, ids):
        self.combo.clear()
        self.combo.addItems(ids)

    # -- chain editing -----------------------------------------------------

    def _refresh(self):
        self.listw.clear()
        for i, item in enumerate(self.chain, 1):
            if item.get("kind") == "wait":
                self.listw.addItem("%d. ⏱ wait %gs" % (i, item["secs"]))
            elif item["dwell"] > 0:
                self.listw.addItem("%d. %s  (wait %gs)"
                                   % (i, item["id"], item["dwell"]))
            else:
                self.listw.addItem("%d. %s" % (i, item["id"]))
        if self.shared.get("mapview"):
            ids = [c["id"] for c in self.chain if c.get("kind") != "wait"]
            self.shared["mapview"].set_chain(ids)

    def _add(self):
        sid = self.combo.currentText()
        if sid:
            self.chain.append({"kind": "node", "id": sid,
                               "dwell": self.dwell.value()})
            self._refresh()

    def _add_wait(self):
        secs = self.dwell.value()
        if secs <= 0:
            self.status.setText("set a wait time (> 0 s) before adding Wait")
            return
        self.chain.append({"kind": "wait", "secs": secs})
        self._refresh()

    def _remove(self):
        i = self.listw.currentRow()
        if 0 <= i < len(self.chain):
            self.chain.pop(i)
            self._refresh()

    def _move(self, d):
        i = self.listw.currentRow()
        j = i + d
        if 0 <= i < len(self.chain) and 0 <= j < len(self.chain):
            self.chain[i], self.chain[j] = self.chain[j], self.chain[i]
            self._refresh()
            self.listw.setCurrentRow(j)

    def _clear(self):
        self.chain = []
        self._refresh()

    def _send(self):
        if not self.chain:
            self.status.setText("chain is empty")
            return
        graph = self.shared.get("graph", {})
        start = self.shared.get("station", "")
        # resolve the full adjacent sequence: start -> picked nodes in order,
        # expanding each non-adjacent gap via the shortest path so 3066's
        # "no jump" rule is satisfied while still passing the chosen nodes.
        # dwell_at maps a seq index -> wait seconds (post-arrival dwell at that
        # node). A standalone "wait" step folds into the position the robot is
        # currently at; waits before any move become a leading in-place pause.
        first_node = next((c["id"] for c in self.chain
                           if c.get("kind") != "wait"), "")
        seq = [start] if start else ([first_node] if first_node else [])
        dwell_at = {}
        lead_wait = 0.0
        for item in self.chain:
            if item.get("kind") == "wait":
                if len(seq) >= 2:               # arrived somewhere -> fold in
                    k = len(seq) - 1
                    dwell_at[k] = dwell_at.get(k, 0.0) + item["secs"]
                else:                           # still at start -> in-place wait
                    lead_wait += item["secs"]
                continue
            nxt, dw = item["id"], item["dwell"]
            if nxt == seq[-1]:
                if dw:
                    k = len(seq) - 1
                    dwell_at[k] = dwell_at.get(k, 0.0) + dw
                continue
            leg = preview_route(graph, seq[-1], nxt)
            if not leg:
                self.status.setText("no path %s -> %s on the map; "
                                    "chain not sent" % (seq[-1], nxt))
                return
            seq.extend(leg[1:])
            if dw:
                k = len(seq) - 1
                dwell_at[k] = dwell_at.get(k, 0.0) + dw
        # a dwell at the start position (index 0) is itself an in-place wait
        if 0 in dwell_at:
            lead_wait += dwell_at.pop(0)
        segments = []
        if lead_wait > 0:
            segments.append({"source_id": "SELF_POSITION", "id": "SELF_POSITION",
                             "duration": int(lead_wait * 1000)})
        for i in range(1, len(seq)):
            seg = {"source_id": seq[i - 1], "id": seq[i]}
            if dwell_at.get(i):
                seg["duration"] = int(dwell_at[i] * 1000)   # s -> ms
            segments.append(seg)
        if not segments:
            self.status.setText("need at least one node different from start, "
                                "or a Wait step")
            return
        loop = self.loop.isChecked()
        count = self.loop_count.value()
        self.worker.request_goto_list(segments, loop=loop, count=count)
        nwaits = len(dwell_at) + (1 if lead_wait > 0 else 0)
        extra = []
        if nwaits:
            extra.append("wait x%d" % nwaits)
        if loop:
            extra.append("loop %s" % ("∞" if count == 0 else "%dx" % count))
        tail = ("  [%s]" % ", ".join(extra)) if extra else ""
        route = " -> ".join(seq) if len(seq) >= 2 else "(in-place)"
        self.status.setText("sent (3066): %s%s" % (route, tail))


class StatusTab(QWidget):
    """Battery, pose, navigation, localization and e-stop readouts + recover."""

    RELOC_NAMES = {0: "INIT", 1: "SUCCESS", 2: "RELOCING", 3: "COMPLETED"}

    # emitted when the user asks to recover (release the soft e-stop)
    recover_requested = pyqtSignal()
    reconnect_requested = pyqtSignal()
    refresh_requested = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.labels = {}
        # header row: title + Refresh (status auto-updates ~5 s; this forces
        # an immediate re-read)
        header = QHBoxLayout()
        header.addWidget(QLabel("<b>Robot Status</b> (auto-updates every ~5 s)"))
        header.addStretch(1)
        self.btn_refresh = QPushButton("Refresh")
        self.btn_refresh.clicked.connect(self.refresh_requested)
        header.addWidget(self.btn_refresh)

        grid = QGridLayout()
        fields = ["model", "robot name", "version",
                  "battery", "charging", "voltage", "position", "angle",
                  "current station", "navigation", "target",
                  "localization", "confidence",
                  "emergency stop (physical)", "soft e-stop",
                  "control owner"]
        for row, name in enumerate(fields):
            grid.addWidget(QLabel(name + ":"), row, 0)
            val = QLabel("-")
            self.labels[name] = val
            grid.addWidget(val, row, 1)
        box = QGroupBox()
        inner = QVBoxLayout(box)
        inner.addLayout(header)
        inner.addLayout(grid)

        # emergency-stop recovery
        self.estop_banner = QLabel("emergency stop: not active")
        self.btn_recover = QPushButton("Recover (release soft e-stop)")
        self.btn_recover.setMinimumHeight(40)
        self.btn_recover.clicked.connect(self.recover_requested)
        rbox = QGroupBox("Emergency Stop Recovery")
        rlay = QVBoxLayout(rbox)
        rlay.addWidget(self.estop_banner)
        rlay.addWidget(self.btn_recover)
        hint = QLabel("Note: this releases the SOFT e-stop (6004). A physical "
                      "e-stop button must be released by hand on the robot.")
        hint.setWordWrap(True)
        rlay.addWidget(hint)

        # connection-failure help banner (hidden until a connect fails)
        self.conn_help = QGroupBox("⚠  Cannot connect to the robot — check:")
        self.conn_help.setStyleSheet(
            "QGroupBox{border:2px solid #dc2626;border-radius:6px;margin-top:6px;"
            "font-weight:bold;color:#dc2626;}"
            "QGroupBox::title{subcontrol-origin:margin;left:8px;padding:0 4px;}")
        hlay = QVBoxLayout(self.conn_help)
        for line in ("1.  WiFi 연결 상태를 확인하세요 (로봇과 같은 네트워크).",
                     "2.  T-drive(주행 드라이버) 전원이 켜져 있는지 확인하세요.",
                     "3.  Safety(비상정지) 버튼이 눌려 있지 않은지 확인하세요.",
                     "그 다음 아래 Reconnect를 누르세요."):
            lab = QLabel(line)
            lab.setWordWrap(True)
            lab.setStyleSheet("color:#e5e7eb;font-weight:normal;")
            hlay.addWidget(lab)
        self.conn_help.hide()

        # connection recovery
        self.btn_reconnect = QPushButton("Reconnect")
        self.btn_reconnect.setMinimumHeight(40)
        self.btn_reconnect.clicked.connect(self.reconnect_requested)
        cbox = QGroupBox("Connection")
        clay = QVBoxLayout(cbox)
        clay.addWidget(self.btn_reconnect)
        chint = QLabel("Drops and re-opens all robot connections. Use if the "
                       "log shows 'bad sync byte' / 'serial mismatch' after a "
                       "timeout (a desynchronized stream).")
        chint.setWordWrap(True)
        clay.addWidget(chint)

        lay = QVBoxLayout(self)
        lay.addWidget(self.conn_help)
        lay.addWidget(box)
        lay.addWidget(rbox)
        lay.addWidget(cbox)
        lay.addStretch(1)

    def on_connected(self, ok):
        self.conn_help.setVisible(not ok)

    def on_pose(self, x, y, angle, station):
        self.labels["position"].setText("(%.2f, %.2f) m" % (x, y))
        self.labels["angle"].setText("%.3f rad" % angle)
        self.labels["current station"].setText(station or "-")

    def on_nav(self, status, target):
        self.labels["navigation"].setText(NAV_STATUS_NAMES.get(status, status))
        self.labels["target"].setText(target or "-")

    def on_battery(self, bat):
        lvl = bat.get("battery_level", -1.0)
        self.labels["battery"].setText("%.0f%%" % (lvl * 100) if lvl >= 0 else "?")
        self.labels["charging"].setText(str(bat.get("charging", "-")))
        self.labels["voltage"].setText("%s V" % bat.get("voltage", "-"))

    def on_reloc(self, status):
        self.labels["localization"].setText(
            self.RELOC_NAMES.get(status, str(status)))

    def on_confidence(self, c):
        col = "#22c55e" if c >= 0.7 else "#f59e0b" if c >= 0.4 else "#ef4444"
        lab = self.labels["confidence"]
        lab.setText("%.3f  (%s)" % (c, "good" if c >= 0.7 else
                                    "fair" if c >= 0.4 else "poor"))
        lab.setStyleSheet("color:%s; font-weight:bold;" % col)

    def on_control(self, c):
        if c.get("locked"):
            self.labels["control owner"].setText(
                "%s @ %s" % (c.get("nick_name", "?"), c.get("ip", "?")))
        else:
            self.labels["control owner"].setText("none (unlocked)")

    def on_robot_info(self, info):
        self.labels["model"].setText(str(info.get("model", "-")))
        self.labels["robot name"].setText(str(info.get("vehicle_id", "-")))
        self.labels["version"].setText(str(info.get("version", "-")))

    def on_estop(self, st):
        phys = bool(st.get("emergency"))
        soft = bool(st.get("soft_emc"))
        self.labels["emergency stop (physical)"].setText(
            "PRESSED" if phys else "released")
        self.labels["soft e-stop"].setText("ACTIVE" if soft else "released")
        active = phys or soft
        self.estop_banner.setText(
            "emergency stop ACTIVE — robot cannot move" if active
            else "emergency stop: not active")
        self.estop_banner.setStyleSheet(
            "color:#dc2626;font-weight:bold;" if active else "color:#16a34a;")
        # only the soft e-stop is software-recoverable
        self.btn_recover.setEnabled(soft)


class LogTab(QWidget):
    """Scrolling log of API requests, responses, status changes and errors."""

    def __init__(self):
        super().__init__()
        self.view = QPlainTextEdit()
        self.view.setReadOnly(True)
        self.view.setMaximumBlockCount(2000)
        self.view.setStyleSheet("font-family:monospace;")
        self.autoscroll = QCheckBox("auto-scroll")
        self.autoscroll.setChecked(True)
        clear = QPushButton("Clear")
        clear.clicked.connect(self.view.clear)
        top = QHBoxLayout()
        top.addWidget(self.autoscroll)
        top.addStretch(1)
        top.addWidget(clear)
        lay = QVBoxLayout(self)
        lay.addLayout(top)
        lay.addWidget(self.view, 1)

    def append(self, line):
        self.view.appendPlainText(line)
        if self.autoscroll.isChecked():
            self.view.verticalScrollBar().setValue(
                self.view.verticalScrollBar().maximum())


class ModelView(QWidget):
    """Top-down robot model view: chassis (head green / tail blue), lasers as
    sectors at their mount pose, centre marker, rotation-radius circle, axes.

    Robot frame is drawn with +x up (front) and +y left, like RoboShop.
    """

    BG = QColor("#3a3f45")
    HEAD = QColor(34, 139, 84)          # green front half
    TAIL = QColor(37, 110, 175)         # blue back half
    LASER = QColor(120, 200, 180, 120)  # translucent laser sector
    RING = QColor("#8891a0")
    AXIS = QColor("#e5e7eb")

    WHEEL = QColor("#111418")           # tyre (dark)

    # click on a drawn element -> select it: kind in {chassis, laser, wheel}
    element_clicked = pyqtSignal(str, int)

    def __init__(self):
        super().__init__()
        self.geom = {}
        self.lasers = []
        self.wheels = []
        self.selected = None            # selected laser index (highlight)
        self.selected_wheel = None      # selected wheel index (highlight)
        self.setMinimumSize(360, 360)

    def set_model(self, geom, lasers, wheels=None):
        self.geom = geom or {}
        self.lasers = lasers or []
        if wheels is not None:
            self.wheels = wheels
        self.update()

    def set_selected(self, idx):
        self.selected = idx
        self.selected_wheel = None
        self.update()

    def set_selected_wheel(self, idx):
        self.selected_wheel = idx
        self.selected = None
        self.update()

    def _transform(self):
        """Shared geometry + robot-frame->screen mapping (used by paint and
        by click hit-testing so they never diverge)."""
        head = self.geom.get("head") or 0.5
        tail = self.geom.get("tail") or 0.5
        width = self.geom.get("width") or 0.5
        rot = self.geom.get("rot_radius") or max(head, tail, width / 2)
        cx, cy = self.width() / 2, self.height() / 2
        span = max(rot * 2.3, 0.1)
        scale = 0.9 * min(self.width(), self.height()) / span

        def to_s(rx, ry):               # robot frame (x fwd, y left) -> screen
            return (cx - ry * scale, cy - rx * scale)   # +x up, +y left
        return head, tail, width, rot, cx, cy, scale, to_s

    def mousePressEvent(self, ev):
        """Click a drawn element -> emit element_clicked so the tab selects it.
        Priority: wheels (small, on top) -> chassis body -> laser sectors."""
        from PyQt5.QtGui import QPainterPath
        pt = QPointF(ev.x(), ev.y())
        head, tail, width, rot, cx, cy, scale, to_s = self._transform()
        # wheels first (smallest, drawn on top of the chassis)
        for j, wh in enumerate(self.wheels):
            sx, sy = to_s(wh.get("x") or 0.0, wh.get("y") or 0.0)
            if math.hypot(pt.x() - sx, pt.y() - sy) <= 16:
                self.element_clicked.emit("wheel", j)
                return
        # chassis body (solid rectangle)
        hw = width / 2
        chassis = QPolygonF([QPointF(*to_s(*a)) for a in
                             ((head, hw), (head, -hw), (-tail, -hw), (-tail, hw))])
        if chassis.containsPoint(pt, Qt.OddEvenFill):
            self.element_clicked.emit("chassis", 0)
            return
        # laser sectors (background fans, click the part outside the chassis)
        for i, la in enumerate(self.lasers):
            yaw = math.radians(la.get("yaw") or 0.0)
            amin = la.get("minAngle", -130.0) or -130.0
            amax = la.get("maxAngle", 130.0) or 130.0
            r = rot * 0.55 * scale
            sxx, syy = to_s(la.get("x") or 0.0, la.get("y") or 0.0)
            start = math.degrees(yaw) + 90 + amin
            path = QPainterPath()
            path.moveTo(sxx, syy)
            path.arcTo(QRectF(sxx - r, syy - r, 2 * r, 2 * r), start, amax - amin)
            path.closeSubpath()
            if path.contains(pt):
                self.element_clicked.emit("laser", i)
                return

    def paintEvent(self, _ev):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.fillRect(self.rect(), self.BG)
        head, tail, width, rot, cx, cy, scale, to_s = self._transform()

        # rotation-radius dashed circle
        p.setPen(QPen(self.RING, 1, Qt.DashLine))
        p.setBrush(Qt.NoBrush)
        p.drawEllipse(QPointF(cx, cy), rot * scale, rot * scale)

        # chassis: front (green) and back (blue) halves
        hw = width / 2
        for (x0, x1), col in (((0, head), self.HEAD), ((-tail, 0), self.TAIL)):
            pts = [to_s(x0, hw), to_s(x1, hw), to_s(x1, -hw), to_s(x0, -hw)]
            p.setPen(QPen(col.darker(120), 1))
            p.setBrush(col)
            p.drawPolygon(QPolygonF([QPointF(*a) for a in pts]))

        # centre + heading arrow
        p.setPen(QPen(self.AXIS, 2))
        p.drawLine(QPointF(cx, cy), QPointF(*to_s(head * 0.6, 0)))
        p.setBrush(QColor("#a855f7"))
        p.setPen(Qt.NoPen)
        p.drawRect(int(cx - 7), int(cy - 7), 14, 14)

        # wheels (drive/steer motors) as oriented tyres at their mount pose
        for j, wh in enumerate(self.wheels):
            wx = wh.get("x") or 0.0
            wy = wh.get("y") or 0.0
            yaw = math.radians(wh.get("yaw") or 0.0)
            hl, hw = 0.11, 0.035            # tyre half length / width (m)
            dx, dy = math.cos(yaw), math.sin(yaw)     # rolling direction
            px, py = -dy, dx                          # perpendicular
            corners = []
            for sl, sw in ((1, 1), (1, -1), (-1, -1), (-1, 1)):
                corners.append(QPointF(*to_s(wx + sl * hl * dx + sw * hw * px,
                                             wy + sl * hl * dy + sw * hw * py)))
            p.setBrush(QColor("#f59e0b") if j == self.selected_wheel
                       else self.WHEEL)
            p.setPen(QPen(QColor("#e5e7eb"), 1))
            p.drawPolygon(QPolygonF(corners))

        # lasers as sectors at their mount pose
        for i, la in enumerate(self.lasers):
            lx = la.get("x") or 0.0
            ly = la.get("y") or 0.0
            yaw = math.radians(la.get("yaw") or 0.0)
            amin = la.get("minAngle", -130.0) or -130.0
            amax = la.get("maxAngle", 130.0) or 130.0
            r = rot * 0.55 * scale
            sxx, syy = to_s(lx, ly)
            # sweep from amin..amax (degrees) around yaw; screen angle: our +x
            # is up and +y left, and drawPie uses 1/16 deg CCW from 3 o'clock
            base = math.degrees(yaw) + 90    # rotate frame: +x up
            start = base + amin
            p.setBrush(self.LASER if i != self.selected
                       else QColor(250, 204, 21, 150))
            p.setPen(QPen(self.RING, 1))
            p.drawPie(QRectF(sxx - r, syy - r, 2 * r, 2 * r),
                      int(start * 16), int((amax - amin) * 16))
            p.setPen(QColor("#0f172a"))
            p.drawText(QPointF(sxx - 12, syy + 4),
                       la.get("name", "laser")[:5])


class ModelTab(QWidget):
    """Robot model: download (1500), load/save a file, apply (4200).

    A top-down graphical view (chassis, lasers, rotation radius) with a device
    list on the left and a property panel on the right, plus whole-file
    get/save/apply. Editing individual params is out of scope for now.
    """

    apply_requested = pyqtSignal(dict)            # model dict to upload (4200)

    def __init__(self):
        super().__init__()
        self._model = None                        # currently loaded model dict
        self._geom = {}
        self._lasers = []
        self._wheels = []

        # toolbar (New/Load/Save/Upload/Download style)
        self.btn_download = QPushButton("Download")
        self.btn_load = QPushButton("Load")
        self.btn_save = QPushButton("Save")
        self.btn_apply = QPushButton("Upload (apply 4200)")
        self.btn_apply.setEnabled(False)
        bar = QHBoxLayout()
        for b in (self.btn_load, self.btn_save, self.btn_apply,
                  self.btn_download):
            b.setMinimumHeight(34)
            bar.addWidget(b)
        bar.addStretch(1)
        self.name = QLabel("Model name: -")
        self.name.setStyleSheet("font-weight:bold;")
        bar.addWidget(self.name)

        # left: device list (chassis + lasers). Fixed width so the centre
        # view never resizes when the selection changes.
        self.tree = QListWidget()
        self.tree.setFixedWidth(190)
        self.tree.currentRowChanged.connect(self._on_select)

        # centre: graphical model view
        self.view = ModelView()

        # right: property panel
        self.prop = QGridLayout()
        self.prop.setVerticalSpacing(3)         # tight rows, top-aligned
        self.prop.setContentsMargins(4, 4, 4, 4)
        self._prop_inner = QWidget()
        self._prop_inner.setLayout(self.prop)
        self.prop_box = QGroupBox("Property window")
        # fixed width: the panel must not grow/shrink with the longest label
        # (e.g. "useForLocalization:") or the centre view would rescale
        self.prop_box.setFixedWidth(300)
        pbl = QVBoxLayout(self.prop_box)
        pbl.setContentsMargins(4, 4, 4, 4)
        pbl.addWidget(self._prop_inner)
        pbl.addStretch(1)
        self._sel = ("chassis", 0)              # (dtype, device index) selected

        body = QHBoxLayout()
        body.addWidget(self.tree)
        body.addWidget(self.view, 1)
        body.addWidget(self.prop_box)

        self.status = QLabel("download the model from the robot, or load a file")
        self.status.setWordWrap(True)

        lay = QVBoxLayout(self)
        lay.addLayout(bar)
        lay.addLayout(body, 1)
        lay.addWidget(self.status)

        self.btn_load.clicked.connect(self._load_file)
        self.btn_save.clicked.connect(self._save_file)
        self.btn_apply.clicked.connect(self._apply)
        self.view.element_clicked.connect(self._on_view_click)
        # btn_download is wired by MainWindow (needs the worker)

    def _on_view_click(self, kind, idx):
        """A click on the drawing selects the matching device-list row."""
        if kind == "chassis":
            row = 0
        elif kind == "laser":
            row = 1 + idx
        else:                                   # wheel
            row = 1 + len(self._lasers) + idx
        self.tree.setCurrentRow(row)            # -> _on_select updates the panel

    # -- data in --------------------------------------------------------------

    def on_model(self, model):
        self._model = model
        self._lasers = lidar_from_model(model)
        self._wheels = wheels_from_model(model)
        self.name.setText("Model name: %s" % model.get("model", "-"))
        self.on_geometry(chassis_geometry(model))
        self._rebuild_tree()
        self.btn_apply.setEnabled(True)

    def on_geometry(self, geom):
        self._geom = geom or {}
        self.view.set_model(self._geom, self._lasers, self._wheels)

    def on_robot_info(self, info):
        if self.name.text().endswith("-"):
            self.name.setText("Model name: %s" % info.get("model", "-"))

    def on_lidar(self, cfg):
        # 1009 lidar config as a fallback when no model file is loaded yet
        if not self._lasers:
            self._lasers = cfg or []
            self.view.set_model(self._geom, self._lasers)
            self._rebuild_tree()

    def _rebuild_tree(self):
        self.tree.blockSignals(True)
        self.tree.clear()
        self.tree.addItem("chassis")
        for la in self._lasers:
            self.tree.addItem(la.get("name", "laser"))
        for wh in self._wheels:
            self.tree.addItem("⚙ " + wh.get("name", "wheel"))
        self.tree.blockSignals(False)
        self.tree.setCurrentRow(0)

    def _on_select(self, row):
        # clear property grid
        while self.prop.count():
            w = self.prop.takeAt(self.prop.count() - 1).widget()
            if w:
                w.deleteLater()
        n_laser = len(self._lasers)
        if row <= 0:                    # chassis
            self.view.set_selected(None)
            self._sel = ("chassis", 0)
            keys = ["width", "head", "tail", "height"]
            src = self._geom
            # rot radius is derived (read-only)
            items = [(k, src.get(k), True) for k in keys]
            items.append(("rot radius", src.get("rot_radius"), False))
        elif row <= n_laser:            # lasers
            idx = row - 1
            self.view.set_selected(idx)
            self._sel = ("laser", idx)
            if idx >= len(self._lasers):
                return
            la = self._lasers[idx]
            keys = ["id", "x", "y", "z", "yaw", "step", "minAngle", "maxAngle",
                    "upside", "useForLocalization", "ip", "port", "brand"]
            items = [(k, la.get(k), True) for k in keys if la.get(k) is not None]
        else:                           # wheels (drive/steer motors)
            widx = row - 1 - n_laser
            if widx >= len(self._wheels):
                return
            self.view.set_selected_wheel(widx)
            wh = self._wheels[widx]
            self._sel = ("motor", wh["dev_idx"])
            keys = ["x", "y", "yaw"]
            items = [(k, wh.get(k), True) for k in keys]

        from PyQt5.QtWidgets import QLineEdit
        for r, (k, v, edit) in enumerate(items):
            self.prop.addWidget(QLabel(str(k) + ":"), r, 0)
            if not edit:
                lab = QLabel("%.6f" % v if isinstance(v, float) else str(v))
                lab.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
                self.prop.addWidget(lab, r, 1)
                continue
            box = QLineEdit("%.6f" % v if isinstance(v, float) else str(v))
            box.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            box.editingFinished.connect(
                lambda key=k, w=box: self._edit_param(key, w.text()))
            self.prop.addWidget(box, r, 1)

    def _edit_param(self, key, text):
        """Write an edited property value back into the raw model dict."""
        if not self._model:
            return
        dtype, idx = self._sel
        if _set_model_param(self._model, dtype, idx, key, text):
            # refresh derived views from the modified model
            self._geom = chassis_geometry(self._model)
            self._lasers = lidar_from_model(self._model)
            self._wheels = wheels_from_model(self._model)
            self.view.set_model(self._geom, self._lasers, self._wheels)
            self.status.setText("edited %s = %s (not yet uploaded — press "
                                "Upload to apply)" % (key, text))
        else:
            self.status.setText("could not set '%s' (field not found)" % key)

    # -- file / apply ---------------------------------------------------------

    def _load_file(self):
        from PyQt5.QtWidgets import QFileDialog
        path, _ = QFileDialog.getOpenFileName(
            self, "Load model file", "", "Model (*.json *.model);;All (*)")
        if not path:
            return
        try:
            import json as _json
            with open(path, encoding="utf-8") as f:
                self.on_model(_json.load(f))
            self.status.setText("loaded %s" % path)
        except (OSError, ValueError) as exc:
            self.status.setText("load failed: %s" % exc)

    def _save_file(self):
        if not self._model:
            self.status.setText("no model to save")
            return
        from PyQt5.QtWidgets import QFileDialog
        path, _ = QFileDialog.getSaveFileName(
            self, "Save model file", "model.json", "Model (*.json);;All (*)")
        if not path:
            return
        try:
            import json as _json
            with open(path, "w", encoding="utf-8") as f:
                _json.dump(self._model, f, ensure_ascii=False, indent=2)
            self.status.setText("saved %s" % path)
        except OSError as exc:
            self.status.setText("save failed: %s" % exc)

    def _apply(self):
        if not self._model:
            return
        if QMessageBox.question(
                self, "Apply model",
                "Upload this model to the robot and apply it (4200)?\n"
                "The robot restarts device config — make sure it is safe.",
                QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            self.apply_requested.emit(self._model)
            self.status.setText("apply requested (4200)")


class MainWindow(QMainWindow):
    def __init__(self, ip, ports=None):
        super().__init__()
        self.setWindowTitle("T-Robot Seer GUI - %s" % ip)
        self.shared = {"graph": {}, "station": "", "mapview": None}
        self.worker = RobotWorker(ip, ports=ports)

        self.map_tab = MapTab(self.worker, self.shared)
        self.chain_tab = TaskChainTab(self.worker, self.shared)
        self.model_tab = ModelTab()
        self.calib_tab = CalibrationTab()
        self.status_tab = StatusTab()
        self.log_tab = LogTab()
        self.shared["mapview"] = self.map_tab.view

        self.tabs = QTabWidget()
        tabs = self.tabs
        tabs.addTab(self.map_tab, "Map")
        tabs.addTab(self.model_tab, "Model")
        tabs.addTab(self.chain_tab, "Task Chain")
        tabs.addTab(self.calib_tab, "Calibration")
        tabs.addTab(self.status_tab, "Robot Status")
        tabs.addTab(self.log_tab, "Log")
        # leaving a tab must never leave the robot jogging on a held key
        tabs.currentChanged.connect(lambda *_: self.worker.stop_jog())
        # stream raw lasers to the calibration tab only while it is open
        tabs.currentChanged.connect(
            lambda *_: self.worker.set_calib(
                tabs.currentWidget() is self.calib_tab))

        # persistent control bar at the BOTTOM, visible on every tab:
        # control lock, Pause/Resume, Cancel, and the emergency stop.
        self.estop_on = False
        self._task_status = 0
        self.have_control = False
        self.btn_control = QPushButton("Seize Control")
        self.btn_control.setMinimumHeight(48)
        self.btn_control.clicked.connect(self._toggle_control)
        self.btn_pause = QPushButton("Pause Navigation")
        self.btn_pause.setMinimumHeight(48)
        self.btn_pause.clicked.connect(self._toggle_pause)
        self.btn_cancel = QPushButton("Cancel Navigation")
        self.btn_cancel.setMinimumHeight(48)
        self.btn_cancel.clicked.connect(self._cancel)
        self.btn_estop = QPushButton("⚠  EMERGENCY STOP")
        self.btn_estop.setMinimumHeight(48)
        self.btn_estop.setStyleSheet(self._estop_style(False))
        self.btn_estop.clicked.connect(self._toggle_estop)

        bar = QHBoxLayout()
        bar.addWidget(self.btn_control, 1)
        bar.addWidget(self.btn_pause, 1)
        bar.addWidget(self.btn_cancel, 1)
        bar.addWidget(self.btn_estop, 2)
        central = QWidget()
        lay = QVBoxLayout(central)
        lay.setContentsMargins(6, 6, 6, 6)
        lay.addWidget(tabs, 1)
        lay.addLayout(bar)
        self.setCentralWidget(central)

        w = self.worker
        w.map_loaded.connect(self._on_map)
        w.pose.connect(self.map_tab.view.set_robot)
        w.pose.connect(self.status_tab.on_pose)
        w.pose.connect(self._on_pose)
        w.nav_status.connect(self._on_nav)
        w.nav_status.connect(self.status_tab.on_nav)
        w.nav_path.connect(self.map_tab.view.set_route)
        w.battery.connect(self.status_tab.on_battery)
        w.reloc.connect(self.status_tab.on_reloc)
        w.estop.connect(self.status_tab.on_estop)
        w.estop.connect(self._on_estop_status)
        w.control.connect(self.status_tab.on_control)
        w.control.connect(self._on_control_status)
        w.robot_info.connect(self.status_tab.on_robot_info)
        w.robot_info.connect(self.model_tab.on_robot_info)
        w.laser.connect(self.map_tab.view.set_laser)
        w.model_geometry.connect(self.map_tab.view.set_geometry)
        w.model_geometry.connect(self.model_tab.on_geometry)
        w.model_loaded.connect(self.model_tab.on_model)
        w.lidar_config.connect(self.model_tab.on_lidar)
        w.log_line.connect(self.log_tab.append)
        self.map_tab.relocate_requested.connect(self._relocate)
        self.map_tab.local_map_loaded.connect(self._on_map)  # local .smap file
        self.status_tab.recover_requested.connect(self._recover_estop)
        self.status_tab.reconnect_requested.connect(self._reconnect)
        self.status_tab.refresh_requested.connect(self._refresh_status)
        w.connected.connect(self.status_tab.on_connected)
        w.connected.connect(self._on_connected)
        w.slam.connect(self.map_tab.on_slam)
        w.map_scanned.connect(self.map_tab.on_map_scanned)
        w.lasers_raw.connect(self.calib_tab.bridge.on_lasers)
        self.calib_tab.bridge.apply_requested.connect(self._calib_apply)
        # persistent localization-confidence readout on the status bar
        self.conf_label = QLabel("loc —")
        self.conf_label.setToolTip("localization confidence (1004): how well "
                                   "the live laser matches the map, 0..1 "
                                   "(higher = better localized)")
        self.statusBar().addPermanentWidget(self.conf_label)
        w.confidence.connect(self._on_confidence)
        self.model_tab.apply_requested.connect(self.worker.request_apply_model)
        self.model_tab.btn_download.clicked.connect(self._download_model)
        w.error.connect(lambda m: self.statusBar().showMessage(m, 5000))
        w.start()

    def _download_model(self):
        self.worker.request_download_model()
        self.statusBar().showMessage("downloading model from robot (1500)...",
                                     3000)

    def _calib_apply(self, x, y, yaw_deg):
        """Calibration tab confirmed an apply -> download the model, set the
        rear lidar pose, and upload (4200) on the worker thread."""
        self.worker.request_apply_calib_rear(x, y, yaw_deg)
        self.statusBar().showMessage(
            "applying rear calibration to the robot (4200): "
            "x=%.4f y=%.4f yaw=%.2f°" % (x, y, yaw_deg), 5000)

    def _on_confidence(self, c):
        if c < 0:
            self.conf_label.setText("loc —")
            return
        col = "#22c55e" if c >= 0.7 else "#f59e0b" if c >= 0.4 else "#ef4444"
        self.conf_label.setText("loc %.2f" % c)
        self.conf_label.setStyleSheet("color:%s; font-weight:bold;" % col)
        self.status_tab.on_confidence(c)

    def _on_map(self, data):
        self.map_tab.view.set_map(data)
        self.map_tab.set_raw_smap(data.get("raw"))
        self.shared["graph"] = data.get("graph", {})
        self.shared["map_name"] = data.get("name", "")
        self.chain_tab.set_stations([s["id"] for s in data["stations"]])
        self.statusBar().showMessage(
            "map: %s  (stations: %d, points: %d)"
            % (data["name"], len(data["stations"]), len(data["points"])), 0)

    def _on_pose(self, _x, _y, _a, station):
        if station:
            self.shared["station"] = station

    def _on_nav(self, status, target):
        # route highlight comes from the worker's nav_path (real robot path);
        # here just track the target label and pause-button state
        self.map_tab.view.target = target if status == seer.TASK_RUNNING else ""
        self.map_tab.view.update()
        # the robot's reported task_status is the single source of truth for
        # the Pause/Resume button (avoids the manual-toggle vs poll race)
        self._task_status = status
        self._update_pause_button()

    @staticmethod
    def _estop_style(active):
        if active:
            return ("QPushButton{background:#7f1d1d;color:#fff;font-weight:bold;"
                    "font-size:16px;border:3px solid #22c55e;border-radius:6px;}")
        return ("QPushButton{background:#dc2626;color:#fff;font-weight:bold;"
                "font-size:16px;border:2px solid #7f1d1d;border-radius:6px;}"
                "QPushButton:hover{background:#ef4444;}")

    def _toggle_estop(self):
        self.estop_on = not self.estop_on
        if self.estop_on:
            # disarm jog too: while estopped the GUI must not command any
            # motion, so a re-pressed key cannot re-arm the jog into 2010
            self.map_tab.jog_mode.setChecked(False)
        self.worker.request_estop(self.estop_on)
        self.btn_estop.setStyleSheet(self._estop_style(self.estop_on))
        self.btn_estop.setText("✅  RELEASE E-STOP" if self.estop_on
                               else "⚠  EMERGENCY STOP")
        self.statusBar().showMessage(
            "EMERGENCY STOP sent (6004 status=true)" if self.estop_on
            else "emergency stop released (6004 status=false)", 4000)

    def _toggle_pause(self):
        # decide from the robot's actual state, not a local flag
        if self._task_status == seer.TASK_SUSPENDED:
            self.worker.request_resume()
            self.statusBar().showMessage("resume navigation sent (3002)", 3000)
        else:
            self.worker.request_pause()
            if not self.have_control:
                self.statusBar().showMessage(
                    "pause sent (3001) — WITHOUT control the robot may cancel "
                    "the task instead of pausing; press Seize Control first",
                    8000)
            else:
                self.statusBar().showMessage(
                    "pause navigation sent (3001)", 3000)

    def _update_pause_button(self):
        suspended = self._task_status == seer.TASK_SUSPENDED
        self.btn_pause.setText("Resume Navigation" if suspended
                               else "Pause Navigation")
        self.btn_pause.setStyleSheet(
            "QPushButton{background:#f59e0b;color:#111;font-weight:bold;}"
            if suspended else "")

    def _cancel(self):
        self.worker.request_cancel()
        self.statusBar().showMessage("cancel navigation sent (3003)", 3000)

    def _toggle_control(self):
        if self.have_control:
            self.worker.request_release_control()
            self.statusBar().showMessage("release control sent (4006)", 3000)
            self._set_control_button("none")   # optimistic; 1060 poll confirms
        else:
            self.worker.request_seize_control()
            self.statusBar().showMessage("seize control sent (4005)", 3000)
            self._set_control_button("mine")

    def _set_control_button(self, state, owner=""):
        """state: 'none' (free), 'mine' (we hold it), 'other' (held elsewhere)."""
        if state == "mine":
            self.have_control = True
            self.btn_control.setText("Release Control")
            self.btn_control.setStyleSheet(
                "QPushButton{background:#16a34a;color:#fff;font-weight:bold;}")
        elif state == "other":
            self.have_control = False
            self.btn_control.setText("Seize Control  (held by %s)" % owner)
            self.btn_control.setStyleSheet(
                "QPushButton{background:#f59e0b;color:#111;font-weight:bold;}")
        else:  # none
            self.have_control = False
            self.btn_control.setText("Seize Control")
            self.btn_control.setStyleSheet("")

    def _on_control_status(self, c):
        """Authoritative sync from the robot's reported control lock (1060)."""
        locked = bool(c.get("locked"))
        owner = c.get("nick_name") or c.get("ip") or "other"
        if locked and c.get("nick_name") == self.worker._nick:
            self._set_control_button("mine")
        elif locked:
            self._set_control_button("other", owner)   # someone else preempted
        else:
            self._set_control_button("none")

    def _relocate(self, x, y, angle):
        msg = ("Relocate robot to (%.2f, %.2f), heading %.1f deg?\n"
               "(the robot will re-localize at this pose)"
               % (x, y, math.degrees(angle)))
        if QMessageBox.question(self, "Relocation", msg,
                                QMessageBox.Yes | QMessageBox.No) \
                == QMessageBox.Yes:
            self.worker.request_reloc(x, y, angle)
            self.statusBar().showMessage(
                "relocation sent (2002) at (%.2f, %.2f)" % (x, y), 4000)

    def _reconnect(self):
        self.worker.request_reconnect()
        self.statusBar().showMessage("reconnecting all robot connections...",
                                     4000)

    def _refresh_status(self):
        self.worker.request_refresh()
        self.statusBar().showMessage("refreshing robot status...", 2000)

    def _on_connected(self, ok):
        if not ok:
            # jump to the Robot Status tab so the connection checklist shows
            self.centralWidget().findChild(QTabWidget).setCurrentWidget(
                self.status_tab)
            self.statusBar().showMessage(
                "connection failed — see the Robot Status tab", 8000)

    def _recover_estop(self):
        """Release the soft e-stop from the Status tab, keep top button synced."""
        self.estop_on = False
        self.worker.request_estop(False)
        self.btn_estop.setStyleSheet(self._estop_style(False))
        self.btn_estop.setText("⚠  EMERGENCY STOP")
        self.statusBar().showMessage("recovered: soft e-stop released "
                                     "(6004 status=false)", 4000)

    def _on_estop_status(self, st):
        """Reflect the robot's reported soft e-stop on the top button."""
        soft = bool(st.get("soft_emc"))
        if soft != self.estop_on:
            self.estop_on = soft
            self.btn_estop.setStyleSheet(self._estop_style(soft))
            self.btn_estop.setText("✅  RELEASE E-STOP" if soft
                                   else "⚠  EMERGENCY STOP")

    def closeEvent(self, ev):
        self.worker.stop()
        self.worker.wait(2000)
        ev.accept()


def install_sigint(win):
    """Make terminal Ctrl+C close the window cleanly.

    Qt's event loop blocks inside C++, and a Python signal handler only runs
    while Python bytecode executes -- so Ctrl+C would otherwise surface as a
    KeyboardInterrupt in whatever slot happened to be running (and never stop
    the worker). A periodic no-op timer gives the handler a chance to run, and
    the handler closes the window so closeEvent() stops the worker thread.
    """
    signal.signal(signal.SIGINT, lambda *_: win.close())
    tick = QTimer(win)                  # parented so it lives with the window
    tick.timeout.connect(lambda: None)  # no-op: just lets Python run
    tick.start(200)
    return tick


def main(argv):
    app = QApplication(argv)
    ip = argv[1] if len(argv) > 1 else None
    if not ip:
        ip, ok = QInputDialog.getText(None, "Robokit Control", "robot IP:")
        if not ok or not ip.strip():
            return 1
        ip = ip.strip()
    win = MainWindow(ip)
    win.resize(960, 760)
    win.show()
    install_sigint(win)
    return app.exec_()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
