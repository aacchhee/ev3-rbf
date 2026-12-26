"""Rocking ice bird · independent EV3 design. See SOURCES.md before use."""
from pathlib import Path
from math import atan2, degrees
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import basis, tilt
from fieldguide import build

sides = (-1, 1)
steps = []
front, rear = (.85, -.45, -1), (-.8, -.45, 1)
side, low = (1, -.24, -.15), (.6, .7, -1)
# Coordinates in LDU. -Z is the animal's nose, positive Y points down.
# Beam orientations below are (hole axis, length) XZ, XY, ZY, ZX, YX.
XZ, XY, ZY, ZX, YX = 'Yxz', 'zxy', 'Xzy', 'yzx', 'Zyx'


def p(part, color, x, y, z, rot='xyz'):
    m = basis(rot) if isinstance(rot, str) else rot
    a, b, c, d, e, f, g, h, i = m
    if abs(a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) - 1) > 1e-6:
        raise ValueError((part, rot))
    return part, color, x, y, z, m


def step(eye, parts, en, nb, ru, de, detail=None, context=(), pick=None):
    start = sum(len(s['parts']) for s in steps)
    data = dict(parts=parts, eye=eye, text=[en, nb, ru, de],
                source=f'Inspiration · FLLCasts {material} · independent design')
    if detail:
        data['detail_eye'] = detail
        data['focus'] = list(context) + [start + i for i in
                                        (range(len(parts)) if pick is None else pick)]
    steps.append(data)
    return list(range(start, start + len(parts)))


material = 373
source = "https://www.fllcasts.com/materials/373-penguin-lego-mindstorms-robot"

# T feet. The crosshole of each connector faces the toe bar.
rails = step(low, [p(41239, 71, d*80, 200, -20, XZ) for d in sides] +
             [p(32039, 0, d*100, 200, -140, 'XyZ') for d in sides] +
             [p(43093, 1, d*90, 200, -120, 'xyz' if d>0 else 'XyZ') for d in sides],
             "Lay the 13-hole soles parallel. Point both cross holes forward.",
             "Legg sålene med 13 hull parallelt. Vend begge tverrhullene frem.",
             "Положите полозья на 13 отверстий параллельно. Направьте поперечные отверстия вперёд.",
             "Lege die Sohlen mit 13 Löchern parallel. Beide Querbohrungen zeigen nach vorn.", front)
toes = step(front, [p(43093, 1, d*100, 200, -150, 'zxy') for d in sides] +
            [p(32525, 71, d*140, 200, -160, ZX) for d in sides],
            "Pin each toe bar through hole 4 from its inner end. Leave three holes between the pin and that end.",
            "Fest hver tåbjelke i hull 4 fra innsiden. La tre hull stå igjen innenfor pinnen.",
            "Закрепите каждую поперечину в четвёртом отверстии от внутреннего края. До края остаются три отверстия.",
            "Befestige jeden Zehenbalken im vierten Loch von innen. Drei Löcher bleiben innen frei.",
            (.15, -1, -.4), rails[2:])
ankles = step(rear, [p(32526, 15, d*100, 120, 120, 'ZXy') for d in sides] +
              [p(2780, 0, d*90, 200, z) for d in sides for z in (100,)],
              "Put a black pin in the middle hole of each short white arm. Keep both angles loose until step 6. Their short arms face the toes.",
              "Sett en svart pinne i midterste hull i hver korte hvite arm. Hold vinklene løse til trinn 6. De korte armene skal peke mot tærne.",
              "Вставьте по чёрному штифту в среднее отверстие каждого короткого белого плеча. До шага 6 не крепите уголки к подошвам. Короткие плечи направьте к носкам.",
              "Stecke je einen schwarzen Stift ins mittlere Loch der kurzen weißen Schenkel. Lass beide Winkel bis Schritt 6 lose. Die kurzen Schenkel zeigen zu den Zehen.",
              side)
drives = step(side, [p(95658, 15, d*60, 100, 120, 'xZy') for d in sides] +
              [p(6558, 1, d*100, 120, 120) for d in sides],
              "Hold both red rotors in the same phase. Use the lower round holes for the blue pins.",
              "Hold de røde rotorene i samme fase. Sett de blå pinnene i de nederste runde hullene.",
              "Совместите фазы красных роторов. Вставьте синие штифты в нижние круглые отверстия.",
              "Richte beide roten Rotoren gleich aus. Setze die blauen Stifte in die unteren runden Löcher.",
              (-.8, .25, -.4), ankles[:2], [0, 2])
step((.7,.2,1), [p(32316,71,d*120,120,120,XY) for d in sides] +
     [p(2780,0,d*110,160,120) for d in sides] +
     [p(87083,72,d*90,100,120,'xyz' if d>0 else 'XyZ') for d in sides],
     "Lock each ankle to its rotor with a five-hole splint. Fit the centre axle and the lower black pin.",
     "Lås hver ankel til rotoren med en femhullsbjelke. Sett inn midtakselen og den nederste svarte pinnen.",
     "Зафиксируйте голеностоп балкой на пять отверстий. Вставьте центральную ось и нижний чёрный штифт.",
     "Fixiere jedes Fußgelenk mit einem Fünflochbalken am Rotor. Setze die Mittelachse und den unteren schwarzen Stift ein.",
     (-1, -.1, .3), ankles[:2]+drives)
step((-.9, -.25, -.35), [p(2780, 0, d*90, 200, 80) for d in sides],
     "Add one black pin ahead of each first heel pin. Press the pairs into holes 1 and 2 from the back of each sole. Leave the space above the heels clear for rocking.",
     "Sett en svart pinne foran hver hælpinne. Trykk parene inn i hull 1 og 2 bakfra på hver såle. Hold plassen over hælene fri så kroppen kan gynge.",
     "Добавьте по чёрному штифту перед первым штифтом пятки. Вставьте пары в отверстия 1 и 2 от заднего края каждой подошвы. Оставьте место над пятками для наклона корпуса.",
     "Setze vor jeden Fersenstift einen weiteren schwarzen Stift. Drücke die Paare von hinten gezählt in Loch 1 und 2 jeder Sohle. Lass über den Fersen Platz zum Wippen.",
     rear, rails[:2]+ankles)
cheeks = step(rear, [p(32524, 71, d*100, -80, 60, XZ) for d in sides] +
              [p(32524, 71, d*100, -60, 60, XZ) for d in sides] +
              [p(43093, 1, d*90, -60, 120, 'XyZ' if d>0 else 'xyz') for d in sides] +
              [p(2780, 0, d*90, -80, 120) for d in sides],
              "Bring the side rails forward from the top motor tabs. Use blue axle pins below the black pins to stop the motors turning on their mounts.",
              "Før sidebjelkene frem fra de øverste motorfestene. Sett blå akselpinner under de svarte pinnene så motorene ikke vrir seg.",
              "Направьте боковые балки вперёд от верхних ушек моторов. Ниже чёрных штифтов вставьте синие полуоси, чтобы моторы не поворачивались.",
              "Führe die Seitenträger von den oberen Motorlaschen nach vorn. Setze blaue Achsstifte unter die schwarzen Stifte, damit sich die Motoren nicht verdrehen.",
              (1, -.55, .2), drives[:2])
brick = step(front, [p(95646, 15, 0, 0, 0, 'xzY')] +
             [p(2780, 0, d*90, -80, 40) for d in sides] +
             [p(2780, 0, d*90, -60, 0) for d in sides],
             "Stand the brick upright. Keep the screen forward and A–D above the screen.",
             "Sett klossen på høykant. Skjermen skal vende frem og A–D ligge over skjermen.",
             "Поставьте блок вертикально экраном вперёд. Порты A–D должны быть над экраном.",
             "Stelle den Stein aufrecht. Das Display zeigt nach vorne, A–D liegen darüber.",
             low, cheeks[:4])
step((-.7, -.52, -1), [p(64392 if d > 0 else 64682, 0, d*120, -100, 80, 'Xzy')
                       for d in sides] + [p(87083, 72, d*110, -80, 0, 'xyz' if d>0 else 'XyZ') for d in sides],
     "Use opposite fairings for the flippers. Run the stop axles through the shoulders. Both tips hang down.",
     "Bruk speilvendte paneler til vingene. Før de grå akslene gjennom skuldrene. Begge spissene peker ned.",
     "Для крыльев возьмите парные панели. Проведите серые оси через плечи. Оба конца смотрят вниз.",
     "Nimm die spiegelbildlichen Verkleidungen als Flügel. Führe die grauen Achsen durch die Schultern. Beide Spitzen zeigen nach unten.",
     (.2, -1, -.65), cheeks[:2])
base = step(rear, [p(6536, 71, d*40, -140, 100) for d in sides] +
            [p(2780, 0, d*40, -120, 90, 'zxy') for d in sides],
            "Fix the two neck sockets to the upper back, one on either side. Keep the top ports clear.",
            "Fest halsfestene øverst på ryggen, ett på hver side. Hold portene øverst åpne.",
            "Закрепите две опоры шеи вверху спины по обеим сторонам. Оставьте верхние порты доступными.",
            "Befestige die Halslager oben am Rücken, eines je Seite. Halte die oberen Buchsen frei.",
            (.5, -.75, 1), brick[:1])
neck = step(side, [p(40490, 71, d*20, -220, 100, XY) for d in sides] +
            [p(3707, 0, 0, -140, 100), p(3713, 71, 0, -140, 100, 'yzx')],
            "Lay out the two neck beams, the 8L axle and the centre bush. Keep them separate until the sensor goes in at step 13.",
            "Legg frem begge nakkebjelkene, 8L-akselen og midtforingen. Hold dem adskilt til sensoren settes inn i trinn 13.",
            "Подготовьте обе балки шеи, ось 8L и центральную втулку. До установки датчика на шаге 13 держите детали отдельно.",
            "Lege die beiden Halsstreben, die 8L-Achse und die mittlere Buchse bereit. Lass sie bis zum Einbau des Sensors in Schritt 13 getrennt.",
            (-.45, -.6, 1), base)
step((.6, -.45, 1), [p(32523, 71, d*40, -180, 100, XY) for d in sides] +
     [p(32140, 4, d*60, -140, 100, 'zXY') for d in sides] +
     [p(6558, 1, d*40, y, 100) for d in sides for y in (-180, -160)] +
     [p("4265c", 14, d*75, -140, 100, 'Zyx') for d in sides],
     "Prepare two loose lower brackets. Put two blue pins in each red angle, long ends inward. Add the grey 3L spacers. Save the half bushes. Keep the neck open.",
     "Lag to løse nedre fester. Sett to blå pinner i hver rød vinkel med lange ender innover. Tre på de grå 3L-mellomstykkene. Spar halvforingene. Hold halsen åpen.",
     "Подготовьте два нижних крепления. Вставьте в каждый красный уголок по два синих штифта длинными концами внутрь. Наденьте серые проставки 3L. Отложите полувтулки. Пока не замыкайте шею.",
     "Bereite zwei lose untere Halter vor. Setze je zwei blaue Stifte mit langen Enden nach innen in die roten Winkel. Stecke die grauen 3L-Abstandhalter auf. Lege die Halbbuchsen beiseite. Lass den Hals offen.",
     (-1, -.2, .4), neck+base)
step(front, [p(95652, 15, 0, -300, 80), p(6558, 1, 0, -300, 100)] +
     [p(32140, 4, d*40, -240, 100, 'ZxY') for d in sides] +
     [p(2780, 0, d*30, y, 100) for d in sides for y in (-280,-260)] +
     [p(3713, 71, d*20, -300, 80, 'yzx') for d in sides] +
     [p(3706, 0, 0, -300, 80)] +
     [p("4265c", 14, d*55, -300, 80, 'Zyx') for d in sides],
     "Centre the blue pin in the rear sensor hole. Press the neck beams onto it. Slip the base between the sockets. Feed the 8L axle through with the bush between the beams. Fit the lower brackets and half bushes. Pin the upper angles at holes 2 and 3 from the top, tips forward. Fit the 6L axle with a bush beside each eye cross face. Cap both ends.",
     "Sentrer den blå pinnen i bakre sensorhull. Press nakkebjelkene på. Sett foten mellom festene. Tre 8L-akselen gjennom med foringen mellom bjelkene. Fest nedre vinkler og halvforinger. Fest øvre vinkler i hull 2 og 3 ovenfra med spissene frem. Tre 6L-akselen gjennom med en foring på hver side av sensorens krysshull. Lås begge ender.",
     "Установите синий штифт по центру заднего отверстия датчика. Наденьте балки шеи. Вставьте основание между блоками. Проденьте ось 8L со втулкой между балками. Установите нижние крепления и полувтулки. Закрепите верхние уголки в отверстиях 2 и 3 сверху концами вперёд. Вставьте ось 6L со втулками по бокам крестового отверстия датчика. Закрепите концы.",
     "Zentriere den blauen Stift im hinteren Sensorloch. Drücke die Halsstreben darauf. Schiebe die Basis zwischen die Blöcke. Führe die 8L-Achse mit der Buchse zwischen den Streben ein. Setze die unteren Halter und Halbbuchsen auf. Befestige die oberen Winkel in Loch 2 und 3 von oben mit den Spitzen nach vorn. Schiebe die 6L-Achse mit je einer Buchse neben dem Sensorkreuz ein. Sichere beide Enden.",
     (1, -.6, -.3), neck[:2])

build(__file__, "Rocking ice bird", "ev3-rbf contributors", source, steps,
      cover=(.23, -.36, -1), front=(.05, -.15, -1), back=(-.05, -.16, 1), underside=(.2, 1, -.28))
