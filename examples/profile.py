"""A catalog mission can be reused alone or composed with other checked steps."""

from models import robot_for
from robot import brick_lesson, brick_method


def mission(robot):
    robot.mission()


class LineRobot(robot_for("fll-554", ports={"B": "C", "C": "B"})):
    @brick_method
    def stop_on_crossing(self):
        self.reset_heading()
        if self.drive_until_intersection(timeout=2):
            course = self.heading()
            self.log(course)
            self.show("Crossing", course)
        else:
            self.show("No crossing")


@brick_lesson(robot=LineRobot)
def crossing(robot):
    if robot.button(2):
        robot.stop_on_crossing()


@brick_lesson(robot=robot_for("color-sorter"))
def sort(robot):
    if robot.button(2):
        robot.sort_if_home()


@brick_lesson(robot=robot_for("bobb3e"))
def unload(robot):
    if robot.drive_until_proximity(20, timeout=2):
        robot.forks(-20)


@brick_lesson(robot=robot_for("sambot"))
def aim(robot):
    robot.face_nearer(margin=60)
