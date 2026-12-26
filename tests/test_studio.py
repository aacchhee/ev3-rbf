"""Exercise all standard block families offline, without any brick connection."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from lesson import lesson
from robot import Robot
from studio import Lesson, from_python
from studio.api import CHIME, request_json
from studio.catalog import BLOCKS, GROUPS
from studio.compiler import NeedsHost, record
from studio.language import node
from studio.typegen import hints

ROOT = Path(__file__).resolve().parents[1]


def project(source):
    return Lesson(from_python(source))


def demo(op):
    spec = BLOCKS[op]
    args = [x[0] if isinstance(x, list) else x[1:] if isinstance(x, str) and x.startswith("@") else x
            for x in spec["args"].values()]
    kind = spec["kind"]
    body = [node("led", "green")] if kind in ("loop", "branch", "hat") else None
    block = node(op, *args, body=body, otherwise=[node("clear")] if kind == "branch" else None)
    if op == "return":
        return [node("start", body=[node("set", "out", node("result", "greet", ""))]),
                node("define", "greet", "", body=[block])]
    if op == "result":
        return [node("start", body=[node("append", 7, "scores"), node("set", "out", block)]),
                node("define", "greet", "value", body=[node("return", node("variable", "value"))])]
    if kind == "hat":
        if op == "receive":
            return [node("start", body=[node("broadcast", "go")]), block]
        return [block]
    if kind in ("value", "bool"):
        block = node("set", "out", block)
    start = node("start", body=[node("append", 7, "scores"), block])
    if op == "call":
        return [start, node("define", "greet", "value", body=[node("led", "green")])]
    return [start]


class Lessons(unittest.TestCase):
    def test_palette_round_trip_and_simulation(self):
        self.assertEqual(set(GROUPS), {"Motors", "Movement", "Events", "Control", "Sensors",
                                       "Display", "Sound", "Operators", "Variables", "My Blocks"})
        self.assertGreaterEqual(len(BLOCKS), 118)
        for op in BLOCKS:
            with self.subTest(op=op):
                before = Lesson(demo(op))
                source = before.python()
                compile(source, "my_lesson.py", "exec")
                after = project(source)
                self.assertEqual(before.program, after.program)
                inputs = dict(touch1=1, color3=5, angle2=30, button0=2)
                trace = before.simulate(inputs, seconds=2, seed=0)
                self.assertEqual(after.simulate(inputs, seconds=2, seed=0), trace)
                json.dumps(trace, allow_nan=False)
                if op.startswith("when") or op == "receive":
                    self.assertEqual(trace["led"], "green")

    def test_static_hints_are_current(self):
        self.assertEqual((ROOT/"studio/hints.py").read_text(encoding="utf-8"), hints())

    def test_exported_file_and_module_run_safely_from_another_directory(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/"my_lesson.py"
            path.write_text(Lesson(CHIME).python(), encoding="utf-8")
            env = dict(os.environ, PYTHONPATH=str(ROOT))
            for command in ([path.name], ["-m", "studio", path.name]):
                proc = subprocess.run([sys.executable, *command], cwd=folder, env=env,
                                      capture_output=True, text=True, timeout=30)
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertEqual(json.loads(proc.stdout), Lesson(CHIME).simulate())
            subprocess.run([sys.executable, "-m", "studio", path.name, "--save", "file.rbf"],
                           cwd=folder, env=env, check=True, timeout=30)
            self.assertEqual((Path(folder)/"file.rbf").read_bytes(), lesson().compile())

    def test_never_execute_unrecognised_text(self):
        for source in ("import os", "robot.__dict__.clear()", "while True:\n    input(3)",
                       "@eval\ndef lesson(robot):\n    pass", "robot.wait(__import__('time'))",
                       "x = robot.wait(0.1)", "robot.led('purple')", "robot.beep(1e309,1)",
                       "robot.beep(100,1)\nraise RuntimeError", "if True:\n    pass\nelse:\n    input(1)"):
            with self.subTest(source=source):
                with self.assertRaises(ValueError):
                    project(source)
                self.assertIn("error", json.loads(request_json(json.dumps(dict(method="simulate", source=source)))))

    def test_chime_image_and_time(self):
        chime = Lesson(CHIME)
        self.assertEqual(chime.compile(), lesson().compile())
        result = chime.simulate()
        self.assertEqual(result["seconds"], .5)
        self.assertEqual(result["events"], [[0, "tone", 523, .15, 20], [.25, "tone", 784, .25, 20]])

    def test_turn_matches_existing_library(self):
        for turn in (-200, -100, -50, 0, 50, 100, 200):
            with self.subTest(turn=turn):
                original = Robot()
                original.drive(2, speed=30, turn=turn)
                candidate = project(f"robot.drive(2, speed=30, turn={turn})")
                self.assertEqual(candidate.compile(), original.compile())
                self.assertEqual(project(candidate.python()).compile(), original.compile())
                angles = candidate.simulate()["angles"]
                self.assertEqual(angles["B"], 600 * (1 - max(turn, 0) / 100))
                self.assertEqual(angles["C"], 600 * (1 + min(turn, 0) / 100))

    def test_sensors_use_checked_compiler(self):
        for test, check in [
            ("robot.color_is(3,'blue')", "robot.color(3) == 2"),
            ("robot.distance_is(4, '<', 15, 'cm')", "robot.distance_mm(4) < 150"),
            ("robot.button_is('center', 'released')", "not robot.button(2)"),
            ("robot.angle_is(2, '>', 10)", "robot.angle(2) > 10"),
            ("robot.light_is(3, '<', 40)", "robot.reflection(3) < 40"),
        ]:
            obj = project(f"if {test}:\n    robot.sound('click')")
            self.assertIn(check, obj.robot().steps()[0])

    def test_the_recorder_never_silently_skips_a_block(self):
        for op in ("when_touch", "forever", "wait_color", "items", "call", "start_tank"):
            with self.assertRaises(NeedsHost):
                record(demo(op))

    def test_wheels_motor_feedback_and_cleanup(self):
        out = project("""
robot.wheels('D', 'A')
robot.move_brake('float')
robot.start_tank(20, -30)
robot.wait(0.5)
initial = robot.degrees('A')
robot.reset_degrees('A')
robot.wait(0.25)
velocity = robot.speed('D')
later = robot.degrees('A')
""").simulate()
        self.assertEqual(out["variables"], dict(initial=-150, velocity=20, later=-75))
        self.assertEqual(out["angles"], dict(A=-225, B=0, C=0, D=150))
        self.assertEqual(out["events"][-2:], [[.75, "stop", "D", "float"], [.75, "stop", "A", "float"]])

    def test_sensor_timelines_and_state(self):
        out = project("""
robot.calibrate(3, 'minimum')
robot.reset_angle(2)
robot.wait_touch(1, 'pressed')
light = robot.reflection(3)
robot.wait_distance(4, '<', 10, 'cm')
robot.wait_angle(2, '>', 15)
robot.wait_button('center','pressed')
angle = robot.angle(2)
robot.reset_timer()
robot.wait(0.25)
t = robot.timer()
""").simulate(dict(touch1=[[.1,1]], reflection3=[[0,20],[.1,60]], distance4=[[0,160],[.2,80]],
                   angle2=[[0,100],[.3,120]], button0=[[.4,2]]))
        self.assertEqual(out["variables"], dict(light=50, angle=20, t=.25))
        self.assertEqual(out["seconds"], .65)

    def test_edge_events_messages_custom_inputs_lists(self):
        out = project("""
with robot.when_touch(1,'pressed'):
    robot.broadcast_wait('go')
    done = robot.size('scores')
with robot.receive('go'):
    robot.wait(.1)
    robot.call('score', robot.args(5, 7))
def score(a, b):
    robot.append(a + b, 'scores')
""").simulate(dict(touch1=[[.1,1],[.5,0],[.7,1]]), seconds=1)
        self.assertEqual(out["lists"]["scores"], [12,12])
        self.assertEqual(out["variables"], dict(done=2))
        self.assertFalse(out["complete"])

    def test_lists_loops_and_display(self):
        out = project("""
score = 0
while not (score > 2):
    score += 1
    robot.append(score, 'series')
robot.insert(11, 2, 'series')
robot.delete(1, 'series')
robot.replace(2, 'series', 12)
if robot.size('series') == 3:
    robot.write(robot.join('Item ', robot.item(1, 'series')), 2)
else:
    robot.clear()
""").simulate()
        self.assertEqual(out["lists"], {"series":[11,12,3]})
        self.assertEqual(out["display"], {"0,10":["Item 11","normal"]})

    def test_stops_do_not_leave_active_tasks(self):
        out = project("""
with robot.start():
    robot.wait(.05)
    robot.stop_others()
    robot.led('orange')
    robot.stop('this stack')
    robot.led('red')
with robot.start():
    robot.motor_start_at('A', 50)
    robot.wait(.2)
    robot.led('red')
""").simulate()
        self.assertEqual(out["led"], "orange")
        self.assertEqual(out["angles"]["A"], 25)
        self.assertTrue(out["complete"])

    def test_forever_and_stuck_wait_are_bounded(self):
        for source in ("while True:\n    pass", "robot.wait_touch(1,'pressed')"):
            out = project(source).simulate(seconds=.3)
            self.assertEqual(out["seconds"], .3)
            self.assertFalse(out["complete"])

    def test_stopping_current_stacks_still_allows_future_events(self):
        source = """
with robot.start():
    robot.stop('all stacks')
with robot.when_touch(1, 'pressed'):
    robot.led('green')
"""
        touch = {"touch1": [[.2, 1]]}
        self.assertEqual(project(source).simulate(touch, seconds=.3)["led"], "green")
        self.assertEqual(project(source.replace("all stacks", "exit program"))
                         .simulate(touch, seconds=.3)["led"], "off")
