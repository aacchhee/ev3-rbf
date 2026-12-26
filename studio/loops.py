"""Tell loops that only calculate from loops that watch the robot."""

from .catalog import STEPS

WATCHES = 0         # gives other stacks and the sensors time in every round
CALCULATES = -1     # only works with stored values, so it runs at full speed
THINKING = {"set", "change", "append", "insert", "replace", "delete", "delete_all", "sort", "if", "if_else",
            "repeat", "forever", "until", "call", "print", "break", "continue", "leave", "return"}
MOVING = {"random", "timer", "degrees", "speed"}      # values that change by themselves


def steps(blocks):
    for b in blocks:
        yield b
        yield from steps(b.get("body", ()))
        yield from steps(b.get("otherwise", ()))


def values(b):
    """The values inside a step."""
    for v in b["args"]:
        if isinstance(v, dict):
            yield v
            yield from values(v)


def calculates(loop, functions, path=()):
    for b in steps([loop]):
        inside = list(values(b))
        if b["op"] not in THINKING or any(STEPS[v["op"]]["group"] == "Sensors" or v["op"] in MOVING for v in inside):
            return False
        for name in (v["args"][0] for v in (b, *inside) if v["op"] in ("call", "result")):
            if name in path or name not in functions or not all(
                    calculates(x, functions, (*path, name)) for x in functions[name]):
                return False
    return True


def pace(program):
    """Loops without a fixed number of rounds: id -> WATCHES or CALCULATES."""
    functions = {b["args"][0]: b["body"] for b in program if b["op"] == "define"}
    return {id(b): CALCULATES if b["op"] == "until" and calculates(b, functions) else WATCHES
            for b in steps(program) if b["op"] in ("until", "forever")}
