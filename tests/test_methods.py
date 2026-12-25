"""Method source is parsed. Only trusted command recorders run on the PC."""

from unittest import TestCase
from unittest.mock import patch

from ev3lessons import Discovery
from outcomes import Result
from robot import Robot, brick_lesson, brick_method
from tests.test_devices import simulate
from tests.test_models import moves


class Student(Discovery):
    @brick_method
    def level(self, target=40):
        value = self.reflection()
        self.log(value)
        return value < target

    @brick_method
    def near(self, mm=150):
        return self.distance_mm() <= mm

    @brick_method
    def twice(self, number):
        return number + number

    @brick_method
    def find(self, count):
        for _ in range(count):
            if self.near():
                self.tool(10)
                break
            self.wait(0.1)

    @brick_method
    def approach(self, *, limit=200):
        return self.drive_until_distance(limit, speed=10, timeout=0.2)

    @brick_method
    def unsafe(self):
        print("should never run")

    @brick_method
    def cycle(self):
        self.cycle()

    @brick_method
    def bad(self):
        return value


class Methods(TestCase):
    def test_arguments_predicates_and_private_locals(self):
        @brick_lesson(robot=Student)
        def lesson(r):
            value = 7
            dark = r.level()
            if dark and r.near(mm=200):
                r.find(2)
            if r.level(50):
                r.show("Outer", value)

        events, status, log = simulate(lesson(), inputs={3: (29, [30, 45]), 4: (30, [180, 250, 150])})
        self.assertEqual(status[-1], Result.DONE)
        self.assertEqual(log.columns, ("elapsed_ms", "value"))
        self.assertEqual(log.rows, ((0, 30), (120, 45)))  # one wait and one motor poll
        self.assertEqual(moves(events), [(1, 15, 10)])
        self.assertIn(("show", "Outer", 0, 7), events)
        events, _, _ = simulate(lesson(), inputs={3: (29, [60, 60])})
        self.assertFalse(moves(events))

    def test_expression_argument_sampled_once_and_branch_not_hoisted(self):
        @brick_lesson(robot=Student)
        def lesson(r):
            if r.pressed():
                number = r.twice(r.distance_mm())
                r.log(number)

        self.assertEqual(simulate(lesson(), inputs={1: (16, [100]), 4: (30, [75])})[2].rows, ((0, 150),))
        self.assertFalse(simulate(lesson(), inputs={1: (16, [0])})[2].rows)

    def test_goal_return_and_loop_limits(self):
        @brick_lesson(robot=Student)
        def lesson(r):
            for _ in range(2):
                if r.approach(limit=125):
                    r.tool(30)

        events, _, _ = simulate(lesson(), inputs={4: (30, [500, 125, 2550])})
        self.assertEqual(moves(events), [(6, 10, 200), (1, 15, 30)])
        self.assertIn("20.4 s", lesson().steps()[-1])

    def test_methods_fail_closed(self):
        def unsafe(r):
            r.unsafe()
        def recursive(r):
            r.cycle()
        def unbound(r):
            value = 7
            x = r.bad()
        def compound(r):
            if r.pressed() and r.level():
                r.beep()
        def missing(r):
            r.find()
        with patch("builtins.print") as unexpected:
            for fn in (unsafe, recursive, unbound, compound, missing):
                with self.subTest(fn=fn), self.assertRaises(ValueError):
                    brick_lesson(fn, robot=Student)()
            unexpected.assert_not_called()
        with self.assertRaises(TypeError):
            Student().near()
        with self.assertRaises(TypeError):
            Student().drive_until_distance(150)

    def test_property_not_invoked(self):
        class Custom(Robot):
            @property
            def surprise(self):
                raise AssertionError("descriptor executed")
        @brick_lesson(robot=Custom)
        def lesson(r):
            r.surprise()
        with self.assertRaises(ValueError):
            lesson()
