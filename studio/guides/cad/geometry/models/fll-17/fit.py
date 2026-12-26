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

# Project the pitched floor back onto its own orthogonal grid.
floor = bounds(np.array((0, -10, -1)), -np.arctan2(5., 12.))
for side in (-1, 1):
    for y, z in ((-10, -1), (-15, -13)):
        assert_at(2780, (side*7.5, y, z))
    assert_at(95658, (side*7, 0, 0))
assert len(selected(32072)) == 2
assert_at(99948, (0, 2, -13))
# 40 mm gauge. Top entry and approach to the shaft. Empty pockets only.
sweep(floor, (0, -15, -12), (0, -4, -12), 2.5)
sweep(floor, (0, -4, -12), (0, -4, 2), 2.5)
# Radius of the full knob sweep is 1.50. Verify clearance to the slats.
for i, step, part, lo, hi in floor:
    if step in (12, 13) and part == '32278.dat':
        assert np.hypot(max(lo[1]+4, 0), max(5-hi[2], 0)) > 1.50
print('Four tray pins · 13-pitch span · free approach only. Release and loading untested.')

