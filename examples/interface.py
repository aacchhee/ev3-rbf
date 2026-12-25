"""Brick controls. The visual sound and guitar exercises deliberately stay silent."""

from robot import brick_lesson
from robotsquare import El3ctricGuitar


@brick_lesson
def welcome(robot):
    robot.show("Hello EV3!", font=2)
    robot.wait(2)


@brick_lesson
def hello(robot):
    robot.show("Hello World!")
    robot.wait(2)


@brick_lesson
def instruments(robot):
    """Two color sensors on 1 and 3, gyro on 2."""
    for _ in range(8):
        heading = robot.angle(2)
        left = robot.reflection(1)
        right = robot.reflection(3)
        robot.log(heading, left, right)
        robot.show("Angle / L / R", heading, left, right)
        if left < 10 or right < 10:
            robot.led("red")
        elif heading == 0:
            robot.led("green")
        else:
            robot.led("off")
        robot.wait(0.3)
    robot.led("off")


@brick_lesson
def fonts(robot):
    robot.show("Normal 0123456789", font=0)
    robot.wait(1)
    robot.show("Small 0123456789", font=1)
    robot.wait(1)
    robot.show("0123456789", font=2)
    robot.wait(1)
    robot.show("Tiny 0123456789", font=3)
    robot.wait(1)


@brick_lesson
def leds(robot):
    """Traffic lights, flash and pulse are available on the stock paired LED."""
    for _ in range(3):
        robot.led("green")
        robot.wait(0.5)
        robot.led("orange")
        robot.wait(0.5)
        robot.led("red")
        robot.wait(0.5)
    robot.led("red_flash")
    robot.wait(1)
    robot.led("green_flash")
    robot.wait(1)
    robot.led("orange_pulse")
    robot.wait(2)
    robot.led("off")


@brick_lesson(max_iterations=24)
def menu(robot):
    """Up and Down select a mission. Enter runs one and returns."""
    selection = 0
    held = 0
    ticks = 0
    while ticks < 24:
        ticks += 1
        up = robot.button(1)
        down = robot.button(3)
        enter = robot.button(2)
        if not held:
            if up:
                selection = (selection - 1) % 3
            elif down:
                selection = (selection + 1) % 3
            elif enter:
                robot.led("green")
                if selection == 0:
                    white = robot.reflection(3)
                    robot.show("White point", white)
                elif selection == 1:
                    hit = robot.pressed(1)
                    robot.show("Touch", hit)
                else:
                    robot.show("Mission complete")
                robot.wait(1)
                robot.led("off")
                break
        held = up + down + enter
        if selection == 0:
            robot.show("1. Calibrate")
        elif selection == 1:
            robot.show("2. Touch")
        else:
            robot.show("3. Mission")
        robot.wait(0.25)


@brick_lesson
def signals(robot):
    """Visual timing exercise for the sound demo. No audio files or speech."""
    robot.show("Message")
    robot.led("green")
    robot.wait(1)
    robot.show("Alert")
    robot.led("orange_flash")
    robot.wait(1)
    robot.show("Busy")
    robot.led("red_pulse")
    robot.wait(1)
    robot.show("Ready")
    robot.led("off")
    robot.wait(1)


@brick_lesson(robot=El3ctricGuitar)
def guitar(robot):
    """Silent fret indicator. Read proximity, light the LED on a touch and save the gesture."""
    for _ in range(10):
        position = robot.proximity(4)
        hit = robot.pressed(1)
        zone = min(11, position * 12 // 100)
        robot.log(position, hit, zone)
        if hit:
            robot.led("green")
            robot.show("Fret", zone)
        else:
            robot.led("off")
        robot.wait(0.1)
    robot.led("off")
