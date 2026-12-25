"""Use the same lesson on Windows, Android and in a normal Python project."""

import inspect
import json
from pathlib import Path
from textwrap import dedent

from .language import from_python, to_python, validate
from .machine import Machine, Simulator
from .hints import ClassroomRobot as ClassroomRobot


class Lesson:
    def __init__(self, program):
        self.program = validate(program)

    def python(self):
        return to_python(self.program)

    def simulate(self, inputs=None, seconds=10, seed=None):
        if not .001 <= seconds <= 60:
            raise ValueError("Choose 0.001 to 60 seconds of simulation")
        return Machine(self.program, Simulator(inputs), seed).run(seconds)

    def robot(self):
        from .compiler import build
        return build(self.program)

    def compile(self):
        return self.robot().compile()

    def save(self, path):
        Path(path).write_bytes(self.compile())

    def run(self):
        """The Run button in VS Code always starts an offline simulation."""
        print(json.dumps(self.simulate(), indent=2))


def classroom(function) -> Lesson:
    return Lesson(from_python(dedent(inspect.getsource(function))))
