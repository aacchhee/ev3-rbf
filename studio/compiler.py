"""Lower the finite, stock-VM subset to the existing checked EV3 recorder."""

import ast

from logic import _Recorder
from robot import Robot

from .language import render, validate


class NeedsHost(ValueError):
    pass


def build(program):
    validate(program)
    if len(program) != 1 or program[0]["op"] != "start":
        raise NeedsHost("Concurrent events and My Blocks need the classroom runtime")
    wheels, speed, volume = "BC", 50, 100
    motor = dict.fromkeys("ABCD", 75)
    out = Robot()
    used = False

    def lower(blocks, depth=0):
        nonlocal wheels, speed, volume, used
        lines = []
        for block in blocks:
            op, a = block["op"], block["args"]
            if op in ("repeat", "if", "if_else", "until"):
                header = render(block).splitlines()[0]
                if op == "until":
                    header = f"while not ({render(a[0])}):"
                lines.append(header)
                lines.extend("    " + x for x in lower(block["body"], depth + 1))
                if op == "if_else":
                    lines.append("else:")
                    lines.extend("    " + x for x in lower(block["otherwise"], depth + 1))
                continue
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
                continue
            if op in ("set", "change", "wait", "led"):
                lines.append(render(block))
            elif op in ("note", "beep"):
                hz, seconds = a
                if op == "note" and type(hz) in (int, float) and 0 <= hz <= 127:
                    hz = round(440 * 2 ** ((hz - 69) / 12))
                if not all(type(x) in (int, float) for x in (seconds, hz)):
                    raise NeedsHost("Use literal tones for standalone playback")
                lines.append(f"robot.beep({hz!r}, seconds={seconds!r}, volume={volume!r})")
            elif op == "clear":
                lines.append("robot.clear_screen()")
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
                    if type(turn) is not int or not -100 <= turn <= 100:
                        raise NeedsHost("Use a fixed steering value from -100 to 100")
                    lines.append(f"robot.drive({unit}={render(amount)}, speed={render(v)}, turn={-2*turn})")
            else:
                raise NeedsHost(f"{op} needs the classroom runtime")
        return lines or ["pass"]

    source = "\n".join(lower(program[0]["body"]))
    # Only generated statements go to the existing validator. Never eval student code.
    tree = ast.parse(source)
    for call in ast.walk(tree):
        if isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute):
            if call.func.attr == "pressed" and len(call.args) == 2:
                if ast.literal_eval(call.args[1]) != "pressed":
                    raise NeedsHost("Use a pressed condition for the brick compiler")
                call.args.pop()
            if call.func.attr not in ("pressed", "color", "reflection", "angle", "gyro_rate",
                                     "beep", "wait", "clear_screen", "motor", "motors", "drive", "led"):
                raise NeedsHost(f"{call.func.attr} needs the classroom runtime")
    out = Robot(wheels)
    _Recorder(out, "robot", 100, 1).statements(tree.body)
    out.compile()
    return out
