"""Braill3 Mk2. Jerry Nicholls, November 2025, CC BY-NC-SA 4.0. Coordinates inferred from the PDF."""
from pathlib import Path
from collections import Counter
import sys

def basis(code):
    cols = [[(1 if k.islower() else -1)*int(k.lower()==d) for d in 'xyz'] for k in code]
    return sum(zip(*cols), ())

def put(part, ink, x,y,z, axes='xyz'):
    m = basis(axes) if isinstance(axes,str) else axes
    a,b,c,d,e,f,g,h,i=m
    assert a*(e*i-f*h)+b*(f*g-d*i)+c*(d*h-e*g)==1,(part,axes)
    row='1 '+str(ink)+' '+' '.join(f'{v:g}' for v in [x,y,z,*m])+f' {part}.dat'
    assert row not in rows,row
    rows.append(row)
def start(page, caption):
    if any(s.startswith('1 ') for s in rows):rows.append('0 STEP')
    rows.append(f'0 // PDF p. {page} - {caption}')
rows=['0 Braill3 Mk2',
      '0 Name: model.ldr','0 Author: ev3-rbf contributors',
      '0 // Design and instructions by Jerry Nicholls',
      '0 // https://jander.me.uk/LEGO/resources/Braill3-Mk2.pdf',
      '0 // CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
      '0 // Inferred transforms and static pose. See SOURCES.md.']
sides=(-1,1)
def module(x, page):
    start(page,'Fit four black pins in a dark blue 3 x 11 panel')
    put(15458,272,x,0,0,'zyX')
    for sx in sides:
        for sz in sides:
            put(2780,0,x+sx*20,-10,sz*80,'yxZ')
    start(page,'Fit blue 3L pins in the outer holes at the two ends')
    for sx in sides:
        for sz in sides:
            put(6558,1,x+sx*20,0,sz*120,'zxy' if sz>0 else 'ZxY')
    start(page,'Add the parallel 9L beams to the four exposed pins')
    for sx in sides:put(40490,71,x+sx*20,-20,0)


def ax(h):return 'xyz' if h>0 else 'XyZ'
def az(f):return 'zxy' if f>0 else 'ZxY'
def pinx(h,x,y,z,pid=2780,c=0):put(pid,c,h*x,y,z,ax(h))
def pinz(f,x,y,z,pid=2780,c=0):put(pid,c,x,y,f*z,az(f))

def outer_rail(h,f):
    start(3 if h<0 else 6,'Place two neighbouring pins on the outer 15L rail')
    put(32278,72,h*190,0,f*140,'yzx')
    for x in (270,290):pinz(f,h*x,0,150)
    put(42003,71,h*290,0,f*160,'YXZ' if h>0 else 'yxZ')
    put(43093,1,h*310,-10,f*160,'yxZ')
def middle(f):
    start(4 if f<0 else 18,'Overlap the three side rails, keeping the face with the two end pins out')
    put(32278,72,-10,0,f*120,'yzx')
    for x in (-150,130):pinz(f,x,0,130)

for x in (-70,70):module(x,2)
outer_rail(-1,-1)
middle(-1)
for h in sides:
    start(5 if h<0 else 8,'Outer panel with two small grey elbows')
    x=210*h
    module(x,5 if h<0 else 8)
    for f in sides:put(32523,72,x,0,f*120,'yzx')
    for d in sides:
        put(43093,1,x+d*30,0,0,ax(d))
        # Pages 7, 9 and 17. The two high tips face opposite ends.
        inner=d!=h
        put(2780,0,x+d*30,0,60 if inner else -60)
        put(32140,71,x+d*40,0,0,'Yxz' if inner else 'YXZ')
    if h<0:outer_rail(1,-1)

def end(h):
    start(10 if h>0 else 19,'End panel and fixed H frame')
    x=330*h
    edge=350*h
    put(15458,272,x,0,0,'zyX')
    for f in sides:
        for dx in (-20,20):put(2780,0,x+dx,-10,f*80,'yxZ')
        for a in (310,330):pinz(f,h*a,0,120,6558,1)
    put(64178,71,edge,-60,0,'yxZ')
    for f in sides:
        put(2780,0,edge,-30,40*f,'yxZ')
        for y in (-40,-80):pinz(f,edge,y,70)
        if h>0 and f>0:put(32526,0,430,-40,80,'YzX')
        else:put(32523,0,edge,-60,80*f,'Xzy')
    put(32316,0,edge,-40,0)
    for f in sides:
        for y in (-40,-80):
            put(15100,0,edge,y,f*100,'yzx' if y==-40 else 'YzX')
            pinz(f,edge,y,120,6558,1)
    start(11 if h>0 else 20,'Lock the vertical elbows and add the stop bushes at the top')
    for f in sides:
        put(32526,0,edge,-80,f*120,'Xzy' if h>0 else 'xZy')
        pinz(f,edge,0,120,11214,72)
    pinx(h,360,-100,-60)
    for z in (20,60):pinx(h,350,-100,z,32054,71)
    if h<0:
        put(32524,0,-370,-100,0,'yxZ')
        put(55013,72,-300,-100,-20,'XyZ')

def shaft_end(h):
    start(15 if h>0 else 21,'Fit the 24-tooth rack gear and lock it with the outside beam')
    for z in (20,60):pinx(h,320,-100,z,43093,1)
    put(3648,72,330*h,-100,-20,'zyX')
    put(32316,71,310*h,-100,20,'yxZ')
    if h<0:put(59443,4,-220,-100,-20,'zyX')

end(1)
start(12,'Motor and pinion. Put the tan axle pin inside before inserting the long shaft')
put(99455,15,410,-100,50)
for x in (390,430):put(2780,0,x,-100,50,'zxy')
for y in (-80,-120):put(2780,0,380,y,60)
put(4519,71,410,-100,40,'zxy')
put(32523,0,370,-100,60,'zxy')
put(63869,0,410,-60,100)
put(4519,71,410,-60,100)
put(64179,71,410,-100,-20)
put(6589,19,410,-100,23)
put('32123b',14,410,-100,15)
put(3749,19,440,-100,-20,'XyZ')
put(59443,4,420,-100,-20,'zyX')
start(13,'Centre the 36-tooth wheel on the long axle')
put(32498,72,390,-100,-20,'zyX')
put(50450,0,100,-100,-20)
start(14,'Close the gearbox on the frame and add two red ties')
for z in (-80,40):
    put(43857,4,360,-120,z,'zyX')
    for x in (350,370):put(2780,0,x,-110,z,'yxZ')
for x in (390,430):put(32054,71,x,-40,100,'ZxY')
shaft_end(1)
middle(1)
for h in sides:outer_rail(h,1)
end(-1)
shaft_end(-1)

start(24,'Build four slide rails. Each foot has two short vertical pins')
for h in sides:
    for f in sides:
        put(32278,0,310*h,-20,220*f)
        for z in (320,360):put(2780,0,310*h,-10,f*z,'yxZ')
        put(32523,0,310*h,0,340*f)

def tray_end(f):
    start(27 if f>0 else 43,'Four central lap pins, then the two full-width halves')
    put(32278,72,-10,-40,360*f,'yzx')
    for x in (-150,-10,10,130):pinz(f,x,-40,350)
    for h in sides:
        put(32278,72,150*h,-40,340*f,'yzx')
        ori=('y' if h*f>0 else 'Y')+('x' if h>0 else 'X')+('Z' if f>0 else 'z')
        put(55615,71,290*h,-40,320*f,ori)
        pinx(h,310,-40,300*f,6558,1)
        if f>0:
            pinz(f,270*h,-40,340,6558,1)
            pinz(f,230*h,-40,350)
            put(63869,0,250*h,-60,360*f)
        else:pinz(f,270*h,-40,330)
def flat_bar(x,p):
    outside=abs(x)==210
    start(p,'Centre the six 3L pins and the two short spacer beams')
    put(32278,72,x,-40,0,'yxZ')
    for f in sides:
        for z in (20,40,140):put(6558,1,x,-40,z*f)
        put(32523,72,x+20*f,-40,0,'yxZ')
    start(p+1,'Close the long white sides around the two end eyes')
    for f in sides:
        put(32278,15,x-20,-40,f*180,'yxZ')
        put(87082,71,x,-40,320*f,'xZy')
        if f>0:put(48989,71,x,-40,280,'yzx')
        else:
            put(42003,71,x,-40,-280,'yzx')
            for z in (-260,-280):put(6558,1,x,-40,z)
        put(32278,15,x+20,-40,f*180,'yxZ')
        if outside:pinz(f,x,-40,330)
        else:pinz(f,x,-40,340,6558,1)
    start(p+3,'Add the vertical axle pin at the tie end')
    put(43093,1,x,-50,-300,'yxZ')
    if outside:
        h=x//210
        # Pages 32, 40 and 51. The stops sit on opposite faces.
        for z in (-240,220):
            sign=h if z<0 else -h
            xpin=h*210+sign*30
            put(43093,1,xpin,-40,z,ax(sign))
            put(2780,0,xpin,-40,z+60*(1 if z>0 else -1),ax(sign))
        put(32140,71,250*h,-40,-240,'yxZ')
def side_rack(h):
    x=330*h
    start(45,'Under each rack, lap two long Technic bricks across the short centre brick')
    for f in sides:
        put(3703,0,x,-50,200*f,'zyX')
        put(3023,0,x,-58,340*f,'zyX')
        for z in (80,240):put(3460,0,x,-58,f*z,'zyX')
    put(3701,0,x,-50,0,'zyX')
    start(46,'Seat nine rack sections. Pin on the three side beams')
    for z in range(-320,321,80):put(3743,71,x,-66,z,'zyX')
    for f in sides:
        for z in (20,60,120,140,340):pinx(h,320,-40,z*f)
        put(32525,72,x-20*h,-40,240*f,'yxZ')
    put(41239,72,x-20*h,-40,0,'yxZ')
tray_first=sum(s.startswith('1 ') for s in rows)+1
tray_end(1)
for x in (-210,210):flat_bar(x,29)
for x in (-70,70):flat_bar(x,35)
start(42,'Bridge adjacent rows with the two white 11L ties')
for h in sides:put(32525,15,h*150,-60,-300,'zyX')
tray_end(-1)
for h in sides:side_rack(h)
start(51,'Drop the tray onto the rails before fitting the last two stops')
for h in sides:put(32140,71,170*h,-40,220,'yXz')
tray_last=sum(s.startswith('1 ') for s in rows)

# In the view from the motor socket on page 50 the white ties are near.
# Half a tooth of Z offset phases both 24-tooth gears without changing
# their key angles. Rotate this complete free-running tray about Y.
def orient_tray():
    p=0
    for i,s in enumerate(rows):
        if not s.startswith('1 '):continue
        p+=1
        if p<tray_first:continue
        a=s.split()
        for j in (2,4,5,6,7,11,12,13):a[j]=str(-int(a[j]))
        a[4]=str(int(a[4])+4)
        rows[i]=' '.join(a)
orient_tray()

def plated(y,z,widths):
    x=-390
    for n in widths:
        put({2:3023,4:3710,6:3666,8:3460}[n],0,x+10*n,y,z)
        x+=20*n
def bridge(f):
    z=120*f
    p=52 if f<0 else 64
    start(p,'Pin the lower span together on a 15L beam')
    put(32278,0,10,-140,140*f,'yzx')
    for h in sides:
        for dx in (60,100,140):pinz(f,10+h*dx,-140,130)
    put(3702,0,10,-150,z)
    put(3703,0,-230,-150,z)
    if f<0:put(3703,0,250,-150,z)
    else:put(32018,0,230,-150,z)
    start(p+1,'Stagger the two layers of plates')
    plated(-158,z,[4,8,8,8,8,4] if f<0 else [4,8,8,8,8,2])
    plated(-166,z,[2,6,8,8,8,6,2] if f<0 else [2,6,8,8,8,6])
    start(p+3,'Add the upper course and the two inside locating pins')
    for h in sides:
        put(3702,0,10+h*320,-190,z)
        pinz(f,h*350,-180,110)
        put(3701,0,10+h*200,-190,z)
    put(3703,0,10,-190,z)
    plated(-198,z,[2]+9*[4]+[2])
    start(p+6,'Check the rack seam every four studs')
    for x in range(-350,371,80):put(3743,71,x,-206,z)
    for h in sides:
        start(p+7,'Put the axle ends through the tips of the dogleg beams')
        for x,y in ((310,-180),(350,-140)):pinz(f,x*h,y,120,6558,1)
        put(11214,72,270*h,-180,z,az(f))
        put(32009,0,350*h,-180,140*f,'XZY' if h>0 else 'xzY')
    start(p+9,'Turn over. Add the two short L brackets and the 13L beam')
    for h in sides:
        put(32526,72,270*h,-180,100*f,'yzx' if h>0 else 'yZX')
    put(41239,72,-130,-180,100*f,'yzx')
    for x in (-250,-210,-170,-130,-70,-10):pinz(f,x,-180,110)

bridge(-1)
bridge(1)
start(76,'Make the two red cable clips. The one closer to the motor has a right-angle foot')
for x in (210,50):
    put(32013,4,x,-180,160,'yXz')
    put(43093,1,x,-180,130,'zxy')
    put(43093,1,x,-170,160,'yxZ')
    if x==210:
        put(32014,4,x,-140,160)
        put(43093,1,x,-140,130,'zxy')
    else:
        put(32013,4,x,-140,160,'zxy')
        put(2780,0,x,-140,150,'zxy')

# Reader coordinates on the page 80 drive shaft. Y increases towards
# the tips. The whole carriage is translated after its steps are assembled.
reader_first=sum(s.startswith('1 ') for s in rows)+1
start(78,'Two retracted actuators. Key the small bevels before adding the long shaft')
for h in sides:
    x=h*40
    put('61927-f1',72,x,0,0,'xzY')
    put(61904,72,x,0,0,'xzY')
    put(4519,71,x,10,0,'yxZ')
    put(6589,19,x,27,0,'xzY')
    put('32123b',14,x,35,0,'xzY')
start(79,'Lock the two cross blocks in each inner pair, then fit the long yellow axles and bushes')
def crosspair(x):
    for y in (-190,-170):put(32184,0,x,y,-20,'xzY')
    put(2780,0,x,-180,-20,'yxZ')
for h in sides:crosspair(h*20)
for y in (-190,-170):
    put(44294,14,0,y,0)
    put(3713,4,0,y,0,'zyX')
for h in sides:put(4519,14,h*40,-170,-40)
start(80,'Join both mounts. Keep the 20-tooth bevels on corresponding sides')
put(60485,14,0,10,20)
put(3706,4,0,-10,20)
for y in (10,-10):put(62462,4,0,y,20)
for h in sides:put('32123b',14,h*65,10,20,'zyX')
put(3707,0,-10,50,0)
for h in sides:put(32198,19,40*h-13,50,0,'yzx')

def button(h):
    start({1:81,0:83,-1:84}[h],'Touch sensor and follower. The centre axle projects farther')
    x=60*h
    put(95648,15,x,-50,-40,'xzY')
    put(99008 if h else 44294,19 if h else 14,x,50 if h else 80,-80,'yxZ')
    put('32123b',14,x,35,-80,'xzY')
    if h:
        pinx(h,40,-50,-40,11214,72)
        pinx(h,60,-70,-40,6558,1)
        put(40490,0,40*h,-110,-40,'zxy')
        pinx(h,30,-110,-40)
        put(43093,1,h*30,-190,-40,ax(-h))
        put(32316,0,20*h,-70,-40,'zxy')
    else:
        for y in (-30,-70):put(6558,1,0,y,-40)
button(1)
crosspair(60)
button(0)
button(-1)
crosspair(-60)
for h in sides:
    start(87 if h>0 else 88,'Prepare the long black side with the red split connector facing out')
    put(32278,0,h*80,-50,-40,'zxy')
    put(11214,72,80*h,-190,-40,ax(-h))
    for y in (-110,-50):pinx(h,90,y,-40)
    pinx(h,80,-30,-40,6558,1)
    for y in (-10,10,90):pinx(h,90,y,-40,43093,1)
    put(32316,0,100*h,-150,-40,'zxy')
    put(41678,4,100*h,-40,-60,'yxZ')

start(90,'Fit the two offset followers between the red rails')
for y in (50,110):put(32525,4,0,y,-80,'zyX')
for h in sides:
    x=h*100
    put(4519,71,x,50,-80,'yxZ')
    put(32054,4,x,10,-80,'Yxz')
    put(32054,4,x,90,-80,'yxZ')
    for y in (-10,10,90):put(42003,4,x,y,-60,'xZy')
    put(18651,0,h*40,70,-80,'yxZ')
    for y in (75,85):put(6632,4,h*20,y,-80,'zyX' if h<0 else 'Zyx')
    put(99008,19,h*20,110,-80,'yxZ')

def side_plate(h):
    x=h*100
    start(91 if h>0 else 94,'Add the outer dogleg and lower arm')
    put(32009,0,80*h,10,-20,'zxy')
    put(43093,1,90*h,10,60,ax(-h))
    pinx(h,90,10,40)
    for y in (-30,-90):pinx(h,90,y,-20)
    put(11214,72,x,-150,-20,ax(-h))
    put(32526,71,x,90,20,'zXY')
    put(32278,0,x,-50,-20,'zxy')
    for y in (-190,-110):pinx(h,110,y,-20)
    for y in (30,70):pinx(h,110,y,20)
    pinx(h,90,-70,-20)
    put(60484,4,120*h,-190,-20,'yxZ')
    put(60484,4,120*h,-130,-60,'yXz')
    if h>0:put(32054,71,100,-50,-20,'XyZ')
    for y in (-210,-170,-130):pinx(h,110,y,-60)
side_plate(1)
start(92,'Use all three exposed pins at each end of the white 5 x 11 panel')
put(64782,15,0,-170,-60,'xzY')
side_plate(-1)
def pod(h):
    start(95 if h>0 else 96,'Make paired angle units and mount the red 11L tie')
    x=120*h
    for f in sides:
        put(55615,71,x,30,f*60-40,'xYZ' if f>0 else 'XYz')
        put(2780,0,x,20,f*40-40,'yxZ')
        put(2780,0,x,50,f*70-40,'zxy')
        put(32140,4,x,90,f*80-40,'XZY' if h>0 else 'xzY')
    put(32525,4,x,10,-40)
    for f in sides:put(6558,1,x,10,f*100-40,'yxZ')
    put(15100,0,100*h,30,-60,ax(h))
    put(55013,72,100*h,-40,-60,'yxZ')
pod(1)
pod(-1)
start(101,'Fit the 15L rail first, then the 13L crosspiece and the two red short axles')
for f in sides:
    z=f*100-40
    put(32278,71,0,30,z,'zyX')
    put(43093,1,140,20,z,'Yxz')
    put(6536,71,140,10,z,'yxZ')
    put(41239,71,0,110,z,'zyX')
    for h in sides:
        for a in (80,100):put(2780,0,a*h,100,z,'yxZ')
        put(42003,71,100*h,90,z,'zXY' if h>0 else 'zxy')
        put(32062,4,h*120,90,z-10*f,'zxy')

def upper(h):
    start(105 if h<0 else 108,'Add the second red upright. The drive ends differ')
    x=h*120
    put(32278,4,x,-10,-40)
    put(55615,71,x,-30,40,'XyZ')
    if h<0:
        for y in (-30,-70):pinx(h,120,y,40,6558,1)
    else:
        put(43093,1,150,-30,40,'XyZ')
        pinx(h,110,-70,40)
        put(32054,71,120,-30,40,'XyZ')
        put(87082,71,140,-30,0)
    put(32524,0,h*100,-90,40,'zxy')
    for y in (-90,-150,-170,-250):pinx(h,110,y,40)
    put(40490,0,x,-170,40,'zxy')
    put(32526,0,h*100,-170,40,'zXY')
for h in sides:upper(h)
start(111,'Seat the black 13L rails on the exposed grey pin pairs')
for y in (-30,-70):
    put(41239,0,0,y,60,'yzx')
    for h in sides:put(43093,1,h*80,y,70,'zxy')
for h in sides:
    put(32184,4,80*h,-50,80,'zYx')
    pinx(h,90,-50,80)

start(112,'Swing the two 7L supports to match the holes on the brick')
for h in sides:
    put(32524,0,100*h,-86,128,(0,1,0,-.8,0,-.6,-.6,0,.8))

start(113,'Traverse drive. Centre the grey 7L shaft and add the two red joiners')
put(99455,15,160,-40,-40,'xzY')
for z in (-60,-20):put(43093,1,160,-40,z,'yxZ')
put(43093,1,130,-50,-20,'XyZ')
put(4519,71,160,-30,-40,'yxZ')
put(87408,0,160,-40,-40,'xYZ')
put(32270,72,160,-10,-40,'xzY')
put(44294,71,160,10,-40,'zxy')
put(6589,19,160,10,-53,'xYZ')
for f in sides:put(59443,4,160,10,70*f-40)
put(32526,71,160,-110,0,'zxy')
for y in (-70,-110):put(32054,71,140,y,0)
start(115,'Lift drive. Leave the bevel shaft free to meet the 8L axle')
put(99455,15,-160,0,0,'xzY')
for z in (-20,20):
    put(2780,0,-190,-10,z)
for x in (-180,-140):put(43093,1,x,0,0,'yxZ')
put(4519,71,-160,10,0,'yxZ')
put(87408,0,-160,0,0,'ZYX')
put(32270,72,-160,30,0,'xzY')
put(32002,19,-190,30,0)
put(60484,4,-200,30,0,'zXY')
put(32073,71,-140,50,0)
put(6589,19,-173,50,0,'zyX')
put(59443,4,-90,50,0,'zyX')
start(117,'EV3 screen above buttons. Insert the four red pins in the rear row of side holes')
# The six front and two intermediate holes remain open on each side.
# Pages 117 and 125 select the rear holes at local Y 40 and Z +/-80.
put(95646,15,0,-210,160,(-1,0,0,0,.6,-.8,0,-.8,-.6))
for h in sides:
    for y,z in ((-250,80),(-122,176)):
        put(32054,4,100*h,y,z,ax(-h))

start(120,'Keep the two long guide beams facing the ends with the black gear eyes')
for f in sides:
    z=140*f-40
    put(32278,0,20,30,z,'zyX')
    for h in sides:
        put(6558,1,h*120,10,z,'yxZ')
        put(43093,1,h*100,20,z,'Yxz')
        put(43857,0,h*110,10,z,'zyX')
    put(15100,0,160,10,z,'yzx')
    put(3705,4,160,10,110*f-40,'zxy')
    put(3647,72,160,10,120*f-40,'xyz' if f>0 else 'xYZ')

reader_last=sum(s.startswith('1 ') for s in rows)
def offset_reader(x,y,z):
    p=0
    for i,s in enumerate(rows):
        if not s.startswith('1 '):continue
        p+=1
        if p<reader_first:continue
        a=s.split()
        for j,d in enumerate((x,y,z)):a[j+2]=f'{float(a[j+2])+d:g}'
        rows[i]=' '.join(a)
offset_reader(-158,-230,40)

start(126,'Install the two inner guide beams after placing the carriage on the fixed bridge')
for f in sides:
    put(41239,72,130,-180,f*100,'yzx')
    for x in (10,70,150,190,230):pinz(f,x,-180,110)
# The source inventory on page 139 does not include the 32 x 32 sample board
# or its Braille bricks. Keep the card as an independent accessory.
start(130,'Sample board, flat with the arrow labels facing the reader')
put(3811,71,0,-54,-26)
# Plain, unprinted dots reproduce the exact topography on PDF p137.
# The archive does not include all Braille glyphs, so each local geometry
# refers to the same 2x4 shell and ordinary stud from the pinned archive.
glyphs={
'L':(14,'123'),'E':(14,'15'),'G':(321,'1245'),'O':(4,'135'),
'M':(321,'134'),'I':(321,'24'),'N':(27,'1345'),'D':(27,'145'),
'S':(4,'234'),'T':(15,'2345'),'R':(14,'1235'),':':(14,'5'),
'*':(27,'123456'),'A':(4,'1'),'^':(14,'6'),'P':(321,'1234'),
'Y':(4,'13456'),'#':(15,'3456'),'F':(4,'124'),'x':(15,'236'),
'+':(15,'235'),'B':(14,'12')}
def letter(x,z,ch):
    color,dots=glyphs[ch]
    title=f'cell-{dots}'
    data=[f'0 Braille brick with dots {dots} (unprinted)',
          f'0 Name: {title}.dat','0 Author: ev3-rbf contributors',
          '0 // Dot positions from Jerry Nicholls, Braill3 Mk2, pp130-137',
          '0 // CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
          '0 // Uses the 3001s02 shell and stud primitive from LDraw.org',
          '0 BFC CERTIFY CCW',
          '1 16 0 0 0 1 0 0 0 1 0 0 0 1 s\\3001s02.dat',
          '4 16 40 0 -20 40 0 20 -40 0 20 -40 0 -20']
    for d in map(int,dots):
        data.append(f'1 16 {-30+20*((d-1)%3)} 0 {-10 if d<4 else 10} 1 0 0 0 1 0 0 0 1 stud.dat')
    Path(__file__).with_name(title+'.dat').write_text('\n'.join(data)+'\n',encoding='utf8',newline='\n')
    rows.append(f'0 // {ch}, col {x}, row {z}, dots {dots}')
    put(title,color,280-20*z,-78,274-20*x,'XyZ')
for pg,x,z,word in [(130,0,4,'LEGO'),(131,9,4,'MIND'),(132,17,4,'STORMS'),
                    (133,0,11,':T'),(134,5,11,'*'),(134,8,11,'A'),
                    (135,11,11,'^^:PY'),(136,0,18,'#FxE'),(137,8,18,'+AB')]:
    start(pg,'Add '+word)
    for i,ch in enumerate(word):
        letter(x+2*i,z,ch)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from fieldguide import library, prepare
import json
import subprocess
from zipfile import ZipFile
PAGE = 'https://jander.me.uk/LEGO/resources/Braill3-Mk2.pdf'
LICENCE = 'https://creativecommons.org/licenses/by-nc-sa/4.0/'
OWNER = 'Original design by Jerry Nicholls. CAD adaptation by ev3-rbf contributors.'
TITLE = 'Braill3 Mk2'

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
    assert len(placements)==865
    prefix = HERE.name+'-'
    prepare.BUILD = Path(sys.argv[1]).resolve()
    ids={r[0] for r in placements}
    local={i for i in ids if i.startswith('cell-')}
    names,colours = library(HERE,(ids-local)|{'s/3001s02','stud'},prefix)
    scene=prepare.BUILD/(prefix+'cad.json')
    refs=json.loads(scene.read_text(encoding='utf8'))
    for pid in sorted(local):
        data=(HERE/(pid+'.dat')).read_text(encoding='utf8').splitlines()
        names[pid]='Braille brick 2 × 4, dots '+pid[5:]+' (unprinted)'
        refs[pid+'.dat']=[l for l in data if l.startswith(('1 ','3 ','4 '))]
    # Single-file download. Keep the editable loose files beside model.ldr too.
    bundle=['0 FILE model.ldr',*rows]
    for pid in sorted(local):
        bundle.extend(['0 FILE '+pid+'.dat',
            (HERE/(pid+'.dat')).read_text(encoding='utf8').rstrip()])
    write('braill3.mpd','\n'.join(bundle+['0 NOFILE']))
    scene.write_text(json.dumps(refs),encoding='utf8')
    with ZipFile(prepare.BUILD/'ldraw-library.zip') as archive:
        for pid,name in names.items():
            if pid in ids and name.startswith('Moved to '):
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

    plate('cover',[-.95,-.72,-1],range(1,866))
    plate('back',[.97,-.76,.9],range(1,866))
    plate('floor',[.83,-1,.48],range(1,79))
    plate('wheel',[.86,-.64,-1],[*range(79,123),*range(124,136)],{i:(65,0,0) for i in range(108,132)})
    plate('axle',[-.46,-.6,.95],range(1,206))
    plate('tray',[.56,.88,.95],range(206,400))
    plate('eye',[.85,-.54,.73],range(223,250),{237:(-50,0,0),238:(0,0,46)})
    # Pages 32, 40, 51. Separate one outer ladder from its panel.
    lane=[*range(223,250),398]
    delta={k:(0,-130,0) for k in lane}
    for k in (249,398,70,73):
        delta[k]=(56 if k in (249,73) else -56,-130 if k in lane else 0,0)
    plate('stops',[1,-1,.52],[*range(55,74),*lane],delta)
    plate('clip',[.7,-.5,.9],[*range(468,545)])
    plate('bridge',[.54,-.94,.78],range(1,545))
    plate('lift',[.76,-.46,-1],range(545,576))
    plate('probe',[.65,-.5,-1],range(545,647))
    plate('tip',[.66,.52,-1],[*range(625,647),577,578,589,590,594,595],{626:(0,36,0)})
    plate('side',[.72,.42,-.97],range(647,735))
    plate('box',[.36,.55,.83],range(735,771))
    plate('right',[.91,.39,.68],[*range(746,758),*range(771,785)],{i:(95,0,0) for i in range(771,785)})
    plate('left',[-.81,.46,.73],[*range(545,555),*range(564,576),*range(735,746),*range(785,798)])
    plate('brick',[1,-.51,.75],[*range(735,771),*range(798,803)],
          {i:(-55 if i<=800 else 55,0,0) for i in range(799,803)})
    plate('rails',[.84,.68,-1],[*range(711,735),*range(771,785),*range(803,823)])
    plate('card',[0,-1,0],range(835,866))

    # Pages 132 and 137. Two registered sample positions with the probe
    # tips 0.5 LDU above raised dots. Omit the guide beams for clarity.
    for label,travel in [('first-column',216),('second-column',236)]:
        probes=(636,589,646)
        plate(label,[-.64,-.58,.92],[*probes,849],
              {i:(368,-2,0) for i in probes}|{849:(0,0,travel)})

    # Extend the local, disposable copy of the common renderer with the
    # missing palette entries. Keep the base renderer and other models intact.
    cad = HERE.parents[2]
    engine = (cad/'renderer.cjs').read_text(encoding='utf8')
    credits = json.dumps(str(cad/'credits.cjs'))
    engine = engine.replace("require('./credits.cjs')",f"require({credits})")
    extra = {27:'bbe90b',272:'0a3463',321:'078bc9'}
    engine = engine.replace('const identity=', 'Object.assign(palette,'+
        json.dumps(extra)+');\nconst identity=', 1)
    assert 'Object.assign(palette,' in engine
    worker = prepare.BUILD/(prefix+'renderer.cjs')
    worker.write_text(engine,encoding='utf8')
    driver = (HERE.parent/'fieldplates.cjs').read_text(encoding='utf8')
    driver = driver.replace("require('../../renderer.cjs')",
        'require('+json.dumps(str(worker))+')')
    driver = driver.replace("require('../../credits.cjs')",f"require({credits})")
    driver = driver.replace('[0, -1, 0]',"name==='card.png' ? [1,0,0] : [0,-1,0]")
    local_runner = prepare.BUILD/(prefix+'fieldplates.cjs')
    local_runner.write_text(driver,encoding='utf8')

    subprocess.run(['node',str(local_runner),
        str(prepare.BUILD/(prefix+'cad.json')),str(HERE)],input=json.dumps([meta,jobs]).encode(),check=True)
    for name,*_ in jobs:
        assert b'Source\0'+PAGE.encode() in (HERE/name).read_bytes(),name
    print(len(placements),'placements,',len(jobs),'CAD views')

if __name__=='__main__':
    export()
