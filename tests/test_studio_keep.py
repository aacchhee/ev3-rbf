"""Switching between blocks and Python leaves the student's own text alone."""
import json
import random
import unittest

from studio import from_python
from studio.api import respond
from studio.keep import comments, edited, keeps, meaning, unwrap, wrap
from studio.language import HEAD, TAIL, to_python, validate
from tests.test_studio_python import PROGRAMS

EVENTS = """# Three stacks
with robot.start():
    while True:
        robot.led("green")

        robot.wait(0.5)   # half a second
        robot.led("red")

with robot.when_touch(1, "pressed"):
    robot.beep(1000, 1)

with robot.when_distance(4, "<", 15, "cm"):
    robot.image("smile")
"""
SIDES = """import math

def side(cm, speed):  # one side
    '''Drive.'''
    robot.drive(cm/10, speed=speed)


score = 0
for i in range(4):
    side(30, 25)
    score += 1
    if score > 2:
        robot.beep(500, .1)
    elif score == 2:
        # two
        robot.led("red")
    else:
        robot.led('green')
print("done",
      score)
"""
WHOLE = HEAD.replace(": ClassroomRobot", "") + """    robot.volume(20)

    robot.beep(330, .15)  # low
""" + TAIL
BEEP = {"op": "beep", "args": [700, 0.1]}


def change(source, edit):
    program = json.loads(json.dumps(from_python(source)))
    edit(program)
    return program, edited(program, source)


def bodies(blocks):
    for block in blocks:
        for field in ("body", "otherwise"):
            if field in block:
                yield block[field]
                yield from bodies(block[field])


class OwnText(unittest.TestCase):
    def test_an_unchanged_program_keeps_every_character(self):
        for source in (EVENTS, SIDES, WHOLE, "robot.beep(500, 1.0)"):
            self.assertTrue(keeps(source))
            self.assertEqual(edited(from_python(source), source), source)
            self.assertEqual(respond(dict(method="convert", source=source))["source"], source)

    def test_only_the_changed_line_is_new(self):
        _, text = change(EVENTS, lambda p: p[1]["body"][0]["args"].__setitem__(0, 800))
        self.assertEqual(text, EVENTS.replace("1000", "800"))
        _, text = change(EVENTS, lambda p: p[2]["args"].__setitem__(2, 20))
        self.assertEqual(text, EVENTS.replace("15", "20"))
        _, text = change(SIDES, lambda p: p[0]["body"][1]["body"][2]["args"][0]["args"].__setitem__(1, 5))
        self.assertEqual(text, SIDES.replace("score > 2", "score > 5"))
        _, text = change(WHOLE, lambda p: p[0]["body"][1]["args"].__setitem__(0, 440))
        self.assertEqual(text, WHOLE.replace("330, .15", "440, 0.15"))

    def test_new_and_removed_steps(self):
        _, text = change(EVENTS, lambda p: p[0]["body"][0]["body"].insert(1, BEEP))
        self.assertEqual(text, EVENTS.replace('led("green")\n', 'led("green")\n        robot.beep(700, 0.1)\n'))
        _, text = change(EVENTS, lambda p: p[1]["body"].clear())
        self.assertEqual(text, EVENTS.replace("robot.beep(1000, 1)", "pass"))
        _, text = change(EVENTS, lambda p: p.append({"op": "when_touch", "args": [2, "pressed"], "body": [BEEP]}))
        self.assertEqual(text, EVENTS + '\nwith robot.when_touch(2, "pressed"):\n    robot.beep(700, 0.1)\n')

    def test_blocks_give_plain_python_without_a_frame(self):
        start = {"op": "start", "args": [], "body": [BEEP]}
        hop = {"op": "define", "args": ["hop", ""], "body": []}
        self.assertEqual(edited([start], ""), "robot.beep(700, 0.1)\n")
        self.assertEqual(edited([start], "pass"), "robot.beep(700, 0.1)")
        self.assertEqual(edited([start, hop], ""), "def hop():\n    pass\n\n\nrobot.beep(700, 0.1)\n")
        self.assertIn("lesson.run()", to_python([start]))

    def test_any_change_means_the_same_as_the_blocks(self):
        pick = random.Random(7)
        for name, source in {**PROGRAMS, "events": EVENTS, "sides": SIDES, "whole": WHOLE}.items():
            for _ in range(25):
                program = json.loads(json.dumps(from_python(source)))
                body = pick.choice(list(bodies(program)))
                at = pick.randrange(len(body) + 1)
                if pick.random() < .4 and body:
                    del body[at % len(body)]
                else:
                    body.insert(at, BEEP)
                try:
                    validate(program)
                    wanted = meaning(to_python(program))
                except ValueError:
                    continue        # not a program that Python can say
                with self.subTest(name):
                    text = edited(program, source)
                    self.assertEqual(meaning(text), wanted)
                    self.assertEqual(comments(text), comments(source))

    def test_a_saved_file_has_the_frame_and_opens_without_it(self):
        words = 'robot.write("""a\n  b""", 1)\nrobot.wait(1)\n'
        for source in (EVENTS, SIDES, words):
            file = wrap(source)
            self.assertTrue(file.startswith(HEAD) and file.endswith(TAIL))
            self.assertEqual(meaning(file), meaning(source))
            self.assertEqual(unwrap(file), source)
            self.assertEqual(unwrap(file.replace("\n", "\r\n")), source)
        for source in (WHOLE, "robot.beep(", "", "from math import *\nrobot.wait(sqrt(4))\n"):
            self.assertEqual(wrap(source), source)
            self.assertEqual(unwrap(source), source)


if __name__ == "__main__":
    unittest.main()
