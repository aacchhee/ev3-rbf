"""Rebuild the photographed reference assembly in model.ldr. No network or extra packages."""
from math import cos, sin, radians
from pathlib import Path


def basis(code):
    """Three local axes in world coordinates. Uppercase denotes a negative direction."""
    columns = [[(1 if k.islower() else -1) * int(k.lower() == c) for c in 'xyz'] for k in code]
    return sum(zip(*columns), ())


def tilt(code, degrees):
    """Pitch the assembly around its transverse X axis."""
    c, s = cos(radians(degrees)), sin(radians(degrees))
    m = basis(code)
    return (*m[:3], *(c*a - s*b for a, b in zip(m[3:6], m[6:])),
            *(s*a + c*b for a, b in zip(m[3:6], m[6:])))


def part(number, color, x, y, z, orientation='xyz'):
    matrix = basis(orientation) if isinstance(orientation, str) else orientation
    a,b,c,d,e,f,g,h,i = matrix
    assert abs(a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) - 1) < 1e-7, (number, orientation)
    values = ' '.join(f'{v:.6f}'.rstrip('0').rstrip('.') if abs(v) > 1e-6 else '0'
                      for v in (x, y, z, *matrix))
    line = f'1 {color} {values} {number}.dat'
    assert line not in rows
    rows.append(line)


# For 43093 the first letter gives the axle direction. The round pin faces the opposite way.
black, blue, red, yellow, white, orange, grey, dark = 0, 1, 4, 14, 15, 25, 71, 72
rows = ['0 Driving Bas3 - photographed reference assembly',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Ahmad Sahar / Tomafuwi Productions',
        '0 Original design (c) 2020 EV3Lessons.com. Adaptation CC BY-NC-SA 4.0.',
        '0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
        '0 https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf',
        '0 See AUDIT.md for placement assumptions. +Z front, +Y down.']

rows.append('0 Pages 2-44. Mirrored large motor units and the front frame')
for s in (-1, 1):
    out = 'xyz' if s == 1 else 'XyZ'
    inward = 'XyZ' if s == 1 else 'xyz'
    part(95658, white, s*60, 0, 0)
    part(6558, blue, s*80,-60,-40, out)
    part(32271, black, s*80,-60,-80,'yXz')
    part(32073, grey, s*60,-60,-80)
    part('6538b', red, s*30,-60,-80,'zyX')
    part(43093, blue, s*90,-28,64,inward)
    part(2780, black, s*90,-60,0)
    for z in [20,40]:
        part(6558, blue, s*80,-60,z,out)
    part(32526, black, s*100,20,0,'zXY')
    for y in [-20,20]:
        part(2780, black, s*110,y,0)
    part(55013, dark, s*110,0,0,inward)
    part(32523, black, s*120,0,0,'zxy')
    part(32348, black, s*100,4,148,'YXZ')
    part(43093, blue, s*90,-44,52,out)
    part(87083, dark, s*130,4,148,inward)
    part(2780, black, s*40,-130,40,'yXz')
    part(43093, blue, s*60,-40,30,'Zyx')
    part(6536, red, s*60,-40,20,'ZYX')
part(4519, grey, 0,-60,-80)
part(64179, grey, 0,-80,40,'YZx')

rows.append('0 Pages 45-67. Underframe, trailing rollers, upper brackets and EV3')
part(64178, grey, 0,0,-160,'Zyx')
part(40490, black, 0,0,-220,'Zyx')
for s in (-1, 1):
    inward = 'XyZ' if s == 1 else 'xyz'
    for z in [-180,-140]:
        part(32054, red, s*60,0,z,inward)
    part(92907, grey, s*60,20,-220,'XZY')
    part(42610, grey, s*60,40,-240,'Zyx')
    part(32062, red, s*60,40,-240)
    part(3673, grey, s*60,10,-220,'yXz')
    part(32184, red, s*60,-20,-220,'yXz')
    for x in [40,80]:
        part(43093, blue, s*x,-10,-220,'Yxz')
    part(2780, black, s*60,-20,-210,'zxy')
    part(2780, black, s*60,-100,-210,'zxy')
    part(32184, red, s*60,-100,-220,'yXz')
    part(32062, red, s*80,-110,-220,'yXz')
    part(43093, blue, s*40,-110,-220,'yXz')
    part(32140, black, s*80,-120,-220,'zyX' if s == 1 else 'zYx')
    part(2780, black, s*20,-130,-200,'yXz')
part(95646, white, 0,-220,-80)

rows.append('0 Pages 68-89. Side braces and wheels')
for s in (-1, 1):
    part(32009, black, s*100,-60,0,'ZXy')
    part(43093, blue, s*90,-220,0,'xyz' if s == 1 else 'XyZ')
    part(2780, black, s*90,-180,0)
    part(56145, black, s*159,0,0,'zyX' if s == 1 else 'Zyx')
    part(44309, black, s*159,0,0,'Zyx')
    part(41669, white, s*189,0,0,'yXz')

rows.append('0 Pages 90-120. Medium motor, hinge and right-angle knob drive')
part(99455, white, 0,-80,130,'xYZ')
part(32062, red, 0,-80,130,'zxy')
part(32072, black, 0,-80,140)
part(44294, grey, 0,-120,80)
for s in (-1, 1):
    for y in [-100,-60]:
        part(2780, black, s*30,y,120)
    part(2780, black, s*30,-120,100)
    part(42003, red, s*40,-120,80,'yzx')
    part(41678, red, s*40,-90,60,'yXz')
    part(32291, red, s*40,-90,60,'yzx')
    part(4519, grey, s*40,-100,60,'yXz')
    for y in [-100,-80]:
        part(2780, black, s*50,y,80)
    part(60484, black, s*40,-80,160,'YXZ')
    part(32526, black, s*60,-80,160,'YXZ')
    part('32123a', yellow, s*75,-80,160,'Zyx')
part(32073, grey, 60,-80,160)
part('6538b', red, 10,-80,160,'Zyx')
part(3706, black,-50,-80,160)
part(32072, black,-20,-80,160,tilt('Zyx',45))

rows.append('0 Pages 121-132. Lifting fork and the two red locking pins')
pitch = radians(26.565051)
# Each lifting arm starts at the 80,0,0 hole of part 32009.
for s in (-1, 1):
    y0, z0 = -80+80*cos(pitch), 160+80*sin(pitch)
    part(32009, black, s*90,y0,z0,tilt('YXZ',26.565051))
    y, z = y0-160*sin(pitch), z0+160*cos(pitch)
    part(32073, grey, s*60,y,z)
    part(32054, red, s*60,-80,40,'XyZ' if s == 1 else 'xyz')
part(32034, red, 0,y,z,'Zyx')

Path(__file__).with_name('model.ldr').write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
print(sum(row.startswith('1 ') for row in rows), 'part placements')
