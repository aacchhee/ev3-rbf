"""Protocol shared by the emitted lesson and its live monitor."""

from enum import IntEnum


# DATA8 globals in this order. Write the result last, after releasing motors.
MAGIC = 73
GLOBAL_BYTES = 4
SUCCESS_MS = 800
FAULT_MS = 2000
MOTION_LIMIT = 100
SENSOR_LIMIT = 500


def loop_message(limit: int) -> str:
    """Keep the number and English wording identical on the LCD and hosts."""
    return f"Loop limit hit ({limit})"


class Result(IntEnum):
    ACTIVE = 0
    DONE = 1
    NO_MOTOR = 2
    MIXED = 3
    LOST_MOTOR = 4
    DEADLINE = 5
    NO_TOUCH = 6
    TOUCH_TIMEOUT = 7
    NO_COLOR = 8
    LIGHT_TIMEOUT = 9
    NO_ROTATION = 10
    LOOP_LIMIT = 11
    MATH = 12
    PARAMETERS = 13
    WRONG_SENSOR = 14
    INVALID_SAMPLE = 15
    TARGET = 16
    SCREEN = 17
    # Only programs with several threads or decimals report these.
    VALUE = 18
    SPEED = 19
    ITEM = 20
    FULL = 21

    def valid_port(self, port: int) -> bool:
        """Device faults name a port. All other results carry zero."""
        if self in (Result.NO_MOTOR, Result.LOST_MOTOR, Result.NO_ROTATION,
                    Result.NO_TOUCH, Result.TOUCH_TIMEOUT, Result.NO_COLOR,
                    Result.LIGHT_TIMEOUT, Result.WRONG_SENSOR, Result.INVALID_SAMPLE):
            return 1 <= port <= 4
        return port == 0

    def message(self, port: int, *, limit: int | None = None) -> str:
        """ASCII text that fits one line of the brick display."""
        if self in (Result.NO_MOTOR, Result.LOST_MOTOR, Result.NO_ROTATION):
            motor = "ABCD"[port - 1]
            if self == Result.NO_ROTATION:
                return f"No rotation on {motor}"
            return f"No motor on {motor}" if self == Result.NO_MOTOR else f"Lost motor on {motor}"
        return {
            Result.MIXED: "Motor types differ",
            Result.DEADLINE: "Drive deadline",
            Result.LOOP_LIMIT: loop_message(limit) if limit is not None else "Loop limit reached",
            Result.TARGET: "Target not reached",
            Result.SCREEN: "Outside screen",
            Result.VALUE: "Number out of range",
            Result.SPEED: "Speed is zero",
            Result.ITEM: "No such list item",
            Result.FULL: "List is full",
            Result.MATH: "Arithmetic error",
            Result.PARAMETERS: "Invalid drive",
            Result.WRONG_SENSOR: f"Check sensor on {port}",
            Result.INVALID_SAMPLE: f"Bad sample on {port}",
            Result.NO_TOUCH: f"No touch on port {port}",
            Result.TOUCH_TIMEOUT: f"Touch timeout on {port}",
            Result.NO_COLOR: f"No color on port {port}",
            Result.LIGHT_TIMEOUT: f"Light timeout on {port}",
        }[self]
