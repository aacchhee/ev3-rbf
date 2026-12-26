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


assert len(rows) == 59
assert not any("Gear" in lib.title(p) for p in parts)
assert parts["95658.dat"] == 2
short, = group(3, 32316)
long, = group(3, 32524)
pins = group(2, 6558)
spacers = group(2, 32523)
axles = group(4, 3706)
collars = group(4, 3713)
assert len(pins) == 4 and len(axles) == len(collars) == len(spacers) == 2


def lower_radius(facets, limit):
    # Include whole triangles touching the slab, even coplanar faces.
    near = facets[np.abs(facets[:, :, 2]).min(1) <= limit]
    xy = near[:, :, :2]
    nearest = np.maximum(0, np.maximum(xy.min(1), -xy.max(1)))
    return np.linalg.norm(nearest, axis=1).min()


# One revolution preserves radius and Z. Include one additional LDU
# beyond each beam face for the housing clearance check.
for i, arm in enumerate((short, long)):
    sign = 2*i - 1
    moving = np.vstack([arm, spacers[i], *pins[2*i:2*i+2], axles[i], collars[i]])
    assert np.min(moving[:, 2] * sign) >= 10 - .01
    assert np.allclose(np.sort(bounds(arm, 2)*sign), [10, 30])
    assert np.allclose(np.sort(bounds(spacers[i], 2)*sign), [30, 50])
    assert np.allclose(np.sort(bounds(axles[i], 2)*sign), [10.5, 129.5])
    shell = placed(lib.triangles("99550c01.dat"), rows[i][2])
    assert np.all(shell[:, :, 2]*sign > 0)
    for part, limit, radius in [(arm, 31, (69.1, 109.1)[i]), (spacers[i], 51, 29.1)]:
        assert np.max(np.linalg.norm(part[:, :2], axis=1)) <= radius
        bound = lower_radius(shell, limit)
        assert bound > radius + 14
        print("Motor", i+1, "slab", limit, "shell radius >=", round(bound, 3),
              "moving radius <=", radius)
frame = np.vstack(group(5, 32009))
assert np.min(np.linalg.norm(frame[:, :2], axis=1)) >= 151 - .01
shaft, = group(8, 3708)
assert bounds(shaft, 1)[0] >= 154
brick, = group(14, 95646)
assert bounds(brick, 1)[0] >= 181
print("Two direct drives, 0 external teeth. Full turns preserve 20 LDU between hand planes.")
print("Loaded deflection, axial retention and torque untested.")

# The moulded case projects below the bearing pads. Check its actual
# width between the upright supports, beyond the pad contact plane.
risers = sorted(group(10, 64178), key=lambda v: v[:, 0].min())
assert len(risers) == 2
for motor in group(1, 95658):
    tail = motor[motor[:, 1] > 210.01]
    assert tail[:, 0].min() - risers[0][:, 0].max() >= .99
    assert risers[1][:, 0].min() - tail[:, 0].max() >= .99
print("Each motor case projects 29 LDU below its pads, with 1 LDU side clearance.")
