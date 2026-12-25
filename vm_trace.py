"""Offline instruction trace for the RBF subset emitted by this project.

Supply simulated readings. No hardware access, wall-clock delays, motor
physics or arbitrary external binaries. This is a test tool, not firmware.
"""

from itertools import chain, repeat
import struct


def trace(image, *, b=7, c=7, sensor=16, sensor_port=1, samples=(), busy_ticks=0,
          reply=None, mask=6, lost=None, modes=(), settling=(), clock_step=0, speeds=(),
          counts=lambda index, ms: ms, lost_after_stop=None, inputs=None):
    """Trace only the opcodes used here. Supply sensor and motor status in software."""
    magic, size, version, count, shared, pc, owner, triggers, local_size = (
        struct.unpack_from("<4sIHHIIHHI", image)
    )
    def check(ok):
        # Some checks consume operands and must also run under python -O.
        if not ok:
            raise AssertionError(f"invalid VM instruction or header near byte {pc}")

    check((magic, size, version, count) == (b"LEGO", len(image), 104, 1))
    if reply is None:
        reply = bytearray(shared)
    check(shared == len(reply))
    check((pc, owner, triggers) == (28, 0, 0))
    memory = [0] * local_size
    touch = chain(samples, repeat(0))
    # Strict per-port samples let logic tests detect unexpected reads.
    supplied = {port - 1: (kind, iter(values)) for port, (kind, values) in (inputs or {}).items()}
    events = []
    now = 12345
    moving = False
    released_at = None
    mode = chain(modes, repeat(0))
    busy = chain(settling, repeat(0))
    speed_samples = chain(speeds, repeat((0, 0)))
    indexes = [i for i in range(4) if mask & (1 << i)]
    sampled = set()
    types = chain(sensor if isinstance(sensor, list) else (), repeat(sensor))

    def byte():
        nonlocal pc
        pc += 1
        return image[pc - 1]

    def local(tag=None):
        index = (byte() if tag is None else tag) - 0x40
        check(0 <= index < local_size)
        return index

    def read():
        nonlocal pc
        tag = byte()
        if tag < 0x40:
            return tag if tag < 32 else tag - 64
        if tag < 0x60:
            return memory[tag - 0x40]
        width = {0x81: 1, 0x82: 2, 0x83: 4}[tag]
        pc += width
        return int.from_bytes(image[pc - width:pc], "little", signed=True)

    def branch(condition):
        nonlocal pc
        delta = read()
        if condition:
            pc += delta
            check(28 <= pc < len(image))

    for _ in range(100000):
        op = byte()
        if op == 0x0A:
            check(pc == len(image) and not sampled)
            return events
        elif op == 0x84:
            check(read() == 1 and byte() == 0x84 and read() == 5)
            check((read(), read(), read()) == (1, 2, 40))
            check(byte() == 0x80)
            end = image.index(b"\0", pc)
            events.append(("text", image[pc:end].decode("ascii")))
            pc = end + 1
            check(byte() == 0x84 and read() == 0)
        elif op == 0x87:
            memory[local()] = now
        elif op == 0x9B:
            check((read(), read()) == (0, port))
            memory[local()] = next(busy)
        elif op == 0x94:
            check(read() == 1)
            events.append(("tone", read(), read(), read()))
            check(byte() == 0x96)
        elif op == 0x99:
            check((read(), read()) == (5, 0))
            port = read()
            if port in supplied:
                kind, current_mode = supplied[port][0], next(mode)
            elif port == sensor_port - 1 and inputs is None:
                kind, current_mode = next(types), next(mode)
            else:
                check(16 <= port <= 19 and (mask & (1 << (port - 16))))
                kind, current_mode = {16: 7, 17: b, 18: c, 19: 7}[port], 0
                if (moving and port == lost) or (
                        port == lost_after_stop and released_at is not None and now - released_at >= 100):
                    kind = 126
            memory[local()] = kind
            memory[local()] = current_mode
        elif op == 0x9A:
            check((read(), read(), read(), read()) == (0, port, 0, 0))
            memory[local()] = next(supplied[port][1] if port in supplied else touch)
        elif op == 0x85:
            events.append(("wait", read()))
            now += events[-1][1] + clock_step
            timer = local()
            check(timer % 4 == 0 and timer + 4 <= local_size)
            memory[timer] = now
            check(byte() == 0x86 and local() == timer)
        elif op in (0x30, 0x3A):
            value, target = read(), byte()
            if 0x60 <= target < 0x60 + shared:
                reply[target - 0x60] = value
            else:
                memory[local(target)] = value
        elif op in (0x14, 0x16):
            memory[local()] = read() - read()
        elif op == 0x40:
            branch(True)
        elif op in (0x41, 0x42):
            branch(bool(read()) == (op == 0x42))
        elif op in (0x64, 0x68, 0x6C, 0x6E, 0x70, 0x74, 0x78, 0x7A):
            x, y = read(), read()
            branch({0x64: x < y, 0x68: x > y, 0x6C: x == y, 0x6E: x == y,
                    0x70: x != y, 0x74: x <= y, 0x78: x >= y, 0x7A: x >= y}[op])
        elif op == 0xB3:
            layer, index, target = read(), read(), local()
            check(layer == 0 and index in indexes)
            check(target % 4 == 0 and target + 4 <= local_size)
            memory[target] = counts(index, now - 12345)
        elif op == 0xA8:
            layer, index = read(), read()
            check(layer == 0 and index in indexes and index not in sampled)
            if not sampled:
                pair = next(speed_samples)
            sampled.add(index)
            memory[local()] = pair[indexes.index(index)]
            tacho = local()
            check(tacho % 4 == 0 and tacho + 4 <= local_size)
            if len(sampled) == 2:
                events.append(("speeds", *pair))
                sampled.clear()
        elif op == 0xA9:
            check((read(), read()) == (0, 2 if not shared else mask))
            memory[local()] = int(busy_ticks > 0)
            busy_ticks -= 1
        elif op == 0xA2:
            check((read(), read()) == (0, mask))
            events.append(("reset", 0, mask))
        elif op in (0xB0, 0xB1, 0xAE, 0xA3):
            if op == 0xA3:
                released_at = now
            moving = op in (0xB0, 0xB1)
            name, n = {0xB0: ("step_sync", 6), 0xB1: ("sync", 6),
                       0xAE: ("step", 7), 0xA3: ("stop", 3)}[op]
            events.append((name, *(read() for _ in range(n))))
        else:
            raise AssertionError(f"unknown opcode {op:#x} at {pc - 1}")
    raise AssertionError("program did not terminate")
