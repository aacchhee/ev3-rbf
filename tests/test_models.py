"""Offline checks for standard and community builds using the two EV3 sets."""

from contextlib import redirect_stdout
from io import StringIO
import unittest
from unittest.mock import patch

from examples import core
from examples.__main__ import main, replay
from examples.catalog import DEMOS
from inspect_brick import snapshot
from models import ColorSorter, GyroBoy, KINDS, PROFILES, Puppy, RobotArmH25, STANDARD_MODELS
from outcomes import Result
from robot import brick_lesson
from tests.test_devices import simulate
from tests.test_inspect import INPUTS, INPUT_READS, MOTOR_READS, MOTORS, brick


def moves(events):
    return [(e[2], e[3], e[5]) for e in events if e[0] in ("sync", "step", "time", "step_sync")]


class ModelProfiles(unittest.TestCase):
    def test_standard_sets(self):
        self.assertEqual({k for k, m in STANDARD_MODELS.items() if m.kit == 45544},
                         {"driving-base", "puppy", "color-sorter", "gyro-boy", "robot-arm"})
        self.assertEqual({k for k, m in STANDARD_MODELS.items() if m.kit == 31313},
                         {"gripp3r", "r3ptar", "track3r", "spik3r", "ev3rstorm"})

    def test_each_profile_uses_expected_class_and_declared_devices(self):
        for alias, model in PROFILES.items():
            with self.subTest(model=alias):
                demo = DEMOS[model.lesson]
                lesson = demo.lesson()
                self.assertIsInstance(lesson, model.robot)
                allowed = sum(1 << "ABCD".index(p) for p in model.wiring if p in "ABCD")
                self.assertEqual(lesson.motor_mask & ~allowed, 0)
                self.assertEqual(replay(alias).image, lesson.compile())
                for port, (kind, _) in (demo.inputs or {}).items():
                    self.assertIn(kind, KINDS[model.wiring[str(port)]])
                types = {p: KINDS[role][0] for p, role in model.wiring.items()}
                self.assertFalse(model.mismatches(types))
                for p in types:
                    self.assertTrue(model.mismatches({**types, p: 127}))
                    self.assertEqual(bool(model.mismatches({**types, p: 126})), p not in model.optional)

    @patch("ev3_dc.FileSystem", side_effect=AssertionError("unexpected connection"))
    def test_set_cli_and_aliases_are_offline(self, connection):
        for name in ("sets", *PROFILES):
            with patch("sys.argv", ["examples", name]), redirect_stdout(StringIO()) as output:
                main()
            text = output.getvalue()
            self.assertIn("OFFLINE", text)
            if name == "sets":
                self.assertEqual(text.count("45544"), 5)
                self.assertEqual(text.count("31313"), 5)
            else:
                self.assertIn(PROFILES[name].name, text)
                self.assertIn(PROFILES[name].lesson, text)
        connection.assert_not_called()

    def test_inspector_uses_same_two_read_packets(self):
        device = brick(MOTORS, INPUTS)
        summary = snapshot(device, PROFILES["driving-base"])
        self.assertIn("2 expects gyro", summary)
        self.assertNotIn("1 expects touch", summary)  # NXT touch is compatible.
        self.assertNotIn("A expects", summary)  # No optional attachment.
        self.assertEqual([call.args[0] for call in device.send_direct_cmd.call_args_list],
                         [MOTOR_READS, INPUT_READS])
        devices = {"A": 7, "B": 8, "C": 7, "1": 16, "3": 29}
        self.assertEqual(PROFILES["robot-arm"].mismatches(devices), ["A expects medium", "B expects large"])

    def test_unsupported_pair_and_unbounded_travel_rejected(self):
        for robot in (ColorSorter(), GyroBoy(), RobotArmH25()):
            with self.assertRaises(ValueError):
                robot.drive(1)
        with self.assertRaises(ValueError):
            GyroBoy().motor("D", seconds=1)
        for method, value in ((RobotArmH25().elbow, 41), (RobotArmH25().swivel, -161),
                              (ColorSorter().sort_bin, 0), (ColorSorter().sort_bin, 5)):
            with self.assertRaises(ValueError):
                method(value)

        @brick_lesson(robot=GyroBoy)
        def unsafe(r):
            r.drive(1)

        with self.assertRaises(ValueError):
            unsafe()


class Lessons(unittest.TestCase):
    def test_eight_color_ids_and_home_switch(self):
        for shade, position in enumerate((0, 0, 10, 132, 360, 530, 0, 0)):
            events, _, data = simulate(core.color_sorter(), inputs={1: (16, [100, 100]),
                                       3: (29, [shade])}, buttons=[2], motor_types={0: 8, 3: 7})
            self.assertEqual(data.rows[0][2], shade)
            expected = [(8, 20, position), (1, 20, 180), (1, -20, 180), (8, -20, position)]
            self.assertEqual(moves(events), expected if position else [])
        for home, key in ((0, 2), (100, 0)):
            events, _, _ = simulate(core.color_sorter(), inputs={1: (16, [home]), 3: (29, [5])},
                                    buttons=[key])
            self.assertFalse(moves(events))

    def test_belt_stall_cancels_feeder_and_releases_both(self):
        events, status, data = simulate(core.color_sorter(), inputs={1: (16, [100]), 3: (29, [4])},
                                         buttons=[2], counts=lambda i, t: 0)
        self.assertEqual(status[2:], [4, Result.NO_ROTATION])
        self.assertEqual(moves(events), [(8, 20, 360)])
        self.assertIn(("stop", 0, 9, 0), events)
        self.assertFalse(data.complete)

    def test_arm_checks_home_and_returns_from_either_side(self):
        for home, light, buttons in [(0, 60, (5, 0)), (100, 31, (5, 0)),
                                     (100, 60, (0, 0)), (100, 60, (5, 4))]:
            events, _, _ = simulate(core.robot_arm(), inputs={1: (16, [home]), 3: (29, [light])},
                                    buttons=buttons)
            self.assertEqual(moves(events), [])
        for keys, expected in (((5, 0), [-480, 180, 300]), ((0, 4), [-120, -180, 300])):
            events, _, _ = simulate(core.robot_arm(), inputs={1: (16, [100, 100]),
                                     3: (29, [32, 32, 32])}, buttons=keys)
            path = [(mask, n if speed > 0 else -n) for mask, speed, n in moves(events)]
            self.assertEqual([n for mask, n in path if mask == 4], expected)
            for port in (1, 2, 4):
                self.assertEqual(sum(n for mask, n in path if port == mask), 0)
            self.assertIn(("show", "Returned", 0), events)
        events, _, _ = simulate(core.robot_arm(), inputs={1: (16, [100]), 3: (29, [50, 15])},
                                buttons=[5, 0])
        self.assertEqual(len(moves(events)), 4)
        self.assertIn(("show", "Check elbow", 0), events)

    def test_puppy_one_response_per_gesture(self):
        self.assertEqual(moves(replay("puppy").events),
                         [(9, -15, 25), (9, 15, 25), (4, 20, 360), (4, -20, 360)])
        robot = Puppy()
        robot.nod()
        self.assertEqual(robot.motor_mask, 4)
        self.assertFalse(moves(simulate(core.puppy(), inputs={1: (16, [0]*10), 4: (29, [0]*10)})[0]))

    def test_gyro_boy_remains_passive_on_obstacle_and_no_echo(self):
        run = replay("gyro-boy")
        self.assertEqual(core.gyro_boy().motor_mask, 0)
        self.assertFalse(any(e[0] in ("sync", "step_sync", "time", "step", "stop") for e in run.events))
        self.assertEqual(run.data.columns, ("elapsed_ms", "rate", "color", "mm", "key"))
        self.assertEqual([row[-1] for row in run.data.rows], [0, 5, 5, 7, 6, 8, 5, 8, 8, 0, 0, 0])

    def test_hammer_and_driving_base(self):
        self.assertEqual(moves(replay("hammer", keys=[9, 9, 0]).events), [(1, 20, 45), (1, -20, 45)])
        self.assertEqual([m[0] for m in moves(replay("driving-base").events)], [6, 6, 6])
