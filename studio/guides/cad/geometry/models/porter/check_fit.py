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
    # A bent beam may have a cross bore at each end. Only the one coaxial with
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


def head_support(library, by_id):
    # Printed steps 32 and 33. A red bush against each inner shoulder
    # captures the 7L shaft. The two upper bushes belong to the 5L axle.
    assert sum(n == '3713.dat' for _, n, _ in by_id.values()) == 12
    centres = {i: rotation(15) @ pose[:3, 3] for i, (_, _, pose) in by_id.items()}
    for axle, left, right, stop in ((59, 230, 229, 50), (106, 107, 108, 30)):
        _, name, matrix = by_id[axle]
        x = placed(library.pin_axis(name), matrix)[:, 0]
        assert np.allclose(sorted(x), [-stop-19.5, stop+19.5], atol=.001)
        for bush, sign in ((left, -1), (right, 1)):
            _, name, pose = by_id[bush]
            assert name == "3713.dat"
            assert np.allclose(centres[bush][1:], centres[axle][1:], atol=.001)
            lo, hi = sorted(sign * placed(library.holes(name)[0], pose)[:, 0])
            # The lower bushes seat against shoulders. The upper ones
            # sit outside the two L-beams and end at the axle tips.
            edge = stop if axle == 59 else stop + 20
            assert np.allclose([lo, hi], [edge-20, edge], atol=.001)
    for shoulder, anchor, pin in ((47, 231, 104), (87, 232, 101)):
        cross_bore(library, by_id[anchor], by_id[shoulder])
        a, b, c = (centres[i][1:] for i in (59, anchor, pin))
        sides = [np.linalg.norm(v) for v in (b-a, c-a, c-b)]
        assert np.allclose(sides, [40, 40, 60], atol=.001)
    assert np.allclose(centres[106], centres[105], atol=.001)
    assert np.allclose(np.linalg.norm(centres[106] - centres[233]), 20., atol=.001)
    # Centre axle and front pin must occupy different sensor holes.
    _, _, sensor = by_id[105]
    forward = sensor[:3, :3].T @ (by_id[233][2][:3, 3] - sensor[:3, 3])
    assert np.allclose(forward, [0, 0, -20], atol=.001)
    assert abs(sensor[:3, 1] @ by_id[106][2][:3, 1]) > .99999

    # Shoulder closes from the open side. Project the swept mesh onto
    # the plane normal to insertion, looking for a separating direction.
    # Only the listed sockets and shafts may cross that route.
    points = {i: placed(library.triangles(name), pose).reshape(-1, 3)
              for i, (stage, name, pose) in by_id.items() if stage <= 27}
    angles = np.deg2rad(np.arange(360))
    axes = np.stack([np.cos(angles), np.sin(angles)])

    def reaching(mesh, sign, limit):
        # Ignore triangles which cannot reach the opposite part in x.
        # For example, only the overhanging IR case crosses the rail.
        triangles = mesh.reshape(-1, 3, 3)
        mask = (sign * triangles[:, :, 0]).max(1) > limit + .001
        return triangles[mask, :, 1:].reshape(-1, 2)

    def slide(group, prior, mates, direction=1):
        contacts = set()
        for i in group:
            moving = points[i]
            for j in prior:
                fixed = points[j]
                if (direction*moving[:, 0]).max() <= (direction*fixed[:, 0]).min() + .001:
                    continue
                a, b = moving[:, 1:], fixed[:, 1:]
                if np.any(a.max(0) <= b.min(0) + .001) or np.any(b.max(0) <= a.min(0) + .001):
                    continue
                if (i, j) not in mates:
                    a = reaching(moving, direction, (direction*fixed[:, 0]).min())
                    b = reaching(fixed, -direction, (-direction*moving[:, 0]).min())
                    gaps = (a @ axes).min(0) - (b @ axes).max(0)
                    assert gaps.max() > 0, (i, j, gaps.max())
                else:
                    contacts.add((i, j))
        assert contacts == mates
        prior.extend(group)

    # Assemble the carrier off the model and fit each bush from its end.
    carrier = [102]
    slide([233], carrier, {(233, 102)})
    slide([105], carrier, {(105, 233)})
    slide([99], carrier, {(99, 233)})
    slide([106], carrier, {(106, 102), (106, 105), (106, 99)})
    slide([107], carrier, {(107, 106)})
    slide([108], carrier, {(108, 106)}, direction=-1)
    installed = [i for i in points if by_id[i][0] < 21]
    sequence = [
        (21, [59], {(59, 47)}),
        (21, [229], {(229, 59)}),
        (22, [103, 104, 231], {(231, 47)}),
        (23, carrier[:3], set()),
        (24, carrier[3:], set()),
        (25, [230], {(230, 59)}),
        (26, [100, 101, 232], {(101, 99)}),
        (27, [87], {(87, 3), (87, 5), (87, 59), (87, 232)}),
        (27, [88, 89, 90, 91], {(89, 8), (90, 87), (91, 87)}),
    ]
    for stage, group, mates in sequence:
        assert all(by_id[i][0] == stage for i in group)
        if stage == 25:
            slide(carrier, installed, {(102, 59), (99, 59), (102, 104)})
        if stage not in (23, 24):
            slide(group, installed, mates)
    assert sorted(installed) == sorted(points)


def thigh_clearance(library, by_id):
    """Check each outer stud against the complete upper L-beam sweep."""
    for n in (0, 40):
        def centre(i):
            return by_id[n+i][2][1:3, 3]

        # P is the fixed hip, C the crank pin, Q their shared rod joint.
        p, c, q = centre(25), centre(22), centre(31)
        thigh, rod = q-p, q-c
        assert np.allclose([np.linalg.norm(thigh), np.linalg.norm(rod)], 100, atol=.001)
        assert np.allclose(centre(26), p + .4*thigh, atol=.001)
        assert np.allclose(centre(29), p + .4*thigh + .4*rod, atol=.001)
        _, tie, pose = by_id[n+30]
        assert tie == "32140.dat"
        assert np.allclose(centre(30), centre(26) - .2*rod, atol=.001)
        assert np.allclose(pose[1:3, 2], rod / 100, atol=.001)
        assert (p - centre(26)) @ pose[1:3, 0] > 0

        # In the tie's XZ plane the stud axis is at
        # (40 sin A, 20 - 40 cos A), where A is the angle at Q.
        # Project on (3,-1) so the bound includes the short return
        # of the L. The projected distance has its only interior
        # maximum at tan A = 3. Its minimum is at one of the limits.
        origin = centre(20)
        crank = np.linalg.norm(c-origin)
        assert abs(crank - 40) < .001
        distance = np.linalg.norm(p-origin) + np.array([-crank, crank])
        cosine = 1 - distance**2 / (2 * 100**2)
        assert np.all(np.abs(cosine) < 1)
        sine = np.sqrt(1-cosine**2)
        offsets = (40 * (3*sine + cosine) - 20) / np.sqrt(10)
        vertices = library.triangles(tie).reshape(-1, 3)
        edge = (vertices @ np.array([3., 0., -1.])).max() / np.sqrt(10)
        _, axle, matrix = by_id[n+25]
        assert axle == "6587.dat"
        points = placed(library.triangles(axle), matrix).reshape(-1, 3)
        radius = np.linalg.norm(points[:, 1:] - p, axis=1).max()
        gap = offsets.min() - edge - radius
        assert gap > 0, (n+25, n+30, gap)
        print(f"Upper stud {n+25} to tie {n+30}, projected clearance at least {gap:.3f} LDU")


def wheel_access(library, by_id):
    # Start the leading tip at x=70 on the inner bearing. At that
    # point the opposite end must clear the other installed half axle.
    for axle, opposite, mount in ((142, 148, 144), (148, 142, 150)):
        stage, name, pose = by_id[axle]
        assert name == "32209.dat" and stage == 36
        assert by_id[mount][0] > stage
        direction = np.sign(pose[0, 3])
        ends = direction * placed(library.pin_axis(name), pose)[:, 0]
        _, other, transform = by_id[opposite]
        far_end = max(direction * placed(library.pin_axis(other), transform)[:, 0])
        assert 70 - np.ptp(ends) > far_end
    assert all(by_id[i][0] == 35 for i in (140, 141, 146, 147))
    assert [by_id[i][0] for i in (144, 150, 139)] == [37, 37, 37]


def roller(library, by_id, offset):
    # LDraw's 42610c02 assembly has a shared origin and basis. The
    # catalogue number 50945 is an identity alias of the 50951 tyre.
    reference = dict(library.refs("42610c02.dat"))
    assert set(reference) == {"42610.dat", "50951.dat"}
    assert all(np.allclose(pose, np.eye(4)) for pose in reference.values())
    alias, = library.refs("50945.dat")
    assert alias[0] == "50951.dat" and np.allclose(alias[1], np.eye(4))
    _, name, pin = by_id[170]
    assert name == "32556.dat"
    _, _, arm = by_id[169]
    centre = (pin[:3, 3] - arm[:3, 3]) @ arm[:3, :3]
    assert np.allclose(centre, [0., offset, 0.], atol=.001)
    assert abs(pin[:3, 0] @ arm[:3, 2]) > .99999
    segment = placed(library.pin_axis(name), pin)
    for wheel in (171, 173):
        _, name, rim = by_id[wheel]
        _, tyre, rubber = by_id[wheel+1]
        assert (name, tyre) == ("42610.dat", "50951.dat")
        assert np.allclose(rim, rubber)
        local = (segment - rim[:3, 3]) @ rim[:3, :3]
        assert np.max(np.abs(local[:, :2])) < .001
        assert local[:, 2].min() <= -9.99 and local[:, 2].max() >= 9.99

    # A cylinder about the shaft contains the roller and red arm at
    # all angles. Exclude only the steering train itself. Each other
    # part lies beyond the cylinder's ends or clears its outer radius.
    def points(i):
        _, part, pose = by_id[i]
        world = placed(library.triangles(part), pose).reshape(-1, 3)
        return world @ rotation(-15) - [0., 20., 660.]
    sweep = np.concatenate([points(i) for i in range(169, 175)])
    radius = np.linalg.norm(sweep[:, :2], axis=1).max()
    z0, z1 = sweep[:, 2].min(), sweep[:, 2].max()
    for i in by_id:
        if 166 <= i <= 174:
            continue
        mesh = points(i)
        lo, hi = mesh.min(axis=0), mesh.max(axis=0)
        if hi[2] < z0 or lo[2] > z1:
            continue
        distance = np.linalg.norm(np.maximum(np.maximum(lo, -hi), 0)[:2])
        assert distance > radius, (i, distance, radius)


def check(library):
    base = model(library, HERE / "model.ldr")
    steps = json.loads((HERE / 'steps.json').read_text(encoding="utf8"))
    order = [i for s in steps for i in s["placements"]]
    assert len(base) == len(order) == 233 and base[-1][0] == len(steps) == 52
    assert sorted(order) == list(range(1, 234))

    for pin, brace in ((57, 55), (58, 56), (115, 113), (116, 114)):
        cross_bore(library, base[pin-1], base[brace-1])
    assert np.allclose(base[71][2][:3, 1], base[77][2][:3, 0], atol=1e-5)
    assembled = dict(zip(order, base, strict=True))
    head_support(library, assembled)
    thigh_clearance(library, assembled)

    # Printed steps 49-52. LDraw 87082 has a central round through hole.
    # The stock checker models the full length as a solid pin. These IDs
    # refer to the final placement order, counting from one in model.ldr.
    expected = {
        (152, 156): "left inner bearing on stopped axle",
        (153, 156): "left outer bearing on stopped axle",
        (154, 158): "right inner bearing on stopped axle",
        (155, 158): "right outer bearing on stopped axle",
        (160, 163): "left motor attachment",
        (161, 164): "right motor attachment",
    }
    for i, j in expected:
        _, name, a = base[i-1]
        _, member, b = base[j-1]
        assert name == "87082.dat"
        assert member == ("2780.dat" if j in (163, 164) else "32209.dat")
        (bore,) = library.holes(name)
        assert np.allclose(bore, [[0., -10., 0.], [0., 10., 0.]])
        segment = placed(library.pin_axis(member), b)
        local = (segment - a[:3, 3]) @ a[:3, :3]
        assert np.max(np.abs(local[:, [0, 2]])) < .001
        assert local[:, 1].min() <= -9 and local[:, 1].max() >= 9

    # The CAD takes a 15-degree lean. Turn the entire tray around the two
    # 5L pivots, including its two underside brackets and all panel pins.
    pivot = rotation(-15) @ [0., -160., 280.]
    # Print 63 shows the first, middle mounting. Page 16 asks to move
    # the pin to the end. Turning the shaft then swings the whole arm.
    shaft = rotation(-15) @ [0., 20., 660.]
    turn = rotation(-15) @ np.diag([-1., -1., 1.]) @ rotation(15)
    for pitch, offset, down in ((0, 20, False), (45, 20, False),
                                (0, 0, False), (0, 20, True)):

        rot = rotation(pitch)
        rows = []
        for (step, name, m), number in zip(base, order, strict=True):
            if 195 <= number <= 216:
                m = m.copy()
                m[:3, 3] = pivot + rot @ (m[:3, 3]-pivot)
                m[:3, :3] = rot @ m[:3, :3]
            if 166 <= number <= 174:
                m = m.copy()
                if 170 <= number <= 174 and offset == 0:
                    m[:3, 3] += rotation(-15) @ [0., 20., 0.]
                if down:
                    m[:3, 3] = shaft + turn @ (m[:3, 3] - shaft)
                    m[:3, :3] = turn @ m[:3, :3]
            rows.append((step, name, m))
        by_id = dict(zip(order, rows, strict=True))
        for number in (183, 190):
            _, name, m = by_id[number]
            assert name == "32073.dat"
            assert np.allclose(m[1:3, 3], pivot[1:3], atol=.001)
            assert abs(m[0, 0]) == 1
        wheel_access(library, by_id)
        roller(library, by_id, offset)
        check_fasteners(library, by_id)
        problems = list(issues(library, rows))
        print(f"Tray {pitch} degrees, roller offset {offset}, arm down {down}, "
              f"{len(rows)} parts, {len(problems)} raw findings")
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
    assert len(attached) == 128
    # Two axles on distinct levels, both retained. The second
    # sensor mount and the two triangulated braces prevent pitch.
    assert attached[59] == {47, 87, 99, 102, 229, 230}
    assert attached[106] == {99, 102, 105, 107, 108}
    assert attached[233] == {99, 102, 105}
    assert attached[104] == {102, 103} and attached[101] == {99, 100}
    assert attached[231] == {47, 103} and attached[232] == {87, 100}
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
    assert attached[168] == {167, 169}
    assert attached[137] == {116, 129}
    assert {115, 116} == attached[117]
    assert {128, 129} == attached[130]
    assert {182, 176} <= attached[175]
    assert {189, 179} <= attached[178]
    # The 6538b end bores terminate at the two faces of a 0.5 LDU
    # divider. Check the actual projected shaft ends, even when the
    # checker treats both halves as a single open hole.
    for sleeve, lower, upper in ((116, 117, 137), (129, 137, 130), (167, 166, 168)):
        _, name, pose = by_id[sleeve]
        assert name == "6538b.dat"
        for fastener, sign in ((lower, -1), (upper, 1)):
            _, part, matrix = by_id[fastener]
            segment = placed(library.pin_axis(part), matrix)
            local = (segment - pose[:3, 3]) @ pose[:3, :3]
            assert np.max(np.abs(local[:, :2])) < .001
            reach = sign * local[:, 2]
            assert abs(reach.min() - .5) < .001 and reach.max() > 20
    assert attached[170] == {169, 171, 173}
    # Each first thigh hangs from the upper rail. The other hangs at
    # the last rod hole. Three parallel links keep the pair one fixed
    # vector apart without a second, incompatible rail constraint.
    for n, rail, retainer in ((0, 17, 225), (40, 8, 227)):
        def centre(i):
            return by_id[n+i][2][1:3, 3]
        assert attached[n+25] == {rail, n+24, retainer}
        assert attached[n+28] == {n+23, n+27, retainer+1}
        assert attached[n+26] == {n+24, n+30}
        assert attached[n+29] == {n+27, n+30}
        rod = centre(31) - centre(22)
        assert abs(np.linalg.norm(rod) - 100) < .001
        for i, j in ((31, 28), (26, 29), (35, 39), (44, 45)):
            assert np.allclose(centre(j) - centre(i), .4 * rod, atol=.001)
    # Both moving links engage their respective crank rods.
    assert {23, 24, 33} <= attached[31]
    assert {63, 64, 73} <= attached[71]


if __name__ == "__main__":
    check(Library(Path(sys.argv[1])))
