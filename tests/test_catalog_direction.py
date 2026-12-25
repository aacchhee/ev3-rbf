"""Exercise the direction of catalog moves offline, including reusable missions."""

from dataclasses import replace
from unittest import TestCase
from unittest.mock import patch

from examples.catalog import DEMOS
from models import PROFILES, robot_for
from motion import Drive
from outcomes import Result
from robot import brick_method
from tests.test_devices import simulate
from tests.test_models import moves
from tests.test_profiles import fixture, method_source, settings, snippet, types
from tests.test_robot import run_both


class CatalogDirection(TestCase):
    @patch("runner.time.sleep")
    def test_contact_retreat_live_and_saved(self, _sleep):
        cls = robot_for("cyberbot", gear_ratio=-1)
        lesson = snippet(cls, ["r.drive_until_touch(timeout=2)", "r.retreat_on_contact()"])
        events, _ = run_both(lesson, mask=6, busy_ticks=None, inputs={1: (16, [0, 100, 100])})
        self.assertEqual(moves(events), [(6, -20, 2000), (6, 15, 45)])

    def test_all_wheeled_profiles_and_missions(self):
        for alias, model in PROFILES.items():
            if model.configure().chassis not in ("differential", "steered pair"):
                continue
            pos, neg = [model.configure(gear_ratio=s, **settings(model)) for s in (1, -1)]
            for name in pos.api():
                with self.subTest(profile=alias, method=name):
                    lines = method_source(pos, name)
                    a, b = snippet(pos, lines), snippet(neg, lines)
                    # Inspect even branches the catalog's input samples don't take.
                    left = [d for d in a._actions if isinstance(d, Drive)]
                    right = [d for d in b._actions if isinstance(d, Drive)]
                    self.assertEqual(len(left), len(right))
                    for x, y in zip(left, right):
                        if name in ("drive", "motors") or len(x.ports) == 1:
                            self.assertEqual(x, y)
                        elif isinstance(x.speed, int):
                            self.assertEqual(replace(x, speed=-x.speed), y)
                        else:
                            self.assertNotEqual(x.speed, y.speed)
                    if name == "mission":
                        demo = DEMOS[model.lesson]
                        hw = dict(inputs=demo.inputs, buttons=demo.buttons, motor_types=types(model))
                    elif any(not isinstance(x.speed, int) and len(x.ports) == 2 for x in left):
                        hw = fixture(pos, name)
                    else:
                        continue
                    self.check_trace(a, b, hw)

    def check_trace(self, a, b, hw):
        first, status, _ = simulate(a, **hw)
        second, other, _ = simulate(b, **hw)
        self.assertEqual(status[-1], Result.DONE)
        self.assertEqual(status, other)
        def commands(events, sign):
            for event in events:
                if event[0] in ("step_sync", "sync"):
                    op, layer, mask, speed, *rest = event
                    yield (op, layer, mask, sign * speed, *rest)
                elif event[0] in ("step", "time"):
                    yield event
        self.assertEqual(list(commands(first, -1)), list(commands(second, 1)))

    def test_runtime_speed_steering_and_remapped_wheels(self):
        for key in range(1, 9):
            with self.subTest(key=key):
                pos, neg = [robot_for("track3r", gear_ratio=s, ports={"B": "D"}) for s in (1, -1)]
                a, b = [snippet(cls, ["r.remote_step()"]) for cls in (pos, neg)]
                self.check_trace(a, b, dict(inputs={4: (33, [key])}))

    def test_turns_seeking_and_steered_axle(self):
        cases = [
            ("sambot", "r.face_nearer()", {2: (30, [200]), 4: (30, [400])}),
            ("sambot", "r.face_nearer()", {2: (30, [400]), 4: (30, [200])}),
            ("snatch3r", "ok = r.seek()", {4: (33, [(12, 50), (0, 45), (0, 10)])}),
            ("formula-ev3", "r.race_step()", {4: (33, [1])}),
            ("formula-ev3", "r.race_step()", {4: (33, [8])}),
        ]
        for alias, line, inputs in cases:
            with self.subTest(profile=alias, inputs=inputs):
                a, b = [snippet(robot_for(alias, gear_ratio=s), [line]) for s in (1, -1)]
                self.assertTrue(moves(simulate(a, inputs=inputs)[0]))
                self.check_trace(a, b, dict(inputs=inputs))

    def test_raw_calls_stay_in_motor_coordinates(self):
        class Custom(robot_for("cyberbot", gear_ratio=-1)):
            @brick_method
            def raw(self):
                self.drive(0.4, speed=15)

        lesson = snippet(Custom, ["r.raw()", "r.back_away()", "r.drive(0.3, speed=-10)"])
        self.assertEqual(moves(simulate(lesson)[0]),
                         [(6, 15, 400), (6, 15, 60), (6, -10, 300)])
