"""Check the exported standing pose against LDraw parts. Run after assemble.py."""
from functools import lru_cache
from math import cos, dist, radians, sin
from pathlib import Path
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parents[2])]
import prepare
from render import stages


def point(row, x=0, y=0, z=0):
    _, _, p, m = row
    return tuple(p[i]+m[3*i]*x+m[3*i+1]*y+m[3*i+2]*z for i in range(3))


def near(a, b, label):
    if dist(a, b) > .002:
        raise ValueError((label, a, b))


groups = stages(HERE / "model.ldr")


def parts(pid, *steps):
    return [r for n, (_, rows) in enumerate(groups, 1) if not steps or n in steps
            for r in rows if r[0] == str(pid)]


def one(pid, *steps):
    row, = parts(pid, *steps)
    return row


def centres(pid, *steps):
    return [point(r) for r in parts(pid, *steps)]


def matches(a, b, label):
    a, b = sorted(a), sorted(b)
    for x, y in zip(a, b, strict=True):
        near(x, y, label)


def ground():
    # Transform each vertex in the pinned meshes. This also catches a
    # mistakenly inverted support that projects below the wheel centres.
    with ZipFile(prepare.source("ldraw-library.zip")) as arc:
        files = {n.lower(): n for n in arc.namelist()}

        @lru_cache(None)
        def vertices(name):
            path = next(files[d+name] for d in ("ldraw/parts/", "ldraw/p/") if d+name in files)
            out = set()
            for line in arc.read(path).decode("utf8", "replace").splitlines():
                a = line.split()
                if not a:
                    continue
                if a[0] in ("3", "4"):
                    out.update(tuple(map(float, a[j:j+3])) for j in range(2, len(a), 3))
                if a[0] == "1":
                    child = a[-1].lower().replace(chr(92), "/")
                    row = (child, None, list(map(float, a[2:5])), list(map(float, a[5:14])))
                    out.update(point(row, *v) for v in vertices(child))
            return out

        contact, others = [], []
        for step, (_, rows) in enumerate(groups, 1):
            for r in rows:
                y = max(point(r, *v)[1] for v in vertices(r[0]+".dat"))
                if r[0] == "2815" or (step == 1 and r[0] != "6558"):
                    contact.append(y)
                elif step != 1:
                    others.append(y)
        if len(contact) != 13 or max(contact)-min(contact) > .002 or max(others) >= min(contact):
            raise ValueError(("ground", contact, max(others)))
        print(f"Four tyre and nine bone surfaces at y={max(contact):.3f} LDU, "
              f"next robot part {min(contact)-max(others):.3f} LDU clear")


pivot = point(one(3737))
idler = point(one("3648b"))
brick = one("95646c01")
sensor = one(95650)


def neck():
    # With a tooth at local +X on both gear designs, half a 12T pitch
    # puts a gap opposite a 36T tooth. Compare actual output orientations.
    little, big = parts(32270), parts(32498)
    if len(little) != 2 or len(big) != 2:
        raise ValueError("Two matched pairs required")
    for small, large in zip(little, big):
        near(point(large, -60), point(small), "gear centres and phase")
        near(point(large, -60+20*cos(radians(15)), -20*sin(radians(15))),
             point(small, 20), "12T gap")
        near(point(small)[1:], idler[1:], "7L axis")
        near(point(large)[1:], pivot[1:], "10L axis")
    near(point(one(4716), 0, -40), idler, "worm offset")
    for depth, y in ((0, 90), (20, 70)):
        # Pins were added in pairs at either end of each head rail.
        pins = [r for r in parts(2780, 29, 32) if abs(r[3][0]) < .01]
        matches([point(r, depth) for r in pins],
                [point(brick, x, y, z) for x in (-60, -20, 20, 60) for z in (-120, 120)],
                "EV3 back plate pin")
    matches([point(r, -10) for r in parts(43093, 29, 32)],
            centres(32523, 29, 32), "3L support centres")
    matches([point(r, 10) for r in parts(43093, 29, 32)],
            [point(r, 0, -20) for r in parts(42003, 29, 32)], "mount axle ends")
    for pid, offset in ((3673, 0), (2780, 40)):
        matches(centres(pid, 35, 36, 37, 38),
                [point(brick, x, offset, 80) for x in (-90, 90)], "ear hole")
    for r in parts(87082):
        near(point(r)[1:], point(brick, 0, 0, 80)[1:], "knuckle centre")
        near(point(r, 0, 20)[1:], point(r)[1:], "knuckle bore axis")
    for r in parts(32348, 29, 32):
        near(point(r, 48, 0, 96)[1:], pivot[1:], "neck bend")
    print("Neck, worm, 12T/36T phase, eight EV3 pins and ear pivots agree")


def hinges():
    sock = one(92911)
    near(point(sock), point(one(99948)), "ball")
    near(point(sock, 20, 0, 40), point(one(6558, 8)), "socket pin")
    near(point(sock, -20, 0, 40), point(one(4519, 8)), "socket shaft")
    for r in parts(32348, 8):
        near(point(r, 48, 0, 96)[1:], point(one(4519, 8))[1:], "tail elbow")
        near(point(r, 16, 0, 72)[1:], point(one(6558, 8))[1:], "tail elbow pin")
    cross = one(32184, 7)
    near(point(cross, 0, -20), point(one(32073, 7)), "upper rocker")
    near(point(cross, 0, 20), point(one(44294, 7)), "lower rocker")
    near(point(one(95648), 0, 0, 20), point(one(32073, 5)), "sensor hinge")
    near(point(one(95648)), point(one(60485, 6)), "sensor shaft")
    for key in (87080, 87086):
        r = one(key)
        near(point(r, 0, 0, 60)[1:], point(one(32073, 7))[1:], "paddle pivot")
        for link in parts(60483, 15):
            near(point(r, 0, 0, 40)[1:], point(link, 0, 0, 20)[1:], "paddle link")
    print("Tail socket, two sensor holes and both paddle pivots agree")


def legs():
    motors = parts(95658)
    matches([point(r, 20) for r in parts(32054, 10, 14)],
            [point(m, 0, -60, z) for m in motors for z in (-40, -80)],
            "motor upright red pin")
    matches(centres(6558, 10, 14),
            [point(m, s*20, 0, z) for m, s in zip(motors, (1,-1), strict=True)
             for z in (-140,-180)], "floor to motor")
    matches(centres(3705, 25, 28),
            [point(m, s*30) for m, s in zip(motors, (-1,1), strict=True)],
            "rear axle to motor")
    matches(centres(94925),
            [point(m, s*60) for m, s in zip(motors, (-1,1), strict=True)],
            "rear axle to gear")
    crossbar = one(32525, 20)
    corners = parts(55615, 20)
    matches([point(r, 0, 20, z) for r in corners for z in (0,40)],
            [point(crossbar, 0, 0, z) for z in (-100,-60,60,100)], "crossbar")
    matches([point(r, 0, y, -20) for r in corners for y in (0,-40)],
            [point(r, 0, 0, z) for r in parts(40490, 19, 22) for z in (-80,-40)],
            "crossbar to front leg")
    for step in (19,22):
        pulley = one("4185a", step)
        near(point(pulley, 0, -20)[1:], point(parts(2780, step)[-1])[1:], "upper pin")
        near(point(pulley, 0, 20)[1:], point(one(6558, step))[1:], "lower pin")
    print("Both motor brackets, rear axles, crossbar corner pegs and front pulley holes agree")


def axle_keys():
    # Work in the pitched frame of the exported part. At the bent
    # supports the cross holes follow the short end of each beam.
    rocker = one(32184, 7)[3][1::3]
    for shaft in (one(32073, 7), one(44294, 7)):
        near(shaft[3][1::3], rocker, "tail rocker key")
    for link in parts(60483, 15):
        near(tuple(-v for v in link[3][0::3]), rocker, "switch link key")
    for beam in parts(32348, 8):
        toe = tuple(-.8*x-.6*z for x,z in zip(beam[3][0::3], beam[3][2::3]))
        near(one(4519, 8)[3][1::3], toe, "tail elbow key")
    for stage in (29, 32):
        near(one(4519, stage)[3][1::3], tuple(-v for v in one(32348,stage)[3][2::3]),
             "head rail key")
    near(one(32073, 30)[3][1::3], tuple(-v for v in one(95650)[3][2::3]),
         "colour sensor key")
    for shaft in parts(32062, 19, 21):
        beam = one(32271,18)[3]
        toe = tuple(.8*x+.6*z for x,z in zip(beam[0::3], beam[2::3]))
        near(shaft[3][1::3], toe, "knee key")
    for pin in parts(43093, 19, 21, 22):
        near(tuple(-v for v in pin[3][1::3]), one("4185a",19)[3][1::3],
             "front leg and pulley key")
    print("Tail rocker, knee, front pulley and head shaft flats agree")


def leads():
    # LDraw 54732b and 11035 openings. Rotate the head and its sensor
    # together. A chord is a necessary lower bound on cable length.
    motor_a, motor_d = parts(95658)
    test = {
        "A": (motor_a, (0, -59, -239), (-57, 18, 139), 250),
        "D": (motor_d, (0, -59, -239), (27, 18, 139), 250),
        "C": (one(99455), (0, -2, 181), (-1, 18, 139), 350),
        "1": (one(95648), (0, -46, 29), (-57, 18, -139), 250),
        "4": (sensor, (0, -46, 29), (57, 18, -139), 250),
    }

    def tilt(p, a):
        x, y, z = (p[k]-pivot[k] for k in range(3))
        return pivot[0]+x, pivot[1]+y*cos(a)-z*sin(a), pivot[2]+z*cos(a)+y*sin(a)

    for port, (device, start, end, length) in test.items():
        spans = []
        for angle in range(-20, 21):
            a = radians(angle)
            p, q = point(device, *start), point(brick, *end)
            spans.append(.4*dist(tilt(p, a) if port == "4" else p, tilt(q, a)))
        if max(spans) >= length:
            raise ValueError((port, max(spans), length))
        print(f"{port} chord {min(spans):.1f} to {max(spans):.1f} mm, lead {length} mm")


def head():
    # The shaft lies outside both oriented bounding boxes. Distances to
    # the pivot cylinder are invariant for any rotation about its axis.
    for part, name, bounds in (
        (brick, "EV3", ((-90, 90), (-19, 108), (-139, 139))),
        (sensor, "Colour sensor", ((-30, 30), (-69, 9), (-70, 29))),
    ):
        local = [sum(part[3][3*j+i]*(pivot[j]-part[2][j]) for j in range(3)) for i in range(3)]
        if abs(part[3][0]) < .99999:
            raise ValueError("Head boxes must be parallel to the neck shaft")
        gap = dist(local[1:], [max(lo, min(x, hi)) for x, (lo, hi) in zip(local[1:], bounds[1:])])-47
        if gap <= 0:
            raise ValueError((name, gap))
        print(f"{name} to 36T tip cylinder at least {gap:.2f} LDU")


if __name__ == "__main__":
    ground()
    axle_keys()
    neck()
    hinges()
    legs()
    head()
    leads()
