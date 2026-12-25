"""Flat LDraw placements in LDU. Positive Z faces forward, positive Y points down."""
import json
from functools import partial
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from assembly import part, tilt, black, blue, red, yellow, white, grey, dark

rows = ['0 EXPLOR3R with touch bumper | independent reconstruction',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Laurens Valk',
        '0 https://robotsquare.com/2015/10/06/explor3r-building-instructions/', '0 See AUDIT.md for source scope and uncertainties.']
put = partial(part, rows)
notes = []
sides = (-1, 1)


def stage(source, eye, en, nb, ru, de, first=1):
    if notes:
        rows.append('0 STEP')
    rows.append('0 // ' + en)
    notes.append(dict(source=source, eye=eye, first=first, en=en, nb=nb, ru=ru, de=de))


def page(n):
    base = 'https://robotsquare.com/wp-content/uploads/2015/10/LEGOMINDSTORMSEV3DiscoveryBook-'
    return f'[p. {n}]({base}p{n}.jpg)'


def inward(s):
    return 'XyZ' if s == 1 else 'xyz'


def rail(s):
    put(32278, black, 80*s, 0, -40, 'yXz')
    for z in (100, 60):
        put(32054, red, 80*s, 0, z, inward(s))
    for z in (-140, -180):
        put(2780, black, 90*s, 0, z)
    put(55013, dark, 148*s, 0, 0, inward(s))


stage(page(11), [0.87, -0.56, -0.55],
      "The grey frame marks the front. Count from that end of a 15-hole rail. Red stops go in 1 and 3, black pins in 13 and 15, all heads or free ends outside. Pin the frame across its short side. Feed an 8L axle out through 6, stop inside.",
      "Den grå rammen viser fronten. Tell derfra på en bjelke med 15 hull. Røde stoppinner i 1 og 3, svarte pinner i 13 og 15, hoder eller frie ender ut. Fest kortsiden av rammen. Før en 8L-aksel ut gjennom 6 med stoppen inne.",
      "Серая рама отмечает перед. Считайте оттуда на балке с 15 отверстиями. Красные штифты с упором в 1 и 3, чёрные в 13 и 15, головки или свободные концы наружу. Закрепите короткую сторону рамы. Ось 8L вставьте изнутри в 6 до упора.",
      "Der graue Rahmen markiert die Front. Zähle von dort am 15er-Balken. Rote Stoppstifte in 1 und 3, schwarze Stifte in 13 und 15, Köpfe bzw. freie Enden außen. Befestige die kurze Rahmenseite. Schiebe eine 8L-Achse von innen durch 6 bis zum Anschlag.")
rail(1)
put(64179, grey, 0, 0, 80, 'Zyx')

stage(page(12), [-0.96, -0.72, 0.61],
      "Mirror the rail. Fit the axle before closing the frame. Check the axle stops face one another and the two pairs of black pins point apart.",
      "Speil bjelken. Sett inn akselen før du lukker rammen. Sjekk at akselstoppene vender mot hverandre og begge par svarte pinner utover.",
      "Соберите вторую балку зеркально. Вставьте ось до соединения с рамой. Упоры осей смотрят друг на друга, обе пары чёрных штифтов наружу.",
      "Spiegle den Balken. Setze die Achse vor dem Schließen des Rahmens ein. Die Achsanschläge zeigen zueinander, beide schwarzen Stiftpaare nach außen.")
rail(-1)

stage(page(12), [-1, -0.47, -0.7],
      "Slide each large motor onto its axle and both rear pins. Keep the sockets at the back and the three-hole tabs above. Around each socket add four pins, two above and two below, leaving both middle holes clear.",
      "Skyv hver stor motor på akselen og begge bakre pinner. Kontaktene peker bakover, ørene med tre hull opp. Sett fire pinner rundt hver kontakt, to over og to under. La begge midthull stå åpne.",
      "Наденьте каждый большой мотор на ось и оба задних штифта. Разъёмы назад, ушки с тремя отверстиями вверх. Вставьте четыре штифта вокруг каждого разъёма, два сверху и два снизу, оставив средние отверстия пустыми.",
      "Schiebe beide großen Motoren auf Achsen und hintere Stifte. Buchsen nach hinten, Laschen mit drei Löchern nach oben. Setze je zwei Stifte über und unter jede Buchse. Die mittleren Löcher bleiben frei.")
for s in sides:
    put(95658, white, 120*s, 0, 0)
    for y in (-100, -20):
        for r in (100, 140):
            put(2780, black, s*r, y, -210, 'zxy')

stage(page(13), [0.64, -0.56, -1],
      "Press two 15-hole beams onto the rear pins using holes 1, 3, 13 and 15. Slide a yellow half bush onto each drive axle. Check both motor sockets remain accessible.",
      "Trykk to bjelker med 15 hull på pinnene bak i hull 1, 3, 13 og 15. Skyv en gul halv bøssing på hver drivaksel. Begge motorkontakter skal være tilgjengelige.",
      "Наденьте две балки 15L на задние штифты отверстиями 1, 3, 13 и 15. На каждую ведущую ось наденьте жёлтую полувтулку. Оба разъёма должны быть доступны.",
      "Drücke zwei 15er-Balken mit den Löchern 1, 3, 13 und 15 auf die hinteren Stifte. Schiebe je eine gelbe Halbbuchse auf die Antriebsachsen. Beide Motorbuchsen müssen frei bleiben.")
for y in (-100, -20):
    put(32278, black, 0, y, -220, 'yzx')
for s in sides:
    put('32123b', yellow, 155*s, 0, 0, 'Zyx')

stage(page(14), [1, -0.44, -0.66],
      "Fit mirrored angled beams inside the top motor tabs. At each bend use black in the front motor hole, blue in the rear, cross end in the short beam tip. Leave the middle hole free. Start red pins from outside one and three holes up from the bend. Pull them back until step 11.",
      "Monter vinkelbjelkene speilvendt innenfor motorørene oppe. Sett svart i fremre motorhull ved knekken og blå i bakre, med kryssenden i den korte spissen. La midthullet stå åpent. Sett røde pinner utenfra ett og tre hull over knekken. Trekk dem litt ut til trinn 11.",
      "Поставьте изогнутые балки зеркально с внутренней стороны верхних ушек. В переднее отверстие мотора вставьте чёрный штифт на сгибе, в заднее синий, крестовиной в короткий конец балки. Среднее оставьте пустым. Наживите красные снаружи на одно и три отверстия выше сгиба. До шага 11 оставьте их выдвинутыми.",
      "Setze die Winkelbalken spiegelbildlich innen an die oberen Motorlaschen. Schwarz am Knick ins vordere Motorloch, Blau ins hintere, Kreuzende in die kurze Spitze. Mitte frei lassen. Setze von außen rote Stifte ein und drei Löcher über dem Knick ein. Ziehe sie bis Schritt 11 etwas heraus.")
slope = 53.13010235415598
for s in sides:
    put(32271, black, 100*s, -156, 32, tilt('YXZ', slope))
    put(2780, black, s*110, -60, -40)
    put(43093, blue, s*110, -60, -80, inward(s))
    for y, z in ((-76, -28), (-108, -4)):
        put(32054, red, s*100, y, z, inward(s))

stage(page(15), [-1, -0.4, 0.74],
      "Fit a tyre to each rim. Slide each hub against its yellow spacer with the deep recess out. Secure with red bushes. Turn each wheel by hand and check it clears the motor.",
      "Sett dekk på begge felger. Skyv navene mot de gule avstandsstykkene med den dype siden ut. Lås med røde bøssinger. Drei hvert hjul for hånd og sjekk klaringen mot motoren.",
      "Наденьте шины на обода. Сдвиньте ступицы к жёлтым полувтулкам, глубокой выемкой наружу. Закрепите красными втулками. Вращая колёса рукой, проверьте зазор до моторов.",
      "Ziehe die Reifen auf. Schiebe die Naben mit der tiefen Seite nach außen an die gelben Abstandhalter. Sichere sie mit roten Buchsen. Drehe jedes Rad von Hand und prüfe den Abstand zum Motor.")
for s in sides:
    put(56145, black, 180*s, 0, 0, 'Zyx' if s == 1 else 'zyX')
    put(44309, black, 180*s, 0, 0, 'Zyx')
    put(3713, red, 190*s, 0, 0, 'Zyx')

stage(page(16), [0.74, -0.5, -1],
      "Start the rear caster separately. Stand the last 8L axle on its stop. Slide the round centre of red connector #2 down over it, then the yellow half bush. Insert one red 2L axle in each end. Leave about 0.4 mm of play so it swivels.",
      "Bygg bakhjulet separat. Sett siste 8L-aksel med stoppen ned. Skyv det runde midthullet i rød kobling nr. 2 over akselen, så den gule halve bøssingen. Sett en rød 2L-aksel i hver ende. La koblingen ha ca. 0,4 mm slark så den svinger fritt.",
      "Соберите заднюю опору отдельно. Поставьте последнюю ось 8L упором вниз. Наденьте красное соединение № 2 круглым средним отверстием и жёлтую полувтулку. Вставьте по красной оси 2L с концов. Оставьте около 0,4 мм люфта для поворота.",
      "Baue die Lenkrolle separat. Stelle die letzte 8L-Achse auf ihren Anschlag. Schiebe den roten Verbinder Nr. 2 mit dem runden Mittelloch darüber, dann die gelbe Halbbuchse. Setze je eine rote 2L-Achse in die Enden. Lasse zum Schwenken etwa 0,4 mm Spiel.", first=7)
put(55013, dark, 0, -57, -240, 'yXz')
put(32034, red, 0, 10, -240, 'yzx')
put('32123b', yellow, 0, -5, -240, 'xZy')
for s in sides:
    put(32062, red, s*30, 10, -240)

stage(page(16), [0.96, -0.48, -1],
      "Centre both grey pulleys on a 5L axle between red bushes. Bridge with two 2×4 elbows, cross holes on red and lower round holes on grey. Leave a thin gap at each fork cheek, about 0.4 mm. Check the pulley pair spins freely.",
      "Sentrer begge grå remskiver på en 5L-aksel mellom røde bøssinger. Sett på to 2×4-vinkler med krysshull på rødt og nederste rundhull på grått. La det være en liten glipe ved hver gaffelside, ca. 0,4 mm. Sjekk fri rotasjon.",
      "Соберите серые шкивы на оси 5L между красными втулками. Соедините уголками 2×4, крестовые отверстия на красных осях, нижние круглые на серой. Оставьте у каждой стороны вилки зазор около 0,4 мм. Проверьте свободное вращение.",
      "Zentriere die grauen Scheiben auf einer 5L-Achse zwischen roten Buchsen. Stecke die 2×4-Winkel mit den Kreuzlöchern auf Rot und den unteren Rundlöchern auf Grau. Lasse je etwa 0,4 mm Spiel an den Gabelseiten. Prüfe den Freilauf.", first=7)
put(32073, grey, 0, 30, -300)
for s in sides:
    put('4185a', grey, s*5, 30, -300, 'Zyx')
    put(3713, red, s*20, 30, -300, 'Zyx')
    put(32140, black, s*41, 10, -240, 'yxZ')

stage(page(16), [-0.6, -0.43, -1],
      "Slide a red three-hole block onto the upright by its cross hole. Viewed from behind it extends right. Stack three red bushes and the second block extending left. The pairs of round holes face the motors.",
      "Skyv en rød trehullskobling ned på den loddrette akselen gjennom krysshullet. Sett bakfra peker den til høyre. Legg på tre røde bøssinger og neste kobling mot venstre. De runde hullparene vender mot motorene.",
      "Наденьте красный блок с тремя отверстиями крестовиной на стойку. При взгляде сзади он направлен вправо. Добавьте три красные втулки и второй блок влево. Пары круглых отверстий смотрят к моторам.",
      "Schiebe den roten Dreilochverbinder mit dem Kreuzloch auf die senkrechte Achse. Von hinten zeigt er nach rechts. Staple drei rote Buchsen und den zweiten Verbinder nach links darauf. Die runden Lochpaare zeigen zu den Motoren.", first=7)
put(42003, red, 20, -20, -240, 'Yxz')
for y in (-40, -60, -80):
    put(3713, red, 0, y, -240, 'xZy')
put(42003, red, -20, -100, -240, 'yXz')

stage(page(17), [0.4, -0.35, -1],
      "Pin both blocks to the rear beams, using the two holes beside the centre on opposite sides. Leave the middle empty. The paired pulleys trail behind the upright. Swing the fork and check the wheels still roll.",
      "Fest begge koblinger til bjelkene bak med to pinner hver i hullene ved midten, på hver sin side. La midten stå åpen. Skivene skal følge bak akselen. Sving gaffelen og sjekk at hjulene ruller.",
      "Закрепите оба блока на задних балках двумя штифтами каждый в соседних с центром отверстиях с разных сторон. Центр оставьте пустым. Шкивы позади стойки. Поверните вилку и проверьте вращение колёс.",
      "Befestige beide Verbinder mit je zwei Stiften an den hinteren Balken direkt neben der Mitte auf entgegengesetzten Seiten. Mitte frei lassen. Die Scheiben laufen hinter der Achse. Schwenke die Gabel und prüfe den Lauf.")
for x, y in ((20, -20), (40, -20), (-20, -100), (-40, -100)):
    put(2780, black, x, y, -230, 'zxy')

stage(page(17), [1, -0.56, 0.62],
      "Fit batteries before lowering the EV3 between the raised arms. Screen up, inputs 1–4 towards the frame. Align the two outer holes in the front side row on each side. Push the four red pins in evenly. Check the slope holds without twisting.",
      "Sett inn batterier før du senker EV3 mellom armene. Skjermen opp, inngangene 1–4 mot rammen. Rett inn de to ytterste hullene i fremre hullrekke på hver side. Trykk inn de fire røde pinnene jevnt. Sjekk at klossen sitter skrått uten vridning.",
      "Вставьте батарейки и опустите EV3 между стойками. Экран вверх, входы 1–4 к раме. Совместите крайние отверстия переднего ряда на каждой боковине. Равномерно вдавите четыре красных штифта. Блок должен держаться под наклоном без перекоса.",
      "Setze Batterien ein und senke den EV3 zwischen die Arme. Display oben, Eingänge 1–4 zum Rahmen. Richte die beiden äußeren Löcher der vorderen Seitenreihe auf jeder Seite aus. Drücke die vier roten Stifte gleichmäßig ein. Prüfe den schrägen Sitz auf Verwindung.")
pitch = slope - 90
put(95646, white, 0, -156, -68, tilt('XyZ', pitch))

stage(page(18), [-1, -0.42, -0.65],
      "Build the IR mast separately. Push a 3L axle through each end of a bent beam. Put the IR sensor on the long end and the grey T-block on the short end, each centred. The black face looks forward. The row of three holes points down towards the EV3.",
      "Bygg IR-masten separat. Skyv en 3L-aksel gjennom hver ende av en knekt bjelke. Sentrer IR-sensoren på langenden og den grå T-koblingen på kortenden. Den svarte fronten peker frem. Raden med tre hull peker ned mot EV3.",
      "Соберите мачту ИК-датчика отдельно. Вставьте ось 3L в каждый конец изогнутой балки. По центру оси длинного конца поставьте ИК-датчик, короткого — серый Т-блок. Чёрная поверхность вперёд, ряд из трёх отверстий вниз к EV3.",
      "Baue den IR-Mast separat. Stecke je eine 3L-Achse durch die Enden eines Winkelbalkens. Zentriere den IR-Sensor am langen Ende und den grauen T-Verbinder am kurzen. Die schwarze Fläche zeigt nach vorn, die Dreierreihe nach unten zum EV3.", first=12)
put(32271, black, 20, -304, -272, 'zxy')
put(4519, grey, 0, -304, -272)
put(4519, grey, 0, -160, -240)
put(95654, white, 0, -304, -272, 'XyZ')
put(63869, grey, 0, -160, -240, tilt('xzY', pitch))

stage(page(18) + ' · ' + page(19), [0.72, 0.56, -1],
      "Close the mast with its twin beam. From below pin both outer T holes into the innermost sockets under the output edge. Viewed from the rear, wire left motor to B and right to C with 25 cm leads. Route IR to 4 with 35 cm, clear of wheels. Stop here for the base or choose the p. 76 colour option. [p. 76](COLOUR.md)",
      "Lukk masten med en lik bjelke. Fest de to ytre T-hullene nedenfra til de innerste hullene under utgangene. Sett bakfra går venstre motor til B og høyre til C med 25 cm kabler. Koble IR til 4 med 35 cm, unna hjulene. Stopp her for grunnmodellen eller velg fargevarianten på s. 76. [p. 76](COLOUR.md)",
      "Закройте мачту второй балкой. Снизу закрепите крайние отверстия Т-блока в ближайших к центру гнёздах под выходами. Если смотреть сзади, левый мотор подключите к B и правый к C кабелями 25 см. ИК — к 4 кабелем 35 см вдали от колёс. Здесь готова база. Можно выбрать вариант с датчиком цвета на с. 76. [p. 76](COLOUR.md)",
      "Schließe den Mast mit dem zweiten Balken. Befestige von unten die äußeren T-Löcher in den innersten Löchern unter den Ausgängen. Von hinten gesehen linker Motor an B, rechter an C mit je 25 cm. IR an 4 mit 35 cm, Kabel weg von den Rädern. Hier endet die Basis. Farbvariante auf S. 76 möglich. [p. 76](COLOUR.md)")
put(32271, black, -20, -304, -272, 'zxy')
for s in sides:
    put(32054, red, 20*s, -148, -224, tilt('Yxz', pitch))

stage(page(63), [1, 0.6, 0.74],
      "Start the touch module separately, looking from underneath. On a 3×5 elbow pin the corner and the next short-arm hole to holes 1 and 2 of a 5L beam. Start long blue pins in 3 and 5 with long ends exposed. Keep hole 4 clear.",
      "Bygg trykkmodulen separat, sett nedenfra. På en 3×5-vinkel fester du hjørnet og neste hull på kortarmen til hull 1 og 2 i en 5L-bjelke. Sett lange blå pinner i 3 og 5 med langenden fri. La hull 4 stå åpent.",
      "Соберите модуль касания отдельно, вид снизу. Соедините угол и соседнее отверстие короткой стороны уголка 3×5 с отверстиями 1 и 2 балки 5L. В 3 и 5 вставьте синие штифты длинными концами наружу. Оставьте 4 пустым.",
      "Baue das Tastmodul separat, Ansicht von unten. Verbinde am 3×5-Winkel die Ecke und das nächste Loch des kurzen Arms mit Loch 1 und 2 eines 5er-Balkens. Lange blaue Stifte mit langem Ende nach außen in 3 und 5. Halte Loch 4 frei.", first=14)
# Keep a separate base for the optional colour sensor.
base = rows[:-2]  # Drop the new STEP and bumper caption.
base[0] = '0 EXPLOR3R with colour sensor | independent reconstruction'
base[1] = '0 Name: colour.ldr'

put(32526, black, -40, -100, 200, 'ZXy')
for z in (180, 200):
    put(2780, black, -30, -20, z)
put(32316, black, -20, -20, 160, 'yXz')
for z in (120, 160):
    put(6558, blue, 0, -20, z)

stage(page(63), [1, 0.67, -0.64],
      "Slide the touch sensor tab over the blue pins, red button towards the upright. Cap with a second 5L beam. Put two black pins in its first two holes. Look through hole 4 to check the sensor cross hole lines up.",
      "Skyv øret på trykksensoren over de blå pinnene med rød knapp mot stolpen. Legg på en ny 5L-bjelke. Sett svarte pinner i de to første hullene. Se gjennom hull 4 og sjekk krysshullet i sensoren.",
      "Наденьте ушко датчика касания на синие штифты, красной кнопкой к стойке. Добавьте вторую балку 5L. Вставьте чёрные штифты в первые два отверстия. В отверстии 4 должна быть видна крестовина датчика.",
      "Schiebe die Lasche des Tastsensors auf die blauen Stifte, roter Knopf zur Strebe. Schließe mit einem zweiten 5er-Balken. Stecke schwarze Stifte in seine ersten zwei Löcher. Durch Loch 4 muss das Kreuzloch des Sensors sichtbar sein.", first=14)
put(95648, white, 0, -20, 140, 'XyZ')
put(32316, black, 20, -20, 160, 'yXz')
for z in (180, 200):
    put(2780, black, 30, -20, z)

stage(page(63), [0.8, 0.67, -1],
      "Push a grey 5L axle through hole 4 and the sensor. Fit one red connector by its cross hole at each end. Both round holes sit below the axle, pointing towards the back. Leave the loose black pins for the second upright exposed.",
      "Før en grå 5L-aksel gjennom hull 4 og sensoren. Fest en rød kobling med krysshullet i hver ende. Begge runde hull ligger under akselen og peker bakover. La de svarte pinnene til den andre stolpen stå frie.",
      "Проденьте серую ось 5L через отверстие 4 и датчик. На концы наденьте по красному соединителю крестовым отверстием. Круглые отверстия ниже оси направлены назад. Оставьте чёрные штифты под вторую стойку свободными.",
      "Schiebe eine graue 5L-Achse durch Loch 4 und Sensor. Stecke je einen roten Verbinder mit dem Kreuzloch auf die Enden. Beide Rundlöcher liegen unter der Achse und zeigen nach hinten. Lasse die schwarzen Stifte für die zweite Strebe frei.", first=14)
put(32073, grey, 0, -20, 140)
for s in sides:
    put(6536, red, s*40, -20, 140)

stage(page(64), [-1, -0.31, -0.64],
      "Build the swinging arm separately. Stack a 3L beam between two 2×4 elbows with both short legs pointing back. Join the three bottom holes with the other 5L axle. Put the blue pin two holes above it. The middle beam ends level with the axle.",
      "Bygg svingarmen separat. Legg en 3L-bjelke mellom to 2×4-vinkler med begge korte ben bakover. Før den andre 5L-akselen gjennom de tre nederste hullene. Sett den blå pinnen to hull over. Midtbjelken ender i høyde med akselen.",
      "Соберите подвижную часть отдельно. Положите балку 3L между двумя уголками 2×4 короткими сторонами назад. Вторую ось 5L проведите через три нижних отверстия. Вставьте синий штифт на два отверстия выше. Средняя балка заканчивается на уровне оси.",
      "Baue den Schwenkarm separat. Lege einen 3er-Balken zwischen zwei 2×4-Winkel, beide kurzen Schenkel nach hinten. Stecke die andere 5L-Achse durch die drei unteren Löcher. Setze den blauen Stift zwei Löcher höher. Der mittlere Balken endet auf Achshöhe.", first=17)
# Swing about the transverse hinge through the two grey pins.
from math import cos, sin, radians


def wing(pid, colour, x, dy, dz, orientation='xyz'):
    angle = 16
    c, s = cos(radians(angle)), sin(radians(angle))
    put(pid, colour, x, -100 + c*dy - s*dz, 200 + s*dy + c*dz, tilt(orientation, angle))


wing(32140, black, 20, 60, 20, 'ZxY')
wing(32073, grey, 0, 60, 20)
wing(6558, blue, 0, 20, 20, 'XyZ')
wing(32523, black, 0, 40, 20, 'zxy')
wing(32140, black, -20, 60, 20, 'ZxY')

stage(page(64), [0.76, -0.4, 0.93],
      "Fit smooth grey pins in both top tips for the hinge. Put black friction pins in the side holes just above the axle. All four project outward. Check the upper pins turn freely.",
      "Sett glatte grå pinner i begge toppspissene til hengslet. Sett svarte friksjonspinner i sidehullene like over akselen. Alle fire stikker ut. Sjekk at de øverste dreier fritt.",
      "Вставьте гладкие серые штифты в оба верхних конца для шарнира. Над осью по бокам вставьте чёрные штифты с трением. Все четыре выступают наружу. Верхние должны свободно вращаться.",
      "Stecke glatte graue Stifte als Gelenk in beide oberen Spitzen. Setze schwarze Reibungsstifte in die Seitenlöcher direkt über der Achse. Alle vier stehen nach außen. Die oberen müssen frei drehen.", first=17)
for s in sides:
    wing(3673, grey, 30*s, 0, 0)
    wing(2780, black, 30*s, 40, 20)

stage(page(64), [0.65, -0.53, 1],
      "Slide the two white panels onto the axle ends and black pins. Use the lowest two holes of each vertical row. The smooth faces point forward and the tips spread sideways. Leave the grey hinge pins free.",
      "Skyv de hvite panelene på akselendene og de svarte pinnene. Bruk de to nederste hullene i hver loddrette rad. Glatte sider frem og spisser ut til sidene. La de grå hengselpinnene stå frie.",
      "Наденьте белые панели на концы оси и чёрные штифты. Используйте два нижних отверстия каждого вертикального ряда. Гладкие стороны вперёд, острые концы в стороны. Не закрывайте серые штифты шарнира.",
      "Schiebe die weißen Verkleidungen auf Achsenden und schwarze Stifte. Nutze die untersten beiden Löcher der senkrechten Reihe. Glatte Seiten nach vorn, Spitzen nach außen. Halte die grauen Gelenkstifte frei.", first=17)
wing(64681, white, -40, 60, 40, 'zyX')
wing(64393, white, 40, 60, 40, 'Zyx')

stage(page(64), [0.7, -0.52, -1],
      "Seat one grey hinge pin high on the first upright. Close the other side with the remaining 3×5 elbow over the grey pin and both lower black pins. The arm hangs a little forward. Press the centre beam gently. The button should click and release without the white panels catching.",
      "Sett en grå hengselpinne øverst på første stolpe. Lukk motsatt side med siste 3×5-vinkel over grå pinne og begge svarte nede. Armen heller litt frem. Trykk lett på midtbjelken. Knappen skal klikke og slippe uten at de hvite panelene hekter seg fast.",
      "Вставьте серый штифт в верхнее отверстие первой стойки. Наденьте второй уголок 3×5 на другой серый и два нижних чёрных штифта. Рычаг слегка наклонён вперёд. Аккуратно прижмите среднюю балку. Кнопка должна щёлкнуть и вернуться, а панели — двигаться без зацепов.",
      "Stecke einen grauen Gelenkstift oben in die erste Strebe. Schließe mit dem übrigen 3×5-Winkel über dem grauen und den beiden unteren schwarzen Stiften. Der Arm neigt sich leicht vor. Drücke sacht auf den Mittelbalken. Der Knopf soll klicken und zurückfedern und die weißen Flügel müssen frei bleiben.", first=14)
put(32526, black, 40, -100, 200, 'ZXy')

stage(page(65), [0.75, -0.3, 1],
      "Fit a black pin in each red socket. Push both into the outer pair of forward-facing frame holes, leaving the centre clear. Connect touch to input 1 with a 25 cm lead. Keep it clear of the hinge. Test both bumper tips and check for a press and release in Port View. For EXPLOR3R remote, keep the same wiring and aim the hand-held beacon at IR 4.",
      "Sett en svart pinne i hver rød kobling. Skyv begge inn i de ytterste fremovervendte rammehullene. La midten stå åpen. Koble trykksensoren til inngang 1 med 25 cm kabel, unna hengslet. Test begge støtfangerspissene og sjekk trykk og slipp i Port View. For EXPLOR3R remote beholder du samme kabling og retter fjernkontrollen mot IR 4.",
      "Вставьте чёрный штифт в каждый красный соединитель. Введите оба в крайние передние отверстия рамы. Среднее оставьте пустым. Подключите датчик касания ко входу 1 кабелем 25 см вдали от шарнира. Нажмите на каждый край бампера и проверьте нажатие и отпускание в Port View. Для EXPLOR3R remote оставьте те же подключения и направьте ИК-пульт на датчик 4.",
      "Stecke je einen schwarzen Stift in die roten Verbinder. Drücke beide in die äußeren nach vorn gerichteten Rahmenlöcher. Mitte frei lassen. Verbinde den Tastsensor über 25 cm mit Eingang 1, Kabel vom Gelenk fernhalten. Prüfe Druck und Rückstellung an beiden Enden in Port View. Für EXPLOR3R remote bleibt die Verkabelung gleich. Richte die Fernbedienung auf IR 4.")
# Two rear-facing pins seat the bumper on the frame. They are added here to
# keep the final join visible in the full-robot view.
for s in sides:
    put(2780, black, s*40, 0, 130, 'zxy')

# Author's alternative module on p. 76. Leave the IR mast in place.
base.extend(['0 STEP', '0 // p. 76 | Sensor down. Grey sockets flank the centre tab.'])
part(base, 32073, grey, 0, -40, 120)
part(base, 95650, white, 0, -40, 120, 'XZY')
for s in sides:
    part(base, 32013, grey, s*20, -40, 120, 'xzY')
base.extend(['0 STEP', '0 // p. 76 | Round tips down into the frame. Lead to port 3.'])
for s in sides:
    part(base, 43093, blue, s*20, -10, 120, 'Yxz')
(root / 'colour.ldr').write_bytes(('\n'.join(base) + '\n').encode())

# The illustrated inventory counts the base only. Check the two modules separately.
from collections import Counter


def inventory(data):
    return Counter(row.split()[-1][:-4] for row in data if row.startswith('1 '))


stock = {'32278': 4, '32140': 2, '32271': 4, '64179': 1, '95646': 1, '95658': 2,
         '95654': 1, '32062': 2, '4519': 2, '32073': 1, '55013': 3, '32034': 1,
         '42003': 2, '63869': 1, '32123b': 3, '3713': 7, '4185a': 2, '2780': 18,
         '43093': 2, '32054': 10, '56145': 2, '44309': 2}
touch = {'95648': 1, '6536': 2, '32526': 2, '6558': 3, '2780': 8, '32073': 2,
         '32316': 2, '3673': 2, '32140': 2, '32523': 1, '64681': 1, '64393': 1}
colour = {'95650': 1, '32013': 2, '32073': 1, '43093': 2}
assert inventory(rows[:rows.index('0 STEP', rows.index('0 // ' + notes[12]['en']))]) == stock
assert inventory(rows) == Counter(stock) + Counter(touch)
assert inventory(base) == Counter(stock) + Counter(colour)

notes[-1]['front'] = [-.72,-.51,1]
(root / 'model.ldr').write_bytes(('\n'.join(rows) + '\n').encode())
(root / 'stages.json').write_bytes((json.dumps(notes, indent=2, ensure_ascii=False) + '\n').encode())
