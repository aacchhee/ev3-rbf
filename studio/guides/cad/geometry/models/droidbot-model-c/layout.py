"""Grid transcription of FLL Tutorials DroidBot Model C v1.01, physical PDF pages.

Work in holes, with positive X at the touch switch, Y down and Z at the EV3
motor ports. The origin is halfway between the two large motor output axes.
Use signed basis 1, 2, 3 for +X, +Y, +Z. Derive the third by a cross product,
so counterpart parts are rotated, never reflected.
"""
from collections import defaultdict

WHITE, LIGHT, DARK, RED, BLUE, BLACK, YELLOW, TAN = 15, 71, 72, 4, 1, 0, 14, 19
assembly = defaultdict(list)


def vec(axis):
    return tuple(int(abs(axis) == i) * (1 if axis > 0 else -1) for i in (1, 2, 3))


def cross(a, b):
    x, y, z = a
    i, j, k = b
    return y*k-z*j, z*i-x*k, x*j-y*i


def add(page, design, color, x, y, z, right=1, down=2):
    a, b = vec(right), vec(down)
    c = cross(a, b)
    assert any(c)
    row = [1, color, x*20, y*20, z*20, *[e for line in zip(a, b, c) for e in line]]
    label = " ".join(f"{v:g}" for v in row)
    assembly[page].append((str(design), color, f"{label} {design}.dat"))


def shaft(page, design, color, x, y, z, axis):
    add(page, design, color, x, y, z, axis, 2 if abs(axis) != 2 else 3)


def pin(page, x, y, z, axis=2):
    shaft(page, 2780, BLACK, x, y, z, axis)


def long_pin(page, x, y, z, axis=2):
    shaft(page, 6558, BLUE, x, y, z, axis)


def axle_pin(page, x, y, z, axis, friction=True):
    shaft(page, 43093 if friction else 3749, BLUE if friction else TAN, x, y, z, axis)


def bar(page, length, x, y, z, axis=3, holes=2, color=LIGHT):
    part = {3:32523, 5:32316, 7:32524, 9:40490, 11:32525, 13:41239, 15:32278}[length]
    right = cross(vec(holes), vec(axis))
    assert any(right)
    add(page, part, color, x, y, z, sum((i+1)*v for i,v in enumerate(right)), holes)


# PDF 3–13. The black pins at the outer ends of the 11L enter the
# drive housings. The white diagonal beams stop at the side-frame axes.
# Pages 30–35 show the slotted battery door on the underside.
add(3, 95646, WHITE, -8, -4, 0)
bar(4, 11, -5, -11, 0)
bar(4, 7, -2, -10, 0, 1)
for z in (-4, 0, 4):
    pin(4, -5, -10.5, z)
long_pin(4, 0, -10, 0)
for s in (-1, 1):
    add(5 if s < 0 else 6, 95658, WHITE, 0, 0, 3*s, 3, 1)
    pg = 7 if s > 0 else 10
    add(pg, 55615, LIGHT, -3, -4, 4*s, -s, -2)
    add(pg, 32009, WHITE, -3, -5, 9*s, 1, 2*s)
    for y in (-4, -2):
        pin(pg+1, -3.5, y, 4*s, 1)

# PDF 14–35. The axle stop sits in one end of the cross block, not in
# the central bore. The other end takes the second pair of wall holes.
for s in (-1, 1):
    pg = 14 if s < 0 else 18
    add(pg, 48989, LIGHT, 1, 0, s*9, 3, 1)
    shaft(pg, 55013, DARK, 0, 0, 5.5*s, 3*s)
    add(pg, 3713, LIGHT, 0, 0, 8*s)
    add(pg+1, 56908, LIGHT, 0, 0, 6.5*s, -s, 2)
    add(pg+1, 41897, BLACK, 0, 0, 6.5*s, -s, 2)
    # The hollow lip of 56908 ends at 5.5 studs. Seat the bush against it.
    add(pg+2, 3713, LIGHT, 0, 0, 5*s)
    pg = 22 if s < 0 else 26
    bar(pg, 15, -3, -1, s*9, 1, 2, WHITE)
    for x in (-10, -1, 3, 4):
        long_pin(pg, x, 0, 9*s)
    bar(pg+1, 15, -8, 0, s*9, 1, 2, WHITE)
    add(pg+2, 32526, WHITE, 5, 0, 5*s, -1, -2*s)
    bar(pg+3, 15, -3, 1, 9*s, 1, 2, WHITE)
    pg = 30 if s > 0 else 32
    axle_pin(pg, -11, .5, 9*s, 2)
    for x in (-11, -10):
        pin(pg, x, .5, 6*s)
    add(pg+1, 32140, RED, -11, 1, 9*s, 1, -2*s)
    pg = 34 if s < 0 else 35
    add(pg, 32526, LIGHT, -12, 1, 9*s, -3*s, -2*s)
    for x in (-15, -12):
        pin(pg, x, .5, 9*s)
    pin(36, -14, -.5, 9*s)
    for z in (7, 8):
        pin(36, -16, .5, z*s)

# PDF 37–49. Build a separate rail. Both optical windows face the mat.
bar(37, 13, -16, 1, 0)
for s in (-1, 1):
    bar(37, 9, -16, 0, s*5)
    for z in (2, 5):
        pin(37, -16, .5, z*s)
    pg = 38 if s < 0 else 41
    add(pg, 95650, WHITE, -16, -2, 7*s, 3, -1)
    add(pg, 55615, LIGHT, -16, -1, 6*s, -s, 2)
    shaft(pg, 32062, RED, -16, -2, 7.5*s, 3)
    add(pg+1, 32013, BLACK, -16, -2, 9*s, 2, -s)
    long_pin(pg+1, -16, -1, 9*s)
    bar(pg+2, 3, -15, -1, 9*s, 1, 2, RED)
    # The two short black pins point up into the ends of the upper rail.
    add(45, 48989, LIGHT, -16, -1, 2*s, 1, 3)
    pin(45, -16, -1.5, 5*s)
bar(46, 11, -16, -2, 0)
bar(47, 11, -15, -1, 0, 3, 1)
for s in (-1, 1):
    pin(47, -15.5, -1, 4*s, 1)
    long_pin(47, -15, -1, s, 1)
add(48, 99380, WHITE, -14, -1, 0)
for s in (-1, 1):
    pin(49, -14.5, -1, 2*s, 1)

# PDF 50–65. Revised ball support. Mount the two split cross blocks on
# each face in opposite directions. Only the front pair has a spare bore.
for s in (-1, 1):
    pg = 50 if s < 0 else 53
    add(pg, 60484, BLACK, -14, 1, 3*s, 3, -1)
    for y in (-1, 1):
        long_pin(pg, -14, y, 3*s, -1)
    pin(pg, -14.5, 0, 3*s, 1)
    add(pg+1, 63869, LIGHT, -13, 0, 2*s, 2, 3*s)
    add(pg+2, 41678, BLACK, -13, 0, 2*s, 2, -s)
    shaft(pg+2, 32062, RED, -13, 0, 2*s, 2)
add(56, 92911, DARK, -14, 2.5, 0, 3, -1)
add(56, 99948, 80, -14, 2.5, 0)
for s in (-1, 1):
    long_pin(56, -14, .5, s, -1)
    pg = 57 if s < 0 else 59
    add(pg, 41678, BLACK, -15, .5, 2*s, 2, s)
    add(pg+1, 6536, LIGHT, -15, .5, 2*s, 2, -3*s)
    shaft(pg+1, 32062, RED, -15, .5, 2*s, 2)
    pin(62, -13.5, -1, 4*s, 1)
    bar(63, 5, -13, -2, 4*s, 2, 1)
    for y in (-4, -2):
        shaft(64, 32054, RED, -13, y, 4*s, 1)

# PDF 66–76. Frame uprights, rear wall rollers and front drive spine.
for s in (-1, 1):
    pg = 66 if s > 0 else 69
    pin(pg, -1, -5.5, 9*s)
    for x in (-3, 1):
        pin(pg, x, -1.5, 9*s)
    add(pg+1, 64179, LIGHT, -1, -4, 9*s, 2, 3)
    pin(pg+1, -3, -6.5, 9*s)
    add(pg+2, 6629, BLACK, 1, -7, 9*s, -3*s, -2*s)
    # The 2 LDU shoulder of 6587 rests above the upper face of 6629.
    shaft(pg+2, 6587, 28, 1, -6.1, 9*s, -2)
    axle_pin(72, -16, 1.5, 9*s, 2, False)
    add(73, '4185a', DARK, -16, 1.75, 9*s, 1, 3)
    add(73, '32123b', YELLOW, -16, 2.25, 9*s, 1, 3)
pin(74, 1, -10.5, 0)
for y in (-11, -9):
    add(75, 32034, BLACK, 0, y, 0, 2, -1)
for s in (-1, 1):
    add(76, 63869, LIGHT, 0, -11, 4*s, 3, -1)
    for z in (3, 4):
        shaft(76, 32054, RED, -1, -11, z*s, 2)

# PDF 77–89. The H frame spans 11 holes. The two 13L uprights
# are offset by one hole at the top and by two holes towards the nose.
add(77, 64178, LIGHT, 1, -8, 0, 3, 1)
for s in (-1, 1):
    pin(77, 1, -12, 2.5*s, 3)
    pg = 78 if s < 0 else 81
    pin(pg, 3, -12, 2.5*s, 3)
    # Output faces at Y = -250, sockets below. The side bores align
    # with both Y = -240 pins. Pages 78, 82, 84, 86-88 and 111.
    add(78 if s < 0 else 82, 99455, WHITE, 2, -12.5, 4*s, -3, -1)
    bar(79 if s < 0 else 81, 13, 3, -6, 2*s, 2, 3)
    axle_pin(79 if s < 0 else 80, 3, -4, 1.5*s, -3*s)
    for x in (1, 3):
        pin(83 if s > 0 else 84, x, -3, 2.5*s, 3)
    add(85, 32184, BLACK, 3, 1, s, 3, 2)
    for y in (-11, -9):
        shaft(87 if s < 0 else 88, 32073, LIGHT, 0, y, 3*s, 3)
    for z in (5, 6):
        long_pin(89, 5, 0, z*s)
add(80, 32034, BLACK, 3, -4, 0)
shaft(85, 44294, LIGHT, 3, 0, 0, 3)

# PDF 90–105. The button shaft reaches into the cross recess in
# the switch. The lower bridge is captured through the two black blocks.
add(90, 95648, WHITE, 0, -4, 0, -3, -2)
shaft(90, 4519, LIGHT, 0, -4, 0, 3)
long_pin(90, -1, -4, 0, 3)
for s in (-1, 1):
    add(91, 42003, DARK, 0, -4, s, 2, -1)
    axle_pin(91, 1, -4.5, s, 2)
bar(93, 13, 5, -1, 0)
for s in (-1, 1):
    pg = 94 if s > 0 else 96
    add(pg, 32013, BLACK, 5, -3, 2*s, 3, -1)
    shaft(pg, 32054, RED, 5, -3, 2*s, 3*s)
    axle_pin(pg, 5, -1.5, 2*s, -2)
    bar(98, 5, 3, -3, 3*s, 1, 3)
    add(99, 42003, DARK, 4, 0, 3*s, 3, 1)
    long_pin(100, 5, 0, 3*s)
add(95, 6536, LIGHT, 5, -3, 0, 3, 2)
shaft(95, 4519, LIGHT, 5, -3, 0, 3)
bar(101, 13, 5, 1, 0)
add(102, 42003, DARK, 4, 2, 0, 3, 1)
shaft(102, 4519, LIGHT, 3, 2, 0, 3)
pin(102, 5, 1.5, 0)
shaft(103, 3705, BLACK, 5, -2, 0, 1)
add(104, 42003, DARK, 6.5, -1, 0)
for y in (-1, 0):
    long_pin(104, 6.5, y, 0, 3)
for s in (-1, 1):
    bar(105, 3, 6.5, -1, s, 2, 3, BLACK)
    pg = 106 if s > 0 else 108
    for z in (7, 8):
        pin(pg, 5, .5, z*s)
    bar(pg+1, 3, 5, 1, 8*s, 3, 2, RED)
    axle_pin(110, 5, 1.5, 9*s, 2, False)
    add(111, '4185a', DARK, 5, 1.75, 9*s, 1, 3)
    add(111, '32123b', YELLOW, 5, 2.25, 9*s, 1, 3)
