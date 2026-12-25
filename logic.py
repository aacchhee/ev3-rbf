"""Parse the small, explicit Python subset accepted by @brick_lesson.

The lesson body is data. Never call it or evaluate expressions. Only
explicitly marked recording methods run when expanding a lesson.
"""

import ast
from dataclasses import dataclass
import inspect
import textwrap

from sensors import REFLECTION, TOUCH, Sensor


@dataclass(frozen=True)
class Test:
    sensor: Sensor
    port: int  # zero-based
    op: str
    threshold: int


@dataclass(frozen=True)
class Logic:
    op: str
    parts: tuple["Test | Logic", ...]


@dataclass(frozen=True)
class Block:
    kind: str  # if, while or for
    text: str
    condition: Test | Logic | None
    limit: int = 0
    has_else: bool = False


@dataclass(frozen=True)
class Marker:
    kind: str  # else, end, break or continue
    start: int  # step number of the matching block


COMPARISONS = {ast.Lt: "<", ast.LtE: "<=", ast.Eq: "==", ast.NotEq: "!=",
               ast.GtE: ">=", ast.Gt: ">"}
SAMPLE_TRIES = 10
MAX_LOOP_DEPTH = 4  # one DATA8 per level, even in lessons using 28 motor bytes


def command(method):
    """Expose a trusted recording method to @brick_lesson.

    Its Python body runs once per call site at build time, even in a branch
    the brick will skip. Use calculations and recording calls only.
    """
    if (not inspect.isfunction(method) or method.__name__.startswith("_")
            or inspect.iscoroutinefunction(method) or inspect.isgeneratorfunction(method)
            or inspect.isasyncgenfunction(method)):
        raise TypeError("mark a public synchronous method with @command")
    method.__brick_command__ = True
    return method


def tests(condition):
    """Leaves in evaluation order. Used for conservative time and size limits."""
    if isinstance(condition, Test):
        yield condition
    elif isinstance(condition, Logic):
        for part in condition.parts:
            yield from tests(part)


def record(function, robot, max_iterations):
    try:
        lines, first = inspect.getsourcelines(function)
    except (OSError, TypeError) as error:
        raise ValueError("Save the @brick_lesson function in a readable .py file") from error
    source = textwrap.dedent("".join(lines))
    tree = ast.parse(source)
    node = tree.body[0]
    if (len(tree.body) != 1 or not isinstance(node, ast.FunctionDef)
            or node.name != function.__name__ or len(node.args.args) != 1
            or node.args.posonlyargs or node.args.kwonlyargs or node.args.defaults
            or node.args.vararg or node.args.kwarg):
        raise ValueError("Use a function with one robot parameter, e.g. def lesson(robot):")
    parser = _Recorder(robot, node.args.args[0].arg, max_iterations, first)
    body = node.body[1:] if ast.get_docstring(node) is not None else node.body
    parser.statements(body)


class _Recorder:
    def __init__(self, robot, name, limit, first):
        self.robot = robot
        self.name = name
        self.limit = limit
        self.first = first
        self.loops = []
        self.test_count = 0

    def error(self, node, message):
        raise ValueError(f"lesson line {self.first + node.lineno - 1}: {message}")

    def number(self, node):
        sign = 1
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            sign, node = -1, node.operand
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return sign * node.value
        self.error(node, "use a literal number in this lesson")

    def method(self, node):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name) and node.func.value.id == self.name):
            return node.func.attr
        return None

    def port(self, call, default):
        if not call.args and not call.keywords:
            return default - 1
        if len(call.args) == 1 and not call.keywords:
            port = self.number(call.args[0])
        elif not call.args and len(call.keywords) == 1 and call.keywords[0].arg == "port":
            port = self.number(call.keywords[0].value)
        else:
            self.error(call, "expected one sensor port")
        if type(port) is not int or port not in range(1, 5):
            self.error(call, "choose a sensor port from 1 to 4")
        return port - 1

    def condition(self, node):
        if isinstance(node, ast.BoolOp):
            op = "and" if isinstance(node.op, ast.And) else "or"
            return Logic(op, tuple(self.condition(child) for child in node.values))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            return Logic("not", (self.condition(node.operand),))
        self.test_count += 1
        if self.test_count > 100:
            self.error(node, "limit of 100 sensor tests in the source")
        if self.method(node) == "pressed":
            return Test(TOUCH, self.port(node, 1), ">=", 50)
        if (isinstance(node, ast.Compare) and len(node.ops) == 1
                and self.method(node.left) == "reflection"
                and type(node.ops[0]) in COMPARISONS):
            level = self.number(node.comparators[0])
            if type(level) is not int or not 0 <= level <= 100:
                self.error(node, "reflection threshold must be an integer from 0 to 100")
            return Test(REFLECTION, self.port(node.left, 3), COMPARISONS[type(node.ops[0])], level)
        self.error(node, f"use {self.name}.pressed(1) or a comparison like "
                         f"{self.name}.reflection(3) < 35")

    def action(self, node):
        name = self.method(node)
        # Resolve the method without running properties or __getattr__.
        method = inspect.getattr_static(type(self.robot), name, None) if name else None
        if (not inspect.isfunction(method) or not getattr(method, "__brick_command__", False)
                or name.startswith("_") or any(kw.arg is None for kw in node.keywords)):
            self.error(node, "expected a supported robot action")
        args = [self.number(arg) for arg in node.args]
        kwargs = {kw.arg: self.number(kw.value) for kw in node.keywords}
        try:
            method(self.robot, *args, **kwargs)
        except (ValueError, TypeError) as error:
            self.error(node, str(error))

    def loop(self, node, step):
        if node.orelse:
            self.error(node, "loop else is unsupported")
        if len(self.loops) >= MAX_LOOP_DEPTH:
            self.error(node, f"limit of {MAX_LOOP_DEPTH} nested loops")
        if isinstance(node, ast.While):
            block = Block("while", f"while {ast.unparse(node.test)} (limit {self.limit})",
                          self.condition(node.test), self.limit)
        else:
            call = node.iter
            if not (isinstance(node.target, ast.Name) and node.target.id not in (self.name, "range")
                    and isinstance(call, ast.Call) and isinstance(call.func, ast.Name)
                    and call.func.id == "range" and len(call.args) == 1 and not call.keywords):
                self.error(node, "use for _ in range(3) with a fixed count")
            count = self.number(call.args[0])
            if type(count) is not int or not 1 <= count <= 100:
                self.error(node, "repeat count must be an integer from 1 to 100")
            block = Block("for", f"repeat {count} times", None, count)
        self.robot._record(block)
        self.loops.append(step)
        self.statements(node.body)
        self.loops.pop()
        self.robot._record(Marker("end", step))

    def statements(self, body):
        for node in body:
            step = len(self.robot._actions) + 1
            if isinstance(node, ast.Expr):
                self.action(node.value)
            elif isinstance(node, ast.If):
                self.robot._record(Block("if", f"if {ast.unparse(node.test)}",
                                         self.condition(node.test), has_else=bool(node.orelse)))
                self.statements(node.body)
                if node.orelse:
                    self.robot._record(Marker("else", step))
                    self.statements(node.orelse)
                self.robot._record(Marker("end", step))
            elif isinstance(node, (ast.For, ast.While)):
                self.loop(node, step)
            elif isinstance(node, (ast.Break, ast.Continue)) and self.loops:
                kind = "break" if isinstance(node, ast.Break) else "continue"
                self.robot._record(Marker(kind, self.loops[-1]))
            elif not isinstance(node, ast.Pass):
                self.error(node, f"unsupported lesson statement {type(node).__name__}")
