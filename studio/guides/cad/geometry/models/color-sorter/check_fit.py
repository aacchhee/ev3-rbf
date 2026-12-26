"""Read the exported Color Sorter and check the link train, gate and chute."""
from functools import lru_cache
from math import asin, cos, degrees, dist, pi, sin
from pathlib import Path
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parents[2])]
import prepare
from render import stages


groups = stages(HERE / "model.ldr")


def rows(pid, *steps):
    return [r for n, (_, group) in enumerate(groups, 1) if not steps or n in steps
            for r in group if r[0] == str(pid)]


def one(pid, *steps):
    r, = rows(pid, *steps)
    return r


def point(r, x=0, y=0, z=0):
    # World coordinates of a feature in the LDraw part's own LDU frame.
    _, _, p, m = r
    return tuple(p[i]+m[3*i]*x+m[3*i+1]*y+m[3*i+2]*z for i in range(3))


def near(a, b, name):
    if dist(a, b) > .002:
        raise ValueError((name, a, b))


def match(a, b, name):
    remaining = list(b)
    for p in a:
        q = min(remaining, key=lambda t: dist(p, t))
        near(p, q, name)
        remaining.remove(q)
    if remaining:
        raise ValueError((name, remaining))


def belt():
    # 57518 has its hinge centres at z = 0 and -30. Follow the actual
    # references to form one cycle, including the seven links on the gate.
    chain = rows(57518)
    if len(chain) != 50 or len(rows(57518, 20)) != 7:
        raise ValueError("Expected seven starter links and 43 more")
    first = current = chain.pop(0)
    pitch_radius = 15/sin(pi/10)
    sprockets = rows(57519)
    angle = pi/20
    for sprocket in sprockets:
        near(sprocket[3][1::3], (-2**-.5,2**-.5,0), "sprocket phase")
    match([point(r) for r in sprockets], [(x, 0, 0) for x in (-300, -120, 120, 300)], "rollers")
    count = [0]*4
    straight = [0, 0]
    while True:
        a, b = point(current), point(current, 0, 0, -30)
        near((dist(a, b),), (30,), "hinge pitch")
        for i, r in enumerate(sprockets):
            near(r[3][2::3], (0, 0, 1), "roller axis")
            if abs(dist(a, point(r))-pitch_radius) < .002:
                count[i] += 1
        if abs(a[1]-b[1]) < .002:
            near((abs(a[1]), a[2]), (pitch_radius*cos(angle), 0), "straight run")
            straight[a[1] > 0] += 1
        if not chain:
            near(b, point(first), "closing link")
            break
        current = min(chain, key=lambda r: dist(point(r), b))
        near(b, point(current), "hinges")
        chain.remove(current)
    if sorted(count) != [2, 2, 6, 6] or straight != [20, 20]:
        raise ValueError((count, straight))
    # The two offset holes in each tread sit 14 LDU above its pitch line.
    # Both opposing pins of each corner must land on a single starter link.
    anchors = []
    for corner in rows(55615, 18):
        seats = [point(corner, 0, y, -10) for y in (0, -40)]
        link = min(rows(57518, 20), key=lambda r: dist(seats[0], point(r, -20, -14, -17)))
        match(seats, [point(link, x, -14, -17) for x in (-20, 20)], "tread attachment")
        anchors.append(point(link))
    near((dist(*anchors),), (120,), "four pitches between gate mounts")
    first = rows(57518,20)[0]
    near(point(first), (270 + pitch_radius*sin(angle), -pitch_radius*cos(angle), 0),
         "first straight link after drive wheel")
    print(f"50 links, two 20-pitch straight runs, 5 per turn, pitch radius {pitch_radius:.3f} LDU")


def gate():
    motor = one(99455)
    # Local +Z of the medium motor is uphill and +Y points out of the bed.
    for r, z in ((rows(32062, 17)[0], 0), (one(59443, 17), -20),
                 (one(6590, 17), -50), (one(3705, 17), -60),
                 (one(60483, 17), -90)):
        near(point(r), point(motor, 0, 0, z), "motor shaft")
    near(point(one(32073, 23)), point(motor, 0, 40, 50), "5L through motor bracket")
    near(point(one(44294, 23)), point(motor, 0, 40, -50), "7L lower shaft")
    if len(rows(32073)) != 3:
        raise ValueError("Check the 5L callouts on pages 91 and 92")
    crank = one(48989, 17)
    match([point(r, 0, 0, -40) for r in rows(32316, 23)],
          [point(crank, 0, 20, z) for z in (-20, 20)], "existing lower pegs")
    for arm, link, corner in zip(rows(40490, 19), rows("33299a", 19), rows(55615, 18), strict=True):
        near(point(arm, 0, 0, -60)[1:], point(motor, 0, -20, 30)[1:], "arm pivot")
        near(point(link)[1:], point(one(60485, 19))[1:], "9L shaft")
        near(point(link, 0, 20, 40), point(corner, 0, -40, 0), "2L link span")
        near(point(arm, 0, 0, 40)[1:], point(link)[1:], "arm hole")
    print("Motor, both guide shafts, cheek pegs, arm pivots and links agree")


def slide():
    motor = one(99455)
    for side, stage in ((1, 24), (-1, 25)):
        x = side*40
        rail = one(41239, stage)
        elbow = one(32140, stage)
        near(point(rail), point(motor, x, 60, 10), "guide centre")
        near(point(elbow), point(motor, x, 40, -70), "underside elbow")
        near(point(one(43093, stage), 10), point(elbow), "blue axle end")
        near(point(one(43093, stage), -10), point(rail, 0, 0, -80), "third guide hole")
        near(point(one(44809, stage)), point(motor, x, 40, -50), "7L bearing")
        near(point(one(6536, stage)), point(motor, x, 40, 50), "5L bearing")
        match([point(r) for r in rows(2780, stage)],
              [point(motor, x, 50, z) for z in (-110, -30, 70)], "pins in 1, 5, 10")
        # A single 0.5L triangle below the outlet, two together above it.
        near(point(elbow, 0, 0, 60), point(motor, x, 40, -130), "lower bridge")
        panel = one(87086 if side == 1 else 87080)
        large = one(64682 if side == 1 else 64392)
        carrier = min(rows(87082, 28), key=lambda r: dist(point(r), point(panel)))
        near(point(panel, side*20, -20, 0), point(carrier, -20), "small fairing")
        pin = min(rows(6558, 28), key=lambda r: dist(point(r), point(carrier)))
        near(point(pin, -20), point(carrier), "panel swivel pin")
        near(point(large, side*20, -60, 0), point(pin, 20), "wide panel")
    match([point(r) for r in rows(99773)],
          [point(motor, 0, y, z) for y, z in ((55, -130), (75, -50), (85, -50))],
          "three bridge plates")
    match([point(r) for r in rows(4519, 26)],
          [point(motor, 0, y, z) for y, z in ((-20, -110), (0, -110), (40, -110), (40, -90))],
          "retainer depth")
    pin = one(6558, 26)
    near(point(pin), point(one(32184, 26)), "retainer link")
    near(point(pin, -20), point(one(63869, 26), 0, 20, 0), "retainer pin")
    # The two 3L sample beams lie side by side along the ramp. The beam
    # profile extends 9 LDU past the end hole and 9 above/below its axis.
    rails = rows(41239, 24, 25)
    channel = dist(*(point(r) for r in rails))-18
    sample = 40+18
    if len(rows(32523, 1)) != 16 or channel <= sample:
        raise ValueError(("sample clearance", channel, sample))
    print(f"Both guides and retainer aligned, nominal sample width allowance {channel-sample:.2f} LDU")


def frame():
    brick, sensor = one("95646c01"), one(95650)
    match([point(one(3673, 3)), point(one(6558, 3), -10)],
          [point(brick, x, 0, 40) for x in (-90, 90)], "EV3 rail pivots")
    match([point(r) for r in rows(43093, 4)],
          [point(brick, x, 0, -40) for x in (-90, 90)], "EV3 diagonal axle pins")
    match([point(r) for r in rows(3673, 4)[:2]],
          [point(brick, x, 0, -60) for x in (-90, 90)], "EV3 diagonal pins")
    # A colour sample is presented by hand before it enters the chute.
    near(point(sensor, 0, 0, -20), point(one(6558, 3), 20), "sensor upper hole")
    near(point(sensor, 0, 0, 20), point(rows(3673, 4)[-1], 10), "sensor lower hole")
    near(point(sensor, 0, 0, -1), tuple(x+d for x,d in zip(point(sensor),(0,-1,0))),
         "lens faces up")
    ties = rows(32524, 7, 14)
    supports = rows(32184, 5, 7, 13, 14)
    match([point(r, 0, -20, z) for r in ties for z in (-60,60)],
          [point(r) for r in supports], "tie end to black cross block")
    shaft_ends = [point(r, -90) for r in rows(3737)]
    match(shaft_ends, [point(r) for r in rows(41669)], "10L axle ends")
    motor = one(95658)
    match([point(r) for r in rows(2780, 11)],
          [point(motor, x, -20, -210) for x in (-20,0)], "motor rear pins")
    a, b = rows(32072)
    near(point(a)[1:], point(motor)[1:], "drive gear axis")
    near(point(b)[0:2], point(rows(57519)[0])[0:2], "roller gear axis")
    near(point(a, 0, 0, 20), point(b, 0, 0, 20), "1L knob gear offsets")
    near(point(a, 0, 20), point(one(60485, 8), -80, 20), "keyed input gear")
    near(a[3][1::3], (0,1,0), "native motor key")
    near(b[3][1::3], (-2**-.5,2**-.5,0), "45-degree roller key")
    for item in (one(32073,8), one(59443,8), one(55013,6), rows(57519,6)[0]):
        flat = item[3][1::3]
        if min(dist(flat,b[3][1::3]),dist(flat,[-x for x in b[3][1::3]])) > .002:
            raise ValueError(("roller key",item[0],flat))
    block, elbow = one(48989, 9), one(32348, 9)
    match([point(block, 0, y, -20) for y in (-20,20)],
          [point(elbow, 0, 0, z) for z in (20,60)], "white brace pegs")
    print("Console pivot, upright lens, transverse ties, drive gears and motor brace agree")


def contact_meshes():
    """Expand only the pinned LDraw surfaces used for belt and switch clearance."""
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

        return {pid: vertices(pid+".dat") for pid in
                ("32449", "3707", "57518", "95648", "48989", "32140")}


def surface(row, meshes):
    return (point(row, *v) for v in meshes[row[0]])


def foot_ties(meshes):
    shafts, feet, straps = rows(3707, 16), rows(40490, 16), rows(32449, 16)
    for r in feet + straps:
        near(r[3][1::3], (-1, 0, 0), "foot or strap hole axis")
    match([point(s, x) for s in shafts for x in (-60, 60)],
          [point(f, 0, 0, z) for f in feet for z in (-60, 0)], "foot holes 2 and 5 from rear")
    match([point(s, x) for s in shafts for x in (-75, 75)],
          [point(r, 0, 0, z) for r in straps for z in (-30, 30)], "both strap ends")
    # +Y is down in LDraw. The entire lower straight run must pass above both ties.
    lower = [r for r in rows(57518) if point(r)[1] > 0
             and abs(point(r)[1]-point(r, 0, 0, -30)[1]) < .002]
    bottom = max(v[1] for r in lower for v in surface(r, meshes))
    gap = min(v[1] for r in straps+shafts for v in surface(r, meshes)) - bottom
    if len(lower) != 20 or gap < 29:
        raise ValueError(("return belt and feet", len(lower), gap))
    print(f"Both 8L ties seated in feet and straps, return clearance {gap:.4f} LDU")


def travel(meshes):
    # Keep a full link before the first mounting link and after the last.
    # The other corner is four links away. Check the whole straight section.
    corners = rows(55615, 18)
    first, last = sorted(point(r)[0] for r in corners)
    straight = sorted(point(r)[0] for r in rows(57518)
                      if abs(point(r)[1] - point(r,0,0,-30)[1]) < .002 and point(r)[1] < 0)
    lo, hi = straight[1] - 17 - first, straight[-2] - 17 - last
    if len(straight) != 20 or abs(hi-lo-390) > .002 or not lo <= 0 <= hi:
        raise ValueError(("tray travel", lo, hi, len(straight)))
    for offset in range(14):
        dx = lo + offset * 30
        near((first+dx+17,last+dx+17), (straight[1+offset],straight[5+offset]),
             "travel link pair")
    # With a horizontal 30 LDU chord, the two hinges straddle the wheel
    # centre by 15 LDU each. The free link starts turning one pitch before
    # the mounting link. These limits move with the chain's tooth phase.
    near((lo, hi), (-360, 30), "working stroke")
    left, *_, right = sorted(point(r)[0] for r in rows(57519))
    free, mount = sorted(rows(57518, 20), key=lambda r: -point(r)[0])[:2]
    near(point(free, 0, 0, -30), point(mount), "adjacent free link")
    near((point(mount)[0],), (last+17,), "leading mounting hinge")
    free_turn = right + 15 - point(free)[0]
    mount_turn = right + 15 - point(mount)[0]
    if min(first+17-30+lo - (left-15), mount_turn-hi) < 30-.002:
        raise ValueError("Normal stroke needs a full free link at both ends")
    print(f"Fourteen positions over {hi-lo:.1f} LDU, free link turns at {free_turn:+.4f}, "
          f"first mounting link at {mount_turn:+.4f} LDU")

    # The unloaded switch and stops meet during the manual approach.
    # Stop at the first click or 6 mm beyond the working stroke.
    sensor = one(95648)
    nose = list(surface(sensor, meshes))
    x, cy, cz = point(sensor, 0, -40, -80)
    near((min(v[0] for v in nose),), (x,), "unloaded switch face")
    stops = [max(rows(pid, 20), key=lambda r: point(r)[0]) for pid in (48989, 32140)]
    edges = [max(v[0] for v in surface(r, meshes)) for r in stops]
    contact = x - max(edges)
    cap = hi + 15
    if not hi < free_turn < contact < cap < mount_turn:
        raise ValueError(("manual switch approach", hi, free_turn, contact, cap, mount_turn))
    if any(px < max(edges)+cap and (abs(py-cy) > 10 or abs(pz-cz) > 10) for px, py, pz in nose):
        raise ValueError("Stop reaches beyond button into switch body")
    print(f"Switch gap {contact-hi:.4f} LDU, first touch {contact:+.4f}, limit {cap:+.1f} LDU")

    from manual import home_pose, limit_pose

    flat = [r for _, group in groups for r in group]
    radius = 15/sin(pi/10)
    for dx in (contact, cap):
        # In this interval the outer hinge of the mounted link travels on
        # the pitch circle. Update the tray height as well as its X position.
        gap = right - (point(mount)[0]+dx)
        height = -(radius**2-gap**2)**.5
        dy = height - point(mount)[1]
        tilt = pi/10 - asin(gap/radius)
        drop = 30*sin(tilt)
        hits = [max(px for px, py, pz in surface(r, meshes)
                    if dist((py+dy, pz), (cy, cz)) <= 7.5) for r in stops]
        near(hits, [x-contact]*2, "both stops in the button band at moving height")
        print(f"At {dx:+.4f} the free link tilts {degrees(tilt):.3f} degrees, "
              f"drops {drop:.3f} LDU, hinge {gap:.4f} LDU before centre, "
              f"{mount_turn-dx:.4f} LDU before a mounting link tilts")
        if dx == contact:
            stop = point(stops[-1])
            near(point(home_pose(flat)[-1]), (stop[0]+dx, stop[1]+dy, stop[2]), "first touch")
            continue
        # Check the actual side-view plate at the manual limit.
        picture = limit_pose(flat)
        for corner, link in zip(picture[1:3], (picture[3], picture[7]), strict=True):
            near((point(link)[1], point(link, 0, 0, -30)[1]), (height, height), "level mount")
            match([point(corner, 0, y, -10) for y in (0, -40)],
                  [point(link, v, -14, -17) for v in (-20, 20)], "plate attachment")
        hinge = point(picture[3])
        near(hinge, (right-gap, height, 0), "leading hinge on drive wheel")
        near((point(picture[9])[1]-height,), (drop,), "turning free link")
        for link in picture[9:]:
            near(point(link, 0, 0, -30), hinge, "side-view hinge")
            hinge = point(link)
            near((dist(hinge, point(picture[0])),), (radius,), "side-view pitch radius")


if __name__ == "__main__":
    meshes = contact_meshes()
    frame()
    foot_ties(meshes)
    travel(meshes)
    belt()
    gate()
    slide()
