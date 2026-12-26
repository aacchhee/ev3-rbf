"""Render a model guide offline. Use render.py MODEL LIBRARY_ZIP CAD_DIRECTORY SCRATCH."""
from pathlib import Path as P
import hashlib, json, sys, subprocess, re
from collections import Counter
from zipfile import ZipFile
import numpy as np

def dumps(data):
    return json.dumps(data,ensure_ascii=False,separators=(',',':'),allow_nan=False)
def library(dest,lib,mesh,ids):
    z=ZipFile(lib)
    idx={s.lower():s for s in z.namelist()}
    refs={}; notices={}; names={}
    def visit(key):
        key=key.lower().replace('\\','/')
        if key in refs: return
        k=next(idx[pre+key] for pre in ['ldraw/parts/','ldraw/p/'] if pre+key in idx)
        data=z.read(k)
        lines=data.decode('utf8','replace').splitlines()
        notice=[s for s in lines if s.startswith(('0 Author:','0 !LICENSE ','0 !HISTORY '))]
        if not any('CC BY' in n for n in notice): raise ValueError(('missing part licence',key))
        notices[key]=[k,hashlib.sha256(data).hexdigest(),*notice]
        names[key[:-4]]=' '.join(lines[0][2:].split())
        refs[key]=[s for s in lines if s.startswith(('1 ','3 ','4 '))]
        for s in refs[key]:
            if s.startswith('1 '):visit(s.split()[-1])
    for k in sorted(ids):visit(k+'.dat')
    meta=dict(library='https://library.ldraw.org/library/updates/complete.zip',sha256=hashlib.sha256(lib.read_bytes()).hexdigest(),licenses=['https://creativecommons.org/licenses/by/2.0/','https://creativecommons.org/licenses/by/4.0/'],changes='Local mesh conversion and shaded renderings. No part meshes included.',parts=notices)
    (dest/'credits.json').write_text(dumps(meta)+'\n','utf8')
    mesh.write_text(dumps(refs),'utf8')
    return names

def group(d,src):
    g=d['steps']
    pages=json.loads(src.read_text('utf8'))
    items=[]; rows=[]
    spans={}
    for i,(m,n,inst,packet) in enumerate(g,1):
        start=len(rows)
        for part,c,pose,k in packet:
            rows.append([part,c,pose[:3],pose[3:]])
            items.append([inst,k,m,i])
        spans[i]=list(range(start,len(rows)))
    groups=[]
    for r in pages:
        scope=r['inst']; add=[j for i in r['steps'] for j in spans[i]]
        joins=[i for i,(where,*_) in enumerate(items) if any(where[:len(a)]==a for a in r['attach']) and i not in add]
        if not add and not joins:raise ValueError(r)
        last=groups[-1] if groups else None
        if last and last['scope']==scope and not last['join'] and not joins and len(last['pages'])<3 and len(last['add'])+len(add)<=5 and r['page']==last['pages'][-1]+1:
            last['pages'].append(r['page']);last['add']+=add
        else:
            groups.append(dict(scope=scope,pages=[r['page']],module=r['module'],add=add,join=joins))
    # Seat the slider in the open guide before bridging it with the
    # red blocks or installing either side stop. Fit each crank arm
    # sideways over its pin pair only after the slider is in place.
    groups[27]['join']=[j for j in groups[27]['join'] if j<100]
    groups[25]['scope']=[];groups[26]['scope']=[]
    groups[37]['add'].remove(137)
    groups[38]['join'].remove(137)
    groups[38]['add']=[137]
    groups[38]['pages']=[48,49]
    groups[24:40]=[groups[n-1] for n in [28, 32, 36, 37, 38, 39, 40, 25, 26, 27, 29, 30, 31, 33, 34, 35]]
    assert sorted(i for g in groups for i in g['add'])==list(range(len(rows)))
    seen=set(); jobs=[]
    def render(name,show,eye,size,old):
        if not show:raise ValueError(name)
        jobs.append([name,eye,[rows[j] for j in show],old,size])
    eye=[-.64,-.57,-1]
    focus={'card-shuffler':[-.51,-.61,-1],'clock-2':[.6,-.47,-1],'card-dispenser':[.63,-.52,-1],'candy-machine':[-.62,-.52,-1],'rudolph':[.9,-.66,-1]}
    model=d['meta']['id'][7:]
    eye=focus.get(model,eye)
    render('cover.png',list(range(len(rows))),eye,1470,0)
    render('reverse.png',list(range(len(rows))),[-eye[0],eye[1],-eye[2]],1300,0)
    render('below.png',list(range(len(rows))),[.45,1,-.39],1260,0)
    for j,s in enumerate(groups,1):
        scope=s['scope']
        new=sorted(set(s['add']+s['join']))
        if set(s['add']) & seen or not set(s['join'])<=seen:raise ValueError((j,s))
        before=[i for i in sorted(seen) if items[i][0][:len(scope)]==scope and i not in new]
        seen.update(new)
        center=lambda indices:np.mean([rows[i][2] for i in indices],axis=0)
        delta=center(new)-center(before) if before else np.array(eye)
        aim=[.67 if delta[0]>0 else -.67, .56 if delta[1]>42 else -.65, 1 if delta[2]>0 else -1]
        main=f'steps/{j:03}.png'
        render(main,before+new,aim,1240,len(before))
        s['plate']=main;s['eye']=aim
        s['rowNumbers']=[i+1 for i in s['add']]
        if s['join']:s['mount']=[i+1 for i in s['join']]
        if len(before)>=6 and len(new)<=14:
            v=center(new)
            close=sorted(before,key=lambda k:np.linalg.norm(v-np.array(rows[k][2])))[:5]
            detail=f'steps/{j:03}-detail.png'
            render(detail,close+new,[-aim[0],-.65,-aim[2]],930,len(close))
            s['detail']=detail
        s['lines']=[items[i][1] for i in s['add']]
    return rows,jobs,groups

def main(dest,lib,cad,tmp):
    dest=P(dest).resolve(); lib=P(lib).resolve(); cad=P(cad).resolve();tmp=P(tmp).resolve()
    d=json.loads((dest/'geometry.json').read_text('utf8'))
    rows,jobs,steps=group(d,dest/'pages.json')
    (dest/'steps').mkdir(exist_ok=True)
    tmp.mkdir(exist_ok=True,parents=True)
    (dest/'steps.json').write_text(dumps(steps)+'\n','utf8')
    (dest/'transforms.json').write_text(dumps(rows)+'\n','utf8')
    mesh=tmp/'mesh.json'
    names=library(dest,lib,mesh,{r[0] for r in rows})
    (tmp/'names.json').write_text(dumps({r[0]:names[r[0]] for r in rows}),'utf8')
    m=d['meta']
    stamp=dict(Source=m['project'],Copyright=m['credit']+'. Adaptation by ev3-rbf contributors.',License='Design and adaptation: CC BY-NC-SA 4.0. LDraw parts: CC BY 2.0 / 4.0. See credits.json.',Description='New CAD drawings. Local view angles and assembly highlights.')
    print(m['id'],len(rows),'references',len(steps),'guide stages',len(jobs),'plates',flush=True)
    result=subprocess.run(['node',str(cad/'geometry/models/fieldplates.cjs'),str(mesh),str(dest)],input=dumps([stamp,jobs]).encode('utf8'))
    if result.returncode:raise RuntimeError(result.returncode)
    for name,*_ in jobs:
        b=(dest/name).read_bytes()
        if not b.startswith(b'\x89PNG') or b'Source\0'+stamp['Source'].encode() not in b:raise ValueError(name)
if __name__=='__main__':
    main(*sys.argv[1:])
