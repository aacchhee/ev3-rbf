"""Short direct commands for one verified lesson in the EV3 user slot."""

import signal
import threading
import time

import ev3_dc as ev

from outcomes import GLOBAL_BYTES, MAGIC, Result
from rbf import Program
from transfer import transfer


def _send(brick, p: Program, reply_bytes: int) -> bytes:
    ops, local_bytes = p.instructions()
    interrupted = False

    def interrupt(signum, frame):
        nonlocal interrupted
        if interrupted:
            signal.default_int_handler(signum, frame)
        interrupted = True

    # Finish a short Bluetooth exchange before handling the first Ctrl-C.
    # A second Ctrl-C still interrupts a blocked read. Respect custom handlers.
    defer = (threading.current_thread() is threading.main_thread()
             and signal.getsignal(signal.SIGINT) is signal.default_int_handler
             and getattr(brick, "protocol", None) == ev.BLUETOOTH)
    if defer:
        signal.signal(signal.SIGINT, interrupt)
    try:
        reply = brick.send_direct_cmd(ops, local_mem=local_bytes,
                                      global_mem=reply_bytes, sync_mode=ev.SYNC)
    except KeyboardInterrupt as exc:
        # ev3_dc can retain its lock if interrupted inside an exchange.
        raise RuntimeError("interrupted during EV3 communication. Check the brick") from exc
    finally:
        if defer:
            signal.signal(signal.SIGINT, signal.default_int_handler)
    if not isinstance(reply, bytes) or len(reply) != reply_bytes:
        raise RuntimeError("invalid EV3 reply. Check the brick")
    if interrupted:
        raise KeyboardInterrupt
    return reply


def wait_idle(brick, ports: tuple[int, ...]) -> None:
    """Allow residual speed in either direction to settle at the session boundary."""
    p = Program()
    p.emit(ev.opProgram_Info, ev.GET_STATUS, ev.USER_SLOT, ev.GVX(0))
    if ports:
        p.emit(ev.opOutput_Test, 0, ports[0] | ports[1], ev.GVX(1))
        tacho = p.local(4)
        for i, port in enumerate(ports):
            p.emit(ev.opOutput_Read, 0, port.bit_length() - 1, ev.GVX(2 + i), tacho)
    deadline = time.monotonic() + 0.5
    while True:
        reply = _send(brick, p, 4 if ports else 1)
        if reply[:1] != ev.STOPPED:
            raise RuntimeError("user program already active")
        if not any(reply[1:]):
            return
        if reply[1] or time.monotonic() >= deadline:
            raise RuntimeError("drive motors busy or still moving")
        time.sleep(0.05)


def start_once(brick, path: str, size: int) -> None:
    """Check the loaded size on the brick and request exactly one start."""
    p = Program()
    length, address = p.local(4), p.local(4)
    p.emit(ev.opMove8_8, 0, ev.GVX(0))
    p.emit(ev.opFile, ev.LOAD_IMAGE, ev.USER_SLOT, ev.LCS(path), length, address)
    p.jump(ev.opJr_Neq32, "end", length, size)
    p.emit(ev.opProgram_Start, ev.USER_SLOT, length, address, 0)
    p.emit(ev.opProgram_Info, ev.GET_STATUS, ev.USER_SLOT, ev.GVX(0))
    p.label("end")
    if _send(brick, p, 1) != ev.RUNNING:
        raise RuntimeError("launch unconfirmed. Check the brick before running again")


def _status(brick) -> tuple[int, ...]:
    p = Program()
    p.emit(ev.opProgram_Info, ev.GET_STATUS, ev.USER_SLOT, ev.GVX(0))
    p.emit(ev.opProgram_Info, ev.GET_PRGRESULT, ev.USER_SLOT, ev.GVX(1))
    # MEMORY_READ leaves its destination untouched when the slot has stopped.
    p.emit(ev.opMove32_32, 0, ev.GVX(4))
    p.emit(ev.opMemory_Read, ev.USER_SLOT, 0, 0, GLOBAL_BYTES, ev.GVX(4))
    reply = _send(brick, p, 4 + GLOBAL_BYTES)
    return (*reply[:2], *reply[4:])


def _cancel(brick, ports: tuple[int, ...]) -> None:
    state, _, magic, *_ = _status(brick)
    if state == ev.RUNNING[0] and not magic:
        # A cancellation during launch can arrive before the first VM instruction.
        time.sleep(0.05)
        state, _, magic, *_ = _status(brick)
    if state == ev.RUNNING[0] and magic == MAGIC:
        p = Program()
        p.emit(ev.opProgram_Stop, ev.USER_SLOT)
        _send(brick, p, 0)
    wait_idle(brick, ports)


def _monitor(brick, ports: tuple[int, ...], steps: int, deadline: float) -> None:
    terminal = None
    while True:
        state, result, magic, step, port, code = _status(brick)
        if state == ev.STOPPED[0]:
            if result != ev.OK[0]:
                raise RuntimeError("EV3 program failed")
            if terminal is None:
                raise RuntimeError("completion unconfirmed (Back or missed result)")
            step, port, outcome = terminal
            if outcome != Result.DONE:
                raise RuntimeError(f"step {step}: {outcome.message(port)}")
            if ports:
                wait_idle(brick, ports)
            return
        if state == ev.RUNNING[0] and magic == MAGIC and code:
            try:
                outcome = Result(code)
            except ValueError:
                raise RuntimeError("unknown lesson result. Check the brick") from None
            has_port = outcome not in (Result.DONE, Result.MIXED, Result.DEADLINE)
            if not (1 <= step <= steps and (1 <= port <= 4 if has_port else port == 0)):
                raise RuntimeError("invalid lesson result. Check the brick")
            if outcome == Result.DONE and step != steps:
                raise RuntimeError("invalid completion marker")
            terminal = (step, port, outcome)
        if time.monotonic() >= deadline:
            _cancel(brick, ports)
            raise TimeoutError("lesson deadline exceeded. User slot now idle")
        time.sleep(0.05)


def run_lesson(brick: ev.FileSystem, image: bytes, ports: tuple[int, ...],
               steps: int, budget_ms: int) -> None:
    wait_idle(brick, ())
    path = transfer(brick, "Lesson", image)
    run_verified(brick, path, len(image), ports, steps, budget_ms)


def run_verified(brick: ev.FileSystem, path: str, size: int, ports: tuple[int, ...],
                 steps: int, budget_ms: int) -> None:
    """Start a file the caller has just verified, with its motion checks applied."""
    timeout = (budget_ms + 100 * steps) / 1000 * 1.2 + 5
    wait_idle(brick, ports)
    # No finally-STOP on a failed transport. Even a read can leave its lock held.
    try:
        start_once(brick, path, size)
        _monitor(brick, ports, steps, time.monotonic() + timeout)
    except KeyboardInterrupt:
        _cancel(brick, ports)
        raise RuntimeError("cancelled. User slot now idle") from None
