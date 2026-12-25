"""Education set 45544. Manually index mechanisms before any future bench work."""

from models import ColorSorter, DrivingBase, GyroBoy, Puppy, RobotArmH25
from robot import brick_lesson


@brick_lesson(robot=DrivingBase)
def driving_base(robot):
    """Use the two wheel motors alone. Measure the actual wheel track before use."""
    robot.drive_straight(0.2, speed=20)
    robot.drive_turn(90, 0, speed=15)
    robot.drive_straight(0.1, speed=20)


@brick_lesson(robot=ColorSorter)
def color_sorter(robot):
    """One piece per run. The feeder must already be at its loading position."""
    home = robot.pressed(1)
    shade = robot.color(3)
    slot = (0, 0, 1, 2, 3, 4, 0, 0)[shade]
    robot.log(home, shade, slot)
    if not home:
        robot.show("Check belt home")
    elif slot == 0:
        robot.show("Unknown piece")
    elif not robot.button(2):
        robot.show("Enter to sort")
    else:
        if slot == 1:
            robot.sort_bin(1)
        elif slot == 2:
            robot.sort_bin(2)
        elif slot == 3:
            robot.sort_bin(3)
        else:
            robot.sort_bin(4)
        if robot.pressed(1):
            robot.show("Sorted", slot)
        else:
            robot.show("Belt off home")
    robot.wait(1)


@brick_lesson(robot=Puppy, max_iterations=10)
def puppy(robot):
    """One gesture per touch or new color. Start lying down with the head raised."""
    last_touch = 0
    last_color = 0
    tick = 0
    while tick < 10:
        tick += 1
        pet = robot.pressed(1)
        treat = robot.color(4)
        robot.log(pet, treat)
        if pet and not last_touch:
            robot.show("Hello!")
            robot.led("green")
            robot.stretch()
        elif treat > 1 and treat != last_color:
            robot.show("Snack", treat)
            robot.led("orange")
            robot.nod()
        else:
            robot.wait(0.2)
        last_touch = pet
        last_color = treat
    robot.led("off")
    robot.show("Asleep")


@brick_lesson(robot=RobotArmH25)
def robot_arm(robot):
    """One empty pick-and-return cycle from the left or right of center."""
    home = robot.pressed(1)
    light = robot.reflection(3)
    left = robot.button(5)
    right = robot.button(4)
    robot.log(home, light, left, right)
    if not home or light < 32:
        robot.show("Check arm home")
    elif left == right:
        robot.show("Choose left or right")
    else:
        if left:
            robot.swivel(160)
        else:
            robot.swivel(40)
        robot.elbow(-40)
        robot.grasp()
        robot.elbow(40)
        if robot.reflection(3) >= 32:
            if left:
                robot.swivel(-60)
            else:
                robot.swivel(60)
            robot.elbow(-40)
            robot.open_grip()
            robot.elbow(40)
            if robot.reflection(3) >= 32:
                robot.swivel(-100)
                if robot.pressed(1):
                    robot.show("Returned")
                else:
                    robot.show("Check base")
            else:
                robot.show("Check elbow")
        else:
            robot.show("Check elbow")
    robot.wait(1)


@brick_lesson(robot=GyroBoy, max_iterations=12)
def gyro_boy(robot):
    """Log rate and requests. Only a separate PC model consumes the commands."""
    tick = 0
    while tick < 12:
        tick += 1
        rate = robot.gyro_rate(2)
        color = robot.color(1)
        mm = robot.distance_mm(4)
        if color == 5 or mm == 2550:
            key = 0
            robot.led("red")
        elif mm < 250:
            key = 8
            robot.obstacle()
        else:
            key = (0, 0, 6, 5, 7, 0, 8, 0)[color]
            robot.led("green")
        robot.log(rate, color, mm, key)
        robot.wait(0.5)
    robot.led("off")
