"""Rebuild a flat editable LDraw model and source-linked placement ledger.

Use Python 3.11+, NumPy, the stated CAD source, the official library ZIP and
the project-pinned ldraw.xml for LXF. No author artwork, programs or meshes are copied.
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
    return result, []

def lxf(path,ldmap):
    if sha256(ldmap.read_bytes()).hexdigest()!='3c7f9113d8fb50705be52784a38a799516c3c8d3209dbdf1cd7dea3f3e422753':
        raise ValueError('ldraw.xml revision')
    t={r.get('ldraw')[:-4]:np.array([float(r.get(k)) for k in 'tx ty tz ax ay az angle'.split()]) for r in ET.parse(ldmap).iter('Transformation')}
    x=ET.fromstring(ZipFile(path).read('IMAGE100.LXFML'))
    result=[]; cables=[]; parts={}; used=set()
    F=np.diag([1.,-1.,-1.])
    colors={1:15,5:19,21:4,23:1,24:14,26:0,40:47,138:28,194:71,199:72,315:80}
    for b in x.findall('.//Brick'):
        name=b.get('designID')
        bb=list(b.findall('Part'))
        if name in ('11145','11146'):
            cables.append({'part':name,'ends':{a.get('refID'):a.find('Bone').get('transformation') for a in bb}})
            continue
        q=bb[0]; ref=int(q.get('refID'))
        pid={'32123':'32123a'}.get(name,name)
        tid={'95658':'99550c01','99455':'99535c01','95648':'99385c01'}.get(pid,pid)
        d=t[tid]
        a=np.array([float(n) for n in q.find('Bone').get('transformation').split(',')])
        v=d[3:6]
        cross=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]])
        R=np.eye(3) + math.sin(d[6])*cross + (1-math.cos(d[6]))*cross@cross
        M=a[:9].reshape(3,3).T@R.T
        A=np.eye(4)
        A[:3,:3]=F@M@F
        A[:3,3]=25*F@(a[9:]-M@d[:3])
        col=colors[int(q.get('materials').split(',')[0])]
        parts[ref]=[pid,col,serial(A),ref]
    index=0
    def step(node):
        nonlocal index
        for child in node.findall('Step'): step(child)
        index+=1
        refs=[int(r.get('partRef')) for r in node.findall('PartRef')]
        packet=[parts[k] for k in refs if k in parts]
        for cable in cables:
            for end in cable['ends']:
                if int(end) in refs:
                    cable.setdefault('pdf',{})[end]=index+1
        for r in packet:
            assert r[3] not in used
            used.add(r[3])
        if packet: result.append([node.get('name'),index,[],packet])
    for node in x.find('.//BuildingInstruction').findall('Step'): step(node)
    if len(used)!=len(parts): raise ValueError((len(used),len(parts)))
    return seat_legs(result),cables

def seat_legs(groups):
    # Designer's Rudolpf.lxf. Resolve the two hinged triangles without
    # stretching either 9L brace. The lower assembly remains rigid.
    parts=[part for _,_,_,batch in groups for part in batch]
    assert len(parts)==223
    def get(i):return matrix(parts[i-1][2])
    def yaw(i,origin,angle):
        c,s=math.cos(angle),math.sin(angle)
        Q=np.eye(4)
        Q[1:3,1:3]=[[c,-s],[s,c]]
        Q[:3,3]=origin-Q[:3,:3]@origin
        parts[i-1][2]=serial(Q@get(i))
    for upper,brace,pivot,pin,chain in [
            (192,193,222,210,[206,207,208,209,210,211,212,216,220]),
            (195,194,223,213,[201,202,203,204,205,213,214,215,217,221])]:
        assert [parts[i-1][0] for i in (upper,brace,pivot,pin)]==['6558','40490','32054','2780']
        A=get(upper)[:3,3]
        B=get(pivot)[:3,3]
        C=get(pin)[:3,3]
        u=(A-B)[1:]
        base=np.linalg.norm(u)
        u/=base
        v=np.array([u[1],-u[0]])
        arm=np.linalg.norm((C-B)[1:])
        along=(base**2+arm**2-160**2)/(2*base)
        target=B[1:]+u*along+v*math.sqrt(arm**2-along**2)
        def angle(d):return math.atan2(d[1],d[0])
        alpha=angle(target-B[1:])-angle((C-B)[1:])
        beta=angle(target-A[1:])-angle(get(brace)[1:3,2])
        assert 0<alpha<.020 and abs(beta)<.01
        if upper==192:
            # The head attaches directly to the upper holes of these two
            # motor cases. Rotate the head and both motor assemblies together.
            for k in [*range(2,112),*range(201,218),220,221]:yaw(k,B,alpha)
        yaw(brace,A,beta)
        # Retain the source's cable-end records. Flexible cable paths are
        # not included. Rigid placements alone change in this adjusted pose.
    # The 11L sensor rails span the 8 by 6 stud triangle between
    # the upright and the frame. Match both rails and both sensor bores
    # exactly to those centres instead of the rounded LXF hinge angles.
    for i,x in [(169,100),(170,140)]:
        t=get(i)
        t[:3,:3]=[[0,-1,0],[-.6,0,-.8],[.8,0,-.6]]
        t[:3,3]=[x,-170,50]
        parts[i-1][2]=serial(t)
    for i in [171,172,173]:
        t=get(i)
        if i==171:t[:3,:3]=[[1,0,0],[0,-.6,-.8],[0,.8,-.6]]
        if i==173:t[:3,:3]=[[1,0,0],[0,.6,.8],[0,-.8,.6]]
        t[:3,3]=[120,-186,38] if i==172 else [120,-202,26]
        parts[i-1][2]=serial(t)
    # The LXF fork carries four 3L pins with collars inside the grey
    # frame. Turn each about its own centre so it can be fed from
    # outside through the frame, before fitting the two outer rails.
    for i in [186,189,192,195]:
        assert parts[i-1][0]=='6558'
        flip=np.diag([-1.,1.,-1.,1.])
        parts[i-1][2]=serial(get(i)@flip)
    return groups

def save(out,meta,groups,cables):
    out.mkdir(parents=True,exist_ok=True)
    lines=['0 '+meta['title'],'0 Name: model.ldr','0 Author: EV3 Robots and More / Brick Studio adaptation',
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
    return lxf(path,ldmap) if path.suffix.lower()=='.lxf' else mpd(path)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('original',type=Path)
    ap.add_argument('output',type=Path)
    ap.add_argument('--ldmap',type=Path)
    args=ap.parse_args()
    meta=json.loads(Path(__file__).with_name('geometry.json').read_text('utf8'))['meta']
    if sha256(args.original.read_bytes()).hexdigest()!=meta['hash']:raise ValueError('source revision')
    save(args.output,meta,*source(args.original,args.ldmap))