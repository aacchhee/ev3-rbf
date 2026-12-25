"""ROBODOZ3R, parked with the blade down. The front faces -Z."""
import sys
from pathlib import Path
from math import cos, sin, radians
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import basis, part

STEPS = []
EYE = [.78, -.52, -1]
WHITE, BLACK, RED, BLUE, GREY, DARK, TAN, GOLD, YELLOW = 15,0,4,1,71,72,19,28,14


def stage(first, last, caption, eye=EYE):
    global rows
    rows = []
    STEPS.append((first, last, caption.split('|'), rows, eye))


def matrix(code, angle=0, axis='x'):
    # First two local axes in world space, third chosen by the right-hand rule.
    if len(code) == 2:
        u,v = code
        w = next(a for a in 'xyz' if a not in code.lower())
        code += w if ((u+v+w).lower() in ('xyz','yzx','zxy')) == (u.isupper()==v.isupper()) else w.upper()
    m = list(basis(code))
    i = ('xyz'.index(axis)+1)%3
    j = (i+1)%3
    c,s = cos(radians(angle)), sin(radians(angle))
    for a,b in zip(range(i*3,i*3+3),range(j*3,j*3+3)):
        m[a],m[b] = c*m[a]-s*m[b], s*m[a]+c*m[b]
    return m


def p(pid, col, x, y, z, code='xy', angle=0, axis='x'):
    part(rows, pid, col, x, y, z, matrix(code,angle,axis) if isinstance(code,str) else code)


def pin(x,y,z,code='xy',pid=2780):
    p(pid, {2780:0,6558:1,43093:1,32054:4,3673:71,6628:0,87082:71,32556:19}[pid], x,y,z,code)


def beam(n,x,y,z,code='xy',col=0,angle=0,axis='x'):
    p({2:60483,3:32523,5:32316,7:32524,9:40490,11:32525,13:41239,15:32278}[n],
      col,x,y,z,code,angle,axis)



from math import sqrt, hypot, pi
SHA256 = '59e660be8c1bacc43d7dae3153ec19cea93a960012127375f1d08e3dc534f2d8'
sides = (-1,1)
back = [-.8,-.52,1]
left = [-1,-.5,-.6]
right = [1,-.5,-.6]


def along(pid,col,a,b):
    # Orient the local Z axis from the first socket to the second.
    v = [j-i for i,j in zip(a,b)]
    d = hypot(*v)
    x,y,z = (i/d for i in v)
    h = hypot(y,z)
    p(pid,col,*a,[0,h,x,-z/h,-x*y/h,y,y/h,-x*z/h,z])


stage(2,5,"Lay the EV3 display down. Pin two 13L rails to the battery cover side. Add two 5L rails and 3L spacers. Lay the motor leads in the channels before covering them.|Legg EV3 med skjermen ned. Fest to 13L-bjelker på batterisiden. Sett på to 5L-bjelker og 3L-avstandsstykker. Legg motorkablene i sporene før du lukker dem.|Положите EV3 экраном вниз. Закрепите со стороны батарей две балки 13L, две балки 5L и проставки 3L. Уложите провода моторов в каналы до закрытия.|Lege den EV3 mit dem Display nach unten. Stecke zwei 13L-Träger an die Batterieseite. Ergänze zwei 5L-Träger und 3L-Abstandhalter. Verlege die Motorkabel in den Kanälen.")
p(95646,15,0,0,0,'xY')
for s in sides:
    x=40*s
    for z in (-120,120):
        pin(x,-90,z,'yx')
    beam(13,x,-100,0)
    for z in (-100,-60):
        pin(x,-120,z,'yx',6558)
    for z in (-40,0):
        pin(x,-110,z,'yx')
    beam(5,x,-120,-60)
    beam(3,x,-140,-80)

stage(6,9,"Fit a four-pin block to each side of the medium motor. Fit the fork and black 12T gear on the 3L axle. Pass the 5L axle through the tan bevel. Add both red cranks in phase, ball ends up. Connect A.|Fest en blokk med fire pinner på hver side av mellomstor motor. Monter gaffel og svart 12T-hjul på 3L-akselen. Før 5L-akselen gjennom det lysebrune tannhjulet. Sett begge røde sveiver med kulene opp. Koble til A.|Закрепите блоки с четырьмя штифтами по бокам среднего мотора. Наденьте вилку и чёрную шестерню 12T на ось 3L. Проденьте ось 5L через бежевую шестерню. Установите оба красных кривошипа шарами вверх. Подключите A.|Setze je einen Vierstiftblock an den mittleren Motor. Stecke Gabel und schwarzes 12er-Rad auf die 3L-Achse. Führe die 5L-Achse durch das beige Kegelrad. Richte beide roten Kurbeln mit den Kugeln nach oben aus. Schließe A an.")
p(99455,15,0,-160,-50)
for s in sides:
    p(48989,71,40*s,-160,-40,'Zy')
    p(32184,4,40*s,-120,0,'xz')
    for z in (-20,20):
        pin(30*s,-120,z,'xy' if s>0 else 'Xy',43093)
p(4519,71,0,-160,-60,'zx')
p(87408,0,0,-160,-50,'yz')
for y in (-180,-140):
    pin(0,y,-50,'Zx',43093)
p(32270,0,0,-160,-82)
p(32073,71,0,-160,-100)
p(6589,19,14,-160,-100,'zy')
for s in sides:
    p(32184,4,40*s,-180,-100,'xy')
    p(2736,71,50*s,-200,-100,'Xy' if s>0 else 'xy')


def pivot(s):
    p(32348,0,100*s,-40,-80,'yx',-26.565051)
    pin(90*s,-40,-80,'xy' if s>0 else 'Xy',43093)
    p(60484,0,s*140,-41,-189,'yx',-16)
    pin(110*s,-40,-187)
    pin(120*s,-41,-189,'xy' if s>0 else 'Xy',43093)


stage(10,10,"Join the T and the bent 4×4 beam with the short leg pointing forward. Fit the blue axle pin at the speaker side of the EV3.|Sett sammen T-bjelken og den bøyde 4×4-bjelken med kort ende frem. Fest den blå akselpinnen ved høyttaleren på EV3.|Соедините Т-балку и изогнутую балку 4×4 коротким концом вперёд. Вставьте синюю полуось со стороны динамика EV3.|Verbinde T-Träger und gebogenen 4×4-Träger, kurzer Schenkel nach vorn. Setze den blauen Achsstift an der Lautsprecherseite des EV3 ein.",right)
pivot(1)
stage(11,14,"Stack twelve 3×7 bent beams, short ends curled forward. Stagger the long blue pins as the stack grows. Add two black pins and one upper ball at each edge.|Legg tolv bøyde 3×7-bjelker sammen med korte ender frem. Forskyv de blå langpinnene underveis. Sett to svarte pinner og én kule øverst på hver side.|Сложите двенадцать изогнутых балок 3×7 короткими концами вперёд. Чередуйте позиции синих штифтов. С каждой стороны добавьте два чёрных штифта и верхний шар.|Stapele zwölf gebogene 3×7-Träger mit kurzen Enden nach vorn. Versetze die langen blauen Stifte beim Stapeln. Setze pro Rand zwei schwarze Stifte und oben eine Kugel.")
# Distance between the crank ball and blade ball is eight studs.
tip = -100-sqrt(160**2-72**2-90**2)
def blade(t):
    return -110+t*cos(radians(16)), tip-t*sin(radians(16))
for x in range(-110,111,20):
    p(32271,0,x,-110,tip,'ZX',-16)
for i,x in enumerate(range(-90,100,40)):
    for t in ((20,80) if i%2 else (40,100)):
        pin(x,*blade(t),'xy',6558)
for s in sides:
    for t in (60,80):
        pin(s*120,*blade(t))
    p(2736,71,s*120,-110,tip,'Xy' if s>0 else 'xy')

stage(15,17,"Engage the blade pins in the T. Mirror the pivot on the opposite side. Snap both 9L links onto the upper blade balls and the two crank balls.|Trykk bladpinnene inn i T-stykket. Speil festet på motsatt side. Knepp begge 9L-stagene på kulene øverst på bladet og på sveivene.|Вставьте штифты отвала в Т-балку. Соберите вторую опору зеркально. Защёлкните тяги 9L на верхних шарах отвала и на шарах кривошипов.|Setze die Schildstifte in den T-Träger. Spiegle das Lager auf der anderen Seite. Raste beide 9L-Stangen oben am Schild und an den Kurbelkugeln ein.",left)
pivot(-1)
for s in sides:
    along(32293,0,(s*60,-200,-100),(s*132,-110,tip))


def post(s):
    p(32526,0,60*s,-200,0,'zx')
    beam(7,80*s,-180,0,'zx')
    beam(3,80*s,-120,40,'yx')
    for y,z in [(-120,20),(-120,40),(-140,0),(-200,0)]:
        pin(70*s,y,z)

stage(18,18,"Pin the 3L foot to the black 3×5 L beam. Stand a 7L beam against the long leg and attach this post outside the lift motor.|Fest 3L-foten til den svarte 3×5-vinkelbjelken. Sett en 7L-bjelke langs langsiden og fest stolpen utenpå løftemotoren.|Прикрепите основание 3L к чёрному уголку 3×5. Вдоль него поставьте балку 7L и закрепите стойку снаружи подъёмного мотора.|Stecke den 3L-Fuß an den schwarzen 3×5-Winkelträger. Setze einen 7L-Träger an den langen Schenkel und befestige die Stütze außen am Hubmotor.",right)
post(1)

stage(19,24,"Slide the 5L and 7L axles through the IR sensor cradle. Fit the red bushes. On each arch insert two black pins, a black 3×5 L beam with its short leg down, a blue axle pin and a long blue pin. Connect input 4 before fitting the second post. Keep the lens facing the blade.|Før akslene på 5L og 7L gjennom holderen for IR-sensoren. Sett på røde bøssinger. På hver bue monterer du to svarte pinner, en svart 3×5-vinkel med kort ende ned, en blå akselpinne og en lang blå pinne. Koble til inngang 4 før den andre stolpen monteres. Vend linsen mot bladet.|Проденьте оси 5L и 7L через опору ИК-датчика. Поставьте красные втулки. На каждую арку установите два чёрных штифта, чёрный уголок 3×5 коротким концом вниз, синий штифт с полуосью и длинный синий штифт. Подключите вход 4 до установки второй стойки. Линза смотрит на отвал.|Führe die 5L- und 7L-Achsen durch den IR-Halter. Setze die roten Buchsen auf. Montiere an jedem Bogen zwei schwarze Stifte, einen schwarzen 3×5-Winkel mit kurzem Schenkel nach unten, einen blauen Achsstift und einen langen blauen Stift. Schließe Eingang 4 vor dem zweiten Pfosten an. Die Linse zeigt zum Schild.")
# PDF 19–22. The two 3 × 5 angles have seven round holes apiece.
# Their last two bores line up with the long blue pin and the rear rail.
p(95654,15,0,-300,160)
p(32073,71,0,-300,140)
p(44294,71,0,-300,180)
for s in sides:
    out = 'xy' if s>0 else 'Xy'
    p(32184,4,20*s,-300,160,'xz')
    p(3713,4,40*s,-300,180,'zy')
    # Each axle end seats in a red stop bush. Stagger them by a stud.
    pin(60*s,-300,140,out,32054)
    pin(80*s,-300,180,out,32054)
    p(32009,0,60*s,-300,0,'yx')
    pin(70*s,-240,0)
    pin(70*s,-300,100)
    p(32526,0,80*s,-300,100,'yX')
    pin(90*s,-300,160,out,43093)
    pin(100*s,-260,180,out,6558)

stage(25,30,"Fit the second post with a 3×5 L beam. Join five double-bent beams to form the hood. Mount the red lamp carriers and two grey rims. Add the white cheek panels. Stack the two grey sleeves for the exhaust and lock the hood between the posts with two studded 3L axles.|Fest den andre stolpen med en 3×5-vinkel. Bygg panseret av fem dobbeltbøyde bjelker. Monter de røde lysfestene og to grå felger. Fest hvite sidepaneler. Stable to grå hylser som eksosrør og fest panseret mellom stolpene med to 3L-aksler med knott.|Установите вторую стойку с уголком 3×5. Соберите капот из пяти балок с двойным изгибом. Установите красные опоры фар и два серых обода. Добавьте белые панели. Соберите выхлопную трубу из двух серых втулок и закрепите капот между стойками двумя осями 3L с выступом на конце.|Befestige den zweiten Pfosten mit einem 3×5-Winkel. Baue die Haube aus fünf doppelt gebogenen Trägern. Montiere rote Lampenhalter und zwei graue Felgen. Setze die weißen Seitenverkleidungen an. Stapele zwei graue Hülsen als Auspuff und befestige die Haube mit zwei 3L-Achsen mit Noppe zwischen den Pfosten.",left)
post(-1)
for x in range(-40,41,20):
    p(32009,0,x,-220,-160,'yx')
for s in sides:
    for z in ((-20,-80) if s>0 else (-40,-100)):
        pin(20*s,-220,z,'xy',6558)
    for z in ((-40,-60) if s>0 else (-60,-80)):
        pin(50*s,-220,z)
    p(32184,4,s*60,-160,-160)
    pin(50*s,-180,-160,'xy' if s>0 else 'Xy',43093)
    p(32062,4,50*s,-140,-160)
    pin(60*s,-160,-170,'zx')
    p(42610,71,s*60,-160,-180)
    p(64391 if s>0 else 64683,15,60*s,-220,0,'YX' if s>0 else 'yx')
    p(6587,28,60*s,-220,0,'xy' if s>0 else 'Xy')
for y in (-270,-310):
    p(75535,71,-100,y,-20,'yx')
for y in (-250,-290,-330):
    pin(-100,y,-20,'yx')
p(42610,71,-100,-340,-20,'xz')

def roller(s):
    # Upper roller under the belt, separate from the rear output.
    p(32009,0,100*s,-180,80,'zX')
    pin(90*s,-20,80,'xy' if s>0 else 'Xy',43093)
    pin(90*s,-40,80)
    p(87083,72,130*s,-80,80,'Xy' if s>0 else 'xy')
    for x in (120,160):
        p(32498,0,s*x,-80,80,'zy')
    p(3713,4,140*s,-80,80,'zy')


stage(31,32,"Fit a stopped 4L axle through the double bend. Sandwich the red bush between two 36T gears. Attach the upright with the roller outside the EV3.|Før en 4L-stoppaksel gjennom dobbeltbøyen. Sett en rød bøssing mellom to 36T-hjul. Fest stolpen med rullen utenpå EV3.|Проденьте ось 4L с упором через гнутую балку. Между шестернями 36T поставьте красную втулку. Закрепите стойку роликом наружу.|Schiebe eine 4L-Anschlagachse durch den doppelt gebogenen Träger. Lege die rote Buchse zwischen zwei 36er-Räder. Montiere die Stütze mit der Rolle außen.",right)
roller(1)
stage(33,35,"Fit two red blocks to an 11L crossbar. Build the central bracket from two black 2×4 L beams and a 3L crosspiece. Seat it behind the lift motor and bring the leads up beside it.|Sett to røde koblinger på en 11L-tverrbjelke. Bygg midtfestet av to svarte 2×4-vinkler og en 3L-bjelke. Fest det bak løftemotoren og før kablene opp langs siden.|Поставьте два красных блока на балку 11L. Соберите центральную скобу из двух чёрных уголков 2×4 и перекладины 3L. Закрепите за мотором подъёма и выведите провода сбоку.|Setze zwei rote Verbinder auf den 11L-Querträger. Baue die mittlere Halterung aus zwei schwarzen 2×4-Winkeln und einem 3L-Querstück. Setze sie hinter den Hubmotor und führe die Kabel seitlich hoch.",back)
beam(11,0,-160,120,'yz',4)
for s in sides:
    pin(80*s,-160,130,'zx',43093)
    p(41678,4,80*s,-160,140,'xz')
    for x in (70,90):
        pin(x*s,-140,150,'zx')
    p(32140,0,20*s,-220,160,'zx')
p(32034,4,0,-160,160)
for z, axis in ((130,'zx'), (190,'Zx')):
    pin(0,-160,z,axis,43093)
p(42003,4,0,-200,160)
beam(3,0,-160,200,'yz')
pin(0,-160,160,'xy',6558)
p(4519,71,0,-220,160)

stage(36,39,"Stand the 5×7 frame on end and pin a large motor to each side, red hubs down. Add two 5L beams and the white rear skirts. Bridge the upper tabs with two 9L beams, leaving the sockets clear.|Sett 5×7-rammen på høykant og fest en stor motor på hver side med røde nav nederst. Monter to 5L-bjelker og hvite bakpaneler. Koble de øvre festene med to 9L-bjelker uten å dekke kontaktene.|Поставьте раму 5×7 вертикально. Прикрепите большие моторы красными ступицами вниз. Добавьте две балки 5L и белые панели. Сверху поставьте две балки 9L, оставив разъёмы открытыми.|Stelle den 5×7-Rahmen hochkant und stecke die großen Motoren mit den roten Naben unten an die Seiten. Ergänze zwei 5L-Träger und weiße Heckteile. Verbinde die oberen Laschen mit zwei 9L-Trägern neben den Buchsen.",back)
p(64179,71,0,-60,240,'xz')
for s in sides:
    p(95658,15,60*s,0,180,'xZ')
    for y in (-40,-80):
        pin(60*s,y,240,'xy' if s>0 else 'Xy',6558)
    beam(5,80*s,-60,240,'zx')
    for y in (-20,-100):
        pin(90*s,y,240)
    p(64683 if s>0 else 64391,15,110*s,-100,240,'xZ')
    for z in (200,280):
        for x in (40,80):
            pin(s*x,-210,z,'yx')
for z in (200,280):
    beam(9,0,-220,z,'Zy')

stage(40,42,"Mount the touch sensor on the two red blocks with the button to the rear. Add a black 2×4 L beam to each motor, axle hole down. Join the drive unit to the cab, routing touch to 1, left drive to C and right drive to B.|Fest trykksensoren på de røde blokkene med knappen bakover. Sett en svart 2×4-vinkel på hver motor med akselhullet ned. Koble drivenheten til førerhuset, trykksensor til 1, venstre motor til C og høyre til B.|Поставьте датчик касания на красные блоки кнопкой назад. Добавьте по чёрному уголку 2×4 на каждый мотор, крестообразным отверстием вниз. Пристыкуйте привод к кабине. Подключите датчик к 1, левый мотор к C и правый к B.|Setze den Tastsensor mit dem Knopf nach hinten auf die roten Blöcke. Setze an jeden Motor einen schwarzen 2×4-Winkel mit dem Achsloch nach unten. Verbinde Antrieb und Kabine. Schließe den Tastsensor an 1, links an C und rechts an B an.",back)
p(95648,15,0,-260,220,'Xy')
pin(0,-260,200,'xy',6558)
p(4519,71,0,-260,220)
for s in sides:
    p(42003,4,s*20,-260,220,'Yz')
    pin(20*s,-240,200,'yx',43093)
    p(32140,0,60*s,-120,180,'Zx')
    for y in (-140,-180):
        pin(80*s,y,180,'xy',6558)
    pin(60*s,-180,160,'Xy' if s>0 else 'xy',32054)
    p(4519,71,100*s,-180,160)


def strut(s):
    beam(9,100*s,-220,180,'zx')
    for y in (-240,-280):
        pin(110*s,y,180)


def rail(s):
    beam(15,100*s,0,60,'yx')
    pin(100*s,0,-60,'xy',6558)
    for z in (-80,-40,40):
        pin(90*s,0,z)
    for z in (-20,160,200):
        pin(110*s,0,z)
    for z in (-40,180):
        beam(3,120*s,0,z,'yx')
    for x in (120,140,160):
        beam(2,x*s,0,20,'yx')
    pin(110*s,0,0)
    pin(160*s,0,40,'xy',6558)
    p(32073,71,140*s,0,20)
    p(32209,72,150*s,0,-20,'xy' if s>0 else 'Xy')
    p(55013,72,110*s,0,180,'xy' if s>0 else 'Xy')
    for z in (-20,180):
        p(56145,0,150*s,0,z,'Zy' if s>0 else 'zy')
        p('32123b',14,175*s,0,z,'Zy')
    beam(13,190*s,0,80,'yx')


def belt(s):
    # Support contour in (Z,Y), sampled at equal pitch around the three centres.
    # The middle of a straight tread's running face is local (0,-40,0).
    support = []
    for k in range(720):
        a = pi*k/360
        c,d = cos(a),sin(a)
        z,y,r = max([(-20,0,40),(180,0,40),(80,-80,51)], key=lambda t:t[0]*c+t[1]*d+t[2])
        support.append((z+c*r,y+d*r))
    support.append(support[0])
    edges = [(a,b,hypot(b[0]-a[0],b[1]-a[1])) for a,b in zip(support,support[1:])]
    pitch = sum(l for a,b,l in edges)/36
    def at(t):
        t %= 36*pitch
        for (u,v),(w,h),length in edges:
            if t <= length:
                return (u+(w-u)*t/length,v+(h-v)*t/length)
            t -= length
        return support[0]
    for k in range(36):
        z,y = at(k*pitch)
        a,b = at((k-.5)*pitch)
        c,d = at((k+.5)*pitch)
        tz,ty = (c-a)/hypot(c-a,d-b),(d-b)/hypot(c-a,d-b)
        p('53992k01',256,s*150,y+40*tz,z-40*ty,[0,0,-1,ty,tz,0,tz,-ty,0])


def rear_corner(s):
    p(32140,0,120*s,-180,160,'zX')


stage(43,44,"Close the right rear post with a 9L beam. Start the track frame with a 15L inner rail. Pin a 3L spacer at each end, leaving room for the axles.|Lukk høyre bakstolpe med en 9L-bjelke. Begynn belterammen med en 15L-innerskinne. Fest et 3L-avstandsstykke i hver ende med plass til akslene.|Закройте заднюю правую стойку балкой 9L. Начните раму гусеницы с внутренней балки 15L. Поставьте проставки 3L по концам, оставив отверстия для осей.|Ergänze den rechten hinteren Pfosten mit einem 9L-Träger. Beginne den Kettenrahmen mit einer 15L-Innenschiene. Stecke an beide Enden 3L-Abstandhalter und lass die Achslöcher frei.",right)
strut(1)
rail(1)
# Move the wheel and reinforcement references into the next operation.
inner = rows
cut = 3+1+1+3+3+2
stage(45,47,"Add three short spacers on a 5L axle. Mount the front rim on the short stopped axle and the rear rim on the 8L axle. Fit half bushes and the 13L outer rail. Engage the rear hub.|Sett tre korte avstandsstykker på en 5L-aksel. Fest fremre felg på kort stoppaksel og bakre på 8L-aksel. Sett på halvbøssinger og ytre 13L-bjelke. Koble til baknavet.|Наденьте три короткие проставки на ось 5L. Передний обод поставьте на короткую ось с упором, задний на 8L. Добавьте полувтулки и наружную балку 13L. Вставьте ось в заднюю ступицу.|Schiebe drei kurze Abstandhalter auf die 5L-Achse. Setze die vordere Felge auf die kurze Anschlagachse, die hintere auf die 8L-Achse. Ergänze Halbbuchsen und 13L-Außenschiene. Verbinde die hintere Nabe.",right)
rows.extend(inner[cut:])
del inner[cut:]
stage(48,49,"Loop a single belt over the two rims and twin gears, teeth out. Add the small rear elbow above it.|Tre ett belte rundt begge felgene og tannhjulene med knastene ut. Fest den lille vinkelen bak over beltet.|Натяните гусеницу на два обода и пару шестерён выступами наружу. Поставьте задний уголок над ней.|Lege ein Band mit den Stollen nach außen um beide Felgen und das Zahnradpaar. Setze den kleinen hinteren Winkel darüber.",right)
belt(1)
rear_corner(1)

stage(50,52,"Build the second roller on the opposite face of its bent support. Keep the red bush between the gears. Add the second 9L rear post.|Bygg den andre rullen på motsatt side av den bøyde støtten. La den røde bøssingen ligge mellom hjulene. Fest den andre 9L-stolpen bak.|Соберите второй ролик на обратной стороне гнутой опоры. Оставьте красную втулку между колёсами. Добавьте вторую заднюю стойку 9L.|Baue die zweite Rolle auf der Gegenseite des gebogenen Trägers. Die rote Buchse liegt zwischen den Rädern. Ergänze den zweiten hinteren 9L-Pfosten.",left)
roller(-1)
strut(-1)
stage(53,56,"Mirror the complete left frame. Space the 15L and 13L rails with the short beams. Fit both rims and half bushes, then slide the long stopped axle into the second motor.|Speil hele venstre ramme. Hold 15L- og 13L-skinnene fra hverandre med korte bjelker. Monter felger og halvbøssinger og skyv den lange stoppakselen inn i den andre motoren.|Соберите зеркально левую раму. Между балками 15L и 13L поставьте короткие проставки. Добавьте обода и полувтулки и введите длинную ось с упором во второй мотор.|Spiegle den linken Rahmen. Setze die kurzen Träger zwischen 15L- und 13L-Schiene. Ergänze beide Felgen und Halbbuchsen und schiebe die lange Anschlagachse in den zweiten Motor.",left)
rail(-1)
stage(57,58,"Stretch the second belt over the rims and upper roller. Check that both lower runs lie flat. Fit the left rear elbow.|Legg det andre beltet over felgene og topprullen. Se etter at begge beltene ligger flatt nederst. Fest venstre bakvinkel.|Наденьте вторую гусеницу на обода и верхний ролик. Проверьте, что обе нижние ветви ровные. Установите левый задний уголок.|Lege das zweite Band über Felgen und obere Rolle. Prüfe, ob beide unteren Abschnitte flach aufliegen. Befestige den linken hinteren Winkel.",left)
belt(-1)
rear_corner(-1)

stage(59,61,"Mirror the curved white covers over the motor sockets. Fix each cover to a 2×4 L beam with one black pin and one blue axle pin. Mount both brackets on the cab and add the red tips.|Speil de hvite dekslene over motorkontaktene. Fest hvert deksel til en 2×4-vinkel med en svart pinne og en blå akselpinne. Monter vinklene på førerhuset og sett på de røde spissene.|Зеркально установите белые кожухи над разъёмами моторов. Прикрепите каждый кожух к уголку 2×4 чёрным штифтом и синим штифтом с полуосью. Установите уголки на кабину и добавьте красные наконечники.|Setze die weißen Hauben spiegelbildlich über die Motorbuchsen. Befestige jede Haube mit je einem schwarzen Stift und einem blauen Achsstift am 2×4-Winkel. Stecke die Winkel an die Kabine und ergänze die roten Spitzen.",back)
for s in sides:
    p(32140,0,120*s,-280,240,'yx')
    p(61071 if s>0 else 61070,15,s*100,-280,240,'Xy')
    pin(110*s,-280,220)
    pin(110*s,-280,240,'xy' if s>0 else 'Xy',43093)
    p(41669,4,100*s,-300,160,'Yx' if s>0 else 'yX')

stage(62,63,"Keep the beacon separate. Check the routing diagram with the blade forward. Lead A between the rails, C to the left track, B to the right, 1 to touch and 4 to IR. Leave the lift links clear.|Hold fjernkontrollen løs. Sjekk kabelskissen med bladet frem. Før A mellom skinnene, C til venstre belte, B til høyre, 1 til trykk og 4 til IR. Hold stagene frie.|Пульт оставьте отдельно. Поверните отвал вперёд и сверьте схему. Проведите A между балками, C к левой гусенице, B к правой, 1 к датчику касания и 4 к ИК. Не задевайте тяги.|Lass die Fernbedienung lose. Prüfe den Kabelplan mit dem Schild nach vorn. Führe A zwischen den Schienen, C zur linken und B zur rechten Kette, 1 zum Taster und 4 zu IR. Lass die Hubstangen frei.",left)
p(72156,15,-320,-5,-100,'zy')
