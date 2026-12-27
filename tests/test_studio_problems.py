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
    ("print 'hi'", (1, "Print")),
    ("1x = 3", (1, "NameNumber")), ("my speed = 3", (1, "NameSpace")), ("class = 3", (1, "NameTaken")),
    ("3 = x", (1, "AssignLeft")), ("x =", (1, "Unfinished")), ("x = 08", (1, "Zero")),
    ("robot.write(“Hi”, 1)", (1, "SmartQuote")), ("robot.wait（1）", (1, "Char")), ("hello world", (1, "Syntax")),
    ("import turtle\nturtle.forward(1)", (1, "Import")), ("time.sleep(1)", (1, "NeedImport")),
    ("sleep(1)", (1, "NeedFrom")), ("import tim", (1, "Typo")), ("import math\nx = math.sqr(4)", (2, "Typo")),
    ("robot.wait(1)\nx = robot.distance(4) => 10", (2, "Compare")), ("robot.forward(1)", (1, "Typo")),
    ("robot.wiat(1)", (1, "Typo")), ("Robot.wait(1)", (1, "Typo")), ("wait(1)", (1, "NeedRobot")),
    ("robot.wait", (1, "NeedCall")), ("robot.wait()", (1, "Inputs")), ("robot.wait(1,5)", (1, "DecimalComma")),
    ("robot.fly()", (1, "Method")), ("go()", (1, "Unknown")), ("robot.pressed(1)", (1, "UseValue")),
    ("robot.wait('1')", (1, "NumberText")), ("x == 3", (1, "NoEffect")), ("x = input()", (1, "Input")),
    ("robot.move('up', 1, 'seconds')", (1, "Option")), ("x = [[1, 2], [3]]", (1, "ListNested")),
    ("x = {'a': 1}\nrobot.wait(x['a'])", (1, "Absent")), ("class Car:\n    pass\nc = Car()", (1, "Absent")),
    ("x = [1]\ny = x", (2, "ListCopy")), ("x = [1]\nx = x.append(2)", (2, "ListInPlace")),
    ("x = [1]\nx.sort(key=len)", (2, "SortKey")), ("x = ['b', 'a']\nx.sort()", (2, "SortText")),
    ("x = 'abc'\ny = x[0]", (2, "TextPart")), ("x = 'abc'\ny = x.upper()", (2, "TextMethod")),
    ("x = None", (1, "NoneValue")), ("x = 1,5", (1, "DecimalComma")), ("x = 5\nx()", (2, "NotFunction")),
    ("x = 1\ny = f'{x:,}'", (2, "Format")), ("x = 'a %d' % 3", (1, "OldFormat")),
    ("x = '5'\ny = int(x)", (2, "ConvertText")), ("SPEED = 200\nrobot.start_drive(0, SPEED)", (2, "Speed")),
    ("def go():\n    robot.wait(1)", (1, "NeverCalled")), ("def go():\n    robot.wait(1)\nx = go()", (3, "NoReturn")),
    ("n = 0\ndef go():\n    n += 1\ngo()", (3, "Global")), ("def go(a):\n    robot.wait(a)\ngo()", (3, "Inputs")),
    ("def go():\n    robot.wait(1)\ndef go():\n    robot.wait(2)\ngo()", (3, "Twice")),
    ("def go():\n    return 1, 2\nx = go()", (3, "ReturnMany")),
    ("def go(a):\n    if a:\n        return 1\n    return [2]\nx = go(1)", (3, "ReturnOne")),
    ("if robot.pressed(1):\n    def go():\n        robot.wait(1)", (2, "Nested")),
    ("robot.when_touch(1, 'pressed')", (1, "NeedWith")), ("robot.drive(1, turn=300)", (1, "Turn")),
    ("x = 1\nrobot.motor_stop(x)", (2, "Option")), ("x = robot.color(3)\nif x == 'pink':\n    pass", (2, "Option")),
    ("x = 5\nif x == 'a':\n    robot.wait(1)", (2, "TextNumber")), ("break", (1, "Break")),
    ("x = 3 if robot.pressed(1) else 'a'", (1, "MixedChoice")), ("for i in range(0, 9, 0):\n    pass", (1, "RangeStep")),
    ("for i in 5:\n    pass", (1, "For")), ("x = [1, 2]\ny = x[0:2:2]", (2, "Slice")),
    ("def f():\n    return 1\nif 1 < f() < 3:\n    robot.wait(1)", (3, "Between")), ("x, y = 1, 2, 3", (1, "OneName")),
    ("return 3", (1, "Return")),
    ("robot.beep(100, .2)", (1, "Tone")), ("robot.wait(4000)", (1, "Range")), ("robot.wait(x)", (1, "Unset")),
    ("if x > 3:\n    robot.wait(1)", (1, "Unset")), ("robot.beep(440.5, 1)", (1, "Whole")),
    ("for _ in range(1.5):\n    robot.wait(1)", (1, "Whole")), ("x = 5 / 0", (1, "NoAnswer")),
    ("x = 1\nx = 'a'\nrobot.wait(1)", (2, "Mixed")), ("x = 'a'\nif x > 'b':\n    robot.wait(1)", (2, "TextCompare")),
    ("x = 'a' + 1", (1, "JoinText")), ("x = robot.random(5, 1)", (1, "Order")),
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
        reader = (LOCALES.parent / "reader.py").read_text("utf-8")
        codes = {a or b for a, b in codes} | set(re.findall(r'(?:refuse|Refusal)\([^"\n]*"[^"]*",\s*"([A-Z]\w+)"', reader)) | {"Print", "Input", "Statement", "Step"}
        self.assertGreater(len(codes), 45)
        for language, texts in TEXTS.items():
            self.assertEqual(codes - texts, set(), language)

    def test_independent_problems_are_listed_together(self):
        source = "x = 1\ninput(x)\nrobot.wait(4000)\nrobot.wait(1)\nrobot.beep(100, 1)\nrobot.led('grene')"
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
            if op == "return":
                program = [node("start", body=[node("call", "greet", "")]), node("define", "greet", "", body=[block])]
            if op in ("call", "result"):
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


if __name__ == "__main__":
    unittest.main()
