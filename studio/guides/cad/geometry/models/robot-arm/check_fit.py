"""Check H25 against the exported LDraw file and the local pinned parts archive."""
from functools import cache
import json
from math import hypot, sqrt
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from home_steps import Vec, X, Y, Z, U, turn
from plates import prepare
from seats import Model, close, distance, match, parallel

model = Model(HERE / "model.ldr")
one, parts = model.one, model.parts


def require(label, ok):
    if not ok:
        raise ValueError(label)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def meshes():
    # Expand the actual face vertices. Extremes along a direction also bound
    # every interior point of each triangle or quadrilateral.
    ids = {"95648", "41669", "64392", "64682", "57519", "32348", "32054",
           "6587", "10928", "3649", "6589", "41239", "32525"}
    with TemporaryDirectory(dir=prepare.BUILD) as tmp:
        prepare.geometry(ids, prefix=Path(tmp).name + "/")
        data = json.loads((Path(tmp) / "cad.json").read_text(encoding="utf8"))

    @cache
    def vertices(name):
        result = set()
        for line in data[name]:
            row = line.split()
            if row[0] == "1":
                offset = Vec(*map(float, row[2:5]))
                a, b, c = (Vec(*map(float, row[i:14:3])) for i in range(5, 8))
                for x, y, z in vertices(row[-1].lower().replace(chr(92), "/")):
                    result.add(offset + x*a + y*b + z*c)
            else:
                for i in range(2, len(row), 3):
                    result.add(Vec(*map(float, row[i:i+3])))
        return result

    return {key: [v*.05 for v in vertices(key + ".dat")] for key in ids}


local = meshes()


def world(part):
    return [part.at(*v) for v in local[part.pid]]


def rotation():
    match("load shafts", [p.p for p in parts(6587)],
          [Vec(x, -1.91, -16) for x in (-12, -5)])
    for wheel in parts(57519):
        shaft, = [r for r in parts(6587) if abs(r.p.x-wheel.p.x) < .01]
        parallel("load", wheel.p-shaft.p, shaft.x)
        require("stud up", shaft.x == U)
    floor = [max(v.y for v in world(r)) for r in
             parts(6587) + parts(57519) + parts(32054, 3, 10)]
    require("eight skids and two loads", max(floor) < .001 and
            sum(abs(y) < .001 for y in floor) == 10)
    pointer, switch = one(41669), one(95648)
    drive, ring = one(32270, 5), one(32498)
    close("base pitch", drive.p-ring.p, 3*Z)
    close("12T half tooth", drive.x, turn(Z, X, 15))
    close("36T three teeth", ring.x, turn(X, Z, 30))
    close("pointer angle", pointer.x, ring.x)
    close("stop shaft", one(55013).y, ring.x)
    close("motor C", one("99617c01", 5).y, drive.x)
    close("shaft C", one(3706, 5).y, drive.x)
    parallel("pointer axis", pointer.p-ring.p, Y)
    # A separating plane normal in the XZ plane at the illustrated stop.
    normal = turn(X, Z, 37)
    gap = min(dot(v, normal) for v in world(pointer)) - max(dot(v, normal) for v in world(switch))
    require("switch clearance", gap > .45)
    print(f"Feet and loads level, pointer to switch at least {20*gap:.2f} LDU")


def shoulder():
    hub, lower = one(3737, 15), one(3737, 20)
    upper = lower.p + 3*U
    close("lift pitch", lower.p-hub.p, 3*U)
    close("lift hub key", one("99617c01", 15).y, hub.y)
    close("lift half tooth", hub.y, turn(Y, Z, 22.5))
    match("wrist", [r.p for r in parts(32556)], [p-21*Z for p in (lower.p, upper)])
    match("outer rails", [p.at(z=6) for p in parts(41239) if abs(p.p.x) > 1.9],
          [p+2*s*X for p in (lower.p, upper) for s in (-1, 1)])
    match("inner rails", [p.at(z=-6 if p.pid == '41239' else -5)
                           for p in parts(41239)+parts(32525) if abs(p.p.x) < 1.1 and p.stage >= 19],
          [p-21*Z+s*X for p in (lower.p, upper) for s in (-1, 1)])
    stops, pins, screws, blocks, gaps = [], [], [], [], []
    for s in (-1, 1):
        def side(pid, *steps):
            part, = [p for p in parts(pid, *steps) if s*p.p.x > 0]
            return part

        bracket, cheek = side(32271, 16), side(32271, 17, 28)
        elbow, stay = side(32140, 17, 28), side(40490, 16)
        close("shoulder", cheek.p, upper+3*s*X)
        close("lower", cheek.at(z=3), lower.p+3*s*X)
        close("motor bearing", cheek.at(z=6), hub.p+3*s*X)
        close("brace", stay.at(z=4), hub.p+2*s*X)
        for j in (0, 1):
            p = elbow.at(x=j, z=3)
            close("short elbow", p+s*X, cheek.at(z=5-j))
            pins.append(p+.5*s*X)
            p = stay.at(z=3-j)
            close("angled joint", p+s*X, cheek.at(x=.8*(1+j), z=6+.6*(1+j)))
            (pins if j == 0 else blocks).append(p+.5*s*X)
            stops.append(bracket.at(x=.8*j, z=6+.6*j))
        pinion, gear = side(10928), side(3649)
        close("8T centre", pinion.p, hub.at(x=4*s))
        close("40T centre", gear.p, lower.at(x=4*s))
        close("pinion key", pinion.x, hub.y)
        parallel("wheel key", gear.x, lower.y)
        carrier, panel = side(42003, 16), one(64392 if s > 0 else 64682)
        close("panel face", panel.y, -carrier.z)
        for j in (0, 1):
            p = carrier.at(y=j)
            close("panel socket", panel.at(z=2+j), p-panel.y)
            screws.append(p-.5*panel.y)
        skin = world(panel)
        # A lift about X cannot widen the rails along X.
        edge = min(s*v.x for v in skin)
        for rail in parts(41239)+parts(32525):
            if rail.stage >= 19:
                require("rail plane", max(s*v.x for v in world(rail)) <= edge+.00001)
        for gear_part, angle in ((pinion, 92), (gear, 24)):
            n = turn(Y, -Z, angle)
            radius = max(hypot(v.x, v.y) for v in local[gear_part.pid])
            gaps.append(min(dot(v-gear_part.p, n) for v in skin)-radius)

    require("gear cylinders", min(gaps) > .24)
    match("yoke", [p.p for p in parts(32054, 18)], stops)
    match("cheek pins", [p.p for p in parts(2780, 17, 28)], pins)
    match("cheek axle pins", [p.p for p in parts(43093, 17, 28)], blocks)
    match("panel pins", [p.p for p in parts(2780, 29)], screws)
    for p in parts(2780, 29):
        parallel("panel pin direction", p.x, one(64392).y)
    print(f"Yoke, cheeks, rails and panels seated, gear cylinders clear by {min(gaps)*20:.2f} LDU")


def gripper():
    bevel, pinion = one(6589), one(32270, 23)
    jaw = pinion.p+Y
    close("bevel shaft", bevel.p, jaw+.85*Z)
    close("bevel phase", bevel.x, turn(X, Y, 45))
    parallel("pinion phase", pinion.x, Z)
    seat = one(99773, 22).at(y=-.25)
    close("triangle seat", max(v.z for v in world(bevel))*Z, seat.z*Z)
    close("bevel key", bevel.x, next(p for p in parts(32073, 22) if distance(p.p, jaw) < .01).y)
    fixed = {}
    pivot_pins = []
    for s in (-1, 1):
        fixed[s] = jaw+2*s*X+U
        for j in (-1, 1):
            finger, = [p for p in parts(32348) if s*p.p.x > 0 and j*(p.p.z-jaw.z) > 0]
            close("finger hinge", finger.p, fixed[s]+2*j*Z)
            shaft, = [p for p in parts(32073, 24) if distance(p.p, fixed[s]) < .01]
            close("finger key", shaft.y, finger.z)
            gear, = [p for p in parts("3648b") if j*(p.p.z-jaw.z) > 0]
            close("24T key", gear.x, bevel.x)
            crank = gear.at(.5*s, -.5*s)
            close("crank", crank, jaw+2*j*Z+s/sqrt(2)*X)
            pivot_pins.extend([crank+.5*j*Z, finger.at(z=1)+.5*j*Z])
            link, = [p for p in parts(32523, 25) if s*p.p.x > 0 and j*(p.p.z-jaw.z) > 0]
            close("crank end", link.at(z=-1), crank+j*Z)
            close("finger end", link.at(z=1), finger.at(z=1)+j*Z)
    match("crank pins", [p.p for p in parts(3673, 25)], pivot_pins)
    # Opposite crank holes orbit the same shaft. At each angle solve the
    # intersections of a 2-pitch connecting rod and 1-pitch finger lever.
    outline = {(v.x, v.z) for v in local["32348"]}
    for angle in range(0, 71):
        edges = []
        tips = []
        for s in (-1, 1):
            crank = jaw+s/sqrt(2)*turn(X, Y, angle)
            d = fixed[s]-crank
            r = hypot(*d)
            u = (3-r*r)/(2*r)
            require("link reach", abs(u) <= 1)
            t = u*d.unit() + s*sqrt(1-u*u)*Z.cross(d.unit())
            require("link closure", abs(distance(fixed[s]+t, crank)-2) < .00001)
            axis = s*Z.cross(t)
            edges.append(min(s*(fixed[s].x+x*axis.x+z*t.x) for x, z in outline))
            tips.append(fixed[s]+2.4*axis+4.8*t)
            if angle == 0:
                for finger in parts(32348):
                    if s*finger.p.x > 0:
                        close("open tangent", finger.z, t)
        if angle == 0:
            opening = tips[1].x-tips[0].x
        if sum(edges) <= 0:
            break
        margin = sum(edges)
    require("first overlap of projected fingers", angle == 67)
    print(f"Four links, open tip centres {opening:.3f} pitches apart, "
          f"finger projections separate through {angle-1}° by {20*margin:.2f} LDU")


def leads():
    # Mouth centres of 54732b and 11035, in pitches. The gripper translates
    # with the parallel linkage. The sensor rotates with the upper beam.
    brick = one("95646c01")
    sockets = {
        "A": (brick.at(-2.85, .85, 6.95), 500),
        "B": (brick.at(-1.45, .85, 6.95), 350),
        "C": (brick.at(-.05, .85, 6.95), 250),
        "1": (brick.at(-2.85, .85, -6.95), 250),
        "3": (brick.at(.95, .85, -6.95), 350),
    }
    ends = {
        "A": one(99455).at(0, -.15, 9.05),
        "B": one("99550c01", 15).at(0, -3, -11.95),
        "C": one("99550c01", 5).at(0, -3, -11.95),
        "1": one(95648).at(0, -2.35, 1.45),
        "3": one(95650).at(0, -2.35, 1.45),
    }
    pivot = one(3737, 20).p+3*U
    max_mm = dict.fromkeys(sockets, 0)
    for angle in range(-10, 11):
        y, z = turn(Y, Z, angle), turn(Z, U, angle)
        for key, p in ends.items():
            if key == "A":
                p += 21*(Z-z)
            if key == "3":
                x0, y0, z0 = p-pivot
                p = pivot+x0*X+y0*y+z0*z
            for yaw in range(-30, 31):
                q = p if key in ("C", "1") else (
                    p.x*turn(X, -Z, yaw)+p.y*Y+p.z*turn(Z, X, yaw))
                max_mm[key] = max(max_mm[key], 8*distance(q, sockets[key][0]))
    for key, length in max_mm.items():
        budget = sockets[key][1]
        require("lead " + key, length <= budget)
        print(f"{key} maximum direct distance {length:.1f} mm for {budget} mm")


if __name__ == "__main__":
    rotation()
    shoulder()
    gripper()
    leads()
