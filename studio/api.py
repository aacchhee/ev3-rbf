"""Small JSON boundary shared by both local views. Never interpret arbitrary Python."""

import ast
import json
import re
from hashlib import sha256

from . import Lesson
from .catalog import BLOCKS, GROUPS, WRITTEN
from .keep import edited, keeps, unwrap, wrap
from .language import MAX_SOURCE_CHARS, from_python, node, python_only
from .problems import find, locate, refused

CHIME = [node("start", body=[node("volume", 20), node("beep", 523, .15),
                             node("wait", .1), node("beep", 784, .25)])]


def lesson(request):
    if "source" in request:
        return Lesson(from_python(request["source"]))
    return Lesson(request["program"])


_latest = (None, None, None)


def compiled(project):
    """Reuse the last file while the program is unchanged, so Send follows Check at once."""
    global _latest
    key = json.dumps(project.program, sort_keys=True)
    if key != _latest[0]:
        robot = project.robot()
        _latest = key, robot, robot.compile()
    return _latest[1:]


def indentation_hint(tree, text):
    """Check statement starts only. Continuations and multiline strings are data."""
    # Match Python's universal newlines, including files using lone carriage returns.
    lines = re.split(r"\r\n|[\r\n]", text)
    for statement in sorted((s for s in ast.walk(tree) if isinstance(s, ast.stmt)),
                            key=lambda s: s.lineno):
        line = lines[statement.lineno - 1]
        prefix = line[:statement.col_offset]
        if prefix.isspace() and ("\t" in prefix or len(prefix) % 4):
            return statement.lineno
    return None


def respond(request, brick=None):
    method = request["method"]
    lang = request.get("lang", "en")
    if method == "init":
        return dict(program=CHIME, blocks=BLOCKS, groups=GROUPS)
    if method == "problems":
        return {"problems": find(request)}
    if method == "check":
        if "program" in request:
            return {"issue": None, "problems": lesson(request) and []}
        # An empty lesson is where everyone starts, not a mistake.
        problems = [p for p in find(request) if p["code"] != "Empty"]
        try:
            text = request["source"]
            if len(text) > MAX_SOURCE_CHARS:
                raise ValueError("The editor accepts up to 40,000 characters")
            tree = ast.parse(text)
            from_python(text)
            hint = indentation_hint(tree, text)
            return {"issue": None, "problems": problems,
                    **({"indent": hint} if hint else {})}
        except (SyntaxError, ValueError, RecursionError, TypeError) as exc:
            syntax = isinstance(exc, SyntaxError)
            line = re.match(r"Line (\d+)", str(exc))
            return {"issue": dict(kind="syntax" if syntax else "unsupported",
                                  line=exc.lineno if syntax else int(line[1]) if line else None,
                                  message=str(exc)),
                    "problems": problems,
                    **({"indent": exc.lineno} if isinstance(exc, IndentationError) else {})}
    if method == "stop":
        from runner import stop_lesson
        return {"stopped": stop_lesson(brick)}
    if method == "battery":
        level = brick.battery.percentage
        if not 0 <= level <= 100:
            raise ValueError("Check the connected brick")
        return {"battery": level}
    if method in ("wrap", "unwrap"):
        return {"source": (wrap if method == "wrap" else unwrap)(request["source"])}
    project = lesson(request)
    if method == "convert":
        previous = request.get("previous")
        missing = python_only(project.program)
        if missing and "source" in request:
            # Blocks cannot show these steps, so the lesson stays in Python.
            lines = {}
            for b in missing:
                lines.setdefault(WRITTEN.get(b["op"], b["op"]), getattr(b, "line", None))
            return dict(program=[], source=request["source"],
                        pythonOnly=[dict(name=name, line=line) for name, line in lines.items()])
        if "source" in request:
            return dict(program=project.program, source=request["source"], keeps=keeps(request["source"]))
        return dict(program=project.program, source=edited(project.program, previous))
    if method == "simulate":
        try:
            project.program = locate(project.program)
            return project.simulate(request.get("inputs"), request.get("seconds", 10))
        except (ValueError, TypeError, ArithmeticError) as error:
            if getattr(error, "block", None) is None:
                raise
            return {"problem": refused(error)}
    if method in ("compile", "play", "upload", "direct", "download", "practice"):
        robot, image = compiled(project)
        if method == "download":
            from base64 import b64encode
            return dict(image=b64encode(image).decode("ascii"), size=len(image), mask=robot.motor_mask)
        # Whatever compiles may be sent and started. Tones over Bluetooth stay sound only.
        running = False
        tones = (not robot.motor_mask and not getattr(robot, "native", False) and
                 all(b["op"] in ("volume", "beep", "wait", "note", "sound")
                     for b in project.program[0]["body"]))
        if method in ("practice", "play", "upload", "direct"):
            if method in ("practice", "direct") and not tones:
                raise ValueError("onlySound")
            if method == "practice":
                from .practice import SimulatedBrick
                return SimulatedBrick().rehearse(image)
            if method == "play":
                # Run on robot is the explicit go-ahead for motion. The brick's own
                # deadlines still apply, and its Back button stops the lesson.
                running = _run(robot, brick, lang)
            else:
                from runner import _check_timeout, wait_idle
                _check_timeout(brick)
                wait_idle(brick, ())
                if method == "upload":
                    from transfer import transfer
                    transfer(brick, "Lesson", image)
                else:
                    _stream_sound(brick, image)
        return dict(size=len(image), digest=sha256(image).hexdigest(), steps=robot.steps(lang=lang),
                    mask=robot.motor_mask, tones=tones, running=running)
    raise ValueError("Unknown editor action")


def _run(robot, brick, lang):
    """Return True if the lesson goes on by itself, "stopped" if it ended before its last step."""
    from runner import Unconfirmed
    try:
        return bool(robot.run_live(brick, allow_motion=True))
    except Unconfirmed:
        return "stopped"
    except RuntimeError as error:
        # "step 3: No motor on B" means little without the step it names.
        found = re.match(r"step (\d+): (.*)", str(error), re.S)
        if not found:
            raise
        step = robot.steps(lang=lang)[int(found[1]) - 1].split(". ", 1)[1].strip()
        raise RuntimeError(f"{found[2]} ({step})") from error


def _stream_sound(brick, image):
    """Send only finite tones from a checked sound program. Never send raw student bytes."""
    import time
    import ev3_dc as ev
    from rbf import Program
    from runner import _send, wait_idle
    from .practice import SimulatedBrick

    plan = SimulatedBrick().rehearse(image)
    elapsed = 0
    for at, _, hz, length, volume in plan["events"]:
        time.sleep(max(0, at - elapsed))
        # The user may have started a different program during the wait.
        wait_idle(brick, ())
        command = Program()
        command.emit(ev.opSound, ev.TONE, volume, hz, round(length * 1000))
        _send(brick, command, 0)
        elapsed = at
    time.sleep(max(0, plan["seconds"] - elapsed))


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
        result = {"error": str(error) or "Check the lesson or EV3 connection"}
        if channel is not None:
            from .mobile import LinkError
            if isinstance(error, LinkError):
                result["transportError"] = True
        return json.dumps(result)
