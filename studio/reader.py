"""Read a student's Python into Studio steps. Nothing here runs the text.

Whatever has the same meaning in blocks becomes blocks. A few steps exist only in
Python (catalog.PYTHON). Everything else is refused with a code from problems.py.
"""

import ast
import builtins
import math
import re

from .catalog import BLOCKS, DEFAULTS, NUMBERS

BINARY = {ast.Add: "plus", ast.Sub: "minus", ast.Mult: "multiply", ast.Div: "divide",
          ast.Mod: "mod", ast.Lt: "less", ast.Gt: "greater", ast.Eq: "equal",
          ast.And: "and", ast.Or: "or"}
# Blocks have no sign for these, but "not" says the same.
OPPOSITE = {ast.GtE: "less", ast.LtE: "greater", ast.NotEq: "equal"}
VALUES = {"value", "bool"}
MODULES = ("math", "random", "studio", "time")
CONSTANTS = {("math", "pi"): math.pi, ("math", "e"): math.e, ("math", "tau"): math.tau,
             ("math", "inf"): 1_000_000_000}
BUILTINS = ("abs", "bool", "divmod", "enumerate", "float", "int", "len", "list", "max", "min", "pow", "print",
            "range", "reversed", "round", "sorted", "str", "sum", "zip")
# What the reader understands from each module, for "from math import *" and for spelling help.
LIBRARIES = {
    "math": ("acos", "asin", "atan", "ceil", "cos", "degrees", "e", "exp", "fabs", "floor", "hypot", "inf", "log",
             "log10", "log2", "pi", "pow", "radians", "sin", "sqrt", "tan", "tau", "trunc"),
    "random": ("choice", "randint", "random", "randrange", "seed", "shuffle", "uniform"),
    "time": ("monotonic", "perf_counter", "sleep", "time"), "studio": ()}
METHODS = ("append", "clear", "copy", "count", "extend", "index", "insert", "pop", "remove", "reverse", "sort")
LARGEST = 1_000_000_000         # stands in for infinity
ABSENT = {ast.ClassDef: "class", ast.Try: "try", ast.Raise: "raise", ast.Assert: "assert", ast.Dict: "{ }",
          ast.DictComp: "{ }", ast.Set: "{ }", ast.SetComp: "{ }", ast.Lambda: "lambda", ast.Yield: "yield",
          ast.YieldFrom: "yield", ast.Await: "await", ast.AsyncFunctionDef: "async",
          ast.AsyncFor: "async", ast.AsyncWith: "async", ast.NamedExpr: ":=", ast.Starred: "*",
          ast.BitAnd: "&", ast.BitOr: "|", ast.BitXor: "^", ast.LShift: "<<", ast.RShift: ">>",
          ast.Invert: "~", ast.MatMult: "@", ast.Is: "is", ast.IsNot: "is not",
          **({ast.Match: "match"} if hasattr(ast, "Match") else {})}
KEYS = {1: "up", 2: "center", 3: "down", 4: "right", 5: "left"}
LIBRARY = {"motor_angle": "degrees", "reset_motor_angle": "reset_degrees"}    # names in the standalone library
LIST_BLOCKS = {"append", "insert", "replace", "delete", "delete_all", "items", "item", "size"}


class Refusal(ValueError):
    """A line that the EV3 cannot run. The code names the explanation in locales/*.yml."""

    def __init__(self, line, message, code, **params):
        super().__init__(f"Line {line} · {message}")
        self.line, self.code, self.params = line, code, params


def refuse(n, message, code="Statement", **params):
    raise Refusal(n.lineno, message, code, **params)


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


def fixed(v):
    return type(v) in (int, float)


def add(a, b):
    if fixed(a) and fixed(b):
        return a + b
    if fixed(b):
        return node("minus", a, -b) if b < 0 else a if b == 0 else node("plus", a, b)
    return node("plus", a, b)


def subtract(a, b):
    return add(a, -b) if fixed(b) else node("minus", a, b)


def scale(a, factor):
    return a * factor if fixed(a) else node("multiply", a, factor)


def stored(n):
    """Names that a statement or function gives a value, without looking into inner functions."""
    if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
        yield n.id
    for child in ast.iter_child_nodes(n):
        if not isinstance(child, (ast.FunctionDef, ast.Lambda)):
            yield from stored(child)


def names_in(*nodes):
    return {x.id for n in nodes for x in ast.walk(n) if isinstance(x, ast.Name)}


def returns(fn):
    """The return statements of this function."""
    for n in ast.walk(fn):
        if isinstance(n, ast.Return):
            yield n


def is_words(value):
    """Whether a value is text already, so that it needs no step to turn it into text."""
    return isinstance(value, str) or isinstance(value, dict) and value["op"] in ("join", "decimals")


def listed(n):
    """An expression that makes a list."""
    if isinstance(n, (ast.List, ast.ListComp, ast.GeneratorExp, ast.Tuple)):
        return True
    if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Mult)):
        return listed(n.left) or listed(n.right)
    if isinstance(n, ast.Call):
        return (isinstance(n.func, ast.Name) and n.func.id in ("list", "sorted")
                or isinstance(n.func, ast.Attribute) and n.func.attr == "copy" and not n.args)
    return isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Slice)


def changes(v):
    """Does working out this value run one of the program's own functions?"""
    return any(b["op"] == "result" for b in inner(v))


def main_guard(n):
    return (isinstance(n, ast.If) and isinstance(n.test, ast.Compare) and isinstance(n.test.left, ast.Name)
            and n.test.left.id == "__name__")


class Place:
    """What names mean where a statement stands: at the top, or in one function."""

    def __init__(self, function=None, renamed=(), lists=(), values=()):
        self.function = function
        self.values = dict(values)      # an input that stands for one menu entry
        self.renamed = dict(renamed)    # a local name that something else uses too
        self.lists = dict(lists)        # an input that stands for a list
        self.loops = []                 # for each loop around, the name that notes a break, or None


class Reader:
    def __init__(self, tree, issues=None):
        self.issues = issues
        self.modules, self.imported = {}, {}
        self.functions, self.variants, self.wanted = {}, {}, []
        self.first = []         # lists that the program needs from the start
        self.before = None      # steps that prepare a value of the current statement
        self.waiting = None     # text that print(end="") has not finished
        self.used = {x.id for x in ast.walk(tree) if isinstance(x, ast.Name)} | {
            x.name for x in ast.walk(tree) if isinstance(x, ast.FunctionDef)} | {
            x.arg for x in ast.walk(tree) if isinstance(x, ast.arg)}
        self.under = self.fresh("count")
        self.whole = False      # statements stand in def lesson(robot)
        self.top = Place()
        self.meet(tree)
        body = self.unwrap(tree.body)
        self.body = body
        for n in body:
            if isinstance(n, ast.FunctionDef):
                if n.name in self.functions:
                    refuse(n, "Give each My Block a different name", "Twice", name=n.name)
                self.functions[n.name] = n
        self.lists, self.texts = set(), set()
        self.answers = {name: self.answer(fn) for name, fn in self.functions.items()}
        self.assigned = {}      # name -> everything it is set to
        for n in ast.walk(tree):
            if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.For, ast.comprehension)):
                targets = n.targets if isinstance(n, ast.Assign) else [n.target]
                for t in targets:
                    for x in ast.walk(t):
                        if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store):
                            self.assigned.setdefault(x.id, []).append(n)
        self.survey(tree)
        outside = [n for n in body if not isinstance(n, ast.FunctionDef)]
        self.outside = {fn: names_in(*outside, *(f for f in self.functions.values() if f is not fn))
                        for fn in self.functions.values()}

    # The outline of the program

    @staticmethod
    def meet(tree):
        """def go(r): … go(robot) calls the robot r. Use its usual name."""
        functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
        for n in ast.walk(tree):
            fn = functions.get(n.func.id) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) else None
            for a, v in zip(fn.args.args if fn else (), n.args if fn else ()):
                if isinstance(v, ast.Name) and v.id == "robot" and a.arg != "robot":
                    for x in ast.walk(fn):
                        if isinstance(x, ast.Name) and x.id == a.arg:
                            x.id = "robot"
                    a.arg = "robot"

    def unwrap(self, body):
        """Accept a saved lesson, bare statements, or a file with a main part."""
        flat = []
        for n in body:
            if main_guard(n):
                flat.extend(n.body)
            elif isinstance(n, ast.FunctionDef) and not self.whole and (n.name == "lesson" or [
                    ast.unparse(d) for d in n.decorator_list] == ["classroom"]):
                main, a = n.name, n.args
                if ([x.arg for x in a.args] != ["robot"] or a.defaults or a.vararg or a.kwarg or a.kwonlyargs
                        or [ast.unparse(d) for d in n.decorator_list] not in ([], ["classroom"])):
                    refuse(n, "Use @classroom and def lesson(robot)", "Lesson")
                self.whole = True
                flat.extend(n.body)
            else:
                flat.append(n)
        return [n for n in flat if not self.whole or ast.unparse(n) not in (f"{main}(robot)", f"{main}.run()")]

    @staticmethod
    def answer(fn):
        """What a function gives back: how many values, "list", or None for the usual single value."""
        shapes = set()
        for value in (n.value for n in returns(fn) if n.value is not None):
            if isinstance(value, ast.Tuple):
                shapes.add(len(value.elts))
            elif listed(value) or isinstance(value, ast.Name) and any(
                    isinstance(n, ast.Assign) and listed(n.value) and not isinstance(n.value, ast.Tuple)
                    and value.id in names_in(*n.targets) for n in ast.walk(fn)):
                shapes.add("list")
            else:
                shapes.add(None)
        return shapes.pop() if len(shapes) == 1 else "mixed" if shapes - {None} else None

    def own_call(self, n, shape):
        """A call of a function that gives back a list, or several values."""
        return (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in self.functions
                and (self.answers[n.func.id] == shape or shape is int and type(self.answers[n.func.id]) is int))

    def survey(self, tree):
        """Find the names of lists and of text, so that + and len() can mean the right thing."""
        for n in ast.walk(tree):
            if isinstance(n, ast.Assign) and (listed(n.value) or self.own_call(n.value, "list")):
                self.lists.update(t.id for t in n.targets if isinstance(t, ast.Name))
            if isinstance(n, ast.Assign) and isinstance(n.value, ast.Tuple) and isinstance(n.targets[0], ast.Tuple):
                self.lists.update(t.id for t, v in zip(n.targets[0].elts, n.value.elts)
                                  if isinstance(t, ast.Name) and listed(v))
            if isinstance(n, ast.AnnAssign) and n.value and listed(n.value) and isinstance(n.target, ast.Name):
                self.lists.add(n.target.id)
            elif (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in LIST_BLOCKS
                  and isinstance(n.func.value, ast.Name) and n.func.value.id == "robot"):
                name = n.args[list(BLOCKS[n.func.attr]["args"]).index("name")] if len(n.args) == len(
                    BLOCKS[n.func.attr]["args"]) else None
                if isinstance(name, ast.Constant) and isinstance(name.value, str):
                    self.lists.add(name.value)
        while True:
            before = len(self.texts), len(self.lists)
            for n in ast.walk(tree):
                if isinstance(n, ast.Assign) and self.joined(n.value):
                    self.lists.update(t.id for t in n.targets if isinstance(t, ast.Name))
                if isinstance(n, ast.Assign) and self.is_text(n.value):
                    self.texts.update(t.id for t in n.targets if isinstance(t, ast.Name))
            if before == (len(self.texts), len(self.lists)):
                break

    def joined(self, n):
        """first + second with two lists."""
        return isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add) and all(
            isinstance(x, ast.Name) and x.id in self.lists or self.joined(x) for x in (n.left, n.right))

    def is_text(self, n):
        if isinstance(n, ast.Constant):
            return isinstance(n.value, str)
        if isinstance(n, ast.Name):
            return n.id in self.texts
        if isinstance(n, ast.BinOp):
            return isinstance(n.op, (ast.Add, ast.Mult)) and (self.is_text(n.left) or self.is_text(n.right))
        if isinstance(n, ast.IfExp):
            return self.is_text(n.body)
        if isinstance(n, ast.Call):
            return (isinstance(n.func, ast.Name) and n.func.id == "str" or isinstance(n.func, ast.Attribute)
                    and isinstance(n.func.value, ast.Name) and n.func.value.id == "robot"
                    and n.func.attr in ("join", "items"))
        return isinstance(n, ast.JoinedStr)

    def fresh(self, base):
        """A name that the program does not use yet."""
        name, i = base[:28], 1
        while name in self.used:
            i += 1
            name = f"{base[:26]}_{i}"
        self.used.add(name)
        return name

    def stacks(self):
        stacks, flat = [], []
        for n in self.body:
            try:
                if isinstance(n, ast.With):
                    stacks.append(self.hat(n))
                elif isinstance(n, ast.FunctionDef):
                    stacks.append(n)
                else:
                    flat.append(n)
            except ValueError as error:
                if self.issues is None:
                    raise
                self.issues.append((error, n))
        self.waiting = self.fresh("line") if any(
            isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "print" and any(
                k.arg == "end" and not (isinstance(k.value, ast.Constant) and k.value.value in ("\n", None))
                for k in n.keywords) for b in self.body for n in ast.walk(b)) else None
        start = self.statements(flat, self.top)
        if self.waiting:
            self.first.insert(0, self.locate(node("set", self.waiting, ""), 1))
            start.append(self.locate(node("if", node("greater", node("length", node("variable", self.waiting)), 0),
                                          body=[node("print", node("variable", self.waiting))]), None))
        out = []
        for s in stacks:
            if isinstance(s, ast.FunctionDef):
                try:
                    out.append((s, self.define(s)))
                except ValueError as error:
                    if self.issues is None:
                        raise
                    self.issues.append((error, s))
            else:
                out.append((None, s))
        # Reading one function can ask for another one that works with a certain list.
        read = {}
        while self.wanted:
            fn, key = self.wanted.pop(0)
            read.setdefault(fn, []).append(self.variant(fn, key))
        out = [b for fn, block in out for b in ([block] if block else []) + read.get(fn, [])]
        spoken = [n for n in flat if not isinstance(n, (ast.Import, ast.ImportFrom)) and not (
            isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant))]
        if spoken or self.first or not out:
            out.insert(0, Located(node("start", body=self.first + start)))
        return out

    def hat(self, n):
        if len(n.items) != 1 or n.items[0].optional_vars:
            refuse(n, "Use one robot event", "Absent", name="with")
        context = n.items[0].context_expr
        if not (isinstance(context, ast.Call) and self.robot_method(context.func)):
            refuse(n, "Use one robot event", "Absent", name="with")
        block = Located(self.robot(context, {"hat"}, self.top))
        if block["op"] == "define":
            refuse(n, "Define a My Block with def")
        block["body"] = self.statements(n.body, self.top)
        block.line = n.lineno
        return block

    # Functions

    def inputs(self, fn):
        a = fn.args
        if a.vararg or a.kwarg or a.kwonlyargs or a.posonlyargs or getattr(fn, "type_params", None):
            refuse(fn, "Use plain inputs", "Absent", name="*")
        return [x.arg for x in a.args if x.arg != "robot"]

    def place(self, fn, lists=(), values=()):
        """Names a function sets are its own, unless it says global."""
        shared = {name for n in ast.walk(fn) if isinstance(n, (ast.Global, ast.Nonlocal)) for name in n.names}
        renamed = {}
        for name in dict.fromkeys(stored_in(fn)):
            if name in shared or name in self.inputs(fn):
                continue
            if name not in self.outside.get(fn, ()):
                continue
            if self.early(fn, name):
                refuse(self.early(fn, name), f"Add global {name}", "Global", name=name, function=fn.name)
            renamed[name] = self.own(fn, name)
        return Place(fn, renamed, lists, values)

    def own(self, fn, name):
        key = fn.name, name
        if key not in self.variants:
            self.variants[key] = self.fresh(f"{fn.name[:14]}_{name[:13]}")
            for group in (self.lists, self.texts):
                if name in group:
                    group.add(self.variants[key])
        return self.variants[key]

    @staticmethod
    def early(fn, name):
        """The place where a function reads its own name before it has a value."""
        for n in ast.walk(fn):
            if isinstance(n, ast.AugAssign) and isinstance(n.target, ast.Name) and n.target.id == name:
                first = n.lineno
            elif isinstance(n, ast.Name) and n.id == name and isinstance(n.ctx, ast.Load):
                first = n.lineno
            else:
                continue
            sets = [x.lineno for x in ast.walk(fn) if isinstance(x, (ast.Assign, ast.AnnAssign, ast.For))
                    and name in set(stored(x)) and name not in names_in(
                        *([x.value] if getattr(x, "value", None) else [getattr(x, "iter", x)]))
                    or isinstance(x, ast.For) and name in set(stored(x.target))]
            if not sets or min(sets) > first:
                return n
        return None

    def special(self, fn, seen=()):
        """Inputs that must be known while reading: lists, and entries of a robot menu such as "B"."""
        found = self.needs(ast.walk(fn), (fn, *seen))
        return {name: found[name] for name in self.inputs(fn) if name in found}

    def needs(self, nodes, seen=()):
        """Names used as a list or as a menu entry in some code."""
        found = {}
        for n in nodes:
            if isinstance(n, ast.Subscript) and isinstance(n.value, ast.Name):
                found[n.value.id] = "list"
            elif isinstance(n, (ast.For, ast.comprehension)):
                call = n.iter.func.id if isinstance(n.iter, ast.Call) and isinstance(n.iter.func, ast.Name) else None
                sources = n.iter.args if call == "zip" else n.iter.args[:1] if call in ("enumerate", "reversed") else [
                    n.iter]
                found.update((source.id, "list") for source in sources if isinstance(source, ast.Name))
            elif isinstance(n, ast.Compare) and isinstance(n.ops[0], (ast.Eq, ast.NotEq)):
                for a, v in ((n.left, n.comparators[0]), (n.comparators[0], n.left)):
                    if self.numbered(a) and isinstance(v, ast.Name) and v.id not in self.assigned:
                        found[v.id] = "word"
            elif isinstance(n, ast.Compare) and isinstance(n.ops[0], (ast.In, ast.NotIn)):
                if isinstance(n.comparators[0], ast.Name):
                    found[n.comparators[0].id] = "list"
            elif isinstance(n, ast.Call) and self.robot_method(n.func):
                spec = BLOCKS.get(LIBRARY.get(n.func.attr, n.func.attr), {"args": {}})["args"]
                for key, v in [*zip(spec, n.args), *((k.arg, k.value) for k in n.keywords)]:
                    if isinstance(v, ast.Name) and (isinstance(spec.get(key), list) or key == "port" and
                                                    n.func.attr == "motor"):
                        found[v.id] = "menu"
            elif isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name):
                found[n.func.value.id] = "list"
            elif isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
                if n.func.id in ("sum", "min", "max", "sorted", "list") and len(n.args) == 1 and isinstance(n.args[0], ast.Name):
                    found[n.args[0].id] = "list"
                other = self.functions.get(n.func.id)
                if other and other not in seen:
                    needs = self.special(other, seen)
                    for a, v in [*zip([a.arg for a in other.args.args], n.args),
                                 *((k.arg, k.value) for k in n.keywords)]:
                        if isinstance(v, ast.Name) and a in needs:
                            found[v.id] = needs[a]
        return found

    def define(self, fn):
        if fn.decorator_list:
            refuse(fn, "Use a plain function", "Absent", name="@")
        inputs = self.inputs(fn)
        if set(self.special(fn).values()) - {"word"}:
            return None         # read once for each list or menu entry it is called with
        block = Located(node("define", fn.name, ", ".join(inputs),
                             body=self.function_body(fn, self.place(fn))))
        block.line = fn.lineno
        return block

    def variant(self, fn, key):
        lists = {name: v for name, kind, v in key if kind == "list"}
        values = {name: v for name, kind, v in key if kind == "menu"}
        block = Located(node("define", self.variants[fn.name, key],
                             ", ".join(x for x in self.inputs(fn) if x not in lists and x not in values),
                             body=self.function_body(fn, self.place(fn, lists, values))))
        block.line = fn.lineno
        return block

    def function_body(self, fn, place):
        body = fn.body
        # A plain return at the very end changes nothing.
        if isinstance(body[-1], ast.Return) and body[-1].value is None:
            body = body[:-1]
        return self.statements(body, place)

    def gives(self, fn):
        return any(r.value is not None and not (isinstance(r.value, ast.Constant) and r.value.value is None)
                   for r in returns(fn))

    def apply(self, n, place, value):
        """Call one of the program's own functions."""
        fn = self.functions[n.func.id]
        names = self.inputs(fn)
        every = [a.arg for a in fn.args.args]
        given = {}
        if len(n.args) > len(every) or any(isinstance(a, ast.Starred) for a in n.args):
            refuse(n, f"Check the inputs for {fn.name}", "Inputs", name=fn.name)
        for name, v in [*zip(every, n.args), *((k.arg, k.value) for k in n.keywords)]:
            if name not in every or name in given:
                refuse(n, f"Check the inputs for {fn.name}", "Inputs", name=fn.name)
            given[name] = v
        for name, v in zip(every[len(every) - len(fn.args.defaults):], fn.args.defaults):
            given.setdefault(name, v)
        given.pop("robot", None)
        if set(given) != set(names):
            refuse(n, f"{fn.name} expects {len(names)} inputs", "Inputs", name=fn.name)
        if value and not self.gives(fn):
            refuse(n, f"{fn.name} returns no value", "NoReturn", name=fn.name)
        if value and self.answers[fn.name] is not None:
            refuse(n, f"{fn.name} returns several values", "ReturnMany", name=fn.name)
        needs = self.special(fn)
        key, values = [], []
        for name in names:
            v = given[name]
            source = self.list_name(v, place)
            if source is None and (listed(v) or self.own_call(v, "list")):
                source = self.named(v, place)
            if source is not None:
                key.append((name, "list", source))
            elif needs.get(name) == "word" and self.word(v, place) is None:
                values.append(self.value(v, place))
            elif needs.get(name) in ("menu", "word"):
                entry = self.choice(v, place, fn.name)
                key.append((name, "menu", entry["args"][0] if isinstance(entry, dict) else entry))
            elif needs.get(name) == "list":
                if self.is_text(v):
                    refuse(n, "The EV3 cannot take text apart", "TextPart")
                refuse(n, f"{fn.name} needs a list", "ListUse", name=fn.name)
            else:
                values.append(self.value(v, place))
        name = fn.name
        if key:
            key = tuple(key)
            if (fn.name, key) not in self.variants:
                self.variants[fn.name, key] = self.fresh("_".join(
                    [fn.name[:14], *("".join(c for c in str(v) if c.isalnum() or c == "_")[:8] for _, _, v in key)]))
                self.wanted.append((fn, key))
            name = self.variants[fn.name, key]
        packed = values.pop() if values else ""
        while values:
            packed = node("args", values.pop(), packed)
        return node("result" if value else "call", name, packed)

    # Lists

    def list_name(self, n, place):
        if not isinstance(n, ast.Name):
            return None
        name = place.renamed.get(n.id, n.id)
        return place.lists.get(n.id) or (name if name in self.lists and n.id not in (
            self.inputs(place.function) if place.function else ()) else None)

    def constant_list(self, n):
        """A list written directly into an expression. It never changes, so fill it once."""
        name = self.fresh("list")
        self.lists.add(name)
        for x in n.elts:
            self.first.append(self.locate(node("append", self.expr(x, self.top), name), n.lineno))
        return name

    def named(self, n, place):
        """The name of a list that an expression gives, after steps that build it if needed."""
        name = self.list_name(n, place)
        if name:
            return name
        if isinstance(n, (ast.List, ast.Tuple)) and n.elts and all(map(self.plain, n.elts)):
            return self.constant_list(n)
        if not listed(n) and not self.own_call(n, "list") and not self.joined(n):
            return None
        if self.before is None:
            refuse(n, "Store the list under a name first", "ListUse", name="[ ]")
        name = self.fresh("list")
        self.lists.add(name)
        steps = self.fill(name, n, place)
        self.before.extend(steps)
        return name

    def lowest(self, n, seen=()):
        """The smallest whole number an expression can be, or None if that is not certain."""
        if isinstance(n, ast.Constant):
            return n.value if type(n.value) is int else None
        if isinstance(n, ast.Name):
            if n.id in seen or n.id not in self.assigned or any(
                    n.id in [a.arg for a in fn.args.args] for fn in self.functions.values()):
                return None
            found = [self.start_of(x, n.id, (*seen, n.id)) for x in self.assigned[n.id]]
            return None if None in found else min(found)
        if isinstance(n, ast.BinOp):
            a = self.lowest(n.left, seen)
            if isinstance(n.op, ast.Sub):
                return a - n.right.value if a is not None and self.plain(n.right) and type(
                    getattr(n.right, "value", None)) is int else None
            b = self.lowest(n.right, seen)
            if isinstance(n.op, ast.Mod):
                return 0 if b is not None and b > 0 else None
            if a is None or b is None or a < 0 or b < 0:
                return None
            return a + b if isinstance(n.op, ast.Add) else a * b if isinstance(n.op, ast.Mult) else (
                0 if isinstance(n.op, ast.FloorDiv) else None)
        if isinstance(n, ast.Call) and isinstance(n.func, (ast.Name, ast.Attribute)):
            name = n.func.id if isinstance(n.func, ast.Name) else n.func.attr
            if name == "len":
                return 0
            if name in ("randint", "randrange") and n.args:
                return self.lowest(n.args[0], seen) if name == "randint" or len(n.args) > 1 else 0
        return None

    def start_of(self, n, name, seen):
        """The smallest value one statement can give a name."""
        target = n.targets[0] if isinstance(n, ast.Assign) else n.target
        if isinstance(n, (ast.For, ast.comprehension)):
            call = n.iter
            if not (isinstance(call, ast.Call) and isinstance(call.func, ast.Name)):
                return None
            if call.func.id == "enumerate" and isinstance(target, ast.Tuple) and names_in(target.elts[0]) == {name}:
                return 0
            if call.func.id == "range" and isinstance(target, ast.Name):
                if len(call.args) < 2:
                    return 0
                step = self.lowest(call.args[2], seen) if len(call.args) == 3 else 1
                if step is not None and step > 0:
                    return self.lowest(call.args[0], seen)
                last = self.lowest(call.args[1], seen)
                if last is None and isinstance(call.args[1], ast.UnaryOp) and self.plain(call.args[1]):
                    last = -call.args[1].operand.value
                return last + 1 if type(last) is int else None
            return None
        if isinstance(n, ast.AugAssign):
            if isinstance(n.op, (ast.Add, ast.Mult)):
                more = self.lowest(n.value, seen)
                return LARGEST if more is not None and more >= 0 else None      # never lower than before
            return None
        if n.value is None or not isinstance(target, ast.Name):
            return None
        return self.lowest(n.value, seen)

    @staticmethod
    def plain(n):
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            n = n.operand
        return isinstance(n, ast.Constant) and type(n.value) in (int, float, str, bool)

    def item_number(self, n, name, place):
        """Python counts from 0 and lists in Studio from 1."""
        if isinstance(n, ast.Slice):
            refuse(n.lower or n.upper or n.step or n, "Use one item at a time", "Slice")
        i = self.expr(n, place)
        size = node("size", name)
        if fixed(i):
            return size if i == -1 else node("minus", size, -i - 1) if i < 0 else i + 1
        low = self.lowest(n)
        if low is not None and low >= 0:
            return add(i, 1)
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub) and (self.lowest(n.operand) or 0) > 0:
            return node("plus", node("plus", size, i), 1)
        i = self.once(i, "position")
        return node("choose", node("less", i, 0), node("plus", node("plus", size, i), 1), add(i, 1))

    def once(self, v, name):
        """A value that is needed twice but may only be worked out once."""
        if not changes(v):
            return v
        kept = self.fresh(name)
        self.prepare(node("set", kept, v))
        return node("variable", kept)

    def prepare(self, *steps):
        if self.before is None:
            raise Refusal(self.line, "Store the value under a name first", "StoreFirst")
        self.before.extend(steps)

    def copied(self, name, source, first=None, last=None):
        """Append one list to another, all of it or the items from first to last."""
        at = self.fresh("item_number")
        step = node("append", node("item", node("variable", at), source), name)
        tests = [test for test in (first is not None and node("greater", node("variable", at), first),
                                   last is not None and node("not", node("greater", node("variable", at), last)))
                 if test]
        if tests:
            step = node("if", tests[0] if len(tests) == 1 else node("and", *tests), body=[step])
        return [node("set", at, 0), node("repeat", node("size", source), body=[node("change", at, 1), step])]

    def fill(self, name, n, place, clear=True):
        """Steps that give a list its items."""
        used = {self.list_name(x, place) for x in ast.walk(n) if isinstance(x, ast.Name)}
        adds = isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add) and self.list_name(n.left, place) == name
        if clear and name in used and not (adds and name not in {
                self.list_name(x, place) for x in ast.walk(n.right) if isinstance(x, ast.Name)}):
            # The new items are made from the old ones, so finish the new list first.
            other = self.fresh("new_list")
            self.lists.add(other)
            return [*self.fill(other, n, place), node("delete_all", name), *self.copied(name, other)]
        if clear and adds:
            return self.fill(name, n.right, place, False)
        out = [node("delete_all", name)] if clear else []
        if isinstance(n, (ast.List, ast.Tuple)):
            if any(listed(x) or self.list_name(x, place) for x in n.elts):
                refuse(n, "Put numbers or text in the list", "ListNested")
            return out + [node("append", self.expr(x, place), name) for x in n.elts]
        if isinstance(n, (ast.ListComp, ast.GeneratorExp)):
            return out + self.comprehension(name, n, place)
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Mult):
            values, times = (n.left, n.right) if isinstance(n.left, (ast.List, ast.Tuple)) else (n.right, n.left)
            if isinstance(values, (ast.List, ast.Tuple)):
                return out + [node("repeat", self.expr(times, place), body=self.fill(name, values, place, False))]
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add):
            return out + self.fill(name, n.left, place, False) + self.fill(name, n.right, place, False)
        if self.own_call(n, "list"):
            step = self.apply(n, place, False)
            return [step, *out, *self.copied(name, self.answer_name(n.func.id, "list"))]
        if self.list_name(n, place):
            if self.list_name(n, place) == name:
                refuse(n, "Use another name for the new list", "ListUse", name=name)
            return out + self.copied(name, self.list_name(n, place))
        call = n.func.id if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) else None
        if call == "list" and not n.args:
            return out
        if call in ("list", "sorted") and len(n.args) == 1:
            source = n.args[0]
            if isinstance(source, ast.Call) and isinstance(source.func, ast.Name) and source.func.id == "range":
                item = self.fresh("item")
                loop = ast.For(ast.Name(item, ast.Store()), source, [], [])
                ast.fix_missing_locations(ast.copy_location(loop, n))
                out += self.each(loop, place, [node("append", node("variable", item), name)])
            else:
                out += self.fill(name, source, place, False)
            return out + ([node("sort", name, self.descending(n))] if call == "sorted" else [])
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "copy":
            return out + self.fill(name, n.func.value, place, False)
        if isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Slice):
            source = self.named(n.value, place)
            if source is None:
                refuse(n, "The EV3 cannot take text apart", "TextPart")
            if n.slice.step is not None:
                if ast.unparse(n.slice) != "::-1":
                    refuse(n, "Use a slice without a step", "Slice")
                return out + self.backwards(name, source)
            first, last = (None if x is None else self.item_number(x, source, place)
                           for x in (n.slice.lower, n.slice.upper))
            return out + self.copied(name, source, None if first is None else add(first, -1),
                                     None if last is None else add(last, -1))
        refuse(n, "Use a list with a name", "ListUse", name=name)

    def comprehension(self, name, n, place):
        """[x * 2 for x in numbers if x > 3]"""
        if len(n.generators) != 1 or n.generators[0].is_async:
            refuse(n, "Use one loop", "ListNested")
        if listed(n.elt) or self.list_name(n.elt, place):
            refuse(n, "Put numbers or text in the list", "ListNested")
        g = n.generators[0]
        # Its variable is separate from one with the same name outside.
        renamed = dict(place.renamed)
        inside = [x for x in ast.walk(n) if isinstance(x, ast.Name)]
        for t in names_in(g.target):
            if sum(x.id == t for x in self.every_name()) > sum(x.id == t for x in inside):
                renamed[t] = self.fresh(t)
        within = Place(place.function, renamed, place.lists, place.values)
        loop = ast.copy_location(ast.For(g.target, g.iter, [], []), n)
        outside, self.before = self.before, None
        try:
            step = node("append", self.expr(n.elt, within), name)
            for test in reversed(g.ifs):
                step = node("if", self.truth(test, within), body=[step])
        finally:
            self.before = outside
        # The list to go through is read outside: [x for x in x_values].
        return self.each(loop, within, [step])

    def backwards(self, name, source):
        at = self.fresh("item_number")
        return [node("set", at, node("plus", node("size", source), 1)), node("repeat", node("size", source), body=[
            node("change", at, -1), node("append", node("item", node("variable", at), source), name)])]

    def descending(self, n):
        """sort() or sort(reverse=True)"""
        for k in n.keywords:
            if k.arg != "reverse" or not isinstance(k.value, ast.Constant):
                refuse(n, "Sort numbers up or down", "SortKey")
        return bool(n.keywords and n.keywords[0].value.value)

    def answer_name(self, function, part):
        """Where a function leaves a list or one of several values for its caller."""
        key = function, "answer", part
        if key not in self.variants:
            self.variants[key] = self.fresh(f"{function[:20]}_{part}")
            if part == "list":
                self.lists.add(self.variants[key])
        return self.variants[key]

    def method(self, n, place, target=None):
        """names.append(x) and its relatives."""
        name = self.list_name(n.func.value, place)
        op, args = n.func.attr, n.args
        size = node("size", name)
        if n.keywords and op != "sort":
            refuse(n, f"Check the inputs for {op}", "Inputs", name=op)
        counts = {"append": (1,), "insert": (2,), "pop": (0, 1), "clear": (0,), "extend": (1,), "sort": (0,),
                  "reverse": (0,), "remove": (1,)}
        if op not in counts:
            refuse(n, f"Unsupported list method: {op}", "UseValue" if op in ("index", "count", "copy") else
                   "ListMethod", name=op)
        if len(args) not in counts[op]:
            refuse(n, f"Check the inputs for {op}", "Inputs", name=op)
        if op == "sort":
            return [node("sort", name, self.descending(n))]
        if op == "reverse":
            other = self.fresh("new_list")
            self.lists.add(other)
            return [node("delete_all", other), *self.backwards(other, name), node("delete_all", name),
                    *self.copied(name, other)]
        if op == "remove":
            return [node("delete", node("find", self.expr(args[0], place), name), name)]
        if op == "append":
            if self.list_name(args[0], place) or listed(args[0]):
                refuse(n, "Put numbers or text in the list", "ListNested")
            return [node("append", self.expr(args[0], place), name)]
        if op == "insert":
            where = self.item_number(args[0], name, place)
            if not fixed(where) or where > 1:
                # Python puts an item at the nearest end when the number is too large or too small.
                where = node("least", where, add(size, 1)) if fixed(where) or where["op"] != "size" else where
            return [node("insert", self.expr(args[1], place), where, name)]
        if op == "clear":
            return [node("delete_all", name)]
        if op == "extend":
            return self.fill(name, args[0], place, False)
        where = self.once(self.item_number(args[0], name, place), "position") if args else size
        steps = [node("delete", where, name)]
        if target:
            steps.insert(0, node("set", target, node("item", where, name)))
        return steps

    # Statements

    def statements(self, body, place):
        """Read each statement. With a list of issues, note a refusal there and go on."""
        out = []
        for n in body:
            outside, self.before, self.line = self.before, [], n.lineno
            try:
                steps = self.statement(n, place)
                for block in self.before + steps:
                    out.append(self.locate(block, n.lineno))
            except ValueError as error:
                if self.issues is None:
                    raise
                self.issues.append((error, n))
            finally:
                self.before = outside
        return out

    def locate(self, block, line):
        """Steps made for one Python line all lead back to it."""
        if isinstance(block, Located):
            return block
        out = Located(block)
        out.line = line
        for field in ("body", "otherwise"):
            if field in out:
                out[field] = [self.locate(b, line) for b in out[field]]
        return out

    def statement(self, n, place):
        if isinstance(n, (ast.Pass, ast.Global, ast.Nonlocal)):
            return []
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            return self.importing(n)
        if isinstance(n, ast.Expr):
            return self.alone(n.value, place)
        if isinstance(n, ast.Assign):
            return self.assign(n, place)
        if isinstance(n, ast.AnnAssign):
            if n.value is None:
                return []
            return self.assign(ast.copy_location(ast.Assign([n.target], n.value), n), place)
        if isinstance(n, ast.AugAssign):
            return self.update(n, place)
        if isinstance(n, ast.If):
            test, body = self.truth(n.test, place), self.statements(n.body, place)
            if n.orelse:
                return [node("if_else", test, body=body, otherwise=self.statements(n.orelse, place))]
            return [node("if", test, body=body)]
        if isinstance(n, (ast.While, ast.For)):
            if not n.orelse:
                return self.loop(n, place)
            # The else part runs unless the loop was left with break.
            flag = self.fresh("found")
            return [node("set", flag, 0), *self.loop(n, place, flag),
                    node("if", node("equal", node("variable", flag), 0), body=self.statements(n.orelse, place))]
        if isinstance(n, (ast.Break, ast.Continue)):
            word = "break" if isinstance(n, ast.Break) else "continue"
            if not place.loops:
                refuse(n, f"Use {word} inside a loop", "Break", name=word)
            note = [node("set", place.loops[-1], 1)] if word == "break" and place.loops[-1] else []
            return [*note, node(word)]
        if isinstance(n, ast.Return):
            return self.leave(n, place)
        if isinstance(n, ast.Delete):
            return self.delete(n, place)
        if isinstance(n, ast.FunctionDef):
            refuse(n, "Define functions at the left margin", "Nested", name=n.name)
        if isinstance(n, ast.With):
            opened = n.items[0].context_expr
            if isinstance(opened, ast.Call) and self.robot_method(opened.func):
                refuse(n, "Events stand on their own", "Nested", name=f"robot.{opened.func.attr}")
        refuse(n, "This statement has no matching step", "Absent",
               name=ABSENT.get(type(n)) or type(n).__name__.lower())

    def loop(self, n, place, flag=None):
        place.loops.append(flag)
        try:
            if isinstance(n, ast.For):
                return self.each(n, place)
            if isinstance(n.test, ast.Constant) and n.test.value and type(n.test.value) in (bool, int):
                return [node("forever", body=self.statements(n.body, place))]
            # The condition is worked out again in every round, so nothing can be prepared before the loop.
            outside, self.before = self.before, None
            try:
                test = self.truth(n.test, place)
            finally:
                self.before = outside
            test = test["args"][0] if isinstance(test, dict) and test["op"] == "not" else (
                not test if isinstance(test, bool) else node("not", test))
            return [node("until", test, body=self.statements(n.body, place))]
        finally:
            place.loops.pop()

    def importing(self, n):
        if isinstance(n, ast.Import):
            for a in n.names:
                if a.name not in MODULES:
                    refuse(n, f"The EV3 has no {a.name}", "Import", name=a.name)
                self.modules[a.asname or a.name] = a.name
        else:
            if n.module == "robot" and [a.name for a in n.names] == ["Robot"]:
                return []
            if n.module not in MODULES:
                refuse(n, f"The EV3 has no {n.module}", "Import", name=n.module or ".")
            for a in n.names:
                if a.name == "*":
                    self.imported.update({name: (n.module, name) for name in LIBRARIES[n.module]
                                          if name not in self.functions and name not in self.assigned})
                elif n.module != "studio" and a.name not in LIBRARIES[n.module]:
                    refuse(n, f"The EV3 has no {n.module}.{a.name}", "NoFunction", name=f"{n.module}.{a.name}")
                else:
                    self.imported[a.asname or a.name] = (n.module, a.name)
        return []

    def leave(self, n, place):
        if place.function is None:
            if not self.whole or n.value is not None and not (
                    isinstance(n.value, ast.Constant) and n.value.value is None):
                refuse(n, "Use return in a function", "Return")
            return [node("stop", "this stack")]
        if n.value is None or isinstance(n.value, ast.Constant) and n.value.value is None:
            return [node("leave")]
        fn, shape = place.function, self.answers[place.function.name]
        if shape == "mixed":
            refuse(n, "Give back the same kind of value each time", "ReturnOne", name=fn.name)
        if shape == "list":
            return [*self.fill(self.answer_name(fn.name, "list"), n.value, place), node("leave")]
        if shape is not None:
            values = [self.expr(v, place) for v in n.value.elts]
            return [*(node("set", self.answer_name(fn.name, i), v) for i, v in enumerate(values, 1)), node("leave")]
        return [node("return", self.value(n.value, place))]

    def delete(self, n, place):
        out = []
        for t in n.targets:
            name = self.list_name(t.value, place) if isinstance(t, ast.Subscript) else None
            if name is None:
                refuse(n, "Delete an item of a list", "Absent", name="del")
            out.append(node("delete", self.item_number(t.slice, name, place), name))
        return out

    def alone(self, n, place):
        """An expression on a line of its own."""
        if isinstance(n, ast.Constant) and (isinstance(n.value, str) or n.value is ...):
            return []           # a docstring
        if isinstance(n, ast.Call):
            f = n.func
            if self.robot_method(f):
                return self.extra(n, place) or [self.robot(n, {"action"}, place)]
            if isinstance(f, ast.Attribute) and self.list_name(f.value, place):
                return self.method(n, place)
            if isinstance(f, ast.Name) and f.id in self.functions:
                return [self.apply(n, place, False)]
            if isinstance(f, ast.Name) and f.id == "print":
                return self.printed(n, place)
            if self.library(f, n) == ("time", "sleep"):
                return [node("wait", *self.arguments(n, place, 1))]
            if self.library(f, n) == ("random", "seed"):
                return []
            if self.library(f, n) == ("random", "shuffle") and len(n.args) == 1 and self.list_name(n.args[0], place):
                return self.shuffle(self.list_name(n.args[0], place))
            if isinstance(f, ast.Name) and f.id in ("exit", "quit") and f.id not in self.functions:
                return [node("stop", "exit program")]
        absent = ABSENT.get(type(n))
        if absent:
            refuse(n, f"The EV3 has no {absent}", "Absent", name=absent)
        value = self.expr(n, place)     # name a mistake inside it first
        if isinstance(value, dict) and isinstance(n, ast.Call):
            refuse(n, "Store or use this value", "UseValue",
                   name=n.func.attr if isinstance(n.func, ast.Attribute) else ast.unparse(n.func))
        refuse(n, "This line does nothing", "NoEffect")

    @staticmethod
    def shuffle(name):
        """Take a random item out and put it at the end, once for each item."""
        size, at = node("size", name), "shuffle_position"
        left = node("variable", "shuffle_left")
        return [node("set", "shuffle_left", size), node("repeat", size, body=[
            node("set", at, node("random", 1, left)), node("append", node("item", node("variable", at), name), name),
            node("delete", node("variable", at), name), node("change", "shuffle_left", -1)])]

    def printed(self, n, place):
        separator, end = " ", "\n"
        for k in n.keywords:
            plain = isinstance(k.value, ast.Constant) and (isinstance(k.value.value, str) or k.value.value is None)
            if k.arg == "sep" and plain:
                separator = " " if k.value.value is None else k.value.value
            elif k.arg == "end" and plain:
                end = "\n" if k.value.value is None else k.value.value
            elif k.arg != "flush":
                refuse(n, "Use print with text, sep and end", "Inputs", name="print")
        pieces = []
        for i, a in enumerate(n.args):
            if i:
                pieces.append(separator)
            pieces.extend(self.pieces(a, place))
        pieces.append(end)
        # A new line inside the text starts a new line on the screen.
        lines, text = [], None
        for piece in pieces:
            parts = piece.split("\n") if isinstance(piece, str) else [piece]
            for i, part in enumerate(parts):
                if i:
                    lines.append(text)
                    text = None
                if part != "":
                    text = part if text is None else node("join", text, part)
        if not self.waiting:
            return [node("print", "" if line is None else line) for line in lines]
        out, waiting = [], node("variable", self.waiting)
        for line in lines:
            out += [node("print", waiting if line is None else node("join", waiting, line)),
                    node("set", self.waiting, "")]
        if text is not None:
            out.append(node("set", self.waiting, node("join", waiting, text)))
        return out

    def pieces(self, n, place):
        """The parts of a text, so that a new line in one of them can be seen."""
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add) and self.is_text(n.left) and self.is_text(n.right):
            return self.pieces(n.left, place) + self.pieces(n.right, place)
        if isinstance(n, ast.JoinedStr):
            return [self.inserted(p, n, place) for p in n.values]
        return [self.written(n, place)]

    def written(self, n, place):
        """A value as text. A list is written with its brackets."""
        name = self.named(n, place)
        return node("items", name) if name else self.value(n, place)

    def store(self, target, value, place):
        """Steps that put a finished value in a variable or a list."""
        if isinstance(target, ast.Subscript):
            name = self.list_name(target.value, place)
            if name is None:
                refuse(target, "Use a list with a name", "ListUse", name=ast.unparse(target.value))
            return node("replace", self.item_number(target.slice, name, place), name, value)
        if not isinstance(target, ast.Name):
            refuse(target, "Store a value under one name", "OneName")
        if target.id == "robot":
            refuse(target, "Keep the name robot", "Name", name="robot")
        return node("set", self.name(target, place), value)

    def assign(self, n, place):
        value, targets = n.value, n.targets
        if (isinstance(value, ast.Tuple) and len(value.elts) == 2 and isinstance(targets[0], ast.Name)
                and all(isinstance(v, ast.Constant) and type(v.value) is int for v in value.elts)
                and value.col_offset == value.elts[0].col_offset):
            refuse(n, "Write a decimal point", "DecimalComma")
        if len(targets) == 1 and isinstance(targets[0], ast.Name):
            target = targets[0]
            if target.id == "robot" and isinstance(value, ast.Call):
                return []       # robot = Robot(): there is always one
            name = self.list_name(target, place)
            if name or listed(value) or self.own_call(value, "list") or self.joined(value):
                if self.list_name(value, place):
                    refuse(n, "Copy a list with list()", "ListCopy", name=ast.unparse(value))
                if name and isinstance(value, ast.Call) and isinstance(value.func, ast.Attribute) and (
                        value.func.attr in METHODS and value.func.attr != "copy"
                        and self.list_name(value.func.value, place)):
                    refuse(n, f"{value.func.attr} changes the list itself", "ListInPlace", name=value.func.attr,
                           list=ast.unparse(value.func.value))
                if not listed(value) and not self.own_call(value, "list") and not self.joined(value):
                    refuse(n, "Keep lists and other values apart", "ListName", name=target.id)
                return self.fill(name or self.name(target, place), value, place)
            if isinstance(value, ast.Name) and self.list_name(value, place):
                refuse(n, "Copy a list with list()", "ListCopy", name=value.id)
            if (isinstance(value, ast.Call) and isinstance(value.func, ast.Attribute) and value.func.attr == "pop"
                    and self.list_name(value.func.value, place)):
                return self.method(value, place, self.name(target, place))
        if len(targets) == 1 and isinstance(targets[0], (ast.Tuple, ast.List)):
            return self.several(targets[0], value, place)
        if any(isinstance(t, (ast.Tuple, ast.List)) for t in targets):
            refuse(n, "Store a value under one name", "OneName")
        value = self.value(value, place)
        if len(targets) > 1 and isinstance(value, dict):
            first = self.store(targets[0], value, place)
            if first["op"] != "set":
                refuse(n, "Store a value under one name", "OneName")
            return [first, *(self.store(t, node("variable", first["args"][0]), place) for t in targets[1:])]
        return [self.store(t, value, place) for t in targets]

    def several(self, target, value, place):
        """a, b = b, a"""
        names = target.elts
        if (isinstance(value, ast.Call) and self.robot_method(value.func) and value.func.attr == "rgb"
                and len(value.args) < 2 and len(names) == 3):
            port = self.expr(value.args[0], place) if value.args else 3
            values = [node("rgb", part, port) for part in ("red", "green", "blue")]
        elif isinstance(value, (ast.Tuple, ast.List)) and len(value.elts) == len(names):
            if any(listed(v) or self.list_name(v, place) for v in value.elts):
                # a, b = [], [] is one line for each list, unless they use each other.
                if any(names_in(t) & names_in(v) for t in names for v in value.elts):
                    refuse(target, "Give each list its own line", "OneName")
                return [step for t, v in zip(names, value.elts) for step in self.assign(
                    ast.copy_location(ast.Assign([t], v), target), place)]
            values = [self.value(v, place) for v in value.elts]
        elif self.own_call(value, len(names)):
            self.prepare(self.apply(value, place, False))
            values = [node("variable", self.answer_name(value.func.id, i)) for i in range(1, len(names) + 1)]
        elif (isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id == "divmod"
              and len(value.args) == 2 and len(names) == 2):
            a, b = (self.once(self.expr(v, place), "number") for v in value.args)
            a, b = (node("variable", self.keep(v)) if isinstance(v, dict) else v for v in (a, b))
            values = [node("math", "floor", node("divide", a, b)), node("mod", a, b)]
        elif self.list_name(value, place):
            values = [node("item", i, self.list_name(value, place)) for i in range(1, len(names) + 1)]
        else:
            refuse(target, "Give each name one value", "OneName")
        reads = [names_in(v) for v in value.elts] if isinstance(value, (ast.Tuple, ast.List)) else [set()] * len(names)
        sets = [names_in(t) for t in names]
        before, out = [], []
        for i, (t, v) in enumerate(zip(names, values)):
            # A value needed after its name has changed is kept aside first.
            if isinstance(v, dict) and (changes(v) or any(sets[k] & reads[i] for k in range(i))):
                kept = self.fresh("kept")
                before.append(node("set", kept, v))
                v = node("variable", kept)
            out.append(self.store(t, v, place))
        return before + out

    def keep(self, v):
        kept = self.fresh("kept")
        self.prepare(node("set", kept, v))
        return kept

    def update(self, n, place):
        op = type(n.op)
        target = n.target
        name = self.list_name(target, place)
        if name:
            if op is ast.Add:
                return self.fill(name, n.value, place, False)
            refuse(n, "Change one item of the list", "ListUse", name=target.id)
        if isinstance(target, ast.Subscript):
            name, ready = self.list_name(target.value, place), len(self.before)
            where = name and self.item_number(target.slice, name, place)
            if len(self.before) > ready:        # the place comes from a function, which must run once
                if where["op"] != "variable":
                    where = node("variable", self.keep(where))
                item = node("item", where, name)
                more = self.expr(n.value, place)
                if op in BINARY:
                    return [node("replace", where, name, node(BINARY[op], item, more))]
            old = ast.copy_location(ast.Subscript(target.value, target.slice, ast.Load()), n)
        elif isinstance(target, ast.Name):
            old = ast.copy_location(ast.Name(target.id, ast.Load()), n)
        else:
            refuse(n, "Store a value under one name", "OneName")
        text = self.is_text(old) or self.is_text(n.value)
        if isinstance(target, ast.Name) and op in (ast.Add, ast.Sub) and not text:
            value = self.arithmetic(n.value, place)
            if changes(value):
                # Python reads the old value first.
                name = self.name(target, place)
                return [node("set", name, node(BINARY[op], node("variable", name), value))]
            if op is ast.Sub:
                value = -value if fixed(value) else node("minus", 0, value)
            return [node("change", self.name(target, place), value)]
        return [self.store(target, self.expr(ast.copy_location(ast.BinOp(old, n.op, n.value), n), place), place)]

    # Loops

    def each(self, n, place, body=None):
        target, source = n.target, n.iter
        read = lambda: body if body is not None else self.statements(n.body, place)     # noqa: E731
        call = source.func.id if isinstance(source, ast.Call) and isinstance(source.func, ast.Name) else None
        if call == "enumerate" and [k.arg for k in source.keywords] == ["start"] and len(source.args) == 1:
            source = ast.copy_location(ast.Call(source.func, [*source.args, source.keywords[0].value], []), source)
        if call == "zip":
            return self.together(n, source, place, read)
        if isinstance(source, ast.Call) and source.keywords and call != "sorted":
            refuse(n, f"Check the inputs for {call or 'for'}", "Inputs", name=call or "for")
        backwards = False
        if call == "reversed" and len(source.args) == 1:
            backwards, source = True, source.args[0]
            call = source.func.id if isinstance(source, ast.Call) and isinstance(source.func, ast.Name) else None
        if call == "range":
            if not isinstance(target, ast.Name):
                refuse(n, "Count with one name", "OneName")
            return self.count(n, source, place, read, body is not None, backwards)
        number, start = None, 0
        if call == "enumerate" and not backwards and len(source.args) in (1, 2):
            if not (isinstance(target, ast.Tuple) and len(target.elts) == 2):
                refuse(n, "Use two names with enumerate", "For")
            number, target = target.elts
            start = self.expr(source.args[1], place) if len(source.args) == 2 else 0
            source = source.args[0]
        if not isinstance(target, ast.Name) or number is not None and not isinstance(number, ast.Name):
            refuse(n, "Use one name for the item", "For")
        before = []
        if isinstance(source, ast.Constant) and isinstance(source.value, str) and source.value:
            source = ast.copy_location(ast.List([ast.copy_location(ast.Constant(c), source) for c in source.value],
                                                ast.Load()), source)
        if body is None and number is None and self.needs(x for b in n.body for x in ast.walk(b)).get(
                target.id) == "menu":
            return self.unrolled(n, target, source, place, backwards)
        items = self.list_name(source, place)
        if items is None and (listed(source) or self.own_call(source, "list")):
            items = self.fresh("list")
            self.lists.add(items)
            before = self.fill(items, source, place)
        if items is None:
            if self.is_text(source):
                refuse(n, "The EV3 cannot take text apart", "TextPart")
            refuse(n, "Loop over range() or a list", "For")
        at, item = self.fresh(f"{target.id[:20]}_number"), self.name(target, place)
        step = [node("change", at, -1 if backwards else 1), node("set", item, node("item", node("variable", at), items))]
        if number is not None:
            step.append(node("set", self.name(number, place), add(node("variable", at), start - 1)
                             if fixed(start) else node("plus", node("minus", node("variable", at), 1), start)))
        first = add(node("size", items), 1) if backwards else 0
        return [*before, node("set", at, first), node("repeat", node("size", items), body=step + read())]

    def unrolled(self, n, target, source, place, backwards):
        """for port in ["B", "C"]: robot steps need a fixed port, so write them once for each."""
        values = self.known(source, source, ast.List)
        if not isinstance(values, (ast.List, ast.Tuple)) or not all(map(self.plain, values.elts)) or any(
                isinstance(x, (ast.Break, ast.Continue)) for b in n.body for x in ast.walk(b)):
            refuse(n, "Write the ports or colors in the line", "Direct", name=target.id)
        out, before = [], place.values.get(target.id)
        for v in values.elts[::-1] if backwards else values.elts:
            place.values[target.id] = v.value
            out += [node("set", self.name(target, place), v.value), *self.statements(n.body, place)]
        place.values.pop(target.id)
        if before is not None:
            place.values[target.id] = before
        return out

    def together(self, n, source, place, read):
        """for a, b in zip(first, second)"""
        targets = n.target.elts if isinstance(n.target, ast.Tuple) else []
        lists = [self.named(a, place) for a in source.args]
        if len(targets) != len(lists) or None in lists or source.keywords or not lists or not all(
                isinstance(t, ast.Name) for t in targets):
            refuse(n, "Use one name for each list in zip", "For")
        at, times = self.fresh("item_number"), node("size", lists[0])
        for name in lists[1:]:
            times = node("least", times, node("size", name))
        return [node("set", at, 0), node("repeat", times, body=[
            node("change", at, 1), *(node("set", self.name(t, place), node("item", node("variable", at), name))
                                     for t, name in zip(targets, lists)), *read()])]

    def count(self, n, source, place, read, counted, backwards):
        """for i in range(...)"""
        args = [self.expr(a, place) for a in source.args]
        if len(args) == 3 and isinstance(args[2], dict):
            args[2] = self.known(source.args[2], args[2])
        times = None
        if not 1 <= len(args) <= 3 or any(isinstance(a, (str, bool)) for a in args):
            refuse(n, "Check the inputs for range", "Inputs", name="range")
        start, stop, step = (0, args[0], 1) if len(args) == 1 else (*args, 1)[:3]
        if any(type(a) is float for a in args):
            refuse(n, "Use a whole number", "Whole")
        if isinstance(step, dict):
            low = self.lowest(source.args[2])
            if low is None or low < 1 or backwards:
                refuse(n, "Use a fixed step in range", "RangeStep")
            step = node("variable", self.keep(step))
            times = node("math", "ceil", node("divide", subtract(stop, start), step))
        elif type(step) is not int or step == 0:
            refuse(n, "Use a fixed step in range", "RangeStep")
        if times is not None:
            pass
        elif fixed(start) and fixed(stop):
            times = len(range(start, stop, step))
        else:
            times = subtract(stop, start) if step > 0 else subtract(start, stop)
            if abs(step) > 1:
                times = node("math", "ceil", node("divide", times, abs(step)))
        if backwards:
            times = self.once(times, "times")
            start, step = add(start, scale(add(times, -1), step)), -step
        used = counted or self.reads(n.target)
        if not used:
            return [node("repeat", times, body=read())]
        name = self.name(n.target, place)
        before = []
        if isinstance(times, dict) and (n.target.id in names_in(*source.args)):
            kept = self.fresh(f"{n.target.id[:20]}_times")
            before, times = [node("set", kept, times)], node("variable", kept)
        if n.target.id in {x for s in n.body for x in stored(s)} or (
                not (fixed(times) and times > 0) and self.elsewhere(n)):
            # Python goes on counting even if the body changes the name, and no round changes nothing.
            at = self.fresh(f"{n.target.id[:20]}_count")
            return [*before, node("set", at, subtract(start, step)), node("repeat", times, body=[
                node("change", at, step), node("set", name, node("variable", at)), *read()])]
        return [*before, node("set", name, subtract(start, step)),
                node("repeat", times, body=[node("change", name, step), *read()])]

    def known(self, n, value, kind=ast.Constant):
        """What is behind a name that is set once, such as STEP = 5."""
        found = self.assigned.get(n.id, ()) if isinstance(n, ast.Name) else ()
        if len(found) == 1 and isinstance(found[0], ast.Assign):
            if kind is ast.Constant and self.plain(found[0].value):
                return ast.literal_eval(found[0].value)
            if kind is not ast.Constant and isinstance(found[0].value, (ast.List, ast.Tuple)):
                return found[0].value
        return value

    def elsewhere(self, n):
        """Is the counter of this loop also used outside of loops that count with it?"""
        inside = {id(x) for loop in self.loops_of(n.target.id) for x in ast.walk(loop)}
        return any(x.id == n.target.id and id(x) not in inside for x in self.every_name())

    def loops_of(self, name):
        return [x for b in self.body for x in ast.walk(b) if isinstance(x, ast.For)
                and isinstance(x.target, ast.Name) and x.target.id == name]

    def reads(self, target):
        """Blocks repeat without a counter, so a counter nobody reads is no difference."""
        return any(isinstance(x, ast.Name) and x.id == target.id and (
            isinstance(x.ctx, ast.Load) or not getattr(x, "counter", False)) for x in self.every_name())

    def every_name(self):
        if not hasattr(self, "_names"):
            self._names = [x for n in self.body for x in ast.walk(n) if isinstance(x, ast.Name)]
            for n in self.body:
                for x in ast.walk(n):
                    if isinstance(x, ast.For) and isinstance(x.target, ast.Name):
                        x.target.counter = True
        return self._names

    # Values

    def name(self, n, place):
        if n.id == "_":
            place.renamed.setdefault("_", self.under)
        return place.renamed.get(n.id, n.id)

    def yes_no(self, n):
        """Is this expression certainly True or False?"""
        if isinstance(n, ast.Constant):
            return isinstance(n.value, bool)
        if isinstance(n, ast.Compare) or isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.Not):
            return True
        if isinstance(n, ast.BoolOp):
            return all(map(self.yes_no, n.values))
        if isinstance(n, ast.Name):
            return n.id in self.assigned and all(isinstance(x, ast.Assign) and not isinstance(x.value, ast.Name)
                                                 and self.yes_no(x.value) for x in self.assigned[n.id])
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
            fn = self.functions.get(n.func.id)
            return n.func.id == "bool" or fn is not None and self.gives(fn) and all(
                x.value is not None and not isinstance(x.value, (ast.Name, ast.Call)) and self.yes_no(x.value)
                for x in returns(fn))
        return isinstance(n, ast.Call) and self.robot_method(n.func) and (
            BLOCKS.get(n.func.attr, {"kind": ""})["kind"] == "bool" or n.func.attr == "button" and bool(n.args))

    def value(self, n, place):
        """A value to store or show. "a or b" gives one of the two, not True or False."""
        if isinstance(n, ast.BoolOp) and not self.yes_no(n):
            *first, last = n.values
            out = self.value(last, place)
            for item in reversed(first):
                a = self.once(self.value(item, place), "kept")
                test = a if not self.list_name(item, place) else self.truth(item, place)
                out = node("choose", test, *((a, out) if isinstance(n.op, ast.Or) else (out, a)))
            return out
        return self.expr(n, place)

    def arithmetic(self, n, place):
        """A number to calculate with. True counts as 1."""
        value = self.expr(n, place)
        if isinstance(value, bool):
            return int(value)
        return node("choose", value, 1, 0) if self.yes_no(n) else value

    def truth(self, n, place):
        """A condition. A list counts as true when it has items."""
        name = self.list_name(n, place)
        if name:
            return node("greater", node("size", name), 0)
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.Not):
            return node("not", self.truth(n.operand, place))
        return self.expr(n, place)

    def arguments(self, n, place, *counts):
        if n.keywords or len(n.args) not in counts or any(isinstance(a, ast.Starred) for a in n.args):
            name = n.func.attr if isinstance(n.func, ast.Attribute) else ast.unparse(n.func)
            refuse(n, f"Check the inputs for {name}", "Inputs", name=name)
        return [self.value(a, place) for a in n.args]

    def library(self, f, n):
        """(module, name) of an imported function, or None."""
        if isinstance(f, ast.Name) and f.id in self.imported:
            return self.imported[f.id]
        if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name):
            if f.value.id in self.modules:
                return self.modules[f.value.id], f.attr
            if f.value.id in MODULES and f.value.id not in self.used_as_name():
                refuse(n, f"Write import {f.value.id} at the top", "NeedImport", name=f.value.id)
        return None

    def used_as_name(self):
        return {x.id for x in self.every_name() if isinstance(x.ctx, ast.Store)}

    @staticmethod
    def robot_method(f):
        return isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id == "robot"

    def expr(self, n, place):
        if isinstance(n, ast.Constant):
            if type(n.value) in (int, float, str, bool):
                return n.value
            refuse(n, "Use a number, text, True or False", "NoneValue" if n.value is None else "Absent",
                   name=ast.unparse(n))
        if isinstance(n, ast.Name):
            return self.read(n, place)
        if isinstance(n, ast.Call):
            return self.call(n, place)
        if isinstance(n, ast.UnaryOp):
            if isinstance(n.op, ast.Not):
                return node("not", self.truth(n.operand, place))
            if isinstance(n.op, ast.UAdd):
                return self.expr(n.operand, place)
            if isinstance(n.op, ast.USub):
                value = self.expr(n.operand, place)
                return -value if fixed(value) else node("minus", 0, value)
        if isinstance(n, ast.Compare):
            return self.comparison(n, place)
        if isinstance(n, ast.BinOp):
            return self.calculation(n, place)
        if isinstance(n, ast.BoolOp):
            first, *rest = n.values
            a = self.truth(first, place)
            for item in rest:
                a = node(BINARY[type(n.op)], a, self.truth(item, place))
            return a
        if isinstance(n, ast.IfExp):
            return node("choose", self.truth(n.test, place), self.value(n.body, place), self.value(n.orelse, place))
        if isinstance(n, ast.JoinedStr):
            return self.formatted(n, place)
        if isinstance(n, ast.Subscript):
            name = self.list_name(n.value, place)
            if name:
                return node("item", self.item_number(n.slice, name, place), name)
            if listed(n.value) and not isinstance(n.slice, ast.Slice):
                name = self.named(n.value, place)
                return node("item", self.item_number(n.slice, name, place), name)
            if self.is_text(n.value):
                refuse(n, "The EV3 cannot take text apart", "TextPart")
            refuse(n, "Use a list with a name", "ListUse", name=ast.unparse(n.value))
        if isinstance(n, ast.Attribute):
            found = self.library(n, n)
            if found in CONSTANTS:
                return CONSTANTS[found]
            if self.robot_method(n):
                if n.attr in BLOCKS or n.attr == "drive":
                    refuse(n, f"Add () after {n.attr}", "NeedCall", name=n.attr)
                refuse(n, f"Unsupported robot method here: {n.attr}", "Method", name=n.attr)
            self.stranger(n)
        if isinstance(n, (ast.List, ast.Tuple, ast.ListComp)):
            refuse(n, "Store the list under a name first",
                   "DecimalComma" if isinstance(n, ast.Tuple) and all(isinstance(v, ast.Constant) for v in n.elts)
                   else "ListUse", name="[ ]")
        op = n.op if isinstance(n, ast.UnaryOp) else n
        refuse(n, "Use a value, variable or supported operator", "Absent",
               name=ABSENT.get(type(op)) or type(n).__name__)

    def stranger(self, f):
        """A method of something that is neither the robot nor a list."""
        owner = f.value.id if isinstance(f.value, ast.Name) else None
        if self.is_text(f.value):
            refuse(f, f"Unsupported text method: {f.attr}", "TextMethod", name=f.attr)
        refuse(f, f"Unknown name: {ast.unparse(f)}", "Unknown", name=ast.unparse(f)[:40], owner=owner)

    def read(self, n, place):
        if self.imported.get(n.id) in CONSTANTS:
            return CONSTANTS[self.imported[n.id]]
        inputs = self.inputs(place.function) if place.function else ()
        if self.list_name(n, place):
            refuse(n, "Use one item of the list", "ListUse", name=n.id)
        if n.id in place.values:
            return place.values[n.id]
        if n.id in self.functions and n.id not in inputs and n.id not in self.assigned:
            refuse(n, f"Add () after {n.id}", "NeedCall", name=n.id)
        if n.id == "robot" or n.id in self.modules:
            refuse(n, f"{n.id} is not a value", "Unknown", name=n.id, owner=n.id)
        return node("variable", self.name(n, place))

    def comparison(self, n, place):
        parts, sides = [], [n.left, *n.comparators]
        for op, left, right in zip(n.ops, sides, sides[1:]):
            parts.append(self.compared(type(op), left, right, place, n))
        if len(parts) > 1 and any(changes(self.expr(s, place)) for s in sides[1:-1]
                                  if not listed(s) and not self.list_name(s, place)):
            refuse(n, "Store the middle value first", "Between")
        out = parts[0]
        for p in parts[1:]:
            out = node("and", out, p)
        return out

    def compared(self, op, left, right, place, n):
        if op in (ast.In, ast.NotIn):
            out = self.member(left, right, place, n)
            return node("not", out) if op is ast.NotIn else out
        if op in (ast.Is, ast.IsNot):
            if isinstance(right, ast.Constant) and isinstance(right.value, bool):
                op = ast.Eq if op is ast.Is else ast.NotEq
            else:
                code = "NoneValue" if isinstance(right, ast.Constant) and right.value is None else "Absent"
                refuse(n, "Compare with ==", code, name="is")
        for a, b in ((left, right), (right, left)):
            # robot.color() gives a number. Its name is what a student means.
            kind, word = self.numbered(a), self.word(b, place)
            if kind and op in (ast.Eq, ast.NotEq) and (word is not None or self.is_text(b)):
                if word not in NUMBERS[kind]:
                    refuse(n, f"Choose a {kind}", "Option", name=f"robot.{kind}", options=", ".join(NUMBERS[kind]))
                if isinstance(a, ast.Call) and word in BLOCKS[kind + "_is"]["args"][kind]:
                    out = node("color_is", *self.robot(a, VALUES, place)["args"], word) if kind == "color" else (
                        node("button_is", word, "pressed"))
                else:
                    out = node("equal", self.expr(a, place), NUMBERS[kind].index(word))
                return out if op is ast.Eq else node("not", out)
            # names == [] asks whether the list is empty.
            if self.list_name(a, place):
                if isinstance(b, ast.List) and not b.elts and op in (ast.Eq, ast.NotEq):
                    out = node("equal", node("size", self.list_name(a, place)), 0)
                    return out if op is ast.Eq else node("not", out)
                refuse(n, "Compare one item of the list", "ListUse", name=ast.unparse(a))
        a, b = self.expr(left, place), self.expr(right, place)
        if op in OPPOSITE:
            return node("not", node(OPPOSITE[op], a, b))
        return node(BINARY[op], a, b)

    def numbered(self, n, seen=()):
        """Is this the number of a color or of a button on the brick?"""
        if isinstance(n, ast.Call) and self.robot_method(n.func) and n.func.attr in NUMBERS:
            return n.func.attr if n.func.attr == "color" or not n.args else None
        if isinstance(n, ast.Name) and n.id not in seen and n.id in self.assigned:
            kinds = {self.numbered(x.value, (*seen, n.id)) if isinstance(x, ast.Assign) else None
                     for x in self.assigned[n.id]
                     if not isinstance(getattr(x, "value", None), ast.Constant)}
            return kinds.pop() if len(kinds) == 1 else None
        return None

    def word(self, n, place):
        """The text that an expression certainly is."""
        if isinstance(n, ast.Name) and n.id in place.values:
            n = ast.Constant(place.values[n.id])
        value = n.value if isinstance(n, ast.Constant) else self.known(n, None)
        return value if isinstance(value, str) else None

    def member(self, left, right, place, n):
        name = self.list_name(right, place)
        value = self.expr(left, place)
        words = self.known(right, right, ast.List)
        if self.numbered(left) and isinstance(words, (ast.List, ast.Tuple, ast.Set)) and words.elts and all(
                map(self.is_text, words.elts)):
            right = words
            tests = [self.compared(ast.Eq, left, x, place, n) for x in right.elts]
            return tests[0] if len(tests) == 1 else self.any_of(tests)
        if isinstance(right, ast.Call) and isinstance(right.func, ast.Name) and right.func.id == "range" and (
                len(right.args) in (1, 2)):
            value = self.once(value, "kept")
            low, high = (0, *[self.expr(a, place) for a in right.args])[-2:]
            return node("and", node("not", node("less", value, low)), node("less", value, high))
        if name is None and listed(right) and not isinstance(right, (ast.List, ast.Tuple)):
            name = self.named(right, place)
        if name:
            return node("contains", value, name)
        if isinstance(right, (ast.List, ast.Tuple, ast.Set)) and right.elts:
            if isinstance(value, dict) and value["op"] not in ("variable", "item"):
                return node("contains", value, self.constant_list(right)) if all(
                    self.plain(x) for x in right.elts) else refuse(n, "Store the value first", "ListUse", name="in")
            return self.any_of([node("equal", value, self.expr(x, place)) for x in right.elts])
        if self.is_text(right):
            refuse(n, "The EV3 cannot take text apart", "TextPart")
        refuse(n, "Use in with a list", "ListUse", name="in")

    @staticmethod
    def any_of(tests):
        out = tests[0]
        for t in tests[1:]:
            out = node("or", out, t)
        return out

    def calculation(self, n, place):
        op = type(n.op)
        if self.list_name(n.left, place) or self.list_name(n.right, place) or listed(n):
            refuse(n, "Store the list under a name first", "ListUse", name="+")
        if op is ast.Mod and self.is_text(n.left):
            refuse(n, "Use an f-string", "OldFormat")
        if op is ast.Mult and (self.is_text(n.left) or self.is_text(n.right)):
            text, times = (n.left, n.right) if self.is_text(n.left) else (n.right, n.left)
            return node("copies", self.expr(text, place), self.expr(times, place))
        a, b = self.arithmetic(n.left, place), self.arithmetic(n.right, place)
        if op is ast.Add and self.is_text(n.left) and self.is_text(n.right):
            return node("join", a, b)
        if op is ast.FloorDiv:
            return node("math", "floor", node("divide", a, b))
        if op is ast.Pow:
            return self.power(a, b)
        if op in BINARY:
            return node(BINARY[op], a, b)
        refuse(n, "Use a supported operator", "Absent", name=ABSENT.get(op, op.__name__))

    @staticmethod
    def power(a, b):
        if b == 2 and fixed(b) and (fixed(a) or a["op"] == "variable" if isinstance(a, dict) or fixed(a) else False):
            return node("multiply", a, a)
        if b == .5 and fixed(b):
            return node("math", "sqrt", a)
        if a == 10 and fixed(a):
            return node("math", "pow10", b)
        return node("power", a, b)

    def formatted(self, n, place):
        text = None
        for part in n.values:
            piece = self.inserted(part, n, place)
            text = piece if text is None else node("join", text, piece)
        if text is None:
            return ""
        return text if is_words(text) or len(n.values) > 1 else node("join", text, "")

    def inserted(self, part, n, place):
        """One part of an f-string."""
        if isinstance(part, ast.Constant):
            return part.value
        if part.conversion not in (-1, 115):
            refuse(n, "Use a plain value in the f-string", "Format", name="=" if part.conversion == 114 else "!a")
        spec = ast.unparse(part.format_spec)[2:-1] if part.format_spec else ""
        piece = self.written(part.value, place)
        if not spec or spec == "d":
            return piece
        found = re.fullmatch(r"(0?)(\d{0,2})(?:\.(\d))?([df]?)", spec)
        if self.is_text(part.value) or not found or found[3] and not found[4] or int(found[2] or 0) > 20:
            refuse(n, "Use a format such as .1f", "Format", name=":" + spec)
        places = found[3] or ("6" if found[4] == "f" else "0")
        return node("decimals", piece, f"{found[1]}{found[2]}.{places}f")

    # Calls that give a value

    def call(self, n, place):
        f = n.func
        if self.robot_method(f):
            return self.sensor(n, place) or self.robot(n, VALUES, place)
        found = self.library(f, n)
        if found:
            return self.imported_call(n, found, place)
        if isinstance(f, ast.Attribute):
            name = self.list_name(f.value, place)
            if name and f.attr == "pop":
                kept = self.fresh("item")
                self.prepare(*self.method(n, place, kept))
                return node("variable", kept)
            if name and f.attr in ("index", "count") and len(n.args) == 1 and not n.keywords:
                value = self.expr(n.args[0], place)
                return node("occurs", value, name) if f.attr == "count" else node("minus", node("find", value, name), 1)
            if name:
                if f.attr in ("append", "insert", "clear", "extend", "sort", "reverse", "remove"):
                    refuse(n, f"{f.attr} changes the list and returns no value", "NoReturn", name=f.attr)
                refuse(n, f"Unsupported list method: {f.attr}", "ListMethod", name=f.attr)
            if f.attr == "format":
                refuse(n, "Use an f-string", "OldFormat")
            self.stranger(f)
        if not isinstance(f, ast.Name):
            refuse(n, "Call a function by its name", "Unknown", name=ast.unparse(f)[:40], owner=None)
        if f.id in self.functions:
            return self.apply(n, place, True)
        if f.id in BUILTINS:
            return self.builtin(n, place)
        if f.id == "input":
            refuse(n, "The EV3 has no keyboard", "Input")
        if f.id == "open":
            refuse(n, "The EV3 cannot open files here", "Absent", name="open")
        if f.id in BLOCKS:
            refuse(n, f"Write robot.{f.id}", "NeedRobot", name=f.id)
        for module in MODULES:
            if f.id in LIBRARIES[module]:
                refuse(n, f"Write from {module} import {f.id}", "NeedFrom", name=f.id, module=module)
        if f.id in self.assigned:
            refuse(n, f"{f.id} is not a function", "NotFunction", name=f.id)
        if hasattr(builtins, f.id):
            refuse(n, f"The EV3 has no {f.id}()", "Absent", name=f"{f.id}()")
        refuse(n, f"Unknown name: {f.id}", "Unknown", name=f.id, owner=None)

    def builtin(self, n, place):
        name, args = n.func.id, n.args
        first = args[0] if args else None
        source = self.list_name(first, place) if first is not None else None
        if name in ("len", "sum", "min", "max") and len(args) == 1 and not n.keywords and not source and (
                listed(first) and not isinstance(first, (ast.List, ast.Tuple)) or self.own_call(first, "list")):
            source = self.named(first, place)
        if name in ("print", "range", "list", "zip", "enumerate", "reversed", "sorted", "divmod"):
            refuse(n, f"{name} gives no value here", "NoReturn" if name == "print" else "ListUse", name=name)
        if name in ("len", "sum", "min", "max") and len(args) == 1 and not n.keywords:
            if source:
                return node({"len": "size", "sum": "total", "min": "lowest", "max": "highest"}[name], source)
            if name == "len" and not listed(first):
                return node("length", self.expr(first, place))
            if isinstance(first, (ast.List, ast.Tuple)) and first.elts:
                args = first.elts
                if name == "len":
                    return len(args)
            else:
                refuse(n, f"Give {name} a list with a name", "ListUse", name=name)
        elif name == "sum":
            refuse(n, "Give sum a list", "ListUse", name=name)
        if name in ("min", "max", "sum"):
            if n.keywords or not args:
                refuse(n, f"Check the inputs for {name}", "Inputs", name=name)
            op = {"min": "least", "max": "most", "sum": "plus"}[name]
            out = self.arithmetic(args[0], place)
            for a in args[1:]:
                out = node(op, out, self.arithmetic(a, place))
            return out
        if name == "str":
            if len(args) != 1 or n.keywords:
                refuse(n, "Check the inputs for str", "Inputs", name="str")
            value = self.written(first, place)
            return value if is_words(value) else node("join", value, "")
        if name == "round":
            value, *places = self.arguments(n, place, 1, 2)
            if places and places != [0]:
                if type(places[0]) is not int or not 0 < places[0] <= 6:
                    refuse(n, "Use up to 6 decimals", "Format", name="round")
                return node("divide", node("round", node("multiply", value, 10 ** places[0])), 10 ** places[0])
            return node("round", value)
        if name == "float" and first is not None and isinstance(first, ast.Constant) and isinstance(
                first.value, str) and first.value.strip("+-").lower() in ("inf", "infinity"):
            return -LARGEST if first.value.startswith("-") else LARGEST
        if name in ("int", "float") and self.yes_no(first) and first is not None:
            return self.arithmetic(first, place)
        values = self.arguments(n, place, *((2,) if name == "pow" else (1,)))
        if name in ("int", "float", "abs") and self.is_text(first) and not isinstance(first, ast.Constant):
            refuse(n, "Text cannot become a number on the EV3", "ConvertText")
        value = values[0]
        if name == "pow":
            return self.power(*values)
        if name == "abs":
            return node("math", "abs", value)
        if name == "bool":
            return node("not", node("not", self.truth(first, place)))
        if isinstance(value, str):
            try:
                return int(value) if name == "int" else float(value)
            except ValueError:
                refuse(n, "This text is not a number", "NotNumber")
        if name == "int":
            if fixed(value):
                return int(value)
            whole = isinstance(value, dict) and value["op"] in ("round", "random", "length", "size", "trunc")
            return value if whole else node("trunc", value)
        return value if fixed(value) else node("plus", value, 0)      # float

    def imported_call(self, n, found, place):
        module, name = found
        if found == ("random", "choice") and len(n.args) == 1:
            source = self.named(n.args[0], place)
            if source is None:
                refuse(n, "Give choice a list", "ListUse", name="choice")
            return node("item", node("random", 1, node("size", source)), source)
        get = lambda *counts: self.arguments(n, place, *counts)     # noqa: E731
        if module == "random":
            if name == "randint":
                return node("random", *get(2))
            if name == "randrange":
                low, high = (0, *get(1, 2))[-2:]
                return node("random", low, add(high, -1))
            if name == "random":
                get(0)
                return node("divide", node("random", 0, 999999), 1000000)
            if name == "uniform":
                low, high = get(2)
                part = node("divide", node("random", 0, 1000000), 1000000)
                return add(low, node("multiply", subtract(high, low), part)) if fixed(low) and low >= 0 else node(
                    "plus", low, node("multiply", subtract(high, low), part))
        if module == "time" and name in ("time", "monotonic", "perf_counter"):
            get(0)
            return node("timer")
        if module == "time" and name == "sleep":
            refuse(n, "sleep returns no value", "NoReturn", name="sleep")
        if module == "math":
            if name in ("floor", "ceil", "sqrt", "exp"):
                return node("math", name, *get(1))
            if name == "fabs":
                return node("math", "abs", *get(1))
            if name == "trunc":
                return node("trunc", *get(1))
            if name == "log10":
                return node("math", "log", *get(1))
            if name == "log":
                value, *base = get(1, 2)
                out = node("math", "ln", value)
                return node("divide", out, node("math", "ln", base[0])) if base else out
            if name == "log2":
                return node("divide", node("math", "ln", *get(1)), math.log(2))
            if name in ("sin", "cos", "tan"):
                return node("math", name, self.degrees(get(1)[0]))
            if name in ("asin", "acos", "atan"):
                return scale(node("math", name, *get(1)), math.pi / 180)
            if name == "degrees":
                return self.degrees(get(1)[0])
            if name == "radians":
                return scale(get(1)[0], math.pi / 180)
            if name == "pow":
                return self.power(*get(2))
            if name == "hypot":
                a, b = get(2)
                return node("math", "sqrt", node("plus", self.power(a, 2), self.power(b, 2)))
        refuse(n, f"The EV3 has no {module}.{name}", "NoFunction", name=f"{module}.{name}")

    @staticmethod
    def degrees(x):
        """Blocks count angles in degrees, Python's math in radians."""
        if isinstance(x, dict) and x["op"] == "multiply" and x["args"][1] == math.pi / 180:
            return x["args"][0]
        return scale(x, 180 / math.pi)

    # Robot methods

    def drive(self, n, place):
        """The existing Robot.drive scales steering left-positive, from -200 to 200."""
        kw = {k.arg: self.expr(k.value, place) for k in n.keywords}
        if (len(kw) != len(n.keywords) or set(kw) - {"seconds", "degrees", "rotations", "speed", "turn"}
                or len(n.args) > 1 or ("seconds" in kw and n.args)):
            refuse(n, "Use one duration, speed and turn", "Inputs", name="drive")
        if n.args:
            kw["seconds"] = self.expr(n.args[0], place)
        units = set(kw) & {"seconds", "degrees", "rotations"}
        if len(units) != 1:
            refuse(n, "Use seconds, degrees or rotations", "Inputs", name="drive")
        unit = units.pop()
        turn = kw.get("turn", 0)
        if isinstance(turn, dict):
            turn = node("divide", node("minus", 0, turn), 2)
        elif type(turn) is not int or not -200 <= turn <= 200:
            refuse(n, "Use an integer turn from -200 to 200", "Turn")
        else:
            turn = -turn // 2 if turn % 2 == 0 else -turn / 2
        return node("drive", turn, kw[unit], unit, kw.get("speed", 25))

    def keywords(self, n, *names):
        """The inputs of a library method by name, or None if it is not that call."""
        given = dict(zip(names, n.args))
        given.update((k.arg, k.value) for k in n.keywords)
        return given if len(n.args) <= len(names) and set(given) <= set(names) and len(given) == len(n.args) + len(
            n.keywords) else None

    def extra(self, n, place):
        """Actions of the standalone Robot library that blocks can do too."""
        op = n.func.attr
        value = lambda v: self.expr(v, place)      # noqa: E731
        if op == "clear_screen":
            return [node("clear", *self.arguments(n, place, 0))]
        if op == "reset_motor_angle":
            self.arguments(n, place, 1)
            return [node("reset_degrees", self.choice(n.args[0], place, op))]
        if op == "motor" and {k.arg for k in n.keywords} & {"seconds", "degrees", "rotations"}:
            given = self.keywords(n, "port", "speed", "seconds", "degrees", "rotations")
            units = given and set(given) & {"seconds", "degrees", "rotations"}
            if not given or len(units) != 1 or "port" not in given or len(n.args) > 1:
                refuse(n, "Use seconds, degrees or rotations", "Inputs", name="motor")
            unit = units.pop()
            return [node("motor_at", self.choice(given["port"], place, op), value(given[unit]), unit,
                         value(given["speed"]) if "speed" in given else 25)]
        if op == "beep" and any(k.arg == "volume" for k in n.keywords):
            given = self.keywords(n, "hz", "seconds", "volume")
            if given is None or len(n.args) > 2:
                refuse(n, "Check the beep inputs", "Inputs", name="beep")
            return [node("volume", value(given["volume"])), node(
                "beep", *(value(given[k]) if k in given else d for k, d in (("hz", 440), ("seconds", .15))))]
        if op == "wait_for_touch" and not n.keywords:
            return [node("wait_touch", *(self.arguments(n, place, 0, 1) or [1]), "pressed")]
        if op == "wait_for_reflection":
            given = self.keywords(n, "port", "below")
            if given is None or "below" not in given:
                refuse(n, "Check the wait_for_reflection inputs", "Inputs", name=op)
            return [node("wait_until", node("light_is", value(given["port"]) if "port" in given else 3, "<",
                                            value(given["below"])))]
        return None

    def sensor(self, n, place):
        """Readings of the standalone Robot library that have another name in blocks."""
        op = n.func.attr
        if op == "distance_mm":
            return node("distance", *(self.arguments(n, place, 0, 1) or [4]), "mm")
        if op == "motor_angle":
            self.arguments(n, place, 1)
            return node("degrees", self.choice(n.args[0], place, op))
        if op == "button" and len(n.args) == 1:
            key = self.expr(n.args[0], place)
            if fixed(key) and key in KEYS or key in KEYS.values():
                return node("button_is", KEYS.get(key, key), "pressed")
            refuse(n, "Use a key from 1 to 5", "Option", name="button", options=", ".join(KEYS.values()))
        return None

    def robot(self, n, kinds, place):
        op = n.func.attr
        if op == "drive" and "action" in kinds and len(n.args) < 2:
            return self.drive(n, place)
        if op not in BLOCKS:
            refuse(n, f"Unsupported robot method here: {op}", "Method", name=op)
        kind = BLOCKS[op]["kind"]
        if kind not in kinds:
            if "action" in kinds and kind in VALUES:
                refuse(n, "Store or use this value", "UseValue", name=op)
            if kind == "hat":
                refuse(n, f"Write with robot.{op}", "NeedWith", name=op)
            refuse(n, f"Unsupported robot method here: {op}", "NoReturn" if kind == "action" else "Method", name=op)
        params = BLOCKS[op]["args"]
        if len(n.args) > len(params):
            if op == "wait" and len(n.args) == 2 and all(isinstance(a, ast.Constant) for a in n.args):
                refuse(n, "Write a decimal point", "DecimalComma")
            refuse(n, f"Too many inputs for {op}", "Inputs", name=op)
        args = dict(zip(params, n.args))
        for kw in n.keywords:
            if kw.arg not in params or kw.arg in args:
                refuse(n, f"Check the {op} inputs", "Inputs", name=op)
            args[kw.arg] = kw.value
        values = []
        for key, default in params.items():
            if key in args:
                values.append(self.input(args[key], key, default, op, place))
            elif (op, key) in DEFAULTS:
                values.append(default[0] if isinstance(default, list) else default)
            else:
                refuse(n, f"{op} needs {key}", "Inputs", name=op)
        return node(op, *values)

    def input(self, n, key, default, op, place):
        if isinstance(default, str) and default.startswith("@"):
            name = self.list_name(n, place)     # robot.append(5, scores) means the list itself
            if name:
                return name
        elif not isinstance(default, list) and key in ("text", "a", "b"):
            return self.written(n, place)
        elif isinstance(default, list):
            return self.choice(n, place, op)
        return self.expr(n, place)

    def choice(self, n, place, op):
        """A menu needs its value while reading. PORT = "B" at the top is good style."""
        if isinstance(n, ast.Name) and n.id in place.values:
            return place.values[n.id]
        if isinstance(n, ast.Name) and n.id not in (self.inputs(place.function) if place.function else ()):
            values = [x.value for s in self.body for x in ast.walk(s) if isinstance(x, ast.Assign)
                      and any(isinstance(t, ast.Name) and t.id == n.id for t in x.targets)]
            if len(values) == 1 and isinstance(values[0], ast.Constant):
                return values[0].value
        value = self.expr(n, place)
        if isinstance(value, dict) and n.id not in self.menu_words() if isinstance(n, ast.Name) else isinstance(
                value, dict):
            refuse(n, f"Write this input of {op} directly", "Direct", name=op)
        return value

    @staticmethod
    def menu_words():
        return {word for spec in BLOCKS.values() for v in spec["args"].values() if isinstance(v, list) for word in v}


def stored_in(fn):
    for n in fn.body:
        yield from stored(n)


def inner(v):
    """A value and the values inside it."""
    if isinstance(v, dict):
        yield v
        for a in v["args"]:
            yield from inner(a)
