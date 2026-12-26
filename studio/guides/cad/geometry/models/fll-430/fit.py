"""Check the split rear drive and the nose of the open-bed variant, in stud pitches."""
import json
import sys
from math import cos, radians, sin
from pathlib import Path

rows = json.loads(Path(__file__).with_name("transforms.json").read_text("utf8"))


def pts(part):
    return [tuple(x/20 for x in pos) for p, _, pos, _ in rows if p == str(part)]


assert pts(95658) == [(0, 0, 0)]
assert pts(95646) == [(0, -12, 14)]
for side in (-1, 1):
    for z in (10, 18):
        assert (5*side, -7, z) in pts(32278)
        for y in (-12, -10, -4):
            assert (4.5*side, y, z) in pts(2780)
    assert (4*side, 0, 10) in pts(6558)
    assert (4.5*side, 0, 18) in pts(2780)
assert pts(99455) == [(0, -1.5, 24)]
assert pts(3705) == [(0, -.5, 24)]
assert pts(60483) == [(0, 0, 24)]
assert pts(60485) == [(4.5, 0, 0)]
assert pts(44294) == [(-5.5, 0, 0)]
assert pts(60485)[0][0] - 4.5 - (pts(44294)[0][0]+3.5) == 2
assert (-2.25, 0, 0) in pts("32123b")
assert all((4*s, 0, 15) in pts(41239) for s in (-1, 1))
assert all((0, -1, z) in pts(32525) for z in (24, 26))
assert sorted(pts(32184)) == [(-5, 0, 25), (5, 0, 25)]
assert sorted(pts(3706)) == [(-6.5, 0, 25), (6.5, 0, 25)]
assert pts(56908) == pts(41897)
assert set(pts(41897)) == {(s*8.9, 0, z) for s in (-1,1) for z in (0,25)}
# Half-width 1.75 and rolling radius 3.501 are conservative tyre envelopes.
# The rear face of the steering unit is the rear crossbar at z=24.
tyres, bars, posts = [], [], []
for k in range(-60, 61):
    a = radians(k/4)
    c, s = cos(a), abs(sin(a))
    tyres.append((8.9-1.75)*c - (1+3.501)*s - 4.5)
    # The longer posts are farther out than the lower rails. Separate
    # these posts from the swept tyre along Z, using a full half-pitch end.
    posts.append(24 - 2.501*c - (8.9+1.75)*s - 18.5)
    bars.append(24 - 5.45*s - .45*c - 21.45)
assert min(tyres + bars + posts) > 0
print(f"430: 121 sampled steering poses, wheelbase 200 mm, rear shaft gap 16 mm, "
      f"min projected tyre/cab {min(tyres)*8:.2f} mm, bar/rail {min(bars)*8:.2f} mm, "
      f"tyre/post {min(posts)*8:.2f} mm.")


def check_mesh(library):
    """Conservative bounds for housings and wiring space in LDraw units."""
    import numpy as np
    folder = Path(__file__).resolve().parent
    sys.path.insert(0, str(folder.parents[1]))
    from connections import Library, model, placed

    lib = Library(library)
    boxes = []
    for n, (_, part, frame) in enumerate(model(lib, folder/"model.ldr"), 1):
        v = placed(lib.triangles(part), frame).reshape((-1, 3))
        boxes.append((n, part, v.min(0), v.max(0)))

    def body(part):
        (bounds,) = [(lo, hi) for _, name, lo, hi in boxes if name == part]
        return bounds

    _, brick_hi = body("95646.dat")
    drive_lo, drive_hi = body("95658.dat")
    steering_lo, _ = body("99455.dat")
    gaps = (drive_lo[1] - brick_hi[1], steering_lo[2] - brick_hi[2],
            steering_lo[2] - drive_hi[2])
    assert min(gaps) > 0 and gaps[0] >= 41 and gaps[1] >= 32, gaps
    print(f"Brick/drive vertical gap {gaps[0]*.4:g} mm, "
          f"brick/steering longitudinal gap {gaps[1]*.4:g} mm.")

    # Empty space immediately outside the three connector faces and a
    # channel under the brick. Include every placed part's complete box.
    def empty(a, b):
        obstructions = [(n, p) for n, p, lo, hi in boxes
                        if np.all(hi > a) and np.all(lo < b)]
        assert not obstructions, (a, b, obstructions)

    empty((-18, -80, 239), (18, -40, 339))     # Large motor, towards cab
    empty((-18, -311, 455), (18, -211, 498))   # Steering motor, upwards
    empty((-44, -245, 41), (74, -200, 141))    # EV3 A–D, towards bed
    empty((-18, -145, 305), (18, -40, 335))    # Rise from drive lead
    empty((-18, -145, 119), (18, -114, 335))   # Under the EV3
    empty((-18, -220, 115), (18, -114, 137))   # Exit at bed end
    print("Clear connector approaches to 40 mm. Flexible cable bends untested.")


if len(sys.argv) > 1:
    check_mesh(sys.argv[1])
