"""Check the axle seats and the fork at the two photographed positions."""
from collections import Counter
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
    rows = model(library, HERE / "model.ldr")
    assert (len(rows), rows[-1][0]) == (150, 39)

    def parts(pid, stage):
        return [m for step, name, m in rows if step == stage and name == f"{pid}.dat"]

    def seats(pid, stage, at, axis):
        # Match the centre of the bore, allowing for the recessed NXT sockets.
        for transform in parts(pid, stage):
            for a, b in library.holes(f"{pid}.dat"):
                start, end = placed(np.array([a, b]), transform)
                if (np.linalg.norm((start+end)/2 - at) < 1.1
                        and np.linalg.norm(np.cross(end-start, axis)) < .01):
                    return
        raise AssertionError((pid, stage, at, axis))

    def pin(pid, stage, at, axis):
        assert any(np.allclose(m[:3, 3], at) and abs(m[:3, 0] @ axis) == 1
                   for m in parts(pid, stage)), (pid, stage, at)

    x, z = np.eye(3)[[0, 2]]
    pin(3708, 12, [0, -40, -80], x)
    pin(44294, 11, [0, -40, -40], x)
    pin(4519, 16, [0, -80, -40], x)
    for y in (-80, -40):
        seats(32184, 11, [0, y, -40], x)
    for s, stage in ((1, 1), (-1, 6)):
        seats(53787, stage, [s*60, -40, -40], x)
        seats(53787, 16, [s*20, -80, -40], x)
        for depth in (-80, -40, -20):
            seats(32526, stage, [s*40, -40, depth], x)
        for depth in (-40, -20):
            seats(60483, 11, [s*20, -40, depth], x)
        pin(2780, 11, [s*30, -40, -20], x)
        for y in (-80, 0):
            for side, beam in ((s*20, 32316), (s*100, 32525)):
                pin(2780, 23, [side, y, -230], z)
                seats(32525, 23, [side, y, -220], z)
                seats(beam, 24, [side, y, -240], z)
        for side in (s*40, s*80):
            pin(2780, 23, [side, 0, -210], z)
            seats(53787, stage, [side, 0, -201], z)

    # The single-sided rim has a recessed axle bore. Only the hub occupies
    # the shaft, so the bush goes into the recess on the other side.
    intervals = []
    for pid in ('32123a', '3713', '56145', '32526'):
        for m in parts(pid, 25 if pid != '32526' else 26):
            for a, b in library.holes(pid + '.dat'):
                a, b = placed(np.array([a, b]), m)
                if np.allclose((a+b)[1:]/2, [20, -380]):
                    intervals.append(sorted((a[0], b[0])))
    assert np.allclose(sorted(intervals), [
        [-50, -30], [-30, -20], [-20, 0], [0, 20], [20, 30], [30, 50]])
    assert Counter(name for _, name, _ in rows)['43093.dat'] == 12

    for pin_id, arm_id in ((15, 7), (32, 24)):
        cross_bore(library, rows[pin_id-1], rows[arm_id-1])

    # Estimate a level floor through the two drive tyre contacts (y=54)
    # and the bare rear wheel (y=58 at z=-380). Compare both official
    # button states without adding another sensor to the inventory.
    _, name, touch = rows[145]
    assert name == '53793.dat'
    def clearance(shortcut):
        gaps = {}
        for item, transform in library.refs(shortcut):
            points = placed(library.triangles(item).reshape(-1, 3), touch @ transform)
            gaps[item] = np.min(54 - points[:, 2]*4/380 - points[:, 1])
        return gaps
    free = clearance('53793.dat')
    pressed = clearance('53793c01.dat')
    assert free['53793c00.dat'] > 5.9 and min(pressed.values()) > 5.9
    travel = -free['55968.dat'] * .4
    assert 2.3 < travel < 2.5
    print(f"Estimated contact needs {travel:.2f} mm of button travel")

    # Rotate only the fork about its transverse output shaft. This checks
    # discrete poses, not a swept-solid simulation or a cable clearance test.
    hub = np.array([0, -100, 100])
    for pitch in (0, 45, 90):
        angle = np.radians(pitch - 90)
        c, s = np.cos(angle), np.sin(angle)
        rotation = np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
        pose = []
        for step, part, matrix in rows:
            m = matrix.copy()
            if step in (17, 18):
                m[:3, :3] = rotation @ matrix[:3, :3]
                m[:3, 3] = hub + rotation @ (matrix[:3, 3] - hub)
            pose.append((step, part, m))
        problems = list(issues(library, pose))
        assert not problems, (pitch, problems)
        print(f"Fork {pitch} degrees, {len(pose)} placements, zero joint findings")


if __name__ == "__main__":
    check(Library(Path(sys.argv[1])))
