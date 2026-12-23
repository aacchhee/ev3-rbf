"""Check files against EV3Basic, then follow the actual VM instructions offline."""

from hashlib import sha256
from itertools import repeat
import unittest

import ev3_dc as ev

from build import EXAMPLES, OUTPUT, chime, drive_2s, touch_turn
from rbf import Program
from robot import Robot
from vm_trace import trace


# Assembled from tests/reference/*.lms by EV3Basic LMSAssembler at 762f3638.
REFERENCE = {
    "Chime": "c3e298c0554fe93a2836edd3f36a25b69021c5ba771fbf13a45daa92c38ee5d6",
    "Drive2s": "8da363119d34e308fc6dcc837fd3a072e2f53f106bf9e94080af192ca7a27a1d",
    "TouchTurn": "25042196c278129685f296cd900dfe69e8593bf52234142f0067c5c8e9c5bac4",
}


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
                ("sync", 0, 6, 25, 0, 2000, 1), ("wait", 20), ("speeds", 0, 0),
                ("stop", 0, 6, 0), ("wait", 800)
            ])
        for b, c in [(126, 7), (7, 126), (0, 0), (7, 8), (8, 7)]:
            events = trace(drive_2s(), b=b, c=c)
            self.assertEqual([e[0] for e in events], ["stop", "text", "tone", "wait"])
            self.assertEqual(events[2], ("tone", 20, 262, 400))
        self.assertEqual(trace(drive_2s(-25))[0][3], -25)
        with self.assertRaises(ValueError):
            drive_2s(0)

    def test_busy_deadline_uses_elapsed_time(self):
        for extra, polls in [(0, 125), (5, 100)]:
            result = bytearray(4)
            events = trace(drive_2s(), busy_ticks=1000, clock_step=extra, reply=result)
            self.assertEqual(events.count(("wait", 20)), polls)
            self.assertEqual(events[-4:], [("stop", 0, 6, 0), ("text", "Drive deadline"),
                                           ("tone", 20, 262, 400), ("wait", 2000)])
            self.assertEqual(list(result), [73, 1, 0, 5])

    def test_last_brake_waits_for_both_motors_in_either_direction(self):
        for ports, mask in (("BC", 6), ("AD", 9), ("DA", 9)):
            for speed in (-15, 15):
                robot = Robot(ports)
                robot.drive(1, speed=speed)
                robot.drive(1, speed=-speed)
                robot.wait(0.001)
                events = trace(robot.compile(), mask=mask,
                               speeds=[(speed, 0), (0, -speed), (0, 0)])
                self.assertEqual(events, [
                    ("sync", 0, mask, speed, 0, 1000, 1), ("wait", 20),
                    ("sync", 0, mask, -speed, 0, 1000, 1), ("wait", 20), ("wait", 1),
                    ("speeds", speed, 0), ("wait", 20), ("speeds", 0, -speed),
                    ("wait", 20), ("speeds", 0, 0), ("stop", 0, mask, 0), ("wait", 800)
                ])

    def test_brake_deadline_uses_brick_time_and_always_releases(self):
        for extra, polls in ((0, 15), (5, 12)):
            events = trace(drive_2s(), speeds=repeat((0, -7)), busy_ticks=99, clock_step=extra)
            settling = events[events.index(("speeds", 0, -7)):]
            self.assertEqual(settling.count(("wait", 20)), polls)
            self.assertEqual(settling[-3:], [
                ("speeds", 0, -7), ("stop", 0, 6, 0), ("wait", 800)])
            self.assertEqual(events.count(("stop", 0, 6, 0)), 1)

    def test_lost_motor_even_when_busy_clears(self):
        for port, name in [(17, "B"), (18, "C")]:
            events = trace(drive_2s(), lost=port)
            self.assertEqual(events[2:4], [("stop", 0, 6, 0), ("text", f"Lost motor on {name}")])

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
