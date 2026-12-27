"""Compile every Studio block to stock EV3 bytecode, with one VM thread per stack.

compiler.build() keeps using the checked single-thread recorder for the programs
it accepts. This module takes over for the rest: several stacks, events, My
Blocks, decimals, text, lists, the screen, timers and motors that keep running.

Thread 1 supervises. It starts the stacks, ends the program when they are done,
and shows a fault. A last thread watches event conditions. Numbers are DATAF.
A stack only gives way between instructions, after 200 of them or at SLEEP, so
a few instructions right after SLEEP cannot be interrupted by another stack.
"""

import math
import struct
from contextlib import contextmanager
from dataclasses import dataclass, replace

import ev3_dc as ev

from outcomes import FAULT_MS, MAGIC, SUCCESS_MS, Result
from panel import COLORS as LIGHTS
from rbf import IMAGE, THREAD, VERSION, Program
from sensors import BEACON, GROUPS, SOURCES, TOUCH

from .catalog import STEPS
from .language import parameters, validate
from .loops import CALCULATES, pace
from .machine import BINARY, BUTTONS, COLORS, MATH, PRINT_LINES, PRINT_WIDTH, SOUNDS, TESTS, power
from .wording import TEXT_LIMIT, ascii_text, number_text

EV3_KEYS = {"up": 1, "center": 2, "down": 3, "right": 4, "left": 5}
TEXT_BYTES = TEXT_LIMIT + 2         # terminator, then a multiple of four
WORDS = TEXT_BYTES // 4
LIST_LIMIT = 1000
FOREVER = 1_000_000_000             # ms, more than eleven days
SYNC_LIMIT = 21_000_000             # the firmware multiplies this by up to 100
STALL_MS = 1000
POLL_MS = 10
ROUND_MS = 20                       # a fast "repeat until" round, as in the simulator
MAX_STATEMENTS = 4000
STEP = 4                            # DATA16 global after the four protocol bytes
# Bold is the firmware's "small" font. Its "tiny" font is the small one here.
FONTS = {"normal": (0, 8, 9), "small": (3, 5, 7), "large": (2, 16, 16), "bold": (1, 8, 8)}
MATH_OPS = {"abs": ev.ABS, "floor": ev.FLOOR, "ceil": ev.CEIL, "sqrt": ev.SQRT, "sin": ev.SIN,
            "cos": ev.COS, "tan": ev.TAN, "asin": ev.ASIN, "acos": ev.ACOS, "atan": ev.ATAN,
            "ln": ev.LN, "log": ev.LOG, "exp": ev.EXP}
ARITHMETIC = {"plus": ev.opAddF, "minus": ev.opSubF, "multiply": ev.opMulF}
JUMPS = {"<": ev.opJr_LtF, ">": ev.opJr_GtF, "=": ev.opJr_EqF, "<=": ev.opJr_LteqF, ">=": ev.opJr_GteqF}
SIGNS = {"less": "<", "equal": "=", "greater": ">"}
READINGS = {"pressed": "touch", "light_is": "reflection", "ambient_is": "ambient",
            "distance_is": "distance", "color_is": "color", "angle_is": "angle"}
SENSORS = {"touch": SOURCES["pressed"][0], "reflection": SOURCES["reflection"][0],
           "ambient": replace(SOURCES["reflection"][0], mode=1), "color": SOURCES["color"][0],
           "distance": SOURCES["distance_mm"][0], "angle": SOURCES["angle"][0],
           "gyro_rate": SOURCES["gyro_rate"][0], "proximity": SOURCES["proximity"][0],
           "remote": GROUPS["remote_channels"][0], "rgb": GROUPS["rgb"][0],
           "beacon_heading": BEACON, "beacon_distance": BEACON}
# A gyro forgets its angle when it changes mode. Mode 3 reports angle and rate.
GYRO_BOTH = replace(SENSORS["angle"], mode=3, raw_count=2)
NO_BEACON = -2147483648


class Unsupported(ValueError):
    """The stock firmware or this compiler has no way to do this."""


@dataclass(frozen=True)
class Value:
    kind: str           # n number, b yes/no, t text
    code: object        # a Python constant, or an encoded VM operand

    @property
    def fixed(self):
        return not isinstance(self.code, bytes)


def slot(space, offset):
    """Encode a variable. ev3_dc's helper fails from offset 128."""
    head = 0x40 | space
    if offset < 32:
        return bytes([head | offset])
    if offset < 128:
        return bytes([0x81 | head, offset])
    if offset < 32768:
        return bytes([0x82 | head]) + struct.pack("<H", offset)
    return bytes([0x83 | head]) + struct.pack("<I", offset)


def real(x):
    """A DATAF operand from a number or an encoded one."""
    return x if isinstance(x, bytes) else b"\x83" + struct.pack("<f", x)


def quoted(text):
    return b"\x80" + text.encode("ascii") + b"\0"


def whole(x):
    """Round halves away from zero, like the firmware."""
    return int(math.copysign(math.floor(abs(x) + .5), x))


class Thread(Program):
    """A VM thread whose scratch space is reused statement by statement."""

    def __init__(self):
        super().__init__()
        self.top = 0
        self.faults = {}
        self.sites = []

    def take(self, size, count=1):
        offset = (self.top + size - 1) // size * size
        self.top = offset + size * count
        self._locals = max(self._locals, self.top)
        if self._locals > 32000:
            raise Unsupported("This lesson is too large for the EV3")
        return slot(0, offset)

    def pause(self, ms):
        """Like Program.wait(), but with a timer that nested waits do not share."""
        mark, timer = self.top, self.take(4)
        self.emit(ev.opTimer_Wait, ms, timer)
        self.emit(ev.opTimer_Ready, timer)
        self.top = mark


class Kinds:
    """Give each variable and list one kind: the VM stores numbers and text differently."""

    def __init__(self, program):
        self.functions = {s["args"][0]: s for s in program if s["op"] == "define"}
        self.variables, self.lists = {}, {}
        self.path = ()
        while True:
            before = dict(self.variables), dict(self.lists)
            self.visits = 0
            for stack in program:
                if stack["op"] != "define":
                    self.walk(stack["body"], {}, ())
            if before == (self.variables, self.lists):
                break

    def merge(self, table, name, kind):
        old = table.get(name)
        if kind is None or old == kind:
            return
        if old is None:
            table[name] = kind
        elif "t" in (old, kind):
            raise Unsupported(f"Keep numbers and text apart in {name}")
        else:
            table[name] = "n"

    def of(self, v, env):
        if not isinstance(v, dict):
            return "t" if isinstance(v, str) else "b" if isinstance(v, bool) else "n"
        op, args = v["op"], v["args"]
        if op == "variable":
            return env[args[0]] if args[0] in env else self.variables.get(args[0])
        if op == "item":
            return self.lists.get(args[1])
        if op == "args":
            raise Unsupported("Use several inputs only when calling a My Block")
        if op in ("join", "items", "decimals", "copies"):
            return "t"
        if op == "plus":
            kinds = [self.of(x, env) for x in args]
            if "t" in kinds and set(kinds) & {"n", "b"}:
                raise Unsupported("Use str() to put a number in text")
            return "t" if "t" in kinds else "n"
        if op == "choose":
            kinds = {self.of(x, env) for x in args[1:]} - {None}
            if "t" in kinds and len(kinds) > 1:
                raise Unsupported("Keep numbers and text apart in if … else")
            return kinds.pop() if len(kinds) == 1 else "n" if kinds else None
        if op == "result":
            table = {}
            self.call(v, env, self.path, table)
            return table.get("the answer")
        return "b" if STEPS[op]["kind"] == "bool" else "n"

    def inputs(self, block, path):
        """The My Block and one value for each of its inputs."""
        name, value = block["args"]
        if name not in self.functions:
            raise Unsupported(f"Define {name} first")
        if name in path:
            raise Unsupported(f"{name} cannot call itself on the EV3")
        names, values = parameters(self.functions[name]["args"][1]), [value]
        while isinstance(values[-1], dict) and values[-1]["op"] == "args":
            values[-1:] = values[-1]["args"]
        if any(isinstance(v, dict) and v["op"] == "args" for v in values[:-1]) or len(values) > 24:
            raise Unsupported("Use up to 24 simple inputs")
        if not names:
            values = []
        if len(names) != len(values):
            raise Unsupported(f"{name} expects {len(names)} inputs")
        return self.functions[name]["body"], names, values

    def call(self, block, env, path, answer=None):
        """Kinds of a My Block's inputs, including what its body stores in them."""
        body, names, values = self.inputs(block, path)
        answer = {} if answer is None else answer
        inner = {n: self.of(v, env) for n, v in zip(names, values)}
        while True:
            before = dict(inner), dict(answer)
            self.walk(body, inner, (*path, block["args"][0]), answer)
            if (inner, answer) == before:
                return inner

    def walk(self, body, env, path, answer=None):
        outer, self.path = self.path, path
        try:
            self.steps(body, env, path, answer)
        finally:
            self.path = outer

    def steps(self, body, env, path, answer):
        for b in body:
            self.visits += 1
            if self.visits > 20 * MAX_STATEMENTS:
                raise Unsupported("This lesson is too large for the EV3")
            op, a = b["op"], b["args"]
            try:
                for v in every([v for v in a if isinstance(v, dict)], values=True):
                    if v["op"] == "result":
                        self.of(v, env)
                if op == "return":
                    self.merge(answer, "the answer", self.of(a[0], env))
                if op in ("set", "change"):
                    table = env if a[0] in env else self.variables
                    table.setdefault(a[0], None)
                    # Adding only makes sense for numbers. Text is replaced, as in the simulator.
                    kind = self.of(a[1], env)
                    self.merge(table, a[0], "n" if op == "change" and kind == "b" else kind)
                elif op in ("append", "insert"):
                    self.merge(self.lists, a[-1], self.of(a[0], env))
                elif op == "replace":
                    self.merge(self.lists, a[1], self.of(a[2], env))
                elif op == "call":
                    self.call(b, env, path)
                for field in ("body", "otherwise"):
                    self.walk(b.get(field, ()), env, path, answer)
            except ValueError as error:
                if not hasattr(error, "block"):
                    error.block = b
                raise


def calls(v):
    """Does this value call one of the program's own functions?"""
    return isinstance(v, dict) and (v["op"] == "result" or any(map(calls, v["args"])))


@dataclass
class Facts:
    """What one pass over the program learns and the next one uses."""
    modes: dict             # (port, reading) -> threads that take it
    lists: dict             # list name -> threads that change it
    motors: int = 0
    counted: int = 0        # motors whose angle is read
    drawn: bool = False


class Compiler:
    def __init__(self, program, kinds, facts=None):
        self.program, self.kinds = program, kinds
        self.known, self.facts = facts, Facts({}, {})
        self.pace = pace(program)
        self.ops = {b["op"] for b in every(program)}
        self.stacks = [s for s in program if s["op"] != "define"]
        self.hats = [s for s in self.stacks if s["op"] not in ("start", "receive")]
        self.many = len(self.stacks) > 1
        self.ids = {id(s): i for i, s in enumerate(self.stacks, 2)}
        # A hat is a step too, since its sensor can be missing.
        self.numbered = [b for b in every(program) if b["op"] not in ("start", "define", "receive")]
        self.numbers = {id(b): i for i, b in enumerate(self.numbered, 1)}
        if len(self.numbered) == len(self.hats):
            raise ValueError("add at least one action")
        self.serial = self.emitted = 0
        self.tests, self.limits_at, self.messages = {}, {}, {}
        self.space = STEP + 2
        self.pending, self.port, self.code = (self.share(1) for _ in range(3))
        self.quit, self.halt, self.lock = (self.share(1) for _ in range(3))
        self.running = {id(s): self.share(1) for s in self.stacks}
        self.pair, self.volume = self.share(1), self.share(1)
        self.brakes = {p: self.share(1) for p in "ABCD"}
        self.turns = {p: self.share(1) for p in "ABCD"}     # commands so far, to notice a new one
        self.speeds = {p: self.share(4) for p in "ABCD"}
        self.move_speed, self.timer = self.share(4), self.share(4)
        self.zeros = {p: self.share(4) for p in "ABCD"}     # motor angles
        self.origins = [self.share(4) for _ in range(4)]    # gyro angles
        self.levels = [(self.share(4), self.share(4)) for _ in range(4)]
        self.variables = {n: Value(k or "n", self.share(*((TEXT_BYTES, 4) if k == "t" else (4,))))
                          for n, k in kinds.variables.items()}
        names = {b["args"][list(STEPS[b["op"]]["args"]).index("name")]
                 for b in every(program, values=True)
                 if STEPS[b["op"]]["args"].get("name") == "@scores" and b["op"] not in ("variable", "set", "change")}
        self.lists = {n: (kinds.lists.get(n) or "n", self.share(2), self.share(4)) for n in sorted(names)}
        # Without these blocks a setting has one value, so the code can be direct.
        self.pairs = ["BC"]
        for b in every(program):
            if b["op"] == "wheels" and "".join(b["args"]) not in self.pairs:
                self.pairs.append("".join(b["args"]))
        self.known_speeds = dict.fromkeys("ABCD", 75) | {"move": 50}
        # A function in the middle of a calculation can change a variable that was read before it.
        # SPEED = 200 at the top is a mistake that can be named before the robot starts.
        sets = {}
        for b in every(program):
            if b["op"] in ("set", "change"):
                sets.setdefault(b["args"][0], []).append(b)
        self.constants = {name: found[0]["args"][1] for name, found in sets.items() if len(found) == 1
                          and found[0]["op"] == "set" and type(found[0]["args"][1]) in (int, float)}
        self.changing = any(b["op"] == "result" for b in every(program, values=True))
        self.printed = self.share(4)        # lines that print() has filled
        self.t = None
        self.step, self.block, self.hat = 1, None, None
        self.threads = [self.stack(s) for s in self.stacks]
        if self.hats:
            self.threads.append(self.watcher())
        self.threads.insert(0, self.supervisor())

    # Storage and small instruction sequences

    def share(self, size, align=None):
        align = align or size
        offset = (self.space + align - 1) // align * align
        self.space = offset + size
        return slot(0x20, offset)

    def label(self):
        self.serial += 1
        return f"n{self.serial}"

    def jump(self, op, target, *args):
        self.t.jump(op, target, *args)

    def goto(self, target):
        self.t.jump(ev.opJr, target)

    def number_slot(self, source=None):
        out = self.t.take(4)
        if source is not None:
            self.t.emit(ev.opMoveF_F, real(source), out)
        return out

    def fault(self, code, port=0, limit=None):
        """A label in this thread that reports the current step."""
        return self.t.faults.setdefault((code, port, limit, self.step), self.label())

    @contextmanager
    def scratch(self):
        mark = self.t.top
        yield
        self.t.top = mark

    @contextmanager
    def alone(self, needed=True):
        """Keep other stacks out of a longer sequence. Whoever stops a stack asks here first."""
        if needed and self.many:
            again = self.label()
            self.t.label(again)
            self.t.emit(ev.opSleep)
            self.jump(ev.opJr_True, again, self.lock)
            self.t.emit(ev.opMove8_8, 1, self.lock)
        yield
        if needed and self.many:
            self.t.emit(ev.opMove8_8, 0, self.lock)

    @property
    def locks(self):
        """The lock is only taken where two stacks could disturb each other."""
        known = self.known
        return known is None or any(map(self.contended, range(4))) or any(
            len(users) > 1 for users in known.lists.values())

    def contended(self, port):
        if self.known is None:
            return True
        uses = {mode: users for (p, mode), users in self.known.modes.items() if p == port}
        return len(uses) > 1 and len(set().union(*uses.values())) > 1

    # Numbers

    def checked(self, out):
        self.jump(ev.opJr_Nan, self.fault(Result.MATH), out)
        self.jump(ev.opJr_GtF, self.fault(Result.MATH), out, real(1e9))
        self.jump(ev.opJr_LtF, self.fault(Result.MATH), out, real(-1e9))
        return out

    def number(self, v, env, *, logical=False):
        """A Python number, or the operand of a DATAF."""
        kind = self.kinds.of(v, env.kinds)
        if kind == "t":
            raise Unsupported("Use a number here, not text")
        if kind == "b" and not logical:
            raise Unsupported("Use a number here, not a yes/no value")
        if not isinstance(v, dict):
            return float(v) if isinstance(v, bool) else v
        t, op, a = self.t, v["op"], v["args"]
        if kind == "b" and op not in ("variable", "item", "result", "choose"):
            out, yes, no, done = self.number_slot(), self.label(), self.label(), self.label()
            self.condition(v, env, yes, no)
            t.label(yes)
            t.emit(ev.opMoveF_F, real(1), out)
            self.goto(done)
            t.label(no)
            t.emit(ev.opMoveF_F, real(0), out)
            t.label(done)
            return out
        if op == "variable":
            code = self.variable(a[0], env).code
            return self.number_slot(code) if self.changing else code
        if op == "result":
            return self.invoke(v, env).code
        if op == "choose":
            out = self.number_slot()
            self.choose(a, env, lambda x: t.emit(ev.opMoveF_F, real(self.number(x, env, logical=True)), out))
            return out
        if op == "power":
            return self.power(self.number(a[0], env), self.number(a[1], env))
        if op in ("least", "most"):
            x, y = self.number(a[0], env), self.number(a[1], env)
            out, done = self.number_slot(x), self.label()
            self.jump(ev.opJr_LteqF if op == "least" else ev.opJr_GteqF, done, out, real(y))
            t.emit(ev.opMoveF_F, real(y), out)
            t.label(done)
            return out
        if op == "trunc":
            x = self.number(a[0], env)
            if not isinstance(x, bytes):
                return math.trunc(x)
            out, done = self.number_slot(), self.label()
            t.emit(ev.opMath, ev.FLOOR, x, out)
            self.jump(ev.opJr_GteqF, done, x, real(0))
            t.emit(ev.opMath, ev.CEIL, x, out)
            t.label(done)
            return out
        if op in ("total", "lowest", "highest"):
            return self.fold(op, a[0])
        if op in ("find", "occurs"):
            return self.search(op, a[0], a[1], env)
        if op in ("plus", "minus", "multiply", "divide", "mod"):
            return self.arithmetic(op, self.number(a[0], env), self.number(a[1], env))
        if op == "round":
            x = self.number(a[0], env)
            if not isinstance(x, bytes):
                return math.floor(x + .5)
            out = self.number_slot()
            t.emit(ev.opAddF, x, real(.5), out)
            t.emit(ev.opMath, ev.FLOOR, out, out)
            return out
        if op == "math":
            return self.function(a[0], self.number(a[1], env))
        if op == "random":
            return self.random(*(self.integer(x, env, -1000000, 1000000) for x in a))
        if op == "length":
            size, out = t.take(2), self.number_slot()
            t.emit(ev.opStrings, ev.GET_SIZE, self.text(a[0], env), size)
            t.emit(ev.opMove16_F, size, out)
            return out
        if op == "size":
            out = self.number_slot()
            t.emit(ev.opMove32_F, self.lists[a[0]][2], out)
            return out
        if op == "item":
            return self.item(a, env)
        if op == "timer":
            now, out = t.take(4), self.number_slot()
            t.emit(ev.opTimer_Read, now)
            t.emit(ev.opSub32, now, self.timer, now)
            t.emit(ev.opMove32_F, now, out)
            t.emit(ev.opDivF, out, real(1000), out)
            return out
        if op == "degrees":
            count, out = t.take(4), self.number_slot()
            self.motor_types(a[0])
            self.facts.counted |= bit(a[0])
            t.emit(ev.opOutput_Get_Count, 0, index(a[0]), count)
            t.emit(ev.opSub32, count, self.zeros[a[0]], count)
            t.emit(ev.opMove32_F, count, out)
            return out
        if op == "speed":
            speed, count, out = t.take(1), t.take(4), self.number_slot()
            self.motor_types(a[0])
            t.emit(ev.opOutput_Read, 0, index(a[0]), speed, count)
            t.emit(ev.opMove8_F, speed, out)
            return out
        if op == "button":
            out, key, done = self.number_slot(0), t.take(1), self.label()
            for i, name in enumerate(BUTTONS[1:], 1):
                after = self.label()
                t.emit(ev.opUI_Button, ev.PRESSED, EV3_KEYS[name], key)
                self.jump(ev.opJr_False, after, key)
                t.emit(ev.opMoveF_F, real(i), out)
                self.goto(done)
                t.label(after)
            t.label(done)
            return out
        if op == "rgb":
            return self.sensor(op, a[::-1], env)
        if op in SENSORS:
            return self.sensor(op, a, env)
        raise Unsupported(f"{op} needs the classroom runtime")

    def arithmetic(self, op, x, y):
        t = self.t
        if not isinstance(x, bytes) and not isinstance(y, bytes):
            try:
                out = BINARY[op](x, y)
            except ZeroDivisionError:
                raise Unsupported("Dividing by zero has no answer") from None
            if abs(out) > 1e9:
                raise Unsupported("Choose a number from -1000000000 to 1000000000")
            return out
        out = self.number_slot()
        if op in ("divide", "mod"):
            if y == 0:
                raise Unsupported("Dividing by zero has no answer")
            if isinstance(y, bytes):
                self.jump(ev.opJr_EqF, self.fault(Result.MATH), y, real(0))
        if op == "divide":
            t.emit(ev.opDivF, real(x), real(y), out)
        elif op == "mod":
            # The firmware keeps the sign of the first number. Python and Classroom use the second.
            sign, done = self.number_slot(), self.label()
            t.emit(ev.opMath, ev.MOD, real(x), real(y), out)
            t.emit(ev.opMulF, out, real(y), sign)
            self.jump(ev.opJr_GteqF, done, sign, real(0))
            t.emit(ev.opAddF, out, real(y), out)
            t.label(done)
        else:
            t.emit(ARITHMETIC[op], real(x), real(y), out)
        return self.checked(out)

    def power(self, x, y):
        t = self.t
        if not isinstance(x, bytes) and not isinstance(y, bytes):
            try:
                out = power(x, y)
            except (ValueError, ZeroDivisionError):
                raise Unsupported("This power has no answer") from None
            if abs(out) > 1e9:
                raise Unsupported("Choose a number from -1000000000 to 1000000000")
            return out
        out = self.number_slot()
        t.emit(ev.opMath, ev.POW, real(x), real(y), out)
        return self.checked(out)

    def choose(self, a, env, store):
        """One of two values. Only the chosen one is worked out."""
        yes, no, done = self.label(), self.label(), self.label()
        self.condition(a[0], env, yes, no)
        self.t.label(yes)
        store(a[1])
        self.goto(done)
        self.t.label(no)
        store(a[2])
        self.t.label(done)

    def fold(self, op, name):
        """The sum, the smallest or the largest number of a list."""
        t = self.t
        if self.lists[name][0] == "t":
            raise Unsupported("Use a number here, not text")
        out, i = self.number_slot(0), t.take(4)
        again, done, skip = self.label(), self.label(), self.label()
        size = self.lists[name][2]
        with self.guarded(name):
            t.emit(ev.opMove32_32, 0, i)
            if op != "total":
                self.jump(ev.opJr_Eq32, self.fault(Result.ITEM), size, 0)
                self.load(name, i, out)
            t.label(again)
            self.jump(ev.opJr_Gteq32, done, i, size)
            with self.scratch():
                x = self.load(name, i)
                if op == "total":
                    t.emit(ev.opAddF, out, x, out)
                else:
                    self.jump(ev.opJr_LteqF if op == "lowest" else ev.opJr_GteqF, skip, out, x)
                    t.emit(ev.opMoveF_F, x, out)
                    t.label(skip)
            t.emit(ev.opAdd32, i, 1, i)
            self.goto(again)
            t.label(done)
        return self.checked(out) if op == "total" else out

    def contains(self, value, name, env, yes, no):
        t = self.t
        kind = self.lists[name][0]
        if (self.kinds.of(value, env.kinds) == "t") != (kind == "t"):
            return self.goto(no)
        with self.scratch():
            self.jump(ev.opJr_GtF, yes, self.search("contains", value, name, env), real(0))
        self.goto(no)

    def search(self, op, value, name, env):
        """The place of a value in a list (0 if absent), or how often it is there."""
        t, out = self.t, self.number_slot(0)
        kind = self.lists[name][0]
        if (self.kinds.of(value, env.kinds) == "t") != (kind == "t"):
            if op == "find":
                raise Unsupported("A number never equals text")
            return out
        with self.scratch():
            x, i = self.element(name, value, env), t.take(4)
            again, after, done = self.label(), self.label(), self.label()
            with self.guarded(name):
                t.emit(ev.opMove32_32, 0, i)
                t.label(again)
                self.jump(ev.opJr_Gteq32, done, i, self.lists[name][2])
                with self.scratch():
                    item = self.load(name, i)
                    if kind == "t":
                        same = t.take(1)
                        t.emit(ev.opStrings, ev.COMPARE, item, x, same)
                        self.jump(ev.opJr_False, after, same)
                    else:
                        self.jump(ev.opJr_NeqF, after, item, x)
                if op == "occurs":
                    t.emit(ev.opAddF, out, real(1), out)
                else:
                    t.emit(ev.opMove32_F, i, out)
                    t.emit(ev.opAddF, out, real(1), out)
                    self.goto(done)
                t.label(after)
                t.emit(ev.opAdd32, i, 1, i)
                self.goto(again)
                t.label(done)
        if op == "find":
            self.jump(ev.opJr_EqF, self.fault(Result.ITEM), out, real(0))
        return out

    def copies(self, text, times):
        """A text several times over, cut to the longest text."""
        t = self.t
        out, both = t.take(4, WORDS), t.take(4, WORDS * 2)
        end = slot(0, t.top - WORDS * 8 + TEXT_LIMIT)
        i, size, again, done = t.take(4), t.take(2), self.label(), self.label()
        t.emit(ev.opStrings, ev.DUPLICATE, quoted(""), out)
        t.emit(ev.opMove32_32, times, i)
        t.label(again)
        self.jump(ev.opJr_Lteq32, done, i, 0)
        t.emit(ev.opStrings, ev.ADD, out, text, both)
        t.emit(ev.opMove8_8, 0, end)
        t.emit(ev.opStrings, ev.DUPLICATE, both, out)
        t.emit(ev.opSub32, i, 1, i)
        t.emit(ev.opStrings, ev.GET_SIZE, out, size)
        self.jump(ev.opJr_Lt16, again, size, TEXT_LIMIT)
        t.label(done)
        return out

    def sort(self, name, descending):
        """Put each number in its place among the ones before it."""
        t = self.t
        kind, handle, size = self.lists[name]
        if kind == "t":
            raise Unsupported("Only numbers can be sorted")
        with self.guarded(name):
            i, j, before = t.take(4), t.take(4), t.take(4)
            x, y = self.number_slot(), self.number_slot()
            following, shift, place, done = (self.label() for _ in range(4))
            t.emit(ev.opMove32_32, 1, i)
            t.label(following)
            self.jump(ev.opJr_Gteq32, done, i, size)
            t.emit(ev.opArray_Read, handle, i, x)
            t.emit(ev.opMove32_32, i, j)
            t.label(shift)
            self.jump(ev.opJr_Lteq32, place, j, 0)
            t.emit(ev.opSub32, j, 1, before)
            t.emit(ev.opArray_Read, handle, before, y)
            self.jump(ev.opJr_GteqF if descending else ev.opJr_LteqF, place, y, x)
            t.emit(ev.opArray_Write, handle, j, y)
            t.emit(ev.opMove32_32, before, j)
            self.goto(shift)
            t.label(place)
            t.emit(ev.opArray_Write, handle, j, x)
            t.emit(ev.opAdd32, i, 1, i)
            self.goto(following)
            t.label(done)

    def function(self, name, x):
        if not isinstance(x, bytes):
            try:
                out = MATH[name](x)
            except (ValueError, OverflowError):
                raise Unsupported(f"{name} has no answer for {x}") from None
            if abs(out) > 1e9:
                raise Unsupported("Choose a number from -1000000000 to 1000000000")
            return out
        out = self.number_slot()
        if name == "pow10":
            self.t.emit(ev.opMath, ev.POW, real(10), x, out)
        else:
            self.t.emit(ev.opMath, MATH_OPS[name], x, out)
        return self.checked(out)

    def random(self, low, high):
        """Whole numbers from low to high. One 15-bit draw is too coarse for a wide range."""
        t = self.t
        if not isinstance(low, bytes) and not isinstance(high, bytes) and low > high:
            raise Unsupported("Put the smaller number first")
        a, b, first, second = t.take(4), t.take(4), t.take(2), t.take(2)
        x, y, span = self.number_slot(), self.number_slot(), self.number_slot()
        self.jump(ev.opJr_Gt32, self.fault(Result.VALUE), low, high)
        t.emit(ev.opRandom, 0, 32767, first)
        t.emit(ev.opRandom, 0, 32767, second)
        t.emit(ev.opMove16_F, first, x)
        t.emit(ev.opMove16_F, second, y)
        t.emit(ev.opDivF, y, real(32768), y)
        t.emit(ev.opAddF, x, y, x)
        t.emit(ev.opDivF, x, real(32768), x)
        t.emit(ev.opSub32, high, low, a)
        t.emit(ev.opAdd32, a, 1, a)
        t.emit(ev.opMove32_F, a, span)
        t.emit(ev.opMulF, x, span, x)
        t.emit(ev.opMoveF_32, x, b)
        # Rounding in DATAF can reach the end of the range.
        inside = self.label()
        self.jump(ev.opJr_Lt32, inside, b, a)
        t.emit(ev.opSub32, a, 1, b)
        t.label(inside)
        t.emit(ev.opAdd32, b, low, b)
        t.emit(ev.opMove32_F, b, x)
        return x

    def between(self, v, env, low, high, message=None):
        """A number in a range, checked now when it is fixed and on the brick otherwise."""
        x = self.number(v, env)
        if isinstance(v, dict) and v["op"] == "variable" and v["args"][0] not in env.values:
            known = self.constants.get(v["args"][0])
            if known is not None and not low <= known <= high:
                raise Unsupported(message or f"Choose a number from {low} to {high}")
        if not isinstance(x, bytes):
            if not low <= x <= high:
                raise Unsupported(message or f"Choose a number from {low} to {high}")
            return x
        self.jump(ev.opJr_LtF, self.fault(Result.VALUE), x, real(low))
        self.jump(ev.opJr_GtF, self.fault(Result.VALUE), x, real(high))
        return x

    def integer(self, v, env, low, high, message=None):
        """An int, or a DATA32 operand. Smaller operands read its low bytes."""
        x = self.between(v, env, low, high, message)
        if not isinstance(x, bytes):
            if x != int(x):
                raise Unsupported("Use a whole number")
            return int(x)
        floor, out = self.number_slot(), self.t.take(4)
        self.t.emit(ev.opMath, ev.FLOOR, x, floor)
        self.jump(ev.opJr_NeqF, self.fault(Result.VALUE), x, floor)
        self.t.emit(ev.opMoveF_32, x, out)
        return out

    def rounded(self, x, low=None):
        """Round a DATAF to DATA32, halves away from zero."""
        if not isinstance(x, bytes):
            return whole(x) if low is None else max(low, whole(x))
        near, out = self.number_slot(), self.t.take(4)
        self.t.emit(ev.opMath, ev.ROUND, x, near)
        self.t.emit(ev.opMoveF_32, near, out)
        if low is not None:
            fine = self.label()
            self.jump(ev.opJr_Gteq32, fine, out, low)
            self.t.emit(ev.opMove32_32, low, out)
            self.t.label(fine)
        return out

    def scaled(self, x, factor):
        if not isinstance(x, bytes):
            return x * factor
        if factor == 1:
            return x
        out = self.number_slot()
        self.t.emit(ev.opMulF, x, real(factor), out)
        return out

    # Text

    def variable(self, name, env):
        if name in env.values:
            return env.values[name]
        if name not in self.variables:
            raise Unsupported(f"assign {name} before using it")
        return self.variables[name]

    def text(self, v, env):
        """The operand of a zero-terminated string of at most TEXT_LIMIT characters."""
        t = self.t
        if not isinstance(v, dict):
            text = v if isinstance(v, str) else number_text(v)
            return quoted(ascii_text(text)[:TEXT_LIMIT])
        kind = self.kinds.of(v, env.kinds)
        if kind != "t":
            return self.spelled(self.number(v, env, logical=True), kind)
        op, a = v["op"], v["args"]
        if op == "variable":
            code = self.variable(a[0], env).code
            if self.changing:
                out = t.take(4, WORDS)
                t.emit(ev.opStrings, ev.DUPLICATE, code, out)
                return out
            return code
        if op == "result":
            return self.invoke(v, env).code
        if op == "choose":
            out = t.take(4, WORDS)
            self.choose(a, env, lambda x: t.emit(ev.opStrings, ev.DUPLICATE, self.text(x, env), out))
            return out
        if op == "copies":
            return self.copies(self.text(a[0], env), self.integer(a[1], env, -1e9, 1e9))
        if op == "decimals":
            x = self.number(a[0], env)
            if not isinstance(x, bytes):
                return quoted(f"{x + 0:{a[1]}}")
            out, plain = t.take(4, 8), self.number_slot()
            t.emit(ev.opAddF, x, real(0), plain)
            t.emit(ev.opStrings, ev.VALUE_FORMATTED, plain, quoted("%" + a[1]), 32, out)
            return out
        if op in ("join", "plus"):
            out = t.take(4, WORDS * 2)
            offset = t.top - WORDS * 8
            t.emit(ev.opStrings, ev.ADD, self.text(a[0], env), self.text(a[1], env), out)
            t.emit(ev.opMove8_8, 0, slot(0, offset + TEXT_LIMIT))
            return out
        if op == "items":
            return self.listed(a[0])
        return self.item(a, env)

    def spelled(self, x, kind="n"):
        """Write a number as the simulator does: whole numbers without a point."""
        t = self.t
        if not isinstance(x, bytes):
            return quoted(number_text(bool(x) if kind == "b" else x))
        out, done, other = t.take(4, 6), self.label(), self.label()
        if kind == "b":
            self.jump(ev.opJr_EqF, other, x, real(0))
            t.emit(ev.opStrings, ev.DUPLICATE, quoted("True"), out)
            self.goto(done)
            t.label(other)
            t.emit(ev.opStrings, ev.DUPLICATE, quoted("False"), out)
        else:
            plain, floor = self.number_slot(), self.number_slot()
            t.emit(ev.opAddF, x, real(0), plain)        # no negative zero
            t.emit(ev.opMath, ev.FLOOR, plain, floor)
            self.jump(ev.opJr_NeqF, other, plain, floor)
            t.emit(ev.opStrings, ev.VALUE_FORMATTED, plain, quoted("%.0f"), 24, out)
            self.goto(done)
            t.label(other)
            t.emit(ev.opStrings, ev.VALUE_FORMATTED, plain, quoted("%.6g"), 24, out)
        t.label(done)
        return out

    # Conditions

    def condition(self, v, env, yes, no):
        """Jump to one of two labels."""
        t = self.t
        if not isinstance(v, dict):
            return self.goto(yes if v else no)
        op, a = v["op"], v["args"]
        if op == "not":
            return self.condition(a[0], env, no, yes)
        if op in ("and", "or"):
            middle = self.label()
            self.condition(a[0], env, *((middle, no) if op == "and" else (yes, middle)))
            t.label(middle)
            return self.condition(a[1], env, yes, no)
        if op in SIGNS:
            kinds = [self.kinds.of(x, env.kinds) == "t" for x in a]
            if all(kinds):
                if op != "equal":
                    raise Unsupported("Text can only be compared with =")
                same = t.take(1)
                t.emit(ev.opStrings, ev.COMPARE, self.text(a[0], env), self.text(a[1], env), same)
                self.jump(ev.opJr_True, yes, same)
                return self.goto(no)
            if any(kinds):
                if op == "equal":
                    raise Unsupported("A number never equals text")
                raise Unsupported("Compare a number with a number")
            return self.compare(SIGNS[op], *(self.number(x, env, logical=True) for x in a), yes, no)
        if op == "contains":
            return self.contains(a[0], a[1], env, yes, no)
        if op == "button_is":
            key = t.take(1)
            t.emit(ev.opUI_Button, ev.PRESSED, EV3_KEYS[a[0]], key)
            self.jump(ev.opJr_True, *((yes,) if a[1] == "pressed" else (no,)), key)
            return self.goto(no if a[1] == "pressed" else yes)
        if op in READINGS:
            x = self.sensor(READINGS[op], [a[0], a[-1]] if op == "distance_is" else a[:1], env)
            if op == "pressed":
                return self.compare("=", x, float(a[1] == "pressed"), yes, no)
            if op == "color_is":
                return self.compare("=", x, COLORS.index(a[1]), yes, no)
            limit = self.number(a[2], env)
            if a[1] == "changed by":
                return self.changed(v, x, limit, yes, no)
            return self.compare(a[1], x, limit, yes, no)
        if self.kinds.of(v, env.kinds) == "t":
            size = t.take(2)
            t.emit(ev.opStrings, ev.GET_SIZE, self.text(v, env), size)
            self.jump(ev.opJr_Gt16, yes, size, 0)
            return self.goto(no)
        self.compare("=", self.number(v, env, logical=True), 0, no, yes)

    def compare(self, sign, x, y, yes, no):
        self.jump(JUMPS[sign], yes, real(x), real(y))
        self.goto(no)

    def changed(self, v, angle, limit, yes, no):
        """Compare with the last angle this block reacted to in the same run of the stack."""
        t = self.t
        key = id(self.t), id(v)
        if key not in self.limits_at:
            self.limits_at[key] = self.share(4), self.share(1)
            t.sites.append(self.limits_at[key][1])
        base, known = self.limits_at[key]
        compare, change, size = self.label(), self.number_slot(), self.number_slot()
        self.jump(ev.opJr_True, compare, known)
        t.emit(ev.opMoveF_F, angle, base)
        t.emit(ev.opMove8_8, 1, known)
        t.label(compare)
        t.emit(ev.opSubF, angle, base, change)
        t.emit(ev.opMath, ev.ABS, change, change)
        t.emit(ev.opMath, ev.ABS, real(limit), size)
        self.jump(ev.opJr_LtF, no, change, size)
        t.emit(ev.opMoveF_F, angle, base)
        self.goto(yes)

    def wait_for(self, v, env):
        t = self.t
        test, pause, done = self.label(), self.label(), self.label()
        t.label(test)
        with self.scratch():
            self.condition(v, env, done, pause)
        t.label(pause)
        t.pause(POLL_MS)
        self.goto(test)
        t.label(done)

    # Sensors

    def sensor(self, what, args, env):
        """One valid reading in the block's unit."""
        t, out = self.t, self.number_slot()
        port = self.integer(args[0], env, 1, 4, "choose a sensor port from 1 to 4")
        if not isinstance(port, bytes):
            self.reading(what, port - 1, out, args, env)
        else:
            done = self.label()
            for p in range(4):
                after = self.label()
                self.jump(ev.opJr_Neq32, after, port, p + 1)
                self.reading(what, p, out, args, env)
                self.goto(done)
                t.label(after)
            t.label(done)
        if what == "distance":
            t.emit(ev.opDivF, out, real({"cm": 10, "mm": 1, "inches": 25.4}[args[1]]), out)
        return out

    def reading(self, what, port, out, args, env):
        t = self.t
        raw = self.sample(what, port)
        if what == "remote":
            channel = self.integer(args[1], env, 1, 4)
            raw = self.pick(raw, channel) if isinstance(channel, bytes) else raw[channel - 1]
        elif what == "rgb":
            raw = raw[("red", "green", "blue").index(args[1])]
        elif len(raw) == 2:
            raw = raw[what in ("gyro_rate", "beacon_distance")]
        else:
            raw = raw[0]
        t.emit(ev.opMove32_F, raw, out)
        if what == "angle" and "reset_angle" in self.ops:
            t.emit(ev.opSubF, out, self.origins[port], out)
        elif what == "reflection" and "calibrate" in self.ops:
            low, high = self.levels[port]
            span, above, done = self.number_slot(), self.label(), self.label()
            self.jump(ev.opJr_GteqF, self.fault(Result.VALUE), low, high)
            t.emit(ev.opSubF, high, low, span)
            t.emit(ev.opSubF, out, low, out)
            t.emit(ev.opMulF, out, real(100), out)
            t.emit(ev.opDivF, out, span, out)
            t.emit(ev.opAddF, out, real(.5), out)
            t.emit(ev.opMath, ev.FLOOR, out, out)
            self.jump(ev.opJr_GtF, above, out, real(0))
            t.emit(ev.opMoveF_F, real(0), out)
            t.label(above)
            self.jump(ev.opJr_LtF, done, out, real(100))
            t.emit(ev.opMoveF_F, real(100), out)
            t.label(done)

    def pick(self, values, number):
        """One of several values, by a number from 1 that is only known on the brick."""
        t, out, done = self.t, self.t.take(4), self.label()
        for i, value in enumerate(values, 1):
            t.emit(ev.opMove32_32, value, out)
            self.jump(ev.opJr_Eq32, done, number, i)
        t.label(done)
        return out

    def sample(self, what, port):
        """Ask for the mode, then wait until the sensor has data from it."""
        t = self.t
        self.facts.modes.setdefault((port, what), set()).add(id(t))
        sensor = SENSORS[what]
        if self.known and what in ("angle", "gyro_rate") and all(
                (port, x) in self.known.modes for x in ("angle", "gyro_rate")):
            sensor = GYRO_BOTH
        mode, count = sensor.mode, sensor.raw_count or 1
        values = [t.take(4) for _ in range(count)]
        device, now, busy, tries = (t.take(1) for _ in range(4))
        poll, again, ready, found = (self.label() for _ in range(4))
        with self.alone(self.contended(port)):
            t.emit(ev.opMove8_8, 100, tries)
            t.label(poll)
            t.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, port, device, now)
            for kind in sensor.type_ids[:-1]:
                self.jump(ev.opJr_Eq8, found, device, kind)
            self.jump(ev.opJr_Neq8, self.fault(sensor.missing, port + 1), device, sensor.type_ids[-1])
            t.label(found)
            if sensor == TOUCH:
                level, pressed = t.take(1), self.label()
                t.emit(ev.opInput_Read, 0, port, 0, mode, level)
            else:
                t.emit(ev.opInput_ReadExt, 0, port, 0, mode, ev.DATA_RAW, count, *values)
            self.jump(ev.opJr_Neq8, again, now, mode)
            t.emit(ev.opInput_Test, 0, port, busy)
            self.jump(ev.opJr_True, again, busy)
            if sensor == TOUCH:
                self.jump(ev.opJr_Lt8, again, level, 0)
                t.emit(ev.opMove32_32, 1, values[0])
                self.jump(ev.opJr_Gteq8, pressed, level, 50)
                t.emit(ev.opMove32_32, 0, values[0])
                t.label(pressed)
            else:
                if sensor == BEACON:
                    seen = self.label()
                    self.jump(ev.opJr_Neq32, seen, values[1], NO_BEACON)
                    t.emit(ev.opMove32_32, 0, values[0])
                    t.emit(ev.opMove32_32, -1, values[1])
                    self.goto(ready)
                    t.label(seen)
                for value in values:
                    self.jump(ev.opJr_Lt32, again, value, sensor.minimum)
                    self.jump(ev.opJr_Gt32, again, value, sensor.maximum)
            self.goto(ready)
            t.label(again)
            t.emit(ev.opSub8, tries, 1, tries)
            self.jump(ev.opJr_False, self.fault(sensor.timeout, port + 1), tries)
            t.pause(POLL_MS)
            self.goto(poll)
            t.label(ready)
        return values

    # Motors

    def motor_types(self, ports, same=False):
        """Stop with a fault instead of driving a port without a motor."""
        t = self.t
        with self.scratch():
            kind, mode, first = t.take(1), t.take(1), t.take(1)
            for i, p in enumerate(ports):
                missing = self.fault(Result.NO_MOTOR, index(p) + 1)
                t.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, ev.port_motor_input(bit(p)), kind, mode)
                self.jump(ev.opJr_Lt8, missing, kind, ev.EV3_LARGE_MOTOR)
                self.jump(ev.opJr_Gt8, missing, kind, ev.EV3_MEDIUM_MOTOR)
                if same and i == 0:
                    t.emit(ev.opMove8_8, kind, first)
                elif same:
                    self.jump(ev.opJr_Neq8, self.fault(Result.MIXED), kind, first)

    def brake(self, port):
        return self.brakes[port] if self.ops & {"motor_brake", "move_brake"} else 1

    def commanded(self, ports):
        self.facts.motors |= bit(ports)
        if self.many:
            for p in ports:
                self.t.emit(ev.opAdd8, self.turns[p], 1, self.turns[p])

    def halt_motors(self, ports):
        self.commanded(ports)
        for p in ports:
            self.t.emit(ev.opOutput_Stop, 0, bit(p), self.brake(p))

    def travel(self, amount, unit, env):
        """Milliseconds or motor degrees, at least one."""
        x = self.between(amount, env, .001, 100000)
        return self.rounded(self.scaled(x, {"seconds": 1000, "degrees": 1, "rotations": 360}[unit]), 1)

    def speed_of(self, port):
        if "motor_speed" not in self.ops:
            return 75
        known = self.known_speeds[port]
        return self.speeds[port] if known is None else known

    def motors(self, ports, speeds, travel, env, power=False):
        """Run separate motors: until told otherwise, for a time, or for an angle."""
        t = self.t
        self.motor_types(ports)
        amount = self.travel(*travel, env) if travel else FOREVER
        measured = travel and travel[1] != "seconds"
        command = (ev.opOutput_Step_Speed if measured else
                   ev.opOutput_Time_Power if power else ev.opOutput_Time_Speed)
        groups = {}
        for p in ports:
            # One command for all motors at the same speed starts them together.
            groups.setdefault((speeds[p], self.brake(p)), []).append(p)
        for (speed, brake), group in groups.items():
            speed, group = self.rounded(speed), "".join(group)
            stop, done = self.label(), self.label()
            if speed == 0 and travel:
                raise Unsupported("choose a nonzero speed for a turn")
            if isinstance(speed, bytes):
                self.jump(ev.opJr_Eq32, self.fault(Result.SPEED) if measured else stop, speed, 0)
            if speed != 0:
                self.commanded(group)
                t.emit(command, 0, bit(group), speed, 0, amount, 0, brake)
            if speed == 0 or isinstance(speed, bytes) and not measured:
                self.goto(done)
                t.label(stop)
                self.halt_motors(group)
                t.label(done)
        if measured:
            self.finish_travel([(p,) for p in ports])
        elif travel:
            t.pause(amount)

    def turn_to(self, port, angle, speed, env):
        """Turn the shortest way to an angle counted from the last reset."""
        t, go, done = self.t, self.label(), self.label()
        target = self.rounded(self.between(angle, env, -1000000, 1000000))
        speed = self.rounded(self.between(speed, env, 1, 100))
        self.motor_types(port)
        self.facts.counted |= bit(port)
        left, signed = t.take(4), t.take(4)
        t.emit(ev.opOutput_Get_Count, 0, index(port), left)
        t.emit(ev.opSub32, left, self.zeros[port], left)
        t.emit(ev.opSub32, target, left, left)
        self.jump(ev.opJr_Eq32, done, left, 0)
        t.emit(ev.opMove32_32, speed, signed)
        self.jump(ev.opJr_Gt32, go, left, 0)
        t.emit(ev.opSub32, 0, left, left)
        t.emit(ev.opSub32, 0, signed, signed)
        t.label(go)
        self.commanded(port)
        t.emit(ev.opOutput_Step_Speed, 0, bit(port), signed, 0, left, 0, self.brake(port))
        self.finish_travel([(port,)])
        t.label(done)

    def finish_travel(self, groups):
        """Wait for the motors. A new command from another stack ends the wait too."""
        t = self.t
        ports = "".join(p for group in groups for p in group)
        now, busy = t.take(4), t.take(1)
        moving, done = self.label(), self.label()
        state = [(group, t.take(4), [t.take(4) for _ in group]) for group in groups]
        turns = {p: t.take(1) for p in ports} if self.many else {}
        for p, turn in turns.items():
            t.emit(ev.opMove8_8, self.turns[p], turn)
        for group, since, counts in state:
            t.emit(ev.opTimer_Read, since)
            for p, count in zip(group, counts):
                t.emit(ev.opOutput_Get_Count, 0, index(p), count)
        t.label(moving)
        t.pause(POLL_MS)
        for p, turn in turns.items():
            self.jump(ev.opJr_Neq8, done, self.turns[p], turn)
        t.emit(ev.opOutput_Test, 0, bit(ports), busy)
        self.jump(ev.opJr_False, done, busy)
        for group, since, counts in state:
            after = self.label()
            t.emit(ev.opOutput_Test, 0, bit(group), busy)
            self.jump(ev.opJr_False, after, busy)
            for p, count in zip(group, counts):
                same = self.label()
                t.emit(ev.opOutput_Get_Count, 0, index(p), now)
                self.jump(ev.opJr_Eq32, same, now, count)
                t.emit(ev.opMove32_32, now, count)
                t.emit(ev.opTimer_Read, since)
                t.label(same)
            t.emit(ev.opTimer_Read, now)
            t.emit(ev.opSub32, now, since, now)
            self.jump(ev.opJr_Gteq32, self.fault(Result.NO_ROTATION, index(group[0]) + 1), now, STALL_MS)
            t.label(after)
        self.goto(moving)
        t.label(done)

    def each_pair(self, action):
        """Emit code for every wheel pair the lesson names, and pick one on the brick."""
        if len(self.pairs) == 1:
            return action(self.pairs[0])
        done = self.label()
        for i, pair in enumerate(self.pairs):
            after = self.label()
            self.jump(ev.opJr_Neq8, after, self.pair, i)
            with self.scratch():
                action(pair)
            self.goto(done)
            self.t.label(after)
        self.t.label(done)

    def drive(self, op, a, env):
        t = self.t
        travel = None
        if op in ("tank", "start_tank"):
            left, right = (self.between(v, env, -100, 100, "speed must be from -100 to 100") for v in a[-2:])
            if op == "tank":
                travel = a[:2]
        else:
            turn, speed = a[0], self.move_speed
            if "move_speed" not in self.ops:
                speed = 50
            elif self.known_speeds["move"] is not None:
                speed = self.known_speeds["move"]
            if op == "move":
                turn, speed = 0, speed if a[0] == "forward" else self.scaled(speed, -1)
            elif op in ("drive", "start_drive"):
                speed = self.between(a[-1], env, -100, 100, "speed must be from -100 to 100")
            if op in ("move", "drive", "steer"):
                travel = a[1:3]
            turn = self.between(turn, env, -100, 100, "turn must be from -100 to 100")
            left, right = self.steered(turn, speed)
        amount = self.travel(*travel, env) if travel else 0
        measured = travel and travel[1] != "seconds"
        self.each_pair(lambda pair: self.synchronized(pair, left, right, amount, travel, measured))
        if travel and not measured:
            t.pause(amount)

    def steered(self, turn, speed):
        """Classroom steering, from -100 (left on the spot) to 100 (right on the spot)."""
        t = self.t
        if not isinstance(turn, bytes):
            inner = self.scaled(speed, 1 - abs(turn) / 50)
            return (inner, speed) if turn < 0 else (speed, inner)
        ratio, inner, left, right = (self.number_slot() for _ in range(4))
        other, done = self.label(), self.label()
        t.emit(ev.opMath, ev.ABS, turn, ratio)
        t.emit(ev.opDivF, ratio, real(50), ratio)
        t.emit(ev.opSubF, real(1), ratio, ratio)
        t.emit(ev.opMulF, real(speed), ratio, inner)
        self.jump(ev.opJr_LtF, other, turn, real(0))
        t.emit(ev.opMoveF_F, real(speed), left)
        t.emit(ev.opMoveF_F, inner, right)
        self.goto(done)
        t.label(other)
        t.emit(ev.opMoveF_F, inner, left)
        t.emit(ev.opMoveF_F, real(speed), right)
        t.label(done)
        return left, right

    def synchronized(self, pair, left, right, amount, travel, measured):
        """Drive a pair with the firmware's speed and turn ratio.

        A positive ratio slows the motor on the later port letter. The inner
        speed is cut to a whole number, so a crawl becomes a turn on one wheel.
        """
        t = self.t
        self.motor_types(pair, same=True)
        first, second = (left, right) if pair[0] < pair[1] else (right, left)
        stop, done = self.label(), self.label()
        if isinstance(first, bytes) or isinstance(second, bytes):
            speed, turn = self.ratio(first, second, stop if not measured else self.fault(Result.SPEED))
        else:
            fast, slow, sign = ((first, second, 1) if abs(first) >= abs(second) else (second, first, -1))
            speed = whole(fast)
            if speed:
                turn = whole(100 * (1 - slow / fast))
                if turn != 100 and abs(speed * (100 - turn)) < 100:
                    turn = 100
                turn *= sign
            elif travel:
                raise Unsupported("choose a nonzero speed for a turn")
        if speed != 0:
            if travel:
                if isinstance(amount, bytes):
                    fine, limited = self.label(), t.take(4)
                    t.emit(ev.opMove32_32, amount, limited)
                    self.jump(ev.opJr_Lteq32, fine, amount, SYNC_LIMIT)
                    t.emit(ev.opMove32_32, SYNC_LIMIT, limited)
                    t.label(fine)
                    amount = limited
                else:
                    amount = min(amount, SYNC_LIMIT)
            if measured:
                turn = self.whole_steps(amount, turn)
            self.commanded(pair)
            t.emit(ev.opOutput_Time_Sync if travel and not measured else ev.opOutput_Step_Sync, 0,
                   bit(pair), speed, turn, amount, self.brake(min(pair)))
            if measured:
                self.finish_travel([tuple(sorted(pair))])
            self.goto(done)
        t.label(stop)
        if not measured:
            self.halt_motors(pair)
        t.label(done)

    def ratio(self, first, second, still):
        """The same choice as synchronized(), made on the brick."""
        t = self.t
        fast, slow, sign, size, other = (self.number_slot() for _ in range(5))
        swap, chosen, fine = self.label(), self.label(), self.label()
        t.emit(ev.opMath, ev.ABS, real(first), size)
        t.emit(ev.opMath, ev.ABS, real(second), other)
        self.jump(ev.opJr_LtF, swap, size, other)
        t.emit(ev.opMoveF_F, real(first), fast)
        t.emit(ev.opMoveF_F, real(second), slow)
        t.emit(ev.opMoveF_F, real(1), sign)
        self.goto(chosen)
        t.label(swap)
        t.emit(ev.opMoveF_F, real(second), fast)
        t.emit(ev.opMoveF_F, real(first), slow)
        t.emit(ev.opMoveF_F, real(-1), sign)
        t.label(chosen)
        speed = self.rounded(fast)
        self.jump(ev.opJr_Eq32, still, speed, 0)
        t.emit(ev.opDivF, slow, fast, other)
        t.emit(ev.opSubF, real(1), other, other)
        t.emit(ev.opMulF, other, real(100), other)
        turn, inner = self.rounded(other), t.take(4)
        t.emit(ev.opSub32, 100, turn, inner)
        t.emit(ev.opMul32, inner, speed, inner)
        self.jump(ev.opJr_Gteq32, fine, inner, 100)
        self.jump(ev.opJr_Lteq32, fine, inner, -100)
        t.emit(ev.opMove32_32, 100, turn)
        t.label(fine)
        t.emit(ev.opMoveF_32, sign, inner)
        t.emit(ev.opMul32, turn, inner, turn)
        return speed, turn

    def whole_steps(self, amount, turn):
        """Zero steps would mean endless travel for the slower wheel."""
        if not isinstance(amount, bytes) and not isinstance(turn, bytes):
            return turn if abs(turn) == 100 or amount * abs(100 - abs(turn)) >= 100 else (
                100 if turn > 0 else -100)
        t = self.t
        out, size, fine, right = t.take(4), t.take(4), self.label(), self.label()
        t.emit(ev.opMove32_32, turn, out)
        t.emit(ev.opMove32_32, turn, size)
        self.jump(ev.opJr_Gteq32, right, size, 0)
        t.emit(ev.opSub32, 0, size, size)
        t.label(right)
        t.emit(ev.opSub32, 100, size, size)
        t.emit(ev.opMul32, size, amount, size)
        self.jump(ev.opJr_Gteq32, fine, size, 100)
        self.jump(ev.opJr_Lteq32, fine, size, -100)
        t.emit(ev.opMove32_32, 100, out)
        self.jump(ev.opJr_Gteq32, fine, turn, 0)
        t.emit(ev.opMove32_32, -100, out)
        t.label(fine)
        return out

    # Lists

    def item_at(self, name, index_value, env, extra=0):
        """A zero-based DATA32 position inside the list, or a fault."""
        t = self.t
        position = self.integer(index_value, env, -1e9, 1e9)
        out, end = t.take(4), t.take(4)
        t.emit(ev.opSub32, position, 1, out)
        t.emit(ev.opAdd32, self.lists[name][2], extra, end)
        self.jump(ev.opJr_Lt32, self.fault(Result.ITEM), out, 0)
        self.jump(ev.opJr_Gteq32, self.fault(Result.ITEM), out, end)
        return out

    def item(self, a, env):
        with self.guarded(a[1]):
            return self.load(a[1], self.item_at(a[1], a[0], env))

    def load(self, name, position, out=None):
        t = self.t
        kind, handle, _ = self.lists[name]
        if kind != "t":
            out = out or self.number_slot()
            t.emit(ev.opArray_Read, handle, position, out)
            return out
        out, start = out or t.take(4, WORDS), t.take(4)
        t.emit(ev.opMul32, position, TEXT_BYTES, start)
        t.emit(ev.opArray, ev.READ_CONTENT, ev.USER_SLOT, handle, start, TEXT_BYTES, out)
        return out

    def store(self, name, position, source):
        """Write an element. ARRAY_WRITE makes the array longer when needed."""
        t = self.t
        kind, handle, _ = self.lists[name]
        if kind != "t":
            t.emit(ev.opArray_Write, handle, position, source)
            return
        with self.scratch():
            place, word = t.take(4), t.take(4)
            size, i, again = t.take(2), t.take(2), self.label()
            t.emit(ev.opStrings, ev.GET_SIZE, source, size)
            t.emit(ev.opDiv16, size, 4, size)
            t.emit(ev.opMul32, position, WORDS, place)
            t.emit(ev.opMove16_16, 0, i)
            t.label(again)
            t.emit(ev.opRead32, source, i, word)
            t.emit(ev.opArray_Write, handle, place, word)
            t.emit(ev.opAdd32, place, 1, place)
            t.emit(ev.opAdd16, i, 1, i)
            self.jump(ev.opJr_Lteq16, again, i, size)

    @contextmanager
    def guarded(self, name):
        """Changing a list takes several instructions, so stacks take turns."""
        users = self.facts.lists.setdefault(name, set())
        users.add(id(self.t))
        with self.alone(self.known is None or len(self.known.lists.get(name, ())) > 1):
            yield

    def element(self, name, v, env):
        """A value ready to store, in a place that cannot change meanwhile."""
        kind = self.lists[name][0]
        if kind != "t":
            return self.number_slot(self.number(v, env, logical=True))
        out = self.t.take(4, WORDS)
        self.t.emit(ev.opStrings, ev.DUPLICATE, self.text(v, env), out)
        return out

    def change_list(self, op, a, env):
        t = self.t
        name = a[1] if op == "replace" else a[-1]
        _, _, size = self.lists[name]
        value = None
        if op in ("append", "insert", "replace"):
            value = self.element(name, a[2] if op == "replace" else a[0], env)
        with self.guarded(name):
            if op == "delete_all":
                t.emit(ev.opMove32_32, 0, size)
                return
            if op in ("append", "insert"):
                self.jump(ev.opJr_Gteq32, self.fault(Result.FULL), size, LIST_LIMIT)
            if op == "append":
                self.store(name, size, value)
                t.emit(ev.opAdd32, size, 1, size)
                return
            position = self.item_at(name, a[1] if op == "insert" else a[0], env, int(op == "insert"))
            if op == "replace":
                self.store(name, position, value)
                return
            # Shift one element at a time, from the end for insert and to the front for delete.
            i, other = t.take(4), t.take(4)
            moved = t.take(4, WORDS if self.lists[name][0] == "t" else 1)
            again, done = self.label(), self.label()
            t.emit(ev.opMove32_32, size if op == "insert" else position, i)
            if op == "delete":
                t.emit(ev.opSub32, size, 1, size)
            t.label(again)
            self.jump(ev.opJr_Lteq32 if op == "insert" else ev.opJr_Gteq32, done, i,
                      position if op == "insert" else size)
            step = -1 if op == "insert" else 1
            t.emit(ev.opAdd32, i, step, other)
            with self.scratch():
                self.load(name, other, moved)
                self.store(name, i, moved)
            t.emit(ev.opMove32_32, other, i)
            self.goto(again)
            t.label(done)
            if op == "insert":
                self.store(name, position, value)
                t.emit(ev.opAdd32, size, 1, size)

    def listed(self, name):
        """Spell a list like Python does, cut to the longest text."""
        t = self.t
        kind, _, size = self.lists[name]
        out, both = t.take(4, WORDS), t.take(4, WORDS * 2)
        end = slot(0, t.top - WORDS * 8 + TEXT_LIMIT)
        i, length, again, done = t.take(4), t.take(2), self.label(), self.label()

        def add(piece):
            # STRINGS ADD cannot write to its own input.
            t.emit(ev.opStrings, ev.ADD, out, piece, both)
            t.emit(ev.opMove8_8, 0, end)
            t.emit(ev.opStrings, ev.DUPLICATE, both, out)

        t.emit(ev.opStrings, ev.DUPLICATE, quoted("["), out)
        t.emit(ev.opMove32_32, 0, i)
        with self.guarded(name):
            t.label(again)
            self.jump(ev.opJr_Gteq32, done, i, size)
            with self.scratch():
                first = self.label()
                self.jump(ev.opJr_Eq32, first, i, 0)
                add(quoted(", "))
                t.label(first)
                value = self.load(name, i)
                if kind == "t":
                    add(quoted("'"))
                    add(value)
                    add(quoted("'"))
                else:
                    add(self.spelled(value, kind))
            t.emit(ev.opAdd32, i, 1, i)
            t.emit(ev.opStrings, ev.GET_SIZE, out, length)
            self.jump(ev.opJr_Lt16, again, length, TEXT_LIMIT)
            t.label(done)
        add(quoted("]"))
        return out

    # Screen and sound

    @contextmanager
    def drawing(self):
        """Another stack must not change the font halfway."""
        self.facts.drawn = True
        if self.many:
            self.t.emit(ev.opSleep)
        yield
        self.t.emit(ev.opUI_Draw, ev.UPDATE)

    def write(self, v, x, y, font, env, whole_line=False):
        t = self.t
        number, width, height = FONTS[font]
        text = self.text(v, env)
        width_now = None
        if not whole_line and not isinstance(x, bytes) and not isinstance(y, bytes):
            # Replace what this block drew before: 9 after 10 must not read 90.
            old, size, width_now = self.share(2), t.take(2), t.take(2)
            t.emit(ev.opStrings, ev.GET_SIZE, text, size)
            t.emit(ev.opMul16, size, width, width_now)
        with self.drawing():
            if whole_line:
                t.emit(ev.opUI_Draw, ev.FILLRECT, 0, 0, y, 178, 10)
            elif width_now:
                fresh = self.label()
                self.jump(ev.opJr_Eq16, fresh, old, 0)
                t.emit(ev.opUI_Draw, ev.FILLRECT, 0, x, y, old, height)
                t.label(fresh)
                t.emit(ev.opMove16_16, width_now, old)
            t.emit(ev.opUI_Draw, ev.SELECT_FONT, number)
            t.emit(ev.opUI_Draw, ev.TEXT, 1, x, y, text)

    def print(self, v, env):
        """Write below the last printed line, over several lines if needed. Scroll a full screen."""
        t = self.t
        text = t.take(4, WORDS)
        start = t.top - WORDS * 4
        t.emit(ev.opStrings, ev.DUPLICATE, self.text(v, env), text)
        fixed = len(ascii_text(v if isinstance(v, str) else number_text(v))) if not isinstance(v, dict) else None
        longest = TEXT_LIMIT if fixed is None else max(min(fixed, TEXT_LIMIT), 1)
        size, kept, y, done, room = t.take(2), t.take(1), t.take(4), self.label(), None
        t.emit(ev.opStrings, ev.GET_SIZE, text, size)
        with self.drawing():
            t.emit(ev.opUI_Draw, ev.SELECT_FONT, 0)
            for at in range(0, longest, PRINT_WIDTH):
                if at and fixed is None:
                    self.jump(ev.opJr_Lteq16, done, size, at)
                room = self.label()
                self.jump(ev.opJr_Lt32, room, self.printed, PRINT_LINES)
                t.emit(ev.opUI_Draw, ev.SCROLL, 10)
                t.emit(ev.opMove32_32, PRINT_LINES - 1, self.printed)
                t.label(room)
                t.emit(ev.opMul32, self.printed, 10, y)
                t.emit(ev.opUI_Draw, ev.FILLRECT, 0, 0, y, 178, 10)
                end = slot(0, start + at + PRINT_WIDTH)
                split = at + PRINT_WIDTH < TEXT_LIMIT
                if split:
                    t.emit(ev.opMove8_8, end, kept)
                    t.emit(ev.opMove8_8, 0, end)
                t.emit(ev.opUI_Draw, ev.TEXT, 1, 0, y, slot(0, start + at))
                if split:
                    t.emit(ev.opMove8_8, kept, end)
                t.emit(ev.opAdd32, self.printed, 1, self.printed)
            t.label(done)

    def image(self, name):
        """Simple pictures from lines and circles. The firmware has no such images itself."""
        t = self.t

        def line(*points):
            for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):
                t.emit(ev.opUI_Draw, ev.LINE, 1, *(p + (dy if i % 2 else dx) for i, p in enumerate(points)))

        def disc(x, y, r, color=1):
            t.emit(ev.opUI_Draw, ev.FILLCIRCLE, color, x, y, r)

        with self.drawing():
            t.emit(ev.opUI_Draw, ev.CLEAN)
            t.emit(ev.opMove32_32, 0, self.printed)
            if name in ("smile", "surprised"):
                for r in (48, 49, 50):
                    t.emit(ev.opUI_Draw, ev.CIRCLE, 1, 89, 64, r)
                disc(71, 50, 6)
                disc(107, 50, 6)
                if name == "surprised":
                    disc(89, 86, 13)
                    disc(89, 86, 9, 0)
                else:
                    points = [(61, 78), (68, 88), (78, 94), (89, 96), (100, 94), (110, 88), (117, 78)]
                    for a, b in zip(points, points[1:]):
                        line(*a, *b)
            elif name == "heart":
                disc(70, 47, 20)
                disc(108, 47, 20)
                for y in range(47, 104):
                    half = round((104 - y) * 39 / 57)
                    t.emit(ev.opUI_Draw, ev.LINE, 1, 89 - half, y, 89 + half, y)
            else:
                shapes = {"tick": [(49, 66, 77, 94), (77, 94, 129, 34)],
                          "cross": [(54, 29, 124, 99), (124, 29, 54, 99)],
                          "arrow": [(39, 64, 139, 64), (109, 34, 139, 64), (109, 94, 139, 64)]}[name]
                for shape in shapes:
                    for shift in range(-4, 5, 2):
                        x1, y1, x2, y2 = shape
                        line(x1, y1 + shift, x2, y2 + shift)

    def clear(self):
        with self.drawing():
            self.t.emit(ev.opUI_Draw, ev.CLEAN)
            self.t.emit(ev.opMove32_32, 0, self.printed)

    def tone(self, op, a, env):
        t = self.t
        pitch = "use a frequency of 250 to 10000 Hz"
        seconds = None
        if op in ("sound", "start_sound"):
            hz, seconds = SOUNDS[a[0]]
        else:
            if op != "start_beep":
                seconds = self.between(a[1], env, .001, 60)
            if op == "note":
                hz = self.integer(a[0], env, 0, 127, "Use a MIDI note from 0 to 127")
                if not isinstance(hz, bytes):
                    hz = whole(440 * 2 ** ((hz - 69) / 12))
                else:
                    power = self.number_slot()
                    t.emit(ev.opSub32, hz, 69, hz)
                    t.emit(ev.opMove32_F, hz, power)
                    t.emit(ev.opDivF, power, real(12), power)
                    t.emit(ev.opMath, ev.POW, real(2), power, power)
                    hz = self.rounded(self.scaled(power, 440))
                    self.jump(ev.opJr_Lt32, self.fault(Result.VALUE), hz, 250)
                    self.jump(ev.opJr_Gt32, self.fault(Result.VALUE), hz, 10000)
            else:
                hz = self.integer(a[0], env, 250, 10000, pitch)
        if not isinstance(hz, bytes) and not 250 <= hz <= 10000:
            raise Unsupported(pitch)
        volume = self.volume if "volume" in self.ops else 100
        if seconds is None:
            t.emit(ev.opSound, ev.TONE, volume, hz, 0)      # zero sounds until stopped
            return
        ms = self.rounded(self.scaled(seconds, 1000), 1)
        if not isinstance(ms, bytes) and ms <= 30000:
            t.emit(ev.opSound, ev.TONE, volume, hz, ms)
            if op != "start_sound":
                t.pause(ms)
            return
        # The firmware counts tones in 16 bits.
        left, part, again, fits = t.take(4), t.take(4), self.label(), self.label()
        t.emit(ev.opMove32_32, ms, left)
        t.label(again)
        t.emit(ev.opMove32_32, left, part)
        self.jump(ev.opJr_Lteq32, fits, left, 30000)
        t.emit(ev.opMove32_32, 30000, part)
        t.label(fits)
        t.emit(ev.opSound, ev.TONE, volume, hz, part)
        t.pause(part)
        t.emit(ev.opSub32, left, part, left)
        self.jump(ev.opJr_Gt32, again, left, 0)

    # Statements

    def body(self, blocks, env, end):
        for b in blocks:
            self.emitted += 1
            if self.emitted > MAX_STATEMENTS:
                raise self.at(Unsupported("This lesson is too large for the EV3"), b)
            outer = self.step
            self.step = self.numbers[id(b)]
            try:
                with self.scratch():
                    self.statement(b, env, end)
            except (ValueError, TypeError) as error:
                raise self.at(error, b)
            self.step = outer

    @staticmethod
    def at(error, block):
        if not hasattr(error, "block"):
            error.block = block
        return error

    def test(self, b):
        """The condition of a "wait until" or event block. One object per block, for changed()."""
        if b["op"] in TESTS:
            return self.tests.setdefault(id(b), {"op": TESTS[b["op"]], "args": b["args"]})
        return b["args"][0]

    def statement(self, b, env, end):
        t, op, a = self.t, b["op"], b["args"]
        if STEPS[op]["kind"] in ("loop", "branch"):
            return self.control(b, env, end)
        if STEPS[op]["group"] == "Motors":
            return self.motor_block(op, a, env)
        if STEPS[op]["group"] == "Movement":
            return self.movement_block(op, a, env)
        if op == "wait_until" or op in TESTS:
            self.wait_for(self.test(b), env)
        elif op in ("set", "change"):
            self.assign(op, a, env)
        elif op in ("append", "delete", "delete_all", "insert", "replace"):
            self.change_list(op, a, env)
        elif op == "wait":
            ms = self.rounded(self.scaled(self.between(a[0], env, 0, 3600), 1000))
            t.pause(ms) if ms != 0 else t.emit(ev.opSleep)
        elif op == "call":
            self.call(b, env, end)
        elif op == "sort":
            self.sort(*a)
        elif op == "print":
            self.print(a[0], env)
        elif op in ("break", "continue"):
            self.goto(env.loop[op == "continue"])
        elif op in ("return", "leave"):
            if op == "return" and env.answer:
                if env.answer.kind == "t":
                    t.emit(ev.opStrings, ev.DUPLICATE, self.text(a[0], env), env.answer.code)
                else:
                    t.emit(ev.opMoveF_F, real(self.number(a[0], env, logical=True)), env.answer.code)
            elif op == "return" and calls(a[0]):
                (self.text if self.kinds.of(a[0], env.kinds) == "t" else
                 lambda v, e: self.number(v, e, logical=True))(a[0], env)
            self.goto(env.leave)
        elif op in ("broadcast", "broadcast_wait"):
            self.broadcast(op, a[0], env)
        elif op == "stop":
            if a[0] == "this stack":
                self.goto(end)
            else:
                t.emit(ev.opMove8_8, 1, self.quit if a[0] == "exit program" else self.halt)
                self.goto("asleep")
        elif op == "stop_others":
            with self.alone(self.locks):
                for s in self.stacks:
                    if s is not self.hat:
                        t.emit(ev.opObject_Stop, self.ids[id(s)])
                        t.emit(ev.opMove8_8, 0, self.running[id(s)])
        elif op == "reset_timer":
            t.emit(ev.opTimer_Read, self.timer)
        elif op in ("reset_angle", "calibrate"):
            self.adjust(op, a, env)
        elif op == "volume":
            t.emit(ev.opMove32_8, self.integer(a[0], env, 0, 100),
                   self.volume)
        elif op == "stop_sounds":
            t.emit(ev.opSound, ev.BREAK)
        elif op in ("sound", "start_sound", "beep", "start_beep", "note"):
            self.tone(op, a, env)
        elif op == "led":
            t.emit(ev.opUI_Write, ev.LED, LIGHTS.index(a[0]))
        elif op == "clear":
            self.clear()
        elif op == "write":
            line = self.integer(a[1], env, 1, 12)
            if isinstance(line, bytes):
                t.emit(ev.opSub32, line, 1, line)
                t.emit(ev.opMul32, line, 10, line)
            else:
                line = (line - 1) * 10
            self.write(a[0], 0, line, "normal", env, whole_line=True)
        elif op == "draw":
            self.write(a[0], self.integer(a[1], env, 0, 177), self.integer(a[2], env, 0, 127), a[3], env)
        elif op in ("line", "pixel"):
            points = [self.integer(v, env, 0, 127 if i % 2 else 177) for i, v in enumerate(a)]
            with self.drawing():
                t.emit(ev.opUI_Draw, ev.LINE if op == "line" else ev.PIXEL, 1, *points)
        elif op == "image":
            self.image(a[0])
        elif op == "image_for":
            ms = self.rounded(self.scaled(self.between(a[1], env, 0, 3600), 1000))
            self.image(a[0])
            if ms != 0:
                t.pause(ms)
            self.clear()
        else:
            raise Unsupported(f"{op} needs the classroom runtime")

    def assign(self, op, a, env):
        t, target = self.t, self.variable(a[0], env)
        if target.kind == "t":
            t.emit(ev.opStrings, ev.DUPLICATE, self.text(a[1], env), target.code)
        elif op == "set":
            t.emit(ev.opMoveF_F, real(self.number(a[1], env, logical=True)), target.code)
        else:
            # One instruction, so two stacks can count together.
            t.emit(ev.opAddF, target.code, real(self.number(a[1], env)), target.code)
            self.checked(target.code)

    def adjust(self, op, a, env):
        t = self.t
        port = self.integer(a[0], env, 1, 4, "choose a sensor port from 1 to 4")
        done = self.label()
        for p in range(4) if isinstance(port, bytes) else [port - 1]:
            after = self.label()
            if isinstance(port, bytes):
                self.jump(ev.opJr_Neq32, after, port, p + 1)
            low, high = self.levels[p]
            if op == "reset_angle":
                t.emit(ev.opMove32_F, self.sample("angle", p)[0], self.origins[p])
            elif a[1] == "reset":
                t.emit(ev.opMoveF_F, real(0), low)
                t.emit(ev.opMoveF_F, real(100), high)
            else:
                t.emit(ev.opMove32_F, self.sample("reflection", p)[0], low if a[1] == "minimum" else high)
            self.goto(done)
            t.label(after)
        t.label(done)

    def control(self, b, env, end):
        t, op, a = self.t, b["op"], b["args"]
        if op in ("if", "if_else"):
            yes, no, done = self.label(), self.label(), self.label()
            with self.scratch():
                self.condition(a[0], env, yes, no)
            t.label(yes)
            self.nested(b["body"], env, end)
            if op == "if_else":
                self.goto(done)
            t.label(no)
            if op == "if_else":
                self.nested(b["otherwise"], env, end)
                t.label(done)
            return
        again, done, following = self.label(), self.label(), self.label()
        env = replace(env, loop=(done, following))
        if op == "forever":
            t.label(again)
            self.nested(b["body"], env, end)
            t.label(following)
            if not b["body"]:
                t.pause(POLL_MS)
            self.goto(again)
            t.label(done)
            return
        if op == "repeat":
            left = t.take(4)
            t.emit(ev.opMove32_32, self.times(a[0], env), left)
            t.label(again)
            self.jump(ev.opJr_Lteq32, done, left, 0)
            self.nested(b["body"], env, end)
            t.label(following)
            t.emit(ev.opSub32, left, 1, left)
            self.goto(again)
            t.label(done)
            return
        started, spent, more = t.take(4), t.take(4), self.label()
        t.label(again)
        with self.scratch():
            self.condition(a[0], env, done, more)
        t.label(more)
        if self.pace[id(b)] == CALCULATES and b["body"]:
            self.nested(b["body"], env, end)
            t.label(following)
            self.goto(again)
            t.label(done)
            return
        t.emit(ev.opTimer_Read, started)
        self.nested(b["body"], env, end)
        t.label(following)
        t.emit(ev.opTimer_Read, spent)
        t.emit(ev.opSub32, spent, started, spent)
        self.jump(ev.opJr_Gteq32, again, spent, ROUND_MS)
        t.emit(ev.opSub32, ROUND_MS, spent, spent)
        t.pause(spent)
        self.goto(again)
        t.label(done)

    def times(self, v, env):
        """A negative number of rounds is none, as in Python's range()."""
        return self.integer(v, env, 0 if not isinstance(v, dict) else -1e9, 100000)

    def nested(self, blocks, env, end):
        """Settings inside a loop or a branch are only known on the brick."""
        self.forget(blocks)
        self.body(blocks, env, end)
        self.forget(blocks)

    def forget(self, blocks):
        for b in every(blocks, values=True):
            if b["op"] in ("motor_speed", "move_speed", "call", "result"):
                for key in b["args"][0] if b["op"] == "motor_speed" else (
                        ["move"] if b["op"] == "move_speed" else self.known_speeds):
                    self.known_speeds[key] = None

    def invoke(self, v, env):
        """Work through a function in the middle of a calculation and return its answer."""
        kind = self.kinds.of(v, env.kinds) or "n"
        if kind == "t":
            answer = Value("t", self.t.take(4, WORDS))
            self.t.emit(ev.opStrings, ev.DUPLICATE, quoted("0"), answer.code)
        else:
            answer = Value(kind, self.number_slot(0))
        self.call(v, env, env.end, answer)
        return answer

    def call(self, b, env, end, answer=None):
        body, names, values = self.kinds.inputs(b, env.path)
        kinds = self.kinds.call(b, env.kinds, env.path)
        inner = Scope({}, kinds, (*env.path, b["args"][0]), leave=self.label(), answer=answer, end=end)
        for name, v in zip(names, values):
            if (kinds[name] or "n") == "t":
                place = self.t.take(4, WORDS)
                self.t.emit(ev.opStrings, ev.DUPLICATE, self.text(v, env), place)
            else:
                place = self.number_slot(self.number(v, env, logical=True))
            inner.values[name] = Value(kinds[name] or "n", place)
        self.nested(body, inner, end)
        self.t.label(inner.leave)

    def broadcast(self, op, message, env):
        """Start the receivers again, even those still busy with an earlier message."""
        t, own, started = self.t, None, []
        for s in self.stacks:
            if s["op"] != "receive":
                continue
            heard, after = self.label(), self.label()
            # The message to listen for belongs to the other stack, so inputs here do not count.
            pairs = (message, env), (s["args"][0], Scope({}, {}, ()))
            if len({self.kinds.of(v, scope.kinds) for v, scope in pairs}) == 2:
                continue
            with self.scratch():
                same = t.take(1)
                t.emit(ev.opStrings, ev.COMPARE, *(self.text(v, scope) for v, scope in pairs), same)
                self.jump(ev.opJr_False, after, same)
            t.label(heard)
            if s is self.hat:
                own = t.take(1)
                t.emit(ev.opMove8_8, 1, own)
            else:
                busy = self.running[id(s)]
                idle = self.label()
                with self.alone(self.locks):
                    # After SLEEP or STOP these few instructions stay together.
                    t.emit(ev.opSleep)
                    self.jump(ev.opJr_False, idle, busy)
                    t.emit(ev.opMove8_8, 0, busy)
                    t.emit(ev.opObject_Stop, self.ids[id(s)])
                    t.label(idle)
                    t.emit(ev.opMove8_8, 1, busy)
                    t.emit(ev.opObject_Start, self.ids[id(s)])
                started.append(busy)
            if s is self.hat:
                skip = self.label()
                self.goto(skip)
                t.label(after)
                t.emit(ev.opMove8_8, 0, own)
                t.label(skip)
            else:
                t.label(after)
        if own:
            self.jump(ev.opJr_True, "begin", own)
        if op == "broadcast_wait":
            waiting, busy = self.label(), self.label()
            t.label(waiting)
            for flag in started:
                self.jump(ev.opJr_True, busy, flag)
            done = self.label()
            self.goto(done)
            t.label(busy)
            t.pause(POLL_MS)
            self.goto(waiting)
            t.label(done)

    def setting(self, key, place, v, env):
        x = self.between(v, env, -100, 100, "speed must be from -100 to 100")
        self.known_speeds[key] = x if not isinstance(x, bytes) and not self.many else None
        self.t.emit(ev.opMoveF_F, real(x), place)

    def motor_block(self, op, a, env):
        t, ports = self.t, a[0]
        if op == "motor_speed":
            for p in ports:
                self.setting(p, self.speeds[p], a[1], env)
        elif op == "motor_brake":
            for p in ports:
                t.emit(ev.opMove8_8, int(a[1] != "float"), self.brakes[p])
        elif op == "motor_stop":
            self.halt_motors(ports)
        elif op == "motor_to":
            self.turn_to(ports, a[1], a[2], env)
        elif op == "reset_degrees":
            self.motor_types(ports)
            for p in ports:
                self.facts.counted |= bit(p)
                t.emit(ev.opOutput_Get_Count, 0, index(p), self.zeros[p])
        else:
            if op in ("motor", "motor_start"):
                sign = 1 if a[1] == "clockwise" else -1
                speeds = {p: self.scaled(self.speed_of(p), sign) for p in ports}
            else:
                speeds = dict.fromkeys(ports, self.between(a[-1], env, -100, 100, "speed must be from -100 to 100"))
            travel = {"motor": a[2:4], "motor_at": a[1:3]}.get(op)
            self.motors(ports, speeds, travel, env, op == "motor_power")

    def movement_block(self, op, a, env):
        t = self.t
        if op == "wheels":
            if a[0] == a[1]:
                raise Unsupported("Choose different left and right motors")
            t.emit(ev.opMove8_8, self.pairs.index("".join(a)), self.pair)
        elif op == "move_speed":
            self.setting("move", self.move_speed, a[0], env)
        elif op == "move_brake":
            self.each_pair(lambda pair: [t.emit(ev.opMove8_8, int(a[0] != "float"), self.brakes[p])
                                         for p in pair])
        elif op == "stop_moving":
            self.each_pair(self.halt_motors)
        else:
            self.drive(op, a, env)

    # Threads

    def stack(self, stack):
        t = self.t = Thread()
        self.hat = stack
        self.known_speeds = (dict.fromkeys(self.known_speeds) if self.many else
                             dict.fromkeys("ABCD", 75) | {"move": 50})
        self.jump(ev.opJr, "begin")
        t.label("body")
        self.body(stack["body"], Scope({}, {}, ()), "end")
        t.label("end")
        t.emit(ev.opMove8_8, 0, self.running[id(stack)])
        self.goto("over")
        t.label("begin")
        for site in t.sites:
            t.emit(ev.opMove8_8, 0, site)
        self.goto("body")
        self.report(t)
        return t

    def report(self, t):
        """Hand the first fault to the supervisor and wait to be stopped."""
        for (code, port, limit, step), label in t.faults.items():
            number = self.messages.setdefault((code, port, limit), len(self.messages) + 1)
            t.label(label)
            t.jump(ev.opJr_Neq8, "asleep", self.pending, 0)
            t.emit(ev.opMove16_16, step, slot(0x20, STEP))
            t.emit(ev.opMove8_8, port, self.port)
            t.emit(ev.opMove8_8, code, self.code)
            t.emit(ev.opMove8_8, number, self.pending)
            t.jump(ev.opJr, "asleep")
        t.label("asleep")
        t.pause(POLL_MS)
        t.jump(ev.opJr, "asleep")

    def watcher(self):
        """Start a stack when its condition becomes true, unless it is still running."""
        t = self.t = Thread()
        self.hat = None
        before = {id(s): self.share(1) for s in self.hats}
        t.label("poll")
        for s in self.hats:
            yes, no, after = self.label(), self.label(), self.label()
            self.step = self.numbers[id(s)]
            env = Scope({}, {}, ())
            try:
                with self.scratch():
                    if s["op"] == "when_timer":
                        limit = self.number(s["args"][0], env)
                        self.compare(">", self.number({"op": "timer", "args": []}, env), limit, yes, no)
                    else:
                        self.condition(self.test(s), env, yes, no)
            except (ValueError, TypeError) as error:
                raise self.at(error, s)
            t.label(no)
            t.emit(ev.opMove8_8, 0, before[id(s)])
            self.goto(after)
            t.label(yes)
            t.emit(ev.opSleep)
            self.jump(ev.opJr_True, after, before[id(s)])
            t.emit(ev.opMove8_8, 1, before[id(s)])
            self.jump(ev.opJr_True, after, self.running[id(s)])
            t.emit(ev.opMove8_8, 1, self.running[id(s)])
            t.emit(ev.opObject_Start, self.ids[id(s)])
            t.label(after)
        t.pause(POLL_MS)
        self.goto("poll")
        self.report(t)
        return t

    def supervisor(self):
        t = self.t = Thread()
        t.emit(ev.opMove8_8, MAGIC, ev.GVX(0))
        self.prepare()
        for s in self.stacks:
            if s["op"] == "start":
                t.emit(ev.opMove8_8, 1, self.running[id(s)])
                t.emit(ev.opObject_Start, self.ids[id(s)])
        workers = [*self.ids.values(), *([len(self.stacks) + 2] if self.hats else [])]
        if self.hats:
            t.emit(ev.opObject_Start, workers[-1])
        stop_all = [i for i in self.ids.values()]
        t.label("watch")
        self.jump(ev.opJr_True, "fault", self.pending)
        self.jump(ev.opJr_True, "finish", self.quit)
        self.jump(ev.opJr_True, "halt", self.halt)
        if not self.hats:
            for s in self.stacks:
                self.jump(ev.opJr_True, "wait", self.running[id(s)])
            self.goto("finish")
        t.label("wait")
        t.pause(POLL_MS)
        self.goto("watch")
        t.label("halt")
        with self.alone(self.locks):
            for i in stop_all:
                t.emit(ev.opObject_Stop, i)
            for flag in self.running.values():
                t.emit(ev.opMove8_8, 0, flag)
            t.emit(ev.opMove8_8, 0, self.halt)
        self.goto("watch")
        motors = self.known.motors if self.known else 0
        t.label("finish")
        for i in workers:
            t.emit(ev.opObject_Stop, i)
        t.emit(ev.opSound, ev.BREAK)
        for p in "ABCD":
            if motors & bit(p):
                t.emit(ev.opOutput_Stop, 0, bit(p), self.brake(p))
        t.emit(ev.opMove8_8, min(len(self.numbered), 255), ev.GVX(1))
        t.emit(ev.opMove16_16, len(self.numbered), slot(0x20, STEP))
        t.emit(ev.opMove8_8, Result.DONE, ev.GVX(3))
        t.pause(SUCCESS_MS)
        if motors:
            t.emit(ev.opOutput_Stop, 0, motors, 0)
        self.goto("over")
        t.label("fault")
        for i in workers:
            t.emit(ev.opObject_Stop, i)
        if motors:
            t.emit(ev.opOutput_Stop, 0, motors, 0)
        t.emit(ev.opSound, ev.BREAK)
        t.emit(ev.opUI_Draw, ev.CLEAN)
        for (code, port, limit), number in self.messages.items():
            after = self.label()
            self.jump(ev.opJr_Neq8, after, self.pending, number)
            t.emit(ev.opUI_Draw, ev.TEXT, 1, 2, 40, quoted(code.message(port, limit=limit)))
            t.label(after)
        t.emit(ev.opUI_Draw, ev.UPDATE)
        shown, small = t.take(2), self.label()
        t.emit(ev.opMove16_16, slot(0x20, STEP), shown)
        self.jump(ev.opJr_Lteq16, small, shown, 255)
        t.emit(ev.opMove16_16, 255, shown)
        t.label(small)
        t.emit(ev.opMove8_8, shown, ev.GVX(1))
        t.emit(ev.opMove8_8, self.port, ev.GVX(2))
        t.emit(ev.opMove8_8, self.code, ev.GVX(3))
        t.emit(ev.opSound, ev.TONE, 20, 262, 400)
        t.pause(FAULT_MS)
        return t

    def prepare(self):
        """Global memory starts at zero. Set everything that starts elsewhere."""
        t = self.t
        for p in "ABCD":
            t.emit(ev.opMove8_8, 1, self.brakes[p])
            t.emit(ev.opMoveF_F, real(75), self.speeds[p])
            if self.known and self.known.counted & bit(p):
                t.emit(ev.opOutput_Get_Count, 0, index(p), self.zeros[p])
        t.emit(ev.opMoveF_F, real(50), self.move_speed)
        t.emit(ev.opMove8_8, 100, self.volume)
        for low, high in self.levels:
            t.emit(ev.opMoveF_F, real(100), high)
        for value in self.variables.values():
            if value.kind == "t":
                t.emit(ev.opStrings, ev.DUPLICATE, quoted("0"), value.code)
        for kind, handle, _ in self.lists.values():
            t.emit(ev.opArray, *((ev.CREATE32, WORDS * 8) if kind == "t" else (ev.CREATEF, LIST_LIMIT)), handle)
        if self.known and self.known.drawn:
            # The animation of a running program stays until the first drawing.
            t.emit(ev.opUI_Draw, ev.CLEAN)
            t.emit(ev.opUI_Draw, ev.UPDATE)
        t.emit(ev.opTimer_Read, self.timer)

    def image_bytes(self):
        start = IMAGE.size + THREAD.size * len(self.threads)
        heads, bodies = b"", b""
        for t in self.threads:
            # The firmware's check of an image allows one OBJECT_END in a thread, at its end.
            t.label("over")
            code, local_bytes = t.instructions()
            heads += THREAD.pack(start + len(bodies), 0, 0, (local_bytes + 3) // 4 * 4)
            bodies += code + ev.opObject_End
        size = start + len(bodies)
        return IMAGE.pack(b"LEGO", size, VERSION, len(self.threads), (self.space + 3) // 4 * 4) + heads + bodies


@dataclass(frozen=True)
class Scope:
    """Inputs of the My Block being expanded."""
    values: dict
    kinds: dict
    path: tuple
    end: str = "end"        # where "stop this stack" goes
    leave: str = None       # where "return" goes
    answer: Value = None    # what a function gives back
    loop: tuple = None      # where "break" and "continue" go


def bit(ports):
    return sum(1 << index(p) for p in ports)


def index(port):
    return "ABCD".index(port)


def every(blocks, values=False):
    """All statements, or with values=True also the reporters inside them."""
    for b in blocks:
        yield b
        if values:
            yield from every([v for v in b["args"] if isinstance(v, dict)], True)
        for field in ("body", "otherwise"):
            yield from every(b.get(field, ()), values)


class NativeLesson:
    """The part of Robot's interface that the editor uses, for a compiled lesson."""

    native = True

    def __init__(self, program):
        validate(program)
        kinds = Kinds(program)
        # The first pass finds shared sensors and lists, so the second can protect just those.
        facts = Compiler(program, kinds).facts
        done = Compiler(program, kinds, facts)
        self._image = done.image_bytes()
        self._blocks = done.numbered
        self.motor_mask = facts.motors
        self.endless = bool(done.hats or done.ops & {"forever", "wait_until", *TESTS})

    def compile(self):
        return self._image

    def steps(self, *, lang="en"):
        return [f"{i}. {describe(b)}" for i, b in enumerate(self._blocks, 1)]

    def run_live(self, brick, *, allow_motion=False):
        """Start the lesson. Return True if it is still running when this stops watching."""
        from runner import run_threads
        if self.motor_mask and allow_motion is not True:
            raise PermissionError("Clear the path and set allow_motion=True to drive")
        ports = tuple(1 << i for i in range(4) if self.motor_mask >> i & 1)
        return run_threads(brick, self._image, ports, len(self._blocks), endless=self.endless)


def describe(block):
    """The block's name and its fixed inputs, for a fault message."""
    fixed = [number_text(v) if type(v) in (int, float) else str(v) for v in block["args"]
             if not isinstance(v, (dict, bool))]
    return " ".join([block["op"].replace("_", " "), *fixed])
