"""Regression cases from the stack review. Only VM images and fake live replies."""

from itertools import repeat
from unittest import TestCase
from unittest.mock import patch

from ev3lessons import Discovery
from models import PROFILES, robot_for
from motion import Drive
from outcomes import MAGIC, Result
from robot import Robot, brick_lesson, brick_method
from runner import _InvalidResult, _monitor
from tests.test_devices import simulate
from tests.test_models import moves
from tests.test_profiles import method_source, snippet
from tests.test_robot import ACTIVE, RUNNING, STOPPED, fake_brick, run_both


class Direction(TestCase):
    def test_triple_torque_default(self):
        lesson = snippet(robot_for("triple-torque"),
                         ["r.move(1, speed=20)", "r.drive_until_dark(timeout=1)"])
        events, status, _ = simulate(lesson, inputs={1: (29, [60, 40, 20])})
        self.assertEqual(status[-1], Result.DONE)
        self.assertEqual([v for _, v, _ in moves(events)], [-20, -20])

    def test_negative_ratio_on_every_guided_profile(self):
        for name, model in PROFILES.items():
            if model.configure().chassis not in ("differential", "steered pair"):
                continue
            cls = model.configure(gear_ratio=-1, wheel_diameter=0.056)
            methods = cls.api()
            forward = "r.move(1)" if "move" in methods else "r.drive_straight(0.05)"
            calls = [method_source(cls, m) for m in methods if m.startswith("drive_until_")
                     or m in ("turn_to", "follow_line", "follow_line_dual", "align_to_line")]
            if "turn_to" in methods:
                calls.append(["r.drive_straight(0.05, gyro=True)"])
            for call in calls:
                with self.subTest(profile=name, call=call[-1]):
                    lesson = snippet(cls, [forward, *call])
                    speeds = [a.speed for a in lesson._actions if isinstance(a, Drive)]
                    self.assertGreaterEqual(len(speeds), 2)
                    self.assertTrue(all(v < 0 for v in speeds), speeds)


class Origin(TestCase):
    def test_target_requires_same_port_on_every_path(self):
        for prefix in ([], ['r.reset_motor_angle("B")'],
                       ['if r.button(2):', '    r.reset_motor_angle("A")'],
                       ['if r.button(2):', '    r.reset_motor_angle("A")', 'else:',
                        '    r.motor_to("A", 45)'],
                       ['while r.button(2):', '    r.reset_motor_angle("A")'],
                       ['for i in range(2):', '    if r.button(2):', '        break',
                        '    r.reset_motor_angle("A")'],
                       ['for i in range(2):', '    if r.button(2):', '        continue',
                        '    r.reset_motor_angle("A")']):
            with self.subTest(prefix=prefix), self.assertRaisesRegex(ValueError, "reset_motor_angle"):
                snippet(Robot, [*prefix, 'r.motor_to("A", 45)'])

    def test_direct_recorder_rejects_before_motion(self):
        r = Robot()
        with self.assertRaisesRegex(ValueError, "reset_motor_angle"):
            r.motor_to("A", 45)
        self.assertEqual(r.steps(), [])

    def test_both_branches_zero_before_target_with_old_count(self):
        lesson = snippet(Robot, ['if r.button(2):', '    r.reset_motor_angle("A")',
                                 'else:', '    r.reset_motor_angle("A")', 'r.motor_to("A", 45)'])
        for button in (0, 2):
            events, status, _ = simulate(lesson, buttons=[button],
                                         counts=lambda i, ms: 1545 if ms else 1500)
            self.assertEqual(moves(events), [(1, 15, 45)])
            self.assertEqual(status[-1], Result.DONE)

    def test_home_establishes_zero_on_remapped_output(self):
        cls = robot_for("robot-arm", ports={"C": "D"})
        lesson = snippet(cls, ['r.home_motor("C", speed=10)', 'r.motor_to("C", 45)'])
        events, status, _ = simulate(lesson, inputs={1: (16, [100, 100])},
                                     counts=lambda i, ms: 1500 if ms <= 100 else 1545)
        self.assertEqual(moves(events), [(8, 15, 45)])
        self.assertEqual(status[-1], Result.DONE)


@patch("runner.time.sleep")
class LiveResults(TestCase):
    def test_fault_message_matches_brick_without_cancelling(self, _sleep):
        for lesson, inputs, message in (
            (snippet(Discovery, ["r.drive_until_touch(timeout=1)"]),
             {1: (16, repeat(0))}, "Target not reached"),
            (snippet(Robot, ["x = 200", "r.pixel(x, 1)"]), {}, "Outside screen"),
        ):
            with self.subTest(message=message), patch("runner._cancel") as cancel:
                events, status, _ = simulate(lesson, inputs=inputs)
                self.assertIn(("text", message), events)
                with self.assertRaisesRegex(RuntimeError, f"^step {status[1]}: {message}$"):
                    run_both(lesson, mask=lesson.motor_mask, busy_ticks=None, inputs=inputs)
                cancel.assert_not_called()

    def test_every_monitor_result_and_port(self, _sleep):
        port_results = {Result.NO_MOTOR, Result.LOST_MOTOR, Result.NO_ROTATION, Result.NO_TOUCH,
                        Result.TOUCH_TIMEOUT, Result.NO_COLOR, Result.LIGHT_TIMEOUT,
                        Result.WRONG_SENSOR, Result.INVALID_SAMPLE}
        for code in Result:
            if code == Result.ACTIVE:
                continue  # ACTIVE precedes every terminal result below.
            for port in (0, 1, 4, 5):
                with self.subTest(code=code, port=port):
                    reply = RUNNING + bytes([1, 0, 0, MAGIC, 1, port, code])
                    brick = fake_brick(ACTIVE, reply, STOPPED)
                    args = (brick, (), 1, float("inf"), lambda: False)
                    valid = (1 <= port <= 4) if code in port_results else port == 0
                    if not valid:
                        with self.assertRaises(RuntimeError) as error:
                            _monitor(*args)
                        self.assertIsInstance(error.exception, _InvalidResult)
                    elif code == Result.DONE:
                        _monitor(*args)
                    else:
                        with self.assertRaisesRegex(RuntimeError, f"^step 1: {code.message(port)}$"):
                            _monitor(*args)


class Release(TestCase):
    @patch("runner.time.sleep")
    def test_brake_only_live_and_saved(self, _sleep):
        lesson = snippet(Robot, ["r.stop_all()", "r.beep()"])
        events, _ = run_both(lesson)
        self.assertEqual([e for e in events if e[0] in ("stop", "tone")],
                         [("stop", 0, 15, 1), ("tone", 20, 440, 150), ("stop", 0, 15, 0)])

    def test_all_braked_outputs_released_on_success_and_fault(self):
        for steps, result in [(['r.motor("A", degrees=30)', "r.stop_all()"], Result.DONE),
                              (["r.stop_all()", "x = 200", "r.pixel(x, 1)"], Result.SCREEN)]:
            with self.subTest(steps=steps):
                events, status, _ = simulate(snippet(Robot, steps))
                self.assertEqual(status[-1], result)
                stops = [e for e in events if e[0] == "stop"]
                self.assertEqual(stops[-2:], [("stop", 0, 15, 1), ("stop", 0, 15, 0)])


class Nested(Discovery):
    @brick_method
    def nudge(self):
        while self.reflection() > 5:
            self.drive(1)

    @brick_method(max_iterations=3)
    def three(self):
        self.nudge()

    @brick_method(max_iterations=2)
    def two(self):
        self.three()

    @brick_method(max_iterations=5)
    def five(self):
        self.three()


class LoopCaps(TestCase):
    def test_smallest_enclosing_limit_in_preview_and_vm(self):
        for call, expected in [("three", 3), ("two", 2), ("five", 3)]:
            with self.subTest(call=call):
                lesson = snippet(Nested, [f"r.{call}()"])
                self.assertIn(f"Maximum driving time: {expected} s (up to {expected} drives)",
                              lesson.steps())
                events, status, _ = simulate(lesson, inputs={3: (29, repeat(60))})
                self.assertEqual(len(moves(events)), expected)
                self.assertEqual(status[-1], Result.LOOP_LIMIT)

    def test_lesson_cap_and_independent_siblings(self):
        @brick_lesson(robot=Nested, max_iterations=2)
        def short(r):
            r.three()

        @brick_lesson(robot=Nested, max_iterations=4)
        def course(r):
            r.two()
            r.nudge()

        self.assertIn("Maximum driving time: 2 s (up to 2 drives)", short().steps())
        self.assertIn("Maximum driving time: 6 s (up to 6 drives)", course().steps())
