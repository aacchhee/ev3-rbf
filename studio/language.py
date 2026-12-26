"""Two-way conversion. Only read a small Python grammar, never execute editor text."""

import ast
import keyword
import math
from textwrap import indent

from .catalog import BLOCKS
from .comments import preserve

MAX_SOURCE_CHARS = 40000

OPS = {"plus": "+", "minus": "-", "multiply": "*", "divide": "/", "mod": "%",
       "less": "<", "equal": "==", "greater": ">", "and": "and", "or": "or"}
BINARY = {ast.Add: "plus", ast.Sub: "minus", ast.Mult: "multiply", ast.Div: "divide",
          ast.Mod: "mod", ast.Lt: "less", ast.Gt: "greater", ast.Eq: "equal",
          ast.And: "and", ast.Or: "or"}
# Blocks have no sign for these, but "not" says the same.
OPPOSITE = {ast.GtE: "less", ast.LtE: "greater", ast.NotEq: "equal"}
PLAIN = "from studio import classroom\n\n\n@classroom\ndef lesson(robot):\n"
HEAD = "from studio import classroom, ClassroomRobot\n\n\n@classroom\ndef lesson(robot: ClassroomRobot):\n"
TAIL = '\n\n\nif __name__ == "__main__":\n    lesson.run()\n'
VALUES = {"value", "bool"}


def node(op, *args, body=None, otherwise=None):
    b = {"op": op, "args": list(args)}
    if body is not None:
        b["body"] = body
    if otherwise is not None:
        b["otherwise"] = otherwise
    return b


class Located(dict):
    """A block that remembers its Python line and its place in the program."""
    line = path = None


def identifier(text):
    if (not isinstance(text, str) or len(text) > 32 or not text.isidentifier()
            or keyword.iskeyword(text) or text in ("robot", "range", "_")):
        raise ValueError(f"Choose a Python name instead of {text!r}")
    return text


def parameters(text):
    names = [identifier(part.strip()) for part in text.split(",")] if text.strip() else []
    if len(set(names)) != len(names):
        raise ValueError("Give each input a different name")
    return names


def validate(program):
    count = 0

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
        if count > 400 or depth > 24:
            raise ValueError("Use at most 400 blocks and 24 levels")
        if not isinstance(block, dict) or block.get("op") not in BLOCKS:
            raise ValueError("Expected a supported block")
        op = block["op"]
        spec = BLOCKS[op]
        if spec["kind"] not in kinds:
            raise ValueError(f"{op} cannot go here")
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
            for child in block[field]:
                visit(child, {"action", "loop", "branch"}, depth + 1)

    if not isinstance(program, list) or not program:
        raise ValueError("Add an event and snap your blocks below it")
    for stack in program:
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
    if op in OPS:
        return f"({a[0]} {OPS[op]} {a[1]})"
    if op == "not":
        return f"(not {a[0]})"
    if op == "variable":
        return b["args"][0]
    if op in ("set", "change"):
        return b["args"][0] + (" = " if op == "set" else " += ") + a[1]
    if op == "drive":
        turn, amount, unit, speed = b["args"]
        if (type(turn) in (int, float) and -100 <= turn <= 100 and int(turn*2) == turn*2):
            duration = a[1] if unit == "seconds" else f"{unit}={a[1]}"
            return f"robot.drive({duration}, speed={a[3]}, turn={int(-turn*2)})"
    if op == "define":
        name, params = b["args"]
        return f"def {name}({params}):\n" + suite(b["body"])
    if op == "repeat":
        header = f"for _ in range({a[0]}):"
    elif op == "forever":
        header = "while True:"
    elif op == "until":
        header = f"while not {a[0]}:"
    elif op in ("if", "if_else"):
        header = f"if {a[0]}:"
    else:
        call = f"robot.{op}({', '.join(a)})"
        if BLOCKS[op]["kind"] != "hat":
            return call
        header = f"with {call}:"
    text = header + "\n" + suite(b["body"])
    if "otherwise" in b:
        text += "\nelse:\n" + suite(b["otherwise"])
    return text


def suite(body):
    return indent("\n".join(map(render, body)) or "pass", "    ")


class SourceProgram(list):
    """Keep source for comment transfer without adding it to the block payload."""
    def __init__(self, stacks, source):
        super().__init__(stacks)
        self.source = source


def to_python(program, previous=None):
    validate(program)
    body = program[0]["body"] if len(program) == 1 and program[0]["op"] == "start" else program
    generated = HEAD + suite(body) + TAIL
    return preserve(previous if previous is not None else getattr(program, "source", ""), generated)


def fail(n, reason):
    raise ValueError(f"Line {n.lineno} · {reason}")


def drive_call(n):
    """The existing Robot.drive scales steering left-positive, from -200 to 200."""
    kw = {k.arg: expr(k.value) for k in n.keywords}
    if (len(kw) != len(n.keywords) or set(kw) - {"seconds", "degrees", "rotations", "speed", "turn"}
            or len(n.args) > 1 or ("seconds" in kw and n.args)):
        fail(n, "Use one duration, speed and turn")
    if n.args:
        kw["seconds"] = expr(n.args[0])
    units = set(kw) & {"seconds", "degrees", "rotations"}
    if len(units) != 1:
        fail(n, "Use seconds, degrees or rotations")
    unit = units.pop()
    turn = kw.get("turn", 0)
    if type(turn) is not int or not -200 <= turn <= 200:
        fail(n, "Use an integer turn from -200 to 200")
    return node("drive", -turn // 2 if turn % 2 == 0 else -turn / 2,
                kw[unit], unit, kw.get("speed", 25))


def call(n, kinds):
    if not (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
            and isinstance(n.func.value, ast.Name) and n.func.value.id == "robot"):
        fail(n, "Use a robot method from the palette")
    op = n.func.attr
    if op == "drive" and "action" in kinds and len(n.args) < 2:
        return drive_call(n)
    if op not in BLOCKS or BLOCKS[op]["kind"] not in kinds:
        fail(n, f"Unsupported robot method here: {op}")
    params = BLOCKS[op]["args"]
    if len(n.args) > len(params):
        fail(n, f"Too many inputs for {op}")
    args = dict(zip(params, n.args))
    for kw in n.keywords:
        if kw.arg not in params or kw.arg in args:
            fail(n, f"Check the {op} inputs")
        args[kw.arg] = kw.value
    values = []
    for key, default in params.items():
        if key in args:
            values.append(expr(args[key]))
        elif (op, key) in {("beep", "seconds"), ("pressed", "state"),
                           ("pressed", "port"), ("reflection", "port"), ("color", "port"),
                           ("angle", "port"), ("gyro_rate", "port"), ("call", "arguments")}:
            values.append(default[0] if isinstance(default, list) else default)
        else:
            fail(n, f"{op} needs {key}")
    return node(op, *values)


def expr(n):
    if isinstance(n, ast.Constant) and type(n.value) in (int, float, str, bool):
        return n.value
    if isinstance(n, ast.Name):
        return node("variable", n.id)
    if isinstance(n, ast.Call):
        return call(n, VALUES)
    if isinstance(n, ast.UnaryOp):
        if isinstance(n.op, ast.Not):
            return node("not", expr(n.operand))
        if isinstance(n.op, ast.USub):
            value = expr(n.operand)
            return -value if type(value) in (float, int) else node("minus", 0, value)
    if isinstance(n, ast.Compare) and len(n.ops) == 1:
        op = type(n.ops[0])
        if op in BINARY:
            return node(BINARY[op], expr(n.left), expr(n.comparators[0]))
        if op in OPPOSITE:
            return node("not", node(OPPOSITE[op], expr(n.left), expr(n.comparators[0])))
    if isinstance(n, ast.BinOp) and type(n.op) in BINARY:
        return node(BINARY[type(n.op)], expr(n.left), expr(n.right))
    if isinstance(n, ast.BoolOp):
        first, *rest = n.values
        a = expr(first)
        for item in rest:
            a = node(BINARY[type(n.op)], a, expr(item))
        return a
    fail(n, "Use a value, variable or supported operator")


def statements(body, issues=None):
    """Read each statement. With a list of issues, note a refusal there and go on."""
    out = []
    for n in body:
        try:
            for block in statement(n, issues):
                out.append(Located(block))
                out[-1].line = n.lineno
        except ValueError as error:
            if issues is None:
                raise
            issues.append((error, n))
    return out


def statement(n, issues):
    out = []
    if not isinstance(n, ast.Pass):
        if isinstance(n, ast.Expr):
            out.append(call(n.value, {"action"}))
        elif isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
            out.append(node("set", n.targets[0].id, expr(n.value)))
        elif isinstance(n, ast.AugAssign) and isinstance(n.target, ast.Name) and isinstance(n.op, ast.Add):
            out.append(node("change", n.target.id, expr(n.value)))
        elif isinstance(n, ast.AugAssign) and isinstance(n.target, ast.Name) and isinstance(n.op, ast.Sub):
            value = expr(n.value)
            out.append(node("change", n.target.id,
                            -value if type(value) in (int, float) else node("minus", 0, value)))
        elif (isinstance(n, ast.AugAssign) and isinstance(n.target, ast.Name)
              and isinstance(n.op, (ast.Mult, ast.Div, ast.Mod))):
            out.append(node("set", n.target.id, node(BINARY[type(n.op)], node("variable", n.target.id),
                                                      expr(n.value))))
        elif isinstance(n, ast.If):
            out.append(node("if_else" if n.orelse else "if", expr(n.test), body=statements(n.body, issues),
                            otherwise=statements(n.orelse, issues) if n.orelse else None))
        elif isinstance(n, ast.While) and not n.orelse:
            if isinstance(n.test, ast.Constant) and n.test.value is True:
                out.append(node("forever", body=statements(n.body, issues)))
            elif isinstance(n.test, ast.UnaryOp) and isinstance(n.test.op, ast.Not):
                out.append(node("until", expr(n.test.operand), body=statements(n.body, issues)))
            else:
                out.append(node("until", node("not", expr(n.test)), body=statements(n.body, issues)))
        elif (isinstance(n, ast.For) and isinstance(n.target, ast.Name) and n.target.id == "_"
              and isinstance(n.iter, ast.Call) and isinstance(n.iter.func, ast.Name)
              and n.iter.func.id == "range" and len(n.iter.args) == 1
              and not n.iter.keywords and not n.orelse):
            out.append(node("repeat", expr(n.iter.args[0]), body=statements(n.body, issues)))
        else:
            fail(n, "This statement has no matching block")
    return out


def simple_def(fn):
    a = fn.args
    return not (a.kwonlyargs or a.posonlyargs or a.defaults or a.vararg or a.kwarg or fn.returns
                or any(arg.annotation for arg in a.args) or getattr(fn, "type_params", []))


def count_only(body):
    """Blocks repeat without a counter, so a counter nobody reads is no difference."""
    uses = [n for statement in body for n in ast.walk(statement)]
    loops = [n.target for n in uses if isinstance(n, ast.For) and isinstance(n.target, ast.Name)]
    others = {n.id for n in uses if isinstance(n, ast.Name) and not any(n is t for t in loops)}
    for target in loops:
        if target.id not in others:
            target.id = "_"


def from_python(source):
    return SourceProgram(validate(stacks_of(source)), source)


def stacks_of(source, issues=None):
    """Read the stacks without checking their values. See statements() for issues."""
    if len(source) > MAX_SOURCE_CHARS:
        raise ValueError("The editor accepts up to 40,000 characters")
    try:
        body = ast.parse(source).body
    except SyntaxError as error:
        raise ValueError(f"Line {error.lineno} · {error.msg}") from None
    count_only(body)
    # Accept either a saved lesson or the bare statements in its body.
    if body and any(ast.dump(body[0]) == ast.dump(ast.parse(h + "    pass").body[0])
                    for h in (HEAD, PLAIN)):
        body.pop(0)
    if body and ast.dump(body[-1]) == ast.dump(ast.parse(TAIL).body[0]):
        body.pop()
    if len(body) == 1 and isinstance(body[0], ast.FunctionDef) and body[0].name == "lesson":
        fn = body[0]
        if len(fn.args.args) == 1 and isinstance(fn.args.args[0].annotation, ast.Name):
            if fn.args.args[0].annotation.id == "ClassroomRobot":
                fn.args.args[0].annotation = None
        if (not simple_def(fn) or [a.arg for a in fn.args.args] != ["robot"]
                or [ast.unparse(d) for d in fn.decorator_list] not in ([], ["classroom"])):
            fail(fn, "Use @classroom and def lesson(robot)")
        body = fn.body
    stacks, flat = [], []
    for n in body:
        if isinstance(n, ast.With) and len(n.items) == 1 and not n.items[0].optional_vars:
            hat = Located(call(n.items[0].context_expr, {"hat"}))
            if hat["op"] == "define":
                fail(n, "Define a My Block with def")
            hat["body"] = statements(n.body, issues)
            hat.line = n.lineno
            stacks.append(hat)
        elif isinstance(n, ast.FunctionDef) and simple_def(n) and not n.decorator_list:
            stacks.append(Located(node("define", n.name, ", ".join(a.arg for a in n.args.args),
                                       body=statements(n.body, issues))))
            stacks[-1].line = n.lineno
        else:
            flat.append(n)
    if flat or not stacks:
        stacks.insert(0, Located(node("start", body=statements(flat, issues))))
    return stacks
