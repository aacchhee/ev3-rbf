"""Recreate Porter from the illustrated instructions. Python 3.10+, no network."""
from math import cos, sin, radians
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
    assert line not in rows
    rows.append(line)


def stage(page, caption, eye):
    if steps:
        rows.append('0 STEP')
    rows.append(f'0 // Page {page}. {caption}')
    steps.append((page, eye))


black, blue, green, red, yellow, white, tan, grey, dark = 0, 1, 2, 4, 14, 15, 19, 71, 72
rows = ['0 Porter - reconstructed reference assembly',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Young-jun Yi, Funers / JUNA Studio',
        '0 Original design (c) 2020 EV3Lessons.com. Adaptation CC BY-NC-SA 4.0.',
        '0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
        '0 https://ev3lessons.com/RobotDesigns/instructions/Porter.pdf',
        '0 See AUDIT.md for placement assumptions. +Y down.']
steps = []

walk = [1, -.4, .74]
other = [-1, -.34, .55]
cart = [.94, -.59, 1]
under = [-.72, .64, 1]
whole = [1, -.54, .78]


def beam(n, color, x, y, z, angle=0):
    """The first hole is (x,y,z). Positive angles pitch a beam down."""
    ids = {3: 32523, 5: 32316, 7: 32524, 9: 40490, 11: 32525, 13: 41239, 15: 32278}
    d = (n-1)*10
    part(ids[n], color, x, y + d*sin(radians(angle)), z + d*cos(radians(angle)),
         tilt('yXz', -angle))


def pin(pid, color, x, y, z):
    part(pid, color, x, y, z, 'xyz' if x > 0 else 'XyZ')


def crank(s):
    pin(43093, blue, 30*s, 0, 0)
    beam(3, black, 40*s, 0, 0, 0 if s == 1 else 180)
    pin(3673, grey, 50*s, 0, 40*s)
    beam(9, black, 60*s, 0, -20 if s == 1 else -60)


def leg(s):
    # Each pair of parallel thigh beams uses the same 160 LDU pivot spacing.
    angle = 90 if s == 1 else 45
    rise = 160*sin(radians(angle))
    run = 160*cos(radians(angle))
    for start in (60, 100):
        beam(9, black, 80*s, -100, start, angle)
        pin(3673, tan, 70*s, -100, start)
        pin(2780, black, 90*s, -100 + rise/8, start + run/8)
    beam(3, black, 100*s, -100 + rise/8, 60 + run/8)
    pin(6558, blue, s*80, -100 + rise*.625, 60 + run*.625)
    pin(3749, tan, s*70, -100 + rise*.625, 100 + run*.625)
    for start in (60, 100):
        z, y = start + run, -100 + rise
        beam(7, black, s*60, y, z, 90)
        part(4519, grey, s*70, y, z)
        for x in (45, 95):
            part('32123b', yellow, s*x, y, z, 'Zyx')
        pin(43093, blue, s*70, y+120, z)
    beam(3, black, s*80, y+120, run+60)
    part(32140, black, s*40, y+120, run+120, 'YXZ')
    for z in (run+60, run+100):
        pin(2780, black, s*50, y+120, z)


stage(7, 'Large motor, brackets, upper rails and first crank.', walk)
part(95658, white, 0, 0, 0, 'xZy')
for s in (-1, 1):
    part(32526, black, s*40, -180, 0, 'zxy')
    pin(6558, blue, s*40, -180, 0)
    pin(2780, black, s*30, -140, 0)
    pin(6558, blue, s*40, -160, 0)
    for z in (20, 40):
        pin(2780, black, s*50, -100, z)
    beam(11, black, s*60, -100, 20)
    for z in (180, 200):
        pin(6558, blue, s*80, -100, z)
crank(1)

stage(4, 'First leg, pivots and foot.', walk)
leg(1)


def bow(s):
    part(32009, black, 60*s, -320, 0, 'zXY')
    # Front strut runs from the upper bracket to the handles.
    beam(13, black, s*80, -318.17424, 80, 65.375682)
    pin(43093, blue, s*70, -320, 80)
    pin(2780, black, s*90, -209.08712, 130)
    part(6536, grey, s*100, -209.08712, 130, 'xyz')
    beam(13, red, s*100, -100, 160)


stage(5, 'Arch, first red handle and opposite crank.', walk)
bow(1)
part(3707, black, 0, -320, 40)
crank(-1)
stage(6, 'Bent leg, knee axles and matching foot.', other)
leg(-1)
stage(8, 'Infrared head and second side of arch.', whole)
bow(-1)
# The head looks ahead. Compensate for the whole model's lean.
for s in (-1, 1):
    beam(3, black, s*40, -320, 40, -60)
    beam(5, black, s*20, -354.641, 60, -15)
    pin(2780, black, s*30, -354.641, 60)
part(95654, white, 0, -364.994, 98.637, tilt('XyZ', 15))
part(3705, black, 0, -364.994, 98.637)
for s in (-1, 1):
    part('32123b', red, s*35, -364.994, 98.637, 'Zyx')

stage(10, 'EV3 side rails and red front ties.', cart)
part(95646, white, 0, -100, 460, 'XyZ')
for s in (-1, 1):
    for z in (380, 500, 540):
        pin(2780, black, s*90, -100, z)
    pin(43093, blue, s*90, -100, 420)
    part(32271, black, s*100, -100, 420, 'Yxz')
    part(43857, black, s*100, -162, 564, 'zxy')
    part(62462, grey, s*70, -132, 564)
    part('6538b', red, s*30, -132, 564, 'Zyx')
    pin(6558, blue, s*80, -132, 564)
    part(32034, red, s*60, -172, 564, 'yzx')
    part(60483, red, s*120, -172, 564, 'zxy')
part(3707, black, 0, -172, 564)
part(4519, grey, 0, -132, 564)

stage(11, 'Steering beam and half axles.', under)
for y in (0, 40):
    part(41239, black, 0, y, 560, 'Zyx')
for s in (-1, 1):
    for x in (80, 120):
        part(6536, grey, x*s, 20, 560, 'xZy')
    part(44294, grey, 110*s, 20, 560)
    part(3713, red, 100*s, 20, 560, 'Zyx')
    part('32123b', grey, 45*s, 20, 560, 'Zyx')

stage(12, 'Medium motor and red steering brackets.', under)
part(99455, white, 0, 20, 520, 'xYZ')
for s in (-1, 1):
    part(32523, red, 40*s, 20, 530, 'zxy')
    for y in (0, 40):
        pin(6558, blue, s*20, y, 510)
    part(32523, red, 20*s, -20, 470, 'yXz')
    pin(2780, black, s*30, -20, 450)
    pin(2780, black, s*30, -20, 490)
    part(6558, blue, s*40, -30, 520, 'Yxz')
part(3706, black, 0, -20, 470)
part(32140, red, 0, -20, 470, 'yXz')

stage(13, 'Small steering roller and upper axle rails.', cart)
part(32523, red, 0, 20, 580, 'zxy')
part(32073, grey, 0, 20, 550, 'Zyx')
part(3749, tan, 0, 0, 590, 'zyX')
part(42610, grey, 0, 0, 600)
part(3641, black, 0, 0, 600)
for s in (-1, 1):
    part(3708, black, s*100, -160, 420, 'Zyx')
    part('6538b', red, s*100, -160, 540)
    part(6536, red, s*100, -172, 564)

stage(14, 'Join the walking frame to the cart.', whole)
for s in (-1, 1):
    part(32316, black, s*80, -140, 280, 'zxy')
    part(32013, grey, s*100, -160, 280, 'XyZ')
    pin(2780, black, s*90, -100, 280)
    part(32054, red, s*120, -132, 564, 'XyZ' if s == 1 else 'xyz')

stage(15, 'Tray frames, fairings and hinges.', cart)
for z in (360, 500):
    part(64179, grey, 0, -200, z)
for s in (-1, 1):
    part(64393 if s == 1 else 64681, white, s*60, -200, 440,
         'yXz' if s == 1 else 'Yxz')
    part(64683 if s == 1 else 64391, white, s*60, -200, 420,
         'YXZ' if s == 1 else 'yxZ')
    for z in (320, 360, 500, 540):
        pin(2780, black, s*50, -200, z)
    for y in (-180, -200):
        part(2780, black, s*80, y, 430, 'Zyx')
    part(32557, grey, s*60, -180, 300, 'xyz')
    pin(6558, blue, s*60, -180, 280)

stage(16, 'Fit both large wheels.', whole)
for s in (-1, 1):
    part(56145, black, s*159, 20, 560, 'zyX' if s == 1 else 'Zyx')
    part(44309, black, s*159, 20, 560, 'Zyx')

Path(__file__).with_name('model.ldr').write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
captions = json.loads(Path(__file__).with_name('steps.json').read_text(encoding='utf-8'))
assert len(captions) == len(steps)
for note, (page, eye) in zip(captions, steps):
    assert (note['page'], note['eye']) == (page, eye) and len(note['text']) == 4
