"""WACK3M. Coordinates in studs, +Z toward the player, +Y down."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import *

STEPS = []
tan = 19
# Stud coordinates. Side assemblies use a reflected world X and a reflected
# local symmetry axis of each part, so all placements remain right handed.
dx, hand = 0, 1
mallet = False


def stage(lo, hi, captions, view=None):
    global parts
    parts = []
    STEPS.append((lo, hi, captions.split('|'), parts, view or EYE))


def put(n, c, x, y, z, axes='xyz', mirror=1):
    m = list(basis(axes) if isinstance(axes, str) else axes)
    if hand < 0:
        for i in range(3):
            m[i] *= -1
            m[i*3+mirror] *= -1
    if mallet:
        # The two tyres and the far end of the handle rest on the table.
        sn = 2.2 / 28.6
        cs = (1-sn*sn)**.5
        x, y = 13 + cs*(x-13) - sn*(y-4), 5 + sn*(x-13) + cs*(y-4)
        for i in range(3):
            m[i], m[i+3] = cs*m[i]-sn*m[i+3], sn*m[i]+cs*m[i+3]
    part(parts, n, c, 20*(dx+hand*x), 20*y, 20*z, m)


def beam(n, x, y, z, length='z', holes='x', color=black):
    ref = {2:60483, 3:32523, 5:32316, 7:32524, 9:40490, 11:32525, 13:41239, 15:32278}
    other = ({'x','y','z'} - {length.lower(), holes.lower()}).pop()
    if other + holes.lower() + length.lower() not in ('xyz','yzx','zxy'):
        other = other.upper()
    if length.isupper() != holes.isupper():
        other = other.swapcase()
    put(ref[n], color, x, y, z, other + holes + length)


def pin(x, y, z, axis='x', n=2780, c=None):
    code = dict(x='xyz', X='XYz', y='yzx', Y='YZx', z='zxy', Z='ZXy')
    put(n, c if c is not None else {2780:black, 6558:blue, 43093:blue,
        32054:red, 3673:grey, '32556a':tan, 6628:black}[n], x, y, z, code[axis])


def axle(n, x, y, z, axis='x'):
    ref = {2:32062, 3:4519, 4:3705, 5:32073, 6:3706, 7:44294, 8:3707, 9:60485,
           12:3708, '8s':55013, '4s':87083, '4c':99008}
    color = {2:red, 4:black, 6:black, 8:black, 12:black, '8s':dark, '4s':dark, '4c':tan}
    pin(x, y, z, axis, ref[n], color.get(n, grey))


def bush(x, y, z, axis='x', half=False):
    put('32123a' if half else 3713, yellow if half else red, x, y, z,
        {'x':'yzx','y':'zxy','z':'xyz'}[axis], 0)


EYE = [-.89, -.63, 1.49]
SHA256 = 'f7baab9462c43536a6f5495a2de3931c8111ac29f31a6989b12892c88a8d19b3'


def target(x, z=5):
    axle('8s', x, -1.25, z, 'Y')
    put('4185b', grey, x, -4.9, z, 'zxy', 0)
    put(2815, black, x, -4.9, z, 'zxy', 0)
    put(32498, black, x, -4.15, z, 'zxy', 0)
    bush(x, -3.4, z, 'y', True)
    bush(x, 2.2, z, 'y')


def rocker(x, middle=False):
    z = 8 if middle else 9
    for s in (-1, 1):
        put(42003, red, x+s, -2, z, 'ZYX')
    for s in (-1, 1) if middle else (-1,):
        beam(3, x+2*s, -1, z, 'y')
        for y in (-1, 0):
            if hand < 0 and not middle and y == 0:
                # The second outer bay uses a long blue pin here (p. 78).
                pin(x+3*s, y, z, 'X', 6558)
            else:
                pin(x+2.5*s, y, z)
        pin(x+1.5*s, -2, z)
    pin(x, -1, z, 'x', 6558)
    for s in (-1, 1):
        pin(x+s*1.5, -3, z, 'X' if s>0 else 'x', 43093)
    # 3:4:5 slope. The short arm finishes horizontally below the disc.
    put(32271, black, x, -1.8, z+.6, (0,-1,0,-.6,0,.8,-.8,0,-.6))


def side(sign):
    global dx, hand
    hand, dx = sign, -10*sign
    off = 0 if sign==1 else 64
    view = [1.1*sign,-.57,1.02]
    rear = [-1.06*sign,-.64,-1.2]

    def next_step(a, b, txt, eye=view):
        stage(a+off, b+off, txt, eye)

    next_step(2, 6, 'Start with an 8L stop axle. Stack the 3L beams and the bent crank, then lock the 9L upright with the blue pin.|Start med en 8L stoppaksel. Legg 3L-bjelkene og den bøyde sveiven på akselen. Fest 9L-stolpen med den blå pinnen.|На ось 8L с упором наденьте балки 3L и изогнутый кривошип. Закрепите стойку 9L синим штифтом.|Stecke die 3L-Träger und die gebogene Kurbel auf eine 8L-Achse mit Anschlag. Sichere die 9L-Stütze mit dem blauen Stift.')
    axle('8s', -.5, 0, 0, 'X')
    beam(3,-4,-1,0,'y')
    pin(-3.5,-2,0)
    pin(-3,-1,0,'x',6558)
    beam(3,-3,-2,0,'y')
    put(32348,black,-3,0,0,'zxy')
    beam(9,-2,1,0,'y')
    for y in (-2,3):
        pin(-1.5,y,0)
    beam(2,-1,-3,0,'y')
    pin(-2,5,0,'x',32054)
    pin(-3.5,5,0,'x',43093)

    next_step(7, 10, 'Put two long pins through the L-beam and the lower motor lug. Trap the lug with the short L. Pin the 3L beam along the sloping crank. Pivot the grey H-frame on a 7L axle.|Sett to lange pinner gjennom L-bjelken og det nedre motorfestet. Lås med den korte L-en. Fest 3L-bjelken langs den skrå sveiven. Heng H-rammen på en 7L-aksel.|Двумя длинными штифтами соедините уголок и нижнюю проушину мотора. Замкните коротким уголком. Закрепите балку 3L вдоль наклонной части кривошипа. Установите Н-раму на ось 7L.|Verbinde den L-Träger und die untere Motorlasche mit zwei langen Stiften. Schließe mit dem kurzen L. Befestige den 3L-Träger am schrägen Kurbelarm. Lagere den H-Rahmen auf einer 7L-Achse.')
    put(32526,black,-1,3,-4,'yXz')
    for z in (-2,-4):
        pin(0,3,z,'x',6558)
    put(95658,white,0,0,0,'XYz',0)
    put(32140,black,1,3,-5,'yXz')
    # The 3L reinforcement follows the sloping arm on pages 9 and 73.
    put(32523,black,-2,4.2,1.6,(0,1,0,-.8,0,.6,.6,0,.8))
    pin(-2.5,3.6,.8)
    pin(-2.5,4.2,1.6)
    put(64178,grey,-2,-3,4,'xyz',0)
    pin(.5,-3,8)
    axle(7,1,-3,0)
    pin(-4,-3,0,'X',6558)

    linkage = (
        'Use a black pin in the bottom hole of the 3L beam.|Bruk en svart pinne i det nederste hullet på 3L-bjelken.|В нижнее отверстие балки 3L вставьте чёрный штифт.|Setze einen schwarzen Stift ins unterste Loch des 3L-Trägers.'
        if sign > 0 else
        'Use the second long blue pin in the bottom hole of the 3L beam.|Bruk den andre lange blå pinnen i det nederste hullet på 3L-bjelken.|В нижнее отверстие балки 3L вставьте второй длинный синий штифт.|Setze den zweiten langen blauen Stift ins unterste Loch des 3L-Trägers.'
    )
    base = 'Close the upper rail with a 9L beam. Fit the white tooth to the bare shaft. Build the diagonal lever between the red blocks at the front.|Lukk øvre skinne med en 9L-bjelke. Fest den hvite tannen på akselen. Bygg den skrå armen mellom de røde festene foran.|Замкните верхнюю рейку балкой 9L. Поставьте белый зуб на ось. Соберите наклонный рычаг между красными блоками спереди.|Schließe die obere Schiene mit einem 9L-Träger. Stecke den weißen Zahn auf die Welle. Baue den schrägen Hebel zwischen die roten Blöcke vorn.'
    next_step(11, 14, '|'.join(a+' '+b for a,b in zip(base.split('|'),linkage.split('|'))))
    beam(9,1,-3,4)
    put(32009,black,2,-3,-2,'zXY')
    pin(1.5,-3,2,'x',43093)
    pin(2,4,-2,'X',32054)
    put(41669,white,3,-3,0,'yXz')
    rocker(-2)

    next_step(15, 17, 'Thread the 6L axle through the front foot. Stack the rubber ring, pulley, gear and yellow spacer on a stop axle. Insert it from above and retain it underneath.|Tre 6L-akselen gjennom foten. Sett gummiring, remskive, tannhjul og gul avstandshylse på en stoppaksel. Sett den inn ovenfra og lås under.|Проденьте ось 6L через опору. Соберите кольцо, шкив, шестерню и жёлтую втулку на оси с упором. Вставьте сверху и закрепите снизу.|Fädle die 6L-Achse durch den Fuß. Setze Gummiring, Riemenscheibe, Zahnrad und gelbe Buchse auf die Anschlagachse. Führe sie von oben ein und sichere sie unten.', rear)
    put(32009,black,3,-3,9,'ZxY')
    put(32184,red,4,4,9,'xyz')
    pin(3.5,3,9,'x',43093)
    axle(6,2.5,5,9)
    axle('4c',1.5,-3,4)
    pin(2,-3,6,'X',6558)
    put(32034,red,-2,-3,4,'yzx',1)
    target(-2, 4)

    next_step(18, 20, 'Add the opposite front post and the red 11L runner. Point the stop heads outward. Pin the second arch over the crank without trapping it.|Monter motsatt stolpe og den røde 11L-skinnen. La stopperne vende ut. Fest buen over sveiven så den kan bevege seg.|Поставьте противоположную стойку и красную рейку 11L. Упоры направьте наружу. Закрепите арку над кривошипом, оставив ему ход.|Montiere die gegenüberliegende Stütze und die rote 11L-Schiene. Die Anschläge zeigen nach außen. Befestige den Bogen über der Kurbel und lasse ihr Spiel.', rear)
    put(32184,red,-6,4,9,'xyz')
    pin(-5.5,3,9,'X',43093)
    axle('4s',-4.5,5,9,'X')
    put(32009,black,-5,-3,9,'ZxY')
    beam(11,-4,5,4,color=red)
    put(32034,red,-1.5,5,9,'yzx',1)
    put(6536,red,-6,-3,4,'xyz')
    put(6536,red,-6,-3,7,'xyz')
    axle('4s',-4.5,-3,4,'X')
    pin(-5,-3,7,'x',6558)
    put(32009,black,-5,-3,-1,'zXY')
    for y,z in ((5,-1),(-3,3)):
        pin(-4.5,y,z,'X',43093)

    next_step(21, 22 if sign>0 else 26, 'Fit the cross pin at the end and a ball pin in the middle of the 13L base beam. Clip the beam behind the front feet. Join the bay to the centre on the exposed shafts after both frames are ready.|Sett krysspinnen i enden og en kulepinne midt på 13L-bjelken. Fest bjelken bak føttene. Koble modulen til midten på de frie akslene når begge rammene er klare.|Вставьте поперечный штифт у края балки 13L, а шаровой в её середину. Закрепите её за передними опорами. Готовые рамы соедините выступающими осями.|Stecke den Querstift ans Ende und den Kugelstift in die Mitte des 13L-Trägers. Raste ihn hinter den Füßen ein. Verbinde das Feld über die freien Achsen mit der Mitte, sobald beide Rahmen fertig sind.')
    beam(13,0,5,7,'x','z')
    for x in (-5,3):
        pin(x,5,8,'z')
    put(87082,grey,6,5,6,'zyX',1)
    pin(0,5,6.5,'z',6628)
    if sign<0:
        pin(5,-3,4,'X',6587,28)
        pin(2,4,-4,'Z',6558)
    hand, dx = 1, 0


side(1)

# The loose mallet stays on the table, in front of the three bays.
mallet = True
stage(23, 26, 'Build the mallet separately. Fill alternating holes in a red beam with three cross pins. Add the grey blocks and lock the upper grip with a 3L axle.|Bygg hammeren separat. Sett tre krysspinner i annethvert hull i en rød bjelke. Monter grå fester og lås grepet med en 3L-aksel.|Молоток собирайте отдельно. Вставьте три поперечных штифта через одно отверстие красной балки. Добавьте серые блоки и закрепите рукоять осью 3L.|Baue den Hammer separat. Stecke drei Querstifte in jedes zweite Loch des roten Trägers. Ergänze die grauen Blöcke und sichere den Griff mit einer 3L-Achse.')
beam(11,-6,4,19,'x','z',red)
for x in (-11,-9,-7):
    put(87082,grey,x,4,20,'zxy')
for x in (-3,-2,-1):
    pin(x,4,20,'z',6558)
for y in (4,3):
    put(48989,grey,-5,y,20,'yxZ')
for x in (-6,-4):
    pin(x,3.5,20,'y')
beam(2,-3,3,20,'y','z')
axle(3,-3,3,20,'z')
beam(5,-5,3,19,'x','z')
pin(-2,3,20,'z',6558)

stage(27, 29, 'Stack two 15L beams edge to edge. Cap the far end with the split block and two red axles. Press the second red beam onto the long pins.|Legg to 15L-bjelker kant mot kant. Sett på det delte festet og to røde aksler ytterst. Trykk den andre røde bjelken på de lange pinnene.|Сложите рядом две балки 15L. На дальнем конце закрепите разрезной блок двумя красными осями. Наденьте вторую красную балку на длинные штифты.|Lege zwei 15L-Träger übereinander. Schließe das Ende mit dem geteilten Block und zwei roten Achsen. Drücke den zweiten roten Träger auf die langen Stifte.')
for y in (3,4):
    beam(15,5,y,20,'x','z')
put(92907,grey,13,4,21,'xZy')
for y in (3,4):
    axle(2,12.5,y,20)
beam(5,-5,3,21,'x','z')
beam(11,-6,4,21,'x','z',red)

stage(30, 32, 'Press both tyres onto their rims. Slide the pair onto the 8L stop axle and space the head with six half bushes. Set the mallet aside. Use it only on the targets.|Trykk dekkene på felgene. Tre begge på 8L-stoppakselen med seks halve hylser. Legg hammeren til side. Bruk den bare på målene.|Наденьте шины на диски. Поставьте оба колеса и шесть полувтулок на ось 8L с упором. Отложите молоток. Ударяйте им только по мишеням.|Drücke die Reifen auf die Felgen. Schiebe beide Räder und sechs Halbbuchsen auf die 8L-Anschlagachse. Lege den Hammer beiseite. Schlage damit nur auf die Ziele.')
axle('8s',-13,4,20,'X')
for x in (-15.6,-12.9):
    put(56145,black,x,4,20,'Zyx')
    put(44309,black,x,4,20,'Zyx')
for x in (-10.25,-9.75,-8.25,-7.75,-6.25,-5.75):
    bush(x,4,20,'x',True)

mallet = False

# The medium motor points toward the player. The two T pieces flank its fork.
stage(33, 37, 'Pass the 5L axle across the medium motor. Use tan pins above the output, blue below. Fit the two T-beams and extend the left side with a 7L upright.|Før 5L-akselen gjennom den mellomstore motoren. Bruk beige pinner over akselen og blå under. Sett på T-bjelkene og en 7L-stolpe til venstre.|Пропустите ось 5L поперёк среднего мотора. Бежевые штифты поставьте сверху, синие снизу. Установите обе Т-балки и левую стойку 7L.|Führe die 5L-Achse quer durch den mittleren Motor. Beige Stifte kommen oben, blaue unten hinein. Setze beide T-Träger und links die 7L-Stütze ein.')
put(99455,white,0,0,-3,'XyZ',0)
axle(5,0,2,-5.5)
for s in (-1,1):
    put(6536,red,2*s,3,-6.5,'ZYX')
    pin(s*1.5,2,-6.5)
    pin(2*s,-1,-3.5,'x' if s>0 else 'X','32556a')
    pin(2*s,1,-3.5,'x' if s>0 else 'X',6558)
    pin(s,2,-4.5)
    put(60484,black,2*s,1,-5.5,'yxZ')
    pin(s*2.5,2,-3.5)
put(32526,black,-3,0,.5,'YXZ')
for z in (-1.5,.5):
    pin(-4,0,z,'X',6558)
beam(7,-4,2,-3.5,'y')
pin(-1.5,0,-1.5,'x',43093)
for y in (4,5):
    pin(-3.5,y,-3.5)

stage(38, 41, 'Support the drive axle in the red connector. Fit the small bevel gear facing the frame, then pin the grey base to the first 13L runner.|Støtt drivakselen i det røde festet. Sett det lille koniske tannhjulet mot rammen. Fest den grå rammen til den første 13L-skinnen.|Вставьте ведущую ось в красную опору. Поверните малую коническую шестерню к раме. Прикрепите серую раму к первой рейке 13L.|Lagere die Antriebsachse im roten Verbinder. Richte das kleine Kegelrad auf den Rahmen aus. Befestige den grauen Rahmen an der ersten 13L-Schiene.')
put(32034,red,0,0,-1.5,'zyX')
pin(1.5,0,-1.5,'X',43093)
axle(3,0,0,-1.7,'z')
put(6589,tan,0,0,-.6,'xyz',0)
put(64179,grey,0,4,-.5,'xyz',0)
beam(13,-3,4,2.5)
put(32009,black,-4,-3,-2.5,'zXY')
pin(-4,4,-2.5,'x',32054)
pin(-3.5,5,-2.5,'X',43093)
# The outermost unit of each 32054 is a bush. The 3L axle seats in it.
axle(3,-6,4,-2.5)

stage(42, 44, 'Seat the 36-tooth wheel on a 5L shaft through the bent crank. Fit its upper bearing. Thread two 6L axles into the second frame before lowering it.|Sett tannhjulet med 36 tenner på en 5L-aksel gjennom sveiven. Fest øvre lager. Tre to 6L-aksler i den andre rammen før den settes på.|Наденьте шестерню с 36 зубьями на ось 5L в кривошипе. Закрепите опору. Вставьте две оси 6L во вторую раму до её установки.|Setze das Rad mit 36 Zähnen auf eine 5L-Welle durch die Kurbel. Füge das Lager hinzu. Führe zwei 6L-Achsen durch den zweiten Rahmen, bevor du ihn aufsetzt.')
axle(5,0,0,1)
bush(-1,0,1)
put(32348,black,0,0,1,'zxy')
put(32498,black,1,0,1,'yzx',0)
put(32526,black,2,0,1,'YXZ')
for z in (-1,-3):
    pin(3,0,z,'x',6558)
for x,z in ((2.5,-3.5),(-3.5,8.5)):
    pin(x,4,z)
put(64179,grey,0,-3,5,'xyz',0)
for x in (-2,2):
    pin(x,-3,7,'x',6558)
    axle(6,3.5*(x//2),-3,3)
put(32013,red,0,-3,3,'XYz')
pin(-1.5,-3,2)
bush(1,-3,3)

stage(45, 49, 'Sandwich the centre rocker between the red blocks. Seat one straight red No. 2 connector beneath the disc. Slide the first guard’s 6L axle into it. Lower the second disc through the frame and secure it below with a bush.|Legg den midtre vippen mellom de røde festene. Sett én rett rød kobling nr. 2 under skiven. Skyv 6L-akselen fra den første doble sideskinnen inn i koblingen. Før den andre skiven ned gjennom rammen og lås med en hylse.|Зажмите центральный рычаг между красными блоками. Под диском установите один прямой красный соединитель № 2. Вставьте в него ось 6L первой двойной ограды. Вставьте вторую мишень сверху и закрепите снизу втулкой.|Fasse die mittlere Wippe zwischen den roten Blöcken ein. Setze einen geraden roten Verbinder Nr. 2 unter die Scheibe. Schiebe die 6L-Achse der ersten Doppelschiene hinein. Senke die zweite Scheibe durch den Rahmen und sichere sie unten mit einer Buchse.')
rocker(0,True)
put(32009,black,-3,-3,9,'ZxY')


def guard(s):
    for x in (4,6):
        beam(9,x*s,-3,5)
    for z in (3,7):
        put(48989,grey,5*s,-3,z,'yzx',0)
    pin(5*s,-3,9,'X' if s>0 else 'x',32054)
    put(6536,red,s*5,-3,5,'xZy')
    axle(6,s*3.5,-3,5)


# The single straight socket on p. 47 spans the centre of the grey frame.
# Both 6L axles enter it. The red pin in the p. 54 tray is a 32054.
put(32034,red,0,-3,5,'yzx')
guard(-1)
target(0)
stage(50, 54, 'Space the two red blocks on a 9L axle using three bushes. Add the second 13L runner and both arches. Lock the front axle ends with red sleeves. Press the ball pin into the short beam. Insert the other guard’s axle into the same red connector.|Sett to røde fester og tre hylser på en 9L-aksel. Monter den andre 13L-skinnen og buene. Lås endene med røde skjøter. Trykk kulepinnen inn i den korte bjelken. Før akselen fra den andre sideskinnen inn i samme røde kobling.|Разместите два красных блока и три втулки на оси 9L. Добавьте вторую рейку 13L и арки. Наденьте красные муфты на концы оси и вставьте шаровой штифт в короткую балку. Введите ось второй ограды в тот же красный соединитель.|Setze zwei rote Blöcke und drei Buchsen auf eine 9L-Achse. Montiere die zweite 13L-Schiene und die Bögen. Sichere beide Achsenden mit roten Muffen. Drücke den Kugelstift in den kurzen Träger. Schiebe die Achse der zweiten Schutzschiene in denselben roten Verbinder.')
axle(9,0,5,9)
for s in (-1,1):
    put(42003,red,s,4,9,'XYz')
    pin(s,4,8.5,'z')
    put(59443,red,s*4.5,5,9,'yzx')
for x in (-2,0,2):
    bush(x,5,9)
beam(3,0,4,8,'x','z')
pin(0,4,7.5,'z',6628)
beam(13,3,4,2.5)
beam(7,4,2,-3.5,'y')
for z in (-3.5,8.5):
    pin(3.5,5,z)
put(32009,black,3,-3,9,'ZxY')
put(32009,black,4,-3,-2.5,'zXY')
pin(4,4,-2.5,'X',32054)
pin(3.5,5,-2.5,'x',43093)
axle(3,6,4,-2.5)
guard(1)

stage(55, 59, 'Place both ball pins upward at the rear, then snap the long link onto them. Turn the frame over and bridge the underside with two 15L beams. Use two double pins at the 5L splice and one for each red block.|Vend kulepinnene opp bak. Trykk den lange stangen på kulene. Snu rammen og bind sammen undersiden med to 15L-bjelker. Bruk to dobbeltpinner ved 5L-skjøten og én ved hvert røde feste.|Направьте шаровые пальцы вверх и защёлкните на них длинную тягу. Переверните раму и соедините снизу две балки 15L. Закрепите накладку 5L двумя двойными штифтами и каждый красный блок ещё одним.|Richte beide Kugelzapfen hinten nach oben. Drücke die lange Stange darauf. Drehe den Rahmen um und verbinde die beiden 15L-Träger unten mit der kurzen Lasche. Verwende zwei Doppelstifte für die 5L-Lasche und je einen für die roten Blöcke.',[-.9,1.2,-1])
for s in (-1,1):
    put(48989,grey,s*4,0,-4.5,'XZY')
    pin(4*s,-.5,-4.5,'y',6628)
    beam(15,8*s,-2,6,'x','z')
    # Each 32138 spans two adjacent holes. The inner two join the 5L
    # bridge, and the outer two carry the red blocks, as on p. 58.
    for x in (1.5,3.5):
        put(32138,grey,s*x,-2,5,'zxy')
    put(42003,red,s*4,-2,4,'yXz' if s > 0 else 'Yxz')
    pin(5*s,-2.5,4,'y',43093)
    pin(s*5,-2,7,'Z',32054)
put(32293,black,-4,-1,-4.5,'yzx')
beam(5,0,-2,4,'x','z')

stage(60, 65, 'Build the rear bridge around the medium motor socket. Bring in the first drive bay. Join the lower red sleeves and insert the studded axle through the top block. Secure underneath.|Bygg broen rundt kontakten på den mellomstore motoren. Fest første modul. Koble de røde skjøtene nede og før akselen med knott gjennom øvre blokk. Lås under.|Соберите перемычку вокруг разъёма среднего мотора. Приставьте первый модуль, соедините нижние муфты и вставьте ось с выступом в верхний блок. Закрепите снизу.|Baue die Brücke um die Buchse des mittleren Motors. Setze das erste Feld an. Verbinde die unteren Muffen und stecke die Noppenachse durch den oberen Block. Sichere von unten.',[-.86,-.68,-1.2])
beam(7,0,3,-11,'x','z')
for s in (-1,1):
    put(32140,black,s*3,3,-8,'xyz' if s>0 else 'XYz')
    beam(2,s*2,0,-10,'z','y')
    put(60484,black,s*4,3,-10,'Zyx' if s>0 else 'zyX')
    put(32039,grey,s*3,1,-10,'zxy')
    put(63869,grey,s*3,1,-9)
    axle(3,s*3,2,-10,'x')
    pin(s*2,2,-11,'x' if s>0 else 'X',6587,28)
    axle(2,2*s,1,-10,'y')
    bush(3*s,2,-10,'x',True)
    for x in (3,4):
        pin(s*x,1,-11,'Z',6558)
    for x in (2,3):
        for y in (0,3):
            pin(s*x,y,-10.5,'z')
pin(-5,-3,4,'X',6587,28)
pin(-8,4,-4,'Z',6558)
side(-1)

stage(91, 95, 'Pin the rear brackets onto the motor tabs. Join each long white panel to its mate with two pins. Set one pair over each motor, narrow ends toward the targets.|Fest de bakre holderne på motorfestene. Sett sammen de lange hvite panelene parvis med to pinner. Legg ett par over hver motor med spissene mot målene.|Закрепите задние кронштейны на моторах. Соедините длинные белые панели попарно двумя штифтами. Установите по паре над каждым мотором, узкими концами к мишеням.|Stecke die hinteren Halter an die Motorlaschen. Verbinde die weißen Verkleidungen paarweise mit je zwei Stiften. Setze ein Paar über jeden Motor, die Spitzen zu den Zielen.',[-.8,-.8,-1.35])
for s in (-1,1):
    beam(7,s*7,1,-11,'x','z')
    put(32140,black,s*10,1,-11,'YzX' if s>0 else 'yzx')
    put(42003,red,s*10,0,-10,'xyz')
    put(41678,red,s*10,-1,-11,'xzY')
    axle(2,s*10,-1,-10.5,'z')
    pin(s*9,1,-11,'z',6558)
    for x in (5,6,7,8,10,11):
        pin(s*x,1,-10.5,'z')
for x in (-10,0,10):
    put(64681,white,x-.5,-1.7,-11,'Yxz')
    put(64393,white,x+.5,-1.7,-11,'yXz')
    for z in (-8,-7):
        pin(x,-1.7,z,'x')

stage(96, 99, 'Make two bent runners for the brick. Pin them beneath the battery cover. Add the side block and 5L beam, then attach the brick to the right end with its screen up.|Bygg to bøyde skinner for EV3-klossen. Fest dem under batteridekselet. Monter sidefestet og 5L-bjelken og sett klossen til høyre med skjermen opp.|Сделайте две изогнутые опоры для блока EV3. Установите их под батарейной крышкой. Закрепите боковой блок и балку 5L. Присоедините EV3 справа экраном вверх.|Baue zwei gebogene Kufen für den EV3-Stein. Befestige sie unter dem Batteriedeckel. Ergänze Seitenblock und 5L-Träger und montiere den Stein rechts mit dem Display nach oben.')
for s in (-1,1):
    put(32271,black,-18,5,6*s,'zyX' if s>0 else 'ZYX')
    for x in (-19,-23):
        pin(x,4.5,6*s,'y')
put(95646,white,-21,0,0,'XyZ',0)
put(48989,grey,-26,1,-4,'zyX')
for z in (2,4):
    pin(-25.5,0,z)
beam(5,-26,0,3)

stage(100, 110, 'Route the leads behind the frame. Use 35 cm for A (centre) and B (left), 25 cm for C (right). Build the IR arm on two bent beams. Slide the sensor onto the 5L axle with its windows forward, then add the white hood.|Legg kablene bak rammen. Bruk 35 cm til A (midt) og B (venstre), 25 cm til C (høyre). Bygg IR-armen av to bøyde bjelker. Skyv sensoren på 5L-akselen med linsene frem og sett på hetten.|Проложите кабели сзади. К A (центр) и B (слева) подключите 35 см, к C (справа) 25 см. Соберите держатель ИК-датчика из двух изогнутых балок. На ось 5L наденьте датчик окнами вперёд. Поставьте белый кожух.|Führe die Kabel hinten entlang. Nimm 35 cm für A (Mitte) und B (links), 25 cm für C (rechts). Baue den IR-Arm aus zwei gebogenen Trägern. Schiebe den Sensor mit den Linsen nach vorn auf die 5L-Achse. Setze die Haube auf.')
put(32348,black,-26,0,-1,'zXY')
pin(-26.5,-1,-1)
pin(-26.5,0,-1,'x',43093)
put(48989,grey,-27,-1,-1,'xyz')
for z in (-1,0):
    axle(3,-26,-2,z)
# Two parallel diagonal supports rise from the side to the IR cradle.
for z in (-1,0):
    put(32271,black,-26,-2,z,(-.6,0,.8,-.8,0,-.6,0,-1,0))
for x in (-21,-19):
    put(32140,black,x,-7.6,0,'ZxY')
    for z in (-1,0):
        pin(-21.5 if x==-21 else -18.5,-10.6,z)
put(95654,white,-20,-7.6,0,'XyZ',0)
axle(5,-20,-7.6,0)
put(61071,white,-17.5,-10.6,-.5,'XyZ')
put(61070,white,-22.5,-10.6,-.5,'XyZ')

stage(111, 113, 'Pin the 7L foot to the side of the brick. Loop the 25 cm IR cable down the arm and plug it into input 4.|Fest 7L-foten på siden av klossen. Legg IR-kabelen på 25 cm langs armen til inngang 4.|Закрепите опору 7L сбоку блока. Проведите кабель ИК-датчика длиной 25 см вдоль стойки ко входу 4.|Befestige den 7L-Fuß seitlich am Stein. Führe das 25-cm-Kabel am Arm entlang zum Eingang 4.')
beam(7,-27,0,1)
put(32526,black,-28,0,2,'Yxz')
for z in (-2,0,2,3,4):
    pin(-27.5,0,z)

stage(114, 119, 'Cross the two bent arms at the two short axles. Stand the long beam upright. Join the medium panels, push the two white teeth onto the blue axle pins and fit the panel pair to the upright.|Kryss de bøyde armene ved de korte akslene. Reis den lange bjelken. Sett sammen panelene, skyv de hvite tennene på de blå akselpinnene og fest panelparet på stolpen.|Соедините изогнутые рычаги короткими осями. Поставьте длинную балку вертикально. Соедините панели, наденьте белые зубья на синие полуоси и закрепите панели на стойке.|Kreuze die Arme an den kurzen Achsen und richte den langen Träger auf. Verbinde die mittleren Verkleidungen, stecke die weißen Zähne auf die blauen Achsstifte und befestige das Paar an der Stütze.')
put(32271,black,-27,2,-1,'Yxz')
put(48989,grey,-28,2,1,'zxy')
for z in (-1,5):
    axle(3,-28,2,z)
put(32271,black,-28,-3,2,'zxy')
put(32271,black,-28,-9,3,'zxy')
for z in (2,3):
    axle(3,-28,-3,z)
put(64683,white,-28.5,-9,4,'zxy')
put(64391,white,-27.5,-9,4,'ZXy')
for s in (-1,1):
    x=-28+s
    pin(x,-9,5,'y',43093)
    put(41669,white,x,-8,5,'XyZ')
    pin(x,-8,4,'Z','32556a')
    pin(x,-7,4,'z')
    put(32291,red,x,-9,4,'zxy')
    axle(3,-28,-8+s,3,'x')
put(32271,black,-29,-9,3,'zxy')

stage(120, 123, 'Fit the touch switch at the lower front, button exposed. Route a 25 cm cable to input 1. Close the foot with three 5L beams. Seat the assembly beside the brick and keep all three targets clear.|Fest trykksensoren lavt foran med knappen fri. Koble en 25 cm kabel til inngang 1. Lukk foten med tre 5L-bjelker. Sett enheten ved klossen og hold alle tre mål frie.|Установите датчик касания внизу спереди, оставив кнопку открытой. Подключите кабель 25 см ко входу 1. Замкните опору тремя балками 5L. Установите узел рядом с блоком. Не перекрывайте мишени.|Setze den Berührungssensor unten vorn mit freiem Taster ein. Schließe ihn mit 25 cm Kabel an Eingang 1 an. Schließe den Fuß mit drei 5L-Trägern. Montiere die Einheit neben dem Stein und halte alle drei Ziele frei.')
put(95648,white,-28,2,6,(-1,0,0,0,.8,.6,0,.6,-.8),0)
put(32271,black,-29,2,-1,'Yxz')
for z in (0,4):
    pin(-30,3,z,'Y',6558)
    pin(-29.5,2,1 if z==0 else 3)
for y in (3,4,5):
    beam(5,-30,y,2,'z','y')
