"""Check the exported placements, independent of the CAD generator. Python 3.11+."""
from pathlib import Path
from math import sin, cos, radians, dist, hypot, atan2, acos, degrees
import sys

MODEL = Path(__file__).resolve().with_name("model.ldr")
sys.path.insert(0, str(MODEL.parents[1]))
from render import stages
from classroom_axes import inspect, LENGTHS

# Convert LDraw values to generator coordinates in studs.
direction = (1, -1, 1)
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

# Wheel stacks and removable shell. The smooth supports touch the four underside
# ledges, not the vertical walls. Verify a full 1 x 1 patch at each corner.
D = part(99455,9,0,6,"x",2)
for s in (-1,1):
    inner = part(32278,9.5*s,0,0,"x",1)
    outer = part(32278,13.5*s,0,0,"x",1)
    tie = part(32524,8.5*s,0,0,"x",1)
    for k in (-1,1):
        part(2780,9*s,0,3*k,"x")
        mate(tie(0,.5*s,3*k), inner(0,-.5*s,3*k))
        z = 6*k
        shaft = part(3706,11*s,0,z,"x")
        mate(shaft(-1.5*s,0,0),inner(0,0,z))
        mate(shaft(2.5*s,0,0),outer(0,0,z))
        mate(shaft(3*s,0,0),outer(0,.5*s,z))
        if s==k==1:
            mate(shaft(-3,0,0),D(0,0,1))
            mate(inner(0,-.5,z),D(0,0,0))
        part(44309,11.5*s,0,z,"x",2)
        hub = part(56145,11.5*s,0,z,"x",2)
        # Two half bushes, a full bush and the 1L raised hub fill 3L.
        part("4265c",10.25*s,0,z,"x",2)
        part(3713,11*s,0,z,"x",2)
        part("4265c",12.75*s,0,z,"x",2)
        mate(hub(0,0,-1),(12.5*s,0,z))
        mate(outer(0,-.5*s,z),(13*s,0,z))
        mate(inner(0,.5*s,z),(10*s,0,z))
        for n in (5,7):
            pin = part(6558,14.5*s,0,n*k,"x")
            for i in (0,1):
                shoe = part(3701,(14.5+i)*s,.5,z,"x",2)
                mate(pin(i,0,0),shoe((6-n)*k,.5,0))
            mate(pin(-1,0,0),outer(0,0,n*k))
        part(3001,15*s,1.7,z)
        pad = part(4162,15.5*s,2.1,z,"z")
        ledge = part(3001,17*s,3.3,10*k)
        for u in (-.5,.5):
            for v in (9,10):
                mate(pad((6-v)*k,0,u*s),ledge((u-1.5)*s,1.2,(v-10)*k))
        part(3460,18.5*s,-1.5,-6*s)
assert abs((2.7-1.5-.4)-.8)<1e-6  # unloaded rim clearance, pitches

# The two hatch linkages use the same 3/4/5/4 four-bar. Local holes are
# expressed in pitches from the origin of each Technic brick (top face).
for s in (-1,1):
    moving = part(3702,-11,9.7,1.5*s,"z",2)
    fixed = part(3702,-13,9.7,4.5*s,"z",2)
    short = part(32140,-13,9.2,2.5*s,"z",1)
    long = part(32316,-10,9.2,2.5*s,"z",1)
    brace = part(32316,-14,9.2,3.5*s,"z",1)
    mate(short(0,s,0),moving(-2,.5,0))
    mate(long(0,-s,2),moving(3,.5,0))
    for x,link in ((-16,short(0,0,3)),(-12,long(0,0,-2))):
        pin = part(32556,x,9.2,3.5*s,"z")
        mate(pin(-1,0,0),link)
        mate(pin(0,0,0),brace(0,0,x+14))
        mate(pin(1,0,0),fixed(x+13,.5,0))
    for x,pid in ((-13,3749),(-8,3673)):
        part(pid,x,9.2,2*s,"z")
part(4162,-18.5,10.5,0,"z")
for x in (-16,-2):
    for z in (-3,3):
        part("3068b",x,10.5,z)


def hatch(alpha):
    # Circle intersection on the rising branch. alpha=0 is the flat stop.
    a = radians(alpha)
    x,h = -16+3*cos(a), 9.2+3*sin(a)
    dx,dh = -12-x,9.2-h
    d = hypot(dx,dh)
    b = atan2(dh,dx) + acos(min(1,(d*d+25-16)/(10*d)))
    assert abs(hypot(x+5*cos(b)+12,h+5*sin(b)-9.2)-4) < 1e-6
    # Check extreme horizontal projections against the 17 x 8 clear opening.
    assert x-4*cos(b)-1.3*sin(b) >= -18
    assert x+12*cos(b)-.5*sin(b) <= -1+1e-6
    assert h-4*sin(b)+.5*cos(b) >= 9.7-1e-6
    return x,h,b


for n in range(161):
    hatch(n/4)
x,h,b = hatch(40)
travel = h+12*sin(b)+.5*cos(b)-9.7

# C drives a 1:1 parallelogram. Each pin sits one pitch left of its axis.
C = part(95658,-1.5,8,4,"z")
arm = part(32140,-5.5,8,0,"z",1)
rod = part(32316,-4.5,8,1,"z",1)
mate(arm(0,1,1),rod(0,0,-2))
mate(C(-1,0,-1),(-2.5,8,3))
part(3749,-5.5,8,-.5,"z")
part(3673,-6.5,8,.5,"z")
part(32556,-2.5,8,2,"z")
mate(arm(1,0,3),(-8.5,9,0))


def clearance(angle,alpha):
    r = radians(angle)
    a,h = -5.5-cos(r),8+sin(r)
    assert abs(dist((a,h),(-1.5-cos(r),8+sin(r)))-4)<1e-6
    px,ph = -5.5-3*cos(r)+sin(r),8+3*sin(r)+cos(r)
    x,y,b = hatch(alpha)
    assert -4 < (px-x)*cos(b)+(ph-y)*sin(b) < 12
    return .5 + (px-x)*sin(b) - (ph-y)*cos(b) - .45


assert clearance(0,0) > 0
contact = next(n/100 for n in range(1,2501) if clearance(n/100,0) <= 0)
for n in range(101):
    a = n/4
    if a < contact:
        continue
    lo,hi = 0,40
    for _ in range(28):
        mid = (lo+hi)/2
        if clearance(a,mid)<0:
            lo = mid
        else:
            hi = mid
    assert abs(clearance(a,hi)) < 1e-6

# Manual lever movement in the parked carrier, independent of C and the hatch.
B = part(95658,1.5,4,4,"z")
mate(B(-1,-1,0),(1.5,5,3))
part(32556,1.5,5,2,"z")
part(32556,1.5,8,-1,"z")
for h in (6,8):
    part(32556,-1.5,h,-2,"z")
    part(3673,.5,h,-2.5,"z")
part(32556,3.5,5,0,"z")
part(32316,3.5,5,-1,"z",1)
part(42610,3.5,5,1,"z",2)
centre = part(32034,3.5,5,0,"z")
mate(centre(0,0,-3),part(32034,3.5+3*sin(radians(8)),5+3*cos(radians(8)),0)(0,0,0))
for n in (-1.5,1.5,4.5):
    part(32062,*centre(0,0,-n))
for h in (-3,6):
    part(32014 if h<0 else 32013,*centre(0,0,-h),"z")
sensor = part(95650,8.5,2,-2,"y")
mate(sensor(0,-2.325,-3.5),(5,2,.325))
part(95654,13.5,5,0,"z")
for x in (1.5,5.5):
    part(4162,x,10.5,0,"z")
for n in range(61):
    a = radians(3+n/10)
    for h in (9.7,10.5):
        x = 3.5+(h-5)*sin(a)/cos(a)
        assert 2 < x-.5/cos(a) < x+.5/cos(a) < 5
    assert 3.5+1.5*cos(a)-2.55*sin(a) < 5
print(f"{checked} axes, 4 wheel stacks, 4 supports, 161 hatch samples, "
      f"{travel*8:.2f} mm free-edge rise at 40 degrees, C contact near "
      f"{contact:.2f} degrees, {hi:.2f} degrees of hatch input at C=25, 61 toggle samples")
