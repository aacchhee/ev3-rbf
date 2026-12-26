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


def incline(start, run, rise, anchor_y, anchor_z):
    """Rotate the complete module, preserving the bores and the actual pin axes."""
    angle = -atan2(rise, run)
    c, s = cos(angle), sin(angle)
    for step in steps[start:]:
        rows = []
        for part, colour, x, y, z, m in step['parts']:
            rotated = (*m[:3], *(c*a-s*b for a, b in zip(m[3:6], m[6:])),
                       *(s*a+c*b for a, b in zip(m[3:6], m[6:])))
            rows.append((part, colour, x, anchor_y*20+y*c-z*s, anchor_z*20+y*s+z*c, rotated))
        step['parts'] = rows


source = "https://www.fllcasts.com/materials/17-wro-robot-with-large-ball-container"
base = f"[#17]({source}) · wheel pair and flat EV3, proposed joints"
cage = f"[#17]({source}) · upper cage, proposed slats and pins"
gate = "[#136](https://www.fllcasts.com/tutorials/136-contain-and-release-ping-pong-balls-wro-elementary-2015-part-1) · front motor, proposed rotor"

put(95646, 15, 0, -6, -6)
for s in sides:
    for y, z in ((-6, -2), (-6, -4)):
        pin(4.5*s, y, z)
stage(front, base, "Lay the brick flat, A–D towards you. Fit two black pins along each top edge.|Legg klossen flatt med A–D mot deg. Sett to svarte pinner langs hver øvre kant.|Положите блок экраном вверх, портами A–D к себе. На каждой стороне вставьте два чёрных штифта в верхний ряд.|Lege den Stein flach mit A–D zu dir. Setze je zwei schwarze Stifte in die obere Reihe.")

for s in sides:
    for z in (-2, -4):
        beam(5, 5*s, -5, z, upright)
        put(6558, 1, 6*s, -3, z, out(s))
stage(side, base, "Fit four upright 5L beams. Align their lower tips and insert the short ends of four blue pins from outside.|Sett på fire loddrette 5L-bjelker. Rett inn de nedre endene og sett inn kortendene på fire blå pinner utenfra.|Поставьте четыре вертикальные балки 5L. Выровняйте нижние концы и вставьте снаружи короткие концы четырёх синих штифтов.|Bringe vier senkrechte 5L-Balken an. Richte die unteren Enden aus und stecke vier blaue Stifte von außen mit dem kurzen Ende ein.", (-1, -.2, .3))

for s in sides:
    beam(3, 6*s, -3, -3, along, 4)
    for z in (-2, -4):
        pin(5.5*s, -7, z)
    beam(15, 6*s, -7, -6, along)
stage(rear, base, "Slide red 3L beams onto the blue ends. Pin the white rails through holes 4 and 6 from the front.|Skyv røde 3L-bjelker på de blå endene. Fest de hvite skinnene i hull 4 og 6 forfra.|Наденьте красные балки 3L на синие штифты. Прикрепите белые рейки через отверстия 4 и 6 спереди.|Schiebe rote 3L-Balken über die blauen Enden. Befestige die weißen Schienen an Loch 4 und 6 von vorn.", front)

for s in sides:
    put(95658, 15, 7*s, 0, 0)
stage(front, base, "Press each upper motor tab onto both blue tips. The round outputs point towards the short ends of the rails.|Trykk hvert øvre motorfeste inn på begge blå ender. De runde navene vender mot de korte endene av skinnene.|Насадите верхнюю проушину каждого мотора на оба синих конца. Круглые ступицы направьте к коротким концам реек.|Drücke jede obere Motorlasche auf beide blauen Spitzen. Die runden Abtriebe zeigen zu den kurzen Enden der Schienen.", under, 2)

for s in sides:
    for x in (6, 7):
        pin(s*x, -1, -10.5, 'zxy')
beam(15, 0, -1, -11, transverse)
stage(under, base, "From behind, pin the white crossbar to the lower rear row of each motor. Use the inner two holes of each row.|Fest den hvite tverrbjelken bakfra i de to innerste hullene i den nederste raden på hver motor.|Сзади прикрепите белую перекладину к нижнему ряду каждого мотора. Используйте два внутренних отверстия каждого ряда.|Befestige den weißen Querbalken von hinten an den unteren Lochreihen der Motoren. Nutze je die beiden inneren Löcher.", rear)

for s in sides:
    pin(s, -1, -11.5, 'zxy')
    put(43857, 71, s, -.5, -12, 'Xzy')
    pin(s, 0, -12.5, 'zxy')
put(92911, 72, 0, 2, -13, 'xzY')
put(99948, 80, 0, 2, -13)
stage(rear, base, "Hang two grey 2L beams one hole either side of centre. Pin the caster socket to their lower ends. Seat the steel ball underneath.|Heng to grå 2L-bjelker ett hull på hver side av midten. Fest kuleholderen nederst. Sett inn stålkulen nedenfra.|Поставьте две серые балки 2L в соседние с центром отверстия. Прикрепите к нижним концам опору. Вставьте стальной шар снизу.|Hänge zwei graue 2L-Balken je ein Loch neben der Mitte ein. Befestige die Halterung unten. Setze die Stahlkugel von unten ein.", under)

for s in sides:
    put(32073, 71, 9.5*s, 0, 0)
stage(front, base, "Insert the 5L axles to the middle of the drive hubs. Leave the same length showing on both sides.|Sett 5L-akslene inn til midten av drivnavene. La like mye stikke ut på begge sider.|Вставьте оси 5L до середины приводных ступиц. Оставьте одинаковые выступы с обеих сторон.|Stecke die 5L-Achsen bis zur Mitte der Antriebsnaben ein. Auf beiden Seiten soll gleich viel herausragen.")

for s in sides:
    put(56908, 71, 10.4*s, 0, 0, face(s))
    put(41897, 0, 10.4*s, 0, 0, face(s))
stage(under, base, "Seat the rims inside the tyres, recess out. Allow a gap to each motor. The proposed rear support leaves a slight pitch.|Sett felgene i dekkene med fordypningen ut. La det være en spalte mot hver motor. Det foreslåtte bakfestet gir en liten helning.|Вставьте диски в шины углублением наружу. Оставьте зазор у моторов. Из-за предложенной задней опоры корпус слегка наклонён.|Setze die Felgen mit der Vertiefung nach außen ein. Lasse Abstand zu den Motoren. Die vorgeschlagene hintere Stütze ergibt eine leichte Neigung.", front)

for s in sides:
    for z in (1, -11):
        for dz in (0, -1):
            pin(6.5*s, -7, z+dz)
        beam(3, 7*s, -7, z-1, along, 71)
stage(top, cage, "Add two grey pads to each white rail. Count from the front. The pads cover holes 1–3 and 13–15.|Fest to grå klosser på hver hvite skinne. Tell forfra. De dekker hull 1–3 og 13–15.|Закрепите серые накладки на каждой белой рейке. Считайте спереди. Накладки закрывают отверстия 1–3 и 13–15.|Setze zwei graue Auflagen auf jede weiße Schiene. Von vorn gezählt belegen sie Löcher 1–3 und 13–15.", side)

for s in sides:
    for z, h, cy in ((1, 5, -8), (-11, 9, -11)):
        pin(7.5*s, -7, z-2)
        beam(h, 8*s, cy, z-2, upright)
stage(side, cage, "Stand the 5L posts at the front and the 9L posts behind. Pin each to the last hole of its pad. Support them until the tray is fitted.|Reis 5L-stolpene foran og 9L-stolpene bak. Fest hver i siste hull på klossen. Støtt dem til brettet er på.|Установите стойки 5L спереди и 9L сзади. Закрепите каждую в последнем отверстии накладки. Поддерживайте до установки лотка.|Stelle die 5L-Pfosten vorn und die 9L-Pfosten hinten auf. Verbinde jeden mit dem letzten Loch seiner Auflage. Stütze sie bis zur Montage der Wanne.", rear)

start = len(steps)
for z in (0, -13):
    for s in sides:
        put(64179, 71, 5*s, 0, z)
for z in (3, -1, -10):
    for s in sides:
        put(6558, 1, 7*s, -1, z, 'Yxz')
stage(top, cage, "Lay out four 5 × 7 frames separately. Leave six empty rows between the pairs. Put blue pins in the outer holes marked in the detail.|Legg fire 5 × 7-rammer løst med seks tomme rader mellom parene. Sett blå pinner i de ytre hullene i detaljbildet.|Разложите отдельно четыре рамки 5 × 7. Оставьте между парами шесть пустых рядов. Вставьте синие штифты во внешние отверстия по рисунку.|Lege vier Rahmen 5 × 7 separat aus. Lasse sechs Reihen zwischen den Paaren frei. Setze blaue Stifte wie im Detail in die äußeren Löcher.", front, 0)

for z in (3, -1, -10, -12, -16):
    for s in sides:
        pin(3*s, -.5, z, 'yxZ')
        if z in (-12, -16):
            pin(7*s, -.5, z, 'yxZ')
    beam(15, 0, -1, z, across)
stage(front, cage, "Fix five transverse white bars. Put the inner black pins in holes 5 and 11. Keep the blue tips exposed.|Fest fem hvite tverrbjelker. Sett de indre svarte pinnene i hull 5 og 11. La de blå endene være frie.|Закрепите пять белых перекладин. Внутренние чёрные штифты ставьте в отверстия 5 и 11. Оставьте синие концы открытыми.|Befestige fünf weiße Querbalken. Setze die inneren schwarzen Stifte in Loch 5 und 11. Lasse die blauen Enden frei.", under)

for z in (-5, -8):
    beam(15, 0, -1, z, across)
    for s in sides:
        pin(7*s, -1.5, z, 'yxZ')
for s in sides:
    beam(15, 7*s, -2, -4, 'xyz')
stage(top, cage, "Insert two more white slats in the gap, four and seven pitches behind the second one. Press the long runners down over black and blue ends together.|Legg to hvite spiler i åpningen, fire og sju hull bak den andre. Press de lange skinnene ned på svarte og blå ender samtidig.|Положите в промежуток ещё две белые планки в четырёх и семи шагах от второй. Насадите продольные балки на чёрные и синие концы вместе.|Setze zwei weiße Streben vier und sieben Lochabstände hinter die zweite. Drücke beide Längsträger gleichzeitig auf die schwarzen und blauen Enden.", under, 2)

for s in sides:
    for x in (2, 6):
        pin(s*x, -1.5, -16, 'yxZ')
    put(64179, 71, 4*s, -4, -16, transverse)
stage(rear, cage, "Pin two frames upright on the last slat. The long edges meet at the centre with one hole left between them.|Fest to rammer på høykant på den siste spilen. La ett hull være åpent mellom dem i midten.|Установите две рамки стоймя на последнюю планку. Оставьте между ними одно свободное отверстие посередине.|Stelle zwei Rahmen hochkant auf die letzte Strebe. In der Mitte bleibt ein Loch zwischen ihnen frei.", front)

for s in sides:
    for x in (2, 6):
        pin(s*x, -6.5, -16, 'yxZ')
    put(64179, 71, 4*s, -9, -16, transverse)
stage(rear, cage, "Stack a second pair with the same pin spacing. Check that all four frames sit in one plane.|Sett enda et par oppå med samme pinneavstand. Sjekk at alle fire rammene står i samme plan.|Сверху установите ещё одну пару с тем же шагом штифтов. Все четыре рамки должны стоять в одной плоскости.|Setze ein zweites Paar mit gleichem Stiftabstand darauf. Prüfe, ob alle vier Rahmen in einer Ebene liegen.", side)

for s in sides:
    for z in (-2, -15):
        pin(7.5*s, 0, z)
        beam(11, 8*s, -5, z, upright)
stage(under, cage, "Pin four 11L uprights through the outer frame walls. Use the round side hole one pitch from each rear corner.|Fest fire 11L-stolper gjennom ytterveggene i rammene. Bruk det runde sidehullet ett hull fra hvert bakhjørne.|Прикрепите четыре стойки 11L к наружным стенкам рамок. Используйте боковое отверстие в одном шаге от каждого заднего угла.|Befestige vier 11L-Pfosten an den äußeren Rahmenwänden. Nutze das seitliche Loch einen Abstand vor jeder hinteren Ecke.", rear)

for s in sides:
    for y in (-3, -7, -10):
        for z in (-2, -15):
            pin(8.5*s, y, z)
        beam(15, 9*s, y, -8, along)
stage(side, cage, "Add three rails per side through holes 4, 8 and 11 from the bottom. The extra hole projects towards the outlet.|Fest tre skinner på hver side i hull 4, 8 og 11 nedenfra. Det ekstra hullet peker mot utløpet.|Добавьте три рейки на каждую сторону через отверстия 4, 8 и 11 снизу. Лишнее отверстие выступает к выходу.|Befestige je drei Schienen an Loch 4, 8 und 11 von unten. Das zusätzliche Loch ragt zum Auslass.", rear)

for s in sides:
    for y in (-7, -10):
        for z in (-1, -3):
            pin(s*9.5, y, z)
        beam(9, s*10, y, 1, along)
    for y in (-7, -10):
        pin(s*9.5, y, 5)
    beam(9, s*9, -6, 5, upright)
stage(front, gate, "Extend the upper two rails on each side with 9L beams. Pin the bearing posts inside their ends. Leave hole 3 from below free for the shaft.|Forleng de to øverste skinnene på hver side med 9L-bjelker. Fest lagerstolpene på innsiden av endene. La hull 3 nedenfra stå åpent for akselen.|Удлините две верхние рейки с каждой стороны балками 9L. Закрепите стойки изнутри на концах. Оставьте третье отверстие снизу для оси.|Verlängere die oberen Schienen auf jeder Seite mit 9L-Balken. Setze die Lagerpfosten innen an die Enden. Lasse Loch 3 von unten für die Achse frei.", side)

for y in (-5, -3):
    pin(9.5, y, 5)
put(99455, 15, 9.5, -4, 5, 'Zyx')
stage(front, gate, "Fit two black pins either side of the right bearing hole. Seat the medium motor with its socket centred on the gap.|Sett to svarte pinner på hver side av høyre lagerhull. Fest den mellomstore motoren med akselhullet midt i åpningen.|Поставьте два чёрных штифта по сторонам правого опорного отверстия. Установите средний мотор, совместив гнездо с отверстием.|Stecke zwei schwarze Stifte oberhalb und unterhalb des rechten Lagerlochs ein. Richte die Aufnahme des mittleren Motors mittig aus.", (-1, -.4, .5))

put(60485, 71, 6, -4, 5)
put('4265c', 14, 8.25, -4, 5, 'Zyx')
put(32072, 0, 4, -4, 5, 'Zyx')
put(59443, 4, 1.5, -4, 5, 'Zyx')
stage(front, gate, "Feed the grey 9L axle through the right bearing into the motor. From inside add a half bush, a knob wheel and the red sleeve. Insert the axle halfway into the sleeve.|Før grå 9L-aksel gjennom høyre lager inn i motoren. Tre på halv bøssing, knasthjul og rød skjøt fra innsiden. Skyv akselen halvveis inn i skjøten.|Проведите серую ось 9L через правую опору в мотор. Изнутри наденьте полувтулку, кулачковое колесо и красную муфту. Заведите ось до середины муфты.|Schiebe die graue 9L-Achse durch das rechte Lager in den Motor. Fädle innen Halbbuchse, Nockenrad und rote Hülse auf. Schiebe die Achse bis zur Mitte der Hülse.", under, 2)

put(3708, 0, -4.5, -4, 5)
put(32072, 0, -4, -4, 5, 'Zyx')
for x in (-8.25, -9.75):
    put('4265c', 14, x, -4, 5, 'Zyx')
stage(front, gate, "From the left feed the black 12L axle through both half bushes, the bearing and the second knob wheel into the sleeve. Keep one bush on each side of the bearing.|Skyv svart 12L-aksel fra venstre gjennom begge halvbøssingene, lageret og det andre knasthjulet inn i skjøten. Ha én bøssing på hver side av lageret.|Слева проведите чёрную ось 12L через две полувтулки, опору и второе кулачковое колесо до муфты. По одной полувтулке с каждой стороны опоры.|Schiebe die schwarze 12L-Achse von links durch beide Halbbuchsen, das Lager und das zweite Nockenrad in die Hülse. Je eine Buchse sitzt auf jeder Lagerseite.", under, 3)

for s in sides:
    for z in (0, -13):
        pin(s*7.5, 0, z)
stage(under, cage, "Support the empty tray. Join both side holes to the post tips with four black pins. Trace the path from the open top towards the front knobs. The original jammed. Leave it empty and unpowered.|Støtt det tomme brettet. Fest sidehullene til stolpetoppene med fire svarte pinner. Følg veien fra toppen mot knastene foran. Originalen satte seg fast. La brettet være tomt og uten strøm.|Поддерживайте пустой лоток. Соедините боковые отверстия с вершинами стоек четырьмя чёрными штифтами. Проследите путь от верха к кулачкам. В оригинале мячи застревали. Не загружайте и не включайте робот.|Stütze die leere Wanne. Verbinde die seitlichen Löcher mit vier schwarzen Stiften mit den Pfostenspitzen. Verfolge den Weg von oben zu den Nocken. Im Original klemmten die Bälle. Leer und stromlos lassen.")
incline(start, 12, 5, -10, -1)
build(__file__, "WRO large ball container · 17", "ev3-rbf contributors (variant after FLLCasts 17)", source, steps, cover=(.7, -.95, 1))
