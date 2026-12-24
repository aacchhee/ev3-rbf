"""EV3Lessons Enterprise and Discovery. Use python -m examples community for wiring."""

from models import Discovery, Enterprise
from robot import brick_lesson


def out_and_back(robot):
    """The bare chassis needs only B and C. Travel is in wheel rotations."""
    robot.drive(rotations=0.5, speed=20)
    robot.wait(0.3)
    robot.drive(rotations=0.5, speed=-20)


enterprise = brick_lesson(out_and_back, robot=Enterprise)
discovery = brick_lesson(out_and_back, robot=Discovery)


@brick_lesson(robot=Enterprise)
def enterprise_range(robot):
    """Infrared proximity is relative. A low value indicates a nearby object."""
    for _ in range(8):
        proximity = robot.proximity(4)
        robot.log(proximity)
        if proximity <= 25:
            robot.show("Object near", proximity)
            break
        robot.drive(0.2, speed=15)


@brick_lesson(robot=Discovery)
def discovery_range(robot):
    """Stop on no echo as well as on a nearby object."""
    for _ in range(8):
        mm = robot.distance_mm(4)
        robot.log(mm)
        if mm == 2550:
            robot.show("No echo")
            break
        if mm <= 200:
            robot.show("Distance in mm", mm)
            break
        robot.drive(0.2, speed=15)


def follow_stripe(robot):
    """Assume a broad dark stripe, with one sensor near each edge."""
    for _ in range(8):
        left = robot.reflection(1)
        right = robot.reflection(3)
        if min(left, right) >= 70 or max(left, right) <= 20:
            # Log the reason for the last sample without requesting zero-speed motion.
            speed = 0
            steering = 0
        else:
            speed = 20
            steering = max(-60, min(60, 2 * (right - left)))
        robot.log(left, right, speed, steering)
        if speed == 0:
            robot.show("Check stripe", left, right)
            break
        robot.drive(0.15, speed=speed, turn=steering)


enterprise_dual = brick_lesson(follow_stripe, robot=Enterprise.configure(left_color=1, right_color=3))
discovery_dual = brick_lesson(follow_stripe, robot=Discovery.configure(left_color=1, right_color=3))
