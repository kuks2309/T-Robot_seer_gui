#!/usr/bin/env python3
"""SEER Robokit TCP navigation client.

Implements the official tutorial flow (node-to-node path navigation):
  relocation 2002 -> poll 1021 -> (confirm 2003 on old Robokit) ->
  path navigation 3051 -> poll 1020 -> repeat.

Protocol reference: references/seer/robokit-api/ (extracted from the
SEER Robokit API Protocol wiki, accessed 2026-07-10).
Frame: 16-byte big-endian header (0x5A, version, serial, length, api_no,
6 reserved bytes) + JSON body; response number = request number + 10000.
"""

import json
import socket
import struct
import sys
import time

HEADER_FMT = ">BBHIH6s"
HEADER_LEN = 16
SYNC = 0x5A
VERSION = 0x01  # RBK(Robokit) 3.4

PORT_STATUS = 19204   # Robot Status API (1000-1999)
PORT_CONTROL = 19205  # Robot Control API (2000-2999)
PORT_NAV = 19206      # Robot Navigation API (3000-3999)
PORT_CONFIG = 19207   # Robot Configuration API (4000-4999)
PORT_OTHER = 19210    # Other API (6000-6999)

API_RELOC = 2002
API_CONFIRM_LOC = 2003
API_GOTARGET = 3051
API_GOTARGETLIST = 3066
API_BATTERY = 1007
API_LASER = 1009
API_ESTOP_STATUS = 1012
API_NAV_STATUS = 1020
API_RELOC_STATUS = 1021
API_ROBOT_INFO = 1000
API_ROBOT_MODEL = 1500
API_CONTROL_OWNER = 1060
API_LOADED_MAP = 1300
API_STATIONS = 1301
API_MAP_MD5 = 1302
API_LOCK = 4005
API_UNLOCK = 4006
API_STOP_MOTION = 2000
API_OPEN_LOOP = 2010
API_SWITCH_MAP = 2022
API_UPLOAD_MAP = 4010
API_DOWNLOAD_MAP = 4011
API_UPLOAD_MODEL = 4200
API_SOFT_ESTOP = 6004
API_SLAM_STATUS = 1025
API_SLAM_START = 6100
API_SLAM_END = 6101

RELOC_SUCCESS = 1
RELOC_RELOCING = 2
RELOC_COMPLETED = 3  # pre-3.4.6.1800 only: done but unconfirmed

TASK_RUNNING = 2
TASK_SUSPENDED = 3
TASK_COMPLETED = 4
TASK_FAILED = 5
TASK_CANCELED = 6

POLL_INTERVAL = 0.2  # wiki recommends >= 100-200 ms between requests


class RobokitError(Exception):
    """Raised when the robot answers with a non-zero ret_code or bad frame."""


class RobokitClient:
    def __init__(self, ip, timeout=5.0, ports=None):
        self.ip = ip
        self.timeout = timeout
        self.ports = ports or {
            "status": PORT_STATUS,
            "control": PORT_CONTROL,
            "nav": PORT_NAV,
            "config": PORT_CONFIG,
            "other": PORT_OTHER,
        }
        self._socks = {}
        self._serial = 0

    # -- transport ---------------------------------------------------------

    def _conn(self, role):
        """Return a connected socket for the given port role (lazy, reused)."""
        sock = self._socks.get(role)
        if sock is None:
            sock = socket.create_connection(
                (self.ip, self.ports[role]), timeout=self.timeout)
            self._socks[role] = sock
        return sock

    def _drop(self, role):
        """Close and forget a role's socket so the next call reconnects.

        Used after any timeout / framing error: once a response is missed or
        a partial frame is read, leftover bytes desynchronize the stream and
        every later read is garbage. A fresh connection is the clean recovery.
        """
        sock = self._socks.pop(role, None)
        if sock is not None:
            try:
                sock.close()
            except OSError:
                pass

    def _recv_exact(self, sock, n):
        buf = b""
        while len(buf) < n:
            chunk = sock.recv(n - len(buf))
            if not chunk:
                raise RobokitError("connection closed by robot")
            buf += chunk
        return buf

    def call(self, role, api_no, data=None):
        """Send one request and wait for its response (question-answer mode).

        Returns the decoded JSON object ({} when the body is empty). On any
        transport or framing error the role's socket is dropped so the next
        call reconnects cleanly instead of staying desynchronized.
        """
        body = json.dumps(data).encode() if data is not None else b""
        self._serial = (self._serial + 1) % 65536
        header = struct.pack(HEADER_FMT, SYNC, VERSION, self._serial,
                             len(body), api_no, b"\x00" * 6)
        try:
            sock = self._conn(role)
            sock.sendall(header + body)

            rhead = self._recv_exact(sock, HEADER_LEN)
            sync, _ver, serial, length, res_no = struct.unpack(
                HEADER_FMT, rhead)[:5]
            if sync != SYNC:
                raise RobokitError("bad sync byte 0x%02X" % sync)
            if res_no != api_no + 10000:
                raise RobokitError("response number %d does not match "
                                   "request %d" % (res_no, api_no))
            if serial != self._serial:
                raise RobokitError(
                    "serial mismatch (sent %d, got %d)" % (self._serial, serial))
            rbody = self._recv_exact(sock, length) if length else b""
        except (OSError, RobokitError, ValueError):
            self._drop(role)   # stream may be corrupt; reconnect next time
            raise
        resp = json.loads(rbody) if rbody else {}
        ret = resp.get("ret_code", 0)
        if ret not in (0, None):
            raise RobokitError("API %d error ret_code=%s err_msg=%s"
                               % (api_no, ret, resp.get("err_msg", "")))
        return resp

    def reconnect(self):
        """Drop all sockets so every role reconnects fresh on its next call."""
        self.close()

    def close(self):
        for sock in self._socks.values():
            try:
                sock.close()
            except OSError:
                pass
        self._socks.clear()

    # -- tutorial steps ----------------------------------------------------

    def reloc_status(self):
        return self.call("status", API_RELOC_STATUS).get("reloc_status")

    def battery(self):
        """Query battery status (1007): battery_level [0,1], charging, ..."""
        return self.call("status", API_BATTERY)

    def stations(self):
        """Query stations of the currently loaded map (1301).

        Returns a list of {"id", "type", "x", "y", "r", "desc"} objects.
        """
        return self.call("status", API_STATIONS).get("stations", [])

    def loaded_map(self):
        """Query the loaded map name and stored map list (1300)."""
        return self.call("status", API_LOADED_MAP)

    def map_md5(self, map_names):
        """Query MD5 of stored maps (1302): {name: md5}.

        Maps must exist on the robot; the md5 is of the robot's stored
        map file, so it identifies the exact file the robot is using.
        """
        resp = self.call("status", API_MAP_MD5, {"map_names": map_names})
        return {m.get("name"): m.get("md5")
                for m in resp.get("map_info", []) or []}

    def laser(self):
        """Query laser point cloud (1009): {'lasers': [{beams, install_info}]}."""
        return self.call("status", API_LASER)

    def robot_info(self):
        """Query robot information (1000): model, vehicle_id, version, ..."""
        return self.call("status", API_ROBOT_INFO)

    def robot_model(self):
        """Download the robot model file (1500). Response body IS the model
        JSON (footprint/size, kinematics, device mounts); schema is
        robot-specific, so inspect a real robot's file for exact fields."""
        return self.call("status", API_ROBOT_MODEL)

    def upload_model(self, model):
        """Upload + apply a robot model file (4200, config port)."""
        return self.call("config", API_UPLOAD_MODEL, model)

    def download_map(self, map_name):
        """Download a whole map as JSON (4011, config port).

        On success the response body IS the map JSON (smap); on failure it
        carries ret_code/err_msg, which call() raises as RobokitError.
        """
        return self.call("config", API_DOWNLOAD_MAP, {"map_name": map_name})

    def upload_map(self, smap):
        """Push a whole map (smap JSON) to the robot (4010, config port).

        The request body IS the entire map JSON; the robot stores it and the
        response carries only ret_code/err_msg. NOTE: 4010 only STORES the map;
        it does NOT switch the active (current) map — call switch_map() after
        it so navigation actually uses the uploaded map's stations.
        """
        return self.call("config", API_UPLOAD_MAP, smap)

    def switch_map(self, map_name):
        """Switch the robot's active/current map (2022, control port).

        After parsing/validating the map, current_map updates to map_name and
        the load status becomes 'Map Loaded Successfully'. The map must already
        be stored on the robot (e.g. after upload_map).
        """
        return self.call("control", API_SWITCH_MAP, {"map_name": map_name})

    def open_loop(self, vx=0.0, vy=0.0, w=0.0, duration=400):
        """Open-loop (jog) motion (2010, control port).

        vx/vy in m/s (robot frame: +x forward, +y left), w in rad/s (CCW +).
        duration ms bounds how long the robot keeps this velocity if no new
        command arrives (0 = keep indefinitely). Issuing this cancels any
        running navigation task.
        """
        return self.call("control", API_OPEN_LOOP,
                          {"vx": vx, "vy": vy, "w": w, "duration": duration})

    def stop_motion(self):
        """Stop open-loop motion (2000, control port)."""
        return self.call("control", API_STOP_MOTION)

    def start_slam(self, slam_type=1, real_time=False, params=None):
        """Start map scanning / SLAM (6100, other port).

        slam_type: 1=2D, 2=2D real-time, 3=3D, 4=3D real-time. Drive the robot
        (e.g. by jog) to build the map, then call end_slam and poll slam_status
        with return_resultmap until the built map comes back.

        params: optional extra mapping-parameter fields (resolution, loop
        closure, update steps, ...). NOTE: only slam_type/real_time are in the
        extracted 6100 doc; these mirror RoboShop's "Configure Mapping
        Parameters" and are sent best-effort (the robot may ignore unknowns).
        """
        body = {"slam_type": int(slam_type), "real_time": bool(real_time)}
        if params:
            body.update(params)
        return self.call("other", API_SLAM_START, body)

    def end_slam(self):
        """End SLAM / map scanning (6101, other port)."""
        return self.call("other", API_SLAM_END)

    def slam_status(self, return_resultmap=False):
        """Query scanning status (1025, status port).

        slam_status: 0=none, 1=2D offline, 2=2D real-time, 3=3D offline,
        4=real-time. When return_resultmap is set (after ending), 'resultmap'
        carries the built map once it is ready (poll until non-empty).
        """
        return self.call("status", API_SLAM_STATUS,
                         {"return_resultmap": bool(return_resultmap)})

    def soft_estop(self, on):
        """Soft Emergency Stop (6004, other port).

        on=True makes the controller output an emergency-stop signal;
        on=False releases it. The robot must be released before it can move
        again.
        """
        return self.call("other", API_SOFT_ESTOP, {"status": bool(on)})

    def estop_status(self):
        """Query e-stop status (1012): emergency (physical button), soft_emc
        (the soft e-stop set via 6004), driver_emc, electric."""
        return self.call("status", API_ESTOP_STATUS)

    def seize_control(self, nick_name):
        """Seize (preempt) control (4005, config port). Required before the
        robot accepts motion commands; nick_name identifies this client."""
        return self.call("config", API_LOCK, {"nick_name": nick_name})

    def release_control(self):
        """Release control (4006, config port). Only releases a lock you hold."""
        return self.call("config", API_UNLOCK)

    def control_owner(self):
        """Query the current control owner (1060): locked, ip, nick_name, ..."""
        return self.call("status", API_CONTROL_OWNER)

    def relocalize(self, params=None, timeout=120.0, log=print):
        """Tutorial steps 3-5: relocation 2002 -> poll 1021 -> confirm 2003.

        params: None to only wait for current localization, or a dict such as
        {"isAuto": True}, {"home": True}, {"x":..,"y":..,"angle":..,"length":..}.
        """
        if params is not None:
            self.call("control", API_RELOC, params)
            log("relocation command (2002) accepted: %s" % params)
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            status = self.reloc_status()
            if status == RELOC_SUCCESS:
                log("localization confirmed (reloc_status=1)")
                return
            if status == RELOC_COMPLETED:
                # pre-3.4.6.1800 Robokit: needs explicit confirmation
                log("relocation completed, confirming location (2003)")
                self.call("control", API_CONFIRM_LOC)
            time.sleep(POLL_INTERVAL)
        raise RobokitError("relocation not confirmed within %.0fs" % timeout)

    def goto(self, target, source="SELF_POSITION", task_id=None,
             timeout=600.0, log=print, **options):
        """Tutorial steps 6-7: send 3051 then poll 1020 until arrival.

        Extra keyword options (max_speed, method, angle, ...) are passed
        through to the 3051 JSON data area as-is.
        Returns the final 1020 response on arrival; raises on FAILED/CANCELED.
        """
        req = {"id": target, "source_id": source}
        if task_id is not None:
            req["task_id"] = str(task_id)
        req.update(options)
        self.call("nav", API_GOTARGET, req)
        log("navigation to '%s' started (3051)" % target)
        return self._await_arrival(target, timeout, log)

    def goto_list(self, waypoints, per_options=None, task_prefix="chain",
                  timeout=600.0, log=print):
        """Designated path navigation (3066): follow `waypoints` in order.

        waypoints: ordered station ids [start, n1, n2, ...] (>= 2). The robot
        does NOT re-plan; consecutive ids must be directly connected on the
        map or the robot errors (wiki note 2). per_options[i] (optional) adds
        fields like {"operation": "JackHeight", "jack_height": 0.2} to the
        i-th segment. Polls 1020 until the final node is reached.
        """
        if len(waypoints) < 2:
            raise RobokitError("goto_list needs >= 2 waypoints (start + target)")
        segs = []
        for i in range(1, len(waypoints)):
            seg = {"source_id": waypoints[i - 1], "id": waypoints[i],
                   "task_id": "%s-%d-%d" % (task_prefix, int(time.time()), i)}
            if per_options and (i - 1) < len(per_options) and per_options[i - 1]:
                seg.update(per_options[i - 1])
            segs.append(seg)
        self.call("nav", API_GOTARGETLIST, {"move_task_list": segs})
        log("designated path started: %s" % " -> ".join(waypoints))
        return self._await_arrival(waypoints[-1], timeout, log)

    def _await_arrival(self, target, timeout, log):
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            resp = self.call("status", API_NAV_STATUS)
            status = resp.get("task_status")
            if status == TASK_COMPLETED:
                log("arrived at '%s' (task_status=4)" % target)
                return resp
            if status in (TASK_FAILED, TASK_CANCELED):
                raise RobokitError(
                    "navigation to '%s' ended with task_status=%s" % (target, status))
            time.sleep(POLL_INTERVAL)
        raise RobokitError("navigation to '%s' timed out" % target)


# -- interactive entry point ------------------------------------------------

def _ask_reloc_params():
    print("\nrelocation mode:")
    print("  1) skip (already localized)")
    print("  2) auto  {\"isAuto\": true}")
    print("  3) home  {\"home\": true}")
    print("  4) coordinates (x, y, angle)")
    choice = input("select [1-4, default 1]: ").strip() or "1"
    if choice == "2":
        return {"isAuto": True}
    if choice == "3":
        return {"home": True}
    if choice == "4":
        x = float(input("  x [m]: "))
        y = float(input("  y [m]: "))
        angle = float(input("  angle [rad, default 0]: ") or 0)
        return {"x": x, "y": y, "angle": angle}
    return None


def _print_startup_info(client):
    """Fetch and show battery (1007) and map stations (1301) before starting.

    Returns the set of known station ids ({} if the query failed/empty).
    """
    try:
        bat = client.battery()
        level = bat.get("battery_level")
        print("battery : %s%%  charging=%s  voltage=%sV"
              % ("%.0f" % (level * 100) if level is not None else "?",
                 bat.get("charging"), bat.get("voltage", "?")))
        if level is not None and level < 0.2 and not bat.get("charging"):
            print("WARNING: battery below 20%% -- consider charging first")
    except RobokitError as exc:
        print("battery query failed: %s" % exc)

    known = {}
    try:
        stations = client.stations()
        known = {s["id"]: s for s in stations if "id" in s}
        print("stations in loaded map (%d):" % len(known))
        for s in stations:
            print("  %-10s %-14s (%.2f, %.2f)"
                  % (s.get("id"), s.get("type", ""),
                     s.get("x", 0.0), s.get("y", 0.0)))
        if not known:
            print("  (map has no stations -- check the loaded map)")
    except RobokitError as exc:
        print("station list query failed: %s" % exc)
    return known


def main(argv):
    ip = argv[1] if len(argv) > 1 else input("robot IP: ").strip()
    client = RobokitClient(ip)
    try:
        client._conn("status")  # tutorial step 2: connected == boot complete
        print("connected to %s (boot complete)" % ip)

        known = _print_startup_info(client)

        client.relocalize(_ask_reloc_params())

        print("\nenter target station name to move (e.g. LM1), 'q' to quit")
        seq = 0
        while True:
            target = input("target> ").strip()
            if not target:
                continue
            if target.lower() in ("q", "quit", "exit"):
                break
            if known and target not in known:
                yn = input("'%s' is not in the loaded map station list. "
                           "send anyway? [y/N] " % target).strip().lower()
                if yn != "y":
                    continue
            seq += 1
            try:
                client.goto(target, task_id="cli-%d-%d" % (int(time.time()), seq))
            except RobokitError as exc:
                print("ERROR: %s" % exc)
    finally:
        client.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
