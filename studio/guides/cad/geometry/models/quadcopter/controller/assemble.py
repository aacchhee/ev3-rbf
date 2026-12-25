"""Recreate EV3 Quadcopter Controller from the illustrated instructions. Python 3.10+, no network."""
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
rows = ['0 EV3 Quadcopter Controller - reconstructed reference assembly',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Sanjay and Arvind Seshan',
        '0 Original design (c) 2020 EV3Lessons.com. Adaptation CC BY-NC-SA 4.0.',
        '0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
        '0 https://ev3lessons.com/RobotDesigns/instructions/Controller.pdf',
        '0 See AUDIT.md for placement assumptions. +Y down.']
steps = []

deck = [1, -.55, -.6]
back = [-1, -.5, .53]
slope = -36.86989765  # 3:4:5 triangle of the bent braces
stand_pin_angle = slope + 90


def brace(s):
    part(32271, grey, s*100, 20, -80, 'zxy')
    part(43093, blue, s*90, 20, -80, 'xyz' if s == 1 else 'XyZ')
    part(2780, black, s*90, 40, -80)
    part(32525, grey, s*120, 176, -32, tilt('yXz', slope))
    part(2780, black, s*110, 140, -80)
    part(43093, blue, s*110, 164, -48, 'XyZ' if s == 1 else 'xyz')


stage(4, 'Start with the EV3 and the first stand.', deck)
part(95646, white, 0, 0, 0)
brace(1)
part(32525, grey, 100, 120, 80, 'zxy')
for y in (20, 40):
    part(2780, black, 90, y, 80)

stage(6, 'Crossbar and opposite stand.', [-1, .7, -.58])
# PDF page 5 shows each connector's outward pegs going into the last and
# third-from-last holes of the sloped beam. Its other two pegs fit the crossbar.
part(41239, grey, 0, 248, 64, tilt('Zyx', stand_pin_angle))
for s in (1, -1):
    part(55615, grey, s*100, 236, 48, tilt('zyX' if s == 1 else 'Zyx', stand_pin_angle))
brace(-1)

stage(9, 'Motor and remaining upright.', back)
part(99455, white, -120, -10, 40, 'Xzy')
part(32525, grey, -120, 120, 80, 'zxy')
part(2780, black, -90, 20, 80)
part(6558, blue, -120, 60, 80)
stage(11, 'Motor crank.', back)
part(4519, grey, -120, -20, 40, 'yXz')
part(32184, dark, -120, -20, 60, 'yzx')
part(4519, grey, -120, -40, 80, 'yXz')
part(32184, dark, -120, -60, 100, 'yzx')

stage(13, 'Control frame and colour markers.', deck)
part(64178, grey, 140, 0, 0)
for s, color in ((-1, red), (1, green)):
    part(6558, blue, 100, 0, s*80)
    part(32523, color, 120, 0, s*100, 'yXz')

stage(19, 'Inward-facing touch sensors.', deck)
for s, color in ((-1, red), (1, green)):
    part(95648, white, 140, 0, s*100, 'XYz' if s == 1 else 'xYZ')
    part(6558, blue, 140, 0, s*120)
    part(32523, color, 160, 0, s*100, 'yXz')
    part(32054, red, 180, 0, s*80, 'XyZ')
    part(32073, grey, 140, 0, s*100)

stage(20, 'Lever pivot and spacers.', [1, .68, -.25])
part(87082, grey, 140, 0, 0, 'yXz')
part(32073, grey, 140, 0, 0)
for s in (-1, 1):
    part(3713, grey, 140+s*20, 0, 0, 'Zyx')
    part(62462, grey, 140, s*30, 0, 'yXz')

stage(21, 'Pair of control discs.', deck)
part(43093, blue, 140, -50, 0, 'Yxz')
for y in (-55, -65):
    part('4185a', dark, 140, y, 0, 'xZy')

Path(__file__).with_name('model.ldr').write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
captions = json.loads(Path(__file__).with_name('steps.json').read_text(encoding='utf-8'))
assert len(captions) == len(steps)
for note, (page, eye) in zip(captions, steps):
    assert (note['page'], note['eye']) == (page, eye) and len(note['text']) == 4
