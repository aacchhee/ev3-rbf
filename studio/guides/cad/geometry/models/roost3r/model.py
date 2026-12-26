"""Roost3r study from Ahmad Sahar's photographs. See AUDIT.md for permissions and caveats."""
import json
from math import atan2, acos, cos, degrees, sin, radians, sqrt
from pathlib import Path

X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
B, BL, R, W, G, DG = 0, 1, 4, 15, 71, 72
sides = (-1, 1)
HERE = Path(__file__).resolve().parent
rows = [
    "0 Roost3r - whole-model photographic reconstruction, see AUDIT.md",
    "0 Name: model.ldr",
    "0 Author: ev3-rbf contributors, adapted from Ahmad Sahar (Tomafuwi Productions)",
    "0 !LICENSE CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/",
    "0 // https://ev3lessons.com/RobotDesigns/instructions/ROOST3R.pdf",
]


def mul(k, p):
    return tuple(k * a for a in p)


def neg(p):
    return mul(-1, p)


def add(a, b):
    return tuple(u + v for u, v in zip(a, b))


def cross(a, b):
    x, y, z = a
    i, j, k = b
    return (y*k-z*j, z*i-x*k, x*j-y*i)


def vec(a):
    return (cos(radians(a)), sin(radians(a)), 0)


def fmt(n):
    return f"{round(n, 6) + 0.:g}" if abs(n) < 1 else f"{round(n, 6):.6f}".rstrip("0").rstrip(".")


def part(pid, col, p, x=X, y=Y):
    # Right-handed column vectors in hole pitches. LDraw records matrix rows.
    z = cross(x, y)
    assert all(abs(sum(a*a for a in v) - 1) < 1e-7 for v in (x, y, z)), (pid, p, x, y)
    values = (*mul(20, p), *(a for row in zip(x, y, z) for a in row))
    rows.append(f"1 {col} " + " ".join(map(fmt, values)) + f" {pid}.dat")


def xz(pid, col, p, x, z):
    part(pid, col, p, x, cross(z, x))


def axis(pid, col, p, v=Z):
    part(pid, col, p, v, X if abs(v[1]) > .999 else Y)


def pin(p, v=Z):
    axis(2780, B, p, v)


def long(p, v=Z):
    axis(6558, BL, p, v)


def beam(n, p, v=X, normal=Z, col=B):
    pid = {3:32523, 5:32316, 7:32524, 9:40490, 11:32525, 13:41239, 15:32278}[n]
    part(pid, col, p, cross(normal, v), normal)


def section(text):
    rows.append("0 // " + text)


section("2-38. Large motor, lower supports, EV3 mounts and paired crank gears")
part(95658, W, (0, 0, 0), neg(Z), neg(Y))
axis(60485, G, (0, 0, 0))
part(32184, R, (0, 3, 0), Z, X)
for i in sides:
    long((3+i, 3, 0))
    axis(4519, G, (i, 3, 0))
# The stopped axles and the 12-tooth gears share one cross-hole orientation.
gear_phase = 15
for s in sides:
    part(87083, DG, (0, 3, 2.5*s), mul(-s, Z), vec(90 + gear_phase))
axis(55013, DG, (5, -2, 0))
beam(7, (-5, -1, 0), Z, Y)
for s in sides:
    out = mul(s, Z)
    for x in (7, 9):
        long((x, 0, 2*s), out)
    xz(32009, B, (-3, 3, s), neg(Y), neg(X))
    long((-3, 0, 2*s), out)
    beam(15, (2, 0, 2*s))
    xz(60484, B, (0, 2, 3*s), X, neg(Y))
    for x in sides:
        pin((x, 0, 2.5*s))
    beam(7, (0, 4, 2*s), Y)
    beam(5, (0, 5, 3*s), Y)
    for y in (1, 4, 7):
        pin((0, y, 2.5*s))
    axis(6587, 28, (0, 6, 3*s), neg(out))
    part(42003, R, (-4, 0, 3*s), Y, X)
    pin((-4, 0, 2.5*s))
    axis(43093, BL, (-5, -.5, 3*s), Y)
    xz(32526, B, (9, 0, 3*s), neg(Y), neg(X))
    axis(32062, R, (5, -1, 2.5*s))
    part(92907, G, (4, -2, 3*s), neg(Z), X)
    part(32498, B, (0, 0, 4*s), Y, neg(X))
    part(32270, B, (0, 3, 4*s), vec(gear_phase), vec(90 + gear_phase))
    part(32498, B, (0, 6, 4*s))

section("39-87. Opposed cranks, legs, rolling feet and black stabilisers")
for s in sides:
    out, x = mul(s, Z), -s
    axis(87083, DG, (x, 0, 5.5*s), out)
    part(3713, R, (x, 0, 6*s))
    axis(3673, G, (x, 6, 4.5*s))
    for z in (5, 7):
        beam(11, (x, 5, z*s), Y, Z, R)
    part(48989, G, (x, 2, 6*s))
    part(48989, G, (x, 9, 6*s), neg(Z), Y)
    for y in (8, 10):
        long((x, y, 6*s), out)
    xz(64179, G, (x, 8, 6*s), X, Y)
    xz(64178, G, (x, 11, 3*s), Z, X)
    beam(5, (x, 11, 4*s))
    for i in sides:
        beam(5, (x+i, 8, 6*s), Y, X)
        for y in (6, 10):
            axis(32054, R, (x+2*i, y, 6*s), mul(-i, X))
        long((x+2*i, 11, 5*s), neg(out))
        xz(32140, B, (x+4*i, 10, 6*s), Y, neg(out))
        axis(32062, R, (x+3.5*i, 10, 6*s), X)
        pin((x+3.5*i, 11, 3*s), X)
    part("42610c02", G, (x-5, 11, 2*s))
    pin((x-5, 11, 1.5*s))
    # The black foot extends outwards along Z. Its 5L toe reaches forward.
    xz(32009, B, (x-2, 11, 7*s), X, Y)
    for y in (5, 9):
        pin((x-2, y, 6.5*s))
    beam(3, (x+1, 11, 8*s))
    beam(5, (x+2, 11, 9*s))
    for a in (0, 1):
        long((x+a, 11, 8*s), out)

section("88-100. EV3 and infrared sensor. Electrical leads omitted")
part(95646, W, (-2, -7, 0), Z, Y)
for s in sides:
    xz(32526, B, (-4, -2, s), mul(s, Z), neg(X))
    pin((4, -2.5, 3*s), Y)
    pin((-5, -1.5, s), Y)
    for z in (1, 3):
        pin((-8, -2.5, z*s), Y)
axis(32073, G, (8, 0, 0))
part(95654, W, (8, 0, 0), Z, Y)

section("101-133. Neck rails, flanks, beak and comb")
for s in sides:
    xz(32009, B, (9, 0, 4*s), neg(X), Y)
    axis(43093, BL, (5, 0, 3.5*s), mul(s, Z))
    pin((6, 0, 3.5*s))
    # pp. 114-118. Four-pin blocks occupy the second and fourth holes
    # from the top of each outer arm. Their centre holes take the 8L axle.
    part(48989, G, (9, -6, 3*s))
    beam(9, (9, -9, 2*s), Y)
    xz(32009, B, (9, -16, s), X, neg(Y))
    for y in (-8, -10):
        pin((9, y, 1.5*s))
    part(3713, R, (9, -6, s))
    axis(43093, BL, (12, -16, 1.5*s), mul(-s, Z))
    part(42610, G, (12, -16, 2*s))
# pp. 101-107. One central beam between two cheeks and two rear beams.
# The three blue pins at the head all cross the same three-hole block.
xz(32009, B, (13, -6, 0), neg(X), Y)
axis(55013, DG, (9, -6, .6))
part(48989, G, (9, -13, 0))
for y in (-8, -10):
    long((13, y, 0))
axis(4519, G, (13, -14, 0))
long((13, -15, 0))
part(41669, W, (14, -15, 0), Z, Y)
part(41669, W, (14, -14, 0), neg(Z), neg(Y))
part(3713, R, (14, -13, 0), X, Z)
axis(32073, G, (14, -15, 0), Y)
xz(32192, R, (14, -18, 0), Z, neg(Y))
part(63869, G, (14, -16, 0), Y, neg(X))
for s in sides:
    tip = vec(-125)
    part(42003, R, add((13, -17, s), tip), vec(-35), neg(tip))
    part(42003, R, (13, -14, s), X, neg(Y))
    part(41669, R, (14, -13, s), Z, X)
    axis(32062, R, (13.5, -13, s), X)
long((13, -16, 0))
long((13, -17, 0))

section("134-142. Brick side rails and tail support")
for s in sides:
    beam(15, (-5, -7, 5*s))
    pin((-4, -7, 4.5*s))
    for x in (0, 2):
        long((x, -7, 5*s), mul(s, Z))
    part(48989, G, (-11, -7, 4*s), Y, X)
    for x in (-12, -10):
        pin((x, -7.5, 4*s), Y)
for x in (-12, -10):
    beam(9, (x, -8, 0), Z, Y)


def panel(p, direction, back, outward, pair):
    # Smooth panels have three side holes offset by pitches 2, 3 and 4.
    a = cross(back, direction)
    part(pair[a != outward], W, p, a, back)


short = (64683, 64391)
large = (64681, 64393)
for s in sides:
    out = mul(s, Z)
    # pp. 123-133. Rear panels attach to the grey transverse bores,
    # front panels to the long blue pins in the single centre beam.
    panel((8, -3, 3*s), neg(Y), X, out, large)
    panel((13, -6, s), neg(Y), neg(out), X, short)
    for y in (-5, -7):
        pin((8.5, y, 3*s), X)

section("143-173. Layered tail frame, four linkages and four sawtooth feathers")
for s in sides:
    out = mul(s, Z)
    for x in (-12, -10):
        axis(43093, BL, (x, -8.5, 3*s), neg(Y))
    part(32184, R, (-11, -9, 3*s), Y, X)
    # pp. 169-173. The pin enters the free end of the short arm.
    # Both 5L shafts cross the long arm, behind the rear crossbar.
    pin((-11, -9, 2.5*s))
    xz(32526, B, (-13, -5, 2*s), X, neg(Y))

def xy(p, v, length=1):
    return add(p, mul(length, v))


def layer(p, z):
    return (p[0], p[1], z)


def shaft(p, length=3, angle=0):
    # Both opposite keyed bores follow the local arm direction. A cross
    # repeats every quarter turn, so use the nearest equivalent orientation.
    phase = (angle + 45) % 90 - 45
    part(4519 if length == 3 else 32073, G, p, Z, vec(90 + phase))


def blade(p, d):
    # Pearl silver face, red serrated back, 1L axle in red connector.
    xz("98568p02", R, xy(p, d, .5), neg(Z), neg(d))


def feather(p, angle, bend=0, blue=False):
    # p = centre of the double-pin anchor, clevis joint two pitches away.
    d = vec(angle)
    q = xy(p, d, 2)
    part(87082, G, p, Z, d)
    part(32062, R, xy(p, d, .5), d, Z)
    if bend:
        xz(32192, R, q, mul(bend, Z), d)
    else:
        xz(32034, R, q, Z, d)
    if blue:
        long(q)
    else:
        shaft(q, angle=angle)
    blade(q, vec(angle + 45*bend))


def curved(pid, p, angle, side, z):
    # Angle from +X, clockwise. The first span uses the part's local +Z.
    xz(pid, B, layer(p, z), vec(angle + 90*side), vec(angle))


a = 216.86989765
d = vec(a)
beam(13, (-13, -11, 0), Y)
beam(13, (-14.6, -12.2, 0), Y)
for y in (-5, -8, -11, -17):
    home = (-13, y, 0)
    joint = xy(home, d, 2)
    if y in (-5, -8):
        shaft(home, 5, a)
    else:
        long(home)
    long(joint)
    if y == -5:
        long(xy(home, d))
        q = xy(home, d, 6)
        for s in sides:
            curved(32271, home, a, -1, s)
        feather(q, a-53.130102, -1)
    elif y == -8:
        q = xy(xy(home, d, 6), vec(a-45), sqrt(8))
        for s in sides:
            xz(32009, B, layer(xy(home, d, 8), s), vec(a-90), d)
        feather(q, a-90)
    elif y == -11:
        q = xy(home, d, 6)
        for s in sides:
            beam(7, layer(xy(home, d, 3), s), d)
        link_pin = q
        long(q)
    else:
        tip = xy(home, d, 3)
        for s in sides:
            curved(32348, (-13, -14, 0), 270, -1, s)
        shaft(tip, angle=a)
        fore = xy(tip, d, 2)
        q = xy(fore, vec(a-53.130102), 6)
        curved(32271, q, a-53.130102+180, 1, 0)
        for s in sides:
            curved(32140, q, a-53.130102, -1, s)
        shaft(q, angle=a-53.130102)
        feather(xy(q, vec(a-53.130102)), a-53.130102, -1, True)

# Solve the short link by intersecting the two pivot circles.
pivot = (-14.6, -15.2, 0)
dx, dy, _ = add(link_pin, neg(pivot))
span = sqrt(dx**2 + dy**2)
theta = degrees(atan2(dy, dx) + acos((span**2 + 8) / (6*span)))
arm = vec(theta)
join = xy(pivot, arm, 3)
link = add(join, neg(link_pin))
part(43857, B, xy(link_pin, link, .5), cross(Z, link), Z)
shaft(join)
for s in sides:
    curved(32271, pivot, theta, -1, s)
shaft((-13, -14, 0))
shaft(pivot, angle=theta)
feather(xy(pivot, arm, 6), theta-53.130102)

section("174-184. Wing pairs with long rear panels and short front panels")
for s in sides:
    out = mul(s, Z)
    part(48989, G, (1, -7, 6*s), Z, X)
    for t in sides:
        back = mul(-t, Y)
        panel((-2, -7+t, 6*s), X, back, out, short)
        panel((-3, -7+t, 6*s), neg(X), back, out, large)
        for dz, offset in ((0, 1), (-1, 1), (-1, 3)):
            pin((-2.5, -7+offset*t, (6+dz)*s), X)
    part(87082, G, (-5, -7, 6*s), Y, X)
    part(3713, R, (-4, -7, 6*s), Y, Z)
    axis(6587, 28, (-5, -7, 6*s), X)
    xz(32034, R, (-7, -7, 6*s), Z, X)
    blade((-7, -7, 6*s), neg(X))



def save():
    # Stage references are one-based indices in the geometric construction above.
    parts = dict(enumerate((line for line in rows if line.startswith("1 ")), 1))
    steps = json.loads((HERE / "steps.json").read_text(encoding="utf8"))
    staged = rows[:5]
    for n, step in enumerate(steps, 1):
        if n > 1:
            staged.append("0 STEP")
        staged.append(f"0 // PDF p. {step['page']}. {step['text'][0]}")
        staged.extend(parts.pop(ref) for ref in step["refs"])
    if parts:
        raise ValueError(f"Unassigned placements: {sorted(parts)}")
    (HERE / "model.ldr").write_bytes(("\r\n".join(staged) + "\r\n").encode("utf8"))


if __name__ == "__main__":
    save()
