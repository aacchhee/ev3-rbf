"""Small lesson fixtures for BENCH_PLAN.md. Importing this module never connects."""

from ev3lessons import Discovery
from models import robot_for
from robot import brick_lesson


@brick_lesson
def shade(r):
    shade = r.color(3)
    r.log(shade)
    r.show("Color ID", shade)


@brick_lesson
def sonar(r):
    mm = r.distance_mm(4)
    r.log(mm)
    r.show("Millimetres", mm)


@brick_lesson
def infrared(r):
    proximity = r.proximity(4)
    r.log(proximity)
    r.show("Relative IR", proximity)


@brick_lesson(robot=Discovery)
def gyro(r):
    start = r.angle(2)
    r.reset_heading()
    r.wait(1)
    idle = r.heading()
    r.show("Still", idle)
    r.wait(1)
    r.beep(440)
    r.wait(4)
    r.beep(660)
    before = r.heading()
    r.wait(1)
    control = r.heading()
    rate = r.gyro_rate(2)
    after = r.heading()
    r.wait(1)
    settled = r.heading()
    r.log(start, before, control, rate, after, settled)
    r.show("Control after final", control, after, settled)


@brick_lesson
def hand(r):
    r.reset_motor_angle("B")
    r.beep(440)
    r.wait(4)
    angle = r.motor_angle("B")
    r.log(angle)
    r.show("Motor degrees", angle)
    r.beep(880)


# Same logical encoder on a different socket. Neither lesson issues a motor command.
remap = brick_lesson(hand.__wrapped__, robot=robot_for("fll-3", ports={"B": "D"}))


@brick_lesson
def singleb(r):
    r.reset_motor_angle("B")
    r.beep(440)
    r.wait(1)
    r.motor("B", seconds=0.6, speed=15)
    travel = r.motor_angle("B")
    r.log(travel)
    r.show("B degrees", travel)
    r.beep(880)


@brick_lesson
def singlec(r):
    r.reset_motor_angle("C")
    r.beep(440)
    r.wait(1)
    r.motor("C", seconds=0.6, speed=15)
    travel = r.motor_angle("C")
    r.log(travel)
    r.show("C degrees", travel)
    r.beep(880)


@brick_lesson
def cancel(r):
    r.beep(440)
    r.wait(1)
    r.motor("B", seconds=2, speed=15)
    r.beep(880)


@brick_lesson
def home(r):
    r.beep(440)
    r.wait(1)
    r.home_motor("B", touch=1, speed=10, timeout=1.5)
    zero = r.motor_angle("B")
    r.log(zero)
    r.show("B home", zero)
    r.beep(880)


@brick_lesson
def target(r):
    r.reset_motor_angle("B")
    r.beep(440)
    r.wait(1)
    r.motor_to("B", 45, speed=15)
    travel = r.motor_angle("B")
    r.log(travel)
    r.show("B degrees", travel)
    r.beep(880)


@brick_lesson
def pair(r):
    r.beep(440)
    r.wait(1)
    r.motors("B", "C", seconds=0.6, first_speed=15, second_speed=15)
    r.beep(880)


@brick_lesson(robot=Discovery)
def bumper(r):
    r.beep(440)
    r.wait(1)
    r.drive_until_touch(speed=15, timeout=1.5)
    r.beep(880)


@brick_lesson
def straight(r):
    r.beep(440)
    r.wait(1)
    r.drive(0.6, speed=15)
    r.beep(880)


CASES = dict(shade=shade, sonar=sonar, infrared=infrared, gyro=gyro, hand=hand, remap=remap,
             singleb=singleb, singlec=singlec, cancel=cancel, home=home, target=target,
             pair=pair, bumper=bumper, straight=straight)


if __name__ == "__main__":
    # Reuse lesson.py's offline default, transfer checks and explicit motion gate.
    import lesson
    lesson.LESSONS.update(CASES)
    lesson.main()
