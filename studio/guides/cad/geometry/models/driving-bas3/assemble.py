"""Generate Driving Bas3 from loose parts. Coordinates in LDU, +Z forward, +Y down."""
import json
from pathlib import Path
from functools import partial
from math import sin, cos, atan2, degrees, radians
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from assembly import part as place, tilt, black, blue, red, yellow, white, grey, dark

rows = [
    '0 Driving Bas3 - 12-tooth lift variant after the photo guide',
    '0 Name: model.ldr', '0 Author: Brick Studio, after Ahmad Sahar / Tomafuwi Productions',
    '0 Original design (c) 2020 EV3Lessons.com. Adaptation CC BY-NC-SA 4.0.',
    '0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
    '0 https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf',
    '0 +Z front, +Y down. See AUDIT.md for inferred placements.'
]
part = partial(place, rows)
pages = []


def step(page, label):
    if pages:
        rows.append('0 STEP')
    rows.append(f'0 // Page {page}. {label}')
    pages.append(page)


def out(s):
    return 'xyz' if s == 1 else 'XyZ'


# The end holes of 32271 and 32348 lie on a 3:4 slope.
rail_angle = degrees(atan2(3, 4))


def side(s, photos):
    rail, sleeve, elbow, hub, foot = photos
    step(rail, 'Motor rail')
    part(95658, white, s*60, 0, 0)
    part(6558, blue, s*80, -60, -40, out(s))
    part(32271, black, s*80, -60, -80, 'yXz')
    step(sleeve, 'Upper tie and side pins')
    # The 3L bridge ends at the two sleeve dividers. A 5L shaft runs
    # outwards from each divider and projects 2L beyond the rail.
    divider = 30
    half_shaft = 50
    shaft = divider + half_shaft
    assert shaft - half_shaft == 30 and shaft + half_shaft - 90 == 40
    part(32073, grey, s*shaft, -60, -80)
    part('6538b', red, s*divider, -60, -80, 'zyX')
    part(43093, blue, s*90, -28, 64, tilt(out(-s), rail_angle))
    part(2780, black, s*90, -60, 0)
    for z in (20, 40):
        part(6558, blue, s*80, -60, z, out(s))
    step(elbow, 'Hub bracket')
    part(32526, black, s*100, 20, 0, 'zXY')
    for y in (-20, 20):
        part(2780, black, s*110, y, 0)
    step(hub, 'Drive axle and bearing')
    part(55013, dark, s*108, 0, 0, out(-s))
    part(32523, black, s*120, 0, 0, 'zxy')
    step(foot, 'Bent support and stop axle')
    part(32348, black, s*100, 4, 148, 'YXZ')
    part(43093, blue, s*90, -44, 52, tilt(out(s), rail_angle))
    part(87083, dark, s*128, 4, 148, out(-s))


side(1, (5, 9, 11, 15, 18))
step(22, 'Upright frame')
part(64179, grey, 0, -80, 40, 'YZx')
for s in (-1, 1):
    part(2780, black, s*40, -130, 40, 'yXz')
    part(43093, blue, s*60, -40, 30, 'Zyx')
step(24, 'Lower corners')
for s in (-1, 1):
    part(6536, red, s*60, -40, 20, 'ZYX')
step(27, 'First side and centre axle')
part(4519, grey, 0, -60, -80)
side(-1, (31, 34, 36, 40, 43))

step(48, 'Join both sides and secure the underside')
part(64178, grey, 0, 0, -160, 'Zyx')
for s in (-1, 1):
    for z in (-180, -140):
        part(32054, red, s*60, 0, z, out(-s))
step(50, 'Two rear rollers')
for s in (-1, 1):
    part(92907, grey, s*60, 20, -220, 'XZY')
    part(42610, grey, s*60, 40, -240, 'Zyx')
    part(32062, red, s*60, 40, -240)
step(53, 'Roller crossbar')
part(40490, black, 0, 0, -220, 'Zyx')
for s in (-1, 1):
    part(3673, grey, s*60, 10, -220, 'yXz')
step(56, 'Lower rear brackets')
for s in (-1, 1):
    part(32184, red, s*60, -20, -220, 'yXz')
    for x in (40, 80):
        part(43093, blue, s*x, -10, -220, 'Yxz')
    part(2780, black, s*60, -20, -210, 'zxy')
step(59, 'Fit the crossbar and upper pins')
for s in (-1, 1):
    part(2780, black, s*60, -100, -210, 'zxy')
step(62, 'Rear shelves')
for s in (-1, 1):
    part(32184, red, s*60, -100, -220, 'yXz')
    part(32062, red, s*80, -110, -220, 'yXz')
    part(43093, blue, s*40, -110, -220, 'yXz')
    part(32140, black, s*80, -120, -220, 'zyX' if s == 1 else 'zYx')
step(64, 'Rear EV3 mounting pins')
for s in (-1, 1):
    part(2780, black, s*20, -130, -200, 'yXz')
step(67, 'Fit EV3')
part(95646, white, 0, -220, -80)

for s, brace, wheel in ((1, 70, 75), (-1, 78, 83)):
    step(brace, 'Side brace')
    part(32009, black, s*100, -60, 0, 'ZXy')
    part(43093, blue, s*90, -220, 0, out(s))
    part(2780, black, s*90, -180, 0)
    step(wheel, 'Wheel and pointer')
    part(56145, black, s*159, 0, 0, 'zyX' if s == 1 else 'Zyx')
    part(44309, black, s*159, 0, 0, 'Zyx')
    part(41669, white, s*189, 0, 0, 'Yxz' if s == 1 else 'yXz')

step(93, 'Lift motor and first 12T double bevel gear')
part(99455, white, 0, -80, 130, 'xYZ')
for s in (-1, 1):
    for y in (-100, -60):
        part(2780, black, s*30, y, 120)
part(32062, red, 0, -80, 130, 'zxy')
part(32270, black, 0, -80, 140)
step(97, 'Raise the red bearing blocks')
part(44294, grey, 0, -120, 80)
for s in (-1, 1):
    part(2780, black, s*30, -120, 100)
    part(42003, red, s*40, -120, 80, 'yzx')


def pivot(s, hinge, frame):
    step(hinge, 'Red pivot')
    part(41678, red, s*40, -90, 60, 'yXz')
    part(32291, red, s*40, -90, 60, 'yzx')
    part(4519, grey, s*40, -100, 60, 'yXz')
    for y in (-100, -80):
        part(2780, black, s*50, y, 80)
    step(frame, 'Close the pivot')
    part(60484, black, s*40, -80, 160, 'YXZ')
    part(32526, black, s*60, -80, 160, 'YXZ')


pivot(1, 102, 106)
# Rotate the complete keyed train together, including the tips. Offset
# the driven gear by 45 degrees, or 1.5 teeth on a 12-tooth gear.
# This variant replaces both photographed 32072 wheels without changing seats.
fork_angle = 45
step(109, 'Short lift shaft')
part(32073, grey, 60, -80, 160, tilt('xyz', fork_angle))
part('6538b', red, 10, -80, 160, tilt('Zyx', fork_angle))
part('32123a', yellow, 75, -80, 160, tilt('Zyx', fork_angle))
step(111, 'Long shaft and second 12T double bevel gear')
part(3706, black, -50, -80, 160, tilt('xyz', fork_angle))
part(32270, black, -20, -80, 160, tilt('Zyx', fork_angle))
pivot(-1, 116, 118)
step(122, 'Second spacer and first fork arm')
part('32123a', yellow, -75, -80, 160, tilt('Zyx', fork_angle))

# Illustrative intermediate fork angle, not a measured end stop.
pitch = radians(fork_angle)
y0, z0 = -80 + 80*cos(pitch), 160 + 80*sin(pitch)
y, z = y0 - 160*sin(pitch), z0 + 160*cos(pitch)
part(32009, black, 90, y0, z0, tilt('YXZ', degrees(pitch)))
step(124, 'Fork tip')
for s in (-1, 1):
    part(32073, grey, s*60, y, z, tilt('xyz', fork_angle))
part(32034, red, 0, y, z, tilt('Zyx', fork_angle))
step(126, 'Close the fork')
part(32009, black, -90, y0, z0, tilt('YXZ', degrees(pitch)))
step(131, 'Mount and lock the lift')
for s in (-1, 1):
    part(32054, red, s*60, -80, 40, out(-s))

assert sum(line.startswith('1 ') for line in rows) == 128
captions = json.loads((HERE / 'steps.json').read_text(encoding='utf-8'))
assert pages == [entry['page'] for entry in captions]
(HERE / 'model.ldr').write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
