"""Independent placement script. Stud coordinates. Positive Y is down."""
from math import cos, sin, radians, asin, degrees, acos, atan2, hypot, dist
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from assembly import basis, part, tilt
info = next(r for r in json.loads((root / '../../../../catalogue.json').read_text(encoding='utf8'))
            if r['id'] == root.name)
rows = ['0 ' + info['profiles'][0]['name'] + ' | static reconstruction',
        '0 Name: model.ldr', '0 Author: ev3-rbf contributors, after ' + info['author'],
        '0 // ' + info['url'], '0 // See AUDIT.md for assembly notes and limitations.']
notes = []
both = (-1, 1)
V, W, D = 'yXz', 'zxy', 'xZy'  # pin along Y, pin along Z, gear along Y
BX, BY, BZ = 'zyX', 'zxy', 'Yxz'  # beam along X, Y or Z
# Straight beams: second local axis through holes, third axis along beam.


def p(pid, colour, x, y, z, axis='xyz'):
    part(rows, pid, colour, 20*x, 20*y, 20*z, axis)


def pin(x, y, z, axis='xyz'):
    p(2780, 0, x, y, z, axis)


def step(src, en, nb, ru, de, eye=(.68, -.58, 1), first=1):
    if notes:
        rows.append('0 STEP')
    rows.append('0 // ' + en)
    notes.append(dict(en=en, nb=nb, ru=ru, de=de, source=src, eye=eye, first=first))


def save(front):
    notes[-1]['front'] = front
    (root/'stages.json').write_bytes((json.dumps(notes, ensure_ascii=False, indent=2)+'\n').encode())
    (root/'model.ldr').write_bytes(('\n'.join(rows)+'\n').encode())


def spin(axis, a):
    # Right-handed rotation around the string of cross holes (world Z).
    r=basis(axis) if isinstance(axis,str) else axis
    c,s=cos(a),sin(a)
    return tuple(c*u-s*v for u,v in zip(r[:3],r[3:6]))+tuple(s*u+c*v for u,v in zip(r[:3],r[3:6]))+tuple(r[6:])



step('pp. 2–3 · 1–2',
     'Hold a 15L on edge. Count from the end that overlaps the 13L. Insert long blue pins in 1, 8, 9, 11, 12 and 14, and a black pin pointing away in 4. Fit the 13L and the L. Add the two blue pins on the projecting 13L.',
     'Sett en 15L på kant. Tell fra enden som overlapper 13L. Sett lange blå pinner i 1, 8, 9, 11, 12 og 14 og en svart utover i 4. Fest 13L og vinkelen. Sett to blå pinner i enden av 13L.',
     'Поставьте 15L на ребро. Считайте от конца, который перекрывает балку 13L. Вставьте синие штифты в 1, 8, 9, 11, 12 и 14, чёрный от себя в 4. Добавьте 13L и уголок. В выступ 13L вставьте два синих штифта.',
     '15L hochkant stellen. Vom Ende zählen, das die 13L überlappt. Lange blaue Stifte in 1, 8, 9, 11, 12 und 14, einen schwarzen nach hinten in 4 stecken. 13L und Winkel ansetzen. Zwei blaue Stifte am Überstand einsetzen.', (.55, -.52, -1))
p(32278, 0, -12, 0, 1, 'yzx')
for x in (-19, -12, -11, -9, -8, -6):
    p(6558, 1, x, 0, 0, 'Zyx')
pin(-16, 0, 1.5, W)
p(41239, 0, -18, 0, 0, 'yzx')
p(32526, 0, -9, 4, 0, 'XZY')
for x in (-24, -20):
    p(6558, 1, x, 0, 0, 'Zyx')

step('pp. 4–5 · 3–4',
     'Aim the infrared window towards the projecting end of the 13L. Put the two round holes on the blue pins. Close with a second 15L. Put a black pin in hole 4 pointing out.',
     'Vend IR-vinduet mot enden av 13L som stikker ut. Tre de runde hullene på de blå pinnene. Lukk med den andre 15L. Sett en svart pinne utover i hull 4.',
     'Направьте ИК-окно к выступающему концу балки 13L. Наденьте два круглых отверстия на синие штифты. Закройте второй 15L. Вставьте чёрный штифт наружу в отверстие 4.',
     'IR-Fenster zum überstehenden Ende der 13L richten. Die runden Löcher auf die blauen Stifte setzen. Mit der zweiten 15L schließen. Schwarzen Stift in Loch 4 nach außen stecken.', (.45, -.45, -1))
p(95654, 71, -7, 0, 0, 'Zyx')
p(32278, 0, -12, 0, -1, 'yzx')
pin(-16, 0, -1.5, W)

step('p. 6 · 5',
     'Sandwich the upright and the end of the 9L between two double bends. Fit a grey 3L axle through each pair of crosses. Fit three long pins as shown.',
     'Sett den stående delen og enden av 9L mellom to dobbeltknekte bjelker. Sett en grå 3L-aksel gjennom hvert krysspar. Fest tre lange pinner som vist.',
     'Зажмите стойку и конец 9L между двумя изогнутыми балками. В каждую пару крестов вставьте серую ось 3L. Добавьте три длинных штифта.',
     'Stütze und Ende der 9L zwischen zwei doppelt geknickte Balken setzen. Je eine graue 3L-Achse durch beide Kreuzpaare führen. Drei lange Stifte wie gezeigt einsetzen.', (.23, -.25, -1))
for s in both:
    p(32009, 0, -9, 6, s, 'YzX')
p(40490, 0, 2, 6, 0, 'yzx')
for x, y in ((-9, 2), (-1, 6)):
    p(4519, 71, x, y, 0, W)
for x, y in ((-9, 4), (-2, 6), (6, 6)):
    p(6558, 1, x, y, 0, 'Zyx')


step('pp. 7–8 · 6–7',
     'Insert the grey 7L through the middle of the sensor tab and the grey 9L through the last hole. Add two red bridges on each side. Fit the two upright red blocks to the 9L. Set black pins in their round holes. Attach a 25 cm lead.',
     'Før grå 7L gjennom midten av sensorfestet og grå 9L gjennom siste hull. Tre på to røde broer på hver side. Sett de loddrette røde blokkene på 9L og svarte pinner i de runde hullene. Koble til en 25 cm kabel.',
     'Проведите серую ось 7L через середину крепления датчика, а 9L через крайнее отверстие. Наденьте по две красные перемычки с каждой стороны. На 9L установите вертикальные красные блоки. Вставьте чёрные штифты в круглые отверстия. Подключите кабель 25 см.',
     'Graue 7L durch die Mitte der Sensorlasche und 9L durch das letzte Loch führen. Beidseits zwei rote Brücken aufstecken. Rote senkrechte Blöcke auf die 9L setzen. Schwarze Stifte in die Rundlöcher stecken. 25-cm-Kabel anschließen.', (-.63, -.52, -1))
p(44294, 71, -7, 0, 0, W)
p(60485, 71, -5, 0, 0, W)
for s in both:
    for z in (2, 3):
        p(32184, 4, -6, 0, s*z, W)
    p(42003, 4, -5, 1, s*4, 'zyX')
    for y in (1, 2):
        pin(-4.5, y, s*4)

step('pp. 9–10 · 8',
     'Under the EV3 place two black pins per end at holes 2 and 6, counting only the round holes from the USB side. Fit both bent rails. Plug a blue axle pin into each raised tip and slide on a grey sleeve. Press the four neck pins into the lowest two holes on each side of the USB panel.',
     'Sett to svarte pinner i hull 2 og 6 telt fra USB-siden, kun runde hull under hver ende av EV3. Fest knekkbjelkene. Sett en blå akselpinne og en grå hylse på hver spiss. Trykk halsens fire pinner inn i de to nederste hullene på hver side av USB-panelet.',
     'Вставьте по два чёрных штифта в отверстия 2 и 6 считая только круглые от USB под каждым торцом EV3. Закрепите изогнутые балки. На концы поставьте синие полуоси и серые муфты. Вдавите четыре штифта грифа в два нижних отверстия с каждой стороны панели USB.',
     'An jedem Ende unter dem EV3 zwei schwarze Stifte in die Rundlöcher 2 und 6 von der USB-Seite stecken. Knickbalken aufsetzen. Blaue Achsstifte und graue Hülsen an den Spitzen anbringen. Die vier Halsstifte in die beiden unteren Löcher auf jeder Seite der USB-Wand drücken.', (.5, .8, -1))
p(95646, 15, 0, 0, 0)
for s in both:
    for x in (-2, 3):
        pin(x, 4.5, s*6, V)
    p(32271, 0, -3, 5, s*6, 'Zyx' if s < 0 else 'zYx')
    p(43093, 1, 4.2, 4.5, s*7.6, (0, -.6, -.8*s, 1, 0, 0, 0, -.8*s, .6))
    p(62462, 71, 4.2, 3.5, s*7.6, V)


bank_first = len(notes)+1
step('p. 11 · 1–3',
     'Stand three 5L beams upright. Join the first two at the top with a grey four-pin block. Put two black pins through its eyes. Join the last two at the bottom with the double pin. Fit another grey block at the top of the third beam.',
     'Sett tre 5L på høykant. Fest de to første øverst med en grå blokk med fire pinner. Sett svarte pinner i de to hullene. Fest de to siste nederst med dobbeltpinnen. Sett en ny grå blokk øverst på den tredje.',
     'Поставьте три балки 5L. Первые две соедините сверху серым блоком с четырьмя штифтами. Вставьте в него два чёрных штифта. Последние две соедините снизу двойным штифтом. Второй серый блок закрепите сверху на третьей балке.',
     'Drei 5L aufstellen. Die ersten beiden oben mit einem grauen Vierstiftblock verbinden. Zwei schwarze Stifte durch dessen Löcher stecken. Die letzten beiden unten mit dem Doppelstift verbinden. Oben an der dritten 5L den zweiten grauen Block anbringen.', (1, -.56, -.82), bank_first)
for z in (5, 3, 1):
    p(32316, 0, 5, 2, z, 'xZy')
p(48989, 71, 5, 1, 4)
for y in (0, 2):
    pin(4.5, y, 4)
p(32138, 71, 5, 3.5, 2, 'zyX')
p(48989, 71, 5, 1, 0)

step('pp. 11–12 · 4–5',
     'Fit the two 7L uprights one hole higher than the 5L. Use a grey block in holes 1 and 3. The touch tab goes between them on long blue pins through 5 and 7. Keep the button up.',
     'Sett de to 7L én åpning høyere enn 5L. Fest en grå blokk i hull 1 og 3. Mellom bjelkene festes trykksensoren med lange blå pinner gjennom 5 og 7. Knappen peker opp.',
     'Поставьте обе 7L на отверстие выше 5L. Серый блок вставьте в 1 и 3. Между балками закрепите датчик касания длинными синими штифтами в 5 и 7. Кнопка смотрит вверх.',
     'Beide 7L ein Loch höher als die 5L ansetzen. Grauen Block in Loch 1 und 3 stecken. Dazwischen den Taster mit langen blauen Stiften in 5 und 7 befestigen. Knopf nach oben.', (1, -.42, -.64), bank_first)
for z in (-1, -3):
    p(32524, 0, 5, 2, z, 'xZy')
p(48989, 71, 5, 0, -2)
for y in (3, 5):
    p(6558, 1, 5, y, -2, 'Zyx')
p(95648, 71, 5, 4, -2, 'ZXy')

step('p. 12 · 6–7',
     'Add the single and triple blocks next to the sensor. Fit the lower ball pin towards the button. Point both black pins towards the EV3. Close with the last 5L.',
     'Legg en enkel og en trippel blokk ved sensoren. Sett den nederste kulepinnen mot knappen. Vend begge svarte pinner mot EV3. Lukk med siste 5L.',
     'Установите одиночный и тройной блоки рядом с датчиком. Нижний шаровой штифт направьте к кнопке, два чёрных штифта к EV3. Закройте последней 5L.',
     'Einfachen und dreifachen Block neben den Sensor setzen. Unteren Kugelstift zum Knopf und beide schwarzen Stifte zum EV3 richten. Mit der letzten 5L schließen.', (.93, -.29, -1), bank_first)
p(87082, 71, 5, 0, -4, 'zxy')
p(48989, 71, 5, 3, -4)
for y in (0, 2):
    pin(4.5, y, -4)
p(6628, 0, 5.5, 4, -4, 'XYz')
p(32316, 0, 5, 2, -5, 'xZy')


trigger_first = len(notes)+1
step('p. 13 · 8',
     'Build the cam lever separately. Set the black ball under the short red link. Insert the grey ball axle and the red 2L. Fit both black cams on the 2L. Pass the stopped 4L through their centres and the first red upright. Insert the grey 5L at the top.',
     'Lag kamspaken separat. Sett den svarte kulen under det korte røde leddet. Sett inn grå kuleaksel og rød 2L. Tre begge kammer på 2L. Før 4L med stopp gjennom midten og første røde arm. Sett grå 5L øverst.',
     'Соберите рычаг отдельно. Поставьте чёрный шарик под красным звеном. Вставьте серую ось с шариком и красную 2L. Наденьте оба кулачка на 2L. Проведите 4L с упором через их центры и первую стойку. Вставьте серую 5L сверху.',
     'Nockenhebel separat bauen. Schwarze Kugel unter das kurze rote Glied setzen. Graue Kugelachse und rote 2L einsetzen. Beide Nocken auf die 2L stecken. 4L mit Anschlag durch die Mitten und den ersten roten Arm schieben. Graue 5L oben einsetzen.', (1, -.48, -.9), trigger_first)
# Inferred lever limit: the 9 LDU web of the red arm touches
# the frame corner 10 LDU above and 30 LDU ahead of the pivot.
rock = -degrees(acos(9/hypot(30, 10)) - atan2(10, 30))
def rocker(pid, colour, x, dy, dz, axis):
    c, s = cos(radians(rock)), sin(radians(rock))
    p(pid, colour, x, -1+c*dy-s*dz, -2+s*dy+c*dz, tilt(axis, rock))

rocker(32184, 4, 6, 1, -1, 'xZy')
rocker(6628, 0, 6, 1.5, -1, 'Yxz')
rocker(2736, 71, 6.5, 1, -2, 'XYz')
rocker(32062, 4, 6.5, 1, 0, 'xyz')
for x in (6.75, 7.25):
    rocker('6575b', 0, x, 0, 0, 'Zyx')
rocker(87083, 72, 5.6, 0, 0, 'xyz')
rocker(32184, 4, 6, -1, 0, 'xyz')
rocker(32073, 71, 4, -2, 0, 'xyz')

step('pp. 13–14 · 9',
     'Slide the stopped axle through the grey eye between the tall uprights. Add the second red arm behind it. Loop the elastic between the outer balls. Press all four mounting pins into the EV3 opposite the neck.',
     'Skyv akselen med stopp gjennom det grå øyet mellom de høye bjelkene. Fest den andre røde armen bak. Legg strikken rundt de ytre kulene. Trykk de fire festepinnene i EV3 på motsatt side av halsen.',
     'Проденьте ось с упором в серое отверстие между стойками. Добавьте второй красный рычаг сзади. Натяните резинку между внешними шариками. Вставьте четыре штифта в EV3 напротив грифа.',
     'Achse mit Anschlag durch die graue Öse zwischen den hohen Balken führen. Zweiten roten Arm dahinter aufsetzen. Gummi um die äußeren Kugeln legen. Die vier Haltestifte gegenüber dem Hals in den EV3 drücken.', (1, -.55, -.75), bank_first)
rocker(32184, 4, 4, -1, 0, 'xyz')


drive_first = len(notes)+1
step('p. 15 · 1–3',
     'Start the motor unit separately. Fit four black pins in the two ends of a 5×7 frame. Add two black pins through the face and three long blue pins as shown. Fit a red block to each black pin on the face.',
     'Bygg motorfestet separat. Fest fire svarte pinner i endene av en 5×7-ramme. Sett to svarte og tre lange blå pinner gjennom rammen som vist. Fest en rød blokk på hver svart pinne i front.',
     'Соберите опору мотора отдельно. Вставьте четыре чёрных штифта в торцы рамы 5×7. Сбоку вставьте два чёрных и три синих штифта. На два боковых чёрных наденьте красные блоки.',
     'Motoreinheit separat bauen. Vier schwarze Stifte in die Stirnseiten eines 5×7-Rahmens stecken. Zwei schwarze und drei lange blaue Stifte durch die Vorderseite einsetzen. Je einen roten Block auf die schwarzen Stifte vorn setzen.', (.42, -.52, 1), drive_first)
p(64179, 71, 9, 1, 0, 'yzx')
for x in (5.5, 12.5):
    for y in (0, 2):
        pin(x, y, 0)
for y in (-1, 3):
    pin(6, y, .5, W)
    p(42003, 4, 7, y, 1, 'yXz')
for x, y in ((12, -1), (12, 3), (10, -1)):
    p(6558, 1, x, y, 0, 'Zyx')

step('p. 15 · 4',
     'Slide the medium motor through the opening, output forwards. Turn its mounting tab towards the red blocks. Insert a grey 5L axle through both red crosses and the middle tab hole.',
     'Før den mellomstore motoren gjennom åpningen med utgangen frem. Vend festet mot de røde blokkene. Før en grå 5L-aksel gjennom begge kryss og midtre hull i motorfestet.',
     'Вставьте средний мотор выходом вперёд. Поверните крепление к красным блокам. Проденьте серую ось 5L через оба красных креста и среднее отверстие крепления.',
     'Mittleren Motor mit dem Abtrieb nach vorn durch den Rahmen schieben. Lasche zu den roten Blöcken drehen. Graue 5L-Achse durch beide Kreuze und das mittlere Laschenloch führen.', (.56, -.73, 1), drive_first)
p(99455, 71, 10, 1, 3.5, 'YXZ')
p(32073, 71, 8, 1, 1, V)

step('p. 16 · 5',
     'Interlock two grey blocks at right angles. Cap one with a 3L beam on two pins. Fit a black pin below the middle. Press the grey pins into the motor. Link to the frame with a 2×4 angle and blue axle pin.',
     'Koble to grå blokker vinkelrett. Fest en 3L på den ene med to pinner. Sett en svart pinne under midten. Trykk de grå pinnene inn i motoren. Koble til rammen med en 2×4-vinkel og blå akselpinne.',
     'Соедините два серых блока под прямым углом. Закройте один балкой 3L на двух штифтах. Вставьте снизу в центр чёрный штифт. Серые штифты вдавите в мотор. Соедините с рамой уголком 2×4 и синей полуосью.',
     'Zwei graue Blöcke rechtwinklig verbinden. Mit zwei Stiften eine 3L aufsetzen. Mittig unten einen schwarzen Stift einsetzen. Graue Stifte in den Motor drücken. Mit 2×4-Winkel und blauem Achsstift am Rahmen befestigen.', (.68, .85, 1), drive_first)
p(48989, 71, 10, 3, 3, 'zxy')
p(48989, 71, 10, 3, 4, 'Yxz')
for x in (9, 11):
    pin(x, 2.5, 4, V)
p(32523, 0, 10, 2, 4, BX)
pin(10, 3.5, 3, V)
p(43093, 1, 9, 3.5, 0, V)
p(32140, 0, 9, 4, 0, 'xyz')


step('p. 17 · 6',
     'Use three grey 3L axles. Join the two bends between red links. Put black pins through the round holes and fit a 3L beam across them. Use the last axle to fit the short bend to the motor. Raise the handle about 10° before mounting.',
     'Bruk tre grå 3L-aksler. Koble de to knekkene mellom røde ledd. Sett svarte pinner i de runde hullene og en 3L over dem. Fest den korte knekken til motoren med siste aksel. Løft spaken ca. 10° før montering.',
     'Возьмите три серые оси 3L. Соедините изгибы между красными звеньями. Вставьте чёрные штифты в круглые отверстия и наденьте на них балку 3L. Последней осью закрепите короткий изгиб на моторе. Перед монтажом поднимите рычаг примерно на 10°.',
     'Drei graue 3L-Achsen nehmen. Die beiden Knicke zwischen roten Gliedern verbinden. Schwarze Stifte durch die Rundlöcher führen und eine 3L aufstecken. Den kurzen Knick mit der letzten Achse am Motor befestigen. Hebel vor der Montage um etwa 10° anheben.', (.38, -.42, 1), drive_first)
# Show the raised handle. Turn the physical hub to match the shaft.
# The axle, both bends and the splice turn together about the motor.
lift = radians(10)
def raised(position):
    x, y, z = position
    return (10+(x-10)*cos(lift)-(y-1)*sin(lift),
            1+(x-10)*sin(lift)+(y-1)*cos(lift), z)

def handle(pid, colour, x, y, z, axis):
    p(pid, colour, *raised((x, y, z)), spin(axis, lift))

bend = asin(.8)
handle(4519, 71, 10, 1, 4, W)
handle(32348, 0, 10, 1, 4, 'YzX')
handle(32271, 0, -3.2, -4.6, 4, 'yzx')
for x, y in ((5.2, -1.4), (4, -3)):
    handle(4519, 71, x, y, 4, spin(W, bend))
for z in (5, 3):
    handle(32184, 4, 4.6, -2.2, z, spin('zxy', bend))
    handle(2780, 0, 4.2, -1.9, z, spin(V, bend))
handle(32523, 0, 3.8, -1.6, 4, spin('xyz', bend))

step('pp. 18–19 · 7–10',
     'Fit a black T on the axle and two grey pins. Fit white panels on both sides of the two top pins, smooth faces up and round sockets towards the rim. Press the frame end into the two middle holes in the sensor rack.',
     'Fest en svart T på akselen og de to grå pinnene. Sett hvite paneler på begge sider av de to øvre pinnene med glatt side opp og runde hull mot kanten. Trykk rammeenden inn i de to midtre hullene i sensorfestet.',
     'Закрепите чёрную Т-балку на оси и двух серых штифтах. Установите белые панели с двух сторон верхних штифтов гладкой стороной вверх, круглыми гнёздами к ободу. Вставьте торец рамы в два средних отверстия опоры датчика.',
     'Schwarzes T auf die Achse und die zwei grauen Stifte drücken. Weiße Blenden beidseits auf die oberen Stifte stecken, glatte Seiten nach oben und runde Ösen zum Rand. Rahmenende in die beiden mittleren Löcher am Sensorträger drücken.', (.7, -.46, 1), bank_first)
p(60484, 0, 10, 1, 5, 'xZy')
p(64391, 15, 10, -2, 1, 'yXz')
p(64683, 15, 10, -2, -1, 'YXZ')


step('p. 20 · 11',
     'Turn the guitar over. Put a double bend on each side of the 9L. Use the blue pins in the end of the beam and the bottom of the frame, then insert a grey 3L axle through both crosses and the 9L.',
     'Snu gitaren. Legg en dobbeltknekk på hver side av 9L. Bruk de blå pinnene i bjelkeenden og nederst i rammen. Sett en grå 3L-aksel gjennom begge kryss og 9L.',
     'Переверните гитару. Поставьте по изогнутой балке с обеих сторон 9L. Зафиксируйте синими штифтами на конце балки и снизу рамы. Вставьте серую ось 3L через оба креста и 9L.',
     'Gitarre umdrehen. Beidseits der 9L einen Doppelknick aufstecken. Blaue Stifte am Balkenende und unten am Rahmen nutzen. Eine graue 3L-Achse durch beide Kreuze und die 9L führen.', (.48, .64, 1))
for s in both:
    p(32009, 0, 12, 6, s, 'YZx')
p(4519, 71, 4, 6, 0, W)

rim_first = len(notes)+1
step('p. 21 · 1–2',
     'Start the rim separately. Stand two grey 5L axles in a red bridge. Slide on two bends by the crosses at the long ends. Put black pins in holes 2 and 4 from each axle. Join one pair with a 3L. Leave the other pair exposed.',
     'Lag kanten separat. Sett to grå 5L-aksler i en rød bro. Tre på to knekkbjelker ved kryssene i de lange endene. Sett svarte pinner i hull 2 og 4 telt fra hver aksel. Koble ett par med 3L og la det andre stå åpent.',
     'Соберите обод отдельно. В красную перемычку вставьте две серые оси 5L. Наденьте длинные концы изогнутых балок. Считая от осей, вставьте чёрные штифты в отверстия 2 и 4. Соедините одну пару балкой 3L, вторую оставьте открытой.',
     'Rand separat bauen. Zwei graue 5L-Achsen in eine rote Brücke stellen. Beide Knicke mit den langen Enden aufstecken. Von jeder Achse aus schwarze Stifte in Loch 2 und 4 setzen. Ein Paar mit einer 3L verbinden, das andere frei lassen.', (.76, .52, 1), rim_first)
p(32184, 4, 13, 4, 0, 'yzx')
for s in both:
    p(32073, 71, 13, 2, s, V)
    p(32009, 0, 13, 3, s*9, 'XYz' if s > 0 else 'XyZ')
    for z in (2, 4):
        pin(13, 3.5, s*z, V)
p(32523, 0, 13, 4, -3)

step('pp. 21–22 · 2–4',
     'Fit a second red bridge. Match the bends in the lower layer with two more. Lock the axles with the last bridge. Keep the three round centre holes facing the frame.',
     'Sett på den andre røde broen. Legg to knekkbjelker over de første. Lås akslene med den siste broen. Vend de tre runde midtre hullene mot rammen.',
     'Установите вторую красную перемычку. Повторите слой из двух балок. Закрепите оси последней перемычкой. Поверните три круглых средних отверстия к раме.',
     'Zweite rote Brücke aufsetzen. Zwei gleiche Knicke über den ersten anbringen. Achsen mit der letzten Brücke sichern. Die drei runden Mittellöcher zum Rahmen drehen.', (.76, -.66, 1), rim_first)
p(32184, 4, 13, 2, 0, 'yzx')
for s in both:
    p(32009, 0, 13, 1, s*9, 'XYz' if s > 0 else 'XyZ')
p(32184, 4, 13, 0, 0, 'yzx')

step('pp. 23–24 · 12–13',
     'Fit the top two red bridges to the frame pins. The two exposed black pins should be next to the grey motor pin. Press the black T over all three from below.',
     'Trykk de to øverste røde broene på rammepinnene. De frie svarte pinnene skal være ved siden av den grå motorpinnen. Fest svart T på alle tre fra undersiden.',
     'Наденьте две верхние красные перемычки на штифты рамы. Два свободных чёрных штифта должны оказаться у серого штифта мотора. Соедините все три снизу чёрной Т-балкой.',
     'Die beiden oberen roten Brücken auf die Rahmenstifte setzen. Beide freien schwarzen Stifte liegen neben dem grauen Motorstift. Das schwarze T von unten auf alle drei drücken.', (.66, 1, .63), drive_first)
p(60484, 0, 11, 4, 3, 'Zyx')


rib_first = len(notes)+1
step('pp. 25, 27 · 1',
     'Start the two sides with one bend each, as mirror images. Fit the blue axle end under the long tip of each lower bend. Count the tip as hole 1. Put a grey double pin into holes 4 and 5 from above.',
     'Begynn med én knekkbjelke på hver side, speilvendt. Sett den blå akselenden inn under den lange spissen på hver nedre knekkbjelke. Tell spissen som hull 1. Sett en grå dobbeltpinne i hull 4 og 5 ovenfra.',
     'Начните с одной изогнутой балки с каждой стороны. Расположите их зеркально. Вставьте снизу синюю полуось в длинный конец каждой нижней балки. Считая от конца как от первого отверстия, установите сверху двойной штифт в отверстия 4 и 5.',
     'Mit je einem Knickträger pro Seite spiegelbildlich beginnen. Blaues Achsende von unten in die lange Spitze jedes unteren Knicks stecken. Spitze als Loch 1 zählen. Grauen Doppelstift von oben in Loch 4 und 5 stecken.', (.41, -.75, -1), rib_first)
# Five intervals from the sleeve to the rim eye. (4.8, 1.4)/5 fixes the yaw.
def yaw(axis, side):
    a = basis(axis)
    c, s = .96, .28*side
    return (tuple(c*x-s*z for x, z in zip(a[:3], a[6:])) + a[3:6]
            + tuple(s*x+c*z for x, z in zip(a[:3], a[6:])))

def rib(s, y):
    p(32009, 0, 11.88, y, 9.84*s, yaw('Zyx' if s > 0 else 'zYx', s))

for s in both:
    rib(s, 2)
    p(43093, 1, 4.2, 2.5, 7.6*s, yaw('Yxz', s))
    p(32138, 71, 7.56, 1, 8.58*s, yaw(V, s))

step('pp. 25, 27 · 2–3',
     'Attach the upper bends to the grey pins. At each long end, fit a red 2L axle and white tooth. Point both teeth towards the neck. Turn the hollow faces up.',
     'Fest de øvre knekkbjelkene på de grå pinnene. Sett en rød 2L-aksel og en hvit tann på hver lange ende. Vend begge tenner mot halsen. Vend hulrommene opp.',
     'Поставьте верхние балки на серые штифты. На каждый длинный конец установите красную ось 2L и белый зубец. Оба зубца направьте к грифу. Поверните выемки вверх.',
     'Obere Knicke auf die grauen Stifte setzen. An beiden langen Enden je eine rote 2L-Achse und einen weißen Zahn aufsetzen. Beide Zähne zum Hals richten. Die Vertiefungen müssen nach oben zeigen.', (.55, -.82, -1), rib_first)
for s in both:
    rib(s, 0)
    p(32062, 4, 4.2, -.5, 7.6*s, yaw(V, s))
    p(41669, 15, 4.2, -1, 7.6*s, yaw('zYx', s))

step('pp. 26, 28 · 14–15',
     'Interleave the side pairs with the rim. Slide the blue pins into the grey sleeves. Insert each dark 4L axle from above through hole 6 and the short tips of the rim.',
     'Flett sideparene inn i kanten. Trykk de blå pinnene i de grå hylsene. Sett hver mørke 4L-aksel ovenfra gjennom hull 6 og de korte spissene i kanten.',
     'Вставьте боковые пары между слоями обода. Прижмите синие штифты к серым муфтам. Сверху проведите каждую тёмную ось 4L через отверстие 6 и короткие концы обода.',
     'Seitenpaare mit den Randlagen verzahnen. Blaue Stifte in die grauen Hülsen drücken. Jede dunkle 4L-Achse von oben durch Loch 6 und die kurzen Randspitzen führen.', (.7, -.86, -.87))
for s in both:
    p(87083, 72, 9, 1.4, 9*s, 'Yxz')


def wing(s, out, y, inward):
    return (-8.4+.6*out+.8*inward, y, s*(5.8+.8*out-.6*inward))

def local(axis, s):
    a = basis(axis)
    return (tuple(-.6*x+.8*z for x, z in zip(a[:3], a[6:]))
            + tuple(s*y for y in a[3:6])
            + tuple(s*(-.8*x-.6*z) for x, z in zip(a[:3], a[6:])))

horn_first = len(notes)+1
step('pp. 29, 31 · 1–2',
     'Make one short wing and one long wing. Join matching panel halves with black pins at the ends of the three-hole strips. Push two long blue pins through the adjacent holes at the base of each wing.',
     'Bygg én kort og én lang vinge. Fest like lange paneler sammen med svarte pinner i endene av trehullslistene. Sett to lange blå pinner i nabohullene ved foten av hver vinge.',
     'Соберите одно короткое и одно длинное крыло. Соедините равные панели чёрными штифтами в крайних отверстиях планок с тремя отверстиями. У основания каждого крыла рядом вставьте два длинных синих штифта.',
     'Einen kurzen und einen langen Flügel bauen. Passende Hälften mit schwarzen Stiften an den Enden der Dreierleisten verbinden. Zwei lange blaue Stifte in die benachbarten Löcher am Ansatz jedes Flügels setzen.', (.66, 1, -.47), horn_first)
for s in both:
    p(64683 if s > 0 else 64393, 15, *wing(s, 1, -1, 1), local('YXZ', s))
    for r in (-1, -3):
        pin(*wing(s, 1.5, -1, r), local('xyz', s))
    p(64391 if s > 0 else 64681, 15, *wing(s, 2, -1, 1), local('yxZ', s))
    for d in (1, 2):
        p(6558, 1, *wing(s, d, 0, 1), local(W, s))

step('pp. 29, 31 · 3–4',
     'Put red blocks on both sides of the blue pins. Use a red 2L in the outer cross, a blue axle pin in the inner one. Fit a 4×4 bend.',
     'Sett røde blokker på begge sider av de blå pinnene. Bruk rød 2L i ytterste kryss og blå akselpinne i det innerste. Fest en 4×4-knekk.',
     'Установите красные блоки с обеих сторон синих штифтов. Во внешний крест вставьте красную ось 2L, во внутренний синюю полуось. Закрепите изгиб 4×4.',
     'Rote Blöcke beidseits auf die blauen Stifte setzen. Rote 2L in das äußere Kreuz, blauen Achsstift in das innere stecken. 4×4-Knick aufsetzen.', (.6, 1, .4), horn_first)
for s in both:
    for d in (0, 2):
        p(42003, 4, *wing(s, 1, 0, d), local('yXz', s))
    p(32062, 4, *wing(s, 0, .5, 0), local(V, s))
    p(43093, 1, *wing(s, 0, .5, 2), local('Yxz' if s > 0 else V, s))
    p(32348, 0, *wing(s, 0, 1, 0), local('xyz', s))

step('pp. 30, 32 · 16–17',
     'On each wing put two black pins in the round holes past the elbow. Push them into the holes under the red neck bridges. Fit the short wing beside outputs A–D and the long wing beside inputs 1–4.',
     'Sett to svarte pinner i de runde hullene etter knekken på hver vinge. Trykk dem inn i hullene under de røde halsbroene. Fest den korte vingen ved utgangene A–D og den lange ved inngangene 1–4.',
     'На каждом крыле вставьте два чёрных штифта в круглые отверстия за изгибом. Вставьте их в отверстия под красными перемычками грифа. Короткое крыло ставьте у выходов A–D, длинное у входов 1–4.',
     'Je Flügel zwei schwarze Stifte in die Rundlöcher hinter dem Knick stecken. Unter den roten Halsbrücken in die Löcher drücken. Kurzen Flügel an den Ausgängen A–D, langen Flügel an den Eingängen 1–4 anbringen.', (-.69, 1, -.51))
for s in both:
    for z in (2, 3):
        pin(-6, .5, s*z, V)


extension_first = len(notes)+1
step('pp. 33–34 · 1–2',
     'Overlap the black 13L and red 11L by two holes. Count the black beam from the overlap and the red beam from its free end. Fit blue pins in 3, 7, 9 and 13 on black and 5, 7, 10 and 11 on red.',
     'La svart 13L og rød 11L overlappe to hull. Tell fra overlappen på svart og fra den frie enden på rød. Sett blå pinner i 3, 7, 9 og 13 på svart og 5, 7, 10 og 11 på rød.',
     'Наложите чёрную балку 13L и красную 11L с перекрытием в два отверстия. На чёрной считайте от перекрытия, на красной от свободного конца. Вставьте синие штифты в 3, 7, 9 и 13 на чёрной, в 5, 7, 10 и 11 на красной.',
     'Schwarze 13L und rote 11L um zwei Löcher überlappen lassen. Bei Schwarz vom überlappten Ende zählen, bei Rot vom freien Ende. Blaue Stifte bei Schwarz in 3, 7, 9 und 13 stecken, bei Rot in 5, 7, 10 und 11.', (.58, -.8, -1), extension_first)
p(41239, 0, -44, 0, 1, 'yzx')
for x in (-48, -44, -42, -38):
    p(6558, 1, x, 0, 0, 'Zyx')
p(32525, 4, -54, 0, 0, 'yzx')
for x in (-55, -53, -50, -49):
    p(6558, 1, x, 0, 0, 'Zyx')

step('pp. 35–36 · 3–4',
     'Continue the middle with 5L, a red bush on a grey 3L axle, then 13L. Add another 13L opposite the first and fit four more blue pins.',
     'Fortsett i midten med 5L, en rød bøssing på en grå 3L-aksel og så 13L. Sett en ny 13L mot den første, og legg til fire blå pinner.',
     'Продолжите середину балкой 5L, красной втулкой на серой оси 3L и балкой 13L. Добавьте 13L напротив первой и четыре синих штифта.',
     'In der Mitte mit 5L, roter Buchse auf grauer 3L-Achse und 13L fortfahren. Eine weitere 13L gegenüber der ersten anbringen. Vier blaue Stifte einsetzen.', (.54, -.79, -1), extension_first)
p(32316, 0, -46, 0, 0, 'yzx')
p(4519, 71, -43, 0, 0, W)
p(3713, 4, -43, 0, 0)
p(41239, 0, -36, 0, 0, 'yzx')
p(41239, 0, -44, 0, -1, 'yzx')
for x in (-37, -35, -34, -30):
    p(6558, 1, x, 0, 0, 'Zyx')

step('pp. 37–38 · 5–6',
     'Add a 3L beam on each side. Extend one side with 15L. Pin the 5L in the middle at both ends. Leave the other side open.',
     'Fest en 3L på hver side. Forleng én side med 15L. Fest 5L i midten med en pinne i hver ende. La den andre siden stå åpen.',
     'Прикрепите по балке 3L с каждой стороны. Удлините одну сторону балкой 15L. Закрепите среднюю 5L по краям. Оставьте вторую сторону открытой.',
     'Beidseits eine 3L ansetzen. Eine Seite mit 15L verlängern. Die mittlere 5L an beiden Enden feststecken. Die andere Seite offen lassen.', (-.26, -.57, -1), extension_first)
for s in both:
    p(32523, 0, -36, 0, s, 'yzx')
p(32278, 0, -27, 0, 1, 'yzx')
for x in (-29, -25):
    p(6558, 1, x, 0, 0, 'Zyx')
p(32316, 0, -27, 0, 0, 'yzx')


carriage_first = len(notes)+1
step('p. 39 · 1–3',
     'Make the slider separately. Put short black pins in both ends of a 5L. Fit the 2×4 corners with the short legs pointing out. Put axle pins in the crosses and four long pins through the other end.',
     'Bygg glideren separat. Sett korte svarte pinner i endene av en 5L. Fest 2×4-vinklene med korte armer utover. Sett akselpinner i kryssene og fire lange pinner i motsatt ende.',
     'Соберите ползунок отдельно. Вставьте короткие чёрные штифты по краям 5L. Установите уголки 2×4 короткими сторонами наружу. В кресты вставьте полуоси, с другой стороны четыре длинных штифта.',
     'Schieber separat bauen. Kurze schwarze Stifte in beide Enden einer 5L stecken. 2×4-Winkel mit kurzen Armen nach außen aufstecken. Achsstifte in die Kreuze und vier lange Stifte am anderen Ende einsetzen.', (.8, -.73, -1), carriage_first)
p(32316, 0, -34, 1, 0)
for s in both:
    pin(-34, .5, 2*s, V)
    p(32140, 0, -36, 0, 2*s, 'Zyx' if s < 0 else 'zYx')
    p(43093, 1, -36, -.5, 2*s, V)
    for z in (2, 3):
        p(6558, 1, -33, 0, s*z, V)

step('p. 39 · 4–5',
     'Cap the four long pins with the two 7L beams. Put the other 5L over the axle pins. Add the four top pins. Join the two white panels with one black pin before pressing them down.',
     'Sett to 7L på de fire lange pinnene. Legg den andre 5L over akselpinnene. Fest fire pinner oppå. Koble de hvite panelene med én svart pinne før du trykker dem ned.',
     'Соедините четыре длинных штифта двумя балками 7L. Наденьте вторую 5L на полуоси. Поставьте четыре штифта сверху. Соедините белые панели одним чёрным штифтом и прижмите их.',
     'Die vier langen Stifte mit beiden 7L schließen. Zweite 5L auf die Achsstifte setzen. Vier Stifte oben einsetzen. Die weißen Blenden mit einem schwarzen Stift verbinden und aufdrücken.', (.68, -.84, -1), carriage_first)
for y in both:
    p(32524, 0, -33, y, 0)
p(32316, 0, -36, -1, 0)
for x in (-36, -33):
    for z in both:
        pin(x, -1.5, z, V)
p(64391, 15, -36, -2, -3, 'xyz')
pin(-34.5, -4, -2)
p(64683, 15, -33, -2, -3, 'xyz')

step('pp. 40–41 · 7, 18',
     'Slide the carriage over the red end first. Attach both long panels to the protruding pins. Join the neck and close its open side with a 15L. Slide towards the infrared window without forcing it.',
     'Tre glideren på fra den røde enden først. Fest begge lange paneler på pinnene. Sett sammen halsen og lukk siden med en 15L. Skyv mot IR-vinduet uten å bruke makt.',
     'Сначала наденьте ползунок с красного конца. На выступающие штифты закрепите длинные панели. Соедините гриф и закройте его балкой 15L. Плавно сдвиньте ползунок к ИК-окну.',
     'Zuerst den Schieber vom roten Ende her aufschieben. Beide langen Blenden auf die vorstehenden Stifte drücken. Hals zusammenfügen und mit einer 15L schließen. Sanft zum IR-Fenster schieben.', (.31, -.82, -1))
p(64393, 15, -51, 0, 1, 'yZX')
p(64681, 15, -51, 0, -1, 'YzX')
p(32278, 0, -27, 0, -1, 'yzx')


stand_first = len(notes)+1
step('pp. 42–44 · 19–20, 2',
     'Connect the 25 cm leads. IR goes to 4, touch to 1 and the motor to D. Keep the cables clear of the handle. Start the stand separately. Lay a 5×11 frame flat. Push three black pins out of each side at the two ends and in the centre.',
     'Koble til 25 cm kablene. Sett IR i 4, trykksensor i 1 og motor i D. Hold kablene unna spaken. Bygg stativet separat. Legg en 5×11-ramme flatt. Sett svarte pinner utover i begge ender og i midten på hver side.',
     'Подключите кабели 25 см. ИК-датчик к 4, датчик касания к 1, мотор к D. Уберите провода от рычага. Соберите подставку отдельно. Положите раму 5×11 плашмя. На каждой стороне вставьте чёрные штифты наружу по краям и в центре.',
     '25-cm-Kabel anschließen. IR an 4, Taster an 1 und Motor an D. Kabel vom Hebel fernhalten. Ständer separat beginnen. 5×11-Rahmen flach hinlegen. Auf jeder Seite schwarze Stifte an beiden Enden und in der Mitte nach außen einsetzen.', (.8, -.82, -1), stand_first)
p(64178, 71, 32, 6, 0)
for s in both:
    for z in (-5, 0, 5):
        pin(32+s*2.5, 6, z)

step('pp. 44–45 · 3–4',
     'Push a bent 3×7 onto the front and middle pins on each side. Put the axle ends of the blue pins into both crosses. Overlap the sloping legs at two holes. Key the lower pin into the tall beam.',
     'Trykk en knekt 3×7 på fremre og midtre pinne på hver side. Trykk de blå akselendene i kryssene. La to hull i skrådelene overlappe. Sett nederste akselende i den høye bjelken.',
     'С каждой стороны установите изогнутую балку 3×7 на передний и средний штифты. Вставьте синие полуоси в кресты. Совместите по два отверстия наклонных концов. Нижнюю полуось вставьте крестом в стойку.',
     'Je eine geknickte 3×7 auf den vorderen und mittleren Stift stecken. Die Achsenden der blauen Stifte in die Kreuze stecken. Die Schrägen um zwei Löcher überlappen. Unteres Achsende in die hohe Strebe stecken.', (.92, -.52, -.74), stand_first)
for s in both:
    x = 32+s*3
    p(32271, 0, x, 6, 1, 'YXZ')
    p(43093, 1, x+s*.5, 6, 1, 'XYz' if s > 0 else 'xyz')
    p(43093, 1, x+s*.5, 4.4, -6.2, tilt('XYz' if s > 0 else 'xyz', -degrees(asin(.8))))
    p(43093, 1, x+s*.5, 5.2, -5.6, tilt('xyz' if s > 0 else 'XYz', -degrees(asin(.8))))
    p(32271, 0, x+s, -2.16, -5.12, tilt('zxy', -degrees(asin(.28))))

# The rear links use 4, 4 and 6 stud intervals between their pivot holes.
# That triangle determines the slight rake of the posts (cosine rule).
rake = -asin(1/8)
def post(hole):
    return 6-hole*cos(rake), 5-hole*sin(rake)

step('pp. 46–48 · 5–7',
     'Pin the red 11L posts to the rear corners. Join the second frame to holes 1 and 6, counting down. In hole 7 point a black pin out. Let the posts lean back slightly.',
     'Fest røde 11L bak. Fest den andre rammen i hull 1 og 6 ovenfra. La en svart pinne peke ut av hull 7. La stolpene helle litt bakover.',
     'Прикрепите красные стойки 11L сзади. Закрепите вторую раму в отверстиях 1 и 6 сверху. В отверстии 7 направьте чёрный штифт наружу. Слегка наклоните стойки назад.',
     'Rote 11L hinten aufstecken. Zweiten Rahmen in Loch 1 und 6 von oben befestigen. In Loch 7 zeigt ein schwarzer Stift nach außen. Pfosten leicht nach hinten neigen.', (.72, -.56, -1), stand_first)
for s in both:
    p(32525, 4, 32+3*s, *post(5), tilt(BY, degrees(rake)))
    for h in (10, 5):
        pin(32+2.5*s, *post(h))
    pin(32+3.5*s, *post(4))
p(64178, 71, 32, *post(10), tilt(D, degrees(rake)))

step('pp. 49–50 · 8',
     'Use both end holes of each 7L diagonal. Seat one end on the blue pin and the other on the black pin. Check both joints before resting the guitar in the cradle.',
     'Bruk begge endehullene i hver 7L. Fest den ene enden på den blå pinnen og den andre på den svarte. Kontroller begge fester før du legger gitaren på stativet.',
     'Используйте оба крайних отверстия каждой балки 7L. Наденьте один конец на синий штифт, второй на чёрный. Проверьте крепления, прежде чем ставить гитару.',
     'Bei jeder 7L beide Endlöcher nutzen. Ein Ende auf den blauen Stift stecken, das andere auf den schwarzen. Beide Verbindungen prüfen, bevor du die Gitarre auflegst.', (.7, -.48, -1), stand_first)
for s in both:
    p(32524, 0, 32+4*s, (6+post(4)[0])/2, (1+post(4)[1])/2, tilt(BY, -degrees(asin(.75))))


# Home 31313, LEGO inventory 6124045 p. 47. Each row gives a nominal
# LDraw colour, number used and kit capacity for a rigid part.
from collections import Counter
inventory = {
    '2736': (71, 1, 6), '2780': (0, 56, 95),
    '32009': (0, 12, 12), '32062': (4, 5, 12), '32073': (71, 4, 9),
    '32138': (71, 3, 4), '32140': (0, 3, 8), '32184': (4, 12, 17),
    '32271': (0, 7, 12), '32278': (0, 4, 4), '32316': (0, 8, 10),
    '32348': (0, 3, 4), '32523': (0, 5, 12), '32524': (0, 6, 6),
    '32525': (4, 3, 4), '32526': (0, 1, 6), '3713': (4, 1, 9),
    '40490': (0, 1, 8), '41239': (0, 4, 4), '41669': (15, 2, 4),
    '42003': (4, 8, 14), '43093': (1, 15, 28), '44294': (71, 1, 2),
    '4519': (71, 7, 22), '48989': (71, 6, 12), '60484': (0, 2, 4),
    '60485': (71, 1, 1), '62462': (71, 2, 2), '64178': (71, 2, 2),
    '64179': (71, 1, 2), '64391': (15, 3, 3), '64393': (15, 2, 3),
    '64681': (15, 2, 3), '64683': (15, 3, 3), '6558': (1, 38, 38),
    '6575b': (0, 2, 2), '6628': (0, 2, 6), '87082': (71, 1, 6),
    '87083': (72, 3, 4), '95646': (15, 1, 1), '95648': (71, 1, 1),
    '95654': (71, 1, 1), '99455': (71, 1, 1),
}
actual = Counter((line.split()[-1][:-4], int(line.split()[1]))
                 for line in rows if line.startswith('1 '))
assert actual == {(k, c): n for k, (c, n, _) in inventory.items()}
assert all(n <= available for c, n, available in inventory.values())
assert sum(actual.values()) == 246


def at(pid, center, offset=(0, 0, 0), through=None):
    """Locate a local bearing, pin or gear. through is (local axis, world axis)."""
    def transform(m, v):
        return tuple(sum(a*b for a,b in zip(row,v)) for row in (m[:3], m[3:6], m[6:]))
    for line in rows:
        f = line.split()
        if f[0] != '1' or f[14] != str(pid)+'.dat':
            continue
        q = tuple(float(t)/20 for t in f[2:5])
        if dist(q,center) > 1e-5:
            continue
        m = tuple(map(float, f[5:14]))
        if through:
            i,j = through
            assert abs(abs(m[j*3+i])-1) < 1e-6, (pid,q,through)
        return tuple(a+b for a,b in zip(q,transform(m,offset)))
    raise AssertionError((pid, center))

def axis(k, *points):
    """A common line along axis k. Compare both perpendicular coordinates."""
    q = points[0]
    for p0 in points[1:]:
        assert all(abs(p0[j]-q[j]) < 1e-5 for j in range(3) if j != k), (k,q,p0)
X,Y,Z = range(3)




# The USB-A panel faces the neck, the speaker faces the switch rack.
# Inputs and the touch button share the negative Z side.
assert at(95646, (0, 0, 0), (1, 0, 0)) == (1, 0, 0)
assert at(95646, (0, 0, 0), (0, 0, -1)) == (0, 0, -1)
assert at(99455, (10, 1, 3.5), (0, 0, 1)) == (10, 1, 2.5)
for s in both:
    for h in (1, 2):
        axis(X, at(2780, (-4.5, h, 4*s), through=(X, X)),
             at(95646, (0, 0, 0), (-4, h, 4*s), (X, X)))
    for h in (0, 2):
        axis(X, at(2780, (4.5, h, 4*s), through=(X, X)),
             at(95646, (0, 0, 0), (4, h, 4*s), (X, X)))
    for x in (-2, 3):
        axis(Y, at(2780, (x, 4.5, 6*s), through=(X, Y)),
             at(95646, (0, 0, 0), (x, 4, 6*s), (Y, Y)))

# The brick's output edge is local +Z. Check wing hand against the
# installed brick and verify both blue axle pins enter the red blocks.
assert at(95646, (0, 0, 0), (0, 0, 1)) == (0, 0, 1)
for side, inner, outer in ((-1, 64393, 64681), (1, 64683, 64391)):
    for panel, offset in ((inner, 1), (outer, 2)):
        tip = at(panel, wing(side, offset, -1, 1), (0, 0, 1), (X, Y))
        assert dist(tip, wing(side, offset, -1, 0)) < 1e-5
    center = wing(side, 0, .5, 2)
    tip = at(43093, center, (1, 0, 0), (X, Y))
    assert dist(tip, wing(side, 0, -.5, 2)) < 1e-5
    axis(Y, tip, at(42003, wing(side, 1, 0, 2), (0, -1, 0), (X, Y)),
         at(32348, wing(side, 0, 1, 0), (0, 0, 2), (Y, Y)))
    key = at(43093, center, (0, 1, 0))
    assert min(dist(key, wing(side, d, .5, 2)) for d in both) < 1e-5

# The two shafts at the foot of the neck pass through the three beam layers.
for s in both:
    for x, y, hole in ((-9, 2, (4, 0, 0)), (-1, 6, (0, 0, -8))):
        axis(Z, at(4519, (x, y, 0), through=(X, Z)),
             at(32009, (-9, 6, s), hole, (Y, Z)))
    # The other two double bends share the 9L at two points and reach
    # the motor frame via its bottom blue pin.
    brace = (12, 6, s)
    for x, pin_id in ((4, 4519), (6, 6558)):
        axis(Z, at(pin_id, (x, 6, 0), through=(X, Z)),
             at(40490, (2, 6, 0), (0, 0, x-2), (Y, Z)),
             at(32009, brace, (0, 0, x-12), (Y, Z)))
    axis(Z, at(32009, brace, (3, 0, 0), (Y, Z)),
         at(6558, (12, 3, 0), through=(X, Z)),
         at(64179, (9, 1, 0), (2, 0, 3), (Y, Z)))

# The 4L pivot clears the grey eye and carries both red arms and both cams.
pivot = at(87083, (5.6, -1, -2), through=(X, X))
axis(X, pivot, at(48989, (5, 0, -2), (0, -1, 0), (X, X)))
c, s = cos(radians(rock)), sin(radians(rock))
for x in (4, 6):
    arm = (x, -1-c, -2-s)
    axis(X, pivot, at(32184, arm, (0, 1, 0), (X, X)))
    axis(X, at(32073, (4, -1-2*c, -2-2*s), through=(X, X)),
         at(32184, arm, (0, -1, 0), (X, X)))
for x in (6.75, 7.25):
    axis(X, pivot, at('6575b', (x, -1, -2), through=(Z, X)))
    axis(X, at(32062, (6.5, -1+c, -2+s), through=(X, X)),
         at('6575b', (x, -1, -2), (0, 1, 0), (Z, X)))
assert at(95648, (5, 4, -2), (0, -2, -4), (Z, Y)) == (7, 0, -2)

# The motor's 5L passes through its middle mounting hole. Both handle
# splices use a 3L shaft through a bent tip and the two outer cross blocks.
axis(Y, at(32073, (8, 1, 1), through=(X, Y)),
     at(99455, (10, 1, 3.5), (0, 2, 2.5), (X, Y)))
axis(Z, at(99455, (10, 1, 3.5), through=(Z, Z)),
     at(4519, (10, 1, 4), through=(X, Z)),
     at(32348, (10, 1, 4), through=(Y, Z)),
     at(60484, (10, 1, 5), through=(Y, Z)))
for sign, key in ((1, at(32348, (10, 1, 4), (2.4, 0, 4.8), (Y, Z))),
                  (-1, at(32271, raised((-3.2, -4.6, 4)), (1.6, 0, 7.2), (Y, Z)))):
    for z in (5, 3):
        axis(Z, key, at(4519, key, through=(X, Z)),
             at(32184, raised((4.6, -2.2, z)), (0, sign, 0), (X, Z)))

for s in both:
    # Follow each closed rim through its alternating four layers.
    side = (11.88, 0, s*9.84)
    for y in (0, 2):
        rib_center = (side[0], y, side[2])
        axis(Y, at(32009, rib_center, (0, 0, -8), (Y, Y)),
             at(62462, (4.2, 3.5, s*7.6), through=(X, Y)),
             at(32271, (-3, 5, s*6), (1.6, 0, 7.2), (Y, Y)))
        axis(Y, at(87083, (9, 1.4, s*9), through=(X, Y)),
             at(32009, rib_center, (0, 0, -3), (Y, Y)),
             at(32009, (13, y+1, s*9), (4, 0, 0), (Y, Y)))
    # Each neck bridge receives one of the two elbow pins.
    for z, hole in ((2, (1.6, 0, 4.2)), (3, (.8, 0, 3.6))):
        axis(Y, at(32184, (-6, 0, s*z), through=(Z, Y)),
             at(2780, (-6, .5, s*z), through=(X, Y)),
             at(32348, wing(s, 0, 1, 0), hole, (Y, Y)))
    # The two stand beams overlap at precisely two sloping bearings.
    x = 32+3*s
    foot = (x, 6, 1)
    upper = (x+s, -2.16, -5.12)
    for a, b, y, z in (((.8, 0, 6.6), (1.6, 0, 7.2), 5.2, -5.6),
                       ((1.6, 0, 7.2), (.8, 0, 6.6), 4.4, -6.2)):
        axis(X, at(32271, foot, a, (Y, X)), at(32271, upper, b, (Y, X)),
             at(43093, (x+.5*s, y, z), through=(X, X)))
    diagonal = (x+s, (6+post(4)[0])/2, (1+post(4)[1])/2)
    axis(X, at(32524, diagonal, (0, 0, 3), (Y, X)), at(32271, foot),
         at(43093, (x+.5*s, 6, 1), through=(X, X)))
    axis(X, at(32524, diagonal, (0, 0, -3), (Y, X)),
         at(32525, (x, *post(5)), (0, 0, 1), (Y, X)),
         at(2780, (x+.5*s, *post(4)), through=(X, X)))


save([.35, -1, -1])
