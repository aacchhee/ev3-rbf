"""Hamish Trolove's simple EV3 chassis. LDraw coordinates are in LDU, +Y down.
Regenerate from the repository root with Python 3.11+ and Node 22.15+.
Pass the directory containing the pinned ldraw-library.zip as the sole argument.
"""
from collections import Counter
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from assembly import part
from fieldguide import library, prepare

PAGE = 'https://www.techmonkeybusiness.com/articles/Robotics2b-Mindstorm_EV3_Body_Building.html'
LICENCE = 'https://creativecommons.org/licenses/by-sa/4.0/'
OWNER = 'Original design by Hamish Trolove. Adaptation and new drawings by ev3-rbf contributors.'
SIDES = (-1, 1)
placements = []
ldr = ['0 Simple EV3 chassis', '0 Name: model.ldr', '0 Author: ev3-rbf contributors',
       '0 // ' + OWNER, '0 // ' + PAGE, '0 // CC BY-SA 4.0 ' + LICENCE,
       '0 // Inferred geometry. See SOURCES.md. Library notices in credits.json.']
groups = []

def step(number, title):
    if placements:
        ldr.append('0 STEP')
    ldr.append(f'0 // Trolove {number} - {title}')
    groups.append((number, len(placements)))

def put(design, colour, x, y, z, code='xyz'):
    part(ldr, design, colour, x, y, z, code)
    fields = ldr[-1].split()
    placements.append([str(design), colour, [x, y, z], list(map(float, fields[5:14]))])

# The transverse wheel axis is z=y=0. The red rotors face out on both sides.
for sign in SIDES:
    step(1, 'Build the wheel, then fit the motor')
    rim = 'Zyx' if sign > 0 else 'zyX'
    put(56908, 71, sign * 166, 0, 0, rim)
    put(41897, 0, sign * 166, 0, 0, rim)
    put(32073, 71, sign * 140, 0, 0)
    put(95658, 15, sign * 100, 0, 0)

step(2, 'Between the motors. Stand a closed frame on its long edge')
put(64179,71,0,-60,-60,'yzx')
for sign in SIDES:
    put(6587,28,sign*80,-60,-60,'XyZ' if sign>0 else 'xyz')
    put(2780,0,sign*40,-110,-60,'yxZ')

step(4, 'Lower closed frame. Use both ends of the rear rail')
put(64179,71,0,0,-160,'zyX')
for sign in SIDES:
    put(2780,0,-sign*60,10,-200,'yxZ')

step(5, 'Four stop pins. Insert from the centre outwards')
for z in (-180,-140):
    for sign in SIDES:
        put(32054,4,sign*60,0,z,'xyz' if sign>0 else 'XyZ')

step(6, 'Pair the short fairings, both curves pointing down')
put(87080,0,20,40,-220,'yXz')
put(87086,0,-20,40,-220,'Yxz')
for z in (-180,-160):
    put(6558,1,0,40,z,'Xzy')

step(8, 'Rear upper support. Includes the two black pins inferred in figure 7')
put(64178,71,0,-100,-260,'zyX')
for sign in SIDES:
    put(2780,0,sign*80,-100,-210,'zxy')
    put(2780,0,sign*100,-100,-210,'zxy')
    put(2780,0,sign*20,-110,-300,'yxZ')
    put(2780,0,sign*60,-110,-300,'yxZ')

step(9, 'Standard EV3 brick with AA battery cover')
put(95646, 15, 0, -200, -180, 'XyZ')

def write(name, data):
    (HERE / name).write_text(data.rstrip() + '\n', encoding='utf-8', newline='\n')

def export():
    assert len(placements) == 34
    write('model.ldr', '\n'.join(ldr))
    write('transforms.json', json.dumps(placements, indent=2))
    prefix = 'techmonkey-simple-chassis-'
    prepare.BUILD = Path(sys.argv[1]).resolve()
    names, colours = library(HERE, {row[0] for row in placements}, prefix)
    meta = dict(Source=PAGE, Copyright=OWNER, License='Design CC BY-SA 4.0 ' + LICENCE +
                ' | LDraw parts CC BY 2.0 or 4.0 per credits.json',
                Description='Static reconstruction. Illustrated steps with selected joints.')
    (HERE / 'steps').mkdir(exist_ok=True)
    jobs = []
    def plate(name, eye, selected, previous=0, size=1440, explode=None):
        # Only the open-interface diagrams displace parts. CAD positions stay fixed.
        group = []
        for k in selected:
            design, colour, point, rotation = placements[k-1]
            delta = (explode or {}).get(k, (0, 0, 0))
            group.append([design, colour, [x+dx for x, dx in zip(point, delta)], rotation])
        jobs.append([name, eye, group, previous, size])

    plate('cover.png', [.65, -.65, 1], range(1,35))
    plate('steps/01.png', [-.65,-.5,1], range(5,8))
    plate('steps/02.png', [-.8,-.6,.9], range(1,9))
    plate('steps/03.png', [.55,-.66,1], range(9,14))
    plate('steps/04.png', [-.7,1,-.8], range(14,17))
    plate('steps/04-detail.png', [.03,1,-.2], range(14,17),1)
    plate('steps/05.png', [.39,-1,-.49], range(14,21),3)
    plate('steps/06.png', [-.8,1,-.7], range(1,21))
    plate('steps/06-detail.png', [-.49,-.9,.65], [4,8,*range(9,21)],
          explode={4:(-92,0,0),8:(92,0,0)})
    plate('steps/07.png', [1,-.55,.7], range(21,25))
    plate('steps/08.png', [-.6,1,-1], range(1,25),20)
    plate('steps/08-detail.png', [-.5,.32,-1], [14,15,16,*range(21,25)],
          explode={k:(0,54,0) for k in range(21,25)})
    plate('steps/08-top.png', [-.5,-.85,-.7], [14,15,16,*range(21,25)])
    plate('steps/09.png', [.6,-.9,1], range(25,34))
    plate('steps/10.png', [.15,-1,-.6], range(1,34))
    plate('steps/10-detail.png', [1,-.85,-1], [4,8,*range(25,34)],
          explode={k:(0,0,-96) for k in range(25,34)})
    plate('steps/11.png', [-.8,-.45,-1], range(1,35))
    plate('steps/11-detail.png', [1,.3,-.58], [9,11,13,25,28,29,32,33,34],
          explode={34:(0,-112,0)})
    plate('side.png', [1,0,.001], range(1,35))
    plate('underside.png', [.24,1,-.25], range(1,35))
    write('cameras.json',json.dumps([[a,b,c,d] for a,b,_,c,d in jobs],indent=2))
    counts = Counter((row[0],row[1]) for row in placements)
    table = ['# Simple EV3 chassis · 34', '', '| Qty | LDraw | Part | Colour | 45544 |',
             '|---:|---|---|---|---:|']
    kit = json.loads((HERE/'kit.json').read_text(encoding='utf-8'))
    for (pid,col),qty in sorted(counts.items()):
        stock, page, item = kit[pid]
        assert qty<=stock
        table.append(f'| {qty} | {pid} | {names[pid]} | {col} · {colours[col]} | {stock} · p. {page} · {item} |')
    write('parts.md','\n'.join(table))
    subprocess.run(['node', str(HERE.parent/'fieldplates.cjs'),str(prepare.BUILD/(prefix+'cad.json')),str(HERE)],
                   input=json.dumps([meta,jobs]).encode(),check=True)
    for name,*_ in jobs:
        if b'Source\0'+PAGE.encode() not in (HERE/name).read_bytes():
            raise ValueError(name)
    print(f'{len(placements)} placements, {len(jobs)} plates')

if __name__=='__main__':
    export()
