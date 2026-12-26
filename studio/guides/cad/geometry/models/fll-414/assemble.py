"""Led. The rear sockets face +Z. Tilt both skids onto the tyre plane."""
from math import acos, atan2, hypot, degrees, cos, sin
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import tilt
from fieldguide import build

source = "https://www.fllcasts.com/materials/414-led-simple-lego-mindstorms-ev3-line-following-robot"
pitch = acos(61 / hypot(80, 180)) - atan2(180, 80)
c, s = cos(pitch), sin(pitch)
assert abs(80*c - 180*s + 9 - 70) < 1e-7
assert 8 < 70 - (50*c + 109*s) < 10
steps = []
sides = (-1, 1)


def p(pid, colour, x, y, z, axis='xyz'):
    return (pid, colour, x, c*y - s*z, s*y + c*z, tilt(axis, degrees(pitch)))


def add(eye, parts, en, nb, ru, de, focus=None, angle=None):
    n = sum(len(st['parts']) for st in steps)
    row = dict(eye=eye, parts=parts, text=[en, nb, ru, de],
               source="Led · " + ("sensor description" if len(steps) < 2 else "public rear view") +
                      " · proposed sequence")
    if focus is not None:
        row.update(focus=focus + list(range(n, n+len(parts))), detail_eye=angle or eye)
    steps.append(row)


add([1, -.45, -.65], [p(95650, 15, 0, -20, -40, 'xzY')] +
    [p(32526, 15, d*20, 20, -40, 'zXY') for d in sides],
    "Aim the lens down and socket up. Flank the narrow rib with white L beams. Align their third holes from the elbow with the cross. Both short legs point back.",
    "Rett linsen ned og kontakten opp. Sett hvite L-bjelker rundt ribben. Legg hull 3 fra vinkelen over krysset. Begge korte armer peker bakover.",
    "Направьте линзу вниз, разъём вверх. Поставьте белые уголки по бокам ребра. Совместите третьи от угла отверстия с крестом. Короткие плечи смотрят назад.",
    "Linse nach unten, Buchse nach oben. Lege weiße Winkel an den Steg. Das dritte Loch ab der Ecke liegt über dem Kreuz. Beide kurzen Arme zeigen nach hinten.")
add([1, .55, .6], [p(4519, 71, 0, -20, -40), p(6558, 1, 0, 0, -40)],
    "Slide the 3L axle through the cross first. Lock the next hole down with the long blue pin. Both ends should sit flush.",
    "Skyv 3L-akselen gjennom krysset først. Lås neste hull nedenfor med den lange blå pinnen. Endene skal ligge i flukt.",
    "Сначала вставьте ось 3L в крест. В соседнее отверстие ниже вставьте длинный синий штифт. Концы должны быть заподлицо.",
    "Stecke zuerst die 3L-Achse durchs Kreuz. Sichere das Loch darunter mit dem langen blauen Stift. Die Enden schließen bündig ab.", [], [-1, .4, .65])
add([.9, -.8, .8], [p(2780, 0, d*30, -60, z) for d in sides for z in (-20, 0)],
    "Put two black pins in each short arm from outside. Leave the elbows open.",
    "Sett to svarte pinner utenfra i hver korte arm. La vinklene være åpne.",
    "Вставьте снаружи по два чёрных штифта в короткие плечи. Углы оставьте свободными.",
    "Setze von außen je zwei schwarze Stifte in die kurzen Arme. Lass die Ecken frei.", [1, 2], [-1, -.5, 1])
add([1, -.6, .32], [p(41239, 71, d*40, -60, -40, 'Yxz') for d in sides],
    "Press a 13L rail on each side. Use holes 8 and 9 counting from the lens end. Check the rear ends match.",
    "Trykk på en 13L-bjelke på hver side. Bruk hull 8 og 9 fra linseenden. Sjekk at endene bak er jevne.",
    "Наденьте по балке 13L с каждой стороны. Считайте от переднего конца до отверстий 8 и 9. Сравните задние торцы.",
    "Drücke beidseits einen 13L-Träger auf. Nutze Loch 8 und 9 vom Linsenende aus. Vergleiche die hinteren Enden.")
add([.5, -1, -.5], [p(87082, 71, d*60, -60, z) for d in sides for z in (40, 80)] +
    [p(2780, 0, d*50, -60, -140) for d in sides],
    "At the rear fit double pins in holes 1 and 3, eyes up. At the front put black pins in hole 2, pointing out.",
    "Bak setter du dobbeltpinner i hull 1 og 3 med åpningen opp. Foran skal svarte pinner peke ut fra hull 2.",
    "Сзади установите двойные штифты в отверстия 1 и 3, проушинами вверх. Спереди вставьте чёрные штифты наружу во вторые отверстия.",
    "Hinten kommen Doppelstifte mit Ösen nach oben in Loch 1 und 3. Vorne zeigen schwarze Stifte in Loch 2 nach außen.", [9, 10], [-1, -.75, .6])
add([1, -.6, -.8], [p(6536, 71, d*60, -60, -160, 'yzx') for d in sides] +
    [p(43093, 1, d*60, -70, -160, 'yXz') for d in sides] +
    [p(2780, 0, d*60, -70, 80, 'yXz') for d in sides],
    "Put the round holes of the grey blocks on the front pins. Point the crosses up at the rail tips. Insert the blue axle ends downwards. Add black pins to the rearmost eyes.",
    "Tre de runde hullene i de grå klossene på fremre pinner. Vend kryssene opp ved bjelkeendene. Sett blå akselender ned. Sett svarte pinner i de bakerste øynene.",
    "Наденьте серые блоки круглыми отверстиями на передние штифты. На концах балок разверните кресты вверх. Вставьте синие штифты осью вниз. В крайние задние проушины вставьте чёрные штифты.",
    "Schiebe die grauen Blöcke mit den runden Löchern auf die vorderen Stifte. Kreuze an den Trägerenden nach oben. Drücke die blauen Achsenden nach unten und schwarze Stifte in die hintersten Ösen.", [9, 10, 12, 14, 15, 16], [-1, -.6, .6])
add([-.7, -1, .4], [p(32524, 71, 0, -80, z, 'Zyx') for z in (-160, 80)] +
    [p(2780, 0, d*40, -90, z, 'yXz') for d in sides for z in (-160, 80)],
    "Route the sensor lead out to the side. Press both 7L bridges down over the four tips. Put a black pin in the second hole from each end, facing up.",
    "Før sensorledningen ut til siden. Trykk begge 7L-broene ned på de fire endene. Sett en svart pinne opp i hull 2 fra hver ende.",
    "Отведите провод датчика вбок. Прижмите обе поперечины 7L к четырём штифтам. Во вторые отверстия с каждого конца вставьте чёрные штифты вверх.",
    "Führe das Sensorkabel seitlich heraus. Drücke die beiden 7L-Brücken auf die vier Spitzen. Setze schwarze Stifte nach oben ins zweite Loch von jedem Ende.", [], [.45, -.8, 1])
add([1, -.6, .9], [p(95658, 15, d*80, 0, 0, 'XyZ') for d in sides],
    "Slide the motors in from the sides onto the exposed pairs. Red hubs face the sensor end. Keep the lower fork slots empty.",
    "Skyv motorene inn fra sidene på de frie pinneparene. Røde nav vender mot sensoren. Hold gaflene under åpne.",
    "Надвиньте моторы с боков на свободные пары штифтов. Красные ступицы обращены к датчику. Оставьте нижние вилки свободными.",
    "Schiebe die Motoren seitlich auf die freien Stiftpaare. Die roten Naben zeigen zum Sensorende. Halte die unteren Gabeln frei.", [11, 12, 13, 14], [-1, .5, -.8])
add([.48, 1, 1], [p(32526, 71, d*80, 80, 180, 'ZxY') for d in sides],
    "Slip each grey L between the lower motor lugs. Point its short arm towards the hub and its long arm down. Line up both round holes.",
    "Skyv hver grå L mellom de nedre motorfestene. Kort arm peker mot navet, lang arm ned. Rett inn begge runde hull.",
    "Вставьте серые уголки между нижними проушинами моторов. Короткое плечо направьте к ступице, длинное вниз. Совместите оба круглых отверстия.",
    "Schiebe die grauen Winkel zwischen die unteren Motorlaschen. Kurzer Arm zur Nabe, langer Arm nach unten. Richte beide runden Löcher aus.", [], [.7, -.45, 1])
add([1, .8, .4], [p(6558, 1, d*80, 0, 140, 'XyZ' if d > 0 else 'xyz') for d in sides] +
    [p(32054, 4, d*100, 0, 180, 'XyZ' if d > 0 else 'xyz') for d in sides],
    "From outside push blue through the forward hole of each fork and red through the rear hole into the skid. Keep the red collars outside. Look through the unused centre cross. Both rounded feet must sit level.",
    "Sett blå pinner utenfra gjennom fremre hull i hver gaffel og røde i bakre hull inn i meien. La røde krager stå ut. Se gjennom det frie krysset. Begge føttene skal være i samme høyde.",
    "Вставьте снаружи через вилку в полоз синий штифт спереди и красный сзади. Оставьте красные втулки снаружи. Средний крест остаётся пустым. Сравните высоту обеих опор.",
    "Stecke von außen Blau vorn und Rot hinten durch die Gabel in die Kufe. Die roten Bünde bleiben außen. Das mittlere Kreuz bleibt frei. Beide Füße müssen gleich hoch stehen.", [29, 30, 31, 32], [-1, .4, .5])
add([.3, -.4, 1], [p(2780, 0, d*x, -20, 210, 'zxy') for d in sides for x in (60, 100)] +
    [p(32525, 71, 0, -20, 220, 'yzx')],
    "Put black pins in the two outer holes below each socket. Attach the 11L bumper by holes 1 and 3 from both ends. Leave room for both plugs.",
    "Sett svarte pinner i ytterhullene under hver kontakt. Fest 11L-støtfangeren i hull 1 og 3 fra hver ende. La det være plass til pluggene.",
    "Вставьте чёрные штифты в крайние отверстия под каждым разъёмом. Закрепите бампер 11L через отверстия 1 и 3 с обоих концов. Оставьте место для штекеров.",
    "Setze schwarze Stifte in die äußeren Löcher unter jeder Buchse. Befestige den 11L-Stoßfänger in Loch 1 und 3 von beiden Enden. Halte Platz für die Stecker frei.", [], [-.4, .7, -1])
add([-.28, .45, 1], [p(2780, 0, d*80, -20, 230, 'zxy') for d in sides] +
    [p(32525, 71, 0, -20, 240, 'yzx')],
    "Insert black pins at holes 2 and 10. Press the second 11L beam over them. Look down the gap under the two sockets.",
    "Sett svarte pinner i hull 2 og 10. Trykk på den andre 11L-bjelken. Se under begge kontaktene.",
    "Вставьте чёрные штифты в отверстия 2 и 10. Прижмите вторую балку 11L. Проверьте зазор под обоими разъёмами.",
    "Setze schwarze Stifte in Loch 2 und 10. Drücke den zweiten 11L-Träger auf. Prüfe den Spalt unter beiden Buchsen.", [], [1, .45, -1])
add([-.85, -.6, -.75], [p(44294, 71, d*120, 0, 0) for d in sides],
    "Insert the 7L shafts from the outside to the inside hub faces. Four lengths remain outside. Keep the wheel gaps equal.",
    "Skyv 7L-akslene inn til navets innside. Fire lengder står igjen ute. Hold like hjulklaringer.",
    "Вставьте оси 7L снаружи заподлицо с внутренними торцами ступиц. Снаружи остаётся 4L. Оставьте равные зазоры.",
    "Schiebe die 7L-Achsen von außen bis zur inneren Nabenfläche. Außen bleiben vier Längen. Halte die Abstände gleich.", [29, 30], [1, .45, -.9])
add([.8, .4, -1], [p(pid, col, d*150, 0, 0, 'Zyx' if d > 0 else 'zyX')
    for d in sides for pid, col in ((56908, 71), (41897, 0))],
    "Seat each tyre on its rim. Slide both wheels on, deep side out. Sight across the treads and skids. The lens should be about 4 mm above the surface.",
    "Legg dekkene på felgene. Skyv hjulene på med fordypningen ut. Se langs dekkene og meiene. Linsen skal være omtrent 4 mm over gulvet.",
    "Наденьте шины на ободы. Установите колёса углублениями наружу. Посмотрите вдоль шин и полозьев. От линзы до поверхности должно быть около 4 мм.",
    "Ziehe die Reifen auf. Schiebe die Räder mit der Vertiefung nach außen auf die Achsen. Peile über Reifen und Kufen. Die Linse soll etwa 4 mm über dem Boden liegen.")
add([.9, -.62, 1], [p(95646, 15, 0, -180, -40)],
    "Check the sensor lead is clear. Lower the brick with A–D above the bumper. Match the middle hole in each underside group. Keep all three leads away from the tyres.",
    "Sjekk at sensorkabelen ligger fritt. Senk klossen med A–D over støtfangeren. Bruk midthullet i hver gruppe under klossen. Hold alle tre kablene unna dekkene.",
    "Проверьте, что провод датчика свободен. Опустите блок портами A–D к бамперу. Используйте среднее отверстие каждой нижней группы. Отведите три провода от шин.",
    "Prüfe das Sensorkabel auf freien Verlauf. Senke den Stein mit A–D zum Stoßfänger ab. Triff jeweils das mittlere Loch der unteren Gruppen. Halte alle drei Kabel von den Reifen fern.", [23, 24, 25, 26, 27, 28], [-.6, 1, -.8])

build(__file__, "Twin Skid Tracker", "FLLCasts", source, steps, cover=[.83, -.61, 1],
      front=[.15, .12, -1], back=[-.18, -.24, 1], underside=[.18, 1, .38])
