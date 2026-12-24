"""Inspect compiled driving instructions with simulated motor feedback only."""

from hashlib import sha256
import math
import struct
import unittest
from unittest.mock import patch

from robot import Robot, brick_lesson
from vehicle import Geometry, TwoWheelVehicle
from tests.test_robot import fake_brick, run_both
from vm_trace import trace


def commands(events):
    return [e for e in events if e[0] in ("sync", "step_sync")]


class Planning(unittest.TestCase):
    def test_signed_targets_before_firmware_rounding(self):
        geometry = Geometry(0.05, 0.1)
        self.assertEqual(geometry.straight(-0.05 * math.pi), (-360, -360))
        for radius, targets in [(0, (-180, 180)), (0.03, (-72, 288)),
                                (0.05, (0, 360)), (0.15, (360, 720))]:
            for angle, expected in [(90, targets), (-90, targets[::-1])]:
                for got, want in zip(geometry.arc(angle, radius), expected):
                    self.assertAlmostEqual(got, want)

    def test_degrees_rotations_and_distance_share_one_command(self):
        robot = TwoWheelVehicle(wheel_diameter=0.05)
        robot.drive_straight(-0.05 * math.pi)
        for units in (dict(degrees=360), dict(rotations=1)):
            equivalent = Robot()
            equivalent.drive(speed=-25, **units)
            self.assertEqual(robot.compile(), equivalent.compile())
        self.assertEqual(trace(robot.compile())[:2],
                         [("reset", 0, 6), ("step_sync", 0, 6, -25, 0, 360, 1)])

    def test_steering_uses_left_right_order_even_when_ports_are_reversed(self):
        for ports, sign in (("AD", -1), ("DA", 1)):
            for turn in (0, 50, 100, 125, 200, -50, -100, -125, -200):
                with self.subTest(ports=ports, turn=turn):
                    robot = Robot(ports)
                    robot.drive(2, speed=30, turn=turn)
                    robot.drive(rotations=1.5, speed=-30, turn=turn)
                    self.assertEqual(commands(trace(robot.compile(), mask=9)), [
                        ("sync", 0, 9, 30, sign * turn, 2000, 1),
                        ("step_sync", 0, 9, -30, sign * turn, 540, 1),
                    ])

    def test_heading_preserved_after_rounding_the_turn_ratio(self):
        robot = TwoWheelVehicle(wheel_diameter=0.056, track_width=0.12)
        robot.drive_turn(-90, radius=0.2, speed=30)
        # 46.1538 rounds to 46. Adjust the outer travel for that ratio.
        self.assertEqual(commands(trace(robot.compile())),
                         [("step_sync", 0, 6, 30, 46, 839, 1)])
        self.assertIn("839 motor deg (steering -46, limit 10 s)", robot.steps()[0])

    def test_reference_images(self):
        # EV3Basic LMSAssembler, using Drive2s.lms with the indicated
        # synchronized command, reset, moving-port checks and deadline.
        for action, digest in [
            (lambda r: r.drive_turn(90, 0.15, speed=30),
             "12ee7961208adf06c5b3a13b88891994257fbe4b07388b4d7a0f5869f16a3769"),
            (lambda r: r.drive_turn(-90, 0, speed=30),
             "b97d0f32bdbf4a662501f7306d2c280d9fa2b026373a22f8a4bddc79d05a16aa"),
            (lambda r: r.drive_straight(-0.05 * math.pi),
             "dd326dd08d3a4a03e72bab4707735237f9dfc9ff230222dc366190dd277bd002"),
            (lambda r: r.drive_turn(90, 0.05),
             "cda90c26365a7259e7eca2617313ed7f01fccc21420de9fcf4b1a7120b283353"),
            (lambda r: r.drive(2, speed=30, turn=100),
             "16c4508e70a9f4fb9249b33abd33ae76826a2ff47595bbfd09bfaee3a79a1fa4"),
        ]:
            robot = TwoWheelVehicle(wheel_diameter=0.05, track_width=0.1)
            action(robot)
            self.assertEqual(sha256(robot.compile()).hexdigest(), digest)

    def test_invalid_units_targets_and_steering_never_record_a_drive(self):
        robot = TwoWheelVehicle(wheel_diameter=0.05, track_width=0.1)
        for args in [{}, dict(seconds=1, degrees=1), dict(degrees=50, rotations=1),
                     dict(seconds=1, rotations=1), dict(seconds=1, turn=True),
                     dict(degrees=360, turn=-201), dict(seconds=1, turn=1.5),
                     dict(rotations=1, turn=201), dict(rotations=1, speed=False),
                     dict(degrees=10, speed=0), dict(seconds=1, speed=25, turn=99),
                     dict(degrees=1, speed=100, turn=75)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                robot.drive(**args)
        for value in (0, -1, 0.0001, True, math.nan, math.inf, 10**400, 2**31):
            with self.assertRaises(ValueError):
                robot.drive(rotations=value)
            with self.assertRaises(ValueError):
                robot.drive(degrees=value)
        for distance in (0, -0.000001, False, math.inf, math.nan):
            with self.assertRaises(ValueError):
                robot.drive_straight(distance)
        for angle, radius in [(0, 0), (90, -1), (90, 100), (0.0001, 0),
                              (math.inf, 0), (1, math.nan), (True, 0), (1, True)]:
            with self.assertRaises(ValueError):
                robot.drive_turn(angle, radius)
        for speed in (True, -25, 0, 101):
            with self.assertRaises(ValueError):
                robot.drive_turn(-90, speed=speed)
            with self.assertRaises(ValueError):
                robot.drive_straight(-0.5, speed=speed)
        self.assertEqual(robot.steps(), [])

    def test_required_geometry_and_source_errors(self):
        for value in (False, "56", 0, -1, math.inf, math.nan):
            with self.assertRaises(ValueError):
                TwoWheelVehicle(wheel_diameter=value)
            with self.assertRaises(ValueError):
                TwoWheelVehicle(track_width=value)
        with self.assertRaisesRegex(ValueError, "wheel_diameter"):
            TwoWheelVehicle().drive_straight(1)
        with self.assertRaisesRegex(ValueError, "track_width"):
            TwoWheelVehicle(wheel_diameter=0.056).drive_turn(90)

        @brick_lesson
        def wrong(r):
            if r.pressed():
                r.drive(2, degrees=180)

        with self.assertRaisesRegex(ValueError, "lesson line [0-9]+: choose exactly one"):
            wrong()


@patch("runner.time.sleep")
class MotorFeedback(unittest.TestCase):
    def test_square_uses_one_image_and_budgets_every_deadline(self, _sleep):
        @brick_lesson(robot=TwoWheelVehicle, wheel_diameter=0.05, track_width=0.1)
        def square(r):
            for _ in range(4):
                r.drive_straight(0.5)
                r.drive_turn(90, 0)

        robot = square()
        fs = fake_brick()
        with self.assertRaises(PermissionError):
            robot.run_live(fs)
        self.assertFalse(fs.mock_calls)
        events, _ = run_both(robot, mask=6)
        self.assertEqual(commands(events), [
            ("step_sync", 0, 6, 25, 0, 1146, 1),
            ("step_sync", 0, 6, 25, -200, 180, 1),
        ] * 4)
        self.assertEqual(events.count(("reset", 0, 6)), 8)
        self.assertEqual(robot.steps()[-1], "Maximum driving time: 80 s (up to 8 drives)")
        with patch("robot.run_lesson") as run:
            robot.run_live(fs, allow_motion=True)
        self.assertGreaterEqual(run.call_args.args[-1], 80_000)

    def test_pivots_allow_one_stationary_wheel_long_and_short(self, _sleep):
        @brick_lesson(robot=TwoWheelVehicle, motors="DA", wheel_diameter=0.05, track_width=0.1)
        def pivot(r):
            r.drive_turn(90, 0.05)
            for _ in range(2):
                r.drive(0.2, turn=100)
                r.drive(degrees=30, turn=100)
                r.drive(rotations=0.5, turn=100)

        robot = pivot()
        self.assertIn("D stationary", robot.steps()[0])
        events, _ = run_both(robot, mask=9, counts=lambda i, ms: 7 if i == 3 else ms,
                             busy_ticks=19)
        self.assertEqual(len(commands(events)), 7)
        self.assertEqual(events[-2], ("stop", 0, 9, 0))
        self.assertEqual(robot.steps()[-1], "Maximum driving time: 50.4 s (up to 7 drives)")
        with self.assertRaisesRegex(RuntimeError, "step 1: Lost motor on D"):
            run_both(robot, mask=9, lost=19)

    def test_right_pivot_checks_moving_wheel_and_type_of_idle_wheel(self, _sleep):
        robot = Robot()
        robot.drive(2, turn=-100)
        run_both(robot, mask=6, counts=lambda i, ms: ms if i == 1 else 0, busy_ticks=19)
        for hardware, message in [
            (dict(c=126), "No motor on C"),
            (dict(lost=18), "Lost motor on C"),
            (dict(counts=lambda i, ms: 0, busy_ticks=19), "No rotation on B"),
        ]:
            with self.assertRaisesRegex(RuntimeError, message):
                run_both(robot, mask=6, **hardware)

    def test_stale_type_on_short_pivot_releases_both_before_reporting(self, _sleep):
        @brick_lesson
        def check(r):
            while not r.pressed(1):
                r.drive(0.2, turn=100)
            r.beep(880)

        options = dict(samples=[0, 0, 100], counts=lambda i, ms: 97,
                       busy_ticks=9, lost_after_stop=18)
        result = bytearray(4)
        events = trace(check().compile(), reply=result, **options)
        self.assertEqual(list(result), [73, 2, 3, 4])
        self.assertEqual(commands(events), [("sync", 0, 6, 25, -100, 200, 1)])
        self.assertEqual(events[-6:], [("stop", 0, 6, 0), ("wait", 50), ("wait", 50),
                                       ("text", "Lost motor on C"), ("tone", 20, 262, 400),
                                       ("wait", 2000)])

    def test_measured_drive_checks_even_one_poll_and_stops_on_deadline(self, _sleep):
        robot = Robot()
        robot.drive(rotations=2, turn=200)
        robot.beep(880)
        for index, port in ((1, "B"), (2, "C")):
            with self.assertRaisesRegex(RuntimeError, f"step 1: No rotation on {port}"):
                run_both(robot, mask=6, counts=lambda i, ms: 42 if i == index else ms)
        events = trace(robot.compile(), busy_ticks=1000)
        self.assertEqual(events.count(("wait", 20)), 500)
        self.assertEqual(events[-4:], [("stop", 0, 6, 0), ("text", "Drive deadline"),
                                       ("tone", 20, 262, 400), ("wait", 2000)])

    def test_limits_apply_to_wheel_and_geometry_commands(self, _sleep):
        @brick_lesson(robot=TwoWheelVehicle, wheel_diameter=0.05, track_width=0.1)
        def nested(r):
            for _ in range(2):
                for _ in range(2):
                    for _ in range(2):
                        for _ in range(2):
                            if r.pressed():
                                r.drive_turn(90, 0.03)
                            else:
                                r.drive_straight(-0.1)

        robot = nested()
        self.assertEqual(struct.unpack_from("<I", robot.compile(), 24)[0], 32)
        self.assertEqual(robot.steps()[-1], "Maximum driving time: 160 s (up to 16 drives)")
        events, _ = run_both(robot, mask=6, samples=[100, 0] * 8)
        self.assertEqual(commands(events), [
            ("step_sync", 0, 6, 25, -125, 288, 1),
            ("step_sync", 0, 6, -25, 0, 229, 1),
        ] * 8)

        @brick_lesson(robot=TwoWheelVehicle, wheel_diameter=0.05)
        def too_many(r):
            while r.pressed():
                r.drive_straight(0.1)
                r.drive(rotations=1)

        with self.assertRaisesRegex(ValueError, "100 drive calls"):
            too_many()
