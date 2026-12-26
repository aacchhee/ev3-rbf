"""Insertion and static checks for the optional 12:12 fork drive. Supply the LDraw ZIP."""
import math
from pathlib import Path
import sys

import numpy as np

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1]))
from connections import Library, model, placed


def rot(axis,angle):
    c,s=math.cos(math.radians(angle)),math.sin(math.radians(angle))
    a,b=(axis+1)%3,(axis+2)%3
    r=np.eye(3);r[a,a]=r[b,b]=c;r[a,b]=-s;r[b,a]=s
    return r
def turn(pts,orig,axis,angle):return (pts-orig)@rot(axis,angle).T+orig
def hits(ta,tb,eps=1e-5):
    """Locate proper edge/triangle crossings only, omitting coplanar or tangential contact."""
    amin,amax,bmin,bmax=ta.min(axis=1),ta.max(axis=1),tb.min(axis=1),tb.max(axis=1)
    pairs=[]
    for i in range(0,len(ta),96):
        test=np.ones((len(amin[i:i+96]),len(bmin)),bool)
        for k in range(3):test &= (amax[i:i+96,k,None] > bmin[:,k]+eps) & (amin[i:i+96,k,None] < bmax[:,k]-eps)
        a,b=np.nonzero(test)
        if len(a):pairs.append(np.column_stack((a+i,b)))
    if not pairs:return np.empty((0,3))
    a,b=np.concatenate(pairs).T
    crossings=[]
    for A,B in [(ta[a],tb[b]),(tb[b],ta[a])]:
        v0=B[:,0];e1=B[:,1]-v0;e2=B[:,2]-v0
        for k in range(3):
            p=A[:,k];vec=A[:,(k+1)%3]-p
            h=np.cross(vec,e2);det=np.einsum('ij,ij->i',h,e1)
            f=1/np.where(abs(det)>eps,det,np.nan)
            r=p-v0; q=np.cross(r,e1)
            u=f*np.einsum('ij,ij->i',r,h);v=f*np.einsum('ij,ij->i',vec,q);t=f*np.einsum('ij,ij->i',e2,q)
            good=(u>eps)&(v>eps)&(u+v<1-eps)&(t>eps)&(t<1-eps)
            crossings.append(p[good]+t[good,None]*vec[good])
    return np.concatenate(crossings)


def main():
    library = Library(Path(sys.argv[1]))
    rows = [None] + model(library, here / 'model.ldr')

    def triangles(index):
        _, name, matrix = rows[index]
        return placed(library.triangles(name), matrix)

    # The stop flanges must meet the face, never enter the cross holes.
    for pin, seat, face in [(13, 1, 30), (38, 26, 30), (17, 15, 90), (42, 40, 90)]:
        shoulder = 78 if face == 30 else 38
        assert abs(rows[pin][2][0, 3]) - shoulder == face
        assert not len(hits(triangles(pin), triangles(seat))), pin
    for axle, rim, tyre, pointer in [(13, 81, 82, 83), (38, 87, 88, 89)]:
        tip = triangles(pointer)
        assert np.isclose(abs(triangles(axle)[:, :, 0]).max() - abs(tip[:, :, 0]).min(), 8.5)
        assert not len(hits(triangles(rim), tip)) and not len(hits(triangles(tyre), tip))
    print("Both pointers clear the tyres and rims. All four stop flanges seat outside the bores.")

    assert rows[96][1] == rows[113][1] == '32270.dat'
    motor, fork = triangles(96), triangles(113)
    a, b = (rows[i][2][:3, 3] for i in (96, 113))
    assert np.allclose(a, [0, -80, 140]) and np.allclose(b, [-20, -80, 160])
    # Sample the approach to the motor gear from the open side before fitting the second cheek.
    assembly = np.concatenate((triangles(112), fork))
    for dx in range(100, -1, -1):
        assert not len(hits(motor, assembly - [dx, 0, 0])), dx
    print("No proper tooth or shaft crossings with the motor gear at 101 insertion samples.")
    # Positive control: teeth in place of gaps.
    wrong = len(hits(turn(motor, a, 2, 15), fork))
    assert wrong, "A half-pitch timing error should collide"
    print("Half-pitch error, crossings:", wrong)
    # Report all nonzero results, including small facet crossings away from the displayed pose.
    # This diagnostic does not establish continuous clearance.
    samples = {t: len(hits(turn(motor, a, 2, -t), turn(fork, b, 0, t))) for t in range(31)}
    assert samples[0] == samples[30] == 0
    print("Off-pose crossings by degree:", {t: n for t, n in samples.items() if n})


if __name__ == "__main__":
    main()
