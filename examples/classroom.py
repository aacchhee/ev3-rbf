"""Short EV3 lessons. Run their offline scenarios with python -m examples NAME."""

from math import atan2, degrees, hypot

from models import MindCub3r
from robot import Robot, brick_lesson
from vehicle import TwoWheelVehicle


@brick_lesson
def color(robot):
    """Identify the color on port 3. The display replaces speech."""
    for _ in range(4):
        shade = robot.color(3)
        robot.log(shade)
        if shade == 0:
            robot.show("No color")
        elif shade == 1:
            robot.show("Black")
        elif shade == 2:
            robot.show("Blue")
        elif shade == 3:
            robot.show("Green")
        elif shade == 4:
            robot.show("Yellow")
        elif shade == 5:
            robot.show("Red")
        elif shade == 6:
            robot.show("White")
        else:
            robot.show("Brown")
        robot.wait(2)


@brick_lesson
def square(robot):
    """Four timed sides. A half motor rotation only approximates a right angle."""
    for _ in range(4):
        robot.drive(3, speed=50)
        robot.drive(rotations=0.5, speed=5, turn=200)


@brick_lesson(max_iterations=16)
def square_gyro(robot):
    """Check progress relative to the beginning of each turn, including overshoot."""
    for _ in range(4):
        robot.drive(3, speed=30)
        start = robot.angle(2)
        heading = start
        while abs(heading - start) < 90:
            robot.drive(0.2, speed=12, turn=200)
            heading = robot.angle(2)
            robot.log(start, heading)


@brick_lesson
def touch(robot):
    """Approach in short increments. Only reverse if the bumper is pressed."""
    for _ in range(12):
        hit = robot.pressed(1)
        robot.log(hit)
        if hit:
            robot.drive(2, speed=-10)
            break
        robot.drive(0.15, speed=10)


@brick_lesson
def ultrasonic(robot):
    """Stop within 35 mm, lower A, pull the cuboid, raise A and reverse."""
    for _ in range(10):
        mm = robot.distance_mm(4)
        robot.log(mm)
        if mm == 2550:
            robot.show("No echo")
            break
        if mm <= 35:
            robot.motor("A", degrees=90, speed=-10)
            robot.drive(2, speed=-20)
            robot.motor("A", degrees=90, speed=10)
            robot.drive(2, speed=-20)
            break
        robot.drive(0.1, speed=10)


@brick_lesson
def distance_motor(robot):
    """Stock EV3 equivalent of the BrickPi3 distance switch, using input 1."""
    for _ in range(6):
        mm = robot.distance_mm(1)
        robot.log(mm)
        if mm == 2550:
            break
        if mm < 500:
            robot.motor("A", seconds=0.2, speed=30)
        else:
            robot.motor("A", seconds=0.2, speed=-30)


@brick_lesson
def touch_led(robot):
    for _ in range(10):
        hit = robot.pressed(1)
        robot.log(hit)
        if hit:
            robot.led("green")
        else:
            robot.led("red")
        robot.wait(0.1)
    robot.led("off")


@brick_lesson
def one_motor(robot):
    robot.motor("A", rotations=5, speed=75)


@brick_lesson(motors="AB")
def tank(robot):
    """Use the outer speed and an integer steering ratio for unequal wheel speeds."""
    robot.drive(rotations=10, speed=75, turn=33)
    robot.drive(3, speed=60, turn=-50)


@brick_lesson(robot=TwoWheelVehicle, motors="AB", wheel_diameter=0.056, track_width=0.1304)
def circle(robot):
    """One foot diameter. Use a percentage speed and the #7 geometric helper."""
    robot.drive_turn(360, 0.1524, speed=50)


def jog(port="A", degrees=90, speed=20):
    """Generate a relative move. Direction comes from signed degrees."""
    if type(degrees) is not int or degrees == 0 or type(speed) is not int or not 1 <= speed <= 100:
        raise ValueError("choose nonzero integer degrees and speed 1 to 100")
    robot = Robot()
    robot.motor(port, degrees=abs(degrees), speed=speed if degrees > 0 else -speed)
    return robot


@brick_lesson
def brake(robot):
    """Brake all four outputs from a lesson. This cannot preempt a running program."""
    robot.stop_all()


@brick_lesson(robot=MindCub3r)
def white(robot):
    """Place a white center under input 3 and record the mean raw RGB values."""
    sum_r = 0
    sum_g = 0
    sum_b = 0
    for _ in range(8):
        red, green, blue = robot.rgb(3)
        sum_r += red
        sum_g += green
        sum_b += blue
    red = sum_r // 8
    green = sum_g // 8
    blue = sum_b // 8
    robot.log(red, green, blue)
    robot.show("White RGB", red, green, blue)
    robot.wait(2)


@brick_lesson(robot=MindCub3r)
def scan(robot):
    """Present one sticker every two seconds in URFDLB order, each face row major."""
    n = 0
    while n < 54:
        robot.show("Sticker index", n)
        robot.wait(2)
        red, green, blue = robot.rgb(3)
        robot.log(n, red, green, blue)
        n += 1


@brick_lesson
def hold(robot):
    """Move in bounded increments while touch is held on the brick."""
    for _ in range(10):
        hit = robot.pressed(1)
        robot.log(hit)
        if hit:
            robot.motor("A", seconds=0.15, speed=20)
        else:
            robot.wait(0.1)


@brick_lesson
def rpm(robot):
    """Example conversion for a hypothetical 250 RPM maximum. 200/250 is 80%."""
    robot.motor("A", seconds=5, speed=80)


@brick_lesson(motors="AB")
def steering(robot):
    """The ev3dev2 steering range is half the stock signed turn range and reversed."""
    robot.drive(rotations=10, speed=75, turn=40)


def route():
    """The second part starts a fresh coordinate frame pointing north."""
    robot = TwoWheelVehicle("AB", wheel_diameter=0.056, track_width=0.128)
    robot.drive_turn(-90)
    robot.drive_straight(0.5)
    robot.drive_turn(-degrees(0.7 / 0.15), 0.15, speed=50)
    x, y, heading = 0, 0, 90
    for east, north in ((0.3, 0.3), (0, 0)):
        dx, dy = east - x, north - y
        bearing = degrees(atan2(dy, dx))
        rotation = (bearing - heading + 180) % 360 - 180
        if rotation:
            robot.drive_turn(rotation)
        robot.drive_straight(hypot(dx, dy))
        x, y, heading = east, north, bearing
    return robot
