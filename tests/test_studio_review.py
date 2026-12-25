"""Offline regressions for the six findings on PR #22, alongside the UI and emulator tests."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

from outcomes import Result
from studio import Lesson, from_python
from studio.windows import Bridge
from tests.test_devices import simulate
from tests.test_robot import run_both
from vm_trace import trace

ROOT = Path(__file__).resolve().parents[1]
UNTIL = """while not robot.pressed(1):
    robot.wait(0.1)
robot.beep(523, 0.1)
"""


def tones(events):
    return [event for event in events if event[0] == "tone"]


class BrickParity(unittest.TestCase):
    @patch("runner.time.sleep")
    def test_all_buttons_in_simulator_standalone_and_mock_live(self, _sleep):
        # The Classroom button reporter and EV3 opUI_Button use different orders.
        keys = {"left": (1, 5), "center": (2, 2), "right": (3, 4), "up": (4, 1), "down": (5, 3)}
        for requested in keys:
            for state in ("pressed", "released"):
                source = f"if robot.button_is({requested!r}, {state!r}):\n    robot.beep(500, 0.1)"
                lesson = Lesson(from_python(source))
                robot = lesson.robot()
                image = lesson.compile()
                for held, (classroom, firmware) in {**keys, "none": (0, 0)}.items():
                    with self.subTest(requested=requested, state=state, held=held):
                        expected = (requested == held) == (state == "pressed")
                        preview = lesson.simulate({"button0": classroom})
                        event = Lesson(from_python(
                            f"with robot.when_button({requested!r}, {state!r}):\n    robot.led('green')"))
                        wait = Lesson(from_python(
                            f"robot.wait_button({requested!r}, {state!r})\nbutton = robot.button()"))
                        self.assertEqual(event.simulate({"button0": classroom}, seconds=.05)["led"],
                                         "green" if expected else "off")
                        self.assertEqual(wait.simulate({"button0": classroom}, seconds=.05)["variables"],
                                         {"button": classroom} if expected else {})
                        saved, fs = run_both(robot, buttons=[firmware])
                        sent = fs.write_file.call_args.args[1]
                        self.assertEqual(sent, image)
                        live = trace(sent, mask=0, buttons=[firmware])
                        self.assertEqual((bool(preview["events"]), bool(tones(saved)), bool(tones(live))),
                                         (expected, expected, expected))

    def test_until_limit_and_last_condition_check(self):
        lesson = Lesson(from_python(UNTIL))
        robot = lesson.robot()
        for count in (0, 99, 100, 101, 127, 128, 150, 256, 499, 500):
            with self.subTest(success_after=count):
                events, status, _ = simulate(robot, samples=[0]*count + [100])
                self.assertNotEqual(status[-1], Result.LOOP_LIMIT)
                self.assertEqual(tones(events)[-1][2], 523)
                preview = lesson.simulate({"touch1": [[count/10, 1]]}, seconds=60)
                self.assertEqual(preview["events"], [[count/10, "tone", 523, .1, 100]])
        _, status, _ = simulate(robot, samples=[0]*501)
        self.assertEqual(status[-1], Result.LOOP_LIMIT)
        for press in (50.1, 55, 60):
            with self.subTest(too_late=press):
                with self.assertRaisesRegex(ValueError, "500"):
                    lesson.simulate({"touch1": [[press, 1]]}, seconds=60)


class StudentFiles(unittest.TestCase):
    def test_windows_rejects_long_files_without_returning_a_prefix(self):
        api = Bridge()
        api._window = Mock()
        with tempfile.TemporaryDirectory() as folder, patch.dict("sys.modules", webview=Mock()):
            path = Path(folder)/"student.py"
            api._window.create_file_dialog.return_value = [str(path)]
            for size in (40000, 40001, 49063):
                with self.subTest(size=size):
                    tail = "\nrobot.wait(1)\n"
                    text = "#" + "å"*(size-1-len(tail)) + tail
                    path.write_bytes(text.encode("utf-8"))
                    result = json.loads(api.request('{"method":"open"}'))
                    if size == 40000:
                        self.assertTrue(result.get("source") == text)
                    else:
                        self.assertTrue("error" in result and "source" not in result,
                                        f"returned {len(result.get('source', ''))} characters")
                    self.assertTrue(path.read_bytes() == text.encode("utf-8"))

    def test_module_command_reads_data_without_importing_neighbors(self):
        # Also exercise the legacy invocation in an environment with the package on PYTHONPATH.
        for name in ("random", "robot", "logic", "motion", "sensors"):
            with self.subTest(module=name), tempfile.TemporaryDirectory() as folder:
                path = Path(folder)
                marker = path/"imported"
                (path/f"{name}.py").write_text("with open('imported', 'w') as f: f.write('yes')\n",
                                              encoding="utf-8")
                (path/"lesson.py").write_text("robot.beep(523, 0.15)\n", encoding="utf-8")
                cmd = [sys.executable, "-m", "studio", "lesson.py"]
                if name != "random":
                    cmd.extend(["--save", "student.rbf"])
                run = subprocess.run(cmd, cwd=path, env=dict(os.environ, PYTHONPATH=str(ROOT)),
                                     timeout=30, capture_output=True, text=True)
                self.assertFalse(marker.exists(), f"{name}.py was imported")
                self.assertEqual(run.returncode, 0, run.stderr)
                if name != "random":
                    self.assertTrue((path/"student.rbf").read_bytes().startswith(b"LEGO"))

    def test_vscode_launch_is_isolated_from_lesson_folder(self):
        config = json.loads((ROOT/".vscode/launch.json").read_text(encoding="utf-8"))["configurations"][0]
        self.assertIn("-I", config.get("pythonArgs", []))
        # debugpy puts its working directory back on sys.path for -m.
        self.assertEqual(config.get("cwd"), "${workspaceFolder}/.vscode")
