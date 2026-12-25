"""Compile these lessons offline. Geometry values here are examples, not measurements."""

from ev3lessons import Discovery, Enterprise
from robot import brick_lesson, brick_method


class Forklift(Discovery.configure(wheel_diameter=0.056, track_width=0.12)):
    @brick_method
    def collect(self, distance=150):
        if self.drive_until_distance(distance, speed=15, timeout=3):
            self.tool(90)
            self.drive_straight(-0.10, speed=15)
        else:
            self.show("Object not found")

    @brick_method
    def sample_range(self):
        mm = self.distance_mm()
        self.log(mm)
        return mm


@brick_lesson(robot=Forklift)
def pickup(robot):
    if robot.button(2):
        robot.collect()
        last = robot.sample_range()
        robot.show("Distance mm", last)


def approach(robot):
    if robot.drive_until_obstacle(speed=15, timeout=2):
        robot.show("Found")
    else:
        robot.show("Not found")


home = brick_lesson(approach, robot=Enterprise)
education = brick_lesson(approach, robot=Discovery)


@brick_lesson(robot=Enterprise.configure(left_color=1, right_color=3))
def crossing(robot):
    robot.follow_line_dual(seconds=2, speed=20)
    if robot.align_to_line(speed=15, timeout=3):
        robot.show("Both dark")


@brick_lesson(robot=Discovery, wheel_diameter=0.056, track_width=0.12)
def corner(robot):
    robot.reset_heading()
    robot.drive_straight(0.5, speed=30, gyro=True)
    robot.turn_to(90)
    robot.drive_straight(0.3, speed=30, gyro=True)
    heading = robot.heading()
    robot.log(heading)
