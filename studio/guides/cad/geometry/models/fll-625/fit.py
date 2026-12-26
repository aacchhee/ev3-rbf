"""Kinematic and projected clearance checks for the three-arm steering layout."""
import json
from math import cos, radians, sin, hypot, isclose
from pathlib import Path

rows = json.loads(Path(__file__).with_name("transforms.json").read_text("utf8"))


def pts(part):
    return [tuple(x/20 for x in pos) for p, _, pos, _ in rows if p == str(part)]


assert set(pts(95658)) == {(-3, 0, 0), (3, 0, 0)}
assert set(pts(44294)) == {(-6, 0, 0), (6, 0, 0)}
assert set(pts(3706)) == {(-6.5, 0, 33), (6.5, 0, 33)}
# Wheel 56908 has an outward sleeve extending 1 pitch beyond its origin.
# A half bush starts .25 pitches before its centre. Leave a real gap.
for x, y, z in pts(56908):
    end = 8.75 if x > 0 else -8.75
    assert (end, y, z) in pts("32123b")
    assert abs(end)-.25 > abs(x)+1.0
    assert abs(end)+.25 <= 9.5
assert all((5*s, 0, 4) in pts(32278) for s in (-1, 1))
assert pts(99455) == [(0, -2.5, 33)]
assert pts(3705) == [(0, -1.5, 33)]
assert pts(60483) == [(0, 0, 33)]
assert pts(95654) == [(0, -3, -4)]
assert set(pts(56908)) == set(pts(41897)) == {
    (x, 0, z) for x in (-7.4, 7.4) for z in (0, 33)}
assert all((x, -1, 34) in pts(32316) for x in (-5, 0, 5))
assert (0, -2, 31) in pts(40490)
assert all((0, y, z) in pts(32525) for y, z in ((-2, 33), (0, 36)))
assert all((x, 0, 33) in pts(32184) for x in (-5, 5))
assert all((x, -1.5, 33) in pts(3673) for x in (-5, 5))
assert all((x, -.5, 36) in pts(3673) for x in (-5, 0, 5))
assert all((x, 0, 28) in pts(32524) for x in (-4, 4))
# Every moving eye translates by (3 sin(theta), 3 cos(theta)) about its pivot.
# In local wheel coordinates the inner tyre face is 2.4 - 1.75 beyond that pivot.
margins = []
for k in range(-48, 49):
    a = radians(k/4)
    c, s = cos(a), sin(a)
    points = [(x+3*s, 33+3*c) for x in (-5, 0, 5)]
    assert all(isclose(hypot(u-x, v-33), 3) for x,(u,v) in zip((-5,0,5), points))
    assert all(isclose(points[j+1][0]-points[j][0], 5) for j in (0,1))
    assert len({v for u,v in points}) == 1
    # The 11L tie rod and bridge extend 0.45 pitches past the last hole.
    # Project their end corners onto the steered shaft direction. The second
    # fixed crossbar sits two pitches farther back and ends one pitch inboard.
    inner = 2.4 - 1.75
    near = inner - .45*(c+abs(s))
    rear = inner + .55*c - 2.45*abs(s)
    rails = 5 + inner*c - 3.5*abs(s) - 4.5
    margins.append((min(near,rear), rails))
assert all(min(pair) > 0 for pair in margins)
print(f"625: 97 sampled poses, wheelbase 264 mm, minimum projected clearances "
      f"{8*min(a for a,b in margins):.2f} mm near tie rod and front bridge, "
      f"{8*min(b for a,b in margins):.2f} mm at nose rails. No load simulation.")
