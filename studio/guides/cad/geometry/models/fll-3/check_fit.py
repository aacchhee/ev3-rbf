"""Offline fit checks for both EasyBot wheel packs. Distances in LDraw units."""
from math import asin, atan2, cos, degrees, dist, hypot, radians, sin
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from render import stages


def point(part, *offset):
    _, _, origin, matrix = part
    return tuple(origin[i] + sum(matrix[3*i+j]*v for j, v in enumerate(offset)) for i in range(3))


def axis(part, column):
    return tuple(abs(a) for a in part[3][column::3])


def find(parts, number, x, y, z):
    matches = [p for p in parts if p[0] == str(number) and dist(p[2], (x, y, z)) < .001]
    assert len(matches) == 1, (number, x, y, z)
    return matches[0]


def mate(a, offset, col, b, other, second):
    assert dist(point(a, *offset), point(b, *other)) < .001, (a, b)
    assert dist(axis(a, col), axis(b, second)) < .00001, (a, b)


def project(x, y, z):
    # Approximate pinhole camera from 15 visible EV3, pin and motor landmarks.
    a, b, f = .718630, .622894, 1.581010
    depth = 1 + .000418614 * (x*sin(a)*cos(b) + y*sin(b) - z*cos(a)*cos(b))
    u = -x*cos(a) - z*sin(a)
    v = -x*sin(a)*sin(b) + y*cos(b) + z*cos(a)*sin(b)
    return 595.602 + f*u/depth, 191.361 + f*v/depth


def check(file, rim, tyre, radius, width, hub):
    groups = [rows for _, rows in stages(root / file)]
    parts = sum(groups, [])
    assert len(groups) == 10 and len(parts) == 38
    brick = find(parts, 95646, 0, 0, 0)
    tie = find(parts, 32524, 0, 100, -120)
    block = find(parts, 48989, 0, 120, -120)
    bridge = find(parts, 41239, 0, 120, -100)
    seat = find(parts, 92911, 0, 180, -140)
    ball = find(parts, 99948, *seat[2])
    assert point(seat, 0, 0, -10)[1] == 190
    assert ball[2][1] + 22.5 - 190 == 12.5  # exposed ball, independent of roll angle
    for s in (-1, 1):
        side = find(parts, 32526, 100*s, 80, 40)
        angle = find(parts, 55615, 120*s, 60, 40)
        link = find(parts, 48989, 120*s, 80, 60)
        motor = find(parts, 95658, 140*s, 140, 120)
        for i in (0, 40):
            pin = find(parts, 32054, 100*s, 0, 40+i)
            mate(side, (i, 0, 80), 1, pin, (), 0)
            mate(pin, (20, 0, 0), 0, brick, (-80*s, 0, -40-i), 0)
            mate(angle, (0, 20, i), 1, link, (0, i-20, 0), 0)
            mate(link, (0, i-20, 20*s), 2, motor, (0, -60, i-80), 0)
        pin = find(parts, 2780, 110*s, 20, 40)
        mate(pin, (10*s,), 0, angle, (0, -40, 0), 0)
        mate(pin, (-10*s,), 0, side, (0, 0, 60), 1)
        mate(link, (0, -20, -20*s), 2, side, (), 1)
        # Two distinct pilot holes and the rear motor lug form a triangle.
        a, b, c = [point(motor, *at)[1:] for at in ((0,-60,-80), (0,-60,-40), (-20*s,-20,-200))]
        assert abs((b[1]-a[1])*(c[0]-a[0]) - (c[1]-a[1])*(b[0]-a[0])) == 1600
        pin = find(parts, 32054, 120*s, 120, -100)
        mate(pin, (), 0, bridge, (0, 0, 120*s), 1)
        mate(pin, (20,), 0, motor, (-20*s, -20, -200), 2)
        pin = find(parts, 2780, 60*s, 90, -120)
        mate(pin, (-10,), 0, brick, (-60*s, 80, 120), 1)
        mate(pin, (10,), 0, tie, (0, 0, 60*s), 1)
        mate(block, (0, 20*s, -20), 2, tie, (0, 0, 20*s), 1)
        pin = find(parts, 2780, 20*s, 120, -110)
        mate(pin, (-10,), 0, block, (0, 20*s, 0), 0)
        mate(pin, (10,), 0, bridge, (0, 0, 20*s), 1)
        eye = find(parts, 87082, 20*s, 140, -120)
        mate(block, (0, 20*s, 20), 2, eye, (), 1)
        mate(eye, (-20,), 0, seat, (20*s, 0, 40), 1)

        shaft = find(parts, 44294, 180*s, 140, 120)
        wheel = find(parts, rim, 210*s, 140, 120)
        tread = find(parts, tyre, *wheel[2])
        mate(motor, (), 0, shaft, (-40*s,), 0)
        mate(shaft, (30*s,), 0, wheel, (), 2)
        mate(wheel, (), 2, tread, (), 2)
        for distance in (180, 200+hub):
            collar = find(parts, 3713, distance*s, 140, 120)
            mate(shaft, ((distance-180)*s,), 0, collar, (), 2)
        assert point(wheel, 0, 0, -20)[0] == 190*s
        assert 210 + hub <= 250  # rim seat starts at 190, outer collar ends at 210 + hub
        # Circular swept envelope for all wheel angles. Beyond |local X|=30
        # the motor housing starts at local z <= -111 in the pinned library.
        assert radius < 111 and 210 - width/2 > 140 + 30
        if s == -1:
            for yz, px in [((-40, 0), (715, 328)), ((0, 0), (714, 380)), ((0, 40), (670, 411))]:
                assert dist(project(*point(angle, -10, *yz)), px) < 4
        envelope = [project(210*s+t*width/2, 140+radius*cos(radians(i)),
                            120+radius*sin(radians(i)))[0] for t in (-1, 1) for i in range(360)]
        span = max(envelope)-min(envelope)
        assert (abs(span - (180 if s < 0 else 169)) < 7) == (rim == 56145)
        print(file, 'projected cylinder width', round(span, 1), 'px')

    # Solve down=(0,cos(theta),sin(theta)) at both wheel and ball tangencies.
    dy, dz = ball[2][1]-140, 120-ball[2][2]
    t = atan2(dy, dz) - asin((radius-22.5)/hypot(dy, dz))
    assert abs(dy*cos(t) - dz*sin(t) + 22.5-radius) < 1e-8
    length = dz*cos(t)+dy*sin(t)
    # Conditional support test, not a measured centre of mass. An affine map
    # from this region attains its extrema at the corners.
    bound = min(210*(1+((z-120)*cos(t)-(y-140)*sin(t))/length)-40
                for y in (-20, 180) for z in (-40, 40))
    assert bound > 30 and max((z-120)*cos(t)-(y-140)*sin(t)
                              for y in (-20, 180) for z in (-40, 40)) < 0
    print(file, 'pitch', round(degrees(t), 2), 'deg, lateral reserve', round(bound, 2), 'LDU')
    return groups


small = check('model.ldr', 56145, 44309, 54, 54, 20)
large = check('wheels.ldr', 56908, 41897, 70, 70, 40)
assert small[:5] + small[6:] == large[:5] + large[6:]
