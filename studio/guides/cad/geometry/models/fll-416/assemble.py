"""Offset-neck desert walker · independent EV3 design. See SOURCES.md before use."""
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


material = 416
source = "https://www.fllcasts.com/materials/416-camel-built-from-lego-ev3-mindstorms"

# The two motors lie head to tail. Each drives the train on its own face.
feet = [(d, e, 10*d*e, e*80 + 10*d*e) for d in sides for e in sides]
brick = step(low, [p(95646, 15, 0, 100, 0, 'xYZ')],
             "Invert the brick with A–D facing the nose.",
             "Snu klossen opp ned med A–D mot snuten.",
             "Переверните блок портами A–D к морде.",
             "Drehe den Stein um. A–D zeigen zur Schnauze.")
deck = step(front, [p(2780, 0, d*40, 10, e*120, 'yXz') for e in sides for d in sides] +
            [p(40490, 71, 0, 0, e*120, YX) for e in sides],
            "Use the middle hole in each group of three. Fit two cross rails.",
            "Bruk midthullet i hver treergruppe. Fest to tverrbjelker.",
            "Используйте среднее отверстие в каждой тройке. Установите две поперечины.",
            "Nutze das mittlere Loch jeder Dreiergruppe. Setze zwei Querträger auf.",
            (-.25, -1, -.35), brick)
blocks = step(rear, [p(6536, 71, d*80, -20, e*100, 'xzY' if e > 0 else 'xZy')
                     for d, e, _, _ in feet] +
              [p(2780, 0, d*80, -10, e*120, 'yXz') for d, e, _, _ in feet],
              "Aim the four axle holes across the body, inboard of the cross rails.",
              "Rett de fire akselhullene på tvers, innenfor tverrbjelkene.",
              "Направьте четыре осевых отверстия поперёк корпуса с внутренней стороны поперечин.",
              "Die vier Achslöcher liegen quer zum Körper, innen an den Querträgern.",
              side, deck[-2:])
posts = step(side, [p(32523, 4, d*100, -40, e*100, XY) for d, e, _, _ in feet] +
             [p(43093, 1, d*90, -20, e*100, 'XyZ' if d > 0 else 'xyz') for d,e,_,_ in feet],
             "Stand four short red beams outside the blocks. Put the cross ends inward.",
             "Reis fire korte røde bjelker utenfor festene. Vend kryssendene inn.",
             "Поставьте четыре красные балки снаружи. Крестовые концы направьте внутрь.",
             "Stelle vier kurze rote Balken außen an die Verbinder. Die Kreuzenden zeigen nach innen.",
             (-1, -.4, .2), blocks[:4])
motors = step(front, [p(95658, 15, d*60, -60, d*120, 'xyz' if d > 0 else 'XyZ') for d in sides],
              "Reverse one motor. Each red hub faces the socket end of the opposite motor.",
              "Snu den ene motoren. Hvert røde nav ligger ved kontakten på den andre motoren.",
              "Разверните один мотор. Каждая красная ступица находится у разъёма другого мотора.",
              "Drehe einen Motor um. Jede rote Nabe liegt neben der Buchse des anderen Motors.",
              (.1, -1, -.4))
rails = step(rear, [p(32278, 15, d*120, -60, 0, XZ) for d in sides] +
             [p(2780, 0, d*110, -60, e*100) for d,e,_,_ in feet] +
             [p(6558, 1, d*100, -60, -d*60) for d in sides],
             "Join the red posts with the long white rails. Use the long pins at the motor tabs.",
             "Forbind de røde stolpene med de lange hvite bjelkene. Bruk lange pinner ved motorfestene.",
             "Соедините красные стойки белыми балками. Длинные штифты ставьте у моторов.",
             "Verbinde die roten Stützen mit den langen weißen Balken. Setze die langen Stifte an den Motorlaschen ein.",
             (1, -.5, .3), posts[:4] + motors)
axles = step(side, [p(32073, 71, d*100, -60, d*120) for d in sides] +
             [p(32062, 4, d*130, -60, z) for d in sides for z in (-120,-40,40,120) if z != d*120],
             "Couple the two motor shafts first. Put three short shafts through each remaining set of bearings.",
             "Koble motorakslene først. Sett tre korte aksler i de andre lagrene på hver side.",
             "Сначала соедините валы моторов. Поставьте ещё по три короткие оси с каждой стороны.",
             "Kopple zuerst die Motorwellen. Setze je drei kurze Achsen in die übrigen Lager.",
             (-1, -.3, -.25), rails[:2] + motors)
wheels = step(front, [p('3648b', 72, d*140, -60, z, 'yzx')
                      for d in sides for z in (-120,-40,40,120)],
              "Set the four large gears per side four pitches apart. Align the offset holes within each pair.",
              "Sett fire store tannhjul på hver side med fire hulls avstand. Rett inn de forskjøvne hullene parvis.",
              "Установите по четыре больших шестерни с шагом в четыре модуля. Совместите смещённые отверстия каждой пары.",
              "Setze je vier große Zahnräder im Abstand von vier Lochrastern auf. Richte die versetzten Löcher paarweise aus.",
              (.95, -.2, .2), axles, [4,5,6,7])
step(rear, [p(32062, 4, d*130, -60, z) for d in sides for z in (-80, 0, 80)] +
     [p(10928, 72, d*140, -60, z, tilt('yzx', 22.5)) for d in sides for z in (-80, 0, 80)],
     "Fill all three gaps per side with eight-tooth idlers. Check tooth phase before fitting the links.",
     "Sett et åttetanns mellomhjul i hvert av de tre mellomrommene på hver side. Sjekk tannstillingen.",
     "В три промежутка с каждой стороны вставьте шестерни на восемь зубьев. Проверьте зацепление до установки тяг.",
     "Setze in jede der drei Lücken je Seite ein Zwischenrad mit acht Zähnen. Prüfe die Zahnstellung vor den Koppeln.",
     (-1, -.25, .3), wheels[:4], [0,1,2,6,7,8])
links = step(side, [p(32316, 71, d*160, h-60, z, XZ) for d,e,h,z in feet] +
             [p(3673, 71, d*150, h-60, z+k) for d,e,h,z in feet for k in (-40,40)],
             "Place the links outside the gears. Opposite corners have the same offset. Check both pin seats before adding legs.",
             "Legg forbindelsene utenpå tannhjulene. Motsatte hjørner har samme forskyvning. Sjekk begge tappene før bena monteres.",
             "Установите тяги снаружи шестерён. На диагонали смещения совпадают. Проверьте оба штифта перед установкой ног.",
             "Lege die Koppeln außen auf die Zahnräder. Diagonal gegenüber ist der Versatz gleich. Prüfe beide Stifte vor dem Anbau der Beine.",
             (1, -.24, -.25), wheels[4:], [2,3,8,9,10,11])
sockets = step(low, [p(32184, 0, d*180, h-60, z, 'yzx') for d,e,h,z in feet] +
               [p(2780, 0, d*170, h-60, z) for d,e,h,z in feet],
               "Pin each black cross block to the middle of a link with both axle holes vertical.",
               "Fest de svarte kryssklossene midt på hver forbindelse med begge akselhull loddrett.",
               "Закрепите чёрные соединители посередине тяг осевыми отверстиями по вертикали.",
               "Setze jeden schwarzen Kreuzverbinder mittig an eine Koppel. Beide Achslöcher stehen senkrecht.",
               front, links[:4])
rods = [(d*180, h-60, z+k) for d,e,h,z in feet for k in (-20,20)]
upper = step(rear, [p(32073, 71, x, y+30, z, 'yXz') for x,y,z in rods] +
             [p(3713, 71, x, y-20, z, 'xZy') for x,y,z in rods],
             "Slide two grey shafts down each leg. Leave one bush above each socket.",
             "Skyv to grå aksler ned i hvert ben. Sett én bøssing over hvert feste.",
             "Вставьте сверху по две серые оси в каждую ногу. Над каждым гнездом оставьте втулку.",
             "Schiebe pro Bein zwei graue Achsen nach unten. Über jedem Lager sitzt eine Buchse.",
             side, sockets[:4])
lower = step(front, [p('6538b', 4, x, y+80, z, 'xZy') for x,y,z in rods] +
             [p(3707, 0, x, y+160, z, 'yXz') for x,y,z in rods],
             "Align the red sleeves in pairs. Insert the longer black shafts from below.",
             "Rett inn de røde skjøtene parvis. Før de lange svarte akslene inn nedenfra.",
             "Выровняйте красные муфты попарно. Снизу вставьте длинные чёрные оси.",
             "Richte die roten Hülsen paarweise aus. Führe die längeren schwarzen Achsen von unten ein.",
             (-1, .2, -.5), upper[:4], [0,1,2,3,8,9,10,11])
step((-.8, .4, .35), [p(3713, 71, x, y+200, z, 'xZy') for x,y,z in rods],
     "Slide one bush onto each shaft. Leave 30 LDU (12 mm) below each bush for the rim and its retainer.",
     "Sett en bøssing på hver aksel. La 12 mm stå igjen under hver bøssing til felg og lås.",
     "Наденьте втулку на каждую ось. Под каждой втулкой оставьте 12 мм для обода и фиксатора.",
     "Schiebe auf jede Achse eine Buchse. Lasse darunter 12 mm für Felge und Sicherung frei.",
     low, lower[8:])
shoes = step(low, [p(56908, 71, d*180, h+160, z, 'xZy') for d,e,h,z in feet],
     "Set each bare rim flat. Line up two opposite spoke holes with the two shafts. Check the proposed retention separately.",
     "Legg hver felg flatt uten dekk. Rett to motsatte hull inn etter akslene. Sjekk låsingen separat.",
     "Положите ободы без шин плашмя. Совместите противоположные отверстия с осями. Отдельно проверьте фиксацию.",
     "Lege die Felgen ohne Reifen flach. Richte zwei gegenüberliegende Löcher an den Achsen aus. Prüfe die Sicherung gesondert.",
     (.2, 1, -.2), lower[8:])
step((-.3,1,.3), [p('32123a', 14, x, y+235, z, 'xZy') for x,y,z in rods],
     "Hold each rim against the grey bushes. Slide two yellow half bushes into the recess from below.",
     "Hold felgen mot de grå bøssingene. Fest to gule halvbøssinger fra undersiden.",
     "Прижмите каждый обод к серым втулкам. Снизу установите по две жёлтые полувтулки.",
     "Halte jede Felge an die grauen Buchsen. Setze von unten je zwei gelbe Halbbuchsen ein.",
     (.1,1,-.25), shoes)
neck = step(front, [p(32278, 15, -60+d*20, -120, -180, XZ) for d in sides] +
            [p(6558, 1, -60, -120, z) for z in (-80,-40)],
            "Place a white neck rail on each side of the high motor rib. Fit blue pins through holes 1 and 3 from the rear end of each rail. Leave the middle cross hole clear and keep both plugs accessible.",
            "Legg en hvit halsbjelke på hver side av den øvre motorribben. Sett blå pinner i hull 1 og 3 bakfra på begge bjelkene. La krysshullet mellom dem stå åpent. Hold begge kontaktene frie.",
            "Расположите белые балки шеи по обе стороны верхнего ребра мотора. Вставьте синие штифты в отверстия 1 и 3 от заднего края балок. Оставьте среднее крестовое отверстие пустым, а разъёмы доступными.",
            "Lege die weißen Halsträger beidseits der oberen Motorrippe an. Stecke blaue Stifte durch Loch 1 und 3 vom hinteren Ende beider Träger. Lass das mittlere Kreuzloch und beide Anschlüsse frei.",
            (-.75, -.6, -.3), motors)
cap = step(side, [p(32140, 4, -60+d*40, -180, -300, 'zxy') for d in sides] +
           [p(2780, 0, -60+d*30, -120, z) for d in sides for z in (-300,-280)],
           "Turn the two short red arms back along the neck. The uprights flank the head.",
           "Vend de to røde kortarmene bakover langs halsen. Stolpene står på hver side av hodet.",
           "Поверните короткие красные плечи назад вдоль шеи. Стойки находятся по бокам головы.",
           "Drehe beide kurzen roten Arme am Hals nach hinten. Die Stützen liegen seitlich am Kopf.",
           front, neck[:2])
step(front, [p(95648, 15, -60, -160, -320)] +
     [p(32140,4,-60+d*60,-220,-300,'ZXy') for d in sides] +
     [p(43093,1,-60+d*50,-180,-300,'XyZ' if d>0 else 'xyz') for d in sides] +
     [p(3713,71,-60+d*x,-160,z,'Zyx') for d in sides for x,z in ((20,-300),(20,-320),(40,-320))] +
     [p(3707,0,-60,-160,z) for z in (-320,-300)] +
     [p('4265c',14,-60+d*75,-160,z,'Zyx') for d in sides for z in (-320,-300)],
     "Pin the outer red brackets with their tips forward and the blue axle ends inward. Centre the button. Add two bushes on each side of the front hole and one each at the rear. Lock both 8L axles with half bushes.",
     "Fest de ytre røde vinklene med spissene frem og de blå akselendene inn. Sentrer knappen. Sett to bøssinger på hver side foran og én på hver side bak. Lås begge 8L-akslene med halve bøssinger.",
     "Закрепите наружные уголки концами вперёд, синие полуоси направьте внутрь. Расположите кнопку по центру. Спереди установите по две втулки с каждой стороны, сзади по одной. Обе оси 8L закрепите полувтулками.",
     "Befestige die äußeren Winkel mit Spitzen nach vorne und blauen Achsenden nach innen. Zentriere den Taster. Setze vorne je zwei und hinten je eine Buchse pro Seite ein. Sichere beide 8L-Achsen mit Halbbuchsen.",
     (.65, -.48, -.6), cap[:2])

build(__file__, "Offset-neck desert walker", "ev3-rbf contributors", source, steps,
      cover=(-1, -.37, -.83), front=(.05, -.15, -1), back=(-.05, -.16, 1), underside=(.2, 1, -.28))
