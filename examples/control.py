"""Two closed-loop PC experiments and their stock EV3 measurement lessons."""

from itertools import product
from math import cos, degrees, radians, sin

from models import Balanc3r
from robot import brick_lesson


@brick_lesson(robot=Balanc3r)
def balance_log(robot):
    """Record actual controller inputs without attempting to balance a machine."""
    tick = 0
    while tick < 60:
        rate = robot.gyro_rate(2)
        key = robot.remote(4)
        robot.log(rate, key)
        tick += 1
        robot.wait(0.05)


def balance(keys, pattern=False, initial_tilt=3.0):
    """Simulate a pendulum on an accelerating axle, with ideal sensors at 100 Hz.

    Each IR sample covers half a second. Return one observation per sample.
    The state uses radians, metres and seconds. The model has no EV3 transport.
    """
    if pattern:
        # Top left starts a 12 second sequence, six half-second samples per move.
        keys = ([7] * 6 + [6] * 6 + [5] * 6 + [8] * 6) if 1 in keys else [0]
    tilt, rate, velocity, position, yaw = radians(initial_tilt), 0.0, 0.0, 0.0, 0.0
    rows = []
    for tick, key in enumerate(keys, 1):
        target = {5: 0.15, 8: -0.15}.get(key, 0)
        turn = {6: -0.6, 7: 0.6}.get(key, 0)
        for _ in range(50):
            if abs(tilt) > radians(30):
                raise ValueError("simulated fall outside the controller range")
            acceleration = 28 * tilt + 5 * rate + 1.8 * (velocity - target)
            acceleration = max(-4, min(4, acceleration))
            rate += (9.81 * sin(tilt) - acceleration * cos(tilt)) / 0.18 * 0.01
            tilt += rate * 0.01
            velocity += acceleration * 0.01
            position += velocity * 0.01
            yaw += turn * 0.01
        rows.append((tick * 500, key, round(degrees(tilt), 3), round(position, 3),
                     round(degrees(yaw), 2)))
    return rows


@brick_lesson(max_iterations=30)
def pid(robot):
    """Use tenths for gains. Clamp the integral and the final steering command."""
    previous = 0
    total = 0
    tick = 0
    while tick < 30:
        light = robot.reflection(3)
        error = light - 40
        total = max(-100, min(100, total + error))
        change = error - previous
        steering = max(-60, min(60, (15 * error + total + 5 * change) // 10))
        robot.log(light, error, total, change, steering)
        robot.drive(0.15, speed=20, turn=steering)
        previous = error
        tick += 1


@brick_lesson(motors="AB", max_iterations=30)
def hold_heading(robot):
    """Correct a clockwise-positive gyro error using a left-positive turn."""
    start = robot.angle(2)
    previous = 0
    total = 0
    tick = 0
    while tick < 30:
        heading = robot.angle(2)
        error = max(-90, min(90, heading - start))
        total = max(-100, min(100, total + error))
        change = error - previous
        steering = max(-60, min(60, (15 * error + total + 5 * change) // 10))
        robot.log(heading, error, steering)
        robot.drive(0.15, speed=30, turn=steering)
        previous = error
        tick += 1


@brick_lesson(motors="AB", max_iterations=12)
def gyro_turn(robot):
    start = robot.angle(2)
    heading = start
    while abs(heading - start) < 30:
        robot.drive(0.15, speed=10, turn=-200)
        heading = robot.angle(2)
        robot.log(start, heading)


def tune():
    """Compare gains against the same simulated bends and initial errors.

    The toy model has a one-sample steering lag. Use a common cost for all
    candidates. These scores describe this model only.
    """
    def score(gains):
        p, i, d = gains
        cost = 0
        for error in (-30, 20, 35):
            previous = total = lag = 0
            for bend in (0, 0, 0, 4, 4, 4, 4, 0, 0, -3, -3, -3, 0, 0, 0, 0, 0, 0, 0, 0):
                total = max(-100, min(100, total + error))
                raw = (p * error + i * total + d * (error - previous)) // 10
                steer = max(-60, min(60, raw))
                cost += error ** 2 + 0.01 * (steer - lag) ** 2
                previous = error
                error = max(-40, min(60, error + bend - round(lag / 5)))
                lag = steer
        return round(cost, 2)
    return sorted((score(gains), *gains) for gains in product(range(5, 36, 5), range(5), range(11)))
