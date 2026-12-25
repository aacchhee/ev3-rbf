"""Bind a catalog build to the lesson compiler without changing its original class."""

from dataclasses import replace
import inspect
from types import MappingProxyType

from behaviors import behavior_for
from guidance import Approach, Inputs, KINDS, Navigation, check_wiring
from model_base import Mechanism
from motion import Drive, finite_number
from robot import _BrakeAll, _PORTS, brick_method, command
from vehicle import Geometry, TwoWheelVehicle


# Paired linkages have two synchronized shafts, but no wheel geometry.
_LINKAGES = {"puppy", "east3r-bunny", "dinosaur", "fll-gait"}
_REQUIRES = {
    **KINDS, "on_line": "color", "follow_line": "color", "drive_until_color": "color",
    "drive_until_dark": "color", "wait_for_reflection": "color", "drive_until_touch": "touch",
    "wait_for_touch": "touch", "drive_until_distance": "ultrasonic",
    "drive_until_proximity": "infrared", "reset_heading": "gyro", "heading": "gyro",
    "turn_to": "gyro",
}
_DUAL = {"follow_line_dual", "align_to_line", "at_intersection", "drive_until_intersection"}


class _Bound:
    """The code uses logical ports. Only the emitted actions see the cable map."""

    def __init__(self):
        super().__init__()
        self.sensors = self.sensor_roles
        if self.chassis in ("differential", "steered pair"):
            existing = getattr(self, "geometry", Geometry(None, None))
            diameter = self.dimensions.wheel_diameter or existing.wheel_diameter
            self.geometry = Geometry(diameter / abs(self.ratio) if diameter else None,
                                     self.dimensions.track_width or existing.track_width)

    def _sensor_port(self, method, port, default=None):
        logical = super()._sensor_port(method, port, default)
        return int(self.connections[str(logical)])

    def _encoder_port(self, port):
        super()._encoder_port(port)
        if port not in self.connections:
            raise ValueError(f"motor {port} is not configured for {self.profile.name}")
        return _PORTS[self.connections[port]]

    def _record(self, action):
        if isinstance(action, Drive):
            if self.passive:
                raise ValueError("this build leaves all outputs idle")
            ports = []
            for mask in action.ports:
                logical = "ABCD"[mask.bit_length() - 1]
                if logical not in self.connections:
                    raise ValueError(f"motor {logical} is not configured for {self.profile.name}")
                ports.append(_PORTS[self.connections[logical]])
            action = replace(action, ports=tuple(ports))
        elif isinstance(action, _BrakeAll) and self.passive:
            raise ValueError("this build leaves all outputs idle")
        super()._record(action)

    @classmethod
    def api(cls):
        """List the public lesson vocabulary for this build, including its methods."""
        names = {"button", "log"}
        names.update(name for name, kind in KINDS.items() if kind in cls.sensor_roles)
        for name in dir(cls):
            fn = inspect.getattr_static(cls, name)
            if not inspect.isfunction(fn) or not (getattr(fn, "__brick_command__", False)
                                                 or getattr(fn, "__brick_method__", False)):
                continue
            if name in _REQUIRES and _REQUIRES[name] not in cls.sensor_roles:
                continue
            if name in _DUAL and len(cls.sensor_roles.get("color", ())) < 2:
                continue
            if name in ("drive_until_obstacle", "obstacle_ahead") and not (
                    {"ultrasonic", "infrared"} & cls.sensor_roles.keys()):
                continue
            if cls.passive and name in ("motor", "motors", "stop_all", "home_motor", "motor_to"):
                continue
            if (cls.passive and name in ("motor_angle", "reset_motor_angle")
                    and not getattr(cls, "encoder_inputs", None)):
                continue
            if name == "motors" and sum(k in "ABCD" for k in cls.connections) < 2:
                continue
            if name == "home_motor" and "touch" not in cls.sensor_roles:
                continue
            if name == "check_linkage" and "A" not in cls.connections:
                continue
            names.add(name)
        return tuple(sorted(names))

    @classmethod
    def signature(cls, name):
        """Show the logical input default actually used by the compiler."""
        if name not in cls.api():
            raise ValueError(f"unavailable method {name}")
        signature = inspect.signature(getattr(cls, name))
        params = list(signature.parameters.values())[1:]
        if name in KINDS:
            params[0] = params[0].replace(default=cls.sensor_roles[KINDS[name]][0])
        return signature.replace(parameters=params)


class _BodyMotion:
    """Adapt ideal wheel paths while keeping raw drive() in motor coordinates."""

    def _path(self, *, degrees, speed, turn=0):
        self.move(degrees=degrees, speed=speed, turn=turn)

    def _control(self, drive):
        if self.ratio < 0:
            drive = replace(drive, speed=-drive.speed)
        self._record(drive)

    @command
    def move(self, seconds=None, *, speed=25, turn=0, degrees=None, rotations=None):
        """Use body-forward speed with motor units and constant steering."""
        if type(speed) is not int or type(turn) is not int or not -200 <= turn <= 200:
            raise ValueError("use integer speed and steering from -200 to 200")
        if self.ratio < 0:
            speed = -speed
        if self.profile.lesson == "fll-reverse":
            # The left motor is mounted backwards. Invert just its wheel velocity.
            if turn >= 0:
                turn = 200 - turn
            else:
                turn, speed = -200 - turn, -speed
        self.drive(seconds, speed=speed, turn=turn, degrees=degrees, rotations=rotations)


class _Paths(_BodyMotion):
    drive_straight = TwoWheelVehicle.drive_straight
    drive_turn = TwoWheelVehicle.drive_turn


class _Straight:
    drive_straight = TwoWheelVehicle.drive_straight

    def _path(self, *, degrees, speed, turn=0):
        self.drive(degrees=degrees, speed=-speed if self.ratio < 0 else speed)

    def _control(self, drive):
        self._record(replace(drive, speed=-drive.speed) if self.ratio < 0 else drive)


def _wiring(model, ports):
    mapping = {key: key for key in model.wiring}
    seen = set()
    for old, new in ({} if ports is None else ports).items():
        source = str(old) if type(old) is int else old
        target = str(new) if type(new) is int else new
        if source not in mapping or type(target) is not str or source in seen:
            raise ValueError(f"unknown port in mapping {source!r} to {target!r}")
        seen.add(source)
        mapping[source] = target
    sensors, motors = {}, []
    for p, kind in model.wiring.items():
        if p in "ABCD":
            motors.append(mapping[p])
        else:
            if mapping[p] not in ("1", "2", "3", "4"):
                raise ValueError("map inputs to inputs 1 to 4")
            sensors.setdefault(kind, []).append(int(p))
    # Dual controllers use the outside sensors. Three-range builds face forward on 4.
    for kind, logical in sensors.items():
        order = (4, 1, 2, 3) if kind == "ultrasonic" else (1, 4, 3, 2)
        sensors[kind] = tuple(sorted(logical, key=order.index))
    check_wiring({k: tuple(int(mapping[str(p)]) for p in v) for k, v in sensors.items()}, motors)
    return MappingProxyType(mapping), MappingProxyType(sensors)


def configure(model, *, ports=None, wheel_diameter=None, track_width=None, gear_ratio=None):
    """Return a subclass for one catalog entry. No discovery or device access."""
    from examples.catalog import DEMOS

    mapping, sensors = _wiring(model, ports)
    original = model.robot
    passive = not getattr(original.motor, "__brick_command__", False)
    if passive:
        chassis = "input only"
    elif issubclass(original, Mechanism):
        chassis = "mechanism"
    elif model.lesson in _LINKAGES:
        chassis = "paired linkage"
    elif model.lesson in ("rac3r", "formula-ev3"):
        chassis = "steered pair"
    else:
        chassis = "differential"
    if chassis not in ("differential", "steered pair") and any(
            x is not None for x in (wheel_diameter, track_width, gear_ratio)):
        raise ValueError("wheel geometry requires a wheel drive")
    if chassis == "steered pair" and track_width is not None:
        raise ValueError("use the steering linkage on RAC3R")
    if gear_ratio is None:
        gear_ratio = -3 if model.lesson == "triple-torque" else 1
    ratio = finite_number(gear_ratio, "gear_ratio")
    if not ratio:
        raise ValueError("gear_ratio must be nonzero")
    dimensions = Geometry(wheel_diameter, track_width)
    base = [_Bound]
    behavior = behavior_for(model.lesson)
    if behavior is not None:
        base.append(behavior)
    if chassis == "differential":
        if not issubclass(original, Navigation):
            base.extend((Navigation, _Paths))
        else:
            base.append(_BodyMotion)
    elif chassis == "steered pair":
        base.extend((Approach, _Straight))
    else:
        base.append(Inputs)
    base.append(original)

    demo = DEMOS[model.lesson].lesson
    mission = brick_method(demo.__wrapped__)
    mission.__brick_iterations__ = demo.max_iterations
    physical = replace(model, wiring={mapping[p]: kind for p, kind in model.wiring.items()},
                       optional="".join(mapping[p] for p in model.optional))
    return type(original.__name__, tuple(base), {
        "__module__": original.__module__, "__doc__": model.name,
        "profile": physical, "connections": mapping, "sensor_roles": sensors,
        "passive": passive, "chassis": chassis, "ratio": ratio, "dimensions": dimensions,
        "mission": mission,
    })
