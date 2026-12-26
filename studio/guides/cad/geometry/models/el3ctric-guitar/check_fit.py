"""Check the exported guitar against the official LDraw meshes, offline."""

from argparse import ArgumentParser
from functools import cache
from math import cos, sin, radians
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from connections import Library, model, placed


def downward_shift(upper, lower):
    """Required +Y shift of a lower mesh under an upper mesh, in LDU.

    Over each pair of overlapping XZ projections, the height difference
    is affine. Its maximum occurs at an enclosed vertex or edge crossing.
    Degenerate projections contribute their edges and end points.
    """
    def candidates(a, b):
        lo, hi = b.min(axis=(0, 1)), b.max(axis=(0, 1))
        keep = (a[:, :, 1].max(axis=1) >= lo[1])
        for k in (0, 2):
            keep &= a[:, :, k].min(axis=1) <= hi[k]
            keep &= a[:, :, k].max(axis=1) >= lo[k]
        return a[keep]

    upper = candidates(upper, lower)
    if not len(upper):
        return 0.
    # Reverse Y for the opposite broad-phase test.
    flip = np.array([1, -1, 1])
    lower = candidates(lower*flip, upper*flip)*flip
    if not len(lower):
        return 0.

    def cross(a, b):
        return a[:, 0]*b[:, 2] - a[:, 2]*b[:, 0]

    def coordinates(r, u, v):
        den = cross(u, v)
        den[np.abs(den) < 1e-10] = np.nan
        return cross(r, v)/den, cross(u, r)/den

    def vertices(a, b, sign):
        q, u, v = b[:, 0], b[:, 1]-b[:, 0], b[:, 2]-b[:, 0]
        peak = 0.
        for p in a.transpose(1, 0, 2):
            t, w = coordinates(p-q, u, v)
            good = (t >= -1e-8) & (w >= -1e-8) & (t+w <= 1+1e-8)
            d = sign*(p[:, 1]-q[:, 1]-t*u[:, 1]-w*v[:, 1])
            peak = max(peak, d[good].max(initial=0.))
        return peak

    lo, hi = lower.min(axis=1), lower.max(axis=1)
    peak = 0.
    for start in range(0, len(upper), 128):
        chunk = upper[start:start+128]
        low, high = chunk.min(axis=1), chunk.max(axis=1)
        near = high[:, None, 1] >= lo[:, 1]
        for k in (0, 2):
            near &= low[:, None, k] <= hi[:, k]
            near &= high[:, None, k] >= lo[:, k]
        i, j = np.nonzero(near)
        if not len(i):
            continue
        a, b = chunk[i], lower[j]
        peak = max(peak, vertices(a, b, 1), vertices(b, a, -1))
        for k in range(3):
            p, u = a[:, k], a[:, k-1]-a[:, k]
            for h in range(3):
                q, v = b[:, h], b[:, h-1]-b[:, h]
                t, w = coordinates(q-p, u, -v)
                good = ((t >= -1e-8) & (t <= 1+1e-8)
                        & (w >= -1e-8) & (w <= 1+1e-8))
                d = p[:, 1] + t*u[:, 1] - q[:, 1] - w*v[:, 1]
                peak = max(peak, d[good].max(initial=0.))
    return peak


def verify(library, rows):
    assert len(rows) == 246

    def part(n, stage, number):
        actual_stage, name, matrix = rows[n-1]
        assert (actual_stage, name) == (stage, f'{number}.dat'), (n, actual_stage, name)
        return name, matrix

    @cache
    def mesh(n):
        _, name, matrix = rows[n-1]
        return placed(library.triangles(name), matrix) / 20

    # Check the brick's actual USB-A, speaker and port edges. Resolve the
    # subassemblies from the library rather than relying on the camera.
    brick_name, brick_pose = part(36, 5, 95646)
    body = brick_pose @ dict(library.refs(brick_name))['99141c01.dat']
    shell = library.refs('99141c01.dat')
    def socket(name):
        return (body @ dict(shell)[name])[:3, 3]

    np.testing.assert_allclose(socket('11032.dat'), [-87, 35, 40])
    np.testing.assert_allclose(socket('4-4disc.dat'), [86, 32, 1])
    inputs = [(body @ m)[2, 3] for ref, m in shell if ref == '54732b.dat']
    np.testing.assert_allclose(inputs, [-139]*4)
    assert socket('11035.dat')[2] == 139
    assert part(60, 7, 95648)[1][2, 3] < 0 < part(89, 12, 99455)[1][2, 3]
    assert part(218, 31, 32278)[1][2, 3] == -20
    for n, design, side in ((144, 64393, -1), (147, 64681, -1),
                            (150, 64683, 1), (153, 64391, 1)):
        assert part(n, 23, design)[1][2, 3]*side > 0

    # Every neck, sensor rack and underside pin must enter a real EV3
    # shell hole. Check both coaxiality and length of engagement in LDU.
    bores = placed(np.asarray(library.holes(brick_name)), brick_pose)
    for n in (29, 30, 34, 35, 37, 38, 42, 43, 51, 52, 63, 64):
        stage = 4 if n < 36 else 5 if n < 47 else 6 if n < 60 else 8
        name, m = part(n, stage, 2780)
        a, b = placed(library.pin_axis(name), m)
        direction = (b-a)/np.linalg.norm(b-a)
        d = bores-a
        radial = np.linalg.norm(np.cross(d, direction), axis=2)
        lo, hi = np.sort(d @ direction, axis=1).T
        within = np.minimum(hi, np.linalg.norm(b-a)) - np.maximum(lo, 0)
        assert np.any((radial.max(axis=1) < .01) & (within > 16)), n
    print('Brick: USB-A by neck, speaker by rack, all 12 housing pins aligned')

    # The measured finding uses LDU. The other tests use studs.
    stem, transform = part(61, 8, 87082)
    pin, pose = part(63, 8, 2780)
    a, b = placed(library.pin_axis(stem), transform)
    np.testing.assert_allclose([a, b], [[100, 0, -110], [100, 0, -50]])
    bore, = library.holes(stem)
    np.testing.assert_allclose(placed(np.asarray(bore), transform),
                               [[90, 0, -80], [110, 0, -80]])
    np.testing.assert_allclose(placed(library.pin_axis(pin), pose),
                               [[70, 0, -80], [110, 0, -80]])

    # Reproduce exactly the long pin's core filter from connections.py.
    points = placed(library.samples(pin), pose)
    x, y, z = points.T
    hit = points[(np.hypot(x-100, y) < 3) & (z > a[2]+1.5) & (z < b[2]-1.5)]
    assert len(hit) > 3 and hit[:, 0].min() > 90 and hit[:, 0].max() < 110
    # The LDraw circular profiles use faceted cylinders of nominal radius 6.
    assert np.hypot(hit[:, 1], hit[:, 2]+80).max() < 6.001
    eye = placed(library.samples(stem), transform)
    assert np.hypot(eye[:, 1], eye[:, 2]+80).min() > 5.88
    print(f'Pin eye #61/#63: {len(hit)} flagged samples inside transverse bore')

    # The two motor covers share both pins. Resolve their paired bores
    # and the upturned end sockets from the actual panel meshes.
    for n, number, side in ((110, 64391, 1), (111, 64683, -1)):
        panel, pose = part(n, 15, number)
        holes = placed(np.asarray(library.holes(panel)), pose)
        for pin_id, x in ((86, 240), (88, 200)):
            name, m = part(pin_id, 11, 6558)
            a, b = placed(library.pin_axis(name), m)
            np.testing.assert_allclose([a, b], [[x, -20, 30], [x, -20, -30]])
            expected = np.array([[x, -20, 10*side], [x, -20, 28*side]])
            assert np.any(np.all(np.isclose(holes, expected), axis=(1, 2))), n
        end = np.array([[240, -10, 40*side], [240, -30, 40*side]])
        assert np.any(np.all(np.isclose(holes, end), axis=(1, 2))), n
        for other in (89, 136, 139):
            assert downward_shift(20*mesh(n), 20*mesh(other)) < 1e-4, (n, other)

    # Match the rib cross, axle and tooth in both position and phase.
    for n in (138, 141):
        _, rib = part(n-2, 21, 32009)
        axle, m = part(n-1, 21, 32062)
        _, tooth = part(n, 21, 41669)
        bottom = (rib @ [0, 0, -160, 1])[:3]
        top = bottom - [0, 20, 0]
        np.testing.assert_allclose(tooth[:3, 3], top)
        np.testing.assert_allclose(placed(library.pin_axis(axle), m),
                                   [top-[0, 9.5, 0], bottom+[0, 9.5, 0]])
        np.testing.assert_allclose(tooth[:3, 1], [0, -1, 0])
        np.testing.assert_allclose(tooth[:3, 2], rib[:3, 2])
        np.testing.assert_allclose(tooth[:3, 2], -m[:3, 1])
        assert downward_shift(20*mesh(n), 20*mesh(36)) < 1e-4, n
    print('Motor covers: four pin engagements, both end sockets up. Teeth clear of EV3')

    # Separate the spring-loaded button from its fixed housing. The
    # library supplies a fully extended button in the single sensor part.
    sensor, pose = part(60, 7, 95648)
    refs = dict(library.refs(sensor))

    def sensor_mesh(name):
        return placed(library.triangles(name), pose @ refs[name])

    button = sensor_mesh('99386.dat')
    housing = sensor_mesh('99385c01.dat')
    face = button[:, :, 1].min()
    rim = housing[:, :, 1].min()
    np.testing.assert_allclose([face, rim], [0, 10])
    part(67, 9, 32184)
    for n in (71, 72):
        part(n, 9, '6575b')
    _, shaft = part(73, 9, 87083)
    _, arm = part(74, 9, 32184)
    part(77, 11, 64179)
    origin = shaft[:3, 3]
    np.testing.assert_allclose(shaft[:3, 0], [1, 0, 0])
    np.testing.assert_allclose(arm[:3, :3], shaft[:3, :3])
    frame = 20*mesh(77)
    corner = frame.min(axis=(0, 1))
    # Inferred lever limit. The frame edge touches the arm web.
    assert abs((corner-origin) @ arm[:3, 2] - 9) < .0001
    angle = np.arctan2(arm[1, 2], arm[2, 2])
    assert 55 < np.degrees(angle) < 55.1
    link = np.concatenate([20*mesh(n) for n in range(67, 77)])
    shifts = []
    for delta in np.linspace(0, angle-radians(40), 13):
        c, s = cos(delta), sin(delta)
        rotation = np.array([[1, 0, 0], [0, c, -s], [0, s, c]])

        def turn(points):
            return (points-origin) @ rotation.T + origin

        moving = turn(link)
        assert downward_shift(turn(20*mesh(74)), frame) < 1e-4
        assert moving[..., 1].max() < rim
        shift = downward_shift(moving, button)
        assert 0 < shift < rim-face
        assert downward_shift(moving, button+[0, shift, 0]) < 1e-4
        shifts.append(shift)
    assert .10 < shifts[0] < .11 and 2.95 < shifts[-1] < 2.96
    assert np.all(np.diff(shifts) > 0)
    print(f'Lever: {len(shifts)} poses, frame and shell clear, '
          f'button depression {shifts[0]:.3f} to {shifts[-1]:.3f} LDU')

    # Check the handle against the brick, using every triangle whose
    # projections overlap the brick's X and Z extents. Test a small lift.
    part(36, 5, 95646)
    _, drive = part(99, 14, 4519)
    np.testing.assert_allclose(drive[:3, 0], [0, 0, 1])
    x0, y0 = drive[:2, 3]/20
    brick = mesh(36)
    left, right = brick.min(axis=1), brick.max(axis=1)
    for delta in np.linspace(-5, 5, 21):
        c, s = cos(radians(delta)), sin(radians(delta))
        for n in range(100, 109):
            q = mesh(n)
            x, y, z = q.transpose(2, 0, 1)
            u = x0 + (x-x0)*c - (y-y0)*s
            v = y0 + (x-x0)*s + (y-y0)*c
            near = ((right[:, 0] >= u.min())
                    & (left[:, 0] <= u.max())
                    & (right[:, 2] >= z.min())
                    & (left[:, 2] <= z.max()))
            if near.any():
                assert v.max() < left[near, 1].min(), (n, delta)
    print('Handle: 21 poses clear of EV3 housing')

    # The slider's 3 by 1 passage surrounds three beam layers. Derive
    # the occupied rail intervals and check the envelope at quarter studs.
    part(195, 29, 32316)
    for n, panel in ((213, 64391), (215, 64683)):
        assert part(n, 30, panel)[1][2, 3] == -60
    layers = {z: set() for z in (-1, 0, 1)}
    lengths = {'32278.dat': 15, '41239.dat': 13, '32523.dat': 3, '32316.dat': 5}
    for n in (9, *range(170, 195), 218):
        _, name, m = rows[n-1]
        if name not in lengths:
            continue
        x, y, z = m[:3, 3]/20
        assert y == 0 and abs(m[0, 2]) == 1 and x == int(x)
        half = lengths[name]//2
        layers[z].update(range(int(x)-half, int(x)+half+1))
    for layer in layers.values():
        assert set(range(-42, -20)) <= layer
    for n in range(195, 216):
        tri = mesh(n)
        low, high = tri.min(axis=1), tri.max(axis=1)
        separated = ((low[:, 1] >= .4999) | (high[:, 1] <= -.4999)
                     | (low[:, 2] >= 1.5499) | (high[:, 2] <= -1.5499))
        assert separated.all(), n
        for dx in np.linspace(-6, 12, 73):
            assert -42.5 < low[:, 0].min()+dx and high[:, 0].max()+dx < -20.5
    print('Slider: 73 poses along 18 studs within the continuous rail section')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('library', type=Path, help='Official LDraw library ZIP')
    lib = Library(parser.parse_args().library)
    verify(lib, model(lib, HERE / 'model.ldr'))
