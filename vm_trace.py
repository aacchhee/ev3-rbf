"""Offline instruction trace for the RBF subset emitted by this project.

Supply simulated readings. No hardware access, wall-clock delays, motor
physics or arbitrary external binaries. This is a test tool, not firmware.
"""

from itertools import chain, repeat
import struct


def trace(image, *, b=7, c=7, sensor=16, sensor_port=1, samples=(), busy_ticks=0,
          reply=None, mask=6, lost=None, modes=(), settling=(), clock_step=0, speeds=(),
          counts=lambda index, ms: ms, lost_after_stop=None, inputs=None, files=None,
          buttons=(), motor_types=None):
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
    memory = bytearray(local_size)
    if files is None:
        files = {}
    opened = None
    touch = chain(samples, repeat(0))
    # Strict per-port samples let logic tests detect unexpected reads.
    supplied = {port - 1: (kind, iter(values)) for port, (kind, values) in (inputs or {}).items()}
    events = []
    now = 12345
    motion_until = now
    moving = False
    released_at = None
    mode = chain(modes, repeat(None))
    keys = chain(buttons, repeat(0))
    motor_types = motor_types or {}
    active_mask = mask
    busy = chain(settling, repeat(0))
    indexes = [i for i in range(4) if mask & (1 << i)]
    speed_samples = chain(speeds, repeat((0,) * len(indexes)))
    sampled = set()
    types = chain(sensor if isinstance(sensor, list) else (), repeat(sensor))

    def byte():
        nonlocal pc
        pc += 1
        return image[pc - 1]

    def local(tag=None, width=1):
        tag = byte() if tag is None else tag
        if tag == 0xC1:
            index = byte()
        elif tag == 0xC2:
            index = byte() + 256 * byte()
        else:
            check(0x40 <= tag < 0x60)
            index = tag - 0x40
        check(index % width == 0 and index + width <= local_size)
        return index

    def put(index, value, width):
        check(index % width == 0 and 0 <= index <= local_size - width)
        memory[index:index + width] = int(value).to_bytes(width, "little", signed=True)

    def read(width=1):
        nonlocal pc
        tag = byte()
        if tag < 0x40:
            return tag if tag < 32 else tag - 64
        if tag < 0x60 or tag in (0xC1, 0xC2):
            index = local(tag, width)
            return int.from_bytes(memory[index:index + width], "little", signed=True)
        width = {0x81: 1, 0x82: 2, 0x83: 4}[tag]
        pc += width
        return int.from_bytes(image[pc - width:pc], "little", signed=True)

    def string():
        nonlocal pc
        check(byte() in (0x80, 0x84))
        start = pc
        pc = image.index(b"\0", pc) + 1
        return image[start:pc - 1]

    def branch(condition):
        nonlocal pc
        delta = read()
        if condition:
            pc += delta
            check(28 <= pc < len(image))

    # Up to 100 timed actions x 500 polls, including encoder and guard branches.
    # Keep a finite ceiling to catch bad jumps in generated images.
    for _ in range(10_000_000):
        op = byte()
        if op == 0x0A:
            check(pc == len(image) and not sampled and opened is None)
            return events
        elif op == 0x82:
            check(read() == 27)
            events.append(("led", read()))
        elif op == 0x83:
            check(read() == 9)
            key = read()
            check(1 <= key <= 5)
            put(local(), int(next(keys) == key), 1)
        elif op == 0x84:
            draw = read()
            if draw in (2, 3):
                check(read() == 1)
                coords = tuple(read(2) for _ in range(2 if draw == 2 else 4))
                check(all(0 <= v <= m for v, m in zip(coords, (177, 127, 177, 127))))
                check(byte() == 0x84 and read() == 0)
                events.append(("pixel" if draw == 2 else "line", *coords))
                continue
            check(draw == 1 and byte() == 0x84)
            sub = read()
            if sub == 0:
                events.append(("clear",))
                continue
            if sub == 17:
                font = read()
                check(0 <= font <= 3 and byte() == 0x84 and read() == 5)
                check((read(), read(), read()) == (1, 2, 8))
                caption, numbers = string().decode("ascii"), []
                while image[pc] == 0x3B:
                    byte()
                    number, place = read(4), local(width=4)
                    struct.pack_into("<f", memory, place, number)
                    check(byte() == 0x84 and read() == 8)
                    check((read(), read(), read()) == (1, 2, 38 + 28 * len(numbers)))
                    check(local(width=4) == place and read() == 6 and read() == 0)
                    numbers.append(number)
                check(byte() == 0x84 and read() == 0)
                check(byte() == 0x84 and read() == 17 and read() == 0)
                events.append(("show", caption, font, *numbers))
                continue
            check(sub == 5)
            check((read(), read(), read()) == (1, 2, 40))
            check(byte() == 0x80)
            end = image.index(b"\0", pc)
            events.append(("text", image[pc:end].decode("ascii")))
            pc = end + 1
            check(byte() == 0x84 and read() == 0)
        elif op == 0x87:
            put(local(), now, 4)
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
                # A read-only encoder may be outside the commanded output mask.
                check(16 <= port <= 19)
                kind = motor_types.get(port - 16, {16: 7, 17: b, 18: c, 19: 7}[port])
                current_mode = 0
                if (moving and port == lost and active_mask & (1 << (port - 16))) or (
                        port == lost_after_stop and released_at is not None and now - released_at >= 100):
                    kind = 126
            put(local(), kind, 1)
            mode_slot = local()
            put(mode_slot, current_mode or 0, 1)
        elif op == 0x9E:
            check((read(), read(), read()) == (0, port, 0))
            requested = read()
            if current_mode is None:
                put(mode_slot, requested, 1)
            check(read() == 0x12)
            length = read()
            sample = next(supplied[port][1] if port in supplied else touch)
            fields = (sample,) if isinstance(sample, int) else sample
            check(1 <= length <= 4 and len(fields) == length)
            for value in fields:
                put(local(width=4), value, 4)
        elif op == 0x9A:
            check((read(), read(), read(), read()) == (0, port, 0, 0))
            put(local(), next(supplied[port][1] if port in supplied else touch), 1)
        elif op == 0x85:
            events.append(("wait", read()))
            now += events[-1][1] + clock_step
            timer = local()
            check(timer % 4 == 0 and timer + 4 <= local_size)
            put(timer, now, 4)
            check(byte() == 0x86 and local() == timer)
        elif op in (0x30, 0x32, 0x38, 0x39, 0x3A):
            value, target = read(1 if op in (0x30, 0x32) else 4), byte()
            width = {0x30: 1, 0x32: 4, 0x38: 1, 0x39: 2, 0x3A: 4}[op]
            if 0x60 <= target < 0x60 + shared:
                check(width == 1)
                reply[target - 0x60] = value
            else:
                put(local(target), value, width)
        elif op in (0x10, 0x12, 0x14, 0x16, 0x1A, 0x1E):
            width = 1 if op in (0x10, 0x14) else 4
            x, y = read(width), read(width)
            if op == 0x1E:
                check(y != 0)
                value = int(x / y)  # VM truncates towards zero.
            elif op == 0x1A:
                value = x * y
            elif op in (0x10, 0x12):
                value = x + y
            else:
                value = x - y
            put(local(), value, width)
        elif op == 0x40:
            branch(True)
        elif op in (0x41, 0x42):
            branch(bool(read()) == (op == 0x42))
        elif op in range(0x64, 0x7B, 2):
            width = 4 if op & 2 else 1
            x, y = read(width), read(width)
            branch({0x64: x < y, 0x68: x > y, 0x6C: x == y,
                    0x70: x != y, 0x74: x <= y, 0x78: x >= y}[op & ~2])
        elif op == 0xCE:
            value, row, base = read(4), read(), local(width=4)
            check(0 <= row < 100)
            put(base + 4 * row, value, 4)
        elif op == 0xC0:
            sub = read()
            if sub == 2:
                check(opened is None)
                opened = string().decode("ascii")
                files[opened] = b""
                put(local(), 1, 2)
                events.append(("open", opened))
            else:
                check(opened is not None and read(2) == 1)
                if sub == 7:
                    events.append(("close", opened))
                    opened = None
                elif sub == 6:
                    check(read() == 0)
                    files[opened] += string()
                else:
                    check(sub == 29)
                    length, source = read(2), local()
                    check(0 <= length <= local_size - source)
                    files[opened] += memory[source:source + length]
                    events.append(("write", length))
        elif op == 0xB3:
            layer, index, target = read(), read(), local()
            check(layer == 0 and index in range(4))
            check(target % 4 == 0 and target + 4 <= local_size)
            put(target, counts(index, now - 12345), 4)
        elif op == 0xA8:
            layer, index = read(), read()
            check(layer == 0 and index in indexes and index not in sampled)
            if not sampled:
                pair = next(speed_samples)
            sampled.add(index)
            put(local(), pair[indexes.index(index)], 1)
            tacho = local()
            check(tacho % 4 == 0 and tacho + 4 <= local_size)
            if len(sampled) == len(indexes):
                events.append(("speeds", *pair))
                sampled.clear()
        elif op == 0xA9:
            check((read(), read()) == (0, 2 if not shared else active_mask))
            if busy_ticks is None:
                memory[local()] = int(now < motion_until)
            else:
                memory[local()] = int(busy_ticks > 0)
                busy_ticks -= 1
        elif op == 0xA2:
            layer, selected = read(), read()
            check(layer == 0 and selected and selected & mask == selected)
            events.append(("reset", 0, selected))
        elif op in (0xB0, 0xB1, 0xAE, 0xAF, 0xA3):
            if op == 0xA3:
                released_at = now
            moving = op != 0xA3
            name = {0xB0: "step_sync", 0xB1: "sync", 0xAE: "step", 0xAF: "time", 0xA3: "stop"}[op]
            widths = {0xB0: (1, 1, 1, 2, 4, 1), 0xB1: (1, 1, 1, 2, 4, 1),
                      0xAE: (1, 1, 1, 4, 4, 4, 1), 0xAF: (1, 1, 1, 4, 4, 4, 1),
                      0xA3: (1, 1, 1)}[op]
            events.append((name, *(read(width) for width in widths)))
            if moving:
                selected = events[-1][2]
                # Independent timed motors start in the same VM tick before the first wait.
                if op == 0xAF and len(events) >= 2 and events[-2][0] == "time":
                    check(active_mask & selected == 0 and events[-2][5] == events[-1][5])
                    active_mask |= selected
                else:
                    active_mask = selected
                check(active_mask > 0 and active_mask & mask == active_mask)
            if op in (0xB1, 0xAF):
                motion_until = now + events[-1][5]
            else:
                motion_until = now
        else:
            raise AssertionError(f"unknown opcode {op:#x} at {pc - 1}")
    raise AssertionError("offline instruction budget exceeded")
