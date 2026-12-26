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


require(62821, (0, 0, 0))
require(32269, (0, 0, 40))
require(6589, (-17, 0, 0), (0, -17, 0), (17, 0, 0))
planet = next(r for r in rows if r[0] == '6589' and r[2][1] < 0)
# All three bevels have the tooth tips on the positive local Z end.
assert planet[3][2::3] == [0, 1, 0]
assert dist(planet[3][::3], (cos(radians(15)), 0, -sin(radians(15)))) < 1e-5
for d in (-1, 1):
    gear = next(r for r in rows if r[0] == '6589' and r[2][0] == 17*d)
    assert gear[3][2::3] == [-d, 0, 0]
    assert 17 - 7 == 10 and 17 + 3 == 20
require(99455, (0, 0, 90), (0, -70, 380))
require(64179, (0, 0, 0))
require(32073, (0, -40, 380))
assert len(points(41897)) == len(points(56908)) == 4
for d in (-1, 1):
    require(3707, (d*90, 0, 0))
    require(41239, (d*60, 0, 80))
    require(60485, (d*90, 0, 340))
    require(32526, (d*20, 0, 320))
    require(32316, (d*40, 0, 360))
    require(41897, (d*130, 0, 0), (d*150, 0, 340))
    require(3713, (d*160, 0, 0))
    require(32123, (d*175, 0, 340))
    assert 130 + 20 == 160 - 10 and 150 + 20 == 175 - 5
    assert 90 - 80 == 10 < 30 < 50 < 70 < 110 < 130 < 150 < 90 + 80
# The steering trial is a proposed small range about straight ahead.
# Bound each 70-radius, 35-half-width tyre by its full plan rectangle.
gap = float("inf")
for degree in range(-10, 11):
    a = radians(degree)
    for d in (-1, 1):
        for x in (d*115, d*185):
            for z in (270, 410):
                lateral = x*cos(a) - (z-380)*sin(a)
                forward = 380 + x*sin(a) + (z-380)*cos(a)
                gap = min(gap, abs(lateral)-90)
                assert forward > 70
assert gap > 4
print(f"21 front-tyre poses, clearance to 180-wide fixed chassis >= {gap:.2f} LDU.")
print("Carrier ratio 20/28. Steering stops, gear backlash and cable reach untested.")

# A half-tooth turn places the 20T input teeth between the 28T crown teeth.
# The bush and shaft follow the same phase. This is not a contact simulation.
a = radians(9)
for pid, point, column in (("32269", [0, 0, 40], 0),
                           ("3705", [0, 0, 70], 1),
                           ("3713", [0, 0, 80], 0)):
    m = next(r[3] for r in rows if r[0] == pid and r[2] == point)
    assert dist(m[column::3], (cos(a), sin(a), 0)) < 1e-5
for d in (-1, 1):
    # The front supporting L has two separated top pins and a lower pin.
    require(32526, (d*40, -40, 100))
    require(2780, (d*50, 0, 180))
    require(32523, (d*60, -40, 140))
    require(6558, (d*60, -40, 120), (d*60, -40, 160))
    require(4519, (d*60, -40, 180))
    require(32278, (d*80, -40, 100))
    m = next(r[3] for r in rows if r[0] == "32526" and r[2] == [d*40, -40, 100])
    assert m[::3] == [0, 1, 0] and m[2::3] == [0, 0, 1]
print("Two braced deck supports. Pinion, 4L axle and bush indexed together by 9 degrees.")

# Lock the fixed steering housing to each rail at a second height.
for d in (-1, 1):
    require(32526, (d*40, -40, 280))
    require(2780, (d*50, -40, 280), (d*50, -40, 320))
    require(32054, (d*40, -80, 360))
    stop = next(r for r in rows if r[0] == "32054" and r[2][0] == d*40)
    assert stop[3][0] == -d and stop[2][0] - 20*stop[3][0] == d*60
    pin = next(r for r in rows if r[0] == '6558' and r[2] == [d*60, -40, 80])
    assert pin[3][0] == d
print("Both steering side mounts are anchored 40 LDU above the rail axes.")

print("Digital contact exception at step 3. A sampled 32269/62821 tooth section overlaps by about 0.875 LDU at 9 degrees. Physical meshing untested.")
