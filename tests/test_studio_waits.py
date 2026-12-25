"""Regression cases for the sensor-loop follow-up to PR #23. Offline only."""

from unittest import TestCase

from outcomes import Result
from robot import brick_lesson
from studio import Lesson, from_python
from studio.api import respond
from tests.test_devices import simulate


FAST = """while not robot.pressed(1):
    level = robot.reflection(3)
robot.beep(523, .1)
"""


class WaitAdvice(TestCase):
    def test_review_replay_and_localized_advice(self):
        lesson = Lesson(from_python(FAST))
        original = lesson.compile()
        for lang, words in (("en", "Add a wait"), ("de", "Warte"), ("nb", "vent"), ("ru", "ожид")):
            with self.subTest(lang=lang):
                check = respond(dict(method="check", lang=lang, source=FAST))
                self.assertIsNone(check["issue"])
                self.assertTrue(check.get("warnings"))
                tip, = check["warnings"]
                self.assertIn(words.lower(), tip.lower())
                self.assertIn("0.1" if lang == "en" else "0,1", tip)
                preview = respond(dict(method="compile", lang=lang, program=lesson.program))
                self.assertIn(tip, preview["steps"][0])
                self.assertEqual(preview["warnings"], [tip])
                self.assertEqual(preview["untilLimit"], 500)
                self.assertEqual(lesson.compile(), original)
                run = lesson.simulate({"touch1": [[5, 1]]}, seconds=60, lang=lang)
                self.assertEqual(run["seconds"], 5.1)
                self.assertEqual(run["warnings"], [tip])
                for seconds in (1, 12):
                    out = respond(dict(method="simulate", source=FAST, lang=lang, seconds=seconds))
                    self.assertEqual(out["warnings"], [tip])
                    if seconds == 12:
                        self.assertEqual((out["error"], out["limit"]), ("untilFault", 500))
                    else:
                        self.assertFalse(out["complete"])

    def test_conditional_nested_and_zero_waits(self):
        for body, warn in (
            ("level = robot.reflection(3)", True),
            ("robot.wait(.1)", False),
            ("if robot.pressed(2):\n        robot.wait(.1)", True),
            ("if robot.pressed(2):\n        robot.wait(.1)\n    else:\n        robot.wait(.2)", False),
            ("if robot.pressed(2):\n        robot.led('red')\n    robot.wait(.1)", False),
            ("for _ in range(2):\n        robot.wait(.1)", False),
            ("while not robot.pressed(2):\n        robot.wait(.1)", True),
            ("robot.wait(0)", True),
        ):
            with self.subTest(body=body):
                source = "while not robot.pressed(1):\n    "+body
                out = respond(dict(method="check", source=source))
                self.assertIsNone(out["issue"])
                self.assertEqual(bool(out.get("warnings")), warn)
        for src in ("n = 0\nwhile n < 10:\n    n += 1", "level = robot.reflection(3)"):
            self.assertFalse(respond(dict(method="check", source=src)).get("warnings"))

    def test_library_preview_accounts_for_continue(self):
        @brick_lesson
        def alert(r):
            while not r.pressed(1):
                if r.pressed(2):
                    continue
                r.wait(.1)
            while not r.pressed(1):
                r.wait(.1)
        steps = alert().steps()
        self.assertIn("Add a wait", steps[0])
        self.assertEqual(sum("Add a wait" in s for s in steps), 1)


class NonMotorLoops(TestCase):
    def test_led_beep_and_counter_keep_the_full_wait(self):
        for action in ("n += 1", "robot.led('red')", "robot.beep(440,.05)"):
            with self.subTest(action=action):
                source = f"n = 0\nwhile not robot.pressed(1):\n    {action}\n    robot.wait(.1)"
                lesson = Lesson(from_python(source))
                preview = respond(dict(method="compile", source=source))
                self.assertEqual(preview["untilLimits"], [{"step": 2, "limit": 500}])
                self.assertFalse(preview.get("warnings"))
                self.assertTrue(lesson.simulate({"touch1":[[20, 1]]}, seconds=60)["complete"])
                _, status, _ = simulate(lesson.robot(), samples=[0]*500 + [100])
                self.assertEqual(status[-1], Result.DONE)
                _, status, _ = simulate(lesson.robot(), samples=[0]*501)
                self.assertEqual(status[-1], Result.LOOP_LIMIT)

    def test_motor_arms_remain_short_and_pure_helpers_get_500(self):
        for action, expected in (("robot.led('red')", 500),
                                 ("robot.motor_start_at('A', 10)", 100),
                                 ("robot.broadcast('go')", 100),
                                 ("robot.call('unproven', 1)", 100)):
            with self.subTest(action=action):
                src = f"""with robot.start():
    while not robot.pressed(1):
        robot.call('indicator', 10)
        robot.wait(.01)
def indicator(n):
    if robot.pressed(2):
        {action}
    else:
        n += 1
"""
                result = respond(dict(method="simulate", source=src, seconds=6))
                self.assertEqual((result["error"], result["limit"]), ("untilFault", expected))
