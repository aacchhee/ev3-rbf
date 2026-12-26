"""Recreate Porter from the illustrated instructions. Python 3.10+, no network."""
from math import cos, sin, radians, atan2, asin, degrees, sqrt
from pathlib import Path
import json


def basis(code):
    """Local axes expressed in world coordinates, capitals point backwards."""
    return sum(zip(*[[(1 if k.islower() else -1) * int(k.lower() == c)
                      for c in 'xyz'] for k in code]), ())


def tilt(code, degrees):
    """Rotate around the X axis."""
    c, s = cos(radians(degrees)), sin(radians(degrees))
    m = basis(code) if isinstance(code, str) else code
    return (*m[:3], *(c*a - s*b for a, b in zip(m[3:6], m[6:])),
            *(s*a + c*b for a, b in zip(m[3:6], m[6:])))


def part(number, color, x, y, z, orientation='xyz'):
    matrix = basis(orientation) if isinstance(orientation, str) else orientation
    # Incline the entire cart as one rigid assembly, as in the side view on page 17.
    c, s = cos(radians(-15)), sin(radians(-15))
    y, z = c*y - s*z, s*y + c*z
    matrix = tilt(matrix, -15)
    a, b, c, d, e, f, g, h, i = matrix
    assert abs(a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) - 1) < 1e-7, (number, orientation)
    values = ' '.join(f'{v:.6f}'.rstrip('0').rstrip('.') if abs(v) > 1e-6 else '0'
                      for v in (x, y, z, *matrix))
    line = f'1 {color} {values} {number}.dat'
    assert line not in placements
    placements.append(line)


black, blue, green, red, yellow, white, tan, dark_tan, grey, dark = 0, 1, 2, 4, 14, 15, 19, 28, 71, 72
rows = ['0 Porter - reconstructed reference assembly',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Young-jun Yi, Funers / JUNA Studio',
        '0 Original design by Young-jun Yi, Funers / JUNA Studio. Hosted by EV3Lessons.com.',
        '0 Brick Studio adaptation under CC BY-NC-SA 4.0. See AUDIT.md for changes.',
        '0 https://archive.ev3lessons.com/web/ev3lessons-v4.9.0/contributorfaq.html',
        '0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
        '0 https://ev3lessons.com/RobotDesigns/instructions/Porter.pdf',
        '0 See AUDIT.md for placement assumptions. +Y down.']
placements = []


def beam(n, color, x, y, z, angle=0):
    """The first hole is (x,y,z). Positive angles pitch a beam down."""
    ids = {3: 32523, 5: 32316, 7: 32524, 9: 40490, 11: 32525, 13: 41239, 15: 32278}
    d = (n-1)*10
    part(ids[n], color, x, y + d*sin(radians(angle)), z + d*cos(radians(angle)),
         tilt('yXz', -angle))


def pin(pid, color, x, y, z):
    part(pid, color, x, y, z, 'xyz' if x > 0 else 'XyZ')


def leg_angle(s):
    # First printed pose is upright. The other closes the same 5-pitch
    # crank link from the leading motor pin to the moving leg pivot.
    return 90 if s == 1 else degrees(atan2(20,100)+asin(52/sqrt(10400)))


def crank(s):
    part(43093, blue, s*30, 0, 0, 'XyZ' if s>0 else 'xyz')
    beam(3, black, 40*s, 0, 0, 180 if s == 1 else 0)
    pin(3673, grey, 50*s, 0, -40*s)
    a = radians(leg_angle(s))
    end_y, end_z = -100 + 100*sin(a), 60 + 100*cos(a)
    pitch = atan2(end_y, end_z + 40*s)
    beam(9, black, 60*s, -20*sin(pitch), -40*s - 20*cos(pitch), degrees(pitch))

def leg(s):
    # The first studded axle hangs the leg from the rail. The second
    # retains the other thigh at the rod end, five holes below its top.
    angle = leg_angle(s)
    rise = 160*sin(radians(angle))
    run = 160*cos(radians(angle))
    pitch = atan2(-100 + rise*.625, 60 + run*.625 + 40*s)
    dy, dz = sin(pitch), cos(pitch)
    roll = degrees(pitch)
    # Lower both outer pins to thigh hole 3 so the tie clears the top
    # stud as the leg folds. Two pitches along each eight-pitch thigh.
    tie_y, tie_z = rise/4, run/4
    for i in (0, 1):
        y = -100 + 40*i*dy
        z = 60 + 40*i*dz
        beam(9, black, 80*s, y, z, angle)
        py, pz = y + i*rise*.625, z + i*run*.625
        pin(6587, dark_tan, 60*s, py, pz)
        retainers.append((40*s, py, pz))
        pin(2780, black, 90*s, y + tie_y, z + tie_z)
    # On the L-beam itself use round holes 2 and 4, counted from the cross hole.
    part(32140, black, 100*s, -100 + tie_y - 20*dy, 60 + tie_z - 20*dz,
         tilt('Yxz', -roll))
    pin(32556, tan, s*80, -100 + rise*.625, 60 + run*.625)
    part(43093, blue, s*90, -100 + rise*.5, 60 + run*.5,
         'xyz' if s > 0 else tilt('XyZ', -angle))
    part(60483, black, s*100, -100 + rise*.5, 60 + run*.5, tilt('yXz', -angle))
    # Both knees, the upper tie and the feet follow the same two-pitch
    # separation as the two connections on the moving rod.
    knee_y, knee_z = -100 + rise, 60 + run
    for i in (0, 1):
        y, z = knee_y + 40*i*dy, knee_z + 40*i*dz
        beam(7, black, s*60, y, z, 90 + roll)
        part(4519, grey, s*70, y, z)
        for x in (45, 95):
            part('32123b', yellow, s*x, y, z, 'Zyx')
    heel_y, heel_z = knee_y + 120*dz, knee_z - 120*dy
    for x in (40, 80):
        part(32140, black, s*x, heel_y + 60*dy, heel_z + 60*dz, tilt('YXZ', -roll))
    for i in (0, 1):
        pin(6558, blue, s*60, heel_y + 40*i*dy, heel_z + 40*i*dz)
    pin(6558, blue, s*60, heel_y - 20*dz, heel_z + 20*dy)


retainers = []
# Geometry from page 7. Large motor, brackets, upper rails and first crank.
part(95658, white, 0, 0, 0, 'xZy')
for s in (-1, 1):
    part(32526, black, s*40, -180, 0, 'zxy')
    pin(6558, blue, s*40, -180, 0)
    pin(2780, black, s*30, -140, 0)
    pin(43093, blue, s*50, -160, 0)
    for z in (20, 40):
        pin(2780, black, s*50, -100, z)
    beam(13, black, s*60, -100, 0)
    for z in (200, 220):
        pin(6558, blue, s*80, -100, z)
crank(1)

# Geometry from page 4. First leg, pivots and foot.
leg(1)


def bow(s):
    part(32009, black, 60*s, -320, 0, 'zXY')
    part(32009, black, 80*s, -260, 0, 'zXY')
    pin(43093, blue, s*70, -100, 0)
    for y in (-220, -200):
        pin(2780, black, s*70, y, 0)
    # Both 6-pitch arms overlap by two pitches on the 3:4 diagonal.
    pitch = degrees(atan2(4, 3))
    part(32271, black, 100*s, -164, 152, tilt('yxZ', -pitch))
    part(32271, black, 80*s, -196, 128, tilt('Yxz', -pitch))
    pin(43093, blue, s*90, -260, 40)
    part(43093, blue, s*90, -260, 80, 'XyZ' if s>0 else 'xyz')
    for y, z in ((-164, 152), (-196, 128)):
        part(32062, red, s*90, y, z, tilt('xyz', -pitch))
    beam(11, red, s*100, -100, 200)

# Geometry from page 5. Arch, first red handle and opposite crank.
bow(1)
part(44294, grey, 0, -320, 40)
crank(-1)
# Geometry from page 6. Bent leg, knee axles and matching foot.
leg(-1)
# Geometry from page 8. Infrared head and second side of arch.
bow(-1)
# Adapt prints 32-34 into a braced, forward-facing sensor carrier.
# From the 7L axle to each blue anchor is 40 LDU. The short leg
# of the L is also 40. The diagonal between their ends is 60.
pitch = asin(1/8)
c, d = cos(pitch), sin(pitch)
corner_y, corner_z = -320 - 40*c, 40 - 40*d
head_y, head_z = corner_y - 60*d, corner_z + 60*c
angle = degrees(pitch)
brace = degrees(atan2(-320 - corner_y, 80 - corner_z))
for s in (-1, 1):
    part(32526, black, s*20, corner_y - 80*d, corner_z + 80*c, tilt('yxZ', angle))
    beam(5, black, s*40, corner_y, corner_z, brace)
    pin(2780, black, s*30, corner_y, corner_z)
part(95654, white, 0, head_y, head_z, tilt('XyZ', angle))
part(32073, grey, 0, head_y, head_z, tilt('xyz', angle))
for s in (-1, 1):
    part(3713, red, s*40, head_y, head_z, tilt('Zyx', angle))

# Geometry from page 10. EV3 side rails and red front ties.
part(95646, white, 0, -100, 460, 'XyZ')
for s in (-1, 1):
    for z in (380, 500, 540):
        pin(2780, black, s*90, -100, z)
    pin(43093, blue, s*90, -100, 420)
    part(32009, black, s*100, -100, 580, 'Yxz')
    part(62462, grey, s*70, -140, 580)
    part('6538b', red, s*30, -140, 580, 'Zyx')
    part(43093, blue, s*50, -140, 580, 'XyZ' if s > 0 else 'xyz')
    pin(2780, black, s*90, -140, 580)
    part(32034, red, s*60, -180, 580, 'yzx')
    part(6536, red, s*120, -180, 580, 'xyz')
    for x in (20,60):
        part(2780, black, s*x, -10, 580, 'yxZ')
part(32073, grey, 0, -180, 580)
part(4519, grey, 0, -140, 580)

# Geometry from page 11. Steering beam and half axles.
for y in (0, 40):
    part(41239, black, 0, y, 580, 'Zyx')
for s in (-1, 1):
    for x in (80, 120):
        part(87082, grey, x*s, 20, 580, 'yxZ')
    part(32209, dark, 105*s, 20, 580, 'xyz' if s>0 else 'XyZ')
    part(3713, red, 100*s, 20, 580, 'Zyx')
    part(87082, grey, 40*s, 20, 580, 'yzx')
    part(2780, black, 40*s, 20, 570, 'zYx')

# Geometry from page 12. Medium motor and red steering brackets.
part(99455, white, 0, 20, 570, 'XyZ')
for s in (-1, 1):
    for y in (0, 40):
        pin(43093, blue, s*30, y, 560)
    part(32184, red, 40*s, 20, 560)
    pin(43093, blue, s*30, 60, 500)
    part(32184, red, 40*s, 60, 520, 'xzY')
part(42003, red, 0, 60, 560, 'yZX')
part(43093, blue, 0, 50, 580, 'yxZ')
part(3706, black, 0, 60, 540)

# Geometry from page 13. Small steering roller and upper axle rails.
part(3705, black, 0, 20, 590, 'Zyx')
part('6538b', red, 0, 20, 630)
# The sleeve has an internal stop. The red axle seats from the other end.
part(32062, red, 0, 20, 650, 'Zyx')
part(42003, red, 0, 0, 660, 'zYx')
# Print 63 starts in the middle hole. Use the page 16 end hole now so
# both rims go onto one shared 3L pin before the large wheels are fitted.
part(32556, tan, 0, -20, 660)
for s in (-1, 1):
    # The two separate parts share the transform from LDraw 42610c02.
    part(42610, grey, s*20, -20, 660, 'Zyx')
    part(50951, black, s*20, -20, 660, 'Zyx')
for s in (-1, 1):
    part(3708, black, s*120, -160, 410, 'Zyx')
    part(32034, red, s*120, -160, 540)
    part(4519, grey, s*120, -160, 580, 'Zyx')

# Geometry from page 14. Join the walking frame to the cart.
for s in (-1, 1):
    part(32140, black, s*80, -160, 280, 'zxy')
    part(32013, grey, s*120, -160, 280, 'XyZ')
    part(32073, grey, s*80, -160, 280)
    part(3713, red, s*60, -160, 280, 'Zyx')
    for z in (280, 300):
        pin(2780, black, s*90, -100, z)
    part(4519, grey, s*100, -180, 580)

# Geometry from page 15. Tray frames, fairings and hinges.
for z in (360, 500):
    part(64179, grey, 0, -200, z)
for s in (-1, 1):
    part(64393 if s == 1 else 64681, white, s*60, -200, 420,
         'yXz' if s == 1 else 'Yxz')
    part(64683 if s == 1 else 64391, white, s*60, -200, 400,
         'YXZ' if s == 1 else 'yxZ')
    for z in (320, 360, 460, 500):
        pin(2780, black, s*50, -200, z)
    for x in (60,100):
        part(2780, black, s*x, -180, 410, 'Zyx')
    part(63869, grey, s*40, -180, 300, 'yZX')
    part(43093, blue, s*40, -190, 300, 'yxZ')

# Geometry from page 16. Fit both large wheels.
for s in (-1, 1):
    part(56145, black, s*160, 20, 580, 'Zyx' if s == 1 else 'zyX')
    part(44309, black, s*160, 20, 580, 'Zyx')

# Pointed end covers on the cart in printed step 67.
for s in (-1, 1):
    part(41669, red, s*120, -160, 600, 'YzX' if s>0 else 'yzx')

# Printed steps 5 and 22. Pins 223 and 224 drive the crank middle holes
# one pitch off the hub axis. Keep the existing geometry IDs unchanged.
for s in (1, -1):
    pin(2780, black, 30*s, 0, -20*s)

# Four inner bushes for the studded thigh axles, prints 7–13 and 24–26.
for centre in retainers:
    part(3713, red, *centre, 'Zyx')

# Two independent collars on the shoulder axle. The blue axle pins
# key into the end holes of the shoulders. The long blue pin crosses
# the front mounting hole of the sensor and both L beams.
for s in (1, -1):
    part(3713, red, s*40, -320, 40, 'Zyx')
for s in (1, -1):
    pin(43093, blue, s*50, -320, 80)
part(6558, blue, 0, head_y - 20*d, head_z + 20*c, 'XyZ')

# Keep the ordered placement numbers independent of the viewpoint and caption.
# They refer to the parts emitted above, starting with the large motor at number 1.
steps = json.loads(Path(__file__).with_name("steps.json").read_text(encoding="utf8"))
assert len(placements) == 233 and len(steps) == 52
assert sorted(i for step in steps for i in step["placements"]) == list(range(1, 234))
for stage, step in enumerate(steps, 1):
    assert len(step["text"]) == 4 and all(s.strip() for s in step["text"])
    if stage > 1:
        rows.append("0 STEP")
    rows.append(f'0 Page {step["page"]}. {step["text"][0]}')
    rows.extend(placements[number - 1] for number in step["placements"])
Path(__file__).with_name("model.ldr").write_text(
    "\n".join(rows) + "\n", encoding="utf8", newline="\n")
