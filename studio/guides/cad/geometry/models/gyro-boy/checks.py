"""Hole registration and linkage checks on the assembled Gyro Boy."""
from math import sqrt
from home_steps import X, Y, Z
from seats import Model, match, close, parallel


def verify(path):
    m = Model(path)
    # Pairs in the stand, gyro carrier and feet, plus long pins by assembly.
    if [p.stage for p in m.parts(63869)] != [5,5,14,15,19,19]:
        raise ValueError("cross block inventory")
    if [p.stage for p in m.parts(6558)] != (
            [2]*8 + [4,9,12] + [13]*4 + [23,26,30,30,31,37,37,38]):
        raise ValueError("blue long pin inventory")
    for side, stage in ((-1, 8), (1, 11)):
        motor = m.one(95658, stage-1)
        rim = m.one(56908, stage)
        discs = m.parts("4185a", stage)
        pins = m.parts(2780, stage)
        axle = m.one(55013, stage)
        close("drive axle", axle.x, side*X)
        close("axle centre", axle.p, motor.at(x=2.1*side))
        close("rim centre", rim.p, motor.at(x=3.5*side))
        match("hub sockets", [p.at(x=.5) for p in pins],
              [motor.at(x=side,y=i) for i in (-1,1)])
        match("disc centres", [disc.p for disc in discs],
              [motor.at(x=side*d) for d in (1.75,2.25)])
        for disc in discs:
            match("opposite disc holes", [disc.at(y=i) for i in (-1,1)],
                  [p.p + (disc.p.x-p.p.x)*X for p in pins])
    gyro = m.one(99380)
    close("gyro arrow axis", gyro.y, X)
    close("gyro socket", gyro.z, -Y)
    match("gyro tab holes", [gyro.at(z=i) for i in (-1,1)],
          [p.at(x=1) for p in m.parts(32054, 15)])
    tie = m.one(32525, 16)
    match("tie holes", [p.at(x=-.5) for p in m.parts(2780, 14, 15)],
          [tie.at(z=i) for i in (-2,2)])
    match("angle pivots", [p.at(x=-.5) for p in m.parts(43093, 16)],
          [p.at(z=i) for p in m.parts(32526, 16) for i in (1,3)])
    match("motor corner pins", [p.at(0,1,z) for p in m.parts(55615, 17) for z in (0,2)],
          [p.at(i,0,4) for p in m.parts(32526, 16) for i in (0,2)])
    match("inner ends of long drive pins", [p.at(x=-1) for p in m.parts(6558, 13)],
          [p.at(y=1) for p in m.parts(42003, 14, 15)])
    match("outer ends of long drive pins", [p.at(x=1) for p in m.parts(6558, 13)],
          [p.at(2,0,z*p.y.x) for p in m.parts(64179, 30, 37) for z in (1,3)])
    match("shoulder stops", [p.at(x=1) for p in m.parts(32054, 30, 37)],
          [tie.at(z=i) for i in (-5,5)])
    touch, switch_pin = m.one(95648), m.one(44294, 18)
    close("touch sensor tab", touch.at(z=1), switch_pin.p)
    match("touch axle", [p.at(y=-1) for p in m.parts(55615, 17)],
          [switch_pin.at(x=i) for i in (-2,2)])

    # One knob on each output points towards the middle of an input gap.
    gear = m.one(32072, 17)
    close("input phase", gear.x, X)
    parallel("motor key", gear.x, m.one(99455).x)
    close("input shaft", gear.p, m.one(32062, 17).at(x=.5))
    parallel("input axle key", gear.x, m.one(32062, 17).y)
    brick = m.one("95646c01")
    match("EV3 sides", [p.p for p in m.parts(2780, 27)[-2:] + m.parts(2780, 29)],
          [brick.at(x,y,z) for x in (-4.5,4.5) for y,z in ((2,4),(2,-4))])
    for s, post, arm in ((1,26,30),(-1,23,37)):
        cross = m.one(60485, 19)
        link = m.one(6629, post+1)
        vertical = m.one(32271, post)
        close("9L toe", link.at(2.4,0,6.8), cross.at(x=s*4))
        close("upper pivot", link.p, vertical.at(z=6)+s*X)
        white = m.one(32526, 27 if s == 1 else 29)
        close("upper eye", white.at(z=4), m.one(87082, post).at(x=s))
        close("white toe", white.at(2,0,4), link.at(z=1)+s*X)
        close("white beam", white.at(y=-s*.5), brick.at(-4.5*s,2,4))
        cap = m.one(32271, 27 if s == 1 else 29)
        close("red pivot", cap.at(z=6), link.at(z=4)+s*X)
        close("rail bolt", cap.at(z=1)-s*.5*X, brick.at(-4.5*s,2,-4))
        toe = next(p for p in m.parts(43093, cap.stage) if abs(p.p.x) == 4.5)
        parallel("rail toe key", toe.y, white.z)

        wheel = next(p for p in m.parts(32072,21) if p.p.x*s > 0)
        parallel("output phase", wheel.x, (Y+Z)*(1/sqrt(2)))
        close("output gear", wheel.p, gear.p+s*X+Z)
        fixed, fork = m.one(99010, arm), m.one(99009, arm)
        close("turntable ring", fixed.p, fork.p)
        close("transverse shaft", wheel.p+5*s*X, fork.p)
        parallel("turntable axis", wheel.z, fork.y)
        match("shoulder holes", [p.p for p in m.parts(6558, arm)],
              [fork.at(x,1,0) for x in (-1,1)])
        pivot = m.one(32013, arm+1)
        shaft = m.one(32062, arm+1)
        joiner = next(p for p in m.parts(59443, 21) if p.p.x*s > 0)
        inner = next(p for p in m.parts(3705, 21) if p.p.x*s > 0)
        close("inner sleeve end", inner.at(x=1.5*s), joiner.at(z=-.5*s))
        close("outer sleeve end", shaft.at(x=-.5), joiner.at(z=.5*s))
        close("angle connector socket", shaft.at(x=.5), pivot.at(z=-1))
        parallel("connector axis", shaft.x, pivot.z)
        parallel("knob wheel key", wheel.x, inner.y)
        parallel("sleeve input key", joiner.x, inner.y)
        parallel("sleeve output key", joiner.x, shaft.y)
        parallel("angle connector key", shaft.y, pivot.y)
        parallel("fork in neutral position", shaft.y, fork.x)
        close("centre pin", pivot.p, m.one(6558, arm+1).p)
        sleeve = m.one(59443, arm+1)
        close("red sleeve", sleeve.at(z=.5), m.one(43093, arm+1).at(x=.5))
        for rail in m.parts(32316, arm+1, arm+2):
            match("shoulder 5L", [rail.at(z=i) for i in range(3)],
                  [p.p + (arm+1.5-rail.stage)*(-2)*pivot.x
                   for p in m.parts(6558, arm, arm+1)])
        elbow = m.one(48989, arm+3)
        lift = m.one(32348, arm+2)
        match("elbow clips", [elbow.at(0,i,s) for i in (-1,1)],
              [lift.at(z=3), lift.at(1.6,0,4.2)])
        guard = m.one(57518, arm+4)
        bent = m.one(6629, arm+3)
        match("tread", [guard.at(i,-.7,-.85) for i in (-1,1)],
              [bent.at(z=i)+.5*elbow.x for i in (0,2)])

        # Two parallel 3L axles run one stud apart through the two 42003
        # holes. The grey eye holds the guard and stays off the axle path.
        low, high = (m.one(4519, arm+i) for i in (4,5))
        grey, bar = m.one(42003, arm+4), m.one(60483, arm+4)
        for row, shaft in enumerate((low, high)):
            peg = m.one(41678, arm+4+row)
            close("wrist cross block", shaft.at(x=-1), grey.at(y=row))
            close("split sleeve", shaft.at(x=.5), peg.p)
            close("short beam", shaft.at(x=.5), bar.at(z=1-row))
            parallel("wrist axle", shaft.x, peg.x)
            parallel("wrist axle key", shaft.y, bar.z)
            match("fork pins", [peg.at(i,0,-1) for i in (-.5,.5)],
                  [p.at(x=.5) for p in m.parts(2780, arm+4)] if not row else
                  [m.one(43093, arm+5).at(x=-.5), m.one(2780, arm+5).at(x=-.5)])
        panel, eye = m.one(87080 if s > 0 else 87086), m.one(87082, arm+5)
        sensor = m.one(95650 if s > 0 else 95652)
        close("sensor mount", sensor.at(z=-1), eye.at(x=1))
        close("panel corner", panel.at(-s,0,0), eye.at(x=-1))
        close("panel row points forward", panel.y, sensor.z)
        parallel("panel bore", panel.z, eye.x)
