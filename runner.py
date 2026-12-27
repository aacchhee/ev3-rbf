"""Short direct commands for one verified lesson in the EV3 user slot."""

from collections.abc import Callable, Iterator
from contextlib import contextmanager
import math
import signal
import struct
import threading
import time

import ev3_dc as ev

from outcomes import GLOBAL_BYTES, MAGIC, Result
from rbf import Program
from transfer import transfer


def _check_timeout(brick) -> None:
    if brick.protocol == ev.BLUETOOTH:
        # Pinned ev3_dc 0.9.10.2 exposes no public timeout getter. Check the
        # connected socket, since the process default may have changed.
        timeout = brick._physical_ev3._socket.gettimeout()
        if timeout is None or not math.isfinite(timeout) or timeout <= 0:
            raise ValueError("set a finite Bluetooth timeout before opening the EV3 connection")


@contextmanager
def _interrupts(brick) -> Iterator[Callable[[], bool]]:
    """Keep SIGINT out of ev3_dc and the entire stop/confirmation sequence."""
    requested = False

    def request(signum, frame):
        nonlocal requested
        requested = True

    previous = signal.getsignal(signal.SIGINT)
    capture = (threading.current_thread() is threading.main_thread()
               and previous is signal.default_int_handler and brick.protocol == ev.BLUETOOTH)
    if capture:
        signal.signal(signal.SIGINT, request)
    try:
        yield lambda: requested
    finally:
        if capture:
            signal.signal(signal.SIGINT, previous)
    # Only reached on normal exit. A late Ctrl-C must break a caller's loop,
    # without sending a stop for an already completed lesson.
    if requested:
        raise KeyboardInterrupt


def _send(brick, p: Program, reply_bytes: int) -> bytes:
    ops, local_bytes = p.instructions()
    try:
        reply = brick.send_direct_cmd(ops, local_mem=local_bytes,
                                      global_mem=reply_bytes, sync_mode=ev.SYNC)
    except KeyboardInterrupt as exc:
        # An actual interruption inside ev3_dc can leave its lock held.
        raise RuntimeError("interrupted during EV3 communication. Check the brick") from exc
    if not isinstance(reply, bytes) or len(reply) != reply_bytes:
        raise RuntimeError("invalid EV3 reply. Check the brick")
    return reply


class _Active(RuntimeError):
    """A program is running in the user slot."""


class _MotorsNotIdle(RuntimeError):
    """The slot stopped, but at least one motor still reports activity."""


def wait_idle(brick, ports: tuple[int, ...], *, after_cancel: bool = False) -> None:
    """Keep startup strict. After a stop, allow busy and speed readings to clear."""
    p = Program()
    p.emit(ev.opProgram_Info, ev.GET_STATUS, ev.USER_SLOT, ev.GVX(0))
    if ports:
        p.emit(ev.opOutput_Test, 0, sum(set(ports)), ev.GVX(1))
        tacho = p.local(4)
        for i, port in enumerate(ports):
            p.emit(ev.opOutput_Read, 0, port.bit_length() - 1, ev.GVX(2 + i), tacho)
    deadline = time.monotonic() + (2.0 if after_cancel else 0.5)
    while True:
        reply = _send(brick, p, 2 + len(ports) if ports else 1)
        if reply[:1] != ev.STOPPED:
            raise _Active("user program already active")
        if not any(reply[1:]):
            return
        if (reply[1] and not after_cancel) or time.monotonic() >= deadline:
            if not after_cancel:
                raise RuntimeError("drive motors busy or still moving")
            speeds = struct.unpack(f"<{len(ports)}b", reply[2:])
            readings = ", ".join(f"{'ABCD'[port.bit_length() - 1]} {speed}%"
                                 for port, speed in zip(ports, speeds))
            state = "still busy" if reply[1] else "still reporting motion"
            raise _MotorsNotIdle(f"User slot stopped. Motors {state} ({readings})")
        time.sleep(0.05)


def start_once(brick, path: str, size: int, *,
               cancelled: Callable[[], bool] | None = None) -> None:
    """Check the loaded size on the brick and request exactly one start."""
    p = Program()
    length, address = p.local(4), p.local(4)
    p.emit(ev.opMove8_8, 0, ev.GVX(0))
    p.emit(ev.opFile, ev.LOAD_IMAGE, ev.USER_SLOT, ev.LCS(path), length, address)
    p.jump(ev.opJr_Neq32, "end", length, size)
    p.emit(ev.opProgram_Start, ev.USER_SLOT, length, address, 0)
    p.emit(ev.opProgram_Info, ev.GET_STATUS, ev.USER_SLOT, ev.GVX(0))
    p.label("end")
    if cancelled and cancelled():
        raise RuntimeError("cancelled before launch")
    if _send(brick, p, 1) != ev.RUNNING:
        raise RuntimeError("launch unconfirmed. Check the brick before running again")


def _status(brick, size: int = GLOBAL_BYTES) -> tuple[int, ...]:
    p = Program()
    p.emit(ev.opProgram_Info, ev.GET_STATUS, ev.USER_SLOT, ev.GVX(0))
    p.emit(ev.opProgram_Info, ev.GET_PRGRESULT, ev.USER_SLOT, ev.GVX(1))
    # MEMORY_READ leaves its destination untouched when the slot has stopped.
    p.emit(ev.opMove32_32, 0, ev.GVX(4))
    p.emit(ev.opMemory_Read, ev.USER_SLOT, 0, 0, size, ev.GVX(4))
    reply = _send(brick, p, 4 + size)
    return (*reply[:2], *reply[4:])


def _cancel(brick, ports: tuple[int, ...]) -> None:
    """Check and conditionally stop in one direct command. Never replay a stop."""
    p = Program()
    state, signature = ev.GVX(0), ev.GVX(1)
    p.emit(ev.opMove8_8, 0, signature)
    p.emit(ev.opProgram_Info, ev.GET_STATUS, ev.USER_SLOT, state)
    p.jump(ev.opJr_Neq8, "end", state, ev.RUNNING[0])
    p.emit(ev.opMemory_Read, ev.USER_SLOT, 0, 0, 1, signature)
    p.jump(ev.opJr_Neq8, "end", signature, MAGIC)
    p.emit(ev.opProgram_Stop, ev.USER_SLOT)
    p.label("end")

    reply = _send(brick, p, 2)
    if reply == ev.RUNNING + b"\0":
        # The first guard skipped STOP. A just-launched thread may not yet
        # have written its signature. Allow it one bounded startup interval.
        time.sleep(0.05)
        reply = _send(brick, p, 2)
    if reply[:1] != ev.STOPPED and reply != ev.RUNNING + bytes([MAGIC]):
        raise RuntimeError("could not identify a running lesson")
    wait_idle(brick, ports, after_cancel=True)


class _InvalidResult(RuntimeError):
    """A recognized, still-running lesson reported inconsistent data."""


class Unconfirmed(RuntimeError):
    """The program ended without its result: someone pressed Back, or the result came too late to read."""

    def __init__(self):
        super().__init__("completion unconfirmed (Back or missed result)")


class _Deadline(TimeoutError):
    """Distinct from a transport timeout, which makes the link unusable."""


def _monitor(brick, ports: tuple[int, ...], steps: int, deadline: float,
             cancelled: Callable[[], bool], *, loop_limits=None) -> None:
    terminal = None
    while True:
        if cancelled():
            raise KeyboardInterrupt
        state, result, magic, step, port, code = _status(brick)
        if cancelled():
            raise KeyboardInterrupt
        if state == ev.STOPPED[0]:
            if result != ev.OK[0]:
                raise RuntimeError("EV3 program failed")
            if terminal is None:
                raise Unconfirmed
            step, port, outcome = terminal
            if outcome != Result.DONE:
                limit = loop_limits.get(step) if loop_limits else None
                raise RuntimeError(f"step {step}: {outcome.message(port, limit=limit)}")
            if ports:
                wait_idle(brick, ports)
            return
        if state == ev.RUNNING[0] and magic == MAGIC and code:
            try:
                outcome = Result(code)
            except ValueError:
                raise _InvalidResult("unknown lesson result") from None
            if not (1 <= step <= steps and outcome.valid_port(port)):
                raise _InvalidResult("invalid lesson result")
            if outcome == Result.DONE and step != steps:
                raise _InvalidResult("invalid completion marker")
            terminal = (step, port, outcome)
        if time.monotonic() >= deadline:
            raise _Deadline("lesson deadline exceeded")
        time.sleep(0.05)


def run_lesson(brick: ev.FileSystem, image: bytes, ports: tuple[int, ...],
               steps: int, budget_ms: int, *, loop_limits=None) -> None:
    _check_timeout(brick)
    make_room(brick)
    path = transfer(brick, "Lesson", image)
    run_verified(brick, path, len(image), ports, steps, budget_ms, loop_limits=loop_limits)


def run_verified(brick: ev.FileSystem, path: str, size: int, ports: tuple[int, ...],
                 steps: int, budget_ms: int, *, loop_limits=None) -> None:
    """Start a file the caller has just verified, with its motion checks applied."""
    _check_timeout(brick)
    timeout = (budget_ms + 100 * steps) / 1000 * 1.2 + 5
    wait_idle(brick, ports)
    with _interrupts(brick) as cancelled:
        # A failed exchange can retain the ev3_dc lock. Only cancel on
        # deliberate interruption or a monitor decision on a healthy link.
        try:
            start_once(brick, path, size, cancelled=cancelled)
            _monitor(brick, ports, steps, time.monotonic() + timeout, cancelled, loop_limits=loop_limits)
        except (KeyboardInterrupt, _Deadline, _InvalidResult) as cause:
            reason = "cancelled" if isinstance(cause, KeyboardInterrupt) else str(cause)
            error_type = TimeoutError if isinstance(cause, _Deadline) else RuntimeError
            try:
                _cancel(brick, ports)
            except _MotorsNotIdle as error:
                raise error_type(f"{reason}. {error}. Check the brick") from error
            except (Exception, KeyboardInterrupt) as error:
                raise RuntimeError(f"{reason}. Stop unconfirmed. Check the brick") from error
            raise error_type(f"{reason}. User slot now idle") from None


STEP_BYTES = 2          # after the four protocol bytes: the step as DATA16
WATCH_SECONDS = 60
ENDLESS_SECONDS = 3


def make_room(brick) -> None:
    """Replace a lesson of ours that still runs. Leave any other program alone."""
    try:
        wait_idle(brick, ())
    except _Active:
        if not stop_lesson(brick):
            raise


def stop_lesson(brick) -> bool:
    """Stop one of our lessons if it is running, with its motors and sound."""
    _check_timeout(brick)
    state, _, magic, *_ = _status(brick)
    if state != ev.RUNNING[0] or magic != MAGIC:
        return False
    p = Program()
    p.emit(ev.opProgram_Stop, ev.USER_SLOT)
    p.emit(ev.opOutput_Stop, 0, 15, 0)
    p.emit(ev.opSound, ev.BREAK)
    _send(brick, p, 0)
    wait_idle(brick, (1, 2, 4, 8), after_cancel=True)
    return True


def run_threads(brick: ev.FileSystem, image: bytes, ports: tuple[int, ...], steps: int, *,
                endless: bool = False, loop_limits=None) -> bool:
    """Start a lesson with several threads and watch its first part.

    The lesson supervises itself, so watching can end while it runs. Return True then.
    """
    _check_timeout(brick)
    make_room(brick)
    path = transfer(brick, "Lesson", image)
    wait_idle(brick, ports)
    with _interrupts(brick) as cancelled:
        try:
            start_once(brick, path, len(image), cancelled=cancelled)
            deadline = time.monotonic() + (ENDLESS_SECONDS if endless else WATCH_SECONDS)
            terminal = None
            while True:
                if cancelled():
                    raise KeyboardInterrupt
                state, result, magic, _, port, code, *step = _status(brick, GLOBAL_BYTES + STEP_BYTES)
                if state == ev.STOPPED[0]:
                    if result != ev.OK[0]:
                        raise RuntimeError("EV3 program failed")
                    if terminal is None:
                        raise Unconfirmed
                    break
                if state == ev.RUNNING[0] and magic == MAGIC and code:
                    terminal = Result(code), port, int.from_bytes(bytes(step), "little")
                elif time.monotonic() >= deadline:
                    return True
                time.sleep(0.05)
        except KeyboardInterrupt:
            stop_lesson(brick)
            raise RuntimeError("cancelled. User slot now idle") from None
    outcome, port, step = terminal
    if outcome != Result.DONE:
        if not (1 <= step <= steps and outcome.valid_port(port)):
            raise RuntimeError("invalid lesson result")
        limit = loop_limits.get(step) if loop_limits else None
        raise RuntimeError(f"step {step}: {outcome.message(port, limit=limit)}")
    if ports:
        wait_idle(brick, ports)
    return False
