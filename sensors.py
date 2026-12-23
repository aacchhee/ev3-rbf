"""Percent readings on a stock EV3. Modes and units are part of each definition."""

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


TOUCH = Sensor((ev.EV3_TOUCH, ev.NXT_TOUCH), Result.NO_TOUCH, Result.TOUCH_TIMEOUT)
REFLECTION = Sensor((ev.EV3_COLOR,), Result.NO_COLOR, Result.LIGHT_TIMEOUT)
