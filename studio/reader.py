"""Read a student's Python into Studio steps. Nothing here runs the text.

Whatever has the same meaning in blocks becomes blocks. A few steps exist only in
Python (catalog.PYTHON). Everything else is refused with a code from problems.py.
"""

import ast
import math

from .catalog import BLOCKS, DEFAULTS

BINARY = {ast.Add: "plus", ast.Sub: "minus", ast.Mult: "multiply", ast.Div: "divide",
          ast.Mod: "mod", ast.Lt: "less", ast.Gt: "greater", ast.Eq: "equal",
          ast.And: "and", ast.Or: "or"}
# Blocks have no sign for these, but "not" says the same.
OPPOSITE = {ast.GtE: "less", ast.LtE: "greater", ast.NotEq: "equal"}
VALUES = {"value", "bool"}
MODULES = ("math", "random", "studio", "time")
CONSTANTS = {("math", "pi"): math.pi, ("math", "e"): math.e, ("math", "tau"): math.tau}
BUILTINS = ("abs", "bool", "float", "int", "len", "list", "max", "min", "pow", "print", "range", "round",
            "str", "sum")
ABSENT = {ast.ClassDef: "class", ast.Try: "try", ast.Raise: "raise", ast.Assert: "assert", ast.Dict: "{ }",
          ast.DictComp: "{ }", ast.Set: "{ }", ast.SetComp: "{ }", ast.Lambda: "lambda", ast.Yield: "yield",
          ast.YieldFrom: "yield", ast.GeneratorExp: "for", ast.Await: "await", ast.AsyncFunctionDef: "async",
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
        self.code, self.params = code, params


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


def listed(n):
    """An expression that makes a list."""
    if isinstance(n, (ast.List, ast.ListComp, ast.Tuple)):
        return True
    if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Mult)):
        return listed(n.left) or listed(n.right)
    if isinstance(n, ast.Call):
        return (isinstance(n.func, ast.Name) and n.func.id == "list"
                or isinstance(n.func, ast.Attribute) and n.func.attr == "copy" and not n.args)
    return isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Slice)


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
        self.loops = 0


class Reader:
    def __init__(self, tree, issues=None):
        self.issues = issues
        self.modules, self.imported = {}, {}
        self.functions, self.variants, self.wanted = {}, {}, []
        self.first = []         # lists that the program needs from the start
        self.used = {x.id for x in ast.walk(tree) if isinstance(x, ast.Name)} | {
            x.name for x in ast.walk(tree) if isinstance(x, ast.FunctionDef)} | {
            x.arg for x in ast.walk(tree) if isinstance(x, ast.arg)}
        self.whole = False      # statements stand in def lesson(robot)
        self.top = Place()
        body = self.unwrap(tree.body)
        self.body = body
        for n in body:
            if isinstance(n, ast.FunctionDef):
                if n.name in self.functions:
                    refuse(n, "Give each My Block a different name", "Twice", name=n.name)
                self.functions[n.name] = n
        self.lists, self.texts = set(), set()
        self.survey(tree)
        outside = [n for n in body if not isinstance(n, ast.FunctionDef)]
        self.outside = {fn: names_in(*outside, *(f for f in self.functions.values() if f is not fn))
                        for fn in self.functions.values()}

    # The outline of the program

    def unwrap(self, body):
        """Accept a saved lesson, bare statements, or a file with a main part."""
        flat = []
        for n in body:
            if main_guard(n):
                flat.extend(x for x in n.body if ast.unparse(x) != "lesson.run()")
            elif isinstance(n, ast.FunctionDef) and n.name == "lesson" and not self.whole:
                a = n.args
                if ([x.arg for x in a.args] != ["robot"] or a.defaults or a.vararg or a.kwarg or a.kwonlyargs
                        or [ast.unparse(d) for d in n.decorator_list] not in ([], ["classroom"])):
                    refuse(n, "Use @classroom and def lesson(robot)", "Lesson")
                self.whole = True
                flat.extend(n.body)
            elif ast.unparse(n) not in ("lesson(robot)", "lesson.run()"):
                flat.append(n)
        return flat

    def survey(self, tree):
        """Find the names of lists and of text, so that + and len() can mean the right thing."""
        for n in ast.walk(tree):
            if isinstance(n, ast.Assign) and listed(n.value):
                self.lists.update(t.id for t in n.targets if isinstance(t, ast.Name))
            elif isinstance(n, ast.AnnAssign) and n.value and listed(n.value) and isinstance(n.target, ast.Name):
                self.lists.add(n.target.id)
            elif (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in LIST_BLOCKS
                  and isinstance(n.func.value, ast.Name) and n.func.value.id == "robot"):
                name = n.args[list(BLOCKS[n.func.attr]["args"]).index("name")] if len(n.args) == len(
                    BLOCKS[n.func.attr]["args"]) else None
                if isinstance(name, ast.Constant) and isinstance(name.value, str):
                    self.lists.add(name.value)
        self.lists -= {a.arg for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) for a in n.args.args}
        while True:
            before = len(self.texts)
            for n in ast.walk(tree):
                if isinstance(n, ast.Assign) and self.is_text(n.value):
                    self.texts.update(t.id for t in n.targets if isinstance(t, ast.Name))
            if before == len(self.texts):
                break

    def is_text(self, n):
        if isinstance(n, ast.Constant):
            return isinstance(n.value, str)
        if isinstance(n, ast.Name):
            return n.id in self.texts
        if isinstance(n, ast.BinOp):
            return isinstance(n.op, ast.Add) and (self.is_text(n.left) or self.is_text(n.right))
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
        start = self.statements(flat, self.top)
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
        found = {}
        for n in ast.walk(fn):
            if isinstance(n, ast.Subscript) and isinstance(n.value, ast.Name):
                found[n.value.id] = "list"
            elif isinstance(n, ast.For):
                source = n.iter.args[0] if isinstance(n.iter, ast.Call) and isinstance(n.iter.func, ast.Name) and (
                    n.iter.func.id in ("enumerate", "reversed") and n.iter.args) else n.iter
                if isinstance(source, ast.Name):
                    found[source.id] = "list"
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
                if n.func.id in ("sum", "min", "max") and len(n.args) == 1 and isinstance(n.args[0], ast.Name):
                    found[n.args[0].id] = "list"
                other = self.functions.get(n.func.id)
                if other and other not in (fn, *seen):
                    needs = self.special(other, (fn, *seen))
                    for a, v in [*zip([a.arg for a in other.args.args], n.args),
                                 *((k.arg, k.value) for k in n.keywords)]:
                        if isinstance(v, ast.Name) and a in needs:
                            found[v.id] = needs[a]
        return {name: found[name] for name in self.inputs(fn) if name in found}

    def define(self, fn):
        if fn.decorator_list:
            refuse(fn, "Use a plain function", "Absent", name="@")
        inputs = self.inputs(fn)
        if self.special(fn):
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
        needs = self.special(fn)
        key, values = [], []
        for name in names:
            v = given[name]
            source = self.list_name(v, place)
            if source is None and isinstance(v, (ast.List, ast.Tuple)):
                source = self.constant_list(v)
            if source is not None:
                key.append((name, "list", source))
            elif needs.get(name) == "menu":
                entry = self.choice(v, place, fn.name)
                key.append((name, "menu", entry["args"][0] if isinstance(entry, dict) else entry))
            elif needs.get(name) == "list":
                if self.is_text(v):
                    refuse(n, "The EV3 cannot take text apart", "TextPart")
                refuse(n, f"{fn.name} needs a list", "ListUse", name=fn.name)
            else:
                values.append(self.expr(v, place))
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
        if not n.elts or not all(self.plain(x) for x in n.elts):
            refuse(n, "Give the list a name first", "ListUse", name="[ ]")
        name = self.fresh("list")
        self.lists.add(name)
        for x in n.elts:
            block = Located(node("append", self.expr(x, self.top), name))
            block.line = n.lineno
            self.first.append(block)
        return name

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
        if fixed(i) and i < 0:
            return node("size", name) if i == -1 else node("minus", node("size", name), -i - 1)
        return add(i, 1)

    def fill(self, name, n, place, clear=True):
        """Steps that give a list its items."""
        out = [node("delete_all", name)] if clear else []
        if isinstance(n, (ast.List, ast.Tuple)):
            if any(name in {self.list_name(x, place) for x in ast.walk(e) if isinstance(x, ast.Name)}
                   for e in n.elts) and clear:
                refuse(n, "Use another name for the new list", "ListUse", name=name)
            return out + [node("append", self.expr(x, place), name) for x in n.elts]
        if isinstance(n, ast.ListComp):
            if len(n.generators) != 1 or n.generators[0].is_async:
                refuse(n, "Use one loop", "ListUse", name="[ ]")
            g = n.generators[0]
            item = ast.copy_location(ast.Expr(ast.copy_location(ast.Call(
                ast.copy_location(ast.Attribute(ast.copy_location(ast.Name(name, ast.Load()), n), "append",
                                                ast.Load()), n), [n.elt], []), n)), n)
            for test in reversed(g.ifs):
                item = ast.copy_location(ast.If(test, [item], []), n)
            loop = ast.copy_location(ast.For(g.target, g.iter, [item], []), n)
            inner = Place(place.function, {k: v for k, v in place.renamed.items() if v != name}, place.lists)
            self.lists.add(name)
            inner.lists[name] = name
            if self.list_name(g.iter, place) == name:
                refuse(n, "Use another name for the new list", "ListUse", name=name)
            return out + self.each(loop, inner)
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Mult):
            values, times = (n.left, n.right) if isinstance(n.left, (ast.List, ast.Tuple)) else (n.right, n.left)
            if isinstance(values, (ast.List, ast.Tuple)):
                return out + [node("repeat", self.expr(times, place), body=self.fill(name, values, place, False))]
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add):
            left, right = self.list_name(n.left, place), self.list_name(n.right, place)
            if left == name and right != name:
                return self.fill(name, n.right, place, False) if clear else refuse(n, "", "ListUse", name=name)
            if right != name:
                return out + self.fill(name, n.left, place, False) + self.fill(name, n.right, place, False)
        source = n
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "list":
            if not n.args:
                return out
            source = n.args[0]
            if isinstance(source, ast.Call) and isinstance(source.func, ast.Name) and source.func.id == "range":
                item = self.fresh("item")
                target = ast.copy_location(ast.Name(item, ast.Store()), n)
                loop = ast.copy_location(ast.For(target, source, [], []), n)
                return out + self.each(loop, place, [node("append", node("variable", item), name)])
        elif isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute):
            source = n.func.value
        elif isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Slice):
            if n.slice.lower or n.slice.upper or n.slice.step:
                refuse(n, "Use one item at a time", "Slice")
            source = n.value
        source = self.list_name(source, place)
        if source is None or source == name:
            refuse(n, "Use a list with a name", "ListUse", name=name)
        at = self.fresh("item_number")
        return out + [node("set", at, 0), node("repeat", node("size", source), body=[
            node("change", at, 1), node("append", node("item", node("variable", at), source), name)])]

    def method(self, n, place, target=None):
        """names.append(x) and its relatives."""
        name = self.list_name(n.func.value, place)
        op, args = n.func.attr, n.args
        size = node("size", name)
        if n.keywords:
            refuse(n, f"Check the inputs for {op}", "Inputs", name=op)
        counts = {"append": (1,), "insert": (2,), "pop": (0, 1), "clear": (0,), "extend": (1,)}
        if op not in counts:
            refuse(n, f"Unsupported list method: {op}", "ListMethod", name=op)
        if len(args) not in counts[op]:
            refuse(n, f"Check the inputs for {op}", "Inputs", name=op)
        if op == "append":
            if self.list_name(args[0], place) or listed(args[0]):
                refuse(n, "Put numbers or text in the list", "ListUse", name=name)
            return [node("append", self.expr(args[0], place), name)]
        if op == "insert":
            return [node("insert", self.expr(args[1], place), self.item_number(args[0], name, place), name)]
        if op == "clear":
            return [node("delete_all", name)]
        if op == "extend":
            return self.fill(name, args[0], place, False)
        where = self.item_number(args[0], name, place) if args else size
        steps = [node("delete", where, name)]
        if target:
            steps.insert(0, node("set", target, node("item", where, name)))
        return steps

    # Statements

    def statements(self, body, place):
        """Read each statement. With a list of issues, note a refusal there and go on."""
        out = []
        for n in body:
            try:
                for block in self.statement(n, place):
                    out.append(self.locate(block, n.lineno))
            except ValueError as error:
                if self.issues is None:
                    raise
                self.issues.append((error, n))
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
            if n.orelse:
                refuse(n.orelse[0], "A loop cannot have else", "LoopElse")
            if isinstance(n, ast.For):
                return self.each(n, place)
            if isinstance(n.test, ast.Constant) and n.test.value and type(n.test.value) in (bool, int):
                return [node("forever", body=self.inside(n.body, place))]
            test = self.truth(n.test, place)
            test = test["args"][0] if isinstance(test, dict) and test["op"] == "not" else (
                not test if isinstance(test, bool) else node("not", test))
            return [node("until", test, body=self.inside(n.body, place))]
        if isinstance(n, (ast.Break, ast.Continue)):
            word = "break" if isinstance(n, ast.Break) else "continue"
            if not place.loops:
                refuse(n, f"Use {word} inside a loop", "Break", name=word)
            return [node(word)]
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

    def inside(self, body, place):
        place.loops += 1
        try:
            return self.statements(body, place)
        finally:
            place.loops -= 1

    def importing(self, n):
        if isinstance(n, ast.Import):
            for a in n.names:
                if a.name not in MODULES:
                    refuse(n, f"The EV3 has no {a.name}", "Import", name=a.name)
                self.modules[a.asname or a.name] = a.name
        else:
            if n.module not in MODULES:
                refuse(n, f"The EV3 has no {n.module}", "Import", name=n.module or ".")
            for a in n.names:
                if a.name == "*" and n.module != "studio":
                    refuse(n, "Name what you import", "ImportAll", name=n.module)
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
        if self.list_name(n.value, place) or listed(n.value):
            refuse(n, "Return one number or text", "ReturnOne")
        return [node("return", self.expr(n.value, place))]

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
        absent = ABSENT.get(type(n))
        if absent:
            refuse(n, f"The EV3 has no {absent}", "Absent", name=absent)
        value = self.expr(n, place)     # name a mistake inside it first
        if isinstance(value, dict) and isinstance(n, ast.Call):
            refuse(n, "Store or use this value", "UseValue",
                   name=n.func.attr if isinstance(n.func, ast.Attribute) else ast.unparse(n.func))
        refuse(n, "This line does nothing", "NoEffect")

    def printed(self, n, place):
        separator = " "
        for k in n.keywords:
            if k.arg == "sep" and isinstance(k.value, ast.Constant) and isinstance(k.value.value, str):
                separator = k.value.value
            elif not (k.arg == "end" and isinstance(k.value, ast.Constant) and k.value.value == "\n"
                      or k.arg == "flush"):
                refuse(n, "The EV3 starts a new line after each print", "PrintEnd", name=k.arg or "**")
        if len(n.args) == 1 and isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str):
            return [node("print", line) for line in n.args[0].value.split("\n")]
        text = None
        for a in n.args:
            piece = self.written(a, place)
            text = piece if text is None else node("join", node("join", text, separator), piece)
        return [node("print", "" if text is None else text)]

    def written(self, n, place):
        """A value as text. A list is written with its brackets."""
        name = self.list_name(n, place)
        return node("items", name) if name else self.expr(n, place)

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
        if len(targets) == 1 and isinstance(targets[0], ast.Name):
            target = targets[0]
            if target.id == "robot" and isinstance(value, ast.Call):
                return []       # robot = Robot(): there is always one
            name = self.list_name(target, place)
            if name or listed(value):
                if self.list_name(value, place):
                    refuse(n, "Copy a list with list()", "ListCopy", name=ast.unparse(value))
                if not listed(value):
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
        value = self.expr(value, place)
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
                refuse(target, "Give each list its own line", "OneName")
            values = [self.expr(v, place) for v in value.elts]
        else:
            refuse(target, "Give each name one value", "OneName")
        reads = [names_in(v) for v in value.elts] if isinstance(value, (ast.Tuple, ast.List)) else [set()] * 3
        sets = [names_in(t) for t in names]
        before, out = [], []
        for i, (t, v) in enumerate(zip(names, values)):
            # A value needed after its name has changed is kept aside first.
            if isinstance(v, dict) and any(sets[k] & reads[i] for k in range(i)) or (
                    isinstance(v, dict) and "result" in {b["op"] for b in inner(v)}):
                kept = self.fresh("kept")
                before.append(node("set", kept, v))
                v = node("variable", kept)
            out.append(self.store(t, v, place))
        return before + out

    def update(self, n, place):
        op = type(n.op)
        target = n.target
        name = self.list_name(target, place)
        if name:
            if op is ast.Add:
                return self.fill(name, n.value, place, False)
            refuse(n, "Change one item of the list", "ListUse", name=target.id)
        if isinstance(target, ast.Subscript):
            old = ast.copy_location(ast.Subscript(target.value, target.slice, ast.Load()), n)
        elif isinstance(target, ast.Name):
            old = ast.copy_location(ast.Name(target.id, ast.Load()), n)
        else:
            refuse(n, "Store a value under one name", "OneName")
        text = self.is_text(old) or self.is_text(n.value)
        if isinstance(target, ast.Name) and op in (ast.Add, ast.Sub) and not text:
            value = self.expr(n.value, place)
            if op is ast.Sub:
                value = -value if fixed(value) else node("minus", 0, value)
            return [node("change", self.name(target, place), value)]
        return [self.store(target, self.expr(ast.copy_location(ast.BinOp(old, n.op, n.value), n), place), place)]

    # Loops

    def each(self, n, place, body=None):
        target, source = n.target, n.iter
        read = lambda: body if body is not None else self.inside(n.body, place)     # noqa: E731
        call = source.func.id if isinstance(source, ast.Call) and isinstance(source.func, ast.Name) else None
        if source and isinstance(source, ast.Call) and source.keywords:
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
        items = self.list_name(source, place)
        if items is None and isinstance(source, (ast.List, ast.Tuple)):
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

    def count(self, n, source, place, read, counted, backwards):
        """for i in range(...)"""
        args = [self.expr(a, place) for a in source.args]
        if not 1 <= len(args) <= 3 or any(isinstance(a, (str, bool)) for a in args):
            refuse(n, "Check the inputs for range", "Inputs", name="range")
        start, stop, step = (0, args[0], 1) if len(args) == 1 else (*args, 1)[:3]
        if any(type(a) is float for a in args):
            refuse(n, "Use a whole number", "Whole")
        if type(step) is not int or step == 0:
            refuse(n, "Use a fixed step in range", "RangeStep")
        if fixed(start) and fixed(stop):
            times = len(range(start, stop, step))
        else:
            times = subtract(stop, start) if step > 0 else subtract(start, stop)
            if abs(step) > 1:
                times = node("math", "ceil", node("divide", times, abs(step)))
        if backwards:
            if isinstance(times, dict) and "result" in {b["op"] for b in inner(times)}:
                refuse(n, "Store the number first", "For")
            start, step = add(start, scale(add(times, -1), step)), -step
        used = counted or n.target.id != "_" and self.reads(n.target)
        if not used:
            return [node("repeat", times, body=read())]
        name = self.name(n.target, place)
        before = []
        if isinstance(times, dict) and (n.target.id in names_in(*source.args)):
            kept = self.fresh(f"{n.target.id[:20]}_times")
            before, times = [node("set", kept, times)], node("variable", kept)
        if n.target.id in {x for s in n.body for x in stored(s)}:
            # Python goes on counting even if the body changes the name.
            at = self.fresh(f"{n.target.id[:20]}_count")
            return [*before, node("set", at, subtract(start, step)), node("repeat", times, body=[
                node("change", at, step), node("set", name, node("variable", at)), *read()])]
        return [*before, node("set", name, subtract(start, step)),
                node("repeat", times, body=[node("change", name, step), *read()])]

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
        return place.renamed.get(n.id, n.id)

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
        return [self.expr(a, place) for a in n.args]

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
            return node("choose", self.truth(n.test, place), self.expr(n.body, place), self.expr(n.orelse, place))
        if isinstance(n, ast.JoinedStr):
            return self.formatted(n, place)
        if isinstance(n, ast.Subscript):
            name = self.list_name(n.value, place)
            if name:
                return node("item", self.item_number(n.slice, name, place), name)
            if isinstance(n.value, (ast.List, ast.Tuple)):
                name = self.constant_list(n.value)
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
        if n.id in self.imported and self.imported[n.id] in CONSTANTS:
            return CONSTANTS[self.imported[n.id]]
        inputs = self.inputs(place.function) if place.function else ()
        if self.list_name(n, place):
            refuse(n, "Use one item of the list", "ListUse", name=n.id)
        if n.id in place.values:
            return place.values[n.id]
        if n.id in self.functions and n.id not in inputs:
            refuse(n, f"Add () after {n.id}", "NeedCall", name=n.id)
        if n.id == "robot" or n.id in self.modules:
            refuse(n, f"{n.id} is not a value", "Unknown", name=n.id, owner=n.id)
        return node("variable", self.name(n, place))

    def comparison(self, n, place):
        parts, sides = [], [n.left, *n.comparators]
        for op, left, right in zip(n.ops, sides, sides[1:]):
            parts.append(self.compared(type(op), left, right, place, n))
        if len(parts) > 1 and any("result" in {b["op"] for b in inner(self.expr(s, place))} for s in sides[1:-1]):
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
            # robot.color() gives a number. A color name is what a student means.
            if (isinstance(a, ast.Call) and self.robot_method(a.func) and a.func.attr == "color"
                    and op in (ast.Eq, ast.NotEq) and isinstance(b, ast.Constant) and isinstance(b.value, str)):
                if b.value not in BLOCKS["color_is"]["args"]["color"]:
                    refuse(n, "Choose a color", "Option", name="color_is",
                           options=", ".join(BLOCKS["color_is"]["args"]["color"]))
                out = node("color_is", *self.robot(a, VALUES, place)["args"], b.value)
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

    def member(self, left, right, place, n):
        name = self.list_name(right, place)
        value = self.expr(left, place)
        if name:
            return node("contains", value, name)
        if isinstance(right, (ast.List, ast.Tuple, ast.Set)) and right.elts:
            if isinstance(value, dict) and value["op"] not in ("variable", "item"):
                return node("contains", value, self.constant_list(right)) if all(
                    self.plain(x) for x in right.elts) else refuse(n, "Store the value first", "ListUse", name="in")
            out = None
            for x in right.elts:
                same = node("equal", value, self.expr(x, place))
                out = same if out is None else node("or", out, same)
            return out
        if self.is_text(right):
            refuse(n, "The EV3 cannot take text apart", "TextPart")
        refuse(n, "Use in with a list", "ListUse", name="in")

    def calculation(self, n, place):
        op = type(n.op)
        if self.list_name(n.left, place) or self.list_name(n.right, place) or listed(n):
            refuse(n, "Store the list under a name first", "ListUse", name="+")
        if op is ast.Mod and self.is_text(n.left):
            refuse(n, "Use an f-string", "OldFormat")
        a, b = self.expr(n.left, place), self.expr(n.right, place)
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
            if isinstance(part, ast.Constant):
                piece = part.value
            else:
                if part.conversion not in (-1, 115):
                    refuse(n, "Use a plain value in the f-string", "Format", name="!r")
                spec = ast.unparse(part.format_spec)[2:-1] if part.format_spec else ""
                piece = self.written(part.value, place)
                if spec and spec != "d":
                    places = spec[1:-1]
                    if not (spec[0] == "." and spec[-1] == "f" and places.isdigit() and int(places) <= 6):
                        refuse(n, "Use a format such as .1f", "Format", name=spec)
                    piece = node("decimals", piece, int(places))
            text = piece if text is None else node("join", text, piece)
        if text is None:
            return ""
        return text if isinstance(text, str) or len(n.values) > 1 else node("join", text, "")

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
                refuse(n, "Store the item first", "PopFirst", name=ast.unparse(n)[:40])
            if name:
                if f.attr in ("append", "insert", "clear", "extend"):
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
        refuse(n, f"Unknown name: {f.id}", "Unknown", name=f.id, owner=None)

    def builtin(self, n, place):
        name, args = n.func.id, n.args
        first = args[0] if args else None
        source = self.list_name(first, place) if first is not None else None
        if name in ("print", "range", "list"):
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
            out = self.expr(args[0], place)
            for a in args[1:]:
                out = node(op, out, self.expr(a, place))
            return out
        if name == "str":
            if len(args) != 1 or n.keywords:
                refuse(n, "Check the inputs for str", "Inputs", name="str")
            value = self.written(first, place)
            return value if isinstance(value, str) else node("join", value, "")
        if name == "round":
            value, *places = self.arguments(n, place, 1, 2)
            if places and places != [0]:
                if type(places[0]) is not int or not 0 < places[0] <= 6:
                    refuse(n, "Use up to 6 decimals", "Format", name="round")
                return node("divide", node("round", node("multiply", value, 10 ** places[0])), 10 ** places[0])
            return node("round", value)
        values = self.arguments(n, place, *((2,) if name == "pow" else (1,)))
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
            source = self.list_name(n.args[0], place)
            if source is None and isinstance(n.args[0], (ast.List, ast.Tuple)):
                source = self.constant_list(n.args[0])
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
