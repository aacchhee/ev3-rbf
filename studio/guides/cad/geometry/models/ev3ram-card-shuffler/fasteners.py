"""Extra open-joint views. Run after render.py with the same arguments."""
from pathlib import Path
import json, subprocess, sys
dest,_,cad,scratch=map(lambda p:Path(p).resolve(),sys.argv[1:])
rows=json.loads((dest/'transforms.json').read_text())
steps=json.loads((dest/'steps.json').read_text())
meta=json.loads((dest/'geometry.json').read_text())['meta']
jobs=[]
def plate(n,indices,eye,old=0,kind='open'):
    image=f'steps/{n:03}-{kind}.png'
    assert set(indices)<=set(k+1 for s in steps[:n] for k in s['add'])
    steps[n-1][kind]=image
    jobs.append([image,eye,[rows[i-1] for i in indices],old,1080])
for off,step,sign in ((0,0,-1),(88,23,1)):
    # Show the first pin pair alone. Next the inner beam is in place
    # before the second pair points outward on that same side.
    plate(step+2,[off+j for j in (2,3,4)],[.65*sign,-.78,1],1,'first')
    plate(step+2,[off+j for j in (2,3,4,5,6,7)],[.58*sign,-.73,1])
    plate(step+12,list(range(off+42,off+47)),[-.5,.72,1])
    plate(step+13,[off+j for j in (2,42,43,44)],[.6*sign,.7,1],1)
    plate(step+15,list(range(off+54,off+62)),[.85*sign,-1,.68])
    plate(step+16,list(range(off+67,off+72)),[-.55*sign,-.86,1])
    plate(step+20,[off+1,off+82],[1*sign,-.64,-.7])
    plate(step+21,[off+82,off+83,off+84,off+85],[.8,-.45,-1])
plate(47,list(range(177,182)),[.6,-1,.6])
plate(49,[184,185,186,187,188,189],[.48,-.78,-1],2)
plate(54,[76,184,208],[.5,-1,.44],2)
plate(55,[76,184,192,200,208,209],[.55,-1,-.55],4)
# End view faces the 8L flange. In the open side view the two middle
# brackets are absent to expose the path between sensor and bush.
plate(56,[164,185,204,212,213,214],[1,-.55,-.45])
plate(56,[164,185,194,204,212,213,214],[.62,-.78,-1],4,'detail')
plate(61,[229,230,233,234,235],[.65,-.84,1],2)
plate(62,[228,230,236,237,238,239,240],[-.75,-.8,1],2)
plate(63,[239,240,241,242,243,244,245],[-.45,-1,.7],2)
plate(64,[246,247,248,249,250,251,252],[.36,-1,.8])
plate(65,[246,253,254,255,256,257],[.42,-1,.78])
plate(65,[246,256,257,258,259,260],[.68,.71,1],3,'detail')
plate(66,[239,240,241,242,243,244,245,246,256,257],[.55,-1,.6])
stamp=dict(Source=meta['project'],Copyright='EV3 Robots and More. Adaptation by ev3-rbf contributors.',License='Design and adaptation: CC BY-NC-SA 4.0. LDraw parts: CC BY 2.0 / 4.0. See credits.json.',Description='Open-joint cutaway with surrounding parts omitted.')
subprocess.run(['node',str(cad/'geometry/models/fieldplates.cjs'),str(scratch/'mesh.json'),str(dest)],input=json.dumps([stamp,jobs]).encode(),check=True)
(dest/'steps.json').write_text(json.dumps(steps,ensure_ascii=False,separators=(',',':'))+'\n','utf8')
print(len(jobs),'extra details')