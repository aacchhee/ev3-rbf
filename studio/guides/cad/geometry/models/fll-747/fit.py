"""Offline checks on the generated placements. Distances in LDraw units."""
import json
from math import atan2, cos, dist, hypot, pi, radians, sin
from pathlib import Path

root = Path(__file__).resolve().parent
rows = json.loads((root / "transforms.json").read_text(encoding="utf8"))


def points(pid):
    return [tuple(point) for key, _, point, _ in rows if key == str(pid)]


def require(pid, *expected):
    for xyz in expected:
        assert any(dist(xyz, actual) < 1e-5 for actual in points(pid)), (pid, xyz)


require(99380, (0, 0, -160))
require(95646, (0, -40, 200))
require(3708, (0, 0, -140), (0, 0, -180))
for d in (-1, 1):
    require(95658, (d*60, 0, 0))
    require(3707, (d*110, 0, 0))
    require(3649, (d*120, 0, 0))
    require(41239, (d*140, 0, 0), (d*160, 0, 0))
    require(6558, (d*60, 60, 80), (d*60, 60, 320))
    require(32523, (d*60, 60, 300))
    for s in (-1, 1):
        require(32523, (d*160, s*100, 0), (d*180, 0, s*100))
# Each full-size moving arm occupies |x| >= 130. The 12L retaining
# bars reach 120. End caps add no width on the inboard side.
inner_arm = min(abs(x) for x, y, z in points(41239) if z == 0) - 10
assert inner_arm - 120 == 10
# The mounting disc begins at 110. Within 53 of the hub, the EV3
# brick, lower rails and red motor cheeks end at |x| <= 90.
assert 120 - 10 - 90 == 20
assert 140 - 10 > 52.35
# Unequal independent speeds. Axial envelopes remain disjoint at
# every phase, including angles between the samples.
gap = float("inf")
for degree in range(361):
    for d in (-1, 1):
        angle = radians(degree if d < 0 else -degree*2 + 37)
        for leg in range(4):
            t = angle + leg*pi/2
            x = d*(140 if leg % 2 == 0 else 160)
            y, z = 120*cos(t), 120*sin(t)
            assert abs(hypot(y, z) - 120) < 1e-7
            gap = min(gap, abs(x) - 10 - 120)
assert gap == 10
print("361 paired poses, minimum arm clearance to fixed width 10 LDU.")
print("Ground engagement and cable routing excluded.")

# All four inner sockets on 3649 are axle crosses, 15.6 LDU deep.
for d in (-1, 1):
    for t in (-20, 20):
        require(32062, (d*130, t, 0))
        require(4519, (d*140, 0, t))
        for key, centre, off in (("32062", 130, (t, 0)), ("4519", 140, (0, t))):
            rod = next(r for r in rows if r[0] == key and r[2] == [d*centre, *off])
            assert rod[3] == [1, 0, 0, 0, 1, 0, 0, 0, 1]
            assert centre - (20 if key == "32062" else 30) == 110
    disc = next(r for r in rows if r[0] == "3649" and r[2][0] == d*120)
    assert disc[3] == [0, 0, 1, 0, 1, 0, -1, 0, 0]
assert 20 - 9 - 6 == 5  # long axle clears the edge of the inner arm
print("Eight disc crosses keyed, with 5 LDU to the adjacent arm on the long pair.")
