"""Exercise real VM images, mock live replies and Studio without connecting to a brick."""

from hashlib import sha256
import struct
from unittest import TestCase
from unittest.mock import patch

from examples.catalog import DEMOS
from logic import Block
from outcomes import Result
from robot import Robot, brick_lesson, brick_method
from studio import Lesson, from_python
from tests.test_devices import simulate
from tests.test_robot import fake_brick, run_both


def wait_for_press(r):
    while not r.pressed():
        r.wait(.01)
    r.beep(523)


class Helpers(Robot):
    @brick_method
    def nudge(self):
        self.motor("A", seconds=.1, speed=15)

    @brick_method
    def choose(self):
        if self.pressed(2):
            self.wait(.1)
        else:
            self.nudge()

    @brick_method(max_iterations=499)
    def watch(self):
        while not self.pressed():
            self.wait(.01)

    @brick_method(max_iterations=128)
    def short_watch(self):
        self.watch()


@patch("runner.time.sleep")
class LibraryLimits(TestCase):
    def test_counter_boundaries_and_terminal_test(self, _):
        self.assertEqual(brick_lesson(wait_for_press)()._loop_limits(), {1: 100})
        for bound in (1, 100, 101, 127, 128, 255, 256, 499, 500):
            with self.subTest(bound=bound):
                lesson = brick_lesson(wait_for_press, max_iterations=bound)()
                message = f"Loop limit hit ({bound})"
                self.assertIn(message, lesson.steps()[0])
                events, _fs = run_both(lesson, samples=[0]*bound + [100])
                self.assertEqual(events.count(("wait", 10)), bound)
                self.assertIn(("tone", 20, 523, 150), events)
                events, status, _log = simulate(lesson, samples=[0]*(bound+1) + [100])
                self.assertEqual(status[1:], [1, 0, Result.LOOP_LIMIT])
                self.assertEqual(events.count(("wait", 10)), bound)
                self.assertIn(("text", message), events)
                self.assertNotIn(("tone", 20, 523, 150), events)
                with self.assertRaises(RuntimeError) as error:
                    run_both(lesson, samples=[0]*(bound+1))
                self.assertEqual(str(error.exception), "step 1: " + message)
        for bound in (True, 0, 501, 500.0):
            for decorator in (brick_lesson, brick_method):
                with self.assertRaises(ValueError):
                    decorator(max_iterations=bound)

    def test_methods_get_the_smallest_bound_and_siblings_reuse_memory(self, _):
        @brick_lesson(robot=Helpers, max_iterations=500)
        def course(r):
            for i in range(2):
                r.wait(.01)
            r.short_watch()
            r.watch()
            for i in range(3):
                r.wait(.01)

        lesson = course()
        self.assertEqual(list(lesson._loop_limits().values()), [128, 499])
        single = brick_lesson(wait_for_press, max_iterations=500)()
        def size(r):
            return struct.unpack_from("<I", r.compile(), 24)[0]

        self.assertLess(size(brick_lesson(wait_for_press, max_iterations=127)()),
                        size(brick_lesson(wait_for_press, max_iterations=128)()))
        self.assertEqual(size(lesson), size(single))
        events, _fs = run_both(lesson, samples=[0]*128 + [100] + [0]*499 + [100])
        self.assertEqual(events.count(("wait", 10)), 2+128+499+3)
        for samples, expected in (([0]*129, 128), ([100]+[0]*500, 499)):
            with self.assertRaises(RuntimeError) as error:
                run_both(lesson, samples=samples)
            self.assertIn(f"Loop limit hit ({expected})", str(error.exception))

    def test_wide_counter_and_integer_increment_use_different_storage(self, _):
        @brick_lesson(max_iterations=500)
        def count(r):
            i = 0
            while i < 501:
                i += 1
                if i == 500:
                    break
            if i == 500:
                r.beep(700)

        events, _fs = run_both(count())
        self.assertIn(("tone", 20, 700, 150), events)

        @brick_lesson(max_iterations=500)
        def too_deep(r):
            while r.pressed():
                while r.pressed(2):
                    r.wait(.1)

        with self.assertRaisesRegex(ValueError, "500 iterations"):
            too_deep()

    def test_each_branch_and_nested_method_motion_is_capped(self, _):
        @brick_lesson(robot=Helpers, max_iterations=500)
        def hidden(r):
            while not r.pressed():
                for i in range(1):
                    r.choose()

        @brick_lesson(max_iterations=101)
        def direct(r):
            while not r.pressed():
                if r.pressed(2):
                    r.drive(.1)
                else:
                    r.wait(.1)

        for r in (hidden(), direct()):
            self.assertEqual(r._loop_limits(), {1: 100})
            self.assertIn("up to 100 drives", r.steps()[-1])
            events, status, _log = simulate(r, inputs={1: (16, [0]*101), 2: (16, [0]*100)})
            self.assertEqual(status[-1], Result.LOOP_LIMIT)
            self.assertEqual(events[-4:-2], [("stop", 0, r.motor_mask, 0), ("text", "Loop limit hit (100)")])
            self.assertEqual(sum(e[0] in ("sync", "time") for e in events), 100 if r.motor_mask == 1 else 0)

    def test_wait_inside_drive_restarts_and_counts_continue(self, _):
        @brick_lesson(max_iterations=500)
        def course(r):
            while not r.pressed(1):
                r.drive(.1)
                while not r.pressed(2):
                    r.wait(.01)
                    continue

        robot = course()
        self.assertEqual(list(robot._loop_limits().values()), [100, 500])
        samples = {1: (16, [0, 0, 100]), 2: (16, ([0]*500+[100])*2)}
        events, _fs = run_both(robot, mask=6, inputs=samples)
        self.assertEqual(events.count(("wait", 10)), 1000)
        self.assertEqual(sum(e[0] == "sync" for e in events), 2)
        events, status, _log = simulate(robot, inputs={1: (16, [0]), 2: (16, [0]*501)})
        self.assertEqual(status[1:], [3, 0, Result.LOOP_LIMIT])
        self.assertEqual(events[-4:-2], [("stop", 0, 6, 0), ("text", "Loop limit hit (500)")])
        with patch("robot.run_lesson") as run:
            robot.run_live(fake_brick(), allow_motion=True)
        self.assertGreaterEqual(run.call_args.args[-1], 100*501*1000)
        robot.drive(.1)
        with self.assertRaisesRegex(ValueError, "100 drive calls"):
            robot.compile()

    def test_nested_motion_and_both_arms_still_charge_all_drives(self, _):
        @brick_lesson(max_iterations=500)
        def two(r):
            while not r.pressed():
                if r.pressed(2):
                    r.motor("A", seconds=.2, speed=10)
                else:
                    r.drive(.2)

        @brick_lesson(max_iterations=500)
        def nested(r):
            while r.pressed():
                while r.pressed(2):
                    r.drive(.1)

        with self.assertRaisesRegex(ValueError, "100 drive calls"):
            two()
        with self.assertRaisesRegex(ValueError, "100 iterations"):
            nested()

    def test_loop_free_images_match_main(self, _):
        # Digest generated from main 13b481e before changing the compiler. Renewed when the lessons of
        # DroidBot Jr, I'm Possible Too and NXTBot changed, and again for
        # ROBODOZ3R, WACK3M and MR. B3AM. The other images were compared one by one: no change.
        digest = sha256()
        count = 0
        for name, demo in sorted(DEMOS.items()):
            lesson = demo.lesson()
            if any(isinstance(a, Block) and a.limit for a in lesson._actions):
                continue
            digest.update(name.encode() + b"\0" + sha256(lesson.compile()).digest())
            count += 1
        self.assertEqual(count, 73)
        self.assertEqual(digest.hexdigest(), "5d91f4709c4b81dfbd0c2739cf99737749146215ddac91e47e794fbe7c334942")


WAIT = """while not robot.pressed(1):
    robot.wait(.01)
robot.beep(523, .15)
"""


UNTIL_TOUCH = "{start}\nwhile not robot.pressed(1):\n    robot.wait(.01)\nrobot.beep(523, .1)\n"


class StudioLoops(TestCase):
    """A loop in Studio ends when its condition says so, like in Python."""

    def test_a_late_touch_still_ends_the_loop(self):
        for start in ("robot.wait(0)", "robot.start_drive(0, 20)", "robot.motor_start_at('A', 10)"):
            with self.subTest(start):
                lesson = Lesson(from_python(UNTIL_TOUCH.format(start=start)))
                run = lesson.simulate({"touch1": [[40, 1]]}, seconds=60)
                self.assertTrue(run["complete"])
                self.assertAlmostEqual(run["seconds"], 40.1, delta=.1)
                self.assertNotIn(b"Loop limit", lesson.compile())

    def test_a_loop_without_an_end_keeps_running(self):
        lesson = Lesson(from_python(UNTIL_TOUCH.format(start="robot.start_drive(0, 20)")))
        self.assertFalse(lesson.simulate(seconds=30)["complete"])
        # The motors are known, so Run on robot can stop them when the program ends.
        self.assertEqual(lesson.robot().motor_mask, 6)

    def test_calculating_takes_no_time_and_watching_does(self):
        count = "n = 0\nwhile n < 1500:\n    n += 1\n"
        self.assertEqual(Lesson(from_python(count)).simulate()["seconds"], 0)
        watch = "n = 0\nwhile robot.timer() < 1:\n    n += 1\n"
        self.assertEqual(Lesson(from_python(watch)).simulate()["variables"]["n"], 50)
