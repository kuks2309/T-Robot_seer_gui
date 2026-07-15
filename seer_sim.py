#!/usr/bin/env python3
"""Robokit robot simulator for SIL (Software-In-the-Loop) testing.

Emulates a SEER Robokit robot on the real TCP ports (19204/19205/19206 by
default) speaking the real wire protocol, so seer_client.py can run
against it unmodified with IP 127.0.0.1.

Simulated behaviour (time-based, not instant):
- relocation 2002 takes --reloc-time seconds, 1021 reports RELOCING then
  SUCCESS (or COMPLETED until 2003 with --old-rbk).
- path navigation 3051 moves the robot between stations at --speed m/s,
  position (1004) is interpolated; 1020 reports RUNNING then COMPLETED.
- 3001/3002/3003 pause/resume/cancel the running task.
- unknown target station -> task FAILED.

Protocol reference: ../references/seer/robokit-api/ (wiki accessed 2026-07-10).
"""

import argparse
import json
import math
import socket
import struct
import threading
import time

from seer_core import client as seer
from seer_core import geometry

# Robokit API error codes (appendix/003-api-error-code.md)
ERR_LOCKED = 40020          # "Control seized by another entity"
ERR_LOCK_REQUIRE = 40400    # "Failed to obtain control"
ERR_LOCK_RELEASE = 40401    # "Failed to release control"

DEFAULT_MAP = {
    "LM1": (0.0, 0.0),
    "LM2": (2.0, 0.0),
    "LM3": (2.0, 2.0),
    "LM4": (0.0, 2.0),
}


def stations_from_smap(smap):
    """Extract {name: (x, y)} from a SEER map JSON's advancedPointList.

    Real smap files omit zero-valued fields ("pos": {} means the origin),
    so missing coordinates default to 0.0.
    """
    out = {}
    for ap in smap.get("advancedPointList", []):
        if not isinstance(ap, dict):
            continue
        pos = ap.get("pos") if isinstance(ap.get("pos"), dict) else ap
        name = ap.get("instanceName") or ap.get("name")
        if name:
            out[name] = (pos.get("x", 0.0), pos.get("y", 0.0))
    return out


def edges_from_smap(smap):
    """Extract directed edges {src: [dst, ...]} from advancedCurveList.

    Each curve connects two stations; its start/end carry instanceName.
    """
    graph = {}
    for c in smap.get("advancedCurveList", []):
        if not isinstance(c, dict):
            continue
        src = (c.get("startPos") or {}).get("instanceName")
        dst = (c.get("endPos") or {}).get("instanceName")
        if src and dst:
            graph.setdefault(src, []).append(dst)
    return graph


def shortest_path(graph, start, goal):
    """BFS (Breadth-First Search) shortest hop path start->goal (inclusive).

    Returns [start, ..., goal], or None if unreachable. [start] if equal.
    """
    if start == goal:
        return [start]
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
    return None


class SimRobot:
    """Shared simulated robot state; all times in monotonic seconds."""

    def __init__(self, stations=None, speed=0.5, reloc_time=1.5,
                 old_rbk=False, log=print, smap=None, map_name="sim_map",
                 model=None, response_delay=0.0):
        # smap: a real SEER map JSON (e.g. loaded from a .smap file); when
        # given, it is served verbatim by 4011 and stations are derived
        # from its advancedPointList.
        # model: a real robot model JSON served verbatim by 1500.
        # response_delay: seconds to hold each response before sending it.
        # Widens the send/recv window so concurrency tests can show that one
        # RobokitClient shared by several threads corrupts its serial matching.
        self.response_delay = float(response_delay)
        self.smap = smap
        self.model = model
        self.map_name = map_name
        if smap is not None and stations is None:
            stations = stations_from_smap(smap) or DEFAULT_MAP
        self.stations = dict(stations or DEFAULT_MAP)
        # path graph: from the map's edges when available, else fully
        # connected (so DEFAULT_MAP still routes directly).
        self.graph = edges_from_smap(smap) if smap else {}
        if not self.graph:
            names = list(self.stations)
            self.graph = {a: [b for b in names if b != a] for a in names}
        self.speed = speed
        self._speed = speed             # speed of the current task (may override)
        self.reloc_time = reloc_time
        self.old_rbk = old_rbk
        self.log = log
        self.lock = threading.Lock()

        first = next(iter(self.stations))
        self.x, self.y = self.stations[first]
        self.angle = 0.0
        self.at_station = first

        self.reloc_status = seer.RELOC_SUCCESS
        self._reloc_done_at = 0.0
        self.estop = False              # soft emergency stop (6004) active
        self.physical_estop = False     # red button on the robot body (1012
        #                                 'emergency'); tests set it to rehearse
        #                                 "operator pressed the button"
        self.locked = False             # control lock (4005) held
        self.owner = ""                 # control owner nick_name
        self.owner_ip = ""              # control owner IP; the real robot
        #                                 reports it via 1060 and rejects motion
        #                                 from anyone else with ERR_LOCKED
        self._peer_ip = None            # caller of the request being handled

        # navigation task state
        self.task_status = 0            # NONE
        self.target = None              # final goal station
        self._route = []                # remaining waypoint stations
        self._seg = None                # (x0, y0, x1, y1, t0, t1)
        self._paused_left = None
        self._dwell = {}                # station -> post-arrival wait (s)
        self._dwell_until = None        # monotonic time to hold at a node
        self._jog_vel = None            # (vx, vy, w) open-loop velocity
        self._jog_until = 0.0           # monotonic expiry of the jog velocity
        self._jog_last = 0.0            # last integration timestamp
        self.slam_status = 0            # 0=none,1=2D,2=2D-rt,3=3D,4=rt
        self._slam_result = None        # built map returned after end SLAM
        self._slam_real_time = False

    # -- helpers -----------------------------------------------------------

    def _pos_now(self):
        seg = self._seg
        if seg is None:
            return self.x, self.y
        x0, y0, x1, y1, t0, t1 = seg
        now = time.monotonic()
        if now >= t1:
            return x1, y1
        k = (now - t0) / (t1 - t0)
        return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k

    def _nearest_station(self):
        """Station nearest the robot's current position (real-robot-like start
        point for planning). Falls back to at_station if the map has none."""
        if not self.stations:
            return self.at_station
        px, py = self.x, self.y
        return min(self.stations, key=lambda n: math.hypot(
            self.stations[n][0] - px, self.stations[n][1] - py))

    def _tick(self):
        """Advance time-driven state transitions. Call with lock held."""
        now = time.monotonic()
        # open-loop jog: integrate the held velocity into the pose until the
        # command's duration expires (mirrors 2010's duration-bounded motion)
        if self._jog_vel is not None:
            if now >= self._jog_until:
                self._jog_vel = None
            else:
                dt = max(0.0, now - self._jog_last)
                self._jog_last = now
                vx, vy, w = self._jog_vel
                c, s = math.cos(self.angle), math.sin(self.angle)
                self.x += (vx * c - vy * s) * dt
                self.y += (vx * s + vy * c) * dt
                self.angle += w * dt
                # keep current_station tracking the nearest node so a chain
                # built by the UI starts from where the robot actually is
                self.at_station = self._nearest_station()
        if self.reloc_status == seer.RELOC_RELOCING and now >= self._reloc_done_at:
            self.reloc_status = (seer.RELOC_COMPLETED if self.old_rbk
                                 else seer.RELOC_SUCCESS)
            self.log("[sim] relocation done -> reloc_status=%d" % self.reloc_status)
        # holding at a node for its post-arrival dwell (3066 duration)
        if self.task_status == seer.TASK_RUNNING and self._dwell_until is not None:
            if now < self._dwell_until:
                return
            self._dwell_until = None
            self._continue_after_arrival(now)
            return
        if self.task_status == seer.TASK_RUNNING and self._seg and now >= self._seg[5]:
            self.x, self.y = self._seg[2], self._seg[3]
            self._seg = None
            if self._route:
                # reached an intermediate waypoint
                self.at_station = self._route[0]
                self.log("[sim] passed %s" % self._route[0])
                self._route.pop(0)
            else:
                self.at_station = self.target
            self._continue_after_arrival(now)

    # -- API handlers ------------------------------------------------------

    def _motion_denied(self):
        """Reason to refuse a motion command, or None to allow it.

        Mirrors the real robot: a soft e-stop (6004), the physical button
        (1012 'emergency'), or the control lock held by someone else all
        refuse motion. peer_ip is None when handle() is called directly (no
        socket), which leaves the lock unenforced so older tests still pass.
        """
        if self.estop or self.physical_estop:
            return {"ret_code": 0, "err_msg": "emergency stop active",
                    "_estop": True}
        if (self.locked and self.owner_ip and self._peer_ip
                and self.owner_ip != self._peer_ip):
            self.log("[sim] motion rejected: control held by '%s' (%s)"
                     % (self.owner, self.owner_ip))
            return {"ret_code": ERR_LOCKED,
                    "err_msg": "Control seized by another entity"}
        return None

    def handle(self, api_no, data, peer_ip=None):
        with self.lock:
            self._peer_ip = peer_ip
            self._tick()
            fn = {
                seer.API_RELOC: self._h_reloc,
                seer.API_CONFIRM_LOC: self._h_confirm,
                seer.API_GOTARGET: self._h_gotarget,
                seer.API_GOTARGETLIST: self._h_gotargetlist,
                3001: self._h_pause,
                3002: self._h_resume,
                3003: self._h_cancel,
                1004: self._h_loc,
                1100: self._h_all1,
                1302: self._h_map_md5,
                1005: self._h_speed,
                seer.API_LASER: self._h_laser,
                seer.API_BATTERY: self._h_battery,
                seer.API_STATIONS: self._h_stations,
                seer.API_ROBOT_INFO: self._h_robot_info,
                seer.API_ROBOT_MODEL: self._h_robot_model,
                seer.API_UPLOAD_MODEL: self._h_upload_model,
                seer.API_LOADED_MAP: self._h_loaded_map,
                seer.API_DOWNLOAD_MAP: self._h_download_map,
                seer.API_UPLOAD_MAP: self._h_upload_map,
                seer.API_SWITCH_MAP: self._h_switch_map,
                seer.API_OPEN_LOOP: self._h_motion,
                seer.API_STOP_MOTION: self._h_stop_motion,
                seer.API_SLAM_START: self._h_slam_start,
                seer.API_SLAM_END: self._h_slam_end,
                seer.API_SLAM_STATUS: self._h_slam_status,
                1050: self._h_alarm,
                seer.API_SOFT_ESTOP: self._h_soft_estop,
                seer.API_NAV_STATUS: self._h_nav_status,
                seer.API_RELOC_STATUS: self._h_reloc_status,
                seer.API_ESTOP_STATUS: self._h_estop_status,
                seer.API_LOCK: self._h_lock,
                seer.API_UNLOCK: self._h_unlock,
                seer.API_CONTROL_OWNER: self._h_control_owner,
            }.get(api_no)
            if fn is None:
                return {"ret_code": 1, "err_msg": "unsupported API %d" % api_no}
            return fn(data or {})

    def _h_reloc(self, data):
        self.reloc_status = seer.RELOC_RELOCING
        self._reloc_done_at = time.monotonic() + self.reloc_time
        if "x" in data and "y" in data:
            self.x, self.y = data["x"], data["y"]
            self.angle = data.get("angle", 0.0)
        self.log("[sim] relocation started: %s" % (data,))
        return {"ret_code": 0}

    def _h_confirm(self, _):
        if self.reloc_status == seer.RELOC_COMPLETED:
            self.reloc_status = seer.RELOC_SUCCESS
            self.log("[sim] location confirmed (2003)")
        return {"ret_code": 0}

    def _continue_after_arrival(self, now):
        """After reaching self.at_station: serve its dwell, then move on."""
        dwell = self._dwell.pop(self.at_station, 0.0)   # consume once per task
        if dwell > 0:
            self._dwell_until = now + dwell
            self.log("[sim] dwell %.1fs at %s" % (dwell, self.at_station))
            return
        if self._route:
            self._start_leg(self._route[0])
        else:
            self.task_status = seer.TASK_COMPLETED
            self.log("[sim] arrived at %s" % self.target)

    def _start_leg(self, station):
        """Begin a straight move from the current position to `station`."""
        x0, y0 = self._pos_now()
        x1, y1 = self.stations[station]
        dist = math.hypot(x1 - x0, y1 - y0)
        t0 = time.monotonic()
        self._seg = (x0, y0, x1, y1, t0, t0 + dist / max(self._speed, 1e-6))

    def _h_soft_estop(self, data):
        self.estop = bool(data.get("status"))
        if self.estop:
            # halt immediately, like a real e-stop
            if self.task_status in (seer.TASK_RUNNING, seer.TASK_SUSPENDED):
                self.x, self.y = self._pos_now()
                self._seg = None
                self._route = []
                self._dwell = {}
                self._dwell_until = None
                self.task_status = seer.TASK_CANCELED
            self.log("[sim] EMERGENCY STOP active")
        else:
            self.log("[sim] emergency stop released")
        return {"ret_code": 0}

    def _h_motion(self, data):
        """Open-loop jog (2010): set a duration-bounded velocity, cancel nav."""
        denied = self._motion_denied()
        if denied is not None:
            return {k: v for k, v in denied.items() if k != "_estop"}
        # issuing open-loop motion cancels any running navigation task
        if self.task_status in (seer.TASK_RUNNING, seer.TASK_SUSPENDED):
            self.x, self.y = self._pos_now()
            self._seg = None
            self._route = []
            self._dwell = {}
            self._dwell_until = None
            self.task_status = seer.TASK_CANCELED
        vx = float(data.get("vx", 0.0))
        vy = float(data.get("vy", 0.0))
        w = float(data.get("w", 0.0))
        dur = data.get("duration")
        dur = 0.5 if dur is None else dur / 1000.0   # default 500 ms like RBK
        now = time.monotonic()
        self._jog_vel = (vx, vy, w)
        self._jog_until = now + max(dur, 0.0) if dur > 0 else now + 3600.0
        self._jog_last = now
        return {"ret_code": 0}

    def _h_stop_motion(self, _):
        """Stop open-loop motion (2000)."""
        self._jog_vel = None
        self.at_station = self._nearest_station()
        return {"ret_code": 0}

    def _h_alarm(self, _):
        """Alarm status (1050): the sim never raises alarms."""
        return {"alarm": [], "fatals": [], "errors": [], "warnings": [],
                "ret_code": 0}

    def _h_slam_start(self, data):
        """Start map scanning (6100): enter SLAM mode; drive to build the map."""
        self.slam_status = int(data.get("slam_type", 1) or 1)
        self._slam_real_time = bool(data.get("real_time", False))
        self._slam_result = None
        self.log("[sim] SLAM started (type=%d, real_time=%s)"
                 % (self.slam_status, self._slam_real_time))
        return {"ret_code": 0}

    def _h_slam_end(self, _):
        """End SLAM (6101): stop scanning and make the built map available.

        The sim returns its current served map as the 'scanned' result so the
        full mapping -> save -> push workflow can be exercised in SIL.
        """
        self.slam_status = 0
        self._slam_result = self._h_download_map({})
        self.log("[sim] SLAM ended, result map ready")
        return {"real_time": self._slam_real_time, "ret_code": 0}

    def _h_slam_status(self, data):
        """Scanning status (1025); returns the built map after end if asked."""
        resp = {"slam_status": self.slam_status, "ret_code": 0}
        if data.get("return_resultmap") and self._slam_result is not None:
            resp["resultmap"] = self._slam_result
        return resp

    def _h_gotarget(self, data):
        denied = self._motion_denied()
        if denied is not None:
            if denied.pop("_estop", False):
                self.task_status = seer.TASK_FAILED
                self.log("[sim] goto rejected: emergency stop active")
            return denied
        if "freeGo" in data:
            # free navigation: drive straight to a world coordinate, ignoring
            # the path graph (3051 freeGo body)
            fg = data["freeGo"]
            self._speed = data.get("max_speed") or self.speed
            x0, y0 = self._pos_now()
            x1, y1 = float(fg.get("x", x0)), float(fg.get("y", y0))
            t0 = time.monotonic()
            self._seg = (x0, y0, x1, y1, t0,
                         t0 + math.hypot(x1 - x0, y1 - y0)
                         / max(self._speed, 1e-6))
            self._route = []
            self.target = None
            self._dwell = {}
            self._dwell_until = None
            self.task_status = seer.TASK_RUNNING
            self.log("[sim] freeGo -> (%.2f, %.2f)" % (x1, y1))
            return {"ret_code": 0}
        target = data.get("id")
        if target not in self.stations:
            self.task_status = seer.TASK_FAILED
            self.target = target
            self.log("[sim] unknown station '%s' -> FAILED" % target)
            return {"ret_code": 0}
        # like the real robot's 3051: plan from where the robot PHYSICALLY is
        # (nearest node to the current position, not a stale current_station),
        # then travel to that node and follow the map's path graph to target.
        start = self._nearest_station()
        route = shortest_path(self.graph, start, target)
        if route is None:
            self.task_status = seer.TASK_FAILED
            self.target = target
            self.log("[sim] no path %s -> %s -> FAILED" % (start, target))
            return {"ret_code": 0}
        self._speed = data.get("max_speed") or self.speed
        self.target = target
        # if the robot is off the node (e.g. after jogging), drive to it first
        # then walk the edges; if already on it, skip the zero-length leg
        px, py = self._pos_now()
        sx, sy = self.stations[start]
        if math.hypot(sx - px, sy - py) < 0.05:
            self._route = route[1:] if len(route) > 1 else [target]
        else:
            self._route = list(route)
        self.task_status = seer.TASK_RUNNING
        self._dwell = {}
        self._dwell_until = None
        self._start_leg(self._route[0])
        self.log("[sim] goto %s via %s (%.2f m/s, task_id=%s)"
                 % (target, "->".join(route), self._speed, data.get("task_id")))
        return {"ret_code": 0}

    def _h_gotargetlist(self, data):
        """Designated path (3066): walk the given nodes in order, no re-plan."""
        denied = self._motion_denied()
        if denied is not None:
            if denied.pop("_estop", False):
                self.task_status = seer.TASK_FAILED
                self.log("[sim] task chain rejected: emergency stop active")
            return denied
        lst = data.get("move_task_list", [])
        seq = []
        for seg in lst:
            src = seg.get("source_id")
            dst = seg.get("id")
            src = self.at_station if src == "SELF_POSITION" else src
            dst = self.at_station if dst == "SELF_POSITION" else dst
            if not seq:
                seq.append(src)
            seq.append(dst)
        seq = [n for i, n in enumerate(seq) if i == 0 or n != seq[i - 1]]
        if len(seq) < 2:
            # no movement, but an in-place wait (SELF_POSITION duration) may
            # still be requested -> hold here for the total dwell, then finish
            total = sum((s.get("duration") or 0) for s in lst) / 1000.0
            if total > 0 and seq:
                self.target = seq[0]
                self._route = []
                self._dwell = {}
                self.task_status = seer.TASK_RUNNING
                self._dwell_until = time.monotonic() + total
                self.log("[sim] in-place dwell %.1fs at %s" % (total, seq[0]))
            return {"ret_code": 0}
        for a, b in zip(seq, seq[1:]):
            if a not in self.stations or b not in self.stations:
                self.task_status = seer.TASK_FAILED
                self.target = b
                self.log("[sim] designated path unknown node %s/%s -> FAILED"
                         % (a, b))
                return {"ret_code": 0}
            if b not in self.graph.get(a, []):
                self.task_status = seer.TASK_FAILED
                self.target = b
                self.log("[sim] designated path jump %s->%s not connected "
                         "-> FAILED" % (a, b))
                return {"ret_code": 0}
        # per-node post-arrival dwell (3066 "duration", ms -> s), keyed by the
        # destination station; a SELF_POSITION in-place wait maps onto at_station
        self._dwell = {}
        for seg in lst:
            dur = seg.get("duration")
            if not dur:
                continue
            dst = seg.get("id")
            dst = self.at_station if dst == "SELF_POSITION" else dst
            self._dwell[dst] = self._dwell.get(dst, 0.0) + dur / 1000.0
        self._speed = self.speed
        self.target = seq[-1]
        # if off the first node (e.g. after jogging), drive to it first so the
        # path matches the real robot; if already on it, skip the zero leg
        px, py = self._pos_now()
        sx, sy = self.stations[seq[0]]
        if math.hypot(sx - px, sy - py) < 0.05:
            self.at_station = seq[0]
            self._route = seq[1:]
        else:
            self._route = list(seq)
        self.task_status = seer.TASK_RUNNING
        self._dwell_until = None
        # a wait scheduled at the start node holds before the first leg begins
        start_dwell = self._dwell.pop(seq[0], 0.0)
        if start_dwell > 0:
            self._dwell_until = time.monotonic() + start_dwell
            self.log("[sim] dwell %.1fs at %s" % (start_dwell, seq[0]))
        else:
            self._start_leg(self._route[0])
        self.log("[sim] designated path via %s (%.2f m/s)"
                 % ("->".join(seq), self._speed))
        return {"ret_code": 0}

    def _h_pause(self, _):
        if self.task_status == seer.TASK_RUNNING and self._seg:
            self._paused_left = self._seg[5] - time.monotonic()
            self.x, self.y = self._pos_now()
            self._seg = None
            self.task_status = seer.TASK_SUSPENDED
            self.log("[sim] paused")
        return {"ret_code": 0}

    def _h_resume(self, _):
        if self.task_status == seer.TASK_SUSPENDED and self._paused_left is not None:
            # resume toward the current waypoint (not the final goal)
            leg = self._route[0] if self._route else self.target
            x1, y1 = self.stations[leg]
            t0 = time.monotonic()
            self._seg = (self.x, self.y, x1, y1, t0, t0 + self._paused_left)
            self._paused_left = None
            self.task_status = seer.TASK_RUNNING
            self.log("[sim] resumed")
        return {"ret_code": 0}

    def _h_cancel(self, _):
        if self.task_status in (seer.TASK_RUNNING, seer.TASK_SUSPENDED):
            self.x, self.y = self._pos_now()
            self._seg = None
            self._route = []
            self._dwell = {}
            self._dwell_until = None
            self.task_status = seer.TASK_CANCELED
            self.log("[sim] canceled")
        return {"ret_code": 0}

    def _h_loc(self, _):
        x, y = self._pos_now()
        # localization confidence: high when relocated, low while (re)locating
        conf = 0.98 if self.reloc_status in (seer.RELOC_SUCCESS,
                                             seer.RELOC_COMPLETED) else 0.35
        return {"x": x, "y": y, "angle": self.angle, "confidence": conf,
                "current_station": self.at_station, "ret_code": 0}

    def _h_all1(self, data):
        # batch status (1100): pose(1004) + laser(1009) in one snapshot,
        # like a real robot — locverify's recorder prefers this so the
        # pose and scan cannot drift apart between two requests.
        resp = dict(self._h_loc(None))
        if (data or {}).get("return_laser", True):
            resp.update(self._h_laser(None))
        return resp

    def _h_battery(self, _):
        return {"battery_level": 0.87, "battery_temp": 30.0,
                "charging": False, "voltage": 26.5, "current": 3.2,
                "ret_code": 0}

    def _h_stations(self, _):
        return {"stations": [
            {"id": name, "type": "LocationMark", "x": x, "y": y,
             "r": 0.0, "desc": ""}
            for name, (x, y) in self.stations.items()], "ret_code": 0}

    def _h_robot_info(self, _):
        return {"model": "SIM-100", "vehicle_id": "sim-robot",
                "version": "v0.0.0-sim", "current_map": self.map_name,
                "ret_code": 0}

    def _h_robot_model(self, _):
        if self.model is not None:
            return dict(self.model, ret_code=0)
        # model-file stand-in shaped like a real one: chassis footprint params
        # live as double params inside the 'chassis' deviceType.
        def dbl(key, val):
            return {"key": key, "type": "double", "unit": "m",
                    "doubleValue": val}
        chassis = {"ord": 0, "name": "chassis", "maxCount": 1, "devices": [
            {"name": "chassis", "isEnabled": True, "deviceParams": [
                {"key": "shape", "type": "arrayParam", "arrayParam": {"params": [
                    dbl("width", 0.6), dbl("head", 0.45), dbl("tail", 0.45),
                    dbl("height", 0.4), dbl("radius", 0.2)]}}]}]}
        return {"model": "SIM-100", "deviceTypes": [chassis], "ret_code": 0}

    def _h_upload_model(self, data):
        # a real robot applies + persists the uploaded model, so a later
        # download (1500) returns it; mirror that by storing it.
        if isinstance(data, dict):
            self.model = data
        self.log("[sim] model uploaded, applied and stored (4200)")
        return {"ret_code": 0}

    def _h_loaded_map(self, _):
        return {"current_map": self.map_name, "maps": [self.map_name],
                "ret_code": 0}

    def _h_map_md5(self, data):
        # map MD5 (1302): fingerprint of the stored map "file". The sim has
        # no file, so hash the canonical JSON of what 4011 would serve —
        # consistent with a re-download, which is what Verify Map compares.
        import hashlib
        out = []
        for name in (data or {}).get("map_names", []):
            if name != self.map_name:
                return {"ret_code": 1, "err_msg": "no such map: %s" % name}
            body = json.dumps(self._h_download_map({"map_name": name}),
                              sort_keys=True).encode()
            out.append({"name": name, "md5": hashlib.md5(body).hexdigest()})
        return {"map_info": out, "ret_code": 0}

    def _h_upload_map(self, data):
        """Push map (4010): store the whole smap and re-derive routing so a
        later download (4011)/stations (1301) reflects the pushed map."""
        if not isinstance(data, dict):
            return {"ret_code": 1, "err_msg": "map body must be a JSON object"}
        self.smap = data
        self.map_name = data.get("mapName") or data.get("map_name") \
            or self.map_name
        derived = stations_from_smap(data)
        if derived:
            self.stations = dict(derived)
            edges = edges_from_smap(data)
            self.graph = edges or {a: [b for b in self.stations if b != a]
                                   for a in self.stations}
        self.log("[sim] map pushed and stored (4010): %s (%d stations)"
                 % (self.map_name, len(self.stations)))
        return {"ret_code": 0}

    def _h_switch_map(self, data):
        """Switch active map (2022). The sim's stored map IS its active map, so
        this succeeds if the requested name matches the stored one."""
        name = data.get("map_name")
        if name and name != self.map_name:
            return {"ret_code": 1,
                    "err_msg": "no such map: %s" % name}
        self.log("[sim] active map switched (2022): %s" % self.map_name)
        return {"ret_code": 0}

    def _h_download_map(self, data):
        if data.get("map_name") not in (self.map_name, None):
            return {"ret_code": 40051, "err_msg": "no this map file"}
        if self.smap is not None:
            return self.smap
        # smap-like JSON: wall point cloud around the stations + path edges.
        # NOTE: field names follow the common SEER smap layout; the real
        # schema (wiki "Appendix C: Map Format") should be checked against a
        # map downloaded from a real robot.
        xs = [x for x, _ in self.stations.values()]
        ys = [y for _, y in self.stations.values()]
        x0, x1 = min(xs) - 1.0, max(xs) + 1.0
        y0, y1 = min(ys) - 1.0, max(ys) + 1.0
        pts = []
        steps = 40
        for i in range(steps + 1):
            k = i / steps
            pts += [{"x": x0 + (x1 - x0) * k, "y": y0},
                    {"x": x0 + (x1 - x0) * k, "y": y1},
                    {"x": x0, "y": y0 + (y1 - y0) * k},
                    {"x": x1, "y": y0 + (y1 - y0) * k}]
        names = list(self.stations)
        curves = []
        for a, b in zip(names, names[1:] + names[:1]):
            (ax, ay), (bx, by) = self.stations[a], self.stations[b]
            curves.append({"className": "StraightPath",
                           "instanceName": "%s-%s" % (a, b),
                           "startPos": {"instanceName": a,
                                        "pos": {"x": ax, "y": ay}},
                           "endPos": {"instanceName": b,
                                      "pos": {"x": bx, "y": by}}})
        return {
            "mapName": "sim_map",
            "normalPosList": pts,
            "advancedPointList": [
                {"className": "LandMark", "instanceName": n,
                 "pos": {"x": x, "y": y, "dir": 0.0}}
                for n, (x, y) in self.stations.items()],
            "advancedCurveList": curves,
        }

    def _h_speed(self, _):
        moving = self.task_status == seer.TASK_RUNNING
        return {"vx": self.speed if moving else 0.0, "vy": 0.0, "w": 0.0,
                "ret_code": 0}

    def _h_laser(self, _):
        # two lidars (front + rear) so the SIL overlay shows the per-lidar
        # colour split, like a real robot.
        beams = [{"angle": a, "dist": 2.0, "valid": True}
                 for a in range(-130, 131, 5)]
        lasers = [
            {"beams": beams,
             "install_info": {"x": 0.4, "y": -0.25, "yaw": -45.0}},
            {"beams": beams,
             "install_info": {"x": -0.4, "y": 0.25, "yaw": 135.0}}]
        # real robots also return laser_beams: the same scan as [[x, y], ...]
        # world coordinates (used by locverify's recorder); mirror that
        x, y = self._pos_now()
        pts = geometry.laser_world_points((x, y, self.angle), lasers)
        return {"lasers": lasers,
                "laser_beams": [[px, py] for px, py, _i in pts],
                "ret_code": 0}

    def _h_nav_status(self, _):
        # unfinished_path = waypoints still ahead; finished = at_station so far
        unfinished = list(self._route)
        finished = [self.at_station] if self.at_station else []
        return {"task_status": self.task_status, "task_type": 3,
                "target_id": self.target or "",
                "finished_path": finished, "unfinished_path": unfinished,
                "ret_code": 0}

    def _h_reloc_status(self, _):
        return {"reloc_status": self.reloc_status, "ret_code": 0}

    def _h_estop_status(self, _):
        # 'emergency' is the red button on the robot body, distinct from the
        # soft stop set over the wire by 6004 ('soft_emc'). Only the physical
        # one is a safety-rated stop; tests drive it via robot.physical_estop.
        halted = self.estop or self.physical_estop
        return {"emergency": self.physical_estop, "driver_emc": halted,
                "electric": not halted, "soft_emc": self.estop,
                "ret_code": 0}

    def _h_lock(self, data):
        """Preempt control (4005), conservatively: an existing owner is not
        evicted. The real robot may well preempt silently -- but a bridge
        written against a refusal survives either behaviour, and one written
        against silent preemption does not.
        """
        nick = data.get("nick_name", "")
        if self.locked and self.owner_ip and self._peer_ip \
                and self.owner_ip != self._peer_ip:
            self.log("[sim] seize by '%s' refused: held by '%s' (%s)"
                     % (nick, self.owner, self.owner_ip))
            return {"ret_code": ERR_LOCK_REQUIRE,
                    "err_msg": "Failed to obtain control"}
        self.locked = True
        self.owner = nick
        self.owner_ip = self._peer_ip or ""
        self.log("[sim] control seized by '%s'" % self.owner)
        return {"ret_code": 0}

    def _h_unlock(self, _):
        """Release control (4006): only the holder may release its own lock."""
        if self.locked and self.owner_ip and self._peer_ip \
                and self.owner_ip != self._peer_ip:
            self.log("[sim] release refused: held by '%s' (%s)"
                     % (self.owner, self.owner_ip))
            return {"ret_code": ERR_LOCK_RELEASE,
                    "err_msg": "Failed to release control"}
        self.log("[sim] control released by '%s'" % self.owner)
        self.locked = False
        self.owner = ""
        self.owner_ip = ""
        return {"ret_code": 0}

    def _h_control_owner(self, _):
        return {"locked": self.locked, "nick_name": self.owner,
                "ip": self.owner_ip if self.locked else "",
                "type": 0xDD if self.locked else 0, "ret_code": 0}


class SimServer:
    """Serves the wire protocol for one SimRobot on status/control/nav ports."""

    def __init__(self, robot, host="127.0.0.1", ports=None):
        self.robot = robot
        self.host = host
        self.ports = ports or {"status": seer.PORT_STATUS,
                               "control": seer.PORT_CONTROL,
                               "nav": seer.PORT_NAV,
                               "config": seer.PORT_CONFIG,
                               "other": seer.PORT_OTHER}
        self._servers = []
        self.bound = {}

    def start(self):
        for role, port in self.ports.items():
            srv = socket.socket()
            srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            srv.bind((self.host, port))
            srv.listen(10)
            self.bound[role] = srv.getsockname()[1]
            self._servers.append(srv)
            threading.Thread(target=self._accept_loop, args=(srv,),
                             daemon=True).start()
        return self

    def _accept_loop(self, srv):
        while True:
            try:
                conn, _ = srv.accept()
            except OSError:
                return
            threading.Thread(target=self._serve_conn, args=(conn,),
                             daemon=True).start()

    def _serve_conn(self, conn):
        try:
            peer_ip = conn.getpeername()[0]
        except OSError:
            peer_ip = None
        with conn:
            while True:
                head = self._recv_exact(conn, seer.HEADER_LEN)
                if head is None:
                    return
                sync, _ver, serial, length, api_no = struct.unpack(
                    seer.HEADER_FMT, head)[:5]
                if sync != seer.SYNC:
                    return  # per wiki: bad header -> disconnect silently
                body = self._recv_exact(conn, length) if length else b""
                try:
                    data = json.loads(body) if body else None
                except ValueError:
                    data = None
                resp = json.dumps(
                    self.robot.handle(api_no, data, peer_ip)).encode()
                if self.robot.response_delay:
                    time.sleep(self.robot.response_delay)
                try:
                    conn.sendall(struct.pack(
                        seer.HEADER_FMT, seer.SYNC, seer.VERSION, serial,
                        len(resp), api_no + 10000, b"\x00" * 6) + resp)
                except OSError:
                    return      # client hung up while we held the reply

    @staticmethod
    def _recv_exact(conn, n):
        buf = b""
        while len(buf) < n:
            try:
                chunk = conn.recv(n - len(buf))
            except OSError:
                return None
            if not chunk:
                return None
            buf += chunk
        return buf

    def close(self):
        for srv in self._servers:
            srv.close()


def main():
    ap = argparse.ArgumentParser(description="Robokit SIL simulator")
    ap.add_argument("--speed", type=float, default=0.5, help="m/s (default 0.5)")
    ap.add_argument("--reloc-time", type=float, default=1.5,
                    help="relocation duration in s (default 1.5)")
    ap.add_argument("--old-rbk", action="store_true",
                    help="emulate pre-3.4.6.1800 Robokit (needs 2003 confirm)")
    ap.add_argument("--map", help="JSON file {station: [x, y], ...}")
    ap.add_argument("--smap", help="real SEER .smap file to serve via 4011")
    ap.add_argument("--model", help="real robot model JSON to serve via 1500")
    args = ap.parse_args()

    stations = None
    if args.map:
        with open(args.map, encoding="utf-8") as f:
            stations = {k: tuple(v) for k, v in json.load(f).items()}
    smap, map_name = None, "sim_map"
    if args.smap:
        with open(args.smap, encoding="utf-8") as f:
            smap = json.load(f)
        import os
        map_name = os.path.splitext(os.path.basename(args.smap))[0]
    model = None
    if args.model:
        with open(args.model, encoding="utf-8") as f:
            model = json.load(f)

    robot = SimRobot(stations=stations, speed=args.speed,
                     reloc_time=args.reloc_time, old_rbk=args.old_rbk,
                     smap=smap, map_name=map_name, model=model)
    SimServer(robot).start()
    print("[sim] Robokit simulator on 127.0.0.1 "
          "ports 19204/19205/19206/19207/19210")
    print("[sim] stations: %s" % ", ".join(
        "%s(%.1f,%.1f)" % (k, x, y) for k, (x, y) in robot.stations.items()))
    print("[sim] run:  python3 seer_client.py 127.0.0.1")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n[sim] bye")


if __name__ == "__main__":
    main()
