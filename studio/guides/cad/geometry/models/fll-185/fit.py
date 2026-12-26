"""Unpowered checks against model.ldr. Distances are measured in hole pitches."""
from math import cos, radians, sin
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from connections import Library, model, placed

lib = Library(sys.argv[1])
rows = model(lib, Path(__file__).with_name('model.ldr'))


def selected(pid):
    return [(s, m) for s, p, m in rows if p == str(pid)+'.dat']


def assert_at(pid, point):
    assert any(np.allclose(m[:3, 3]/20, point, atol=1e-5)
               for _, m in selected(pid)), (pid, point)


def bounds(origin=(0, 0, 0), angle=0.):
    c, s = cos(angle), sin(angle)
    inverse = np.array([[1., 0., 0.], [0., c, -s], [0., s, c]])
    result = []
    for i, (step, part, m) in enumerate(rows, 1):
        pts = placed(lib.triangles(part).reshape(-1, 3), m)/20
        local = (pts - origin) @ inverse
        result.append((i, step, part, local.min(0), local.max(0)))
    return result


assert len(selected(95658)) == 2 and len(selected(99455)) == 1
assert len(selected(95646)) == 1 and len(selected(41897)) == 2


def check_keys(axle, seats):
    """Check the shaft X against every seated cross bore Z, including roll."""
    shaft = rows[axle-1][2]
    axis = shaft[:3, 0]
    for i in seats:
        bore = rows[i-1][2]
        assert abs(axis @ bore[:3, 2]) > .9999999, (axle, i)
        delta = bore[:3, 3] - shaft[:3, 3]
        assert np.linalg.norm(np.cross(delta, axis)) < 1e-5, (axle, i)
        # A cross permits quarter turns, not a 45-degree twist.
        assert np.max(np.abs(shaft[:3, 1] @ bore[:3, :2])) > .9999999, (axle, i)


def check_drive():
    # In LDU the motor wheel lies 20 from the axis crossing, the grey
    # transverse wheel 30. The centred coupling sets both overhangs equal.
    (_, motor), = selected(32072)
    (_, cross), = selected(5405)
    a, b = motor[:3, 2], cross[:3, 2]
    assert abs(a @ b) < 1e-8
    assert np.allclose(cross[:3, 3] - motor[:3, 3], -20*a-30*b)
    crossing = motor[:3, 3] - 20*a
    assert any(np.allclose(m[:3, 3], crossing) for _, m in selected(59443))
    for sign, outer in ((-1, 155), (1, 161)):
        shaft, = [m for _, m in selected(3708)
                  if np.allclose(m[:3, 3], crossing + sign*120*b)]
        axis = sign*b
        end = placed(lib.triangles('3708.dat').reshape(-1, 3), shaft)
        _, p, stop = rows[outer-1]
        assert p == '3713.dat'
        bush = placed(lib.triangles(p).reshape(-1, 3), stop)
        along = (end-crossing) @ axis
        seat = 20 - along.min()  # half a 2L sleeve
        extra = along.max() - ((bush-crossing) @ axis).max()
        assert seat >= 19.49 and extra >= 20
        print(f'Bush #{outer} · {seat:.1f} LDU inside sleeve, {extra:.1f} beyond bush')
    # The grey mould offsets lobes by 45 degrees relative to its bore.
    # Read each actual part's maximum reach towards the other axle.
    black = lib.triangles('32072.dat').reshape(-1, 3) @ motor[:3, :3].T
    grey = lib.triangles('5405.dat').reshape(-1, 3) @ cross[:3, :3].T
    assert abs(np.abs(black @ b).max() - 30) < .001
    assert abs(np.abs(grey @ a).max() - 23.5563) < .001
    print('32072 and 5405 · straight axle keys, 45° knob offset')

    # Twelve hinge locations per loop lie on the two five-link half arcs.
    # Express each in the actual sprocket's frame, with ten pockets per turn.
    hinges = np.array([m[:3, 3] for _, m in selected(57518)])
    wheels = selected(57519)
    assert len(wheels) == 4
    for _, wheel in wheels:
        xyz = (hinges-wheel[:3, 3]) @ wheel[:3, :3]
        xy = xyz[np.abs(xyz[:, 2]) < 1e-5, :2]
        wrap = xy[np.abs(np.linalg.norm(xy, axis=1)-15/sin(radians(18))) < 1e-5]
        assert len(wrap) == 6
        angles = np.degrees(np.arctan2(wrap[:, 0], wrap[:, 1]))
        assert np.max(np.abs((angles+18) % 36 - 18)) < 1e-5
    print('Four keyed sprockets · six hinges on the pocket rays of each half turn')


def check_tracks(link_count, sides):
    links = [m for _, m in selected(57518)]
    assert len(links) == 2*link_count
    for side in sides:
        loop = [m for m in links if abs(m[0, 3]/20 - side) < 1e-6]
        assert len(loop) == link_count
        for a, b in zip(loop, loop[1:]+loop[:1]):
            clip = a @ np.array((0., 0., -30., 1.))
            assert np.linalg.norm(clip-b[:, 3]) < 1e-5
    print(f'2 × {link_count} links · closed loops at 30 LDU pitch')


check_keys(136, (115, 137))
check_keys(138, (139, 140, 153, 154, 155))
check_keys(141, (140, 159, 160, 161))
check_keys(142, (143, 145, 146, 148, 150, 151))
check_keys(147, (146, 156, 157, 158))
check_keys(152, (151, 162, 163, 164))
check_drive()

check_tracks(30, (-8, 8))
assert len(selected(99948)) == len(selected(32054)) == len(selected(3673)) == 2
for s in (-1, 1):
    assert_at(3673, (s*2.5, 2, 0))
    assert_at(32054, (s*3, 2, 4))
    assert_at(57519, (s*8, -10, 0))
    assert_at(57519, (s*8, -1, 12))
    assert_at(2815, (s*.25, -1, 12))
assert_at(95650, (0, -3, 20))
assert_at(95652, (0, -6, 15))

# An upright 20 mm gauge moves towards the ramp, on the nominal tyre plane.
# Test the entire translation, including its leading edge, as a swept box.
lo = np.array((-1.25, 1., 9.5))
hi = np.array((1.25, 3.5, 25.))
gaps = []
for i, _, part, a, b in bounds():
    gap = np.maximum(a-hi, lo-b).max()
    gaps.append((gap, i, part))
gap, i, part = min(gaps)
print(f'Approach to ramp · smallest separating gap {8*gap:.3f} mm at #{i} {part}')
assert gap >= -1e-6
print('Roller bottom at 0.90 pitch, 20 mm gauge top at 1.00 pitch. No pickup claim.')

# A held, unloaded hatch with the red retainers removed. The following bound
# tests only the nominal floor, independently of all other hinge obstructions.
pivot = np.array((0., 2., 0.))
moving = []
for step, part, m in rows:
    if step == 10 and part != '3673.dat':
        moving.append(placed(lib.triangles(part).reshape(-1, 3), m)/20 - pivot)
vertices = np.concatenate(moving)
for angle in (0, 5, 10, 15, 30, 45, 60, 90):
    a = radians(angle)
    bottom = 2+max(vertices[:, 1]*cos(a)+vertices[:, 2]*sin(a))
    margin = 8*(3.5-bottom)
    print(f'Hatch {angle:2} deg · nominal table clearance {margin:.2f} mm')
    if angle == 0:
        assert margin > 0
    if angle >= 15:
        assert margin < 0
print('Table intercepts the opening arc. Keep the hatch closed on the table.')
