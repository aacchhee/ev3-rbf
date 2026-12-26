"""Extra open-joint views. Run after render.py with the same arguments."""
from pathlib import Path
import json, subprocess, sys
import numpy as np
dest,_,cad,scratch=map(lambda p:Path(p).resolve(),sys.argv[1:])
rows=json.loads((dest/'transforms.json').read_text())
steps=json.loads((dest/'steps.json').read_text())
meta=json.loads((dest/'geometry.json').read_text())['meta']
jobs=[]
def plate(n,indices,eye):
    image=f'steps/{n:03}-open.png'
    assert set(indices)<=set(k+1 for s in steps[:n] for k in s['add'])
    steps[n-1]['open']=image
    jobs.append([image,eye,[rows[i-1] for i in indices],0,1010])
if steps:
    for i,step in enumerate(steps,1):
        group=step['rowNumbers']
        if len(group)>4:
            plate(i,group[:max(3,len(group)-2)],[.6,-.9,-1])
        elif any(rows[k-1][0] in ('4716','32198','6589','99010','3648b','32269') for k in group):
            plate(i,group,[-.7,-.5,1])
    for i,step in enumerate(steps,1):
        if 65 in step['rowNumbers']:
            plate(i,[63,64,65],[1,-.55,-1])
        if 78 in step['rowNumbers']:
            plate(i,[63,64,65,78,79,80,81,82],[.75,-.45,-1])
plate(10,[16,36,37,38,39,40],[.84,-.37,-.55])
plate(14,[41,49,50],[.92,-.4,-.65])
plate(21,[52,74,75,76,77],[.57,.67,-1])
plate(24,[41,49,50,52,74,75,76,77],[.5,.5,.95])
plate(25,[1,4,5,6,51,52,74,75,76,77,84],[.75,-.55,.8])
plate(26,[5,6,85,86,87,88,89,90,91],[.72,-.54,-1])
plate(37,[125,126,127,128,129,130,131],[.68,-.63,-1])
plate(6,[10,17,20,21,22,23,24],[-.72,-.38,-1])
plate(7,[10,20,24,25,26,27],[-.81,-.35,.54])
plate(9,[10,26,27,*range(29,36)],[-.47,-.52,1])
plate(34,[115,116,117,118,119],[1,.62,.48])
plate(48,[100,101,102,110,114,115,116,117,118,119],[-.72,-.52,1])
plate(49,[7,9,31,84,132,133,134,142,143,144],[.58,.66,-1])
plate(51,list(range(170,179)),[.65,-.44,-1])
plate(64,[194,195,235,236],[.48,.92,.7])
plate(65,[1,194,195,235,236],[.57,.85,.6])
# Specific joint views
plate(38,[44,45,46,47,48,125,126,127,128,129,130,131],[.36,-.64,-1])
# Access views show assembly clearance. Transform copies of the original
# rows only. The final ledger, bill of materials and stage counts stay fixed.
def access(n,indices,eye,offset=(0,0,0),move=(),turn=(),key='first'):
    image=f'steps/{n:03}-{key}.png'
    assert set(indices)<=set(k+1 for s in steps[:n] for k in s['add'])
    steps[n-1][key]=image
    pivot=np.array(rows[62][2])
    quarter=np.array([[0,-1,0],[1,0,0],[0,0,1]])
    parts=[]
    for i in indices:
        part,c,t,m=rows[i-1]
        if i in turn:
            t=(pivot+quarter@(np.array(t)-pivot)).tolist()
            m=(quarter@np.array(m).reshape(3,3)).ravel().tolist()
        if i in move:t=(np.array(t)+offset).tolist()
        parts.append([part,c,t,m])
    jobs.append([image,eye,parts,0,1120])

# Seat the blue pin on Z before the T beam approaches from the free
# shaft end on X. Show the two perpendicular approaches separately.
access(9,[10,26,27,*range(29,36)],[.73,-.19,1],(0,0,55),range(29,36))
access(9,[10,26,27,28,*range(29,36)],[-.76,-.2,1],(-94,0,0),[28],key='temporary')
access(24,[44,45,46,47,48,65,66],[.55,-.32,1])
# The toothed half and the black hand pivot together. The free black gear
# is shown ahead of the shaft on the same axis, ready to slide on.
access(25,[36,52,53,*range(63,66),*range(67,74),*range(78,84)],
       [.84,-.24,-1],(0,0,-47),[83],[63,*range(67,74)])
access(34,[115,116,117,118,119],[1,-.46,.5],(0,0,38),[118,119])
access(34,[110,114,115,116,117,118,119],[1,-.53,.49],(0,-47,0),range(115,120),key='temporary')
access(48,[100,101,102,110,114,*range(115,120),165],[-1,-.39,.44],(0,0,64),[165])
access(49,[165,153,154,160,161,163,164],[-.61,-.35,1],(-83,0,0),range(132,165))
access(49,[7,9,31,84,165,*range(132,165)],[-.48,-.43,-1],(-102,0,0),range(132,165),key='temporary')
# Specific views supersede automatic selections for the same image.
jobs=list({job[0]:job for job in jobs}.values())
stamp=dict(Source=meta['project'],Copyright='EV3 Robots and More. Adaptation by ev3-rbf contributors.',License='Design and adaptation: CC BY-NC-SA 4.0. LDraw parts: CC BY 2.0 / 4.0. See credits.json.',Description='Open-joint cutaway with surrounding parts omitted.')
subprocess.run(['node',str(cad/'geometry/models/fieldplates.cjs'),str(scratch/'mesh.json'),str(dest)],input=json.dumps([stamp,jobs]).encode(),check=True)
(dest/'steps.json').write_text(json.dumps(steps,ensure_ascii=False,separators=(',',':'))+'\n','utf8')
print(len(jobs),'extra details')
