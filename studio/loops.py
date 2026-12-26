"""Select repeat-until bounds and advise on sensor polling in validated Studio blocks."""

import ast

from loop_timing import advice, quick_poll
from outcomes import MOTION_LIMIT, SENSOR_LIMIT

from .catalog import STEPS as BLOCKS
from .language import render


UNLIMITED = 0       # ends by itself, when the time is up
CALCULATES = -1     # only works with stored values
_INPUTS = {name for name, spec in BLOCKS.items()
           if spec["group"] == "Sensors" and spec["kind"] in ("value", "bool")
           and name != "timer"} | {"degrees", "speed"}
_START_MOTOR = {"motor_start", "motor_start_at", "motor_power"}
_START_PAIR = {"start_steer", "start_tank", "start_drive"}
_TIMED = {"motor", "motor_at", "motor_to", "move", "steer", "drive", "tank"}
_THINKING = {"set", "change", "append", "insert", "replace", "delete", "delete_all", "if", "if_else", "repeat",
             "until", "call", "print", "write", "break", "continue", "leave", "return"}
_LOOPS = {"until", "repeat", "forever"}


def _blocking(call, positive):
    """Use the canonical arguments emitted by render(), including Robot.drive syntax."""
    if not isinstance(call.func, ast.Attribute):
        return False
    name = call.func.attr
    if name == "sound":
        return True  # All named sounds have fixed positive lengths.
    if name == "drive" and len(call.args) < 2:
        return any(positive(value) for value in call.args) or any(
            kw.arg in ("seconds", "degrees", "rotations") and positive(kw.value)
            for kw in call.keywords)
    if name in _TIMED or name in ("wait", "beep", "note", "image_for"):
        for key, value in zip(BLOCKS[name]["args"], call.args):
            if key in ("seconds", "amount"):
                return positive(value)
    return False


def _walk(blocks):
    for b in blocks:
        yield b
        yield from _walk(b.get("body", ()))
        yield from _walk(b.get("otherwise", ()))


def polling_warnings(program, lang):
    # Render only validated blocks. This also handles simulator-only sensors
    # and stacks without asking the brick compiler to accept them.
    if any(b["op"] == "until" for b in _walk(program)):
        tree = ast.parse("\n".join(map(render, program)))
        definitions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
        if any(isinstance(loop, ast.While) and not isinstance(loop.test, ast.Constant)
               and quick_poll(loop, _INPUTS, _blocking, definitions) for loop in ast.walk(tree)):
            return [advice(lang)]
    return []


def _values(b):
    """The values inside a step."""
    for v in b["args"]:
        if isinstance(v, dict):
            yield v
            yield from _values(v)


def _called(b):
    """Names of the program's own functions that a step uses."""
    return [v["args"][0] for v in (b, *_values(b)) if v["op"] in ("call", "result")]


def _calculates(loop, definitions, path=()):
    """A loop that only works with stored values. It needs no protection from a silent sensor."""
    for b in _walk([loop]):
        op = b["op"]
        if op not in _THINKING or any(v["op"] in _INPUTS or v["op"] in ("timer", "random") for v in _values(b)):
            return False
        for name in _called(b):
            if name in path or name not in definitions or not all(
                    _calculates(x, definitions, (*path, name)) for x in definitions[name]):
                return False
    return True


def _timed_out(v, wanted=True):
    """Does the passing of time alone make this value true (or false)?"""
    if not isinstance(v, dict):
        return False
    op, a = v["op"], v["args"]
    if op == "not":
        return _timed_out(a[0], not wanted)
    if op in ("and", "or"):
        return any(_timed_out(x, wanted) for x in a) if (op == "or") == wanted else all(
            _timed_out(x, wanted) for x in a)
    if op not in ("less", "greater"):
        return False
    clock, limit = a if (op == "greater") == wanted else a[::-1]
    while isinstance(clock, dict) and clock["op"] == "minus":
        clock, start = clock["args"]
        if isinstance(start, dict) and start["op"] != "variable":
            return False
    return clock == {"op": "timer", "args": []} and (not isinstance(limit, dict) or limit["op"] == "variable")


def _passive(body, safe_calls):
    """Permit lights, sounds and bookkeeping. Keep uncertain effects short."""
    for b in _walk(body):
        op = b["op"]
        if BLOCKS[op]["group"] in ("Motors", "Movement") or op in ("broadcast", "broadcast_wait"):
            return False
        if not safe_calls.issuperset(_called(b)):
            return False
    return True


def until_limits(program):
    """Rounds for each loop with a condition, or why it needs no limit.

    Conservatively track motors that may still be running on loop entry."""
    ops = {b["op"] for b in _walk(program)}
    if "until" not in ops:
        return {}
    definitions = {b["args"][0]: b["body"] for b in program if b["op"] == "define"}
    safe = set()
    # Only proven passive calls qualify. Recursive or unknown calls stay short.
    while True:
        more = {name for name, body in definitions.items() if _passive(body, safe)}
        if more == safe:
            break
        safe = more
    concurrent = len(program) - len(definitions) > 1 and ops & (_TIMED | _START_PAIR | _START_MOTOR)
    pair = set("BC") if "wheels" not in ops else {"?"}
    resets = "reset_timer" in ops
    limits = {}

    def starts(b):
        op = b["op"]
        if op in _START_MOTOR:
            return set(b["args"][0])
        if op in _START_PAIR:
            return pair
        if not safe.issuperset(_called(b)):
            return {"?"}
        return set()

    def visit(body, running):
        running = set(running)
        for b in body:
            op = b["op"]
            if op in _LOOPS:
                if op == "until":
                    passive = not running and _passive(b["body"], safe)
                    limits[id(b)] = (CALCULATES if _calculates(b, definitions) else
                                     UNLIMITED if _timed_out(b["args"][0]) and not resets else
                                     SENSOR_LIMIT if passive else MOTION_LIMIT)
                # A start at the end of one pass can reach an inner wait on
                # the next pass. A loop can also execute zero times.
                carried = set().union(*(starts(child) for child in _walk(b["body"])))
                running |= visit(b["body"], running | carried)
            elif op in ("if", "if_else"):
                running = visit(b["body"], running) | visit(b.get("otherwise", ()), running)
            elif op == "motor_stop":
                running.difference_update(b["args"][0])
            elif op == "stop_moving" and "?" not in pair:
                running.difference_update(pair)
            else:
                running.update(starts(b))
        return running

    for stack in program:
        # A definition can be called from multiple sites with different state.
        uncertain = concurrent or (stack["op"] == "define" and ops & (_START_PAIR | _START_MOTOR))
        visit(stack["body"], {"?"} if uncertain else set())
    return limits
