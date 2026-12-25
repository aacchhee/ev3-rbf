"""Device checks and common commands shared by model collections."""

from dataclasses import dataclass

import ev3_dc as ev

from robot import Robot


def travel(degrees, maximum):
    if type(degrees) is not int or not 1 <= abs(degrees) <= maximum:
        raise ValueError(f"choose nonzero whole degrees up to {maximum}")
    return abs(degrees)


class Mechanism(Robot):
    """A mechanism does not have a differential drive pair."""

    def drive(self, *args, **kwargs):
        raise ValueError("this build has no two-wheel drive")


def rock(robot, port, degrees):
    """One small excursion and return from a manually centered position."""
    robot.motor(port, degrees=degrees, speed=15)
    robot.motor(port, degrees=degrees, speed=-15)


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
    kit: int | str
    name: str
    robot: type[Robot]
    lesson: str
    wiring: dict[str, str]
    optional: str = ""

    def configure(self, **settings):
        """Make a lesson class bound to this build and its logical wiring."""
        from profiles import configure
        return configure(self, **settings)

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
