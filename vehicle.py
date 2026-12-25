"""Example robot class built from the same drive primitive available to students."""

from dataclasses import dataclass
from math import isfinite, pi

from motion import finite_number
from robot import Robot, command


@dataclass(frozen=True)
class Geometry:
    """Direct drive, equal wheels. All lengths are in metres."""

    wheel_diameter: float | None
    track_width: float | None

    def __post_init__(self):
        for name, value in (("wheel_diameter", self.wheel_diameter),
                            ("track_width", self.track_width)):
            if value is not None and finite_number(value, name) <= 0:
                raise ValueError(f"{name} must be positive in metres")

    def straight(self, distance: float) -> tuple[float, float]:
        """Ideal signed left and right motor degrees, independent of EV3 commands."""
        if self.wheel_diameter is None:
            raise ValueError("set wheel_diameter in metres for drive_straight")
        distance = finite_number(distance, "distance")
        degrees = distance / self.wheel_diameter * (360 / pi)
        return degrees, degrees

    def arc(self, angle: float, radius: float) -> tuple[float, float]:
        """Wheel paths lie half a track width to either side of the centre path."""
        if self.wheel_diameter is None or self.track_width is None:
            raise ValueError("set wheel_diameter and track_width in metres for drive_turn")
        angle = finite_number(angle, "angle")
        radius = finite_number(radius, "radius")
        if radius < 0 or angle == 0:
            raise ValueError("use a nonzero angle and a nonnegative radius")
        inner = abs(angle) * ((2 * radius - self.track_width) / self.wheel_diameter)
        outer = abs(angle) * ((2 * radius + self.track_width) / self.wheel_diameter)
        if not (isfinite(inner) and isfinite(outer) and inner < outer):
            raise ValueError("turn is outside the supported geometry range")
        return (inner, outer) if angle > 0 else (outer, inner)


class TwoWheelVehicle(Robot):
    """Record paths for two equal, directly driven wheels. Left motor first."""

    def __init__(self, motors="BC", *, wheel_diameter=None, track_width=None):
        super().__init__(motors)
        self.geometry = Geometry(wheel_diameter, track_width)

    def _path(self, *, degrees, speed, turn=0):
        self.drive(degrees=degrees, speed=speed, turn=turn)

    @command
    def drive_straight(self, distance: float, *, speed: int = 25) -> None:
        """Drive a distance in metres. A negative distance reverses."""
        if type(speed) is not int or not 1 <= speed <= 100:
            raise ValueError("use speed 1 to 100 and a negative distance to reverse")
        left, _ = self.geometry.straight(distance)
        self._path(degrees=abs(left), speed=-speed if left < 0 else speed)

    @command
    def drive_turn(self, angle: float, radius: float = 0, *, speed: int = 25) -> None:
        """Turn by degrees, positive left. Radius in metres at the axle midpoint."""
        if type(speed) is not int or not 1 <= speed <= 100:
            raise ValueError("use speed 1 to 100 and a negative angle to turn right")
        left, right = self.geometry.arc(angle, radius)
        # Round steering first, then preserve heading by keeping the difference
        # between the two wheel paths. Never flatten a wide arc to straight.
        outer = max(left, right)
        turn = round(100 * (right / outer - left / outer))
        if not turn:
            raise ValueError("radius is too large for the EV3 turn resolution")
        degrees = (right - left) * 100 / turn
        self._path(degrees=degrees, speed=speed, turn=turn)
