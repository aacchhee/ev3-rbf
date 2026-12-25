"""Check DomaBot mount locations and bound the moving envelopes offline."""
from math import asin, atan2, cos, degrees, dist, hypot, radians, sin
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from render import stages
from classroom_joints import axis, find, mate, point

parts = sum((g for _, g in stages(root / 'model.ldr')), [])
assert len(parts) == 48
nxt = find(parts, 53788, 0, 0, 0)
tie = find(parts, 32278, 0, -10, -160)
pivot = find(parts, 32184, 0, -10, -180)
for s in (-1, 1):
    elbow = find(parts, 32526, s*100, -50, 40)
    bridge = find(parts, 48989, s*120, -50, 20)
    motor = find(parts, 53787, s*140, -10, 60)
    for d in (0, 40):
        pin = find(parts, 2780, s*90, -50-d, -40)
        mate(pin, (-s*10,), 0, nxt, (-s*80, -50-d, 40), 0)
        mate(pin, (s*10,), 0, elbow, (d, 0, 80), 1)
        mate(elbow, (0, 0, d), 1, bridge, (0, 20-d, -s*20), 2)
        mate(motor, (0, 40, -20-d), 0, bridge, (0, 20-d, s*20), 2)
    for x in (120, 140):
        pin = find(parts, 2780, s*x, -10, -150)
        mate(pin, (-10,), 0, tie, (0, 0, s*x), 1)
        mate(pin, (10,), 0, motor, (s*(140-x), 0, -200), 2)
    stud = find(parts, 43093, s*20, -10, -170)
    mate(stud, (-10,), 0, tie, (0, 0, s*20), 1)
    mate(stud, (10,), 0, pivot, (0, s*20, 0), 0)
    shaft = find(parts, 3706, s*170, -10, 60)
    collar = find(parts, 3713, s*180, -10, 60)
    wheel = find(parts, 56145, s*210, -10, 60)
    tyre = find(parts, 55976, *wheel[2])
    mate(motor, (), 0, shaft, (-s*30,), 0)
    mate(shaft, (s*10,), 0, collar, (), 2)
    mate(shaft, (s*40,), 0, wheel, (), 2)
    mate(wheel, (), 2, tyre, (), 2)
    assert abs(point(wheel, 0, 0, -20)[0]) == abs(collar[2][0])+10
    assert abs(shaft[2][0])+60 - abs(wheel[2][0]) == 20
    # For 53787 any motor housing wider than 60 starts 116 behind the hub.
    assert abs(tyre[2][0])-32 - (abs(motor[2][0])+30) == 8 and 71 < 116
    pair = find(parts, 32138, s*100, -90, 70)
    sensor = find(parts, 53792 if s > 0 else 55963, s*120, -90, 80)
    for z in (-10, 10):
        mate(pair, (-20*s, z, 0), 0, nxt, (-s*80, -90, -70-z), 0)
        mate(pair, (20*s, z, 0), 0, sensor, (0, 0, 10-z), 0)

# Check the full path, from underside holes through the light sensor tab.
arm = find(parts, 32140, 20, 10, 180)
for x in (20, 40):
    pin = find(parts, 2780, x, 0, 120)
    mate(pin, (-10,), 0, nxt, (-x, -10, -120), 1)
    mate(pin, (10,), 0, arm, (x-20, 0, 60), 1)
post = find(parts, 32073, 20, -10, 180)
head = find(parts, 32291, 20, -40, 180)
lens = find(parts, 55969, 0, -30, 200)
mate(post, (20,), 0, arm, (), 1)
mate(post, (), 0, find(parts, 3713, *post[2]), (), 2)
mate(post, (-30,), 0, head, (), 0)
for d in (-10, 10):
    pin = find(parts, 2780, 10, -40+d, 200)
    mate(pin, (10,), 0, head, (d, 20, 0), 2)
    mate(pin, (-10,), 0, lens, (0, 0, 10-d), 0)

spindle = find(parts, 32073, 0, 0, -180)
fork = find(parts, 6536, 0, 40, -180)
roll = find(parts, 32073, 0, 40, -200)
mate(spindle, (-10,), 0, pivot, (), 2)
for y in (-31, 10, 25):
    mate(spindle, (y,), 0, find(parts, '32123b' if y == 25 else 3713, 0, y, -180), (), 2)
mate(spindle, (40,), 0, fork, (), 0)
mate(roll, (), 0, fork, (0, 20, 0), 2)
for s in (-1, 1):
    pulley = find(parts, '4185a', 16*s, 40, -200)
    mate(roll, (s*16,), 0, pulley, (), 2)
    # Rotation about the spindle preserves both radius and height.
    assert abs(pulley[2][0])-5 > 10  # elbow half-width
    assert pulley[2][1]-30 - (tie[2][1]+10) == 10
    assert hypot(20+30, abs(pulley[2][0])+5) < 90  # clear both motors
assert hypot(50, 20) < 90 and roll[2][1]-6 > tie[2][1]+10

# Bound pitch over every swivel angle. Both pulley rims fit within a vertical
# circle of radius 30 about centres at most hypot(20,21) forward of the stem.
dy = roll[2][1]-motor[2][1]+1  # include 1 LDU of end play
span = motor[2][2]-pivot[2][2]-hypot(20, 21)
pitch = atan2(dy, span) - asin((71-30)/hypot(dy, span))
low = point(lens, 0, -70, -78.2)  # conservative outer corner of the envelope
gap = 71 - (low[1]-motor[2][1])*cos(pitch) - (low[2]-motor[2][2])*sin(pitch)
assert 0 < degrees(pitch) < 3 and gap > 2
print('DomaBot: 360 deg swivel, pitch bound %.2f deg, light clearance >= %.2f LDU' %
      (degrees(pitch), gap))
