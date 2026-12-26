"""Static design checks and limited rigid-motion envelopes for four animals."""
from collections import Counter
import json
from math import hypot, pi, sin, cos
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
def read(n):
    return json.loads((HERE/f'fll-{n}'/'transforms.json').read_text('utf8'))

def points(rows, name):
    return [tuple(p) for pid,colour,p,r in rows if pid==str(name)]

def require(condition, case):
    if not condition:
        raise ValueError(case)

def crawler(rows):
    gears=points(rows,3649)
    feet=points(rows,32526)
    crankpins=points(rows,3749)
    for d in (-1,1):
        require({z for x,y,z in gears if x==140*d and y==0}=={-100,0,100}, '40T centres')
        require((100*d,80,-60) in feet, 'fixed skid')
        require((160*d,20*d,0) in points(rows,41239),'moving beam')
        for end in (-1,1):
            require((150*d,20*d,100*end) in crankpins,'pin phase')
            require((180*d,20*d+80,80*end) in feet,'moving foot')
        for degree in range(360):
            angle=degree*pi/180
            y,z=20*d*cos(angle),20*d*sin(angle)
            pivots=[(y,100*e+z) for e in (-1,1)]
            require(abs(hypot(*(a-b for a,b in zip(*pivots)))-200)<1e-8,'tie length')
            require(60-1e-7<=y+80<=100+1e-7,'foot envelope')
    shafts=[abs(x)+60 for x,y,z in points(rows,3706) if y==z==0]
    require(shafts==[150,150], 'motor shafts must stop at inner tie face')
    print('372 | 360 phases x 2 sides | 200 LDU link span, 40 LDU lift. Nominal axial end at 150. Unloaded geometry only.')

def bird(rows):
    for d in (-1,1):
        require((60*d,100,120) in points(rows,95658),'motor')
        require((120*d,120,120) in points(rows,32316),'ankle splint')
        require((100*d,120,120) in points(rows,6558),'drive peg')
        require((140*d,200,-160) in points(rows,32525),'toe bar')
        require((80*d,200,-20) in points(rows,41239),'sole')
        require((100*d,200,-150) in points(rows,43093),'toe pin')
    # Bounding box of brick x +/-90, y +/-139. Pivot at (y=100,z=120).
    # Check the part of the sole directly under the brick through a small pitch.
    gap=1000
    for k in range(-50,51):
        t=k*pi/1800
        for y in (90,110):
            for z in (-290,0):
                gap=min(gap,100+y*cos(t)-z*sin(t)-139)
    require(gap>0,'sole hits brick')
    print('373 | 101 samples from -5 to +5 deg | minimum sole/brick Y gap %.2f LDU. Trial angle, no balance or rear cable model.'%gap)

def desert(rows):
    for d in (-1,1):
        require(sorted(z for x,y,z in points(rows,'3648b') if x==140*d)==[-120,-40,40,120],'24T train')
        require(sorted(z for x,y,z in points(rows,10928) if x==140*d)==[-80,0,80],'8T idlers')
        require(1.25*(24+8)==40,'pitch circle spacing')
        for e in (-1,1):
            h=d*e*10
            require((d*180,h+160,80*e+h) in points(rows,56908),'rim phase')
            require((d*160,h-60,80*e+h) in points(rows,32316),'crank link')
            for k in (-40,40):
                require((d*150,h-60,80*e+h+k) in points(rows,3673),'paired crank pins')
    gaps=[]
    for degree in range(360):
        a=degree*pi/180
        shift=10*(sin(a)+cos(a))
        gaps.append(160-2*abs(shift)-108)
    require(min(gaps)>0,'rim intersection')
    print('416 | 360 phases x 2 sides | swept same-side rim gap >= %.2f LDU. Assumes parallel rods. Gear backlash and reaction torque untested.'%min(gaps))

def scout(rows):
    centres=points(rows,41897)
    require(sorted(centres)==sorted(points(rows,56908)) and len(centres)==4,'tyres/seating')
    require({y+70 for x,y,z in centres}=={70},'contact plane')
    for d in (-1,1):
        require(sorted(z for x,y,z in centres if d*x>0)==[0,180],'wheelbase')
        require((d*60,0,0) in points(rows,95658),'drive centre')
    require(min(abs(x)-35 for x,y,z in centres)>130,'tread/rail clearance')
    print('431 | four coaxial rims and tyres, 180 LDU wheelbase. Full-turn cylinder envelope gives 40 LDU fore/aft gap and 5 LDU to rail. No steering or payload test.')

if __name__=='__main__':
    for n in map(int,sys.argv[1:] or [372,373,416,431]):
        {372:crawler,373:bird,416:desert,431:scout}[n](read(n))
