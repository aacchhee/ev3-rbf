"""Two-way conversion. Only read a small Python grammar, never execute editor text."""

import ast
import keyword
import math
import re
from textwrap import dedent, indent

from .catalog import BLOCKS, STEPS
from .comments import preserve
from .reader import BUILTINS, VALUES, Located, Reader, node

MAX_SOURCE_CHARS = 40000
MAX_BLOCKS = 2000

OPS = {"plus": "+", "minus": "-", "multiply": "*", "divide": "/", "mod": "%",
       "less": "<", "equal": "==", "greater": ">", "and": "and", "or": "or"}
HEAD = "from studio import classroom, ClassroomRobot\n\n\n@classroom\ndef lesson(robot: ClassroomRobot):\n"
DEFAULT_INPUT = BLOCKS["call"]["args"]["arguments"]
WORDS = {"print": "print({0})", "break": "break", "continue": "continue", "leave": "return",
         "return": "return {0}", "power": "({0} ** {1})", "least": "min({0}, {1})", "most": "max({0}, {1})",
         "trunc": "int({0})", "choose": "({1} if {0} else {2})", "copies": "({0} * {1})", "total": "sum({1})", "lowest": "min({1})",
         "highest": "max({1})"}
TAIL = '\n\n\nif __name__ == "__main__":\n    lesson.run()\n'


def identifier(text):
    if (not isinstance(text, str) or len(text) > 40 or not text.isidentifier()
            or keyword.iskeyword(text) or text in ("robot", "range", "_")):
        raise ValueError(f"Choose a Python name instead of {text!r}")
    return text


def parameters(text):
    names = [identifier(part.strip()) for part in text.split(",")] if text.strip() else []
    if len(set(names)) != len(names):
        raise ValueError("Give each input a different name")
    return names


def validate(program):
    count, inside = 0, False

    def visit(block, kinds, depth):
        try:
            check(block, kinds, depth)
        except ValueError as error:
            # Values are plain dictionaries. The innermost statement is the useful place.
            if isinstance(block, Located) and not hasattr(error, "block"):
                error.block = block
            raise

    def check(block, kinds, depth):
        nonlocal count
        count += 1
        if count > MAX_BLOCKS or depth > 24:
            raise ValueError(f"Use at most {MAX_BLOCKS} blocks and 24 levels")
        if not isinstance(block, dict) or block.get("op") not in STEPS:
            raise ValueError("Expected a supported block")
        op = block["op"]
        spec = STEPS[op]
        if spec["kind"] not in kinds:
            raise ValueError(f"{op} cannot go here")
        if op in ("return", "leave") and not inside:
            raise ValueError("Use return in a function")
        args = block.get("args", [])
        if not isinstance(args, list) or len(args) != len(spec["args"]):
            raise ValueError(f"Check the inputs for {op}")
        for (key, default), value in zip(spec["args"].items(), args):
            if isinstance(default, list):
                if value not in default:
                    raise ValueError(f"{op} needs a {key} from {default}")
            elif isinstance(default, str) and default.startswith("@"):
                if key == "params":
                    parameters(value)
                else:
                    identifier(value)
            elif isinstance(value, dict):
                visit(value, VALUES, depth + 1)
            elif type(value) in (float, int, bool):
                if abs(value) > 1e9 or not math.isfinite(value):
                    raise ValueError("Choose a smaller number")
            elif not isinstance(value, str) or len(value) > 250:
                raise ValueError("Use a number, text or a reporter")
        expected = {"op", "args"}
        if spec["kind"] in ("loop", "hat", "branch"):
            expected.add("body")
        if spec["kind"] == "branch":
            expected.add("otherwise")
        if set(block) != expected:
            raise ValueError(f"Check the body of {op}")
        for field in expected & {"body", "otherwise"}:
            if not isinstance(block[field], list):
                raise ValueError("Expected a stack")
            # A chain of elif is one level, however long it is.
            chain = field == "otherwise" and len(block[field]) == 1
            for child in block[field]:
                visit(child, {"action", "loop", "branch"}, depth + (not chain))

    if not isinstance(program, list) or not program:
        raise ValueError("Add an event and snap your blocks below it")
    for stack in program:
        inside = isinstance(stack, dict) and stack.get("op") == "define"
        visit(stack, {"hat"}, 0)
    names = [s["args"][0] for s in program if s["op"] == "define"]
    if len(names) != len(set(names)):
        raise ValueError("Give each My Block a different name")
    return program


def render(b):
    if not isinstance(b, dict):
        # Blockly serializes 1.0 as 1. Use the same spelling for a Python-first lesson.
        if type(b) is float and b.is_integer():
            return str(int(b))
        return repr(b)
    op = b["op"]
    a = [render(v) for v in b["args"]]
    if op == "minus" and b["args"][1] == 1 and isinstance(b["args"][0], dict) and b["args"][0]["op"] == "find":
        value, items = b["args"][0]["args"]     # x.index(v) counts from 0, the step from 1
        return f"{items}.index({render(value)})"
    if op in OPS:
        return f"({a[0]} {OPS[op]} {a[1]})"
    if op == "not":
        return f"(not {a[0]})"
    if op == "variable":
        return b["args"][0]
    if op in ("set", "change"):
        return b["args"][0] + (" = " if op == "set" else " += ") + a[1]
    if op in WORDS:
        return WORDS[op].format(*a, *(v for v in b["args"] if isinstance(v, str)))
    if op == "apply":
        return f"{b['args'][0]}({', '.join(a[1:])})"
    if op == "drive":
        turn, amount, unit, speed = b["args"]
        if (type(turn) in (int, float) and -100 <= turn <= 100 and int(turn*2) == turn*2):
            duration = a[1] if unit == "seconds" else f"{unit}={a[1]}"
            return f"robot.drive({duration}, speed={a[3]}, turn={int(-turn*2)})"
    if op == "global":
        return "global " + ", ".join(b["names"])
    if op == "decimals":
        return f"f'{{{a[0]}:{b['args'][1]}}}'"
    if op in ("find", "occurs"):
        return f"({b['args'][1]}.index({a[0]}) + 1)" if op == "find" else f"{b['args'][1]}.count({a[0]})"
    if op == "sort":
        return f"{b['args'][0]}.sort({'reverse=True' if b['args'][1] else ''})"
    if op == "contains":
        return f"({a[0]} in {b['args'][1]})"
    if op == "define":
        name, params = b["args"]
        return f"def {name}({params}):\n" + suite(b["body"])
    if op == "repeat":
        header = f"for _ in range({a[0]}):"
    elif op == "count":
        first = [] if b["args"][1] == 0 and b["args"][3] == 1 else a[1:2]
        header = f"for {b['args'][0]} in range({', '.join([*first, a[2], *([] if b['args'][3] == 1 else a[3:])])}):"
    elif op == "forever":
        header = "while True:"
    elif op == "until":
        header = f"while not {a[0]}:"
    elif op in ("if", "if_else"):
        header = f"if {a[0]}:"
    else:
        call = f"robot.{op}({', '.join(a)})"
        if STEPS[op]["kind"] != "hat":
            return call
        header = f"with {call}:"
    text = header + "\n" + suite(b["body"])
    if "otherwise" in b:
        text += "\nelse:\n" + suite(b["otherwise"])
    return text


def tidy(text):
    """Leave out brackets around a whole value: if (a > b): and x = (a + b)."""
    out = []
    for line in text.split("\n"):
        found = re.fullmatch(r"(\s*(?:(?:el)?if |while |return |[^\W\d]\w* \+?= ))\((.*)\)(:?)", line)
        if found:
            try:
                if ast.dump(ast.parse(f"({found[2]})")) == ast.dump(ast.parse(found[2])):
                    line = found[1] + found[2] + found[3]
            except SyntaxError:
                pass        # the first and the last bracket are not a pair
        out.append(line)
    return "\n".join(out)


def suite(body):
    return indent("\n".join(map(render, body)) or "pass", "    ")


def every(blocks):
    """Every step and value."""
    for b in blocks:
        yield b
        yield from every([v for v in b["args"] if isinstance(v, dict)])
        for field in ("body", "otherwise"):
            yield from every(b.get(field, ()))


def python_only(program):
    """The steps that blocks cannot show."""
    return [b for b in every(program) if b["op"] not in BLOCKS]


def natural(program, steps=None):
    """Rewrite block habits as a student would write them: f(1, 2), for i in range(3), global score.

    With steps, rewrite only those steps of the program."""
    known = {b["args"][0]: parameters(b["args"][1]) for b in program if b["op"] == "define"}
    names = {b["args"][0] for b in every(program) if b["op"] in ("set", "change", "variable")}
    own = {name for ps in known.values() for name in ps}
    callable_ = {f for f in known if f not in names | own and f not in BUILTINS and f not in BLOCKS
                 and f != "lesson"}

    def value(v):
        return dict(v, args=list(map(value, v["args"]))) if isinstance(v, dict) and v["op"] != "result" else (
            applied(v) if isinstance(v, dict) else v)

    def applied(b):
        name, packed = b["args"]
        wanted, values = known.get(name), [packed]
        while isinstance(values[-1], dict) and values[-1]["op"] == "args":
            values[-1:] = values[-1]["args"]
        if name in callable_ and (len(wanted) == len(values) or not wanted and packed in ("", DEFAULT_INPUT)):
            return {"op": "apply", "args": [name, *(map(value, values) if wanted else ())]}
        return {"op": b["op"], "args": [name, value(packed)]}

    def body(blocks):
        out = []
        for b in blocks:
            new = applied(b) if b["op"] == "call" else dict(b, args=list(map(value, b["args"])))
            for field in ("body", "otherwise"):
                if field in b:
                    new[field] = body(b[field])
            before = out[-1] if out else None
            counted = before and new["op"] == "repeat" and before["op"] == "set" and counting(before, new)
            if counted:
                out[-1] = counted
            else:
                out.append(new)
        return out

    if steps is not None:
        return body(steps)
    out = []
    for stack in program:
        new = dict(stack, body=body(stack["body"]), args=list(map(value, stack["args"])))
        if stack["op"] == "define":
            elsewhere = {b["args"][0] for b in every([s for s in program if s is not stack])
                         if b["op"] in ("set", "change", "variable")}
            shared = sorted({b["args"][0] for b in every(stack["body"]) if b["op"] in ("set", "change")}
                            & elsewhere - set(known[stack["args"][0]]))
            if shared:
                new["body"].insert(0, {"op": "global", "args": [], "names": shared})
        out.append(new)
    return out


def counting(before, loop):
    """i = -1, repeat 3 { i += 1 … } is for i in range(3)."""
    name, first = before["args"]
    times, inside = loop["args"][0], loop["body"]
    if not inside or inside[0]["op"] != "change" or inside[0]["args"][0] != name:
        return None
    step = inside[0]["args"][1]
    if type(first) is not int or type(step) is not int or step == 0 or any(
            b["op"] in ("set", "change", "count") and b["args"][0] == name for b in every(inside[1:])):
        return None
    start = first + step
    if type(times) is int and times > 0:
        stop = start + times * step
    elif isinstance(times, dict) and start == 0 and step == 1 and not any(
            b["op"] == "variable" and b["args"][0] == name for b in every([times])):
        stop = times
    else:
        return None
    return {"op": "count", "args": [name, start, stop, step], "body": inside[1:]}


class SourceProgram(list):
    """Keep source for comment transfer without adding it to the block payload."""
    def __init__(self, stacks, source):
        super().__init__(stacks)
        self.source = source


def to_python(program, previous=None, bare=False):
    """The lesson as a file for any Python editor. Bare text is what Brick Studio shows."""
    validate(program)
    source = getattr(program, "source", "")
    stacks = natural(program)
    starts = [s for s in stacks if s["op"] == "start"]
    if len(stacks) == 1 and starts:
        text = suite(stacks[0]["body"])
    elif bare and len(starts) == 1 and all(s["op"] in ("start", "define") for s in stacks):
        # A program with functions reads like any Python file: the functions first.
        text = "\n\n\n".join(indent(render(s), "    ") for s in stacks if s["op"] == "define")
        text += "\n\n\n" + suite(starts[0]["body"])
    else:
        text = "\n\n".join(map(suite, ([s] for s in stacks))) if bare else suite(stacks)
    text = tidy(dedent(text)) + "\n" if bare else HEAD + text + TAIL
    return preserve(previous if previous is not None else source, text)


def from_python(source):
    return SourceProgram(validate(stacks_of(source)), source)


def stacks_of(source, issues=None):
    """Read the stacks without checking their values. With a list of issues, note refusals and go on."""
    if len(source) > MAX_SOURCE_CHARS:
        raise ValueError("The editor accepts up to 40,000 characters")
    try:
        tree = ast.parse(source)
    except SyntaxError as error:
        raise ValueError(f"Line {error.lineno} · {error.msg}") from None
    return Reader(tree, issues).stacks()
