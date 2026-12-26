"""Generate the reference assembly with the standard library."""
from pathlib import Path
from board import board
from functools import partial
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import (part as add, black, blue, red, yellow, white, grey, dark)

rows = ['0 Simple SuGo Bot - static reference',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Phil Malone / GEARS',
        '0 Original Simple SuGObot (c) GEARS Inc. Shared with permission.',
        '0 Brick Studio redraw and new captions under CC BY-NC-SA 4.0.',
        '0 http://www.sugobot.com/designs.shtml',
        '0 https://ev3lessons.com/RobotDesigns/instructions/EV3SuGo.pdf',
        '0 See AUDIT.md for placement assumptions. +Z front, +Y down.']
part = partial(add, rows)


def stage(label):
    if rows[-1].startswith('1 '):
        rows.append('0 STEP')
    rows.append('0 // ' + label)


stage('Page 2 - motor mounts and controller')
part(95646, white, 0, 0, 0, 'XyZ')
for s in (-1, 1):
    part(32526, white, s*100, 0, 160, 'yxZ')
    for y in (0, 40):
        part(6558, blue, s*100, y, 80, 'xyz' if s == 1 else 'XyZ')
    part(43093, blue, s*110, 20, 80, 'xyz' if s == 1 else 'XyZ')

stage('Page 2 - seat the two motors')
for s in (-1,1):
    part(95658, white, s*120, 80, 20, 'xZy')

stage('Page 3 - socket braces')
for z in (40,120):
    part(32278, white, 0, -140, z, 'Zyx')
    for s in (-1,1):
        for x in (100,120,140):
            part(2780, black, x*s, -130, z, 'yXz')

for s in (-1,1):
    stage('Page 4 - individual wheel assembly')
    part(56908, grey, s*180, 80, 20, 'zyX' if s == 1 else 'Zyx')
    part(41897, black, s*180, 80, 20, 'Zyx')
    part(3706, black, s*150, 80, 20)
    for t in (-1, 1):
        for v in (-1, 1):
            part(2780, black, s*170, 80+v*10, 20+t*10*(3**.5))
    stage('Page 4 - seat the disc against the projecting rim boss')
    part('4185b', dark, s*155, 80, 20, 'Zyx')
    stage('Page 4 - insert the long ends before attaching to the red hub')
    for t in (-1, 1):
        part(6558, blue, s*160, 80+t*20, 20, 'xyz' if s == 1 else 'XyZ')

stage('Page 5 - single yellow rear roller')
part(32524, red, 0, 100, -120, 'Zyx')
for s in (-1,1):
    for x in (20,60):
        part(2780, black, x*s, 90, -120, 'yXz')
    part(2780, black, s*40, 110, -120, 'yXz')
    part(42003, dark, s*40, 120, -140, 'xzY')
    part('32123a', yellow, s*25, 120, -160, 'Zyx')
# One freely rotating yellow rim between two half bushes. The mould is inferred.
part(55981, yellow, 0, 120, -160, 'Zyx')
part(32073, grey, 0, 120, -160)

stage('Page 6 - sensor mounting pins')
for s in (-1,1):
    for x in (40,60):
        part(2780, black, s*x, 90, 120, 'yXz')
    part(6558, blue, s*120, 0, 140, 'xyz' if s == 1 else 'XyZ')
    part(2780, black, s*110, 0, 120)

stage('Page 7 - red and white brackets')
for s in (-1,1):
    part(32140, red, s*120, 60, 140, 'ZxY')
    part(2780, black, s*130, 40, 140)

stage('Page 7 - white brackets under the numbered ports')
for s in (-1,1):
    part(32526, white, s*80, 100, 200, 'XyZ' if s == 1 else 'xYZ')

stage('Page 8 - fitting the stopped mounting axles')
for s in (-1,1):
    part(87083, dark, s*80, 70, 180, 'yXz')
stage('Page 8 - fit the centre sensor with its lead and two side sensors')
for s in (-1,1):
    part(95650, white, s*140, 60, 140, 'XZY')
part('sugoeyes', black, 0, 80, 180)
Path(__file__).with_name('sugoeyes.dat').write_text(board(), encoding='ascii', newline='\n')

stage('Page 9 - board retainers and catcher pins')
for s in (-1,1):
    part(3713, grey, s*80, 60, 180, 'xZy')
    part(2780, black, s*80, 110, 200, 'yXz')

stage('Page 10 - lower catcher')
part(32278, white, 0, 100, 220, 'Zyx')
for s in (-1,1):
    part(32526, grey, s*80, 120, 140, 'xyz' if s == 1 else 'XYz')
    for x in (80,120):
        part(2780, black, s*x, 110, 220, 'yXz')

stage('Page 11 - route both leads and insert from the centre gap')
for s in (-1,1):
    part(6558, blue, s*100, -60, 20, 'xyz' if s == 1 else 'XyZ')

stage('Page 11 - fit the red side guides')
for s in (-1,1):
    for y in (0,40):
        part(6558, blue, s*100, y, -80, 'xyz' if s == 1 else 'XyZ')
    part(32523, red, s*120, 20, -80, 'zxy')

Path(__file__).with_name('model.ldr').write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
print(sum(row.startswith('1 ') for row in rows), 'part placements')
