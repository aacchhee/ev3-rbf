"""Exercise the emitted RBF with strict input iterators. No brick connection."""

from itertools import repeat
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
from xml.etree import ElementTree

from ev3lessons import Discovery, Enterprise
from examples import navigation as demo
from guidance import RED
from outcomes import Result
from readings import download_data
from robot import brick_lesson, brick_method
from tests.test_devices import simulate
from tests.test_models import moves


Dual = Enterprise.configure(left_color=1, right_color=3)


class Navigation(TestCase):
    def test_range_early_stop_and_false_paths(self):
        for build, kind, level in ((demo.home, 33, 25), (demo.education, 30, 200)):
            for readings, success, count in (([level], True, 0), ([level+1, level], True, 1),
                                             (repeat(level+1), False, 1)):
                events, status, _ = simulate(build(), inputs={4: (kind, readings)})
                self.assertEqual(status[-1], Result.DONE)
                self.assertEqual(moves(events), [(6, 15, 2000)] * count)
                label = ("show", "Found" if success else "Not found", 0)
                self.assertLess(events.index(("stop", 0, 6, 1)), events.index(label))
        for readings in ([2550], [600, 2550]):
            events, status, _ = simulate(demo.education(), inputs={4: (30, readings)})
            self.assertIn(("show", "Not found", 0), events)
            self.assertEqual(len(moves(events)), len(readings)-1)

    def test_no_tool_after_loss_stall_or_missing_target(self):
        for sensor, code, extra in (
            ((30, [600, -1]), Result.INVALID_SAMPLE, {}),
            ((30, [600, 150]), Result.LOST_MOTOR, {"lost": 17}),
            ((30, repeat(600)), Result.NO_ROTATION, {"counts": lambda i, ms: 0}),
            ((33, []), Result.WRONG_SENSOR, {}),
            ((30, [150, 150]), Result.DONE, {})):
            events, status, data = simulate(demo.pickup(), buttons=[2], inputs={4: sensor}, **extra)
            self.assertEqual(status[-1], code)
            self.assertEqual(data.complete, code == Result.DONE)
            if code == Result.DONE:
                self.assertEqual(moves(events), [(1, 15, 90), (6, -15, 205)])
                self.assertEqual(data.columns, ("elapsed_ms", "mm"))
            else:
                self.assertFalse(any(m[0] == 1 for m in moves(events)))
                self.assertIn(("stop", 0, 7, 0), events)
        events, status, data = simulate(demo.pickup(), buttons=[2], inputs={4: (30, repeat(500))})
        self.assertEqual(moves(events), [(6, 15, 3000)])
        self.assertIn(("show", "Object not found", 0), events)

    def test_touch_color_and_dark_standalone_timeout_stops_lesson(self):
        @brick_lesson(robot=Discovery)
        def route(r):
            r.drive_until_touch(timeout=0.2)
            r.drive_until_color(RED)
            r.drive_until_dark()
            r.tool(25)

        events, status, _ = simulate(route(), inputs={1: (16, [0, 100]), 3: (29, [2, 5, 70, 34])})
        self.assertEqual(status[-1], Result.DONE)
        self.assertEqual(moves(events), [(6, 20, 200), (6, 20, 5000), (6, 20, 5000), (1, 15, 25)])
        events, status, _ = simulate(route(), inputs={1: (16, repeat(0))})
        self.assertEqual(status[-1], Result.TARGET)
        self.assertEqual(moves(events), [(6, 20, 200)])

    def test_range_query_and_configured_ports(self):
        custom = Discovery.configure(left_motor="D", right_motor="A", tool_motor="C",
                                     gyro=None, color=2, touch=3, ultrasonic=1)

        @brick_lesson(robot=custom)
        def route(r):
            if r.obstacle_ahead() and r.pressed() and r.on_line():
                r.drive(0.5, turn=50)
                r.tool(-30)

        events, status, _ = simulate(route(), inputs={1: (30, [200]), 3: (1, [100]), 2: (29, [10])})
        self.assertIn(("sync", 0, 9, 25, 50, 500, 1), events)
        self.assertEqual(moves(events)[1], (4, -15, 30))
        events, _, _ = simulate(route(), inputs={1: (30, [2550])})
        self.assertFalse(moves(events))

    def test_steering_both_edges_and_final_alignment(self):
        @brick_lesson(robot=Dual)
        def stripe(r):
            r.follow_line_dual(0.4)
            ok = r.align_to_line(timeout=0.3)
            r.log(ok)

        events, status, data = simulate(stripe(), inputs={
            1: (29, [10, 80, 60, 10, 60, 10]), 3: (29, [80, 10, 60, 60, 10, 10])})
        self.assertEqual(status[-1], Result.DONE)
        self.assertEqual([e[4] for e in events if e[0] == "sync"], [-60, 60, 0, -100, 100])
        self.assertEqual(data.rows[0][1], 1)
        self.assertIn("0.7 s", stripe().steps()[-1])
        events, _, data = simulate(stripe(), inputs={1: (29, repeat(80)), 3: (29, repeat(80))})
        self.assertEqual(data.rows[0][1], 0)
        events, _, _ = simulate(demo.crossing(), inputs={1: (29, repeat(10)), 3: (29, repeat(10))})
        self.assertEqual(len(moves(events)), 10)

    def test_sample_rate_pulse_total_and_dead_wheel(self):
        @brick_lesson(robot=Discovery)
        def line(r):
            r.follow_line(seconds=9.999, target=45, kp=2)

        events, _, _ = simulate(line(), inputs={3: (29, repeat(60))})
        self.assertEqual(sum(a[2] for a in moves(events)), 9999)
        self.assertEqual({e[4] for e in events if e[0] == "sync"}, {30})
        events, status, _ = simulate(line(), inputs={3: (29, [60])}, counts=lambda i, ms: ms if i == 1 else 0)
        self.assertEqual(status[2:], [3, Result.NO_ROTATION])
        self.assertEqual(len(moves(events)), 1)

    def test_intersection_needs_both_in_same_poll(self):
        @brick_lesson(robot=Dual)
        def route(r):
            if not r.drive_until_intersection():
                r.show("Miss")

        events, status, _ = simulate(route(), inputs={1: (29, [20, 80, 20]), 3: (29, [80, 20, 20])})
        self.assertEqual(status[-1], Result.DONE)
        self.assertEqual(events.count(("wait", 20)), 2)
        self.assertNotIn(("show", "Miss", 0), events)

    def test_gyro_two_directions_crossing_and_offset(self):
        @brick_lesson(robot=Discovery)
        def turn(r):
            r.reset_heading()
            if r.turn_to(90):
                angle = r.heading()
                r.log(angle)

        for data, steer in (([20, 20, -30, -70, -70], -200), ([20, -95, -70, -70], 200),
                            ([20, -69, -70], None), ([20, 20, -80], -200)):
            events, status, log = simulate(turn(), inputs={2: (32, data)})
            self.assertEqual([e[4] for e in events if e[0] == "sync"], [] if steer is None else [steer])
            self.assertEqual(status[-1], Result.DONE)
            self.assertEqual([r[1] for r in log.rows], [] if data[-1] == -80 else [90])
        self.assertTrue(demo.corner().compile())

    def test_gyro_straight_corrects_drift_and_preserves_counts(self):
        @brick_lesson(robot=Discovery, wheel_diameter=0.056)
        def forward(r):
            r.drive_straight(0.1, speed=20, gyro=True)
            r.drive_straight(-0.1, speed=20, gyro=True)

        events, _, _ = simulate(forward(), inputs={2: (32, [0, 0, 2, -4, 0]*2)})
        self.assertEqual([e[4] for e in events if e[0] == "step_sync"], [0, -4, 8, 0, 0, 4, -8, 0])
        self.assertEqual(sum(m[-1] for m in moves(events)), 410)

    def test_invalid_configuration_and_commands(self):
        for settings in (dict(touch=3), dict(left_motor="C"), dict(tool_motor="C"),
                         dict(gyro=True), dict(left_color=1), dict(ultrasonic=2), dict(infrared=4),
                         dict(touch=1, left_color=1, right_color=3)):
            with self.assertRaises(ValueError):
                Discovery.configure(**settings)
        def wrong(r):
            mm = r.distance_mm()
        def wrong_port(r):
            light = r.reflection(1)
        def wrong_dual(r):
            r.follow_line_dual(1)
        def wrong_tool(r):
            r.tool(1)
        def missing_zero(r):
            if r.button(2):
                r.reset_heading()
            r.turn_to(60)
        for fn in (wrong, wrong_port, wrong_dual, wrong_tool, missing_zero):
            with self.assertRaises(ValueError):
                brick_lesson(fn, robot=Enterprise.configure(tool_motor=None))()

    @patch("readings.fetch")
    def test_pc_export(self, fetch):
        _, _, fetch.return_value = simulate(demo.pickup(), inputs={4: (30, [150, 120])}, buttons=[2])
        data = download_data(None)
        fetch.assert_called_once_with(None)
        with TemporaryDirectory() as d:
            path = Path(d)
            data.to_csv(path / "run.csv")
            self.assertIn("elapsed_ms,mm", (path / "run.csv").read_text())
            svg = data.plot(path / "run.svg", y="mm")
            self.assertTrue(ElementTree.parse(svg).getroot().tag.endswith("svg"))
            with self.assertRaises(FileExistsError):
                data.plot(svg, y="mm")
            with self.assertRaises(FileExistsError):
                data.to_csv(path / "run.csv")
