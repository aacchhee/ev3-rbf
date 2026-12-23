"""Check files against EV3Basic, then follow the actual VM instructions offline."""

from hashlib import sha256
from itertools import chain, repeat
import struct
import unittest

import ev3_dc as ev

from build import EXAMPLES, OUTPUT, chime, drive_2s, touch_turn
from rbf import Program


# Assembled from tests/reference/*.lms by EV3Basic LMSAssembler at 762f3638.
REFERENCE = {
    "Chime": "c3e298c0554fe93a2836edd3f36a25b69021c5ba771fbf13a45daa92c38ee5d6",
    "Drive2s": "1298549adb0a354800f49f869f6a0f1c5eae40f25544edeeeb8763fa1eb86489",
    "TouchTurn": "25042196c278129685f296cd900dfe69e8593bf52234142f0067c5c8e9c5bac4",
}


def trace(image, *, b=7, c=7, sensor=16, sensor_port=1, samples=(), busy_ticks=0,
          reply=None, slot=0x40, speed=0):
    """Trace only the opcodes used here. Supply sensor and motor status in software."""
    magic, size, version, count, shared, pc, owner, triggers, local_size = (
        struct.unpack_from("<4sIHHIIHHI", image)
    )
    def check(ok):
        # Some checks consume operands and must also run under python -O.
        if not ok:
            raise AssertionError(f"invalid VM instruction or header near byte {pc}")

    check((magic, size, version, count) == (b"LEGO", len(image), 104, 1))
    check(shared == (0 if reply is None else len(reply)))
    check((pc, owner, triggers) == (28, 0, 0))
    memory = [0] * local_size
    touch = chain(samples, repeat(0))
    events = []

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

    for _ in range(3000):
        op = byte()
        if op == 0x0A:
            check(pc == len(image))
            return events
        elif op == 0x0C:
            check((read(), read()) == (22, 1))
            memory[local()] = slot
        elif op == 0x94:
            check(read() == 1)
            events.append(("tone", read(), read(), read()))
            check(byte() == 0x96)
        elif op == 0x99:
            check((read(), read()) == (5, 0))
            kind = {sensor_port - 1: sensor, 17: b, 18: c}[read()]
            memory[local()] = kind
            memory[local()] = 0
        elif op == 0x9A:
            check((read(), read(), read(), read()) == (0, sensor_port - 1, 0, 0))
            memory[local()] = next(touch)
        elif op == 0x85:
            events.append(("wait", read()))
            timer = local()
            check(timer % 4 == 0 and timer + 4 <= local_size)
            check(byte() == 0x86 and local() == timer)
        elif op == 0x30:
            value, target = read(), byte()
            if target == 0x60 and reply is not None:
                reply[0] = value
            else:
                memory[local(target)] = value
        elif op == 0x14:
            memory[local()] = read() - read()
        elif op == 0x40:
            branch(True)
        elif op in (0x41, 0x42):
            branch(bool(read()) == (op == 0x42))
        elif op in (0x64, 0x68, 0x6C, 0x70, 0x78):
            x, y = read(), read()
            branch({0x64: x < y, 0x68: x > y, 0x6C: x == y,
                    0x70: x != y, 0x78: x >= y}[op])
        elif op == 0xA8:
            check((read(), read()) in ((0, 1), (0, 2)))
            memory[local()] = speed
            tacho = local()
            check(tacho % 4 == 0 and tacho + 4 <= local_size)
        elif op == 0xA9:
            check((read(), read()) == (0, 2 if reply is None else 6))
            memory[local()] = int(busy_ticks > 0)
            busy_ticks -= 1
        elif op in (0xB1, 0xAA, 0xAE, 0xA3):
            name, n = {0xB1: ("sync", 6), 0xAA: ("ready", 2),
                       0xAE: ("step", 7), 0xA3: ("stop", 3)}[op]
            events.append((name, *(read() for _ in range(n))))
        else:
            raise AssertionError(f"unknown opcode {op:#x} at {pc - 1}")
    raise AssertionError("program did not terminate")


class Programs(unittest.TestCase):
    def test_reference_and_checked_in_binaries(self):
        for name, make in EXAMPLES.items():
            with self.subTest(name=name):
                data = make()
                self.assertEqual(sha256(data).hexdigest(), REFERENCE[name])
                self.assertEqual(data, (OUTPUT / f"{name}.rbf").read_bytes())

    def test_chime(self):
        self.assertEqual(trace(chime()), [
            ("tone", 20, 440, 150), ("tone", 20, 554, 150), ("tone", 20, 659, 350)
        ])

    def test_drive(self):
        for kind in (7, 8):
            self.assertEqual(trace(drive_2s(), b=kind, c=kind), [
                ("sync", 0, 6, 25, 0, 2000, 1), ("ready", 0, 6)
            ])
        for b, c in [(126, 7), (7, 126), (0, 0)]:
            self.assertEqual(trace(drive_2s(), b=b, c=c), [("tone", 20, 262, 400)])
        self.assertEqual(trace(drive_2s(-25))[0][3], -25)
        with self.assertRaises(ValueError):
            drive_2s(0)

    def test_touch_requires_release_and_press(self):
        for values in [dict(sensor=126), dict(samples=[100] * 100), {},
                       dict(b=126, samples=[0, 100]), dict(samples=[-128, 100])]:
            events = trace(touch_turn(), **values)
            self.assertFalse(any(e[0] == "step" for e in events))
            self.assertEqual(events[-1], ("tone", 20, 262, 400))
        events = trace(touch_turn(), samples=[100, 0, 100], busy_ticks=3)
        self.assertEqual(events[4], ("step", 0, 2, 25, 0, 360, 0, 1))
        self.assertEqual(events[-1], ("tone", 20, 880, 200))

    def test_stalled_motor(self):
        events = trace(touch_turn(), samples=[0, 100], busy_ticks=100)
        self.assertEqual(events.count(("wait", 100)), 2 + 40)
        self.assertEqual(events[-2:], [("stop", 0, 2, 0), ("tone", 20, 262, 400)])

    def test_labels(self):
        p = Program()
        p.jump(ev.opJr, "exit")
        with self.assertRaisesRegex(ValueError, "undefined"):
            p.compile()
        p.label("exit")
        self.assertEqual(p.compile(), p.compile())
        with self.assertRaisesRegex(ValueError, "duplicate"):
            p.label("exit")
