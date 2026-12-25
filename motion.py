"""Translate paired wheel travel into the stock EV3's synchronized commands."""

from dataclasses import dataclass
from math import isfinite


STEP_TIMEOUT_MS = 10_000
# The firmware multiplies the signed step count by the inner wheel's
# percentage before dividing by 100. Keep that intermediate in DATA32.
MAX_DEGREES = (2**31 - 1) // 100


def finite_number(value, name: str) -> float:
    try:
        if type(value) in (int, float) and isfinite(value):
            return float(value)
    except OverflowError:
        raise ValueError(f"{name} is too large") from None
    raise ValueError(f"{name} must be a finite number")


@dataclass(frozen=True)
class Drive:
    """ms is the commanded duration for TIME_SYNC or the deadline for STEP_SYNC."""

    speed: int
    ms: int
    ports: tuple[int, int]  # left, right
    turn: int = 0
    degrees: int | None = None  # positive travel of the faster motor
    rotations: float | None = None

    def __post_init__(self):
        if type(self.speed) is not int or not 1 <= abs(self.speed) <= 100:
            raise ValueError("speed must be a nonzero integer from -100 to 100")
        if type(self.turn) is not int or not -200 <= self.turn <= 200:
            raise ValueError("turn must be an integer from -200 to 200")
        # The controller truncates the inner speed and travel to integers.
        # Only an explicit pivot should have a stationary wheel.
        ratio = abs(100 - abs(self.turn))
        if ratio and abs(self.speed) * ratio < 100:
            raise ValueError("inner speed rounds to zero. Increase speed or use a pivot")
        if self.degrees is not None and ratio and self.degrees * ratio < 100:
            raise ValueError("inner travel rounds to zero. Increase travel or use a pivot")

    @property
    def wire_turn(self) -> int:
        # Positive firmware turn makes the lower-numbered output faster.
        # Positive lesson turn makes the right wheel faster.
        left, right = self.ports
        return -self.turn if left < right else self.turn

    @property
    def stationary(self) -> int | None:
        if self.turn == 100:
            return self.ports[0]
        if self.turn == -100:
            return self.ports[1]
        return None


def motor_travel(ports, speed, turn, degrees, rotations) -> Drive:
    if rotations is not None:
        rotations = finite_number(rotations, "rotations")
        degrees = rotations * 360
    else:
        degrees = finite_number(degrees, "degrees")
    # Zero means unlimited travel on the brick. Reject it after rounding.
    if not isfinite(degrees) or not 1 <= round(degrees) <= MAX_DEGREES:
        raise ValueError(f"travel must round to 1 through {MAX_DEGREES} motor degrees")
    return Drive(speed, STEP_TIMEOUT_MS, ports, turn, round(degrees), rotations)
