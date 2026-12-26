"""Compile Studio blocks. Simple lessons use the checked recorder, the rest native.py."""

import ast
import re

from logic import _Recorder
from outcomes import SENSOR_LIMIT
from robot import Robot

from .language import render, validate
from .loops import until_limits
from .machine import SOUNDS, COLORS
from .native import EV3_KEYS, NativeLesson


class NeedsHost(ValueError):
    pass


def located(lines, block):
    """Pair each generated line with its block. Nested lines have their own."""
    return [line if isinstance(line, tuple) else (line, block) for line in lines]


def build(program):
    """Return a compiled lesson. A refusal carries the statement it is about."""
    validate(program)
    try:
        return record(program)
    except (ValueError, TypeError):
        return NativeLesson(program)


def record(program):
    """One stack of whole-number steps, in the format that existing lessons use."""
    if len(program) != 1 or program[0]["op"] != "start":
        raise NeedsHost("Concurrent events and My Blocks need the classroom runtime")
    wheels, speed, volume = "BC", 50, 100
    motor = dict.fromkeys("ABCD", 75)
    used = False
    limits = until_limits(program)
    ordered = []

    def lower(blocks, depth=0):
        lines = []
        for block in blocks:
            try:
                lines.extend(translate(block, depth))
            except (ValueError, TypeError) as error:
                if not hasattr(error, "block"):
                    error.block = block
                raise
        return lines or [("pass", None)]

    def translate(block, depth):
        nonlocal wheels, speed, volume, used
        lines = []
        op, a = block["op"], block["args"]
        if op in ("repeat", "if", "if_else", "until"):
            header = render(block).splitlines()[0]
            if op == "until":
                if limits[id(block)] <= 0:
                    raise NeedsHost("A loop without a limit needs the classroom runtime")
                ordered.append(limits[id(block)])
                header = f"while not ({render(a[0])}):"
            lines.append(header)
            lines.extend(("    " + x, b) for x, b in lower(block["body"], depth + 1))
            if op == "if_else":
                lines.append("else:")
                lines.extend(("    " + x, b) for x, b in lower(block["otherwise"], depth + 1))
            return located(lines, block)
        if op in ("motor_speed", "move_speed", "wheels", "volume"):
            if depth or any(isinstance(x, dict) for x in a):
                raise NeedsHost("Dynamic settings need the classroom runtime")
            if op == "wheels":
                if used or a[0] == a[1]:
                    raise NeedsHost("Set one distinct wheel pair before moving")
                wheels = "".join(a)
            elif op == "motor_speed":
                for p in a[0]:
                    motor[p] = a[1]
            elif op == "move_speed":
                speed = a[0]
            else:
                volume = a[0]
            return []
        if op in ("set", "change", "wait", "led"):
            lines.append(render(block))
        elif op in ("note", "beep", "sound"):
            hz, seconds = SOUNDS[a[0]] if op == "sound" else a
            if op == "note" and type(hz) in (int, float) and 0 <= hz <= 127:
                hz = round(440 * 2 ** ((hz - 69) / 12))
            elif op == "note":
                raise NeedsHost("Use a MIDI note from 0 to 127")
            if not all(type(x) in (int, float) for x in (seconds, hz)):
                raise NeedsHost("Use literal tones for standalone playback")
            lines.append(f"robot.beep({hz!r}, seconds={seconds!r}, volume={volume!r})")
        elif op == "clear":
            lines.append("robot.clear_screen()")
        elif op == "reset_degrees":
            for port in a[0]:
                lines.append(f"robot.reset_motor_angle({port!r})")
        elif op in ("motor", "motor_at") and len(a[0]) == 1:
            if op == "motor":
                p, direction, amount, unit = a
                v = motor[p] * (1 if direction == "clockwise" else -1)
            else:
                p, amount, unit, v = a
            lines.append(f"robot.motor({p!r}, {unit}={render(amount)}, speed={render(v)})")
        elif op in ("steer", "move", "drive", "tank"):
            used = True
            if op == "tank":
                amount, unit, left, right = a
                if unit != "seconds":
                    raise NeedsHost("Measured tank moves need the classroom runtime")
                lines.append(f"robot.motors({wheels[0]!r}, {wheels[1]!r}, seconds={render(amount)}, "
                             f"first_speed={render(left)}, second_speed={render(right)})")
            else:
                turn, amount, unit = a[:3]
                v = a[3] if op == "drive" else speed
                if op == "move":
                    turn, v = 0, v * (1 if turn == "forward" else -1)
                if (type(turn) not in (int, float) or not -100 <= turn <= 100
                        or int(turn * 2) != turn * 2):
                    raise NeedsHost("Use a fixed steering value from -100 to 100")
                lines.append(f"robot.drive({unit}={render(amount)}, speed={render(v)}, turn={int(-2*turn)})")
        else:
            raise NeedsHost(f"{op} needs the classroom runtime")
        return located(lines, block)

    # One generated line per statement, so its number leads back to the block.
    lines = lower(program[0]["body"])
    source = "\n".join(line for line, _ in lines)
    # Only generated statements go to the existing validator. Never eval student code.
    tree = ast.parse(source)
    # lower() emits headers in source order, including both arms of each if.
    loops = sorted((n for n in ast.walk(tree) if isinstance(n, ast.While)), key=lambda n: n.lineno)
    for loop, limit in zip(loops, ordered, strict=True):
        loop.brick_limit = limit
    tree = ast.fix_missing_locations(Reports().visit(tree))
    out = Robot(wheels)
    try:
        _Recorder(out, "robot", SENSOR_LIMIT, 1).statements(tree.body)
    except ValueError as error:
        found = re.match(r"lesson line (\d+): ", str(error))
        if found:
            error.block = lines[int(found[1]) - 1][1]
        raise
    out.compile()
    return out


class Reports(ast.NodeTransformer):
    """Translate Classroom sensor predicates to integer expressions in the checked VM."""
    def visit_Call(self, call):
        self.generic_visit(call)
        if not isinstance(call.func, ast.Attribute):
            return call
        name = call.func.attr
        if name in ("pressed", "button_is"):
            released = ast.literal_eval(call.args.pop()) == "released"
            if name == "button_is":
                call.func.attr = "button"
                call.args = [ast.Constant(EV3_KEYS[ast.literal_eval(call.args[0])])]
            return ast.UnaryOp(ast.Not(), call) if released else call
        if name in ("color_is", "angle_is", "light_is", "distance_is"):
            call.func.attr = {"color_is":"color", "light_is":"reflection", "angle_is":"angle",
                              "distance_is":"distance_mm"}[name]
            if name == "color_is":
                sign, value = "=", ast.Constant(COLORS.index(ast.literal_eval(call.args[1])))
            else:
                sign, value = ast.literal_eval(call.args[1]), call.args[2]
            if name == "distance_is":
                factor = {"cm":10, "mm":1, "inches":25.4}[ast.literal_eval(call.args[3])]
                if not isinstance(value, ast.Constant) or type(value.value) not in (int, float):
                    raise NeedsHost("Use a fixed distance in this comparison")
                mm = value.value * factor
                if int(mm) != mm:
                    raise NeedsHost("Choose a distance in whole millimeters")
                value = ast.Constant(int(mm))
            call.args = call.args[:1]
            signs = {"=":ast.Eq, "<":ast.Lt, ">":ast.Gt, "<=":ast.LtE, ">=":ast.GtE}
            if sign not in signs:
                raise NeedsHost("Relative angles need the classroom runtime")
            return ast.Compare(call, [signs[sign]()], [value])
        if name == "distance" and ast.literal_eval(call.args[1]) == "mm":
            call.func.attr = "distance_mm"
            call.args.pop()
        elif name == "degrees":
            call.func.attr = "motor_angle"
        elif name not in ("color", "reflection", "angle", "gyro_rate", "motor", "motors",
                          "beep", "wait", "clear_screen", "drive", "led", "reset_motor_angle"):
            raise NeedsHost(f"{name} needs the classroom runtime")
        return call
