"""Generate the reference assembly with the standard library."""
from collections import Counter
from pathlib import Path
from functools import partial
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import (part as add, black, blue, yellow, white, grey, dark,
                      nxt_motor, outer_bearing, driven_wheel)

rows = ['0 NXT Driving Base - static reference',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Muhannad Al-Khodari / roboticarena.net',
        '0 Original design (c) 2020 EV3Lessons.com. Adaptation CC BY-NC-SA 4.0.',
        '0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
        '0 https://ev3lessons.com/RobotDesigns/instructions/NXTBase.pdf',
        '0 See AUDIT.md for placement assumptions. +Z front, +Y down.']
part = partial(add, rows)


def stage(label):
    if rows[-1].startswith('1 '):
        rows.append('0 STEP')
    rows.append('0 // ' + label)


for s, pages in ((-1, '1-7'), (1, '10-15')):
    out = 'xyz' if s == 1 else 'XyZ'
    stage('Pages ' + pages + ' - hub and upright')
    nxt_motor(part, s)
    part(3707, black, s*110, 0, 0)
    part(6558, blue, s*80, -40, -60, out)
    part(2780, black, s*70, -40, -20)
    part(3705, black, s*80, -40, -40)
    part(6629, dark, s*80, -40, -60, 'yXz')
    part(32009, dark, s*100, -40, 0, 'ZXy')
    for x in (45,115):
        part('32123a', yellow, s*x, -40, -40, 'Zyx')

    stage('Pages ' + pages + ' - axle support and fork')
    part(32526, dark, s*100, 40, 0, 'zXY')
    outer_bearing(part, s)
    part(2780, black, s*110, 20, 0)
    for z in (0,20,40):
        part(2780, black, s*90, -40, z)
    part(6629, dark, s*60, 8, 176, 'YXZ')
    part(2780, black, s*70, -24, 52)
    part(2780, black, s*70, -8, 64)
    part(32209, dark, s*105, 8, 176, out)
    if s == -1:
        stage('Pages 8-9 - axle bridge, shown at final insertion depth')
        part(32034, black, 0, -40, -80, 'Zyx')
        for side in (-1,1):
            part(4519, grey, side*40, -40, -80)
            part('6538b', black, side*70, -40, -80, 'Zyx')
            part(4519, grey, side*100, -40, -80)

stage('Pages 16-18 - join the motors and fit the rear tie')
part(40490, dark, 0, 0, -230, 'yzx')
for s in (-1,1):
    for x in (40,80):
        part(2780, black, s*x, 0, -220, 'Zyx')
    part(43093, blue, s*90, -200, 0, 'xyz' if s == 1 else 'XyZ')
    part(2780, black, s*90, -160, 0)

stage('Page 19 - wheels and retaining levers')
for s in (-1,1):
    driven_wheel(part, s)
    part('33299b', grey, s*187, 0, 20, 'YXZ' if s == 1 else 'yxZ')

stage('Page 20 - NXT, cables omitted')
part(53788, white, 0, -110, -40, 'XyZ')

stage('Pages 21-24 - rear rollers')
for s in (-1,1):
    # Pages 21–24 show two pins in the low, outer row of motor tail holes.
    part(32140, dark, s*100, 20, -140, 'yxZ')
    for z in (-160,-180):
        part(2780, black, s*90, 20, z)
    part(3749, 19, s*110, 40, -200, 'xyz' if s == 1 else 'XyZ')
    part('4185a', dark, s*115, 40, -200, 'Zyx')

# The two hubs are part of the motor shortcuts. Four plug ends are omitted.
# Page 25, by part family. The 4L upright axles and 8L wheel axles are distinct.
expected = Counter({
    '3749': 2, '43093': 2, '6558': 2, '32123a': 4, '3705': 2, '53788': 1,
    '6538b': 2, '44309': 2, '32034': 1, '3707': 2, '2780': 26, '33299b': 2,
    '56145': 2, '4185a': 2, '4519': 4, '6629': 4, '53787': 2, '40490': 1,
    '32009': 2, '32523': 2, '32140': 2, '32526': 2, '32209': 2,
})
parts = [row.split() for row in rows if row.startswith('1 ')]
counts = Counter(fields[-1][:-4] for fields in parts)
assert counts == expected, (expected-counts, counts-expected)
# Check the three upper motor holes and separate transverse bridge, pages 1, 9 and 10.
for pid, depth in [('2780', -20), ('3705', -40), ('32123a', -40),
                   ('6558', -60), ('4519', -80), ('6538b', -80), ('32034', -80)]:
    actual = [int(p[4]) for p in parts if p[-1] == pid+'.dat' and p[3] == '-40'
              and (pid != '2780' or abs(int(p[2])) == 70)]
    assert actual == [depth] * (2 if pid == '2780' else expected[pid]), (pid,actual)
Path(__file__).with_name('model.ldr').write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
print(sum(row.startswith('1 ') for row in rows), 'part placements')
