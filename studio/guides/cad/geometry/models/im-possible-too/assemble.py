"""Rebuild the independent LDraw assembly. Requires only the Python standard library."""
from pathlib import Path
from math import sqrt, sin, cos, radians


def basis(code):
    """Local axes in world coordinates. Uppercase denotes a negative direction."""
    return sum(zip(*[[(1 if k.islower() else -1) * int(k.lower() == c)
                      for c in 'xyz'] for k in code]), ())


def part(number, color, x, y, z, orientation='xyz'):
    m = basis(orientation) if isinstance(orientation, str) else orientation
    a, b, c, d, e, f, g, h, i = m
    assert abs(a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) - 1) < 1e-7, (number, orientation)
    values = ' '.join(f'{v:.6f}'.rstrip('0').rstrip('.') if abs(v) > 1e-6 else '0'
                      for v in (x, y, z, *m))
    line = f'1 {color} {values} {number}.dat'
    assert line not in rows
    rows.append(line)


def stage(title):
    if any(r.startswith('1 ') for r in rows):
        rows.append('0 STEP')
    rows.append('0 ' + title)


black, blue, red, yellow, white, orange, grey, dark = 0, 1, 4, 14, 15, 25, 71, 72
rows = ['0 I\'m Possible Too',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Stu Nicholls',
        '0 Original design (c) 2020 EV3Lessons.com. Adaptation CC BY-NC-SA 4.0.',
        '0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
        '0 https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf',
        '0 See AUDIT.md for placement assumptions. +Z front, +Y down.']

tan = 19
sides = (-1, 1)


def gear(piece, color, x, y, z, degrees=0):
    c, s = cos(radians(degrees)), sin(radians(degrees))
    part(piece, color, x, y, z, (c, -s, 0, s, c, 0, 0, 0, 1))


# A tooth on the middle gear faces the gap on each neighbouring 8T gear.
# Rotate the corresponding axle crosses, bushes and end bevels with those gears.
c, s22 = cos(radians(22.5)), sin(radians(22.5))
shaft = (0, -s22, -c, 0, c, -s22, 1, 0, 0)
collar = (c, -s22, 0, s22, c, 0, 0, 0, 1)

stage('Pages 2-6. Motor and three overlapping bearing beams')
part(99455, white, 0, 0, -10, 'xYZ')
for s in sides:
    part(2780, black, s*20, 0, -10, 'zyX')
    part(2780, black, s*30, -40, -40)
    part(43093, blue, s*30, -40, -60, 'XyZ' if s == 1 else 'xyz')
    part(42003, red, s*40, -40, -40, 'YZx')
part(40490, black, 0, 0, 0, 'yzx')
for s in sides:
    part(6558, blue, 40*s, 0, 20, 'zyX')
part(32524, grey, 0, 0, 20, 'yzx')
part(32316, black, 0, 0, 40, 'yzx')

stage('Pages 7-9. Five shafts and the first five gears')
part(44294, grey, 0, 0, 40, 'zyX')
for s in sides:
    for x in (20, 60):
        part(60485, grey, x*s, 0, 100, shaft if x == 20 else 'zyX')
    part(32523, black, s*80, 0, 40, 'yzx')
gear(10928, dark, 0, 0, 60)
for s in sides:
    gear(10928, dark, 20*s, 0, 60, 22.5)
    gear('3648b', dark, 60*s, 0, 60)

stage('Pages 10-13. Outer bearings and bush row')
for x in (-80, 0, 80):
    part(32523, grey, x, 0, 80, 'yzx')
part(32524, grey, 0, 0, 100, 'yzx')
for x in (-60, -20, 20, 60):
    part(3713, grey, x, 0, 120, collar if abs(x) == 20 else 'xyz')
part(32524, grey, 0, 0, 140, 'yzx')

stage('Pages 14-18. Front bearing stack')
part(32316, grey, 0, 0, 160, 'yzx')
for s in sides:
    part(32523, black, 80*s, 0, 160, 'yzx')
part(2780, black, 0, 0, 170, 'zyX')
part(32524, grey, 0, 0, 180, 'yzx')
for s in sides:
    part(2780, black, 40*s, 0, 190, 'zyX')
part(40490, black, 0, 0, 200, 'yzx')
part(48989, grey, 0, 0, 220, 'yxZ')

stage('Pages 19-22. Raised crossbars and front sensor attachment')
part(32316, black, 0, 0, 240, 'yzx')
for s in sides:
    part(6558, blue, 20*s, -20, 220, 'Yxz')
    part(6558, blue, 40*s, -40, 220, 'Yxz')
    part(2780, black, 80*s, -30, 220, 'yXz')
    part(43093, blue, 40*s, -50, -20, 'yXz')
for y in (-20, -40):
    part(40490, black, 0, y, 220, 'Zyx')

stage('Page 23. White rails and their cross ties')
for z in (40, 120, 180):
    part(32316, grey, 0, -40, z, 'Zyx')
    for s in sides:
        part(2780, black, 40*s, -50, z, 'yXz')
for s in sides:
    part(32278, white, 40*s, -60, 120)
    for z in (0, 240):
        part(2780, black, 40*s, -70, z, 'yXz')
    part(43093, blue, 40*s, 0, 250, 'zyX')

stage('Pages 24-26. Two projecting sensor arms')
for s in sides:
    part(59443, black, s*40, 0, 270)
    part(32062, red, s*40, 0, 290, 'zyX')
    part(32192, red, s*40, 0, 320, 'XYz')

stage('Pages 27-28. Infrared sensor and first vertical transmission')
q = sqrt(.5)
for s in sides:
    part(43093, blue, 40*s, 30*q, 320+30*q, (0, 1, 0, -q, 0, -q, -q, 0, q))
part(95654, white, 0, 60*q, 320-20*q, (-1, 0, 0, 0, q, -q, 0, -q, -q))


def transmission(x):
    part(87408, black, x, 50, 120)
    part(44294, grey, x, 80, 120, 'yXz')
    part(32270, black, x, 20, 120, 'xZy')
    part(3708, black, x, 0, 100, shaft)
    gear(10928, dark, x, 0, 60, 22.5)
    part(6589, tan, x, 0, 137, (-c, -s22, 0, -s22, c, 0, 0, 0, -1))
    for s in sides:
        part(32525, grey, x, 100, 100+s*80, 'Xzy')
        part(3713, grey, x, 0, 100+s*100, collar)
        part('32123a', yellow, x, 0, 100+s*115, collar)


transmission(-100)
stage('Pages 29-31. Second transmission, rollers and stops')
transmission(100)
for s in sides:
    part(6628, black, s*100, 60, 30, 'Zyx')
    part(2780, black, s*100, 120, 30, 'zyX')
    part(42610, grey, s*100, 120, 40)

stage('Pages 32-37. Two matching soles with turntables')
for x in (-100, 100):
    part(64179, grey, x, 240, 100)
    for s in sides:
        for z in (60, 140):
            part(2780, black, x+s*50, 240, z)
        part(32524, grey, x+60*s, 240, 100, 'yXz')
        for z in (80, 120):
            part(2780, black, x+s*70, 240, z)
        part(32523, grey, x+80*s, 240, 100, 'yXz')
    part(48452, dark, x, 240, 100, 'Zyx')
    part(48168, black, x, 240, 100, 'Zyx')
    for s in sides:
        for dx in (-20, 20):
            part(6558, blue, x+dx, 240, 100+60*s, 'zyX' if s == 1 else 'Zyx')
        part(32523, grey, x, 240, 100+s*80, 'yzx')

stage('Pages 38-44. Upper foot frames and drive joints')
for x in (-100, 100):
    part(64179, grey, x, 200, 100)
    for s in sides:
        part('32556a', tan, x, 200, 100+s*60, 'zyX' if s == 1 else 'Zyx')
        part(87083, grey, x+20*s, 200, 130, 'zyX')
    part(32184, black, x, 200, 120, 'zxy')
    part(92906, dark, x, 180, 120, 'xzY')
    part(10928, dark, x, 220, 120, 'xZy')
    part(32494, grey, x, 180, 120, 'xzY')

stage('Pages 45-49. Two inner pivot bars')
for s in sides:
    x = s*40
    part(4519, grey, x, 200, 100, 'zyX')
    part(15100, black, x, 200, 100, 'xzY' if s == 1 else 'Xzy')
    for t in sides:
        part(32034, black, x, 200, 100+40*t)
        part(2780, black, x+10*s, 200, 100+40*t)
        part(3749, grey, x, 200, 100+70*t, 'Zyx' if t == 1 else 'zyX')

stage('Pages 50-51. Lower elbows and inner legs')
for s in sides:
    x = s*60
    for t in sides:
        part(32140, grey, x, 140, 100+t*80, 'Xzy' if s == 1 else 'xZy')
        for y in (160, 200):
            part(2780, black, x, y, 100+t*90, 'zyX')
        part(40490, grey, x, 120, 100+t*100, 'Xzy')

stage('Pages 52-54. Upper elbows')
for s in sides:
    for t in sides:
        part(43093, blue, 60*s, 60, 100+t*110, 'zyX' if t == 1 else 'Zyx')
        part(2780, black, 60*s, 40, 100+t*110, 'zyX')
        for x in (60, 80):
            part(2780, black, x*s, 0, 100+t*110, 'zyX')
        part(32140, grey, 60*s, 60, 100+t*120, 'xzY' if s == 1 else 'XZY')

stage('Pages 55-58. Lower cross ties')
for s in sides:
    part(2780, black, s*60, 80, 190, 'zyX')
    part(6558, blue, s*60, 80, 20, 'zyX')
part(32524, black, 0, 80, 180, 'yzx')
part(32524, black, 0, 80, 20, 'yzx')
part(32525, black, 0, 80, 40, 'yzx')

stage('Page 59. Controller on the white rails')
part(95646, white, 0, -160, 120)

Path(__file__).with_name('model.ldr').write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
print(sum(row.startswith('1 ') for row in rows), 'part placements')
