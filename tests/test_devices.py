"""Check the extended input, display and motor contracts with no EV3 present."""

from unittest import TestCase
from unittest.mock import patch

import ev3_dc as ev

from examples import classroom as c, robots as r
from outcomes import Result
from rbf import Program
from readings import decode
from recording import LOG_PATH
from robot import Robot, brick_lesson
from runner import wait_idle
from tests.test_robot import ACTIVE, IDLE, RUNNING, STOPPED, fake_brick
from vm_trace import trace


def simulate(robot, **kwargs):
    status, files = bytearray(4), {}
    events = trace(robot.compile(), mask=robot.motor_mask, reply=status, files=files,
                   busy_ticks=None, **kwargs)
    return events, list(status), decode(files[LOG_PATH]) if files else None


class Devices(TestCase):
    def test_assembly_fixture(self):
        # Generated independently by EV3Basic from tests/reference/Devices.lms.
        expected = bytes.fromhex(
            "4C45474F5C00000068000100000000001C0000000000000011000000"
            "9E00020004120340444883090250821B01840184110084050102088052656400"
            "3B404C8408010281264C06008400841100AF00012C008296000001A30001000A")
        p = Program()
        red, green, blue, shown, key = p.local(4), p.local(4), p.local(4), p.local(4), p.local()
        p.emit(ev.opInput_ReadExt, 0, 2, 0, 4, ev.DATA_RAW, 3, red, green, blue)
        p.emit(ev.opUI_Button, ev.PRESSED, 2, key)
        p.emit(ev.opUI_Write, ev.LED, 1)
        p.emit(ev.opUI_Draw, ev.CLEAN)
        p.emit(ev.opUI_Draw, ev.SELECT_FONT, 0)
        p.emit(ev.opUI_Draw, ev.TEXT, 1, 2, 8, b"\x80Red\0")
        p.emit(ev.opMove32_F, red, shown)
        p.emit(ev.opUI_Draw, ev.VALUE, 1, 2, 38, shown, 6, 0)
        p.emit(ev.opUI_Draw, ev.UPDATE)
        p.emit(ev.opUI_Draw, ev.SELECT_FONT, 0)
        p.emit(ev.opOutput_Time_Speed, 0, 1, -20, 0, 150, 0, 1)
        p.emit(ev.opOutput_Stop, 0, 1, 0)
        self.assertEqual(p.compile(), expected)

    def test_raw_modes_busy_and_invalid_values_discard_whole_group(self):
        @brick_lesson
        def read(r):
            red, green, blue = r.rgb(3)
            mm = r.distance_mm()
            heading = r.angle()
            r.log(red, green, blue, mm, heading)
            r.show("Check", heading, mm)

        samples = [(99, 99, 99), (98, 98, 98), (11, 1024, 13),
                   (255, -2147483648, 9), (1001, 24, 500)]
        events, status, data = simulate(read(), modes=[0, 4, 4, 4, 4, 0, 0], settling=[1],
                                        inputs={3: (29, samples), 4: (30, [1700]), 2: (32, [-1234])})
        self.assertEqual(status[-1], Result.DONE)
        self.assertEqual(data.rows, ((400, 1001, 24, 500, 1700, -1234),))
        self.assertIn(("show", "Check", 0, -1234, 1700), events)

    def test_wrong_sensor_or_invalid_range_never_starts_drive(self):
        for kind, samples, code in ((5, [], Result.WRONG_SENSOR), (30, [2551]*10, Result.INVALID_SAMPLE),
                                    (30, [-1]*10, Result.INVALID_SAMPLE)):
            events, status, data = simulate(c.ultrasonic(), inputs={4: (kind, samples)})
            self.assertEqual(status[2:], [4, code])
            self.assertFalse(data.complete)
            self.assertEqual([event for event in events if event[0] in ("step", "sync", "time")], [])
            self.assertIn(("stop", 0, 7, 0), events)

    def test_invalid_syntax_is_rejected(self):
        @brick_lesson
        def bad_names(r):
            a, a, b = r.rgb()

        @brick_lesson
        def short(r):
            a, b = r.remote_channels()

        @brick_lesson
        def overwrite(r):
            r, g, b = r.rgb()

        @brick_lesson
        def bad_button(r):
            if r.button(6):
                r.stop_all()

        @brick_lesson
        def bad_port(r):
            r.motor("AB", degrees=30)

        @brick_lesson
        def invalid_table(r):
            v = (1, 2, 32768)[r.color()]

        @brick_lesson
        def bad_led(r):
            r.led("violet")

        @brick_lesson
        def bad_text(r):
            r.show("bad\x00string")

        @brick_lesson
        def bad_label(r):
            r.show("Unknown", missing)

        for factory in (bad_names, short, overwrite, bad_button, bad_port, invalid_table, bad_led,
                        bad_text, bad_label):
            with self.subTest(name=factory.__name__), self.assertRaisesRegex(ValueError, "lesson line"):
                factory()

    def test_lookup_bounds_and_missing_remote(self):
        @brick_lesson
        def select(r):
            key = r.remote()
            speed = (10, 20)[key]
            r.drive(0.2, speed=speed)

        for sample, fault in ((2, Result.MATH), (12, Result.INVALID_SAMPLE)):
            events, status, _ = simulate(select(), inputs={4: (33, [sample]*10)})
            self.assertEqual(status[-1], fault)
            self.assertFalse(any(e[0] == "sync" for e in events))
        events, status, _ = simulate(select(), inputs={4: (33, [1])})
        self.assertEqual(status[-1], Result.DONE)
        self.assertIn(("sync", 0, 6, 20, 0, 200, 1), events)

    def test_button_reads_follow_keyword_order(self):
        @brick_lesson
        def steer(r):
            r.show(label="Ready")
            r.led(color="green")
            r.drive(0.2, turn=r.button(1)*50, speed=r.button(2)*20)

        events, status, _ = simulate(steer(), buttons=(1, 2))
        self.assertEqual(status[-1], Result.DONE)
        self.assertIn(("sync", 0, 6, 20, -50, 200, 1), events)


class MotorSafety(TestCase):
    def test_single_output_guard_and_signed_direction(self):
        robot = c.jog("D", -25, 12)
        self.assertEqual(robot.motor_mask, 8)
        self.assertIn("Motor D at -12%", robot.steps()[0])
        events, status, _ = simulate(robot)
        self.assertEqual(status[-1], Result.DONE)
        self.assertIn(("step", 0, 8, -12, 0, 25, 0, 1), events)
        self.assertIn(("stop", 0, 8, 0), events)
        for args in (dict(seconds=0), dict(degrees=0), dict(speed=0, seconds=1),
                     dict(degrees=1, rotations=2), dict(rotations=0.00001)):
            with self.assertRaises(ValueError):
                Robot().motor("A", **args)

    def test_stalled_attachment_releases_entire_group_before_reporting(self):
        for lost, expected in ((None, Result.NO_ROTATION), (16, Result.LOST_MOTOR)):
            events, status, log = simulate(c.ultrasonic(), inputs={4: (30, [34])},
                                           motor_types={0: 8}, lost_after_stop=lost,
                                           counts=lambda port, t: 0 if port == 0 else t)
            self.assertEqual(status[2:], [1, expected])
            self.assertFalse(log.complete)
            self.assertLess(events.index(("stop", 0, 7, 0)), events.index(("write", 1)))
            self.assertFalse(any(e[0] == "sync" for e in events))

    def test_timed_attachment_must_move_even_on_final_poll(self):
        robot = Robot()
        robot.motor("A", seconds=0.1, speed=-25)
        robot.drive(0.1)
        events, status, _ = simulate(robot, counts=lambda i, t: 0)
        self.assertEqual(status[2:], [1, Result.NO_ROTATION])
        self.assertEqual(events[0], ("time", 0, 1, -25, 0, 100, 0, 1))
        self.assertNotIn("sync", [e[0] for e in events])

    def test_single_and_pair_have_separate_type_checks_and_masks(self):
        events, status, _ = simulate(c.ultrasonic(), inputs={4: (30, [100, 35])}, motor_types={0: 8})
        self.assertEqual(status[-1], Result.DONE)
        self.assertEqual([e[2] for e in events if e[0] in ("step", "sync", "stop")],
                         [6, 1, 6, 1, 6, 7])
        self.assertIn(("speeds", 0, 0, 0), events)
        for kind, expected in ((126, Result.NO_MOTOR), (8, Result.MIXED)):
            _, status, _ = simulate(c.ultrasonic(), inputs={4: (30, [100])}, c=kind)
            self.assertEqual(status[-1], expected)

    def test_motion_permission_and_busy_check_cover_all_ports(self):
        for robot in (c.brake(), c.jog(), r.scorpion(), c.ultrasonic()):
            brick = fake_brick()
            with self.assertRaises(PermissionError):
                robot.run_live(brick)
            self.assertFalse(brick.mock_calls)
        for ports in [(8,), (2, 4, 1), (1, 2, 4, 8)]:
            brick = fake_brick(IDLE + bytes([1]) + bytes(len(ports)))
            with self.assertRaisesRegex(RuntimeError, "busy"):
                wait_idle(brick, ports)
            call = brick.send_direct_cmd.call_args
            self.assertIn(bytes([0xa9, 0, sum(ports)]), call.args[0])
            self.assertEqual(call.kwargs["global_mem"], 2 + len(ports))

    @patch("runner.time.sleep")
    def test_mixed_lesson_uses_same_image_with_mocked_live_runner(self, _):
        robot = c.ultrasonic()
        quiet = IDLE + bytes(4)
        _, status, _ = simulate(robot, inputs={4: (30, [35])}, motor_types={0: 8})
        done = RUNNING + bytes([1, 0, 0, *status])
        fs = fake_brick(IDLE, quiet, RUNNING, ACTIVE, done, STOPPED, quiet)
        robot.run_live(fs, allow_motion=True)
        self.assertEqual(fs.write_file.call_args.args[1], robot.compile())
        checks = [c for c in fs.send_direct_cmd.call_args_list if c.kwargs["global_mem"] == 5]
        self.assertEqual(len(checks), 2)
        for check in checks:
            self.assertIn(bytes([0xa9, 0, 7]), check.args[0])
