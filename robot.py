"""Record a short sequence once, then run it live or save it on an EV3."""

from dataclasses import dataclass, replace
from functools import wraps
from pathlib import Path

import ev3_dc as ev

from logic import (Assign, Block, Compare, Expr, Log, Logic, Marker, SAMPLE_TRIES, SampleGroup,
                   command, condition_sensors, record)
from loop_timing import advice
from methods import brick_method
from motion import Drive as _Drive, Guard, motor_travel
from outcomes import (FAULT_MS, GLOBAL_BYTES, MAGIC, MOTION_LIMIT, SENSOR_LIMIT, SUCCESS_MS,
                      Result, loop_message)
from panel import Panel, PanelCommands
from rbf import Program
from recording import MAX_ROWS, Recording
from runner import run_lesson
from runtime import COMPARE32, Values
from sensors import BEACON, REFLECTION, SOURCES, TOUCH, Sensor


MAX_STEPS = 100
MAX_ITERATIONS = SENSOR_LIMIT
SHORT_DRIVE_MS = 300  # Allow a margin for encoder polling.
DRIVE_GRACE_MS = 500
BRAKE_LIMIT_MS = 300
POLL_MS = 20
NO_ROTATION_MS = 250
RECHECK_MS = 50
RECHECK_POLLS = 10


@dataclass(frozen=True)
class _Beep:
    hz: int
    ms: int
    volume: int


@dataclass(frozen=True)
class _Wait:
    ms: int


@dataclass(frozen=True)
class _BrakeAll:
    text: str = "Brake outputs A through D"


@dataclass(frozen=True)
class _Zero:
    port: int


@dataclass(frozen=True)
class _RequireTarget:
    text: str = "End lesson with a fault if target not reached"


@dataclass(frozen=True)
class _SensorWait:
    sensor: Sensor
    port: int
    ticks: int
    threshold: int


_Stationary = (_Beep | _Wait | _SensorWait | Block | Marker | Assign | Log
               | SampleGroup | Panel | _BrakeAll | _RequireTarget | _Zero)
_Action = _Stationary | _Drive
_PORTS = {"A": ev.PORT_A, "B": ev.PORT_B, "C": ev.PORT_C, "D": ev.PORT_D}
_ALL_OUTPUTS = sum(_PORTS.values())
_COMPARE = {"<": ev.opJr_Lt8, "<=": ev.opJr_Lteq8, "==": ev.opJr_Eq8,
            "!=": ev.opJr_Neq8, ">=": ev.opJr_Gteq8, ">": ev.opJr_Gt8}


def _ms(seconds: float) -> int:
    # A zero duration can mean continuous operation. Never round down to zero.
    if type(seconds) not in (int, float) or not 0.001 <= seconds <= 10:
        raise ValueError("use 0.001 to 10 seconds per action")
    return round(seconds * 1000)


def _outputs(actions):
    return tuple(dict.fromkeys(port for a in actions if isinstance(a, _Drive) for port in a.ports))


def _has_zero(actions: list[_Action], port: int) -> bool:
    """Check all paths to this call, including commands recorded outside the parser."""
    zeroed = False
    # For each open block, track paths that skip the remaining statements.
    exits = {}
    for step, action in enumerate(actions, 1):
        if isinstance(action, _Zero) and action.port == port:
            zeroed = True
        elif isinstance(action, Block):
            # Only a fixed, positive repeat is guaranteed to enter its body.
            exits[step] = True if action.kind == "for" else zeroed
        elif isinstance(action, Marker):
            start = action.start
            if action.kind == "else":
                zeroed, exits[start] = exits[start], zeroed
            elif action.kind == "end":
                zeroed = exits.pop(start) and zeroed
            elif action.kind in ("break", "continue"):
                exits[start] = exits[start] and zeroed
                zeroed = True  # This path cannot reach the next statement.
    return zeroed


class Robot(PanelCommands):
    """Calls record actions. Only run_live() sends anything to a connected brick."""

    def __init__(self, motors: str = "BC"):
        if (not isinstance(motors, str) or len(set(motors)) != 2 or
                len(motors) != 2 or any(port not in _PORTS for port in motors)):
            raise ValueError("choose two different motor ports, e.g. 'BC'")
        self._ports = (_PORTS[motors[0]], _PORTS[motors[1]])
        self._actions: list[_Action] = []

    def _record(self, action: _Action) -> None:
        if len(self._actions) >= MAX_STEPS:
            raise ValueError(f"limit of {MAX_STEPS} steps reached. Python loops record copies.")
        self._actions.append(action)

    def _takes_time(self, step):
        """Does this command record an unconditional blocking action?"""
        depth = 0
        for action in self._actions[step-1:]:
            if isinstance(action, Block):
                depth += 1
            elif isinstance(action, Marker) and action.kind == "end":
                depth -= 1
            elif not depth:
                if isinstance(action, (_Wait, _Beep)):
                    return True
                # The deadline alone proves nothing for a guarded move or
                # variable travel. A fixed move can still vary speed or turn.
                if (isinstance(action, _Drive) and action.guard is None and action.seconds is None
                        and not isinstance(action.degrees, Expr) and not isinstance(action.rotations, Expr)):
                    return True
        return False

    def _finish_loop(self, step: int) -> None:
        # Commands and methods have expanded into one stream, including both
        # arms and nested bodies. Every compiled drive waits for completion.
        # Treat an unrecognized action as possible motion.
        block = self._actions[step - 1]
        if any(not isinstance(a, _Stationary) for a in self._actions[step:]):
            self._actions[step - 1] = replace(block, driving=True, limit=min(block.limit, MOTION_LIMIT))
        self._record(Marker("end", step))

    def _require_target(self):
        self._record(_RequireTarget())

    def _sensor_port(self, method, port, default):
        return default if port is None else port

    def _output(self, port):
        if type(port) is not str or port not in _PORTS:
            raise ValueError("choose motor A, B, C or D")
        if not getattr(type(self).motor, "__brick_command__", False):
            raise ValueError("this build leaves all outputs idle")
        return _PORTS[port]

    def _encoder_port(self, port):
        return self._output(port)

    def _motor_angle(self, port):
        return Expr("encoder", self._encoder_port(port))

    @command
    def motor_angle(self, port):
        """Signed motor degrees from the firmware count or last software zero."""
        raise TypeError("use motor_angle() inside @brick_lesson")

    motor_angle.__brick_value__ = True
    motor_angle.__brick_builder__ = _motor_angle

    @command
    def reset_motor_angle(self, port):
        """Remember the current encoder count without modifying the firmware count."""
        self._record(_Zero(self._encoder_port(port)))

    @command
    def motor_to(self, port, angle, *, speed=15, tolerance=3):
        """Move relative to software zero. Never send zero as a travel command."""
        if (type(angle) is not int or abs(angle) > 32767 or type(speed) is not int
                or not 1 <= speed <= 100 or type(tolerance) is not int or not 0 <= tolerance <= 30):
            raise ValueError("choose ±32767 degrees, speed 1 to 100 and tolerance 0 to 30")
        reading = self._motor_angle(port)
        if not _has_zero(self._actions, reading.value):
            raise ValueError(f"call reset_motor_angle() or home_motor() for motor {port} "
                             "on every path before motor_to()")
        delta = Expr("-", args=(Expr("int", angle), reading))
        diff, velocity = Expr("var", "axis.delta"), Expr("var", "axis.speed")
        distance = Expr("abs", args=(diff,))
        self._record(Assign(diff.value, delta, f"Motor {port} target {angle} degrees"))
        start = len(self._actions) + 1
        self._record(Block("if", f"if outside tolerance {tolerance}",
                           Compare(distance, ">", Expr("int", tolerance))))
        self._record(Assign(velocity.value, Expr("int", speed), f"Set axis speed {speed}"))
        reverse = len(self._actions) + 1
        self._record(Block("if", "if target behind", Compare(diff, "<", Expr("int", 0))))
        self._record(Assign(velocity.value, Expr("int", -speed), "Reverse axis speed"))
        self._record(Marker("end", reverse))
        self._record(motor_travel((self._output(port),), velocity, 0, distance, None))
        self.wait(0.1)
        self._record(Assign(diff.value, delta, f"Check motor {port} position"))
        check = len(self._actions) + 1
        self._record(Block("if", "if position missed", Compare(distance, ">", Expr("int", tolerance))))
        self._record(Assign("goal.result", Expr("int", 0), "Position missed"))
        self._require_target()
        self._record(Marker("end", check))
        self._record(Marker("end", start))

    @command
    def motors(self, first, second, *, seconds, first_speed, second_speed):
        """Start two finite TIME_SPEED commands before waiting for either output."""
        ports = self._output(first), self._output(second)
        if type(first_speed) is not int or type(second_speed) is not int:
            raise ValueError("choose two nonzero integer speeds")
        self._record(_Drive(first_speed, _ms(seconds), ports, second_speed=second_speed))

    @command
    def home_motor(self, port, *, touch=None, speed, timeout=2):
        """Seek a touch level, brake, confirm contact and set a software zero."""
        output = self._output(port)
        sensor = self._sensor_port("pressed", touch, 1)
        if type(sensor) is not int or sensor not in range(1, 5):
            raise ValueError("choose a touch input from 1 to 4")
        ms = _ms(timeout)
        if type(speed) is not int or not 1 <= abs(speed) <= 25 or not 100 <= ms <= 5000:
            raise ValueError("home at 1 to 25 percent in either direction for 0.1 to 5 seconds")
        guard = Guard((("pressed", sensor - 1),), ">=", 50)
        self._record(_Drive(speed, ms, (output,), guard=guard))
        self._require_target()
        self.wait(0.1)
        self._record(Assign("goal.result", Expr("pressed", sensor - 1),
                            f"Confirm contact on {sensor}"))
        self._require_target()
        self.reset_motor_angle(port)

    @property
    def motor_mask(self) -> int:
        """All outputs that the lesson may drive, including conditional attachments."""
        return sum(_outputs(self._actions))

    def steps(self, *, lang="en") -> list[str]:
        """Preview numbered brick steps, then summarize any commanded motion."""
        lines = []
        depth = 0
        for i, action in enumerate(self._actions, 1):
            boundary = isinstance(action, Marker) and action.kind in ("else", "end")
            if boundary:
                depth -= 1
            lines.append(f"{i}. {'  ' * depth}{_describe(action)}")
            if isinstance(action, Block) and action.quick_poll:
                lines[-1] += " " + advice(lang)
            if isinstance(action, Block) or (boundary and action.kind == "else"):
                depth += 1
        if any(isinstance(a, _Drive) for a in self._actions):
            count = _max_drive(self._actions, lambda drive: 1)
            ms = _max_drive(self._actions, lambda drive: drive.ms)
            noun = "drive" if count == 1 else "drives"
            lines.append(f"Maximum driving time: {ms / 1000:g} s (up to {count} {noun})")
        return lines

    def pressed(self, port: int = 1) -> bool:
        """Current touch level as 0 or 1 in a lesson."""
        raise TypeError("use pressed() inside @brick_lesson")

    def reflection(self, port: int = 3) -> int:
        """Reflected light percentage in a lesson."""
        raise TypeError("use reflection() inside @brick_lesson")

    def color(self, port: int = 3) -> int:
        """EV3 color ID, 0 through 7."""
        raise TypeError("use color() inside @brick_lesson")

    def rgb(self, port: int = 3) -> tuple[int, int, int]:
        """One raw EV3 color sample, unpacked into red, green and blue."""
        raise TypeError("use rgb() inside @brick_lesson")

    def distance_mm(self, port: int = 4) -> int:
        """EV3 ultrasonic distance in mm. Treat 2550 as no echo."""
        raise TypeError("use distance_mm() inside @brick_lesson")

    def angle(self, port: int = 2) -> int:
        """Gyro heading in degrees, relative to sensor initialization."""
        raise TypeError("use angle() inside @brick_lesson")

    def gyro_rate(self, port: int = 2) -> int:
        """Gyro rate in degrees per second."""
        raise TypeError("use gyro_rate() inside @brick_lesson")

    def proximity(self, port: int = 4) -> int:
        """EV3 infrared relative proximity, 0 through 100."""
        raise TypeError("use proximity() inside @brick_lesson")

    def remote(self, port: int = 4) -> int:
        """Infrared button code on channel one."""
        raise TypeError("use remote() inside @brick_lesson")

    def beacon(self, port: int = 4) -> tuple[int, int]:
        """Channel-one IR heading and relative range. Range -1 means no beacon."""
        raise TypeError("use beacon() inside @brick_lesson")

    def remote_channels(self, port: int = 4) -> tuple[int, int, int, int]:
        """One infrared sample for all four channels."""
        raise TypeError("use remote_channels() inside @brick_lesson")

    def button(self, key: int) -> bool:
        """Test Up, Enter, Down, Right or Left (1 to 5). Back remains reserved."""
        raise TypeError("use button() inside @brick_lesson")

    @command
    def stop_all(self):
        """Explicitly brake all four outputs, including ones outside the drive pair."""
        self._record(_BrakeAll())

    @command
    def motor(self, port: str, *, speed: int = 25, seconds=None, degrees=None, rotations=None):
        """Move one EV3 motor for a fixed time or travel. Speed determines direction."""
        if not isinstance(port, str) or port not in _PORTS:
            raise ValueError("choose motor A, B, C or D")
        if sum(x is not None for x in (seconds, degrees, rotations)) != 1:
            raise ValueError("choose exactly one of seconds, degrees or rotations")
        ports = (_PORTS[port],)
        if seconds is not None:
            self._record(_Drive(speed, _ms(seconds), ports))
        else:
            self._record(motor_travel(ports, speed, 0, degrees, rotations))

    def log(self, *values: int) -> None:
        """Save a timestamp and up to six named lesson variables for PC retrieval."""
        raise TypeError("use log() with named variables inside @brick_lesson")

    @command
    def beep(self, hz: int = 440, *, seconds: float = 0.15, volume: int = 20) -> None:
        """Play a tone and wait until it finishes."""
        if type(hz) is not int or not 250 <= hz <= 10000:
            raise ValueError("use a frequency of 250 to 10000 Hz")
        if type(volume) is not int or not 0 <= volume <= 100:
            raise ValueError("use an integer volume from 0 to 100")
        self._record(_Beep(hz, _ms(seconds), volume))

    @command
    def wait(self, seconds: float) -> None:
        """Pause using the brick's clock."""
        self._record(_Wait(_ms(seconds)))

    def _shaft_speed(self, speed):
        """Invert wheel direction once, including speeds computed on the brick."""
        if getattr(self, "ratio", 1) > 0:
            return speed
        if isinstance(speed, Expr):
            return Expr("-", args=(Expr("int", 0), speed))
        return -speed

    def _drive_wheels(self, *args, speed=25, **kwargs):
        self.drive(*args, speed=self._shaft_speed(speed), **kwargs)

    @command
    def drive(self, seconds: float | None = None, *, speed: int = 25, turn: int = 0,
              degrees: float | None = None, rotations: float | None = None) -> None:
        """Choose seconds, motor degrees or motor rotations. Positive turn bends left."""
        if sum(x is not None for x in (seconds, degrees, rotations)) != 1:
            raise ValueError("choose exactly one of seconds, degrees or rotations")
        if isinstance(seconds, Expr):
            self._record(_Drive(speed, _ms(10), self._ports, turn, seconds=seconds))
        elif seconds is not None:
            self._record(_Drive(speed, _ms(seconds), self._ports, turn))
        else:
            self._record(motor_travel(self._ports, speed, turn, degrees, rotations))

    @command
    def wait_for_touch(self, port: int = 1, *, timeout: float = 5) -> None:
        """Wait for release then press on an EV3 or NXT touch sensor. Poll every 0.1 s."""
        self._wait_for(TOUCH, port, timeout, 50)

    @command
    def wait_for_reflection(self, port: int = 3, *, below: int, timeout: float = 5) -> None:
        """Wait for the EV3 color sensor's reflected light to drop below a percentage."""
        if type(below) is not int or not REFLECTION.minimum < below <= REFLECTION.maximum:
            raise ValueError("use an integer threshold from 1 to 100 percent")
        self._wait_for(REFLECTION, port, timeout, below)

    def _wait_for(self, sensor: Sensor, port: int, timeout: float, threshold: int) -> None:
        if type(port) is not int or port not in range(1, 5):
            raise ValueError("choose sensor port 1, 2, 3 or 4")
        ms = _ms(timeout)
        if ms < 200:
            raise ValueError("allow at least 0.2 seconds to sample the sensor")
        ticks = (ms + sensor.poll_ms - 1) // sensor.poll_ms
        self._record(_SensorWait(sensor, port - 1, ticks, threshold))

    def compile(self) -> bytes:
        """Build one standalone program offline."""
        return _compile(tuple(self._actions))

    def save(self, path: str | Path) -> None:
        """Write the standalone program to a local file."""
        Path(path).write_bytes(self.compile())

    def run_live(self, brick: ev.FileSystem, *, allow_motion: bool = False) -> None:
        """Verify and start the entire lesson once. It can continue after disconnect.

        Supply a fresh connection in a with block. Discard it after any link error.
        """
        actions = tuple(self._actions)
        ports = _outputs(actions)
        brakes = any(isinstance(a, _BrakeAll) for a in actions)
        if (ports or brakes) and allow_motion is not True:
            raise PermissionError("the whole lesson can run offline. Clear the path and "
                                  "set allow_motion=True to drive")
        image = _compile(actions)
        # Include every sensor poll, motor deadline, VM scheduling slack and fault display.
        budget_ms = _budget(actions)
        if ports:
            # The final brake and the post-release fault check are exclusive.
            budget_ms += max(BRAKE_LIMIT_MS, RECHECK_MS * RECHECK_POLLS)
        run_lesson(brick, image, ports, len(actions), budget_ms, loop_limits=self._loop_limits())

    def _loop_limits(self):
        return {i: a.limit for i, a in enumerate(self._actions, 1)
                if isinstance(a, Block) and a.kind == "while"}


def brick_lesson(function=None, *, robot=Robot, max_iterations=MOTION_LIMIT, **settings):
    """Build a fresh recorder of the selected class with the supplied settings."""
    if not isinstance(robot, type) or not issubclass(robot, Robot):
        raise TypeError("robot must be a Robot class")
    if type(max_iterations) is not int or not 1 <= max_iterations <= MAX_ITERATIONS:
        raise ValueError(f"max_iterations must be an integer from 1 to {MAX_ITERATIONS}")

    def decorate(body):
        @wraps(body)
        def build():
            recorder = robot(**settings)
            record(body, recorder, max_iterations)
            _budget(recorder._actions)
            return recorder
        build.max_iterations = max_iterations
        return build

    return decorate if function is None else decorate(function)


def _max_drive(actions, cost) -> int:
    """Maximize count and time separately. Their longest paths can differ."""
    alternates = {a.start: i for i, a in enumerate(actions, 1)
                  if isinstance(a, Marker) and a.kind == "else"}

    def region(first, end, after, on_break=0, on_continue=0):
        # Work backwards over [first, end) in brick step numbers. At each
        # jump, replace the remaining cost with the cost at its destination.
        i = end - 1
        while i >= first:
            action = actions[i - 1]
            if isinstance(action, _Drive):
                after += cost(action)
            elif isinstance(action, Marker):
                if action.kind == "break":
                    after = on_break
                elif action.kind == "continue":
                    after = on_continue
                elif action.kind == "end":
                    start = action.start
                    block = actions[start - 1]
                    if block.kind == "if":
                        split = alternates.get(start, i)
                        after = max(region(start + 1, split, after, on_break, on_continue),
                                    region(split + 1, i, after, on_break, on_continue))
                    else:
                        # Both loop kinds can use every pass. A while can
                        # then exit on its final test. All costs are nonnegative.
                        exit_cost = after
                        for _ in range(block.limit):
                            after = region(start + 1, i, after, exit_cost, after)
                    i = start
            i -= 1
        return after

    return region(1, len(actions) + 1, 0)


def _reads(action):
    if isinstance(action, _Drive):
        if action.guard:
            for source, _ in action.guard.sources:
                yield SOURCES[source][0]
        for arg in (action.turn, action.speed, action.degrees, action.rotations, action.seconds):
            if isinstance(arg, Expr):
                yield from arg.sensors()
    elif isinstance(action, SampleGroup):
        yield action.sensor
    elif isinstance(action, Assign):
        yield from action.expr.sensors()
    elif isinstance(action, Block):
        yield from condition_sensors(action.condition)


def _budget(actions) -> int:
    """Count both arms and all possible iterations, including the final while test."""
    total = calls = drives = 0
    repeats = fixed_repeats = fixed_or_driving = 1
    columns = None
    rows = 0
    for action in actions:
        visits = repeats
        if isinstance(action, Block):
            if action.limit:
                repeats *= action.limit
                # A sensor wait inside a drive loop gets its own budget on
                # each entry. Charge every visit to the live deadline below.
                if action.driving or action.kind == "for":
                    fixed_or_driving *= action.limit
                    if fixed_or_driving > MOTION_LIMIT:
                        raise ValueError(f"nested fixed or driving loops exceed {MOTION_LIMIT} iterations")
                if repeats // fixed_or_driving > SENSOR_LIMIT:
                    raise ValueError(f"nested non-driving while loops exceed {SENSOR_LIMIT} iterations")
            if action.kind == "for":
                fixed_repeats *= action.limit
            if action.kind == "while":
                visits += repeats
        elif isinstance(action, Marker):
            if action.kind == "end":
                block = actions[action.start - 1]
                repeats //= block.limit or 1
                if block.driving or block.kind == "for":
                    fixed_or_driving //= block.limit
                if block.kind == "for":
                    fixed_repeats //= block.limit
        else:
            # Count the while body once for lesson size, but budget every
            # possible pass for motion and for the live runner's deadline.
            calls += fixed_repeats
            if calls > MAX_STEPS:
                raise ValueError(f"loops exceed {MAX_STEPS} recorded actions across both branches")
            if isinstance(action, _Drive):
                drives += repeats
                if drives > MAX_STEPS:
                    raise ValueError(f"loops exceed {MAX_STEPS} drive calls. Lower max_iterations")
            if isinstance(action, Log):
                if columns is not None and columns != action.columns:
                    raise ValueError("use the same log columns in the same order throughout a lesson")
                columns = action.columns
                rows += repeats
                if rows > MAX_ROWS:
                    raise ValueError(f"limit of {MAX_ROWS} logged rows across all paths")
            total += repeats * _duration(action)
        total += visits * sum(s.poll_ms * SAMPLE_TRIES for s in _reads(action))
        # The runner already budgets one visit to every recorded step.
        total += 100 * (visits - 1)
    return total


def _duration(action: _Action) -> int:
    if isinstance(action, (Assign, Log, SampleGroup, Panel, _BrakeAll, _RequireTarget, _Zero)):
        return 0
    if isinstance(action, _SensorWait):
        return action.ticks * action.sensor.poll_ms
    if isinstance(action, _Drive) and not action.measured:
        return action.ms + DRIVE_GRACE_MS
    return action.ms


def _describe(action: _Action) -> str:
    if isinstance(action, Block) and action.kind == "while":
        return f"{action.text} (limit {action.limit}). If still true, {loop_message(action.limit)}"
    if isinstance(action, _Zero):
        return f"Zero encoder on {'ABCD'[action.port.bit_length() - 1]} in this lesson"
    if isinstance(action, (Assign, Block, SampleGroup, Panel, _BrakeAll, _RequireTarget)):
        return action.text
    if isinstance(action, Log):
        return f"Log elapsed_ms, {', '.join(action.columns)} to Samples.bin"
    if isinstance(action, Marker):
        return action.kind
    if isinstance(action, _SensorWait):
        trigger = ("touch" if action.sensor == TOUCH else
                   f"reflected light below {action.threshold}{action.sensor.unit}")
        return f"Wait for {trigger} on {action.port + 1} (up to {_duration(action) / 1000:g} s)"
    duration = f"{action.ms / 1000:g} s"
    if isinstance(action, _Drive):
        letters = "".join("ABCD"[p.bit_length() - 1] for p in action.ports)
        description = (f"Drive {letters} with speed={action.speed}" if isinstance(action.speed, Expr)
                       else f"Drive {letters} at {action.speed}%")
        if len(action.ports) == 1:
            description = f"Motor {letters} at {action.speed}%"
        if action.second_speed is not None:
            description = (f"Motors {letters[0]} at {action.speed}% and "
                           f"{letters[1]} at {action.second_speed}%")
        details = []
        if isinstance(action.turn, Expr):
            details.append(f"turn={action.turn}")
        elif action.turn:
            details.append(f"steering {action.turn:+d}")
        if action.stationary is not None:
            details.append(f"{'ABCD'[action.stationary.bit_length() - 1]} stationary")
        if isinstance(action.rotations, Expr):
            description += f" for {action.rotations} motor rotations"
            details.append(f"limit {duration}")
        elif action.measured:
            travel = f"{action.degrees} motor deg"
            if action.rotations is not None:
                description += f" for {action.rotations:g} motor rotations"
                details.append(travel)
            else:
                description += f" for {travel}"
            details.append(f"limit {duration}")
        elif action.seconds is not None:
            description += f" for {action.seconds} s"
            details.append(f"limit {duration}")
        else:
            description += f" for {duration}"
        if action.calculated:
            details.append("checked on brick")
        if action.guard:
            g = action.guard
            inputs = " and ".join(f"{name}({port + 1})" for name, port in g.sources)
            details.append(f"until {inputs} {g.op} {g.threshold}" +
                           (f" +/- {g.tolerance}" if g.tolerance else ""))
        if details:
            description += f" ({', '.join(details)})"
        if action.ms < SHORT_DRIVE_MS:
            description += ". Short drive. A stalled or disconnected motor may go undetected."
        return description
    if isinstance(action, _Beep):
        return f"Beep {action.hz} Hz at {action.volume}% for {duration}"
    return f"Wait {duration}"


def _compile(actions: tuple[_Action, ...]) -> bytes:
    if not actions:
        raise ValueError("add at least one action")
    _budget(actions)
    program = _Lesson(actions)
    for step, action in enumerate(actions, 1):
        program.emit_step(step, action)
    return program.finish()


def _counter_widths(actions):
    """Reserve one aligned slot per nesting depth, sized for the widest sibling."""
    widths = []
    depth = 0
    for action in actions:
        if isinstance(action, Block) and action.limit:
            if depth == len(widths):
                widths.append(1)
            if action.limit > 127:
                widths[depth] = 4
            depth += 1
        elif isinstance(action, Marker) and action.kind == "end" and actions[action.start - 1].limit:
            depth -= 1
    return widths


class _Lesson:
    """One thread with shared scratch space and one exit per distinct fault."""

    def __init__(self, actions: tuple[_Action, ...]):
        p = self.p = Program()
        self.faults: dict[tuple[Result, int, int | None], str] = {}
        self.loops = []
        self.counters = []
        self.widths = _counter_widths(actions)
        sensors = any(isinstance(a, _SensorWait) or any(_reads(a)) for a in actions)
        if sensors or any(isinstance(a, _Drive) for a in actions):
            self.device, self.mode = p.local(), p.local()
        self.ports = _outputs(actions)
        self.release_mask = (_ALL_OUTPUTS if any(isinstance(a, _BrakeAll) for a in actions)
                             else sum(self.ports))
        self.kinds = {}
        if self.ports:
            self.rechecks = {}
            for action in actions:
                if isinstance(action, _Drive):
                    for port in action.ports:
                        # Only compare types with motors in the same command.
                        previous = self.rechecks.setdefault(port, action.ports)
                        if previous != action.ports:
                            self.rechecks[port] = (port,)
            self.kind, self.busy = p.local(), p.local()
            if any(isinstance(a, _Drive) and a.second_speed is not None for a in actions):
                self.kinds = {port: p.local() for port in self.ports}
            self.start, self.elapsed = p.local(4), p.timer_local()
            self.counts = p.local(4), p.local(4)
            self.changed = p.local(4), p.local(4)
        if sensors:
            if self.ports and not any(isinstance(a, _Drive) and a.guard for a in actions):
                # Sensor waits and drives never overlap. The next drive rewrites
                # all three values, including the full DATA32 start time.
                self.ticks, self.reading, self.armed = self.kind, self.busy, self.start
            else:
                self.ticks, self.reading, self.armed = p.local(), p.local(), p.local()
        p.emit(ev.opMove8_8, Result.ACTIVE, ev.GVX(3))
        p.emit(ev.opMove8_8, 0, ev.GVX(2))
        p.emit(ev.opMove8_8, MAGIC, ev.GVX(0))
        self.origins = {}
        for action in actions:
            if isinstance(action, _Zero) and action.port not in self.origins:
                self.origins[action.port] = p.local(4)
                p.emit(ev.opMove32_32, 0, self.origins[action.port])
        self.values = Values(p, self.fault, self.sample, self.encoder)
        log = next((a for a in actions if isinstance(a, Log)), None)
        self.recording = Recording(p, log.columns) if log else None

    def fault(self, code: Result, port: int = 0, *, limit: int | None = None) -> str:
        if not code.valid_port(port):
            raise ValueError(f"invalid port {port} for {code.name}")
        return self.faults.setdefault((code, port, limit), f"fault_{code.name}_{port}_{limit}")

    def emit_step(self, step: int, action: _Action) -> None:
        if isinstance(action, Marker):
            self.marker(step, action)
            return
        if isinstance(action, Block):
            self.block(step, action)
            return
        self.p.emit(ev.opMove8_8, step, ev.GVX(1))
        if isinstance(action, Assign):
            self.values.assign(action)
        elif isinstance(action, _Zero):
            self.encoder(action.port, zero=True)
        elif isinstance(action, SampleGroup):
            readings = self.sample(action.sensor, action.port, f"group_{step}")
            for name, reading in zip(action.names, readings):
                self.values.store(name, reading)
        elif isinstance(action, Panel):
            action.emit(self.p, self.values)
        elif isinstance(action, _BrakeAll):
            self.p.emit(ev.opOutput_Stop, 0, _ALL_OUTPUTS, 1)
        elif isinstance(action, Log):
            self.recording.append({c: self.values.variables[n]
                                   for c, n in zip(action.columns, action.names)})
        elif isinstance(action, _RequireTarget):
            self.p.jump(ev.opJr_Eq32, self.fault(Result.TARGET),
                        self.values.variables["goal.result"], 0)
        elif isinstance(action, _Beep):
            self.p.tone(action.hz, action.ms, action.volume)
        elif isinstance(action, _Wait):
            self.p.wait(action.ms)
        elif isinstance(action, _Drive):
            self.drive(step, action)
        elif isinstance(action, _SensorWait):
            self.sensor(step, action)
        else:
            raise TypeError(f"unsupported action {action!r}")

    def block(self, step: int, action: Block) -> None:
        p = self.p
        if action.limit:
            width = self.widths[len(self.loops)]
            if len(self.loops) == len(self.counters):
                self.counters.append(p.local(width))
            counter = self.counters[len(self.loops)]
            self.loops.append((step, action.kind, counter))
            p.emit(ev.opMove32_32 if width == 4 else ev.opMove8_8, action.limit, counter)
            p.label(f"check_{step}")
        p.emit(ev.opMove8_8, step, ev.GVX(1))
        if action.condition is not None:
            no = f"else_{step}" if action.has_else else f"end_{step}"
            self.condition(action.condition, f"test_{step}", f"body_{step}", no)
            p.label(f"body_{step}")
            if action.kind == "while":
                # At the limit, allow a final false test to exit normally.
                exhausted = self.fault(Result.LOOP_LIMIT, limit=action.limit)
                if width == 4:
                    p.jump(ev.opJr_Eq32, exhausted, counter, 0)
                else:
                    p.jump(ev.opJr_False, exhausted, counter)

    def marker(self, step: int, action: Marker) -> None:
        p, start = self.p, action.start
        if action.kind == "else":
            p.jump(ev.opJr, f"end_{start}")
            p.label(f"else_{start}")
        elif action.kind == "end":
            if self.loops and self.loops[-1][0] == start:
                _, kind, counter = self.loops.pop()
                wide = self.widths[len(self.loops)] == 4
                p.label(f"next_{start}")
                p.emit(ev.opSub32 if wide else ev.opSub8, counter, 1, counter)
                if kind == "while":
                    p.jump(ev.opJr, f"check_{start}")
                else:
                    p.jump(ev.opJr_Gt32 if wide else ev.opJr_Gt8, f"check_{start}", counter, 0)
            # Both arms reach a numbered join, even at the end of the lesson.
            p.label(f"end_{start}")
        p.emit(ev.opMove8_8, step, ev.GVX(1))
        if action.kind == "break":
            p.jump(ev.opJr, f"end_{start}")
        elif action.kind == "continue":
            p.jump(ev.opJr, f"next_{start}")

    def condition(self, condition, label: str, yes: str, no: str) -> None:
        """Short-circuit to VM labels. Only read a sensor when it is needed."""
        p = self.p
        if isinstance(condition, Logic):
            if condition.op == "not":
                self.condition(condition.parts[0], label, no, yes)
                return
            for i, part in enumerate(condition.parts[:-1]):
                next_part = f"{label}_{i}_next"
                targets = (next_part, no) if condition.op == "and" else (yes, next_part)
                self.condition(part, f"{label}_{i}", *targets)
                p.label(next_part)
            self.condition(condition.parts[-1], label + "_last", yes, no)
            return
        if isinstance(condition, Compare):
            left = self.values.evaluate(condition.left)
            right = self.values.evaluate(condition.right)
            p.jump(COMPARE32[condition.op], yes, left, right)
            p.jump(ev.opJr, no)
            return
        self.sample(condition.sensor, condition.port, label, branch=(condition, yes, no))

    def sample(self, sensor, port, label, *, branch=None):
        """Retry invalid readings. Branch immediately or leave the value in a local."""
        p = self.p
        again, ready = label + "_again", label + "_ready"
        p.emit(ev.opMove8_8, SAMPLE_TRIES, self.ticks)
        p.label(label)
        result = self.read_sensor(sensor, port, label + "_sample", again)
        if branch is None:
            p.jump(ev.opJr, ready)
        else:
            condition, yes, no = branch
            p.jump(_COMPARE[condition.op], yes, self.reading, condition.threshold)
            p.jump(ev.opJr, no)
        p.label(again)
        p.emit(ev.opSub8, self.ticks, 1, self.ticks)
        p.jump(ev.opJr_False, self.fault(sensor.timeout, port + 1), self.ticks)
        p.wait(sensor.poll_ms)
        p.jump(ev.opJr, label)
        p.label(ready)
        return result

    def encoder(self, port, *, zero=False):
        p = self.p
        device, mode, count = p.local(), p.local(), p.local(4)
        missing = self.fault(Result.NO_MOTOR, port.bit_length())
        p.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, ev.port_motor_input(port), device, mode)
        p.jump(ev.opJr_Lt8, missing, device, ev.EV3_LARGE_MOTOR)
        p.jump(ev.opJr_Gt8, missing, device, ev.EV3_MEDIUM_MOTOR)
        p.emit(ev.opOutput_Get_Count, 0, port.bit_length() - 1, count)
        if zero:
            p.emit(ev.opMove32_32, count, self.origins[port])
            return
        if port in self.origins:
            p.emit(ev.opSub32, count, self.origins[port], count)
        p.jump(ev.opJr_Lt32, self.fault(Result.MATH), count, -32767)
        p.jump(ev.opJr_Gt32, self.fault(Result.MATH), count, 32767)
        return count

    def guard(self, step, guard, *, moving):
        """Prime modes at rest. Never wait for a bad sensor with motors running."""
        p = self.p
        phase = "moving" if moving else "initial"
        label = f"guard_{step}_{phase}"
        readings = []
        for source, port in guard.sources:
            sensor = SOURCES[source][0]
            key = f"{label}_{port}"
            raw = (self.read_sensor(sensor, port, key, self.fault(sensor.timeout, port + 1))
                   if moving else self.sample(sensor, port, key))
            if sensor.raw_count:
                readings.append(raw[0])
            else:
                # Percent reads share a single byte. Snapshot each before reading the next.
                reading = p.local(4)
                p.emit(ev.opMove8_32, raw, reading)
                readings.append(reading)
        threshold = self.values.evaluate(guard.threshold)
        hit = f"moving_target_{step}" if moving else f"target_{step}"
        miss = label + "_miss"
        if guard.tolerance:
            # The sensor's positive direction is clockwise. Positive lesson turns go left.
            error = p.local(4)
            p.emit(ev.opSub32, readings[0], threshold, error)
            p.jump(ev.opJr_Lteq32, hit, self.values.absolute(error), guard.tolerance)
            if moving:
                product = p.local(4)
                p.emit(ev.opMul32, error, self.values.variables["goal.turn"], product)
                p.jump(ev.opJr_Lt32, f"done_{step}", product, 0)
            else:
                self.values.store("goal.turn", 200)
                p.jump(ev.opJr_Gt32, miss, error, 0)
                self.values.store("goal.turn", -200)
        else:
            for i, reading in enumerate(readings):
                if guard.sources[i][0] == "distance_mm":
                    p.jump(ev.opJr_Eq32, f"done_{step}" if moving else f"brake_{step}",
                           reading, 2550)
                passed = f"{label}_{i}_ok"
                p.jump(COMPARE32[guard.op], passed, reading, threshold)
                p.jump(ev.opJr, miss)
                p.label(passed)
            p.jump(ev.opJr, hit)
        p.label(miss)

    def drive(self, step: int, action: _Drive) -> None:
        p = self.p
        deadline = _duration(action)
        if action.guard:
            self.values.store("goal.result", 0)
            self.guard(step, action.guard, moving=False)
        if action.calculated:
            speed, wire_turn, turn, amount = self.values.drive(action)
            if action.seconds is not None:
                deadline = p.local(4)
                p.emit(ev.opAdd32, amount, DRIVE_GRACE_MS, deadline)
        else:
            speed, wire_turn, turn = action.speed, action.wire_turn, action.turn
            amount = action.degrees if action.measured else action.ms
        for index, port in enumerate(action.ports):
            missing = self.fault(Result.NO_MOTOR, port.bit_length())
            p.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, ev.port_motor_input(port),
                   self.device, self.mode)
            p.jump(ev.opJr_Lt8, missing, self.device, ev.EV3_LARGE_MOTOR)
            p.jump(ev.opJr_Gt8, missing, self.device, ev.EV3_MEDIUM_MOTOR)
            if self.kinds:
                p.emit(ev.opMove8_8, self.device, self.kinds[port])
            if index == 0:
                p.emit(ev.opMove8_8, self.device, self.kind)
            elif action.second_speed is None:
                p.jump(ev.opJr_Neq8, self.fault(Result.MIXED), self.device, self.kind)

        moving, done = f"moving_{step}", f"done_{step}"
        mask = sum(action.ports)
        if action.measured:
            # Reset the command counters, leaving the sensor counts intact.
            p.emit(ev.opOutput_Reset, 0, mask)
        for port, count in zip(action.ports, self.counts):
            p.emit(ev.opOutput_Get_Count, 0, port.bit_length() - 1, count)
        p.emit(ev.opTimer_Read, self.start)
        for last in self.changed:
            p.emit(ev.opMove32_32, self.start, last)
        if action.second_speed is not None:
            for port, velocity in zip(action.ports, (speed, action.second_speed)):
                p.emit(ev.opOutput_Time_Speed, 0, port, velocity, 0, amount, 0, 1)
        elif len(action.ports) == 1:
            opcode = ev.opOutput_Step_Speed if action.measured else ev.opOutput_Time_Speed
            p.emit(opcode, 0, mask, speed, 0, amount, 0, 1)
        else:
            opcode = ev.opOutput_Step_Sync if action.measured else ev.opOutput_Time_Sync
            p.emit(opcode, 0, mask, speed, wire_turn, amount, 1)
        p.label(moving)
        p.wait(POLL_MS)
        for port in action.ports:
            p.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, ev.port_motor_input(port),
                   self.device, self.mode)
            p.jump(ev.opJr_Neq8, self.fault(Result.LOST_MOTOR, port.bit_length()),
                   self.device, self.kinds.get(port, self.kind))
        # GET_TYPEMODE can remain stale throughout a disconnected drive.
        # Check each encoder independently, including the final busy poll.
        for port, count, last in zip(action.ports, self.counts, self.changed):
            if port == action.stationary:
                continue
            index = port.bit_length() - 1
            same, checked = f"same_{step}_{index}", f"checked_{step}_{index}"
            if isinstance(action.turn, Expr):
                p.jump(ev.opJr_Eq32, checked, turn, 100 if port == action.ports[0] else -100)
            p.emit(ev.opOutput_Get_Count, 0, index, self.elapsed)
            p.jump(ev.opJr_Eq32, same, self.elapsed, count)
            p.emit(ev.opMove32_32, self.elapsed, count)
            p.emit(ev.opTimer_Read, last)
            p.jump(ev.opJr, checked)
            p.label(same)
            p.emit(ev.opTimer_Read, self.elapsed)
            p.emit(ev.opSub32, self.elapsed, last, self.elapsed)
            p.jump(ev.opJr_Gteq32, self.fault(Result.NO_ROTATION, index + 1),
                   self.elapsed, NO_ROTATION_MS)
            p.label(checked)
        p.emit(ev.opOutput_Test, 0, mask, self.busy)

        def check_time():
            p.emit(ev.opTimer_Read, self.elapsed)
            p.emit(ev.opSub32, self.elapsed, self.start, self.elapsed)
            p.jump(ev.opJr_Gteq32, self.fault(Result.DEADLINE), self.elapsed, deadline)
            if action.guard:
                p.jump(ev.opJr_Gteq32, done, self.elapsed, amount)

        if action.guard:
            # The grace interval protects the runner. Never accept a target
            # after commanded motion ends, even if a sensor read took time.
            check_time()
            p.jump(ev.opJr_False, done, self.busy)
            self.guard(step, action.guard, moving=True)
            p.jump(ev.opJr, moving)
            p.label(f"moving_target_{step}")
            check_time()
            self.values.store("goal.result", 1)
        else:
            p.jump(ev.opJr_False, done, self.busy)
            check_time()
            p.jump(ev.opJr, moving)
        p.label(done)
        if (len(action.ports) == 1 or action.calculated or action.measured or action.guard
                or action.second_speed is not None
                or (self.loops and action.ms < SHORT_DRIVE_MS)):
            # A short pass can finish before the stall timer expires. After
            # at least one wait, last == start means no count ever changed.
            # A measured move can also finish in a single poll.
            for port, last in zip(action.ports, self.changed):
                if port != action.stationary:
                    skip = f"stationary_{step}_{port}"
                    if isinstance(action.turn, Expr):
                        p.jump(ev.opJr_Eq32, skip, turn, 100 if port == action.ports[0] else -100)
                    p.jump(ev.opJr_Eq32, self.fault(Result.NO_ROTATION, port.bit_length()),
                           last, self.start)
                    p.label(skip)
        if action.guard:
            p.jump(ev.opJr, f"brake_{step}")
            p.label(f"target_{step}")
            self.values.store("goal.result", 1)
            p.label(f"brake_{step}")
            p.emit(ev.opOutput_Stop, 0, mask, 1)

    def sensor(self, step: int, action: _SensorWait) -> None:
        p = self.p
        poll, sample, pressed, again, done = (
            f"{label}_{step}" for label in ("poll", "sample", "pressed", "again", "done")
        )
        port, sensor = action.port, action.sensor
        p.emit(ev.opMove8_8, action.ticks, self.ticks)
        if sensor == TOUCH:
            p.emit(ev.opMove8_8, 0, self.armed)
        p.label(poll)
        p.wait(sensor.poll_ms)
        self.read_sensor(sensor, port, sample, again)
        if sensor == TOUCH:
            p.jump(ev.opJr_Gteq8, pressed, self.reading, action.threshold)
            p.emit(ev.opMove8_8, 1, self.armed)
            p.jump(ev.opJr, again)
            p.label(pressed)
            p.jump(ev.opJr_True, done, self.armed)
        elif sensor == REFLECTION:
            p.jump(ev.opJr_Lt8, done, self.reading, action.threshold)
        else:
            raise ValueError("unknown sensor")
        p.label(again)
        p.emit(ev.opSub8, self.ticks, 1, self.ticks)
        p.jump(ev.opJr_Gt8, poll, self.ticks, 0)
        p.jump(ev.opJr, self.fault(sensor.timeout, port + 1))
        p.label(done)

    def read_sensor(self, sensor: Sensor, port: int, sample: str, again: str):
        p = self.p
        p.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, port, self.device, self.mode)
        for kind in sensor.type_ids[:-1]:
            p.jump(ev.opJr_Eq8, sample, self.device, kind)
        p.jump(ev.opJr_Neq8, self.fault(sensor.missing, port + 1), self.device, sensor.type_ids[-1])
        p.label(sample)
        # Request the mode without changing type. Discard a mode switch, busy
        # status or invalid reading. All of them consume one poll of the budget.
        if sensor.raw_count:
            readings = tuple(p.local(4) for _ in range(sensor.raw_count))
            p.emit(ev.opInput_ReadExt, 0, port, 0, sensor.mode, ev.DATA_RAW, len(readings), *readings)
        else:
            p.emit(ev.opInput_Read, 0, port, 0, sensor.mode, self.reading)
        p.jump(ev.opJr_Neq8, again, self.mode, sensor.mode)
        p.emit(ev.opInput_Test, 0, port, self.device)
        p.jump(ev.opJr_True, again, self.device)
        if sensor == BEACON:
            heading, distance = readings
            valid = sample + "_seen"
            p.jump(ev.opJr_Neq32, valid, distance, -2147483648)
            p.emit(ev.opMove32_32, 0, heading)
            p.emit(ev.opMove32_32, -1, distance)
            p.jump(ev.opJr, sample + "_done")
            p.label(valid)
            p.jump(ev.opJr_Lt32, again, heading, -25)
            p.jump(ev.opJr_Gt32, again, heading, 25)
            p.jump(ev.opJr_Lt32, again, distance, 0)
            p.jump(ev.opJr_Gt32, again, distance, 100)
            p.label(sample + "_done")
            return readings
        if sensor.raw_count:
            for value in readings:
                p.jump(ev.opJr_Lt32, again, value, sensor.minimum)
                p.jump(ev.opJr_Gt32, again, value, sensor.maximum)
            return readings
        p.jump(ev.opJr_Lt8, again, self.reading, sensor.minimum)
        p.jump(ev.opJr_Gt8, again, self.reading, sensor.maximum)
        return self.reading

    def settle(self) -> None:
        """Retain the synchronized drive's brake until both speeds settle or time runs out."""
        p = self.p
        left, right, tacho = self.device, self.mode, self.counts[0]
        # OUTPUT_STOP (even with brake on) can clear the reported speed.
        # Sample before issuing a stop, and only at normal lesson completion.
        p.emit(ev.opTimer_Read, self.start)
        p.label("settle")
        speeds = [left, right][:len(self.ports)] + [p.local() for _ in self.ports[2:]]
        for port, speed in zip(self.ports, speeds):
            p.emit(ev.opOutput_Read, 0, port.bit_length() - 1, speed, tacho)
        for speed in speeds[:-1]:
            p.jump(ev.opJr_Neq8, "check_time", speed, 0)
        p.jump(ev.opJr_Eq8, "release", speeds[-1], 0)
        p.label("check_time")
        p.emit(ev.opTimer_Read, self.elapsed)
        p.emit(ev.opSub32, self.elapsed, self.start, self.elapsed)
        p.jump(ev.opJr_Gteq32, "release", self.elapsed, BRAKE_LIMIT_MS)
        p.wait(POLL_MS)
        p.jump(ev.opJr, "settle")
        p.label("release")

    def release(self) -> None:
        if self.release_mask:
            self.p.emit(ev.opOutput_Stop, 0, self.release_mask, 0)

    def recheck_ports(self, label: str, number: int) -> None:
        """After releasing the pair, allow the firmware to identify a lost cable."""
        p = self.p
        retry = label + "_recheck"
        p.emit(ev.opMove8_8, RECHECK_POLLS, self.busy)
        p.label(retry)
        p.wait(RECHECK_MS)
        for port in self.rechecks[1 << (number - 1)]:
            p.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, ev.port_motor_input(port),
                   self.device, self.mode)
            lost = self.faults[Result.LOST_MOTOR, port.bit_length(), None]
            p.jump(ev.opJr_Neq8, lost + "_released", self.device, self.kinds.get(port, self.kind))
        p.emit(ev.opSub8, self.busy, 1, self.busy)
        p.jump(ev.opJr_Gt8, retry, self.busy, 0)

    def finish(self) -> bytes:
        p = self.p
        if self.ports:
            self.settle()
        self.release()
        if self.recording:
            self.recording.finish(True)
        p.emit(ev.opMove8_8, Result.DONE, ev.GVX(3))
        p.wait(SUCCESS_MS)
        if self.faults:
            p.jump(ev.opJr, "end")
            for (code, port, limit), label in self.faults.items():
                p.label(label)
                self.release()
                if code == Result.LOST_MOTOR:
                    p.label(label + "_released")
                if code == Result.NO_ROTATION:
                    self.recheck_ports(label, port)
                p.emit(ev.opMove8_8, port, ev.GVX(2))
                p.emit(ev.opMove8_8, code, ev.GVX(3))
                message = code.message(port, limit=limit).encode("ascii")
                p.emit(ev.opUI_Draw, ev.CLEAN)
                p.emit(ev.opUI_Draw, ev.TEXT, 1, 2, 40, b"\x80" + message + b"\0")
                p.emit(ev.opUI_Draw, ev.UPDATE)
                p.jump(ev.opJr, "alarm")
            p.label("alarm")
            if self.recording:
                self.recording.finish(False)
            p.tone(262, 400)
            p.wait(FAULT_MS)
            p.label("end")
        return p.compile(global_bytes=GLOBAL_BYTES)
