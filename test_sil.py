#!/usr/bin/env python3
"""SIL (Software-In-the-Loop) integration tests.

Runs the real RobokitClient against the time-based seer_sim simulator
(ephemeral ports) and verifies the full tutorial loop with realistic
timing: relocation duration, travel time between stations, pause/cancel.
"""

import time
import unittest

import seer_client as seer
from seer_sim import SimRobot, SimServer


def _quiet(*_a, **_k):
    pass


class SilTest(unittest.TestCase):
    OLD_RBK = False
    SPEED = 20.0        # fast sim so the suite stays quick
    RELOC_TIME = 0.3

    def setUp(self):
        self.robot = SimRobot(speed=self.SPEED, reloc_time=self.RELOC_TIME,
                              old_rbk=self.OLD_RBK, log=_quiet)
        self.server = SimServer(self.robot, ports={"status": 0, "control": 0,
                                                   "nav": 0}).start()
        self.client = seer.RobokitClient("127.0.0.1", timeout=3.0,
                                        ports=self.server.bound)
        seer.POLL_INTERVAL = 0.02

    def tearDown(self):
        self.client.close()
        self.server.close()

    def test_full_tutorial_loop(self):
        """relocalize -> LM2 -> LM3: takes real (simulated) travel time."""
        t0 = time.monotonic()
        self.client.relocalize({"isAuto": True}, timeout=10, log=_quiet)
        self.assertGreaterEqual(time.monotonic() - t0, self.RELOC_TIME * 0.9)

        for target in ("LM2", "LM3"):
            resp = self.client.goto(target, timeout=10, log=_quiet)
            self.assertEqual(resp["task_status"], seer.TASK_COMPLETED)
            self.assertEqual(resp["target_id"], target)

        loc = self.client.call("status", 1004)
        self.assertAlmostEqual(loc["x"], 2.0, delta=0.05)
        self.assertAlmostEqual(loc["y"], 2.0, delta=0.05)
        self.assertEqual(loc["current_station"], "LM3")

    def test_position_interpolates_while_running(self):
        self.robot.speed = 1.0  # 2 m to LM2 -> 2 s travel
        self.client.relocalize(None, timeout=5, log=_quiet)
        self.client.call("nav", seer.API_GOTARGET,
                         {"id": "LM2", "source_id": "SELF_POSITION"})
        time.sleep(0.5)
        mid = self.client.call("status", 1004)
        self.assertGreater(mid["x"], 0.05)   # left LM1...
        self.assertLess(mid["x"], 1.95)      # ...but not yet at LM2
        st = self.client.call("status", seer.API_NAV_STATUS)
        self.assertEqual(st["task_status"], seer.TASK_RUNNING)

    def test_pause_resume_cancel(self):
        self.robot.speed = 1.0
        self.client.call("nav", seer.API_GOTARGET, {"id": "LM2",
                                                   "source_id": "SELF_POSITION"})
        self.client.call("nav", 3001)  # pause
        st = self.client.call("status", seer.API_NAV_STATUS)
        self.assertEqual(st["task_status"], seer.TASK_SUSPENDED)
        self.client.call("nav", 3002)  # resume
        st = self.client.call("status", seer.API_NAV_STATUS)
        self.assertEqual(st["task_status"], seer.TASK_RUNNING)
        self.client.call("nav", 3003)  # cancel
        st = self.client.call("status", seer.API_NAV_STATUS)
        self.assertEqual(st["task_status"], seer.TASK_CANCELED)

    def test_unknown_station_fails(self):
        with self.assertRaises(seer.RobokitError):
            self.client.goto("NOPE", timeout=5, log=_quiet)

    def test_routes_through_intermediate_nodes(self):
        """LM1->LM3 has no direct edge; must pass LM2 (default ring graph)."""
        passed = []
        orig = self.robot.log

        def spy(msg):
            if "passed" in msg:
                passed.append(msg.split()[-1])
        self.robot.log = spy
        # ring graph LM1-LM2-LM3-LM4-LM1: LM1->LM3 goes via LM2
        self.robot.graph = {"LM1": ["LM2", "LM4"], "LM2": ["LM1", "LM3"],
                            "LM3": ["LM2", "LM4"], "LM4": ["LM3", "LM1"]}
        self.robot.at_station = "LM1"
        try:
            resp = self.client.goto("LM3", timeout=10, log=_quiet)
        finally:
            self.robot.log = orig
        self.assertEqual(resp["task_status"], seer.TASK_COMPLETED)
        self.assertIn("LM2", passed)  # went through the intermediate node

    def test_startup_battery_and_station_list(self):
        """Startup info: battery (1007) and loaded-map stations (1301)."""
        bat = self.client.battery()
        self.assertIn("battery_level", bat)
        self.assertGreaterEqual(bat["battery_level"], 0.0)
        stations = self.client.stations()
        self.assertEqual({s["id"] for s in stations},
                         set(self.robot.stations))
        for s in stations:
            self.assertEqual((s["x"], s["y"]), self.robot.stations[s["id"]])


class SilOldRbkTest(SilTest):
    """Same SIL suite against a pre-3.4.6.1800 robot (2003 confirm path)."""
    OLD_RBK = True

    def test_confirm_2003_needed(self):
        self.client.relocalize({"isAuto": True}, timeout=10, log=_quiet)
        self.assertEqual(self.robot.reloc_status, seer.RELOC_SUCCESS)


if __name__ == "__main__":
    unittest.main()
