"""Independent placement script. Stud coordinates. Positive Y is down."""
from math import radians, sin, cos, hypot, dist, degrees, asin
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from assembly import part, tilt, basis
info = next(r for r in json.loads((root / '../../../../catalogue.json').read_text(encoding='utf8'))
            if r['id'] == root.name)
rows = ['0 ' + info['profiles'][0]['name'] + ' | static reconstruction',
        '0 Name: model.ldr', '0 Author: ev3-rbf contributors, after ' + info['author'],
        '0 // ' + info['url'], '0 // See AUDIT.md for proposed joints and limitations.']
notes = []
both = (-1, 1)
V, W, D = 'yXz', 'zxy', 'xZy'  # pin along Y, pin along Z, gear along Y
BX, BY, BZ = 'zyX', 'Zxy', 'Yxz'  # beam along X, Y or Z
# Straight beams: second local axis through holes, third axis along beam.


def p(pid, colour, x, y, z, axis='xyz'):
    # Coordinates are laid out on the bench from left to right. Show the front
    # with +Z toward us. Use the actual opposite fairing and a proper rotation.
    m = basis(axis) if isinstance(axis, str) else axis
    sym = 1 if pid in (32140, 32526, 32348, 32009, 60483, 60484, 41669) else 0
    if pid in (43093, 32054, 6558, 6587, 87083, 55013):
        sym = 2
    mate = {61070:61071, 61071:61070, 64683:64391, 64391:64683,
            64681:64393, 64393:64681}
    m = tuple(-q if (i < 3) != (i % 3 == sym) else q for i,q in enumerate(m))
    part(rows, mate.get(pid, pid), colour, -20*x, 20*y, 20*z, m)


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

step('pp. 2–3',
     'Count from the left end of the 13L beam. Put pins up through 4 and 6 and the grey block in 7 and 9. Stand the red fork on hole 3 between two 2L links. Join their crosses with a 3L axle.',
     'Tell fra venstre på 13L. Sett pinner opp i 4 og 6 og den grå blokken i 7 og 9. Sett den røde gaffelen ved hull 3 mellom to 2L. Før en 3L-aksel gjennom kryssene.',
     'Слева на балке 13L поставьте штифты вверх в 4 и 6, серый блок в 7 и 9. Поставьте красную вилку у отверстия 3 между двумя звеньями 2L. Соедините кресты осью 3L.',
     'Zähle am 13L von links. Stifte nach oben in 4 und 6, grauer Block in 7 und 9. Setze die rote Gabel an Loch 3 zwischen zwei 2L-Glieder. Verbinde die Kreuze mit der 3L-Achse.')
p(41239, 0, 0, 2, 0, BX)
for x in (-4, -3, -1):
    pin(x, 1.5, 0, V)
p(48989, 71, 1, 1, 0, 'zxy')
for y in (-1, 1):
    p(60483, 0, -4, y, 1, 'XyZ')
p(42003, 4, -4, 0, 2, 'yzx')
p(4519, 71, -4, 0, 1, V)

step('pp. 4–5',
     'Place A socket back, shaft forward between the upright pins. Slide a 3L axle into A. Lock the 3×5 corner across the face with the blue long pin at lower right. At the top use a blue axle pin, cross up, at hole 4 and black at 6.',
     'Sett A med kontakten bak og akselen frem mellom pinnene. Stikk en 3L-aksel i A. Fest 3×5-vinkelen foran med lang blå pinne nederst til høyre. Øverst settes blå akselpinne med krysset opp ved hull 4 og svart ved 6.',
     'Поставьте A разъёмом назад, валом вперёд между штифтами. Вставьте ось 3L в A. Закрепите уголок 3×5 спереди длинным синим штифтом справа внизу. Сверху в позиции 4 поставьте синюю полуось крестом вверх, в 6 — чёрный штифт.',
     'Setze A mit Buchse hinten und Welle vorn zwischen die Stifte. Schiebe die 3L-Achse in A. Befestige den 3×5-Winkel vorn unten rechts mit dem langen blauen Stift. Oben blauen Achsstift mit Kreuz nach oben an Loch 4 und schwarzen Stift an 6 setzen.')
p(99455, 71, -2, 0, .5, 'yxZ')
p(4519, 71, -2, 0, 1, W)
p(32526, 0, -2, -1, 1, 'yzx')
p(6558, 1, 2, 1, 1, W)
pin(-2, -1, .5, W)
pin(2, -1, .5, W)
p(43093, 1, -3, -1.5, 0, 'Yxz')
pin(-1, -1.5, 0, V)

step('pp. 6–9',
     'Press the fork around the output using two blue axle pins. Fit the tan 12t bevel. Feed the stopped 8L axle from the left through fork, tan 20t and black 20t. Check bevel engagement by turning the axle.',
     'Trykk gaffelen rundt utgangen med to blå akselpinner. Monter beige 12t. Skyv 8L med stopp fra venstre gjennom gaffelen, beige 20t og svart 20t. Drei akselen og sjekk inngrepet.',
     'Закрепите вилку вокруг вала двумя синими полуосями. Поставьте бежевую 12-зубую шестерню. Слева проденьте ось 8L с упором через вилку, бежевую и чёрную шестерни по 20 зубьев. Проверьте зацепление вращением.',
     'Drücke die Gabel mit zwei blauen Achsstiften um den Abtrieb. Setze das beige 12er auf. Führe die 8L-Stoppachse von links durch Gabel, beiges und schwarzes 20er. Drehe die Achse zur Eingriffsprobe.',
     (-.56, -.5, 1))
p(87408, 0, -2, 0, .5, 'yZX')
for x in (-3, -1):
    p(43093, 1, x, 0, .5, W)
p(6589, 19, -2, 0, 1.85)
p(55013, 72, -.55, 0, 3, 'XYz')
p('32198a', 19, -1.15, 0, 3, 'Zyx')
p(18575, 0, 0, 0, 3, 'Zyx')

step('p. 10 · 1–3',
     'Trial layout for the folding arm. Put the 5L and 9L rails one stud apart. Run the pivot through hole 3 of the 9L. Set gears at holes 5, 7 and 9 in the order 12, 20, 12. Turn each 12t half a tooth (15°) to offer a gap to a 20t tooth.',
     'Prøv denne armen. La én tapp stå fri mellom 5L og 9L. Før dreieakselen gjennom hull 3 i 9L. Sett 12, 20 og 12 tenner i hull 5, 7 og 9. Drei begge 12t en halv tann (15°) så en tann på 20t passer.',
     'Пробная установка рычага. Оставьте один модуль между балками 5L и 9L. Проведите шарнир через отверстие 3 балки 9L. В отверстиях 5, 7 и 9 установите 12, 20 и 12 зубьев. Поверните обе малые шестерни на ползуба (15°) до зацепления.',
     'Probiere diesen Klapparm. Zwischen 5L und 9L bleibt ein Raster frei. Schwenkachse durch Loch 3 des 9L. Setze 12, 20 und 12 Zähne an Loch 5, 7 und 9. Beide 12er um einen halben Zahn (15°) drehen, bis ein Zahn des 20ers in die Lücke passt.',
     (.8, -1, .5))
p(40490, 0, 1, 0, 5, BZ)
p(32316, 0, -1, 0, 7, BZ)
for z, teeth in [(5, 32270), (7, 18575), (9, 32270)]:
    phase=15 if teeth==32270 else 0
    p(teeth, 0, 0, 0, z, tilt('Zyx',phase))
    p(4519 if z == 5 else 32073, 71, 0, 0, z, tilt('xyz',phase))

step('pp. 10–13',
     'On each 5L gear shaft fit one bent beam outside each rail. Point the straight three-hole runs away from each other. Bend both ends down. Turn each 5L to follow the slanted cross at the tips and join each pair. Fit the red bush and three elbows. From wide open turn the 20t gently. The 12t must turn the other way.',
     'Sett en knekt bjelke utenfor hver skinne på begge 5L-tannhjulsakslene. La de rette delene peke fra hverandre og spissene ned. Vri hver 5L etter de skrå kryssene og bind spissene parvis. Sett på rød bøssing og tre vinkler. Drei 20t forsiktig fra åpen stilling. 12t må gå motsatt vei.',
     'На обе оси 5L с шестернями наденьте по одной изогнутой балке снаружи каждой рейки. Прямые участки направьте врозь, концы вниз. Совместите оси 5L с наклонными крестами и соедините концы попарно. Поставьте красную втулку и три уголка. Из открытого положения слегка поверните 20-зубую шестерню. 12-зубая должна вращаться обратно.',
     'Auf beide 5L-Getriebeachsen je eine Knickstrebe außen pro Schiene stecken. Die geraden Abschnitte voneinander weg, Spitzen nach unten richten. 5L jeweils an den schrägen Kreuzen ausrichten und Spitzen paarweise verbinden. Rote Buchse und drei Winkel aufsetzen. Aus der offenen Lage das 20er vorsichtig drehen. Das 12er muss gegenläufig drehen.')
# Open presentation on p. 13. The opposite 3-stud flats lie along Z.
def jaw(z, turn):
    a = radians(turn-90 if z == 7 else 105-turn*20/12)
    d = 2.4 if z == 7 else -2.4
    return 4.8*cos(a)-d*sin(a), z+4.8*sin(a)+d*cos(a)
for z in (7, 9):
    for x in (-2, 2):
        p(32348, 0, x, 0, z, 'yxZ' if z == 7 else tilt('yXz',15))
    # 32348's distal cross follows the 3:4 bend, independently of shaft phase.
    bend=degrees(asin(.8))
    p(32073, 71, 0, *jaw(z, 0), tilt('xyz',15-bend if z==9 else bend))
p(3713, 4, 2, 0, 3, 'Zyx')
p(4519, 71, 3, 0, 2, V)
for y in both:
    p(6536, 4, 3, y, 2, 'yZX')
p(6536, 4, 3, 0, 2, 'yzx')

def drive(s):
    x = s*6
    p(95658, 15, x, 0, 7, 'yXz' if s > 0 else 'Yxz')
    if s < 0:
        p(32526, 0, -2, 2, -2, 'ZYX')
    else:
        p(32316, 0, 4, 2, -2, BX)
    for z in (-2, 0):
        pin(x, 1.5, z, V)
        pin(x-s, 2.5, z, V)
    p(32523, 0, x-s, 3, -1)
    p(6587, 28, x, 0, -1, V)

step('pp. 14–15',
     'Turn over. On the left large motor fit the tan axle in the middle cross and black pins in both neighbouring holes. Put the rear pin through the 3×5 and the front through the 13L. Add a 3L underneath one hole inboard, with a pin at each end. Add the red stop pin below A.',
     'Snu. Sett beige aksel i midtkrysset på venstre store motor og svarte pinner i nabohullene. Bakre pinne går i 3×5 og fremre i 13L. Sett en 3L under ett hull innenfor, med pinne i hver ende. Sett den røde stoppepinnen under A.',
     'Переверните. В средний крест левого большого мотора вставьте бежевую ось, в соседние отверстия — чёрные штифты. Задний штифт входит в уголок 3×5, передний в 13L. На одно отверстие ближе к центру закрепите снизу балку 3L за концы. Установите красный стопор под A.',
     'Wenden. Beige Achse ins mittlere Kreuz am linken Großmotor und schwarze Stifte in beide Nachbarlöcher stecken. Hinterer Stift durch den 3×5-Winkel, vorderer durch 13L. Ein Loch nach innen darunter ein 3L an beiden Enden anstecken. Roten Stoppstift unter A einsetzen.',
     (-.8, .75, -.8))
drive(-1)
p(32054, 4, 0, 1, -1, 'Yxz')

def frame(s):
    p(64179, 71, s*9, 1, -4, D)
    for x in (s*7, s*11):
        p(6558, 1, x, 0, -4, 'Zyx')
        for y in (2, 4):
            if abs(x) == 7 or (x==11 and y==2):
                p(6558, 1, x, y, -5, 'Zyx')
            else:
                pin(x, y, -4.5, W)
    p(40490, 0, s*11, 3, -5, 'xZy')
    p(32009, 0, s*7, 7, -5, 'Xzy' if s>0 else 'xZy')

step('p. 16',
     'Stand a 5×7 frame behind the socket. Pin its rails to the motor at hole 3 from the top. Fit the 9L outside and bent foot inside on pins at 3 and 5. Check the feet touch one plane.',
     'Sett en 5×7-ramme bak kontakten. Fest sidene i hull 3 ovenfra. Sett 9L ytterst og vinkelfot innerst med pinner i 3 og 5. Føttene skal stå plant.',
     'Поставьте раму 5×7 за разъёмом. Прикрепите стойки к мотору в отверстиях 3 сверху. Установите снаружи 9L, внутри изогнутую опору на штифты 3 и 5. Проверьте общий уровень.',
     'Stelle einen 5×7-Rahmen hinter die Buchse. Befestige die Seiten am Motor in Loch 3 von oben. 9L außen und Knickfuß innen an 3 und 5 anstecken. Füße auf gleiche Höhe prüfen.',
     (-.7, -.45, -1))
frame(-1)

step('p. 17',
     'Join two 2×4 brackets to the end holes of the rear 13L beam. Let the long legs point down. Slide the left bracket over both blue pins and check the beam sits below A.',
     'Fest to 2×4-vinkler i endene av bakre 13L. Langarmene peker ned. Skyv venstre vinkel på begge blå pinner. Bjelken skal ligge under A.',
     'Присоедините уголки 2×4 к концам задней балки 13L длинными плечами вниз. Наденьте левый уголок на оба синих штифта. Балка проходит под A.',
     'Befestige zwei 2×4-Winkel an den Enden des hinteren 13L, lange Arme nach unten. Linken Winkel auf beide blauen Stifte drücken. Der Balken liegt unter A.',
     (.5, -.35, -1))
p(41239, 0, 0, 2, -5, 'yzx')
for s in both:
    p(32140, 0, s*7, 5, -6, 'xzY' if s < 0 else 'XZY')
    pin(s*6, 2, -5.5, W)

step('pp. 18–20',
     'Pin both round touch tabs to the upright 5L and tie it to the leg with the 3×5 angle. Stack both black cams flat under the 36t with the same long direction. Run the two grey shafts through both cams and wheel. Push the middle shaft into the button, add red tips outward and check rebound.',
     'Fest begge runde sensorhull i loddrett 5L og stiv av mot beinet med 3×5. Legg to svarte kammer flatt samme vei under 36t. Før begge grå aksler gjennom kammer og hjul. Sett midtakselen i knappen og røde spisser utover. Sjekk returen.',
     'Прикрепите оба круглых отверстия датчика к вертикальной 5L, свяжите со стойкой уголком 3×5. Положите оба чёрных кулачка вдоль друг друга под шестернёй 36. Проденьте две серые оси сквозь оба кулачка и колесо. Вставьте среднюю ось в кнопку, красные зубцы направьте наружу. Проверьте возврат.',
     'Beide runden Sensorlöcher am senkrechten 5L befestigen und mit 3×5 am Bein abstützen. Beide schwarzen Nocken gleich ausgerichtet unter das 36er legen. Zwei graue Achsen durch beide Nocken und Rad führen. Mittlere Achse in den Taster, rote Spitzen nach außen. Rücklauf prüfen.',
     (-1, -.45, -.7))
p(95648, 71, -12, 1, -3, 'zxy')
p(32526, 0, -15, 1, -6, 'yzx')
pin(-11, 1, -5.5, W)
for y in (0,2):
    p(6558, 1, -12, y, -4, 'Zyx')
p(32316, 0, -12, 1, -5, D)
pin(-12, 1, -5.5, W)

p(4519, 71, -14, -3.5, -3, V)
p(32498, 0, -14, -5, -3, D)
for s in both:
    p(4519, 71, -14+s, -5, -3, V)
    p('6575a', 0, -14, -3.75 if s>0 else -4.25, -3, 'zxy')
    p(32062, 4, -14, -6, -3+s, V)
    p(41669, 4, -14+s, -6, -3, 'Zyx' if s<0 else 'zyX')
    p(41669, 4, -14, -6, -3+s, 'XyZ' if s>0 else 'xyz')

step('pp. 21–23',
     'Mirror the frame, feet, motor tabs and lower 3L tie. Use a straight 5L in place of the 3×5 and fit the tan axle in the middle cross. Count twelve intervals between hubs.',
     'Speil ramme, føtter, motorfester og 3L under. Bruk rett 5L i stedet for 3×5 og sett beige aksel i midtkrysset. Tell tolv mellomrom mellom navene.',
     'Повторите раму, ножки, крепления мотора и нижнюю 3L зеркально. Вместо 3×5 возьмите прямую 5L. Вставьте бежевую ось в средний крест. Между ступицами двенадцать шагов.',
     'Rahmen, Füße, Motorlaschen und unteren 3L-Verbinder spiegeln. Gerade 5L statt 3×5 nehmen und beige Achse ins mittlere Kreuz stecken. Zwölf Abstände zwischen den Naben zählen.',
     (.8, .48, -.8))
frame(1)
drive(1)

step('pp. 24–26',
     'Above each motor put a 2×4 across the front tab with the short leg back. Use a blue 3L in the corner and a short pin next to it for the white guard. Press both round IR tabs into the grey block. Add the vertical 3L and 2L cap, then pin the rear 5L to the leg.',
     'Legg en 2×4 på fremre motorfeste, kortarmen bakover. Bruk blå 3L i hjørnet og en kort pinne ved siden av for den hvite skjermen. Press begge runde IR-fester ned på grå blokk. Sett i loddrett 3L og 2L-lokk, fest bakre 5L til beinet.',
     'Над передним ушком каждого мотора поставьте 2×4 коротким плечом назад. Синий штифт 3L в углу и короткий рядом держат белый щиток. Посадите круглые отверстия ИК-датчика на серый блок. Вставьте вертикальную ось 3L и звено 2L сверху. Соедините заднюю 5L с ножкой.',
     'Je einen 2×4 über die vordere Motorlasche legen, kurzer Arm nach hinten. Blauer 3L in der Ecke und kurzer Stift daneben halten die weiße Blende. Beide runden IR-Laschen auf den grauen Block drücken. Senkrechte 3L und 2L-Kappe einsetzen, hinteren 5L am Bein anstecken.',
     (1, -.54, -.55))
for s in both:
    p(32140, 0, 3*s, -2, 0, 'ZYX' if s < 0 else 'Zyx')
    p(6558, 1, 6*s, -2, 0, V)
    pin(6*s, -2.5, -1, V)
    p(64683 if s < 0 else 64391, 15, 6*s, -3, -3, 'xyz')
p(95654, 71, 14, 1, -5, 'yZX')
p(48989, 71, 14, 2, -5, 'zxy')
p(4519, 71, 14, .5, -5, V)
p(60483, 0, 14, -1, -5, 'zyX')
p(32316, 0, 12, 2, -6, 'yzx')
pin(13, 2, -5.5, W)

step('pp. 27–30',
     'Stand each grey block with pegs up and down. Join its side to the lower bent beam with a black pin and blue axle pin, cross end in the beam tip. Overlap the long legs by seven holes. At each end a blue axle pin goes cross into cross. Seat the blocks on the corners and 13L tie beneath. Route two 25 cm sensor cables behind.',
     'Sett grå blokker med pinner opp og ned. Fest siden i knekkbjelken med svart pinne og blå akselpinne, kryssenden i spissen. La langarmene overlappe sju hull. Sett blå akselpinner med kryss i kryss ved endene. Trykk blokkene på vinklene og 13L under. Før to 25 cm sensorkabler bak.',
     'Серые блоки поставьте штифтами вверх и вниз. Сбоку соедините с нижней балкой чёрным штифтом и синей полуосью крестом в крайнее отверстие. Длинные плечи перекройте на семь отверстий. На концах вставьте синие полуоси крестом в крест. Посадите блоки на уголки и нижнюю 13L. Два кабеля датчиков 25 см проведите сзади.',
     'Graue Blöcke mit Zapfen oben und unten aufstellen. Seitlich mit schwarzem Stift und blauem Achsstift am unteren Knickbalken befestigen, Kreuzende in die Spitze. Lange Schenkel sieben Löcher überlappen. Blaue Achsstifte an beiden Enden Kreuz in Kreuz stecken. Blöcke auf Winkel und 13L darunter setzen. Zwei 25-cm-Sensorkabel hinten führen.')
for s in both:
    p(48989, 71, 4*s, -3, 1, D)
    pin(4.5*s, -3, 0)
    p(43093, 1, 4.5*s, -3, 2, 'xyz' if s>0 else 'XYz')
    p(32009, 0, 5*s, -3, -2, 'zxy')
    for y in (-5, -11):
        p(43093, 1, 5.5*s, y, -2, 'xyz' if s*(-8-y)<0 else 'XYz')
    p(32009, 0, 6*s, -13, -2, 'ZxY')
    p(60483, 0, 5*s, -13, -6, 'Yxz')
    p(6558, 1, 5*s, -13, -5, 'xyz' if s<0 else 'XYz')
p(41239, 0, 0, -2, 2, BX)

step('pp. 31–35',
     'Set both upper pins in the third side holes from the display end. Align the side fins on two blue 3L pins through both tower layers, leaving one hole between. Connect touch 1, IR 4, centre A (35 cm), left B and right C (25 cm). Trace the leads clear of both jaws.',
     'Sett toppinnene i tredje sidehull fra skjermenden. Fest finnene med to blå 3L gjennom begge tårnlag, ett hull imellom. Koble trykk til 1, IR til 4, midten til A (35 cm), venstre til B og høyre til C (25 cm). Hold ledningene unna griperen.',
     'Вставьте верхние штифты в третьи боковые отверстия от края экрана. Закрепите панели парой синих 3L сквозь оба слоя стоек через одно отверстие. Подключите касание к 1, ИК к 4, центр к A (35 см), слева к B, справа к C (25 см). Уведите кабели от захвата.',
     'Obere Stifte in die dritten Seitenlöcher vom Displayende setzen. Seitenflossen mit je zwei blauen 3L durch beide Turmlagen befestigen, ein Loch dazwischen frei lassen. Taster an 1, IR an 4, Mitte an A (35 cm), links B und rechts C (25 cm). Leitungen von den Greifern fernhalten.',
     (.7, -.52, .95))
p(95646, 15, 0, -11.8, -3.4, tilt('XyZ', -36.86989765))
for s in both:
    p(64681 if s<0 else 64393, 15, s*7, -6, -2, 'ZxY' if s<0 else 'zXY')
    for y in (-8,-10):
        p(6558, 1, 6*s, y, -2, 'xyz' if s>0 else 'XYz')

def spindle(x, label):
    step('pp. 36–38 · '+label,
         'Set the 15L bar front to back. Push the stopped 4L axle up through hole 8. Insert pins up in 1, 2, 7, 9, 14 and 15. Lower the 36t over both middle pins and secure it with a red bush.',
         'Legg 15L i lengderetningen. Før 4L med stopp opp i hull 8. Sett pinner opp i 1, 2, 7, 9, 14 og 15. Tre 36t på midtpinnene og fest med rød bøssing.',
         'Положите 15L вдоль. Вставьте 4L с упором снизу в отверстие 8. Штифты вверх в 1, 2, 7, 9, 14 и 15. Наденьте 36-зубое колесо на средние штифты и закрепите красной втулкой.',
         'Lege den 15L längs. 4L-Stoppachse von unten in Loch 8. Stifte nach oben in 1, 2, 7, 9, 14 und 15. 36er auf beide mittleren Stifte setzen und mit roter Buchse sichern.',
         first=len(notes)+1)
    p(87083, 72, x, 5.55, 7, V)
    p(32278, 0, x, 7, 7)
    for z in (0,1,6,8,13,14):
        pin(x, 6.5, z, V)
    p(32498, 0, x, 6, 7, 'zXY')
    p(3713, 4, x, 5, 7, D)
    step('pp. 39–41 · '+label,
         'Join a 6L shaft to the short axle with the red sleeve. Add the second bush. Place T brackets on the end pairs and push two pins down per T. Centre one 9L crossbar under each T. Both ends must match.',
         'Skjøt på 6L med rød hylse. Sett på ny bøssing. Sett T-stykker på endeparene og to pinner ned per T. Fest 9L midt under hvert T. Begge endene skal bli like.',
         'Нарастите ось красной муфтой и 6L. Наденьте вторую втулку. Поставьте Т-детали на крайние пары и по два штифта вниз. Отцентрируйте по 9L под каждым Т. Сравните концы.',
         'Mit roter Muffe eine 6L-Achse ansetzen. Zweite Buchse aufsetzen. T-Stücke auf die Endpaare und je zwei Stifte nach unten stecken. Unter jedem T einen 9L mittig befestigen. Beide Enden vergleichen.',
         first=len(notes))
    p(59443, 4, x, 3.5, 7, D)
    p(3706, 0, x, .5, 7, V)
    p(3713, 4, x, 2, 7, D)
    for t in both:
        z = 7+t*8
        p(60484, 0, x, 6, z-2*t, 'xyz' if t>0 else 'XyZ')
        for a in both:
            pin(x+a, 6.5, z, V)
        p(40490, 0, x, 7, z, BX)


spindle(-6, 'L')
spindle(6, 'R')

step('pp. 42–43',
     'Feed the shafts through the hubs and retain with 24t wheels. Both bars start parallel. With cups off and fork open, turn one paddle slowly a half-turn with the other parked. Return to parallel before switching. Stop at resistance. Two moving paddles can collide.',
     'Før akslene gjennom navene og lås med 24t. Start med parallelle armer. Uten kopper og med åpen griper, drei én arm forsiktig en halv omdreining mens den andre står. Sett parallelt før bytte. Stopp ved motstand. To armer i bevegelse kan kollidere.',
     'Проведите оси через ступицы и закрепите колёсами 24. Планки параллельны. Без стаканов, с открытым захватом, медленно поверните одну планку на пол-оборота, вторую удерживайте. Перед сменой восстановите параллельность. При сопротивлении остановитесь. Две движущиеся планки могут столкнуться.',
     'Achsen durch die Naben führen und mit 24ern sichern. Balken parallel beginnen. Ohne Becher und mit offenem Greifer einen Schieber langsam eine halbe Umdrehung drehen, anderen stehen lassen. Vor dem Wechsel parallel ausrichten. Bei Widerstand stoppen. Zwei bewegte Schieber können aneinanderstoßen.',
     (.3, -.38, 1))
for s in both:
    p('3648b', 72, s*6, -2, 7, D)

step('p. 43',
     'Press the rims into the tyres leaving about 1½ studs proud. Set the three cups open side down in line with the two hubs, six studs to either side of each. The ball starts outside. Try hiding it under a cup by hand and check the rim clears it.',
     'Press felgene i dekkene med ca. 1½ tapp synlig. Sett koppene med åpningen ned på linje med navene, seks tapper til hver side av hvert nav. Ballen starter utenfor. Skjul den for hånd og sjekk at felgen går klar.',
     'Вдавите ободы в шины, оставив выступ около 1½ модуля. Поставьте три стакана отверстием вниз в один ряд со ступицами, по шесть шагов с каждой стороны ступицы. Шарик сначала снаружи. Накройте вручную и проверьте зазор под ободом.',
     'Felgen etwa 1½ Raster über den Reifen stehen lassen. Drei Becher mit Öffnung unten in einer Reihe mit den Naben aufstellen, je sechs Raster zu beiden Seiten jeder Nabe. Ball zunächst außen lassen. Von Hand verdecken und Abstand zur Felge prüfen.',
     (.32, -.32, 1))
for x, z in [(-12,7), (0,7), (12,7)]:
    p(44309, 0, x, 6.15, z, D)
    p(56145, 0, x, 4.65, z, D)
p(54821, 4, 0, 6.5, 16)

# Check actual transforms written to LDraw. All local offsets below are stud units.
from math import cos, sin, radians, dist, hypot

def at(pid, center, offset=(0, 0, 0), through=None):
    """Locate a local bearing, pin or gear. through is (local axis, world axis)."""
    def transform(m, v):
        return tuple(sum(a*b for a,b in zip(row,v)) for row in (m[:3], m[3:6], m[6:]))
    for line in rows:
        f = line.split()
        if f[0] != '1' or f[14] != str(pid)+'.dat':
            continue
        q = tuple(float(t)/20 for t in f[2:5])
        if dist(q,center) > 1e-6:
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
        assert all(abs(p0[j]-q[j]) < 1e-6 for j in range(3) if j != k), (k,q,p0)
X,Y,Z = range(3)

# p() mirrors the bench X coordinate before export. Everything below uses the file.
axis(Z, at(99455,(2,0,.5),through=(Z,Z)), at(4519,(2,0,1),through=(X,Z)),
     at(6589,(2,0,1.85),through=(Z,Z)))
axis(X, at(55013,(.55,0,3),through=(X,X)), at('32198a',(1.15,0,3),through=(Z,X)),
     at(87408,(2,0,.5),(0,-2.5,1.5),(Z,X)), at(3713,(-2,0,3),through=(Z,X)))
for z,pid in [(3,18575),(5,32270),(7,18575),(9,32270)]:
    gear=at(pid,(0,0,z),through=(Z,X))
    shaft=at({3:55013,5:4519,7:32073,9:32073}[z],
             (.55 if z==3 else 0,0,z),through=(X,X))
    axis(X,gear,shaft,at(40490,(-1,0,5),(0,0,z-5),(Y,X)))
    if z!=3:
        axis(X,gear,at(32316,(1,0,7),(0,0,z-7),(Y,X)))
        assert dist(gear,previous)==(20+12)/16
    previous=gear
    # Both DAT wheel types put a tooth at zero. A gap is half a 12t pitch away.
    a=radians(15 if pid==32270 else 0)
    assert dist(at(pid,gear,(0,1,0)),(0,cos(a),z+sin(a)))<1e-6
    if z>=7:
        for x in (-2,2):
            tip=at(32348,(x,0,z),(2.4,0,4.8),(Y,X))
            axis(X,gear,at(32348,(x,0,z)))
            axis(X,tip,at(32073,(0,*jaw(z,0)),through=(X,X)))
            assert abs(dist(tip,(x,0,z))-hypot(2.4,4.8)) < 1e-6
            axis(X,at(32348,(x,0,z),(3,0,4)),at(32073,(0,*jaw(z,0)),(0,1,0)))
# Unloaded fork test only. Opposite rotation at 20:12, without moving the rails.
gap=13
for k in range(111):
    a,b=(jaw(z,k/2) for z in (7,9))
    assert 1.3 < dist(a,b) < gap and max(a[0],b[0]) < 5.37
    gap=dist(a,b)
assert gap<1.6

# Motor tabs, braced feet, carrier pins, switch and two points per fin.
axis(Y,at(95648,(12,1,-3),(0,-2,-4),(Z,Y)),
     at(4519,(14,-3.5,-3),through=(X,Y)),at(32498,(14,-5,-3),through=(Z,Y)))
for s in both:
    for y in (-3.75,-4.25):
        axis(Y,at('6575a',(14,y,-3),(0,s,0),(Z,Y)),at(4519,(14-s,-5,-3),through=(X,Y)))
    axis(Z,at(95648,(12,1,-3),(0,0,s),(X,Z)),at(6558,(12,1+s,-4),through=(X,Z)))
    axis(Y,at(95654,(-14,1,-5),(0,0,s),(X,Y)),
         at(48989,(-14,2,-5),(0,-s,0),(Z,Y)))
    x=6*s
    for z in (-2,0):
        axis(Y,at(95658,(x,0,7),(0,0,z-7),(X,Y)),at(2780,(x,1.5,z),through=(X,Y)))
    axis(Y,at(95658,(x,0,7),(0,0,-8),(X,Y)),at(6587,(x,0,-1),through=(X,Y)))
    axis(Y,at(32140,(3*s,-2,0),(0,0,1),(Y,Y)),
         at(48989,(4*s,-3,1),(0,1,0),(Z,Y)))
    axis(Y,at(48989,(4*s,-3,1),(0,-1,0),(Z,Y)),
         at(41239,(0,-2,2),(0,0,4*s),(Y,Y)))
    for z in (0,2):
        axis(X,at(48989,(4*s,-3,1),(0,1-z,0),(X,X)),
             at(32009,(5*s,-3,-2),(z+2,0,0),(Y,X)),
             at(2780 if not z else 43093,(4.5*s,-3,z),through=(X,X)))
    for y in (-5,-11):
        axis(X,at(32009,(5*s,-3,-2),(0,0,y+3),(Y,X)),
             at(32009,(6*s,-13,-2),(0,0,-13-y),(Y,X)),
             at(43093,(5.5*s,y,-2),through=(X,X)))
    for y in (-8,-10):
        axis(X,at(64393 if s>0 else 64681,(7*s,-6,-2),(0,0,-6-y),(Y,X)),
             at(6558,(6*s,y,-2),through=(X,X)))
    axis(X,at(95646,(0,-11.8,-3.4),(4.5*s,0,2),(X,X)),
         at(6558,(5*s,-13,-5),through=(X,X)),
         at(32009,(6*s,-13,-2),(3,0,0),(Y,X)))
    for y in (0,2,4):
        axis(Z,at(32009,(7*s,7,-5),(0,0,y-7),(Y,Z)),
             at(6558,(7*s,y,-4 if y==0 else -5),through=(X,Z)))

    # Both shafts engage the inline connector. The red bush and top 24t
    # straddle the hub. Four pins connect the stop bars at the two ends.
    axle=at(3706,(x,.5,7),through=(X,Y))
    stop=at(87083,(x,5.55,7),through=(X,Y))
    axis(Y,axle,stop,at(95658,(x,0,7),through=(X,Y)),at(59443,(x,3.5,7),through=(Z,Y)),
         at(32278,(x,7,7),through=(Y,Y)),at('3648b',(x,-2,7),through=(Z,Y)),
         at(3713,(x,2,7),through=(Z,Y)),at(3713,(x,5,7),through=(Z,Y)))
    assert abs((stop[Y]-2)-(axle[Y]+3)-.05)<1e-6
    for t in both:
        axis(Y,at(32498,(x,6,7),(-t,0,0),(Z,Y)),at(2780,(x,6.5,7+t),through=(X,Y)))
        for a in both:
            z=7+t*8
            axis(Y,at(40490,(x,7,z),(0,0,a),(Y,Y)),at(2780,(x+a,6.5,z),through=(X,Y)))

for x in (-12,0,12):
    tyre=at(44309,(x,6.15,7),through=(Z,Y))
    rim=at(56145,(x,4.65,7),through=(Z,Y))
    axis(Y,tyre,rim)
    assert abs(tyre[Y]-rim[Y]-1.5)<1e-6
# Conservative radial bounds, 15L beam centreline to 7 plus 1 for the T.
# The nearest point on the parked stop is 8 across and 8 along from the pivot.
reach=hypot(4,8)
assert min(12,hypot(8,8))-reach>1.5
assert 2*reach>12
assert 6-2.7>2.4 and 6+2.7<hypot(8,8)-.75

save([.43,-.4,1])
