"""Check the exported R3PTAR joints in studs. No renderer or CAD input required."""
from math import dist, hypot
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from home_steps import Vec, X, Y, Z
from render import stages


def check_fit(path=HERE / 'model.ldr'):
    groups = stages(path)

    def parts(step, pid, count):
        rows = [(Vec(*pos)*.05, *(Vec(*m[i::3]) for i in range(3)))
                for code, _, pos, m in groups[step-1][1] if code == str(pid)]
        if len(rows) != count:
            raise ValueError((step, pid, 'unexpected count', len(rows), count))
        return rows

    def same(a, b, reason):
        if dist(a, b) > 1e-5:
            raise ValueError((reason, a, b))

    def seat(hole, axis, shaft, length):
        centre, direction = shaft[:2]
        same(direction.cross(axis), Vec(0, 0, 0), 'non-parallel axes')
        same((hole-centre).cross(axis), Vec(0, 0, 0), 'off-axis seat')
        if dist(hole, centre) > (length-1)*.5+1e-5:
            raise ValueError(('shaft too short', shaft, hole))

    def nearest(point, rows):
        return min(rows, key=lambda p: dist(point, p[0]))

    # pp.29–37. The top and bottom red cross blocks share two
    # through-axles. The 42003 pin holes face the side rails.
    for step in (7, 9):
        blocks = parts(step, 32184, 2)
        shafts = parts(step, 4519, 2 if step == 7 else 4)
        for centre, x, y, _ in blocks:
            for hole in (centre+y, centre-y):
                seat(hole, x, nearest(hole, shafts), 3)
        for centre, x, y, z in parts(step, 42003, 2):
            cross = centre-y
            seat(cross, x, nearest(cross, parts(step, 43093, 2)), 2)
            for hole in (centre, centre+y):
                seat(hole, z, nearest(hole, parts(step, 2780, 4 if step == 7 else 6)), 2)

    # pp.31–34. The 87408 fork has an inner face 1.5 studs from
    # the vertical shaft and .5 from the transverse shaft. These offsets
    # include the .15 stud back-to-origin distance for the bevel parts.
    origin, _, forward, _ = parts(8, 87408, 1)[0]
    crossing = origin-2.5*forward
    same(forward, Z, 'fork opening')
    horizontal = parts(8, 4519, 1)[0]
    vertical = parts(8, 3706, 1)[0]
    small, _, _, axis = parts(8, 6589, 1)[0]
    large, _, _, upright = parts(8, '32198a', 1)[0]
    same(small-.15*axis, crossing+1.5*Z, '12-tooth back face')
    same(large+.15*upright, crossing-.5*Y, '20-tooth back face')
    same(axis, -Z, 'pinion face')
    same(upright, -Y, 'crown face')
    seat(crossing+2*Z, Z, horizontal, 3)
    seat(crossing-Y, Y, vertical, 6)
    motor, _, _, line = parts(10, 99455, 1)[0]
    same(motor, crossing+3*line, 'medium motor socket')
    same(horizontal[0]+1.5*horizontal[1], motor+line, 'axle insertion')
    bar = parts(8, 6558, 1)[0]
    block, upright, offset, bore = parts(8, 6536, 1)[0]
    seat(block, upright, vertical, 6)
    seat(block+offset, bore, bar, 3)
    # The two 2L sleeves butt against opposite faces of the 1L block.
    # Coaxiality alone would miss a sleeve sliding through the block.
    sleeves = parts(8, 62462, 2)
    for side in (-1, 1):
        out = side*bar[1]
        target = bar[0]+1.5*out
        tube, line, _, _ = nearest(target, sleeves)
        same(tube, target, 'sleeve centre')
        seat(tube-.5*out, line, bar, 3)
    tie, _, axis, along = parts(8, 6632, 1)[0]
    for hole in (tie, tie+2*along):
        axle = nearest(hole, parts(8, 32062, 2))
        seat(hole+.25*axis, axis, axle, 2)
        seat(hole+.75*axis, axis, axle, 2)

    # pp.20–23 and 41–49. Compare the actual tyre radii with the
    # common contact plane, independently of the off-centre bare rims.
    rear = parts(5, 2815, 2)
    ground = rear[0][0].y+1.90
    for centre, _, _, axis in rear:
        seat(centre, axis, parts(5, 44294, 1)[0], 7)
        same((centre.y+1.9,), (ground,), 'rear tyre level')
    for step in (10, 11):
        tyre, _, _, axis = parts(step, 50951, 1)[0]
        seat(tyre, axis, parts(step, 32556, 1)[0], 3)
        same((tyre.y+.95,), (ground,), 'front tyre level')
        rims = sorted(parts(step, 42610, 2), key=lambda r: dist(r[0], tyre))
        same(tyre, rims[0][0], 'tyre centring')
        bare, _, _, line = rims[1]
        seat(bare, line, parts(step, 6587, 1)[0], 3)
        same((abs(tyre.x-bare.x), tyre.y-bare.y, tyre.z-bare.z),
             (1, 0, 5), 'rim separation')

    # pp.77–90. The two shafts below the neck rails and two at the
    # head form a closed linkage. Check both cheeks against the grey
    # pegs, independently of how the pose was calculated.
    links = parts(17, 32073, 2)
    for centre, x, y, _ in parts(17, 32184, 2):
        for hole in (centre+y, centre-y):
            seat(hole, x, nearest(hole, links), 5)
    main, _, _, up = parts(17, 32278, 1)[0]
    joint = main+7*up
    seat(main-5*up, X, nearest(main-5*up, links), 5)
    seat(joint, X, nearest(joint, parts(19, 32073, 2)), 5)
    bridge, across, _, rise = parts(17, 32526, 1)[0]
    for centre, _, line, direction in parts(17, 41239, 2):
        hole = centre-5*direction
        seat(hole, line, nearest(hole, links), 5)
        for i in (1, 3):
            point = bridge+i*rise
            peg = nearest(point, parts(17, 6558, 2))
            seat(point, X, peg, 3)
            seat(centre+(i+3)*direction, line, peg, 3)
    rear = parts(20, 32073, 1)[0]
    same(bridge+4*rise+2*across, rear[0], '3 x 5 corner')
    for centre, _, axis, d in parts(19, 40490, 2):
        seat(centre-4*d, axis, rear, 5)
        seat(centre-3*d, axis, nearest(joint, parts(19, 32073, 2)), 5)
    hinge = parts(18, 32556, 1)[0]
    same(hinge[0], joint-4*up, 'jaw level')
    pins = parts(18, 3673, 2)
    for c, _, axis, d in parts(18, 32524, 2):
        seat(c-3*d, axis, hinge, 3)
        seat(c-2*d, axis, nearest(c-2*d, pins), 2)
    for c, x, axis, d in parts(20, 32348, 2):
        seat(c, axis, rear, 5)
        hole = c+1.6*x+4.2*d
        seat(hole, axis, nearest(hole, pins), 2)
    print('R3PTAR red blocks, bevel backs, motor coupling, wheel levels, '
          'neck linkage and jaw pins passed.')


if __name__ == '__main__':
    check_fit()
