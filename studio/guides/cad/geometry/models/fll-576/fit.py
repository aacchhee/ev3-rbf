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


require(95658,(140,-370,0))
require(99455,(190,-310,320))
require(44294,(140,-310,320))
require(3708,(140,-370,-260))
require(41897,(60,-370,-260),(220,-370,-260))
require(32140,(120,-310,320),(160,-310,320))
require(32526,(120,-350,220),(160,-350,220))
for x in (100,180):
    require(32278,(x,-370,0))
for x in (120,160):
    require(41239,(x,-370,220))
# Elevation rotates the entire loaded-end assembly, including its axle.
# Limit the range to the rear wheel vs brick bound and forward skid.
for i in range(61):
    a = radians(i/4)
    wheel_front = -260*cos(a)+70.1
    assert wheel_front < -108
    nose_height = 370 + 320*sin(a) - 60*cos(a)
    assert nose_height > 300
# Red inner lip relative to fixed grey lip, a separate rotation about X.
gap = 1e6
for i in range(61):
    a = radians(i/4)
    red = 320-60*sin(a)-20*cos(a)
    gap = min(gap, red-260-20)
assert gap > 4
print(f"61 luff samples, 61 jaw samples, 0–15 degrees separately. Tip gap >= {gap:.2f} LDU")
print("No payload, grip, support strength or ballast adequacy claim.")
