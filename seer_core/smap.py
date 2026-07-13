"""SEER .smap map parsing and editing — pure logic, no Qt.

Moved verbatim from seer_gui.py (module-level functions). Shared by the Qt GUI
and by the web bridge so the logic exists in exactly one place.
"""

import math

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


