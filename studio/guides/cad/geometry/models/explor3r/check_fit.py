"""Check EXPLOR3R bearings, sloped pins, mast, hinge and alternative module offline."""
from math import asin, atan2, cos, hypot, radians, sin
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from render import stages
from classroom_joints import find, mate, point


main = [g for _, g in stages(root / 'model.ldr')]
option = [g for _, g in stages(root / 'colour.ldr')]
assert main[:13] == option[:13]
parts, colour = sum(main, []), sum(option, [])
assert (len(parts), len(colour)) == (100, 79)
frame = find(parts, 64179, 0, 0, 80)
brick = find(parts, 95646, 0, -156, -68)
head = find(parts, 95654, 0, -304, -272)
mount = find(parts, 63869, 0, -160, -240)
upper = find(parts, 4519, *head[2])
lower = find(parts, 4519, *mount[2])
mate(head, (), 0, upper, (), 0)
mate(mount, (), 0, lower, (), 0)

fork = find(parts, 32034, 0, 10, -240)
stem = find(parts, 55013, 0, -57, -240)
roller = find(parts, 32073, 0, 30, -300)
mate(stem, (67,), 0, fork, (), 0)
assert point(stem, 78)[1] - (fork[2][1]+10) == 1
for y in (-5, -40, -60, -80):
    b = find(parts, '32123b' if y == -5 else 3713, 0, y, -240)
    mate(b, (), 2, stem, (57+y,), 0)

for s in (-1, 1):
    rail = find(parts, 32278, 80*s, 0, -40)
    drive = find(parts, 95658, 120*s, 0, 0)
    axle = find(parts, 55013, 148*s, 0, 0)
    slope = find(parts, 32271, 100*s, -156, 32)
    for d in (-20, 20):
        stop = find(parts, 32054, 80*s, 0, 80+d)
        mate(stop, (), 0, rail, (0, 0, 120+d), 1)
        mate(stop, (20,), 0, frame, (-d, 0, 60*s), 2)
        pin = find(parts, 2780, 90*s, 0, -160+d)
        mate(pin, (-10*s,), 0, rail, (0, 0, -120+d), 1)
        mate(pin, (10*s,), 0, drive, (-20*s, 0, -160+d), 0)
    mate(axle, (68,), 0, rail, (0, 0, 40), 1)
    mate(axle, (28,), 0, drive, (), 0)
    assert point(axle, 78)[0] == 70*s
    rim = find(parts, 56145, 180*s, 0, 0)
    mate(axle, (-32,), 0, rim, (), 2)
    mate(rim, (), 2, find(parts, 44309, *rim[2]), (), 2)
    mate(axle, (-7,), 0, find(parts, '32123b', 155*s, 0, 0), (), 2)
    mate(axle, (-42,), 0, find(parts, 3713, 190*s, 0, 0), (), 2)
    assert abs(point(rim, 0, 0, -20)[0]) == 160
    assert abs(rim[2][0])-27 - (abs(drive[2][0])+30) == 3
    for y, z, along, row in [(-76, -28, 100, 40), (-108, -4, 60, 0)]:
        pin = find(parts, 32054, 100*s, y, z)
        mate(pin, (), 0, slope, (0, 0, along), 1)
        mate(pin, (20,), 0, brick, (-80*s, row, -80), 0)
    pin = find(parts, 2780, s*110, -60, -40)
    mate(pin, (-10*s,), 0, slope, (0, 0, 120), 1)
    mate(pin, (10*s,), 0, drive, (0, -60, -40), 0)
    pin = find(parts, 43093, s*110, -60, -80)
    mate(pin, (10,), 0, slope, (32, 0, 144), 1)
    mate(pin, (-10,), 0, drive, (0, -60, -80), 0)

    mast = find(parts, 32271, 20*s, -304, -272)
    mate(mast, (), 1, upper, (20*s,), 0)
    mate(mast, (32, 0, 144), 1, lower, (20*s,), 0)
    pin = find(parts, 32054, 20*s, -148, -224)
    mate(pin, (), 0, mount, (20*s, 20, 0), 2)
    mate(pin, (20,), 0, brick, (-20*s, 80, 120), 1)

    side = find(parts, 32140, 41*s, 10, -240)
    cross = find(parts, 32062, 30*s, 10, -240)
    mate(cross, (-10*s,), 0, fork, (0, 0, 20*s), 2)
    mate(cross, (11*s,), 0, side, (), 1)
    mate(roller, (41*s,), 0, side, (20, 0, 60), 1)
    mate(roller, (5*s,), 0, find(parts, '4185a', 5*s, 30, -300), (), 2)
    bush = find(parts, 3713, 20*s, 30, -300)
    mate(roller, (20*s,), 0, bush, (), 2)
    assert abs(side[2][0])-10 - (abs(bush[2][0])+10) == 1
    assert 50 - (abs(side[2][0])-10) == 19  # nominal axle insertion
    h = -20 if s == 1 else -100
    bracket = find(parts, 42003, 20*s, h, -240)
    beam = find(parts, 32278, 0, h, -220)
    mate(stem, (57+h,), 0, bracket, (0, -20, 0), 0)
    for r in (20, 40):
        pin = find(parts, 2780, r*s, h, -230)
        mate(pin, (10,), 0, beam, (0, 0, r*s), 1)
        mate(pin, (-10,), 0, bracket, (0, r-20, 0), 2)
    for d in (-20, 20):
        pin = find(parts, 2780, (120+d)*s, h, -210)
        mate(pin, (-10,), 0, beam, (0, 0, (120+d)*s), 1)
        mate(pin, (10,), 0, drive, (d*s, h, -200), 2)

# Continuous swivel envelope. Pulley tops and fork stay below both ties.
assert roller[2][1] - 30 - (-20+10) == 10
assert hypot(51, 69) < 90 and hypot(10, 90) < hypot(90, 40)
# The colour lens uses the worst possible forward caster projection.
t = atan2(31, 240-hypot(10,60)) - asin((54-30)/hypot(31, 240-hypot(10,60)))
lens = find(colour, 95650, 0, -40, 120)
cross = find(colour, 32073, *lens[2])
mate(lens, (), 0, cross, (), 0)
low = point(lens, 0, -69, -70)
gap = 54 - low[1]*cos(t) - low[2]*sin(t)
assert gap > 16.6
for s in (-1, 1):
    sleeve = find(colour, 32013, s*20, -40, 120)
    peg = find(colour, 43093, s*20, -10, 120)
    mate(sleeve, (), 0, cross, (s*20,), 0)
    mate(peg, (10,), 0, sleeve, (0, 0, -20), 2)
    mate(peg, (-10,), 0, frame, (-40, 0, s*20), 1)

touch = find(parts, 95648, 0, -20, 140)
shaft = find(parts, 32073, *touch[2])
mate(shaft, (), 0, touch, (), 0)
hinge = (0, -100, 200)


def swing(x, dy, dz):
    a = radians(16)
    return x, -100 + cos(a)*dy - sin(a)*dz, 200 + sin(a)*dy + cos(a)*dz


bottom = find(parts, 32073, *swing(0, 60, 20))
centre = find(parts, 32523, *swing(0, 40, 20))
blue = find(parts, 6558, *swing(0, 20, 20))
mate(bottom, (), 0, centre, (0, 0, 20), 1)
mate(blue, (), 0, centre, (0, 0, -20), 1)
for s in (-1, 1):
    lug = find(parts, 6536, 40*s, -20, 140)
    pin = find(parts, 2780, 40*s, 0, 130)
    mate(pin, (-10,), 0, frame, (-40, 0, 40*s), 0)
    mate(pin, (10,), 0, lug, (0, 20, 0), 2)
    mate(lug, (), 0, shaft, (40*s,), 0)
    rail = find(parts, 32316, 20*s, -20, 160)
    mate(rail, (0, 0, -20), 1, shaft, (20*s,), 0)
    fixed = find(parts, 32526, 40*s, -100, 200)
    for d in (0, 40):
        pin = find(parts, 6558, 0, -20, 120+d)
        mate(pin, (), 0, touch, (0, 0, 20-d), 0)
        mate(pin, (20*s,), 0, rail, (0, 0, d-40), 1)
    for d in (0, 20):
        pin = find(parts, 2780, 30*s, -20, 200-d)
        mate(pin, (-10*s,), 0, rail, (0, 0, 40-d), 1)
        mate(pin, (10*s,), 0, fixed, (d, 0, 80), 1)
    movable = find(parts, 32140, *swing(20*s, 60, 20))
    bearing = find(parts, 3673, 30*s, *hinge[1:])
    mate(bearing, (10*s,), 0, fixed, (), 1)
    mate(bearing, (-10*s,), 0, movable, (20, 0, 60), 1)
    mate(movable, (), 1, bottom, (20*s,), 0)
    mate(movable, (0, 0, 40), 1, blue, (-20*s,), 0)
    wing = find(parts, 64393 if s > 0 else 64681, *swing(40*s, 60, 40))
    stud = find(parts, 2780, *swing(30*s, 40, 20))
    mate(wing, (20*s, 0, 0), 2, bottom, (40*s,), 0)
    mate(wing, (20*s, -20, 0), 2, stud, (10*s,), 0)
    mate(stud, (-10*s,), 0, movable, (0, 0, 20), 1)

# 99386 button lip extends 7.5 up from its axis. Transform its upper rim
# into arm coordinates and compare to the rear face of the central 3L beam.
def gap_at(angle):
    a = radians(angle)
    return 20-9 - (20*cos(a)-32.5*sin(a))


assert gap_at(16) > .73 and gap_at(14.8) < 0 < gap_at(14.9)
travel = -gap_at(10)/cos(radians(10))
assert 3 < travel < 3.2
for i in range(100, 161):
    a = radians(i/10)
    assert 10*cos(a)+11*sin(a) > 9  # wing behind edge vs fixed upright
    assert 10*cos(a)-11*sin(a) < 11  # sensor case vs swinging arm
    assert 20 < 32.5*cos(a)+20*sin(a) < 60  # contact within straight face
print('EXPLOR3R: both variants, colour gap %.2f LDU, bumper gap %.2f LDU, '
      'button travel to 10 deg %.2f LDU' % (gap, gap_at(16), travel))
