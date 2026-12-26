"""Open Axle · original classroom variant. Static, untested."""
from math import cos, sin, radians, sqrt, pi, atan2, degrees
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import basis, tilt
from fieldguide import build

source = "https://www.fllcasts.com/materials/383-dwell-lego-mindstorms-ev3-car-with-a-medium-motor"
steps = []
sides = (-1, 1)


def p(pid, colour, x, y, z, axis="xyz"):
    m = basis(axis) if isinstance(axis, str) else axis
    a, b, c, d, e, f, g, h, i = m
    assert abs(a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) - 1) < 1e-7, (pid, axis)
    return (pid, colour, x, y, z, m)


def add(parts, text, eye=(1, -.5, .8), focus=None, detail=None):
    n = sum(len(s["parts"]) for s in steps)
    row = dict(eye=eye, parts=parts, text=text.split("|"),
               source="FLLCasts 383 · inspiration · independent variant")
    if focus is not None:
        row.update(focus=list(focus) + list(range(n, n+len(parts))), detail_eye=detail or eye)
    steps.append(row)
    return list(range(n, n+len(parts)))


def phase(axis, about, angle):
    # Keep the cross shaft and its bush indexed to the tooth phase.
    c, s = cos(radians(angle)), sin(radians(angle))
    rotation = ((c, -s, 0, s, c, 0, 0, 0, 1) if about == "z" else
                (c, 0, s, 0, 1, 0, -s, 0, c))
    base = basis(axis)
    return tuple(sum(rotation[3*i+k]*base[3*k+j] for k in range(3))
                 for i in range(3) for j in range(3))


pinion_phase = 9
planet_phase = 15

diff = add([p(62821, 72, 0, 0, 0, "Zyx")],
    "Set the differential crown on the right.|Legg kronhjulet til høyre.|Расположите венец справа.|Lege das Tellerrad nach rechts.")
gears = add([p(6589, 19, -17, 0, 0, "Zyx"), p(6589, 19, 0, -17, 0, phase("xZy", "y", planet_phase)), p(6589, 19, 17, 0, 0, "zyX")],
    "Place the planet on the upper stud. Turn it until both side gears mesh, teeth inward."
    "|Sett planethjulet på øvre tapp. Drei det til begge sidehjulene griper inn, med tennene innover."
    "|Наденьте сателлит на верхний штифт. Поверните его до зацепления с обеими боковыми шестернями. Их зубья обращены внутрь."
    "|Setze das Ausgleichsrad auf den oberen Zapfen. Drehe es, bis beide Seitenräder mit den Zähnen nach innen eingreifen.", (.2, -1, -.45), [], (-.25, 1, .5))
frame = add([p(64179, 71, 0, 0, 0), p(32269, 0, 0, 0, 40, phase("xyz", "z", pinion_phase))],
    "Seat the case inside a 5 × 7 frame. Turn the 20-tooth pinion at the short end until its teeth enter the gaps in the crown."
    "|Sett huset i en 5 × 7-ramme. Drei 20-tannshjulet ved kortsiden til tennene går inn mellom tennene på kronhjulet."
    "|Поместите корпус в рамку 5 × 7. Поверните шестерню на 20 зубьев у короткой стороны до зацепления с венцом."
    "|Lege das Gehäuse in einen 5 × 7-Rahmen. Drehe das 20er-Ritzel am kurzen Ende, bis die Zähne in die Lücken des Tellerrads greifen.", (.3, -1, .4), diff + gears)
drive = add([p(3705, 0, 0, 0, 70, phase("zxy", "z", pinion_phase)),
             p(3713, 71, 0, 0, 80, phase("xyz", "z", pinion_phase))],
    "Feed a 4L axle through the end wall into the pinion. Add a bush outside."
    "|Før en 4L-aksel gjennom endeveggen inn i drivhjulet. Sett en bøssing utenpå."
    "|Вставьте ось 4L через торец в ведущую шестерню. Добавьте втулку снаружи."
    "|Stecke eine 4L-Achse durch die Stirnseite ins Ritzel. Setze außen eine Buchse auf.", (-.65, -.5, 1), frame)
motor = add([p(99455, 15, 0, 0, 90)],
    "Slide the drive motor onto the axle. Turn the output hub to fit. The cable socket faces the steering end."
    "|Skyv drivmotoren på akselen med kontakten mot styreenden. Drei navet så det passer."
    "|Наденьте приводной мотор на ось разъёмом к рулевому узлу. Подгоните поворот ступицы."
    "|Schiebe den Antriebsmotor auf die Achse. Drehe die Nabe passend. Die Kabelbuchse zeigt zur Lenkung.", (1, -.4, -.6), drive)
lock = add([p(2780, 0, d*30, y, 100) for d in sides for y in (-20, 20)],
    "Fit two black pins to each side of the motor nose."
    "|Sett to svarte pinner på hver side av motorfronten."
    "|Вставьте по два чёрных штифта по бокам головки мотора."
    "|Setze beidseits der Motorspitze zwei schwarze Stifte ein.", (1, -.3, -.6), motor, (-1, .5, -.6))
collars = add([p(32523, 4, d*40, 0, 100, "zxy") for d in sides],
    "Fit both red beams vertically. Keep the middle holes clear."
    "|Sett de røde bjelkene loddrett. La midthullene stå åpne."
    "|Поставьте красные балки вертикально. Оставьте средние отверстия открытыми."
    "|Stecke die roten Balken senkrecht auf. Halte die mittleren Löcher frei.", (-1, -.6, -.4), lock, (1, .3, -.6))
pins = add([p(2780, 0, d*50, 0, z) for d in sides for z in (-40, 40, 100)],
    "Place two pins in each frame side and one in each red beam."
    "|Sett to pinner i hver rammeside og én i hver røde bjelke."
    "|Вставьте по два штифта в стенки рамки и по одному в красные балки."
    "|Setze zwei Stifte in jede Rahmenseite und einen in jeden roten Balken.", (1, .8, -.4), frame + collars, (-1, -.6, -.4))
posts = add([p(2780, 0, d*50, 0, z) for d in sides for z in (80, 180)] +
            [p(32523, 1, d*40, -20, 80, "zxy") for d in sides] +
            [p(32526, 15, d*40, -40, 100, "yXz") for d in sides],
    "Work off the chassis. Push one black pin through the bottom of each blue post and each white L beam. Leave one hole length outward."
    "|Arbeid ved siden av understellet. Sett en svart pinne nederst i hver blå stolpe og hver hvite L-bjelke. La én hulllengde stikke ut."
    "|Работайте отдельно от шасси. Вставьте чёрный штифт снизу в каждую синюю стойку и каждый белый угольник. Снаружи оставьте длину одного отверстия."
    "|Arbeite neben dem Fahrgestell. Stecke je einen schwarzen Stift unten in jede blaue Stütze und jeden weißen Winkel. Lasse außen eine Lochlänge frei.", (1, -.9, -.35), [], (-1, -.65, .6))
rails = add([p(41239, 71, d*60, 0, 80, "Yxz") for d in sides],
    "On each loose 13L rail fit the blue post inside hole 7 and the white leg inside hole 12, arm pointing back. Press the units onto pins 1, 5 and 8."
    "|På hver løs 13L-bjelke setter du blå stolpe innenfor hull 7 og hvit vinkel innenfor hull 12, armen bakover. Trykk enhetene på pinnene i hull 1, 5 og 8."
    "|На каждой отдельной балке 13L закрепите изнутри синюю стойку в отверстии 7, белый уголок в 12 длинным плечом назад. Наденьте сборки на штифты в отверстиях 1, 5 и 8."
    "|Stecke an jeden losen 13L-Träger innen die blaue Stütze an Loch 7 und den weißen Winkel an Loch 12. Der Arm zeigt nach hinten. Drücke beide Baugruppen über Loch 1, 5 und 8 auf.", (-1, -.5, -.4), pins + posts, (1, -.7, -.6))
shafts = add([p(3707, 0, d*90, 0, 0) for d in sides],
    "Pass each 8L half-shaft through its two bearings into its own side gear. Keep the centre clear."
    "|Før hver 8L-halvaksel gjennom begge lagrene inn i sitt sidehjul. Hold midten fri."
    "|Пропустите каждую полуось 8L через две опоры в свою шестерню. Середина остаётся свободной."
    "|Führe jede 8L-Halbachse durch beide Lager in ihr Seitenrad. Lass die Mitte frei.", (.7, -1, -.4), frame + diff + gears, (.2, 1, -.4))
rear = add([p(3713, 71, d*x, 0, 0, "Zyx") for d in sides for x in (80, 100)],
    "Fit two spacers per shaft. Check the crown can turn between the frame walls."
    "|Sett to avstandsbøssinger på hver aksel. Kontroller at kronhjulet kan dreie i rammen."
    "|Наденьте по две втулки на ось. Проверьте ход венца внутри рамки."
    "|Setze zwei Abstandsbuchsen je Achse auf. Prüfe die Drehfreiheit des Tellerrads im Rahmen.", (1, -.5, .6), shafts + rails)
eyes = add([part for d in sides for part in (
    p(6536, 71, d*60, -40, -20, "xZy"), p(32062, 4, d*70, -40, -20),
    p(6558, 1, d*60, -40, 80, "xyz" if d>0 else "XyZ"), p(6536, 71, d*60, -40, 180, "xzY"),
    p(4519, 71, d*60, -40, 180), p(32523, 1, d*60, -40, 140, "Yxz"),
    p(6558, 1, d*60, -40, 120, "xyz" if d>0 else "XyZ"), p(6558, 1, d*60, -40, 160, "xyz" if d>0 else "XyZ"))],
    "Pin a blue spacer to holes 2 and 4 of each long arm. Use short ends in the posts and grey axles at the elbows. Face the eyes apart."
    "|Fest blå avstandsstykker i hull 2 og 4 på de lange armene. Bruk kortenden i stolpene og grå aksler i hjørnene. Vend øynene fra hverandre."
    "|Закрепите синие проставки в отверстиях 2 и 4 длинных плеч. В стойки вставьте короткие концы штифтов, в углы серые оси. Разверните проушины в разные стороны."
    "|Stecke blaue Abstandhalter an Loch 2 und 4 der langen Schenkel. Stecke kurze Stiftenden in die Stützen und graue Achsen in die Winkel. Richte die Ösen voneinander weg.", (.6, -.9, .55), posts, (-.65, -.6, .5))
upper = add([p(32278, 15, d*80, -40, 100, "Yxz") for d in sides],
    "Fit the white 15L rails to five points per side. Both pins through each spacer keep the deck square. Two holes project at the front."
    "|Fest de hvite 15L-bjelkene i fem punkter på hver side. Begge pinnene i hvert avstandsstykke holder dekket rett. To hull stikker frem."
    "|Наденьте белые балки 15L на пять креплений с каждой стороны. Два штифта через каждую проставку не дадут раме перекоситься. Впереди выступают два отверстия."
    "|Stecke die weißen 15L-Träger auf je fünf Verbinder. Beide Stifte in jedem Abstandhalter halten den Aufbau rechtwinklig. Vorn stehen zwei Löcher vor.", (1, -.5, .5), eyes, (-1, -.6, .5))
reach = add([p(2780, 0, d*70, -40, z) for d in sides for z in (220, 240)] +
            [p(40490, 71, d*60, -40, 300, "Yxz") for d in sides] +
            [p(32526, 71, d*40, -40, 280, "Yxz") for d in sides] +
            [p(2780, 0, d*50, -40, z) for d in sides for z in (280, 320)],
    "Overlap the 9L rails by two holes. Pin a grey L beam inside each at holes 4 and 6 counting from the rear. Turn the short legs up."
    "|La 9L-bjelkene overlappe med to hull. Fest en grå L-bjelke innenfor hver i hull 4 og 6 bakfra. Vend kortarmene opp."
    "|Наложите балки 9L с перекрытием в два отверстия. В отверстия 4 и 6 от заднего края каждой закрепите изнутри серый угольник коротким плечом вверх."
    "|Lasse die 9L-Träger zwei Löcher überlappen. Befestige innen je einen grauen Winkel an Loch 4 und 6 von hinten. Die kurzen Schenkel zeigen nach oben.", (.6, .7, 1), upper, (-1, -.55, 1))
bridge = add([part for d in sides for part in (p(6536, 71, d*80, -40, 360, "xzY"),
              p(32062, 4, d*70, -40, 360))] +
             [p(2780, 0, d*80, -50, 380, "yXz") for d in sides] +
             [p(40490, 71, 0, -60, 380, "Zyx")],
    "Fit red axles in the next-to-last holes. Pin the 9L crossbar above them."
    "|Sett røde aksler i nest siste hull. Fest en 9L-tverrbjelke oppå."
    "|Поставьте красные оси в предпоследние отверстия. Закрепите сверху поперечину 9L."
    "|Setze rote Achsen in die vorletzten Löcher. Befestige den 9L-Querträger darüber.", (.4, -.7, 1), reach, (-.7, .7, 1))
steer = add([p(2780, 0, x, -70, 380, "yXz") for x in (-20, 20)] +
            [p(32073, 71, 0, -40, 380, "yXz"), p(3713, 71, 0, -40, 380, "zxy")],
    "Centre the 5L steering shaft in the bar. Add a bush underneath and a pin on either side above."
    "|Sentrer 5L-styreakselen i bjelken. Sett en bøssing under og pinner på hver side over."
    "|Отцентрируйте рулевую ось 5L в поперечине. Снизу поставьте втулку, сверху два штифта."
    "|Zentriere die 5L-Lenkachse im Träger. Setze unten eine Buchse und oben zwei Stifte ein.", (-.7, -.5, 1), bridge, (1, .6, 1))
add([p(99455, 15, 0, -70, 380, "xzY")] +
    [p(32054, 4, d*40, -80, 360, "xyz" if d<0 else "XyZ") for d in sides],
    "Lower the motor onto the shaft and pins with the socket up. From outside, press a red stop pin through each grey arm into the motor side. Leave the collars outside."
    "|Senk motoren på akselen og pinnene med kontakten opp. Trykk en rød stoppepinne utenfra gjennom hver grå arm og inn i motoren. La kragene stå utenfor."
    "|Опустите мотор разъёмом вверх на ось и штифты. Снаружи вставьте красные штифты через серые угольники в боковые отверстия мотора. Упоры оставьте снаружи."
    "|Setze den Motor mit der Buchse nach oben auf Achse und Stifte. Drücke von außen rote Anschlagstifte durch die grauen Winkel in die Motorseiten. Der Bund bleibt außen.", (1, -.3, 1), steer + bridge + reach, (-1, -.35, .4))
yoke = add([p(6536, 71, 0, y, 380, "yzx") for y in (-20, 0)] +
           [p(6558, 1, 0, y, 400) for y in (-20, 0)],
    "Stack the two cross blocks below the bush. Point the round holes forward and insert long pins."
    "|Stable to kryssklosser under bøssingen. Vend rundhullene frem og sett i lange pinner."
    "|Поставьте два блока под втулкой. Разверните круглые отверстия вперёд и вставьте длинные штифты."
    "|Stecke beide Kreuzblöcke unter die Buchse. Richte die Rundlöcher nach vorn und setze lange Stifte ein.", (1, .45, .7), steer)
fork = add([p(32526, 15, d*20, 0, 320, "Yxz") for d in sides],
    "Fit white L beams on both sides with their long arms pointing back."
    "|Sett hvite L-bjelker på hver side med langsidene bakover."
    "|Установите белые угольники длинными плечами назад."
    "|Setze weiße L-Balken beidseits mit den langen Armen nach hinten auf.", (-1, .5, .6), yoke, (1, .6, .4))
bearing = add([p(2780, 0, d*30, 0, z) for d in sides for z in (320, 380)] +
              [p(32316, 71, d*40, 0, 360, "Yxz") for d in sides],
    "Pin a 5L beam outside each arm at holes 1 and 4 counting from the rear."
    "|Fest en 5L-bjelke utenpå hver arm i hull 1 og 4 bakfra."
    "|Закрепите снаружи балки 5L через отверстия 1 и 4 сзади."
    "|Stecke außen je einen 5L-Balken in Loch 1 und 4 von hinten fest.", (1, .6, .7), fork, (-1, .4, .6))
free = add([p(60485, 71, d*90, 0, 340) for d in sides] +
           [p(32123, 14, d*5, 0, 340, "Zyx") for d in sides] +
           [p(3713, 71, d*x, 0, 340, "Zyx") for d in sides for x in (60, 80, 100, 120)],
    "Hold two half bushes between the arms. Feed a separate 9L axle into each from hole 2. Add four outer bushes. Leave running clearance."
    "|Hold to halve bøssinger mellom armene. Før inn hver sin 9L-aksel fra hull 2. Sett fire bøssinger utenpå med litt klaring."
    "|Зажмите две полувтулки между рычагами. Вставьте отдельные оси 9L через отверстия 2. Снаружи наденьте по четыре втулки с зазором."
    "|Halte zwei halbe Buchsen zwischen die Arme. Schiebe getrennte 9L-Achsen durch Loch 2 hinein. Stecke außen je vier Buchsen mit Spiel auf.", (.5, 1, .7), bearing + fork)
for z, group in ((0, rear), (340, free)):
    wheels = add([p(pid, col, d*(150 if z else 130), 0, z, "Zyx" if d > 0 else "zyX")
                  for d in sides for pid, col in ((56908, 71), (41897, 0))],
        "Fit the tyres and slide both wheels on with the deep recess outward."
        "|Sett på dekkene og skyv begge hjulene inn med fordypningen ut."
        "|Наденьте шины. Установите оба колеса углублением наружу."
        "|Ziehe die Reifen auf. Schiebe beide Räder mit der Vertiefung nach außen auf.",
        (1, -.6, 1 if z else -1), group, (-1, .55, .5))
    add([p(32123 if z else 3713, 14 if z else 71, d*(175 if z else 160), 0, z, "Zyx") for d in sides],
        ("Fit yellow half bushes on the two front shafts. Check that each front wheel turns freely."
         "|Sett gule halvbøssinger på forakslene. Kontroller at hvert forhjul går fritt."
         "|Поставьте жёлтые полувтулки на передние полуоси. Проверьте свободное вращение каждого колеса."
         "|Setze gelbe halbe Buchsen auf beide Vorderachsen. Prüfe den freien Lauf jedes Vorderrads."
         if z else "Fit a full bush to each rear shaft. Check the differential turns without binding."
         "|Sett en hel bøssing på hver bakaksel. Kontroller at differensialen går lett."
         "|Поставьте по целой втулке на задние полуоси. Проверьте, не заедает ли дифференциал."
         "|Setze je eine ganze Buchse auf beide Hinterachsen. Prüfe, ob das Differenzial frei läuft."),
        (1, -.5, 1 if z else -1), wheels[2:], (-1, -.5, 1 if z else -1))
deck = add([p(32524, 71, 0, -60, z, "Zyx") for z in (-40, 200)] +
           [p(6558, 1, d*60, -60, z, "yXz") for d in sides for z in (-40, 200)],
    "Bridge the eye pairs above the drive motor. Leave four blue ends upward."
    "|Forbind øyene over drivmotoren. La fire blå ender peke opp."
    "|Положите перемычки на проушины над приводом. Оставьте четыре синих конца сверху."
    "|Verbinde die Ösenpaare über dem Antrieb. Lass vier blaue Enden nach oben zeigen.", (.5, -1, .3), eyes)
add([p(95646, 15, 0, -160, 80)],
    "Lower the controller after checking cable access. Leave the front axle straight. Steering stops remain untested."
    "|Kontroller kabeltilgangen og senk klossen. Still forakselen rett. Styreutslaget er ikke testet fysisk."
    "|Проверьте доступ к кабелям и опустите блок. Выставьте переднюю ось прямо. Пределы поворота физически не проверены."
    "|Prüfe den Kabelzugang und senke den Stein ab. Stelle die Vorderachse gerade. Lenkanschläge sind ungeprüft.",
    (1, -.65, 1), deck, (-1, .6, .6))

build(__file__, "Open Axle · 383 · Original variant", "ev3-rbf contributors, inspired by FLLCasts 383", source, steps)

