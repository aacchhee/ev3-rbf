"""Rebuild a flat editable LDraw model and source-linked placement ledger.

Use Python 3.11+, NumPy and the original MPD. No author artwork, programs
or meshes are copied.
"""
from pathlib import Path
from collections import Counter, defaultdict
from hashlib import sha256
from zipfile import ZipFile
import argparse, re, math, json, sys
import xml.etree.ElementTree as ET
import numpy as np

def matrix(fields):
    a=np.array(fields,dtype=float)
    m=np.eye(4)
    m[:3,3]=a[:3]
    m[:3,:3]=a[3:].reshape(3,3)
    return m

def serial(t):
    return [float(v) for v in np.r_[t[:3,3],t[:3,:3].reshape(-1)].round(7)]

def candy_fit(groups,trace=False):
    # Numbers refer to the original 312 rigid pieces in MPD order.
    source=[part for _,_,_,rows in groups for part in rows]
    assert len(source)==312
    def mat(k): return matrix(source[k-1][2])
    def pos(k): return mat(k)[:3,3]
    def turn(k,pivot,angle):
        a,b=math.cos(angle),math.sin(angle)
        R=np.array([[a,-b,0],[b,a,0],[0,0,1.]])
        t=mat(k)
        t[:3,:3]=R@t[:3,:3]
        t[:3,3]=pivot+R@(t[:3,3]-pivot)
        source[k-1][2]=serial(t)
    # Seat the connector pin along the common cross-bore of the two
    # 87082 links at PDF 8. The links retain their original stem axes.
    u=pos(23)-pos(25)
    assert abs(np.linalg.norm(u)-20)<.001
    u/=np.linalg.norm(u)
    for k in (23,25):
        t=mat(k)
        w=np.cross(t[:3,0],u); w/=np.linalg.norm(w)
        t[:3,:3]=np.column_stack([t[:3,0],np.cross(w,t[:3,0]),w])
        source[k-1][2]=serial(t)
    t=mat(24); n=np.cross(u,t[:3,1]); n/=np.linalg.norm(n)
    t[:3,:3]=np.column_stack([u,np.cross(n,u),n])
    t[:3,3]=(pos(23)+pos(25))/2
    source[23][2]=serial(t)
    # Two 3-part end stops can slide along the transverse 8L axles.
    # Seat them on the long support axles, without stretching.
    for start,lengthwise,transverse in ((231,182,229),(240,205,238)):
        a=mat(lengthwise); b=mat(transverse)
        ab=np.column_stack([b[:3,0],a[:3,0]])
        ds=np.linalg.lstsq(ab,a[:3,3]-pos(start),rcond=None)[0][0]
        assert abs(ds)<1.1
        if trace:print('slide',start,ds)
        for k in range(start,start+3):
            t=mat(k);t[:3,3]+=b[:3,0]*ds
            source[k-1][2]=serial(t)
    # Centre the release links on both pairs of spherical pins.
    def ball(k):
        t=mat(k)
        return t[:3,3]-10*t[:3,0]
    for pivot,arm,fixed,pin,rod in ((251,252,151,253,254),(250,255,152,256,257)):
        p=pos(pivot);a=ball(fixed);b=ball(pin)
        offset=a[:2]-p[:2]; u=b[:2]-p[:2]
        d=np.linalg.norm(offset)
        r=np.linalg.norm(u)
        w=math.sqrt(100.**2-(a[2]-b[2])**2)
        theta=math.acos((r*r+d*d-w*w)/(2*r*d))
        base=math.atan2(offset[1],offset[0])-math.atan2(u[1],u[0])
        angle=min([base+theta,base-theta],key=abs)
        if trace:print('lever',arm,math.degrees(angle),r)
        assert abs(angle)<.03
        for k in (arm,pin):turn(k,p,angle)
        v=(ball(pin)-a)/100
        assert abs(np.linalg.norm(v)-1)<.00001
        t=mat(rod); n=t[:3,1]
        x=np.cross(n,v);x/=np.linalg.norm(x)
        t[:3,:3]=np.column_stack([x,np.cross(v,x),v]); t[:3,3]=a
        source[rod-1][2]=serial(t)
    # The LDraw shortcut joins the hub to the shell at an arbitrary zero.
    # Match its two opposite bores to the four pins fitted on PDF 46 and 50.
    body=source[25]
    assert body[0]=='95658'
    t=mat(26)
    v=t[:3,:3].T@(pos(120)-pos(121))
    angle=math.atan2(v[2],v[1])
    assert abs(angle)<.1
    if trace:print('hub',math.degrees(angle))
    a,b=math.cos(angle),math.sin(angle)
    t[:3,:3]=t[:3,:3]@np.array([[1,0,0],[0,a,-b],[0,b,a]])
    body[0]='99550c01'
    for _,_,_,parts in groups:
        if body in parts:
            parts.insert(parts.index(body)+1,['99617c01',4,serial(t),body[3]])
            break
    # From here on use the one-based guide references after splitting
    # the factory motor. Keep each correction local to its mating parts.
    source[:]=[part for _,_,_,parts in groups for part in parts]
    assert len(source)==313
    def move(k,delta):
        t=mat(k)
        t[:3,3]+=delta
        source[k-1][2]=serial(t)
    def transverse(shaft,target):
        u=mat(shaft)[:3,0]
        d=target-pos(shaft)
        return d-u*(d@u)/(u@u)
    def angle_between(a,b):
        return math.atan2(a[0]*b[1]-a[1]*b[0],a[0]*b[0]+a[1]*b[1])
    # PDF 47–49. Slide the carriage along its guide until the two
    # pivots span the four intervals of the 5L link. Keep the crank fixed.
    u=mat(125)[:3,2].copy()
    u/=np.linalg.norm(u)
    d=pos(129)-pos(133)
    roots=np.roots([1,2*(d@u),d@d-80**2])
    assert np.isreal(roots).all()
    slide=min(roots,key=abs)*u
    assert np.linalg.norm(slide)<1
    for k in range(123,133):move(k,slide)
    v=mat(130)[:3,2]
    d=pos(129)-pos(133)
    angle=angle_between(v*np.sign(v@d),d)
    assert abs(angle)<.01 and abs(np.linalg.norm(d)-80)<.001
    turn(130,pos(129),angle)
    if trace:print('slider and link',slide,math.degrees(angle))
    # PDF 84–85. Share the residual between the two end holes in
    # the red block and the angled beam. The stop stays on the outside.
    inner=pos(170)-20*mat(170)[:3,1]
    outer=pos(212)+mat(212)[:3,:3]@np.array([48.,0.,96.])
    shift=transverse(226,(inner+outer)/2)
    assert np.linalg.norm(shift)<1
    move(226,shift)
    if trace:print('8L axle',shift)
    # PDF 96–98. Use the line through the three beam holes for each
    # entry axle. The corresponding red block travels with that axle.
    for axle,holes in ((263,(260,261,262)),(273,(269,270,271))):
        shift=transverse(axle,np.mean([pos(k) for k in holes],axis=0))
        assert np.linalg.norm(shift)<1
        for k in (axle,axle+1):move(k,shift)
        if trace:print('entry',axle,shift)
    # PDF 98–106. Swing the upright as a unit about its frame pin,
    # keeping both the position and key angle of the 9L base axle.
    pivot=pos(296)
    bore=pos(278)-20*mat(278)[:3,1]
    angle=angle_between(bore-pivot,pos(276)-pivot)
    assert abs(angle)<.01
    for k in range(277,307):
        if k!=296:turn(k,pivot,angle)
    # The studded axle enters both red blocks above the 9L axle.
    # Slide it and its elbow along their short connecting axle.
    shift=transverse(306,pos(277)+20*mat(277)[:3,1])
    assert np.linalg.norm(shift)<1
    for k in (305,306):move(k,shift)
    if trace:print('upright and sensor axle',math.degrees(angle),shift)
    return groups

def mpd(path):
    chunks={}
    for n,l in enumerate(path.read_text('latin1').splitlines(),1):
        f=l.strip().split()
        if not f: continue
        if f[:2]==['0','FILE']:
            key=' '.join(f[2:]).lower()
            if key in chunks: raise ValueError(('duplicate',key))
            chunks[key]=[]
            start=0
        elif f[0]=='1':
            if len(chunks[key])==start: chunks[key].append([]); start=-1
            chunks[key][-1].append((n, int(f[1]),matrix(f[2:14]),' '.join(f[14:]).lower()))
        elif f[:2] in (['0','STEP'],['0','ROTSTEP']):
            start=len(chunks[key])
    result=[]
    def expand(key,t,colour,ancestors,inst):
        if key in ancestors: raise ValueError('cycle')
        for i,step in enumerate(chunks[key],1):
            packet=[]
            for n,c,m,p in step:
                if c==16: c=colour
                if p.endswith('.dat'):
                    packet.append([p[:-4],c,serial(t@m),n])
                else:
                    if packet:
                        result.append([key,i,inst,packet]); packet=[]
                    expand(p,t@m,c,ancestors+[key],inst+[n])
            if packet: result.append([key,i,inst,packet])
    expand(next(iter(chunks)),np.eye(4),16,[],[])
    return candy_fit(result), []

def save(out,meta,groups,cables):
    out.mkdir(parents=True,exist_ok=True)
    lines=['0 '+meta['title'],'0 Name: model.ldr','0 Author: EV3 Robots and More / Brick Studio adaptation',
           '0 // Original design (c) 2017 EV3 Robots and More',
           '0 !LICENSE CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
           '0 // Source '+meta['project'],'0 // '+meta['source']+' SHA256 '+meta['hash'],
           '0 // Nested submodels expanded. Source placements and provenance in geometry.json.']
    if cables: lines.append('0 // Cable ends recorded in geometry.json. Flexible spans not routed in CAD.')
    for i,(module,n,inst,parts) in enumerate(groups,1):
        if i>1:lines.append('0 STEP')
        lines.append('0 // '+module+' '+str(n))
        for pid,c,pose,k in parts:
            lines.append(f'1 {c} '+' '.join(f'{a:.7f}'.rstrip('0').rstrip('.') if a else '0' for a in pose)+' '+pid+'.dat')
    (out/'model.ldr').write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')
    (out/'geometry.json').write_text(json.dumps(dict(meta=meta,steps=groups,cables=cables),ensure_ascii=False,indent=None,separators=(',',':'))+'\n',encoding='utf8',newline='\n')

def source(path,ldmap):
    return mpd(path)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('original',type=Path)
    ap.add_argument('output',type=Path)
    ap.add_argument('--ldmap',type=Path)
    args=ap.parse_args()
    meta=json.loads(Path(__file__).with_name('geometry.json').read_text('utf8'))['meta']
    if sha256(args.original.read_bytes()).hexdigest()!=meta['hash']:raise ValueError('source revision')
    save(args.output,meta,*source(args.original,args.ldmap))
