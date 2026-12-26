"""Section and phase checks for the Easy Bot v3 spur pair from actual LDraw facets."""
import argparse
import json
from math import cos, radians, sin
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from connections import Library


def outline(triangles, z, inner_radius):
    """Segments cut by a transverse plane through the tooth flanks."""
    points = []
    for a, b in zip(triangles.transpose((1, 0, 2)), np.roll(triangles, -1, axis=1).transpose((1, 0, 2))):
        active = (a[:, 2] > z) != (b[:, 2] > z)
        vector = b[active] - a[active]
        pos = a[active, :2] + (z - a[active, 2:]) / vector[:, 2:] * vector[:, :2]
        points.append(np.c_[np.flatnonzero(active), pos])
    hits = np.vstack(points)
    edges = hits[hits[:, 0].argsort(), 1:].reshape(-1, 2, 2)
    return edges[np.linalg.norm(edges, axis=2).min(axis=1) > inner_radius]


def turn(edges, angle):
    return edges @ np.array([[cos(angle), sin(angle)], [-sin(angle), cos(angle)]])


def crossings(a, b):
    """Count proper intersections without treating point contact as intrusion."""
    r, s = a[:, 1] - a[:, 0], b[:, 1] - b[:, 0]
    delta = b[None, :, 0, :] - a[:, None, 0, :]

    def det(p, q):
        return p[..., 0] * q[..., 1] - p[..., 1] * q[..., 0]

    d = det(r[:, None], s[None, :])
    t, u = det(delta, s[None, :]), det(delta, r[:, None])
    return np.count_nonzero((t*d > 0) & (u*d > 0) & (abs(t) < abs(d)) & (abs(u) < abs(d)))


def mesh(lib, driver, follower):
    # 24:8 repeats every 15 degrees of input. Both sides have the same pair.
    for offset in (-4.25, -2.25, -1.25, .25, 1.25, 2.25, 4.25):
        gear = outline(lib.triangles(driver + ".dat"), offset, 26)
        pinion = outline(lib.triangles(follower + ".dat"), offset, 5.5)

        def clash(angle, phase):
            a = turn(gear, angle)
            b = turn(pinion, phase - 3*angle) + np.array([40, 0])
            a = a[(a[:, :, 0].max(axis=1) > 26) & (abs(a[:, :, 1]).min(axis=1) < 15)]
            b = b[b[:, :, 0].min(axis=1) < 34]
            return crossings(a, b)

        assert clash(0, 0) > 0, ("unphased control failed", offset)
        for angle in np.linspace(0, radians(15), 151):
            assert clash(angle, radians(22.5)) == 0, ("gear clash", offset, angle)
    print("7 slices x 151 positions, no tooth crossings, 7 unphased controls detected")


def check(lib):
    model = json.loads((HERE / "transforms.json").read_text("utf8"))
    rows = [(pid, np.array(pos), np.array(m).reshape((3, 3))) for pid, _, pos, m in model]
    for side in (-1, 1):
        def get(pid):
            item, = [(pos, axes) for code, pos, axes in rows if pid == code and side * pos[0] > 0]
            return item

        driver, first = get("3648b")
        follower, second = get("10928")
        assert abs(np.linalg.norm(driver - follower) - 40) < 1e-6
        assert abs(first[:, 1] @ second[:, 1] - cos(radians(22.5))) < 1e-6
        assert np.allclose(get("60485")[1][:, 1], second[:, 1])
        assert np.allclose(get("56908")[1], second)
        assert np.allclose(get("44294")[1][:, 1], first[:, 1])
    mesh(lib, "3648b", "10928")
    floor = 54 + get("56908")[0][1]
    for pid, pos, axes in rows:
        if pid in {"56908", "99948"}:
            continue
        vertices = lib.triangles(pid + ".dat").reshape((-1, 3))
        if pid in {"3648b", "10928"}:
            # Use a full revolution of the tooth tips, not only the displayed position.
            lowest = pos[1] + np.linalg.norm(vertices[:, :2], axis=1).max()
        else:
            lowest = pos[1] + (vertices @ axes[1]).max()
        assert lowest < floor, ("floor", pid, lowest - floor)
    print("Only the rolling components reach the floor")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("library", type=Path)
    check(Library(cli.parse_args().library))
