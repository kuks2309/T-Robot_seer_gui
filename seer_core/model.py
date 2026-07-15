"""Robot model (1500) parsing: chassis, lidars, wheels — pure logic, no Qt.

Moved verbatim from seer_gui.py (module-level functions).
"""

import math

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


