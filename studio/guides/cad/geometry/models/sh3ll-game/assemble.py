"""Independent placement script. Stud coordinates. Positive Y is down."""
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
pin(-4, -1.5, 0, V)
p(42003, 4, -4, 0, 2, 'yzx')
p(4519, 71, -4, 0, 1, V)

step('pp. 4–5',
     'Place A socket back, shaft forward between the upright pins. Slide a 3L axle into A. Lock the 3×5 corner across the face with the blue long pin at lower right. Leave two black pins pointing up.',
     'Sett A med kontakten bak og akselen frem mellom pinnene. Stikk en 3L-aksel i A. Fest 3×5-vinkelen foran med lang blå pinne nederst til høyre. La to svarte pinner peke opp.',
     'Поставьте A разъёмом назад, валом вперёд между штифтами. Вставьте ось 3L в A. Закрепите уголок 3×5 спереди длинным синим штифтом справа внизу. Два чёрных штифта смотрят вверх.',
     'Setze A mit Buchse hinten und Welle vorn zwischen die Stifte. Schiebe die 3L-Achse in A. Befestige den 3×5-Winkel vorn unten rechts mit dem langen blauen Stift. Zwei schwarze Stifte stehen hoch.')
p(99455, 71, -2, 0, .5, 'yxZ')
p(4519, 71, -2, 0, 1, W)
p(32526, 0, -2, -1, 1, 'yzx')
p(6558, 1, 2, 1, 1, W)
pin(-2, -1, .5, W)
pin(2, -1, .5, W)
for x in (-3, -1):
    pin(x, -1.5, 0, V)

step('pp. 6–9',
     'Press the fork around the output using two blue axle pins. Fit the tan 12t bevel. Feed the stopped 8L axle from the left through fork, tan 20t and black 20t. Check bevel engagement by turning the axle.',
     'Trykk gaffelen rundt utgangen med to blå akselpinner. Monter beige 12t. Skyv 8L med stopp fra venstre gjennom gaffelen, beige 20t og svart 20t. Drei akselen og sjekk inngrepet.',
     'Закрепите вилку вокруг вала двумя синими полуосями. Поставьте бежевую 12-зубую шестерню. Слева проденьте ось 8L с упором через вилку, бежевую и чёрную шестерни по 20 зубьев. Проверьте зацепление вращением.',
     'Drücke die Gabel mit zwei blauen Achsstiften um den Abtrieb. Setze das beige 12er auf. Führe die 8L-Stoppachse von links durch Gabel, beiges und schwarzes 20er. Drehe die Achse zur Eingriffsprobe.',
     (-.56, -.5, 1))
p(87408, 0, -2, 0, .5, 'yZX')
for x in (-3, -1):
    p(43093, 1, x, 0, .5, W)
p(6589, 19, -2, 0, 1.75)
p(55013, 72, -.55, 0, 3, 'XYz')
p('32198a', 19, -1.1, 0, 3, 'Zyx')
p(18575, 0, 0, 0, 3, 'Zyx')

step('p. 10 · 1–3',
     'Trial layout for the folding arm. Put the 5L and 9L rails one stud apart. Run the pivot through hole 3 of the 9L. Set gears at holes 5, 7 and 9 in the order 12, 20, 12. Hold the free end until braced.',
     'Prøv denne armen. La én tapp stå fri mellom 5L og 9L. Før dreieakselen gjennom hull 3 i 9L. Sett 12, 20 og 12 tenner i hull 5, 7 og 9. Støtt enden til den er avstivet.',
     'Пробная установка рычага. Оставьте один модуль между балками 5L и 9L. Проведите шарнир через отверстие 3 балки 9L. В отверстиях 5, 7 и 9 установите 12, 20 и 12 зубьев. Придержите конец до раскрепления.',
     'Probiere diesen Klapparm. Zwischen 5L und 9L bleibt ein Raster frei. Schwenkachse durch Loch 3 des 9L. Setze 12, 20 und 12 Zähne an Loch 5, 7 und 9. Stütze das freie Ende bis zur Versteifung.',
     (.8, -1, .5))
p(40490, 0, 1, 0, 5, BZ)
p(32316, 0, -1, 0, 7, BZ)
for z, teeth in [(5, 32270), (7, 18575), (9, 32270)]:
    p(teeth, 0, 0, 0, z, 'Zyx')
    p(4519 if z == 5 else 32073, 71, 0, 0, z)

step('pp. 10–13',
     'Slide the bent cheeks onto the 5L shafts, bends down. Bridge their tips with another 5L axle. Seat the red bush, then stack three red elbows on a vertical 3L axle at right. Trial swing the fork down without forcing it.',
     'Skyv de vinklede sidene på 5L-akslene med knekkene ned. Bind spissene med enda en 5L. Sett på rød bøssing og tre røde vinkler på en loddrett 3L til høyre. Prøv å vippe gaffelen ned uten kraft.',
     'Наденьте боковины изгибами вниз на оси 5L. Соедините концы ещё одной 5L. Установите красную втулку и три красных уголка на вертикальную ось 3L справа. Осторожно опустите вилку.',
     'Schiebe die Wangen mit Knick nach unten auf die 5L-Achsen. Verbinde die Spitzen mit einer weiteren 5L-Achse. Rote Buchse und drei rote Winkel rechts auf der senkrechten 3L-Achse einsetzen. Schwenke die Gabel vorsichtig ab.')
for x in (-2, 2):
    p(32348, 0, x, 0, 10, 'YXZ')
    p(32348, 0, x, 1, 10, 'yxZ')
p(32073, 71, 0, 0, 10)
p(32073, 71, 0, 1, 10)
p(3713, 4, 2, 0, 3, 'Zyx')
p(4519, 71, 3, 0, 2, V)
for y in both:
    p(6536, 4, 3, y, 2, 'yZX')
p(6536, 4, 3, 0, 2, 'yzx')

def drive(s):
    x = s*6
    p(95658, 15, x, 0, 7, 'yXz' if s > 0 else 'Yxz')
    if s < 0:
        p(32526, 0, -2, 2, -1, 'ZYX')
    else:
        p(32316, 0, 4, 2, -1, BX)
    for a in (x, x-s*2):
        pin(a, 1.5, -1, V)
    p(6587, 28, x, .15, -1-1, V)


step('pp. 14–15',
     'Turn over. Set the first large motor left of A with hub facing down. Fit the long arm of a 3×5 under the back lugs. Insert the red stop pin from below and the tan 3L axle through the centre cross. Check for a parallel hub.',
     'Snu. Sett første store motor til venstre for A med navet ned. Fest langarmen på en 3×5 under bakfestene. Sett rød stoppepinne nedenfra og beige 3L i midtkrysset. Navet skal stå parallelt.',
     'Переверните. Поставьте первый большой мотор слева от A ступицей вниз. Длинное плечо 3×5 поставьте под задние ушки. Вставьте снизу красный штифт с упором и бежевую 3L через средний крест. Ступица параллельна основанию.',
     'Wenden. Ersten großen Motor links von A mit Nabe nach unten ausrichten. Langen Schenkel des 3×5 unter die hinteren Laschen legen. Roten Stoppstift von unten und beige 3L in das mittlere Kreuz stecken. Nabe parallel ausrichten.',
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
    p(32009, 0, s*7, 7, -5, 'ZXy')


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
     'Trial mount. Stand the touch sensor button up beyond the left leg. Pin a 3×5 angle to its tab and the outer frame. Build the flower on two vertical shafts through the 36t wheel. Point the four red tips out and keep the button free.',
     'Prøvemonter trykksensoren med knappen opp utenfor venstre bein. Fest en 3×5 til fliken og rammen. Bygg blomsten på to loddrette aksler i 36t-hjulet. La fire røde spisser vende ut og knappen være fri.',
     'Примерьте датчик касания кнопкой вверх снаружи слева. Скрепите лапку с рамой уголком 3×5. Соберите цветок на двух вертикальных осях в шестерне 36. Направьте четыре красных зубца наружу. Кнопка должна двигаться.',
     'Tastsensor links außen probeweise mit Knopf nach oben stellen. Lasche und Rahmen mit einem 3×5-Winkel verbinden. Die Blume auf zwei senkrechten Achsen im 36er bauen. Vier Spitzen nach außen, Taster frei.',
     (-1, -.45, -.7))
p(95648, 71, -12, 1, -3, 'zxy')
p(32526, 0, -15, 1, -6, 'yzx')
pin(-11, 1, -5.5, W)
p(6558, 1, -12, 0, -4, 'Zyx')
p(32316, 0, -12, 1, -5, D)
pin(-12, 1, -5.5, W)

p(4519, 71, -14, -3.5, -3, V)
p(32498, 0, -14, -5, -3, D)
for s in both:
    p(4519, 71, -14+s, -5, -3, V)
    p('6575a', 0, -14, -3.75 if s>0 else -4.25, -3, D)
    p(32062, 4, -14, -6, -3+s, V)
    p(41669, 4, -14+s, -6, -3, 'Zyx' if s<0 else 'zyX')
    p(41669, 4, -14, -6, -3+s, 'XyZ' if s>0 else 'xyz')

step('pp. 21–23',
     'Repeat the frame and feet on the other side. Slide the second motor onto its socket pins with a straight 5L under the back. Insert the tan axle from below. The two hub axes should be 12 holes apart.',
     'Gjenta ramme og føtter på den andre siden. Sett den andre motoren på pinnene med en rett 5L under baksiden. Sett beige aksel inn nedenfra. Mål 12 hullavstander mellom navene.',
     'Повторите раму и опоры с другой стороны. Установите второй мотор на штифты, снизу положите прямую 5L. Вставьте бежевую ось снизу. Расстояние между осями ступиц — 12 шагов.',
     'Rahmen und Füße spiegeln. Zweiten Motor mit geradem 5L unter dem Heck auf die Stifte setzen. Beige Achse von unten einstecken. Die Nabenachsen liegen 12 Raster auseinander.',
     (.8, .48, -.8))
frame(1)
drive(1)

step('pp. 24–26',
     'Pin a 2×4 corner above each motor socket. Add the white guards with curved edges out. Offer the IR sensor to the right post with its window out. Check the tab and cable clearance before closing the joint.',
     'Fest en 2×4-vinkel over hver motorkontakt. Sett hvite skjermer med buen ut. Prøv IR-sensoren ved høyre stolpe med vinduet ut. Sjekk festet og plass til kabelen før låsing.',
     'Закрепите уголки 2×4 над разъёмами моторов. Поставьте белые щитки изгибом наружу. Примерьте ИК-датчик на правую стойку окном наружу. Проверьте лапку и зазор для провода.',
     'Über jeder Motorbuchse einen 2×4-Winkel anstecken. Weiße Blenden mit Rundung außen anbringen. IR-Sensor rechts mit Fenster nach außen anhalten. Platz für Lasche und Kabel prüfen.',
     (1, -.54, -.55))
for s in both:
    p(32140, 0, 5*s, -3, -1, 'ZYX' if s < 0 else 'Zyx')
    p(6558, 1, 6*s, -2, -1, V)
    pin(8*s, -3.5, -1, V)
    p(64683 if s < 0 else 64391, 15, 8*s, -4, -4, 'xyz')
p(95654, 71, 14, 1, -5, 'yZX')
p(48989, 71, 14, 2, -5, 'zxy')
p(4519, 71, 14, .5, -5, V)
p(60483, 0, 14, -1, -5, 'zyX')
p(32316, 0, 12, 2, -6, 'yzx')
pin(13, 2, -5.5, W)

step('pp. 27–30',
     'Build mirrored towers. Join two bent beams at holes 2 and 6 of their long arms with a short and a long pin. Seat the lower four-pin blocks on the motor brackets. Fit the 13L tie across the front. Lay two 25 cm sensor leads behind the towers.',
     'Lag speilvendte tårn. Fest to knekte bjelker med kort og lang pinne i hull 2 og 6 på langarmene. Sett grå blokker på motorvinklene. Fest 13L foran. Før to sensorkabler på 25 cm bak tårnene.',
     'Соберите зеркальные стойки. Соедините изогнутые балки коротким и длинным штифтами в отверстиях 2 и 6 длинных плеч. Посадите серые блоки на уголки моторов. Поставьте 13L спереди. Проведите два провода датчиков по 25 см сзади.',
     'Spiegelgleiche Türme bauen. Gebogene Balken an Loch 2 und 6 der langen Schenkel mit kurzem und langem Stift verbinden. Graue Blöcke auf die Motorwinkel setzen. 13L vorn anbringen. Zwei 25-cm-Sensorkabel hinten verlegen.')
for s in both:
    p(48989, 71, 4*s, -2, 1, 'yzx')
    p(32009, 0, 5*s, -2, -2, 'zxy')
    for y in (-5,-9):
        if y == -9:
            p(6558, 1, 6*s, y, -2, 'xyz' if s>0 else 'XYz')
        else:
            pin(5.5*s, y, -2)
    p(32009, 0, 6*s, -12, -2, 'ZxY')
    p(60483, 0, 5*s, -12, -6, 'Yxz')
    p(6558, 1, 5*s, -12, -5, 'xyz' if s<0 else 'XYz')
    pin(4*s, -2.5, 2, V)
p(41239, 0, 0, -3, 2, BX)

step('pp. 31–35',
     'Trial fit the display tilted forward on the two top pins. Fit the side fins. Connect touch to 1, IR to 4, centre to A (35 cm), left and right to B and C (25 cm). Confirm sides before use. Keep cables off the gears.',
     'Prøv skjermen skrått frem på toppinnene. Sett på sidefinnene. Koble trykk til 1, IR til 4, midten til A (35 cm), venstre og høyre til B og C (25 cm). Kontroller sidene. Hold ledningene unna hjulene.',
     'Примерьте экран наклонно на верхние штифты, поставьте боковые панели. Касание — 1, ИК — 4, центр — A (35 см), слева и справа — B и C (25 см). Сверьте стороны. Уведите провода от шестерён.',
     'Anzeige geneigt auf den oberen Stiften einpassen. Seitenflossen aufsetzen. Taster an 1, IR an 4, Mitte an A (35 cm), links und rechts an B und C (25 cm). Seiten prüfen. Kabel von den Zahnrädern fernhalten.',
     (.7, -.52, .95))
p(95646, 15, 0, -10.8, -3.4, tilt('XyZ', -36.86989765))
for s in both:
    p(64681 if s<0 else 64393, 15, s*7, -5, -2, 'ZxY' if s<0 else 'zXY')
    pin(6.5*s, -7, -2)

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
     'Lift both shafts through the red hubs. Fit the two 24t retainers on top. Keep both bars parallel. Before adding cups, turn each bar gently and check that ends and feet clear. Stop if they bind.',
     'Løft begge akslene gjennom de røde navene. Sett 24t-hjulene på toppen. Hold armene parallelle. Drei forsiktig uten kopper. Stopp hvis armene treffer hverandre eller føttene.',
     'Поднимите обе оси через красные ступицы. Сверху поставьте по 24-зубому колесу. Оставьте планки параллельными. До установки стаканов осторожно поверните каждую. При касании планок или ножек остановитесь.',
     'Beide Achsen von unten durch die roten Naben führen. Oben die 24er aufsetzen. Balken parallel halten. Vor dem Aufstellen der Becher vorsichtig drehen. Bei Kontakt mit Füßen oder Balken anhalten.',
     (.3, -.38, 1))
for s in both:
    p('3648b', 72, s*6, -2, 7, D)

step('p. 43',
     'Press a black rim partway into each tyre. Leave the open side down. Place the three loose cups beside the paddles and the ball between the front bars. Lift a cup over the ball by hand and check it hides completely.',
     'Trykk en svart felg delvis inn i hvert dekk. La åpningen vende ned. Sett de tre løse koppene ved armene og ballen mellom tverrbjelkene foran. Prøv at en kopp skjuler ballen helt.',
     'Частично вставьте чёрный обод в каждую шину отверстием вниз. Поставьте три съёмных стакана у рычагов и шарик между передними планками. Проверьте, что стакан скрывает шарик целиком.',
     'Je eine schwarze Felge teilweise in den Reifen drücken, Öffnung unten lassen. Drei lose Becher neben die Schieber stellen, Ball zwischen die vorderen Querbalken legen. Prüfe von Hand, ob ein Becher den Ball verdeckt.',
     (.32, -.32, 1))
for x, z in [(-12,12), (0,11), (12,12)]:
    p(44309, 0, x, 6.15, z, D)
    p(56145, 0, x, 4.65, z, D)
p(54821, 4, 0, 6.5, 16)
save([.43,-.4,1])
