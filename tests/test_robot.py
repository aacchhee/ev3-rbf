"""Compare the same lesson in the EV3 user slot and direct command slot."""

from hashlib import sha256
import struct
import unittest
from unittest.mock import Mock

import ev3_dc as ev

from lesson import lesson
from robot import Robot
from tests.test_programs import trace


class DirectBrick:
    """Wrap each packet as the firmware would. Each call has fresh VM memory."""

    def __init__(self, **hardware):
        self.hardware = hardware
        self.events = []
        self.commands = 0

    def send_direct_cmd(self, ops, *, local_mem, global_mem, sync_mode):
        if sync_mode != ev.SYNC or global_mem != 1 or not 0 <= local_mem <= 63:
            raise AssertionError("unexpected direct command memory or reply mode")
        if len(ops) >= 256:
            raise AssertionError("unexpectedly large action packet")
        header = struct.pack("<4sIHHIIHHI", b"LEGO", len(ops) + 29, 104, 1,
                             global_mem, 28, 0, 0, local_mem)
        reply = bytearray([255])
        self.commands += 1
        self.events.extend(trace(header + ops + b"\x0a", reply=reply, **self.hardware))
        return bytes(reply)


class SameLesson(unittest.TestCase):
    def test_live_and_saved_chime(self):
        robot = lesson()
        brick = DirectBrick()
        before = robot.compile()
        # EV3Basic's independent assembly of tests/reference/Lesson.lms.
        self.assertEqual(sha256(before).hexdigest(),
                         "cfaa1bd8cceac7563cfbc88526acc9cb77460cc8705cbff65fa7bb7f55c5d2fa")
        robot.run_live(brick)
        self.assertEqual(brick.commands, 3)
        self.assertEqual(brick.events, trace(before))
        self.assertEqual(brick.events, [
            ("tone", 20, 523, 150), ("wait", 100), ("tone", 20, 784, 250)
        ])
        self.assertEqual(before, robot.compile())

    def test_touch_and_drive(self):
        robot = Robot()
        robot.beep()
        robot.wait_for_touch(port=4, timeout=1)
        robot.drive(speed=-25, seconds=2)
        robot.beep(880)
        for kind in (ev.EV3_TOUCH, ev.NXT_TOUCH):
            hardware = dict(sensor=kind, sensor_port=4, samples=[100, -128, 0, 100])
            brick = DirectBrick(**hardware)
            robot.run_live(brick, allow_motion=True)
            self.assertEqual(brick.events, trace(robot.compile(), **hardware))
            self.assertEqual(brick.events[5:], [
                ("sync", 0, 6, -25, 0, 2000, 1), ("ready", 0, 6),
                ("tone", 20, 880, 150)
            ])

    def test_failures_end_the_sequence(self):
        robot = Robot()
        robot.wait_for_touch(timeout=0.3)
        robot.drive(seconds=1)
        robot.beep(1000)
        for hardware in [dict(sensor=126), dict(sensor=29), dict(samples=[100] * 3),
                         dict(samples=[0, 100], b=126), dict(samples=[0, 100], c=1)]:
            with self.subTest(hardware=hardware):
                brick = DirectBrick(**hardware)
                with self.assertRaisesRegex(RuntimeError, "missing device"):
                    robot.run_live(brick, allow_motion=True)
                self.assertEqual(brick.events, trace(robot.compile(), **hardware))
                self.assertEqual(brick.events[-1], ("tone", 20, 262, 400))
                self.assertFalse(any(e[0] == "sync" for e in brick.events))

    def test_preflight_and_busy(self):
        robot = Robot()
        robot.beep()
        robot.drive(seconds=2)
        brick = DirectBrick()
        with self.assertRaises(PermissionError):
            robot.run_live(brick)
        self.assertEqual(brick.commands, 0)
        for state in [dict(slot=16), dict(speed=-10), dict(busy_ticks=1)]:
            brick = DirectBrick(**state)
            with self.assertRaisesRegex(RuntimeError, "busy"):
                robot.run_live(brick, allow_motion=True)
            self.assertFalse(any(e[0] == "sync" for e in brick.events))

    def test_no_retry_on_uncertain_result(self):
        robot = Robot()
        robot.drive(seconds=2)
        robot.beep()
        for failure in [TimeoutError(), b"", b"\x01\x00"]:
            brick = Mock(spec=ev.EV3)
            brick.send_direct_cmd.side_effect = [failure]
            with self.assertRaises((TimeoutError, RuntimeError)):
                robot.run_live(brick, allow_motion=True)
            brick.send_direct_cmd.assert_called_once()

    def test_repeated_actions_share_scratch_space(self):
        robot = Robot()
        for _ in range(12):
            robot.wait_for_touch(timeout=1)
            robot.drive(seconds=0.25)
        events = trace(robot.compile(), samples=[0, 100] * 12)
        self.assertEqual(events.count(("sync", 0, 6, 25, 0, 250, 1)), 12)

    def test_ports_duration_and_validation(self):
        robot = Robot(motors="AD")
        robot.drive(seconds=1.5)
        self.assertIn(bytes.fromhex("b1 00 09 19 00 82 dc 05 01 aa 00 09"), robot.compile())
        for invalid in ("BB", "ZC", "ABC", None):
            with self.assertRaises(ValueError):
                Robot(motors=invalid)
        for invalid in (0, -1, 0.0001, 11, float("nan"), float("inf"), True):
            with self.assertRaises(ValueError):
                robot.drive(seconds=invalid)
        with self.assertRaises(ValueError):
            robot.wait_for_touch(port=0)
        with self.assertRaises(ValueError):
            robot.wait_for_touch(timeout=0.1)
        with self.assertRaises(ValueError):
            robot.drive(seconds=2, speed=True)
        with self.assertRaises(ValueError):
            Robot().compile()
