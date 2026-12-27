"""Bounded bonus-model exercises. Use empty, manually centered mechanisms."""

from robot import brick_lesson
from robotsquare import Bobb3e, Ev3meg, Kraz3, MrB3am, Plott3r, Rac3r, Robodoz3r, Sh3llGame, Wack3m


@brick_lesson(robot=Rac3r)
def rac3r(robot):
    key = robot.remote(4)
    robot.log(key)
    if key == 1:
        robot.steer(10)
        robot.drive(0.2, speed=15)
        robot.steer(-10)
    elif key == 3:
        robot.steer(-10)
        robot.drive(0.2, speed=15)
        robot.steer(10)
    elif key == 5:
        robot.drive(0.2, speed=15)
    elif key == 8:
        robot.drive(0.2, speed=-15)


def tool_carrier(robot):
    key = robot.remote(4)
    robot.log(key)
    if key == 9:
        robot.try_tool()
    elif key == 5:
        robot.drive(0.2, speed=15)
    elif key == 8:
        robot.drive(0.2, speed=-15)


robodoz3r = brick_lesson(tool_carrier, robot=Robodoz3r)
bobb3e = brick_lesson(tool_carrier, robot=Bobb3e)


@brick_lesson(robot=Ev3meg)
def ev3meg(robot):
    for _ in range(8):
        light = robot.reflection(3)
        proximity = robot.proximity(4)
        turn = max(-60, min(60, 2 * (45 - light)))
        robot.log(light, proximity, turn)
        if proximity <= 25:
            robot.show("Obstacle", proximity)
            break
        robot.drive(0.15, speed=15, turn=turn)


@brick_lesson(robot=Kraz3)
def kraz3(robot):
    hit = robot.pressed(1)
    shade = robot.color(3)
    key = robot.remote(4)
    robot.log(hit, shade, key)
    if hit or shade == 5:
        robot.led("red")
        robot.show("Stopped")
    elif key == 9:
        robot.wag()
    elif key == 5:
        robot.drive(0.2, speed=15)


@brick_lesson(robot=MrB3am, max_iterations=17)
def mr_b3am(robot):
    """Feed a bright beam hole by hole past the sensor. The count is close to its holes."""
    count = 0
    while count < 17:  # The longest beam has 15 holes.
        light = robot.reflection(3)
        robot.log(light, count)
        if light < 40:
            robot.show("Feed steps", count)
            break
        if not robot.button(2):
            robot.show("Paused", count)
            break
        robot.feed()
        count += 1
    if count == 17:
        robot.show("Check feed")


@brick_lesson(robot=Plott3r)
def plott3r(robot):
    if robot.button(2):
        robot.test_axes()
        robot.show("Axes checked")
    else:
        robot.show("Remove pen")


@brick_lesson(robot=Wack3m)
def wack3m(robot):
    """Use an empty target bank with every crank back at its stop.

    A simulated touch after the stroke counts as a hit.
    """
    proximity = robot.proximity(4)
    held = robot.pressed(1)
    robot.log(proximity, held)
    if proximity <= 25 or held:
        robot.show("Clear targets")
    elif robot.button(2):
        robot.paddle(2)
        if robot.pressed(1):
            robot.show("Hit")
        else:
            robot.show("Miss")


@brick_lesson(robot=Sh3llGame)
def sh3ll_game(robot):
    """Track a virtual ball starting at the left. Try a pair of empty swaps."""
    if robot.button(2):
        position = 1
        robot.log(position)
        robot.swap_left()
        position = 2
        robot.log(position)
        robot.swap_right()
        position = 3
        robot.log(position)
        robot.wait(0.3)
        if robot.button(4):
            robot.show("Found", position)
        else:
            robot.show("Right", position)
    else:
        robot.show("Start on left")
