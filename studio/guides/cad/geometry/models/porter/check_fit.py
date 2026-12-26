"""Check Porter motor supports, tray pivots and through-bore contacts offline."""
from pathlib import Path
import json
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from connections import Library, issues, model, placed


def rotation(angle):
    t = np.deg2rad(angle)
    c, s = np.cos(t), np.sin(t)
    return np.array([[1., 0., 0.], [0., c, -s], [0., s, c]])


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
    base = model(library, HERE / "model.ldr")
    steps = json.loads((HERE / 'steps.json').read_text(encoding="utf8"))
    order = [i for s in steps for i in s["placements"]]
    assert len(base) == len(order) == 222 and base[-1][0] == len(steps) == 42
    assert sorted(order) == list(range(1, 223))

    for pin, brace in ((54, 52), (55, 53), (104, 102), (105, 103)):
        cross_bore(library, base[pin-1], base[brace-1])
    assert np.allclose(base[66][2][:3, 1], base[71][2][:3, 0], atol=1e-5)
    for position in (94, 95, 96):
        assert np.allclose(base[position-1][2][:3, 1], [0, 1, 0])

    # Printed steps 49-52. LDraw 87082 has a central round through hole.
    # The stock checker models the full length as a solid pin. These IDs
    # refer to the final placement order, counting from one in model.ldr.
    expected = {
        (141, 147): "left inner bearing on stopped axle",
        (142, 147): "left outer bearing on stopped axle",
        (143, 152): "left motor attachment",
        (144, 149): "right inner bearing on stopped axle",
        (145, 149): "right outer bearing on stopped axle",
        (146, 153): "right motor attachment",
    }
    for i, j in expected:
        _, name, a = base[i-1]
        _, member, b = base[j-1]
        assert name == "87082.dat"
        assert member == ("2780.dat" if j in (152, 153) else "32209.dat")
        (bore,) = library.holes(name)
        assert np.allclose(bore, [[0., -10., 0.], [0., 10., 0.]])
        segment = placed(library.pin_axis(member), b)
        local = (segment - a[:3, 3]) @ a[:3, :3]
        assert np.max(np.abs(local[:, [0, 2]])) < .001
        assert local[:, 1].min() <= -9 and local[:, 1].max() >= 9

    # The CAD takes a 15-degree lean. Turn the entire tray around the two
    # 5L pivots, including its two underside brackets and all panel pins.
    pivot = rotation(-15) @ [0., -160., 280.]
    for pitch in (0, 45):
        rot = rotation(pitch)
        rows = []
        for (step, name, m), number in zip(base, order, strict=True):
            if 195 <= number <= 216:
                m = m.copy()
                m[:3, 3] = pivot + rot @ (m[:3, 3]-pivot)
                m[:3, :3] = rot @ m[:3, :3]
            rows.append((step, name, m))
        by_id = dict(zip(order, rows, strict=True))
        for number in (183, 190):
            _, name, m = by_id[number]
            assert name == "32073.dat"
            assert np.allclose(m[1:3, 3], pivot[1:3], atol=.001)
            assert abs(m[0, 0]) == 1
        check_fasteners(library, by_id)
        problems = list(issues(library, rows))
        print(f"Tray {pitch} degrees, {len(rows)} parts, {len(problems)} raw findings")
        found = set()
        for kind, ids, reason in problems:
            pair = tuple(int(i)+1 for i in ids)
            print(kind, pair, expected.get(pair, reason))
            assert kind == "solid-plastic" and pair in expected
            found.add(pair)
        assert found == set(expected) and len(problems) == len(expected)
        print("All six are verified transverse bores. No other findings.")


def check_fasteners(library, by_id):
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
    assert len(attached) == 123
    # Both ends of the steering bar and the two red mounting brackets.
    assert {140, 141, 143, 217} <= attached[142]
    assert {146, 147, 149, 219} <= attached[148]
    assert {144, 155} <= attached[145]
    assert {150, 160} <= attached[151]
    # The three segments of the upper cross axle, followed by the tray.
    assert {119, 132} <= attached[136]
    assert {114, 119, 120} <= attached[187]
    assert {127, 132, 133} <= attached[194]
    assert {181, 182, 184, 205} <= attached[183]
    assert {188, 189, 191, 215} <= attached[190]
    # Both moving links engage their respective crank rods.
    assert {23, 24, 33} <= attached[31]
    assert {63, 64, 73} <= attached[71]


if __name__ == "__main__":
    check(Library(Path(sys.argv[1])))
