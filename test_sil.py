#!/usr/bin/env python3
"""SIL (Software-In-the-Loop) integration tests.

Runs the real RobokitClient against the time-based seer_sim simulator
(ephemeral ports) and verifies the full tutorial loop with realistic
timing: relocation duration, travel time between stations, pause/cancel.
"""

import threading
import time
import unittest

from seer_core import client as seer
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


class InterlockTest(unittest.TestCase):
    """The sim refuses motion the way the real robot does, so a bridge can be
    written against those refusals without a robot on the bench.

    Rehearsed here: the physical e-stop button (1012 'emergency') and the
    control lock (4005/4006, error 40020 'Control seized by another entity').
    """

    OTHER_IP = "10.0.0.9"       # stands in for a second machine (e.g. the
    #                             desktop GUI) holding the control lock

    def setUp(self):
        self.robot = SimRobot(speed=20.0, reloc_time=0.1, log=_quiet)
        self.server = SimServer(self.robot,
                                ports={"status": 0, "control": 0, "nav": 0,
                                       "config": 0, "other": 0}).start()
        self.client = seer.RobokitClient("127.0.0.1", timeout=3.0,
                                         ports=self.server.bound)

    def tearDown(self):
        self.client.close()
        self.server.close()

    def _goto(self, station):
        """Send 3051 only -- goto() would block until arrival."""
        return self.client.call("nav", seer.API_GOTARGET,
                                {"id": station, "task_id": "t1",
                                 "source_id": "SELF_POSITION"})

    # --- physical e-stop (1012 'emergency') ---

    def test_physical_estop_reported_and_blocks_motion(self):
        self.assertFalse(self.client.estop_status()["emergency"])

        self.robot.physical_estop = True        # operator presses the button
        self.assertTrue(self.client.estop_status()["emergency"])
        self.assertFalse(self.client.estop_status()["soft_emc"],
                         "the red button must not read as a soft (6004) stop")

        self._goto("LM2")
        self.assertEqual(self.robot.task_status, seer.TASK_FAILED)

    def test_physical_estop_blocks_jog(self):
        self.robot.physical_estop = True
        self.client.open_loop(0.3, 0.0, 0.0)
        self.assertIsNone(self.robot._jog_vel, "jog must not start while the "
                                               "physical button is pressed")

    # --- control lock (4005/4006/1060) ---

    def test_motion_refused_while_another_entity_holds_control(self):
        self.robot.locked = True                # the GUI on another machine
        self.robot.owner = "jsy-ui"
        self.robot.owner_ip = self.OTHER_IP

        with self.assertRaises(seer.RobokitError) as cm:
            self._goto("LM2")
        self.assertIn("40020", str(cm.exception))
        self.assertEqual(self.robot.task_status, 0, "no task may start")

    def test_seize_refused_while_another_entity_holds_control(self):
        self.robot.locked = True
        self.robot.owner = "jsy-ui"
        self.robot.owner_ip = self.OTHER_IP

        with self.assertRaises(seer.RobokitError):
            self.client.seize_control("seer-web")
        self.assertEqual(self.robot.owner, "jsy-ui", "the holder is not evicted")

    def test_release_refused_for_a_lock_we_do_not_hold(self):
        self.robot.locked = True
        self.robot.owner = "jsy-ui"
        self.robot.owner_ip = self.OTHER_IP

        with self.assertRaises(seer.RobokitError):
            self.client.release_control()
        self.assertTrue(self.robot.locked, "someone else's lock survives")

    def test_seize_then_motion_is_allowed(self):
        self.client.seize_control("seer-web")
        owner = self.client.control_owner()
        self.assertTrue(owner["locked"])
        self.assertEqual(owner["nick_name"], "seer-web")
        self.assertEqual(owner["ip"], "127.0.0.1")

        self._goto("LM2")
        self.assertEqual(self.robot.task_status, seer.TASK_RUNNING)

        self.client.release_control()
        self.assertFalse(self.client.control_owner()["locked"])

    def test_unlocked_robot_still_accepts_motion(self):
        """Nobody holds the lock -> anyone may drive (today's GUI relies on it)."""
        self._goto("LM2")
        self.assertEqual(self.robot.task_status, seer.TASK_RUNNING)


class SharedClientRaceTest(unittest.TestCase):
    """One RobokitClient must never be shared across threads.

    RobokitClient keeps one socket per port role and a single `_serial`
    counter, and `call()` compares the reply against `self._serial` -- the
    live field, not a local copy. Two threads on one client therefore corrupt
    each other's request/response matching, and the client's own guard cannot
    be relied on to catch it.

    This test asserts the corruption *happens*, which is the point: it fixes
    the constraint the bridge is built on (exactly one worker thread owns the
    client) as an executable statement rather than a comment, and it proves
    the detector works -- so a later "the bridge shows zero corruption" test
    means something.
    """

    def test_shared_client_is_NOT_thread_safe(self):
        robot = SimRobot(log=_quiet, response_delay=0.05)
        server = SimServer(robot, ports={"status": 0, "control": 0,
                                         "nav": 0}).start()
        client = seer.RobokitClient("127.0.0.1", timeout=3.0,
                                    ports=server.bound)
        errors = []

        def hammer():
            try:
                client.call("status", 1004)
            except Exception as exc:            # noqa: BLE001 - any failure counts
                errors.append(str(exc))

        threads = [threading.Thread(target=hammer) for _ in range(8)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        client.close()
        server.close()

        self.assertTrue(errors, "8 threads sharing one client produced no "
                                "error -- the race detector is broken, so any "
                                "later 'no corruption' result is meaningless")


if __name__ == "__main__":
    unittest.main()
