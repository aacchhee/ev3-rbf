"""Explain mistakes in place: a code with texts, the true line and the true block."""

import re
import unittest
from pathlib import Path
from unittest.mock import patch

from studio import Lesson
from studio.api import respond
from studio.catalog import BLOCKS
from studio.language import from_python, node
from studio.problems import find

LOCALES = Path(__file__).parents[1] / "studio" / "locales"
TEXTS = {p.stem: set(re.findall(r"^  p([A-Z]\w*?)(?:Try)?:", p.read_text("utf-8"), re.M))
         for p in LOCALES.glob("*.yml")}

# Source, then the expected line and code of each problem.
MISTAKES = [
    ("if robot.pressed(1)\n    robot.wait(1)", (1, "Colon")),
    ("if robot.pressed(1):\n    robot.wait(1)\nelse\n    robot.wait(2)", (3, "Colon")),
    ("if x = 3:\n    robot.wait(1)", (1, "Equals")),
    ("robot.wait(1\nrobot.wait(2)", (1, "Bracket")),
    ("robot.led('green\")", (1, "Quote")),
    ("robot.led(green)", (1, "Quotes")),
    ("robot.led('grene')", (1, "Typo")),
    ("if robot.pressed(1):\nrobot.wait(1)", (2, "Inside")),
    ("robot.wait(1)\n  robot.wait(2)", (2, "Indent")),
    ("robot.beep(440 0.2)", (1, "Comma")),
    ("robot.wait(1)\n// note", (2, "Comment")),
    ("if robot.pressed(1) && robot.pressed(2):\n    robot.wait(1)", (1, "Symbols")),
    ("If robot.pressed(1):\n    robot.wait(1)", (1, "KeywordCase")),
    ("while true:\n    robot.wait(1)", (1, "KeywordCase")),
    ("if robot.pressed(1):\n    robot.wait(1)\nelse if robot.pressed(2):\n    robot.wait(1)", (3, "ElseIf")),
    ("else:\n    robot.wait(1)", (1, "ElseAlone")),
    ("if robot.pressed(1) then:\n    robot.wait(1)", (1, "Then")),
    ("repeat(3):\n    robot.wait(1)", (1, "Repeat")),
    ("x++", (1, "PlusPlus")),
    ("print 'hi'", (1, "Print")), ("print('hi')", (1, "Print")),
    ("1x = 3", (1, "NameNumber")), ("my speed = 3", (1, "NameSpace")), ("class = 3", (1, "NameTaken")),
    ("3 = x", (1, "AssignLeft")), ("x =", (1, "Unfinished")), ("x = 08", (1, "Zero")),
    ("robot.write(“Hi”, 1)", (1, "SmartQuote")), ("robot.wait（1）", (1, "Char")), ("hello world", (1, "Syntax")),
    ("import time\ntime.sleep(1)", (1, "Import"), (2, "Sleep")),
    ("robot.wiat(1)", (1, "Typo")), ("Robot.wait(1)", (1, "Typo")), ("wait(1)", (1, "NeedRobot")),
    ("robot.wait", (1, "NeedCall")), ("robot.wait()", (1, "Inputs")), ("robot.wait(1,5)", (1, "DecimalComma")),
    ("robot.fly()", (1, "Method")), ("go()", (1, "Unknown")), ("robot.pressed(1)", (1, "UseValue")),
    ("robot.wait('1')", (1, "NumberText")), ("x == 3", (1, "NoEffect")), ("x = input()", (1, "Input")),
    ("robot.move('up', 1, 'seconds')", (1, "Option")), ("x = [1, 2]", (1, "List")),
    ("x = 1\nif 1 < x < 3:\n    robot.wait(1)", (2, "Between")), ("x, y = 1, 2", (1, "OneName")),
    ("return 3", (1, "Return")), ("while robot.pressed(1):\n    break", (2, "Break")),
    ("for _ in range(1, 4):\n    robot.wait(1)", (1, "For")),
    ("robot.beep(100, .2)", (1, "Tone")), ("robot.wait(4000)", (1, "Range")), ("robot.wait(x)", (1, "Unset")),
    ("if x > 3:\n    robot.wait(1)", (1, "Unset")), ("robot.beep(440.5, 1)", (1, "Whole")),
    ("for _ in range(1.5):\n    robot.wait(1)", (1, "Whole")), ("x = 5 / 0", (1, "NoAnswer")),
    ("x = 1\nx = 'a'\nrobot.wait(1)", (2, "Mixed")), ("x = 'a'\nif x > 'b':\n    robot.wait(1)", (2, "TextCompare")),
    ("x = 'a' + 1", (1, "NotNumber")), ("x = robot.random(5, 1)", (1, "Order")),
    ("def go():\n    robot.call('go')\nwith robot.start():\n    robot.call('go')", (2, "SelfCall")),
    ("robot.call('jump')", (1, "NoBlock")),
    ("if robot.pressed(5):\n    robot.wait(1)", (1, "Port")),
    ("robot.move_speed(0)\nrobot.move('forward', 1, 'seconds')", (2, "Speed")),
]


class ProblemTest(unittest.TestCase):
    def test_common_mistakes_have_a_code_and_the_true_line(self):
        for source, *expected in MISTAKES:
            with self.subTest(source):
                found = find({"source": source})
                self.assertEqual([(p["line"], p["code"]) for p in found], expected)
                for texts in TEXTS.values():
                    self.assertIn(found[0]["code"], texts)

    def test_every_code_is_explained_in_every_language(self):
        source = (LOCALES.parent / "problems.py").read_text("utf-8")
        codes = set(re.findall(r'(?:return|entry\(\()\s*\(?"([A-Z][A-Za-z]+)"|", "([A-Z][A-Za-z]+)"\)', source))
        codes = {a or b for a, b in codes} | {"Print", "Input", "Statement", "Step"}
        self.assertGreater(len(codes), 45)
        for language, texts in TEXTS.items():
            self.assertEqual(codes - texts, set(), language)

    def test_independent_problems_are_listed_together(self):
        source = "x = 1\nprint(x)\nrobot.wait(4000)\nrobot.wait(1)\nrobot.beep(100, 1)\nrobot.led('grene')"
        self.assertEqual([p["line"] for p in find({"source": source})], [2, 3, 5, 6])
        # Nothing after the first syntax error can be read reliably.
        self.assertEqual(len(find({"source": "if x\n    y\nif z\n    w"})), 1)

    def test_a_block_problem_leads_to_the_block(self):
        program = from_python("robot.led('red')\nif robot.pressed(1):\n    robot.wait(1)\n"
                              "else:\n    robot.wait(1)\n    robot.wait(4000)")
        problem, = find({"program": list(program)})
        self.assertEqual((problem["code"], problem["path"]), ("Range", [0, "body", 1, "otherwise", 1]))

    def test_every_block_compiles_or_has_an_explanation(self):
        for op, spec in BLOCKS.items():
            args = [v[0] if isinstance(v, list) else v[1:] if str(v).startswith("@") else v
                    for v in spec["args"].values()]
            wait, kind = node("wait", 1), spec["kind"]
            body = [wait] if kind in ("hat", "loop", "branch") else None
            block = node(op, *args, body=body, otherwise=[wait] if kind == "branch" else None)
            if kind == "value":
                block = node("set", "x", block)
            if kind == "bool":
                block = node("if", block, body=[wait])
            program = [block] if kind == "hat" else [node("start", body=[block])]
            if op == "call":
                program.append(node("define", args[0], "", body=[wait]))
            with self.subTest(op):
                try:
                    found = find({"program": program})
                except ValueError as error:
                    self.assertIn(op, ("args", "call"), error)
                    continue
                for problem in found:
                    self.assertNotEqual(problem["code"], "Step", problem)
                    self.assertIn(problem["code"], TEXTS["en"])

    def test_a_step_that_stops_the_simulation_is_named(self):
        for source, line, code in [
                ("robot.wait(1)\nrobot.delete(1, 'a')", 2, "ListItem"),
                ("x = 0\nrobot.write(1 / x, 1)", 2, "NoAnswer"),
                ("for _ in range(2):\n    robot.beep(100, 1)", 2, "Range")]:
            with self.subTest(source):
                problem = respond({"method": "simulate", "source": source})["problem"]
                self.assertEqual((problem["line"], problem["code"]), (line, code))
        # A block the virtual brick has not learned yet is refused by name.
        with patch("studio.machine.SENSORS", set()):
            problem = respond({"method": "simulate", "source": "x = robot.distance(4, 'cm')"})["problem"]
        self.assertEqual((problem["code"], problem["params"]["op"]), ("Virtual", "distance"))
        for texts in TEXTS.values():
            self.assertLessEqual({"Virtual", "ListItem", "Endless"}, texts)

    def test_an_unchanged_program_is_compiled_once(self):
        with patch("studio.Lesson.robot", autospec=True, side_effect=Lesson.robot) as build:
            for tone in (611, 611, 612):
                respond({"method": "compile", "source": f"robot.beep({tone}, 1)"})
        self.assertEqual(build.call_count, 2)

    def test_an_empty_lesson_is_no_mistake_until_it_is_sent(self):
        self.assertEqual(respond({"method": "check", "source": "pass"})["problems"], [])
        self.assertEqual(find({"source": "pass"})[0]["code"], "Empty")

    def test_plain_python_spellings_become_blocks(self):
        for source, same in [("x = 5\nx -= 2", "x = 5\nx += -2"), ("x = 5\nx *= 2", "x = 5\nx = x * 2"),
                             ("for i in range(3):\n    robot.wait(1)", "for _ in range(3):\n    robot.wait(1)"),
                             ("x = 1\nif x >= 3:\n    robot.wait(1)", "x = 1\nif not x < 3:\n    robot.wait(1)")]:
            self.assertEqual(list(from_python(source)), list(from_python(same)))
        with self.assertRaisesRegex(ValueError, "no matching block"):
            from_python("for i in range(3):\n    x = i")


if __name__ == "__main__":
    unittest.main()
