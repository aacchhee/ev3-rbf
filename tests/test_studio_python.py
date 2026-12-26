"""Programs as students write them, compared with what Python itself does."""

import io
import math
from contextlib import redirect_stdout
from unittest import TestCase

from studio import Lesson, from_python, to_python
from studio.api import respond

PROGRAMS = {
    "fizzbuzz": """
total = 0
for i in range(1, 21):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 5 == 0:
        print("Buzz")
    elif i % 3 == 0:
        continue
    else:
        total += i
    if i == 17:
        break
""",
    "functions": """
def area(w, h=2):
    a = w * h
    return a
def big(x):
    if x > 10:
        return True
    return False
def name(n):
    if n == 1:
        return "one"
    return f"no {n}"
a = 5
r = a + area(3) * area(h=4, w=2)
b = 0
if big(r) and not big(a):
    b = 1
s = name(1) + ", " + name(2)
""",
    "names in functions": """
x = 5
def f():
    x = 1
    x += 1
    return x
def g():
    global x
    x = x + 10
y = f() + x
g()
""",
    "several values": """
def ends(numbers):
    return min(numbers), max(numbers)
def doubled(numbers):
    return [2 * n for n in numbers]
low, high = ends([4, 1, 7])
twice = doubled([1, 2, 3])
total = sum(twice)
""",
    "lists": """
xs = [3, 1, 4, 1, 5]
s = 0
for x in xs:
    s += x
avg = s / len(xs)
xs[0] = 9
xs.append(2)
last = xs[-1]
hit = 0
if 4 in xs and 7 not in xs:
    hit = 1
w = ""
for k, c in enumerate(["a", "b"]):
    w += c + str(k)
first = xs.pop(0)
n = len(xs)
z = sum([v * 2 for v in range(5) if v != 2])
part = sum(xs[1:3])
up = sorted(xs)[0]
xs.sort(reverse=True)
top = xs[0]
where = xs.index(2)
out = str(xs)
pairs = 0
for p, q in zip([1, 2, 3], [4, 5, 6]):
    pairs += p * q
""",
    "maths": """
import math
a = 7 // 2
b = -7 // 2
c = 2 ** 10
d = int(-3.7)
e = round(3.14159, 2)
f = min(3, 1, 2) + max(4, 9)
g = math.sqrt(16) + math.floor(2.7)
h = math.sin(math.pi / 2)
j = 1 if a > 2 else 0
k = f"{e:.1f}|{a:02d}"
l, m = 1, 2
l, m = m, l
n = o = 5
y = 0
if 0 < a < 5:
    y = 1
""",
    "while": """
n = 27
steps = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    steps += 1
i = 0
while i < 1500:
    i += 1
else:
    done = 1
""",
}


def python(source):
    names, out = {}, io.StringIO()
    with redirect_stdout(out):
        exec(source, names)  # noqa: S102 (the programs above)
    return {k: v for k, v in names.items() if type(v) in (int, float, str)}, out.getvalue().splitlines()


class PythonPrograms(TestCase):
    def test_results_are_the_same_as_in_python(self):
        for name, source in PROGRAMS.items():
            with self.subTest(name):
                lesson = Lesson(from_python(source))
                run = lesson.simulate(seconds=10)
                names, printed = python(source)
                self.assertTrue(run["complete"])
                for key, value in names.items():
                    got = run["variables"][key]
                    if isinstance(value, str):
                        self.assertEqual(got, value, key)
                    else:
                        self.assertTrue(math.isclose(got, value, rel_tol=1e-6), (key, got, value))
                self.assertEqual([e[2] for e in run["events"] if e[1] == "print"], printed)
                self.assertTrue(lesson.compile())

    def test_exported_python_means_the_same(self):
        for name, source in PROGRAMS.items():
            with self.subTest(name):
                before = to_python(from_python(source))
                again = from_python(before)
                self.assertEqual(Lesson(again).simulate(), Lesson(from_python(source)).simulate())
                # Going back and forth must not make the text grow.
                self.assertEqual(to_python(from_python(to_python(again))), to_python(again))

    def test_a_whole_file_with_a_main_function(self):
        source = """from studio import classroom
import time
SPEED = 30
def turn(robot):
    robot.drive(degrees=90, speed=20, turn=200)
@classroom
def lesson(robot):
    for side in range(2):
        robot.drive(0.5, speed=SPEED)
        turn(robot)
    time.sleep(0.1)
if __name__ == "__main__":
    lesson.run()
"""
        self.assertEqual(Lesson(from_python(source)).simulate()["complete"], True)

    def test_steps_without_a_block_keep_the_text(self):
        reply = respond(dict(method="convert", source="x = 1\nprint(x)\n"))
        self.assertEqual(reply["program"], [])
        self.assertEqual(reply["source"], "x = 1\nprint(x)\n")
        self.assertEqual([s["line"] for s in reply["pythonOnly"]], [2])
        self.assertTrue(respond(dict(method="convert", source="x = 1\nrobot.wait(x)"))["program"])

    def test_a_function_that_calls_itself_is_explained(self):
        reply = respond(dict(method="check", source="def f(n):\n    return f(n - 1)\nx = f(3)"))
        self.assertTrue(reply["problems"])
        self.assertFalse(reply["problems"][0]["code"] in ("Other", "Statement"))
