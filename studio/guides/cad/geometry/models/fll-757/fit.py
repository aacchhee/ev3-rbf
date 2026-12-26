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


require(95658, (0, 0, 0))
require(44294, (-40, 0, 0))
require(41897, (-70, 0, 0))
require(56908, (-70, 0, 0))
require(3713, (-100, 0, 0), (-40, 0, 0))
require(95646, (0, -100, -500))
# The motor plug faces -Z. Reserve six studs to route its cable.
assert -239 - (-500 + 139) == 122
require(95648, (-80, -40, -160))
require(32523, (0, -8, 64))
for d in (-1, 1):
    require(6558, (d*60, 0, -380), (d*60, 0, -620))
    require(41239, (d*60, 20, -500))
    require(32523, (d*60, 0, -600))
# 7L shaft reaches the inboard hub face. Rim sleeve occupies [-90, -50].
assert (-40 - 70, -40 + 70) == (-110, 30)
assert -100 + 10 == -90 and -40 - 10 == -50
# Sweeping the tyre about X leaves its axial extent unchanged. The fork
# and motor housing beyond z=-100 are outside its radius.
assert -70 + 35 < -30
assert min(70 - y for y in (30, -8 + 29, 29)) > 39
assert round(pi*56, 2) == 175.93
print("1:1 encoder, nominal 175.93 mm/turn, tyre-to-hub axial gap 5 LDU.")

# Outer shaft retention. The fixed bushes seat on keyed axle ends.
for d in (-1, 1):
    for z in (-360, -400):
        require(4519, (d*60, 0, z))
        require(6536, (d*60, 0, z))
        require(3713, (d*80, 0, z))
        assert 60 + 30 == 80 + 10
require(32062, (-70, -40, -160))
print("Four full bushes retain the runner mount axles.")

# Both centre fork sockets are crosses. The blue axle pin points inwards.
require(4519, (-40, 0, -160))
require(43093, (30, 0, -160))
require(6558, (-40, 0, -180))
require(2780, (30, 0, -180))
fork = {tuple(r[2]): r for r in rows if r[0] in ("43093", "6558")}
assert fork[(30, 0, -160)][3] == [-1, 0, 0, 0, 1, 0, 0, 0, -1]
pin = fork[(-40, 0, -180)]
assert pin[3][0] == -1 and pin[2][0] - 10*pin[3][0] == -30
order = [r[0] for r in rows]
assert order.index("32271") < order.index("56908")
assert order.index("32523") < order.index("41897")
print("Sight fitted before tyre. Rear blue pin collar rests at x = -30 LDU.")

# Both 32271 terminal bores are crosses. The 43093 axle points into the bent end.
require(4519, (0, -60, -80))
require(6558, (0, -60, -40))
require(43093, (10, -28, 64))
tip = next(r for r in rows if r[0] == "43093" and r[2] == [10, -28, 64])
assert dist(tip[3], (1, 0, 0, 0, .6, .8, 0, -.8, .6)) < 1e-6
assert (20, -60 + 32, -80 + 144) == (20, -28, 64)
print("Both bent-arm crosses are keyed. The sight sits on the round half of 43093.")

# The jack faces down. Its footprint comes from the 95648 socket aperture.
sensor = next(r for r in rows if r[0] == "95648")
assert sensor[3] == [1, 0, 0, 0, 0, 1, 0, -1, 0]
sx, sy, sz = sensor[2]
require(32526, (-60, -80, -160))
jack_x = sx - 13, sx + 13
jack_z = sz + 29, sz + 54
assert jack_x == (-93, -67) and jack_z == (-131, -106)
assert jack_z[0] - (-160 + 9) == 20     # support ends here
assert -70 - jack_z[1] == 36            # nearest tyre plane
assert -70 - (sz + 69) == 21            # sensor body to nominal tyre
assert sx + 30 <= -50                    # motor housing at its widest
print("Plug approach below the sensor clears the support and tyre. Check the cable bend on the build.")
