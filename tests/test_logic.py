"""Run the generated VM jumps with deterministic inputs, never a real brick."""

from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from random import Random
import struct
import unittest
from unittest.mock import patch

import ev3_dc as ev

from lesson import buttons, main
from robot import Robot, brick_lesson
from vm_trace import trace
from tests.test_robot import fake_brick, run_both


def tones(events):
    return [event[2] for event in events if event[0] == "tone"]


@brick_lesson
def choose(robot):
    """Use the current level, including a button already held at start."""
    if robot.pressed(1):
        robot.beep(880)
    else:
        robot.beep(440)


@brick_lesson(max_iterations=2)
def approach(robot):
    while not robot.pressed():
        robot.drive(0.5, speed=15)
    robot.beep(1000)


@patch("runner.time.sleep")
class Conditions(unittest.TestCase):
    def test_same_choices_as_python_on_simulated_sensors(self, _sleep):
        @brick_lesson
        def signals(robot):
            for _ in range(3):
                if robot.pressed(1) and not robot.pressed(2) or robot.reflection(3) < 35:
                    robot.beep(880)
                    continue
                elif robot.pressed(2) and robot.reflection(3) == 50:
                    break
                else:
                    for _ in range(2):
                        if robot.reflection(3) >= 45:
                            robot.beep(440)
                        else:
                            robot.beep(550)
            while robot.pressed(4):
                if robot.pressed(2):
                    break
                robot.beep(660)
            robot.beep(990)

        class Model:
            def __init__(self, samples):
                self.samples = {i: iter(values) for i, values in samples.items()}
                self.played = []

            def pressed(self, port):
                return next(self.samples[port]) >= 50

            def reflection(self, port):
                return next(self.samples[port])

            def beep(self, hz):
                self.played.append(hz)

        image = signals().compile()
        rng = Random(17)
        for trial in range(1000):
            samples = {i: rng.choices([0, 1, 34, 35, 45, 49, 50, 100], k=32)
                       for i in range(1, 5)}
            samples[4][5] = 0  # force the Python loop to terminate
            model = Model(samples)
            signals.__wrapped__(model)  # Python is the reference only in this test.
            inputs = {i: (29 if i == 3 else 16, values) for i, values in samples.items()}
            self.assertEqual(tones(trace(image, inputs=inputs)), model.played, f"trial {trial}")

    def test_level_at_threshold_and_join_as_final_step(self, _sleep):
        for kind in (ev.NXT_TOUCH, ev.EV3_TOUCH):
            for value, expected in [(0, 440), (49, 440), (50, 880), (100, 880)]:
                events, _ = run_both(choose(), sensor=kind, samples=[value])
                self.assertEqual(tones(events), [expected])
        self.assertEqual(choose().steps(), [
            "1. if robot.pressed(1)", "2.   Beep 880 Hz at 20% for 0.15 s",
            "3. else", "4.   Beep 440 Hz at 20% for 0.15 s", "5. end"])

    def test_fault_cannot_choose_false_or_negated_path(self, _sleep):
        @brick_lesson
        def check(robot):
            if not robot.pressed(port=4):
                robot.drive(1)
            else:
                robot.beep(900)

        for kind, message in [(126, "No touch on port 4"), (16, "Touch timeout on 4")]:
            options = dict(sensor=kind, sensor_port=4, samples=[-128, 101] * 5)
            with self.assertRaisesRegex(RuntimeError, "step 1: " + message):
                run_both(check(), mask=6, **options)
            events = trace(check().compile(), **options)
            self.assertEqual(tones(events), [262])
            self.assertFalse(any(e[0] == "sync" for e in events))
            self.assertEqual(events.count(("wait", 100)), 9 if kind == 16 else 0)

    def test_wait_for_first_valid_sample_and_elif(self, _sleep):
        @brick_lesson
        def light(r):
            if r.reflection() < 30:
                r.beep(440)
            elif r.reflection(3) <= 50:
                r.beep(660)
            else:
                r.beep(880)

        for value, expected in [(29, 440), (30, 660), (50, 660), (51, 880)]:
            events, _ = run_both(light(), sensor=29, sensor_port=3, modes=[2],
                                 settling=[1, 0], samples=[0, 0, -128, value, value])
            self.assertEqual(tones(events), [expected])
            self.assertEqual(events.count(("wait", 100)), 3)
        with self.assertRaisesRegex(RuntimeError, "Light timeout on 3"):
            run_both(light(), sensor=29, sensor_port=3, settling=[1] * 10)

    def test_short_circuit_and_precedence_across_ports(self, _sleep):
        @brick_lesson
        def check(r):
            if r.pressed(1) or not r.pressed(2) and r.reflection(3) >= 40:
                r.beep(880)
            r.beep(440)

        for inputs, expected in [
            ({1: (16, [100])}, [880, 440]),
            ({1: (16, [0]), 2: (1, [100])}, [440]),
            ({1: (16, [0]), 2: (1, [0]), 3: (29, [40])}, [880, 440]),
            ({1: (16, [0]), 2: (1, [0]), 3: (29, [39])}, [440]),
        ]:
            events, _ = run_both(check(), inputs=inputs)
            self.assertEqual(tones(events), expected)

    def test_nested_boolean_groups_and_comparisons(self, _sleep):
        @brick_lesson
        def check(r):
            if not (r.reflection() == 25 or r.reflection() != 50):
                if r.reflection() > 60:
                    r.beep(900)

        for samples, expected in [([25], []), ([30, 10], []),
                                  ([0, 50, 60], []), ([0, 50, 61], [900])]:
            events, _ = run_both(check(), inputs={3: (29, samples)})
            self.assertEqual(tones(events), expected)

    def test_untaken_drive_still_requires_explicit_opt_in(self, _sleep):
        fs = fake_brick()
        with self.assertRaises(PermissionError):
            approach().run_live(fs)
        self.assertFalse(fs.mock_calls)

    def test_while_exit_at_limit_and_before_body(self, _sleep):
        robot = approach()
        for i in range(3):
            events, _ = run_both(robot, mask=6, samples=[0] * i + [100])
            self.assertEqual(sum(e[0] == "sync" for e in events), i)
            self.assertEqual(tones(events), [1000])
            self.assertEqual(events.count(("stop", 0, 6, 0)), 1)
        with patch("robot.run_lesson") as run:
            robot.run_live(fake_brick(), allow_motion=True)
        # Three tests, two timed drives with grace, beep, release and repeated steps.
        self.assertGreaterEqual(run.call_args.args[-1], 3 * 1000 + 2 * 1000 + 150 + 500)

    def test_dead_motor_in_short_while_drive_stops_pair_before_next_pass(self, _sleep):
        @brick_lesson
        def check(r):
            while not r.pressed(1):
                r.drive(0.2)
            r.beep(1000)

        robot = check()
        for index, port in [(1, "B"), (2, "C")]:
            for samples in ([0] * 30 + [100], [0] * 101):
                with self.subTest(port=port, press=samples[-1]):
                    # Both types still look healthy for all ten 20 ms polls.
                    hardware = dict(samples=samples, busy_ticks=9, lost_after_stop=16 + index,
                                    counts=lambda i, ms: 137 if i == index else 137 + ms)
                    result = bytearray(4)
                    events = trace(robot.compile(), reply=result, **hardware)
                    message = f"Lost motor on {port}"
                    self.assertEqual(list(result), [73, 2, index + 1, 4])
                    self.assertEqual(events, [
                        ("sync", 0, 6, 25, 0, 200, 1), *[("wait", 20)] * 10,
                        ("stop", 0, 6, 0), *[("wait", 50)] * 2, ("text", message),
                        ("tone", 20, 262, 400), ("wait", 2000),
                    ])
                    with self.assertRaisesRegex(RuntimeError, f"step 2: {message}"):
                        run_both(robot, mask=6, **hardware)

    def test_short_drive_accepts_feedback_on_final_poll_in_nested_loops(self, _sleep):
        @brick_lesson(max_iterations=2)
        def check(r):
            while not r.pressed():
                for _ in range(2):
                    for _ in range(2):
                        for _ in range(2):
                            r.drive(0.2)
            r.beep(880)

        # B first changes on the final poll of the first drive. C moves
        # early and then stays still through that same poll.
        def counts(i, ms):
            if ms <= 200:
                return int(ms >= (200 if i == 1 else 20))
            return ms

        robot = check()
        events, _ = run_both(robot, mask=6, samples=[0, 100], busy_ticks=9, counts=counts)
        self.assertEqual(struct.unpack_from("<I", robot.compile(), 24)[0], 32)
        self.assertEqual(events.count(("sync", 0, 6, 25, 0, 200, 1)), 8)
        self.assertEqual(tones(events), [880])
        self.assertEqual(robot.steps()[-1], "Maximum driving time: 3.2 s (up to 16 drives)")

    def test_each_short_repeat_needs_fresh_feedback_even_on_last_pass(self, _sleep):
        @brick_lesson(motors="DA")
        def check(r):
            for _ in range(2):
                if r.pressed():
                    r.drive(0.02, speed=-15)
            r.beep(880)

        robot = check()
        hardware = dict(mask=9, samples=[100, 100])
        events, _ = run_both(robot, counts=lambda i, ms: -ms, **hardware)
        self.assertEqual(tones(events), [880])
        # Only A stops on the last pass. Its type never changes.
        hardware["counts"] = lambda i, ms: -min(ms, 20) if i == 0 else -ms
        events = trace(robot.compile(), **hardware)
        self.assertEqual(events.count(("sync", 0, 9, -15, 0, 20, 1)), 2)
        self.assertEqual(events.count(("stop", 0, 9, 0)), 1)
        self.assertEqual(tones(events), [262])
        self.assertIn(("text", "No rotation on A"), events)
        with self.assertRaisesRegex(RuntimeError, "step 3: No rotation on A"):
            run_both(robot, **hardware)

    def test_preview_includes_all_default_while_drives(self, _sleep):
        @brick_lesson
        def check(r):
            while not r.pressed(1):
                r.drive(10, speed=100)

        self.assertEqual(check().steps()[-1], "Maximum driving time: 1000 s (up to 100 drives)")

    def test_preview_uses_longest_reachable_path_and_separate_drive_count(self, _sleep):
        @brick_lesson(max_iterations=3)
        def check(r):
            r.drive(0.125)
            for _ in range(2):
                while not r.pressed(1):
                    if r.pressed(2):
                        r.drive(2)
                        break
                    elif r.pressed(3):
                        r.drive(0.2)
                        r.drive(0.3)
                        continue
                    r.drive(1)
                r.wait(5)
            r.drive(0.25)

        # Longest inner path is 1 + 1 + 2. Most calls is 2 + 2 + 2.
        self.assertEqual(check().steps()[-1], "Maximum driving time: 8.375 s (up to 14 drives)")

    def test_default_while_allows_100_passes_and_a_final_step(self, _sleep):
        @brick_lesson
        def check(r):
            while r.pressed():
                r.beep(440)
                r.wait(0.1)
            r.beep(880)

        robot = check()
        self.assertIn("limit 100", robot.steps()[0])
        for count in (0, 11, 99, 100):
            events, _ = run_both(robot, inputs={1: (16, [100] * count + [0])})
            self.assertEqual(tones(events), [440] * count + [880])
            self.assertEqual(events.count(("wait", 100)), count)
        with patch("robot.run_lesson") as run:
            robot.run_live(fake_brick())
        # Include the final guard read and the body on all 100 passes.
        self.assertGreaterEqual(run.call_args.args[-1], 101 * 1000 + 100 * 250 + 150)

    def test_default_while_never_runs_a_101st_drive(self, _sleep):
        @brick_lesson
        def check(r):
            while r.pressed():
                r.drive(0.3)
                r.wait(0.1)
            r.beep(880)

        robot = check()
        inputs = {1: (16, [100] * 101)}
        events = trace(robot.compile(), inputs=inputs)
        self.assertEqual(sum(e[0] == "sync" for e in events), 100)
        self.assertEqual(events[-4:], [("stop", 0, 6, 0), ("text", "Loop limit hit (100)"),
                                       ("tone", 20, 262, 400), ("wait", 2000)])
        with self.assertRaisesRegex(RuntimeError, r"step 1: Loop limit hit \(100\)"):
            run_both(robot, mask=6, inputs=inputs)
        robot.drive(0.3)
        with self.assertRaisesRegex(ValueError, "100 drive calls"):
            robot.compile()

    def test_explicit_limit_with_nested_fixed_repeats(self, _sleep):
        @brick_lesson(max_iterations=50)
        def check(r):
            while r.pressed():
                for _ in range(2):
                    r.drive(0.3)
            r.beep(880)

        events, _ = run_both(check(), mask=6, samples=[100] * 50 + [0])
        self.assertEqual(sum(e[0] == "sync" for e in events), 100)
        self.assertEqual(tones(events), [880])

    def test_loop_exhaustion_stops_motion_and_skips_success_beep(self, _sleep):
        robot = approach()
        result = bytearray(4)
        events = trace(robot.compile(), reply=result, samples=[0, 0, 0])
        self.assertEqual(list(result), [73, 1, 0, 11])
        self.assertEqual(sum(e[0] == "sync" for e in events), 2)
        self.assertEqual(events[-4:], [("stop", 0, 6, 0), ("text", "Loop limit hit (2)"),
                                       ("tone", 20, 262, 400), ("wait", 2000)])
        with self.assertRaisesRegex(RuntimeError, r"step 1: Loop limit hit \(2\)"):
            run_both(robot, mask=6)
        with self.assertRaisesRegex(RuntimeError, "step 1: No touch on port 1"):
            run_both(robot, mask=6, sensor=[16, 126], samples=[0])

    def test_for_compiles_once_and_does_not_grow_with_count(self, _sleep):
        @brick_lesson
        def many(robot):
            for _ in range(100):
                robot.beep(440)

        robot = many()
        events, _ = run_both(robot)
        self.assertEqual(tones(events), [440] * 100)
        self.assertEqual(len(robot.steps()), 3)
        self.assertEqual(robot.compile().count(ev.opSound + ev.TONE), 1)

    def test_inner_break_and_continue_respect_innermost_loop(self, _sleep):
        @brick_lesson
        def nested(robot):
            for _ in range(2):
                for i in range(3):
                    if robot.pressed(2):
                        break
                    if robot.pressed(1):
                        continue
                    robot.beep(500)
                robot.beep(800)

        events, _ = run_both(nested(), inputs={2: (16, [0, 0, 100, 100]), 1: (16, [100, 0])})
        self.assertEqual(tones(events), [500, 800, 800])

    def test_four_counters_survive_sensor_waits_and_drives(self, _sleep):
        @brick_lesson(motors="AD")
        def nested(r):
            for _ in range(2):
                for _ in range(2):
                    for _ in range(2):
                        for _ in range(2):
                            r.wait_for_touch()
                            if r.pressed():
                                r.drive(0.4, speed=-20)

        robot = nested()
        events, _ = run_both(robot, mask=9, samples=[0, 100, 100] * 16)
        self.assertEqual(struct.unpack_from("<I", robot.compile(), 24)[0], 32)
        self.assertEqual(events.count(("sync", 0, 9, -20, 0, 400, 1)), 16)

    def test_while_continue_rechecks_and_decrements(self, _sleep):
        @brick_lesson(max_iterations=2)
        def check(r):
            while r.pressed():
                continue
            r.beep()

        with self.assertRaisesRegex(RuntimeError, r"Loop limit hit \(2\)"):
            run_both(check(), samples=[100] * 3)

    def test_nested_loop_limits_and_late_edits(self, _sleep):
        @brick_lesson
        def deep(r):
            for _ in range(1):
                for _ in range(1):
                    for _ in range(1):
                        for _ in range(1):
                            for _ in range(1):
                                r.beep()

        @brick_lesson
        def product(r):
            for _ in range(11):
                for _ in range(10):
                    pass

        @brick_lesson
        def full(r):
            for _ in range(100):
                r.beep()

        with self.assertRaisesRegex(ValueError, "4 nested loops"):
            deep()
        with self.assertRaisesRegex(ValueError, "100 iterations"):
            product()
        for limit in [True, 0, 501, 1.5]:
            with self.assertRaisesRegex(ValueError, "max_iterations"):
                brick_lesson(max_iterations=limit)
        robot = full()
        robot.beep()
        with self.assertRaisesRegex(ValueError, "100 recorded actions"):
            robot.compile()
        fs = fake_brick()
        with self.assertRaisesRegex(ValueError, "100 recorded actions"):
            robot.run_live(fs)
        self.assertFalse(fs.mock_calls)

    def test_unsupported_python_and_limits_fail_before_transfer(self, _sleep):
        @brick_lesson
        def unsafe(robot):
            if robot.pressed():
                robot.beep()
            else:
                robot.run_live(None)

        @brick_lesson
        def invalid(r):
            if r.reflection() >= 101:
                r.beep()

        @brick_lesson
        def too_many(r):
            for _ in range(60):
                r.beep()
                r.wait(1)

        @brick_lesson
        def unbounded(r):
            while True:
                r.drive(1)

        @brick_lesson
        def invalid_port(r):
            if r.pressed(5):
                r.beep()

        for factory in (unsafe, invalid, unbounded, invalid_port):
            with self.assertRaisesRegex(ValueError, r"lesson line [0-9]+"):
                factory()
        with self.assertRaisesRegex(ValueError, "100"):
            too_many()
        with self.assertRaisesRegex(TypeError, "brick_lesson"):
            Robot().pressed()
        with patch("logic.inspect.getsourcelines", side_effect=OSError()):
            with self.assertRaisesRegex(ValueError, "readable"):
                choose()

    def test_buttons_assembly_and_cli(self, _sleep):
        # Independently assembled from tests/reference/Buttons.lms with EV3Basic.
        self.assertEqual(sha256(buttons().compile()).hexdigest(),
                         "d3482adfe223b0c9e412351747a48416578961cbb0641cc3bbd79cb3f67523de")
        events, _ = run_both(buttons(), samples=[0, 100, 49])
        self.assertEqual(tones(events), [440, 880, 440])
        with patch("sys.argv", ["lesson.py", "--buttons"]), \
                patch.object(Robot, "save") as save, redirect_stdout(StringIO()) as out:
            main()
        save.assert_called_once_with("Lesson.rbf")
        self.assertIn("2.   if robot.pressed(1)", out.getvalue())
