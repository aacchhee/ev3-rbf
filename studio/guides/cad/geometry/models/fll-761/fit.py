"""Offline fit checks on the deposited LDraw placements and the pinned part geometry."""
from collections import Counter
from pathlib import Path
import sys

import numpy as np

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parents[1]))
from connections import Library, model, placed

lib = Library(Path(sys.argv[1]))
rows = model(lib, root / "model.ldr")
parts = Counter(p for _, p, _ in rows)


def group(step, number):
    return [placed(lib.triangles(p).reshape(-1, 3), t) for n, p, t in rows
            if n == step and p == f"{number}.dat"]


def bounds(v, axis):
    return np.array([v[:, axis].min(), v[:, axis].max()])


assert len(rows) == 67
tyres = group(11, 41897)
skids = group(1, 32523)
assert len(tyres) == len(skids) == 2
for v in tyres + skids:
    assert abs(bounds(v, 1)[1] - 70) < .01
assert np.allclose([np.mean(bounds(v, 0)) for v in tyres], [-210, 210])
assert np.allclose([np.mean(bounds(v, 2)) for v in tyres], 0)
pivot = rows[-2][2][:3, 3]
assert np.allclose(pivot, [-230, -220, -40])
sensor, = group(17, 95652)
assert np.allclose(sensor[:, 2].max(), 49.55)
axis, = group(16, 60485)
assert np.allclose(bounds(axis, 0), [-249.5, -70.5])
assert np.allclose(rows[53][2][:3, 3], [-90, -220, -40])
# Columns of the first transform are the three local unit vectors.
assert np.allclose(rows[-2][2][:3, 2], [0, 0, -1])
assert np.allclose(rows[53][2][:3, 2], [1, 0, 0])
# Every rotation about X leaves the lateral interval unchanged. The head
# remains outside both bridges. Check each vertex against the chassis.
bridges = np.vstack(group(15, 32278))
assert bridges[:, 0].min() - sensor[:, 0].max() > 11.9
low = np.vstack([v for s, p in [(9, 95658), (11, 41897), (11, 56908)]
                 for v in group(s, p)])
radius = np.linalg.norm((sensor - pivot)[:, 1:], axis=1).max()
assert pivot[1] + radius < low[:, 1].min()
# The face datum is the leading plane of the housing, not a calibration.
face = np.array([-230., -260., sensor[:, 2].max()])
turn = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]])
up = pivot + turn @ (face - pivot)
assert np.allclose(up, [-230, -309.55, -80])
print("Track 168 mm, floor Y=70. Lateral clearance >11.9 LDU through a 90 degree tilt.")
print("Housing datum, wall and ceiling in LDU:", face, up)
print("The cable, beam spread, range bias, traction and motor loading remain untested.")
