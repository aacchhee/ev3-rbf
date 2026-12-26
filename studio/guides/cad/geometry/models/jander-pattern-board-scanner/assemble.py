"""Scann3r. Jerry Nicholls, February 2025. CC BY-NC-SA 4.0. Coordinates are LDU with +Y down.
Cite the physical PDF page. The printed footer is one lower. 
"""
from pathlib import Path
from collections import Counter
import sys
from math import cos, sin, pi

def basis(code):
    cols = [[(1 if k.islower() else -1)*int(k.lower()==d) for d in 'xyz'] for k in code]
    return sum(zip(*cols), ())

# Centred on the two racks. Shift the end modules half a pitch to either
# side of the construction grid. The two cap centre lines are 21 pitches
# apart. Under the bridge, the open end of one 11L rail meets the other.
offset=0
def end_grid(f=0):
    global offset
    offset=-10*f

def put(part, ink, x,y,z, axes='xyz', *, turn=False, worm=False):
    m = basis(axes) if isinstance(axes,str) else axes
    # Construction coordinates follow the paper on p. 69. Looking down the
    # shaft from motor A, the long board edge runs down and right. Reverse
    # the paper's X direction to obtain LDraw +Y down, +Z towards motor A.
    # Map each part through its own plane of symmetry. Pins with unlike
    # ends retain their local X axis. The two handed fairings trade numbers.
    axis=1 if part in (11214,15100,18651,22961,24316,32009,32054,32140,
                       32526,'32556a',4274,43093,55013,6558,87083) else 0
    z+=offset
    x=-x
    m=tuple(-v if ((j<3)!=(j%3==axis)) else v for j,v in enumerate(m))
    part={87080:87086,87086:87080}.get(part,part)
    if turn or worm:
        # Pages 11 and 19. Half an 8-tooth pitch keeps the outer shafts
        # keyed to the wheels and red couplers with the centre gears at zero.
        # Page 64. Roll the output axle, its bushes, 20T bevel, knob,
        # all three worms and all three keyed links by half a 20T pitch.
        angle=pi/8 if turn else pi/20
        c,s=cos(angle),sin(angle)
        u,v=m[:3],m[3:6]
        m=(*(c*a-s*b for a,b in zip(u,v)),*(s*a+c*b for a,b in zip(u,v)),*m[6:])
    a,b,c,d,e,f,g,h,i=m
    assert abs(a*(e*i-f*h)+b*(f*g-d*i)+c*(d*h-e*g)-1) < 1e-7,(part,axes)
    row='1 '+str(ink)+' '+' '.join(f'{v:.9f}'.rstrip('0').rstrip('.') for v in [x,y,z,*m])+f' {part}.dat'
    assert row not in rows,row
    rows.append(row)
def start(page, caption):
    if any(s.startswith('1 ') for s in rows):rows.append('0 STEP')
    rows.append(f'0 // PDF p. {page} - {caption}')
rows=['0 Pattern Board Scanner',
      '0 Name: model.ldr','0 Author: ev3-rbf contributors',
      '0 // Design and instructions by Jerry Nicholls, February 2025',
      '0 // https://jander.me.uk/LEGO/resources/Scann3r.pdf',
      '0 // CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
      '0 // Reconstructed from the pictured pieces. Centres and attitudes inferred.',
      '0 // Inferred joints and static pose. See SOURCES.md.']
sides=(-1,1)

def side_frame(hand,front,depth):
    # S2 and S3 are separate, mirrored instructions, both marked x2.
    # The cross bores in the elbow are the outer pair of blue axle-pins.
    x=lambda n: hand*20*n
    dz=front*20
    axis='zxy' if front>0 else 'ZxY'
    start(2 if hand*front==-1 else 3,'Side support, lower rail and three black friction pins')
    put(40490,0,x(7),0,depth,'yzx')
    for n in (3,7,11):
        put(2780,0,x(n),0,depth+dz/2,'zxy')
    put(43093,1,x(8),0,depth+dz/2,axis)
    start(2 if hand*front==-1 else 3,'Turn the bent beam towards the outer end of the long upper rail')
    put(32009,0,x(16),0,depth+dz,'YzX' if hand<0 else 'YZx')
    put(43093,1,x(16),-80,depth+dz/2,axis)
    put(41239,0,x(12),-80,depth,'yzx')
    put(2780,0,x(7),-80,depth+dz/2,'zxy')
    start(2 if hand*front==-1 else 3,'Leave the two top corners of the 5 x 7 frame ready for the crosspiece')
    put(64179,71,x(5),-60,depth+dz,'xZy')

# F is the side which carries the worm drive motor.
# Camera of page 20 looks toward -Z, +X extends right.
def axis(sign):return 'xyz' if sign>0 else 'XyZ'
def fore(sign):return 'zxy' if sign>0 else 'ZxY'
def pinx(s,x,y,z,id=2780,c=0):put(id,c,s*x,y,z,axis(s))
def pinz(s,x,y,z,id=2780,c=0):put(id,c,x,y,s*z,fore(s))

def end(f):
    end_grid(f)
    for hand in sides:side_frame(hand,f,f*200)
    start(4 if f==-1 else 32,'Join the two side frames with a 15L beam')
    for h in sides:
        pinz(f,h*140,-120,210)
        if f>0:pinz(f,h*60,-120,220,6558,1)
        else:pinz(f,h*60,-120,210)
    put(32278,0,0,-120,f*200,'yzx')
    if f<0:
        start(5,'Two pins in the top of the right frame. Two more inside')
        put(2780,0,120,-130,-220,'yxZ')
        put(6558,1,80,-140,-220,'Yxz')
        for h in sides:pinz(f,h*60,-80,210)
        put(32278,0,0,-140,-220,'zyX')
        start(6,'Raise the locating pins and anchor the red tie')
        for x in (140,100,60,-20):put(2780,0,x,-150,-220,'yxZ')
    else:
        start(33,'Use the alternating holes of the front cap')
        put(2780,0,100,-130,220,'yxZ')
        for h in sides:pinz(f,h*60,-80,220,11214,72)
        put(71710,0,0,-140,220,'zyX')
        start(34,'Add the motor pins through the front cap')
        for x in (140,60,-20):put(2780,0,x,-150,220,'yxZ')
        for x in (-40,0):pinz(f,x,-140,230)
        for h in sides:pinz(f,h*80,-140,240,6558,1)
    put(43093,1,-60,-150,f*220,'Yxz')
    put(11214,72,-100,-140,f*220,'Yxz')
    put(32525,4,0,-80,f*200,'yzx')
    start(7 if f<0 else 35,'Three-hole spacers fill the open frames')
    for h in sides:
        put(32523,0,h*100,-80,f*220,'yzx')
        for x in (80,100,120):
            if f<0 and h>0 and x!=120:pinz(f,x,-80,220,6558,1)
            else:pinz(f,x*h,-80,210)
    if f<0:
        start(8,'Build the touch sensor bracket')
        put(42003,0,100,-160,-220,'zXY')
        pinz(1,120,-160,-230,43093,1)
        put(32526,4,120,-160,-240,'Xzy')
        for y in (-140,-100):pinz(f,120,y,250)
        start(9,'Turn the touch button up')
        put(95648,15,120,-120,-260,'zxy')
    else:
        for h in sides:
            put(32140,71,h*60,-80,240,'xzY' if h>0 else 'XZY')
            pinz(f,h*60,-140,250)

def gearbox(f):
    end_grid(f)
    start(11 if f<0 else 19,'Make a three-gear cassette. Use the short centre axle indicated')
    put(32524,72,0,-40,f*200,'yzx')
    for h in sides:
        pinz(f,h*60,-40,200,32054,71)
        pinz(f,h*60,-40,170,43093,1)
        put(55013,72,h*40,-40,130*f,fore(f),turn=True)
    pinz(f,0,-40,180 if f<0 else 170,24316 if f<0 else 87083,19 if f<0 else 72)
    put(3648,72,0,-40,f*180)
    for h in sides:put(10928,72,h*40,-40,f*180,turn=True)
    put(32524,72,0,-40,f*160,'yzx')
    if f<0:
        end_grid()
        start(12,'Join the red and dark axles using four smooth couplers')
        for h in sides:
            for z in (-40,40):put(59443,4,h*40,-40,z,turn=True)
            put(3705,4,h*40,-40,0,'zxy',turn=True)

def clamps(f):
    end_grid(f)
    start(18 if f<0 else 37,'Close the two H-frame corners with opposite brackets')
    for h in sides:
        put(32523,72,h*40,-40,f*220,'zxy')
        pinx(-h,-40,-60,f*220,11214,72)
        pinx(h,40,-20,f*220,6558,1)
        put(32140,71,h*20,-60,f*220,'ZXy' if f>0 else 'zxy')
        for z in (200,220):pinx(h,30,0,f*z)
def board_motor():
    end_grid(-1)
    start(13,'Motor D. Four outward axle pins and the upper retainer')
    put(99455,15,0,-40,130,'XyZ')
    for h in sides:
        for y in (-60,-20):pinx(h,30,y,120,43093,1)
    put(15100,0,0,-60,140,'YzX')
    for x,y in ((0,-60),(-20,-40),(20,-40)):pinz(1,x,y,130)
    for h in sides:
        for z in (60,100):pinx(h,30,0,z)
        put(32184,4,h*40,-40,120,'xyz')
        for z in (0,40):pinx(h,30,0,z)
        put(32525,72,h*40,0,100,'yxZ')
    end_grid(-1)
    start(14,'Lay the spine over the motor. Keep the socket accessible')
    for z in (-140,-100):put(2780,0,0,-70,z,'yxZ')
    put(32278,72,0,-80,0)
    put(6558,1,0,-60,-120)
    put(48989,71,0,-60,-120,'yzx')
    for h in sides:
        put(32140,71,h*20,0,-100,'ZxY')
    start(15,'Add the red two-hole links at the rear')
    for h in sides:
        put(6536,4,h*20,-40,-140,'zYx')
        put(43093,1,h*20,-40,-150,'zxy')
        pinx(-h,-30,0,-100,43093,1)
        for z in (-80,-20):pinx(h,30,0,z)
        put(32525,72,h*40,0,-120,'yxZ')
    start(16,'Use 7L splints across the bottom rail joints')
    for h in sides:
        put(32524,72,h*20,0,-20,'yxZ')

end(-1)
gearbox(-1)
board_motor()
clamps(-1)
gearbox(1)
end_grid()

def arm(h,f):
    y=-100
    start(21,'9L inside beam. Blue pin in the second hole from the edge')
    put(40490,0,h*100,y,f*60,'yzx')
    pinz(f,h*160,y,60,6558,1)
    for z in (40,80):put(43857,0,h*170,y,f*z,'yzx')
    pinz(f,h*180,y,60,32073,71)
    pinz(f,h*180,y,120,32054,71)
    put(32523,0,h*180,y,f*120,'yzx')
    for x in (160,200):pinz(f,h*x,y,130)
    put(40490,0,h*220,y,f*140,'yzx')
    put(15100,0,h*280,y,f*120,'zxy' if f>0 else 'ZxY')
    for x in (140,260):
        pinz(-f,h*x,y,-150,18651,0)
        for z in (125,155):put('32123b',14,h*x,y,f*z)

def rack(f):
    start(23,'Join the 16-stud bricks. The rack teeth will face down')
    put(32524,0,0,-100,f*150,'yzx')
    for h in sides:
        pinz(f,h*20,-100,170,6558,1)
        pinz(f,h*60,-100,160)
        put(3703,0,h*160,-90,f*170,'xYZ')
    put(4477,0,0,-82,f*170,'xYZ')
    put(3710,0,0,-114,f*170,'xYZ')
    start(24,'Add four plates and the eight outer pins')
    for h in sides:
        for x in (140,220):put(3710,0,h*x,-82,f*170,'xYZ')
        for x in (100,120,220,300):pinz(f,h*x,-100,180)
    start(25,'Three 11L red beams and six rack sections')
    for x in (-220,0,220):put(32525,4,x,-100,f*190,'yzx')
    for x in range(-200,201,80):put(3743,71,x,-74,f*170,'xYZ')

def rail(h):
    start(27,'Cap the short edge with a central 1 x 2 brick between the 1 x 8 bricks')
    for y in (-114,-82):
        put(3460,0,h*330,y,0,'zYx')
        for f in sides:put(3710,0,h*330,y,f*120,'zYx')
    put(3700,0,h*330,-90,0,'zYx')
    for f in sides:
        put(3702,0,h*330,-90,f*100,'zYx')
        pinx(-h,-310,-100,f*80,6558,1)
        for z in (60,100):
            pinx(-h,-310,-100,f*z,18651,0)
            put('32123b',14,h*315,-100,f*z,'zyX')
    start(28,'Seat the 13L rail. Lock the four axle ends with two thin liftarms')
    put(41239,0,h*300,-100,0,'yxZ')
    for f in sides:
        put(6632,0,h*285,-100,60*f,'Yxz' if f>0 else 'yxZ')
        pinx(h,290,-100,120*f)

for h in sides:arm(h,-1)
start(22,'Pin both 9L inner arms to the H frame. Fit the two red straight connectors')
put(64178,71,0,-100,0,'zyX')
for h in sides:
    for f in sides:
        for x in (40,100):pinz(f,h*x,-100,50)
    put(32034,4,h*180,-100,0)
for f in sides:rack(f)
for h in sides:arm(h,1)
for h in sides:rail(h)
start(30,'Bridge each corner on both faces and close the four rack ends')
for h in sides:
    for f in sides:
        for y in (-114,-82):put(3710,0,h*300,y,f*170,'xYZ')
        put(3743,71,h*280,-74,f*170,'xYZ')
end(1)
clamps(1)

def post(x,edge):
    # 5L upright protrudes one hole beyond the inside elbow.
    put(32526,0,x,-260,-100,'ZXy')
    for y in (-260,-200,-280):
        put(2780,0,(x+edge)/2,y,-100)
    put(32316,0,edge,-240,-100,'zxy')

start(38,'Overlap by three holes at the motor end and two at the switch end and add the four red sockets')
end_grid(-1)
put(40490,0,-100,-180,0,'yxZ')
for f in sides:
    end_grid(f)
    put(40490,0,-80,-180,140*f,'yxZ')
    for z in (60,80):put(2780,0,-90,-180,z*f)
    put(6558,1,-80,-180,220*f)
    for x in (-100,-60):put(32013,4,x,-180,f*220,'xzY')
end_grid(-1)
for z in (-140,-100,140):put(2780,0,-90,-180,z)
start(39,'Add the first upright and its 5L back plate')
post(-100,-80)
for f in sides:
    start(41 if f<0 else 43,'Bent side brace with two red feet')
    end_grid(f)
    put(32009,0,-280,-180,220*f,'yXz' if f>0 else 'yxZ')
    put(6558,1,-280,-120,f*220)
    put(4519,71,-280,-100,f*220)
    put(43093,1,-270,-180,f*60,'XyZ')
    for z in ((-80,-100,-140) if f<0 else (80,160)):
        put(2780,0,-270,-180,z)
    for x in (-300,-260):
        put(42003,4,x,-100,f*220,'zYx')
        pinz(f,x,-80,210,43093,1)
    if f<0:post(-260,-280)
end_grid(-1)
start(45,'Bridge the inner ends of the two bent braces')
put(40490,0,-260,-180,0,'yxZ')

def slope(pid,ink,x,v,d,axes):
    # The two support holes are 240 apart in Z and 100 apart vertically.
    # Slope length 260 LDU. Exact rational sine and cosine, no scale change.
    r=basis(axes)
    m=(*r[:3],*((12*a+5*b)/13 for a,b in zip(r[3:6],r[6:])),
                  *((-5*a+12*b)/13 for a,b in zip(r[3:6],r[6:])))
    put(pid,ink,x,-230+(12*v+5*d)/13,20+(-5*v+12*d)/13,m)

for h in (1,-1):
    start(46 if h>0 else 47,'Fit one sloping 15L beam to the two supports')
    slope(32278,0,-180+h*80,0,-10,'Yxz')
    for f in sides:
        face=('y' if h*f<0 else 'Y')+('z' if f>0 else 'Z')+('X' if h>0 else 'x')
        slope(55615,71,-180+h*60,0,-30+120*f,face)
start(48,'Tie both slopes together with 9L and 7L beams. Set four pins normal to the platform')
for f in sides:
    slope(40490 if f<0 else 32524,0,-180,0,-30+f*140,'yzx')
    for h in sides:slope(2780,0,-180+h*60,-10,-30+120*f,'yxZ')
start(49,'Seat the EV3 with the numbered sockets facing down the slope')
slope(95646,15,-180,-100,-30,'XyZ')

def guard(f):
    put(87086 if f<0 else 87080,4,40,-160,f*220,'zyX')
    put(18651,0,60,-180,200*f)
    for x in (60,140):
        if f<0:put(42003,4,x,-180,-180,'xzY')
        else:put(6536,4,x,-180,200,'xZy')
    put(32034,4,100,-180,200*f,'zyX')
    put(32062,4,130,-180,200*f)

end_grid(-1)
start(50,'Make the rear end of the scan bridge. Leave the long blue ends up')
guard(-1)
for x in (60,140):
    for z in (-180,-160,-140,-20):put(6558,1,x,-180,z,'Yxz')
    put(32525,4,x,-160,-120)
    put(32278,4,x,-180,0)

start(51,'Pivot the elbow on the tan pin and add the two grey eyes')
def rocker(pid,ink,v,w,axes):
    # The horizontal run to the switch is 40, the rise to the link 10.
    # Locate the lower grey eye on the centre of the red button.
    m=basis(axes)
    d=17**.5
    r=(*m[:3],*((4*a+b)/d for a,b in zip(m[3:6],m[6:])),
                *((-a+4*b)/d for a,b in zip(m[3:6],m[6:])))
    put(pid,ink,100,-200+(4*v+w)/d,-220+(-v+4*w)/d,r)
put('32556a',19,100,-200,-220)
rocker(32014,4,0,0,'xyz')
for x in (80,120):put(15100,0,x,-200,-220,'yxZ')
put(32316,0,100,-180,-220,'zyX')
for x in (60,140):
    put(2780,0,x,-190,-220,'Yxz')
    put(32525,4,x,-200,-120)
rocker(32062,4,-30,0,'yxZ')
rocker(3713,4,-40,0,'zxy')
rocker(22961,71,0,-10*17**.5,'zxy')
put(3673,71,90,-210,-260)
put(22961,71,80,-210,-260,'yxZ')

start(52,'Close the top at the switch end, keep the forward end open')
for x in (60,140):
    for z in (0,140,160):put(6558,1,x,-180,z,'Yxz')
    put(32525,4,x,-160,100)

end_grid()
start(53,'Link the three 6L worms end to end. Leave the motor end hollow')
for z in (-120,0,120):
    put(73763,71,100,-180,z,worm=True)
    put(32062,4,100,-180,z-60,'zxy',worm=True)

# Orthographic crop p. 60 places the nut towards the switch.
# The helix advances 4 LDU per 18 degrees. With the shaft at +9
# degrees, move the whole head 2 LDU towards the switch for engagement.
cz=-72
start(54,'Pair the thin red uprights. Trap the yellow half bushes inside')
def ladder(y,colour):
    put(32184,colour,100,y,cz,'xZy')
    for f in sides:
        put(32073,14,100,y,cz+20*f)
        for x in (85,115):put('32123b',14,x,y,cz+20*f,'zyX')
ladder(-140,0)
for h in sides:
    for f in sides:put(11478,4,100+h*25,-180,cz+20*f,'zxy')
    put(15100,0,100+h*20,-140,cz,axis(h))
    put(32316,0,100+h*40,-140,cz,'yxZ')
for x in (80,100,120):put(4274,1,x,-150,cz,'Yxz')

start(55,'Sandwich the threaded nut between plates. Keep the two small black holes level')
put(34103,0,100,-158,cz)
put(3023,0,100,-158,cz+20)
put(73764,0,100,-198,cz+10)
put(3623,0,100,-206,cz)
put(3069,0,100,-206,cz+20)
for x in (80,120):put(6541,0,x,-230,cz,'zyX')
start(56,'Fit both yellow axles through the red top crosspiece. Blue tips point in')
ladder(-220,4)
for h in sides:
    put(32316,0,100+h*40,-220,cz,'yxZ')
    put(2780,0,100+h*30,-220,cz)
    for f in sides:
        put(43093,1,100+h*30,-220,cz+40*f,axis(-h))
for f in sides:put(32034,4,100,-220,cz+40*f,'yzx')

start(57,'Link the elbows and turn both black axle ends up')
put(4519,71,100,-240,cz,'zxy')
for f in sides:
    put(32014,4,100,-240,cz+40*f,'yxZ' if f<0 else 'Yxz')
    put(10197,0,60,-240,cz+40*f,'ZXy')
    put(2780,0,100,-230,cz+40*f,'yxZ')
start(58,'Put the lens down and the cable socket up. Secure both cheeks')
put(95650,15,40,-210,cz,'ZxY')
for y in (-190,-230):put(6558,1,40,y,cz,'zxy')
for f in sides:
    put(32316,0,40,-230,cz+20*f,'Xzy')
    for y in (-250,-270):put(2780,0,40,y,cz+30*f,'zxy')
    put(32291,0,60,-260,cz+40*f,'yXz')

end_grid(1)
start(61,'Feed the worm through the nut before closing the motor end of the bridge')
guard(1)
for x in (60,140):
    put(32525,4,x,-200,120)

start(64,'Motor A. Face both sets of bevel teeth into the fork. Insert the 7L shaft through the gear and bushes')
put(32523,72,40,-180,260,'yxZ')
for z in (240,280):put(11214,72,40,-180,z)
put(99455,15,30,-180,260,'zyX')
put(3705,0,50,-180,260)
put(87408,0,50,-180,260,'yXz')
# Origin offsets differ on the two LDraw bevels. Teeth on the 12T
# face -X towards the cross shaft. The 20T teeth face +Z towards the knob.
put(6589,19,73,-180,260,'Zyx')
put('32123b',71,85,-180,260,'zyX')
put(44294,71,100,-180,240,'zxy',worm=True)
put(32198,19,100,-180,243,'XyZ',worm=True)
put(3713,4,100,-180,260,worm=True)
put('32123b',71,100,-180,275,worm=True)
put(32072,0,100,-180,300,worm=True)
put(3713,4,100,-180,220,worm=True)
start(65,'Slide the grey beam between the motor tabs. Fit the two stop pins')
put(40490,71,0,-140,260,'yzx')
for x in (-40,0):put(32054,71,x,-140,280,'ZxY')

end_grid()
start(67,'Lay the green 16 x 32 baseplate flat')
put(3857,2,0,-114,0)
# Page 68. Camera: +X right/down, +Z left/down.
# Four white positions per 4 x 4 square. In the first drawing only the last
# four columns are occupied. The remaining seven repeats add 112 plates.
for band in range(7,-1,-1):
    if band==7:start(68,'Make the first sixteen dots across the right end')
    if band==6:start(68,'Repeat this four-column motif seven times')
    for col,off in enumerate((0,2,1,3)):
        for line in range(4):
            put(6141,15,20*(band*4+col)-310,-122,20*(line*4+off)-150)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from fieldguide import library, prepare
import json
import subprocess
from zipfile import ZipFile
PAGE = 'https://jander.me.uk/LEGO/resources/Scann3r.pdf'
LICENCE = 'https://creativecommons.org/licenses/by-nc-sa/4.0/'
OWNER = 'Original design by Jerry Nicholls. CAD adaptation by ev3-rbf contributors.'
TITLE = 'Pattern Board Scanner'

def write(name, text):
    (HERE/name).write_text(text.rstrip()+'\n',encoding='utf-8',newline='\n')

def inventory(placements, names, colours):
    # Allocate matching colours first and never offer the same kit piece twice.
    stock = json.loads((HERE/'kit.json').read_text(encoding='utf-8'))
    counts = Counter((pid,c) for pid,c,*_ in placements)
    requested = [(pid,c,q) for (pid,c),q in sorted(counts.items())]
    assert sorted(requested) == sorted((str(p),c,q) for q,p,c in
        json.loads((HERE/'tally.json').read_text(encoding='utf-8')))
    table = ['# '+TITLE+' · '+str(len(placements)),'',
        'Colours use LDraw codes. The 45544 column shows the entire stock for the design once. '
        'The three right columns divide each requested quantity into exact matches, other kit colours and additional pieces.',
        '', '| Qty | LDraw | Part | Colour | 45544 qty × colour (survey page / item) | Match | Other | Extra |',
        '|---:|---|---|---|---|---:|---:|---:|']
    exact = {}
    remain = Counter()
    refs = {}
    for pid,c,q in requested:
        if pid not in refs:
            items = stock.get(pid,[])
            refs[pid] = ', '.join(f'{n} × {t} ({page} / {item})' for n,t,page,item in items) or '0'
            remain[pid] = sum(n for n,*_ in items)
        exact[pid,c] = min(q,sum(n for n,t,*_ in stock.get(pid,[]) if c==t))
        remain[pid] -= exact[pid,c]
    numbers = []
    for pid,c,q in requested:
        a = exact[pid,c]
        b = min(remain[pid],q-a)
        remain[pid] -= b
        extra = q-a-b
        numbers.append([pid,c,q,a,b,extra])
        table.append(f'| {q} | {pid} | {names[pid]} | {c} · {colours[c]} | {refs.pop(pid,"↳")} | {a} | {b} | {extra} |')
    totals = [sum(col) for col in list(zip(*numbers))[2:]]
    table.append('| '+str(totals[0])+' | | **Total** | | | '+' | '.join(map(str,totals[1:]))+' |')
    write('parts.md','\n'.join(table))
    write('stock.json',json.dumps(numbers,ensure_ascii=False))
    print('Requested, exact colour, alternate colour, extra',totals,flush=True)

def export():
    write('model.ldr','\n'.join(rows))
    placements = []
    for row in rows:
        if not row.startswith('1 '):continue
        a=row.split()
        placements.append([a[14][:-4],int(a[1]),list(map(float,a[2:5])),list(map(float,a[5:14]))])
    assert len(placements)==718
    prefix = HERE.name+'-'
    prepare.BUILD = Path(sys.argv[1]).resolve()
    names,colours = library(HERE,{r[0] for r in placements},prefix)
    with ZipFile(prepare.BUILD/'ldraw-library.zip') as archive:
        for pid,name in names.items():
            if name.startswith('Moved to '):
                target=name.split()[-1]
                data=archive.read(f'ldraw/parts/{target}.dat').decode('utf-8','replace')
                names[pid]=' '.join(data.splitlines()[0][2:].split()) + ' ('+target+')'
    inventory(placements,names,colours)
    meta = dict(Source=PAGE, Copyright=OWNER, License='Design CC BY-NC-SA 4.0 '+LICENCE+
        ' | LDraw parts CC BY 2.0 or 4.0 per credits.json',
        Description='Static reconstruction. Detail views show selected parts.')
    jobs=[]
    def plate(file,eye,selected,delta=None):
        eye=[-eye[0],*eye[1:]]
        group=[]
        for k in selected:
            pid,c,point,matrix=placements[k-1]
            d=(delta or {}).get(k,(0,0,0))
            group.append([pid,c,[a+b for a,b in zip(point,d)],matrix])
        jobs.append([file+'.png',eye,group,0,1728])

    plate('cover',[1,-.66,1],range(1,719))
    plate('sensor',[.52,-.45,1],range(505,565))
    plate('shafts',[.59,-1,.24],[*range(52,70),70,*range(124,136)])
    plate('feed',[.67,.89,1],range(136,335))
    plate('rocker',[-.45,-.35,-1],[*range(46,52),*range(477,491)])
    plate('worm',[.38,-.68,1],[*range(459,465),*range(499,505),525,*range(565,571),*range(573,587)])
    # PDF p. 64, diagrams 5, 6 and 7. Expose both tooth faces.
    plate('pinion',[1,-.55,.48],range(577,581))
    plate('cross-axle',[.55,-1,.83],range(577,587),{585:(0,0,36),586:(0,0,-77)})
    plate('bevels',[.58,-1,-.2],[577,*range(579,587)])
    plate('motor',[.9,.54,.5],[*range(355,386),*range(573,590)],{k:(0,0,70) for k in range(573,590)})
    plate('spacers',[-.67,-.5,-1],[*range(91,110)],{k:(0,0,-50) for k in (99,105)})
    plate('nut',[-.45,-.36,1],range(505,547),{k:(0,-92,0) for k in range(530,547)}|{k:(0,-46,0) for k in range(523,530)})
    plate('support',[.65,.4,.87],range(398,459),{458:(0,-72,30)})
    plate('rack',[.66,.56,.94],range(136,153))
    plate('bush-first',[.71,-.52,.82],range(52,64),{k:(0,0,46) for k in (54,57,63)})
    plate('bush',[.71,-.52,-.82],range(124,136),{k:(0,0,-46) for k in (126,129,135)})
    plate('bare',[1,-.64,1],range(1,590))
    plate('left',[-.84,-.45,-1],range(1,719))

    subprocess.run(['node',str(HERE.parent/'fieldplates.cjs'),
        str(prepare.BUILD/(prefix+'cad.json')),str(HERE)],input=json.dumps([meta,jobs]).encode(),check=True)
    for name,*_ in jobs:
        assert b'Source\0'+PAGE.encode() in (HERE/name).read_bytes(),name
    print(len(placements),'placements,',len(jobs),'CAD views')

if __name__=='__main__':
    export()
