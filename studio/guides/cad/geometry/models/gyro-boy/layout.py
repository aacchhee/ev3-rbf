"""Gyro Boy · independent stud coordinates from the 45544 LEGO diagrams.

The origin is the midpoint of the drive axle. +Z is forward, Y is down.
The stand sits behind the robot as in the last side elevation, page 119.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from home_steps import (Vec as V, X, Y, Z, U, BLACK, BLUE, RED, YELLOW, WHITE,
                        GREY, DARK, TAN)

FRONT, REAR = [.63, -.5, 1], [.74, -.48, -1]
TOP = [-.56, -1, .45]


def bent(b, pid, color, p, along, toe):
    """The long run of an angled Technic beam starts on its local Z axis."""
    b.part(pid, color, p, toe, along.cross(toe))


def stand(b):
    step = b.stage
    step(1, REAR)
    b.part(64179, GREY, (0, 3, -10))
    for s in (-1, 1):
        b.beam(7, (3*s, 3, -10), Z, X, GREY)
        for z in (-12, -8):
            b.pin((2.5*s, 3, z))
    step(2, TOP)
    base = V(0, 3, -10)
    for direction, colour in ((-Z, 2), (Z, RED), (X, BLUE), (-X, YELLOW)):
        for d in (4, 5):
            b.beam(3, base+direction*d, Y.cross(direction), direction, colour)
        for offset in (-1, 1):
            b.pin(base+direction*4+Y.cross(direction)*offset, -direction, 6558)
    step(3, REAR, 3)
    bent(b, 32348, WHITE, (1, 3, -11), U, Z)
    for y, z in ((3, -11), (-1.8, -8.6), (1, -11)):
        flat = (.8*Z+.6*U) if y == -1.8 else Y
        b.part(4519, GREY, (0, y, z), X, flat)
    b.part(32184, BLACK, (0, 2, -11), X, Y)
    step(4, FRONT, 3)
    along = .8*Z + .6*U
    bent(b, 32348, WHITE, (0, -1.2, -9.4), along, .8*U - .6*Z)
    for y, z in ((-1.2, -9.4), (-6, -7)):
        b.part(4519, GREY, (0, y, z), X, along if y == -1.2 else Y)
    b.pin((0, -4, -7), X, 6558)
    bent(b, 32348, WHITE, (-1, 3, -11), U, Z)
    step(5, [-.7, -.42, -1])
    for s in (-1, 1):
        for y in (0, 2):
            b.pin((s*1.5, y, -11), X, 3673)
        b.part(55615, GREY, (s*2, 2, -11))
        b.part(63869, GREY, (s, 1, -12), Y, X*s)
    step(6, REAR)
    for x in (-1, 1):
        bent(b, 32526, WHITE, (x, -6, -11), Z, Y)
    b.axle(3, (0, -6, -11))
    b.axle(5, (0, -6, -9))
    b.part(32184, BLACK, (0, -6, -10), X, Z)
    for s in (-1, 1):
        b.part(41669, WHITE, (s*2, -6, -9), U, X*s)


def drive(b):
    for s, start in ((-1, 7), (1, 10)):
        side = X*s
        eye = [s, -.46, .69]
        b.stage(start, eye, start)
        b.part(95658, WHITE, (s*3, 0, 0), X, -Z)
        # The red and black braces sit on different faces of the motor lug.
        b.beam(3, (s*4, -4, 3), Y, X)
        b.part(60483, BLACK, (s*4, -2, 4), -Y, -X)
        bent(b, 32140, RED, (s*2, -2, 4), U, -Z)
        b.pin((s*3.5, -3, 3), -side, 3749, TAN)
        for y in (-2, -4):
            b.pin((s*3.5, y, 3))
        b.pin((s*3, -5, 3))
        b.axle(2, (s*3, -2, 4))
        b.stage(start+1, eye, start+1)
        b.pin((s*5.1, 0, 0), side, 55013, DARK)
        b.wheel(57519, BLACK, (s*8.5, 0, 0), side)
        for pid, colour in ((56908, GREY), (41897, BLACK)):
            b.wheel(pid, colour, (s*6.5, 0, 0), side)
        for distance in (4.75, 5.25):
            b.wheel("4185a", DARK, (s*distance, 0, 0), side)
        # Steps 7 and 17 put the opposed pins on the horizontal diameter.
        # Their collars rest against the motor hub, inside both half discs.
        for z in (-1, 1):
            b.pin((s*4.5, 0, z), -side)
        b.stage(start+2, [.57, -1, .42], 7)
        for x, z in ((2, 5), (3, 5), (4, 5), (3, 1)):
            b.pin((s*x, -10.5, z), Y)
        b.pin((s*2, -11, 1), U, 6558)
        if s < 0:
            b.beam(7, (0, -11, 1), X, Y, GREY)
            b.beam(9, (0, -11, 5), X, Y, GREY)
    b.stage(13, TOP, 7)
    for s in (-1, 1):
        b.pin((s, -11.5, 1), Y)
        b.pin((s, -11.5, 5), Y, 3673)
        for y in (-7, -9):
            b.pin((s*4, y, 0), X*s, 6558)


def gyro(b):
    for s, n in ((-1, 14), (1, 15)):
        b.stage(n, [s, -.55, -1], n)
        for y in (-7, -9):
            # The 42003 fits between the two flanges of the motor at x=±3.
            b.part(42003, DARK, (s*3, y, -1), Y, Z)
        b.pin((s*3, -8.5, -2), U, 87083, DARK)
        b.part(63869, GREY, (s*3, -8, -2), Y, X*(-s))
        b.pin((s*2, -8, -2.5), Z)
        for y in (-7, -9):
            b.pin((s*2, y, -2), Z, 32054)
        if s < 0:
            b.beam(3, (-2, -8, -1), Y, Z, YELLOW)
        else:
            b.part(99380, WHITE, (2, -8, -1), -Z, X)
    b.stage(16, REAR, 7)
    for s in (-1, 1):
        for y in (-7, -9):
            # The axle end (+X locally) goes into the red bush, round end out.
            b.pin((s*2, y, -3.5), Z, 43093)
    b.beam(11, (0, -8, -3), X, Z, GREY)
    for s in (-1, 1):
        bent(b, 32526, GREY, (s*2, -6, -4), U, X*s)


def motor(b):
    b.stage(17, [-.8, -.6, 1], 17)
    b.part(99455, WHITE, (0, -12, -3.5), -X, Y)
    # Keep the motor's input socket on its native X/Y flats. Clock both
    # transverse outputs half a knob pitch from the input.
    b.part(32062, RED, (0, -12, -3.5), Z, X)
    b.part(32072, BLACK, (0, -12, -3), X, Y)
    for s in (-1, 1):
        b.pin((s*1.5, -11, -4))
        b.part(55615, GREY, (s*2, -10, -5), Y*s, Z)
    b.stage(18, REAR, 17)
    b.axle(7, (0, -10, -6))
    for s in (-1, 1):
        b.part(41669, WHITE, (s*3, -10, -6), U*s, X*s)
    b.part(95648, WHITE, (0, -10, -7), -X, U)
    b.stage(19, [-.68, -.73, -1], 7)
    b.axle(9, (0, -12, 0))
    b.wheel(3713, GREY, (0, -12, 0), X)
    for s in (-1, 1):
        b.part(42003, DARK, (s, -13, 0), X, U)
        b.part(63869, GREY, (s*2, -12, 0), X, Z)
    b.stage(20, TOP, 7)
    for s in (-1, 1):
        b.pin((s, -14, -.5), Z)
    b.beam(3, (0, -14, -1), X, Z, BLUE)
    b.part(57518, BLACK, (0, -12.2, 5.85), -X, U)
    b.part(57518, BLACK, (0, -10.84, 6.87), -X, .6*U+.8*Z)
    b.stage(21, REAR, 7)
    for s in (-1, 1):
        bent(b, 60484, BLACK, (s*2, -12, -2), -Z, Y)
        bent(b, 32140, RED, (s*3, -12, 0), -Z, Y)
        b.pin((s*2.5, -12, -3), X)
        flat = (Y+Z).unit()
        b.part(3705, BLACK, (s*2.5, -12, -2), X, flat)
        b.part(32072, BLACK, (s, -12, -2), flat, X.cross(flat))
        b.part(59443, RED, (s*4.5, -12, -2), flat, X.cross(flat))
    b.stage(22, [.68, .18, -1], 7)
    b.axle(3, (0, -11, -13))
    b.part(45590, BLACK, (0, -11, -13), Y, Z)
    for s in (-1, 1):
        b.part(32014, BLACK, (s*2, -11, -13), Y*s, X*s)
        b.axle(7, (s*2, -11, -9), Z)
        b.part(32013, BLACK, (s*2, -11, -5), Y, -X)
        b.pin((s*2, -11, -5), Y, 32054)


def head(b):
    # Follow the 3:4:5 triangles formed by the light and dark supports.
    up, out = .8*Y-.6*Z, .6*Y+.8*Z
    slope = .28*Y-.96*Z

    def post(s):
        bent(b, 32271, GREY, (s*3, -12, -4), U, -Z)
        bent(b, 60484, BLACK, (s*2, -14, -4), U, -Z)
        for y in (-14, -16):
            b.pin((s*2.5, y, -4))
        b.pin((s*2, -13, -4), -s*X, 6558)
        b.pin((s*2.5, -12, -4), s*X, 3749, TAN)
        b.part(87082, GREY, (s*4, -18.6, -4.8), X, Y)

    def link(s):
        # Hole 4 carries the red pivot. The toe seats on the 9L cross axle.
        bent(b, 6629, BLACK, (s*4, -18, -4), out, up)
        b.pin((s*4.5, -17.4, -3.2), X)
        b.pin((s*4.5, -13, 0), X)
        b.part(43093, BLUE, (s*3.5, -18, -4), s*X, up)
        b.pin((s*4, -15.6, -.8), s*X, 32054)

    def rail(s):
        bent(b, 32271, GREY, (s*5, -17.28, 4.96), slope, -.96*Y-.28*Z)
        # At the short end of the 32271 the key follows the toe, not the long rail.
        b.part(43093, BLUE, (s*4.5, -16.8, -2.4), s*X, up)
        bent(b, 32526, WHITE, (s*5, -21.8, -2.4), up, out)

    b.stage(23, [-1, -.45, -.65], 7)
    post(-1)
    b.stage(24, [-1, -.5, .57], 7)
    link(-1)
    b.stage(25, REAR, 7)
    for z in (-3, -5):
        b.axle(3, (0, -16, z))
        for s in (-1, 1):
            b.pin((s*2, -16, z), s*X, 32054)
    b.stage(26, [1, -.45, -.65], 7)
    post(1)
    b.stage(27, FRONT, 7)
    link(1)
    rail(1)
    for y, z in ((-21.8, -2.4), (-17, 4)):
        b.pin((4.5, y, z))
    b.stage(28, [.53, -.85, 1], 7)
    b.part("95646c01", WHITE, (0, -21, 2), -X, up)
    b.stage(29, [-1, -.5, .5], 7)
    for y, z in ((-21.8, -2.4), (-17, 4)):
        b.pin((-4.5, y, z))
    rail(-1)


def arms(b):
    # Shoulder gears share a transverse shaft. The forearms use a second
    # right triangle in the plane through the white bent liftarm.
    # Match the 45-degree flats of the transverse sleeves. This pose
    # keeps the same keyed orientation on both sides of the gear train.
    along, across = (Y+Z).unit(), (Z-Y).unit()
    for s, first in ((1, 30), (-1, 37)):
        side = X*s
        eye, other = [s, -.58, .72], [-s, -.4, .8]
        gear = V(s*5, -12, -2)
        centre = gear + side
        b.stage(first, eye, first)
        b.part(64179, GREY, gear+2*Y, Z, side)
        for i in (-1, 1):
            b.pin(gear + Z*i-.5*Y, Y)
        b.pin(gear+4*Y-2*Z, Z, 32054)
        b.part(99010, BLACK, centre, Z, side)
        b.part(99009, GREY, centre, along, side)
        root = centre + side
        for i in (-1, 1):
            b.pin(root+along*i, across, 6558)
        b.stage(first+1, eye, 7)
        b.part(32062, RED, centre-.5*side, side, along)
        b.part(32013, BLACK, root, across, side.cross(across))
        b.pin(root, across, 6558)
        b.beam(5, root-along-across, along, across, GREY)
        b.pin(root-2*along-1.5*across, -across, 43093)
        b.wheel(59443, RED, root-2*along-2.5*across, across)
        b.stage(first+2, [s, -.9, -.65], 7)
        pivot = root-2*along
        bent(b, 32348, WHITE, pivot, side, along)
        b.pin(pivot+.5*across, -across, 43093)
        b.beam(5, root-along+across, along, across, GREY)

        b.stage(first+3, eye, first+3)
        run = .6*side+.8*along
        outward = .8*side-.6*along
        joint = pivot+3*side+run-across
        start = joint+outward-run
        bent(b, 6629, BLACK, start, run, across)
        b.part(43093, BLUE, start-.5*outward, outward, run)
        b.pin(start+2*run-.5*outward, outward)
        b.part(48989, GREY, joint, outward, run)
        elbow = start+5*run
        front, down = .6*run+.8*across, .8*run-.6*across
        b.stage(first+4, eye, first+3)
        b.part(43093, BLUE, elbow+.5*outward, outward, down)
        for step in (1, 2):
            b.pin(elbow+step*front+.5*outward, outward)
        # Two parallel 3L axles pass through different rows (pp.92–96).
        b.part(41678, BLACK, elbow+outward+1.5*front-down, front, -outward*s)
        b.part(42003, DARK, elbow+outward-down, outward, -down)
        b.part(60483, BLACK, elbow+outward+1.5*front-2*down, front.cross(down), front)
        b.part(4519, GREY, elbow+outward+front-down, front, down)
        b.part(57518, BLACK, start+run-.85*across+1.2*outward, run*s, outward)
        b.stage(first+5, other, first+3)
        hand = elbow+2*front-down
        b.part(95650 if s > 0 else 95652, WHITE, hand, down*s, outward)
        b.part(43093, BLUE, hand-.5*down, down, outward)
        b.pin(hand-front-.5*down, down)
        b.part(87082, GREY, hand+front-down, down, outward)
        b.part(41678, BLACK, hand-.5*front-down+outward, front, -down*s)
        b.part(4519, GREY, hand-front-down+outward, front, down)
        b.stage(first+6, eye, 7 if s > 0 else 1)
        # The source arrow passes through the corner of the row of three.
        # The other two holes extend forward from the grey eye.
        b.part(87080 if s > 0 else 87086, BLACK, hand+front+outward-2*down,
               outward*s, -front)
