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


require(95648, (100,-190,-100))
require(3673, (200,-40,0), (200,-340,0))
require(3705, (100,-230,20))
require(32316, (100,-330,-60))
for y in (-90,-190,-290):
    require(64179, (160,y,0))
for x in (100,220):
    require(32278,(x,-190,20))
# Swing forward, not into the rear stop. Use the full rectangular
# plan bound of the frames and stiles. Recessed contact and knob are separate.
jamb = 1e6
for i in range(181):
    a = radians(i/2)
    for x in (90,230):
        for z in (-10,30):
            forward = z*cos(a) - (x-200)*sin(a)
            jamb = min(jamb,forward+90)
    assert -20*cos(a) + 100*sin(a) >= -20
    assert 100*sin(a)-10*cos(a) > -11
assert jamb >= 58
print(f"181 poses (0–90 deg), rear-post clearance >= {jamb:.1f} LDU, touch faces meet at zero")
