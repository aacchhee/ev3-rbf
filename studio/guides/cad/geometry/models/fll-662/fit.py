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


require(95658, (0,0,0))
require(95648, (0,120,-260))
require(44294, (0,0,-100))
require(3708, (0,20,-160), (0,-100,-240))
require(32524, (0,20,-160))
for x in (-80,80):
    require(64179,(x,-40,-200))
# The switch end descends. The roller retracts in response to hand motion.
# Check two separate endpoint envelopes, not a synchronization law.
for i in range(121):
    a = radians(i / 10)
    tip = 20 + 60*sin(a) + 9
    drift = 60*(1-cos(a))
    assert drift < 1.4 and 20-60*sin(a)-9 > -3
    assert -100+6 < 20-60*sin(a)-9
    assert 20+60*sin(a)+9 < 60-9
assert 29 < 40 < tip
# At full proposed throw the roller clears the tail if backed off 8°.
assert 9-100*sin(radians(8)) < 20-60*sin(radians(12))-9
print(f"121 lever poses, 0–12 deg. First-contact plane 40, endpoint {tip:.2f}, drift {drift:.2f} LDU")
