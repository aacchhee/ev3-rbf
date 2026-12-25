"""Encoder, independent outputs and switch-referenced axis regression tests."""

from unittest import TestCase

from models import robot_for
from outcomes import Result
from robot import Robot, brick_lesson
from tests.test_devices import simulate
from tests.test_models import moves
from tests.test_profiles import snippet


@brick_lesson
def pair(r):
    r.motors("A", "C", seconds=0.3, first_speed=-15, second_speed=25)


@brick_lesson(robot=robot_for("robot-arm", ports={"C": "D", 1: 4}))
def home(r):
    r.home_motor("C", touch=1, speed=10, timeout=0.4)
    degrees = r.motor_angle("C")
    r.log(degrees)
    r.show("Homed")


class Axes(TestCase):
    def test_read_without_output_or_raw_reset(self):
        @brick_lesson
        def read(r):
            before = r.motor_angle("C")
            r.reset_motor_angle("C")
            r.wait(0.2)
            after = r.motor_angle("C")
            r.log(before, after)
        self.assertEqual(read().motor_mask, 0)
        events, status, data = simulate(read(), counts=lambda i, t: 900 - 2*t)
        self.assertEqual(data.rows, ((200, 900, -400),))
        self.assertEqual(status[-1], Result.DONE)
        self.assertFalse([e for e in events if e[0] in ("reset", "stop", "sync", "step", "time")])
        self.assertEqual(simulate(read(), c=126)[1][2:], [3, Result.NO_MOTOR])
        self.assertEqual(simulate(read(), counts=lambda i, t: 32768)[1][-1], Result.MATH)

    def test_software_offset_uses_full_count_and_physical_port(self):
        cls = robot_for("fll-3", ports={"B": "A"})
        lesson = snippet(cls, ['r.reset_motor_angle("B")', 'r.wait(0.3)',
                               'angle = r.motor_angle("B")', "r.log(angle)"])
        def count(index, ms):
            self.assertEqual(index, 0)
            return -100000 - ms
        self.assertEqual(simulate(lesson, counts=count)[2].rows, ((300, -300),))

    def test_no_output_on_preflight_failure_and_both_released_on_any_failure(self):
        for args, error, port, n in (
            (dict(c=126), Result.NO_MOTOR, 3, 0),
            (dict(lost=16), Result.LOST_MOTOR, 1, 2),
            (dict(lost=18), Result.LOST_MOTOR, 3, 2),
            (dict(counts=lambda i, t: t if i else 0), Result.NO_ROTATION, 1, 2),
            (dict(counts=lambda i, t: t if not i else 0), Result.NO_ROTATION, 3, 2),
        ):
            events, status, _ = simulate(pair(), **args)
            self.assertEqual(status[2:], [port, error])
            self.assertEqual(len(moves(events)), n)
            self.assertIn(("stop", 0, 5, 0), events)

    def test_independent_starts_and_shared_budget(self):
        events, status, _ = simulate(pair(), motor_types={0: 8, 2: 7})
        self.assertEqual(status[-1], Result.DONE)
        start = events.index(("time", 0, 1, -15, 0, 300, 0, 1))
        self.assertEqual(events[start+1], ("time", 0, 4, 25, 0, 300, 0, 1))
        self.assertIn("0.3 s", pair().steps()[-1])
        self.assertEqual(events.count(("wait", 20)), 15)
        for port in (0, 2):
            events, status, _ = simulate(pair(), motor_types={0: 8, 2: 7},
                                         counts=lambda i, t: 0 if i == port else t)
            self.assertEqual(status[2:], [port+1, Result.NO_ROTATION])

    def test_mixed_rule_still_applies_to_synchronized_drives(self):
        @brick_lesson
        def route(r):
            r.motors("B", "C", first_speed=10, second_speed=-20, seconds=0.2)
            r.drive(1)
        events, status, _ = simulate(route(), b=8, c=7)
        self.assertEqual(status[-1], Result.MIXED)
        self.assertEqual(len(moves(events)), 2)

    def test_homing_contact_recheck_timeout_and_missing_switch(self):
        for samples, expected, n in (([100, 100], Result.DONE, 0), ([0, 100, 100], Result.DONE, 1),
                                     ([0, 100, 0], Result.TARGET, 1), ([0]*21, Result.TARGET, 1)):
            events, status, data = simulate(home(), inputs={4: (16, samples)})
            self.assertEqual(status[-1], expected)
            self.assertEqual(moves(events), [(8, 10, 400)]*n)
            self.assertEqual(data.complete, expected == Result.DONE)
            self.assertEqual([row[1] for row in data.rows], [0] if expected == Result.DONE else [])
        events, status, data = simulate(home(), inputs={4: (29, [])})
        self.assertEqual(status[2:], [4, Result.NO_TOUCH])
        self.assertFalse(moves(events))

    def test_position_target_reverse_and_no_zero_command(self):
        for angle, end, result in ((0, 0, Result.DONE), (-80, -80, Result.DONE),
                                   (80, 82, Result.DONE), (80, 63, Result.TARGET)):
            lesson = snippet(Robot, ['r.reset_motor_angle("C")', f'r.motor_to("C", {angle})',
                                     'r.show("OK")'])
            events, status, _ = simulate(lesson, counts=lambda i, ms: 1500 + (end if ms else 0))
            self.assertEqual(status[-1], result)
            self.assertEqual(moves(events), [(4, 15 if angle > 0 else -15, 80)] if angle else [])
            self.assertEqual(("show", "OK", 0) in events, result == Result.DONE)

    def test_invalid_parameters(self):
        for call in ('motors("A", "A", seconds=0.2, first_speed=15, second_speed=20)',
                     'motors("B", "A", seconds=0.2, first_speed=15, second_speed=0)',
                     'motors("A", "D", seconds=0, first_speed=15, second_speed=20)',
                     'home_motor("A", speed=26)', 'home_motor("A", speed=5, timeout=6)',
                     'home_motor("B", touch=0, speed=10)', 'reset_motor_angle("E")',
                     'motor_to("B", 40000)', 'motor_to("B", 15, speed=-1)'):
            with self.subTest(call=call), self.assertRaises(ValueError):
                snippet(Robot, ["r." + call])
