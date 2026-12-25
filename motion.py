"""Translate paired wheel travel into the stock EV3's synchronized commands."""

from dataclasses import dataclass
from math import isfinite

from logic import Expr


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
class Guard:
    """All configured inputs must satisfy the predicate in one poll."""

    sources: tuple[tuple[str, int], ...]  # method name and zero-based port
    op: str
    threshold: int | Expr
    tolerance: int = 0  # nonzero for a signed gyro heading target


@dataclass(frozen=True)
class Drive:
    """ms is the commanded duration for TIME_SYNC or the deadline for STEP_SYNC."""

    speed: int | Expr
    ms: int
    ports: tuple[int, ...]  # one motor, or left and right
    turn: int | Expr = 0
    degrees: int | Expr | None = None  # positive travel of the faster motor
    rotations: float | Expr | None = None
    seconds: Expr | None = None  # when computed, ms is its maximum

    guard: Guard | None = None
    second_speed: int | None = None  # two independent timed outputs

    def __post_init__(self):
        if self.second_speed is not None:
            if (type(self.second_speed) is not int or not 1 <= abs(self.second_speed) <= 100
                    or len(set(self.ports)) != 2 or self.measured or self.calculated
                    or self.turn or self.guard):
                raise ValueError("choose two distinct timed motors and nonzero speeds from -100 to 100")
        if not isinstance(self.speed, Expr) and (
                type(self.speed) is not int or not 1 <= abs(self.speed) <= 100):
            raise ValueError("speed must be a nonzero integer from -100 to 100")
        if not isinstance(self.turn, Expr) and (
                type(self.turn) is not int or not -200 <= self.turn <= 200):
            raise ValueError("turn must be an integer from -200 to 200")
        if self.calculated:
            return  # The brick checks both resolved operands before starting either motor.
        # The controller truncates the inner speed and travel to integers.
        # Only an explicit pivot should have a stationary wheel.
        ratio = abs(100 - abs(self.turn))
        if ratio and abs(self.speed) * ratio < 100:
            raise ValueError("inner speed rounds to zero. Increase speed or use a pivot")
        if self.degrees is not None and ratio and self.degrees * ratio < 100:
            raise ValueError("inner travel rounds to zero. Increase travel or use a pivot")

    @property
    def calculated(self) -> bool:
        return any(isinstance(v, Expr) for v in
                   (self.speed, self.turn, self.seconds, self.degrees, self.rotations))

    @property
    def measured(self) -> bool:
        return self.degrees is not None or self.rotations is not None

    @property
    def wire_turn(self) -> int:
        # Positive firmware turn makes the lower-numbered output faster.
        # Positive lesson turn makes the right wheel faster.
        if len(self.ports) == 1:
            return 0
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
    if isinstance(degrees, Expr) or isinstance(rotations, Expr):
        return Drive(speed, STEP_TIMEOUT_MS, ports, turn, degrees, rotations)
    if rotations is not None:
        rotations = finite_number(rotations, "rotations")
        degrees = rotations * 360
    else:
        degrees = finite_number(degrees, "degrees")
    # Zero means unlimited travel on the brick. Reject it after rounding.
    if not isfinite(degrees) or not 1 <= round(degrees) <= MAX_DEGREES:
        raise ValueError(f"travel must round to 1 through {MAX_DEGREES} motor degrees")
    return Drive(speed, STEP_TIMEOUT_MS, ports, turn, round(degrees), rotations)
