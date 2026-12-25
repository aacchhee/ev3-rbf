"""Inline @brick_method source into the checked lesson subset, never Python eval."""

import ast
from copy import deepcopy
from functools import wraps
import inspect
import textwrap

from outcomes import SENSOR_LIMIT


def source_only(function):
    @wraps(function)
    def placeholder(*args, **kwargs):
        raise TypeError(f"use {function.__name__} inside @brick_lesson")
    return placeholder


def brick_method(function=None, *, max_iterations=None):
    """A reusable, source-backed lesson fragment with an optional final return."""
    if max_iterations is not None and (type(max_iterations) is not int or not 1 <= max_iterations <= SENSOR_LIMIT):
        raise ValueError(f"use a method loop bound from 1 to {SENSOR_LIMIT}")
    if function is None:
        return lambda fn: brick_method(fn, max_iterations=max_iterations)
    if (not inspect.isfunction(function) or function.__name__.startswith("_")
            or inspect.isgeneratorfunction(function) or inspect.iscoroutinefunction(function)
            or inspect.isasyncgenfunction(function)):
        raise TypeError("mark a public synchronous method with @brick_method")
    placeholder = source_only(function)
    placeholder.__brick_method__ = True
    placeholder.__brick_iterations__ = max_iterations
    return placeholder


def wheel_method(function):
    """Catalog fragment whose drive calls describe wheel direction."""
    method = brick_method(function)
    method.__brick_wheels__ = True
    return method


class _Scope(ast.NodeTransformer):
    """A private namespace per call. Dots cannot occur in a Python identifier."""

    def __init__(self, prefix, receiver, name, arguments):
        self.prefix, self.receiver, self.name = prefix, receiver, name
        self.arguments = arguments

    def visit_Name(self, node):
        if node.id == self.receiver or node.id in self.arguments:
            if not isinstance(node.ctx, ast.Load):
                raise ValueError("do not reassign a brick method parameter")
            if node.id == self.receiver:
                node.id = self.name
            else:
                arg = ast.copy_location(deepcopy(self.arguments[node.id]), node)
                arg.brick_column = node.id
                return arg
        elif node.id not in ("range", "min", "max", "abs"):
            node.id = self.prefix + node.id
        return node


class Expander(ast.NodeTransformer):
    def __init__(self, robot, name):
        self.robot, self.name = robot, name
        self.stack = []
        self.calls = 0

    def method(self, node):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name) and node.func.value.id == self.name
                and not node.func.attr.startswith("_")):
            fn = inspect.getattr_static(type(self.robot), node.func.attr, None)
            if inspect.isfunction(fn) and getattr(fn, "__brick_method__", False):
                return fn

    def visit_Call(self, node):
        if self.method(node):
            return self.expand(node, inline=True)[1]
        # Only the fragment that owns a drive call sets its coordinates.
        # A student's own drive() stays raw, even alongside a mission.
        if self.stack and getattr(self.stack[-1], "__brick_wheels__", False):
            node.brick_wheels = True
        return self.generic_visit(node)

    def visit_While(self, node):
        limits = [fn.__brick_iterations__ for fn in self.stack
                  if fn.__brick_iterations__ is not None]
        if limits:
            node.brick_limit = min(limits)
        return self.generic_visit(node)

    def expand(self, call, inline=False):
        fn = self.method(call)
        self.calls += 1
        if fn in self.stack or len(self.stack) >= 12 or self.calls > 100:
            raise ValueError("recursive or oversized brick method expansion")
        try:
            lines, _ = inspect.getsourcelines(fn)
        except (OSError, TypeError) as error:
            raise ValueError("save @brick_method in a readable .py file") from error
        node = ast.parse(textwrap.dedent("".join(lines))).body[0]
        if (not isinstance(node, ast.FunctionDef) or node.name != fn.__name__
                or not node.args.args or node.args.posonlyargs or node.args.vararg or node.args.kwarg):
            raise ValueError("use a normal brick method with self and named parameters")
        receiver = node.args.args[0].arg
        prefix = f"{fn.__name__}.{self.calls}."
        arguments, before = {}, []
        kwargs = {kw.arg: kw.value for kw in call.keywords}
        if None in kwargs or len(kwargs) != len(call.keywords):
            raise ValueError("use distinct named brick method arguments")
        try:
            bound = inspect.signature(fn).bind(None, *call.args, **kwargs)
        except TypeError as error:
            raise ValueError(f"{fn.__name__}: {error}") from error
        bound.apply_defaults()
        # Snapshot nonliteral arguments once, even if a parameter is used twice.
        # Preserve written evaluation order, including keyword arguments.
        slots = {}
        for arg in (*call.args, *kwargs.values()):
            if (isinstance(arg, (ast.Constant, ast.Name))
                    or (isinstance(arg, ast.UnaryOp) and isinstance(arg.op, ast.USub)
                        and isinstance(arg.operand, ast.Constant))):
                continue
            key = prefix + "arg." + str(len(slots))
            before.append(ast.Assign([ast.Name(key, ast.Store())], self.visit(arg)))
            slots[arg] = ast.Name(key, ast.Load())
        for name, value in bound.arguments.items():
            if name == receiver:
                continue
            if not isinstance(value, ast.AST):
                if type(value) not in (int, float, bool, str):
                    raise ValueError("use literal brick method defaults")
                value = ast.Constant(value)
            arguments[name] = slots.get(value, value)
        body = node.body[1:] if ast.get_docstring(node) is not None else node.body
        scope = _Scope(prefix, receiver, self.name, arguments)
        body = [scope.visit(stmt) for stmt in body]
        result = body.pop().value if body and isinstance(body[-1], ast.Return) else None
        if any(isinstance(n, ast.Return) for stmt in body for n in ast.walk(stmt)):
            raise ValueError("use only one final return in a brick method")
        if inline and (before or body or result is None):
            raise ValueError("assign this brick method result first, outside the expression")
        self.stack.append(fn)
        try:
            for stmt in body:
                expanded = self.visit(stmt)
                before.extend(expanded if isinstance(expanded, list) else [expanded])
            if result is not None and self.method(result):
                extra, result = self.expand(result, inline)
                before.extend(extra)
            elif result is not None:
                result = self.visit(result)
        finally:
            self.stack.pop()
        return before, result

    def visit_Expr(self, node):
        if not self.method(node.value):
            return self.generic_visit(node)
        before, result = self.expand(node.value)
        if result is not None:
            raise ValueError("use the returned brick method value in an assignment or condition")
        return before

    def visit_Assign(self, node):
        if not self.method(node.value):
            return self.generic_visit(node)
        before, node.value = self.expand(node.value)
        if node.value is None:
            raise ValueError("brick method has no return value")
        return before + [node]

    def visit_If(self, node):
        if not self.method(node.test):
            return self.generic_visit(node)
        before, node.test = self.expand(node.test)
        if node.test is None:
            raise ValueError("brick method has no return value")
        return before + [self.generic_visit(node)]


def expand_methods(node, robot):
    return ast.fix_missing_locations(Expander(robot, node.args.args[0].arg).visit(node))
