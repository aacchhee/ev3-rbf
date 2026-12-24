"""Reusable sensor queries and bounded feedback control on the EV3 VM."""

from logic import Assign, Block, Compare, Expr, Logic, Marker, command
from methods import source_only
from motion import Drive, Guard, motor_travel
from robot import _ms, _PORTS
from vehicle import Geometry


BLACK, BLUE, GREEN, YELLOW, RED, WHITE, BROWN = range(1, 8)
GOAL = Expr("var", "goal.result")
ZERO = Expr("var", "gyro.zero")
_DEFAULT = object()
KINDS = {
    "pressed": "touch", "reflection": "color", "rgb": "color", "color": "color",
    "distance_mm": "ultrasonic", "angle": "gyro", "gyro_rate": "gyro",
    "proximity": "infrared", "remote": "infrared", "remote_channels": "infrared", "beacon": "infrared",
}


def _integer(value, low, high, name):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"use {name} from {low} to {high}")
    return value


def _op(name, *values):
    return Expr(name, args=tuple(v if isinstance(v, Expr) else Expr("int", v) for v in values))


def _feedback(error, gain):
    _integer(gain, -100, 100, "gain")
    if not gain:
        raise ValueError("use a nonzero gain")
    return _op("max", -60, _op("min", 60, _op("*", error, gain)))


def _builder(marker):
    def decorate(fn):
        placeholder = source_only(fn)
        setattr(placeholder, marker, True)
        placeholder.__brick_builder__ = fn
        return command(placeholder)
    return decorate


_goal = _builder("__brick_goal__")
_predicate = _builder("__brick_predicate__")
_value = _builder("__brick_value__")


class Inputs:
    """Map raw input calls, predicates and waits to the same checked wiring."""

    def _sensor_port(self, method, port, default=None):
        kind = KINDS[method]
        ports = self.sensors.get(kind, ())
        if port is None and ports:
            return ports[0]
        if type(port) is not int or port not in ports:
            raise ValueError(f"{method} needs a configured {kind} sensor" +
                             (f" on {port}" if port is not None else ""))
        return port

    def _read(self, method, port=None):
        return Expr(method, self._sensor_port(method, port) - 1)

    def _colors(self):
        ports = self.sensors.get("color", ())
        if len(ports) < 2:
            raise ValueError("configure left and right color sensors")
        return tuple(self._read("reflection", port) for port in ports[:2])

    @command
    def wait_for_touch(self, port=None, *, timeout=5):
        super().wait_for_touch(self._sensor_port("pressed", port), timeout=timeout)

    @command
    def wait_for_reflection(self, port=None, *, below, timeout=5):
        super().wait_for_reflection(self._sensor_port("reflection", port),
                                    below=below, timeout=timeout)

    def _range(self, threshold):
        if self.sensors.get("ultrasonic"):
            return "distance_mm", 200 if threshold is None else _integer(threshold, 1, 2549, "mm")
        if self.sensors.get("infrared"):
            return "proximity", 25 if threshold is None else _integer(threshold, 0, 100, "proximity")
        raise ValueError("configure a range sensor")

    @_predicate
    def obstacle_ahead(self, threshold=None, *, port=None):
        name, level = self._range(threshold)
        return Compare(self._read(name, port), "<=", Expr("int", level))

    @_predicate
    def on_line(self, below=35, *, port=None):
        return Compare(self._read("reflection", port), "<", Expr("int", _integer(below, 1, 100, "light")))

    @_predicate
    def at_intersection(self, below=35):
        level = Expr("int", _integer(below, 1, 100, "light"))
        return Logic("and", tuple(Compare(sensor, "<", level) for sensor in self._colors()))

    @command
    def reset_heading(self):
        self._record(Assign(ZERO.value, self._read("angle"), "Set current heading to zero"))
        return ZERO.value

    @_value
    def heading(self):
        return _op("-", ZERO, self._read("angle"))


class Approach(Inputs):
    """Straight sensor stops are also useful for vehicles with a steering linkage."""

    def _control(self, drive):
        self._record(drive)

    def _approach(self, names, op, threshold, speed, timeout, tolerance=0):
        _integer(speed, 1, 100, "speed")
        ms = _ms(timeout)
        if ms < 100:
            raise ValueError("allow at least 0.1 s for feedback")
        guard = Guard(tuple((expr.op, expr.value) for expr in names), op, threshold, tolerance)
        turn = Expr("var", "goal.turn") if tolerance else 0
        self._control(Drive(speed, ms, self._ports, turn, guard=guard))
        return GOAL

    @_goal
    def drive_until_touch(self, *, speed=20, timeout=5, port=None):
        return self._approach([self._read("pressed", port)], ">=", 50, speed, timeout)

    @_goal
    def drive_until_distance(self, mm, *, speed=20, timeout=5, port=None):
        return self._approach([self._read("distance_mm", port)], "<=",
                              _integer(mm, 1, 2549, "mm"), speed, timeout)

    @_goal
    def drive_until_proximity(self, threshold=25, *, speed=20, timeout=5, port=None):
        return self._approach([self._read("proximity", port)], "<=",
                              _integer(threshold, 0, 100, "proximity"), speed, timeout)

    @_goal
    def drive_until_obstacle(self, threshold=None, *, speed=20, timeout=5, port=None):
        name, level = self._range(threshold)
        return self._approach([self._read(name, port)], "<=", level, speed, timeout)

    @_goal
    def drive_until_color(self, color, *, speed=20, timeout=5, port=None):
        return self._approach([self._read("color", port)], "==",
                              _integer(color, 1, 7, "color ID"), speed, timeout)

    @_goal
    def drive_until_dark(self, below=35, *, speed=20, timeout=5, port=None):
        return self._approach([self._read("reflection", port)], "<",
                              _integer(below, 1, 100, "light"), speed, timeout)

    @_goal
    def drive_until_intersection(self, *, speed=20, timeout=5, below=35):
        return self._approach(self._colors(), "<", _integer(below, 1, 100, "light"), speed, timeout)


class Navigation(Approach):
    """Differential drive on a known pair. Controller parameters are build-time literals."""

    @_goal
    def turn_to(self, heading, *, speed=15, timeout=5, tolerance=3):
        target = _op("-", ZERO, _integer(heading, -32767, 32767, "heading"))
        return self._approach([self._read("angle")], "==", target, speed, timeout,
                              _integer(tolerance, 1, 30, "tolerance"))

    def _repeat(self, count, record):
        if count == 1:
            record()
            return
        step = len(self._actions) + 1
        self._record(Block("for", f"repeat {count} times", None, count))
        record()
        self._record(Marker("end", step))

    def _follow(self, seconds, speed, turn):
        _integer(speed, 5, 100, "speed")
        ms = _ms(seconds)
        if ms < 100:
            raise ValueError("allow at least 0.1 s for feedback")
        # Divide commanded time into 100-200 ms pulses without rounding the total.
        n = (ms + 199) // 200
        size, extra = divmod(ms, n)
        for count, duration in ((n - extra, size), (extra, size + 1)):
            if count:
                self._repeat(count, lambda: self._control(Drive(speed, duration, self._ports, turn)))

    @command
    def follow_line(self, seconds, *, speed=25, target=45, kp=2, port=None):
        error = _op("-", _integer(target, 0, 100, "target"), self._read("reflection", port))
        self._follow(seconds, speed, _feedback(error, kp))

    @command
    def follow_line_dual(self, seconds, *, speed=25, kp=2):
        left, right = self._colors()
        self._follow(seconds, speed, _feedback(_op("-", right, left), kp))

    @_goal
    def align_to_line(self, *, speed=15, timeout=3, below=35):
        """Pivot about whichever sensor sees dark first. Recheck after the last pulse."""
        _integer(speed, 5, 100, "speed")
        _integer(below, 1, 100, "light")
        ms = _ms(timeout)
        if ms < 100:
            raise ValueError("allow at least 0.1 s for alignment")
        left, right = self._colors()
        # floor((100 + below - 1 - reflection) / 100) is 1 for dark, 0 otherwise.
        def dark(expr):
            return _op("//", _op("-", 99 + below, expr), 100)
        a, b = Expr("var", "align.left"), Expr("var", "align.right")
        self._record(Assign(GOAL.value, Expr("int", 0), "Begin line alignment"))
        count = ms // 100
        step = len(self._actions) + 1
        self._record(Block("controller", f"align up to {count} times", None, count))
        self._record(Assign(a.value, dark(left), f"Check left {left} < {below}"))
        self._record(Assign(b.value, dark(right), f"Check right {right} < {below}"))
        test = len(self._actions) + 1
        self._record(Block("if", "if both dark", Compare(_op("+", a, b), "==", Expr("int", 2))))
        self._record(Assign(GOAL.value, Expr("int", 1), "Aligned"))
        self._record(Marker("break", step))
        self._record(Marker("end", test))
        self._control(Drive(speed, ms // count, self._ports, _op("*", 100, _op("-", a, b))))
        self._record(Marker("end", step))
        check = len(self._actions) + 1
        self._record(Block("if", "if final sample needed", Compare(GOAL, "==", Expr("int", 0))))
        self._record(Assign(GOAL.value, _op("*", dark(left), dark(right)), "Check final alignment"))
        self._record(Marker("end", check))
        return GOAL

    @command
    def drive_straight(self, distance, *, speed=25, gyro=False):
        if type(gyro) is not bool:
            raise ValueError("gyro must be True or False")
        if not gyro:
            return super().drive_straight(distance, speed=speed)
        _integer(speed, 5, 100, "speed")
        degrees, _ = self.geometry.straight(distance)
        speed = -speed if degrees < 0 else speed
        total = round(abs(degrees))
        if not 3 <= total <= 6000:
            raise ValueError("use 3 to 6000 motor degrees with gyro feedback")
        start = Expr("var", "straight.start")
        self._record(Assign(start.value, self._read("angle"), "Sample straight-line heading"))
        error = _op("-", self._read("angle"), start)
        turn = _feedback(_op("max", -30, _op("min", 30, error)), 2 if speed > 0 else -2)
        n = (total + 59) // 60
        size, extra = divmod(total, n)
        for count, amount in ((n - extra, size), (extra, size + 1)):
            if count:
                self._repeat(count, lambda: self._control(
                    motor_travel(self._ports, speed, turn, amount, None)))


def check_wiring(sensors, motors):
    inputs = [p for ports in sensors.values() for p in ports]
    if any(type(p) is not int or p not in range(1, 5) for p in inputs) or len(set(inputs)) != len(inputs):
        raise ValueError("choose distinct input ports from 1 to 4")
    if (any(type(p) is not str or p not in ("A", "B", "C", "D") for p in motors)
            or len(set(motors)) != len(motors)):
        raise ValueError("choose distinct motor ports A to D")


class ClassroomBase(Navigation):
    """Shared Enterprise / Discovery layout. Optional roles can be disabled with None."""

    settings = {}

    @classmethod
    def configure(cls, *, left_motor="B", right_motor="C", tool_motor="A",
                  touch=_DEFAULT, gyro=2, color=_DEFAULT, left_color=None, right_color=None,
                  infrared=_DEFAULT, ultrasonic=_DEFAULT, wheel_diameter=None, track_width=None):
        other = ultrasonic if cls.range_sensor == "infrared" else infrared
        if other is not _DEFAULT and other is not None:
            raise ValueError(f"this build uses {cls.range_sensor}")
        port = infrared if cls.range_sensor == "infrared" else ultrasonic
        if port is _DEFAULT:
            port = 4
        dual = left_color is not None or right_color is not None
        if dual and (left_color is None or right_color is None):
            raise ValueError("provide both left_color and right_color")
        if dual and color is not _DEFAULT:
            raise ValueError("choose color or left_color and right_color")
        if color is _DEFAULT:
            color = 3
        if touch is _DEFAULT:
            touch = None if dual else 1
        sensors = {"color": (left_color, right_color) if dual else (() if color is None else (color,))}
        for key, value in (("touch", touch), ("gyro", gyro), (cls.range_sensor, port)):
            sensors[key] = () if value is None else (value,)
        check_wiring(sensors, [left_motor, right_motor] + ([] if tool_motor is None else [tool_motor]))
        geometry = Geometry(wheel_diameter, track_width)
        settings = dict(pair=left_motor + right_motor, tool=tool_motor, sensors=sensors, geometry=geometry)
        return type(cls.__name__, (cls,), {"settings": settings, "__module__": cls.__module__})

    def __init__(self, *, wheel_diameter=None, track_width=None):
        default = self.settings.get("geometry", Geometry(None, None))
        super().__init__(wheel_diameter=default.wheel_diameter if wheel_diameter is None else wheel_diameter,
                         track_width=default.track_width if track_width is None else track_width)
        self._ports = tuple(_PORTS[p] for p in self.settings.get("pair", "BC"))
        self.sensors = self.settings.get("sensors", {"color": (3,), "touch": (1,),
                                                    "gyro": (2,), self.range_sensor: (4,)})
        self.tool_motor = self.settings.get("tool", "A")

    @command
    def tool(self, degrees):
        from model_base import travel
        if self.tool_motor is None:
            raise ValueError("configure a tool motor")
        self.motor(self.tool_motor, degrees=travel(degrees, 180), speed=15 if degrees > 0 else -15)

    def _output(self, port):
        mask = super()._output(port)
        if port != self.tool_motor and mask not in self._ports:
            raise ValueError("choose a configured motor")
        return mask

    @command
    def motor(self, port, **settings):
        self._output(port)
        super().motor(port, **settings)
