"""SPIK3R static placements from the local CC BY 2.0 selection and LEGO drawings.

Original LDraw assembly by Philippe Hurbain [Philo]. Changes in AUDIT.md.
https://library.ldraw.org/omr/sets/1018 · https://creativecommons.org/licenses/by/2.0/
"""
from math import cos, hypot, radians, sin, sqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from home_steps import Vec, X, Y, Z, BLACK, BLUE, WHITE


def read():
    records = {}
    for line in Path(__file__).with_name("selection.txt").read_text(encoding="utf8").splitlines():
        if line.startswith("["):
            section = records[line[1:-1]] = {}
        elif line and line[0].isdigit():
            index, col, *data, name = line.split()
            xyz = list(map(float, data))
            section[int(index)] = (name, int(col), Vec(*xyz[:3]), *[Vec(*xyz[i::3]) for i in (3, 4, 5)])
    close_links(records["body"])
    # The first ball bears on the jaws. Preserve the guide path in this pose
    # and give successive 16.5 mm balls their nominal centre spacing.
    tail = records["tail"]
    seat_fork(tail)
    prev = tail[62][2]
    for i in (68, 69):
        pid, col, point, *basis = tail[i]
        prev += (point-prev).unit()*41.25
        tail[i] = pid, col, prev, *basis
    return records


def seat_fork(tail):
    """Fit the launcher between both split blocks on pp. 12–19, in LDU."""
    def place(i, point, x, y):
        tail[i] = *tail[i][:2], point, x, y, x.cross(y)

    def dot(a, b):
        return sum(x*y for x, y in zip(a, b))

    # Two pins in each arm define the long axis. The axle passes one pitch
    # above these pins and the 20 LDU ear fits between the two prongs.
    axis = (tail[38][2]-tail[39][2]).unit()
    down = Z.cross(axis)
    centre = (tail[38][2]+tail[39][2])*.5 - 20*down + 50*Z
    for side, first in ((-1, 40), (1, 48)):
        for i in (first, first+1):
            place(i, centre+side*40*Z, -side*axis, -side*Z)

    # Intersect the centre line with a one-pitch circle about the fixed
    # elbow pin. Use the solution nearest the launcher for the 3L axle.
    anchor = (tail[51][2]+tail[58][2])*.5
    shift = dot(anchor-centre, axis) - sqrt(400-dot(anchor-centre, down)**2)
    joint = centre+shift*axis
    toward = (anchor-joint).unit()
    for side, i in ((1, 52), (-1, 54)):
        place(i, joint+side*20*Z, toward.cross(Z), -Z)
    place(53, joint, -Z, toward)
    place(55, joint-20*axis, -Z, -down)
    # The inner 5L shaft stops at the back wall of the connector.
    place(56, joint-60*axis, -axis, down)
    old = tail[61][2]
    place(61, centre, -Z, down)
    feed = cos(radians(22.5))*axis + sin(radians(22.5))*down
    clip = centre-60*down-20*axis
    place(63, clip-40*feed-100*Z.cross(feed), Z, feed)
    for i in (62, 68, 69):
        _, _, p, x, y, _ = tail[i]
        place(i, p+centre-old, x, y)


def close_links(body):
    """Solve p.59 in the horizontal plane without stretching any link.

    Keep the two opposed crank pins and the four tan pivots fixed. A 6628
    ball is 10 LDU behind its pin origin and a 2736 ball is 12 LDU behind
    its axle origin. Their centres are eight holes apart on a 32293.
    """
    for i, (leg, axle, link) in enumerate(((120, 116, 132), (119, 115, 131),
                                           (117, 113, 125), (118, 114, 126))):
        lower, upper = 60+3*i, 72+5*i
        pivot = body[lower][2] - 40*Y
        start = body[link][2]
        offset = start - pivot
        planar = offset - offset.y*Y
        d = hypot(*planar)
        along = (40**2 + d**2 - (160**2-offset.y**2))/(2*d)
        side = -1 if i < 2 else 1
        n = Y.cross(planar).unit()
        if side*n.x < 0:
            n = -n
        radial = planar.unit()*along + n*sqrt(40**2-along**2)
        former = body[upper+3][2] - 10*Y - pivot
        a, b = former.unit(), radial.unit()
        c = sum(x*y for x,y in zip(a,b))
        s = a.cross(b).y

        def rotate(v):
            return Vec(c*v.x+s*v.z, v.y, c*v.z-s*v.x)

        # Rotate the two joined output arms about their common tan pivot.
        for idx in (*range(lower, lower+3), *range(upper, upper+5), leg):
            pid, col, point, *basis = body[idx]
            body[idx] = pid, col, pivot + rotate(point-pivot), *map(rotate, basis)

        # LEGO pp. 56–57, step 28. The 3L mounting axle crosses the
        # axle bore of the red 42003 and the second round hole of each
        # outer-leg beam. The two beam centres flank the block by 20 LDU.
        _, _, block, block_x, block_y, _ = body[upper+4]
        axis = block_x.unit()
        bore = block - 20*axis.cross(block_y).unit().cross(axis)
        pid, col, _, old_x, _, old_z = body[leg]
        z = axis if sum(a*b for a,b in zip(old_z, axis)) > 0 else -axis
        x = (old_x - z*sum(a*b for a,b in zip(old_x, z))).unit()
        body[leg] = pid, col, bore + 20*x + 20*z, x, z.cross(x), z
        pid, col, _, old_axis, _, _ = body[axle]
        x = axis if sum(a*b for a,b in zip(old_axis, axis)) > 0 else -axis
        y = x.cross(Y).unit()
        body[axle] = pid, col, bore, x, y, x.cross(y)

        pid, col, _, _, up, _ = body[link]
        z = (pivot+radial-start).unit()
        x = up.cross(z).unit()
        body[link] = pid, col, start, x, z.cross(x), z


class Frame:
    def __init__(self, book, records, name="main", origin=Vec(0, 0, 0), x=X, y=Y):
        self.book, self.records, self.name = book, records, name
        self.o, self.x, self.y, self.z = origin, x, y, x.cross(y)

    def axis(self, v):
        return self.x*v.x + self.y*v.y + self.z*v.z

    def pose(self, n):
        pid, col, p, x, y, z = self.records[self.name][n]
        # OMR basis vectors have three decimals. Preserve the first axis and
        # square the other two locally before any parent transforms are applied.
        x = x.unit()
        y = x.cross(y).unit().cross(x)
        if max(abs(a-b) for a,b in zip(z, x.cross(y))) > .003:
            raise ValueError((self.name, n, "non-rigid transform"))
        return pid, col, self.o + self.axis(p), self.axis(x), self.axis(y)

    def child(self, n):
        name, _, p, x, y = self.pose(n)
        return Frame(self.book, self.records, name, p, x, y)

    def part(self, pid, col, p, x=X, y=Y):
        self.book.part(pid, col, (self.o + self.axis(p))*.05, self.axis(x), self.axis(y))

    def add(self, start=0, end=None):
        for n in sorted(self.records[self.name]):
            if n < start or (end is not None and n > end):
                continue
            pid, col, p, x, y = self.pose(n)
            if pid in self.records:
                self.child(n).add()
                continue
            if self.name == "body":
                if n == 133:  # Four outer pivots on p.43. No fifth overlapping ball pin.
                    continue
                if n == 79:  # Last hole of this rotated 7L, opposite the pin at row 74.
                    _, _, center, i, j = self.pose(77)
                    p = center + i.cross(j)*60 - self.y*10
                    x, y = self.y, -i.cross(j)
            if pid == "95646c01":  # AA compartment, p.24
                pid = "95646"
            self.book.part(pid, col, p*.05, x, y)


def fairing(brick, side):
    # pp.64–67. Local +Z is towards the screen. The closest black pin
    # on the short panel fits the rearmost upper hole of the brick.
    brick.part(32523, BLACK, Vec(side*120, 20, 20), Y, Z)
    for offset in (100, 140):
        brick.part(6558, BLUE, Vec(side*offset, 20, 20), Z, Y)
    brick.part(64391 if side > 0 else 64683, WHITE, Vec(side*100, 0, 40), Y*side, X*(-side))
    brick.part(64681 if side > 0 else 64393, WHITE, Vec(side*100, 0, 0), Y*(-side), X*(-side))
    for z in (-80, -40, 80):
        brick.part(2780, BLACK, Vec(side*90, 0, z))


def layout(book):
    main = Frame(book, read())
    bot = main.child(0)
    tail, body = bot.child(1), bot.child(0)
    magazine = tail.child(63)
    near, far = [1, -.66, -.85], [-1, -.66, -.85]
    under = [-.7, 1, -.63]
    stage = book.step
    # Stage numbers, page links and text are in instructions.txt.
    stage(1, near)
    tail.add(0, 4)
    stage(2, near)
    tail.add(5, 10)
    stage(3, far)
    tail.add(11, 16)
    stage(4, far)
    tail.add(17, 29)
    stage(5, near)
    tail.add(30, 41)
    stage(6, far)
    tail.add(42, 49)
    stage(7, [1, -.3, -.5])
    tail.add(50, 60)
    stage(8, far)
    tail.add(61, 61)
    stage(9, near, 9)
    magazine.add(0, 5)
    stage(10, far, 9)
    magazine.add(6)
    stage(11, near)
    tail.add(64, 66)
    stage(12, far)
    for n in (62, 68, 69):
        tail.add(n, n)
    stage(13, far, 13)
    body.add(0, 9)
    stage(14, far, 13)
    body.add(10, 19)
    stage(15, far, 13)
    body.add(20, 25)
    stage(16, far, 16)
    body.child(26).add(0, 6)
    stage(17, near, 16)
    body.child(26).add(7)
    stage(18, near, 13)
    body.add(27, 35)
    stage(19, near, 13)
    body.add(36, 50)
    stage(20, near, 13)
    body.add(51, 56)
    stage(21, under, 13)
    body.add(57, 71)
    stage(22, [-.2, -1, -.25], 13)
    body.add(72, 91)
    stage(23, near, 13)
    body.add(92, 97)
    stage(24, [0, -.5, -1], 24)
    body.child(98).add(0, 9)
    stage(25, [0, -.5, -1], 24)
    body.child(98).add(10)
    stage(26, [0, -.5, 1], 26)
    body.child(99).add()
    stage(27, [-1, -1, -.5], 13)
    body.add(100, 104)
    stage(28, [1, -.54, .95], 13)
    body.add(105, 112)
    stage(29, near, 29)
    body.child(117).add()
    stage(30, [0, -.72, -1], 13)
    body.add(118, 120)
    body.add(113, 116)
    stage(31, [1, -.7, .3], 13)
    body.add(121, 126)
    stage(32, [-1, -.7, -.3], 13)
    body.add(127, 132)
    stage(33, near, 13)
    body.add(134, 139)
    stage(34, [1, -.9, -.64])
    # pp.9–10 and 63. The top two friction pins on each upright carry the covers.
    tail.part(64391, WHITE, Vec(0, -140, -40), Y, Z)
    tail.part(64683, WHITE, Vec(0, -140, 40), -Y, -Z)
    stage(35, near)
    fairing(tail.child(66), 1)
    stage(36, far)
    fairing(tail.child(66), -1)
    stage(37, [1, -1, -.3], 37)
    bot.child(4).add(0, 8)
    stage(38, [0, -1, -.3], 37)
    bot.child(4).add(9)
    bot.child(5).add()
    stage(39, [0, -1, -.7])
    bot.add(2, 3)
    bot.add(6, 6)
    stage(40, [.55, .7, -1])
    bot.add(7, 15)
    stage(41, near, 41)
    bot.child(16).add(0, 11)
    stage(42, [1, -.38, .95], 41)
    bot.child(16).add(12)
    stage(43, near, 43)
    main.child(1).add(0, 4)
    stage(44, near, 43)
    main.child(1).add(5, 18)
    stage(45, [0, -.5, 1], 43)
    main.child(1).add(19)
