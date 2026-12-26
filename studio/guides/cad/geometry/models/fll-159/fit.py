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


def sweep(boxes, start, end, radius):
    """A continuous axis-aligned path against conservative part boxes."""
    assert np.count_nonzero(np.subtract(start, end)) == 1
    lo, hi = np.minimum(start, end), np.maximum(start, end)
    distances = []
    for i, _, part, a, b in boxes:
        distance = np.maximum(np.maximum(a-hi, lo-b), 0)
        distances.append((np.linalg.norm(distance)-radius, i, part))
    gap, i, part = min(distances)
    print(f'{start} to {end} · minimum clearance {gap*8:.3f} mm · #{i} {part}')
    assert gap >= -1e-6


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
    for sign, outer in ((-1, 118), (1, 127)):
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

check_keys(108, (71, 109))
check_keys(110, (111, 112, 115, 116, 117, 118))
check_keys(113, (112, 124, 125, 126, 127))
check_keys(114, (119, 120, 121, 122))
check_keys(123, (128, 129, 130, 131))
check_drive()

check_tracks(18, (-9, 9))
assert len(selected(99948)) == 2 and len(selected(32054)) == 2
# Read the actual tray angle from its first runner, independently of the
# generating recipe. The two tips carry the underside, not the top surface.
pivot = np.array((0., -12., -16.))
runner = rows[179][2]
pitch = np.arctan2(-runner[1, 2], runner[2, 2])
floor = bounds(pivot, pitch)
for post, rail in ((9, 180), (17, 197)):
    i, s, p, lower, _ = floor[post-1]
    j, t, q, _, upper = floor[rail-1]
    assert (s, t) == (2, 17) and p == q == '32278.dat'
    assert np.allclose(rows[rail-1][2][:3,:3], runner[:3,:3], atol=1e-8)
    gap = lower[1]-upper[1]
    assert 0 <= gap <= .00002, (post, rail, gap)
    # The low point must actually lie on the length of the support.
    pts = placed(lib.triangles(p).reshape(-1, 3), rows[post-1][2])/20
    local = (pts-pivot) @ runner[:3, :3]
    z = local[local[:,1].argmin(), 2]
    assert 11.5 < z < 12.5 and abs(lower[0]+.5-rows[rail-1][2][0,3]/20) < 1e-5
    print(f'Post #{i} and runner #{j} · normal gap {8*gap:.5f} mm · Z {z:.4f}')
for s in (-1, 1):
    assert_at(32054, (s*5, -12, -16))
    assert_at(95658, (s*7, 0, 0))
    assert_at(99948, (s*6, 2, -14))
    for z in (-19, -25):
        assert_at(57519, (s*9, -3, z))
    # Single 40 mm sphere. Centre held 0.4 mm clear of the slats.
    sweep(floor, (s*9, -11, 11), (s*9, -1.05, 11), 2.5)
    sweep(floor, (s*9, -1.05, 11), (s*9, -1.05, 0), 2.5)
print('Two entry paths end at the chute lips. Timing, falling and release untested.')
