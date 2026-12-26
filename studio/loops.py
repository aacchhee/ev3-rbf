"""Select repeat-until bounds and advise on sensor polling in validated Studio blocks."""

import ast

from loop_timing import advice, quick_poll
from outcomes import MOTION_LIMIT, SENSOR_LIMIT

from .catalog import BLOCKS
from .language import render


_INPUTS = {name for name, spec in BLOCKS.items()
           if spec["group"] == "Sensors" and spec["kind"] in ("value", "bool")
           and name != "timer"} | {"degrees", "speed"}
_START_MOTOR = {"motor_start", "motor_start_at", "motor_power"}
_START_PAIR = {"start_steer", "start_tank", "start_drive"}
_TIMED = {"motor", "motor_at", "motor_to", "move", "steer", "drive", "tank"}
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


def _passive(body, safe_calls):
    """Permit lights, sounds and bookkeeping. Keep uncertain effects short."""
    for b in _walk(body):
        op = b["op"]
        if BLOCKS[op]["group"] in ("Motors", "Movement") or op in ("broadcast", "broadcast_wait"):
            return False
        if op == "call" and b["args"][0] not in safe_calls:
            return False
    return True


def until_limits(program):
    """Conservatively track motors that may still be running on loop entry."""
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
    limits = {}

    def starts(b):
        op = b["op"]
        if op in _START_MOTOR:
            return set(b["args"][0])
        if op in _START_PAIR:
            return pair
        if op == "call" and b["args"][0] not in safe:
            return {"?"}
        return set()

    def visit(body, running):
        running = set(running)
        for b in body:
            op = b["op"]
            if op in _LOOPS:
                if op == "until":
                    passive = not running and _passive(b["body"], safe)
                    limits[id(b)] = SENSOR_LIMIT if passive else MOTION_LIMIT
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
