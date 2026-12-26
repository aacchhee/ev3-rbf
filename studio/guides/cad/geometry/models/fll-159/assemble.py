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
    path = [point(-radius, -1.5*k) for k in range(n)]
    path += [point(-radius*cos(k*pi/5), -distance-radius*sin(k*pi/5)) for k in range(5)]
    path += [point(radius, -distance+1.5*k) for k in range(n)]
    path += [point(radius*cos(k*pi/5), radius*sin(k*pi/5)) for k in range(5)]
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


source = "https://www.fllcasts.com/materials/159-wro-better-robot-for-collecting-ping-pong-balls"
base = f"[#159]({source}) · proposed chassis mounts"
drive = "[#168](https://www.fllcasts.com/tutorials/168-contain-and-release-ping-pong-balls-wro-elementary-2015-part-3) · proposed right-angle drive"
tray = "[#160](https://www.fllcasts.com/materials/160-wro-better-robot-attachment) · proposed removable twin chute"

put(95646, 15, 0, -5, -2, 'xZy')
for s in sides:
    pin(4.5*s, -1, -2)
    pin(4.5*s, -2, -2)
    pin(4.5*s, -9, -2)
stage(front, base, "Stand the display upright, A–D below. On each side add a black pin at each end of the front row. Add a third black pin just above the lower one.|Reis skjermen med A–D nederst. Sett svarte pinner øverst og nederst i fremre rad på hver side. Sett en tredje svart pinne rett over den nederste.|Поставьте экран вертикально, A–D снизу. По краям переднего ряда с каждой стороны поставьте чёрные штифты. Над нижним вставьте третий чёрный штифт.|Stelle die Anzeige aufrecht, A–D unten. Setze beidseits schwarze Stifte an die Enden der vorderen Reihe. Direkt über den unteren kommt ein dritter schwarzer Stift.")

for s in sides:
    beam(11, 5*s, -5, -2, upright)
    beam(15, 5*s, -8, -4, upright)
    for z in (-2, -4):
        put(6558, 1, 6*s, -3, z, out(s))
        pin(5.5*s, -8, z)
    beam(3, 6*s, -8, -3, along, 4)
    beam(11, 6*s, -3, 1, along)
stage(side, base, "Fit the grey uprights and hold a white one two holes behind each. Bridge them with a red upper and a long grey lower bar. Leave the lower blue tips facing out for the motors.|Fest de grå stolpene og hold en hvit to hull bak hver. Koble dem sammen med rødt øverst og grått nederst. La de nedre blå endene peke ut mot motorene.|Поставьте серые стойки и за каждой через два шага белую. Соедините красной балкой сверху и серой снизу. Нижние синие концы направьте наружу к моторам.|Setze die grauen Pfosten auf und halte zwei Löcher dahinter je einen weißen. Verbinde sie oben mit Rot und unten mit Grau. Die unteren blauen Enden zeigen außen zu den Motoren.", (-1, -.3, .5))

for s in sides:
    put(95658, 15, 7*s, 0, 0)
    put(32073, 71, 9.5*s, 0, 0)
stage(under, base, "Push both motor tabs over the lower blue pairs. Insert the 5L axles from outside, halfway into each hub.|Press motorfestene på de nedre blå parene. Sett 5L-akslene inn fra utsiden til midten av navene.|Насадите крепления моторов на нижние синие пары. Вставьте оси 5L снаружи до середины ступиц.|Drücke die Motorlaschen auf die unteren blauen Paare. Schiebe die 5L-Achsen von außen bis zur Nabenmitte ein.", front)

for s in sides:
    put(56908, 71, 10.4*s, 0, 0, face(s))
    put(41897, 0, 10.4*s, 0, 0, face(s))
stage(front, base, "Seat each rim inside its tyre, deep side out. Leave a narrow gap at the motor.|Sett felgen i dekket med fordypningen ut. La det være litt klaring ved motoren.|Вставьте диски в шины углублениями наружу. Оставьте зазор у мотора.|Lege die Felgen mit der tiefen Seite nach außen in die Reifen. Lasse etwas Abstand zum Motor.")

for s in sides:
    beam(3, 6*s, -1, 5, along, 4)
    for z in (4, 5):
        for y in (-3, -1):
            pin(5.5*s, y, z)
        beam(3, 5*s, -2, z, upright)
stage(front, base, "Hang short red bars under the projecting grey tips with two grey links each. Leave the last holes for the sensor frame.|Heng korte røde bjelker under de grå endene med to grå bjelker på hver side. Hold de siste hullene åpne for sensorrammen.|Подвесьте короткие красные балки под серыми концами на двух серых перемычках с каждой стороны. Оставьте последние отверстия под рамки датчика.|Hänge die kurzen roten Balken mit je zwei grauen Streben unter die grauen Enden. Die letzten Löcher bleiben für den Sensorrahmen frei.", under, 3)

put(95650, 15, 0, -2, 6, 'XZY')
for y in (-3, -1):
    put(6558, 1, 0, y, 6)
for s in sides:
    for y in (-3, -1):
        pin(6.5*s, y, 6)
    put(64179, 71, 4*s, -2, 6, transverse)
stage(under, base, "Aim the colour sensor down. Centre two blue pins in its outer holes and close the two frames from opposite sides over the blue and black ends.|Pek fargesensoren ned. Sentrer to blå pinner i ytterhullene. Før rammene inn fra begge sider på de blå og svarte endene.|Направьте датчик цвета вниз. Поставьте синие штифты по центру крайних отверстий. Сдвиньте рамки с обеих сторон на синие и чёрные концы.|Richte den Farbsensor nach unten. Setze zwei blaue Stifte mittig in seine äußeren Löcher. Schiebe die Rahmen von beiden Seiten auf die blauen und schwarzen Enden.", side)

for s in sides:
    for z in (-7, -9):
        put(6558, 1, 5*s, 0, z, out(-s))
    for x in (5, 4):
        beam(15, x*s, 0, -14, along)
stage(under, base, "Put the short blue ends into the inner motor tabs at holes 1 and 3. Slide two white rails per side over the long ends.|Sett de korte blå endene i hull 1 og 3 på de indre motorfestene. Tre to hvite skinner på de lange endene på hver side.|Вставьте короткие синие концы в отверстия 1 и 3 внутренних креплений моторов. Наденьте по две белые рейки на длинные концы.|Stecke die kurzen blauen Enden in Loch 1 und 3 der inneren Motorlaschen. Schiebe je zwei weiße Schienen über die langen Enden.", rear, 0)

for s in sides:
    for z in (-13, -15):
        pin(5.5*s, 0, z)
    put(92911, 72, 6*s, 2, -14, 'ZxY')
    put(99948, 80, 6*s, 2, -14)
stage(under, base, "Pin two caster cups outside the rails, centred on hole 8. Seat a steel ball in each. This design needs a second caster set.|Fest to kuleholdere utenpå skinnene, sentrert ved hull 8. Sett en stålkule i hver. Du trenger et ekstra kulesett.|Прикрепите снаружи две чашки с центром на восьмом отверстии. Вставьте стальные шары. Нужна дополнительная шаровая опора.|Befestige die Kugelhalter außen mit der Mitte an Loch 8. Setze je eine Stahlkugel ein. Ein zweiter Kugelhaltersatz wird benötigt.", rear)


put(99455, 15, 0, -3, -16.5)
for s in sides:
    for y in (-4, -2):
        pin(1.5*s, y, -16)
    beam(3, 2*s, -3, -16, upright)
    pin(2.5*s, -3, -16)
stage(rear, drive, "Build the central drive separately. Point the motor output back. Pin a grey cheek across each pair of side holes and fit a black pin in each middle hole.|Bygg midtdrevet separat med motorutgangen bakover. Fest en grå bjelke over hvert par sidehull og sett en svart pinne i hvert midtre hull.|Отдельно соберите привод, направив выход мотора назад. Поставьте серые планки на пары боковых отверстий и чёрные штифты посередине.|Baue den Mittelantrieb separat mit dem Abtrieb nach hinten. Verbinde die seitlichen Lochpaare mit grauen Balken und setze je einen schwarzen Stift in die Mitte.", side, 0)

for s in sides:
    beam(15, 3*s, -7, -16, upright)
    beam(5, 3*s, -2, -20, upright)
    for z in (-16, -20):
        put(6558, 1, s*4, 0, z, out(-s))
stage(under, drive, "Attach white posts to the cheeks. Add shorter rear supports four holes back. Slide blue pins through the rails and both pairs of feet.|Fest hvite stolper til de grå bjelkene. Sett kortere støtter fire hull bak. Før blå pinner gjennom skinnene og fest begge stolpeparene.|Закрепите белые стойки на планках. Через четыре отверстия сзади поставьте короткие опоры. Синими штифтами соедините обе пары с рейками.|Setze weiße Pfosten an die Seitenbalken. Vier Löcher weiter hinten folgen kürzere Stützen. Verbinde beide Paare mit den Schienen durch blaue Stifte.", rear)

for s in sides:
    for y in (-7, -10):
        pin(3.5*s, y, -16)
    beam(15, 4*s, -8, -16, upright)
    for y in (-1, -2):
        pin(3.5*s, y, -20)
    beam(3, 4*s, -2, -20, upright)
    for z in (-16, -20):
        put(6558, 1, 5*s, -3, z, out(s))
stage(rear, drive, "Double the uprights outside, leaving the white beams one hole higher. Add blue pins level with the motor output before closing the bearings.|Bygg et lag utenpå stolpene. La de hvite bjelkene stå ett hull høyere. Sett inn blå pinner i høyde med motorutgangen før lagrene monteres.|Добавьте снаружи второй слой стоек. Белые балки поднимите на одно отверстие. Вставьте синие штифты на уровне выхода мотора до установки опор.|Verstärke die Pfosten außen. Setze die weißen Balken ein Loch höher. Bringe blaue Stifte auf Höhe des Abtriebs an, bevor du die Lager aufsetzt.", side)

for s in sides:
    for x in (5, 6):
        beam(13, x*s, -3, -19, along)
put(4519, 71, 0, -3, -17, 'zxy')
put(32072, 0, 0, -3, -18)
stage(rear, drive, "Press two 13L rails over each blue pair. Put the grey 3L axle into the motor and seat a four-knob wheel at the outer end.|Press to 13L-skinner på hvert blått par. Sett den grå 3L-akselen i motoren og et firknasthjul ytterst.|Насадите две рейки 13L на каждую пару штифтов. В мотор вставьте серую ось 3L, на конец наденьте четырёхкулачковое колесо.|Drücke je zwei 13L-Schienen auf jedes blaue Paar. Setze die graue 3L-Achse in den Motor und ein Rad mit vier Nocken auf das äußere Ende.", under)

put(3708, 0, -6, -3, -19)
# The grey mould offsets the four lobes while keeping the key straight.
put(5405, 71, -1.5, -3, -19, 'Zyx')
put(59443, 4, 0, -3, -19, 'Zyx')
put(3708, 0, 6, -3, -19)
stage(under, drive, "Use hole 7 from the rear. Slide the left 12L axle through the bearing and grey 5405 wheel. Its knobs sit between the black ones. Centre the red sleeve and insert the right axle until the two ends meet.|Bruk hull 7 bakfra. Skyv venstre 12L-aksel gjennom lageret og det grå hjulet 5405. Knastene passer mellom de svarte. Sentrer den røde skjøten. Skyv inn høyre aksel til endene møtes.|Используйте седьмое отверстие сзади. Проведите левую ось 12L через опору и серое колесо 5405. Серые кулачки входят между чёрными. Выровняйте красную муфту по центру и вставьте правую ось до упора в левую.|Nutze Loch 7 von hinten. Schiebe die linke 12L-Achse durch das Lager und das graue Rad 5405. Seine Nocken greifen zwischen die schwarzen. Zentriere die rote Hülse. Schiebe die rechte Achse ein, bis sich beide Enden berühren.", rear, 2)

for s in sides:
    put(44294, 71, 8*s, -3, -25)
    for z in (-19, -25):
        for x in (7, 8):
            put(3713, 71, x*s, -3, z, face(s))
        put(57519, 0, 9*s, -3, z, face(s))
        put(3713, 71, 10*s, -3, z, face(s))
stage(rear, drive, "Insert the 7L idlers through the end holes. On all four ends slide on two bushes, a ten-pocket sprocket and one more bush. Align the two rows.|Sett 7L-friløpsakslene i endehullene. På hver av de fire endene trer du to bøssinger, et beltehjul med ti inngrep og én bøssing til. Rett inn radene.|Вставьте ведомые оси 7L в крайние отверстия. На все четыре конца наденьте по две втулки, звёздочку на десять звеньев и ещё одну втулку. Выровняйте ряды.|Setze die freien 7L-Achsen in die Endlöcher. Schiebe auf alle vier Enden je zwei Buchsen, ein Kettenrad mit zehn Taschen und eine weitere Buchse. Richte beide Reihen aus.", side)

for x, paddles in ((-9, {0: 4, 9: 14}), (9, {3: 1, 12: 4})):
    chain(x, -3, -19, 0, -6, paddles)
    if x < 0:
        stage(rear, drive, "Snap 18 links around the left pair. Before closing, attach a red and a yellow paddle nine links apart with tan short pins. Start with red on top.|Legg 18 ledd rundt venstre hjulpar. Fest en rød og en gul medbringer ni ledd fra hverandre med korte beige pinner før du lukker. Start med rød øverst.|Охватите левую пару цепью из 18 звеньев. Перед замыканием закрепите красную и жёлтую планки короткими бежевыми штифтами с шагом девять звеньев. Красная сверху.|Lege 18 Glieder um das linke Paar. Befestige vor dem Schließen einen roten und einen gelben Mitnehmer neun Glieder auseinander mit kurzen beigen Stiften. Rot liegt oben.", (-1, -.3, -.45))
    else:
        stage(rear, drive, "Fit a second 18-link loop on the right. Count three links towards the rear from the left starting position for the blue paddle. Red goes nine links farther.|Sett en ny løkke med 18 ledd til høyre. Tell tre ledd bakover fra venstre startpunkt til den blå medbringeren. Rød følger ni ledd senere.|Поставьте справа вторую цепь из 18 звеньев. От левого начального положения отсчитайте три звена назад до синей планки. Красную поставьте ещё через девять звеньев.|Lege rechts eine zweite Kette aus 18 Gliedern auf. Zähle vom linken Startpunkt drei Glieder nach hinten für Blau. Rot folgt neun Glieder weiter.", (1, -.3, -.45), 2)


start = len(steps)
for s in sides:
    for x in (5, 13):
        beam(15, x*s, 1, 7, 'xyz')
    for z in (0, 4, 8, 11, 14):
        for x in (5, 13):
            pin(x*s, 1.5, z, 'yxZ')
        beam(9, 9*s, 2, z, across)
stage(top, tray, "Build two separate lanes. Put five grey slats underneath each pair of white rails at holes 1, 5, 9, 12 and 15 from the low end.|Bygg to separate baner. Fest fem grå spiler under hvert par hvite skinner i hull 1, 5, 9, 12 og 15 fra den lave enden.|Соберите два отдельных лотка. Под каждой парой белых реек закрепите пять серых планок в отверстиях 1, 5, 9, 12 и 15 от нижнего края.|Baue zwei getrennte Bahnen. Befestige fünf graue Streben unter jedem weißen Schienenpaar an Loch 1, 5, 9, 12 und 15 vom tiefen Ende.", under, 0)

for s in sides:
    for x in (5, 13):
        for z in (1, 5, 9, 13):
            pin(x*s, .5, z, 'yxZ')
stage(top, tray, "Insert four black pins in each rail before adding the walls. Use holes 2, 6, 10 and 14.|Sett fire svarte pinner i hver skinne før veggene monteres. Bruk hull 2, 6, 10 og 14.|До установки стенок вставьте в каждую рейку четыре чёрных штифта в отверстия 2, 6, 10 и 14.|Setze vor den Seitenwänden vier schwarze Stifte in jede Schiene, in Loch 2, 6, 10 und 14.", front)

for s in sides:
    for x in (5, 13):
        for z in (3, 11):
            put(64179, 71, x*s, -2, z, 'yxZ')
stage(front, tray, "Stand two 5 × 7 frames on each rail. Their pin pairs go in holes 2 and 6, then 10 and 14. Leave one empty row between frames.|Sett to 5 × 7-rammer på hver skinne. Fest dem i hull 2 og 6, deretter 10 og 14. La det stå én tom rad mellom rammene.|Поставьте на каждую рейку две рамки 5 × 7. Штифты вставьте в отверстия 2 и 6, затем 10 и 14. Между рамками оставьте один пустой ряд.|Stelle zwei Rahmen 5 × 7 auf jede Schiene. Setze die Stiftpaare in Loch 2 und 6, dann 10 und 14. Zwischen den Rahmen bleibt eine Reihe frei.", rear)

for s in sides:
    for x, dx in ((5, -1), (13, 1)):
        for z in (2, 4, 10, 12):
            pin((x+.5*dx)*s, -4, z)
        beam(15, (x+dx)*s, -4, 7, along)
stage(side, tray, "Tie each pair of frame tops together on the side away from the balls. Put all sixteen pins in before closing the sides.|Bind sammen rammene på utsiden av hver bane. Sett inn alle seksten pinnene før du lukker sidene.|Соедините верх каждой пары рамок со стороны, обращённой от мячей. Перед установкой реек вставьте все шестнадцать штифтов.|Verbinde die oberen Rahmenkanten auf der von den Bällen abgewandten Seite. Setze alle sechzehn Stifte ein, bevor du die Seiten schließt.", top)

for z in (2, 9):
    for s in sides:
        pin(5*s, 1.5, z+1, 'yxZ')
    beam(11, 0, 2, z+1, across)
stage(under, tray, "Join the lanes underneath using two 11L crossbars. Count holes 4 and 11 on the inner white rails from the low end.|Koble banene sammen nedenfra med to 11L-bjelker. Tell hull 4 og 11 på de indre hvite skinnene fra den lave enden.|Соедините лотки снизу двумя перекладинами 11L через отверстия 4 и 11 внутренних белых реек от нижнего края.|Verbinde die Bahnen unten mit zwei 11L-Querbalken an Loch 4 und 11 der inneren weißen Schienen vom tiefen Ende.", front, 3)

for s in sides:
    put(32054, 4, 5*s, 0, 0, out(-s))
stage(rear, tray, "Support the high ends above the display. Align the lower inner corners with the rear supports and fit two red retainers, bushes outside. Trace both top feeds to the paddles without energising the robot.|Støtt de høye endene over skjermen. Rett inn de indre nedre hjørnene mot bakstøttene og sett inn to røde pinner med bøssingene ut. Følg begge banene ovenfra frem til medbringerne uten strøm.|Поддерживайте верхние концы над экраном. Совместите нижние внутренние углы с задними опорами и вставьте два красных фиксатора втулками наружу. Проследите путь сверху к планкам без питания.|Stütze die hohen Enden über der Anzeige. Richte die inneren unteren Ecken an den hinteren Stützen aus und setze zwei rote Halter mit den Buchsen außen ein. Verfolge beide Wege von oben zu den Mitnehmern ohne Strom.")
# Rotate about the two red pins until both 15L post caps meet the runner
# undersides. The non-integral rise describes a resting angle, not a hole.
incline(start, 12, -5.12007717623, -12, -16)
build(__file__, "WRO twin ball collector · 159", "ev3-rbf contributors (variant after FLLCasts 159)", source, steps, cover=(.85, -.7, 1))
