"""Seat and stock tests for the two 31313 front attachments. Positions in pitches."""
from pathlib import Path
from math import dist, hypot
from tempfile import TemporaryDirectory
import sys

from tracked_variant import BASE, MOTOR, BAR, quantities
from home_steps import Vec, X, Y, Z
from check_lego import check_samples, check_sleeves
from render import stages


def same(a, b):
    if dist(a,b) > 1e-5:
        raise ValueError(('position mismatch', a, b))


def parallel(a,b):
    if hypot(*a.cross(b)) > 1e-5:
        raise ValueError(('not parallel',a,b))


class Pose:
    def __init__(self, path):
        self.groups = stages(path)
        self.rows = [r for _,rows in self.groups for r in rows]

    def part(self,n,pid):
        code,colour,pos,rotation = self.rows[n-1]
        if code != str(pid):
            raise ValueError(('placement changed',n,pid,code))
        return (Vec(*pos)*.05, *(Vec(*rotation[c::3]) for c in range(3)))

    def seat(self,n,pid,length,hole,bore,depth=1):
        centre,axis,*_ = self.part(n,pid)
        parallel(axis,bore)
        parallel(hole-centre,axis)
        if dist(centre,hole) > (length-depth)*.5+1e-5:
            raise ValueError(('insufficient engagement',n,pid,centre,hole))

    def bush(self,n,where,line=X,half=True):
        p,_,_,d = self.part(n,'32123b' if half else '3713')
        same(p,where)
        parallel(line,d)


def check_base(p,last):
    sections=stages(BASE)
    for n in range(last):
        stock = [[('95646' if pid=='95646c01' else pid),*data] for pid,*data in sections[n][1]]
        if p.groups[n][1] != stock:
            raise ValueError(('changed chassis geometry',n+1))
    brick,wide,down,long = p.part(28,95646)
    for i,x,z in ((21,-6,2),(22,-6,-2),(23,6,2),(24,6,-2)):
        # Four exposed EV3 holes on the bottom of the AA housing.
        p.seat(i,2780,2,brick+4*down+x*long-z*wide,down)
        p.seat(i,2780,2,x*X+z*Z,Y)
    for start,side,motor in ((5,-1,27),(10,1,18)):
        rows = [r for _,rs in p.groups[start-1:start+4] for r in rs]
        hub,axis,*_ = p.part(motor,95658)
        parallel(axis,Z)
        rims = [Vec(*v)*.05 for pid,c,v,m in rows if pid=='56145']
        centres = [Vec(*v)*.05 for pid,c,v,m in rows if pid=='53992k02']
        if abs(dist(*rims)-12)>1e-6:
            raise ValueError('Track wheel spacing')
        for centre in rims:
            if sum(dist(centre,a)<1e-6 for a in centres)!=6:
                raise ValueError(('belt arcs',centre))
        same(rims[0],hub+side*4*Z)
        # The 8L stop axle must traverse the drive rim and enter the rotor.
        pos,vec = next((Vec(*v)*.05,Vec(*m[::3])) for pid,c,v,m in rows if pid=='55013')
        parallel(vec,Z)
        parallel(hub-pos,Z)
        if dist(hub,pos)>3 or dist(rims[0],pos)>2.75:
            raise ValueError('drive axle engagement')
    for n in (1,2):
        # Seat both 2L locks over the pins left exposed on the motor mount.
        centre,bore,normal,along = p.part(185+n+(12 if last==23 else 0),74695)
        for j,k in enumerate(((161,155),(162,156))[n-1]):
            p.seat(k,2780,2,centre+j*along,normal)
    # Local +X of 6587 is the stud. Fit the red bushes before insertion.
    for shaft,bush,side in ((182,183,-1),(185,184,1)):
        centre,d,*_ = p.part(shaft,6587)
        same(d,side*Z)
        p.bush(bush,centre+.9*d,Z,half=False)
    motor,_,_,axis = p.part(149,99455)
    same(motor,MOTOR)
    same(axis,X)
    end = 202 if last==23 else 190
    bar,_,bore,direction = p.part(end,40490)
    same(bar,BAR)
    for offset in (-1,1):
        pin = end-2 if offset==-1 else end-1
        p.seat(pin,2780,2,bar+offset*direction,bore)
        p.seat(pin,2780,2,motor+.5*X+offset*Z,axis)


def check_crank(p,first,arm,arm_id,crank,driver,angle):
    """Check the cross-shaped drive key and offset drive dog separately."""
    origin,x,key,_ = p.part(first,32184)
    rail,_,bore,d = p.part(first+1,arm_id)
    same(d,angle)
    same(origin,crank+angle)
    same(rail,arm+driver*angle)
    for point,axis in ((MOTOR+.5*X,X),(BAR,X),(origin-key,x),(rail-driver*d,bore),(BAR-3*X,X)):
        p.seat(first+3,32073,5,point,axis)
    p.bush(first+4,BAR-3*X,half=False)
    for point,axis in ((origin+key,x),(rail-(driver-2)*d,bore)):
        p.seat(first+2,32062,2,point,axis)
    for n,pid in ((first+3,32073),(first+2,32062)):
        _,_,index,_ = p.part(n,pid)
        same(index,key)


def sweep(folder,build,last,count,angles,check):
    """Re-export each requested pose. Optional strict checks include the full chassis."""
    checked=Pose(folder/'model.ldr')
    check_base(checked,last)
    if quantities(checked.rows).total()!=count:
        raise ValueError('Unexpected total physical pieces')
    if (folder/'model.ldr').read_text(encoding='utf-8').splitlines()!=build().rows:
        raise ValueError('Regenerate model.ldr')
    strict = '--sweep-library' in sys.argv
    if strict:
        sys.path.insert(0,str(folder.parents[1]))
        from connections import Library, issues, model
        library=Library(Path(sys.argv[sys.argv.index('--sweep-library')+1]))
    with TemporaryDirectory() as temp:
        path = Path(temp)/'model.ldr'
        for j,a in enumerate(angles):
            path.write_text('\n'.join(build(a).rows)+'\n',encoding='utf8')
            p = Pose(path)
            check(p,a)
            samples,contacts,hits=check_samples(p.rows)
            if hits or contacts:
                raise ValueError(('shaft collision',a,hits,contacts))
            check_sleeves(p.rows)
            if strict and j in (0,len(angles)//2,len(angles)-1):
                faults=list(issues(library,model(library,path)))
                if faults:
                    raise ValueError((a,faults))
    print(folder.name,len(checked.rows),'placements,',count,'physical pieces,',
          len(angles),'poses,',samples,'shaft samples per pose.')
