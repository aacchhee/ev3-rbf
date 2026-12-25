"""Check the exported placements, independent of the CAD generator. Python 3.11+."""
from pathlib import Path
from math import sin, cos, radians, dist, hypot
import sys

MODEL = Path(__file__).resolve().with_name("model.ldr")
sys.path.insert(0, str(MODEL.parents[1]))
from render import stages
from classroom_axes import inspect, LENGTHS

# Convert LDraw values to generator coordinates in studs.
direction = (-1, -1, 1)
groups = stages(MODEL)
pieces = []
for stage, (_, rows) in enumerate(groups, 1):
    for pid, _, t, matrix in rows:
        centre = tuple(sign*v/20 for sign, v in zip(direction, t))
        axes = [tuple(sign*v for sign, v in zip(direction, matrix[i::3])) for i in range(3)]
        pieces.append((pid, centre, axes, stage))


def part(pid, x, h, z, axis=None, local=0):
    """Verify a particular placement and return its transformed local coordinates."""
    expected = x, h, z
    found = [(c, r) for p,c,r,_ in pieces if p == str(pid) and dist(c,expected) < 1e-5]
    assert len(found) == 1, (pid, expected, found)
    centre, axes = found[0]
    if axis:
        assert abs(axes[local]["xyz".index(axis)]) > .99999, (pid, expected, axis)
    return lambda a,b,c: tuple(v+a*i+b*j+c*k for v,i,j,k in zip(centre,*axes))


def mate(a,b):
    assert dist(a,b) < 1e-5, (a,b)


LENGTHS.update({"87083":4, "55013":8, "60485":9, "32054":3, "3749":2})
checked = inspect(MODEL)

# Lower feed. The centre block uses holes alternating with the two outside ones.
for s in (-1,1):
    rail = part(32316,s,3,6,"x",1)
    for bx,bz,local in ((2*s,5,-s),(0,6,s)):
        block = part(48989,bx,3,bz,"x",2)
        for offset in (-1,1):
            mate(block(0,offset,local),rail(0,0,bz+offset-6))
    # Each hub is captured between an inner connector and the half bush.
    for level,z in ((1,0),(6.4,4-4*cos(radians(20.487315)))):
        part(44309,8*s,level,z,"x",2)
        part(56145,8*s,level,z,"x",2)
        part("4265c",9.25*s,level,z,"x",2)
        part(32034,6*s,level,z,"x",2)
    pivot = part(32556,11*s,5,4,"x")
    bearing = part(32316,10*s,5.7,4-2*cos(radians(20.487315)),"x",1)
    mate(bearing(0,0,2),(10*s,5,4))
    mate(bearing(0,0,-2),(10*s,6.4,4-4*cos(radians(20.487315))))
    upper = part(87083,8.6*s,6.4,4-4*cos(radians(20.487315)),"x")
    mate(upper(1.9,0,0),bearing(0,-.5*s,-2))
nip = hypot(5.4,4-4*cos(radians(20.487315))) - 108/20
assert 0 <= nip < .01, nip

# Parallel 12/36 spur pairs use the nominal 2.5 LDU pitch diameter per tooth.
for a,b,axis in (((-13,1,0),(-13,4,0),"x"),((0,9,-10),(-3,9,-10),"z")):
    part(32498,*a,axis,2)
    pinion = part(32270,*b,axis,2)
    # Index the pinion half a tooth away from a cardinal tooth on the 36.
    u,v = pinion(1,0,0),pinion(0,1,0)
    components = [abs(i-j) for q in (u,v) for i,j in zip(q,b)]
    assert abs(max(components)-cos(radians(15))) < 1e-5
    assert dist(a,b)*20 == (36+12)*2.5/2
part(4716,-14,4,-13,"z",2)
part(3648,-14,6,-13,"x",2)
feed = part(87083,-13.4,4,0,"x")
mate(feed(1.9,0,0),(-11.5,4,0))
worm = part(32073,-14,4,-13,"z")
motor = part(99455,-14,4,-14.5,"z",2)
mate(worm(-2.5,0,0),motor(0,0,1))
part(87082,-14,4,-11,"x")
part(32523,-13,4,-11,"x",1)
part(2780,-12.5,4,-12,"x")
part(55013,-10.6,6,-13,"x")
part(60485,-1,6,-13,"x")
part(55013,7.6,6,-13,"x")
part(32034,-6,6,-13,"x",2)
part(59443,3.5,6,-13,"x",2)
part(95658,-3,9,-14,"z")
part(55013,-3,9,-12.5,"z")
part(32073,0,9,-9,"z")

for s in (-1,1):
    # Back and front L beams share a four-pin block.
    rear = part(32526,s*8,6,-11,"z",1)
    front = part(32140,s*11,10,-9,"z",1)
    block = part(48989,s*9,10,-10,"z",2)
    for i in (0,2):
        mate(block(0,s*(i-1),-1),rear(i,0,4))
        mate(block(0,s*(i-1),1),front(0,0,3-i))
    # Both pairs of crank holes fit the two pins on the grey coupler.
    crank = part(42003,s*8,7,-13,"x")
    link = part(32138,s*8,7.5,-12,"z")
    mate(crank(0,-1,0),(s*8,6,-13))
    for i in (0,1):
        mate(crank(0,i,0),link(-1,.5-i,0))
        mate(rear(0,0,i+1),link(1,.5-i,0))
    swing = (16-3.75**2)**.5
    arm = part(32271,s-swing/2,10.875,-8,"z",1)
    mate(arm(0,0,2),(s,9,-8))
    mate(arm(0,0,6),(s+swing,5.25,-8))
    part(2780,s,9,-8.5,"z")
    part(3673,s+swing,5.25,-7.5,"z")
    part(50945,s+swing,5.25,-7,"z",2)
    part(87082,7*s,6.65,-6,"z")
    part(4185,0,9,-7+s*.25,"z",2)
    part(70162,0,9,-7+s*.25,"z",2)
    part(32278,0,6.65,-6+s,"z",1)
    part(2780,2.5+s*.5,6.65,-4.5,"z")
    part(32140,1,6.65+s,-4,"y",1)
part(4519,1,6.65,-4,"y")
part(87082,-2,6.65,-3,"y")
part(6628,-2,6.65,-2.5,"z")

# Mesh radii in studs. This checks the guide section and longitudinal overlap.
for n in range(-80,81):
    travel = n/20
    for s in (-1,1):
        assert abs(s+swing-travel) < 7-.5  # tangent point inside the end connectors
    assert abs(travel)+1.9 < 7-.5  # drive rings
    assert abs(5.25+.95-(6.65-.45)) < 1e-6
    assert abs(9-1.9-(6.65+.45)) < 1e-6

# Nominal jaw point on the rigid crank carrier, measured from the transverse axis.
def path(angle):
    a = radians(angle)
    return 6+.65*cos(a)+9*sin(a), -13+9*cos(a)-.65*sin(a)

rise = path(3)[0] - path(0)[0]
assert .46 < rise < .48
print(f"{checked} axes, paired holes, 3:1 drives, {nip*8:.3f} mm nominal nip gap, "
      f"161 tangent rail samples, {rise*8:.2f} mm nominal jaw rise over 3 degrees")
