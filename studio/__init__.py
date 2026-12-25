"""Use the same lesson on Windows, Android and in a normal Python project."""

import sys

# For the legacy "python -m studio" entry point Python imports this package
# before __main__. Remove the implicit lesson directory before importing even
# standard library helpers such as random. Normal library imports are untouched.
if (sys.argv[:1] == ["-m"] and not sys.flags.isolated and "-m" in sys.orig_argv
        and sys.orig_argv[sys.orig_argv.index("-m") + 1] in ("studio", "studio.__main__")):
    import os
    sys.path[:] = [p for p in sys.path if os.path.realpath(p) != os.path.realpath(os.getcwd())]

import inspect
import json
from pathlib import Path
from textwrap import dedent

from .language import from_python, to_python, validate
from .loops import polling_warnings
from .machine import Machine, Simulator, UntilLimitError
from .hints import ClassroomRobot as ClassroomRobot


class Lesson:
    def __init__(self, program):
        self.program = validate(program)

    def python(self):
        return to_python(self.program)

    def simulate(self, inputs=None, seconds=10, seed=None, *, lang="en"):
        if not .001 <= seconds <= 60:
            raise ValueError("Choose 0.001 to 60 seconds of simulation")
        machine = Machine(self.program, Simulator(inputs), seed)
        warnings = polling_warnings(machine.program, lang)
        try:
            result = machine.run(seconds)
        except UntilLimitError as error:
            error.warnings = warnings
            raise
        if warnings:
            result["warnings"] = warnings
        return result

    def robot(self):
        from .compiler import build
        return build(self.program)

    def compile(self):
        return self.robot().compile()

    def save(self, path):
        Path(path).write_bytes(self.compile())

    def run(self):
        """The Run button in VS Code always starts an offline simulation."""
        try:
            result = self.simulate()
        except UntilLimitError as error:
            for warning in error.warnings:
                print(warning, file=sys.stderr)
            raise
        print(json.dumps(result, indent=2))


def classroom(function) -> Lesson:
    return Lesson(from_python(dedent(inspect.getsource(function))))
