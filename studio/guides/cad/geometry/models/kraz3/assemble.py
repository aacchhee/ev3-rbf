"""KRAZ3. +Z towards the LCD. Origin midway between the two drive hubs."""
import sys
from math import atan2, degrees, hypot
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import basis, part

STEPS = []
rows = []
sides = (-1, 1)
B, U, R, Y, W, T, G, D = 0, 1, 4, 14, 15, 19, 71, 72


def place(pid, colour, x, y, z, axes='xy', pitch=0, roll=0, yaw=0):
    """Stud coordinates. First two local axes fix the third by the right hand rule."""
    from math import radians, sin, cos
    def vec(a):
        return tuple((1 if a.islower() else -1) * int(c == a.lower()) for c in 'xyz')
    a, b = map(vec, axes)
    c = tuple(a[i-2]*b[i-1] - a[i-1]*b[i-2] for i in range(3))
    mat = list(zip(a, b, c))
    for i, j, angle in ((1, 2, pitch), (0, 1, roll), (2, 0, yaw)):
        co, si = cos(radians(angle)), sin(radians(angle))
        u, v = mat[i], mat[j]
        mat[i] = tuple(co*a-si*b for a, b in zip(u, v))
        mat[j] = tuple(si*a+co*b for a, b in zip(u, v))
    part(rows, pid, colour, 20*x, 20*y, 20*z, sum(mat, ()))


def stage(a, b, en, nb, ru, de, eye=None):
    STEPS.append((a, b, [en, nb, ru, de], rows.copy(), eye or EYE))
    rows.clear()


def pin(x, y, z, direction='x', pid=2780, colour=None):
    if colour is None:
        colour = {2780:B, 43093:U, 6558:U, 32054:R, 3673:G, 6628:B, 2736:G}[pid]
    place(pid, colour, x, y, z, direction+('z' if direction.lower()=='y' else 'y'))


def beam(length, x, y, z, line='z', hole='x', colour=B, **turn):
    pid = {3:32523, 5:32316, 7:32524, 9:40490, 11:32525, 13:41239, 15:32278}[length]
    # Local Z follows the beam, local Y is its hole axis. Reversing the line has no effect.
    first = next(c for c in 'xyz' if c not in (line, hole))
    place(pid, colour, x, y, z, first+hole, **turn)


def outward(side):
    return 'x' if side > 0 else 'X'



EYE = [-1.22, -.83, 1.54]
SHA256 = '3c12bd55982a7344feea1a7c29e05b4c1aaffff06bc188e3201c5c7e3fe15f9d'

place(99455, W, 0, -10.5, 2, 'xZ')
for s in sides:
    place(32184, R, 2*s, -10, 2, 'xz')
    for z in (1, 3):
        pin(1.5*s, -10, z, outward(s), 43093)
    pin(1.5*s, -8, 0, outward(s), 43093)
stage(2, 3,
      'Stand the medium motor socket down. Fix a red bridge across each pair of top holes. Point the blue axle ends out.',
      'Sett den mellomstore motoren med kontakten ned. Fest en rød bro over hvert øvre hullpar. La de blå akselendene peke ut.',
      'Поставьте средний мотор гнездом вниз. Соедините верхние отверстия попарно красными перемычками. Синие оси направьте наружу.',
      'Stelle den mittleren Motor mit der Buchse nach unten. Verbinde die oberen Lochpaare mit roten Stegen. Die blauen Achsenden zeigen nach außen.')


def large_motor(s):
    place(95658, W, 3*s, 0, 0, 'Xz')
    pin(3.5*s, -4, -3, 'x', 99008, T)
    for x in (2, 4):
        place(32184, R, x*s, -3, -3, 'xy')
        pin(x*s, -3, -3.5, 'z')
    pin(2.5*s, -9, 0, outward(-s), 32054)
    pin(1.5*s, -7, 0, outward(-s), 43093)
    place(42003, R, 3*s, -10, 0, 'zy')
    pin(3*s, -11, 0.5, 'z', 43093)


large_motor(-1)
stage(4, 8,
      'Fit the tan axle in the upper round hole of the lower motor tab. Add the two red blocks and black pins. Join the left motor to the blue axle and pin at the centre.',
      'Sett den beige akselen i øverste runde hull på det nedre motorfestet. Monter to røde blokker og svarte pinner. Koble venstre motor til den blå akselen og pinnen i midten.',
      'Вставьте бежевую ось в верхнее круглое отверстие нижнего ушка мотора. Добавьте красные блоки и чёрные штифты. Закрепите левый мотор на синей оси и штифте посередине.',
      'Stecke die beige Achse ins obere Rundloch der unteren Motorlasche. Ergänze zwei rote Blöcke und schwarze Stifte. Verbinde den linken Motor mit der blauen Achse und dem Stift in der Mitte.',
      [-1, -0.55, -1.4])
large_motor(1)
stage(9, 13,
      'Mirror the right drive, with its tan shaft sticking out to the right. Rotate both upper red catches upright for the frame.',
      'Speil høyre drivverk med den beige akselen mot høyre. Sving begge røde låsene opp for rammen.',
      'Зеркально соберите правый привод, оставив бежевую ось выступать справа. Разверните оба верхних красных фиксатора вверх для рамы.',
      'Baue den rechten Antrieb spiegelbildlich mit der beigen Achse nach rechts. Schwenke die roten Riegel oben für den Rahmen nach oben.')


def belt(s):
    """One flexible belt, represented by tangent sections and curved corner segments."""
    # Coordinates of the path in the (z, y) plane, measured at the inside of the rubber.
    from math import sin, cos, radians
    path = [(0, 0, 1.9, 90, 210), (4, -5.6, 1.45, 210, 330), (9, 0, 1.9, 330, 450)]
    for i, (z, y, radius, a, b) in enumerate(path):
        for angle in range(a, b, 30):
            # Local -Y is the normal. The curved section spans the preceding 30 degrees.
            t = radians(angle + 15)
            dz, dy = (radius-1.9)*cos(t), (radius-1.9)*sin(t)
            place('53992k02', 256, s*8.25, y+dy, z+dz, 'zy', 240-angle)
        def edge(z, y, r, angle):
            t = radians(angle)
            return z+r*cos(t), y+r*sin(t)
        z0, y0 = edge(z, y, radius, b)
        z1, y1 = edge(*path[(i+1)%3][:4])
        dz, dy = z1-z0, y1-y0
        n = round(hypot(dz, dy))
        angle = -degrees(atan2(dy, dz))
        for j in range(n):
            f = (j+.5)/n
            place('53992k01', 256, s*8.25, y0+dy*f+1.9*cos(radians(angle)),
                  z0+dz*f+1.9*sin(radians(angle)), 'zy', angle)


# The right pod repeats the left pod in reverse. Keep their indexed stages in one place.
def pod(s, start):
    def step(lo, hi, *texts):
        stage(start+lo, start+hi, *texts, [s*1.6, -.72, 1.06])
    outer, inner = outward(s), outward(-s)
    beam(11, 10*s, 0, 4, colour=R)
    for z in (-1, 1, 5, 8):
        pin(9.5*s, 0, z)
    pin(9*s, 0, 3, inner, 6558)
    for z in (0, 8):
        beam(3, 9*s, 0, z)
    place(32526, B, 9*s, -4, 4, 'zx')
    for y in (-2, -1):
        pin(8*s, y, 4, inner, 6558)
    pin(8.5*s, 0, 4)
    beam(7, 8*s, -3, 4, 'y')
    beam(3, 8*s, 0, 2)
    place(32140, B, 7*s, -3, 4, 'ZX')
    for z in (3, 4):
        pin(6*s, 0, z, inner, 6558)
    step(0, 4,
         'Start the pod with the red 11-hole rail. Pin on the two end spacers and sandwich the seven-hole upright between the bent beams.',
         'Start beltemodulen med den røde skinnen med 11 hull. Fest avstandsstykkene i endene og sett sjuhullsbjelken loddrett mellom vinkelbjelkene.',
         'Начните гусеничный блок с красной балки на 11 отверстий. Поставьте проставки на концах, а стойку на 7 отверстий между угольниками.',
         'Beginne das Laufwerk mit dem roten 11er-Träger. Befestige die Endstücke und setze die senkrechte 7er-Strebe zwischen die Winkel.')
    pin(6.5*s, 0, 0, outer, 55013, D)
    pin(7.5*s, 0, 9, outer, 3706, B)
    pin(6.5*s, -5, 4, outer, 87083, D)
    for z in (0, 9):
        place(56145, B, 8.25*s, 0, z, 'zY' if s>0 else 'zy')
        place('32123a', Y, 6.75*s, 0, z, 'yz')
    place('4185a', G, 7.25*s, -5, 4, 'yz')
    place(2815, B, 7.25*s, -5, 4, 'yz')
    pin(8.5*s, -6, 4, outer, 3673)
    place('32123a', Y, 6.75*s, -5, 4, 'yz')
    beam(11, 6*s, 0, 4, colour=R)
    for z in (-1, 1):
        pin(5.5*s, 0, z)
    step(5, 8,
         'Insert the stopped 8L axle at the drive end, 6L at the other end and 4L at the top. Fit rims, the rubber-ring pulley and yellow half bushes before closing the rail.',
         'Sett 8L med stopp ved drivhjulet, 6L i motsatt ende og 4L øverst. Monter felger, trinse med gummiring og gule halvforinger før den andre skinnen.',
         'У привода вставьте ось 8L с упором, напротив 6L, сверху 4L. Установите обода, шкив с кольцом и жёлтые полувтулки, затем вторую балку.',
         'Setze die 8L-Achse mit Anschlag am Antrieb ein, gegenüber 6L und oben 4L. Montiere Felgen, Riemenscheibe mit Gummiring und gelbe Halbbuchsen vor der zweiten Schiene.')
    place(32009, B, 5*s, 0, -3, 'YX')
    place(32009, B, 5*s, 0, 11, 'ZX')
    pin(5.5*s, 0, 7, outer, 43093)
    for y in (-5, -4):
        pin(5.5*s, y, 11)
    beam(13, 6*s, -5, 5)
    place(32526, B, 5*s, -9, 0, 'zx')
    for z in (0, 2):
        pin(5.5*s, -5, z)
    for y in (-9, -7):
        pin(4.5*s, y, 0)
    place(3713, R, 5*s, -5, 4, 'yz')
    step(9, 11,
         'Pin the double bends inside, tall end towards the front. Join their tops with the 13-hole rail and L-bracket. Leave two pins facing the motor.',
         'Fest de dobbeltbøyde bjelkene innenfor med høy ende foran. Bind toppene sammen med 13-hullsbjelken og L-festet. La to pinner peke mot motoren.',
         'Закрепите двойные изгибы изнутри высокой стороной вперёд. Соедините верхушки балкой на 13 отверстий и уголком. Два штифта направьте к мотору.',
         'Setze die Doppelwinkel innen mit dem hohen Ende nach vorn ein. Verbinde sie oben mit der 13er-Strebe und dem L-Winkel. Zwei Stifte zeigen zum Motor.')
    belt(s)
    place(42610, G, 9*s, -6, 4, 'yz')
    place(50951, B, 9*s, -6, 4, 'yz')
    pin(3.5*s, -2, -3, outer, 87083, D)
    step(12, 15,
         'Loop one belt over all three corners. Fit the little guide wheel. Seat the drive shaft and both upper pins together, then lock the low rear corner with 4L.',
         'Legg ett belte rundt alle tre hjørner. Monter det lille styrehjulet. Før inn drivakselen og begge øvre pinner samtidig. Lås nedre bakhjørne med 4L.',
         'Натяните одну гусеницу на три опоры. Добавьте направляющее колесо. Одновременно вставьте приводную ось и верхние штифты. Зафиксируйте задний нижний угол осью 4L.',
         'Lege ein Band um alle drei Ecken. Setze das kleine Führungsrad ein. Schiebe Antriebsachse und obere Stifte gemeinsam hinein und sichere die hintere Ecke unten mit 4L.')


pod(-1, 14)
pod(1, 30)

beam(15, 0, -1, 8, 'x', 'z')
for s in sides:
    place(92907, G, 7*s, 0, 8, 'zY' if s>0 else 'ZY')
    for x in (6, 7):
        pin(x*s, -1, 8, 'z', 32062, R)
    pin(6*s, 0, 8, outward(-s), 32054)
stage(46, 49,
      'Build the low cross tie with the two grey elbows. Seat all four short red axles and press the red locking pins out into the sides.',
      'Bygg den nedre tverrbjelken med to grå vinkler. Sett i fire korte røde aksler og skyv låsepinnene ut i sidene.',
      'Соберите нижнюю поперечину с двумя серыми уголками. Посадите четыре короткие красные оси и выдвиньте фиксаторы в борта.',
      'Baue die untere Querstrebe mit beiden grauen Winkeln. Setze vier kurze rote Achsen ein und drücke die Sicherungsstifte nach außen.')

# The vertical 7 by 5 frames span x = -3 to +3. Both are open towards the LCD.
place(64179, G, 0, -13, 0, 'yz')
beam(7, 0, -16, 0, 'x', 'y')
for s in sides:
    for x in (1, 3):
        pin(x*s, -15, -.5, 'z')
    pin(2*s, -15, 0, 'Y', 6558)
    pin(2*s, -10.5, 0, 'y')
    pin(s, -16.5, 0, 'y')
stage(50, 52,
      'Stand a frame on its long edge. Put four pins across its rear face. Cap it with a seven-hole beam and leave two pins below.',
      'Reis en ramme på langsiden. Sett fire pinner bak. Legg en sjuhullsbjelke på toppen og la to pinner stikke ned.',
      'Поставьте раму на длинную сторону. Установите четыре штифта сзади. Сверху поставьте балку на 7 отверстий, снизу оставьте два штифта.',
      'Stelle einen Rahmen auf die lange Kante. Stecke hinten vier Stifte ein. Setze oben die 7er-Strebe auf und lasse unten zwei Stifte herausragen.',
      [-.7, -.5, -1])
for s in sides:
    place(63869, G, 2*s, -17, 0, 'zx' if s<0 else 'zX')
    pin(2*s, -17, -.5, 'Z', 43093)
    place(60484, B, 2*s, -17, -1, 'xZ')
    place(32184, R, 0, -18, s, 'yx')
    for z in (1, -1):
        pin(s, -17.5, z, 'Y', 43093)
stage(53, 58,
      'Fit the grey triple blocks, black T pieces and red bridges. Lower the frame behind the medium motor and rotate the catches onto it.',
      'Sett på grå trippelblokker, svarte T-stykker og røde broer. Senk rammen bak midtmotoren og vri låsene på plass.',
      'Добавьте серые тройные блоки, чёрные Т-детали и красные перемычки. Опустите раму за средний мотор и поверните фиксаторы.',
      'Montiere graue Dreifachblöcke, schwarze T-Stücke und rote Stege. Senke den Rahmen hinter den mittleren Motor und schwenke die Riegel ein.',
      [.8, -.75, -1])
place(64179, G, 0, -13, 2, 'yz')
for s in sides:
    for y in (-15.5, -10.5):
        pin(2*s, y, 2, 'y')
    pin(3.5*s, -14, 2)
    pin(3.5*s, -13, 2, 'x', 3706, B)
    for x in (.75, 2.25):
        place('32123a', Y, x*s, -13, 2, 'yz')
    place(32269, B, 1.5*s, -13, 2, 'yz', pitch=s*4.5)
stage(59, 61,
      'In the second frame slide a black 6L axle in from each side. Trap each 20-tooth gear between two yellow half bushes.',
      'Før en svart 6L-aksel inn fra hver side av ramme to. Sett en gul halvforing på hver side av hvert 20-tannshjul.',
      'Во вторую раму с двух сторон вставьте чёрные оси 6L. Каждую шестерню на 20 зубьев зажмите между жёлтыми полувтулками.',
      'Schiebe beidseitig eine schwarze 6L-Achse in den zweiten Rahmen. Fasse jedes 20er-Zahnrad zwischen zwei gelben Halbbuchsen ein.',
      [.28, -.35, 1.5])
pin(0, -15, 2, 'y', 3706, B)
place('32198a', T, 0, -14.15, 2, 'xZ')
place('32123a', Y, 0, -13.65, 2, 'xZ')
place(59443, R, 0, -12.5, 2, 'xZ')
pin(0, -11, 2, 'y', 4519, G)
beam(7, 0, -16, 2, 'x', 'y')
for s in sides:
    place(32140, B, 4*s, -13, 2, 'YX')
    pin(s, -16.5, 2, 'Y', 43093)
stage(62, 65,
      'Mesh the tan bevel with both black gears. Join vertical shafts through the red sleeve. Add the side angles and top rail.',
      'La det beige koniske hjulet gripe i begge svarte hjul. Koble de loddrette akslene med den røde hylsen. Monter sidevinkler og toppbjelke.',
      'Введите бежевую коническую шестерню в зацепление с обеими чёрными. Соедините вертикальные оси красной муфтой. Поставьте уголки и верхнюю балку.',
      'Bringe das beige Kegelrad mit beiden schwarzen Rädern in Eingriff. Kopple die senkrechten Achsen mit der roten Hülse. Setze Seitenwinkel und obere Strebe auf.')
place(87408, B, 0, -16.5, 2, 'Zy')
place(32270, B, 0, -18, 2, 'xZ')
pin(0, -19, 2, 'x', 32073, G)
place(32034, R, 0, -19, 2, 'xy')
place(6589, T, 1.05, -19, 2, 'yz')
pin(0, -19, 3.5, 'z', 32062, R)
for s in sides:
    place(60483, B, 2*s, -19, 2, 'yX', pitch=-53.130102)
stage(66, 68,
      'Seat the black fork over the vertical gear. Thread the 5L shaft through the fork and tan bevel. Set the two short cranks parallel before fitting the red axle.',
      'Sett den svarte gaffelen over det loddrette tannhjulet. Før 5L gjennom gaffelen og det beige hjulet. Still de korte sveivene parallelt før den røde akselen settes i.',
      'Поставьте чёрную вилку над вертикальной передачей. Проведите ось 5L через вилку и бежевую шестерню. Выставьте короткие кривошипы параллельно до установки красной оси.',
      'Setze die schwarze Gabel über das senkrechte Zahnrad. Schiebe 5L durch Gabel und beiges Kegelrad. Richte beide Kurbeln parallel aus und setze die rote Achse ein.')
for s in sides:
    beam(5, 3*s, -11, 3, 'x', 'z')
    place(64683 if s>0 else 64391, W, 4*s, -11, 4, 'XY')
    for x in (1, 3):
        pin(x*s, -11, 2.5, 'z')
    for x in (4, 5):
        pin(x*s, -11, 3.5, 'z')
    pin(4*s, -13, -.5, outward(s), 6587, T)
stage(69, 72,
      'Pin the white side panels to five-hole beams. Seat the geared frame on the motor, panels forward. Capture both side angles with the tan studded axles.',
      'Fest de hvite sidepanelene på femhullsbjelker. Sett girrammen på motoren med panelene frem. Lås sidevinklene med beige aksler med knott.',
      'Закрепите белые панели на пятидырочных балках. Опустите раму на мотор панелями вперёд. Зафиксируйте уголки бежевыми осями с выступом.',
      'Stecke die weißen Verkleidungen an 5er-Träger. Setze den Getrieberahmen mit den Verkleidungen nach vorn auf den Motor. Sichere die Winkel mit beigen Noppenachsen.')
for s in sides:
    pin(s, -15, 2, 'z', 3706, B)
    place(6536, R, s, -15, 1, 'zy')
    place(32039, G, s, -15, 3, 'xy')
    place(42003, R, s, -16, 4, 'ZY')
for z in (0, 3):
    place(32184, R, 0, -15, z, 'zx')
place(42003, R, 0, -18, 4, 'zy')
pin(0, -17, 4, 'x', 6558)
stage(73, 77,
      'Feed two 6L shafts from the rear. Align the red crossbars before pushing them flush. Add the grey sockets and form the red neck link around the blue pin.',
      'Før inn to 6L-aksler bakfra. Rett inn de røde tverrstykkene før akslene skyves inn. Legg til grå fester og sett sammen den røde halslenken rundt den blå pinnen.',
      'Сзади вставьте две оси 6L. Выровняйте красные перекладины и задвиньте оси. Добавьте серые втулки и соберите красную тягу шеи вокруг синего штифта.',
      'Schiebe zwei 6L-Achsen von hinten ein. Richte die roten Querstege aus und drücke die Achsen hinein. Ergänze graue Aufnahmen und baue die rote Halsstange um den blauen Stift.')

# Head linkage. The crank pin is at (Y,Z)=(-18.2,2.6).
# The difference to the ball above is (-4.8,+1.4), exactly five pitches.
place(95654, W, 0, -23, 4, 'Xy')
pin(0, -23, 5, 'x', 4519, G)
pin(0, -23, 4, 'x', 6558)
place(48989, G, 0, -23, 0, 'yz')
for s in sides:
    beam(7, s, -23, 1)
pin(0, -23, 2, 'y', 6558)
pin(0, -23, 1, 'y')
pin(0, -23, 0, 'x', 32073, G)
place(32034, R, 0, -24, 2, 'yx')
for s in sides:
    place(32013, R, 3*s, -23, 0, 'yz' if s>0 else 'yZ')
    pin(3*s, -23.5, 0, 'y')
stage(78, 82,
      'Face the infrared window forward. Sandwich its tab and the grey four-pin block between seven-hole beams. Leave the rear shaft centred.',
      'La IR-vinduet vende frem. Klem sensorfestet og den grå blokken med fire pinner mellom sjuhullsbjelkene. Sentrer bakakselen.',
      'Направьте ИК-окно вперёд. Зажмите ушко датчика и серый блок с четырьмя штифтами между семидырочными балками. Отцентрируйте заднюю ось.',
      'Richte das Infrarotfenster nach vorn. Fasse Sensorlasche und grauen Vierstiftblock zwischen 7er-Träger. Zentriere die hintere Achse.')
for s in sides:
    pin(s, -21, 1.5, 'z', 3706, B)
    place(3713, R, s, -21, 4, 'xy')
    place(6536, R, s, -21, 1, 'zy')
    place(42003, R, 2*s, -21, 0, 'yz')
    pin(2*s, -21.5, 1, 'y')
    pin(2*s, -20, 0, 'y', 32062, R)
for z in (2, 3, -1):
    place(32184, R, 0, -21, z, 'zx')
place(42003, R, 0, -20, -1, 'xy')
beam(5, 0, -21, 0, 'x', 'z')
pin(0, -20, 0, 'x', 4519, G)
stage(83, 84,
      'Build the red cradle on two parallel 6L axles. Fit the bushes at the front. Clip the cradle under the head with the single long tab down.',
      'Bygg den røde holderen på to parallelle 6L-aksler. Sett foringene foran. Fest holderen under hodet med den lange fliken ned.',
      'Соберите красную опору на двух параллельных осях 6L. Спереди поставьте втулки. Прикрепите опору под головой длинным ушком вниз.',
      'Baue die rote Halterung auf zwei parallelen 6L-Achsen. Setze die Buchsen vorn auf. Befestige die Halterung unter dem Kopf mit der langen Lasche nach unten.')
for s in sides:
    place(64391 if s>0 else 64683, W, 2*s, -24, 4, 'Xy')
    place(61071 if s>0 else 61070, W, 2.5*s, -25, 4, 'XY')
    for y in (-24, -25, -26):
        pin(3*s, y, 4.5, 'z')
    pin(2*s, -25, 3.5, 'Z', 32054)
    place(98568, R, 2*s, -25, 1.5, 'xy', pitch=1)
    for i, angle in enumerate((28, 62)):
        place(98347, W, 3*s, -26, 5.25+.5*i, 'zx', roll=s*angle)
stage(85, 88,
      'Make opposite white cheeks. Give each one a rear-facing blade and two white tips on one pin. Fold the cheeks down together, leaving the window clear.',
      'Lag speilvendte hvite kinn. Fest ett bakovervendt blad og to hvite spisser på samme pinne på hvert kinn. Fell kinnene ned uten å dekke vinduet.',
      'Соберите зеркальные белые щёчки. На каждой направьте лезвие назад и поставьте два белых пера на один штифт. Опустите щёчки, не закрывая окно.',
      'Baue die weißen Wangen spiegelbildlich. Setze je eine Klinge nach hinten und zwei weiße Spitzen auf einen Stift. Klappe beide Wangen herunter. Das Fenster bleibt frei.')
for s in sides:
    place(59443, R, 1.5*s, -23, 4, 'yz')
    pin(2.5*s, -23, 4, outward(-s), 2736)
    place(32005, B, 3*s, -23, 4, 'zx', pitch=-16.2602)
    pin(2.5*s, -18.2, 2.6, outward(-s), 6628)
pin(0, -19, 0, 'X', 32209, D)
place(3713, R, 2, -19, 0, 'yz')
stage(89, 94,
      'Snap both links onto the upper balls and pin their lower ends to the cranks in phase. Secure the head pivot. Route three 25 cm motor leads forward and the 50 cm IR lead down the back.',
      'Klikk begge stag på de øvre kulene og fest nederst til sveivene i samme fase. Lås hodeaksen. Før tre 25 cm motorkabler frem og 50 cm IR-kabelen ned bak.',
      'Защёлкните тяги на верхних шариках. Нижние концы прикрепите к кривошипам в одной фазе. Зафиксируйте ось головы. Ведите три моторных кабеля по 25 см вперёд, ИК-кабель 50 см вниз сзади.',
      'Raste beide Stangen oben auf die Kugeln und unten an den gleich ausgerichteten Kurbeln ein. Sichere die Kopfachse. Führe drei 25-cm-Motorkabel nach vorn und das 50-cm-IR-Kabel hinten hinunter.')

place(95646, W, 0, -7, 11, 'XZ')
for s in sides:
    beam(5, 4*s, -13, 6, 'x', 'z')
    for x in (2, 3):
        pin(x*s, -13, 6.5, 'z')
    for x in (5, 6):
        pin(x*s, -13, 5.5, 'z')
    place(64681 if s>0 else 64393, W, 4*s, -12, 5, 'Xy')
    pin(5*s, -14, 5.5, 'z', 43093)
    place(41669, R, 5*s, -14, 6, 'xz', roll=90*s)
    pin(5*s, -3, 11, outward(-s), 32054)
stage(95, 97,
      'Pin the long white shoulders behind the brick and lock the LCD facing forward. Connect A to the middle motor, B to the left drive as seen from the display, C to the right drive and 4 to infrared.',
      'Fest de lange hvite skuldrene bak EV3-klossen og lås den med skjermen frem. Sett midtmotoren i A, venstre motor sett fra skjermen i B, høyre i C og IR i 4.',
      'Поставьте длинные белые плечи за блоком и закрепите его экраном вперёд. Подключите средний мотор к A, левый со стороны экрана к B, правый к C, ИК-датчик к 4.',
      'Stecke die langen weißen Schultern hinter den Stein und verriegle ihn mit dem Display nach vorn. Vom Display aus gesehen kommt der mittlere Motor an A, links an B, rechts an C und Infrarot an 4.')


def arm(s, first):
    outer, inner = outward(s), outward(-s)
    beam(13, 5*s, -11, 5)
    pin(4.5*s, -11, 0)
    pin(5*s, -11, 2, outer, 32054)
    pin(5*s, -11, 10, outer, 6558)
    place(32271, B, 6*s, -11, 8, 'Yx')
    pin(5.5*s, -11, 8, inner, 43093)
    pin(5.5*s, -12.6, 15.2, 'x', 32062, R)
    place(32348, B, 7*s, -11, 10, 'zX')
    pin(6.5*s, -14.6, 10.8)
    pin(6.5*s, -15.8, 12.4, 'x', 32062, R)
    place(6536, R, 5*s, -12.6, 15.2, 'xy', pitch=38)
    place(6536, R, 6*s, -15.8, 12.4, 'xy', pitch=-53.130102)
    place(42003, R, 5*s, -14.6, 10.8, 'zy', pitch=53.130102)
    pin(7.5*s, -12, 10, inner, 6628)
    if s<0:
        place(95648, W, -8, -14.6, 10.8, 'Xy', pitch=36.869898)
        for y,z in [(-14,10), (-15.2,11.6)]:
            pin(-7.5, y, z)
        stage(first, 104,
              'Build the switch arm on a 13-hole beam. Offset the two bent fingers by one layer. Pin the touch sensor above them, red button facing out, then pivot the beam beside the display.',
              'Bygg bryterarmen på en 13-hullsbjelke. Forskyv bøyene ett lag. Fest trykksensoren over dem med rød knapp ut og heng armen ved skjermen.',
              'На балке с 13 отверстиями соберите руку с кнопкой. Смещайте изогнутые пальцы на один слой. Сверху закрепите датчик касания красной кнопкой наружу. Поставьте руку у экрана.',
              'Baue den Schalterarm auf einem 13er-Träger. Versetze die Winkel um eine Lage. Setze den Berührungssensor mit der roten Taste nach außen darauf und lagere den Arm neben dem Display.',
              [-1.5, -.6, 1])
    else:
        stage(first, 111,
              'Repeat the bent hand and 13-hole arm on the opposite side, leaving this hand open. Put its ball pin in the same relative hole.',
              'Gjenta den bøyde hånden og 13-hullsarmen på motsatt side. La hånden stå åpen og sett kulestiften i tilsvarende hull.',
              'На другой стороне повторите изогнутую кисть и руку с 13 отверстиями. Оставьте кисть открытой. Шаровой штифт поставьте в соответствующее отверстие.',
              'Baue die gebogene Hand und den 13er-Arm auf der Gegenseite. Lasse diese Hand offen. Setze den Kugelstift ins entsprechende Loch.')
    place('3648b', D, 6*s, -13, 2, 'yz')
    pin(6.5*s, -12, 2)
    place(32293, B, 7.5*s, -12, 2, 'Yx', yaw=3.576334*s)
    if s<0:
        stage(105, 106,
              'Clip a long rod onto an offset hole of the grey gear and the hand pin. Route the 35 cm touch cable above the arm and down to input 1.',
              'Fest et langt stag i et hull utenfor tannhjulsnavet og i hånden. Før 35 cm kabelen fra trykksensoren over armen til inngang 1.',
              'Защёлкните длинную тягу в боковом отверстии серой шестерни и на кисти. Уложите кабель датчика касания 35 см над рукой и подключите к входу 1.',
              'Verbinde ein außermittiges Loch des grauen Zahnrads mit der Hand. Führe das 35-cm-Kabel des Berührungssensors über dem Arm zu Eingang 1.',
              [-1.5, -.6, 1])
    else:
        stage(112, 112,
              'Fit the second grey gear and rod. Match the first eccentric position while both hands are level. Check that the rods clear the panels.',
              'Monter det andre grå hjulet og staget. Still tappene likt mens hendene er i samme høyde. Kontroller at stagene går klar av panelene.',
              'Поставьте вторую серую шестерню и тягу. Выровняйте кисти и повторите положение эксцентрика. Проверьте зазор между тягами и панелями.',
              'Montiere zweites graues Zahnrad und Stange. Richte die Exzenter bei gleich hohen Händen gleich aus. Prüfe den Abstand zu den Verkleidungen.')


arm(-1, 98)
arm(1, 107)

# Rear yoke above the motor sockets.
beam(9, 0, -11, -6, 'x', 'y')
for s in sides:
    for x in (2, 4):
        pin(x*s, -10.5, -6, 'y')
    place(48989, G, 2*s, -12, -6, 'zx')
    place(32526, B, s, -13, -6, 'zy' if s<0 else 'zY')
    for z in (-5, -4):
        pin(5*s, -12.5, z, 'y')
    place(64391 if s>0 else 64683, W, 5*s, -12, -6, 'xZ')
stage(113, 117,
      'Build the rear yoke with a nine-hole beam. Put the grey pin blocks on top and the L pieces facing forward. Lower both white fins over the rear corners.',
      'Bygg bakfestet på en nihullsbjelke. Legg de grå blokkene øverst og L-stykkene fremover. Senk de hvite finnene over bakhjørnene.',
      'На балке с девятью отверстиями соберите заднюю опору. Серые блоки сверху, уголки направлены вперёд. Опустите белые панели на задние углы.',
      'Baue den hinteren Bügel auf einem 9er-Träger. Setze die grauen Blöcke oben und die Winkel nach vorn ein. Senke die weißen Flossen über die hinteren Ecken.',
      [-.8, -.65, -1.3])
beam(9, 0, -3, -4, 'x', 'z')
place(95650, W, 0, -3, -3, 'xz')
for s in sides:
    place(32184, R, s, -3, -3, 'xy')
    pin(s, -3, -3.5, 'z')
    pin(0, -3+s, -3, 'x', 4519, G)
stage(118, 120,
      'Place the colour sensor between two red blocks, lens down. Pin it across the lower motor tabs and bring its lead under the brick to input 3. Keep it clear of both treads.',
      'Sett fargesensoren mellom to røde blokker med linsen ned. Fest den på tvers av motorfestene og før ledningen under klossen til inngang 3, unna beltene.',
      'Зажмите датчик цвета между красными блоками линзой вниз. Закрепите на нижних ушках моторов. Проведите кабель под блоком к входу 3 вдали от гусениц.',
      'Setze den Farbsensor mit der Linse nach unten zwischen die roten Blöcke. Befestige ihn quer an den unteren Motorlaschen und führe das Kabel unter dem Stein zu Eingang 3, fern von den Bändern.',
      [-.82, .72, -1.2])

# The independent beacon assembly is shown alongside the tracked robot.
def handset():
    from math import cos, sin, radians
    angle = radians(-27)
    def add(pid, colour, x, y, z, axes='xy', turn=0, roll=0):
        place(pid, colour, x+19, y*cos(angle)-z*sin(angle)-3.5,
              13 + z*cos(angle)+y*sin(angle), axes, -27+turn, roll)
    add(72156, W, 0, 0, 0)
    for s in sides:
        out = outward(s)
        add(32138, G, 3*s, 0, 1.5, 'xz')
        add(32271, B, 3*s, 0, 0, 'YX')
        add(42003, R, 2*s, -.8, -6.6, 'zy', 36.869898)
        for y,z in ((0,-1), (0,-2), (0,-6), (-.8,-6.6)):
            add(2780, B, 2.5*s, y, z)
        add(43093, U, 2.5*s, -1.6, -7.2, outward(-s)+'y')
    stage(121, 122,
          'Start a separate handset. Attach the twin pins beside the buttons. Put the two bent rails along the sides, rising behind the black infrared end.',
          'Begynn på en egen fjernkontroll. Sett dobbeltpinnene ved knappene. Monter de bøyde skinnene på sidene med knekkene opp bak den svarte IR-enden.',
          'Соберите отдельный пульт. Поставьте двойные штифты у кнопок. По бокам установите изогнутые балки загибами вверх за чёрным ИК-окном.',
          'Beginne die separate Fernbedienung. Befestige die Doppelstifte neben den Tasten. Baue beide Seitenträger mit der Biegung nach oben hinter dem schwarzen IR-Ende an.',
          [-1, -.86, 1.45])
    for s in sides:
        add(32009, B, 4*s, 0, -3, 'yx')
        add(6587, T, 4*s, 4, -3, outward(s)+'y')
        add(42610, G, 5*s, 4, -3, 'yz')
        # Two holes between cam centres, eight between ball centres.
        z = -2 + .55**.5
        y = 7.5 + 2*z
        add('6575a', B, 3.25*s, (4+y)/2, (-3+z)/2, 'Zy', degrees(atan2(z+3, y-4)))
        add(2736, G, 3.5*s, 0, 5, outward(s)+'y')
        add(2736, G, 3*s, y, z, outward(s)+'y')
        add(32293, B, 2.75*s, 0, 5, 'yx', degrees(atan2(y, 5-z)))
    stage(123, 123,
          'Add the outer doglegs and little grey rollers. Use the cams as lower anchors. Snap one long link over each pair of balls.',
          'Monter de ytre knekkbjelkene og små grå hjul. Bruk kammene som nedre fester. Klikk et langt stag på hvert kulepar.',
          'Установите внешние балки с двумя изгибами и серые ролики. Кулачки служат нижними опорами. Наденьте длинные тяги на пары шариков.',
          'Setze die äußeren Doppelwinkel und kleinen grauen Rollen auf. Nutze die Nocken als untere Lager. Raste je eine lange Stange auf die Kugelpaare.',
          [-1.6, -.5, 1])
    add(4519, G, 0, -1.6, -7.2, 'xy')
    add(32291, R, 0, -1.6, -7.2, 'xz')
    for s in sides:
        add(32192, R, 2*s, -1.6, -7.2, 'zy' if s>0 else 'Zy')
        add(43093, U, .5*s, -2.1, -7.2, 'Yz')
        add(41669, R, .5*s, -2.6, -7.2, 'xy')
        add(98568, R, 2.35*s, -1.95, -7.2, 'zy' if s>0 else 'Zy', 0, -s*45)
    stage(124, 124,
          'Finish the remote with a 3L axle through the red split block. Add the two angled sockets, central teeth and blades splayed apart. Keep the transmitter uncovered.',
          'Avslutt fjernkontrollen med en 3L-aksel gjennom den røde blokken. Sett på vinkelfestene, tennene i midten og bladene i V. La senderen være fri.',
          'Вставьте ось 3L в красный блок пульта. Добавьте два угловых соединителя, центральные зубья и разведённые в стороны лезвия. Не закрывайте излучатель.',
          'Schiebe zum Abschluss eine 3L-Achse durch den roten Doppelblock der Fernbedienung. Ergänze Winkel, mittlere Zähne und gespreizte Klingen. Halte den Sender frei.',
          [-1, -.8, 1.65])


handset()


# Localised fit checks for inferred features. Keep these in the step text as well as the notes.
def check(pages, en, nb, ru, de):
    for first, _, words, *_ in STEPS:
        if first in pages:
            for i, text in enumerate((en, nb, ru, de)):
                words[i] += ' ' + text


check([26, 42], 'Estimated path. Turn both rims to check the belt stays centred.',
      'Anslått belteføring. Drei felgene og sjekk at beltet ligger midt på.',
      'Путь гусеницы приблизительный. Проверните обода и проверьте центровку.',
      'Geschätzter Verlauf. Drehe die Felgen und prüfe den mittigen Lauf.')
check([46, 53, 73, 83, 95, 113, 118],
      'Hidden joints inferred. Test both pins in their holes before pressing home.',
      'Skjulte fester er anslått. Prøv begge pinnene i hullene før du trykker dem helt inn.',
      'Скрытые крепления предположительны. Примерьте оба штифта перед окончательной посадкой.',
      'Verdeckte Anschlüsse sind geschätzt. Probiere beide Stifte vor dem Eindrücken aus.')
check([62, 66, 89, 105, 112],
      'Phase inferred. Turn by hand through a full cycle, checking both sides for binding.',
      'Fasen er anslått. Drei en hel runde for hånd og sjekk at ingen av sidene går tregt.',
      'Фаза приблизительная. Вручную сделайте полный оборот и проверьте обе стороны на заедание.',
      'Phase geschätzt. Drehe von Hand eine volle Umdrehung und prüfe beide Seiten auf Blockaden.')
check([85, 98, 107, 121, 123, 124],
      'Angle inferred. Check clearance before locking the pivot.',
      'Vinkelen er anslått. Sjekk klaringen før du låser aksen.',
      'Угол приблизительный. Проверьте зазор до фиксации оси.',
      'Winkel geschätzt. Prüfe den Freiraum vor dem Sichern der Achse.')

# The beacon cradle is a separate accessory. Keep the robot out of its detail plates.
FOCUS = {31: 31, 32: 31, 33: 31}
