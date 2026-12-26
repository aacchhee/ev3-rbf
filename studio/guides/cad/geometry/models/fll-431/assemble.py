"""Snow scout · independent EV3 adaptation. See SOURCES.md before use."""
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


material = 431
source = "https://www.fllcasts.com/materials/431-polar-bear-lego-mindstorms-ev3-robot-that-looks-like-a-polar-bear"

# Wheel centres 180 LDU apart on a plane 70 LDU below the shafts.
runs = [(d, z) for d in sides for z in (0, 180)]
drive = step(front, [p(95658, 15, d*60, 0, 0, 'XyZ') for d in sides],
             "Face both red hubs forward. Allow room at the rear for leads B and C.",
             "Vend de røde navene fremover. Sett av plass bak til kablene B og C.",
             "Поверните красные ступицы вперёд. Сзади оставьте место для кабелей B и C.",
             "Richte die roten Naben nach vorne. Lasse hinten Platz für die Kabel B und C.")
bearings = step(rear, [p(32523, 0, d*100, 0, 160, XZ) for d in sides] +
                [p(43093, 1, d*90, 0, 160, 'XyZ' if d>0 else 'xyz') for d in sides],
                "Place the three-hole bearings against the motor tabs. Keep the rear holes open.",
                "Legg trehullslagrene mot motorfestene. La de bakre hullene stå åpne.",
                "Приложите балки на три отверстия к моторам. Оставьте задние отверстия открытыми.",
                "Setze die Dreilochlager an die Motorlaschen. Die hinteren Löcher bleiben frei.",
                (-1,.3,.4), drive)
rails = step(side, [p(32278, 15, d*120, 0, 40, XZ) for d in sides] +
             [p(6558, 1, d*100, 0, 140) for d in sides],
             "Align the long rails with the hubs. Insert the two long pins from outside at the third hole from the rear.",
             "Rett inn langbjelkene etter navene. Sett de lange pinnene utenfra i tredje hull bakfra.",
             "Совместите длинные балки со ступицами. Вставьте длинные штифты снаружи в третье отверстие от заднего края.",
             "Richte die Längsträger an den Naben aus. Stecke die langen Stifte von außen ins dritte Loch von hinten.",
             rear, bearings[:2])
shafts = step(low, [p(3707, 0, d*110, 0, 0) for d in sides] +
              [p(3706, 0, d*130, 0, 180) for d in sides] +
              [p('32123a', 14, d*135, 0, z, 'yzx') for d,z in runs],
              "Run the long shafts into the red hubs. The two short rear axles turn independently. Fit four inner bushes.",
              "Før de lange akslene inn i de røde navene. De korte bakakslene dreier hver for seg. Monter fire indre bøssinger.",
              "Вставьте длинные оси в красные ступицы. Короткие задние оси вращаются раздельно. Наденьте четыре внутренние втулки.",
              "Schiebe die langen Achsen in die roten Naben. Die kurzen Hinterachsen drehen unabhängig. Setze vier innere Buchsen ein.",
              front, rails[:2])
rims = step(rear, [p(56908, 71, d*170, 0, z, 'yzx' if d>0 else 'yZX') for d,z in runs] +
            [p('32123a', 14, d*180, 0, z, 'yzx') for d,z in runs],
            "Set each recessed face outward. Push an outer bush to the end of each axle.",
            "Vend fordypningene utover. Skyv en ytre bøssing til enden av hver aksel.",
            "Углубления ободов направьте наружу. На концы осей наденьте наружные втулки.",
            "Die Vertiefungen zeigen nach außen. Schiebe außen je eine Buchse auf das Achsende.",
            side, shafts, [2,3,6,7])
step(front, [p(41897, 0, d*170, 0, z, 'yzx') for d,z in runs],
     "Seat four tyres in their grooves. Check that all four treads meet one level surface.",
     "Legg fire dekk i sporene. Kontroller at alle fire berører et plant underlag.",
     "Посадите четыре шины в канавки. Все четыре протектора должны касаться одной плоскости.",
     "Lege vier Reifen in die Rillen. Prüfe alle vier Laufflächen auf einer ebenen Fläche.",
     low, rims[:4])
legs = step(rear, [p(32525, 71, d*100, -100, z, XY) for d in sides for z in (-80,80)] +
            [p(2780, 0, d*110, 0, z) for d in sides for z in (-80,80)],
            "Set two uprights inside each side rail. Keep them clear of the tyres.",
            "Reis to stolper innenfor hver sidebjelke. La det være klaring til dekkene.",
            "Поставьте изнутри по две стойки. Оставьте зазор до шин.",
            "Stelle je zwei Stützen innen an die Seitenträger. Halte Abstand zu den Reifen.",
            (1,-.4,.3), rails[:2])
body = step(front, [p(95646, 15, 0, -200, 0)] +
            [p(2780, 0, d*90, y, z) for d in sides for y in (-200,-160) for z in (-80,80)],
            "Set the screen up and ports 1–4 forward. Pin holes 1 and 3 at the top of each upright. Leave the middle holes open.",
            "Vend skjermen opp og portene 1–4 frem. Fest hull 1 og 3 øverst på hver stolpe. La midthullene stå åpne.",
            "Экран смотрит вверх, порты 1–4 вперёд. Закрепите стойки через отверстия 1 и 3 сверху. Оставьте средние отверстия открытыми.",
            "Display nach oben und Anschlüsse 1–4 nach vorne. Verstifte Loch 1 und 3 von oben an jeder Stütze. Lass die mittleren Löcher frei.",
            (-1,-.5,.2), legs[:4])
beams = step(side, [p(32278, 15, d*120, -180, -60, XZ) for d in sides] +
             [p(32316, 71, d*120, -180, -260, XZ) for d in sides] +
             [p(32524, 71, d*140, -180, -200, XZ) for d in sides] +
             [p(2780,0,d*130,-180,z) for d in sides for z in (-160,-200,-220,-260)] +
             [p(6558,1,d*100,-180,z) for d in sides for z in (-80,80)],
             "Join a 15L rail end to end with a 5L on each side. Place a 7L on the outside with black pins in holes 2, 4, 5 and 7 from the back. Save the blue pins for step 14.",
             "Legg 15L og 5L ende mot ende på hver side. Fest en 7L utenpå med svarte pinner i hull 2, 4, 5 og 7 bakfra. Spar de blå pinnene til trinn 14.",
             "Соедините встык балки 15L и 5L с каждой стороны. Снаружи установите планку 7L с чёрными штифтами в отверстиях 2, 4, 5 и 7 сзади. Синие штифты оставьте до шага 14.",
             "Lege je einen 15L- und 5L-Träger hintereinander. Verbinde sie außen mit einer 7L-Strebe. Schwarze Stifte in Loch 2, 4, 5 und 7 von hinten. Bewahre die blauen Stifte für Schritt 14 auf.",
             (-.9,.35,-.2), legs[:4])

# Mount the complete face four pitches forward of the short mock-up and
# one pitch higher to keep the inverted switch and its lead off the ground.
def muzzle(pid, color, x, y, z, axis="xyz"):
    return p(pid, color, x, y-20, z-80, axis)


crown = step(low, [muzzle(32525, 71, 0, -140, z, YX) for z in (-140,-220)] +
             [muzzle(6536, 71, d*x, -160, z, 'xzY' if z==-160 else 'xZy')
              for d in sides for x in (60,100) for z in (-160,-200)] +
             [muzzle(2780, 0, d*x, -150, z, 'yXz') for d in sides for x in (60,100) for z in (-140,-220)],
             "Place the two crossbars below the muzzle. Put the black pins in the bars. Prepare eight loose blocks with their crosses facing sideways. Keep all blocks off the bars until step 14.",
             "Legg tverrbjelkene under snuten. Sett svarte pinner i bjelkene. Legg åtte løse klosser med krysshullene på tvers. Vent med å feste klossene til trinn 14.",
             "Положите перекладины под рамой и вставьте в них чёрные штифты. Подготовьте восемь блоков крестами в стороны. Не соединяйте их с перекладинами до шага 14.",
             "Lege beide Querträger unter die Schnauze. Setze die schwarzen Stifte in die Träger. Richte die acht losen Verbinder mit den Kreuzen seitwärts aus. Setze sie erst in Schritt 14 auf die Träger.",
             (.3,-1,-.5))
cheeks = step(front, [muzzle(43093, 1, d*110, -160, z, 'XyZ' if d>0 else 'xyz')
                       for d in sides for z in (-160,-200)] +
              [muzzle(32526, 4, d*40, -80, -160, 'ZxY') for d in sides] +
              [muzzle(43093, 1, d*50, -160, z, 'xyz' if d>0 else 'XyZ')
               for d in sides for z in (-160,-200)],
              "Pin the four loose inner blocks to the red angles, long arms down. Fit the four outer blocks with the round pin ends pointing out. Leave the shoulders and crossbars separate.",
              "Fest de fire indre klossene til de røde vinklene med lange armer ned. Sett pinner i de fire ytre klossene med de runde endene ut. La skuldre og tverrbjelker ligge løse.",
              "Прикрепите четыре внутренних блока к красным уголкам длинными плечами вниз. Вставьте штифты в четыре наружных блока круглыми концами наружу. Оставьте плечи и перекладины отдельно.",
              "Verbinde die vier inneren Verbinder mit den roten Winkeln, lange Schenkel nach unten. Stecke die Stifte mit den runden Enden nach außen in die äußeren Verbinder. Lass Schultern und Querträger lose.",
              side, crown[:10])
spine = step(low, [muzzle(40490, 71, d*20, -80, -160, XY) for d in sides] +
             [muzzle(2780,0,d*30,y,-160) for d in sides for y in (-140,-100)],
             "Pin each 9L nose support inside its red angle at holes 2 and 4 from the top. Keep both halves apart for the sensors.",
             "Fest hver 9L-støtte innenfor den røde vinkelen i hull 2 og 4 ovenfra. Hold halvdelene atskilt for sensorene.",
             "Крепите стойки 9L изнутри к красным уголкам в отверстиях 2 и 4 сверху. Оставьте место между половинками для датчиков.",
             "Befestige jede 9L-Stütze innen am roten Winkel in Loch 2 und 4 von oben. Halte beide Hälften für die Sensoren getrennt.",
             rear, cheeks[4:6])
step(front, [muzzle(95648, 15, 0, 0, -160, 'XYz')] +
     [muzzle(32140,4,d*40,-60,-160,'zxy') for d in sides] +
     [muzzle(2780,0,d*30,y,-160) for d in sides for y in (-40,-20)] +
     [muzzle(3713,71,d*20,0,-140,'Zyx') for d in sides] +
     [muzzle(3706,0,0,0,z) for z in (-160,-140)] +
     [muzzle('4265c',14,d*55,0,z,'Zyx') for d in sides for z in (-160,-140)],
     "Pin the small angles at holes 2 and 3 from below with tips back. Keep the button and both 6L axles loose until the eyes are pinned in step 14. The button faces forward with its housing below the axles. Place a bush on each side of its rear hole.",
     "Fest de små vinklene i hull 2 og 3 nedenfra med spissene bak. Hold knappen og 6L-akslene løse til øynene er festet i trinn 14. Knappen vender frem med huset under akslene. Bruk en bøssing på hver side av bakre hull.",
     "Закрепите малые уголки в отверстиях 2 и 3 снизу концами назад. Отложите кнопку и обе оси 6L, пока не закрепите глаза на шаге 14. Кнопка направлена вперёд, корпус под осями. По сторонам заднего отверстия поставьте втулки.",
     "Befestige die kleinen Winkel in Loch 2 und 3 von unten, Spitzen nach hinten. Lass Taster und 6L-Achsen lose, bis in Schritt 14 die Augen befestigt sind. Der Taster zeigt nach vorne, das Gehäuse liegt unter den Achsen. Setze Buchsen beidseits des hinteren Lochs ein.",
     (1,.5,-.5), spine[:2])
step((-.8,-.45,-1), [muzzle(95652,15,0,-160,-180),muzzle(6558,1,0,-160,-160)] +
     [muzzle(3713,71,d*20,-160,-180,'Zyx') for d in sides] +
     [muzzle(3706,0,0,-160,-180)] +
     [muzzle('4265c',14,d*55,-160,-180,'Zyx') for d in sides],
     "Centre the blue pin in the rear eye hole. Press the supports onto it. Fit bushes beside the eye cross. Fit the button and secure all three axles with half bushes. Raise the bars onto the blocks. Slide both shoulders over the muzzle and post pins together. Connect button to 1 and eyes to 4.",
     "Sentrer den blå pinnen i bakre øyehull. Press støttene på pinnen. Sett bøssinger ved krysset. Monter knappen og lås alle tre aksler med halve bøssinger. Press bjelkene opp på klossene. Skyv skuldrene over pinnene i snute og stolper samtidig. Knapp til 1, øyne til 4.",
     "Вставьте синий штифт в заднее отверстие глаз и наденьте стойки. Поставьте втулки у креста. Установите кнопку и закрепите все три оси полувтулками. Прижмите перекладины снизу к блокам. Надвиньте плечи одновременно на штифты рамы и стоек. Кнопка в порт 1, глаза в 4.",
     "Zentriere den blauen Stift im hinteren Augenloch und drücke die Stützen darauf. Setze Buchsen ans Kreuz. Baue den Taster ein und sichere alle drei Achsen mit Halbbuchsen. Drücke die Querträger von unten auf die Verbinder. Schiebe die Schultern gleichzeitig auf Schnauzen- und Stützenstifte. Taster an 1, Augen an 4.",
     rear, spine[:2])

build(__file__, "Snow scout · 431", "ev3-rbf contributors", source, steps,
      cover=(-.83, -.55, -1), front=(.05, -.15, -1), back=(-.05, -.16, 1), underside=(.2, 1, -.28))
