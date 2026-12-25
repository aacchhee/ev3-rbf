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
rows = ['0 NXT Rov3r - photographed reference assembly',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Ahmad Sahar / Tomafuwi Productions',
        '0 Original design (c) 2020 EV3Lessons.com. Adaptation CC BY-NC-SA 4.0.',
        '0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
        '0 https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf',
        '0 See AUDIT.md for placement assumptions. +Z front, +Y down.']

rows.append('0 Pages 2-24. Mirrored drive sides and front outriggers')
for s in (-1, 1):
    out = 'xyz' if s == 1 else 'XyZ'
    inward = 'XyZ' if s == 1 else 'xyz'
    part(53787, white, s*60,0,0,'XYz')
    part(55013, dark, s*110,0,0,inward)
    part(32526, dark, s*40,-40,0,'YXZ')
    part(32271, white, s*80,-40,-80,'yXz')
    part(6558, blue, s*60,-40,-60,out)
    part(6558, blue, s*80,-40,-20,out)
    part(6558, blue, s*80,-40,20,inward)
    part(2780, black, s*70,-40,40)
    part(32140, dark, s*100,20,0,'zXY')
    part(32523, dark, s*120,0,0,'zxy')
    part(2780, black, s*110,-20,0)
    part(2780, black, s*90,-40,0)
    part(43093, blue, s*110,20,0,inward)
    part(32348, grey, s*100,8,136,'YXZ')
    part(2780, black, s*90,-24,52)
    part(43093, blue, s*90,-8,64,inward)
    part(87083, dark, s*130,8,136,inward)

rows.append('0 Pages 25-32. Lower motor tie, central mast and front crossbeam')
part(3708, black, 0,-40,-80)
part(44294, grey, 0,0,-80)
part(32184, black, 0,-20,-80)
for s in (-1,1):
    part(60483, black, s*20,0,-80,'yXz')
    part(2780, black, s*30,0,-60)
    part(42003, grey, s*60,-40,40,'YZx')
    part(43093, blue, s*60,-50,60,'yXz')
part(32524, white, 0,-60,60,'Zyx')

rows.append('0 Pages 33-50. Centre motor, movable fork and front brick support')
part(53787, white, 0,-100,100,'XYz')
part(4519, grey, 0,-80,-60)
part(60485, grey, 0,-100,100)
pitch = radians(90)
# Tilt each arm about the lift shaft. Both tips share the second axle.
tip_y, tip_z = -100+80*cos(pitch)-160*sin(pitch), 100+80*sin(pitch)+160*cos(pitch)
part(60485, grey,0,tip_y,tip_z)
for s in (-1,1):
    part(32054, grey, s*40,-80,-80, 'XyZ' if s == 1 else 'xyz')
    part(32009, grey, s*80,-100+80*cos(pitch),100+80*sin(pitch),tilt('YXZ',90))
    part(32009, grey, s*100,-40,0,'ZXy')
    part(2780, black, s*90,-40,-40)
    part(55615, grey, s*80,-180,0,'ZYX' if s == 1 else 'zYx')
    part(56145, grey, s*158,0,0,'zyX' if s == 1 else 'Zyx')
    part(44309, black, s*158,0,0,'Zyx')
    part(41669, orange, s*188,0,0,'zXY')
part(40490, white, 0,-200,0,'Zyx')

rows.append('0 Pages 51-54. Twin rear rails and two crossbars')
for y in [0,-80]:
    part(32525, white,0,y,-220,'yzx')
    for x in (-100,-20,20,100):
        part(2780, black,x,y,-230,'zxy')
for s in (-1,1):
    part(32525, white,100*s,-100,-240,'xZy')
    part(32316, grey,20*s,-40,-240,'xZy')
    part(2780, black,100*s,-200,-230,'zxy')
    for x in [40,80]:
        part(2780, black,x*s,0,-210,'zxy')

rows.append('0 Pages 55-68. Trailing rim, swivel and mounting bracket, nominal straight pose')
part(56145, grey,0,20,-380,'Zyx')
part(32073, grey,0,20,-380)
part(32073, grey,0,-20,-300)
for s in (-1,1):
    part('32123a', grey,30*s,20,-380,'Zyx')
    part(32526, dark,40*s,20,-380,'Yxz')
    part(6536, grey,20*s,-20,-300,'xyz')
    part(42003, grey,60*s,20,-340,'yZX')
    part(42003, grey,40*s,0,-320,'yXz' if s == 1 else 'Yxz')
    part(32062, red,60*s,10,-320,'yXz')
    for z in [-340,-360]:
        part(2780, black,50*s,20,z)
    part(2780, black,20*s,0,-310,'zxy')
    part(32184, black,20*s,-20,-260)
    part(2780, black,20*s,-20,-250,'zxy')
    part(6558, blue,20*s,-60,-260,'Zyx')
for y in [-40,0]:
    part(4519, grey,0,y,-260)
    part(6536, grey,0,y,-260,'xZy')
part(6536, grey,0,-20,-300,'xzY')
part('32556b', 19,0,-20,-280,'yXz')
for z in [-260,-280]:
    part(32523,dark,0,-60,z,'yzx')

rows.append('0 Pages 69-75. Rear brick support and NXT controller')
part(41239, white,0,-200,-220,'yzx')
for s in (-1,1):
    part(32184, black,s*60,-200,-240,'zxy')
    for x in [40,80]:
        part(43093, blue,s*x,-200,-230,'Zyx')
    part(2780, black,s*60,-210,-240,'yXz')
    part(2780, black,s*60,-210,0,'yXz')
part(53788, white,0,-210,-120)

rows.append('0 Pages 88-109. Front ultrasonic unit and two differently oriented bump switches')
part(53792,dark,0,-40,40,'xYZ')
for s in (-1,1):
    part(42003,grey,s*20,-40,40,'YZx')
    part(43093,blue,s*20,-50,60,'yXz')
for z in [20,40]:
    part(6558,blue,0,-40,z)
part(32140,dark,120,8,136,'ZxY')
part(53793,white,140,-32,136,'XZY')
for y in [-52,-32]:
    part(2780,black,130,y,136)
part(32140,dark,-120,8,136,'YXZ')
part(53793,white,-140,8,116,'XyZ')
part(2780,black,-130,8,96)
part(2780,black,-110,8,76)

Path(__file__).with_name('model.ldr').write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
print(sum(row.startswith('1 ') for row in rows), 'part placements')
