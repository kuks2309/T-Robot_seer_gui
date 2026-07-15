#!/usr/bin/env python3
"""Unit tests for seer_client using a mock Robokit TCP server.

The mock speaks the real wire protocol (16-byte header + JSON,
response number = request + 10000) so the client's framing,
serial matching and tutorial flow are verified end-to-end offline.
"""

import json
import socket
import struct
import threading
import unittest

from seer_core import client as seer


class MockRobot:
    """Minimal Robokit emulator serving status/control/nav on one port each."""

    def __init__(self):
        self.reloc_answers = [seer.RELOC_RELOCING, seer.RELOC_RELOCING,
                              seer.RELOC_SUCCESS]
        self.nav_answers = [seer.TASK_RUNNING, seer.TASK_COMPLETED]
        self.received = []          # (api_no, data) in arrival order
        self._servers = []
        self._threads = []
        self.ports = {}
        for role in ("status", "control", "nav"):
            srv = socket.socket()
            srv.bind(("127.0.0.1", 0))
            srv.listen(1)
            self._servers.append(srv)
            self.ports[role] = srv.getsockname()[1]
            t = threading.Thread(target=self._serve, args=(srv,), daemon=True)
            t.start()
            self._threads.append(t)

    def _serve(self, srv):
        try:
            conn, _ = srv.accept()
        except OSError:
            return
        with conn:
            while True:
                head = self._recv_exact(conn, seer.HEADER_LEN)
                if head is None:
                    return
                sync, ver, serial, length, api_no = struct.unpack(
                    seer.HEADER_FMT, head)[:5]
                assert sync == seer.SYNC and ver == seer.VERSION
                body = self._recv_exact(conn, length) if length else b""
                data = json.loads(body) if body else None
                self.received.append((api_no, data))
                resp = json.dumps(self._answer(api_no)).encode()
                conn.sendall(struct.pack(seer.HEADER_FMT, seer.SYNC, seer.VERSION,
                                         serial, len(resp), api_no + 10000,
                                         b"\x00" * 6) + resp)

    def _answer(self, api_no):
        if api_no == seer.API_RELOC_STATUS:
            status = (self.reloc_answers.pop(0) if self.reloc_answers
                      else seer.RELOC_SUCCESS)
            return {"reloc_status": status, "ret_code": 0}
        if api_no == seer.API_NAV_STATUS:
            status = (self.nav_answers.pop(0) if self.nav_answers
                      else seer.TASK_COMPLETED)
            return {"task_status": status, "ret_code": 0}
        if api_no == seer.API_BATTERY:
            return {"battery_level": 0.5, "charging": True, "ret_code": 0}
        if api_no == seer.API_STATIONS:
            return {"stations": [{"id": "LM1", "type": "LocationMark",
                                  "x": 0.0, "y": 0.0, "r": 0.0, "desc": ""}],
                    "ret_code": 0}
        return {"ret_code": 0}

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


class ClientTest(unittest.TestCase):
    def setUp(self):
        self.robot = MockRobot()
        self.client = seer.RobokitClient("127.0.0.1", timeout=2.0,
                                        ports=self.robot.ports)
        seer.POLL_INTERVAL = 0.01  # fast polling in tests

    def tearDown(self):
        self.client.close()
        self.robot.close()

    def _quiet(self, *_args, **_kw):
        pass

    def test_call_roundtrip_and_serial(self):
        resp = self.client.call("status", seer.API_RELOC_STATUS)
        self.assertEqual(resp["reloc_status"], seer.RELOC_RELOCING)
        self.assertEqual(self.robot.received[-1], (seer.API_RELOC_STATUS, None))

    def test_relocalize_auto_flow(self):
        self.client.relocalize({"isAuto": True}, timeout=5, log=self._quiet)
        api_calls = [c[0] for c in self.robot.received]
        self.assertEqual(api_calls[0], seer.API_RELOC)          # 2002 first
        self.assertIn(seer.API_RELOC_STATUS, api_calls[1:])     # then 1021 polls
        self.assertEqual(self.robot.received[0][1], {"isAuto": True})

    def test_relocalize_old_version_confirms_with_2003(self):
        self.robot.reloc_answers = [seer.RELOC_COMPLETED, seer.RELOC_SUCCESS]
        self.client.relocalize(None, timeout=5, log=self._quiet)
        api_calls = [c[0] for c in self.robot.received]
        self.assertIn(seer.API_CONFIRM_LOC, api_calls)          # 2003 sent

    def test_goto_completes(self):
        resp = self.client.goto("LM1", task_id="t1", timeout=5,
                                log=self._quiet)
        self.assertEqual(resp["task_status"], seer.TASK_COMPLETED)
        nav_req = next(d for a, d in self.robot.received
                       if a == seer.API_GOTARGET)
        self.assertEqual(nav_req["id"], "LM1")
        self.assertEqual(nav_req["source_id"], "SELF_POSITION")
        self.assertEqual(nav_req["task_id"], "t1")

    def test_goto_failure_raises(self):
        self.robot.nav_answers = [seer.TASK_FAILED]
        with self.assertRaises(seer.RobokitError):
            self.client.goto("LM9", timeout=5, log=self._quiet)

    def test_battery_and_stations(self):
        bat = self.client.battery()
        self.assertEqual(bat["battery_level"], 0.5)
        self.assertTrue(bat["charging"])
        stations = self.client.stations()
        self.assertEqual([s["id"] for s in stations], ["LM1"])

    def test_ret_code_error_raises(self):
        orig = self.robot._answer
        self.robot._answer = lambda n: {"ret_code": 40055, "err_msg": "boom"}
        try:
            with self.assertRaises(seer.RobokitError):
                self.client.call("status", seer.API_NAV_STATUS)
        finally:
            self.robot._answer = orig


if __name__ == "__main__":
    unittest.main()
