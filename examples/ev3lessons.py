"""One bounded exercise per additional EV3Lessons design. Simulated inputs only."""

import ev3lessons as build
from examples.community import follow_stripe, out_and_back
from robot import brick_lesson


droidbot_2 = brick_lesson(follow_stripe, robot=build.DroidBot2)
nxt_driving_base = brick_lesson(out_and_back, robot=build.NxtDrivingBase)


@brick_lesson(robot=build.Cor3)
def cor3(robot):
    if robot.button(2):
        robot.drive(degrees=90, speed=15)
        robot.dip()
        robot.drive(degrees=90, speed=-15)


@brick_lesson(robot=build.DroidBotJr)
def droidbot_jr(robot):
    # The infrared sensor sits at the rear, so the robot reverses towards what it sees.
    for _ in range(4):
        proximity = robot.proximity(4)
        robot.log(proximity)
        if proximity <= 25:
            robot.show("Blocked", proximity)
            break
        robot.drive(0.15, speed=-15)


@brick_lesson(robot=build.Homi3)
def homi3(robot):
    for _ in range(5):
        light = robot.reflection(1)
        turn = max(-55, min(55, 2 * (45 - light)))
        robot.log(light, turn)
        robot.drive(0.15, speed=15, turn=turn)


@brick_lesson(robot=build.Endeavour)
def endeavour(robot):
    for _ in range(5):
        contact = robot.pressed(1)
        mm = robot.distance_mm(4)
        robot.log(contact, mm)
        if contact or mm <= 200 or mm == 2550:
            robot.show("Stop", contact, mm)
            break
        robot.drive(0.15, speed=15)


@brick_lesson(robot=build.DrivingBas3)
def driving_bas3(robot):
    if robot.button(2):
        robot.try_fork()
        robot.drive(degrees=60, speed=-15)


@brick_lesson(robot=build.CompactBot)
def compact_bot(robot):
    if robot.button(2):
        robot.drive(degrees=40, speed=-15)
        robot.wait(0.2)
        robot.try_attachment()


@brick_lesson(robot=build.Cyberbot)
def cyberbot(robot):
    # Needs the color sensor on 3, which takes the place of the front motor.
    hit = robot.pressed(1)
    light = robot.reflection(3)
    robot.log(hit, light)
    if hit:
        robot.back_away()
    elif light < 40:
        robot.show("Dark", light)
    else:
        robot.drive(degrees=60, speed=15)


@brick_lesson(robot=build.NxtRov3r)
def nxt_rov3r(robot):
    for _ in range(4):
        left = robot.pressed(1)
        right = robot.pressed(2)
        robot.log(left, right)
        if left or right:
            robot.clear_bumper()
            break
        robot.drive(0.2, speed=15)


@brick_lesson(robot=build.NxtBot)
def nxtbot(robot):
    front = robot.pressed(1)
    rear = robot.pressed(2)
    robot.log(front, rear)
    if front and rear:
        robot.show("Both ends")
    elif front:
        robot.back_out()
    elif rear:
        robot.pull_away()


@brick_lesson(robot=build.NxtCampBot)
def nxt_camp_bot(robot):
    if robot.button(2):
        robot.nudge()
    else:
        robot.show("Enter to move")


@brick_lesson(robot=build.DomaBot)
def domabot(robot):
    contact = robot.pressed(1)
    robot.log(contact)
    if contact:
        robot.reverse()


@brick_lesson(robot=build.TripleTorque)
def triple_torque(robot):
    left = robot.reflection(1)
    right = robot.reflection(3)
    mm = robot.distance_mm(4)
    robot.log(left, right, mm)
    if max(left, right) >= 60:
        robot.show("Edge")
    elif mm == 2550:
        robot.show("No echo")
    elif mm <= 200:
        if robot.button(2):
            robot.try_flipper()
    else:
        robot.quarter_wheel()


@brick_lesson(robot=build.SimpleSuGo)
def simple_sugo(robot):
    """The outside ports see the ring. Leave the SumoEyes interface unused."""
    left = robot.reflection(1)
    right = robot.reflection(4)
    robot.log(left, right)
    if max(left, right) >= 60:
        robot.retreat()
    else:
        robot.show("Inside ring")


@brick_lesson(robot=build.SamBot)
def sambot(robot):
    left = robot.distance_mm(2)
    right = robot.distance_mm(4)
    robot.log(left, right)
    if max(left, right) == 2550 or min(left, right) < 150:
        robot.show("Check range")
    elif left + 50 < right:
        robot.face_left()
    elif right + 50 < left:
        robot.face_right()
    else:
        robot.show("Centered")


@brick_lesson(robot=build.FourWheelSumo)
def four_wheel_sumo(robot):
    light = robot.reflection(3)
    mm = robot.distance_mm(4)
    robot.log(light, mm)
    if light >= 60:
        robot.retreat()
    elif 200 < mm and mm < 2550:
        robot.drive(degrees=45, speed=15)


@brick_lesson(robot=build.FlipperSumo)
def flipper_sumo(robot):
    light = robot.reflection(3)
    key = robot.remote(4)
    robot.log(light, key)
    if light >= 60:
        robot.drive(degrees=45, speed=-15)
    elif key == 9:
        robot.try_flipper()
    elif key == 5:
        robot.drive(degrees=45, speed=15)


@brick_lesson(robot=build.Quadcopter)
def quadcopter(robot):
    """A tabletop exercise in mixing inputs. Leave the rotors stationary."""
    for _ in range(5):
        pitch = 0
        roll = 0
        if robot.button(1):
            pitch = 5
        elif robot.button(3):
            pitch = -5
        elif robot.button(5):
            roll = 5
        elif robot.button(4):
            roll = -5
        front = 20 - pitch
        rear = 20 + pitch
        left = 20 - roll
        right = 20 + roll
        robot.log(pitch, roll, front, rear, left, right)
        robot.show("Front rear", front, rear)
        robot.wait(0.2)


@brick_lesson(robot=build.Wytch3)
def wytch3(robot):
    key = robot.remote(4)
    robot.log(key)
    if key == 9:
        robot.twirl()
    elif key == 5:
        robot.drive(0.2, speed=15)


@brick_lesson(robot=build.Seesaw)
def seesaw(robot):
    if robot.button(2):
        robot.rock_once()


@brick_lesson(robot=build.Porter)
def porter(robot):
    key = robot.remote(4)
    robot.log(key)
    if key == 5:
        robot.step()
    elif key == 9:
        robot.steer_barrow()


@brick_lesson(robot=build.ImPossibleToo)
def im_possible_too(robot):
    if robot.button(2):
        robot.advance_crank()


@brick_lesson(robot=build.Roost3r)
def roost3r(robot):
    proximity = robot.proximity(4)
    robot.log(proximity)
    if proximity <= 25:
        robot.advance_crank()


@brick_lesson(robot=build.East3rBunny)
def east3r_bunny(robot):
    if robot.button(2):
        robot.twitch()
        robot.flex()
