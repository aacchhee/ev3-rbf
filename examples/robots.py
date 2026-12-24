"""Bounded robot adaptations. One command finishes before the next sensor poll."""

from models import Ev3rstorm, Gripp3r, R3ptar, Spik3r, Track3r
from robot import brick_lesson, command


class Hammer(Track3r):
    @command
    def engage(self):
        self.hammer()


class BallArm(Track3r):
    @command
    def engage(self):
        self.motor("A", rotations=3, speed=25)


class Claw(Track3r):
    @command
    def engage(self):
        self.motor("A", degrees=75, speed=-20)

    @command
    def release(self):
        self.motor("A", degrees=75, speed=20)


class Spinner(Track3r):
    @command
    def engage(self):
        self.held()

    @command
    def held(self):
        self.motor("A", seconds=0.2, speed=15)


def tracks(robot):
    """Build this lesson for different machines by selecting the class below."""
    previous = 0
    ticks = 0
    while ticks < 10:
        ticks += 1
        key = robot.remote(4)
        robot.log(key)
        if previous == 9 and key != 9:
            robot.release()
        if key == 9:
            if previous != 9:
                robot.engage()
            else:
                robot.held()
        elif 0 < key and key <= 8:
            # IR codes 1..4 use one track, 5..8 use both tracks.
            speed = (0, 25, -25, 25, -25, 25, 25, 25, -25)[key]
            turn = (0, -100, -100, 100, 100, 0, -200, 200, 0)[key]
            robot.drive(0.2, speed=speed, turn=turn)
        else:
            robot.wait(0.1)
        previous = key
    robot.led("off")


tracker = brick_lesson(tracks, robot=Track3r, max_iterations=10)
claw = brick_lesson(tracks, robot=Claw, max_iterations=10)
spinner = brick_lesson(tracks, robot=Spinner, max_iterations=10)
hammer = brick_lesson(tracks, robot=Hammer, max_iterations=10)
ball = brick_lesson(tracks, robot=BallArm, max_iterations=10)
droid = brick_lesson(tracks, robot=Track3r, motors="CB", max_iterations=10)


@brick_lesson(max_iterations=12)
def explore(robot):
    """Slow down near an object. Alternate turn direction on successive impacts."""
    ticks = 0
    turn = 200
    while ticks < 12:
        ticks += 1
        if robot.button(2):
            break
        hit = robot.pressed(1)
        distance = robot.proximity(4)
        robot.log(hit, distance)
        if hit:
            robot.led("red")
            robot.drive(1.5, speed=-20)
            robot.drive(0.4, speed=20, turn=turn)
            turn = -turn
        elif distance > 60:
            robot.led("green")
            robot.drive(0.2, speed=35)
        else:
            robot.led("orange")
            robot.drive(0.2, speed=15)
    robot.led("off")


@brick_lesson(max_iterations=10)
def explorer_remote(robot):
    ticks = 0
    while ticks < 10:
        ticks += 1
        if robot.button(2):
            break
        key = robot.remote(4)
        hit = robot.pressed(1)
        robot.log(key, hit)
        if hit:
            robot.led("red")
            robot.show("Bumper")
            robot.drive(0.5, speed=-20)
        elif 0 < key and key <= 8:
            robot.led("green")
            speed = (0, 25, -25, 25, -25, 25, 25, 25, -25)[key]
            turn = (0, -100, -100, 100, 100, 0, -200, 200, 0)[key]
            robot.drive(0.2, speed=speed, turn=turn)
        else:
            robot.led("off")
            robot.wait(0.1)
    robot.led("off")


@brick_lesson(robot=Gripp3r, max_iterations=10)
def gripper(robot):
    """Channel 4 controls the claw. A fresh touch closes it by one increment."""
    ticks = 0
    previous = 0
    while ticks < 10:
        ticks += 1
        key, ch2, ch3, claw = robot.remote_channels(4)
        hit = robot.pressed(1)
        robot.log(key, claw, hit)
        if claw == 2:
            robot.open_claw()
        elif claw == 1 or (hit and not previous):
            robot.close_claw()
        elif 0 < key and key <= 8:
            speed = (0, 25, -25, 25, -25, 25, 25, 25, -25)[key]
            turn = (0, -100, -100, 100, 100, 0, -200, 200, 0)[key]
            robot.drive(0.2, speed=speed, turn=turn)
        else:
            robot.wait(0.1)
        previous = hit


@brick_lesson(robot=Ev3rstorm, max_iterations=10)
def storm(robot):
    """Channel 2 selects the direction of the attachment. Touch ends the lesson."""
    robot.show("   (o)   (o)   ")
    ticks = 0
    previous = 0
    while ticks < 10:
        ticks += 1
        if robot.pressed(1):
            break
        key, tool, ch3, ch4 = robot.remote_channels(4)
        robot.log(key, tool)
        if tool != previous and (tool == 1 or tool == 3):
            robot.cycle_tool(-1)
        elif tool != previous and (tool == 2 or tool == 4):
            robot.cycle_tool(1)
        elif 0 < key and key <= 8:
            speed = (0, 25, -25, 25, -25, 25, 25, 25, -25)[key]
            turn = (0, -100, -100, 100, 100, 0, -200, 200, 0)[key]
            if speed > 0:
                robot.led("green")
            else:
                robot.led("red")
            robot.drive(0.2, speed=speed, turn=turn)
        else:
            robot.led("off")
            robot.wait(0.1)
        previous = tool
    robot.led("off")


@brick_lesson(max_iterations=10)
def dinosaur(robot):
    """Change gait speed by color. The beacon opens the jaw, release closes it."""
    ticks = 0
    speed = 20
    previous = 0
    while ticks < 10:
        ticks += 1
        shade = robot.color(3)
        key = robot.remote(4)
        if shade == 5:
            speed = 30
        elif shade == 3:
            speed = 20
        elif shade == 6:
            speed = 10
        robot.log(key, shade, speed)
        if previous == 9 and key != 9:
            robot.motor("A", degrees=45, speed=-15)
        if key == 9 and previous != 9:
            robot.motor("A", degrees=45, speed=15)
            robot.show("Roar!")
        elif key == 5:
            robot.drive(0.2, speed=speed)
        elif key == 8:
            robot.drive(0.2, speed=-speed)
        elif key == 1 or key == 3:
            turn = (0, 200, 0, -200)[key]
            robot.drive(0.2, speed=speed, turn=turn)
        elif key == 4:
            robot.show("Check leg switch")
            if robot.pressed(1):
                robot.show("Leg index")
        else:
            robot.wait(0.1)
        previous = key


@brick_lesson(robot=R3ptar, max_iterations=8)
def snake(robot):
    """One IR sensor alternates proximity and remote modes. No concurrent actions."""
    ticks = 0
    near = 0
    while ticks < 8:
        ticks += 1
        distance = robot.proximity(4)
        key = robot.remote(4)
        robot.log(distance, key)
        if distance < 30:
            if not near:
                robot.show("Strike")
                robot.strike()
            near = 1
        else:
            near = 0
            if key == 1 or key == 5 or key == 6:
                robot.slither(20)
            elif key == 2 or key == 7 or key == 8:
                robot.slither(-20)
            if key == 3 or key == 5 or key == 7:
                robot.steer(15)
            elif key == 4 or key == 6 or key == 8:
                robot.steer(-15)
        robot.wait(0.1)


@brick_lesson(robot=Spik3r, max_iterations=10)
def scorpion(robot):
    ticks = 0
    last = 0
    while ticks < 10:
        ticks += 1
        hit = robot.pressed(1)
        key = robot.remote(4)
        robot.log(hit, key)
        if hit:
            robot.snap()
        if key == 5:
            robot.crawl(30)
        elif key == 3:
            robot.crawl(-30)
        elif key == 9 and last != 9:
            robot.tail()
        else:
            robot.wait(0.1)
        last = key
