"""Recreate Seesaw from the illustrated instructions. Python 3.10+, no network."""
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
    m = basis(code)
    return (*m[:3], *(c*a - s*b for a, b in zip(m[3:6], m[6:])),
            *(s*a + c*b for a, b in zip(m[3:6], m[6:])))


def part(number, color, x, y, z, orientation='xyz'):
    matrix = basis(orientation) if isinstance(orientation, str) else orientation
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
rows = ['0 Seesaw - reconstructed reference assembly',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Young-jun Yi, Funers / JUNA Studio',
        '0 Original design (c) 2020 EV3Lessons.com. Adaptation CC BY-NC-SA 4.0.',
        '0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
        '0 https://ev3lessons.com/RobotDesigns/instructions/Seesaw.pdf',
        '0 See AUDIT.md for placement assumptions. +Y down.']
steps = []

rotation = 'xyz'
origin = (0, 0, 0)


def place(number, color, x, y, z, orientation='xyz'):
    # A quarter-turn about the centre gives each of the four radial directions.
    r = basis(rotation)
    m = basis(orientation) if isinstance(orientation, str) else orientation
    rot = tuple(sum(r[3*i+k]*m[3*k+j] for k in range(3)) for i in range(3) for j in range(3))
    pos = tuple(origin[i] + sum(r[3*i+k]*p for k, p in enumerate((x, y, z))) for i in range(3))
    part(number, color, *pos, rot)



left = [1, -.56, .92]
whole = [1, -.42, .5]
right = [-1, -.53, -.85]
link_angle = -9.594068


def motor():
    p = place
    # The lower link's second hole engages the rotating red hub (PDF pp. 4 and 8).
    p('99550c01', white, 0, 0, 0, 'xZy')
    p('99617c01', red, 0, 0, 0, tilt('xZy', link_angle))
    p(32009, grey, 20, 60, 60, 'zxy')
    for y in (-80, -40):
        p(2780, blue, 10, y, 60)
    for y in (0, 20):
        p(6558, blue, 0, y, 60)
    for z in (100, 120):
        p(6558, blue, 0, 60, z)
    p(32009, white, 0, 60, 60, 'Yxz')
    p(32278, white, 0, 60, 200, 'yXz')
    p(32009, dark, -20, 60, 60, 'zxy')
    for s in (-1, 1):
        for y in (-180, -140):
            p(2780, black, 30*s, y, 0)
        p(40490, grey, 40*s, -100, 0, 'zxy')
        for y in (-100, -60):
            p(3673, grey, 50*s, y, 0)
        p(11214, blue, 40*s, 0, 0, 'xyz' if s == 1 else 'XyZ')


def legs():
    p = place
    # Resting pose from the side elevation. Equal links give parallel knees.
    reach = (120**2-20**2)**.5
    for s in (-1, 1):
        for y in (-60, 0):
            p(32524, grey, 60*s, y+10, reach/2, tilt('yXz', link_angle))
            if y == -60:
                p('32556a', grey, 60*s, y+20, reach)
            else:
                p(3673, grey, 50*s, y+20, reach)
        p(6558, blue, 40*s, 3.3333, reach/6, 'xyz' if s == 1 else 'XyZ')
        p(32524, grey, 40*s, 20, reach, 'zxy')
        for y in (-20, 0):
            p(6558, black, 60*s, y, reach)
        for y in (40, 80):
            p(2780, black, 50*s, y, reach)
        p(32523, grey, 80*s, -20, reach, 'zxy')
        p(32526, grey, 60*s, 40, reach, 'zxy')
        p(32526, grey, 80*s, 40, reach, 'zxy')
        for z in (reach, reach+40):
            p(2780, black, 70*s, 120, z)


def grip():
    p = place
    for z in (160, 200):
        p(6558, blue, 0, 60, z)
    for s in (-1, 1):
        p(32526, grey, s*20, -20, 160, 'zxy')
    p(32073, grey, 0, -20, 160)
    for s in (-1, 1):
        p('6538b', red, s*50, -20, 160, 'Zyx')
        p(43093, blue, s*70, -20, 160, 'XyZ' if s == 1 else 'xyz')
        p(32524, grey, s*60, -81.92615, 57.213075, tilt('yXz', -17.531545))
        p(3749, tan, s*70, -63.85230, 114.42615, 'xyz' if s == 1 else 'XyZ')
        p(32140, grey, s*80, -63.85230, 114.42615, tilt('yXz', -25.46213))


origin = (0, 0, -500)
stage(3, 'First motor, side stays and white rail.', left)
motor()
stage(5, 'Leg links and feet.', left)
legs()
stage(7, 'Grip and arms.', left)
grip()
origin, rotation = (0, 0, 500), 'XyZ'
stage(8, 'Second rider faces the first.', right)
motor()
legs()
grip()

stage(9, 'Splice the three main rails.', whole)
part(32278, white, 0, 60, 0, 'yXz')
for t in (-1, 1):
    for s in (-1, 1):
        part(32316, grey, 20*s, 60, 140*t, 'yXz')
    for z in (100, 140, 180):
        part(6558, blue, 0, 60, z*t)

stage(10, 'Fit both EV3 supports.', whole)
for t in (-1, 1):
    part(32073, grey, 0, 60, t*120)
    for s in (-1, 1):
        part(32013, black, s*60, 60, t*120, 'yzx' if s == 1 else 'YzX')
        part(6558, blue, s*60, 40, t*120, 'Yxz')
    part(32524, grey, 0, 40, t*120, 'Zyx')
stage(11, 'Centre the EV3.', whole)
part(95646, white, 0, -60, 0, 'XyZ')

stage(12, 'Build the pivot and white base.', [1, -.62, .45])
for s in (-1, 1):
    part(32009, white, 20*s, 220, 0, 'zxy' if s == 1 else 'ZXy')
    part(32278, white, s*40, 220, 0, 'yXz')
    for z in (40, 80):
        part(6558, blue, s*20, 220, s*z, 'xyz' if s == 1 else 'XyZ')
    for t in (-1, 1):
        part(32523, dark, s*20, 220, t*120, 'yXz')
part(32278, white, 0, 220, 0, 'yXz')

stage(13, 'Fit the side frames.', [1, -.36, .59])
for s in (-1, 1):
    part(64178, dark, s*100, 220, 0)
    for t in (-1, 1):
        part(2780, black, s*50, 220, t*100)

stage(14, 'Join stand to beam with the pivot axle.', whole)
part(32073, grey, 0, 60, 0)
for s in (-1, 1):
    part('32123b', grey, s*35, 60, 0, 'Zyx')

Path(__file__).with_name('model.ldr').write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
captions = json.loads(Path(__file__).with_name('steps.json').read_text(encoding='utf-8'))
assert len(captions) == len(steps)
for note, (page, eye) in zip(captions, steps):
    assert (note['page'], note['eye']) == (page, eye) and len(note['text']) == 4
