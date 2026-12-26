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
    if d['cables']:
        # Post-order LXF guide. The remote remains loose. Preserve the
        # designer's separate nested builds and the pages where they dock.
        pages=[]
        end={11:7,13:8,15:9,45:10,59:11,92:12}
        joins={12:7,14:8,16:9,46:10,60:11,93:12}
        rowsByNumber={n:(i,m) for i,(m,n,inst,rows) in enumerate(g,1)}
        for n in range(1,94):
            if n in joins:
                pages.append(dict(page=n+1,module='Body',inst=[2],steps=[],attach=[[2,joins[n]]]))
            elif n in rowsByNumber:
                i,m=rowsByNumber[n]
                scope=[1] if n==1 else [2] if n<=7 else [2,next(v for k,v in end.items() if n<=k)]
                g[i-1][2]=scope
                pages.append(dict(page=n+1,module=m,inst=scope,steps=[i],attach=[]))
    else:pages=json.loads(src.read_text('utf8'))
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
    # Fit collared pins to one face before closing the opposite face.
    # These lists use the one-based placement numbers in the source ledger.
    ordered={
        18:[48,49,51,52],19:[54,57,53,58,59,50],20:[55,56],
        21:[61,62,66,83,63,87,60,84],22:[65,73,64],23:[71,72,78],
        24:[70,67,68,80,79,85],25:[69],26:[77,74,75,81,82,86],27:[76],
        35:[112,113,119,120,121],36:[117,114,115,116,118],
        42:[140,141,142,143,146],43:[144,145,160,147,149,150],
        44:[169,170,171,172,173,165,166],45:[196,186,189,187,190,197,198,199,200,218,219],
        46:[192,193,194,195],47:[156,153,154,167,158,159,164,168,177,181],
        48:[148,152,155,157,162,163],49:[151,161],50:[174,175,176],51:[179,180,182],
        52:[178,183,184,185],53:[188],54:[191],55:[210,213],
        56:[201,202,203,204],57:[205,206,207,208,209],58:[212,214],
        59:[211,215],60:[216,217],61:[220,221]
    }
    pmap=[n+1 for _,n,_,batch in g for _ in batch]
    for i,ids in ordered.items():
        entry=groups[i-1]
        assert not entry['join']
        assert all(items[k-1][0]==entry['scope'] for k in ids)
        entry['add']=[k-1 for k in ids]
        entry['pages']=sorted({pmap[k-1] for k in ids})
    assert sorted(i for g in groups for i in g['add'])==list(range(len(rows)))
    seen=set(); jobs=[]
    def render(name,show,eye,size,old):
        if not show:raise ValueError(name)
        jobs.append([name,eye,[rows[j] for j in show],old,size])
    eye=[-.64,-.57,-1]
    focus={'card-shuffler':[-.51,-.61,-1],'clock-2':[.6,-.47,-1],'card-dispenser':[.63,-.52,-1],'candy-machine':[-.62,-.52,-1],'rudolph':[.85,-.6,-1]}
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
    stamp=dict(Source=m['project'],Copyright='EV3 Robots and More. Adaptation by ev3-rbf contributors.',License='Design and adaptation: CC BY-NC-SA 4.0. LDraw parts: CC BY 2.0 / 4.0. See credits.json.',Description='New CAD drawings. Local view angles and assembly highlights.')
    print(m['id'],len(rows),'references',len(steps),'guide stages',len(jobs),'plates',flush=True)
    result=subprocess.run(['node',str(cad/'geometry/models/fieldplates.cjs'),str(mesh),str(dest)],input=dumps([stamp,jobs]).encode('utf8'))
    if result.returncode:raise RuntimeError(result.returncode)
    for name,*_ in jobs:
        b=(dest/name).read_bytes()
        if not b.startswith(b'\x89PNG') or b'Source\0'+stamp['Source'].encode() not in b:raise ValueError(name)
if __name__=='__main__':
    main(*sys.argv[1:])