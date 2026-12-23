"""Record a short sequence once, then run it live or save it on an EV3."""

from dataclasses import dataclass
from pathlib import Path

import ev3_dc as ev

from outcomes import FAULT_MS, GLOBAL_BYTES, MAGIC, SUCCESS_MS, Result
from rbf import Program
from runner import run_lesson
from sensors import REFLECTION, TOUCH, Sensor


MAX_STEPS = 100
SHORT_DRIVE_WARNING_MS = 300  # Preview only. Allow a margin for encoder polling.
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
class _Drive:
    speed: int
    ms: int
    ports: tuple[int, int]


@dataclass(frozen=True)
class _SensorWait:
    sensor: Sensor
    port: int
    ticks: int
    threshold: int


_Action = _Beep | _Wait | _Drive | _SensorWait
_PORTS = {"A": ev.PORT_A, "B": ev.PORT_B, "C": ev.PORT_C, "D": ev.PORT_D}


def _ms(seconds: float) -> int:
    # A zero duration can mean continuous operation. Never round down to zero.
    if type(seconds) not in (int, float) or not 0.001 <= seconds <= 10:
        raise ValueError("use 0.001 to 10 seconds per action")
    return round(seconds * 1000)


class Robot:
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

    def steps(self) -> list[str]:
        """Preview the operations in the order the EV3 will execute them."""
        return [f"{i}. {_describe(a)}" for i, a in enumerate(self._actions, 1)]

    def beep(self, hz: int = 440, *, seconds: float = 0.15, volume: int = 20) -> None:
        """Play a tone and wait until it finishes."""
        if type(hz) is not int or not 250 <= hz <= 10000:
            raise ValueError("use a frequency of 250 to 10000 Hz")
        if type(volume) is not int or not 0 <= volume <= 100:
            raise ValueError("use an integer volume from 0 to 100")
        self._record(_Beep(hz, _ms(seconds), volume))

    def wait(self, seconds: float) -> None:
        """Pause using the brick's clock."""
        self._record(_Wait(_ms(seconds)))

    def drive(self, seconds: float, *, speed: int = 25) -> None:
        """Drive straight at a signed speed percentage. Brake at expiry, release at exit."""
        if type(speed) is not int or not 1 <= abs(speed) <= 100:
            raise ValueError("speed must be a nonzero integer from -100 to 100")
        self._record(_Drive(speed, _ms(seconds), self._ports))

    def wait_for_touch(self, port: int = 1, *, timeout: float = 5) -> None:
        """Wait for release then press on an EV3 or NXT touch sensor. Poll every 0.1 s."""
        self._wait_for(TOUCH, port, timeout, 50)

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
        ports = self._ports if any(isinstance(a, _Drive) for a in actions) else ()
        if ports and allow_motion is not True:
            raise PermissionError("the whole lesson can run offline. Clear the path and "
                                  "set allow_motion=True to drive")
        image = _compile(actions)
        # Include every sensor poll, motor deadline, VM scheduling slack and fault display.
        budget_ms = sum(_duration(a) for a in actions)
        if ports:
            # The final brake and the post-release fault check are exclusive.
            budget_ms += max(BRAKE_LIMIT_MS, RECHECK_MS * RECHECK_POLLS)
        run_lesson(brick, image, ports, len(actions), budget_ms)


def _duration(action: _Action) -> int:
    if isinstance(action, _SensorWait):
        return action.ticks * action.sensor.poll_ms
    return action.ms + (DRIVE_GRACE_MS if isinstance(action, _Drive) else 0)


def _describe(action: _Action) -> str:
    if isinstance(action, _SensorWait):
        trigger = ("touch" if action.sensor == TOUCH else
                   f"reflected light below {action.threshold}{action.sensor.unit}")
        return f"Wait for {trigger} on {action.port + 1} (up to {_duration(action) / 1000:g} s)"
    duration = f"{action.ms / 1000:g} s"
    if isinstance(action, _Drive):
        letters = "".join("ABCD"[p.bit_length() - 1] for p in action.ports)
        description = f"Drive {letters} at {action.speed}% for {duration}"
        if action.ms < SHORT_DRIVE_WARNING_MS:
            description += ". Short drive. A stalled or disconnected motor may go undetected."
        return description
    if isinstance(action, _Beep):
        return f"Beep {action.hz} Hz at {action.volume}% for {duration}"
    return f"Wait {duration}"


def _compile(actions: tuple[_Action, ...]) -> bytes:
    if not actions:
        raise ValueError("add at least one action")
    program = _Lesson(actions)
    for step, action in enumerate(actions, 1):
        program.emit_step(step, action)
    return program.finish()


class _Lesson:
    """One thread with shared scratch space and one exit per distinct fault."""

    def __init__(self, actions: tuple[_Action, ...]):
        p = self.p = Program()
        self.faults: dict[tuple[Result, int], str] = {}
        self.mask = 0
        if any(isinstance(a, (_Drive, _SensorWait)) for a in actions):
            self.device, self.mode = p.local(), p.local()
        drive = next((a for a in actions if isinstance(a, _Drive)), None)
        if drive:
            self.ports = drive.ports
            self.mask = drive.ports[0] | drive.ports[1]
            self.kind, self.busy = p.local(), p.local()
            self.start, self.elapsed = p.local(4), p.timer_local()
            self.counts = p.local(4), p.local(4)
            self.changed = p.local(4), p.local(4)
        if any(isinstance(a, _SensorWait) for a in actions):
            if drive:
                # Sensor waits and drives never overlap. The next drive rewrites
                # all three values, including the full DATA32 start time.
                self.ticks, self.reading, self.armed = self.kind, self.busy, self.start
            else:
                self.ticks, self.reading, self.armed = p.local(), p.local(), p.local()
        p.emit(ev.opMove8_8, Result.ACTIVE, ev.GVX(3))
        p.emit(ev.opMove8_8, 0, ev.GVX(2))
        p.emit(ev.opMove8_8, MAGIC, ev.GVX(0))

    def fault(self, code: Result, port: int = 0) -> str:
        return self.faults.setdefault((code, port), f"fault_{code.name}_{port}")

    def emit_step(self, step: int, action: _Action) -> None:
        self.p.emit(ev.opMove8_8, step, ev.GVX(1))
        if isinstance(action, _Beep):
            self.p.tone(action.hz, action.ms, action.volume)
        elif isinstance(action, _Wait):
            self.p.wait(action.ms)
        elif isinstance(action, _Drive):
            self.drive(step, action)
        elif isinstance(action, _SensorWait):
            self.sensor(step, action)
        else:
            raise TypeError(f"unsupported action {action!r}")

    def drive(self, step: int, action: _Drive) -> None:
        p = self.p
        for index, port in enumerate(action.ports):
            missing = self.fault(Result.NO_MOTOR, port.bit_length())
            p.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, ev.port_motor_input(port),
                   self.device, self.mode)
            p.jump(ev.opJr_Lt8, missing, self.device, ev.EV3_LARGE_MOTOR)
            p.jump(ev.opJr_Gt8, missing, self.device, ev.EV3_MEDIUM_MOTOR)
            if index == 0:
                p.emit(ev.opMove8_8, self.device, self.kind)
            else:
                p.jump(ev.opJr_Neq8, self.fault(Result.MIXED), self.device, self.kind)

        moving, done = f"moving_{step}", f"done_{step}"
        for port, count in zip(action.ports, self.counts):
            p.emit(ev.opOutput_Get_Count, 0, port.bit_length() - 1, count)
        p.emit(ev.opTimer_Read, self.start)
        for last in self.changed:
            p.emit(ev.opMove32_32, self.start, last)
        p.emit(ev.opOutput_Time_Sync, 0, self.mask, action.speed, 0, action.ms, 1)
        p.label(moving)
        p.wait(POLL_MS)
        for port in action.ports:
            p.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, ev.port_motor_input(port),
                   self.device, self.mode)
            p.jump(ev.opJr_Neq8, self.fault(Result.LOST_MOTOR, port.bit_length()),
                   self.device, self.kind)
        # GET_TYPEMODE can remain stale throughout a disconnected drive.
        # Check each encoder independently, including the final busy poll.
        for port, count, last in zip(action.ports, self.counts, self.changed):
            index = port.bit_length() - 1
            same, checked = f"same_{step}_{index}", f"checked_{step}_{index}"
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
        p.emit(ev.opOutput_Test, 0, self.mask, self.busy)
        p.jump(ev.opJr_False, done, self.busy)
        p.emit(ev.opTimer_Read, self.elapsed)
        p.emit(ev.opSub32, self.elapsed, self.start, self.elapsed)
        p.jump(ev.opJr_Gteq32, self.fault(Result.DEADLINE), self.elapsed, _duration(action))
        p.jump(ev.opJr, moving)
        p.label(done)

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
        p.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, port, self.device, self.mode)
        for kind in sensor.type_ids[:-1]:
            p.jump(ev.opJr_Eq8, sample, self.device, kind)
        p.jump(ev.opJr_Neq8, self.fault(sensor.missing, port + 1), self.device, sensor.type_ids[-1])
        p.label(sample)
        # Request the mode without changing type. Discard a mode switch, busy
        # status or invalid reading. All of them consume one poll of the budget.
        p.emit(ev.opInput_Read, 0, port, 0, sensor.mode, self.reading)
        p.jump(ev.opJr_Neq8, again, self.mode, sensor.mode)
        p.emit(ev.opInput_Test, 0, port, self.device)
        p.jump(ev.opJr_True, again, self.device)
        p.jump(ev.opJr_Lt8, again, self.reading, sensor.minimum)
        p.jump(ev.opJr_Gt8, again, self.reading, sensor.maximum)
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

    def settle(self) -> None:
        """Retain TIME_SYNC's brake until both speeds settle or the limit expires."""
        p = self.p
        left, right, tacho = self.device, self.mode, self.counts[0]
        # OUTPUT_STOP (even with brake on) can clear the reported speed.
        # Sample before issuing a stop, and only at normal lesson completion.
        p.emit(ev.opTimer_Read, self.start)
        p.label("settle")
        for port, speed in zip(self.ports, (left, right)):
            p.emit(ev.opOutput_Read, 0, port.bit_length() - 1, speed, tacho)
        p.jump(ev.opJr_Neq8, "check_time", left, 0)
        p.jump(ev.opJr_Eq8, "release", right, 0)
        p.label("check_time")
        p.emit(ev.opTimer_Read, self.elapsed)
        p.emit(ev.opSub32, self.elapsed, self.start, self.elapsed)
        p.jump(ev.opJr_Gteq32, "release", self.elapsed, BRAKE_LIMIT_MS)
        p.wait(POLL_MS)
        p.jump(ev.opJr, "settle")
        p.label("release")

    def release(self) -> None:
        if self.mask:
            self.p.emit(ev.opOutput_Stop, 0, self.mask, 0)

    def recheck_ports(self, label: str) -> None:
        """After releasing the pair, allow the firmware to identify a lost cable."""
        p = self.p
        retry = label + "_recheck"
        p.emit(ev.opMove8_8, RECHECK_POLLS, self.busy)
        p.label(retry)
        p.wait(RECHECK_MS)
        for port in self.ports:
            p.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, ev.port_motor_input(port),
                   self.device, self.mode)
            lost = self.faults[Result.LOST_MOTOR, port.bit_length()]
            p.jump(ev.opJr_Neq8, lost + "_released", self.device, self.kind)
        p.emit(ev.opSub8, self.busy, 1, self.busy)
        p.jump(ev.opJr_Gt8, retry, self.busy, 0)

    def finish(self) -> bytes:
        p = self.p
        if self.mask:
            self.settle()
        self.release()
        p.emit(ev.opMove8_8, Result.DONE, ev.GVX(3))
        p.wait(SUCCESS_MS)
        if self.faults:
            p.jump(ev.opJr, "end")
            for (code, port), label in self.faults.items():
                p.label(label)
                self.release()
                if code == Result.LOST_MOTOR:
                    p.label(label + "_released")
                if code == Result.NO_ROTATION:
                    self.recheck_ports(label)
                p.emit(ev.opMove8_8, port, ev.GVX(2))
                p.emit(ev.opMove8_8, code, ev.GVX(3))
                message = code.message(port).encode("ascii")
                p.emit(ev.opUI_Draw, ev.CLEAN)
                p.emit(ev.opUI_Draw, ev.TEXT, 1, 2, 40, b"\x80" + message + b"\0")
                p.emit(ev.opUI_Draw, ev.UPDATE)
                p.jump(ev.opJr, "alarm")
            p.label("alarm")
            p.tone(262, 400)
            p.wait(FAULT_MS)
            p.label("end")
        return p.compile(global_bytes=GLOBAL_BYTES)
