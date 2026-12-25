"""Read the exported LDraw joints before checking the ideal link travel."""
from math import dist, radians, sin
from pathlib import Path
import sys

from linkage import HUB, PIVOT, RETURN, PARK, fork_points, SCAN_AXIS, SCAN_BASE, SCAN_PARK, SCAN_CENTRE, CUBE_TOP, scan, angle, point
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from classroom_joints import axis, find, mate, point as world


def read(path):
    for row in path.read_text(encoding="utf8").splitlines():
        if row.startswith('1 '):
            f = row.split()
            yield f[14].split('.')[0], f[1], tuple(map(float,f[2:5])), tuple(map(float,f[5:14]))


def part(rows, number, x,y,z):
    return find(rows, number, 20*x,20*y,20*z)


def bore(p, local, at, column=1, direction=(0,0,1)):
    assert dist(world(p, *(20*x for x in local)), [20*x for x in at]) < .001, (p, at)
    u = axis(p,column)
    assert abs(abs(sum(a*b for a,b in zip(u,direction))) - 1) < 1e-6, p


def halfway(a,b):
    return tuple((x+y)/2 for x,y in zip(a,b))


def scanner(rows):
    top, pick, pin, lens = scan()
    seat = part(rows,32316,7,-3,0)
    mate(seat,(0,0,40),1,part(rows,2780,9,-3.5,0),(10,0,0),0)
    # Only the two flanking lugs receive the horizontal shafts.
    assert max(world(seat,0,0,d)[0] for d in (-40,40)) == 180
    foot = part(rows,3737,*SCAN_BASE,0)
    upper = part(rows,3737,*top,0)
    shaft = part(rows,44294,*SCAN_AXIS,0)
    wheel = part(rows,32498,13,-7,-1)
    bevel = part(rows,6589,13,-4.6,0)
    mate(wheel,(0,0,20),2,shaft,(),0)
    mate(bevel,(0,0,-12),2,part(rows,4519,13,-4,0),(),0)
    assert axis(bevel,2) == (0,-1,0)
    # Offsets include the finite thickness of the toothed faces.
    assert wheel[2][2]-bevel[2][2] == -20
    assert bevel[2][1]-wheel[2][1] == 48
    assert abs(axis(bevel,0)[2]+sin(radians(15))) < 1e-6
    for z in (0,1):
        mate(part(rows,3713,13,-7,z),(),2,shaft,(20*z,0,0),0)
    for s in (-1,1):
        tower = part(rows,64178,13,-6,2*s)
        bore(tower,(-2,0,3),(*SCAN_BASE,2*s))
        bore(tower,(2,0,3),(15,-3,2*s))
        lug = part(rows,42003,10,-3,s)
        mate(lug,(0,20,0),2,foot,(s*20,0,0),0)
        mate(part(rows,42003,*SCAN_AXIS,2*s),(),2,shaft,(40*s,0,0),0)
        for dx in (0,4):
            x,y = halfway(SCAN_BASE,top)
            rocker = part(rows,41239,x+dx,y,s*4)
            bore(rocker,(0,0,-6),(11+dx,-3,4*s))
            bore(rocker,(0,0,6),(top[0]+dx,top[1],4*s))
            if dx:
                for px,py in [(15,-3),(top[0]+4,top[1])]:
                    bore(part(rows,32556,px,py,s*3),(s,0,0),(px,py,s*4),0)
            else:
                mate(rocker,(0,0,-120),1,foot,(80*s,0,0),0)
                mate(rocker,(0,0,120),1,upper,(80*s,0,0),0)
                bore(rocker,(0,0,-3),(*pick,4*s))
        hub = part(rows,32184,*halfway(SCAN_AXIS,pin),3*s)
        bore(hub,(0,-1,0),(*SCAN_AXIS,3*s),0)
        bore(hub,(0,1,0),(*pin,3*s),0)
        rod = part(rows,32316,*point(pick,2,angle(pick,pin)),5*s)
        mate(rod,(0,0,-40),1,part(rows,3673,*pick,4.5*s),(10*s,0,0),0)
        mate(rod,(0,0,20),1,part(rows,4519,*pin,4*s),(20*s,0,0),0)
        elbow = part(rows,32009,top[0],top[1]-3,s)
        bore(elbow,(0,0,-8),(lens[0]+2,top[1]-3,s))
    sensor = part(rows,95650,lens[0]+2,top[1]-3,0)
    bore(sensor,(0,-2,-3.5),(*lens,0),2,(0,1,0))
    mate(sensor,(),0,part(rows,4519,lens[0]+2,top[1]-3,0),(),0)
    path = []
    for i in range(161):
        t = SCAN_PARK+(SCAN_CENTRE-SCAN_PARK)*i/160
        u,p,q,l = scan(t)
        for value,target in [(dist(SCAN_BASE,u),12),(dist((15,-3),(u[0]+4,u[1])),12),
                             (dist(SCAN_BASE,p),3),(dist(p,q),3),(dist(SCAN_AXIS,q),2)]:
            assert abs(value-target) < 1e-8
        path.append((angle(SCAN_AXIS,q),l[0],CUBE_TOP-l[1]))
    assert all(b[0]>a[0] and b[1]<a[1] for a,b in zip(path,path[1:]))
    assert path[0][1] > 5.8 and abs(path[-1][1])<1e-8
    assert min(v[2] for v in path) > .9
    print(f"C: 161 poses, parked X {path[0][1]:.3f}, centre gap {path[-1][2]*8:.2f} mm")


def tray(rows):
    centre = part(rows,32498,0,-3,0)
    mate(centre,(),2,part(rows,3707,0,-1.5,0),(-30,0,0),0)
    for s in (-1,1):
        gear = part(rows,32270,3*s,-3,0)
        assert abs(axis(gear,0)[2]+sin(radians(15))) < 1e-6
        assert dist(centre[2],gear[2]) == 2.5*(36+12)/2
        mate(gear,(),2,part(rows,3706,3*s,-.5,0),(-50,0,0),0)
        bar = part(rows,44294,s,-5,0)
        mate(bar,(),0,part(rows,6536,s,-5,0),(),0)
        for x in (2*s,3*s):
            # Vertical pins lock the slat and side brackets to the hub.
            hub = part(rows,32184,x,-4,0)
            anchor = part(rows,6536,s,-5,0) if abs(x)==2 else part(rows,32184,x,-5,0)
            pin = part(rows,2780,x,-4.5,0)
            mate(hub,(),2,pin,(10,0,0),0)
            mate(anchor,(0,20 if abs(x)==2 else 0,0),2,pin,(-10,0,0),0)
        for t in (-1,1):
            for z,n in ((1,32316),(2,32524),(3,32524)):
                mate(part(rows,n,0,-5,z*t),(0,0,s*20),1,bar,(z*t*20,0,0),0)
            end = part(rows,42003,2*t,-6,4*s)
            mate(end,(0,-20,0),0,part(rows,44294,0,-7,4*s),(40*t,0,0),0)
            end_pin = part(rows,2780,2*t,-5,3.5*s)
            mate(end,(0,20,0),2,end_pin,(10*s,0,0),0)
            mate(part(rows,32524,0,-5,3*s),(0,0,40*t),1,end_pin,(-10*s,0,0),0)
            side = part(rows,42003,4*s,-6,t)
            mate(side,(0,-20,0),0,part(rows,32073,4*s,-7,0),(20*t,0,0),0)
            end_axle = part(rows,32062,3.5*s,-5,t)
            mate(side,(0,20,0),2,end_axle,(10*s,0,0),0)
            mate(part(rows,32184,3*s,-5,0),(0,-20*t,0),0,end_axle,(-10*s,0,0),0)
    print("B: 60 LDU pitch centres, slats and eight rail feet seated")


def fork(rows):
    tail,drive,tip,pick,follow = fork_points()
    for s in (-1,1):
        base = part(rows,32524,-13,-5,s)
        mate(base,(0,0,-60),1,part(rows,3708,*PIVOT,0),(20*s,0,0),0)
        mate(base,(0,0,60),1,part(rows,44294,*RETURN,0),(20*s,0,0),0)
        for pivot,link in ((HUB,drive),(RETURN,follow)):
            crank = part(rows,32184,*halfway(pivot,link),3*s)
            bore(crank,(0,-1,0),(*pivot,3*s),0)
            bore(crank,(0,1,0),(*link,3*s),0)
        rod = part(rows,32524,*point(drive,2,angle(drive,tail)),4*s)
        bore(rod,(0,0,-2),(*drive,4*s))
        bore(rod,(0,0,3),(*tail,4*s))
        arm = part(rows,32525,*point(PIVOT,1,PARK),5*s)
        bore(arm,(0,0,-4),(*tail,5*s))
        bore(arm,(0,0,-1),(*PIVOT,5*s))
        ret = part(rows,32524,*halfway(pick,follow),s*2)
        bore(ret,(0,0,-3),(*pick,2*s))
        bore(ret,(0,0,3),(*follow,2*s))
        rail = part(rows,32278,*pick,3*s)
        elbow = part(rows,32526,*point(tip,1,PARK+90),s*4)
        for x in (14,16):
            bore(elbow,(16-x,0,4),(*point(PIVOT,x,PARK),4*s))
            bore(rail,(0,0,x-9),(*point(PIVOT,x,PARK),3*s))
        mate(elbow,(0,0,20),1,part(rows,3737,*tip,0),(80*s,0,0),0)

    # Stop at the first nominal contact of the 8 mm pressure sleeve.
    lo,hi = PARK,-40
    for _ in range(45):
        mid = (lo+hi)/2
        if fork_points(mid)[2][1]+.5 < CUBE_TOP:
            lo = mid
        else:
            hi = mid
    assert -41 < lo < -40 and abs(fork_points(lo)[2][1]+.5-CUBE_TOP)<1e-8
    last = 0
    for i in range(161):
        a,b,roller,c,d = fork_points(PARK+(lo-PARK)*i/160)
        for value,target in ((dist(HUB,b),2),(dist(b,a),5),(dist(a,PIVOT),3),
                             (dist(PIVOT,c),9),(dist(c,d),6),(dist(d,RETURN),2)):
            assert abs(value-target)<1e-8
        assert angle(HUB,b)>last and roller[1]+.5 <= CUBE_TOP+1e-8
        last = angle(HUB,b)
    print(f"A: 161 poses, sleeve contact at {lo:.3f} degrees, X {roller[0]:.3f}")


if __name__ == "__main__":
    for folder in (HERE, HERE/"45544"):
        rows = list(read(folder/"model.ldr"))
        print(folder.name, len(rows), "parts")
        scanner(rows)
        tray(rows)
        fork(rows)
