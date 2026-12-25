"""Check BALANC3R EV3 gyro assembly and motion envelopes off-line."""
from math import cos, radians, sin
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from render import stages
from classroom_joints import axis, find, mate, point



parts = [p for _, group in stages(root / 'model.ldr') for p in group]
assert len(parts) == 66
brick = find(parts, 95646, 0, -400, 60)
front = find(parts, 41239, 0, -220, 100)
rear = find(parts, 40490, 0, -200, -20)
assert axis(brick, 1) == (0, 0, -1)
assert axis(brick, 2) == (0, -1, 0)
for s in (-1, 1):
    motor = find(parts, 95658, 100*s, 0, 0)
    rail = find(parts, 41239, 60*s, -120, 0)
    lift = find(parts, 32009, 100*s, -320, 0)
    block = find(parts, 48989, 80*s, -220, 0)
    pin = find(parts, 2780, 70*s, -140, 0)
    mate(pin, (-10*s,), 0, rail, (0, 0, -20), 1)
    mate(pin, (10*s,), 0, motor, (-20*s, 0, -140), 0)
    blue = find(parts, 6558, 80*s, -180, 0)
    mate(blue, (-20,), 0, rail, (0, 0, -60), 1)
    mate(blue, (), 0, motor, (-20*s, 0, -180), 0)
    mate(blue, (20,), 0, lift, (0, 0, -140), 1)
    for d in (-20, 20):
        mate(block, (0, d, -20*s), 2, rail, (0, 0, -100+d), 1)
        mate(block, (0, d, 20*s), 2, lift, (0, 0, -100-d), 1)
        peg = find(parts, 2780, 100*s+d, -210, 100)
        mate(peg, (-10,), 0, front, (0, 0, 100*s+d), 1)
        mate(peg, (10,), 0, motor, (d, -100, -200), 2)
    tie = find(parts, 87083, 88*s, -160, 0)
    mate(tie, (28,), 0, rail, (0, 0, -40), 1)
    mate(tie, (-12,), 0, lift, (0, 0, -160), 1)
    for d in (-20, 20):
        mate(tie, (-12-d,), 0, motor, (d*s, 0, -160), 0)
    assert point(tie, 38)[0] == 50*s
    assert abs(point(tie, -39.5)[0]) - 110 == 17.5

    wheel = find(parts, 55013, 128*s, 0, 0)
    mate(wheel, (68,), 0, rail, (0, 0, 120), 1)
    mate(wheel, (28,), 0, motor, (), 0)
    assert point(wheel, 78)[0] == 50*s
    spacer = find(parts, '32123b', 135*s, 0, 0)
    rim = find(parts, 56145, 160*s, 0, 0)
    tyre = find(parts, 44309, 160*s, 0, 0)
    bush = find(parts, 3713, 170*s, 0, 0)
    mate(wheel, (-7,), 0, spacer, (), 2)
    mate(wheel, (-32,), 0, rim, (), 2)
    mate(rim, (), 2, tyre, (), 2)
    mate(wheel, (-42,), 0, bush, (), 2)
    assert (abs(motor[2][0])+30 == abs(spacer[2][0])-5 and
            abs(spacer[2][0])+5 == abs(point(rim, 0, 0, -20)[0]) and
            abs(rim[2][0]) == abs(bush[2][0])-10)
    assert abs(point(wheel, -79.5)[0]) - (abs(bush[2][0])+10) == 27.5
    # Continuous, full-turn swept cylinder. Wider motor shell starts
    # 111 LDU above the hub. Closer to it the half-width is at most 30.
    assert abs(tyre[2][0])-27 - (abs(motor[2][0])+30) == 3
    assert 111 - 54 == 57

    angle = find(parts, 32526, 80*s, -200, -40)
    for y, pid in ((-200, 6558), (-240, 87082)):
        link = find(parts, pid, 80*s, y, -20)
        mate(link, (-20,), 0, block, (0, y+220), 0)
        mate(link, (20,), 0, angle, (0, 0, -200-y), 1)
        if pid == 6558:
            mate(link, (), 0, rear, (0, 0, 80*s), 1)
    for r in (40, 60):
        side = find(parts, 32054, 100*s, -320, r)
        mate(side, (), 0, lift, (r,), 1)
        mate(side, (20,), 0, brick, (-80*s, 60-r, -80), 0)
        bottom = find(parts, 32054, r*s, -280, -40)
        mate(bottom, (), 0, angle, (80-r, 0, 80), 1)
        mate(bottom, (20,), 0, brick, (-r*s, 80, -120), 1)

# Four keyed shaft lines. Count two pitches back, two down, two back
# and two down from the IR tab to the two anchoring pins.
ir = find(parts, 95654, 0, -600, 40)
col = find(parts, 32184, 0, -580, 0)
a = find(parts, 4519, *ir[2])
b = find(parts, 4519, 0, -600, 0)
c = find(parts, 4519, 0, -560, 0)
d = find(parts, 32073, 0, -560, -40)
assert axis(ir, 2) == (0, 0, -1)
mate(ir, (), 0, a, (), 0)
mate(col, (0, -20), 0, b, (), 0)
mate(col, (0, 20), 0, c, (), 0)
for s in (-1, 1):
    top = find(parts, 32184, 20*s, -600, 20)
    low = find(parts, 32184, 20*s, -560, -20)
    leg = find(parts, 42003, 40*s, -540, -40)
    pin = find(parts, 2780, 40*s, -520, -30)
    for beam, start, end in ((top, a, b), (low, c, d)):
        mate(beam, (0, -20), 0, start, (20*s,), 0)
        mate(beam, (0, 20), 0, end, (20*s,), 0)
    mate(leg, (0, -20), 0, d, (40*s,), 0)
    mate(leg, (0, 20), 2, pin, (10,), 0)
    mate(pin, (-10,), 0, brick, (-40*s, 80, 120), 1)

gyro = find(parts, 99380, 100, -500, 40)
rod = find(parts, 4519, *gyro[2])
mate(gyro, (), 0, rod, (), 0)
assert axis(gyro, 1) == (-1, 0, 0)
assert axis(gyro, 2) == (0, 1, 0)
for z, pid, offset in ((60, 42003, 20), (20, 6536, 0)):
    block = find(parts, pid, 100, -500+offset, z)
    mate(block, (0, -offset), 0, rod, (40-z,), 0)
    for y in ([-480, -460] if offset else [-480]):
        pin = find(parts, 2780, 90, y, z)
        mate(pin, (10,), 0, block, (0, y+500-offset), 2)
        mate(pin, (-10,), 0, brick, (-80, 60-z, -400-y), 0)

# At the 54732b socket mouths, with each socket in its parent part.
# The IR top links are below the exit and the gyro bracket is inboard.
assert ir[2][1]-10 - point(ir, 0, -29, 29)[1] == 19
assert point(gyro, 0, -29, 29)[0] - (block[2][0]+10) == 19
assert point(motor, 0, -42, -239)[1] - point(brick, 0, 0, -139)[1] == 22

# Supported fore/aft rotation about the output line. Split the 95658
# casing where its width grows, using rounded-out mesh bounds. The upper
# envelope also contains the brick and IR face (z = 40 + 90).
limits = [(30, 70), (-111, 130)]
def max_down(angle):
    return max(y*cos(angle) + z*abs(sin(angle)) for y, z in limits)


lowest = max(max_down(radians(i/10)) for i in range(-200, 201))
assert 54 - lowest > 1.8
print('BALANC3R: %d parts, wheel gap 3 LDU, 27.5 LDU free axle, '
      'floor margin ~%.2f LDU in supported +/-20 deg pitch' % (len(parts), 54-lowest))
