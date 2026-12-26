"""Six-foot gear crawler · independent EV3 adaptation. See SOURCES.md before use."""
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


material = 372
source = "https://www.fllcasts.com/materials/372-anty-lego-mindstorms-robot-that-behaves-like-an-ant"

brick = step(front, [p(95646, 15, 0, -200, -40)],
     "Place the four numbered ports toward the head.", "Vend de fire nummererte portene mot hodet.",
     "Поверните четыре нумерованных порта к голове.", "Drehe die vier nummerierten Buchsen zum Kopf.")
neck = step(low, [p(6536, 71, d*40, -100, -180, 'xzY') for d in sides] +
            [p(2780, 0, d*40, -110, -160, 'yXz') for d in sides],
            "Keep both neck blocks off the EV3. Put the black pins in the blocks, pointing up. The cross holes face sideways.",
            "Hold begge nakkeblokkene av EV3. Sett de svarte pinnene opp i blokkene. Krysshullene peker til sidene.",
            "Пока не крепите блоки шеи к EV3. Вставьте чёрные штифты в блоки концами вверх. Крестовые отверстия смотрят в стороны.",
            "Lass beide Halsblöcke vom EV3 getrennt. Setze die schwarzen Stifte nach oben in die Blöcke. Die Kreuzlöcher zeigen zur Seite.", (.25, 1, -.6), brick)
jaws = step(side, [p(32278, 15, d*20, -100, -160, XZ) for d in sides] +
            [p(43093, 1, d*30, -100, -180, 'xyz' if d > 0 else 'XyZ') for d in sides],
            "Fit each block to its white rail with the blue cross end out. Point the rails forward. Keep these two halves apart.",
            "Fest hver blokk til sin hvite skinne med den blå korsenden ut. Rett skinnene frem. Hold halvdelene fra hverandre.",
            "Закрепите каждый блок на белой балке синим крестовым концом наружу. Направьте балки вперёд. Пока не соединяйте половины.",
            "Verbinde jeden Block mit einer weißen Schiene. Das blaue Kreuzende zeigt nach außen. Richte die Schienen nach vorn und lass sie getrennt.", low, neck)
step(front, [p(95652, 15, 0, -100, -280)] +
     [p(6558, 1, 0, -100, z) for z in (-300,-260)],
     "Seat both long blue pins in the sensor rib first. Press the rails on from opposite sides. Lift the neck onto the EV3. Route the lead to port 4.",
     "Sett først begge lange blå pinner i sensorribben. Trykk skinnene på fra hver side. Løft halsen opp mot EV3. Før ledningen til port 4.",
     "Сначала вставьте оба длинных синих штифта в ребро датчика. Наденьте балки с двух сторон. Закрепите шею снизу на EV3. Проведите кабель к порту 4.",
     "Setze zuerst beide langen blauen Stifte in den Sensorsteg. Drücke die Schienen von beiden Seiten an. Setze den Hals von unten an den EV3. Führe das Kabel zu Anschluss 4.",
     (-1, .4, -.3), jaws[:2])
uprights = step(rear, [p(32525, 71, d*100, -100, z, XY) for d in sides for z in (-120,40)] +
                [p(2780, 0, d*90, y, z) for d in sides for z in (-120,40) for y in (-200,-160)],
                "Hang two pillars on each face. Match the bottom holes across the body.",
                "Heng to stolper på hver side. Rett inn de nederste hullene på tvers.",
                "Закрепите две стойки с каждой стороны. Совместите нижние отверстия попарно.",
                "Hänge an jede Seite zwei Stützen. Richte die unteren Löcher quer zueinander aus.",
                (1, -.35, -.3), brick, [2,3,8,9,10,11])
motors = step(low, [p(95658, 15, d*60, 0, 0, 'XyZ') for d in sides],
              "Position both red hubs at the middle station. The motor leads exit toward the tail.",
              "Plasser begge røde nav i midten. Motorkablene går mot halen.",
              "Установите обе красные ступицы по центру. Выведите кабели к хвосту.",
              "Setze beide roten Naben in die Mitte. Die Motorleitungen zeigen zum Schwanz.", rear)
tabs = step(rear, [p(32523, 4, d*100, 0, 160, XZ) for d in sides] +
            [p(43093, 1, d*90, 0, 160, 'XyZ' if d>0 else 'xyz') for d in sides] +
            [p(2780, 0, d*90, 0, 180) for d in sides],
            "Brace the motor tails with the red beams. Leave the forward hole free.",
            "Avstiv motorene bak med røde bjelker. La fremste hull stå åpent.",
            "Укрепите моторы сзади красными балками. Оставьте переднее отверстие свободным.",
            "Stütze die Motorenden mit roten Balken. Lasse das vordere Loch frei.", side, motors)
frame = step(side, [p(32278, 15, d*120, 0, 0, XZ) for d in sides] +
             [p(2780, 0, d*110, 0, z) for d in sides for z in (-120,40)] +
             [p(6558, 1, d*100, 0, 140) for d in sides],
             "Join the pillars with 15-hole rails. Use a long pin through each red tail tab.",
             "Fest 15-hullsbjelkene på stolpene. Bruk en lang pinne gjennom hvert røde bakfeste.",
             "Соедините стойки балками на 15 отверстий. Длинные штифты проходят через красные задние крепления.",
             "Verbinde die Stützen mit 15-Loch-Balken. Führe je einen langen Stift durch die rote Hecklasche.",
             (-.8,.3,.35), tabs[:2] + uprights[:4])
fixed = step(low, [p(32526, 71, d*100, 80, -60, 'zXY') for d in sides] +
             [p(2780, 0, d*110, 0, z) for d in sides for z in (-60,-40)],
             "Put the fixed middle feet inside the rails. The short arms point back.",
             "Sett de faste midtføttene på innsiden. De korte armene peker bakover.",
             "Поставьте неподвижные средние ноги изнутри. Короткие плечи направлены назад.",
             "Befestige die starren Mittelfüße innen. Die kurzen Arme zeigen nach hinten.",
             front, frame[:2])
shafts = step(front, [p(3706, 0, d*90, 0, 0) for d in sides] +
              [p(4519, 71, d*120, 0, z) for d in sides for z in (-100,100)] +
              [p(3713, 71, d*100, 0, z, 'yzx') for d in sides for z in (-100,100)],
              "Slide the long axles into the motors. Capture the four short shafts with bushes on the inside.",
              "Skyv de lange akslene inn i motorene. Lås de fire korte akslene med bøssinger på innsiden.",
              "Вставьте длинные оси в моторы. Зафиксируйте четыре короткие оси втулками изнутри.",
              "Schiebe die langen Achsen in die Motoren. Sichere die vier kurzen Achsen innen mit Buchsen.",
              (-1, .24, -.25), frame[:2])
hub = step(side, [p(3649, 71, d*140, 0, 0, tilt('yzx',4.5)) for d in sides],
           "Turn each free centre shaft with its gear, half a tooth from vertical. Align the crosses and mesh both neighbours. Keep the end cranks in phase.",
           "Vri hver frie midtaksel sammen med tannhjulet en halv tann fra loddrett. Rett inn korsene og få inngrep på begge sider. Behold samme fase på endesveivene.",
           "Поверните каждую свободную среднюю ось вместе с шестернёй на ползуба от вертикали. Совместите кресты и зацепите обе соседние шестерни. Сохраните фазу крайних кривошипов.",
           "Drehe jede freie Mittelachse mit ihrem Zahnrad einen halben Zahn aus der Senkrechten. Richte die Kreuze aus und bringe beide Nachbarräder in Eingriff. Lass die äußeren Kurbeln gleichphasig.",
           rear, shafts[:2])
outer = step(front, [p(3649, 71, d*140, 0, e*100, 'yzx') for d in sides for e in sides] +
             [p(3749, 19, d*150, d*20, e*100, 'XyZ' if d>0 else 'xyz') for d in sides for e in sides],
             "Point the tan axle ends into the gears. From the nose, put both pivots on one side above their axles and both on the other side below.",
             "Vend de beige akselendene inn i tannhjulene. Sett fra snuten skal begge tappene på én side stå over akslene og begge på den andre siden under.",
             "Крестовые концы бежевых штифтов вставьте в шестерни. Если смотреть от носа, оба штифта с одной стороны находятся над осями, с другой стороны оба под осями.",
             "Stecke die beigen Kreuzenden in die Zahnräder. Von der Nase aus liegen beide Zapfen einer Seite über den Achsen, beide der anderen Seite darunter.",
             (-1, -.2, -.2), hub, [0,1,4,5])
links = step(rear, [p(41239, 71, d*160, d*20, 0, XZ) for d in sides],
             "Connect holes 2 and 12 to the pivots. The long links stay parallel to the white rails.",
             "Sett tappene i hull 2 og 12. Langbjelkene ligger parallelt med de hvite bjelkene.",
             "Соедините отверстия 2 и 12 со штифтами. Тяги параллельны белым балкам.",
             "Verbinde die Zapfen mit Loch 2 und 12. Die Koppeln bleiben parallel zu den weißen Balken.",
             side, outer)
for e, text in [(-1, ("Point the front elbows forward. Keep the pivots exposed.",
                      "Vend fremre vinkler fremover. Hold tappene synlige.",
                      "Передние уголки направьте вперёд. Оставьте оси шарниров видимыми.",
                      "Drehe die vorderen Winkel nach vorn. Lasse die Drehpunkte sichtbar.")),
                (1, ("Point the rear elbows back. Check the two moving feet on each side are level.",
                     "Vend bakre vinkler bakover. Sjekk at begge bevegelige føtter på hver side er i samme høyde.",
                     "Задние уголки направьте назад. Проверьте одинаковую высоту подвижных ног каждой стороны.",
                     "Drehe die hinteren Winkel nach hinten. Prüfe die gleiche Höhe beider beweglicher Füße je Seite."))]:
    step(front if e < 0 else rear,
         [p(32526, 15, d*180, d*20+80, e*80, 'zXY' if e > 0 else 'ZxY') for d in sides] +
         [p(2780, 0, d*170, d*20, e*z) for d in sides for z in (80,120)],
         *text, (-1,.35,e*.5), links)

build(__file__, "Six-foot gear crawler", "ev3-rbf contributors", source, steps,
      cover=(1, -.65, -.8), front=(.05, -.15, -1), back=(-.05, -.16, 1), underside=(.2, 1, -.28))
