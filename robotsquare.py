"""Twelve LEGO 31313 bonus builds in Robotsquare's collection."""

from model_base import BASE, Mechanism, Model, rock, travel
from robot import Robot, command


class Rac3r(Robot):
    """Steering is on A. The rear wheel pair only receives straight commands."""

    @command
    def steer(self, degrees):
        self.motor("A", degrees=travel(degrees, 15), speed=15 if degrees > 0 else -15)

    @command
    def drive(self, seconds=None, *, speed=25, degrees=None, rotations=None):
        super().drive(seconds, speed=speed, degrees=degrees, rotations=rotations)


class Robodoz3r(Robot):
    def __init__(self):
        super().__init__("CB")

    @command
    def try_tool(self):
        # Both red cranks point straight up. By calculation the blade is on the floor at 25 degrees.
        rock(self, "A", 15)


class Bobb3e(Robot):
    """Positive speed drives the brick end first by calculation. C is then on the left."""

    def __init__(self):
        super().__init__("CB")

    @command
    def try_tool(self):
        rock(self, "A", 40)


class Dinor3x(Robot):
    @command
    def open_jaw(self):
        self.motor("A", degrees=45, speed=15)

    @command
    def close_jaw(self):
        self.motor("A", degrees=45, speed=-15)


class Ev3d4(Robot):
    def __init__(self):
        super().__init__("CB")

    @command
    def engage(self):
        self.led("orange")

    @command
    def held(self):
        self.wait(0.1)

    @command
    def release(self):
        self.led("off")

    @command
    def scan(self):
        rock(self, "A", 20)


class Ev3meg(Robot):
    """Downward reflected light on 3, forward IR on 4."""

    def __init__(self):
        super().__init__("CB")


class Kraz3(Robot):
    def __init__(self):
        super().__init__("CB")

    @command
    def wag(self):
        rock(self, "A", 30)


class MrB3am(Mechanism):
    @command
    def feed(self):
        # The gears turn the tyres five times slower. This moves a beam by one hole.
        self.motor("A", degrees=106, speed=15)


class Plott3r(Mechanism):
    @command
    def test_axes(self):
        # Remove the pen. A moves the carriage, B turns the pen lift, C feeds the paper.
        # 25 degrees on B are too few to lift the pen. That takes half a turn.
        # Check each axis separately and return before the next.
        rock(self, "A", 15)
        rock(self, "B", 25)
        rock(self, "C", 30)


class Wack3m(Mechanism):
    @command
    def paddle(self, number):
        if type(number) is not int or not 1 <= number <= 3:
            raise ValueError("choose paddle 1, 2 or 3")
        # The 12:36 gears of the centre need 38 degrees before the target moves.
        # Both strokes lift about 11 mm by calculation. The target tops out at 187.
        rock(self, "CAB"[number - 1], 90 if number == 2 else 25)


class Sh3llGame(Mechanism):
    @command
    def swap_left(self):
        self.motor("B", degrees=180, speed=15)

    @command
    def swap_right(self):
        self.motor("C", degrees=180, speed=15)

    @command
    def try_lift(self):
        rock(self, "A", 15)


class El3ctricGuitar(Mechanism):
    def motor(self, *args, **kwargs):
        raise ValueError("the fret indicator is input only")


_PAIR = {"A": "medium", **BASE}
_REMOTE = {**_PAIR, "4": "infrared"}
_ALL = {**_PAIR, "1": "touch", "3": "color", "4": "infrared"}
BONUS_MODELS = {
    "rac3r": Model(31313, "RAC3R", Rac3r, "rac3r", _REMOTE),
    "robodoz3r": Model(31313, "ROBODOZ3R", Robodoz3r, "robodoz3r", {**_REMOTE, "1": "touch"}),
    "bobb3e": Model(31313, "BOBB3E", Bobb3e, "bobb3e", _REMOTE),
    "dinor3x": Model(31313, "DINOR3X", Dinor3x, "dinosaur", _ALL),
    "ev3d4": Model(31313, "EV3D4", Ev3d4, "droid", _ALL, "A13"),
    "ev3meg": Model(31313, "EV3MEG", Ev3meg, "ev3meg", {**BASE, "3": "color", "4": "infrared"}),
    "kraz3": Model(31313, "KRAZ3", Kraz3, "kraz3", _ALL),
    "mr-b3am": Model(31313, "MR. B3AM", MrB3am, "mr-b3am", {"A": "medium", "3": "color"}),
    "plott3r": Model(31313, "PLOTT3R", Plott3r, "plott3r", _PAIR),
    "wack3m": Model(31313, "WACK3M", Wack3m, "wack3m", {**_REMOTE, "1": "touch"}),
    "sh3ll-game": Model(31313, "SH3LL Game", Sh3llGame, "sh3ll-game", _PAIR),
    "el3ctric-guitar": Model(31313, "EL3CTRIC GUITAR", El3ctricGuitar, "guitar",
                             {"D": "medium", "1": "touch", "4": "infrared"}, "D"),
}
