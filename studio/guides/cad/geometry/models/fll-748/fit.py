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


assert len(rows) == 132
assert parts["95658.dat"] == parts["95652.dat"] == parts["95648.dat"] == 1
assert not any('Gyro' in lib.title(p) for p in parts)
pivot = np.array([0., -320., -100.])
assert np.allclose(next(t[:3, 3] for n, p, t in rows if p == "95658.dat"), pivot)
paddle = np.vstack([placed(lib.triangles(p).reshape(-1, 3), t)
                    for n, p, t in rows if 9 <= n <= 12])
touch, = group(15, 95648)
sensor, = group(24, 95652)
window, = group(10, 64179)
assert abs(sensor[:, 1].max() + 470.45) < .01
assert abs(touch[:, 1].min() + 180) < .01
assert abs(np.mean(bounds(window, 2)) - 100) < .01
assert np.allclose(bounds(paddle, 1), [-330, -310], atol=.01)

# The alternative pin positions on the tower allow the complete head assembly
# to be indexed in 8 mm steps. Match both holes on both posts.
posts = [(p, t) for n, p, t in rows if n == 22]
assert len(posts) == 2
for dy in (0, -20, -40):
    for p, t in posts:
        sockets = [placed(np.array([(a+b)/2]), t)[0] for a, b in lib.holes(p)]
        assert all(any(np.allclose(h, (t[0, 3], y+dy, 260)) for h in sockets)
                   for y in (-560, -520))

# Continuous bound on Y. At most 10 LDU of paddle thickness above
# or below the centreline, with lever length <= 270 LDU.
reach = np.abs(paddle[:, 2] - pivot[2]).max()
assert reach <= 270.01
sweep = 10 + reach*np.sin(np.deg2rad(10))
assert pivot[1] - sweep - sensor[:, 1].max() > 93
assert touch[:, 1].min() - pivot[1] - sweep > 83
assert pivot[2] + np.linalg.norm((paddle - pivot)[:, 1:], axis=1).max() < 250
# Ray through the centre between the transducers. For each pitch, test
# the XZ projection of every triangle of the moving paddle.
for degree in range(-10, 11):
    a = np.deg2rad(degree)
    x, y, z = (paddle - pivot).T
    ray = np.column_stack((x, z*np.cos(a) + y*np.sin(a) + pivot[2] - 120))
    triangles = ray.reshape(-1, 3, 2)
    other = np.roll(triangles, -1, axis=1)
    cross = triangles[:, :, 0]*other[:, :, 1] - triangles[:, :, 1]*other[:, :, 0]
    near = (triangles.min(1) <= 0).all(1) & (triangles.max(1) >= 0).all(1)
    assert not np.any(near & ((cross >= 0).all(1) | (cross <= 0).all(1)))

# Project the end of the fixed jaw onto the swinging 9L lever.
fixed, = group(17, 32524)
lever, = group(18, 40490)
assert np.allclose(bounds(fixed, 0), [91, 229])
assert np.allclose(bounds(lever, 2), [131, 149])
angle = np.deg2rad(9)
gap = 40*np.cos(angle) - 120*np.sin(angle) - 18
assert gap > 2.7
print("Paddle +/-10 deg, head margin >93 LDU, button margin >83 LDU.")
print("21 centre rays clear. Three mast settings. Pinch lever 0 to 9 deg, gap >= %.2f LDU." % gap)
print("No balloon, cable, sealing, sensor accuracy or load test.")

# The case sticks out below its four mounting pads. Keep its projection
# in the open channel between the transverse frames.
case, = group(8, 95658)
tail = case[case[:, 1] > -109.99]
frames = sorted(group(6, 64179), key=lambda v: v[:, 2].min())
assert len(frames) == 2
assert tail[:, 2].min() - frames[0][:, 2].max() >= .99
assert frames[1][:, 2].min() - tail[:, 2].max() >= .99
print("Motor case clearance at each transverse frame >= 1 LDU.")
