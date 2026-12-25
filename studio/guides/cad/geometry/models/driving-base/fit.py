"""Recheck the parked Educator and each alternative after running assemble.py.

Uses nominal dimensions from the pinned LDraw parts in LDU (0.4 mm). Recover
the assembly frame first, except when checking the common floor. This checks
selected contacts, linkage geometry and lead length budgets, not material flex.
"""
from math import cos, degrees, dist, hypot, radians, sin
from assemble import HERE, PITCH, stages


def check(label, ok):
    if not ok:
        raise ValueError(label)


def near(a, b):
    return dist(a, b) < .001


def level(v):
    x, y, z = v
    return x, y*cos(PITCH) + z*sin(PITCH), z*cos(PITCH) - y*sin(PITCH)


def world(v):
    x, y, z = v
    return x, y*cos(PITCH) - z*sin(PITCH), z*cos(PITCH) + y*sin(PITCH)


class Parts:
    def __init__(self, name=""):
        self.rows = []
        for _, group in stages(HERE / name / "model.ldr"):
            for pid, colour, p, matrix in group:
                axes = [matrix[i::3] for i in range(3)]
                if name != "cuboid":
                    p, axes = level(p), [level(a) for a in axes]
                self.rows.append((pid, colour, p, axes))

    def at(self, pid, pos, *, axis=None, colour=None):
        found = [(p, a) for k, c, p, a in self.rows if k == str(pid) and near(p, pos)
                 and (colour is None or c == colour)]
        check((pid, pos, "missing or doubled"), len(found) == 1)
        p, axes = found[0]
        if axis:
            check((pid, pos, "axis"), near(axes[axis[0]], axis[1]))
        return p, axes


def point(frame, x, y, z):
    p, (a, b, c) = frame
    return [p[i] + x*a[i] + y*b[i] + z*c[i] for i in range(3)]


def chassis():
    base = Parts()
    ball, _ = base.at(99948, (0, 40, -260))
    cup = base.at(92911, ball)
    # Socket cross holes at local X = ±20, Z = 40.
    base.at(4519, point(cup, -20, 0, 40))
    base.at(6558, point(cup, 20, 0, 40))
    floor = world(ball)[1] + 22.5
    for s in (-1, 1):
        rim, _ = base.at(56908, (s*150, 0, 0))
        tyre, _ = base.at(41897, rim, axis=(2, (-s, 0, 0)))
        check("tyre and ball tangent", abs(world(tyre)[1]+70-floor) < .001)
        shaft, _ = base.at(55013, (s*108, 0, 0), axis=(0, (-s, 0, 0)))
        tooth, _ = base.at(41669, (s*180, 0, 0), axis=(1, (s, 0, 0)))
        # Hub boss ends at 20. The cap starts at -10, its cross bore at -8.
        check("boss contact", abs(abs(tooth[0] - rim[0])-30) < .001)
        overlap = abs(shaft[0]) + 79.5 - (abs(tooth[0])-8)
        check("axle end in tooth", 15 < overlap <= 16)
        base.at(43093, (90*s, -28, 64), axis=(0, (-s, 0, 0)))
        base.at(43093, (90*s, -44, 52), axis=(0, (s, 0, 0)))
    print(f"Pitch {degrees(PITCH):.4f} deg, common floor {floor:.3f} LDU, "
          f"cap bore engagement {overlap:.2f} LDU")
    return base, floor


def attachments(base, floor):
    for name, s in (("color-down", 1), ("color-front", 1), ("touch", -1)):
        parts = Parts(name)
        fork = base.at(32348, (100*s, 4, 148))
        carrier = parts.at("33299a", (160*s, 4, 148))
        check("carrier on fork", near(point(fork, 0, -60*s, 0), carrier[0]))
        sensor = parts.at(95648 if s < 0 else 95650, point(carrier, 0, 20, 20))
        check("integral pin into sensor", near(point(carrier, 0, 20, 40), point(sensor, 0, 0, 20)))
        if name == "color-down":
            # The lens is 70 forward and 46.5 above the sensor axle.
            gap = floor - world(point(sensor, 0, -46.5, -70))[1]
            check("downward lens", 20 < gap < 23)
            print(f"Lens centre {gap*.4:.2f} mm above ground")
        elif name == "touch":
            # Relative to the axle, 99386 reaches 80 and 99385c01 reaches 70.
            button, shell = (point(sensor, 0, -40, z) for z in (-80, -70))
            check("button protrusion", abs(button[2]-shell[2]-10) < .001)
            check("free approach", max(p[2] for _, _, p, _ in base.rows) < shell[2])
        else:
            check("forward lens", near(point(sensor, 0, -46.5, -70), (140, -42.5, 198)))
    gyro = Parts("gyro")
    gyro.at(99380, (0, -216, -288), axis=(1, (0, 1, 0)))
    rear = base.at(32316, (0, -100, -220))
    front = Parts("ultrasonic")
    eyes = front.at(95652, (0, 40, 60), axis=(2, (0, 0, -1)))
    bridge = base.at(64179, (0, -80, 40))
    for s in (-1, 1):
        cheek = gyro.at(32348, (s*20, -216, -288))
        check("bent mast end", near(point(cheek, 48, 0, 96), (20*s, -120, -240)))
        gyro.at(32054, point(rear, 0, -20, s*20), axis=(0, (0, 0, 1)))
        front.at(6558, point(bridge, -40, 20, -20*s), axis=(0, (0, 0, -1)))
        front.at(2780, point(eyes, 40*s, -40, -10))
        check("aperture ahead of bracket", point(eyes, 40*s, -40, -71)[2] > 90)
    print("Probe axes, touch face, mast and ultrasonic pin seats OK")


def fork_sweep(floor):
    lift = Parts("medium")
    pivot = (0, -80, 160)
    for s in (-1, 1):
        back = lift.at(41678, (s*40, -90, 60))
        front = lift.at(32291, back[0])
        lift.at(4519, (s*40, -100, 60))
        for dy in (-10, 10):
            lift.at(32054, point(back, dy, s*20, -20), axis=(0, (-s, 0, 0)))
            lift.at(2780, point(front, dy, 20, -s*10))
        beam = lift.at(32009, (90*s, 0, 160))
        check("fork pivot", near(point(beam, 80, 90*s, 0), pivot))
        lift.at(32062, point(beam, 0, 10*s, -160))
    lift.at(3706, (0, 0, 320))
    drive = lift.at(32072, (0, -80, 140), axis=(2, (0, 0, 1)))
    driven = lift.at(32072, (-20, -80, 160), axis=(2, (1, 0, 0)))
    check("axes intersect", near(point(drive, 0, 0, 20), point(driven, 0, 0, 20)))
    # One input knob faces the gap in the 45 degree output pair.
    check("input phase", near(point(drive, -22, 0, 0), (-22, -80, 140)))
    gap = dist(point(driven, 22, 0, 0), point(drive, -22, 0, 0))
    check("output phase", 16 < gap < 17)
    heights = []
    for deg in range(46):
        angle = radians(deg)
        y = pivot[1] + 80*cos(angle) - 160*sin(angle)
        z = pivot[2] + 80*sin(angle) + 160*cos(angle)
        heights.append(floor - world((0, y, z))[1] - 9)
    check("crossbar above floor", min(heights) > 0 and heights == sorted(heights))
    print(f"Fork crossbar lower envelope at 0 and 45 deg: "
          f"{heights[0]*.4:.1f} and {heights[-1]*.4:.1f} mm")


def leads():
    # Approximate socket-mouth centres in the unpitched frame from parts
    # 54732b and 11035. Waypoints describe a possible route, not a cable solid.
    # Compare lengths in mm. The shortest run between corners omits bend radii.
    paths = {
        "B": (350, [(-60, -60, -239), (-60, -60, -295), (-145, -142, -266),
                    (-145, -145, 99), (-29, -203, 121), (-29, -203, 59)]),
        "C": (350, [(60, -60, -239), (60, -60, -295), (145, -142, -266),
                    (145, -145, 99), (-1, -203, 121), (-1, -203, 59)]),
        "touch": (250, [(-140, -43, 99), (-140, -43, 67), (-140, -118, 28),
                        (-140, -146, -198), (-57, -203, -269), (-57, -203, -219)]),
        "color-front": (250, [(140, -43, 99), (140, -43, 67), (140, -118, 28),
                              (140, -146, -198), (19, -203, -269), (19, -203, -219)]),
        "color-down": (250, [(140, -45, 195), (140, -80, 195), (108, -177, -223),
                             (19, -203, -254), (19, -203, -219)]),
        "gyro": (500, [(0, -263, -317), (0, -263, -385), (-65, -330, -385),
                       (-65, -330, -272), (-19, -203, -266), (-19, -203, -219)]),
        "ultrasonic": (250, [(0, -7, 31), (0, -7, -22), (0, 29, -93), (58, 29, -181),
                             (65, 25, -265), (65, -185, -269), (57, -203, -219)]),
        "A": (250, [(0, -77, -51), (0, -77, -119), (-135, -108, -120),
                    (-135, -160, 115), (-57, -203, 115), (-57, -203, 59)]),
    }
    for name, (length, path) in paths.items():
        run = .4*sum(dist(a, b) for a, b in zip(path, path[1:]))
        check((name, run), run < length)
        # Avoid the full swept cylinder of both tyres, not only their centres.
        for a, b in zip(path, path[1:]):
            for i in range(101):
                x, y, z = [u+(v-u)*i/100 for u, v in zip(a, b)]
                check((name, "tyre"), abs(abs(x)-150) > 40 or hypot(y, z) > 75)
                check((name, "ball"), dist((x, y, z), (0, 40, -260)) > 27.5)
                check((name, "ground"), world((x, y, z))[1] < 65)
        print(f"{name} route {run:.1f} mm of {length} mm")


def target():
    block = Parts("cuboid")
    stacks = set()
    for pid, colour, (x, y, z), axes in block.rows:
        if pid == "32523" and y == -20:
            for layer in (-60, -40, -20):
                block.at(32523, (x, layer, z), colour=colour)
            for edge in (x-20, x+20):
                block.at(6558, (edge, -20, z))
                block.at(2780, (edge, -70, z))
            block.at(2780, (x, -50, z))
            stacks.add(colour)
    check("four matching stacks", stacks == {1, 2, 4, 14})


if __name__ == "__main__":
    base, floor = chassis()
    attachments(base, floor)
    fork_sweep(floor)
    target()
    leads()
