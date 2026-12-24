"""Reusable classes for standard and community builds using 45544 and 31313.

Command methods record bounded motor actions. Put all decisions that use
live inputs inside the student's @brick_lesson function.
"""

from dataclasses import dataclass

import ev3_dc as ev

from robot import Robot, command
from vehicle import TwoWheelVehicle


def _travel(degrees, maximum):
    if type(degrees) is not int or not 1 <= abs(degrees) <= maximum:
        raise ValueError(f"choose nonzero whole degrees up to {maximum}")
    return abs(degrees)


class DrivingBase(TwoWheelVehicle):
    """Robot Educator with optional motor A and sensors 1 through 4."""

    def __init__(self, *, wheel_diameter=0.0555, track_width=0.104):
        super().__init__("BC", wheel_diameter=wheel_diameter, track_width=track_width)

    @command
    def lift(self, degrees=90):
        self.motor("A", degrees=_travel(degrees, 90), speed=15 if degrees > 0 else -15)


class _ModularBase(TwoWheelVehicle):
    """EV3Lessons chassis. Supply measured geometry only for distance and arc commands."""

    def __init__(self, *, wheel_diameter=None, track_width=None):
        super().__init__("BC", wheel_diameter=wheel_diameter, track_width=track_width)

    @command
    def tool(self, degrees):
        """Move the optional front motor by signed motor degrees."""
        self.motor("A", degrees=_travel(degrees, 180), speed=15 if degrees > 0 else -15)


class Enterprise(_ModularBase):
    """EV3Lessons Home build. Proximity is a relative infrared reading."""

    range_sensor = "infrared"


class Discovery(_ModularBase):
    """EV3Lessons Education build. Ultrasonic distance is measured in mm."""

    range_sensor = "ultrasonic"


class Mechanism(Robot):
    """A mechanism does not have a differential drive pair."""

    def drive(self, *args, **kwargs):
        raise ValueError("this build has no two-wheel drive")


class ColorSorter(Mechanism):
    @command
    def sort_bin(self, number):
        """From a manually indexed belt and feeder, deposit one piece and return."""
        if type(number) is not int or number not in (1, 2, 3, 4):
            raise ValueError("choose bin 1 to 4")
        position = (10, 132, 360, 530)[number - 1]
        self.motor("D", degrees=position, speed=20)
        self.motor("A", degrees=180, speed=20)
        self.motor("A", degrees=180, speed=-20)
        self.motor("D", degrees=position, speed=-20)


class Puppy(Robot):
    def __init__(self):
        super().__init__("DA")

    @command
    def stretch(self):
        """Start lying down. Raise both legs a little and return."""
        self.drive(degrees=25, speed=-15)
        self.wait(0.3)
        self.drive(degrees=25, speed=15)

    @command
    def nod(self):
        """A five-degree head gesture through the 72 to 1 gear train."""
        self.motor("C", degrees=360, speed=20)
        self.motor("C", degrees=360, speed=-20)


class RobotArmH25(Mechanism):
    @command
    def swivel(self, degrees):
        """Positive is away from the base switch. The gear ratio is 3 to 1."""
        self.motor("C", degrees=3 * _travel(degrees, 160), speed=-15 if degrees > 0 else 15)

    @command
    def elbow(self, degrees):
        """Positive lifts the arm. The gear ratio is 5 to 1."""
        self.motor("B", degrees=5 * _travel(degrees, 40), speed=-15 if degrees > 0 else 15)

    @command
    def grasp(self):
        self.motor("A", degrees=90, speed=15)

    @command
    def open_grip(self):
        self.motor("A", degrees=90, speed=-15)


class GyroBoy(Mechanism):
    """Sensor and decision exercises only. The balance model runs on the PC."""

    def motor(self, *args, **kwargs):
        raise ValueError("Gyro Boy is a sensing and simulation exercise")

    @command
    def obstacle(self):
        self.led("orange")
        self.show("Obstacle")


class Track3r(Robot):
    @command
    def engage(self):
        self.led("orange")

    @command
    def release(self):
        self.led("off")

    @command
    def held(self):
        self.wait(0.1)

    @command
    def hammer(self):
        self.motor("A", degrees=45, speed=20)
        self.motor("A", degrees=45, speed=-20)


class Gripp3r(Robot):
    @command
    def close_claw(self):
        self.motor("A", degrees=30, speed=15)

    @command
    def open_claw(self):
        self.motor("A", degrees=30, speed=-15)


class Ev3rstorm(Robot):
    @command
    def cycle_tool(self, direction):
        if type(direction) is not int or direction not in (1, -1):
            raise ValueError("choose direction 1 or -1")
        self.motor("A", rotations=3, speed=direction * 25)


class R3ptar(Mechanism):
    @command
    def slither(self, speed=20):
        self.motor("B", seconds=0.2, speed=speed)

    @command
    def steer(self, degrees):
        self.motor("A", degrees=_travel(degrees, 15), speed=15 if degrees > 0 else -15)

    @command
    def strike(self):
        self.motor("D", seconds=0.5, speed=20)
        self.motor("D", seconds=0.5, speed=-20)


class Spik3r(Mechanism):
    @command
    def crawl(self, speed=30):
        self.motor("B", seconds=0.2, speed=speed)

    @command
    def snap(self):
        self.motor("A", seconds=1, speed=25)
        self.motor("A", seconds=0.3, speed=-25)

    @command
    def tail(self):
        self.motor("D", degrees=220, speed=-20)
        self.motor("D", degrees=220, speed=20)


# The inspector checks device types. It cannot identify how a motor is mounted.
KINDS = {
    "large": (ev.EV3_LARGE_MOTOR,),
    "medium": (ev.EV3_MEDIUM_MOTOR,),
    "motor": (ev.EV3_LARGE_MOTOR, ev.EV3_MEDIUM_MOTOR),
    "touch": (ev.EV3_TOUCH, ev.NXT_TOUCH),
    "color": (ev.EV3_COLOR,),
    "gyro": (ev.EV3_GYRO,),
    "ultrasonic": (ev.EV3_ULTRASONIC,),
    "infrared": (ev.EV3_IR,),
}


@dataclass(frozen=True)
class Model:
    kit: int
    name: str
    robot: type[Robot]
    lesson: str
    wiring: dict[str, str]
    optional: str = ""

    def ports(self):
        return "  ".join(f"{p} {role}" + ("*" if p in self.optional else "")
                         for p, role in self.wiring.items())

    def mismatches(self, connected):
        """Report missing or wrong devices. Ignore unused ports and absent add-ons."""
        errors = []
        for port, role in self.wiring.items():
            kind = connected.get(port, 126)
            if kind == 126 and port in self.optional:
                continue
            if kind not in KINDS[role]:
                errors.append(f"{port} expects {role}")
        return errors


BASE = {"B": "large", "C": "large"}
TRACKS = {"A": "medium", **BASE, "4": "infrared"}
LEGS = {"A": "large", "C": "medium", "D": "large"}
BODY = {"A": "medium", "B": "large", "D": "large", "4": "infrared"}

STANDARD_MODELS = {
    "driving-base": Model(45544, "Robot Educator", DrivingBase, "driving-base",
                          {"A": "medium", **BASE, "1": "touch", "2": "gyro",
                           "3": "color", "4": "ultrasonic"}, "A1234"),
    "color-sorter": Model(45544, "Color Sorter", ColorSorter, "color-sorter",
                          {"A": "motor", "D": "motor", "1": "touch", "3": "color"}),
    "gyro-boy": Model(45544, "Gyro Boy", GyroBoy, "gyro-boy",
                      {**LEGS, "1": "color", "2": "gyro", "4": "ultrasonic"}),
    "puppy": Model(45544, "Puppy", Puppy, "puppy", {**LEGS, "1": "touch", "4": "color"}),
    "robot-arm": Model(45544, "Robot Arm H25", RobotArmH25, "robot-arm",
                       {"A": "medium", **BASE, "1": "touch", "3": "color"}),
    "track3r": Model(31313, "TRACK3R", Track3r, "tracker", TRACKS, "A"),
    "gripp3r": Model(31313, "GRIPP3R", Gripp3r, "gripper", {**TRACKS, "1": "touch"}),
    "ev3rstorm": Model(31313, "EV3RSTORM", Ev3rstorm, "storm",
                       {**TRACKS, "1": "touch", "3": "color"}),
    "r3ptar": Model(31313, "R3PTAR", R3ptar, "snake", BODY),
    "spik3r": Model(31313, "SPIK3R", Spik3r, "scorpion", {**BODY, "1": "touch"}),
}


def _community(kit, robot):
    # A project convention. The two EV3Lessons assembly guides omit cable routing.
    return Model(kit, robot.__name__, robot, robot.__name__.lower(),
                 {"A": "medium", **BASE, "1": "touch", "2": "gyro",
                  "3": "color", "4": robot.range_sensor}, "A1234")


COMMUNITY_MODELS = {
    "enterprise": _community(31313, Enterprise),
    "discovery": _community(45544, Discovery),
}
MODELS = {**STANDARD_MODELS, **COMMUNITY_MODELS}


def _configurations(model):
    """Keep the two sensor configurations distinct from the bare robot."""
    yield model
    yield Model(model.kit, model.name + " range", model.robot, model.lesson + "-range",
                model.wiring, "A123")
    yield Model(model.kit, model.name + " dual", model.robot, model.lesson + "-dual",
                {**model.wiring, "1": "color"}, "A24")


COMMUNITY_PROFILES = {profile.lesson: profile for model in COMMUNITY_MODELS.values()
                      for profile in _configurations(model)}
PROFILES = {**STANDARD_MODELS, **COMMUNITY_PROFILES}
