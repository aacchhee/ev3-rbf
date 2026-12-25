"""Preview a student-defined command offline. No transfer or motor access."""

from robot import brick_lesson, command
from vehicle import TwoWheelVehicle


class Rover(TwoWheelVehicle):
    @command
    def corner(self, side):
        self.drive_straight(side)
        self.drive_turn(90, 0)


# Example dimensions only, in metres. Use the measurements of your build.
@brick_lesson(robot=Rover, wheel_diameter=0.056, track_width=0.112)
def square(robot):
    for _ in range(4):
        robot.corner(0.25)


if __name__ == "__main__":
    print(*square().steps(), sep="\n")
