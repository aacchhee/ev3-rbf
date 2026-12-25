"""FLLCasts EV3 exercises grouped by the mechanism used in each lesson.

Port assignments are project defaults. A profile lists the devices used by
its exercise. No instruction file, external account or website is needed.
"""

from dataclasses import dataclass

from model_base import BASE, Mechanism, Model, rock
from robot import Robot, command
from robotsquare import BONUS_MODELS


class Base(Robot):
    @command
    def roll(self):
        self._drive_wheels(degrees=60, speed=15)

    @command
    def retreat(self):
        self._drive_wheels(degrees=60, speed=-15)


class Opposed(Robot):
    """One reversed motor. Treat equal and opposite shaft rotation as straight."""

    @command
    def roll(self):
        self._drive_wheels(degrees=60, speed=15, turn=200)


class Tool(Base):
    @command
    def test_tool(self):
        rock(self, "A", 20)


class XY(Base):
    @command
    def test_plate(self):
        rock(self, "A", 15)
        rock(self, "D", 15)


class Steered(Mechanism):
    """A controls the steering linkage, B drives a single axle."""

    @command
    def test_steering(self):
        rock(self, "A", 10)

    @command
    def roll(self):
        self.motor("B", degrees=45, speed=15)


class Bench(Mechanism):
    @command
    def check_linkage(self):
        rock(self, "A", 15)


class Observe(Mechanism):
    """The exercise may read inputs, light LEDs and log decisions only."""

    def motor(self, *args, **kwargs):
        raise ValueError("this exercise leaves all outputs idle")

    @command
    def stop_all(self):
        raise ValueError("this exercise leaves all outputs idle")


@dataclass(frozen=True)
class Family:
    robot: type[Robot]
    wiring: dict[str, str]
    builds: dict[int, str]


wheels = BASE
line = {**BASE, "3": "color"}
dual = {**line, "1": "color"}
three = {**dual, "4": "color"}
aligned = {**dual, "2": "gyro"}
triple = {**three, "2": "gyro"}
gyro = {**BASE, "2": "gyro"}
light_gyro = {**line, "2": "gyro"}
sonar = {**BASE, "4": "ultrasonic"}
turtle = {**sonar, "2": "gyro"}
multi = {**sonar, "1": "ultrasonic", "2": "ultrasonic"}
relay = {**sonar, "1": "touch", "3": "color"}
tool = {"A": "medium"}
motor = {"A": "motor"}
carrier = {**BASE, **tool}
axes = {**carrier, "D": "medium"}
single = {**tool, "B": "large"}
swapped = {"A": "large", "B": "medium"}
small = {"A": "medium", "B": "medium"}
touch = {"1": "touch"}
switches = {**touch, "2": "touch"}
distance = {"4": "ultrasonic"}
floor = {"3": "color"}
wheel = {**floor, **tool}
sorter = {**floor, **distance}
reader = {**wheel, **touch}
angular = {"2": "gyro"}
twin = {"B": "motor", "C": "motor"}
barcode = {"B": "motor", **floor}
memory = {**touch, **floor}
none = {}


# A material number is stable even when the provider reorders or renames a build.
FAMILIES = {
    "drive": Family(Base, wheels, {
        3: "EasyBot", 263: "Easy Bot", 265: "Five Minute Bot", 282: "Castor Bot",
        337: "Easy Bot v2", 338: "EasyBotEV3", 360: "Inertia Bot", 363: "Catch Bot",
        366: "Spy Bot", 370: "Three Minute Robot", 377: "Space Explorer", 394: "Box Lookalike",
        406: "Drag Car", 412: "Easy Bot v3", 429: "Talus Collector", 433: "Snowflake",
        519: "Rollo", 728: "Hrutur", 741: "Cole", 975: "EasyBot Cup Holder",
        1044: "Five Minute Rails",
    }),
    "competition": Family(Base, wheels, {
        17: "WRO Large Container", 45: "WRO Ping Pong Container", 51: "Mic Lowne Competition",
        94: "Competition Light", 114: "WRO Catch Light", 126: "WRO Catch Full",
        159: "WRO Ping Pong Collector", 166: "WRO Chain Collector", 185: "WRO Box Collector",
        234: "Competition Full", 257: "Box Robot Two", 552: "WRO Striker",
        553: "WRO Goalkeeper", 755: "Carnival", 756: "Brazilian Son",
    }),
    "align": Family(Base, aligned, {
        554: "SUV Box",
    }),
    "xy": Family(XY, axes, {
        882: "Kiddo X-Y", 1059: "Dominator X-Y",
    }),
    "triple": Family(Base, triple, {
        327: "Box Robot Three", 336: "Box Three Large Wheels", 341: "Box Three NXT Wheels",
    }),
    "three-light": Family(Base, three, {
        7: "Competition Three Color",
    }),
    "line": Family(Base, line, {
        414: "Led Line Follower",
    }),
    "relay": Family(Base, relay, {
        626: "Umjaho",
    }),
    "dual": Family(Base, dual, {
        69: "WRO Elementary",
    }),
    "gyro": Family(Base, gyro, {
        747: "Gen", 750: "Barco", 794: "Competition Light Gyro",
    }),
    "light-gyro": Family(Base, light_gyro, {
        773: "Robotics Supreme",
    }),
    "turtle": Family(Base, turtle, {
        393: "Maze Runner", 639: "Turtle",
    }),
    "reverse": Family(Opposed, wheels, {
        77: "Frankenstein", 361: "Strange Bot",
    }),
    "range": Family(Base, sonar, {
        367: "Spy Vehicle", 415: "Puppy",
    }),
    "three-range": Family(Base, multi, {
        354: "Freedom",
    }),
    "tracks": Family(Base, wheels, {
        344: "Simple Tank", 355: "Space Cleaner", 368: "Spy Bot Tank", 369: "Guard Tank",
        465: "Norbit", 512: "Iqazator", 520: "Freedom Simplified",
    }),
    "ring": Family(Base, line, {
        345: "Sumo Competition", 591: "Squmo", 951: "Chester",
    }),
    "track-tool": Family(Tool, carrier, {
        365: "MotoCar", 413: "Dotty", 442: "New Spy", 577: "Arnold",
    }),
    "rack": Family(Tool, carrier, {
        403: "Boomer", 461: "Clank", 625: "Comet",
    }),
    "car": Family(Steered, single, {
        404: "Small Boomer", 430: "Mack", 642: "SkiD00", 676: "Capa", 860: "Mack",
    }),
    "diff": Family(Steered, swapped, {
        405: "Francesco", 861: "Francesco 2",
    }),
    "small-car": Family(Steered, small, {
        383: "Dwell",
    }),
    "bike": Family(Steered, single, {
        390: "Welder", 400: "Forger", 401: "Handlebar", 407: "Buffalo", 410: "Rider",
    }),
    "small-bike": Family(Steered, small, {
        395: "Shotgun", 396: "Ninja",
    }),
    "gait": Family(Base, wheels, {
        372: "Anty", 373: "Penguin", 416: "Camel", 431: "Polar Bear", 579: "Snow Walker",
        646: "Alice", 647: "GorillaBot", 674: "Elephant", 744: "Remilo", 746: "Sebastian",
    }),
    "link": Family(Bench, tool, {
        715: "Antares",
    }),
    "crane": Family(Bench, motor, {
        576: "Cron", 976: "Cup Up and Away",
    }),
    "touch": Family(Observe, touch, {
        205: "Catapult Full", 557: "Real Steel", 641: "SecurityDoor", 644: "Pressure Plate",
        662: "Iftx", 742: "Devi",
    }),
    "goal": Family(Observe, switches, {
        634: "Mintonette", 726: "Fint",
    }),
    "signal": Family(Observe, distance, {
        417: "Scorpion", 518: "Torvi", 636: "Mintonet",
    }),
    "color-wheel": Family(Bench, wheel, {
        590: "Varvilina", 649: "Whitiki",
    }),
    "sort": Family(Observe, sorter, {
        418: "CubeHunter",
    }),
    "atm": Family(Bench, reader, {
        737: "Geldautomaat",
    }),
    "light": Family(Observe, floor, {
        640: "Security Plate",
    }),
    "rate": Family(Observe, angular, {
        717: "WatchTower",
    }),
    "angle": Family(Observe, angular, {
        752: "Laboratory 2.0", 758: "Uylam", 783: "Scrooge McRobot", 785: "Yolanda",
    }),
    "clock": Family(Bench, twin, {
        978: "Chronos",
    }),
    "chase": Family(Bench, wheels, {
        723: "Susan and Mark",
    }),
    "barcode": Family(Bench, barcode, {
        788: "Cody",
    }),
    "memory": Family(Observe, memory, {
        869: "Kinesthetic Game",
    }),
    "lock": Family(Observe, none, {
        434: "Safe",
    }),
    "measure": Family(Observe, none, {
        748: "Laboratory", 757: "Rollbar",
    }),
    "panel": Family(Observe, none, {
        223: "EV3 Catapult", 371: "Frog Bot", 789: "Iknathir",
    }),
    "range-log": Family(Observe, distance, {
        633: "Radarford", 761: "Voli",
    }),
    "gesture": Family(Observe, none, {
        680: "Mantissa", 1330: "Ane",
    }),
}


def _profiles():
    for key, family in FAMILIES.items():
        for material, name in family.builds.items():
            yield f"fll-{material}", Model("EV3", name, family.robot, "fll-" + key, family.wiring)
    # The same retail dinosaur appears in both collections.
    yield "fll-734", BONUS_MODELS["dinor3x"]


FLL_MODELS = dict(_profiles())
