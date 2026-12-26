"""Independent static layout. Pitch = 8 mm. X across, Y down, Z forward."""
from math import atan2, cos, degrees, pi, sin, sqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import basis, tilt
from fieldguide import build

steps, batch = [], []
sides = (-1, 1)
front = (.85, -.7, 1)
rear = (-.85, -.5, -1)
under = (.84, 1, -.75)
side = (1, -.3, .25)
top = (-.35, -1, .35)
parts = {3: 32523, 5: 32316, 7: 32524, 9: 40490, 11: 32525, 13: 41239, 15: 32278}
# Local Y is the drilled axis of the straight beams.
along, upright, across = 'Yxz', 'ZXy', 'zyX'
transverse = 'yzx'


def put(number, colour, x, y, z, axes="xyz"):
    matrix = basis(axes) if isinstance(axes, str) else axes
    a, b, c, d, e, f, g, h, i = matrix
    assert abs(a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) - 1) < 1e-8, (number, axes)
    batch.append((str(number), colour, x*20, y*20, z*20, matrix))


def beam(length, x, y, z, axes, colour=None):
    put(parts[length], (15 if length == 15 else 71) if colour is None else colour, x, y, z, axes)


def pin(x, y, z, axis='xyz'):
    put(2780, 0, x, y, z, axis)


def out(s):
    return 'xyz' if s == 1 else 'XyZ'


def face(s):
    return 'Zyx' if s == 1 else 'zyX'


def stage(eye, origin, text, detail=None, previous=1):
    row = dict(parts=batch[:], text=text.split('|'), source=origin, eye=eye)
    if detail:
        start = sum(len(item['parts']) for item in steps)
        earlier = sum(len(item['parts']) for item in steps[-previous:]) if previous else 0
        row.update(focus=list(range(start-earlier, start+len(batch))), detail_eye=detail)
    steps.append(row)
    batch.clear()


def chain(x, y, z, dy, dz, paddles=()):
    """Closed 57518 loop. Two straight runs, two five-link half turns."""
    distance = sqrt(dy*dy+dz*dz)
    n = round(distance/1.5)
    assert abs(n*1.5-distance) < 1e-6
    radius = .75/sin(pi/10)
    # The path advances towards negative local Z on the upper run.
    a = atan2(dy, -dz)
    def point(y0, z0):
        return y+y0*cos(a)-z0*sin(a), z+y0*sin(a)+z0*cos(a)
    # At a 9:12 slope the first hinge is 0.870 degrees beyond
    # the tangent. The sprockets stay keyed to their cross axles.
    # Rotate only the radial offsets, never the line of centres.
    phase = -pi/5 - a
    def hinge(sign, k, along):
        th = phase + k*pi/5
        return point(sign*radius*cos(th), along + sign*radius*sin(th))
    path = [hinge(-1, 0, -1.5*k) for k in range(n)]
    path += [hinge(-1, k, -distance) for k in range(5)]
    path += [hinge(1, 0, -distance+1.5*k) for k in range(n)]
    path += [hinge(1, k, 0) for k in range(5)]
    for k, ((y0,z0), (y1,z1)) in enumerate(zip(path, path[1:]+path[:1])):
        angle = atan2(y1-y0, z0-z1)
        assert abs((y1-y0)**2+(z1-z0)**2-2.25)<1e-6
        def linkpart(p, c, dx, down, along, axes):
            put(p, c, x+dx, y0+down*cos(angle)-along*sin(angle),
                z0+down*sin(angle)+along*cos(angle), tilt(axes, degrees(angle)))
        linkpart(57518, 0, 0, 0, 0, 'xyz')
        if k in paddles:
            for dx in sides:
                linkpart(32002, 19, dx, -.7, -.85, 'yxZ')
            linkpart(32523, paddles[k], 0, -1.2, -.85, across)


source = "https://www.fllcasts.com/materials/185-wro-box-collecting-robot"
body = f"[#185]({source}) · independent rear chassis"
pickup = f"[#185]({source}) · new twin-chain roller"
door = "[#196](https://www.fllcasts.com/tutorials/196-wro-junior-high-2015-treasure-hunt-part-1-collection-boxes) · proposed underside hatch"
sense = f"[#185]({source}) · proposed instrument brackets"

put(95646, 15, 0, -7, -12, 'Xzy')
for s in sides:
    for y in (-4, -10):
        pin(4.5*s, y, -12)
stage(rear, body, "Stand the display facing back. Fit two black pins per side, six pitches apart in the middle of each group of three.|Reis skjermen vendt bakover. Sett to svarte pinner på hver side med seks hulls avstand, midt i hver gruppe på tre.|Поставьте блок экраном назад. Вставьте с каждой стороны два чёрных штифта с шагом шесть в середины групп из трёх отверстий.|Stelle die Anzeige nach hinten. Setze beidseits zwei schwarze Stifte im Abstand von sechs Löchern mittig in die Dreiergruppen.")

for s in sides:
    beam(15, 5*s, -7, -12, upright)
    pin(5.5*s, -3, -12)
    beam(3, 5*s, -3, -9, along, 4)
    for z in (-10, -8):
        put(6558, 1, 6*s, -3, z, out(s))
    beam(5, 6*s, -3, -10, along)
stage(side, body, "Press on the white rails. Lay out two red bars with blue pins through the end holes. Bridge each to the white rail with a 5L beam, leaving the blue ends exposed.|Fest de hvite skinnene. Sett blå pinner i endene på to røde bjelker. Koble hver til en hvit skinne med en 5L-bjelke. La de blå endene stikke ut.|Установите белые рейки. Вставьте синие штифты в крайние отверстия красных планок. Соедините каждую с белой рейкой балкой 5L, оставив синие концы открытыми.|Drücke die weißen Schienen an. Stecke blaue Stifte in die Enden beider roten Balken. Verbinde jeden mit einer weißen Schiene durch einen 5L-Balken. Die blauen Enden bleiben frei.", (-1, -.25, -.6))

for s in sides:
    put(95658, 15, 7*s, 0, -12, 'XyZ')
    put(32073, 71, 9.5*s, 0, -12)
stage(under, body, "Press each motor tab onto both blue pins. Fit a grey 5L axle halfway into each hub from outside.|Trykk hvert motorfeste på begge blå pinner. Sett en grå 5L-aksel utenfra til midten av hvert nav.|Насадите крепления моторов на пары синих штифтов. Снаружи вставьте серые оси 5L до середины ступиц.|Setze jede Motorlasche auf beide blauen Stifte. Schiebe je eine graue 5L-Achse von außen bis zur Nabenmitte ein.", rear)

for s in sides:
    put(56908, 71, 10.4*s, 0, -12, face(s))
    put(41897, 0, 10.4*s, 0, -12, face(s))
stage(rear, body, "Fit the tyres to the rims and slide them on, recess out. Keep a small gap next to the motors.|Sett dekkene på felgene og skyv dem på med fordypningen ut. La det være litt avstand til motorene.|Наденьте шины на диски и установите их углублением наружу. Оставьте зазор у моторов.|Setze Reifen und Felgen mit der Vertiefung nach außen auf. Lasse etwas Abstand zu den Motoren.")

for s in sides:
    for y in (-8, -12):
        pin(5.5*s, y, -12)
    beam(9, 6*s, -9, -12, upright)
    for y in (-7, -13):
        put(6558, 1, 7*s, y, -12, out(s))
    beam(7, 7*s, -10, -12, upright)
    beam(15, 8*s, -12, -12, upright)
    for y in (-19, -17):
        pin(7.5*s, y, -12)
stage(side, sense, "Layer 9L and 7L spacers over the black and blue pins. Extend each white mast by five holes above the inner rail. Fit black pins in holes 1 and 3 from the top for the gyro frames.|Legg 9L og 7L på svarte og blå pinner. La de ytre hvite stolpene stikke fem hull over de indre. Sett svarte pinner i hull 1 og 3 ovenfra til gyrorammene.|Наденьте балки 9L и 7L на чёрные и синие штифты. Наружные белые стойки поднимите на пять отверстий выше внутренних. В отверстия 1 и 3 сверху вставьте чёрные штифты для рамок гироскопа.|Setze 9L und 7L auf die schwarzen und blauen Stifte. Lasse die äußeren weißen Pfosten fünf Löcher über die inneren ragen. Setze schwarze Stifte in Loch 1 und 3 von oben für die Gyrorahmen.", rear, 0)

put(99380, 15, 0, -18, -12, 'xzY')
for y in (-19, -17):
    put(6558, 1, 0, y, -12)
for s in sides:
    put(64179, 71, 4*s, -18, -12, transverse)
stage(rear, sense, "Centre the blue pins in the two outer gyro holes. Slide the frames in from the sides to capture the sensor above the display.|Sentrer de blå pinnene i de to ytre gyrohullene. Skyv rammene inn fra sidene slik at de holder sensoren over skjermen.|Установите синие штифты по центру крайних отверстий гироскопа. Сдвиньте рамки с боков, закрепив датчик над экраном.|Zentriere die blauen Stifte in den äußeren Gyrolöchern. Schiebe die Rahmen seitlich über die Enden und halte den Sensor über der Anzeige fest.", front)

for s in sides:
    for z in (-5, -3):
        put(6558, 1, 5*s, 0, z, out(-s))
    for x in (5, 4):
        beam(15, x*s, 0, 2, along)
stage(under, body, "Put the short blue ends into the inner motor feet at holes 1 and 3. Slide two white beams forward on each side using the same holes.|Sett de korte blå endene i hull 1 og 3 på de indre motorfestene. Monter to hvite bjelker fremover på hver side i samme hull.|Короткие синие концы вставьте в отверстия 1 и 3 внутренних креплений моторов. Установите вперёд по две белые балки через те же отверстия.|Stecke die kurzen blauen Enden in Loch 1 und 3 der inneren Motorfüße. Setze beidseits zwei weiße Balken nach vorn über dieselben Löcher.", front, 0)

for s in sides:
    for z in (5, 7):
        pin(5.5*s, 0, z)
    put(92911, 72, 6*s, 2, 6, 'ZxY')
    put(99948, 80, 6*s, 2, 6)
stage(under, body, "Fit the two caster cups outside the rails. Leave two holes ahead of the last pin. Snap in both steel balls.|Fest begge kuleholderne utenpå skinnene. La det stå to hull foran den siste pinnen. Sett inn begge stålkulene.|Прикрепите опоры снаружи реек. Оставьте спереди два отверстия после последнего штифта. Вставьте оба стальных шара.|Befestige die Kugelhalter außen an den Schienen. Vor dem letzten Stift bleiben zwei Löcher frei. Setze beide Stahlkugeln ein.", side)

for s in sides:
    for z in (0, 4):
        pin(3.5*s, 0, z)
    beam(15, 3*s, -5, 0, upright)
    beam(3, 3*s, 1, 4, upright, 71)
stage(under, door, "Inside the white rails pin two tall posts and two short front tabs four pitches apart. Leave both pivot holes free. Leave the front holes open.|Fest to høye stolper og to korte fremre fester fire hull fra hverandre på innsiden. Hold dreiehullene åpne. La hullene foran stå åpne.|Внутри белых реек поставьте высокие стойки и короткие передние крепления с шагом четыре. Освободите отверстия для осей. Передние отверстия оставьте открытыми.|Befestige innen zwei hohe Pfosten und zwei kurze vordere Laschen vier Löcher auseinander. Lasse die Drehlöcher frei. Die vorderen Löcher bleiben frei.", front, 0)

put(64179, 71, 0, 2, 2)
for z in (-1, 1, 3):
    for s in sides:
        pin(2*s, 1.5, z, 'yxZ')
    beam(5, 0, 1, z, across)
for s in sides:
    put(3673, 71, 2.5*s, 2, 0)
stage(front, door, "Make the hatch separately. Lay three 5L slats from the hinge end across the frame at alternate holes. Hold it slats up and insert the smooth grey pivots from outside.|Bygg luken separat. Legg tre 5L-spiler fra hengselsiden over rammen i annethvert hull. Hold rammen med spilene opp og sett inn grå dreiepinner utenfra.|Соберите люк отдельно. Положите три планки 5L от шарнира поперёк рамки через одно отверстие. Держите планками вверх и вставьте серые оси снаружи.|Baue die Klappe separat. Setze drei 5L-Streben ab dem Scharnier quer in jedes zweite Loch des Rahmens. Halte die Streben oben und stecke die grauen Drehstifte von außen hinein.", under)

for s in sides:
    put(32054, 4, 3*s, 2, 4, out(-s))
stage(under, door, "Hold the hatch closed. Insert one red retainer from each side with the collars outside. Check that neither red pin occupies a hinge hole.|Hold luken lukket. Sett inn en rød låsepinne fra hver side med kragen ut. Kontroller at ingen rød pinne står i et hengselhull.|Удерживая люк закрытым, вставьте с боков красные фиксаторы буртиками наружу. Проверьте, что они не попали в отверстия шарнира.|Halte die Klappe geschlossen und schiebe die roten Stifte von beiden Seiten mit dem Kragen außen ein. Prüfe, dass kein roter Stift in einem Scharnierloch steckt.", side, 2)

put(60485, 71, 0, 0, 5)
for x in (-1, 0, 1):
    beam(7, x, 1.2, 6.6, tilt(along, degrees(-atan2(3, 4))))
for s in sides:
    for x in (2, 3):
        put(3713, 71, s*x, 0, 5, face(s))
stage(front, pickup, "Thread a 9L axle through the side rails. Between them alternate two bushes, three ramp beams and two bushes. Use hole 2 from the high end of each beam.|Tre en 9L-aksel gjennom sideskinnene. Legg to bøssinger, tre rampebjelker og to bøssinger mellom skinnene. Bruk hull 2 fra toppen på hver bjelke.|Пропустите ось 9L через боковые рейки. Между рейками поставьте две втулки, три балки наклонного лотка и ещё две втулки. Используйте второе отверстие от верхнего конца каждой балки.|Schiebe eine 9L-Achse durch die Seitenschienen. Fädle dazwischen zwei Buchsen, drei Rampenbalken und zwei Buchsen auf. Nimm jeweils Loch 2 vom oberen Ende.", under, 2)


for s in sides:
    for y in (-2, -7):
        pin(3.5*s, y, 0)
    beam(11, 4*s, -6, 0, upright)
    for z in (8, 9):
        pin(3.5*s, 0, z)
        beam(7, 3*s, -3, z, upright)
        pin(3.5*s, -1, z)
    beam(5, 4*s, -1, 10, along)
stage(side, pickup, "Reinforce both tall posts with 11L beams. At the last two holes of each rail add a pair of 7L posts. Pin a 5L bearing beam forward one hole above the rail.|Forsterk stolpene med 11L-bjelker. Fest to 7L-stolper i de to siste hullene på hver skinne. La en 5L-lagerbjelke peke frem ett hull over skinnen.|Усильте высокие стойки балками 11L. В последние два отверстия каждой рейки поставьте стойки 7L. Закрепите опорную балку 5L на одно отверстие выше рейки выступом вперёд.|Verstärke die hohen Pfosten mit 11L-Balken. Bringe in den letzten beiden Löchern jeder Schiene zwei 7L-Pfosten an. Setze einen 5L-Lagerbalken ein Loch höher nach vorn.", (-1, .3, .5), 0)

put(99455, 15, 0, -11.5, 0, 'xzY')
for s in sides:
    for z in (-1, 1):
        pin(1.5*s, -12, z)
    beam(3, 2*s, -12, 0, along, 4)
    pin(2.5*s, -12, 0)
    for y in (-14, -13):
        pin(1.5*s, y, 2)
    beam(3, 2*s, -13, 2, upright)
    pin(2.5*s, -12, 2)
    pin(3.5*s, 0, 2)
    beam(13, 3*s, -6, 2, upright)
stage(rear, pickup, "Point the medium motor down. Put two red cheeks over its side holes. Pin each centre to the top of a tall post. Brace the second pair of tabs down to the rails with grey 3L and 13L beams.|La den mellomstore motoren peke ned. Sett to røde bjelker over sidehullene. Fest midten av hver til en stolpetopp. Støtt det andre festeparet mot skinnene med grå bjelker på 3L og 13L.|Направьте средний мотор вниз. Закройте боковые отверстия красными планками и соедините их середины с верхом стоек. Соедините вторую пару креплений с рейками серыми балками 3L и 13L.|Richte den mittleren Motor nach unten. Setze zwei rote Balken auf die seitlichen Löcher und verbinde die Mitte mit den Pfostenspitzen. Stütze das zweite Laschenpaar mit grauen 3L- und 13L-Balken an den Schienen ab.", front)

put(32062, 4, 0, -11.5, 0, 'yxZ')
put(32072, 0, 0, -11, 0, 'xzY')
put(3708, 0, -6, -10, 0)
# The grey mould offsets the four lobes while keeping the key straight.
put(5405, 71, -1.5, -10, 0, 'Zyx')
put(59443, 4, 0, -10, 0, 'Zyx')
put(3708, 0, 6, -10, 0)
stage(front, pickup, "Fit the vertical 2L axle and black wheel. Slide the left 12L axle through the upper bearings and grey 5405 wheel. Check its knobs sit between the black ones. Centre the red sleeve and insert the right axle until the two ends meet.|Monter den loddrette 2L-akselen og det svarte hjulet. Skyv venstre 12L-aksel gjennom øvre lagre og det grå hjulet 5405. Knastene passer mellom de svarte. Sentrer den røde skjøten. Skyv inn høyre aksel til endene møtes.|Поставьте вертикальную ось 2L и чёрное колесо. Проведите левую ось 12L через верхние опоры и серое колесо 5405. Серые кулачки входят между чёрными. Выровняйте красную муфту по центру и вставьте правую ось до упора в левую.|Setze die senkrechte 2L-Achse und das schwarze Rad ein. Schiebe die linke 12L-Achse durch die oberen Lager und das graue Rad 5405. Seine Nocken greifen zwischen die schwarzen. Zentriere die rote Hülse. Schiebe die rechte Achse ein, bis sich beide Enden berühren.", under, 2)

put(3708, 0, 0, -1, 12)
for s in sides:
    put('4185b', 72, .25*s, -1, 12, face(s))
    put(2815, 0, .25*s, -1, 12, face(s))
    put(3713, 71, s, -1, 12, face(s))
    put(59443, 4, 6*s, -1, 12, face(s))
    put(3705, 0, 8*s, -1, 12)
stage(front, pickup, "Feed the lower 12L axle through the two end holes. Centre two rubber-rimmed pulleys between bushes. Extend each end with a red sleeve and a black 4L axle.|Før nedre 12L-aksel gjennom endehullene. Sentrer to gummihjul mellom bøssingene. Forleng endene med røde skjøter og svarte 4L-aksler.|Проведите нижнюю ось 12L через крайние отверстия. Установите по центру два шкива с резиновыми шинами между втулками. Нарастите концы красными муфтами и осями 4L.|Führe die untere 12L-Achse durch die Endlöcher. Setze zwei gummibereifte Riemenscheiben mittig zwischen Buchsen. Verlängere die Enden mit roten Hülsen und schwarzen 4L-Achsen.", under, 3)


for s in sides:
    for y, z in ((-10, 0), (-1, 12)):
        put('4265c', 14, 7.25*s, y, z, face(s))
        put(57519, 0, 8*s, y, z, face(s))
        put(3713, 71, 9*s, y, z, face(s))
stage(side, pickup, "Seat four sprockets at equal distances from the centre. Add a yellow half bush inside each and a grey bush outside. Match the tooth positions along each slope.|Sett fire beltehjul like langt fra midten. Monter en gul halvbøssing innenfor hvert hjul og en grå bøssing utenfor. Rett inn tennene langs skråningen.|Поставьте четыре звёздочки на равных расстояниях от центра. Изнутри установите жёлтые полувтулки, снаружи серые втулки. Совместите зубья вдоль каждого ската.|Setze vier Kettenräder mit gleichem Abstand zur Mitte ein. Füge innen je eine gelbe Halbbuchse und außen eine graue Buchse hinzu. Richte die Zähne entlang der Schräge aus.", rear, 2)

chain(-8, -1, 12, -9, -12)
stage((-1, -.4, .5), pickup, "Join 30 tread links around the left pair. Count ten straight links on each run and five around each end.|Koble 30 belteledd rundt venstre par. Tell ti rette ledd på hvert strekk og fem rundt hver ende.|Соедините 30 звеньев вокруг левой пары. На каждой прямой по десять звеньев, на каждом изгибе по пять.|Verbinde 30 Kettenglieder um das linke Paar. Zähle je zehn gerade Glieder und je fünf an jedem Ende.", under)

chain(8, -1, 12, -9, -12)
stage(side, pickup, "Close a second 30-link loop on the right. The two belts transfer the drive down to the rubber roller while the middle stays open.|Lukk en ny løkke med 30 ledd til høyre. Beltene overfører kraften ned til gummirullen og lar midten stå åpen.|Замкните вторую цепь из 30 звеньев справа. Обе цепи передают вращение вниз на резиновый валик и оставляют середину открытой.|Schließe rechts eine zweite Kette mit 30 Gliedern. Beide Ketten übertragen die Bewegung zur Gummiwalze und lassen die Mitte frei.", front, 2)

for s in sides:
    for z in (8, 9):
        pin(3.5*s, -6, z)
    beam(13, 4*s, -6, 14, along)
stage(top, sense, "Extend two grey rails from the tops of the paired posts. Use holes 1 and 2. Keep both rails parallel over the roller.|Fest to grå skinner øverst på stolpeparene. Bruk hull 1 og 2. Hold skinnene parallelle over rullen.|От верхних концов парных стоек проведите две серые рейки. Используйте отверстия 1 и 2. Рейки должны быть параллельны над валиком.|Setze zwei graue Schienen auf die Spitzen der Pfostenpaare. Nutze Loch 1 und 2. Halte die Schienen parallel über der Walze.", side, 0)

for part, y, z in ((95652, -6, 15), (95650, -3, 20)):
    put(part, 15, 0, y, z, 'XZY')
    for dy in sides:
        put(6558, 1, 0, y+dy, z)
    for s in sides:
        for x in (1, 2):
            beam(3, x*s, y, z, upright, 71)
        pin(1.5*s, y, z)
        for dy in sides:
            pin(2.5*s, y+dy, z)
        if part == 95652:
            beam(3, 3*s, y, z, upright, 71)
        else:
            beam(5, 3*s, -4, z, upright)
        pin(3.5*s, -6, z)
    if part == 95652:
        stage(under, sense, "Aim the ultrasonic eyes down. Build the two cheeks from the centre out, blue pins first. Pin the outer cheeks to hole 8 of each rail.|Pek ultralydsensoren ned. Bygg sidefestene fra midten og utover med blå pinner først. Fest dem i hull 8 på skinnene.|Направьте ультразвуковой датчик вниз. Соберите боковины от центра наружу, начиная с синих штифтов. Закрепите в отверстии 8 каждой рейки.|Richte den Ultraschallsensor nach unten. Baue die Halter von innen nach außen, zuerst mit blauen Stiften. Befestige sie an Loch 8 jeder Schiene.", front)
    else:
        stage(front, sense, "Suspend the colour sensor at the tips with 5L outer cheeks. Sight underneath from the sensor to the roller, ramp and hatch. Leave both red catches in and all power disconnected.|Heng fargesensoren i endene med 5L-bjelker ytterst. Se under sensoren mot rull, rampe og luke. La begge røde låser sitte og strømmen være frakoblet.|Подвесьте датчик цвета на концах с наружными балками 5L. Просмотрите путь снизу к валику, лотку и люку. Оставьте оба красных фиксатора на месте. Питание не подключайте.|Hänge den Farbsensor mit äußeren 5L-Balken an die Enden. Prüfe den Weg darunter bis zur Walze, Rampe und Klappe. Lasse beide roten Stifte eingesetzt und die Stromversorgung getrennt.", under)
build(__file__, "WRO box collector · 185", "ev3-rbf contributors (variant after FLLCasts 185)", source, steps, cover=(.95, -.62, 1))
