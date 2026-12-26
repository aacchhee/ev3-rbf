"""Rebuild the photographed reference assembly in model.ldr. No network or extra packages."""
import json
from math import cos, radians, sin
from pathlib import Path


def basis(code):
    """Three local axes in world coordinates. Uppercase denotes a negative direction."""
    columns = [[(1 if k.islower() else -1) * int(k.lower() == c) for c in 'xyz'] for k in code]
    return sum(zip(*columns), ())


def part(number, color, x, y, z, orientation='xyz'):
    matrix = basis(orientation) if isinstance(orientation, str) else orientation
    a,b,c,d,e,f,g,h,i = matrix
    assert abs(a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) - 1) < 1e-7, (number, orientation)
    values = ' '.join(f'{v:.6f}'.rstrip('0').rstrip('.') if abs(v) > 1e-6 else '0'
                      for v in (x, y, z, *matrix))
    line = f'1 {color} {values} {number}.dat'
    assert line not in placements
    placements.append(line)


# For 43093 the first letter gives the axle direction. The round pin faces the opposite way.
black, blue, red, yellow, white, orange, grey, dark = 0, 1, 4, 14, 15, 25, 71, 72
rows = ['0 HOMI3 - reference assembly',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Markus Böge, Team SAPfinity',
        '0 Original design (c) 2020 EV3Lessons.com. Adaptation CC BY-NC-SA 4.0.',
        '0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
        '0 https://ev3lessons.com/RobotDesigns/instructions/HOMI.pdf',
        '0 See AUDIT.md for placement assumptions. +Z front, +Y down.']
placements = []
tan = 19

# Geometry for source page 2 onwards
part(64178, grey, 0, -60, -60, 'Zyx')
for s in (-1, 1):
    part(95658, white, s*80, 0, 0)
    part(43093, blue, s*70, -60, -60, 'xyz' if s>0 else 'XyZ')
    part(2780, black, s*70, -60, -40)
    part(55013, dark, s*130, 0, 0, 'XyZ' if s>0 else 'xyz')

# Geometry for source page 4 onwards
part(41239, black, 0, -100, -220, 'yzx')
for s in (-1, 1):
    for x in (80, 100):
        part(6558, blue, s*x, -100, -220, 'Zyx')
    part(42003, red, s*80, -100, -240, 'yxZ' if s > 0 else 'yXz')

# Geometry for source page 6 onwards
for s in (-1, 1):
    part(32525, red, s*80, 0, -220, 'yXz')
    part(32062, red, s*80, 0, -300)
    part(92907, grey, s*80, 20, -300, 'xYZ')
    part(32184, red, s*20, 20, -280)
part(60485, grey, 0, 0, -280)
part(4519, grey, 0, 40, -280)
part(3713, red, 0, 0, -280, 'Zyx')
part(42610, grey, 0, 40, -280, 'Zyx')

# Geometry for source page 11 onwards
part(40490, black, 0, 20, -320, 'yzx')
for s in (-1, 1):
    part(6536, red, s*100, 0, -320, 'xZy')
    part(2780, black, s*100, 10, -340, 'yxZ')
    part(43093, blue, s*90, 0, -320, 'xyz' if s > 0 else 'XyZ')
    part(6558, blue, s*20, 20, -300, 'Zyx')
    part(2780, black, s*80, 20, -310, 'zYx')
    for z in (-180, -140):
        part(6558, blue, s*100, 0, z, 'xyz' if s>0 else 'XyZ')

# Geometry for source page 16 onwards
for s in (-1, 1):
    axis = 'Zyx' if s>0 else 'zyX'
    part(32278, black, s*120, 0, -40, 'yXz')
    part(48989, grey, s*140, 0, -100, 'yzx')
    part(2780, black, s*140, 10, -120, 'yxZ')
    part(42003, red, s*100, 0, 120, 'xzY')
    part(43093, blue, s*110, 0, 100, 'XyZ' if s>0 else 'xyz')
    part('32123b', yellow, s*135, 0, 0, axis)
    part(56145, black, s*160, 0, 0, axis)
    part(44309, black, s*160, 0, 0, axis)
    part('32123b', yellow, s*165, 0, 0, axis)
    part(3713, red, s*180, 0, 0, axis)

# Geometry for source page 20 onwards
for s in (-1, 1):
    x = s*200
    part(40490, black, x, 20, 40)
    part(48989, grey, x, 0, 20, 'xZy')
    for z in (100, -20):
        part(2780, black, x, 10, z, 'yxZ')
    for z in (60, -40):
        part(6558, blue, x, 0, z, 'Yxz')
    part(32316, black, x, 0, 100)
    part(32278, black, x, 0, -160)
    part(2780, black, x, 10, -80, 'yxZ')
    part(6558, blue, x, 0, -120, 'yxZ')
    part(32525, red, x, -20, -40)
    part(43093, blue, x, 10, -260, 'yxZ')
    part(2780, black, x, 10, -300, 'yxZ')
    part(32526, black, s*120, 20, -120, 'zYx' if s>0 else 'zyX')

# Geometry for source page 24 onwards
for s in (-1, 1):
    part(32009, black, s*40, 20, 140, 'ZYX' if s>0 else 'Zyx')
    part(32209, dark, s*80, -26, 140, 'Yxz')
    part('32123b', yellow, s*80, -5, 140, 'xZy')
    for x in (100, 180):
        part(6558, blue, s*x, 0, 140, 'Yxz')
    part(43093, blue, s*200, 10, 140, 'yxZ')
    part(32140, black, -s*20, 0, 70-s*10, 'zYx' if s>0 else 'ZYX')
    part(43093, blue, -s*20, 10, 70-s*10, 'Yxz')
    part(2780, black, s*20, 10, 70-s*10, 'yxZ')
    part(43093, blue, s*40, 10, 60, 'yxZ')
    part(2780, black, s*40, 10, 80, 'yxZ')
part(41678, red, 0, 20, 70, 'zyX')
part(32291, red, 0, 20, 70, 'zXY')
part(32062, red, 0, 20, 70, 'zYx')

# Geometry for source page 30 onwards
part(32524, black, 0, 0, 140, 'Zyx')
for s in (-1, 1):
    part(87083, dark, s*40, -10, 140, 'yxZ')
    part(6558, blue, s*20, 0, 140, 'Yxz')
    part(2780, black, s*60, -10, 140, 'yxZ')
part(32316, black, 0, 20, 140, 'Zyx')
part(63869, grey, 0, -20, 120, 'xzY')
for s in (-1, 1):
    part(40490, black, s*120, -20, 140, 'Zyx')
    part(32009, black, s*200, 20, -340, 'zYx' if s>0 else 'zyX')
    part(43093, blue, s*40, 10, -340, 'yxZ')
    part(2780, black, s*60, 10, -340, 'yxZ')
part(32524, black, 0, 0, -340, 'Zyx')
part(32523, black, 0, 20, -340, 'Zyx')
for s in (-1, 1):
    part(2780, black, s*20, 10, -340, 'yxZ')

# Geometry for source page 36 onwards
for z in (-100, -20):
    part(32316, black, 0, -80, z, 'Zyx')
    for x in (-20, 20):
        part(2780, black, x, -70, z, 'yxZ')

    for x in (-40, 40):
        part(2780, black, x, -90, z, 'yxZ')

# Geometry for source page 38 onwards
part(99455, white, 0, -120, 90, 'XyZ')
for s in (-1, 1):
    part(48989, grey, s*40, -80, 40, 'xZy')
    for z in (20, 60):
        part(2780, black, s*30, -80, z)
    part(40490, black, s*40, -100, -20)
    for y in (-140, -100):
        part(2780, black, s*30, y, 80)
part(60484, black, -40, -120, 120, 'yxZ')
part(32062, red, 0, -120, 90, 'zYx')
part(6589, tan, 0, -120, 93)
# The 12T tooth at +X must face a valley of the 20T gear at -Z.
# Offset the entire axle by half a tooth pitch and keep the bushes keyed.
c20, s20 = cos(radians(9)), sin(radians(9))
shaft = (1, 0, 0, 0, c20, -s20, 0, s20, c20)
face = (0, 0, 1, s20, c20, 0, -c20, s20, 0)
part(44294, grey, 0, -120, 120, shaft)
part('32123b', yellow, 25, -120, 120, face)
# 32198a spans -7..+3 locally. The teeth face -X between x=10 and 20.
part('32198a', tan, 17, -120, 120, face)
for x in (0, -20):
    part(3713, red, x, -120, 120, face)
part(60484, black, 40, -120, 120, 'yxZ')

# Geometry for source page 44 onwards
for s in (-1, 1):
    part(32013, red, s*60, -120, 80, 'xzY')
    part(2780, black, s*50, -120, 80)
    part(43093, blue, s*60, -90, 80, 'Yxz')
part(32524, black, 0, -80, 80, 'Zyx')
for s in (-1, 1):
    part(2780, black, s*40, -70, 80, 'yxZ')
    part(42003, red, s*40, -60, 80, 'xZy')
    part(32062, red, s*50, -60, 100)
    part(32271, black, s*60, -60, 100, 'ZxY')
# The raised ends on both 32271 beams have a 3:4 cross bore.
part(44294, grey, 0, -204, 68, (1, 0, 0, 0, .8, .6, 0, -.6, .8))

# Geometry for source page 49 onwards
for s in (-1, 1):
    part(4519, grey, s*60, -120, -240, 'yxZ')
    part(3713, red, s*60, -120, -240, 'xZy')
    part(32054, red, s*60, -160, -240, 'Yxz')
    part(32054, red, s*40, -100, 0, 'yxZ')
    part(32062, red, s*40, -130, 0, 'yxZ')
    part(32054, red, s*40, -160, 0, 'Yxz')
part(95646, white, 0, -260, -120)
# Geometry for source page 52 onwards
for s in (-1, 1):
    part(32009, black, s*100, -220, -80, 'zXY')
    part(2780, black, s*90, -220, -40)
    part(43093, blue, s*90, -60, -80, 'xyz' if s>0 else 'XyZ')

# Geometry for source page 53 onwards
for s in (-1, 1):
    part(64391 if s>0 else 64683, white, s*200, -20, -160, 'XyZ')
    for y in (-40, -60):
        part(2780, black, s*180, y, -150, 'zYx')
    part(64681 if s>0 else 64393, white, s*200, -40, -140)
    for z in (-100, -60):
        part(2780, black, s*200, -30, z, 'yxZ')
    for z in (-200, -240):
        part(2780, black, s*200, -10, z, 'yxZ')

# Geometry for source page 59 onwards
part(95650, white, 200, -40, 100, 'ZxY')
part(4519, grey, 200, -40, 100, 'Zyx')
for z in (80, 120):
    part(32039, grey, 200, -20, z, 'ZXy')
    part(43093, blue, 200, -10, z, 'Yxz')

# Keep the ordered placement numbers independent of the viewpoint and caption.
# They refer to the parts emitted above, starting with the frame at number 1.
steps = json.loads(Path(__file__).with_name("steps.json").read_text(encoding="utf8"))
assert len(placements) == 226 and len(steps) == 45
assert sorted(i for step in steps for i in step["placements"]) == list(range(1, 227))
for stage, step in enumerate(steps, 1):
    assert len(step["text"]) == 4 and all(s.strip() for s in step["text"])
    if stage > 1:
        rows.append("0 STEP")
    rows.append(f'0 Page {step["page"]}. {step["text"][0]}')
    rows.extend(placements[number - 1] for number in step["placements"])
Path(__file__).with_name("model.ldr").write_text(
    "\n".join(rows) + "\n", encoding="utf8", newline="\n")
