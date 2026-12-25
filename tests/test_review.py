"""Regression probes from the independent review of the classroom API stack."""

from itertools import repeat
from unittest import TestCase

from ev3lessons import Discovery
from outcomes import Result
from robot import Robot, brick_method
from tests.test_devices import simulate
from tests.test_models import moves
from tests.test_profiles import snippet


class Review(TestCase):
    def test_long_but_finite_guarded_trace(self):
        lesson = snippet(Discovery, ["for _ in range(7):", "    hit = r.drive_until_touch(timeout=10)"])
        events, status, _ = simulate(lesson, inputs={1: (16, repeat(0))})
        self.assertEqual(status[-1], Result.DONE)
        self.assertEqual(len(moves(events)), 7)

    def test_sensor_argument_and_caller_variable_have_stable_log_name(self):
        class Meter(Discovery):
            @brick_method
            def save_light(self, light):
                self.log(light)
        lesson = snippet(Meter, ["r.save_light(r.reflection())", "other = 22",
                                 "r.save_light(other)"])
        _, _, data = simulate(lesson, inputs={3: (29, [45])})
        self.assertEqual(data.columns, ("elapsed_ms", "light"))
        self.assertEqual(data.rows, ((0, 45), (0, 22)))

    def test_logical_operators_preserve_direction_and_short_circuit(self):
        for expression, speed in (("back or fwd", -15), ("back and fwd", 20),
                                  ("0 or back or r.distance_mm()", -15),
                                  ("(0 and r.distance_mm()) or back", -15),
                                  ("back and (0 or fwd)", 20)):
            lesson = snippet(Discovery, ["back = -15", "fwd = 20", "speed = " + expression,
                                         "r.drive(0.2, speed=speed)"])
            self.assertEqual(moves(simulate(lesson, inputs={})[0]), [(6, speed, 200)])

    def test_method_ordinal_cannot_alias_digits_in_name(self):
        class Arm(Robot):
            @brick_method
            def arm1(self):
                ready = 1

            @brick_method
            def empty(self):
                pass

            @brick_method
            def arm(self):
                if ready:
                    self.drive(0.1)

        with self.assertRaisesRegex(ValueError, "assign .*ready"):
            snippet(Arm, ["r.arm1()"] + ["r.empty()"]*9 + ["r.arm()"])

    def test_direct_recorder_cannot_assume_input_or_fall_back_to_sync(self):
        r = Robot()
        with self.assertRaises(TypeError):
            r.motor_angle("B")
        with self.assertRaises(ValueError):
            r.motors("B", "C", first_speed=30, second_speed=None, seconds=0.2)
        self.assertFalse(r.motor_mask)

    def test_late_hit_cannot_trigger_tool(self):
        for timeout, samples, lag, result in (
            (0.1, [0, 100], 750, Result.DEADLINE),
            (0.101, [0]*6+[100], 0, Result.TARGET),
            (0.1, [0]*5+[100], 0, Result.TARGET),
        ):
            lesson = snippet(Discovery, [f"r.drive_until_touch(timeout={timeout})", "r.tool(15)"])
            events, status, _ = simulate(lesson, inputs={1: (16, samples)}, clock_step=lag)
            self.assertEqual(status[-1], result)
            self.assertEqual(len(moves(events)), 1)
            self.assertIn(("stop", 0, 7, 0), events)

    def test_guard_misses_still_require_feedback_before_else(self):
        for first, values, port, kind in (
            (["if r.drive_until_distance(200):"], [500, 2550], 4, 30),
            (["r.reset_heading()", "if r.turn_to(90):"], [0, 0, -110], 2, 32),
        ):
            lesson = snippet(Discovery, first+["    r.tool(20)", "else:", "    r.tool(-20)"])
            for dead in (1, 2):
                events, status, _ = simulate(lesson, inputs={port: (kind, values)},
                                             counts=lambda i, t: 0 if i == dead else t)
                self.assertEqual(status[2:], [dead+1, Result.NO_ROTATION])
                self.assertEqual(len(moves(events)), 1)
                self.assertIn(("stop", 0, 7, 0), events)

    def test_unused_reads_are_rejected(self):
        for read in ('r.motor_angle("B")', "r.obstacle_ahead()", "r.heading()", "r.on_line()"):
            with self.subTest(read=read), self.assertRaisesRegex(ValueError, "use the sensor result"):
                snippet(Discovery, [read, "r.tool(15)"])
