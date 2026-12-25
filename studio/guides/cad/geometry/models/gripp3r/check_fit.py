"""Check selected GRIPP3R dimensions in the exported pose. No renderer needed."""
from math import dist, hypot
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from home_steps import Vec, Y, Z
from render import stages


def check_fit(path=HERE / 'model.ldr'):
    groups = stages(path)

    def parts(step, pid, count):
        found = [(Vec(*p)*.05, *(Vec(*r[i::3]) for i in range(3)))
                 for code, _, p, r in groups[step-1][1] if code == str(pid)]
        if len(found) != count:
            raise ValueError((step, pid, 'unexpected count', len(found), count))
        return found

    def match(actual, expected, label, tolerance=1e-5):
        if abs(actual-expected) > tolerance:
            raise ValueError((label, actual, expected))

    def shaft(point, centre, axis, reach, label):
        match(hypot(*(point-centre).cross(axis)), 0, label)
        if dist(centre, point) > reach+1e-5:
            raise ValueError((label, 'axle too short'))

    # The two roller tyres have a 19 LDU outer radius. The four tyres of
    # the separate tower measure 54 LDU in radius and 54 LDU in width.
    rollers = []
    for step in (5, 6):
        roller, _, _, axis = parts(step, 50951, 1)[0]
        match(abs(axis.y), 1, 'roller axis')
        for centre, x, _, z in parts(step, 32009, 2):
            shaft(centre+4*x, roller, axis, 1, 'tip')
            pivot = parts(step, 59426, 1)[0][0]
            shaft(centre-8*z, pivot, axis, 4.25, 'pivot')
        short = parts(step, 32271, 1)[0][0]
        shaft(short, pivot, axis, .25, 'short upper beam')
        rollers.append(roller)
    a, b = rollers
    match(dist(a, Vec(-b.x, b.y, b.z)), 0, 'mirrored jaws')
    gap = dist(a, b)-2*.95
    if gap <= 5.4:
        raise ValueError(('opening narrower than load', gap))
    tyres = sorted(parts(15, 44309, 4), key=lambda p: p[0].y)
    for upper, lower in zip(tyres, tyres[1:]):
        match(dist(upper[0]+2.7*Y, lower[0]), 0, 'tyre spacing')
    gear = parts(15, 32498, 1)[0][0]
    match(dist(gear+1.85*Y, tyres[0][0]), 0, 'tower gear')
    tie, _, _, direction = parts(15, 6632, 1)[0]
    shafts = parts(14, 3706, 4)
    blocks = parts(14, 32184, 4)
    for centre, axis, _, _ in shafts:
        seats = [c+s*y for c, x, y, _ in blocks for s in (-1, 1)
                 if hypot(*axis.cross(x)) < 1e-5 and
                 hypot(*(c+s*y-centre).cross(axis)) < 1e-5]
        if len(seats) != 2:
            raise ValueError(('tower axle seats', seats))
        for socket in seats:
            shaft(socket, centre, axis, 2.5, 'tower blocks')
    for hole in (tie, tie+2*direction):
        match(min(dist(hole, c+y*2.55) for c, x, _, _ in shafts
                  for y in (x, -x)), 0, 'thin top beam')

    # Each 8L shaft goes through the connector, the full sleeve and
    # the upper hole of the outer block. Check both handed assemblies.
    for step in (16, 18):
        centre, axis, _, _ = parts(step, 55013, 1)[0]
        sleeve, bore, _, _ = parts(step, 62462, 1)[0]
        connector, hole, _, _ = parts(step, 32039, 1)[0]
        block, socket, down, _ = parts(step, 42003, 1)[0]
        for vector in (bore, hole, socket):
            match(hypot(*axis.cross(vector)), 0, 'shoulder shaft alignment')
        for end in (sleeve+bore, sleeve-bore):
            shaft(end, centre, axis, 4, 'sleeve')
        match(dist(connector+1.5*axis, sleeve), 0, 'inner connector')
        match(dist(block-down, sleeve+1.5*axis), 0, 'upper socket')
        match(dist(block-down, centre+3.5*axis), 0, 'stop seating')

    # Cam end sockets are at local Y = +/-1. They share a pair of 2L
    # axles through the last and third-last holes in the long centre beam.
    origin, _, _, z = parts(21, 32009, 1)[0]
    for axle, axis, _, _ in parts(21, 32062, 2):
        match(min(dist(axle, origin-k*z) for k in (6, 8)), 0, 'cam axle')
        for cam, _, y, _ in parts(21, '6575a', 2):
            match(min(dist(axle, cam+d*y) for d in (-1, 1)), .75, 'cam spacing')
            shaft(min((cam+y, cam-y), key=lambda p: dist(p, axle)),
                  axle, axis, .75, 'cam hole')

    blades = parts(26, '98568p02', 6)
    for socket, vector, y, _ in parts(26, 6536, 4):
        match(min(dist(root+.5*vector, socket)+dist(-z, vector)
                  for root, _, _, z in blades), 0, 'crest socket')
        match(min(dist(socket+y, pin+(1 if code == 6558 else .5)*Z)
                  for code, count in ((6558, 3), (2780, 2))
                  for pin, _, _, _ in parts(26, code, count)), 0, 'crest pin')
    tips = [root-11.44*z for root, _, _, z in blades]
    for tip in tips:
        match(min(dist(Vec(-tip.x, tip.y, tip.z), t) for t in tips), 0, 'crest symmetry')

    # Compare the two rim centres and the crest of each track with the
    # nominal rubber pitch path, using the 1.90 and 2.35 stud outer radii.
    for step in (8, 10):
        arcs = [p for p, *_ in parts(step, '53992k02', 12)]
        rims = parts(step-1, 56145, 2)
        for rim, _, _, axis in rims:
            match(sum(dist(p, rim) < 1e-5 for p in arcs), 5, 'rim arc')
            match(abs(axis.x), 1, 'rim axis')
            for pos, direction, _, _ in parts(step-1, 55013, 2):
                if abs(pos.z-rim.z) < 1e-5:
                    shaft(rim, pos, direction, 2.25, 'rim shaft')
        high = min(arcs, key=lambda p: p.y)
        gears = parts(step, 32498, 2)
        for p, _, _, axis in gears:
            match(abs(axis.x), 1, 'idler axis')
            match(abs(p.x-high.x), .5, 'idler pair')
            match(p.z, high.z, 'idler longitudinal offset', .1)
            match(p.y-2.35, high.y-1.90, 'idler summit', .01)
        for start, end, n in ((arcs[0], arcs[5], 11), (arcs[5], high, 7),
                              (high, arcs[0], 6)):
            match(dist(start, end), n, 'track tangent')
            for i in range(n):
                mid = start+((i+.5)/n)*(end-start)
                match(min(dist(p, mid) for p, *_ in parts(step, '53992k01', 24)),
                      0, 'track spacing')
    print(f'GRIPP3R roller gap {gap:.3f} studs, load 5.400, margin {gap-5.4:.3f}. '
          'Tower, shoulders, cams, crest and track stations passed.')


if __name__ == '__main__':
    check_fit()
