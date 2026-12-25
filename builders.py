"""Five EV3 builds with original lesson fragments and explicit classroom port choices."""

from methods import wheel_method
from model_base import BASE, Mechanism, Model, rock, travel
from robot import Robot, _PORTS, brick_method, command
from robotsquare import Rac3r


class EggDecorator(Mechanism):
    @command
    def rotate_egg(self, degrees=90):
        self.motor("B", degrees=travel(degrees, 360), speed=15 if degrees > 0 else -15)

    @command
    def swing_pen(self, degrees=15):
        self.motor("C", degrees=travel(degrees, 30), speed=15 if degrees > 0 else -15)

    @command
    def pen(self, degrees=10):
        self.motor("A", degrees=travel(degrees, 15), speed=10 if degrees > 0 else -10)

    @brick_method
    def wave(self, count=2):
        for _ in range(count):
            self.motors("B", "C", first_speed=15, second_speed=10, seconds=0.3)
            self.motors("B", "C", first_speed=15, second_speed=-10, seconds=0.3)


class FormulaEV3(Rac3r):
    @command
    def corner(self, steering=10, degrees=60):
        self.steer(steering)
        self._drive_wheels(degrees=travel(degrees, 360), speed=20 if degrees > 0 else -20)
        self.steer(-steering)

    @wheel_method
    def race_step(self):
        key = self.remote()
        if key == 1:
            self.corner(10)
        elif key == 3:
            self.corner(-10)
        elif key == 5:
            self.drive(degrees=60, speed=20)
        elif key == 8:
            self.drive(degrees=60, speed=-15)


class Sk3tchBot(Mechanism):
    """Both shafts serve as passive rotary input dials."""

    encoder_inputs = "BC"

    def _encoder_port(self, port):
        if port not in ("B", "C"):
            raise ValueError("choose a B or C dial")
        return _PORTS[port]

    def motor(self, *args, **kwargs):
        raise ValueError("leave both dials unpowered")

    def stop_all(self):
        raise ValueError("leave both dials unpowered")

    @brick_method
    def center(self):
        self.reset_motor_angle("B")
        self.reset_motor_angle("C")
        self.clear_screen()

    @brick_method
    def dial_x(self):
        return max(0, min(177, 89 + self.motor_angle("B") // 4))

    @brick_method
    def dial_y(self):
        return max(0, min(127, 64 - self.motor_angle("C") // 4))


class Snatch3r(Robot):
    @command
    def raise_grabber(self, degrees=45):
        self.motor("A", degrees=travel(degrees, 180), speed=15 if degrees > 0 else -15)

    @wheel_method
    def seek(self, attempts=6):
        """Return true only for a near, centered beacon. Stop on lost signal."""
        found = 0
        for _ in range(attempts):
            direction, distance = self.beacon()
            if distance < 0:
                break
            if abs(direction) > 3:
                steering = -4 * direction
                if abs(steering) > 80:
                    steering = max(-80, min(80, steering))
                self.drive(0.2, speed=15, turn=steering)
            elif distance <= 15:
                found = 1
                break
            else:
                self.drive(0.2, speed=15)
        return found

    @brick_method
    def grip_step(self):
        if not self.pressed():
            self.raise_grabber(45)


class LavaR3x(Mechanism):
    @command
    def look(self, degrees=15):
        self.motor("A", degrees=travel(degrees, 25), speed=15 if degrees > 0 else -15)

    @command
    def step_left(self):
        rock(self, "B", 20)

    @command
    def step_right(self):
        rock(self, "C", 20)

    @brick_method
    def walk_cycle(self):
        if not self.pressed():
            self.step_left()
            if not self.pressed():
                self.step_right()


BUILDERS = {
    "egg-decorator": Model(45544, "Egg Decorator", EggDecorator, "egg-decorator",
                           {"A": "medium", **BASE}),
    "formula-ev3": Model(31313, "Formula EV3 Race Car", FormulaEV3, "formula-ev3",
                         {"A": "medium", **BASE, "4": "infrared"}),
    "sk3tchbot": Model(31313, "SK3TCHBOT", Sk3tchBot, "sk3tchbot", BASE),
    "snatch3r": Model(31313, "SNATCH3R", Snatch3r, "snatch3r",
                      {"A": "medium", **BASE, "1": "touch", "4": "infrared"}),
    "lava-r3x": Model(31313, "LAVA R3X", LavaR3x, "lava-r3x",
                      {"A": "medium", **BASE, "1": "touch", "4": "infrared"}),
}
