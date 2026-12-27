"""Lessons with several threads: image layout, refusals, monitoring and simulator rules.

What the bytecode does was checked separately in the EV3 firmware itself. See STUDIO.md.
"""

import json
import struct
import unittest
from unittest.mock import patch

from outcomes import MAGIC, Result
from rbf import IMAGE, THREAD
from studio import Lesson, from_python
from studio.api import respond
from studio.catalog import BLOCKS
from studio.compiler import build, record
from studio.language import node
from studio.native import NativeLesson, slot
from studio.wording import ascii_text, number_text
from tests.test_robot import IDLE, QUIET, RUNNING, STOPPED, fake_brick
from tests.test_studio import demo


def native(source):
    return NativeLesson(from_python(source))


def status(state, port=0, code=0, step=0, magic=MAGIC):
    return state + b"\0\0\0" + bytes([magic, min(step, 255), port, code]) + struct.pack("<H", step)


ENDED = IDLE + bytes(9)
TWO = "with robot.start():\n    robot.wait(1)\nwith robot.start():\n    robot.wait(2)\n"


class Images(unittest.TestCase):
    def layout(self, image):
        magic, size, _, threads, shared = IMAGE.unpack_from(image)
        self.assertEqual((magic, size, shared % 4), (b"LEGO", len(image), 0))
        heads = [THREAD.unpack_from(image, IMAGE.size + i * THREAD.size) for i in range(threads)]
        starts = [h[0] for h in heads] + [size]
        self.assertEqual(starts, sorted(starts))
        for head, end in zip(heads, starts[1:]):
            self.assertEqual(head[1:3], (0, 0))
            self.assertEqual(head[3] % 4, 0)
            self.assertEqual(image[end - 1], 0x0A)      # OBJECT_END closes each thread
        return threads

    def test_every_block_compiles_for_the_brick(self):
        for op in BLOCKS:
            with self.subTest(op):
                program = demo(op)
                if op == "args":
                    program = demo("call")
                    program[0]["body"][1]["args"][1] = node("args", 1, 2)
                    program[1]["args"][1] = "a, b"
                elif op == "variable":
                    program[0]["body"].insert(0, node("set", "score", 1))
                elif op == "define":
                    program.append(node("start", body=[node("call", "greet", 1)]))
                lesson = Lesson(program)
                self.layout(NativeLesson(lesson.program).compile())
                self.assertEqual(lesson.compile(), lesson.compile())

    def test_one_thread_for_each_stack_and_one_for_events(self):
        self.assertEqual(self.layout(native("robot.wait(1)").compile()), 2)
        self.assertEqual(self.layout(native(TWO).compile()), 3)
        self.assertEqual(self.layout(native(TWO + "with robot.when_timer(1):\n    robot.wait(1)").compile()), 5)

    def test_simple_lessons_keep_their_bytes(self):
        program = from_python("x = 1\nfor _ in range(3):\n    robot.move('forward', 1, 'seconds')\n    x += 1\n"
                              "if robot.pressed(1):\n    robot.beep(440, .1)")
        self.assertEqual(build(program).compile(), record(program).compile())
        self.assertFalse(hasattr(build(program), "native"))

    def test_variables_beyond_the_short_encodings(self):
        self.assertEqual([slot(0, n) for n in (31, 32, 127)], [b"\x5f", b"\xc1\x20", b"\xc1\x7f"])
        self.assertEqual([slot(0x20, n) for n in (31, 128, 300)], [b"\x7f", b"\xe2\x80\0", b"\xe2\x2c\x01"])
        source = "\n".join(f"v{i} = {i}.5" for i in range(150)) + "\ntext = 'a'\n"
        self.layout(native(source).compile())

    def test_refusals_name_the_statement(self):
        for source, message, op in [
            ("robot.wait(1)\nrobot.beep(100, 1)", "250 to 10000", "beep"),
            ("x = 1\nx = 'a'", "apart in x", "set"),
            ("robot.motor_at('A', 1, 'seconds', 0)", "nonzero", "motor_at"),
            ("robot.wheels('B', 'B')\nrobot.start_steer(0)", "different", "wheels"),
            ("x = 1 / 0", "no answer", "set"),
            ("def a():\n    robot.call('b')\ndef b():\n    robot.call('a')\nwith robot.start():\n    robot.call('a')",
             "cannot call itself", "call"),
        ]:
            with self.subTest(source), self.assertRaises(ValueError) as caught:
                build(from_python(source))
            self.assertIn(message, str(caught.exception))
            self.assertEqual(caught.exception.block["op"], op)

    def test_calls_that_double_stop_growing(self):
        source = "def a0():\n    robot.wait(1)\n" + "".join(
            f"def a{i}():\n    robot.call('a{i - 1}')\n    robot.call('a{i - 1}')\n" for i in range(1, 30))
        with self.assertRaisesRegex(ValueError, "too large"):
            build(from_python(source + "with robot.start():\n    robot.call('a29')"))


@patch("runner.transfer", lambda brick, name, image: "../prjs/PyRBF/Lesson.rbf")
@patch("runner.time.sleep", lambda _: None)
class Monitor(unittest.TestCase):
    MOVING = "robot.motor_start('B', 'clockwise')\nrobot.wait(1)"

    def test_motion_needs_permission(self):
        brick = fake_brick()
        with self.assertRaises(PermissionError):
            native(self.MOVING).run_live(brick)
        self.assertFalse(brick.mock_calls)

    def test_a_finished_lesson(self):
        idle = IDLE + bytes(2)
        brick = fake_brick(IDLE, idle, RUNNING, status(RUNNING), status(RUNNING, 0, Result.DONE, 2), ENDED, idle)
        self.assertFalse(native(self.MOVING).run_live(brick, allow_motion=True))

    def test_a_fault_names_the_full_step_number(self):
        lesson = native("\n".join(["x = 1.5"] * 300))
        brick = fake_brick(IDLE, IDLE, RUNNING, status(RUNNING, 0, Result.MATH, 299), ENDED)
        with self.assertRaisesRegex(RuntimeError, "step 299: Arithmetic error"):
            lesson.run_live(brick)

    def test_an_endless_lesson_is_left_running(self):
        lesson = native("while True:\n    robot.wait(1)")
        brick = fake_brick(IDLE, IDLE, RUNNING, status(RUNNING), status(RUNNING))
        with patch("runner.time.monotonic", side_effect=[0, 0, 0, 1, 5]):
            self.assertTrue(lesson.run_live(brick))

    def test_back_button_is_no_success(self):
        brick = fake_brick(IDLE, IDLE, RUNNING, status(RUNNING), ENDED)
        with self.assertRaisesRegex(RuntimeError, "Back"):
            native("while True:\n    robot.wait(1)").run_live(brick)

    def test_run_replaces_only_our_own_lesson(self):
        ours = RUNNING + b"\0\0\0" + bytes([MAGIC, 1, 0, 0])
        brick = fake_brick(RUNNING, ours, b"", IDLE + bytes(5), IDLE, RUNNING,
                           status(RUNNING, 0, Result.DONE, 1), ENDED)
        self.assertFalse(native("x = 1.5").run_live(brick))
        brick = fake_brick(RUNNING, RUNNING + bytes(7))
        with self.assertRaisesRegex(RuntimeError, "active"):
            native("x = 1.5").run_live(brick)

    def test_stop(self):
        ours = RUNNING + b"\0\0\0" + bytes([MAGIC, 1, 0, 0])
        self.assertEqual(respond({"method": "stop"}, fake_brick(ours, b"", IDLE + bytes(5))), {"stopped": True})
        self.assertEqual(respond({"method": "stop"}, fake_brick(STOPPED)), {"stopped": False})


class Rules(unittest.TestCase):
    """Behavior that the simulator shares with the brick."""

    def run_lesson(self, source, inputs=None, seconds=5):
        return Lesson(from_python(source)).simulate(inputs, seconds)

    def test_spelling(self):
        self.assertEqual([number_text(x) for x in (3.0, -0.0, -0.5, 1 / 3, True, 1e9)],
                         ["3", "0", "-0.5", "0.333333", "True", "1000000000"])
        self.assertEqual(ascii_text("Blåbær für Привет €"), "Blabaer fuer Privet ?")
        out = self.run_lesson("robot.append(1.5, 'l')\nrobot.append(2, 'l')\na = robot.items('l')\n"
                              "b = robot.join('n', 4 / 2)")
        self.assertEqual((out["variables"]["a"], out["variables"]["b"]), ("[1.5, 2]", "n2"))

    def test_an_event_waits_for_its_own_stack(self):
        out = self.run_lesson("with robot.when_touch(1, 'pressed'):\n    n += 1\n    robot.wait(1)",
                              {"touch1": [[0, 0], [.2, 1], [.4, 0], [.6, 1], [.8, 0], [2, 1]]})
        self.assertEqual(out["variables"]["n"], 2)

    def test_a_repeated_message_restarts_its_receiver(self):
        out = self.run_lesson("with robot.start():\n    robot.broadcast('go')\n    robot.wait(.2)\n"
                              "    robot.broadcast_wait('go')\n    done = 1\n"
                              "with robot.receive('go'):\n    a += 1\n    robot.wait(.5)\n    b += 1")
        self.assertEqual(out["variables"], dict(a=2, b=1, done=1))

    def test_each_motor_turns_the_whole_angle(self):
        out = self.run_lesson("robot.motor_speed('A', 50)\nrobot.motor_speed('D', 25)\n"
                              "robot.motor('AD', 'clockwise', 1, 'rotations')")
        self.assertEqual((out["angles"]["A"], out["angles"]["D"]), (360, 360))

    def test_new_blocks(self):
        out = self.run_lesson("robot.motor_to('A', -90, 30)\nrobot.line(0, 0, 9, 9)\nrobot.pixel(3, 4)\n"
                              "a = robot.remote(4, 1)\nb = robot.remote(4, 2)\nc = robot.rgb('red', 3)\n"
                              "d = robot.proximity(4)\ne = robot.beacon_heading(4)\nf = robot.beacon_distance(4)",
                              {"remote4": 5, "remote_2_4": 7, "rgb_red3": 300, "proximity4": 20,
                               "beacon_heading4": -5, "beacon_distance4": 60})
        self.assertEqual(out["angles"]["A"], -90)
        self.assertEqual(out["display"], {"0,0,9,9": ["", "line"], "3,4,3,4": ["", "line"]})
        self.assertEqual(out["variables"], dict(a=5, b=7, c=300, d=20, e=-5, f=60))
        json.dumps(out)


if __name__ == "__main__":
    unittest.main()
