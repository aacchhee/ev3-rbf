"""Bound the yaw sweep of both front wheels against the stationary CAD.
Usage: python clearance.py path/to/ldraw-library.zip
Requires NumPy. Positive Y goes down. Cylinder dimensions include tyre and rim.
"""
from pathlib import Path
from math import radians,cos,sin,hypot
import sys
import numpy as np
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parents[1]))
from connections import Library,model,placed
lib=Library(Path(sys.argv[1]))
rows=model(lib,folder/'model.ldr')
centres=sorted([tuple(mat[:3,3]) for _,pid,mat in rows if pid=='41897.dat'],key=lambda v:v[2])
assert len(centres)==4
assert all(abs(y)<.01 for x,y,z in centres)
nose=max(z for x,y,z in centres)
pivot=nose-20
assert {x for x,y,z in centres if z==nose}=={-90,90}
shaft=next(mat for _,pid,mat in rows if pid=='3708.dat' and mat[2,3]==nose)
assert abs(shaft[0,0])==1 and abs(shaft[0,3])<.01
# Restrict to the stationary build before the three black bearing blocks.
cut=next(i for i,(_,pid,mat) in enumerate(rows) if pid=='32184.dat' and mat[2,3]==nose)
fixed=rows[:cut]+rows[-1:]
tire=lib.triangles('41897.dat').reshape(-1,3)
radius=float(np.linalg.norm(tire[:,:2],axis=1).max())
half=float(np.abs(tire[:,2]).max())
assert 69.9<radius<70.1 and 34.9<half<35.1
# Transform each triangle into the inverse pose. The distance to each
# triangle's box bounds separation from the actual triangle from below.
def bounds(tris,angle,d):
    a=radians(angle)
    m=np.array([[cos(a),0,sin(a)],[0,1,0],[-sin(a),0,cos(a)]])
    v=tris@m-np.array([90*d,0,20])
    low=v.min(1)
    high=v.max(1)
    dx,dy,dz=np.maximum(0,np.maximum(low,-high)).T
    return np.hypot(np.maximum(0,dx-half),np.maximum(0,np.hypot(dy,dz)-radius)).min()
worst=(1e6,None,None)
for n,(_,pid,matrix) in enumerate(fixed,1):
    t=placed(lib.triangles(pid),matrix)-[0,0,pivot]
    near=t[(t[:,:,1].max(1)>-85)&(t[:,:,2].max(1)>-110)&(t[:,:,2].min(1)<150)]
    if not len(near):continue
    for deg in range(-12,13):
        for d in (-1,1):
            val=float(bounds(near,deg,d))
            if val<worst[0]:worst=(val,(n,pid),deg)
# Clipping planes are also separated from the tested cylinders by at least
# 14 LDU on Y and 29 LDU on Z. A 0.5-degree move is below 1.4 LDU.
bound=min(worst[0],14)-hypot(130,91)*radians(.5)
print('Pivot',pivot,'wheelbase',nose,'LDU. Swept both full cylinders from -12 to 12 deg.')
print('Closest sample',worst,'conservative continuous lower bound',round(bound,3),'LDU')
print('Excludes compliance, cables, tyre scrub, loading and internal gear contact.')
assert bound>0

# Fully count the sleeve extending beyond the axle bore.
rim=lib.triangles('56908.dat').reshape(-1,3)
hub=rim[np.linalg.norm(rim[:,:2],axis=1)<9]
assert np.allclose([hub[:,2].min(),hub[:,2].max()],[-20,20])
for x,y,z in centres:
    d=1 if x>0 else -1
    lip=abs(x)+20
    faces=[d*m[0,3]-(10 if k=='3713.dat' else 5) for _,k,m in rows if k in ('3713.dat','32123b.dat') and m[1,3]==y and m[2,3]==z and d*m[0,3]>abs(x)]
    assert len(faces)==1 and abs(faces[0]-lip)<.01,(x,z,faces,lip)
    print('Outer retainer touches sleeve at',d*lip,'station',z)
