"""Reusable classes for standard and community builds using 45544 and 31313.

Command methods record bounded motor actions. Put all decisions that use
live inputs inside the student's @brick_lesson function.
"""

from builders import BUILDERS
from ev3lessons import COMMUNITY_MODELS, COMMUNITY_PROFILES, Discovery, Enterprise
from fllcasts import FLL_MODELS
from model_base import BASE, KINDS, Mechanism, Model, travel
from robot import Robot, command
from robotsquare import BONUS_MODELS
from vehicle import TwoWheelVehicle
from workshop import WORKSHOP


class DrivingBase(TwoWheelVehicle):
    """Robot Educator with optional motor A and sensors 1 through 4."""

    def __init__(self, *, wheel_diameter=0.0555, track_width=0.104):
        super().__init__("BC", wheel_diameter=wheel_diameter, track_width=track_width)

    @command
    def lift(self, degrees=90):
        self.motor("A", degrees=travel(degrees, 90), speed=15 if degrees > 0 else -15)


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
        self.motor("C", degrees=3 * travel(degrees, 160), speed=-15 if degrees > 0 else 15)

    @command
    def elbow(self, degrees):
        """Positive lifts the arm. The gear ratio is 5 to 1."""
        self.motor("B", degrees=5 * travel(degrees, 40), speed=-15 if degrees > 0 else 15)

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
        self.motor("A", degrees=travel(degrees, 15), speed=15 if degrees > 0 else -15)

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


class Hammer(Track3r):
    @command
    def engage(self):
        self.hammer()


class _OtherAttachment(Track3r):
    def hammer(self):
        raise ValueError("fit the hammer attachment for this command")


class BallArm(_OtherAttachment):
    @command
    def engage(self):
        self.motor("A", rotations=3, speed=25)


class Claw(_OtherAttachment):
    @command
    def engage(self):
        self.motor("A", degrees=75, speed=-20)

    @command
    def release(self):
        self.motor("A", degrees=75, speed=20)


class Spinner(_OtherAttachment):
    @command
    def engage(self):
        self.held()

    @command
    def held(self):
        self.motor("A", seconds=0.2, speed=15)


class Explor3r(Robot):
    """Bumper and infrared exploration on the stock drive pair."""


class _Sampler(Mechanism):
    def motor(self, *args, **kwargs):
        raise ValueError("this experiment records inputs only")

    @command
    def stop_all(self):
        raise ValueError("this experiment leaves all outputs idle")


class Balanc3r(_Sampler):
    """Collect gyro and remote samples for the PC balance simulation."""


class MindCub3r(_Sampler):
    """Manually present stickers for the PC solver."""


# These examples predate the wiring catalog. Preserve their individual lesson names.
EXAMPLE_MODELS = {
    "explor3r": Model("EV3", "EXPLOR3R", Explor3r, "explore", {**BASE, "1": "touch", "4": "infrared"}),
    "balanc3r": Model("EV3", "BALANC3R", Balanc3r, "balance-drive", {"2": "gyro", "4": "infrared"}),
    "mindcub3r": Model("EV3", "MINDCUB3R", MindCub3r, "cube", {"3": "color"}),
}
EXAMPLE_PROFILES = {
    **EXAMPLE_MODELS,
    "explor3r-remote": Model("EV3", "EXPLOR3R remote", Explor3r, "explorer-remote",
                              EXAMPLE_MODELS["explor3r"].wiring),
    "balanc3r-remote": Model("EV3", "BALANC3R remote", Balanc3r, "balance-remote",
                              EXAMPLE_MODELS["balanc3r"].wiring),
    "mindcub3r-white": Model("EV3", "MINDCUB3R white", MindCub3r, "white", {"3": "color"}),
    **{f"track3r-{key}": Model(31313, f"TRACK3R {key}", cls, key, TRACKS)
       for key, cls in (("ball", BallArm), ("claw", Claw), ("hammer", Hammer), ("spinner", Spinner))},
}


MODELS = {**EXAMPLE_MODELS, **STANDARD_MODELS, **COMMUNITY_MODELS, **BONUS_MODELS, **FLL_MODELS,
          **WORKSHOP, **BUILDERS}
PROFILES = {**EXAMPLE_PROFILES, **STANDARD_MODELS, **COMMUNITY_PROFILES, **BONUS_MODELS, **FLL_MODELS,
            **WORKSHOP, **BUILDERS}


def robot_for(name, **settings):
    """Choose an existing catalog profile for @brick_lesson or a student subclass."""
    if name not in PROFILES:
        raise ValueError(f"unknown robot profile {name!r}")
    return PROFILES[name].configure(**settings)
