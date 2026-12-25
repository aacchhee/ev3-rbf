"""Check final-mission callouts and selected mechanical seats in EV3RSTORM."""
from collections import Counter
from math import cos, sin, radians

from home_steps import X, Y, Z, U
from seats import Model, match, parallel, close, distance


def verify(path):
    m = Model(path)
    inventory = path.with_name("inventory.txt").read_text(encoding="utf8")
    count = 0
    for line in inventory.splitlines():
        if not line or line.startswith("#"):
            continue
        n, *items = line.split()
        count += 1
        expected = {p: int(q) for p,q in (item.split(":") for item in items)}
        actual = Counter(r.pid for r in m.rows if r.stage == count)
        if int(n) != count or actual != expected:
            raise ValueError(("check LEGO callouts", n, expected, actual))
    if count != 32 or len(m.rows) != 534:
        raise ValueError("unexpected final-mission inventory")
    for stage in (2, 8):
        if len(m.parts("53992k01", stage)) + len(m.parts("53992k02", stage)) != 36:
            raise ValueError("belt representation")

    brick = m.one(95646)
    match("four rear clamp pins", [p.at(x=.5) for p in m.parts(2780,18) if p.p.y > -30],
          [brick.at(i,4,6) for i in (-3,-2,2,3)])
    match("display panels", [p.p for p in m.parts(2780,14) if abs(p.x.x) > .99],
          [brick.at(x,0,z) for x in (-4.5,4.5) for z in (2,3,4)])
    # Four worm brackets with separate round and cross holes.
    for s in (-1,1):
        def side(pid):
            part, = (p for p in m.parts(pid,17) if p.p.x*s > 0)
            return part
        shaft, worm, gear = side(55013), side(4716), side("3648b")
        close("worm", shaft.p, worm.p)
        parallel("worm bore", shaft.x, worm.z)
        close("gear pitch centres", worm.p+2*Z, gear.p)
        parallel("24T bore", gear.z, side(32073).x)
        close("24T axle", gear.p, side(32073).p)
        close("bevel", side(32270).p, shaft.at(x=-3))
        blocks = [p for p in m.parts(32068,17) if s*p.p.x > 0]
        match("worm journals", [p.at(0,.5,1) for p in blocks],
              [shaft.at(x=i) for i in (-2,2)])
        match("3L supports", [p.at(0,.5,-1) for p in blocks],
              [p.p for p in m.parts(4519,17) if s*p.p.x > 0])
        for block in blocks:
            parallel("journal", block.x, shaft.x)
            parallel("support", block.y, gear.z)
        matches = m.parts(32009,18 if s > 0 else 22)
        match("arm pivots", [p.at(x=4) for p in matches],
              [gear.p+i*X for i in (-2,2)])
    # The two 5.5L rods run through a common grey yoke and a red block.
    yoke, holder = m.one(48989,20), m.one(32184,20)
    jaws = m.parts(32526,20)
    match("jaw rods", [p.at(x=-1.25) for p in m.parts(59426)],
          [yoke.at(y=i) for i in (-1,1)])
    match("jaw tie", [p.at(x=2.75) for p in m.parts(59426)],
          [holder.at(y=i) for i in (-1,1)])
    match("jaw pivots", [p.at(2,0,4) for p in jaws],
          [yoke.at(0,y,z) for y in (-1,1) for z in (-1,1)])
    hooks = m.parts(6628,20)
    match("band hooks", [p.at(x=.5) for p in hooks],
          [p.at(z=3) for p in jaws if p.p.y < yoke.p.y])
    band = m.one(85544)
    close("band midpoint", band.p, (hooks[0].at(-.5)+hooks[1].at(-.5))*.5)
    for join in m.parts(62462,24):
        pin, = (p for p in m.parts(43093,24) if p.p.x*join.p.x > 0)
        parallel("visor bore", pin.x, join.x)
        close("visor joiner", join.at(x=.5), pin.at(x=-.5))
    # The offset axle uses the hole one pitch above the gear centre.
    drive, bevel = m.one(6587,26), m.one(6589)
    bush = m.one("32123b",26)
    close("bevel to half bush", bevel.at(z=.35), bush.at(z=-.25))
    close("stud shoulder", drive.at(x=1.4), bush.at(z=.25))
    close("motor to drive", m.one(99455).p, drive.at(x=-.6))
    large = m.one(32498)
    cross, crank = m.parts(4519,26)
    parallel("36T axis", large.z, cross.x)
    close("36T centre", large.p, cross.p)
    close("36T crank", large.at(x=1), crank.at(x=-1))
    slider = m.one(32013,27)
    close("slider", slider.p, crank.p)
    fork, rod, mag = m.one(54271), m.one(3706,27), m.one(53550)
    close("pusher", rod.p, fork.p)
    parallel("pusher axis", rod.x, fork.z)
    close("rod attachment", rod.at(x=-2.5), slider.at(z=-1))
    match("fork axles", [p.p for p in m.parts(32062,27)],
          [fork.at(i,0,0) for i in (-2,2)])
    split = m.parts(41678,27)
    match("fork sockets", [p.p for p in split], [p.p for p in m.parts(32062,27)])
    pins = m.parts(2780,27)+m.parts(3673,27)
    match("split block pin holes", [p.at(i,0,-1) for p in split for i in (-.5,.5)],
          [p.at(x=-.5 if p.p.x > fork.p.x else .5) for p in pins])
    match("outer rail holes", [p.at(z=i) for p in m.parts(32316,27) for i in (1,2)],
          [p.at(x=.5 if p.p.x > fork.p.x else -.5) for p in pins])
    for block in split:
        parallel("ear spindle", block.x, fork.z)
    if distance(rod.at(x=3), m.parts(54821)[0].p) < 16.5/16:
        raise ValueError("pusher projects into ball")
    close("feed clip", mag.p, fork.at(0,-3,-1))
    angle = radians(22.5)
    close("feed angle", mag.z, cos(angle)*fork.z+sin(angle)*fork.y)
    cap = m.one(32014,28)
    close("magazine cap", cap.at(y=-1), mag.at(y=2))
    close("retainer", m.one(4519,28).p, cap.at(z=-2))
    for a,b in zip(m.parts(54821), m.parts(54821)[1:]):
        if abs(distance(a.p,b.p) - 16.5/8) > .005:
            raise ValueError("ball spacing")

    # The remote on the separate rover follows the angled 32348 holes.
    tail, front, remote = m.one(60485), m.one(32073,30), m.one(72156)
    # Common nominal floor at -2 LDU. The tyre and rear runners are
    # circular here. Their polygonal meshes have a small facet error.
    if abs(front.p.y+2.8) > .001 or abs(tail.p.y+.8) > .001:
        raise ValueError("rover ground plane")
    rails = m.parts(32271,29,30)
    match("rear axle", [p.at(1.6,0,7.2) for p in rails],
          [tail.at(x=i) for i in (-2,2)])
    match("front axle", [p.p for p in rails],
          [front.at(x=i) for i in (-2,2)])
    match("beacon pivots", [p.at(2.4,0,4.8) for p in m.parts(32348,31)],
          [p.at(x=.5) for p in m.parts(43093,31)])
    match("blade brackets", [p.at(2.4,0,4.8) for p in m.parts(32348,32)],
          [p.at(x=.5) for p in m.parts(43093,32)])
    match("remote pin seats", [p.at(x=-.5) for p in m.parts(43093,31,32)],
          [remote.at(i,0,k) for i in (-2,2) for k in (1,-2)])
    match("remote towballs", [p.at(x=.5) for p in m.parts(6628,31)],
          [remote.at(i,0,-1) for i in (-2,2)])
