"""EV3MEG. Stud coordinates, origin halfway between the drive hubs."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import *

STEPS = []
tan = 19
# Stud coordinates. Side assemblies use a reflected world X and a reflected
# local symmetry axis of each part, so all placements remain right handed.
dx, hand = 0, 1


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


EYE = [-.96, -.74, 1.65]
SHA256 = '81a81534edac4f7a188a52a23859eb6075ae1b386e3fdf5da18938b6e7e0b0a7'
BACK = [.94, -.66, -1.2]


def wheel(z):
    put(56145, black, 9, 0, z, 'zyX', 0)
    put(44309, black, 9, 0, z, 'zyX', 0)


def front(s):
    global hand
    hand = s
    page = 2 if s==1 else 54
    stage(page, page+2, 'Lay out the 15L side rail. Pin the short leg of the L against its inner face. Stand the bent beam beside it and insert the red pivot from outside.|Legg ut 15L-skinnen. Fest den korte siden av L-bjelken på innsiden. Reis den bøyde bjelken ved siden av og sett inn den røde dreiepinnen utenfra.|Положите боковую балку 15L. Прикрепите короткую сторону уголка изнутри. Рядом поставьте изогнутую балку и вставьте красный шарнир снаружи.|Lege die 15L-Schiene hin. Stecke den kurzen L-Schenkel innen an. Stelle den gebogenen Träger daneben und stecke den roten Drehstift von außen ein.', [-s,-.58,1])
    beam(15,7,0,7)
    for z in (10,0):
        pin(6.5,0,z)
    for z in (8,4,3):
        pin(6,0,z,'X',6558)
    put(32526,black,6,-4,8,'zxy')
    pin(5.5,-4,8)
    put(32271,black,5,1,8,'zXY')
    pin(5,-5.6,8.8,'X',32054)
    stage(page+3, page+(5 if s==1 else 6), 'Fit the grey four-pin block and sleeve near the front end. Centre a 6L axle between yellow half bushes. Fit the tyre on its rim, slide it onto the axle and lock it with a red bush.|Fest den grå blokken og røret foran. Sentrer en 6L-aksel mellom gule halvhylser. Sett dekket på felgen, skyv hjulet på akselen og lås med en rød hylse.|У переднего края поставьте серый блок и трубку. Вставьте ось 6L между жёлтыми полувтулками. Наденьте шину на диск, установите колесо и закрепите красной втулкой.|Befestige vorn den grauen Vierstiftblock und die Hülse. Zentriere die 6L-Achse zwischen gelben Halbbuchsen. Ziehe den Reifen auf und sichere das Rad mit einer roten Buchse.',[s,-.5,1])
    put(48989,grey,6,0,12,'yzx',0)
    put(75535,grey,4.5,0,11)
    pin(3.5,0,11)
    axle(6,7,0,12)
    for x in (5.25,7.75):
        bush(x,0,12,'x',True)
    wheel(12)
    bush(9.75,0,12)
    hand = 1


def arch(s):
    global hand
    hand = s
    page = 8 if s==1 else 46
    stage(page, page+2, 'Start the rear upright on a 4L stop axle. Turn the short L toward the motor. Insert the grey ball below the two red blocks so the link can reach it.|Start bakstolpen med en 4L-stoppaksel. Vend den korte L-en mot motoren. Sett den grå kulen under de røde festene slik at staget når den.|Начните заднюю стойку с оси 4L с упором. Поверните малый уголок к мотору. Поставьте серый шар под красными блоками для тяги.|Baue die hintere Stütze auf einer 4L-Anschlagachse. Drehe das kurze L zum Motor. Setze die graue Kugel unter die roten Blöcke, damit die Stange sie erreicht.',[s,-.4,-1])
    put(32009,black,8,-7,-3,'zXY')
    pin(7,0,-3,'X',6558)
    axle('4s',6.5,-1,-3)
    put(32140,black,7,-1,-3,'Yxz')
    for y in (-1,-2):
        pin(6.5,y,0)
    put(6536,red,9,-6,-1,'YZx')
    put(32184,red,9,-6,-2,'yxZ')
    axle(2,9,-6,-1,'y')
    pin(9,-5.5,-1,'Y',2736,grey)
    for y in (-6,-7):
        pin(8.5,y,-2)
    stage(page+3, page+6, 'Join the two red blocks with a 5L axle. Fit the bent lower rail against the upright, red stop pins pointing inward. Keep the front end level with the wheel rail.|Koble de røde blokkene med en 5L-aksel. Fest den bøyde skinnen på stolpen med de røde pinnene innover. Hold forenden på høyde med hjulskinnen.|Соедините красные блоки осью 5L. Закрепите нижнюю изогнутую балку на стойке красными штифтами внутрь. Совместите её передний конец с боковой балкой.|Verbinde die roten Blöcke mit einer 5L-Achse. Befestige die gebogene untere Schiene mit den roten Stiften nach innen. Richte das Vorderende an der Radschiene aus.',[-s,-.72,-1.6])
    for x in (6,9):
        put(42003,red,x,-1,-3,'ZYX')
    axle(5,7,1,-3)
    for y in (-2,-1):
        pin(9.5,y,-3)
    pin(9,0,-3.5,'Z',43093)
    put(32009,black,6,0,-3,'YXZ')
    for y in (-2,-4):
        pin(5,y,-3,'X',32054)
    hand = 1


def drive(s):
    global hand
    hand = s
    page = 16 if s==1 else 38
    stage(page, page+3, 'Attach a 7L rail to the large motor. Slide the shouldered axle in from the short side and trap the red socket between the motor lugs. Cap the rail with the pinned T-bracket.|Fest en 7L-skinne på den store motoren. Før akselen inn fra den korte siden og lås det røde festet mellom motorørene. Sett T-festet på enden.|Закрепите балку 7L на большом моторе. Вставьте ось с буртиком коротким концом и зажмите красный блок между проушинами. Установите Т-образную опору.|Befestige eine 7L-Schiene am großen Motor. Führe die abgesetzte Achse von der kurzen Seite ein. Halte den roten Block zwischen den Laschen und stecke den T-Halter oben an.',[-s,-.45,.82])
    put(95658,white,4,0,0,'Xzy',0)
    beam(7,2,-8,0,'y')
    pin(3,-9,0,'x',6558)
    pin(5,-10,0,'x',32209,dark)
    put(6536,red,4,-10,0,'xyz')
    beam(3,5,-12,0,'z')
    put(60484,black,6,-12,1,'yxZ')
    for z in (-1,0):
        pin(5.5,-12,z)
    pin(5,-11,0,'X',6558)
    pin(6,-12,1,'x',32054)

    stage(page+4, page+6, 'Close the outer face with a 9L rail. Push the 36-tooth gear onto the top shaft. Seat the drive upright with the red motor hub low and the socket at the top.|Lukk utsiden med en 9L-skinne. Skyv tannhjulet med 36 tenner på øvre aksel. Sett motoren loddrett med rødt nav nede og kontakt oppe.|Закройте внешнюю сторону балкой 9L. Наденьте шестерню с 36 зубьями на верхнюю ось. Поставьте мотор вертикально красной ступицей вниз, разъёмом вверх.|Schließe die Außenseite mit einer 9L-Schiene. Schiebe das Rad mit 36 Zähnen auf die obere Welle. Stelle den Motor mit der roten Nabe nach unten und der Buchse nach oben auf.',[s,-.55,1])
    beam(9,6,-7,0,'y')
    put(32498,black,7,-10,0,'yzx',0)
    hand = 1


def drive_wheel(s):
    global hand
    hand = s
    page = 23 if s==1 else 61
    stage(page,page,'Fit the yellow half bush inside the rim. Pass the stopped 8L axle through the rear wheel and into the red motor hub. Leave space between the tyre and rail.|Sett den gule halvhylsen inni felgen. Før 8L-stoppakselen gjennom bakhjulet og inn i det røde motornavet. La det være klaring ved skinnen.|Поставьте жёлтую полувтулку в диск. Проденьте ось 8L с упором через заднее колесо в красную ступицу мотора. Оставьте зазор у балки.|Setze die gelbe Halbbuchse in die Felge. Führe die 8L-Anschlagachse durch das Hinterrad in die rote Motornabe. Lasse Platz zwischen Reifen und Schiene.',[s,-.42,1])
    wheel(0)
    axle('8s',6,0,0)
    bush(8.1,0,0,'x',True)
    hand = 1


front(1)
arch(1)
stage(15,15,'Bridge the two blue pins with a 5L beam and add the second grey block. Keep its free pins facing in.|Koble de blå pinnene med en 5L-bjelke. Sett på den andre grå blokken med pinnene innover.|Соедините синие штифты балкой 5L. Поставьте второй серый блок штифтами внутрь.|Verbinde die blauen Stifte mit einem 5L-Träger. Setze den zweiten grauen Block mit freien Stiften nach innen ein.')
beam(5,5,0,5)
put(48989,grey,4,0,5,'yzx')
drive(1)
drive_wheel(1)

stage(24,25,'Join two grey frames end to end with two black pins. Pin the 7L beams along the sides and mount the short white panels above them. Leave the centre open.|Koble to grå rammer ende mot ende med to svarte pinner. Fest 7L-bjelkene langs sidene og de korte hvite panelene over dem. Hold midten åpen.|Соедините торцы двух серых рам двумя чёрными штифтами. По бокам поставьте балки 7L и короткие белые панели. Оставьте середину открытой.|Verbinde die grauen Rahmen stirnseitig mit zwei schwarzen Stiften. Befestige die 7L-Träger an den Seiten und die kurzen weißen Teile darüber. Lasse die Mitte frei.')
for x in (-2.5,2.5):
    put(64179,grey,x,0,7)
for z in (5,9):
    pin(0,0,z)
for s in (-1,1):
    beam(7,s*4,-1,5)
    put(64683 if s>0 else 64391,white,4*s,-1,2)
    for z in (4,5,6,7):
        pin(4*s,-.5,z,'y')
beam(5,-5,0,5)
put(48989,grey,-4,0,5,'yzx')

stage(26,29,'Stand the H-frame on edge and pin on the L. Put a knob wheel on the 7L shaft. Align the two 24-tooth gears in the gap between the beams.|Reis H-rammen på kanten og fest L-bjelken. Sett et knasthjul på 7L-akselen. Rett inn begge tannhjulene med 24 tenner mellom bjelkene.|Поставьте Н-раму на ребро и закрепите уголок. Наденьте кулачковое колесо на ось 7L. Совместите две шестерни с 24 зубьями между балками.|Stelle den H-Rahmen hochkant und stecke den Winkel an. Schiebe ein Knopfrad auf die 7L-Achse. Richte die beiden 24-Zahn-Räder zwischen den Trägern aus.',[-1,-.28,-1])
put(64178,grey,0,-2,-3,'yZX')
pin(0,-2,-2.5,'z')
put(32526,black,-1,-4,-3,'XyZ')
axle(7,0,-4.5,-2,'y')
put('3648b',dark,0,-4,-2,'zxy')
put(32072,black,0,-1.6,-2,'zxy')
beam(7,0,-5,0,'z','y')
axle(5,0,-5,1,'y')
put('3648b',dark,0,-4,1,'zxy')

stage(30,32,'Place the five red cross blocks along the 7L beam. Cap them with the 5L beam and two blue axle pins. Keep the vertical gear shafts parallel.|Sett de fem røde kryssfestene på 7L-bjelken. Lukk med 5L-bjelken og to blå akselpinner. Hold akslene parallelle.|Установите пять красных соединителей на балку 7L. Замкните их балкой 5L и двумя синими полуосями. Оси должны быть параллельны.|Setze fünf rote Kreuzverbinder auf den 7L-Träger. Schließe sie mit dem 5L-Träger und zwei blauen Achsstiften. Halte die Wellen parallel.')
for x in (-1,1):
    pin(x,-4,-3,'Y',6558)
    pin(0,-5.5,x+1,'y')
for z in range(-2,3):
    put(32184,red,0,-6,z,'yxZ')
beam(5,0,-6,3,'x','z')
for x in (-2,2):
    pin(x,-6,2.5,'z',43093)

stage(33,36,'Insert both stopped axles through the T-bracket and the red blocks. Add the upper knob gear and the two red guides. Fit the transmission between the motor and front frames.|Før begge stoppakslene gjennom T-festet og de røde blokkene. Monter øvre knasthjul og to røde føringer. Sett giret mellom motoren og rammene foran.|Пропустите обе оси с упорами через Т-опору и красные блоки. Поставьте верхнее кулачковое колесо и красные направляющие. Закрепите передачу между мотором и передними рамами.|Stecke die Anschlagachsen durch den T-Halter und die roten Blöcke. Montiere das obere Knopfrad und die roten Führungen. Setze das Getriebe zwischen Motor und vordere Rahmen ein.',[-1,-.6,1])
put(60484,black,0,-7,-5,'xyz')
for x in (-1,1):
    axle('8s',x,-6,-.5,'Z')
put(32072,black,0,-7,1,'zxy')
for x in (-1,1):
    put(42003,red,x,-7,0,'xyz')

stage(37,37,'Slide the 12-tooth pinion onto the long stop axle. Feed it across the motor support, through the red sleeve and the knob wheel. Mesh it below the 36-tooth gear.|Skyv 12-tannshjulet på stoppakselen. Før den gjennom motorfestet, den røde skjøten og knasthjulet. La det lille tannhjulet gripe inn under det store.|Наденьте шестерню с 12 зубьями на ось с упором. Проведите её через опору, красную муфту и кулачковое колесо. Совместите с нижними зубьями большой шестерни.|Schiebe das 12-Zahn-Ritzel auf die Anschlagachse. Führe sie durch die Halterung, die rote Muffe und das Knopfrad. Verzahne das Ritzel unter dem großen Rad.',[1,-.5,1])
axle('8s',4,-7,0)
put(32270,black,7,-7,0,'yzx')
put(59443,red,2,-7,0,'yzx')
put(32072,black,0,-7,0,'yzx')
drive(-1)
stage(45,45,'Mount the other 12-tooth pinion with the red bush at its outer end. Align both pinions with the large gears before closing the second side.|Monter det andre 12-tannshjulet med den røde hylsen ytterst. Rett inn begge småhjulene mot de store før siden lukkes.|Установите вторую малую шестерню с красной втулкой снаружи. До закрытия рамы совместите малые и большие шестерни.|Setze das zweite Ritzel mit der roten Buchse nach außen auf. Richte beide Ritzel an den großen Rädern aus, bevor du die Seite schließt.')
axle('8s',-4,-7,0,'X')
put(32270,black,-7,-7,0,'yzx')
bush(-7.85,-7,0)

arch(-1)
stage(53,53,'Turn the frame over. Pin the two bent braces under the motors with their bends facing outward. Confirm that the blue pins are at the two ends of the rear bridge.|Snu rammen. Fest de to bøyde støttene under motorene med knekkene utover. Kontroller at de blå pinnene står i hver sin ende av broen.|Переверните раму. Закрепите две распорки под моторами изгибами наружу. Проверьте синие штифты по концам перемычки.|Drehe den Rahmen um. Befestige die beiden gebogenen Streben unter den Motoren mit dem Knick nach außen. Prüfe die blauen Stifte an den Enden der Brücke.',[.6,1.4,-1])
for s in (-1,1):
    put(32009,black,9*s,0,-4,'YZx' if s>0 else 'YzX')
    pin(s*4,0,-3.5,'z')
    pin(s,0,-3.5,'Z',43093)
front(-1)
drive_wheel(-1)

stage(62,63,'Pin red blocks in pairs near both ends of the 11L bumper. Centre the grey connector. Fit the colour sensor on a 3L axle with its lens down and plug a 25 cm lead into the sensor.|Sett røde fester parvis nær endene på 11L-støtfangeren. Sentrer det grå festet. Monter fargesensoren på en 3L-aksel med linsen ned og koble til en 25 cm kabel.|Поставьте по два красных блока у концов бампера 11L. По центру закрепите серый блок. Установите датчик цвета линзой вниз на ось 3L и подключите кабель 25 см.|Befestige zwei rote Blöcke an jedem Ende des 11L-Stoßfängers. Setze den grauen Verbinder mittig ein. Montiere den Farbsensor auf einer 3L-Achse mit der Linse nach unten und stecke ein 25-cm-Kabel ein.')
beam(11,0,-1,13,'x','z',red)
for s in (-1,1):
    for x in (3,5):
        pin(x*s,-1,13,'z',6558)
        pin(x*s,-.5,11 if x==5 else 10,'Y',43093)
    for z in (12,14):
        put(42003,red,s*4,-1,z,'yxZ')
put(48989,grey,0,-1,14,'yxZ')
for x in (-1,1):
    pin(x,-.5,13,'y')
put(95650,white,0,-1,15,'xzY',0)
axle(3,0,-1,15)
for x in (-1,1):
    put(32184,red,x,-1,14,'xZy')

stage(64,68,'Slide the red connector between the forked tabs of the medium motor. Centre two 3L axles through the side supports. Join the grey cross pins to the 13L rail and add its end pins.|Skyv den røde koblingen mellom ørene på den mellomstore motoren. Sentrer to 3L-aksler i sidefestene. Fest krysspinnene på 13L-skinnen og monter endepinnene.|Поставьте красный блок между проушинами среднего мотора. Вставьте две оси 3L в боковые опоры. Присоедините серые штифты к рейке 13L. Добавьте крайние штифты.|Schiebe den roten Verbinder zwischen die Laschen des mittleren Motors. Zentriere zwei 3L-Achsen in den Haltern. Stecke die grauen Querstifte in die 13L-Schiene und ergänze die Endstifte.',BACK)
put(99455,white,0,-6.5,-2,'xzY',0)
put(32184,red,0,-9,-4,'xyz')
for s in (-1,1):
    axle(3,1.5*s,-9,-4)
    beam(2,2*s,-9,-4,'Y')
    for x in (2,3):
        put(87082,grey,x*s,-11,-4,'yxZ')
    pin(s*3,-11.5,-4,'y')
    pin(s*4,-11.5,-4,'y')
    pin(s*5,-11,-4,'y',6558)
beam(13,0,-12,-4,'x','y')

stage(69,72,'Add the two curved panels. Lower the motor vertically, socket up. Build the rear cover on three 9L rails, then fit it between the curved panels. Insert the 25 cm motor cable.|Sett på de to buede panelene. Senk motoren loddrett med kontakten opp. Bygg bakdekselet på tre 9L-skinner og sett det mellom buene. Sett i motorkabelen på 25 cm.|Установите изогнутые панели. Опустите мотор разъёмом вверх. Соберите заднюю крышку на трёх балках 9L и закрепите между панелями. Вставьте кабель 25 см.|Setze die beiden gebogenen Verkleidungen auf. Senke den Motor mit der Buchse nach oben ab. Baue die Rückwand auf drei 9L-Schienen und stecke sie dazwischen. Schließe das 25-cm-Kabel an.',BACK)
put(61070,white,5,-11,-4,'YzX')
put(61071,white,-5,-11,-4,'yzx')
for x in (-2,0,2):
    beam(9,x,-5,-6,'y','z')
for x in (-1,1):
    put(48989,grey,x,-6,-6,'ZYX')
    for y in (-1,-3,-5,-7,-9):
        pin(x*2,y,-6.5,'z')
pin(0,-9,-6.5,'z')
put(64393,white,-3,-11,-6,'zxy')
put(64681,white,3,-11,-6,'ZXy')

stage(73,77,'Build the first side of the neck. Put red sockets on both ends of the long blue pin. Aim the paired bent beams upward and forward. Add the 3L axle for the sensor.|Bygg første side av halsen. Sett røde fester i begge endene av den lange blå pinnen. Vend de bøyde bjelkene opp og frem. Monter 3L-akselen for sensoren.|Соберите первую сторону шеи. Установите красные втулки на концах длинного синего штифта. Направьте балки вверх и вперёд. Вставьте ось 3L для датчика.|Baue die erste Halsseite. Setze rote Verbinder auf beide Enden des langen blauen Stifts. Richte die gebogenen Träger nach oben und vorn. Ergänze die 3L-Achse des Sensors.')
neck = (0,-1,0,.8,0,-.6,.6,0,.8)
put(32271,black,0,-15,-4,neck)
pin(0,-15.6,-3.2,'x',6558)
pin(0,-17.4,-.8,'x',6558)
for x in (-1,1):
    put(32013,red,2*x,-15,-4,'xzY')
    pin(2*x,-13.5,-4,'Y',43093)
put(32271,black,1,-15,-4,neck)
put(32271,black,2,-12,0,'zXY')
pin(1.5,-17,0)
pin(2,-18,0,'X',6558)
axle(3,2,-12,0)
put(32013,red,3,-12,0,'xzY')
pin(3,-11.5,1,'Y',43093)
axle(3,0,-18.04,2.72)
pin(0,-18.32,1.76,'X',6558)

stage(78,82,'Connect the 35 cm IR lead before closing the neck. Fit the second side, secure it to the 13L shoulder beam and lower both red stop pins. Both black windows must face ahead.|Koble til IR-kabelen på 35 cm før halsen lukkes. Monter motsatt side, fest den på 13L-skulderbjelken og sett inn de røde pinnene. Begge vinduene skal vende frem.|Подключите ИК-кабель 35 см до закрытия шеи. Добавьте вторую сторону, закрепите на перекладине 13L и вставьте красные штифты. Оба окна направьте вперёд.|Stecke das 35-cm-IR-Kabel vor dem Schließen des Halses ein. Baue die Gegenseite an, befestige sie am 13L-Schulterträger und setze die roten Stifte ein. Beide Fenster zeigen nach vorn.')
put(95654,white,0,-18.04,2.72,tilt('XyZ',-16.26),0)
put(32271,black,-1,-15,-4,neck)
put(32271,black,-2,-12,0,'zXY')
for y in (-17,-16):
    pin(-1.5,y,0)
pin(-2,-18,0,'x',6558)
axle(3,-2,-12,0)
put(32013,red,-3,-12,0,'xzY')
pin(-3,-11.5,1,'Y',43093)
put(32034,red,0,-12,0,'yzx')
beam(13,0,-12,1,'x','z')
for x in (-4,4):
    pin(x,-12,1,'Z',32054)

stage(83,84,'Join each pair of shoulder panels with two pins. Clip the pairs to the brick beside the screen. Fit the battery lid. Connect colour to 3 and infrared to 4, then set the brick between the two red pivots on each side.|Koble skulderpanelene parvis med to pinner. Fest dem ved skjermen. Sett på batteridekselet. Koble farge til 3 og IR til 4. Sett klossen mellom de røde festene på hver side.|Соедините плечевые панели попарно двумя штифтами и установите у экрана. Закройте батарейный отсек. Подключите датчик цвета к 3, ИК к 4. Установите блок на красные опоры с обеих сторон.|Verbinde die Schulterteile paarweise mit zwei Stiften und stecke sie neben das Display. Schließe den Batteriedeckel. Verbinde Farbe mit 3 und IR mit 4. Raste den Stein zwischen den roten Lagern beider Seiten ein.',[-1.6,-.27,.5])
put(95646,white,0,-9.9,7.6,tilt('XyZ',-51.34),0)
# Shoulder bases follow the line between holes 3 and 4 on the EV3.
a = radians(38.66)
c, d = cos(a), sin(a)
y0, z0 = -9.9-3.5*c, 7.6-3.5*d
for s in (-1,1):
    put(64683,white,5*s,y0+s*c/2,z0+s*d/2,tilt('zYx' if s>0 else 'zyX',38.66))
    put(64391,white,5*s,y0-s*c/2,z0-s*d/2,tilt('Zyx' if s>0 else 'ZYX',38.66))
    for x in (7,9):
        put(2780,black,x*s,y0,z0,tilt('yzx',38.66))
    for f in (-.5,.5):
        pin(4.5*s,y0+c*f,z0+d*f)

stage(85,88,'Use the two 25 cm leads for drives B and C as drawn on pages 85–86. Keep them above the gears. Join a straight red socket and a 135° connector with a 2L axle to begin the first shoulder.|Bruk de to 25 cm kablene til B og C som på side 85–86. Hold dem over tannhjulene. Koble en rett rød del og en 135°-kobling med en 2L-aksel til første skulder.|Подключите приводы B и C кабелями 25 см по страницам 85–86. Проведите провода над шестернями. Начните плечо с прямого и углового креплений 135° на оси 2L.|Verbinde B und C wie auf Seite 85–86 mit je 25 cm Kabel. Führe die Kabel über den Zahnrädern. Verbinde für die Schulter einen geraden roten Verbinder mit einem 135°-Stück über eine 2L-Achse.',[1,-.8,-.5])

def arm(s):
    global hand
    hand = s
    p = 89 if s>0 else 104
    eye = [s,-1,1]
    if s<0:
        stage(102,103,'Start the second shoulder as a mirror image. Put the pin through the angled red connector from above.|Start den andre skulderen speilvendt. Sett pinnen ovenfra gjennom den røde vinkelkoblingen.|Соберите второе плечо зеркально. Вставьте штифт сверху в красный угловой блок.|Baue die zweite Schulter spiegelbildlich. Führe den Stift von oben durch das rote Winkelstück.',eye)
    pin(7.5,-8,1,'x',43093)
    put(32034,red,9,-8,1,'yzx')
    axle(2,10.5,-8,1)
    put(32192,red,12,-8,1,'yZX')
    pin(12,-8.5,1,'y')

    stage(p,p+3,'Stack the two short bent beams at the elbow. Insert the 3L axle, grey connector and two blue axle pins. Fit the split block below the joint.|Legg de to korte bøyde bjelkene over hverandre ved albuen. Sett inn 3L-akselen, den grå koblingen og to blå akselpinner. Fest det delte festet under leddet.|Наложите две короткие изогнутые балки в локте. Вставьте ось 3L, серый соединитель и две синие полуоси. Поставьте разрезной блок под шарниром.|Lege die kurzen gebogenen Träger am Ellbogen übereinander. Stecke die 3L-Achse, den grauen Verbinder und die zwei blauen Achsstifte ein. Setze den geteilten Block unter das Gelenk.',eye)
    put(32348,black,9,-9,1,'zYx')
    axle(3,9,-9,1,'y')
    put(32039,grey,9,-10,1,'yzx')
    pin(7.5,-10,1,'x',43093)
    pin(13.8,-8.5,3.4,'Y',43093)
    put(32348,black,12.6,-8,1.8,(-.8,0,.6,0,-1,0,.6,0,.8))
    pin(13.2,-8.5,2.6,'y')
    pin(12.6,-8.5,1.8,'y',43093)
    put(92907,grey,14.4,-8,4.2,'xyz')
    stage(p+4,p+6,'Use the red blocks to carry the two ball ends on opposite faces. Snap the short link onto the upper ball. Pin a small L-beam beneath the wrist.|Fest kulene på hver sin side med de røde blokkene. Knepp det korte staget på øvre kule. Fest en liten L-bjelke under håndleddet.|Поставьте шаровые пальцы с противоположных сторон на красные блоки. Защёлкните короткую тягу на верхнем шаре. Снизу прикрепите малый уголок.|Setze die Kugelzapfen mit den roten Blöcken auf entgegengesetzte Seiten. Raste die kurze Stange oben ein. Stecke einen kleinen Winkel unter das Handgelenk.',eye)
    # The lower 9L steering link has eight studs between ball centres.
    x = 13.56
    k = (x-9)/8
    w = (1-k*k)**.5
    z = 8*w-1
    for X in (x,x+1):
        put(32184,red,X,-7,z,'yzx')
    pin(x,-5.5,z,'Y',2736,grey)
    pin(x+1,-8.5,z,'y',2736,grey)
    axle(3,x+.5,-7,z)
    put(32005,black,x+1,-9,z)
    pin(x+1,-8.5,z+5,'y',6628)
    put(32140,black,x,-7,7.08,'xyz')
    axle(3,x,-7,7.08,'y')
    axle(3,x+1,-7,10.08,'y')
    pin(x,-7,9.08,'y',6558)
    stage(p+7,p+9,'Build a fork from the two long bent beams. Trap the end of the short link between the small L and the upper beam. Slide a 3L axle through the inside jaw.|Lag en gaffel av de lange bøyde bjelkene. Fest enden på det korte staget mellom den lille L-en og øvre bjelke. Før en 3L-aksel gjennom det indre kjevestykket.|Соберите вилку из двух длинных изогнутых балок. Зажмите конец короткой тяги между малым уголком и верхней балкой. Проденьте ось 3L через внутреннюю губку.|Bilde eine Gabel aus den langen gebogenen Trägern. Fasse das kurze Gestänge zwischen Winkel und oberem Träger. Schiebe eine 3L-Achse durch die innere Backe.',eye)
    put(32140,black,x+1,-7,z+5,'xyz')
    for dz in (6,7):
        pin(x+1,-7.5,z+dz,'y')
    put(32271,black,x+1,-8,10.08,'xyz')
    put(32271,black,x,-8,10.08,'XYz')
    axle(3,x,-8,10.08,'y')
    stage(p+10,101 if s>0 else 118,'Fit the red teeth above and below the inside jaw. Press the studded axle through the wrist. Connect the shoulder pins beside the large gear, then snap the long link onto the low ball at the rear post.|Fest de røde tennene over og under den indre kjeven. Press akselen med knott gjennom håndleddet. Monter skulderpinnene ved det store tannhjulet og knepp staget på den lave kulen bak.|Поставьте красные зубья сверху и снизу внутренней губки. Проденьте ось с выступом через запястье. Закрепите плечо у большой шестерни и защёлкните длинную тягу на нижнем шаре задней стойки.|Setze die roten Zähne oben und unten an die innere Backe. Drücke die Noppenachse durchs Handgelenk. Befestige die Schulter neben dem großen Zahnrad und raste die lange Stange an der unteren Kugel hinten ein.',eye)
    put(32140,black,x,-9,10.08,'xyz')
    pin(x,-8,12.08,'Y',6587,28)
    axle(3,x-1.6,-8,17.28,'y')
    for y in (-7,-9):
        put(41669,red,x-1.6,y,17.28,'zYx')
    put(32293,black,9,-5,-1,(w,0,k,0,1,0,-k,0,w),0)
    hand = 1


arm(1)
arm(-1)
