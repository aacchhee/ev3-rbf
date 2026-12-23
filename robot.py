"""Record a short sequence once, then run it live or save it on an EV3."""

from dataclasses import dataclass
from pathlib import Path

import ev3_dc as ev

from rbf import Program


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
class _Touch:
    port: int
    ticks: int


_Action = _Beep | _Wait | _Drive | _Touch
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

    def beep(self, hz: int = 440, *, seconds: float = 0.15, volume: int = 20) -> None:
        """Play a tone and wait until it finishes."""
        if type(hz) is not int or not 250 <= hz <= 10000:
            raise ValueError("use a frequency of 250 to 10000 Hz")
        if type(volume) is not int or not 0 <= volume <= 100:
            raise ValueError("use an integer volume from 0 to 100")
        self._actions.append(_Beep(hz, _ms(seconds), volume))

    def wait(self, seconds: float) -> None:
        """Pause using the brick's clock."""
        self._actions.append(_Wait(_ms(seconds)))

    def drive(self, *, seconds: float, speed: int = 25) -> None:
        """Drive straight at a signed speed percentage and brake when time expires."""
        if type(speed) is not int or not 1 <= abs(speed) <= 100:
            raise ValueError("speed must be a nonzero integer from -100 to 100")
        self._actions.append(_Drive(speed, _ms(seconds), self._ports))

    def wait_for_touch(self, port: int = 1, *, timeout: float = 5) -> None:
        """Wait for release then press on an EV3 or NXT touch sensor. Poll every 0.1 s."""
        if type(port) is not int or port not in range(1, 5):
            raise ValueError("choose touch sensor port 1, 2, 3 or 4")
        ms = _ms(timeout)
        if ms < 200:
            raise ValueError("allow at least 0.2 seconds to sample release and press")
        self._actions.append(_Touch(port - 1, (ms + 99) // 100))

    def compile(self) -> bytes:
        """Build one standalone program offline."""
        return _emit(tuple(self._actions)).compile()

    def save(self, path: str | Path) -> None:
        """Write the standalone program to a local file."""
        Path(path).write_bytes(self.compile())

    def run_live(self, brick: ev.EV3, *, allow_motion: bool = False) -> None:
        """Run one synchronous direct command per action, stopping on any error."""
        actions = tuple(self._actions)
        if not actions:
            raise ValueError("add at least one action")
        if allow_motion is not True and any(isinstance(a, _Drive) for a in actions):
            raise PermissionError("clear the path and set allow_motion=True to drive")
        # Build the entire plan before the first physical side effect.
        packets = [_emit((a,), live=True).instructions() for a in actions]
        for index, (code, size) in enumerate(packets, 1):
            response = brick.send_direct_cmd(
                code, local_mem=size, global_mem=1, sync_mode=ev.SYNC
            )
            if response == b"\x02":
                raise RuntimeError(f"step {index}: brick or drive motors already busy")
            if response == b"\x00":
                raise RuntimeError(f"step {index}: missing device or touch timeout")
            if response != b"\x01":
                raise RuntimeError(f"step {index}: invalid reply, execution uncertain")


def _emit(actions: tuple[_Action, ...], *, live: bool = False) -> Program:
    """Share the action instructions. Only direct commands have a reply byte."""
    if not actions:
        raise ValueError("add at least one action")
    p = Program()
    guarded = any(isinstance(a, (_Drive, _Touch)) for a in actions)
    if guarded:
        device, mode = p.local(), p.local()
    if any(isinstance(a, _Touch) for a in actions):
        ticks, reading, armed = p.local(), p.local(), p.local()

    if live:
        # Direct commands can run concurrently with the user program.
        flag = p.local()
        p.emit(ev.opProgram_Info, ev.GET_STATUS, ev.USER_SLOT, flag)
        # STOPPED is a raw status byte (0x40). As an operand 0x40 means local 0.
        p.jump(ev.opJr_Neq8, "busy", flag, ev.STOPPED[0])

    for i, action in enumerate(actions):
        if isinstance(action, _Beep):
            p.tone(action.hz, action.ms, action.volume)
        elif isinstance(action, _Wait):
            p.wait(action.ms)
        elif isinstance(action, _Drive):
            left, right = action.ports
            mask = left | right
            if live:
                p.emit(ev.opOutput_Test, 0, mask, flag)
                p.jump(ev.opJr_True, "busy", flag)
                tacho = p.local(4)
                for port in action.ports:
                    p.emit(ev.opOutput_Read, 0, port.bit_length() - 1, flag, tacho)
                    p.jump(ev.opJr_Neq8, "busy", flag, 0)
            for port in action.ports:
                p.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, ev.port_motor_input(port),
                       device, mode)
                p.jump(ev.opJr_Lt8, "failed", device, ev.EV3_LARGE_MOTOR)
                p.jump(ev.opJr_Gt8, "failed", device, ev.EV3_MEDIUM_MOTOR)
            p.emit(ev.opOutput_Time_Sync, 0, mask, action.speed, 0, action.ms, 1)
            p.emit(ev.opOutput_Ready, 0, mask)
        elif isinstance(action, _Touch):
            # Both sensor types report 0..100 in mode 0. The firmware handles
            # the opposite raw polarities. Require a release before arming.
            poll, sample, pressed, again, done = (
                f"{label}_{i}" for label in ("poll", "sample", "pressed", "again", "done")
            )
            p.emit(ev.opMove8_8, action.ticks, ticks)
            p.emit(ev.opMove8_8, 0, armed)
            p.label(poll)
            p.wait(100)
            p.emit(ev.opInput_Device, ev.GET_TYPEMODE, 0, action.port, device, mode)
            p.jump(ev.opJr_Eq8, sample, device, ev.EV3_TOUCH)
            p.jump(ev.opJr_Neq8, "failed", device, ev.NXT_TOUCH)
            p.label(sample)
            p.emit(ev.opInput_Read, 0, action.port, 0, 0, reading)
            p.jump(ev.opJr_Lt8, again, reading, 0)
            p.jump(ev.opJr_Gteq8, pressed, reading, 50)
            p.emit(ev.opMove8_8, 1, armed)
            p.jump(ev.opJr, again)
            p.label(pressed)
            p.jump(ev.opJr_True, done, armed)
            p.label(again)
            p.emit(ev.opSub8, ticks, 1, ticks)
            p.jump(ev.opJr_Gt8, poll, ticks, 0)
            p.jump(ev.opJr, "failed")
            p.label(done)
        else:
            raise TypeError(f"unsupported action {action!r}")

    if live:
        p.emit(ev.opMove8_8, 1, ev.GVX(0))
        p.jump(ev.opJr, "end")
        p.label("busy")
        p.emit(ev.opMove8_8, 2, ev.GVX(0))
    if guarded:
        p.jump(ev.opJr, "end")
        p.label("failed")
        p.tone(262, 400)
        if live:
            p.emit(ev.opMove8_8, 0, ev.GVX(0))
    p.label("end")
    return p
