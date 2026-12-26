"""Exercise the motor key, four-bar and captured sensor yoke at 3-degree intervals."""
from math import sin, radians
from assemble import ROOT, O, X, Y, Z, U, turn, build
from tracked_fit import same, parallel, check_crank, sweep


def hinge(p,n,a,b):
    # Two adjacent beams and two retaining half-bushes on the same 3L.
    same(b,a+X)
    for h in (a,b):
        p.seat(n,4519,3,h,X)
    for i,stop in enumerate((a-.75*X,b+.75*X)):
        p.bush(n+i+1,stop)
        p.seat(n,4519,3,stop,X,.5)


def check(p,a):
    up = turn(U,Z,a)
    check_crank(p,191,O-X,40490,O-2*X,4,up)
    drive,_,axis,d = p.part(192,40490)
    follower,_,bore,f = p.part(196,40490)
    cross,_,lower,z = p.part(190,40490)
    bridge,_,upper,t = p.part(200,32316)
    for line in (axis,bore,lower,upper):
        parallel(line,X)
    same(f,d)
    same(t,z)
    same(follower-drive,4*Z)
    hinge(p,197,follower-4*f,cross+4*z)
    H = bridge-2*t
    hinge(p,201,H,drive+4*d)
    hinge(p,204,H+4*t,follower+4*f)
    if abs(H.z-8*sin(radians(a)))>1e-5 or abs(up.y)*4 < 3.80:
        raise ValueError(('linkage travel or spacing',a))

    base,short,bore,long = p.part(207,32140)
    for i in (1,2):
        p.seat(207+i,2780,2,H+i*t,upper)
        p.seat(207+i,2780,2,base+3*long+(i-1)*short,bore)
    C,x,y,z = p.part(210,48989)
    for n,pid,i in ((211,43093,-1),(212,2780,1)):
        p.seat(n,pid,2,C+i*y,x)
        p.seat(n,pid,2,base+(i+1)*long,bore)
    # The round end of 43093 faces the grey block. The axle faces the L.
    centre,axis,*_ = p.part(211,43093)
    same(centre-.5*axis,C-y)
    same(centre+.5*axis,base)

    ir,sensor,_,look = p.part(213,95654)
    same(look,X)
    same(ir,C-3*X+U)
    for i,side in enumerate((-1,1)):
        corner,short,bore,long = p.part(214+i,32526)
        for j in (-1,1):
            same(corner+4*long+(j+1)*short,C+j*y+side*z)
            parallel(bore,z)
        for j,pid in enumerate((6558,32073,6558)):
            n = (216,218,217)[j]
            length = (3,5,3)[j]
            p.seat(n,pid,length,corner+j*long,bore)
            p.seat(n,pid,length,ir+(j-1)*X,sensor)
        root,_,socket,direction = p.part(219+i,41669)
        same(root,ir+side*2*Z)
        same(direction,U)
        p.seat(218,32073,5,root,socket)


if __name__=='__main__':
    sweep(ROOT,build,21,150,range(-18,19,3),check)
