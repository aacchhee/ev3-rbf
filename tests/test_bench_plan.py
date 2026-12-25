"""Check the bench instructions against emitted images without a connection."""

from itertools import repeat
from unittest import TestCase

from outcomes import Result
from tests.bench_cases import CASES
from tests.test_devices import simulate
from tests.test_models import moves


class BenchPlan(TestCase):
    def test_inputs_and_unpowered_encoders(self):
        for name, inputs, value in [
            ("shade", {3: (29, [5])}, 5),
            ("sonar", {4: (30, [300])}, 300),
            ("infrared", {4: (33, [20])}, 20),
            ("hand", {}, 90),
            ("remap", {}, 90),
        ]:
            with self.subTest(name=name):
                def count(index, ms):
                    self.assertEqual(index, 3 if name == "remap" else 1)
                    return 1500 + (90 if ms else 0)
                lesson = CASES[name]()
                self.assertEqual(lesson.motor_mask, 0)
                events, status, data = simulate(lesson, inputs=inputs, counts=count)
                self.assertEqual(status[-1], Result.DONE)
                self.assertEqual(data.rows[0][1], value)
                self.assertFalse(moves(events) or any(e[0] == "stop" for e in events))

    def test_gyro_records_both_possible_mode_switch_outcomes(self):
        # Initial raw angle 10. A left turn brings it to -35.
        for raw, expected in [(-35, 45), (0, 10)]:
            samples = [10, 10, 10, -35, -35, 0, raw, raw]
            events, status, data = simulate(CASES["gyro"](), inputs={2: (32, samples)})
            self.assertEqual(status[-1], Result.DONE)
            self.assertFalse(moves(events) or any(e[0] == "stop" for e in events))
            self.assertEqual(data.columns[1:], ("start", "before", "control", "rate",
                                                 "after", "settled"))
            self.assertEqual(data.rows[0][1:], (10, 45, 45, 0, expected, expected))

    def test_raised_output_sequence_and_release(self):
        for name, mask, duration in [("singleb", 2, 600), ("singlec", 4, 600),
                                     ("cancel", 2, 2000), ("pair", 6, 600),
                                     ("straight", 6, 600)]:
            with self.subTest(name=name):
                lesson = CASES[name]()
                self.assertEqual(lesson.motor_mask, mask)
                events, status, _ = simulate(lesson)
                self.assertEqual(status[-1], Result.DONE)
                ports = (2, 4) if name == "pair" else (mask,)
                self.assertEqual(moves(events), [(port, 15, duration) for port in ports])
                warning = events.index(("tone", 20, 440, 150))
                self.assertEqual(events[warning + 1], ("wait", 1000))
                self.assertFalse(moves(events[:warning + 2]))
                self.assertLess(events.index(("tone", 20, 880, 150)),
                                events.index(("stop", 0, mask, 0)))

    def test_single_axis_home_and_target(self):
        for samples, moving in [([100, 100], False), ([0, 100, 100], True)]:
            events, status, data = simulate(CASES["home"](), inputs={1: (16, samples)})
            self.assertEqual(status[-1], Result.DONE)
            self.assertEqual(data.rows[0][1], 0)
            self.assertEqual(moves(events), [(2, 10, 1500)] if moving else [])
        events, status, data = simulate(CASES["target"](),
                                        counts=lambda i, ms: 1545 if ms > 1000 else 1500)
        self.assertEqual(status[-1], Result.DONE)
        self.assertEqual(data.rows[0][1], 45)
        self.assertEqual(moves(events), [(2, 15, 45)])

    def test_bumper_before_during_and_timeout(self):
        for samples, drive, result in [(repeat(100), False, Result.DONE),
                                       ([0, 0, 100], True, Result.DONE),
                                       (repeat(0), True, Result.TARGET)]:
            events, status, _ = simulate(CASES["bumper"](), inputs={1: (16, samples)})
            self.assertEqual(status[-1], result)
            self.assertEqual(moves(events), [(6, 15, 1500)] if drive else [])
            self.assertIn(("stop", 0, 6, 0), events)
            self.assertEqual(("tone", 20, 880, 150) in events, result == Result.DONE)
