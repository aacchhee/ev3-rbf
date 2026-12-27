"""EV3Lessons builds. NXT chassis use an EV3 brick, motors and compatible inputs."""

from guidance import ClassroomBase
from model_base import BASE, Mechanism, Model, rock, travel
from robot import Robot, command
from vehicle import TwoWheelVehicle


class _ModularBase(TwoWheelVehicle):
    """EV3Lessons chassis. Supply measured geometry only for distance and arc commands."""

    def __init__(self, *, wheel_diameter=None, track_width=None):
        super().__init__("BC", wheel_diameter=wheel_diameter, track_width=track_width)

    @command
    def tool(self, degrees):
        """Move the optional front motor by signed motor degrees."""
        self.motor("A", degrees=travel(degrees, 180), speed=15 if degrees > 0 else -15)


class Enterprise(ClassroomBase, _ModularBase):
    """EV3Lessons Home build. Proximity is a relative infrared reading."""

    range_sensor = "infrared"


class Discovery(ClassroomBase, _ModularBase):
    """EV3Lessons Education build. Ultrasonic distance is measured in mm."""

    range_sensor = "ultrasonic"


class DroidBot2(_ModularBase):
    """Mount the two downward sensors on 1 and 3. A is the attachment motor."""


class Cor3(Robot):
    @command
    def dip(self):
        rock(self, "A", 25)


class DroidBotJr(_ModularBase):
    """Home version with one color sensor. The infrared sensor on 4 looks backwards."""


class Homi3(_ModularBase):
    """The build guide puts the downward color sensor on 1."""


class Endeavour(_ModularBase):
    """Use the front touch sensor and ultrasonic module together."""


class DrivingBas3(_ModularBase):
    @command
    def try_fork(self):
        rock(self, "A", 35)


class CompactBot(Robot):
    @command
    def try_attachment(self):
        rock(self, "A", 20)


class Cyberbot(Robot):
    @command
    def back_away(self):
        self._drive_wheels(degrees=60, speed=-15)


class NxtRov3r(Robot):
    @command
    def clear_bumper(self):
        self._drive_wheels(degrees=45, speed=-15)


class NxtBot(Robot):
    """One touch sensor in front on 1 and one at the back on 2. Drive away from the end that was hit."""

    @command
    def back_out(self):
        self._drive_wheels(0.2, speed=-15, turn=70)

    @command
    def pull_away(self):
        self._drive_wheels(0.2, speed=15, turn=70)


class NxtDrivingBase(TwoWheelVehicle):
    """Use measured geometry for an NXT chassis with an EV3 brick."""


class NxtCampBot(Robot):
    @command
    def nudge(self):
        self._drive_wheels(degrees=60, speed=15)


class DomaBot(Robot):
    @command
    def reverse(self):
        self.led("orange")
        self._drive_wheels(0.3, speed=-15)
        self.led("off")


class TripleTorque(Robot):
    ratio = -3

    @command
    def quarter_wheel(self):
        # One 12:36 mesh reverses the output and divides travel by three.
        self._drive_wheels(degrees=270, speed=15)

    @command
    def try_flipper(self):
        rock(self, "A", 20)


class SimpleSuGo(Robot):
    def __init__(self):
        super().__init__("AD")

    @command
    def retreat(self):
        self._drive_wheels(degrees=60, speed=-15)


class SamBot(Robot):
    @command
    def face_left(self):
        self._drive_wheels(0.15, speed=15, turn=100)

    @command
    def face_right(self):
        self._drive_wheels(0.15, speed=15, turn=-100)


class FourWheelSumo(Robot):
    @command
    def retreat(self):
        self._drive_wheels(degrees=45, speed=-15)


class FlipperSumo(Robot):
    @command
    def try_flipper(self):
        rock(self, "A", 25)


class Quadcopter(Mechanism):
    """A motor mixer experiment with no physical rotor commands."""

    def motor(self, *args, **kwargs):
        raise ValueError("the quadcopter lesson only logs requests")


class Wytch3(Robot):
    @command
    def twirl(self):
        self._drive_wheels(0.25, speed=15, turn=200)


class Seesaw(Mechanism):
    """The legs reach about 10° to 65° below level, by calculation. Raise both by hand before a run.

    Positive power is meant to push a leg down, as in the author's own program.
    """

    @command
    def rock_once(self):
        rock(self, "B", 20)
        rock(self, "C", 20)


class Porter(Mechanism):
    @command
    def step(self):
        self.motor("D", degrees=90, speed=15)

    @command
    def steer_barrow(self):
        rock(self, "A", 15)


class ImPossibleToo(Mechanism):
    """The first 120 degrees each way only lean the robot over. The rest swings the lifted foot."""

    @command
    def advance_crank(self):
        rock(self, "A", 240)


class Roost3r(Mechanism):
    @command
    def advance_crank(self):
        self.motor("B", degrees=90, speed=15)


class East3rBunny(Robot):
    @command
    def twitch(self):
        rock(self, "A", 25)

    @command
    def flex(self):
        self.drive(degrees=20, speed=15)
        self.drive(degrees=20, speed=-15)


def _community(kit, robot):
    # A project convention. The two EV3Lessons assembly guides omit cable routing.
    return Model(kit, robot.__name__, robot, robot.__name__.lower(),
                 {"A": "medium", **BASE, "1": "touch", "2": "gyro",
                  "3": "color", "4": robot.range_sensor}, "A1234")


MODULAR = {
    "enterprise": _community(31313, Enterprise),
    "discovery": _community(45544, Discovery),
}


def _configurations(model):
    """Keep the two sensor configurations distinct from the bare robot."""
    yield Model(model.kit, model.name + " range", model.robot, model.lesson + "-range",
                model.wiring, "A123")
    yield Model(model.kit, model.name + " dual", model.robot, model.lesson + "-dual",
                {**model.wiring, "1": "color"}, "A24")


# EV3 large motors do not fit the mounts of these NXT chassis, so the NXT motors stay.
NXT = {"B": "motor", "C": "motor"}


# The key is also the offline example name. NXT+EV3 means a conversion, never an NXT target.
def _builds():
    yield from MODULAR.values()
    tool = {"A": "medium", **BASE}
    large_tool = {"A": "large", **BASE}
    yield Model(45544, "DroidBot 2.0", DroidBot2, "droidbot-2",
                {**tool, "1": "color", "2": "gyro", "3": "color", "4": "ultrasonic"}, "A24")
    yield Model(45544, "COR3", Cor3, "cor3", tool)
    yield Model(31313, "DroidBot Jr", DroidBotJr, "droidbot-jr",
                {**tool, "1": "touch", "3": "color", "4": "infrared"}, "A13")
    yield Model(31313, "HOMI3", Homi3, "homi3", {**tool, "1": "color"}, "A")
    yield Model(45544, "Endeavour", Endeavour, "endeavour",
                {**tool, "1": "touch", "2": "gyro", "3": "color", "4": "ultrasonic"}, "A23")
    yield Model(31313, "Driving Bas3", DrivingBas3, "driving-bas3", tool)
    yield Model(45544, "Compact Bot", CompactBot, "compact-bot", {**large_tool, "2": "gyro"}, "2")

    yield Model("NXT+EV3", "Cyberbot", Cyberbot, "cyberbot",
                {**NXT, "A": "motor", "1": "touch", "3": "color", "4": "ultrasonic"}, "A34")
    bumpers = {**BASE, "1": "touch", "2": "touch"}
    yield Model("NXT+EV3", "NXT Rov3r", NxtRov3r, "nxt-rov3r", {**bumpers, "A": "large"}, "A")
    yield Model("NXT+EV3", "NXTBot", NxtBot, "nxtbot", {**bumpers, **NXT, "3": "color"}, "3")
    yield Model("NXT+EV3", "NXT Driving Base", NxtDrivingBase, "nxt-driving-base", NXT)
    yield Model("NXT+EV3", "NXT Camp Bot", NxtCampBot, "nxt-camp-bot", NXT)
    yield Model("NXT+EV3", "DomaBot", DomaBot, "domabot", {**BASE, "1": "touch"})

    edges = {"1": "color", "3": "color"}
    yield Model(45544, "Triple Torque Battlebot", TripleTorque, "triple-torque",
                {**large_tool, **edges, "4": "ultrasonic"})
    yield Model("EV3", "Simple SuGo Bot", SimpleSuGo, "simple-sugo",
                {"A": "large", "D": "large", "1": "color", "4": "color"})
    yield Model("EV3", "SamBot", SamBot, "sambot", {**BASE, "2": "ultrasonic", "4": "ultrasonic"})
    yield Model("NXT+EV3", "4WD Sumo Bot", FourWheelSumo, "four-wheel-sumo",
                {**NXT, "3": "color", "4": "ultrasonic"})
    yield Model(31313, "Flipper SumoBot", FlipperSumo, "flipper-sumo",
                {**tool, "3": "color", "4": "infrared"})

    yield Model(45544, "Quadcopter", Quadcopter, "quadcopter", {p: "large" for p in "ABCD"})
    yield Model(31313, "Wytch3", Wytch3, "wytch3", {**tool, "4": "infrared"}, "A")
    yield Model("45544 + 45560", "Seesaw", Seesaw, "seesaw", BASE)
    yield Model(31313, "Porter Robot", Porter, "porter", {"A": "medium", "D": "large", "4": "infrared"})
    yield Model("EV3", "I'm Possible Too", ImPossibleToo, "im-possible-too", {"A": "medium"})
    yield Model(31313, "Roost3r", Roost3r, "roost3r", {"B": "large", "4": "infrared"})
    yield Model(31313, "East3r Bunny", East3rBunny, "east3r-bunny", tool)


COMMUNITY_MODELS = {model.lesson: model for model in _builds()}
COMMUNITY_PROFILES = COMMUNITY_MODELS.copy()
for base in MODULAR.values():
    COMMUNITY_PROFILES.update((profile.lesson, profile) for profile in _configurations(base))
