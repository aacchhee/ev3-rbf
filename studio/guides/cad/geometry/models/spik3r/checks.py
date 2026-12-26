"""Static connections in the Philo CC BY 2.0 adaptation. See AUDIT.md."""
from math import sin, cos, radians
from seats import Model, match, parallel, close, distance


def verify(path):
    model = Model(path)
    # 74695 holes at local Z = 0 and 1. The two centres are coaxial,
    # with equal and opposite crank throws. The free pin ends face out.
    a, b = model.parts(74695, 23)
    parallel("crank axle", a.p-b.p, a.y)
    parallel("second crank axle", b.y, a.y)
    close("opposite cranks", a.z, -b.z)
    pins = model.parts(3673, 31, 32)
    match("crank pins", [p.at(x=-.5) for p in pins], [p.at(z=1) for p in (a,b)])
    match("crank blocks", [p.at(x=.5) for p in pins], [p.p for p in model.parts(32184, 31, 32)])

    # LEGO pp. 56–57, step 28. The outer pivot axle passes through
    # the red block and both of the leg's second holes.
    pivots = model.parts(42003, 22)
    axles = model.parts(4519, 30)
    leg_beams = model.parts(32271, 29, 30)
    if len(pivots) != 4 or len(leg_beams) != 8:
        raise ValueError("Expected four two-beam outer legs")
    for block in pivots:
        bore = block.at(y=-1)
        axle = min(axles, key=lambda p: distance(p.p, bore))
        close("outer pivot axle centre", axle.p, bore)
        parallel("outer pivot axle direction", axle.x, block.x)
        for side in (-1, 1):
            centre = bore + side*block.x
            beam = min(leg_beams, key=lambda p: distance(p.at(z=1), centre))
            close("outer beam second hole", beam.at(z=1), centre)
            parallel("outer beam second-hole axis", beam.y, axle.x)

    # The blue axle pin crosses the eye of each grey connector.
    leg_steps = (25, 26, 29, 30)
    eyes = model.parts(87082, *leg_steps)
    eye_pins = model.parts(43093, *leg_steps)
    if len(eyes) != 6 or len(eye_pins) != 6:
        raise ValueError("Expected six eye and axle-pin pairs")
    for eye in eyes:
        pin = min(eye_pins, key=lambda p: distance(eye.p, p.at(x=-.5)))
        close("leg connector bore centre", pin.at(x=-.5), eye.p)
        parallel("leg connector bore axis", pin.x, eye.y)

    # Towball centres are displaced along -X by 12 or 10 LDU.
    for pid, length, stages, arms in ((32293, 8, (31, 32), (22,)),
                                      ("2739a", 5, (40,), (37, 38))):
        links = model.parts(pid)
        match("inner sockets", [p.p for p in links],
              [p.at(x=-.6) for p in model.parts(2736, *stages)])
        match("outer sockets", [p.at(z=length) for p in links],
              [p.at(x=-.5) for p in model.parts(6628, *arms)])

    # At p.62 the rear stop pins enter the frame, the forward pair the EV3.
    base, brick = model.one(64179, 1), model.one(95646)
    match("rear pins", [p.at(x=1) for p in model.parts(32054, 28)],
          [base.at(-1, 0, s*3) for s in (1, -1)])
    match("forward pins", [p.at(x=.5) for p in model.parts(32054, 33)],
          [brick.at(s*4.5, 1, -4) for s in (1, -1)])
    for side, stage in ((1, 35), (-1, 36)):
        long = model.one(64681 if side == 1 else 64393, stage)
        short = model.one(64391 if side == 1 else 64683, stage)
        mounts = [p.p for p in model.parts(2780, stage)]
        match("brick side", mounts, [brick.at(side*4.5, 0, z) for z in (-4,-2,4)])
        match("panel holes", mounts, [long.at(0,.5,2), long.at(0,.5,4), short.at(0,.5,2)])
        bridge = model.one(32523, stage)
        pins = model.parts(6558, stage)
        match("bridge ends", [p.p for p in pins], [bridge.at(z=s) for s in (-1,1)])
        for panel, sign in ((long, -1), (short, 1)):
            match("panel join", [p.p for p in pins],
                  [panel.at(side*sign, y, -1) for y in (0,-2)])
            for pin in pins:
                parallel("panel pin", pin.x, panel.z)
    covers = model.parts(64391, 34) + model.parts(64683, 34)
    match("tail covers", [p.p for p in model.parts(2780, 4)],
          [p.at(0,.5,z) for p in covers for z in (2,3)])

    # Each ear fits between two prongs of the split block. Locate the two
    # hidden pin holes from the block itself and check against the 5L arm.
    fork = model.one(54271)
    for stage, side in ((5, 1), (6, -1)):
        block = model.one(41678, stage)
        axle = model.one(32062, stage)
        for part in (block, axle):
            parallel("launcher bore", part.x, fork.z)
            close("ear centre", part.p, fork.at(x=2*side), .00001)
        holes = [block.at(x, -.5, -1) for x in (-.5, .5)]
        arm = model.one(32316, stage)
        match("launcher arm pins", [p.p for p in model.parts(2780, stage)],
              holes + [arm.at(y=-.5, z=z) for z in (-2, 0)])
        match("split block", holes, [arm.at(y=-.5, z=z) for z in (1, 2)])

    shaft, connector = model.one(32073, 7), model.one(32039, 7)
    parallel("launcher shaft", shaft.x, fork.z)
    parallel("central bore", shaft.p-fork.p, fork.z)
    close("shaft insertion", shaft.at(x=-2.5), connector.at(z=-.5))
    cross = model.one(4519, 7)
    close("cross pin centre", cross.p, connector.at(z=-1))
    parallel("cross pin", cross.x, connector.x)
    links = model.parts(74695, 7)
    match("short link ends", [r.at(z=1) for r in links],
          [r.at(x=-.5) for r in model.parts(43093, 7)])
    match("short link pivots", [r.p for r in links], [cross.at(x=i) for i in (-1, 1)])
    mag = model.one(53550)
    close("magazine clip", mag.p, fork.at(0, -3, -1))
    angle = radians(22.5)
    close("feed angle", mag.z, cos(angle)*fork.z + sin(angle)*fork.y)
    parallel("feed plane", mag.x, fork.x)
    balls = model.parts(54821, 12)
    if len(balls) != 3:
        raise ValueError("expected three balls")
    for ball in balls:
        parallel("ball centre plane", (ball.p-mag.p).cross(mag.y), mag.x)
    for lower, upper in zip(balls, balls[1:]):
        if abs(distance(lower.p, upper.p) - 16.5/8) > .001:
            raise ValueError("ball spacing")
