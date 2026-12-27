"""Regression cases for the sensor-loop follow-up to PR #23. Offline only."""

from hashlib import sha256
from unittest import TestCase

from examples.catalog import DEMOS
from robot import Robot, brick_lesson, brick_method, command


class WaitAdvice(TestCase):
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
        # All 142 images at the reviewed commit 39e9aea, including motor loops. 136 of them are still the same.
        # DroidBot Jr, I'm Possible Too and NXTBot have new lessons. MR. B3AM, ROBODOZ3R and WACK3M turn by other angles.
        self.assertEqual(digest.hexdigest(), "e798bb55fe3b7e15a56d64eb1b51e81aac132ee3536ffab4f08ae09257b89b70")
        # key 4 in dinosaur can just display a prompt. A new key 9 in
        # the remaining three can just change the LED. These really can poll.
        self.assertEqual(warned, ["dinosaur", "droid", "tracker", "web"])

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
