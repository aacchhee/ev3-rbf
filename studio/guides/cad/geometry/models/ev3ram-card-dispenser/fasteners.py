"""Extra open-joint views. Run after render.py with the same arguments."""
from pathlib import Path
import json, subprocess, sys
dest,_,cad,scratch=map(lambda p:Path(p).resolve(),sys.argv[1:])
rows=json.loads((dest/'transforms.json').read_text())
steps=json.loads((dest/'steps.json').read_text())
meta=json.loads((dest/'geometry.json').read_text())['meta']
jobs=[]
def plate(n,indices,eye,key='open',previous=0,lift=0,moving=()):
    image=f'steps/{n:03}-{key}.png'
    assert set(indices)<=set(k+1 for s in steps[:n] for k in s['add'])
    steps[n-1][key]=image
    shown=[]
    for i in indices:
        part,c,t,m=rows[i-1]
        if i in moving:t=[t[0],t[1]+lift,t[2]]
        shown.append([part,c,t,m])
    jobs.append([image,eye,shown,previous,1010])
for i,step in enumerate(steps,1):
    group=step['rowNumbers']
    if len(group)>5:
        plate(i,group[:max(3,len(group)-2)],[.6,-.9,-1])
    elif len(group)>=3 and i%3==1:
        plate(i,group,[-.7,-.5,1])
if meta['id']=='ev3ram-card-dispenser':
    # The centre block is held by hand until both sleeves engage. Keep
    # the central bore through the block and the 3L beam open for the axle.
    plate(49,[193,194,195,196,203,204,205,206],[.13,-1,.56])
    plate(43,[174,175,176,177,178],[.78,-.27,.7])
    plate(45,[170,181,182,183,184],[-.78,-.27,.7])
    plate(11,[60,61],[.8,-.65,-1])
    plate(72,[60,61,203,204,205,206,207,208],[1,-.5,.6])
    plate(70,steps[69]['rowNumbers'][-3:],[-.68,-.54,1])
# Specific joint views
plate(5,[18,19,21,26,27,28,29,30,31,32,33,34,35],[-.68,-1,.6])
plate(6,[30,31,39,41,42,43],[.6,-1,-.4])
plate(10,[52,54,55,56,57,58,59],[-.65,-.86,.5])
plate(12,[41,42,43,52,54,55,57,58,59,62],[.55,-1,-.8])
plate(13,[40,60,65,66,67],[-.6,.47,-1])
plate(16,[28,29,34,35,36,38,74,75],[-.42,.53,-1])
# Expose both EV3 sockets, then show the spacer before the sensor.
plate(18,[80,81,82],[1,-.39,.69],'first')
plate(18,[80,81,82,83],[1,-.39,.69])
plate(20,[89,90,91,92,93,94,96],[-.65,-.75,.9])
plate(24,[104,105,106,107,108],[-1,-.21,.09])
plate(26,[111,112,113,114,115],[1,-.21,.09])
plate(28,[101,119,120,121,122],[-1,-.64,.53])
plate(35,[132,133,134,135,136,137,138,139,140,147,148,149],[.8,-.68,-1])
plate(39,[127,150,151,152,153,154,155,156,157,164,165,166],[-.8,-.68,-1])
plate(40,[89,90,91,92,96,97,101,104,105,106,107,108,111,112,113,114,115],[-.4,-1,.3])
plate(41,[91,101,167,168,169,170],[-.78,.8,1])
plate(42,[96,101,171,172,173,174],[.78,.8,1])
# One inner and one outer block on each rail. The four sockets lie
# along one row. Show them from the coupling side before covering them.
plate(47,[170,174,180,186,187,190],[0,1,-.25])
plate(51,[207,218,219,220,221,222,223,224],[.86,.65,-1])
plate(52,list(range(225,236)),[.38,-1,-.64])
plate(53,[170,174,180,186,187,190,228,232,233,234,235],[0,.70,-1],
      'first',lift=85,moving=[228,232,233,234,235])
plate(53,[89,97,98,101,102,109,179,180,185,186,187,190,216,217,218,219,220,227,228,229,230,231,232,233,234,235],[-.5,.95,.82])
plate(57,[244,247,248,249,250,251,252],[.81,.55,-1])
plate(58,[251,252,253,254,255,256],[1,.7,.5])
plate(62,[264,267,268,269,270,271,272,273,274,275],[-1,.62,-.42])
# Keep each layer visible before the next one covers its pins. With
# the beam along X, all nine hole centres project at regular intervals.
wall=steps[65]
assert wall['rowNumbers']==list(range(288,297)) and wall['eye']==[0,-1,-.74]
plate(66,[288,289,290],wall['eye'],'first')
plate(66,list(range(288,294)),wall['eye'],previous=3)
def positions(beam,pins):
    x=rows[beam-1][2][0]
    return sorted(5+round((rows[pin-1][2][0]-x)/20) for pin in pins)
wall['pinPairs']=[positions(i,[i+1,i+2]) for i in (288,291,294)]
assert wall['pinPairs']==[[4,6],[2,8],[3,7]]
assert positions(288,[286,287])==[3,7]
plate(68,[236,286,287,*range(288,297)],[0,.55,-1],'first',
      lift=-60,moving=range(288,297))
plate(68,[236,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300],[.87,.5,.7])
plate(71,[95,307,308,309,310,311,312,313],[.34,-.6,1])
# A targeted plate replaces any automatic detail for the same step.
images=dict((job[0],job) for job in jobs)
jobs=list(images.values())
stamp=dict(Source=meta['project'],Copyright='EV3 Robots and More. Adaptation by ev3-rbf contributors.',License='Design and adaptation: CC BY-NC-SA 4.0. LDraw parts: CC BY 2.0 / 4.0. See credits.json.',Description='Open-joint cutaway with surrounding parts omitted.')
subprocess.run(['node',str(cad/'geometry/models/fieldplates.cjs'),str(scratch/'mesh.json'),str(dest)],input=json.dumps([stamp,jobs]).encode(),check=True)
(dest/'steps.json').write_text(json.dumps(steps,ensure_ascii=False,separators=(',',':'))+'\n','utf8')
print(len(jobs),'extra details')
