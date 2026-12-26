"""Build the plotter from the surveyed placement list, using the repository renderer."""
import argparse, json, os, re, subprocess, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import fieldguide as fg
from render import stages
import fitting
ID = 'hss-dual-colour-plotter'
REV = '96eaa8492a7cb58d26c6fcf629b1f0cdd3cd5529'
URL = 'https://github.com/hssscienceclubpr/pen_plotter_2025/tree/' + REV
CC = 'https://creativecommons.org/licenses/by-nc/4.0/'
def decode(tokens):
    for token in tokens.split():
        a, _, end = token.partition('-')
        yield from range(int(a), int(end or a)+1)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scratch', type=Path)
    parser.add_argument('--output', type=Path, default=HERE)
    parser.add_argument('--data-only', action='store_true')
    parser.add_argument('--only', nargs='+', help='Render just these plate names')
    opts=parser.parse_args()
    fg.prepare.BUILD = opts.scratch.resolve()
    out=opts.output.resolve()
    (out/'steps').mkdir(exist_ok=True,parents=True)
    pieces={int(k):v for k,v in json.loads((HERE/'placements.json').read_text('utf8')).items()}
    sequence=[s.split('|') for s in (HERE/'sequence.txt').read_text('utf8').splitlines() if s.strip()]
    order=[list(decode(v[0])) for v in sequence]
    assert Counter(i for group in order for i in group)==Counter(pieces.keys())
    lines=['0 Dual-colour pen plotter','0 Name: model.ldr','0 Author: ev3-rbf contributors',
           '0 // Adapted from HSS Science Club, '+URL,'0 // CC BY-NC 4.0 '+CC,
           '0 // Reordered for assembly, redundant placements removed and fit adjusted. See SOURCES.md.']
    for n,group in enumerate(order):
        if n: lines.append('0 STEP')
        lines.append('0 // '+sequence[n][1])
        for i in group:
            lines.extend(['0 // Studio '+(str(i) if i<=1129 else 'D'+str(i-1129)),pieces[i]])
    fg.save(out/'model.ldr','\n'.join(lines))
    groups=stages(out/'model.ldr')
    prefix=ID+'-'
    names,colors=fg.library(out,{s.split()[-1][:-4] for s in pieces.values()},prefix)
    names.update({'32905':'Technic sliding 2L worm gear with axle hole',
                  '32556':'Technic 3L pin without friction (32556a)',
                  '4185':'Technic wedge belt wheel (4185a)'})
    mapping={i:row for indices,(_,items) in zip(order,groups,strict=True) for i,row in zip(indices,items,strict=True)}
    fg.dump(out/'transforms.json',list(mapping.values()))
    inventory=['# Dual-colour pen plotter · 1,127 placements','','| Count | Part | Colour | LDraw | Steps |','|---:|---|---|---|---|']
    for (p,c),qty in sorted(fg.count(mapping.values()).items()):
        uses=', '.join(f'{n} × {k}' for n,(_,items) in enumerate(groups,1) if (k:=fg.count(items)[p,c]))
        inventory.append(f'| {qty} | {names[p]} | {colors[c]} ({c}) | `{p}` | {uses} |')
    fg.save(out/'parts.md','\n'.join(inventory))
    from counts import kit
    kit(HERE,out,list(mapping.values()),names,colors)
    drawings=[]
    data=[]
    front=[.47,-.52,-1]
    for name,eye in [('cover',front),('front',[.02,-.17,-1]),('back',[-.33,-.41,1]),('underside',[.26,1,-.45])]:
        drawings.append([name+'.png',eye,list(mapping.values()),0,1440])
    old=[]
    for n,(ids,labels) in enumerate(zip(order,sequence,strict=True),1):
        phase=n
        if 36<=phase<=59: n+=3
        if 60<=phase<=62: n-=24
        rails={*range(407,415),416,417,*range(421,429),*range(431,477),
               *range(635,665),*range(667,671),*range(673,678)}
        threshold=1 if n<=8 else 175 if n<=16 else 405 if n<=38 else 761
        context=[i for i in old if i>=threshold]
        if 27<=n<=31:context=[i for i in old if i in rails]
        if 32<=n<=35:context=[i for i in context if i not in rails]
        if 55<=n<=57: context=[i for i in old if 1017<=i<=1065]
        if 58<=n<=60: context=[i for i in old if 1066<=i<=1113]
        if n==38: context=old
        context=fitting.context(phase,old,context,order)
        eye=[.34,-1,-.36] if n<=16 else front
        if n in (17,18,19,20,21,35): eye=[1,-.35,-.48]
        if n in (22,23,24,25,26,33,34,36,37): eye=[-1,-.35,-.43]
        if n in (43,44,45,46,47,48,49,50,51,52,53):eye=[-.77,-.46,1]
        if phase in (38,39,47,51):eye=[.6,-.39,-1]
        if phase==49:eye=[-.55,-.71,-1]
        images=[]
        def draw(suffix,prev,new,camera,size):
            filename=f'steps/{phase:02d}{suffix}.png'
            drawings.append([filename,camera,[fitting.stage(i,mapping[i],phase) for i in prev+new],len(prev),size])
            images.append(filename)
        fitting.approaches(phase,mapping,order,old,drawings,images)
        draw('',context,ids,eye,1240)
        if n in [3,4,6,9,13,14,15,16,17,18,20,22,23,25,30,32,33,34,35,36,37,39,40,43,44,45,46,48,49,50,53,54,56,57,59,60,61,62]:
            focus=ids[:12] if n in (9,13,14) else ids
            centres=[mapping[i][2] for i in focus]
            nearby=[i for i in context if i!=105 and any(sum((x-y)**2 for x,y in zip(mapping[i][2],pt))<95**2 for pt in centres)]
            reverse=[-eye[0],.48 if n in (4,6,9,14,16,20,25,32,36,43,45,50,54,57,60) else -.38,-eye[2]]
            if n in (33,34,35):
                reverse=[eye[0],-.38,.55]
            draw('-detail',nearby,focus,reverse,1060)
        if n==32:
            for suffix,shaft in [('-9L',[727, *range(559,564), *range(573,578)]),
                                 ('-11L',[725, *range(487,492), *range(501,506)])]:
                foot=564 if suffix=='-9L' else 492
                draw(suffix,[foot],shaft,[.18,-.75,1],1200)
        if n==39:
            draw('-bevel',[772],[1130,1131],[.62,1,-.46],1150)
        if n==46:
            draw('-stack',[761,987],[1010,977,881,1011,978,900,1012],[.4,-.18,-1],1150)
        if n==40:
            draw('-centre',[],[801,802,979,807,808,851,879,876,877,878,862,863,864,811],[.77,-.39,-1],1220)
        if n==43:
            draw('-shaft',[808,979,879,1130,1131],[803,883,882,981,982,1129,984,983,980],[1,-.26,.2],1150)
        if n in (55,58):
            beam,posts=(1037,[1053,1056,1060]) if n==55 else (1106,[1068,1071,1075])
            draw('-stops',[],[beam]+posts,[.78 if n==55 else -.78,-.18,-1],1180)
        if n==33:
            draw('-drive',[727],[678,680,681,682,683],[-.54,-.5,-1],1120)
        if n==34:
            draw('-motor',[],[684,688,689,693,694,695,696],[.79,-.35,-.69],1100)
        if n==35:
            draw('-drive',[725],[717,718,719,720,721],[.54,-.5,-1],1120)
            draw('-motor',[],[722,711,714,715,716,712,713],[-.79,-.35,-.69],1100)
        if n==52:
            draw('-stopper',[],[940,937,939],[-.64,-.42,-.75],1100)
            images.insert(2,images.pop())
        if n==36:
            def shifted(i):
                part,colour,(x,y,z),matrix=mapping[i]
                return [part,colour,[x-745,y,z],matrix]
            approach=[mapping[i] for i in old if i in rails]+[shifted(i) for i in old if i>=761]
            name='steps/60-approach.png'
            drawings.append([name,[.32,-.51,-1],approach,len(rails),1440])
            images.insert(0,name)
            draw('-joint',[405,406,415,418,617,631,632,411,412,413,414,416,417],[665,672],[.65,-.55,-1],1150)
        # Show fasteners separately where a later beam would conceal their full depth.
        if n in (3,4,5,6,9,10,11,12,13,14,15,16,17,18,19,20,23,24,25,27,28,30,31,32,33,34,35,36,37,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62):
            draw('-loose',[],ids,[.36,-.64,-1] if n>16 else [.07,-1,.16],1160)
        data.append(dict(first=len(old)+1,last=len(old)+len(ids),source=labels[0],text=labels[1:],images=images))
        old.extend(ids)
    fg.dump(out/'steps.json',data)
    fg.dump(out/'cameras.json',{name:eye for name,eye,*_ in drawings})
    from book import write
    write(HERE,out,URL)
    if opts.data_only:return
    # The base teaching palette has no Dark Blue or Dark Red. Use LDraw's shades for both.
    cad=HERE.parent.parent.parent
    tool=fg.prepare.BUILD/(prefix+'renderer.cjs')
    js=(cad/'renderer.cjs').read_text('utf8').replace("const palette={","const palette={272:'0A3463',320:'720E0F',").replace("require('./credits.cjs')","require("+json.dumps(str(cad/'credits.cjs'))+")")
    tool.write_text(js,encoding='utf8')
    runner=fg.prepare.BUILD/(prefix+'plates.cjs')
    runner.write_text((HERE.parent/'fieldplates.cjs').read_text('utf8').replace("'../../renderer.cjs'",json.dumps(str(tool))).replace("'../../credits.cjs'",json.dumps(str(cad/'credits.cjs'))),encoding='utf8')
    meta=dict(Source=URL,Copyright='Design by HSS Science Club. Adaptation and drawings by ev3-rbf contributors.',
              License='Design CC BY-NC 4.0 '+CC+' LDraw parts CC BY 2.0 / 4.0 per credits.json.',
              Description='Resequenced assembly and updated joint alignment. See SOURCES.md.')
    if opts.only:drawings=[x for x in drawings if x[0] in opts.only]
    subprocess.run(['node',runner,fg.prepare.BUILD/(prefix+'cad.json'),out],
                   input=json.dumps([meta,drawings]),text=True,check=True)

if __name__=='__main__':
    main()

