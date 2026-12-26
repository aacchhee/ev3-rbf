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
                # Clock 2.0 only. Preserve the assembled angle. MPD line 336 is
                # 1 LDU above the common bore on lines 295, 296, 300 and 306.
                if n==336 and p=='model_getriebe_vorne_extra1.ldr':
                    assert abs(m[1,3]+101)<.001
                    m=m.copy()
                    m[1,3]+=1

                if p.endswith('.dat'):
                    packet.append([p[:-4],c,serial(t@m),n])
                else:
                    if packet:
                        result.append([key,i,inst,packet]); packet=[]
                    expand(p,t@m,c,ancestors+[key],inst+[n])
            if packet: result.append([key,i,inst,packet])
    expand(next(iter(chunks)),np.eye(4),16,[],[])
    common_bore(result)
    return result, []

def common_bore(groups):
    # PDF pp. 13, 14 and 29. Keep all keyed parts at the phase of the
    # author's 7L axle and 24T gear. The bearing holes establish the axis.
    pieces=[p for _,_,_,g in groups for p in g]
    assert [pieces[i-1][0] for i in [36,37,38,39,40,83]]==[
        '44294','6590','3648b','6590','6590','32269']
    axle=matrix(pieces[35][2])
    angle=math.atan2(axle[1,1],axle[0,1])
    c,s=math.cos(angle),math.sin(angle)
    basis=np.array([[c,-s,0],[s,c,0],[0,0,1.]])
    def seat(index,z,local):
        part=pieces[index-1]
        pose=matrix(part[2])
        centre=np.array([-20.,-130.,z])
        assert np.linalg.norm(pose[:3,3]-centre)<.73
        pose[:3,3]=centre
        pose[:3,:3]=basis@np.array(local)
        part[2]=serial(pose)
    seat(36,-30,[[0,1,0],[0,0,1],[1,0,0]])
    seat(37,10,[[-1,0,0],[0,-1,0],[0,0,1]])
    seat(38,30,[[0,1,0],[1,0,0],[0,0,-1]])
    for index,z in [(39,-30),(40,-50)]:
        seat(index,z,[[0,-1,0],[-1,0,0],[0,0,-1]])
    seat(83,-90,[[0,-1,0],[1,0,0],[0,0,1]])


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
    return result,cables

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