"""Student commands expand into ordinary actions while building a lesson."""

import unittest
from unittest.mock import patch

from example_vehicle import Rover, square
from robot import Robot, brick_lesson, command
from tests.test_robot import fake_brick, run_both
from vm_trace import trace


class Spinner(Robot):
    @command
    def spin(self, angle):
        # This robot's axle track is twice its wheel diameter.
        steering = 200 if angle > 0 else -200
        self.drive(degrees=2 * abs(angle), turn=steering)
        self.beep(660)


class Commands(unittest.TestCase):
    def test_nested_student_commands_match_handwritten_primitives(self):
        @brick_lesson
        def primitives(r):
            for _ in range(4):
                r.drive(degrees=512)
                r.drive(degrees=180, turn=200)

        first, second = square(), square()
        self.assertIsInstance(first, Rover)
        self.assertIsNot(first, second)
        self.assertEqual(first.compile(), primitives().compile())
        self.assertEqual(first.steps(), primitives().steps())
        first.corner(0.1)
        self.assertEqual(second.compile(), primitives().compile())

    @patch("runner.time.sleep")
    def test_sensor_branch_selects_expanded_commands_on_the_brick(self, _sleep):
        @brick_lesson(robot=Spinner, motors="CB")
        def decide(r):
            if r.pressed():
                r.spin(-90)
            else:
                r.spin(45)

        robot = decide()
        for sample, turn, degrees in [(100, -200, 180), (0, 200, 90)]:
            events, _ = run_both(robot, mask=6, samples=[sample])
            self.assertEqual([e for e in events if e[0] == "step_sync"],
                             [("step_sync", 0, 6, 25, turn, degrees, 1)])
            self.assertEqual(events.count(("tone", 20, 660, 150)), 1)
        result = bytearray(4)
        trace(robot.compile(), samples=[0], reply=result, lost=17)
        self.assertEqual(list(result), [73, 5, 2, 4])
        self.assertIn("5.   Drive CB", robot.steps()[4])
        self.assertEqual(robot.steps()[-1], "Maximum driving time: 10 s (up to 1 drive)")
        brick = fake_brick()
        with self.assertRaises(PermissionError):
            robot.run_live(brick)
        self.assertFalse(brick.mock_calls)

    def test_lesson_cannot_invoke_unmarked_methods_or_properties(self):
        class Student(Robot):
            @property
            def read(self):
                raise AssertionError("property ran")

            def helper(self):
                raise AssertionError("unmarked method ran")

            @command
            def bad(self):
                if self.pressed():
                    self.beep()

        @brick_lesson(robot=Student)
        def property_call(r):
            r.read()

        @brick_lesson(robot=Student)
        def unmarked(r):
            r.helper()

        @brick_lesson(robot=Student)
        def during_build(r):
            r.bad()

        for lesson in (property_call, unmarked):
            with self.assertRaisesRegex(ValueError, "supported robot action"):
                lesson()
        with self.assertRaisesRegex(ValueError, "pressed.*inside @brick_lesson"):
            during_build()
        with self.assertRaisesRegex(TypeError, "Robot class"):
            brick_lesson(robot=Student())

    def test_expansion_cannot_bypass_limits_or_motion_checks(self):
        class Student(Robot):
            @command
            def inch(self):
                self.drive(0.2, turn=50)
                self.beep(880)

        @brick_lesson(robot=Student)
        def repeat(r):
            for _ in range(2):
                r.inch()

        @brick_lesson(robot=Student)
        def excessive(r):
            for _ in range(51):
                r.inch()

        events = trace(repeat().compile(), counts=lambda i, ms: 0 if i == 1 else ms)
        self.assertEqual([e[0] for e in events].count("sync"), 1)
        self.assertIn(("text", "No rotation on B"), events)
        self.assertNotIn(("tone", 20, 880, 150), events)
        with self.assertRaisesRegex(ValueError, "100 recorded actions"):
            excessive()
