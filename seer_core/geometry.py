"""Coordinate transforms: laser beams -> world points — pure logic, no Qt.

Moved verbatim from seer_gui.py (module-level functions).
"""

import math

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


