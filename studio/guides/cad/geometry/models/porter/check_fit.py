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
    assert len(base) == len(order) == 225 and base[-1][0] == len(steps) == 47
    assert sorted(order) == list(range(1, 226))

    for pin, brace in ((55, 53), (56, 54), (106, 104), (107, 105)):
        cross_bore(library, base[pin-1], base[brace-1])
    assert np.allclose(base[68][2][:3, 1], base[73][2][:3, 0], atol=1e-5)
    for position in (96, 97, 98):
        assert np.allclose(base[position-1][2][:3, 1], [0, 1, 0])

    # Printed steps 49-52. LDraw 87082 has a central round through hole.
    # The stock checker models the full length as a solid pin. These IDs
    # refer to the final placement order, counting from one in model.ldr.
    expected = {
        (143, 149): "left inner bearing on stopped axle",
        (144, 149): "left outer bearing on stopped axle",
        (145, 154): "left motor attachment",
        (146, 151): "right inner bearing on stopped axle",
        (147, 151): "right outer bearing on stopped axle",
        (148, 155): "right motor attachment",
    }
    for i, j in expected:
        _, name, a = base[i-1]
        _, member, b = base[j-1]
        assert name == "87082.dat"
        assert member == ("2780.dat" if j in (154, 155) else "32209.dat")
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
    assert len(attached) == 126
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
    # Printed steps 5 and 22. The round end of the centre pin alone
    # would let the crank slip. Check the offset drive pin in both the
    # rotor and the crank, then check the free pivot and connecting rod.
    for side, centre, drive in ((1, 20, 223), (-1, 60, 224)):
        crank, pivot, rod = centre + 1, centre + 2, centre + 3
        assert [by_id[i][1] for i in (centre, drive, crank, pivot, rod)] == [
            '43093.dat', '2780.dat', '32523.dat', '3673.dat', '40490.dat']
        assert attached[centre] == attached[drive] == {1, crank}
        assert attached[pivot] == {crank, rod}
        for index, x, z in ((centre, 30, 0), (drive, 30, -20), (pivot, 50, -40)):
            local = rotation(15) @ by_id[index][2][:3, 3]
            assert np.allclose(local, [side*x, 0., side*z], atol=.001)
        stage = by_id[centre][0]
        assert by_id[drive][0] == stage
        assert by_id[crank][0] == by_id[pivot][0] == stage + 1
        assert by_id[rod][0] == stage + 2
    # The divided sleeves receive separate shafts on opposite sides.
    assert attached[166] == {152, 167}
    assert attached[225] == {167, 168}
    assert attached[137] == {116, 129}
    assert {115, 116} == attached[117]
    assert {128, 129} == attached[130]
    assert {182, 176} <= attached[175]
    assert {189, 179} <= attached[178]
    # The 6538b end bores terminate at the two faces of a 0.5 LDU
    # divider. Check the actual projected shaft ends, even when the
    # checker treats both halves as a single open hole.
    for sleeve, lower, upper in ((116, 117, 137), (129, 137, 130), (167, 166, 225)):
        _, name, pose = by_id[sleeve]
        assert name == "6538b.dat"
        for fastener, sign in ((lower, -1), (upper, 1)):
            _, part, matrix = by_id[fastener]
            segment = placed(library.pin_axis(part), matrix)
            local = (segment - pose[:3, 3]) @ pose[:3, :3]
            assert np.max(np.abs(local[:, :2])) < .001
            reach = sign * local[:, 2]
            assert abs(reach.min() - .5) < .001 and reach.max() > 20
    # Both moving links engage their respective crank rods.
    assert {23, 24, 33} <= attached[31]
    assert {63, 64, 73} <= attached[71]


if __name__ == "__main__":
    check(Library(Path(sys.argv[1])))
