"""Twin-link knuckle walker. Two equal side linkages in a resting pose. All dimensions in studs. Positive Y points down, negative Z forward."""
from math import asin, atan2, cos, degrees, hypot, pi, sin, sqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import tilt
from fieldguide import build

source = "https://www.fllcasts.com/materials/647-gorillabot-a-lego-mindstorms-ev3-gorilla-robot"
steps = []
sides = (-1, 1)


def part(pid, colour, x, y, z, axes="xyz", angle=0):
    matrix = tilt(axes, degrees(angle))
    a, b, c, d, e, f, g, h, i = matrix
    assert abs(a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) - 1) < 1e-8, axes
    return pid, colour, 20*x, 20*y, 20*z, matrix


def add(eye, items, en, nb, ru, de, detail=None, previous=()):
    first = sum(len(st["parts"]) for st in steps)
    refs = list(range(first, first + len(items)))
    step = dict(eye=eye, parts=items, text=[en, nb, ru, de],
                source="Independent design · Twin-link knuckle walker · ev3-rbf contributors")
    if detail:
        step.update(detail_eye=detail, focus=[*previous, *refs])
    steps.append(step)
    return refs


# S is the shoulder pivot. In this pose the motor shaft lies 6 down
# and 3 back from S. Its lower crank pin Q is one stud further down.
# R is the rail pivot. SR = RQ = 6, so SQ² = 2 SR · SQ.
pitch = asin(58 / (12 * sqrt(58))) - atan2(3, 7)
c, s = cos(pitch), sin(pitch)


def frame(x, y, z):
    return x, c*y + s*z, c*z - s*y


def fixed(pid, colour, x, y, z, axes="xyz"):
    return part(pid, colour, *frame(x, y, z), axes, -pitch)


_, sy, sz = frame(0, 2, -3)
_, ry, rz = frame(0, 2, 3)
my, mz = sy + 6, sz + 3
qy, qz = my + 1, mz
assert abs(hypot(qy-ry, qz-rz) - 6) < 1e-9
swing = atan2(qz-rz, qy-ry)
pairs = [(d, k) for d in sides for k in (-1, 1)]
front, rear = [.95, -.54, -1], [-.82, -.55, 1]
side, other = [1, -.23, -.36], [-1, -.23, -.36]

body = add(front, [fixed(95646, 15, 0, 0, 0)] +
           [fixed(2780, 0, d*4.5, 2, z) for d in sides for z in (-4, 4)],
    "Set the EV3 screen up. Put two black pins in the lowest side holes on each side.",
    "Legg EV3 med skjermen opp. Sett to svarte pinner i de nederste hullene på hver side.",
    "Положите EV3 экраном вверх. Вставьте по два чёрных штифта в нижние боковые отверстия.",
    "Lege den EV3 mit dem Display nach oben. Setze auf jeder Seite zwei schwarze Stifte in die untersten Löcher.",
    other)
base = add(rear, [fixed(40490, 71, d*5, 2, 0, "Yxz") for d in sides] +
           [fixed(6558, 1, d*6, 2, z) for d in sides for z in (-1, 1)],
    "Fit a 9L beam over each pair. Feed blue pins outwards through holes 4 and 6.",
    "Fest en 9L-bjelke på hvert par. Før blå pinner utover gjennom hull 4 og 6.",
    "Установите по балке 9L на каждую пару. Выведите синие штифты наружу через отверстия 4 и 6.",
    "Stecke auf jedes Paar einen 9L-Träger. Führe blaue Stifte durch Loch 4 und 6 nach außen.",
    [1, .35, -.6], body[1:])
pack = add(front, [fixed(pid, 71, d*x, 2, 0, "Yxz") for d in sides
                   for pid, x in ((32523, 6), (32316, 7))] +
           [fixed(6558, 1, d*8, 2, z) for d in sides for z in (-2, 2)],
    "Stack a 3L then a 5L on each pair of pins. Insert blue pins through the two free ends of each 5L.",
    "Sett først en 3L og så en 5L på hvert pinnepar. Sett blå pinner i begge endene av hver 5L.",
    "На каждую пару наденьте балку 3L, затем 5L. Вставьте синие штифты в концы каждой балки 5L.",
    "Stecke auf jedes Paar zuerst einen 3L-, dann einen 5L-Träger. Setze blaue Stifte in beide Enden der 5L-Träger.",
    other, base)
rails = add(side, [fixed(pid, 71, d*x, 2, z, "Yxz") for d in sides
                   for pid, x, z in ((40490, 8, 0), (32524, 9, 1))],
    "Centre the next 9L on the pins. Offset the outer 7L one hole towards the rear. Leave the front pivot clear.",
    "Sentrer neste 9L på pinnene. Flytt den ytre 7L ett hull bakover. Hold fremre dreiepunkt fritt.",
    "Отцентрируйте следующую балку 9L. Сдвиньте внешнюю балку 7L на одно отверстие назад. Оставьте передний шарнир свободным.",
    "Zentriere den nächsten 9L-Träger. Versetze den äußeren 7L-Träger um ein Loch nach hinten. Lass das vordere Gelenk frei.",
    other, pack)
motors = add(front, [part(95658, 15, d*8, my, mz, "xzY") for d in sides] +
             [part(6558, 1, d*8, my+y, mz-3) for d in sides for y in (2, 4)],
    "Prepare both motors off the frame, hubs up and sockets forward. Set aside two blue pins per rib. Keep both motors loose until step 8.",
    "Klargjør motorene utenfor rammen med navene opp og kontaktene frem. Legg to blå pinner ved hver ribbe. Hold motorene løse til trinn 8.",
    "Подготовьте моторы отдельно, ступицами вверх и разъёмами вперёд. Отложите по два синих штифта для каждого ребра. До шага 8 моторы не крепите.",
    "Lege die Motoren separat bereit, Naben oben und Buchsen vorn. Lege je zwei blaue Stifte pro Steg zur Seite. Montiere die Motoren erst in Schritt 8.",
    other)
long_links = add([.8, .22, -1],
    [part(32525, 71, d*(8+k), sy+5, sz, "ZxY") for d, k in pairs] +
    [part(32556, 19, d*8, sy, sz) for d in sides],
    "Put the tan pin in the top of the inner 11L, long end out. Hang it in hole 2 from the front of the outer 9L rail. Fit the blue pins in holes 1 and 3 from below, long ends out. Set the outer 11L aside.",
    "Sett den beige pinnen øverst i indre 11L, lang ende ut. Heng den i hull 2 forfra på ytre 9L. Sett blå pinner i hull 1 og 3 nedenfra med lange ender ut. Legg ytre 11L til side.",
    "Вставьте бежевый штифт в верх внутренней тяги 11L длинным концом наружу. Подвесьте её во втором спереди отверстии наружной балки 9L. Вставьте синие штифты в отверстия 1 и 3 снизу длинными концами наружу. Отложите наружную тягу 11L.",
    "Stecke den beigen Stift oben in die innere 11L-Strebe, langes Ende nach außen. Hänge sie in Loch 2 von vorn der äußeren 9L-Schiene ein. Blaue Stifte mit langen Enden nach außen in Loch 1 und 3 von unten stecken. Lege die äußere 11L-Strebe beiseite.",
    [-.82, .16, -.7], rails + motors)
cranks = add([1, .1, .6],
    [part(3673, 71, d*(8+k*1.5), qy, qz) for d, k in pairs] +
    [part(3673, 71, d*x, ry, rz) for d in sides for x in (5.5, 9.5)],
    "Align the four rear pivot pins on one axis. Turn both hubs so a round hole faces down. Seat the outer grey pins there. Save the inner hub pins for the 7L links.",
    "Rett inn de fire bakre leddpinnene på én akse. Vri begge nav med et rundt hull ned. Sett de ytre grå pinnene der. Spar de indre navpinnene til 7L-stagene.",
    "Выровняйте четыре задних штифта по одной оси. Поверните ступицы круглым отверстием вниз. Вставьте туда наружные серые штифты. Внутренние оставьте для тяг 7L.",
    "Richte die vier hinteren Gelenkstifte auf einer Achse aus. Drehe an beiden Naben ein rundes Loch nach unten. Setze dort die äußeren grauen Stifte ein. Hebe die inneren Nabenstifte für die 7L-Streben auf.",
    [-.9, .33, .5], motors[:2])
short_links = add(other, [part(32524, 71, d*(8+2*k), (ry+qy)/2, (rz+qz)/2, "ZxY", swing)
                          for d, k in pairs],
    "Hang each inner 7L on its rear pivot. Fit its lower pin pointing out. From outside, seat the motor on that pin and both blue rib pins together. Close the outer 11L, then the outer 7L. Both short links lean forward at the bottom.",
    "Heng indre 7L på bakre ledd. Sett nedre pinne utover. Press motoren utenfra på denne pinnen og begge blå ribbepinnene samtidig. Sett på ytre 11L og deretter ytre 7L. Begge korte stag heller frem nederst.",
    "Подвесьте внутреннюю тягу 7L на задний шарнир. Вставьте нижний штифт наружу. Снаружи наденьте мотор сразу на него и на оба синих штифта ребра. Установите наружную тягу 11L, затем 7L. Нижние концы коротких тяг направлены вперёд.",
    "Hänge die innere 7L-Strebe hinten ein. Stecke ihren unteren Stift nach außen. Drücke den Motor von außen zugleich auf diesen Stift und die zwei blauen Stegstifte. Setze außen zuerst die 11L-, dann die 7L-Strebe auf. Beide kurzen Streben zeigen unten nach vorn.",
    [1, -.1, .9], motors[:2] + cranks)
pads = add([.66, .65, -1],
    [part(6558, 1, d*(8+k), my+11, mz+z, "yXz") for d, k in pairs for z in (-1, -5)] +
    [part(32316, 4, 8*d, my+11, mz+z, "Zyx") for d in sides for z in (-1, -5)],
    "Work under the motors. Put two blue pins in each end row. Fit red crossbars with one free hole at either end.",
    "Arbeid under motorene. Sett to blå pinner i hver enderad. Fest røde tverrbjelker med ett ledig hull i hver ende.",
    "Снизу вставьте по два синих штифта в каждый крайний ряд. Присоедините красные поперечины, оставив крайние отверстия свободными.",
    "Arbeite unter den Motoren. Setze je zwei blaue Stifte in die äußeren Reihen. Stecke rote Querträger auf und lasse die Endlöcher frei.",
    [-1, .7, .5], motors[:2])
lower = add([-.8, .8, -.8],
    [part(32316, 15, 8*d, my+12, mz+z, "Zyx") for d in sides for z in (-1, -5)] +
    [part(2780, 0, d*(8+2*k), my+12.5, mz+z, "yXz") for d, k in pairs for z in (-1, -5)],
    "Press white bars onto the red ones. Put black pins in the outermost holes of the white bars, pointing down.",
    "Trykk hvite bjelker mot de røde. Sett svarte pinner nedover i de ytterste hullene i de hvite bjelkene.",
    "Наденьте белые балки поверх красных. Вставьте чёрные штифты вниз в крайние отверстия белых балок.",
    "Drücke weiße Träger auf die roten. Setze schwarze Stifte nach unten in die äußersten Löcher der weißen Träger.",
    [1, .45, -.9], pads)
soles = add(front,
    [part(32524, 15, d*(8+2*k), my+13, mz-3) for d, k in pairs] +
    [part(2780, 0, d*(8+2*k), my+12.5, mz-6, "yXz") for d, k in pairs],
    "Set two 7L runners under each hand. Use holes 2 and 6. Put an upward pin at the front of each runner.",
    "Legg to 7L-meier under hver hånd. Bruk hull 2 og 6. Sett en pinne opp foran på hver meie.",
    "Установите по два полоза 7L под каждую кисть. Используйте отверстия 2 и 6. Вставьте спереди по штифту вверх.",
    "Setze je zwei 7L-Kufen unter jede Hand. Nutze Loch 2 und 6. Setze vorn je einen Stift nach oben ein.",
    [-1, .65, -.6], lower)
add([-.65, -.25, -1],
    [part(87080 if d*k > 0 else 87086, 0, d*(8+2*k), my+12, mz-6, "xzY")
     for d, k in pairs],
    "Fit the short black fairings in pairs. Turn the wide edges inward. The runners should rest flat.",
    "Monter de korte svarte panelene parvis. Vend de brede kantene innover. Meiene skal ligge flatt.",
    "Установите короткие чёрные панели попарно. Разверните широкие края внутрь. Полозья должны лежать ровно.",
    "Setze die kurzen schwarzen Verkleidungen paarweise auf. Breite Kanten nach innen. Die Kufen sollen flach aufliegen.",
    [.6, .25, -1], soles)
spine = add(rear,
    [fixed(2780, 0, d*4.5, 0, z) for d in sides for z in (-4, 2)] +
    [fixed(32278, 15, d*5, 0, -3, "Yxz") for d in sides],
    "Clip the long white rails to the upper side holes. Leave six holes ahead of the front pin and two behind the rear pin.",
    "Fest de lange hvite bjelkene i de øvre sidehullene. La seks hull stå foran fremre pinne og to bak bakre pinne.",
    "Закрепите длинные белые балки в верхних боковых отверстиях. Оставьте шесть отверстий перед передним штифтом и два за задним.",
    "Befestige die langen weißen Träger an den oberen Seitenlöchern. Lass sechs Löcher vor dem vorderen Stift und zwei hinter dem hinteren frei.",
    [-.6, -.6, -1], body[:1])
tail = add([1, -.22, .7],
    [fixed(32316, 71, d*6, 0, 5, "Yxz") for d in sides] +
    [fixed(32524, 15, d*5, 0, 8, "Yxz") for d in sides] +
    [fixed(2780, 0, d*5.5, 0, z) for d in sides for z in (3, 4, 5, 6)],
    "Continue each rail with a white 7L. Bridge the joint from outside with a grey 5L. Join the two holes on either side of the seam.",
    "Forleng hver bjelke med en hvit 7L. Legg en grå 5L utenpå skjøten. Fest i de to hullene på hver side av skjøten.",
    "Продолжите каждую балку белой балкой 7L. Наложите снаружи серую балку 5L. Соедините по два отверстия с каждой стороны стыка.",
    "Verlängere jeden Träger um einen weißen 7L-Träger. Überbrücke den Stoß außen mit einem grauen 5L-Träger. Verbinde je zwei Löcher beiderseits des Stoßes.",
    [-.8, -.35, 1], spine[4:])

# Equal rear struts put the rounded ends on the nominal hand plane.
_, hy, hz = frame(0, 0, 8)
floor = my + 13.5
drop = (floor - .45 - hy) / 19
rake = asin(sqrt(1 - drop*drop))
assert abs(hy + 19*cos(rake) + .45 - floor) < 1e-8


def strut(pid, col, x, t, axes="ZxY"):
    return part(pid, col, x, hy+t*cos(rake), hz+t*sin(rake), axes, rake)


legs = add([.5, .2, 1],
    [strut(32278, 71, d*4, 7) for d in sides] +
    [strut(2780, 0, d*4.5, 0, "xyz") for d in sides],
    "Hang a grey 15L inside each rear rail at its middle hole. Both legs slope back. Support them while adding the lower pieces.",
    "Heng en grå 15L på innsiden av hver bakre bjelke i midthullet. Begge bena heller bakover. Støtt dem mens du bygger videre.",
    "Подвесьте серые балки 15L изнутри к средним отверстиям задних балок. Наклоните обе назад и придерживайте при сборке.",
    "Hänge je einen grauen 15L-Träger innen ins mittlere Loch des hinteren Trägers. Neige beide Beine nach hinten und stütze sie beim Weiterbauen.",
    [-.45, -.2, 1], tail[2:4])
add([-.8, -.23, 1],
    [strut(2780, 0, d*4.5, t, "xyz") for d in sides for t in (11, 14)] +
    [strut(40490, 0, d*5, 15) for d in sides],
    "Overlap each grey leg with a black 9L by four holes. Pin the first and fourth. Check that the two tips reach the plane of the runners.",
    "Legg en svart 9L over fire hull i hvert grått ben. Fest i første og fjerde hull. Begge spissene skal nå planet til meiene.",
    "Перекройте четыре отверстия каждой серой ноги чёрной балкой 9L. Закрепите через первое и четвёртое. Концы должны быть на уровне полозьев.",
    "Lasse jeden schwarzen 9L-Träger vier Löcher mit dem grauen Bein überlappen. Verbinde das erste und vierte. Beide Enden sollen die Ebene der Kufen erreichen.",
    [1, .12, 1], legs)
add([.6, -.7, 1],
    [fixed(3708, 0, 0, 0, 11)] +
    [fixed(pid, col, d*1.5, 0, 11, "Zyx" if d > 0 else "zyX")
     for d in sides for pid, col in ((56145, 71), (44309, 0))] +
    [fixed("4265c", 14, d*5.75, 0, 11, "Zyx") for d in sides],
    "Seat the tyres on the rims. Thread the rear axle through one rail, both wheels and the other rail. Fit a half bush at each end. These wheels stay above the floor.",
    "Sett dekkene på felgene. Før bakakselen gjennom én bjelke, begge hjulene og den andre bjelken. Monter en halv bøssing i hver ende. Hjulene er over gulvet.",
    "Наденьте шины на диски. Проведите заднюю ось через балку, оба колеса и вторую балку. Поставьте по полувтулке на концах. Колёса остаются над полом.",
    "Ziehe die Reifen auf die Felgen. Führe die Hinterachse durch einen Träger, beide Räder und den anderen Träger. Setze außen je eine halbe Buchse auf. Die Räder bleiben über dem Boden.",
    [-.55, .23, 1], tail[2:4])
face = add([.5, -.4, -1],
    [fixed(95652, 15, 0, 0, -9)] +
    [fixed(3708, 0, 0, 0, -9)] +
    [fixed(3713, 71, d, 0, -9, "Zyx") for d in sides] +
    [fixed("4265c", 14, d*5.75, 0, -9, "Zyx") for d in sides],
    "Centre the ultrasonic sensor between the front rails. Pass a 12L axle through its cross hole and a bush on either side. Lock the axle ends.",
    "Sentrer ultralydsensoren mellom de fremre bjelkene. Før en 12L-aksel gjennom krysshullet med en bøssing på hver side. Lås endene.",
    "Расположите ультразвуковой датчик по центру передних балок. Проведите ось 12L через крестовое отверстие с втулкой с каждой стороны. Закрепите концы.",
    "Zentriere den Ultraschallsensor zwischen den vorderen Trägern. Schiebe eine 12L-Achse durchs Kreuzloch und je eine Buchse daneben. Sichere die Enden.",
    [-.75, .35, -1], spine[4:])
cheeks = add(other,
    [fixed(32524, 0, d*4, -2, -10, "ZxY") for d in sides] +
    [fixed(3708, 0, 0, 0, -10)] +
    [fixed("4265c", 14, d*5.75, 0, -10, "Zyx") for d in sides],
    "Put a black upright inside each rail tip. Use the second hole from below. Insert the front axle through the sensor rib and secure it.",
    "Sett en svart stolpe innenfor hver bjelkespiss. Bruk nest nederste hull. Før fremre aksel gjennom sensorribben og lås den.",
    "Поставьте по чёрной стойке с внутренней стороны концов балок. Используйте второе отверстие снизу. Проведите переднюю ось через ребро датчика и закрепите её.",
    "Setze an jedes Trägerende innen eine schwarze Strebe. Nutze das zweite Loch von unten. Schiebe die vordere Achse durch den Sensorsteg und sichere sie.",
    [1, .3, -.5], face[:1])
add([-.36, -.23, -1],
    [fixed(3737, 0, 0, y, -10) for y in (-4, 1)] +
    [fixed("6538a", 0, x, -4, -10, "Zyx") for x in (-2, 0, 2)] +
    [fixed(3713, 4, x, 1, -10, "Zyx") for x in range(-3, 4)] +
    [fixed("4265c", 14, d*4.75, y, -10, "Zyx") for d in sides for y in (-4, 1)],
    "Thread black joiners above the eyes and red bushes below. Retain the 10L axles with half bushes. Check the sightline before relying on the sensor.",
    "Tre svarte skjøtestykker over øynene og røde bøssinger under. Lås 10L-akslene med halve bøssinger. Sjekk at sensoren har fri sikt.",
    "Нанижите чёрные соединители над глазами и красные втулки внизу. Зафиксируйте оси 10L полувтулками. Проверьте обзор датчика.",
    "Fädle schwarze Verbinder über den Augen und rote Buchsen darunter auf. Sichere die 10L-Achsen mit halben Buchsen. Prüfe die freie Sicht des Sensors.",
    [.7, -.15, -1], cheeks[:2] + face[:1])

build(__file__, "Twin-link knuckle walker", "ev3-rbf contributors", source, steps, cover=front,
      front=[.15, -.12, -1], back=[-.4, -.28, 1], underside=[.2, 1, .35])
