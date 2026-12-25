"""Small JSON boundary shared by both local views. Never interpret arbitrary Python."""

import ast
import json
import re
from hashlib import sha256

from . import Lesson
from .catalog import BLOCKS, GROUPS
from .language import MAX_SOURCE_CHARS, UNTIL_LIMIT, from_python, node, to_python
from .machine import UntilLimitError

CHIME = [node("start", body=[node("volume", 20), node("beep", 523, .15),
                             node("wait", .1), node("beep", 784, .25)])]


def lesson(request):
    if "source" in request:
        return Lesson(from_python(request["source"]))
    return Lesson(request["program"])


def has_until(blocks):
    return any(b["op"] == "until" or has_until(b.get("body", ())) or
               has_until(b.get("otherwise", ())) for b in blocks)


def respond(request, brick=None):
    method = request["method"]
    if method == "init":
        return dict(program=CHIME, blocks=BLOCKS, groups=GROUPS)
    if method == "check":
        try:
            text = request["source"]
            if len(text) > MAX_SOURCE_CHARS:
                raise ValueError("The editor accepts up to 40,000 characters")
            ast.parse(text)
            from_python(text)
            return {"issue": None}
        except (SyntaxError, ValueError, RecursionError, TypeError) as exc:
            syntax = isinstance(exc, SyntaxError)
            line = re.match(r"Line (\d+)", str(exc))
            return {"issue": dict(kind="syntax" if syntax else "unsupported",
                                  line=exc.lineno if syntax else int(line[1]) if line else None,
                                  message=str(exc))}
    if method == "battery":
        level = brick.battery.percentage
        if not 0 <= level <= 100:
            raise ValueError("Check the connected brick")
        return {"battery": level}
    project = lesson(request)
    if method == "convert":
        previous = request.get("previous")
        if previous:
            from_python(previous)
        return dict(program=project.program, source=to_python(project.program, previous))
    if method == "simulate":
        try:
            return project.simulate(request.get("inputs"), request.get("seconds", 10))
        except UntilLimitError:
            return {"error": "untilFault", "limit": UNTIL_LIMIT}
    if method in ("compile", "play"):
        robot = project.robot()
        image = robot.compile()
        playable = (not robot.motor_mask and len(project.program) == 1 and
                    all(b["op"] in ("volume", "beep", "wait", "note", "sound")
                        for b in project.program[0]["body"]))
        if method == "play":
            if not playable:
                raise ValueError("Only a sound and wait stack can be sent in this preview")
            robot.run_live(brick)
        return dict(size=len(image), digest=sha256(image).hexdigest(), steps=robot.steps(),
                    mask=robot.motor_mask, playable=playable,
                    untilLimit=UNTIL_LIMIT if has_until(project.program) else None)
    raise ValueError("Unknown editor action")


def request_json(text, channel=None):
    try:
        if len(text) > 120000:
            raise ValueError("This lesson is too large")
        brick = None
        if channel is not None:
            from .mobile import AndroidBrick
            brick = AndroidBrick(channel)
        return json.dumps(respond(json.loads(text), brick), allow_nan=False)
    except Exception as error:
        return json.dumps({"error": str(error) or "Check the lesson or EV3 connection"})
