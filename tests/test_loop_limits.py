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
from studio.api import respond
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
        # Digest generated from main 13b481e before changing the compiler.
        digest = sha256()
        count = 0
        for name, demo in sorted(DEMOS.items()):
            lesson = demo.lesson()
            if any(isinstance(a, Block) and a.limit for a in lesson._actions):
                continue
            digest.update(name.encode() + b"\0" + sha256(lesson.compile()).digest())
            count += 1
        self.assertEqual(count, 73)
        self.assertEqual(digest.hexdigest(), "1556329113c7af4911d841bf6416647e26c9ea12ba96d4eea41ec7224aea5a20")


WAIT = """while not robot.pressed(1):
    robot.wait(.01)
robot.beep(523, .15)
"""


class StudioLimits(TestCase):
    def test_active_or_possibly_active_motors_on_entry(self):
        for prefix in (
            "robot.start_drive(0, 20)",
            "robot.start_steer(10)",
            "robot.start_tank(15, 10)",
            "robot.motor_power('A', 20)",
            "robot.motor_start('A', 'clockwise')",
            "robot.motor_start_at('D', 10)\nrobot.motor_stop('A')",
            "if robot.pressed(2):\n    robot.start_tank(10, 10)",
            "robot.motor_start_at('B', 10)\nif robot.pressed(2):\n    robot.motor_stop('B')",
        ):
            with self.subTest(prefix=prefix):
                self.assertEqual(respond(dict(method="simulate", source=prefix+"\n"+WAIT, seconds=6)),
                                 {"error": "untilFault", "limit": 100})
        for prefix in ("robot.start_drive(0, 20)\nrobot.stop_moving()",
                       "robot.motor_start_at('A', 10)\nrobot.motor_stop('A')",
                       "robot.move('forward', .02, 'seconds')"):
            with self.subTest(prefix=prefix):
                self.assertEqual(respond(dict(method="simulate", source=prefix+"\n"+WAIT, seconds=6)),
                                 {"error": "untilFault", "limit": 500})

    def test_hidden_movement_and_unknown_calls(self):
        for body in (
            "    if robot.pressed(2):\n        robot.motor_start_at('A',10)\n    robot.wait(.01)",
            "    if robot.pressed(2):\n        robot.wait(.01)\n    else:\n        robot.move('forward',.02,'seconds')",
            "    for _ in range(1):\n        robot.move('forward',.02,'seconds')",
            "    if robot.pressed(2):\n        robot.call('unknown',1)\n    robot.wait(.01)",
        ):
            with self.subTest(body=body):
                source = "while not robot.pressed(1):\n"+body
                result = respond(dict(method="simulate", source=source, seconds=6))
                self.assertEqual((result["error"], result["limit"]), ("untilFault", 100))
        for source in ("""
with robot.start():
    while not robot.pressed(1):
        robot.call('go', 10)
def go(speed):
    robot.call('more', speed)
def more(speed):
    robot.motor_start_at('D', speed)
    robot.wait(.01)
""", """
with robot.start():
    while not robot.pressed(1):
        robot.wait(.01)
with robot.when_touch(2,'pressed'):
    robot.start_tank(10,10)
""", """
for _ in range(2):
    while not robot.pressed(1):
        robot.wait(.01)
    robot.start_steer(10)
"""):
            with self.subTest(source=source):
                self.assertEqual(respond(dict(method="simulate", source=source, seconds=6)),
                                 {"error": "untilFault", "limit": 100})

    @patch("runner.time.sleep")
    def test_mixed_preview_and_actual_fault_messages(self, _):
        source = """while not robot.pressed(1):
    robot.move('forward', .1, 'seconds')
    while not robot.pressed(2):
        robot.wait(.01)
robot.beep(523, .15)
"""
        lesson = Lesson(from_python(source))
        preview = respond(dict(method="compile", source=source))
        self.assertEqual(preview["untilLimits"], [{"step": 1, "limit": 100}, {"step": 3, "limit": 500}])
        for inner, step, limit in ((0, 3, 500), (1, 1, 100)):
            with self.subTest(limit=limit):
                message = f"Loop limit hit ({limit})"
                self.assertIn(message, preview["steps"][step-1])
                with self.assertRaises(ValueError) as error:
                    lesson.simulate({"touch2": inner}, seconds=12)
                self.assertEqual(str(error.exception), message)
                data = {1: (16, [0]*101), 2: (16, [100*inner]*501)}
                events, status, _log = simulate(lesson.robot(), inputs=data)
                self.assertEqual(status[1:], [step, 0, Result.LOOP_LIMIT])
                self.assertIn(("text", message), events)
                self.assertNotIn(("tone", 20, 523, 150), events)
                with self.assertRaises(RuntimeError) as live:
                    run_both(lesson.robot(), mask=6, inputs=data, busy_ticks=None)
                self.assertEqual(str(live.exception), f"step {step}: {message}")

    def test_sensor_read_and_non_wait_body(self):
        for body, limit in (("level = robot.reflection(3)", 500),
                            ("robot.wait(.02)", 500), ("robot.beep(523, .02)", 500)):
            source = "while not robot.pressed(1):\n    "+body
            with self.subTest(body=body):
                self.assertEqual(respond(dict(method="compile", source=source))["untilLimit"], limit)
                result = respond(dict(method="simulate", source=source, seconds=12))
                self.assertEqual((result["error"], result["limit"]), ("untilFault", limit))
                self.assertEqual(bool(result.get("warnings")), body == "level = robot.reflection(3)")
