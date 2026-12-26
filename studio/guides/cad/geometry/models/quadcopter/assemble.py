"""Recreate EV3 Quadcopter from the illustrated instructions. Python 3.10+, no network."""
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
rows = ['0 EV3 Quadcopter - reconstructed reference assembly',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Sanjay and Arvind Seshan',
        '0 Original design (c) 2020 EV3Lessons.com. Adaptation CC BY-NC-SA 4.0.',
        '0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
        '0 https://ev3lessons.com/RobotDesigns/instructions/Quadcopter.pdf',
        '0 See AUDIT.md for placement assumptions. +Y down.']
steps = []

deck = [-1, -1.25, -.55]
front = [.76, -.45, -1]
rotation = 'xyz'
origin = (0, 0, 0)


def arm_part(number, color, x, y, z, orientation='xyz'):
    # A quarter-turn about the centre gives each of the four radial directions.
    r = basis(rotation)
    m = basis(orientation) if isinstance(orientation, str) else orientation
    rot = tuple(sum(r[3*i+k]*m[3*k+j] for k in range(3)) for i in range(3) for j in range(3))
    pos = tuple(origin[i] + sum(r[3*i+k]*p for k, p in enumerate((x, y, z))) for i in range(3))
    part(number, color, *pos, rot)


def rail(s):
    for x, beam in ((160, 32525), (180, 40490), (140, 41239)):
        part(beam, grey, s*x, 20, 0, 'yXz')
    for t in (-1, 1):
        part(6558, blue, s*160, 20, t*80, 'xyz' if s == 1 else 'XyZ')
        part(6558, blue, s*140, 20, t*100, 'XyZ' if s == 1 else 'xyz')
    if s == -1:
        stage(6, 'Add the white beam, then the inner 9L.', [1,-.66,-.38])
    part(32278, white, s*120, 20, 0, 'yXz')
    for z in (-140, 0, 140):
        part(2780, black, s*110, 20, z)
    part(40490, grey, s*100, 20, 0, 'yXz')
    for t in (-1, 1):
        part(2780, black, s*90, 20, t*40)
        part(6558, blue, s*100, 20, t*80, 'XyZ' if s == 1 else 'xyz')


stage(4, 'Make the first layered rail.', [1, -.85, -.45])
rail(-1)
stage(9, 'Corners, EV3 and end beams.', deck)
# The short pins at Z = +/-40 fit only the top row of EV3 side holes.
part(95646, white, 0, 20, 0)
for t in (-1, 1):
    part(41239, grey, 0, 20, t*180, 'yzx')
    for s in (-1, 1):
        axes = {(1, 1): 'YzX', (-1, 1): 'yzx', (1, -1): 'yZX', (-1, -1): 'YZx'}
        part(55615, grey, s*100, 20, t*160, axes[s, t])
stage(15, 'Make the opposite rail and close the centre.', deck)
rail(1)


def drive(detail=False):
    p = arm_part
    p(95658, white, 0, 0, 0)
    for x in (-20, 20):
        for y in (-20, -100):
            p(2780, black, x, y, -210, 'Zyx')
    p(64179, grey, 0, -100, -280)
    if detail:
        stage(20, 'Fit the red bracket, its pins and the hub axle.', [1,-.58,-.6])
    p(32062, red, 10, -60, -60)
    p(2780, black, 10, -60, -40)
    p(32140, red, 20, -60, -60, 'Yxz')
    for y in (-60, -80):
        p(2780, black, 30, y, 0)
    p(3706, black, -10, 0, 0)
    if detail:
        stage(23, 'Fit one upright and the two guides.', [-1,-.46,-.45])
    # On page 29 the hub runs through the second hole from the bottom.
    p(40490, grey, 40, -60, 0, 'zxy')
    for y in (-120, -140):
        p(43093, blue, 30, y, 0, 'XyZ')
        p(32034, black, 0, y, 0, 'yzx')
        p(43093, blue, -30, y, 0)


def rotor(detail=False):
    p = arm_part
    p(32073, grey, 0, -140, 0, 'yXz')
    p(32072, black, 0, -100, 0, 'xZy')
    p(32271, black, 0, -160, 0, 'Zyx')
    p(32271, black, 0, -180, 0, 'zyX')
    if detail:
        stage(26, 'Install the sideways knob gear before the second upright.', [1,-.75,-.42])
    p(4519, grey, -40, -80, 0, tilt('xyz', 45))
    p(32072, black, -20, -80, 0, tilt('Zyx', 45))
    if detail:
        stage(28, 'Close the bearing and add the idler pin.', [1,-.42,-.4])
    p(40490, grey, -40, -60, 0, 'zxy')
    # Turn the idler half a tooth relative to the adjacent spur gears.
    p(3749, tan, -50, -60, 0, tilt('XyZ', 22.5))
    if detail:
        stage(29, 'Mesh the three spur gears outside the bearing.', [1,-.35,-.35])
    p(3647, dark, -60, -60, 0, tilt('Zyx', 22.5))
    p(3647, dark, -60, -80, 0, tilt('Zyx', 45))
    p(3649, grey, -60, 0, 0, 'Zyx')


origin, rotation = (0, 40, -400), 'XyZ'
stage(17, 'Seat four pins around the socket and fit the motor frame.', [-.85,-.54,.82])
drive(detail=True)
stage(25, 'Fit the vertical shaft and the opposed blades.', [1,-.78,-.64])
rotor(detail=True)
for page, origin, rotation, eye in (
        (31, (-400, 40, 0), 'zyX', [-.83, -.82, -1]),
        (32, (0, 40, 400), 'xyz', [-.83, -.82, 1]),
        (33, (400, 40, 0), 'Zyx', [.83, -.82, 1])):
    stage(page, 'Repeat the entire motor and rotor unit.', eye)
    drive()
    rotor()

stage(35, 'Build two centre locks and seat the outer pegs.', [0.25,-1,.5])
for s in (-1, 1):
    part(48989, grey, 0, -60, s*40, 'yXz')
    part(32523, red, 0, -60, s*20, 'yzx')
stage(34, 'Seat the four upright pins in the other two frames.', deck)
for s in (-1, 1):
    for t in (-1, 1):
        part(2780, black, s*60, -70, t*40, 'yXz')


def check_centre_links():
    """Match each integral peg on page 35 to a hole in a frame or red beam."""
    def points(line, offsets):
        x, y, z, *m = map(float, line.split()[2:14])
        return {tuple(origin + sum(m[i*3+j]*v for j, v in enumerate(offset))
                      for i, origin in enumerate((x, y, z))) for offset in offsets}

    pegs, sockets = set(), set()
    for line in rows:
        if line.endswith(' 48989.dat'):
            pegs.update(points(line, [(0, y, z) for y in (-20, 20) for z in (-20, 20)]))
        elif line.endswith(' 64179.dat'):
            # The inner short end of each motor frame is at local Z = -60.
            sockets.update(points(line, [(-20, 0, -60), (20, 0, -60)]))
        elif line.endswith(' 32523.dat'):
            sockets.update(points(line, [(0, 0, -20), (0, 0, 20)]))
    assert len(pegs) == 8 and pegs <= sockets, pegs - sockets


check_centre_links()
stage(36, 'Cross brace and stop pins.', deck)
part(64178, grey, 0, -80, 0, 'Zyx')
for s in (-1, 1):
    for t in (-1, 1):
        part(32054, red, s*20, -80, t*40, 'yXz')

stage(40, 'Gyro beams and mounting pins.', [1,-.67,-.4])
# Page 38 from the cable end: black, blue, black, blue, empty.
# The bracket's two lower pegs seat in the +Z motor frame at Z=60 and 100.
gyro_z = 100
bracket_z = 80
beam_holes = [gyro_z + offset for offset in (-40, -20, 0, 20, 40)]
assert beam_holes[0] > 40  # Clear the narrow edge of the bridge.
assert beam_holes[::2][:2] == [bracket_z - 20, bracket_z + 20] == [60, 100]
part(99380, white, 0, -80, gyro_z, 'XyZ')
for s in (-1, 1):
    part(6558, blue, 0, -80, gyro_z+s*20)
    part(32316, grey, s*20, -80, gyro_z, 'yXz')
    for z in (bracket_z - 20, bracket_z + 20):
        part(2780, black, s*30, -80, z)
stage(42, 'Add the two gyro brackets and fit the assembly.', deck)
for s in (-1, 1):
    part(48989, grey, s*40, -80, bracket_z, 'xZy')
    part(32523, red, s*40, -100, bracket_z)


def check_gear_pitch():
    """Check each arm after rotation, using the generated gear centres."""
    wheels = []
    for line in rows:
        if line.endswith((' 3647.dat', ' 3649.dat')):
            fields = line.split()
            teeth = 8 if fields[-1] == '3647.dat' else 40
            wheels.append((teeth, tuple(map(float, fields[2:5]))))
    assert len(wheels) == 12
    for i in range(0, len(wheels), 3):
        idler, output, drive_gear = wheels[i:i+3]
        assert (idler[0], output[0], drive_gear[0]) == (8, 8, 40)
        for teeth, pos in (drive_gear, output):
            # 1 mm gear module = 2.5 LDU per tooth of pitch diameter.
            expected = 1.25 * (teeth + idler[0])
            assert pos[0::2] == idler[1][0::2]
            assert abs(pos[1] - idler[1][1]) == expected, (pos, idler, expected)


check_gear_pitch()
Path(__file__).with_name('model.ldr').write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
captions = json.loads(Path(__file__).with_name('steps.json').read_text(encoding='utf-8'))
assert len(captions) == len(steps)
for note, (page, eye) in zip(captions, steps):
    assert (note['page'], note['eye']) == (page, eye) and len(note['text']) == 4
