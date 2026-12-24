"""Percent and raw integer readings on a stock EV3."""

from dataclasses import dataclass

import ev3_dc as ev

from outcomes import Result


@dataclass(frozen=True)
class Sensor:
    type_ids: tuple[int, ...]
    missing: Result
    timeout: Result
    mode: int = 0
    unit: str = "%"
    minimum: int = 0
    maximum: int = 100
    poll_ms: int = 100
    raw_count: int = 0  # zero uses INPUT_READ percent, otherwise READEXT DATA_RAW


TOUCH = Sensor((ev.EV3_TOUCH, ev.NXT_TOUCH), Result.NO_TOUCH, Result.TOUCH_TIMEOUT)
REFLECTION = Sensor((ev.EV3_COLOR,), Result.NO_COLOR, Result.LIGHT_TIMEOUT)


def _raw(kind, mode, unit, maximum, minimum=0, count=1):
    return Sensor((kind,), Result.WRONG_SENSOR, Result.INVALID_SAMPLE, mode, unit,
                  minimum, maximum, raw_count=count)


# Pin the device type as well as the mode. These ranges describe EV3 UART data.
SOURCES = {
    "pressed": (TOUCH, 1),
    "reflection": (REFLECTION, 3),
    "color": (_raw(ev.EV3_COLOR, 2, "color ID", 7), 3),
    "distance_mm": (_raw(ev.EV3_ULTRASONIC, 0, "mm", 2550), 4),
    "angle": (_raw(ev.EV3_GYRO, 0, "degrees", 32767, -32767), 2),
    "gyro_rate": (_raw(ev.EV3_GYRO, 1, "deg/s", 32767, -32767), 2),
    "proximity": (_raw(ev.EV3_IR, 0, "relative", 100), 4),
    "remote": (_raw(ev.EV3_IR, 2, "button code", 11), 4),
}
BEACON = _raw(ev.EV3_IR, 1, "relative", 100, -25, count=2)
GROUPS = {
    "beacon": (BEACON, 4),
    "rgb": (_raw(ev.EV3_COLOR, 4, "raw", 1023, count=3), 3),
    "remote_channels": (_raw(ev.EV3_IR, 2, "button code", 11, count=4), 4),
}
