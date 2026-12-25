"""Independent placement script. Stud coordinates. Positive Y is down."""
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from assembly import part, tilt
info = next(r for r in json.loads((root / '../../../../catalogue.json').read_text(encoding='utf8'))
            if r['id'] == root.name)
rows = ['0 ' + info['profiles'][0]['name'] + ' | static reconstruction',
        '0 Name: model.ldr', '0 Author: ev3-rbf contributors, after ' + info['author'],
        '0 // ' + info['url'], '0 // See AUDIT.md for proposed joints and limitations.']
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

# Proposed bench variant. The two large outputs are transverse to each other.
front = (.38,-.48,-1)
left = (-.77,-.5,-1)
top = (.2,-1,-.4)
across = 'Zyx'
Ybeam = 'xZy'
Xbeam = 'yzx'

step('00:14–00:29',
     'Set EV3 flat with the screen up. In both outer vertical rows on the near side, put black pins in the lower two holes. Hang the white 3×5 angles with their short ends pointing inward. Keep the sockets accessible.',
     'Legg EV3 med skjermen opp. Sett svarte pinner i de to nederste hullene i hver ytre rekke på siden mot deg. Heng hvite 3×5-vinkler med kortendene innover. Hold kontaktene åpne.',
     'Положите EV3 экраном вверх. В двух крайних рядах ближней стенки вставьте чёрные штифты в нижние пары отверстий. Поставьте белые уголки 3×5 короткими концами внутрь. Не закрывайте порты.',
     'EV3 mit Anzeige nach oben hinlegen. An der nahen Seite schwarze Stifte in die unteren zwei Löcher der äußeren Reihen stecken. Weiße 3×5-Winkel mit den kurzen Enden nach innen einhängen. Buchsen freihalten.', front)
p('95646c01', 15, 3, -1, 19, across)
for s in both:
    x = 3+4*s
    for y in (0,1):
        pin(x,y,14.5,W)
    p(32526, 15, x, 4, 14, 'XZY' if s>0 else 'xzY')

step('01:30',
     'Lay the first large motor with the output toward you. Fit two bent white beams to the long side tabs, bends pointing up above the hub. Use a long blue pin in the first round hole before each cross. Fit a grey 9L across the front.',
     'Legg den første store motoren med utgangen mot deg. Fest to knekte hvite bjelker på langsidene med knekkene opp over navet. Bruk en lang blå pinne i første runde hull foran hvert kryss. Fest grå 9L foran.',
     'Поверните первый большой мотор валом к себе. Поставьте по бокам две белые изогнутые балки концами вверх над ступицей. В круглые отверстия перед крестами вставьте длинные синие штифты. Поперёк спереди поставьте серую 9L.',
     'Ersten großen Motor mit Abtrieb nach vorn legen. Zwei geknickte weiße Balken an den seitlichen Laschen befestigen, Knicke über der Nabe nach oben. Je einen langen blauen Stift vor das Kreuz setzen. Grauen 9L vorne quer befestigen.',left,2)
p(95658, 15, -2, 0, 11, 'zyX')
for z in (9,13):
    p(32009, 15, -2, 0, z, 'YzX')
    p(6558, 1, 5, 0, z, W if z==9 else 'Zyx')
p(40490, 71, 4, 0, 8, Xbeam)
for x in (1,4):
    pin(x,0,8.5,W)

step('02:14–03:00',
     'Press a 5L axle into the red hub. Slide on the black 36-tooth wheel, leaving two holes of space to the housing. Cap with a yellow half bush. Bring the rear pin into the right angle on EV3 and tie the left end to the other angle.',
     'Sett en 5L-aksel i det røde navet. Skyv på svart tannhjul med 36 tenner med to hulls avstand til huset. Lås med gul halvbøssing. Fest bakre pinne i høyre vinkel på EV3 og fest venstre ende til den andre vinkelen.',
     'Вставьте ось 5L в красную ступицу. Наденьте чёрную шестерню на 36 зубьев с зазором в два отверстия до корпуса. Закрепите жёлтой полувтулкой. Задний штифт соедините с правым уголком EV3, левый край со вторым уголком.',
     '5L-Achse in die rote Nabe stecken. Schwarzes 36er-Rad mit zwei Löchern Abstand zum Gehäuse aufsetzen. Mit gelber Halbbuchse sichern. Hinteren Stift in den rechten EV3-Winkel stecken und linkes Ende am anderen Winkel befestigen.',front)
p(32073, 71, -2, 0, 8.5, W)
p(32498, 0, -2, 0, 7)
p('32123b', 14, -2, 0, 6.25)
pin(1,0,13.5,W)

step('03:25–04:30',
     'Align the two upright tips above the hub. Pass the 10L axle from the rear through both middle round holes. Add a 12-tooth double bevel in line with the 36. Leave the front end for the arm. Roll the pair slowly to test the three-stud pitch.',
     'Still de to tuppene rett over navet. Før 10L bakfra gjennom de to midtre runde hullene. Sett dobbelt konisk hjul med 12 tenner på linje med 36. La tuppen være fri for armen. Prøv tre hulls senteravstand sakte.',
     'Выровняйте стойки над ступицей. Вставьте ось 10L сзади через средние круглые отверстия. Совместите двойную коническую шестерню на 12 зубьев с большой. Оставьте спереди место для рычага. Проверьте межосевое расстояние в три модуля.',
     'Beide Spitzen über der Nabe ausrichten. 10L von hinten durch die mittleren Rundlöcher führen. 12er-Doppelkegelrad mit dem 36er bündig setzen. Vorn Platz für den Arm lassen. Drei Noppen Achsabstand langsam prüfen.', front)
p(3737, 0, -2, -3, 8.5, W)
p(32270, 0, -2, -3, 7)
p(3713, 4, -2, -3, 8)

step('04:30–06:01',
     'Build the lift separately. Seat the medium motor between two grey 5L side bars. Pin each bar to both round holes in the bottom tab and add a vertical 7L at the front. Hold its output facing you. Keep the cable hole at the rear clear.',
     'Bygg løftet separat. Legg medium motor mellom to grå 5L. Fest hver side i begge runde hull under motoren. Fest en stående 7L foran. Hold utgangen mot deg. La kontakten bak være fri.',
     'Отдельно соберите подъёмник. Зажмите средний мотор между двумя серыми 5L. Соедините их с круглыми отверстиями нижней лапки. Спереди добавьте две вертикальные 7L. Поверните вал к себе. Оставьте доступ к заднему порту.',
     'Hub getrennt bauen. Mittleren Motor zwischen zwei graue 5L setzen. Jede Strebe mit beiden Rundlöchern der unteren Lasche verbinden. Vorn je einen senkrechten 7L anstecken. Abtrieb zu dir drehen. Hintere Buchse frei lassen.',left,5)
p(99455, 71, -2, -8, 3.5)
for s in both:
    x=-2+2*s
    p(32316, 71, x, -6, 6, BZ)
    for z in (5,7):
        pin(x-.5*s,-6,z)
    p(32524, 71, x+s, -6, 4, BY)
    pin(x+.5*s,-6,4)
    p(6558, 1, x,-7,4,'xyz' if s<0 else 'XYz')

step('06:01',
     'Fit a 3L axle and tan bevel to the medium motor. Run a second 5L axle across the front, with the other tan bevel at a right angle. Mesh the toothed faces. Add the lower crosspiece to the end of the sweep axle. Check both axes with the motors off.',
     'Sett 3L-aksel og lyst konisk hjul på middels motor. Før en 5L på tvers med et tilsvarende hjul i rett vinkel. Sett tannsidene mot hverandre. Fest nedre tverrbjelke til svingakselen. Prøv begge aksler med motorene av.',
     'На средний мотор поставьте ось 3L и бежевую коническую шестерню. Спереди поперёк вставьте ось 5L со второй шестернёй под прямым углом. Сведите зубцы. Соедините нижнюю поперечину с осью поворота. Проверьте обе оси без питания.',
     '3L-Achse und helles Kegelrad auf den mittleren Motor stecken. Vorn 5L quer mit dem zweiten Kegelrad im rechten Winkel einsetzen. Zähne zueinander richten. Unteren Querbalken am Ende der Schwenkachse befestigen. Beide Achsen stromlos prüfen.',front)
p(4519, 71, -2, -8, 3.25, W)
p(6589, 19, -2, -8, 1.75, 'XyZ')
p(32073, 71, -3, -8, 1)
p(6589, 19, -2.75, -8, 1, across)
p(32524, 71, -2, -3, 5, Xbeam)
for x in (-5,1):
    pin(x,-3,4.5,W)
p(60483, 0, -2, -3, 4, 'yzx')
pin(-1,-3,4.5,W)

step('06:48',
     'Prepare the second large motor with its red hub facing right. At the upper tab insert two black pins, blue axle pin between them. Fit the black strip and outer 9L with the red foot. Build a white leg down from the lower row and bend its foot toward the hub.',
     'Vend det røde navet på den andre store motoren mot høyre. Sett to svarte pinner og blå akselpinne mellom dem i øvre flik. Fest den svarte listen og ytre 9L med rød fot. Bygg et hvitt ben fra nedre rad med foten mot navet.',
     'Поверните ступицу второго большого мотора вправо. В верхнюю лапку вставьте два чёрных штифта и синий осевой между ними. Добавьте чёрную планку и наружную 9L с красной опорой. От нижнего ряда опустите белую ножку носком к ступице.',
     'Zweite große Motornabe rechts ausrichten. In die obere Lasche zwei schwarze Stifte mit blauem Achsstift dazwischen stecken. Schwarze Leiste und äußeren 9L mit rotem Fuß ansetzen. Weißes Bein unten ansetzen, Fuß zur Nabe richten.', front,7)
p(95658, 15, -9, 0, 0, 'XyZ')
pin(-8.5,-3,2)
p(6558,1,-9,-3,4)
p(60483,0,-10,-3,3,BZ)
p(43093,1,-10.5,-3,3,'XYz')
p(40490,71,-11,0,3,BY)
p(32140,4,-10,1,3,BY)
for y in (2,4):
    pin(-10.5,y,3)
p(43093, 1, -8.5, -3, 3)
p(32523, 0, -8, -3, 3, BZ)
p(32526, 15, -7, 4, 7, 'zXY')
# Attach the leg by the two tab holes seven and nine studs behind the output.
for z in (7,9):
    pin(-7.5,0,z)

step('07:31',
     'Lay the two 15L rails parallel, holes up and three empty rows between. Put a flat 5×7 frame across the left end. Pin both edges into holes 1, 3, 5 and 7 from the left. Lay a third white rail back from the motor foot and tie it to the frame.',
     'Legg to 15L parallelt med hullene opp og tre tomme rader mellom. Sett en flat 5×7-ramme til venstre. Fest begge sider i hull 1, 3, 5 og 7 fra venstre. Legg en tredje hvit skinne bakover fra motorfoten og fest den til rammen.',
     'Положите две 15L отверстиями вверх с тремя свободными рядами между ними. Слева положите раму 5×7. Закрепите края в отверстиях 1, 3, 5 и 7 слева. От ножки мотора пустите назад третью белую балку и соедините с рамой.',
     'Zwei 15L mit Löchern nach oben parallel legen, drei Reihen frei lassen. Links flachen 5×7-Rahmen auflegen. Beide Seiten in Loch 1, 3, 5 und 7 von links befestigen. Dritte weiße Schiene vom Motorfuß nach hinten führen und am Rahmen befestigen.',top,7)
p(64179, 71, -1, 3, 0, across)
for z in (-2,2):
    p(32278, 15, 3, 4, z, BX)
    for x in (-4,-2,0,2):
        pin(x,3.5,z,V)
p(32278, 15, -6, 4, 5, BZ)
pin(-6.5,4,7)
p(60483, 0, -5, 4, 0, 'zXY')
p(43093,1,-5.5,4,0,'XYz')
pin(-4.5,3,0)

step('08:24',
     'Stand another 5×7 frame on its short edge. Fit a grey T halfway up, tail toward the centre. Stand a yellow 3L inside the rear edge. Keep the middle hole open for the spindle.',
     'Reis neste 5×7 på kortsiden. Sett en grå T midt på med skaftet innover. Sett gul 3L loddrett ved bakkanten. Hold midthullet åpent for spindelen.',
     'Поставьте следующую 5×7 на узкий край. Посередине поставьте серую Т-балку ножкой внутрь. У заднего края вертикально поставьте жёлтую 3L. Оставьте центральное отверстие для шпинделя.',
     'Nächsten 5×7 auf seine kurze Seite stellen. Graues T auf halber Höhe mit Fuß nach innen einsetzen. Gelben 3L hinten hochkant stellen. Mittelloch für die Spindel frei halten.',front,9)
p(64179, 71, 8, 0, 0, BY)
p(60484, 71, 9, 0, 0, 'yxZ')
p(32523, 14, 9, 0, 2, BY)
for y in (-1,1):
    for z in (-2,2):
        p(6558,1,9,y,z)

step('09:01',
     'Close the sandwich with the other frame. Bridge the tops and bottoms with red 3L ties in the first holes either side of centre. Press the four short pins in from each side. Test that the two frames stand parallel.',
     'Lukk med siste ramme. Forbind oppe og nede med røde 3L i første hull på hver side av midten. Trykk inn fire korte pinner fra hver side. Kontroller at rammene står parallelt.',
     'Закройте второй рамой. Соедините верх и низ красными 3L по обе стороны от центра. Вставьте по четыре коротких штифта с каждой стороны. Проверьте параллельность рам.',
     'Zweiten Rahmen aufsetzen. Oben und unten rote 3L im ersten Loch beiderseits der Mitte ansetzen. Je vier kurze Stifte eindrücken. Rahmen auf parallelen Stand prüfen.',left,9)
p(64179, 71, 10, 0, 0, BY)
for s in both:
    for t in both:
        p(32523, 4, 9, 4*s, t, BX)
        for x in (8,10):
            pin(x,3.5*s,t,V)

step('10:32',
     'Build the adjuster at the front. Thread a yellow half bush, worm and half bush between two supports on the 7L vertical axle. Top with a black knob. Put the 24-tooth wheel on the transverse axle two studs to its right. Turn the knob gently.',
     'Bygg justeringen foran. Tre gul halvbøssing, snekkeskrue og halvbøssing mellom to støtter på en loddrett 7L. Sett svart ratt øverst. Sett hjul med 24 tenner på tverrakselen to hull mot høyre. Drei forsiktig.',
     'Спереди соберите регулятор. На вертикальную ось 7L между опорами наденьте жёлтую полувтулку, червяк и полувтулку. Сверху закрепите чёрную ручку. Два модуля правее поставьте колесо на 24 зуба. Осторожно поверните ручку.',
     'Versteller vorne bauen. Gelbe Halbbuchse, Schnecke und Halbbuchse auf senkrechter 7L zwischen zwei Stützen einfädeln. Schwarzen Knopf oben aufsetzen. 24er-Rad zwei Noppen rechts auf die Querachse setzen. Vorsichtig drehen.', front,9)
for y in (-2,2):
    p(60483, 0, 8, y, -3, 'XyZ')
    p(43093, 1, 8,y,-2.5,W)
p(44294, 71, 8, -1, -4, V)
p(4716, 71, 8, 0, -4, D)
for y in (-1.25,1.25):
    p('32123b', 14, 8, y, -4, D)
p(32072, 0, 8, -3.5, -4, D)
p('3648b', 72, 10, 0, -4)
p(4519, 71, 10, 0, -3, W)

step('11:33',
     'Start the driven jaw separately. Press the round ends of eight blue axle pins into the 40-tooth wheel, in four adjacent pairs. All crosses face the egg. Pass a black 6L axle into the centre with its end flush on the pin side.',
     'Bygg drivskålen separat. Trykk runde ender på åtte blå akselpinner parvis inn i hjulet med 40 tenner. La alle kryss vende mot egget. Før svart 6L gjennom midten i flukt med hjulflaten mot pinnene.',
     'Отдельно соберите ведущую чашку. Вставьте круглые концы восьми синих штифтов четырьмя парами в колесо на 40 зубьев. Кресты направьте к яйцу. Вставьте чёрную ось 6L в центр заподлицо с лицевой стороной.',
     'Antriebsschale separat bauen. Runde Enden von acht blauen Achsstiften paarweise ins 40er-Rad drücken. Kreuze zum Ei richten. Schwarze 6L-Achse bündig zur Radfläche auf der Stiftseite einschieben.', (1,-.25,-.35),12)
p(3649, 71, -7, 0, 0, across)
p(3706, 0, -9.5, 0, 0)
ring = [(s*.5,t*1.5) for s in both for t in both]
ring += [(z,y) for y,z in ring]
for y,z in ring:
    p(43093, 1, -6.5, y,z,'XYz')

step('12:02',
     'Slide a yellow half bush onto each blue cross. Bridge each pair with one black flexible connector. The four soft faces form a shallow cup. Check that every corner holds equally.',
     'Skyv en gul halvbøssing på hvert blått kryss. Forbind hvert par med ett svart fleksibelt ledd. De fire myke flatene danner en grunn skål. Sjekk likt feste i hvert hjørne.',
     'Наденьте на каждый крест жёлтую полувтулку. Каждую пару соедините чёрной гибкой муфтой. Получится неглубокая чашка. Проверьте, что все четыре опоры держатся одинаково.',
     'Über jedes blaue Kreuz eine gelbe Halbbuchse schieben. Paare mit je einem schwarzen flexiblen Verbinder überbrücken. Die vier weichen Flächen bilden eine flache Schale. Gleichmäßigen Halt prüfen.', (1,-.42,-.61),12)
for y,z in ring:
    p('32123b',14,-6.25,y,z,across)
for s in both:
    p(45590, 0, -5.5, -.5, s*1.5, 'yzx')
    p(45590, 0, -5.5, s*1.5, -.5, 'zYx')

step('12:59',
     'On the other 40-tooth wheel place four tan pins a quarter turn apart, their crosses toward the cup. Run the long axle through the centre. Fit the grey sleeve and red joiner behind the wheel. Leave the right end free to enter the tower.',
     'Sett fire lyse pinner en kvart omdreining fra hverandre på det andre hjulet med 40 tenner. Vend kryssene mot skålen. Før lang aksel gjennom midten. Sett grå hylse og rød skjøt bak. La høyre ende være fri til tårnet.',
     'На второе колесо поставьте четыре бежевых штифта через четверть оборота крестами к чашке. Вставьте длинную ось. Сзади наденьте серую втулку и красную муфту. Оставьте правый конец свободным для установки в башню.',
     'Auf dem anderen 40er-Rad vier beige Stifte im Viertelkreisabstand setzen, Kreuze zur Schale. Lange Achse durch die Mitte führen. Graue Hülse und roten Verbinder dahinter setzen. Rechtes Ende für den Turm frei lassen.', left,14)
p(3649, 71, 4, 0, 0, across)
for y,z in ((-.5,-1.5),(1.5,-.5),(.5,1.5),(-1.5,.5)):
    p(3749, 19, 3.5,y,z)
p(3705, 0, 5.5, 0, 0)
p(62462, 71, 5.5, 0, 0)
p(59443, 4, 7.5, 0, 0, across)

step('13:20',
     'Slide the tower onto the ends of the rails. Insert the right spindle through the bearing and couple it to the red sleeve. Fit a stop outside. Push the left jaw into the large motor. Join the bed behind the jaws to the EV3 base. Sight along both centres.',
     'Skyv tårnet på skinneendene. Før høyre spindel gjennom lageret inn i den røde skjøten. Sett en stopp ytterst. Fest venstre skål i stor motor. Koble rammen bak skålene til EV3-foten. Sikt langs de to sentrene.',
     'Сдвиньте башню на концы направляющих. Вставьте правую ось через опору в красную муфту. Снаружи поставьте стопор. Соедините левую чашку с мотором. За чашками соедините основание с EV3. Проверьте соосность.',
     'Turm auf die Schienenenden schieben. Rechte Spindel durchs Lager in die rote Hülse führen und außen sichern. Linke Schale in den Motor schieben. Bett hinter den Schalen mit der EV3-Basis verbinden. Flucht prüfen.',front)
p(32073, 71, 10,0,0)
p(3713,4,11,0,0,across)
p(32140,4,12,0,0,BY)
p(41239,71,5,3,7)
p(32316,71,3,2,13,BX)
p(32523,0,0,3,13,BX)
for x in (-1,7):
    p(42003,0,0 if x<0 else 6,4,13,'zxy' if x<0 else 'ZXy')
    p(43093,1,x,4,13.5,W)
for x in (1,5):
    p(6558,1,x,3,13,V)
pin(0,3.5,13,V)
pin(5,3.5,2,V)

step('13:32–14:02',
     'Make the marker fork separately. Stand the two grey 9L bars parallel. Separate them with yellow 3L bars at holes 2 and 7 from the top. Use long pins through the centres. Pin a white angle alongside the lower bar with the foot pointing forward.',
     'Lag pennegaffelen separat. Sett to grå 9L parallelt. Legg gule 3L mellom dem i hull 2 og 7 ovenfra. Bruk lange pinner i midten. Sett en hvit vinkel på siden nederst med foten fremover.',
     'Отдельно соберите вилку для фломастера. Параллельно поставьте серые 9L. Между ними поставьте жёлтые 3L во второе и седьмое отверстия сверху. Пропустите длинные штифты по центру. Внизу сбоку закрепите белый уголок носком вперёд.',
     'Stifthalter separat bauen. Zwei graue 9L parallel stellen. Gelbe 3L bei Loch 2 und 7 von oben dazwischen legen. Lange Stifte durch die Mitte stecken. Weißen Winkel unten seitlich befestigen, Fuß nach vorn.',left,16)
for x in (-3,-1):
    p(40490, 71, x, -8, -1, BY)
for y in (-11,-6):
    p(32523, 14, -2, y, -1, BZ)
    p(6558, 1, -2, y, -1)
p(32526,15,-4,-8,-1,'ZXy')
for y in (-7,-5):
    pin(-3.5,y,-1)

step('14:12–14:42',
     'Bring the fork to the bevel shaft. Fit the 12-tooth wheel to the outer end and the 20-tooth wheel to the parallel fork axle two holes forward. Hold a light marker vertically against the yellow bridges. Loop an elastic over each end and around the barrel.',
     'Sett gaffelen ved vinkelakselen. Fest 12-tenners hjul ytterst og 20-tenners hjul på parallell aksel to hull foran. Hold en lett tusj loddrett mot de gule broene. Legg strikk over hver ende rundt tusjen.',
     'Подведите вилку к конической передаче. Снаружи насадите шестерню на 12 зубьев, двумя отверстиями ближе на параллельную ось вилки поставьте колесо на 20 зубьев. Прижмите фломастер к жёлтым перемычкам и закрепите резинками сверху и снизу.',
     'Gabel an die Kegelradachse halten. Außen 12er-Rad aufsetzen, zwei Löcher weiter vorn 20er auf die parallele Gabelachse. Leichten Filzstift senkrecht an die gelben Brücken legen. Oben und unten je ein Gummiband um den Schaft legen.',left)
p(32270, 0, -5, -8, 1, across)
p(18575, 0, -5, -8, -1, across)
p(32073, 71, -3, -8, -1)
p(32316, 71, -4, -8, 2, BZ)
pin(-4.5,-8,4)

step('14:52–14:57',
     'Fit the outside spacer. With power off and pen raised, put a practice egg between the jaws. Slide the right spindle in until both ends just touch. Turn by hand and check pen clearance. Sudanov uses A spin, B sweep, C lift. The classroom profile uses A for lift. Check the program before wiring.',
     'Sett på ytre avstandsstykke. Slå av, hev tusjen og sett inn et øvingsegg. Skyv høyre spindel til lett kontakt. Drei for hånd og sjekk klaring til tusjen. Sudanov bruker A rotasjon, B sving og C løft. Skoleprofilen bruker A til løft. Sjekk programmet før tilkobling.',
     'Добавьте наружную втулку. Отключите питание и поднимите фломастер. Вставьте макет яйца и подвиньте правую ось до лёгкого касания. Вручную проверьте вращение и зазор. У Суданова A вращает яйцо, B перемещает, C поднимает фломастер. В учебном профиле подъём на A. Сверьтесь с программой.',
     'Äußere Hülse aufsetzen. Strom aus, Stift anheben und ein Übungsei einlegen. Rechte Spindel bis zur leichten Berührung einschieben. Von Hand drehen und Abstand zur Spitze prüfen. Sudanov nutzt A zum Drehen, B zum Schwenken und C zum Heben. Im Schulprofil hebt A. Vor dem Anschluss Programm prüfen.', front)
p('32123b', 14, -.25, -8, -1, across)
save([.38,-.54,-1])
