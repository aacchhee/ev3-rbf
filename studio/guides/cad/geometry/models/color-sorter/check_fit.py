"""Read the exported Color Sorter and check the link train, gate and chute."""
from math import dist, pi, sin
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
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
            near((abs(a[1]), a[2]), (pitch_radius, 0), "straight run")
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


if __name__ == "__main__":
    belt()
    gate()
    slide()
