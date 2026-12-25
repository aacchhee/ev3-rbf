"""Regression cases for the sensor-loop follow-up to PR #23. Offline only."""

from hashlib import sha256
from textwrap import indent
from unittest import TestCase

from examples.catalog import DEMOS
from outcomes import Result
from robot import Robot, brick_lesson, brick_method, command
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


class TimedRobot(Robot):
    @command
    def flick(self):
        self.motor("A", degrees=45)

    @brick_method
    def respond(self):
        if self.pressed(2):
            self.flick()
        else:
            self.beep()


class RoundTiming(TestCase):
    def test_catalogue_advice_and_images(self):
        digest = sha256()
        warned = []
        for name, demo in sorted(DEMOS.items()):
            lesson = demo.lesson()
            digest.update(name.encode() + b"\0" + sha256(lesson.compile()).digest())
            warned.extend(name for step in lesson.steps() if "Add a wait" in step)
        # All 142 images at the reviewed commit 39e9aea, including motor loops.
        self.assertEqual(digest.hexdigest(), "0102834df9bdedb88ecd3762cc32c7a095c04c7edc98563460c9dbc727105f28")
        # key 4 in dinosaur can just display a prompt. A new key 9 in
        # the remaining three can just change the LED. These really can poll.
        self.assertEqual(warned, ["dinosaur", "droid", "tracker", "web"])

    def test_blocking_actions_and_fast_paths_agree_across_studio(self):
        for body, limit, warn in (
            ("robot.move('forward', .5, 'seconds')", 100, False),
            ("robot.motor('A', 'clockwise', .1, 'rotations')", 100, False),
            ("robot.motor_at('A', 45, 'degrees', 15)", 100, False),
            ("robot.drive(.25, speed=20)", 100, False),
            ("robot.drive(degrees=90, speed=20)", 100, False),
            ("robot.steer(50, 1, 'rotations')", 100, False),
            ("robot.tank(.25, 'seconds', 10, 20)", 100, False),
            ("robot.beep(440, .5)", 500, False),
            ("robot.note(69, .1)", 500, False),
            ("robot.sound('click')", 500, False),
            ("if robot.pressed(2):\n    robot.beep(440, .5)\nelse:\n    robot.wait(.1)", 500, False),
            ("if robot.pressed(2):\n    robot.beep(440, .5)", 500, True),
            ("for _ in range(1):\n    robot.move('forward', .5, 'seconds')", 100, False),
            ("if robot.pressed(3):\n    robot.move('forward', .5, 'seconds')\n"
             "while not robot.pressed(2):\n    robot.beep(440, .1)", 100, True),
            ("level = robot.reflection(3)", 500, True),
        ):
            with self.subTest(body=body):
                source = "while not robot.pressed(1):\n" + indent(body, "    ")
                program = from_python(source)
                preview = respond(dict(method="compile", program=program))
                self.assertEqual(preview["untilLimits"][0]["limit"], limit)
                for method in ("check", "simulate"):
                    result = respond(dict(method=method, source=source, seconds=1))
                    self.assertEqual(result.get("warnings", []), preview["warnings"])
                self.assertEqual("Add a wait" in preview["steps"][0], warn)
                self.assertEqual(bool(preview["warnings"]), warn)

    def test_classroom_actions_and_nested_calls(self):
        for body, warn in (
            ("robot.image_for('smile', .2)", False),
            ("robot.start_beep(440)", True),
            ("robot.start_sound('click')", True),
            ("robot.start_tank(10, 10)", True),
            ("robot.wait(0)", True),
            ("robot.wait(robot.reflection(3))", True),
            ("robot.move('forward', robot.reflection(3), 'seconds')", True),
            ("robot.beep(440, duration)", False),
            ("duration = 0\nrobot.wait(duration)", True),
            ("if robot.pressed(2):\n    robot.beep(440, .1)", True),
            ("if robot.pressed(2):\n    robot.sound('click')\nelse:\n    robot.wait(.2)", False),
        ):
            with self.subTest(body=body):
                source = """with robot.start():
    while not robot.pressed(1):
        robot.call('outer', .1)
def outer(t):
    robot.call('inner', t)
def inner(duration):
""" + indent(body, "    ")
                for method in ("check", "simulate"):
                    result = respond(dict(method=method, source=source, seconds=1, inputs={"reflection3": 1}))
                    self.assertIsNone(result.get("issue"))
                    self.assertEqual(bool(result.get("warnings")), warn)

    def test_recorded_commands_and_continue(self):
        @brick_lesson(robot=TimedRobot, max_iterations=500)
        def lesson(r):
            while not r.pressed():
                r.respond()
            while not r.pressed():
                if r.pressed(2):
                    continue
                r.beep(440)
        robot = lesson()
        self.assertEqual(list(robot._loop_limits().values()), [100, 500])
        self.assertEqual(["Add a wait" in robot.steps()[step-1]
                          for step in robot._loop_limits()], [False, True])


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
