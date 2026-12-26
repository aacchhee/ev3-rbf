"""Check HOMI3 joints and report the raw results, including six stop-bush seats."""
from collections import Counter
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from connections import Library, issues, model, placed


def cross_bore(library, shaft, socket):
    # 32271 has a cross bore at each end. Only the one coaxial with
    # the current shaft determines the correct quarter-turn orientation.
    _, _, a = shaft
    _, part, b = socket
    for name, placement in library.refs(part):
        if name != 'axlehol4.dat':
            continue
        bore = b @ placement
        axis = bore[:3, 1] / np.linalg.norm(bore[:3, 1])
        if np.linalg.norm(np.cross(axis, a[:3, 3] - bore[:3, 3])) < .001:
            assert abs(axis @ a[:3, 0]) > .99999
            assert max(abs(a[:3, 1] @ bore[:3, k]) for k in (0, 2)) > .99999
            return
    raise AssertionError((shaft, socket))


def check(library):
    rows = model(library, HERE / 'model.ldr')
    steps = json.loads((HERE / 'steps.json').read_text(encoding="utf8"))
    order = [i for s in steps for i in s["placements"]]
    assert len(rows) == len(order) == 226 and rows[-1][0] == len(steps) == 45
    assert sorted(order) == list(range(1, 227))
    assert Counter(p for _, p, _ in rows)["32525.dat"] == 4
    by_id = dict(zip(order, rows, strict=True))

    def at(index, pid, location, direction):
        _, name, matrix = by_id[index]
        assert name == f"{pid}.dat" and np.allclose(matrix[:3, 3], location), index
        assert np.allclose(matrix[:3, 0], direction), index

    for arm in (180, 184):
        cross_bore(library, by_id[185], by_id[arm])

    # The large bevel spans -7..+3 LDU in its local Z direction.
    # Its teeth face inward and the yellow half bush starts at x=20.
    ring = by_id[166][2]
    assert np.allclose(ring[:3, 2], [1, 0, 0])
    assert np.allclose(ring[:3, 3], [17, -120, 120])
    assert np.allclose(ring[:3, 1], [0, np.cos(np.pi/20), np.sin(np.pi/20)])
    for item in (164, 165, 167, 168):
        assert np.allclose(by_id[item][2][:3, 1], ring[:3, 1])

    # Source pp. 49-51. Local -30..-10 of 32054 is bush0.dat. Only
    # the other 40 LDU form the long round pin. The strict core test
    # samples the full 60 LDU length. Check each inserted axle separately.
    expected = {
        (194, 186): "left rear, 3L axle in the upper bush",
        (188, 189): "left front, 2L axle in the lower bush",
        (195, 189): "left front, 2L axle in the upper bush",
        (196, 190): "right rear, 3L axle in the upper bush",
        (192, 193): "right front, 2L axle in the lower bush",
        (197, 193): "right front, 2L axle in the upper bush",
    }
    for n, side in enumerate((-1, 1)):
        rear, front = 60*side, 40*side
        offset = n*6
        at(186+offset, 4519, [rear, -120, -240], [0, 1, 0])
        at(188+offset, 32054, [rear, -160, -240], [0, -1, 0])
        at(189+offset, 32054, [front, -100, 0], [0, 1, 0])
        at(190+offset, 32062, [front, -130, 0], [0, 1, 0])
        at(191+offset, 32054, [front, -160, 0], [0, -1, 0])
    assert any(line.startswith('1 16 -20 0 0 ') and line.endswith(' bush0.dat')
               for line in library.text('32054.dat').splitlines())
    for i, j in expected:
        _, pin, a = rows[i-1]
        _, axle, b = rows[j-1]
        assert pin == '32054.dat' and axle in ('4519.dat', '32062.dat')
        local = placed(library.pin_axis(axle), b)
        local = (local - a[:3, 3]) @ a[:3, :3]
        assert np.max(np.abs(local[:, 1:])) < 1e-6
        # The axle reaches the inner face, stopping before the pin.
        assert -12 <= local[:, 0].max() <= -10 and local[:, 0].min() < -28

    # The roller shaft is perpendicular to the rear rails. The sensor
    # shaft runs fore and aft above the short black beam (pp. 59-60).
    at(25, 60485, [0, 0, -280], [1, 0, 0])
    at(26, 4519, [0, 40, -280], [1, 0, 0])
    at(222, 4519, [200, -40, 100], [0, 0, -1])
    for i, z in ((224, 80), (226, 120)):
        at(i, 43093, [200, -10, z], [0, -1, 0])
    # Check both ends of every fastener, including the hidden stage-38
    # motor supports, rather than accepting one seated end and one free.
    holes = [(i, *placed(np.array([a, b]), matrix))
             for i, (_, part, matrix) in by_id.items()
             for a, b in library.holes(part)]
    owners, starts, ends = map(np.array, zip(*holes))
    axes = ends - starts
    axes /= np.linalg.norm(axes, axis=1)[:, None]
    attached = {}
    for i, (_, part, matrix) in by_id.items():
        if not library.male(part):
            continue
        a, b = placed(library.pin_axis(part), matrix)
        length = np.linalg.norm(b-a)
        u = (b-a) / length
        d = np.linalg.norm(np.cross(starts-a, u), axis=1)
        lo, hi = (starts-a) @ u, (ends-a) @ u
        span = np.minimum(np.maximum(lo, hi), length) - np.maximum(np.minimum(lo, hi), 0)
        mask = (owners != i) & (d < 1) & (np.abs(axes @ u) > .99985) & (span > 3)
        attached[i] = set(owners[mask])
        assert len(attached[i]) >= 2, (i, part, attached[i])
    assert attached[222] == {221, 223, 225}
    assert attached[224] == {84, 223} and attached[226] == {84, 225}
    assert len(attached) == 131
    raw = list(issues(library, rows))
    print(f"{len(rows)} placements, {len(attached)} fasteners, {len(raw)} strict findings")
    found = set()
    for kind, ids, reason in raw:
        pair = tuple(int(i)+1 for i in ids)
        print(kind, pair, expected.get(pair, reason))
        assert kind == 'solid-plastic' and pair in expected
        found.add(pair)
    assert found == set(expected) and len(raw) == len(expected)
    print("All six are named stop-bush seats. No other findings.")


if __name__ == "__main__":
    check(Library(Path(sys.argv[1])))
