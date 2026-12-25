"""Assemble Wytch3 in one LDraw file. Compare source photos listed in AUDIT.md."""
from math import radians, sin, cos, acos, atan2, degrees, hypot
from pathlib import Path

ROOT = Path(__file__).parent
lines = [
    "0 Wytch3 - study from photos. Inspect before building.",
    "0 Name: model.ldr",
    "0 Author: ev3-rbf contributors after Ahmad Sahar and Philippe Hurbain",
    "0 !LICENSE CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/",
    "0 // Original design by Ahmad Sahar (Tomafuwi Productions), EV3Lessons.com",
    "0 // https://ev3lessons.com/RobotDesigns/instructions/wytch3.pdf",
    "0 // Adapted base by Philippe Hurbain [Philo], CC BY 2.0, see ../tracked-base/chassis.ldr",
    "0 // https://library.ldraw.org/omr/sets/1018",
]
lines.extend((ROOT.parent / "tracked-base" / "chassis.ldr").read_text().splitlines()[6:])
X, Y, Z = (1,0,0), (0,1,0), (0,0,1)
B, R, G, W, U = 0, 4, 71, 15, 1
sides = [-1, 1]


def scale(a, p):
    return tuple(a*v for v in p)


def add(p, *points):
    return tuple(sum(v) for v in zip(p, *points))


def cross(x, y):
    return (x[1]*y[2]-x[2]*y[1], x[2]*y[0]-x[0]*y[2], x[0]*y[1]-x[1]*y[0])


def vec(a):
    return cos(radians(a)), sin(radians(a)), 0


def part(pid, colour, p, x=X, y=Y):
    z = cross(x, y)
    for v in x, y, z:
        if abs(sum(k*k for k in v)-1)>1e-6:
            raise ValueError((pid, v))
    values = (*p, *(a for row in zip(x,y,z) for a in row))
    lines.append("1 "+str(colour)+" "+" ".join(format(round(v,6)+0, ".8g") for v in values)+f" {pid}.dat")


def along(pid, colour, p, direction, normal=Z):
    part(pid, colour, p, cross(normal, direction), normal)


def rod(pid, colour, p, axis=Z):
    part(pid, colour, p, axis, Y if axis != Y else Z)


def beam(length, p, angle=0, col=B, normal=Z):
    along({2:60483,3:32523,5:32316,7:32524,9:40490,11:32525,13:41239,15:32278}[length],
          col, p, vec(angle), normal)


def stage(text):
    lines.extend(["0 STEP", "0 // " + text])


stage("3-4. Put a pulley and short red axle on the medium motor output.")
rod(32062,R,(-269,-148,0),X)
along("4185a",G,(-273,-148,0),X,Y)
for s in sides:
    for y in (-148,-128):
        rod(2780,B,(-256,y,s*30))

stage("5-7. Set up the two upper pulleys and five blades. Add the yellow half bushes.")
along("4185a",G,(-273,-208,0),X,Y)
along("4185a",G,(-294,-208,0),X,Y)
for angle in range(0,300,60):
    a = radians(angle)
    radial = (0,-cos(a),-sin(a))
    tangent = (0,-sin(a),cos(a))
    seat = add((-294,-208,0),scale(20,radial))
    part("98568p02",R,seat,tangent,add(scale(cos(.09),radial),scale(sin(.09),X)))
    along("32123a",14,add(seat,(10,0,0)),X,Y)
rod(4519,G,(-276,-208,0),X)

stage("8-10. Pin the black T pieces, elbows and grey connectors around the motor.")
for s in sides:
    along(32140,B,(-256,-188,40*s),Y,scale(s,Z))
    along(60484,B,(-216,-188,20*s),vec(180),Z)
    rod(2780,B,(-236,-188,30*s))
    part(6536,G,(-256,-208,10*s),X,Y)
beam(15,(-76,-188,0))
rod(6558,U,(-216,-188,0))

stage("11-19. Sandwich the middle beam. Offset the long beams six holes.")
for s in sides:
    beam(7,(-136,-188,20*s))
    beam(15,(84,-188,20*s))
beam(15,(204,-188,0))
for x in (-196,-76,64,84,204):
    rod(6558,U,(x,-188,0))

stage("20-24. Build the rising centre rail and both side rails.")
along(32009,B,(114,-300,0),vec(-24),scale(-1,Z))
for s in sides:
    along(32271,B,(65,-280,s*20),vec(156),Z)
    beam(9,(-40,-233,s*20),-24)
    rod(2780,B,(-90,-211,s*10))
    rod(2780,B,(11,-256,s*10))
for x in (-68,-48):
    rod(6558,U,(x,-188,0))

stage("25-34. Mirror the legs and the pair of red pointed shoes.")
# The top ball lies 1 stud along the beam from its pivot, 8 from the brick.
pivot = (-36,-188,0)
gap = hypot(116,128)
angle = degrees(atan2(128,116)+acos((gap*gap+20**2-160**2)/(2*gap*20)))
down, forward = vec(angle), vec(angle-90)
upper = add(pivot,scale(20,down))
link = scale(1/160, (80-upper[0],-60-upper[1],0))


def leg(x, y, z):
    return add(pivot, scale(x,forward), scale(y,down), (0,0,z))


for s in sides:
    outward=scale(s,Z)
    along(32140,B,leg(0,0,s*60),down,scale(-1,Z))
    beam(5,leg(20,40,40*s),angle)
    along(32009,B,leg(0,80,s*80),forward,scale(-1,Z))
    rod(4519,G,leg(0,0,s*50))
    rod(2780,B,leg(20,0,s*30))
    rod(2780,B,leg(20,60,s*50))
    rod(2780,B,leg(0,40,s*70))
    rod(2780,B,leg(20,40,s*30))
    part(32184,R,leg(-140,100,100*s),Z,forward)
    part(42003,R,leg(-140,80,120*s),Z,forward)
    part(6536,R,leg(-120,80,s*100),Z,forward)
    along(41669,R,leg(-100,80,s*120),scale(-1,forward),Z)
    rod(32062,R,leg(-120,80,s*110))
    for x,y in ((-160,80),(-140,80),(-100,80)):
        rod(43093,U,leg(x,y,s*90),outward)

stage("35-39. Put a ball in each end of the two 9L links.")
for s in sides:
    along(32293,B,add(upper,(0,0,s*100)),link,Z)
    for x,y in (upper[:2],(80,-60)):
        rod(6628,B,(x,y,s*90),scale(-s,Z))

stage("40-47. Attach short side panels. Brace the shoulders above the broom.")
for s in sides:
    n=scale(s,Z)
    along(87080 if s>0 else 87086,W,(10,-216,s*48),vec(115),scale(-1,n))
    rod(2780,B,(10,-216,s*36))
    along(11946 if s>0 else 11947,W,(62,-278,s*42),vec(163),scale(-1,n))
    along(60483,B,(102,-291,s*20),vec(161),Z)
    beam(5,(25,-265,s*36),-19)
    for i in range(2):
        rod(6558,U,(62-i*19,-278+i*6.5,s*36),n)
rod(32062,R,(104,-293,0))

stage("48-52. Bend both arms toward the handle. Join the grey hands with the axle.")
rod(3706,G,(204,-188,0))
for s in sides:
    n=scale(s,Z)
    beam(5,(127,-246,s*60),50)
    along(32271,B,(102,-277,s*40),vec(50),scale(-1,Z))
    part(92907,G,(204,-188,s*40),Z,Y)
    rod(32062,R,(102,-277,s*50))
    rod(32062,R,(153,-215,s*50))
    rod(2780,B,(172,-206,s*50))

stage("53-55. Fit the long white panels down each side.")
for s in sides:
    along(64681 if s>0 else 64393,W,(-176,-210,s*50),vec(-19),vec(71))
    rod(2780,B,(-176,-210,s*40))

stage("56-61. Add the two pairs of swept panels and the red spine.")
back = vec(158)
for s in sides:
    n=scale(s,Z)
    for t in (60,200):
        o=add((84,-309,0),scale(t-60,back),(0,0,s*50))
        along(64391 if s>0 else 64683,W,o,back,scale(-1,n))
        beam(7,add(o,scale(60,back),(0,0,-10*s)),158)
        for c in (0,60):
            rod(6558,U,add(o,scale(c,back),(0,0,-20*s)),n)
    beam(9,add((84,-309,0),scale(80,back),(0,0,s*20)),158,R)
beam(3,add((84,-309,0),scale(60,back)),158,R)
beam(9,add((84,-309,0),scale(200,back)),158,R)

stage("62-70. Build the red head around its grey centre. Fit cheeks and pointed nose.")
for s in sides:
    part(42003,R,(100,-338,s*20),Y,X)
    part(42003,R,(120,-298,s*20),X,scale(-1,Y))
    part(41669,R,(140,-278,s*20),Z,X)
    rod(32062,R,(130,-278,s*20),X)
for y in (-298,-318,-338):
    rod(6558,U,(120,y,0))
rod(6558,U,(100,-338,0))
part(63869,G,(140,-318,0),Y,scale(-1,X))
rod(4519,G,(140,-318,0),Y)
part(41669,R,(140,-338,0),Z,Y)

stage("71-81. Add eye supports and yellow half bushes. Fit both red hat mounts.")
for s in sides:
    part(32013,G,(80,-358,20*s),Y,scale(-1,Z))
    rod(4519,G,(80,-358,s*20),Y)
    rod(4519,G,(128,-358,s*20),X)
    along("32123a",14,(150,-358,s*20),X,Y)
    part(32184,R,(100,-378,s*20),Y,X)
    rod(43093,U,(120,-388,s*20),Y)
part(32184,R,(140,-358,0),X,Z)
part(6536,R,(116,-378,0),Z,Y)
rod(2780,B,(116,-378,10))

stage("82-88. Build the pointed hat with four white panels and black frame.")
for s in sides:
    beam(7,(100+30*s,-466,0),90-30*s)
    along(60484,B,(100+40*s,-410,0),scale(s,Z),Y)
    along(32140,B,(100+60*s,-410,40*s),scale(-s,Z),Y)
    for q in sides:
        along(87086 if s*q>0 else 87080,W,(100+40*q,-414,20*s),vec(-90),scale(q,X))
        rod(2780,B,(100+40*q,-414,30*s))
rod(6558,U,(100,-518,0))

stage("89-97. Close the black brim around the base of the hat. Fit the complete hat.")
for s in sides:
    beam(7,(100,-404,80*s),normal=Y)
    beam(5,(100,-424,80*s),normal=Y)
    along(32524,B,(100+80*s,-404,0),Z,Y)
    along(32524,B,(100+80*s,-424,0),Z,Y)
    for q in sides:
        along(32523,B,(100+60*q,-424,75*s),(q*.70710678,0,-s*.70710678),Y)
        rod(2780,B,(100+60*q,-414,80*s),Y)
        rod(2780,B,(100+80*q,-414,60*s),Y)
part(6536,R,(180,-404,0),Y,X)
(ROOT/"model.ldr").write_text("\n".join(lines)+"\n",encoding="ascii",newline="\n")
