"""Parse the small, explicit Python subset accepted by @brick_lesson.

The lesson body is data. Never call it or evaluate expressions. Only
explicitly marked recording methods run when expanding a lesson.
"""

import ast
from dataclasses import dataclass, replace
import inspect
import textwrap

from loop_timing import quick_poll
from methods import expand_methods
from sensors import GROUPS, REFLECTION, SOURCES, TOUCH, Sensor


@dataclass(frozen=True)
class Test:
    sensor: Sensor
    port: int  # zero-based
    op: str
    threshold: int


@dataclass(frozen=True)
class Expr:
    """A bounded integer expression. Sensor leaves each request one fresh sample."""
    op: str
    value: int | str | tuple[int, ...] | None = None
    args: tuple["Expr", ...] = ()

    def __str__(self):
        if self.op in ("var", "int"):
            return str(self.value)
        if self.op == "button":
            return f"button({self.value})"
        if self.op == "encoder":
            return f"motor_angle({'ABCD'[self.value.bit_length() - 1]})"
        if self.op == "lookup":
            return f"{self.value}[{self.args[0]}]"
        if self.op in SOURCES:
            return f"{self.op}({self.value + 1})"
        if self.op == "neg":
            return f"(-{self.args[0]})"
        if self.op in ("min", "max", "abs"):
            return f"{self.op}({', '.join(map(str, self.args))})"
        return f"({self.args[0]} {self.op} {self.args[1]})"

    def sensors(self):
        if self.op in SOURCES:
            yield SOURCES[self.op][0]
        for arg in self.args:
            yield from arg.sensors()

    def reads_input(self):
        return self.op in SOURCES or self.op in ("button", "encoder") or any(a.reads_input() for a in self.args)


@dataclass(frozen=True)
class Assign:
    name: str
    expr: Expr
    text: str


@dataclass(frozen=True)
class Log:
    names: tuple[str, ...]
    labels: tuple[str, ...] = ()

    @property
    def columns(self):
        return self.labels or tuple(n.split('.')[-1] for n in self.names)


@dataclass(frozen=True)
class SampleGroup:
    names: tuple[str, ...]
    sensor: Sensor
    port: int
    text: str


@dataclass(frozen=True)
class Compare:
    left: Expr
    op: str
    right: Expr


@dataclass(frozen=True)
class Logic:
    op: str
    parts: tuple["Test | Compare | Logic", ...]


@dataclass(frozen=True)
class Block:
    kind: str  # if, while or for
    text: str
    condition: Test | Compare | Logic | None
    limit: int = 0
    has_else: bool = False
    driving: bool = False
    quick_poll: bool = False


@dataclass(frozen=True)
class Marker:
    kind: str  # else, end, break or continue
    start: int  # step number of the matching block


COMPARISONS = {ast.Lt: "<", ast.LtE: "<=", ast.Eq: "==", ast.NotEq: "!=",
               ast.GtE: ">=", ast.Gt: ">"}
ARITHMETIC = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.FloorDiv: "//", ast.Mod: "%"}
VALUE_LIMIT = 32767  # Even a product of two allowed values fits in a signed DATA32.
SAMPLE_TRIES = 10
MAX_LOOP_DEPTH = 4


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


def condition_sensors(condition):
    """Count all possible sensor reads, including short-circuited tests."""
    if isinstance(condition, Test):
        yield condition.sensor
    elif isinstance(condition, Compare):
        yield from condition.left.sensors()
        yield from condition.right.sensors()
    elif isinstance(condition, Logic):
        for part in condition.parts:
            yield from condition_sensors(part)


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
    node = expand_methods(node, robot)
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
        self.timed = set()
        self.test_count = 0
        self.assigned = set()
        self.indices = []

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
        explicit = bool(call.args or call.keywords)
        port = self.port_number(call) if explicit else None
        try:
            return self.robot._sensor_port(self.method(call), port, default) - 1
        except ValueError as error:
            self.error(call, str(error))

    def port_number(self, call):
        if len(call.args) == 1 and not call.keywords:
            port = self.number(call.args[0])
        elif not call.args and len(call.keywords) == 1 and call.keywords[0].arg == "port":
            port = self.number(call.keywords[0].value)
        else:
            self.error(call, "expected one sensor port")
        if type(port) is not int or port not in range(1, 5):
            self.error(call, "choose a sensor port from 1 to 4")
        return port

    def marked(self, node, marker):
        name = self.method(node)
        if name and not name.startswith("_"):
            fn = inspect.getattr_static(type(self.robot), name, None)
            return inspect.isfunction(fn) and getattr(fn, marker, False)
        return False

    def expr(self, node, depth=0):
        if depth > 16:
            self.error(node, "split this expression across assignments")
        if isinstance(node, ast.Name):
            if node.id not in self.assigned or node.id in self.indices:
                self.error(node, f"assign {node.id} before using it on every path")
            return Expr("var", node.id)
        if isinstance(node, ast.Constant):
            if type(node.value) is not int or abs(node.value) > VALUE_LIMIT:
                self.error(node, "use integer values from -32767 to 32767")
            return Expr("int", node.value)
        method = self.method(node)
        if self.marked(node, "__brick_value__"):
            if method == "heading" and "gyro.zero" not in self.assigned:
                self.error(node, "call reset_heading() on every path first")
            return self.action(node)
        if method in SOURCES:
            return Expr(method, self.port(node, SOURCES[method][1]))
        if method == "button" and len(node.args) == 1 and not node.keywords:
            key = self.number(node.args[0])
            if type(key) is not int or not 1 <= key <= 5:
                self.error(node, "choose a button from 1 to 5. Back is reserved")
            return Expr("button", key)
        if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Tuple):
            values = tuple(self.number(item) for item in node.value.elts)
            if not 1 <= len(values) <= 16 or any(type(x) is not int or abs(x) > VALUE_LIMIT
                                                 for x in values):
                self.error(node, "use a tuple of 1 to 16 small integers")
            return Expr("lookup", values, (self.expr(node.slice, depth + 1),))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return Expr("neg", args=(self.expr(node.operand, depth + 1),))
        if isinstance(node, ast.BinOp) and type(node.op) in ARITHMETIC:
            return Expr(ARITHMETIC[type(node.op)], args=(self.expr(node.left, depth + 1),
                                                        self.expr(node.right, depth + 1)))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and not node.keywords:
            op = node.func.id
            if op in ("min", "max", "abs") and len(node.args) == (1 if op == "abs" else 2):
                return Expr(op, args=tuple(self.expr(arg, depth + 1) for arg in node.args))
        self.error(node, "use integer arithmetic (+, -, *, //, %), abs, min or max")

    def assign(self, node):
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
        group = self.method(node.value)
        if group in GROUPS and len(targets) == 1 and isinstance(targets[0], ast.Tuple):
            sensor, default = GROUPS[group]
            names = tuple(t.id for t in targets[0].elts if isinstance(t, ast.Name))
            if (len(names) != len(targets[0].elts) or len(names) != sensor.raw_count
                    or len(set(names)) != len(names)
                    or any(n in (self.name, "range", "min", "max", "abs", *self.indices)
                           for n in names)):
                self.error(node, f"assign {sensor.raw_count} distinct variables for {group}")
            self.robot._record(SampleGroup(names, sensor, self.port(node.value, default),
                                           ast.unparse(node)))
            self.assigned.update(names)
            return
        if len(targets) != 1 or not isinstance(targets[0], ast.Name):
            self.error(node, "assign to one variable")
        name = targets[0].id
        if name in (self.name, "range", "min", "max", "abs", *self.indices):
            self.error(node, "choose a different variable name")
        if isinstance(node, ast.Assign) and self.marked(node.value, "__brick_goal__"):
            expr = self.action(node.value, capture=True)
        elif isinstance(node, ast.Assign) and isinstance(node.value, ast.BoolOp):
            # Python returns the selected operand, including its sign. Keep
            # the destination untouched until the entire RHS is evaluated.
            key = f"logical.{len(self.robot._actions)}"
            op = "!=" if isinstance(node.value.op, ast.And) else "=="
            expr = Expr("var", key)
            for index, operand in enumerate(node.value.values):
                if index:
                    start = len(self.robot._actions) + 1
                    self.robot._record(Block("if", f"if {key} {op} 0",
                                             Compare(expr, op, Expr("int", 0))))
                assignment = ast.Assign([ast.Name(key, ast.Store())], operand)
                self.assign(ast.fix_missing_locations(ast.copy_location(assignment, operand)))
                if index:
                    self.robot._record(Marker("end", start))
        elif isinstance(node, ast.Assign) and (isinstance(node.value, ast.Compare)
                or isinstance(node.value, ast.UnaryOp) and isinstance(node.value.op, ast.Not)
                or self.marked(node.value, "__brick_predicate__")):
            condition = self.condition(node.value)
            start = len(self.robot._actions) + 1
            self.robot._record(Block("if", f"if {ast.unparse(node.value)}", condition, has_else=True))
            self.robot._record(Assign(name, Expr("int", 1), f"{name} = 1"))
            self.robot._record(Marker("else", start))
            self.robot._record(Assign(name, Expr("int", 0), f"{name} = 0"))
            self.robot._record(Marker("end", start))
            self.assigned.add(name)
            return
        else:
            expr = self.expr(node.value)
        if isinstance(node, ast.AugAssign):
            if type(node.op) not in ARITHMETIC:
                self.error(node, "unsupported assignment operator")
            expr = Expr(ARITHMETIC[type(node.op)], args=(self.expr(node.target), expr))
        self.robot._record(Assign(name, expr, ast.unparse(node)))
        self.assigned.add(name)

    def condition(self, node):
        if isinstance(node, ast.BoolOp):
            op = "and" if isinstance(node.op, ast.And) else "or"
            return Logic(op, tuple(self.condition(child) for child in node.values))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            return Logic("not", (self.condition(node.operand),))
        self.test_count += 1
        if self.test_count > 100:
            self.error(node, "limit of 100 sensor tests in the source")
        if self.marked(node, "__brick_predicate__"):
            return self.action(node)
        if self.method(node) == "pressed":
            return Test(TOUCH, self.port(node, 1), ">=", 50)
        if isinstance(node, ast.Compare) and len(node.ops) == 1 and type(node.ops[0]) in COMPARISONS:
            rhs, op = node.comparators[0], COMPARISONS[type(node.ops[0])]
            if self.method(node.left) == "reflection" and self.literal(rhs):
                level = self.number(rhs)
                if type(level) is not int or not 0 <= level <= 100:
                    self.error(node, "reflection threshold must be an integer from 0 to 100")
                return Test(REFLECTION, self.port(node.left, 3), op, level)
            return Compare(self.expr(node.left), op, self.expr(rhs))
        if isinstance(node, ast.Name) or self.method(node) == "button":
            return Compare(self.expr(node), "!=", Expr("int", 0))
        self.error(node, f"use {self.name}.pressed(1) or a comparison like "
                         f"{self.name}.reflection(3) < 35")

    @staticmethod
    def literal(node):
        return isinstance(node, ast.Constant) or (
            isinstance(node, ast.UnaryOp) and isinstance(node.operand, ast.Constant))

    def drive_arg(self, node, name):
        if self.literal(node):
            return self.number(node)
        expr = self.expr(node)
        if expr.reads_input():
            # Evaluate reads in Python argument order, even with reordered
            # keywords. A temporary cannot collide with a Python identifier.
            key = f"drive.{name}"
            self.robot._record(Assign(key, expr, f"{key} = {ast.unparse(node)}"))
            return Expr("var", key)
        return expr

    def action(self, node, *, capture=False):
        name = self.method(node)
        if name == "log":
            if node.keywords or not 1 <= len(node.args) <= 6:
                self.error(node, "log one to six named values")
            names, labels = [], []
            for arg in node.args:
                if not isinstance(arg, ast.Name):
                    self.error(arg, "log distinct variable names of up to 32 ASCII characters")
                column = getattr(arg, "brick_column", arg.id.split(".")[-1])
                if (not column.isidentifier() or not column.isascii() or len(column) > 32
                        or column in labels or column == "elapsed_ms"):
                    self.error(arg, "log distinct variable names of up to 32 ASCII characters")
                self.expr(arg)
                names.append(arg.id)
                labels.append(column)
            self.robot._record(Log(tuple(names), tuple(labels)))
            return
        # Resolve the method without running properties or __getattr__.
        method = inspect.getattr_static(type(self.robot), name, None) if name else None
        if (not inspect.isfunction(method) or not getattr(method, "__brick_command__", False)
                or name.startswith("_") or any(kw.arg is None for kw in node.keywords)):
            self.error(node, "expected a supported robot action")

        def argument(arg, key):
            labels = {"motor": "port", "show": "label", "led": "color",
                      "home_motor": "port", "motor_angle": "port", "reset_motor_angle": "port",
                      "motor_to": "port"}
            if name == "motors" and key in (0, 1, "first", "second") and isinstance(arg, ast.Constant):
                return arg.value
            if name in labels and key in (0, labels[name]) and isinstance(arg, ast.Constant):
                return arg.value
            if name == "show" and isinstance(key, int) and key > 0:
                if not isinstance(arg, ast.Name):
                    self.error(arg, "display a named lesson variable")
                return self.expr(arg)
            if name == "drive_straight" and key == "gyro" and isinstance(arg, ast.Constant):
                return arg.value
            if name in ("line", "pixel") and isinstance(arg, ast.Name):
                return self.expr(arg)
            if name == "drive_until_color" and isinstance(arg, ast.Name) and arg.id not in self.assigned:
                colors = ("NONE", "BLACK", "BLUE", "GREEN", "YELLOW", "RED", "WHITE", "BROWN")
                if arg.id in colors:
                    return colors.index(arg.id)
            if name == "drive":
                return self.drive_arg(arg, "seconds" if isinstance(key, int) else key)
            return self.number(arg)

        args = [argument(arg, i) for i, arg in enumerate(node.args)]
        kwargs = {}
        for kw in node.keywords:
            if kw.arg in kwargs:
                self.error(node, f"duplicate argument {kw.arg}")
            kwargs[kw.arg] = argument(kw.value, kw.arg)
        try:
            if name == "turn_to" and "gyro.zero" not in self.assigned:
                self.error(node, "call reset_heading() on every path first")
            if name == "drive" and getattr(node, "brick_wheels", False):
                return self.robot._drive_wheels(*args, **kwargs)
            builder = getattr(method, "__brick_builder__", method)
            result = builder(self.robot, *args, **kwargs)
            if name == "reset_heading" and result == "gyro.zero":
                self.assigned.add(result)
            if getattr(method, "__brick_goal__", False) and not capture:
                self.robot._require_target()
            return result
        except (ValueError, TypeError, ArithmeticError) as error:
            self.error(node, str(error))

    def loop(self, node, step):
        if node.orelse:
            self.error(node, "loop else is unsupported")
        if len(self.loops) >= MAX_LOOP_DEPTH:
            self.error(node, f"limit of {MAX_LOOP_DEPTH} nested loops")
        if isinstance(node, ast.While):
            limit = min(self.limit, getattr(node, "brick_limit", self.limit))
            block = Block("while", f"while {ast.unparse(node.test)}",
                          self.condition(node.test), limit)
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
            if node.target.id in self.assigned:
                self.error(node, "loop index would replace a lesson variable")
            self.indices.append(node.target.id)
        self.robot._record(block)
        self.loops.append(step)
        before = self.assigned.copy()
        self.statements(node.body)
        # Timings are known only after trusted commands have recorded their
        # actions. Method bodies are already expanded, including both arms.
        if block.kind == "while":
            sensors = SOURCES.keys() | GROUPS.keys() | {"button", "motor_angle"}
            if quick_poll(node, sensors, lambda call, _: call in self.timed):
                self.robot._actions[step - 1] = replace(block, quick_poll=True)
        # A while may never run. A break/continue can skip a definition.
        self.assigned = before
        if block.kind == "for":
            self.indices.pop()
        self.loops.pop()
        self.robot._finish_loop(step)

    def statements(self, body):
        for node in body:
            step = len(self.robot._actions) + 1
            if isinstance(node, ast.Expr):
                if (self.marked(node.value, "__brick_value__")
                        or self.marked(node.value, "__brick_predicate__")):
                    self.error(node, "use the sensor result in an assignment or condition")
                self.action(node.value)
                if self.loops and self.robot._takes_time(step):
                    self.timed.add(node.value)
            elif isinstance(node, (ast.Assign, ast.AugAssign)):
                self.assign(node)
            elif isinstance(node, ast.If):
                test = node.test
                invert = isinstance(test, ast.UnaryOp) and isinstance(test.op, ast.Not)
                call = test.operand if invert else test
                if self.marked(call, "__brick_goal__"):
                    result = self.action(call, capture=True)
                    condition = Compare(result, "==" if invert else "!=", Expr("int", 0))
                    step = len(self.robot._actions) + 1
                else:
                    condition = self.condition(test)
                self.robot._record(Block("if", f"if {ast.unparse(test)}",
                                         condition, has_else=bool(node.orelse)))
                before = self.assigned.copy()
                self.statements(node.body)
                yes = self.assigned
                self.assigned = before
                if node.orelse:
                    self.robot._record(Marker("else", step))
                    self.statements(node.orelse)
                self.assigned = self.assigned & yes
                self.robot._record(Marker("end", step))
            elif isinstance(node, (ast.For, ast.While)):
                self.loop(node, step)
            elif isinstance(node, (ast.Break, ast.Continue)) and self.loops:
                kind = "break" if isinstance(node, ast.Break) else "continue"
                self.robot._record(Marker(kind, self.loops[-1]))
            elif not isinstance(node, ast.Pass):
                self.error(node, f"unsupported lesson statement {type(node).__name__}")
