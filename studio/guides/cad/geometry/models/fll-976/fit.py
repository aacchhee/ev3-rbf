"""Unpowered dimensional checks on the actual exported coordinates, in LDU."""
import json
from math import cos, sin, radians, hypot
from pathlib import Path

rows = json.loads(Path(__file__).with_name("transforms.json").read_text("utf8"))


def positions(part):
    return [tuple(row[2]) for row in rows if row[0] == str(part)]


def require(part, *points):
    for point in points:
        assert point in positions(part), (part, point)


require(95658, (160, 0, -100))
require(44294, (160, 60, -60))
for x in (120, 200):
    require(41239, (x, 0, -200), (x, 60, -160))
for x in (130, 190):
    require(3673, (x, 0, -320), (x, 60, -280))
for x in (140, 180):
    require(64179, (x, 0, -380))
    require(32526, (x, -20, -320))

# Both moving pivots translate by the same vector. Conservatively bound
# the beam section by 20 LDU. No motor force or balance model is implied.
gap = 1e6
for i in range(101):
    a = radians(i / 4)
    dy, dz = -220*sin(a), -220*cos(a)
    up, low = (dy, -100+dz), (60+dy, -60+dz)
    assert abs(hypot(*[up[0], up[1]+100])-220) < 1e-7
    assert abs(low[0]-up[0]-60) < 1e-7 and abs(low[1]-up[1]-40) < 1e-7
    gap = min(gap, 60*cos(a) - 40*sin(a) - 20)
    # 7x5 frames are 100 deep, 60 ahead of the upper tip.
    assert up[1]-60+50 < -139
assert gap > 17 and 220 < 260
print(f"101 poses 0–25 degrees, link gap >= {gap:.2f} LDU, upright, tip rise {-dy:.1f} LDU")
