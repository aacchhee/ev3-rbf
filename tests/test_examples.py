"""Trace every catalog entry, exercise its decisions, and round-trip the CSV workflow."""

from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from examples import classroom, control, cube
from examples.__main__ import main, replay
from examples.catalog import DEMOS, STICKERS
from outcomes import Result
from tests.test_devices import simulate


class Examples(unittest.TestCase):
    @patch("ev3_dc.FileSystem", side_effect=AssertionError("unexpected EV3 connection"))
    def test_offline_inventory_and_completion(self, connection):
        files = [d.source for d in DEMOS.values()]
        self.assertEqual(len(set(s for s in files if s.startswith(("robots/", "platform/")))), 27)
        self.assertEqual(len(set(s for s in files if s.startswith("utils/"))), 5)
        for name, demo in DEMOS.items():
            with self.subTest(name=name):
                run = replay(name)
                self.assertEqual(run.image, demo.lesson().compile())
                self.assertNotIn("tone", [event[0] for event in run.events])
                if run.data:
                    self.assertTrue(run.data.complete)
                    self.assertTrue(0 < len(run.data.rows) <= 100)
                if demo.lesson().motor_mask:
                    self.assertIn(("stop", 0, demo.lesson().motor_mask, 0), run.events)
                    self.assertIn("Maximum driving time", run.steps[-1])
        connection.assert_not_called()

    def test_educator_feedback_and_bounds(self):
        self.assertEqual([event[1] for event in replay("color").events if event[0] == "show"],
                         ["Black", "Red", "Green", "White"])
        events = replay("square").events
        self.assertEqual([e[0] for e in events if "sync" in e[0]], ["sync", "step_sync"]*4)
        self.assertEqual([e[3] for e in replay("touch").events if e[0] == "sync"], [10, 10, -10])
        self.assertEqual(replay("gyro-square").data.rows[-1][1:], (-270, -360))
        events, status, log = simulate(classroom.square_gyro(), inputs={2: (32, [7]*17)})
        self.assertEqual(status[-1], Result.LOOP_LIMIT)
        self.assertFalse(log.complete)
        self.assertEqual(sum(e[0] == "sync" for e in events), 17)
        self.assertIn(("stop", 0, 6, 0), events)
        events, _, _ = simulate(classroom.ultrasonic(), inputs={4: (30, [2550])})
        self.assertIn(("show", "No echo", 0), events)
        self.assertFalse(any(e[0] in ("step", "sync") for e in events))

    def test_ir_buttons_and_wiring(self):
        expected = [(25, -100), (-25, -100), (25, 100), (-25, 100),
                    (25, 0), (25, -200), (25, 200), (-25, 0)]
        for name, sign in (("droid", 1), ("web", 1), ("tracker", -1)):
            events = replay(name, keys=range(1, 9)).events
            self.assertEqual([(e[3], e[4]) for e in events if e[0] == "sync"],
                             [(v, sign * turn) for v, turn in expected])
        for name, active in (("ball", [25]), ("spinner", [15, 15]), ("claw", [-20, 20])):
            events = replay(name, keys=(9, 9, 0, 10, 11)).events
            self.assertEqual([e[3] for e in events if e[0] in ("step", "time")], active)
            self.assertFalse(any(e[0] == "sync" for e in events))
        for keys in ([], [-1], [12], [1]*11):
            with self.assertRaises(ValueError):
                replay("web", keys=keys)

    def test_robot_tool_interlocks(self):
        def tool(name, port):
            return [e[3] for e in replay(name).events if e[0] in ("time", "step") and e[2] == port]

        self.assertEqual(tool("gripper", 1), [15, -15, 15, -15])
        self.assertEqual(tool("storm", 1), [-25, 25])
        self.assertEqual(tool("snake", 8), [20, -20])
        self.assertEqual(tool("scorpion", 8), [-20, 20])
        self.assertEqual(tool("dinosaur", 1), [15, -15])
        self.assertEqual(tool("distance-motor", 1), [-30, -30, 30, 30, -30])
        self.assertEqual([e[4] for e in replay("explore").events if e[0] == "sync" and e[4]],
                         [-200, 200])
        self.assertIn(("show", "Bumper", 0), replay("explorer-remote").events)

    def test_screen_button_and_light_examples(self):
        self.assertIn(("show", "Touch", 0, 1), replay("menu").events)
        self.assertEqual([e[2] for e in replay("fonts").events if e[0] == "show"], list(range(4)))
        self.assertEqual([e[1] for e in replay("leds").events if e[0] == "led"][:9], [1, 3, 2]*3)
        self.assertEqual(replay("brake").events[0], ("stop", 0, 15, 1))
        self.assertEqual(replay("hold").events.count(("time", 0, 1, 20, 0, 150, 0, 1)), 2)
        self.assertEqual(len(replay("guitar").data.rows), 10)

    def test_offline_cli_build_and_overwrite_protection(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp, "local.rbf")
            args = ["examples", "jog", "--port", "D", "--degrees", "-90", "--build", str(path)]
            with patch("sys.argv", args), redirect_stdout(StringIO()), redirect_stderr(StringIO()):
                main()
                self.assertEqual(path.read_bytes(), classroom.jog("D", -90).compile())
                path.write_bytes(b"old")
                with self.assertRaises(SystemExit):
                    main()
                self.assertEqual(path.read_bytes(), b"old")


class Companions(unittest.TestCase):
    def test_control_scenarios_and_fall_limit(self):
        rows = control.balance([1], pattern=True)
        self.assertEqual(len(rows), 24)
        self.assertGreater(rows[5][-1], 90)
        self.assertAlmostEqual(rows[11][-1], 0)
        self.assertGreater(rows[17][-2], rows[11][-2])
        self.assertLess(rows[-1][-2], rows[17][-2])
        self.assertLess(abs(rows[-1][2]), 1)
        with self.assertRaisesRegex(ValueError, "fall"):
            control.balance([0], initial_tilt=40)
        scores = control.tune()
        self.assertEqual(len(scores), 385)
        self.assertLess(scores[0][0], scores[-1][0])
        self.assertEqual(len(replay("tune").data.rows), 30)
        data = replay("heading").data
        self.assertGreater(data.rows[1][-1], 0)
        self.assertLess(data.rows[3][-1], 0)

    def test_cube_permutations_and_solution(self):
        state = cube.apply(cube.SOLVED, ["R"])
        self.assertEqual(state, "UUFUUFUUFRRRRRRRRRFFDFFDFFDDDBDDBDDBLLLLLLLLLUBBUBBUBB")
        turns = cube.solve(STICKERS)
        self.assertEqual(cube.apply(STICKERS, turns), cube.SOLVED)
        self.assertEqual(len(tuple(cube.plan(cube.MOVES))), 18)
        for face in cube.FACES:
            self.assertEqual(cube.apply(STICKERS, [face]*4), STICKERS)
            self.assertEqual(cube.apply(STICKERS, [face, face+"'"]), STICKERS)
        with self.assertRaises(ValueError):
            cube.solve("U"*54)

    def test_scan_and_white_csv_round_trip(self):
        with TemporaryDirectory() as tmp:
            scan, white = Path(tmp, "scan.csv"), Path(tmp, "white.csv")
            for name, path in (("white", white), ("cube", scan)):
                with patch("sys.argv", ["examples", name, "--csv", str(path)]), redirect_stdout(StringIO()):
                    main()
            self.assertEqual(cube.classify(scan, white), STICKERS)
            args = ["examples", "cube", "--scan", str(scan), "--white", str(white)]
            with patch("sys.argv", args), redirect_stdout(StringIO()) as out:
                main()
                self.assertIn("motor degrees", out.getvalue())
            original = scan.read_text()
            scan.write_text(original.replace("800,800,800", "700,55,65"))
            with self.assertRaisesRegex(ValueError, "ambiguous"):
                cube.classify(scan, white)
            scan.write_text(original.splitlines()[0])
            with self.assertRaises(ValueError):
                cube.classify(scan, white)
