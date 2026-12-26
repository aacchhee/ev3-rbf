"""A cooperative classroom runtime. Time, inputs and output effects belong to the device."""

import math
import operator
import random

from .catalog import NUMBERS, STEPS
from .language import parameters, validate
from .loops import CALCULATES, pace
from .wording import TEXT_LIMIT, ascii_text, number_text

BUTTONS, COLORS = NUMBERS["button"], NUMBERS["color"]
COMPARE = {"<": operator.lt, ">": operator.gt, "=": operator.eq,
           "<=": operator.le, ">=": operator.ge}
MATH = {"abs": abs, "floor": math.floor, "ceil": math.ceil, "sqrt": math.sqrt,
        "ln": math.log, "log": math.log10, "exp": math.exp, "pow10": lambda x: 10.0 ** x}
for key in ("sin", "cos", "tan"):
    MATH[key] = lambda x, k=key: getattr(math, k)(math.radians(x))
    MATH["a" + key] = lambda x, k=key: math.degrees(getattr(math, "a" + k)(x))
BINARY = {"plus": operator.add, "minus": operator.sub, "multiply": operator.mul,
          "divide": operator.truediv, "mod": operator.mod, "less": operator.lt,
          "equal": operator.eq, "greater": operator.gt}
TESTS = {"when_color": "color_is", "when_touch": "pressed", "when_distance": "distance_is",
         "when_angle": "angle_is", "when_button": "button_is", "wait_color": "color_is",
         "wait_touch": "pressed", "wait_distance": "distance_is", "wait_angle": "angle_is",
         "wait_button": "button_is"}
SENSORS = {"pressed", "color", "color_is", "reflection", "light_is", "ambient", "ambient_is",
           "distance", "distance_is", "angle", "angle_is", "gyro_rate", "proximity", "remote",
           "beacon_heading", "beacon_distance"}
PRINT_WIDTH, PRINT_LINES = 22, 12        # the normal font on a screen of 178 x 128 dots
SOUNDS = {"chime": (660, .35), "click": (900, .06), "alert": (330, .45), "pop": (520, .12)}


def number(value, lo=-1e9, hi=1e9):
    if type(value) not in (float, int) or not lo <= value <= hi:
        raise ValueError(f"Choose a number from {lo} to {hi}")
    return value


def integer(value, lo, hi):
    x = number(value, lo, hi)
    if x != int(x):
        raise ValueError("Use a whole number")
    return int(x)


def text(value):
    """Spell a value like the EV3 screen."""
    if isinstance(value, str):
        return ascii_text(value)[:TEXT_LIMIT]
    return number_text(value)


def spelled(items):
    """A list as text, written like in Python."""
    return ("[" + ", ".join(f"'{text(x)}'" if isinstance(x, str) else text(x) for x in items) + "]")[:TEXT_LIMIT]


def power(a, b):
    try:
        out = a ** b
    except OverflowError:
        raise ValueError("Choose a smaller number") from None
    if isinstance(out, complex):
        raise ValueError("This power has no answer")
    return out


def travel_time(amount, unit, fastest):
    amount = number(amount, 0.001, 100000)
    if unit == "seconds":
        return amount
    if not fastest:
        raise ValueError("Choose a nonzero speed for a turn")
    return amount * (360 if unit == "rotations" else 1) / (fastest * 10)


def speeds(turn, speed):
    # Classroom steering, -100 (turn left in place) to +100 (turn right).
    t = number(turn, -100, 100)
    outer = number(speed, -100, 100)
    inner = outer * (1 - abs(t) / 50)
    return (inner, outer) if t < 0 else (outer, inner)


class Simulator:
    """Virtual shafts use 10 degrees/s per speed point. No physical connection."""

    def __init__(self, inputs=None):
        self.now, self.trace = 0.0, []
        self.inputs = inputs or {}
        self.position = dict.fromkeys("ABCD", 0.0)
        self.running = {}
        self.screen, self.light, self.audio = {}, "off", None
        self.brakes = dict.fromkeys("ABCD", "brake")
        self.stopped = {}
        self.sound_end = self.clear_at = None
        self.printed = 0

    def log(self, *event):
        if len(self.trace) < 500:
            self.trace.append([round(self.now, 3), *event])

    def read(self, kind, port=0):
        if kind == "degrees":
            return round(self.position[port])
        if kind == "speed":
            return self.running.get(port, (0,))[0]
        value = self.inputs.get(kind + str(port), 0)
        if isinstance(value, list):
            value = next((v for t, v in reversed(value) if t <= self.now), 0)
        return number(value)

    def motor(self, ports, speeds, duration, power=False):
        self.log("power" if power else "move", ports, list(speeds), duration)
        for p, v in zip(ports, speeds):
            if v:
                self.running[p] = (v, None if duration is None else self.now + duration)
                self.stopped.pop(p, None)
            else:
                self.stop(p)

    def stop(self, ports):
        for p in ports:
            self.running.pop(p, None)
            self.stopped[p] = self.brakes[p]
            self.log("stop", p, self.brakes[p])

    def sound(self, hz, length, volume):
        self.audio = hz
        self.sound_end = None if length is None else self.now + length
        self.log("tone", hz, length, volume)

    def display(self, op, args):
        if op == "led":
            self.light = args[0]
        elif op == "clear":
            self.screen.clear()
            self.clear_at, self.printed = None, 0
        elif op in ("image", "image_for"):
            self.screen, self.printed = {"image": args[0]}, 0
            self.clear_at = self.now + number(args[1], 0) if op == "image_for" else None
        elif op in ("line", "pixel"):
            x1, y1, x2, y2 = args if op == "line" else args * 2
            self.screen[f"{x1},{y1},{x2},{y2}"] = ["", "line"]
        else:
            value, x, y, font = args
            self.screen[f"{x},{y}"] = [text(value), font]
        self.log(op, *args)

    def print(self, value):
        """Write below the last printed line. The screen scrolls when it is full."""
        value = text(value)
        for i in range(0, max(len(value), 1), PRINT_WIDTH):
            if self.printed == PRINT_LINES:
                moved = {}
                for key, shown in self.screen.items():
                    x, y, *rest = key.split(",")
                    if not rest and int(y) >= 10:
                        moved[f"{x},{int(y) - 10}"] = shown
                self.screen, self.printed = moved, PRINT_LINES - 1
            self.screen[f"0,{self.printed * 10}"] = [value[i:i + PRINT_WIDTH], "normal"]
            self.printed += 1
        self.log("print", value)

    def advance(self, seconds):
        end = round(self.now + seconds, 8)
        for port, (speed, finish) in list(self.running.items()):
            self.position[port] += speed * 10 * (min(finish or end, end) - self.now)
        self.now = end
        for port, (_, finish) in list(self.running.items()):
            if finish is not None and self.now >= finish - 1e-8:
                self.stop(port)
        if self.sound_end is not None and end >= self.sound_end:
            self.audio = self.sound_end = None
        if self.clear_at is not None and end >= self.clear_at:
            self.display("clear", [])

    def finish(self):
        self.stop("".join(self.running))
        self.audio = None


class Machine:
    def __init__(self, program, device, seed=None):
        self.program = validate(program)
        self.pace = pace(self.program)
        self.device, self.rng = device, random.Random(seed)
        self.variables, self.lists, self.zeros, self.levels = {}, {}, {}, {}
        self.motor_speed = dict.fromkeys("ABCD", 75)
        self.wheels, self.move_speed, self.volume = "BC", 50, 100
        self.timer = device.now
        self.tasks, self.edge, self.origins = {}, {}, {}
        self.active = {}    # stack -> its latest task
        self.seq, self.current = 0, 0
        self.operations = 0
        self.at = None      # the statement being worked on
        self.functions = {s["args"][0]: s for s in program if s["op"] == "define"}
        self.finished = False
        self.calling = {}

    def evaluate(self, v, env, depth):
        """A value that may call the program's own functions, which can take time."""
        if not self.calls(v):
            return self.value(v, env)
        op, args = v["op"], v["args"]
        if op in ("and", "or", "choose"):
            first = yield from self.evaluate(args[0], env, depth)
            if op == "choose":
                return (yield from self.evaluate(args[1 if first else 2], env, depth))
            return bool(first and (yield from self.evaluate(args[1], env, depth))) if op == "and" else bool(
                first or (yield from self.evaluate(args[1], env, depth)))
        a = []
        for x in args:
            a.append((yield from self.evaluate(x, env, depth)))
        if op == "result":
            at = self.at
            result = yield from self.function(a, depth)
            self.at = at
            return result
        return self.value({"op": op, "args": a}, env)

    def calls(self, v):
        """Does this value call one of the program's own functions?"""
        if not isinstance(v, dict):
            return False
        if id(v) not in self.calling:
            self.calling[id(v)] = v["op"] == "result" or any(map(self.calls, v["args"]))
        return self.calling[id(v)]

    def function(self, a, depth):
        """Run a function and return what it gives back."""
        if a[0] not in self.functions:
            raise ValueError(f"Define {a[0]} first")
        fn = self.functions[a[0]]
        args = parameters(fn["args"][1])
        vals = a[1] if isinstance(a[1], tuple) else (a[1],) if args else ()
        if len(args) != len(vals):
            raise ValueError(f"{a[0]} expects {len(args)} inputs")
        end = yield from self.execute(fn["body"], dict(zip(args, vals)), depth + 1)
        return end[1] if isinstance(end, tuple) else 0

    def value(self, v, env):
        if not isinstance(v, dict):
            return v
        op, args = v["op"], v["args"]
        if op == "and":
            return bool(self.value(args[0], env) and self.value(args[1], env))
        if op == "or":
            return bool(self.value(args[0], env) or self.value(args[1], env))
        if op == "choose":
            return self.value(args[1 if self.value(args[0], env) else 2], env)
        a = [self.value(x, env) for x in args]
        if op in BINARY:
            if op == "plus" and any(isinstance(x, str) for x in a):
                if not all(isinstance(x, str) for x in a):
                    raise ValueError("Use str() to put a number in text")
                return (text(a[0]) + text(a[1]))[:TEXT_LIMIT]
            if op in ("plus", "minus", "multiply", "divide", "mod"):
                return number(BINARY[op](*map(number, a)))
            if any(isinstance(x, str) for x in a):
                if op != "equal":
                    raise ValueError("Compare a number with a number")
                return all(isinstance(x, str) for x in a) and text(a[0]) == text(a[1])
            return BINARY[op](*a)
        if op == "not":
            return not a[0]
        if op == "random":
            return self.rng.randint(*(integer(x, -1000000, 1000000) for x in a))
        if op == "join":
            return (text(a[0]) + text(a[1]))[:TEXT_LIMIT]
        if op == "length":
            return len(text(a[0]))
        if op == "power":
            return number(power(*map(number, a)))
        if op in ("least", "most"):
            return (min if op == "least" else max)(map(number, a))
        if op == "trunc":
            return math.trunc(number(a[0]))
        if op == "decimals":
            return f"{number(a[0]) + 0:{a[1]}}"
        if op == "copies":
            return (text(a[0]) * max(0, integer(a[1], -1e9, 1e9)))[:TEXT_LIMIT] if isinstance(a[0], str) else (
                number(a[0] * a[1]))
        if op in ("total", "lowest", "highest"):
            items = list(map(number, self.lists.get(a[0], [])))
            if not items and op != "total":
                raise ValueError("The list has 0 items")
            return number(sum(items)) if op == "total" else (min if op == "lowest" else max)(items)
        if op in ("contains", "find", "occurs"):
            wanted = text(a[0]) if isinstance(a[0], str) else a[0]
            items = [text(x) if isinstance(x, str) else x for x in self.lists.get(a[1], [])]
            if op == "find" and wanted not in items:
                raise ValueError("This value is not in the list")
            return wanted in items if op == "contains" else items.count(wanted) if op == "occurs" else (
                items.index(wanted) + 1)
        if op == "round":
            return math.floor(number(a[0]) + .5)
        if op == "math":
            return number(MATH[a[0]](number(a[1])))
        if op == "args":
            values = (a[0],) + (a[1] if isinstance(a[1], tuple) else (a[1],))
            if len(values) > 24 or any(isinstance(v, (list, tuple)) for v in values):
                raise ValueError("Use up to 24 simple inputs")
            return values
        if op == "variable":
            return env.get(a[0], self.variables.get(a[0], 0))
        if op in ("size", "items", "item"):
            items = self.lists.get(a[-1], [])
            if op == "item":
                return items[self.position(a[0], len(items)) - 1]
            return len(items) if op == "size" else spelled(items)
        if op == "timer":
            return round(self.device.now - self.timer, 6)
        if op in ("degrees", "speed"):
            return self.device.read(op, a[0]) - self.zeros.get(a[0], 0) if op == "degrees" else self.device.read(op, a[0])
        if op in ("button", "button_is"):
            button = integer(self.device.read("button"), 0, 5)
            return button if op == "button" else (BUTTONS[button] == a[0]) == (a[1] == "pressed")
        if op == "rgb":
            return self.device.read(f"rgb_{a[0]}", integer(a[1], 1, 4))
        if op not in SENSORS:
            raise ValueError(f"{op} is not on the virtual brick")
        p = integer(a[0], 1, 4)
        if op == "remote":
            channel = integer(a[1], 1, 4)
            # Channel one keeps the short name.
            return self.device.read("remote", p) if channel == 1 else self.device.read(f"remote_{channel}_", p)
        kind = {"pressed": "touch", "light_is": "reflection", "ambient_is": "ambient",
                "distance_is": "distance", "color_is": "color", "angle_is": "angle"}.get(op, op)
        val = self.device.read(kind, p)
        if op == "pressed":
            return bool(val) == (a[1] == "pressed")
        if op == "color_is":
            return COLORS[integer(val, 0, 7)] == a[1]
        if kind == "reflection":
            lo, hi = self.levels.get(p, (0, 100))
            if lo >= hi:
                raise ValueError("Set the reflection minimum below the maximum")
            val = max(0, min(100, math.floor((val - lo) * 100 / (hi - lo) + .5)))
        if kind == "distance":
            val /= {"cm": 10, "mm": 1, "inches": 25.4}[a[-1]]
        if kind == "angle":
            val -= self.zeros.get(p, 0)
            if op == "angle_is" and a[1] == "changed by":
                key = (self.current, id(v))
                base = self.origins.setdefault(key, val)
                if abs(val - base) >= abs(a[2]):
                    self.origins[key] = val
                    return True
                return False
        if op.endswith("_is"):
            return COMPARE[a[1]](val, a[2])
        return val

    def condition(self, b, env):
        op, args = b["op"], b["args"]
        if op == "when_timer":
            return self.device.now - self.timer > self.value(args[0], env)
        if op in TESTS:
            return self.value(self.tests[id(b)], env)
        return self.value(args[0], env)

    @staticmethod
    def position(value, size, extra=0):
        """The number of an item, counted from 1."""
        value = integer(value, -1e9, 1e9)
        if not 1 <= value <= size + extra:
            raise ValueError(f"The list has {size} items")
        return value

    def motion(self, op, a):
        d = self.device
        if op in ("motor_speed", "motor_brake", "reset_degrees", "motor_stop"):
            for p in a[0]:
                if op == "motor_speed":
                    self.motor_speed[p] = number(a[1], -100, 100)
                elif op == "motor_brake":
                    d.brakes[p] = a[1]
                elif op == "reset_degrees":
                    self.zeros[p] = d.read("degrees", p)
                else:
                    d.stop(p)
            return 0
        if op == "wheels":
            if a[0] == a[1]:
                raise ValueError("Choose different left and right motors")
            self.wheels = "".join(a)
            return 0
        if op == "move_speed":
            self.move_speed = number(a[0], -100, 100)
            return 0
        if op == "move_brake":
            for p in self.wheels:
                d.brakes[p] = a[0]
            return 0
        if op == "stop_moving":
            d.stop(self.wheels)
            return 0
        if op == "motor_to":
            speed = number(a[2], 1, 100)
            left = number(a[1], -1000000, 1000000) - (d.read("degrees", a[0]) - self.zeros.get(a[0], 0))
            if not left:
                return 0
            d.motor(a[0], [math.copysign(speed, left)], abs(left) / (speed * 10))
            return abs(left) / (speed * 10)
        travel = None
        if op.startswith("motor"):
            ports = a[0]
            if op in ("motor", "motor_start"):
                vs = [self.motor_speed[p] * (1 if a[1] == "clockwise" else -1) for p in ports]
            else:
                vs = [number(a[-1], -100, 100)] * len(ports)
            if op in ("motor", "motor_at"):
                travel = a[2:4] if op == "motor" else a[1:3]
        else:
            ports = self.wheels
            if op in ("tank", "start_tank"):
                vs = [number(v, -100, 100) for v in a[-2:]]
                if op == "tank":
                    travel = a[:2]
            else:
                turn, speed = a[0], self.move_speed
                if op == "move":
                    turn, speed = 0, speed * (1 if a[0] == "forward" else -1)
                elif op in ("drive", "start_drive"):
                    speed = a[-1]
                vs = speeds(turn, speed)
                if op in ("move", "drive", "steer"):
                    travel = a[1:3]
        if op.startswith("motor") and travel and travel[1] != "seconds":
            # Each motor turns the whole angle. A slower one just needs longer.
            groups = {}
            for p, v in zip(ports, vs):
                groups.setdefault(v, []).append(p)
            times = {v: travel_time(*travel, abs(v)) for v in groups}
            for v, group in groups.items():
                d.motor("".join(group), [v] * len(group), times[v])
            return max(times.values())
        duration = travel_time(*travel, max(map(abs, vs))) if travel else None
        d.motor(ports, vs, duration, op == "motor_power")
        return duration or 0

    def effect(self, op, a, env):
        d = self.device
        if STEPS[op]["group"] in ("Motors", "Movement"):
            return self.motion(op, a)
        if op in ("set", "change"):
            name, val = a
            dst = env if name in env else self.variables
            if op == "change" and type(dst.get(name, 0)) in (int, float):
                val = number(dst.get(name, 0) + number(val))
            dst[name] = val
        elif op == "sort":
            items = self.lists.setdefault(a[0], [])
            for x in items:
                number(x)
            items.sort(reverse=a[1])
        elif op in ("append", "delete", "delete_all", "insert", "replace"):
            name = a[1] if op == "replace" else a[-1]
            items = self.lists.setdefault(name, [])
            if op in ("append", "insert", "replace") and not isinstance(a[-1] if op == "replace" else a[0], (str, int, float)):
                raise ValueError("Store numbers or text in lists")
            if op == "append":
                items.append(a[0])
            elif op == "insert":
                items.insert(self.position(a[1], len(items), 1) - 1, a[0])
            elif op == "delete_all":
                items.clear()
            elif op == "delete":
                items.pop(self.position(a[0], len(items)) - 1)
            else:
                items[self.position(a[0], len(items)) - 1] = a[2]
            if len(items) > 1000:
                raise ValueError("List is full")
        elif op == "wait":
            return number(a[0], 0, 3600)
        elif op == "reset_timer":
            self.timer = d.now
        elif op == "reset_angle":
            p = integer(a[0], 1, 4)
            self.zeros[p] = d.read("angle", p)
        elif op == "calibrate":
            p = integer(a[0], 1, 4)
            lo, hi = self.levels.get(p, (0, 100))
            x = d.read("reflection", p)
            self.levels[p] = {"minimum": (x, hi), "maximum": (lo, x), "reset": (0, 100)}[a[1]]
        elif op == "volume":
            self.volume = integer(a[0], 0, 100)
        elif op == "stop_sounds":
            d.sound(None, None, 0)
        elif op in ("sound", "start_sound", "beep", "start_beep", "note"):
            if op in ("sound", "start_sound"):
                hz, duration = SOUNDS[a[0]]
            else:
                hz = (round(440 * 2 ** ((integer(a[0], 0, 127) - 69) / 12)) if op == "note"
                      else integer(a[0], 250, 10000))
                duration = number(a[1], .001, 60) if len(a) == 2 else None
            d.sound(hz, duration, self.volume)
            return 0 if op.startswith("start") else duration
        elif op == "print":
            d.print(a[0])
        elif op in ("write", "draw", "clear", "led", "image", "image_for", "line", "pixel"):
            if op in ("line", "pixel"):
                for i, value in enumerate(a):
                    integer(value, 0, 127 if i % 2 else 177)
            if op == "write":
                a = [a[0], 0, (integer(a[1], 1, 12) - 1) * 10, "normal"]
            if op == "draw":
                integer(a[1], 0, 177)
                integer(a[2], 0, 127)
            d.display(op, a)
            return a[1] if op == "image_for" else 0
        else:
            raise ValueError(f"{op} is not on the virtual brick")
        return 0

    def busy(self, stack):
        return self.active.get(id(stack)) in self.tasks

    def spawn(self, stack):
        if len(self.tasks) >= 64:
            raise ValueError("Too many active stacks")
        self.seq += 1
        self.active[id(stack)] = self.seq
        self.tasks[self.seq] = (self.execute(stack["body"], {}, 0), self.device.now)
        return self.seq

    def execute(self, body, env, depth):
        """Run a body. Return "break", "continue", (return, value) or None at its end."""
        if depth > 100:
            raise ValueError("Too many nested calls")
        for b in body:
            op, self.at = b["op"], b
            if op == "wait_until" or op in TESTS:
                if op in TESTS:
                    self.tests[id(b)] = dict(b, op=TESTS[op])
                while not ((yield from self.evaluate(b["args"][0], env, depth)) if op == "wait_until"
                           else self.condition(b, env)):
                    yield .02
                    self.at = b
                continue
            a = []
            for x in () if op == "until" else b["args"]:
                a.append((yield from self.evaluate(x, env, depth)))
            self.at = b
            if op in ("break", "continue"):
                return op
            if op in ("return", "leave"):
                return "return", a[0] if a else 0
            if op in ("if", "if_else"):
                end = yield from self.execute(b["body"] if a[0] else b.get("otherwise", []), env, depth + 1)
                if end:
                    return end
            elif op in ("repeat", "forever", "until"):
                count = integer(a[0], -1e9, 100000) if op == "repeat" else None
                while count is None or count > 0:
                    self.at = b
                    if op == "until":
                        if (yield from self.evaluate(b["args"][0], env, depth)):
                            break
                    started = self.device.now
                    end = yield from self.execute(b["body"], env, depth + 1)
                    if end == "break":
                        break
                    if isinstance(end, tuple):
                        return end
                    if count is not None:
                        count -= 1
                    # A loop that watches the robot leaves time in every round, as on the EV3.
                    spent = self.device.now - started
                    quick = op == "repeat" or self.pace[id(b)] == CALCULATES
                    yield 0 if quick else max(0, .02 - spent) if op == "until" or not spent else 0
            elif op == "call":
                yield from self.function(a, depth)
            elif op in ("broadcast", "broadcast_wait"):
                # A receiver starts again, even when it still works on an earlier message.
                heard = [s for s in self.program
                         if s["op"] == "receive" and self.value(s["args"][0], {}) == a[0]]
                for s in heard:
                    self.tasks.pop(self.active.get(id(s)), None)
                children = [self.spawn(s) for s in heard]
                if self.current not in self.tasks:
                    return
                while op == "broadcast_wait" and any(t in self.tasks for t in children):
                    yield .02
            elif op == "stop":
                if a[0] == "exit program":
                    self.finished = True
                if a[0] == "this stack":
                    self.tasks.pop(self.current, None)
                else:
                    self.tasks.clear()
                return
            elif op == "stop_others":
                self.tasks = {self.current: self.tasks[self.current]}
            else:
                delay = self.effect(op, a, env)
                if delay:
                    yield delay
                    continue
            yield 0

    def run(self, seconds=10):
        self.tests = {id(s): dict(s, op=TESTS[s["op"]]) for s in self.program if s["op"] in TESTS}
        hats = [s for s in self.program if s["op"] not in ("start", "define", "receive")]
        for s in self.program:
            if s["op"] == "start":
                self.spawn(s)
        device = self.device
        try:
            while not self.finished and device.now <= seconds:
                self.current = 0
                for s in hats:
                    self.at = s
                    hit = bool(self.condition(s, {}))
                    if hit and not self.edge.get(id(s), False) and not self.busy(s):
                        self.spawn(s)
                    self.edge[id(s)] = hit
                if not self.tasks and not hats:
                    self.finished = True
                    break
                for task in list(self.tasks):
                    if self.finished or task not in self.tasks:
                        continue
                    gen, due = self.tasks[task]
                    self.current = task
                    while task in self.tasks and due <= device.now + 1e-8:
                        self.operations += 1
                        if self.operations > 1_000_000:
                            error = ValueError("Simulation step limit reached")
                            error.block = self.at
                            raise error
                        try:
                            due = device.now + next(gen)
                        except (ValueError, TypeError, ArithmeticError) as error:
                            error.block = self.at
                            raise
                        except StopIteration:
                            self.tasks.pop(task, None)
                            break
                        if task in self.tasks:
                            self.tasks[task] = (gen, due)
                if not self.tasks and not hats:
                    self.finished = True
                if not self.finished:
                    if device.now >= seconds:
                        break
                    due = min((t for _, t in self.tasks.values() if t > device.now + 1e-8),
                              default=seconds)
                    device.advance(min(.02, seconds - device.now, due - device.now))
        finally:
            device.finish()
        return {"seconds": device.now, "complete": self.finished, "events": device.trace,
                "angles": {k: round(v, 2) for k, v in device.position.items()}, "display": device.screen,
                "led": device.light, "variables": self.variables, "lists": self.lists}
