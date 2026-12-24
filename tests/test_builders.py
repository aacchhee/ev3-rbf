"""Device-specific checks for new builder lessons and input-only encoders."""

from unittest import TestCase

import ev3_dc as ev

from examples import builders
from examples.__main__ import replay
from models import robot_for
from outcomes import Result
from rbf import Program
from robot import Robot
from tests.test_devices import simulate
from tests.test_models import moves
from tests.test_profiles import snippet


class Builders(TestCase):
    def test_reference_encoding(self):
        # Independently assembled tests/reference/Sketch.lms
        p = Program()
        heading, distance, column = p.local(4), p.local(4), p.local(2)
        p.emit(ev.opInput_ReadExt, 0, 3, 0, 1, ev.DATA_RAW, 2, heading, distance)
        p.emit(ev.opMove32_16, heading, column)
        p.emit(ev.opUI_Draw, ev.CLEAN)
        p.emit(ev.opUI_Draw, ev.UPDATE)
        p.emit(ev.opUI_Draw, ev.PIXEL, 1, 89, 64)
        p.emit(ev.opUI_Draw, ev.UPDATE)
        p.emit(ev.opUI_Draw, ev.LINE, 1, 0, 0, column, 127)
        p.emit(ev.opUI_Draw, ev.UPDATE)
        self.assertEqual(p.compile(), bytes.fromhex(
            "4C45474F4000000068000100000000001C000000000000000A0000009E000300"
            "011202404439404884018400840201815981408400840301000048817F84000A"))

    def test_sketch_passive_knobs_clipping_and_remap(self):
        cls = robot_for("sk3tchbot", ports={"B": "A", "C": "D"})
        from examples.profile import mission
        from robot import brick_lesson
        sketch = brick_lesson(mission, robot=cls)()
        events, status, data = simulate(sketch, counts=lambda i, t: t if i == 0 else -t)
        self.assertFalse(sketch.motor_mask)
        self.assertEqual(status[-1], Result.DONE)
        self.assertFalse(any(e[0] in ("step", "time", "reset", "stop", "sync") for e in events))
        self.assertIn(("line", 89, 64, 114, 89), events)
        self.assertEqual(data.rows[-1][1:], (177, 127))
        self.assertNotIn("motor", cls.api())
        self.assertIn("motor_angle", cls.api())
        for line in ('r.reset_motor_angle("A")', 'r.motor_to("B", 45)', 'r.stop_all()'):
            with self.assertRaises(ValueError):
                snippet(cls, [line])

    def test_bad_screen_points_rejected_before_narrowing_and_motion(self):
        for line in ("r.pixel(0, 128)", "r.line(0, 0, 178, 0)"):
            with self.assertRaises(ValueError):
                snippet(Robot, [line])
        lesson = snippet(Robot, ["x = -1", "r.pixel(x, 1)", "r.drive(1)"])
        events, status, _ = simulate(lesson)
        self.assertEqual(status[-1], Result.SCREEN)
        self.assertFalse(moves(events))

    def test_beacon_turn_sign_missing_signal_and_contact_interlock(self):
        for values, touch, steering, grab in (
            ([(-25, 60), (0, 10)], 0, [-80], True),
            ([(15, 20), (1, 10)], 100, [60], False),
            ([(0, -2147483648)], 0, [], False),
            ([(0, 70)]*6, 0, [0]*6, False),
            ([(0, 30), (0, -2147483648)], 0, [0], False),
        ):
            events, status, _ = simulate(builders.fetch(), buttons=[2],
                                         inputs={4: (33, values), 1: (16, [touch])})
            self.assertEqual(status[-1], Result.DONE)
            self.assertEqual([e[4] for e in events if e[0] == "sync"], steering)
            self.assertEqual(any(m[0] == 1 for m in moves(events)), grab)
        for invalid in ((26, 50), (-26, 0), (1, 101), (0, -2)):
            events, status, _ = simulate(builders.fetch(), buttons=[2], inputs={4: (33, [invalid]*10)})
            self.assertEqual(status[2:], [4, Result.INVALID_SAMPLE])
            self.assertFalse(moves(events))

    def test_steering_and_mechanism_interlocks(self):
        steps = moves(replay("formula-ev3").events)
        self.assertEqual([s[1] for s in steps if s[0] == 1], [15, -15, -15, 15])
        self.assertFalse(moves(simulate(builders.decorate(), buttons=[0])[0]))
        wave = moves(replay("egg-decorator").events)
        self.assertEqual([s[1] for s in wave if s[0] == 4], [10, -10, 10, -10])
        events, status, _ = simulate(builders.decorate(), buttons=[2], lost=18)
        self.assertEqual(status[2:], [3, Result.LOST_MOTOR])
        self.assertEqual(len(moves(events)), 3)
        self.assertIn(("stop", 0, 7, 0), events)
        for contact, axes in (([100], []), ([0, 100], [2, 2]), ([0, 0], [2, 2, 4, 4])):
            events, _, _ = simulate(builders.walk(), inputs={1: (16, contact), 4: (33, [5])})
            self.assertEqual([m[0] for m in moves(events)], axes)
