"""Compile expressions and run the resulting EV3 instructions with fake inputs."""

from random import Random
import unittest
from unittest.mock import patch

from lesson import line
from readings import decode
from recording import LOG_PATH
from robot import brick_lesson
from tests.test_robot import fake_brick, run_both
from vm_trace import trace


def run_logged(factory, **inputs):
    files, result = {}, bytearray(4)
    events = trace(factory().compile(), files=files, reply=result, **inputs)
    return events, list(result), decode(files[LOG_PATH])


class Numbers(unittest.TestCase):
    def test_signed_floor_division_remainder_and_arithmetic_match_python(self):
        @brick_lesson
        def calculate(r):
            n = 0
            while n < 100:
                x = r.reflection(3) - 50
                y = r.reflection(3) - 50
                quotient = x // y
                remainder = x % y
                answer = min(90, max(-80, 2 * x + abs(y) - 5))
                n += 1
                r.log(n, x, y, quotient, remainder, answer)

        rng = Random(83)
        pairs = [(rng.randint(-50, 50), rng.choice([-7, -2, -1, 1, 2, 7])) for _ in range(100)]
        samples = [v + 50 for pair in pairs for v in pair]
        _, status, data = run_logged(calculate, inputs={3: (29, samples)})
        self.assertEqual(status[-1], 1)
        self.assertEqual(data.rows, tuple(
            (0, n, x, y, x // y, x % y, min(90, max(-80, 2 * x + abs(y) - 5)))
            for n, (x, y) in enumerate(pairs, 1)))

    def test_store_once_short_circuit_and_join(self):
        @brick_lesson
        def collect(r):
            light = r.reflection()
            hit = r.pressed(port=1)
            if hit and light < 40 or light == 80:
                value = 2 * light
            else:
                value = -light
            if value < 0 and r.pressed(2):
                value += 1
            r.log(light, hit, value)

        for kind in (1, 16):
            for inputs, expected in [
                ({3: (29, [35]), 1: (kind, [50])}, (0, 35, 1, 70)),
                ({3: (29, [80]), 1: (kind, [0])}, (0, 80, 0, 160)),
                ({3: (29, [35]), 1: (kind, [49]), 2: (16, [100])}, (0, 35, 0, -34)),
            ]:
                _, _, data = run_logged(collect, inputs=inputs)
                self.assertEqual(data.rows, (expected,))

    def test_loop_state_and_reassignment_survive_drive_scratch(self):
        @brick_lesson
        def repeat(r):
            count = 0
            total = 0
            while count < 4:
                count += 1
                if count == 2:
                    continue
                total = total + r.reflection()
                r.drive(0.15, speed=10 + count, turn=total - 50)
                r.log(count, total)

        events, _, data = run_logged(repeat, inputs={3: (29, [20, 10, 60])})
        self.assertEqual([e[3:5] for e in events if e[0] == "sync"],
                         [(11, 30), (13, 20), (14, -40)])
        self.assertEqual(data.rows, ((20, 1, 20), (40, 3, 30), (60, 4, 90)))

    def test_unsafe_or_undefined_expressions_rejected_while_building(self):
        @brick_lesson
        def branch(r):
            if r.pressed():
                x = 3
            r.drive(1, speed=x)

        @brick_lesson
        def loop(r):
            while r.pressed():
                x = 1
            r.log(x)

        @brick_lesson
        def unsafe(r):
            x = __import__("sys").exit()

        @brick_lesson
        def fraction(r):
            x = r.reflection() / 2

        @brick_lesson
        def oversized(r):
            x = 32768

        @brick_lesson
        def negative_threshold(r):
            if r.reflection() < -1:
                r.wait(1)

        @brick_lesson
        def reserved(r):
            r = 1

        @brick_lesson
        def index(r):
            for i in range(2):
                x = i

        for lesson in (branch, loop, unsafe, fraction, oversized, negative_threshold, reserved, index):
            with self.subTest(lesson=lesson.__name__), self.assertRaisesRegex(
                    ValueError, "lesson line [0-9]+"):
                lesson()

    @patch("runner.time.sleep")
    def test_arithmetic_fault_has_no_port_and_skips_later_motion(self, _sleep):
        @brick_lesson
        def unsafe(r):
            x = r.reflection()
            y = 32767 // x
            y *= 2
            r.drive(1, speed=y)

        for value, step in ((0, 2), (1, 3)):
            result = bytearray(4)
            inputs = {3: (29, [value])}
            events = trace(unsafe().compile(), inputs=inputs, reply=result)
            self.assertEqual(list(result), [73, step, 0, 12])
            self.assertEqual(events[0:2], [("stop", 0, 6, 0), ("text", "Arithmetic error")])
            with self.assertRaisesRegex(RuntimeError, f"step {step}: Arithmetic error"):
                run_both(unsafe(), inputs=inputs, mask=6)


@patch("runner.time.sleep")
class Control(unittest.TestCase):
    def test_proportional_feedback_and_menu_live_parity(self, _sleep):
        samples = [0, 40, 41, 100, 30, 65, 45, 25] * 2
        robot = line()
        files = {}
        events, fs = run_both(robot, mask=6, inputs={3: (29, samples)}, files=files,
                              busy_ticks=None)
        self.assertEqual(fs.write_file.call_args.args[1], robot.compile())
        data = decode(files[LOG_PATH])
        turns = [max(-60, min(60, 2 * (light - 40))) for light in samples]
        self.assertEqual(data.columns, ("elapsed_ms", "light", "error", "steering"))
        self.assertEqual(data.rows, tuple((i * 160, light, light - 40, turns[i])
                                          for i, light in enumerate(samples)))
        self.assertEqual([e for e in events if e[0] == "sync"],
                         [("sync", 0, 6, 20, -turn, 150, 1) for turn in turns])
        self.assertLess(events.index(("stop", 0, 6, 0)), events.index(("write", 1)))
        self.assertIn("Short drive", " ".join(robot.steps()))
        self.assertEqual(robot.steps()[-1], "Maximum driving time: 2.4 s (up to 16 drives)")
        brick = fake_brick()
        with self.assertRaises(PermissionError):
            robot.run_live(brick)
        self.assertFalse(brick.mock_calls)
        with patch("robot.run_lesson") as run:
            robot.run_live(brick, allow_motion=True)
        self.assertGreaterEqual(run.call_args.args[-1], 16 * (1000 + 150 + 500))

    def test_pivots_spin_and_wiring_use_signed_widths(self, _sleep):
        @brick_lesson(motors="DA")
        def steer(r):
            v = -30
            turn = (r.reflection() - 50) * 4
            r.drive(rotations=0.5, speed=v, turn=turn)

        for value, stationary in ((0, None), (25, 0), (50, None), (75, 3), (100, None)):
            hardware = dict(mask=9, inputs={3: (29, [value])}, busy_ticks=20,
                            counts=lambda i, ms: 0 if i == stationary else -ms)
            events, _ = run_both(steer(), **hardware)
            self.assertIn(("step_sync", 0, 9, -30, (value - 50) * 4, 180, 1), events)
        with self.assertRaisesRegex(RuntimeError, "Lost motor on D"):
            run_both(steer(), mask=9, inputs={3: (29, [75])}, lost=19)
        with self.assertRaisesRegex(RuntimeError, "No rotation on A"):
            run_both(steer(), mask=9, inputs={3: (29, [75])}, counts=lambda i, ms: 0)

    def test_runtime_guards_precede_narrowing_and_start(self, _sleep):
        @brick_lesson
        def check(r):
            speed = r.reflection() * 10
            turn = r.reflection() * 3
            r.drive(degrees=2, speed=speed, turn=turn)
            r.beep(880)

        # Zero, out of range, truncated inner speed and zero inner travel.
        for samples in ([0, 0], [26, 0], [2, 100], [2, 33], [5, 25]):
            inputs = {3: (29, samples)}
            events = trace(check().compile(), inputs=inputs)
            self.assertEqual(events[0:2], [("stop", 0, 6, 0), ("text", "Invalid drive")])
            with self.assertRaisesRegex(RuntimeError, "step 3: Invalid drive"):
                run_both(check(), mask=6, inputs=inputs)

    def test_motor_targets_and_direct_sensor_arguments_preserve_order(self, _sleep):
        @brick_lesson
        def move(r):
            size = 2
            r.drive(size, turn=r.reflection() - 50, speed=r.reflection())
            r.drive(degrees=size * 90)
            r.drive(rotations=size - 1, turn=-100)

        robot = move()
        events, _ = run_both(robot, mask=6, inputs={3: (29, [70, 30])})
        self.assertEqual([e for e in events if e[0] in ("step_sync", "sync")], [
            ("sync", 0, 6, 30, -20, 2000, 1), ("step_sync", 0, 6, 25, 0, 180, 1),
            ("step_sync", 0, 6, 25, 100, 360, 1)])
        self.assertEqual(robot.steps()[-1], "Maximum driving time: 30 s (up to 3 drives)")
        events = trace(robot.compile(), inputs={3: (29, [70, 30])}, busy_ticks=1000)
        self.assertEqual(events.count(("wait", 20)), 125)  # 2 s plus 500 ms grace
        self.assertIn(("text", "Drive deadline"), events)

    def test_calculated_targets_cannot_request_unlimited_motion(self, _sleep):
        @brick_lesson
        def seconds(r):
            n = r.reflection() - 1
            r.drive(seconds=n)

        @brick_lesson
        def degrees(r):
            n = r.reflection() - 1
            r.drive(degrees=n, turn=100)

        @brick_lesson
        def rotations(r):
            n = r.reflection() - 1
            r.drive(rotations=n)

        for factory, samples in ((seconds, [0, 1, 12]), (degrees, [0, 1]), (rotations, [0, 1])):
            for value in samples:
                events = trace(factory().compile(), inputs={3: (29, [value])})
                self.assertEqual(events[:2], [("stop", 0, 6, 0), ("text", "Invalid drive")])

    def test_dead_motor_and_bad_sample_end_the_run_with_partial_data(self, _sleep):
        events, status, data = run_logged(line, inputs={3: (29, [45])},
                                          counts=lambda i, ms: 0 if i == 1 else ms,
                                          lost_after_stop=17, busy_ticks=None)
        self.assertEqual(status, [73, 9, 2, 4])
        self.assertEqual(data.rows, ((0, 45, 5, 10),))
        self.assertFalse(data.complete)
        self.assertEqual(events.count(("stop", 0, 6, 0)), 1)
        self.assertLess(events.index(("stop", 0, 6, 0)), events.index(("write", 1)))
        for kind, values, code in ((126, [], 8), (29, [-128, 101] * 5, 9)):
            events, status, data = run_logged(line, inputs={3: (kind, values)})
            self.assertEqual(status, [73, 5, 3, code])
            self.assertFalse(any(e[0] == "sync" for e in events))
            self.assertEqual(data.rows, ())
            self.assertFalse(data.complete)
