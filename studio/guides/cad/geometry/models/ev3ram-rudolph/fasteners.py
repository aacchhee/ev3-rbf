"""Extra open-joint views. Run after render.py with the same arguments."""
from pathlib import Path
import json, subprocess, sys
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
plate(5,[3,6,7,8,9,11,12,13,14,15],[-1,.8,-.24])
plate(10,[18,21,22,23,24,25,30,31,32],[.87,-.51,.72])
plate(11,[3,7,12,18,28,29],[-.46,-.9,1])
plate(17,[43,44,45,46,47],[-.8,.45,-1])
plate(18,[41,42,43,48,49,51,52],[-.6,-.5,-1])
plate(19,[44,49,51,52,53,54,57,58,59],[.6,-.68,-1])
plate(20,[44,53,55,56],[-.4,-.42,-1])
plate(21,[61,62,63,66,83,87],[1,-.56,-.64])
plate(22,[50,64,65,73],[-.8,-.54,-1])
plate(23,[55,63,64,71,72,78],[1,-.7,.54])
plate(24,[60,67,68,70,79,80,85],[-1,-.4,-.64])
plate(26,[61,74,75,77,81,82,86],[1,-.4,-.64])
plate(28,[76,87,88,89,90,91],[.46,-.7,-1])
plate(29,[69,76,88,90,91,92,93,94],[-.58,.46,-1])
plate(32,[76,90,91,103,104,105,106],[.72,-.42,-1])
plate(34,[15,16,17,23,30,31,32,43],[-.7,.9,.68])
plate(36,[113,114,115,116,117,118,119,120,121],[-.5,.7,.8])
plate(42,[140,141,143,146],[1,-.4,-.64])
plate(43,[140,141,142,144,145,147,149,150,160],[-1,-.56,-.7])
plate(44,[165,166,169,170,171,172,173],[1,-.34,.7])
plate(45,[169,170,186,189,196],[.4,-1,-.48])
plate(46,[192,193,194,195,196],[-.71,-.7,-1])
plate(47,[140,153,154,156,165,167,169,177],[-1,-.3,.75])
plate(48,[148,152,153,154,155,156,167],[-1,-.3,-.92])
plate(49,[148,151,152,153,154,155,156,167],[.88,-.34,-.8])
plate(50,[156,174,175,176,177],[.8,-.5,1])
plate(51,[158,179,180,181,182],[-.8,-.5,1])
plate(52,[174,175,176,177,178,179,180,181,182,183,184,185],[.64,-1,.87])
plate(53,[156,169,176,177,178,185,186,187,192,193,196,197,199,218],[-1,-.67,.43])
plate(54,[158,170,181,182,183,184,189,190,194,195,196,198,200,219],[1,-.67,.43])
plate(55,[193,194,210,213],[.8,-.56,-1])
plate(56,[194,201,202,203,204,213],[-.85,-.4,1])
plate(57,[201,202,204,205,207,208,209],[-.78,-.25,-1])
plate(58,[193,206,210,212],[-1,-.56,-.81])
plate(60,[203,214,215,217],[1,-.43,-.73])
plate(62,[193,194,196,203,206,210,212,213,214,220,221,222,223],[.8,-.6,1])
plate(63,[2,3,4,5,10,18,19,20,26,27,114,115,117,118,196,203,206],[-.65,-.43,-1])
if meta['id']=='ev3ram-rudolph':
    # Two cable ends have separate source-page records. Include each cable
    # once, at the first insertion, and retain both endpoint page numbers.
    leads=json.loads((dest/'geometry.json').read_text('utf8'))['cables']
    for k in steps:k['leads']=[]
    assert steps[38]['pages'] in ([58,59],[57,58,59])
    steps[38]['pages']=[57,58,59]
    for cable in leads:
        left,right=sorted(cable['pdf'].values())
        owner=next(s for s in steps if left in s['pages'])
        assert any(right in s['pages'] for s in steps)
        owner['leads'].append(cable['part'])
# Specific joint views
plate(37,[112,122,123,124],[-.53,.37,.9])
plate(38,[123,124,125,126,127,128,129,130,131],[.4,.5,.84])
plate(39,[112,122,132,133],[.7,.54,-1])
plate(40,[122,132,133,134,135,136,137,138,139],[-.4,.48,-1])
stamp=dict(Source=meta['project'],Copyright='EV3 Robots and More. Adaptation by ev3-rbf contributors.',License='Design and adaptation: CC BY-NC-SA 4.0. LDraw parts: CC BY 2.0 / 4.0. See credits.json.',Description='Open-joint cutaway with surrounding parts omitted.')
subprocess.run(['node',str(cad/'geometry/models/fieldplates.cjs'),str(scratch/'mesh.json'),str(dest)],input=json.dumps([stamp,jobs]).encode(),check=True)
(dest/'steps.json').write_text(json.dumps(steps,ensure_ascii=False,separators=(',',':'))+'\n','utf8')
print(len(jobs),'extra details')