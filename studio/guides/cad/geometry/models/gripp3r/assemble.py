"""GRIPP3R. All motor, gear and tread centres in Technic hole pitches."""
from pathlib import Path
import sys
from math import sqrt

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from home_steps import (Build, Vec as V, X, Y, Z, U, turn, BLACK as K, BLUE, WHITE as W,
                        RED as R, GREY as G, TAN, DARK, YELLOW)

b = Build(__file__, 4)
part, axle, pin, beam, wheel, step = b.part, b.axle, b.pin, b.beam, b.wheel, b.step
sides = (-1, 1)
side = [1, -.52, .36]
rear = [-.66, -.75, -1]
top = [.3, -1.8, 1]
b.chapter("Claw drive|Klodrift|Привод захвата|Greiferantrieb")
step("4-6", "Put the red axle block in the long frame. Pin the medium motor between the rails and fit its small bevel gear.|Sett den røde akselklossen i den lange rammen. Fest den mellomstore motoren mellom bjelkene og monter det lille koniske tannhjulet.|Вставьте красный блок в длинную раму. Закрепите средний мотор между балками и установите малую коническую шестерню.|Setze den roten Achsblock in den langen Rahmen. Stecke den mittleren Motor zwischen die Balken und setze das kleine Kegelrad auf.", eye=top)
part(64178, G, (0, -7, 4))
part(99455, W, (0, -5, .5), X, U)
part(6536, R, (1, -6, 0), Y, Z)
part(32034, R, (0, -5, 1), Z, Y)
axle(3, (0, -5, 1), Z)
wheel(6589, TAN, (0, -5, 2), Z)
wheel("32123b", YELLOW, (0, -5, 2.25), Z)
for s in sides:
    axle(3, (s*2, -6, 0), Y)
    pin(V(s, -6.5, 0), U, 43093)
    for z in (-1, 1):
        pin(V(s, -6.5, z), U)
step("7-8", "Stack the grey gears on the first two shafts. Centre the last gear between two red bushes on the long axle.|Sett de grå tannhjulene på de to første akslingene. Sentrer siste hjul mellom to røde bøssinger på den lange akslingen.|Соберите серые шестерни на первых двух осях. Установите последнюю между двумя красными втулками на длинной оси.|Setze die grauen Zahnräder auf die ersten beiden Achsen. Zentriere das letzte Rad zwischen zwei roten Buchsen auf der langen Achse.", eye=side)
# Axles cross the width of the box. The 9L shaft reaches the knob gears
# inside the small frames, one on either side of the main frame.
for z, stack in ((3, (3713, 32270)), (5, (18575, 32270, 18575)),
                 (7, (3713, 18575, 3713))):
    axle(9 if z == 7 else 5, V(0, -5, z))
    for x, pid in enumerate(stack, 0 if z == 3 else -1):
        wheel(pid, R if pid == 3713 else G, V(x, -5, z))
step("9-11", "Close the box with a second frame. Pin three short spacers in the corners. Stand a small frame on each side with its long edges vertical.|Lukk med den andre rammen. Fest tre korte avstandsstykker i hjørnene. Sett en liten ramme på hver side med langsidene loddrett.|Закройте второй рамой. Закрепите три короткие распорки по углам. Установите малые рамы по сторонам длинными краями вверх.|Schließe das Gehäuse mit dem zweiten Rahmen. Stecke drei kurze Abstandhalter in die Ecken. Stelle beidseitig je einen kleinen Rahmen hochkant auf.", eye=rear)
part(64178, G, (0, -3, 4))
part(42003, R, (-2, -6, 0), Y, Z)
part(6536, R, (-2, -4, 0), Y, Z)
for x, y, z in ((-2, -8, 6), (2, -8, 6), (2, -2, 2)):
    beam(5, V(x, y, z), Z, Y)
    for d in (-2, 2):
        pin(V(x, y+(.5 if y == -8 else -.5), z+d), Y)
for s in sides:
    part(64179, G, (5*s, -5, 7), X, -Z)
    wheel(32072, K, (4*s, -5, 7), X)
step("12-15", "Join the long grey axles in the red sleeve. Space four upright brackets along the bar. Fit the rubber tyre to the pulley and attach the bar below the claw.|Koble de lange grå akslingene med den røde hylsen. Fordel fire fester på stangen. Sett dekket på remskiven og fest stangen under kloen.|Соедините длинные серые оси красной муфтой. Разместите четыре стойки вдоль осей. Наденьте шину на шкив и закрепите узел под захватом.|Verbinde die langen grauen Achsen mit der roten Hülse. Verteile vier Halter auf der Stange. Ziehe den Reifen auf die Riemenscheibe und setze die Stange unter den Greifer.", eye=[.55, .65, 1])
part(32034, R, (0, -2, 8), Y, Z)
for s in sides:
    axle(7, (4*s, -2, 8))
    wheel(3713, R, (s*2, -2, 8))
    for x in (3, 7):
        part(42003, R, (s*x, -3, 8), X, U)
        pin(V(s*x, -4, 7.5), Z)
pin(V(0, -2.25, 9), Y, 87083, DARK)
for pid, col in (("4185a", G), (2815, 256)):
    wheel(pid, col, (0, -.85, 9), Y)
wheel("32123b", YELLOW, (0, -1.35, 9), Y)
wheel(3713, R, (0, -2.1, 9), Y)
part(32138, R, (0, -3.35, 9))
for s in sides:
    beam(3, (s, -3, 9), Y, X)
    pin(V(s, -3, 9), Z, 6558)
step("15-18", "Pin the 15-hole crossbar above the frames. Stack three bent beams for the first jaw. Trap the small roller at its tip and insert the long pivot.|Fest 15-hullsbjelken over rammene. Legg tre bøyde bjelker over hverandre til første klo. Sett den lille rullen ytterst og skyv inn den lange dreieakslingen.|Закрепите балку длиной 15 над рамами. Сложите три изогнутые балки первой губки захвата. Вставьте ролик на конце и длинную поворотную ось.|Stecke den 15er-Querbalken über die Rahmen. Schichte drei Winkelbalken für die erste Backe. Setze die kleine Rolle an die Spitze und schiebe die lange Gelenkachse ein.", eye=side)
beam(15, (0, -8, 8), X, Z)
for s in sides:
    pin(V(7*s, -8, 7), -Z, 6558)
    pin(V(2*s, -8, 7.5), Z)


def jaw(s):
    pivot = V(s*5, -5, 7)
    out = turn(Z, s*X, 8)
    inside = turn(-s*X, Z, 8)
    bend = pivot+8*out
    tip = bend+4*inside
    for h in (-2, 0, 2):
        part(32009, K, bend+h*Y, inside, out.cross(inside))
    for h in (-1, 1):
        part(48989, G, pivot+h*Y+3*out, inside, out)
    axle(3, tip+Y, Y)
    wheel(42610, G, tip+Y, Y)
    wheel(50951, 256, tip+Y, Y)
    axle(3, pivot+2*Y, Y)
    pin(pivot+U, U, 55013, DARK)
    wheel(32072, K, pivot+U, Y)


jaw(1)
step("19-23", "Mirror the three layers and roller. Fit the second pivot, bridge the two jaws with the bent levers and connect the motor to A.|Speil de tre lagene og rullen. Sett i den andre dreieakslingen, koble kjevene med de bøyde armene og koble motoren til A.|Зеркально соберите три слоя и ролик. Вставьте вторую ось, соедините губки изогнутыми рычагами и подключите мотор к A.|Spiegle die drei Lagen und die Rolle. Setze die zweite Achse ein, verbinde beide Backen mit den Winkelhebeln und schließe den Motor an A an.", eye=top)
jaw(-1)
for s in sides:
    beam(32140, (s*5, -9, 7), Z, -s*Y)

b.chapter("Triangular tracks|Trekantede belter|Треугольные гусеницы|Dreieckige Laufwerke")


def tread(centre):
    # Three tangents, with five + five + two 30-degree segments around their ends.
    # Offset the crown so both upper runs have an integral number of
    # 1L segments. Lower rim spacing is 11L and the upper runs are 7L, 6L.
    offset = (7**2-6**2)/(2*11)
    height = sqrt(6**2-(5.5-offset)**2)
    points = [centre+5.5*Z, centre-5.5*Z, centre+height*U+offset*Z]
    for a, phi, count in zip(points, (30, 180, 330), (5, 5, 2)):
        for i in range(count):
            ang = phi+30*(i+1)
            part("53992k02", 256, a, turn(Z, Y, ang), turn(Y, -Z, ang))
    for i, count in enumerate((11, 7, 6)):
        start, end = points[i], points[(i+1) % 3]
        tangent = (end-start).unit()
        for j in range(count):
            part("53992k01", 256, start+(end-start)*((j+.5)/count), tangent, tangent.cross(X))


def motor(s):
    centre = V(s*5.5, -2.5, -1)
    part(95658, W, centre+Z*5.5)
    axle(5, centre-2*Z-4*Y)
    part(42003, R, centre-2*Z-4*Y, X, Z)
    for d in sides:
        beam(13, centre+2*d*X-.5*Z, Z)
        pin(centre+1.5*d*X-2*Z, d*X, 6558 if d == s else 2780)
        pin(centre+1.5*d*X-3*Z, d*X)
        shaft = centre+d*5.5*Z
        pin(shaft+1.5*s*X, s*X, 55013, DARK)
        wheel("32123b", YELLOW, shaft+2.75*s*X)
        wheel(56145, K, shaft+4.25*s*X)
        wheel("32123b", YELLOW, shaft+5.75*s*X)


def idler(s):
    centre = V(s*9.75, -2.5, -1)
    q = centre+.5*Z
    pin(q+3*U, X, 87083, DARK)
    for d in sides:
        beam(32526, q+4*U+1.5*d*X, Y, -X)
        beam(5, q+d*.5*X-2*Z, Z)
        wheel(32498, G, q+3*U+.5*d*X)
    for dz in (-2, 0):
        pin(q+dz*Z, X, 6558)
    part(48989, G, q-3*Z, Y, Z)
    tread(centre)


step("26-28", "Pin two 13-hole rails along the first large motor. Slide the stop axles through hub and rear rail. Centre both rims between yellow half bushes.|Sett to 13-hullsbjelker langs første store motor. Før stoppakslingene gjennom nav og bakre feste. Sentrer felgene mellom gule halvbøssinger.|Закрепите две балки длиной 13 вдоль первого мотора. Проденьте оси с упорами через ступицу и заднее крепление. Зажмите ободы между жёлтыми полувтулками.|Stecke zwei 13er-Balken an den ersten großen Motor. Schiebe die Anschlagachsen durch Nabe und hintere Halterung. Zentriere die Felgen zwischen gelben Halbbuchsen.", eye=side, start=7)
motor(1)
step("29-32", "Build the raised gear pair between two L-beams. Stretch a track around the two rims and both gears. Pin the unit alongside the claw drive.|Sett to tannhjul mellom L-bjelkene. Tre beltet rundt felger og tannhjul. Fest enheten ved siden av klodriften.|Установите пару шестерён между уголками. Натяните гусеницу на оба обода и шестерни. Прикрепите узел сбоку от привода захвата.|Setze das erhöhte Zahnradpaar zwischen die L-Balken. Spanne eine Kette über beide Felgen und Zahnräder. Stecke die Einheit seitlich an den Greiferantrieb.", eye=side)
idler(1)
step("33-35", "Mirror the second motor and rails. Point the red hub outwards and fit both axle stops on the inside.|Speil den andre motoren og bjelkene. Vend det røde navet ut og sett begge stoppene på innsiden.|Зеркально установите второй мотор и балки. Направьте красную ступицу наружу и оба упора внутрь.|Spiegle den zweiten Motor und die Balken. Die rote Nabe zeigt nach außen, beide Anschläge nach innen.", eye=[-1, -.55, .35], start=9)
motor(-1)
step("36-39", "Pin the other two gears above their rail. Seat the second belt over both rims and gears, then join this side to the claw frame.|Sett de to andre tannhjulene over bjelken. Tre det andre beltet rundt felgene og hjulene. Fest siden til klorammen.|Установите вторую пару шестерён над балкой. Натяните вторую гусеницу на ободы и шестерни. Соедините с рамой захвата.|Montiere das zweite Zahnradpaar über dem Balken. Spanne die zweite Kette über die Räder und stecke die Baugruppe an den Greiferrahmen.", eye=[-1, -.55, .35])
idler(-1)

b.chapter("EV3 cradle|Feste for EV3|Крепление EV3|EV3-Halterung")
step("40-43", "Bridge the underside with two 15-hole beams. Turn the robot up and fit the red sockets and pairs of short beams over the motors.|Sett to 15-hullsbjelker på tvers under roboten. Snu den og fest røde koblinger og korte bjelker over motorene.|Соедините низ двумя балками длиной 15. Переверните робота и закрепите красные соединители и короткие балки над моторами.|Verbinde die Unterseite mit zwei 15er-Balken. Drehe den Roboter um und setze rote Verbinder und kurze Balken auf die Motoren.", eye=[.5, 1, -.7])
for z in (-4, 3):
    beam(15, (0, -1.5, z), X, Y)
    for x in (-7, -3, 3, 7):
        pin(V(x, -2, z), Y)
for s in sides:
    beam(5, (s*4, -8.5, -5), Z, Y)
    part(42003, R, (3*s, -8, -4), X, Z)
    pin(V(s*4, -7.5, -4), Y, 6558)
    pin(V(s*4, -8, -6), Y)
    beam(3, (s*1.5, -8, -2), Z)
    pin(V(s*1.5, -7.5, -1), Y)
    pin(V(s*1.5, -7.5, -3), Y, 6558)
step("44-48", "Pin a short spacer to each bent side rail. Slide in both grey axles and fit a red stop pin at each rear pivot.|Fest et kort avstandsstykke på hver sidebjelke. Sett inn grå akslinger og en rød stoppepinne ved hvert bakre ledd.|Установите короткую распорку на каждой боковой балке. Вставьте серые оси и красные штифты в задние шарниры.|Setze je einen Abstandhalter an die gebogenen Seitenbalken. Schiebe beide grauen Achsen ein und stecke rote Anschlagstifte in die hinteren Gelenke.", eye=rear, start=11)
for s in sides:
    beam(3, (s*3, -8, -1), Z)
    part(32271, K, (s*4, -8, 0), U, -X)
    axle(3, (s*3, -8, -1))
    pin(V(s*2.5, -8, 0), s*X)
    pin(V(s*3.5, -8, -2), s*X)
    pin(V(5*s, -9.6, -7.2), s*X, 32054)
    pin(V(s*4.5, -8, -6), s*X, 43093)
    part(6536, R, (s*5, -9.6, -7.2), X, Y)
step("49-52", "Fit the rear L-brackets and the two black links. Tilt the EV3 with its screen towards the rear. Connect A to the claw and B and C to the drives with 25 cm leads.|Fest bakre L-braketter og to svarte stag. Vipp EV3 med skjermen bakover. Koble A til kloen og B og C til drivmotorene med 25 cm kabler.|Закрепите задние уголки и две чёрные тяги. Наклоните EV3 экраном назад. Подключите захват к A и моторы к B и C кабелями 25 см.|Befestige die hinteren L-Halter und die beiden schwarzen Stangen. Neige den EV3 mit dem Display nach hinten. Verbinde den Greifer mit A und die Antriebe mit B und C über 25-cm-Kabel.", eye=rear)
rise = turn(U, Z, 35)
back = rise.cross(-X)
ev3 = V(0, -15, -6)
part(95646, W, ev3, X, -back)
for s in sides:
    q = V(5*s, -9.5, -7)
    beam(32140, q, -Z, s*X)
    beam(3, q-X*s, -Z)
    pin(q-Z, s*X, 6558)
    pin(q-2*Z, s*X, 6558)
    pin(q-2*Z+s*X*1.5, s*X, 32054)
    axle(3, q-s*X)
    p = V(5*s, -8, -.5)
    link = (ev3+3*rise+5*s*X-p).unit()
    beam(32293, p, link, s*X)
    for joint in (p, p+8*link):
        pin(joint-.5*s*X, s*X, 6628)
b.chapter("Practice load|Øvingslast|Груз для захвата|Übungslast")
step("53-55", "Join the two feet around a T-beam. Thread the short axles through the red blocks. Stand two tall red beams over the feet and brace them at the top.|Koble føttene med en T-bjelke. Før korte akslinger gjennom de røde klossene. Sett to røde bjelker oppå og bind dem sammen øverst.|Соедините опоры Т-балкой. Вставьте короткие оси в красные блоки. Поставьте две длинные красные балки и скрепите их вверху.|Verbinde die Füße mit einem T-Balken. Schiebe kurze Achsen durch die roten Blöcke. Stelle zwei rote Balken auf die Füße und verbinde sie oben.", eye=side, start=14)
foot = V(17.5, -.7, 15)
beam(60484, foot, U, X)
pin(foot, X, 32556)
for s in sides:
    beam(7, foot+s*X, Z)
    beam(11, foot+6*U+s*X, U, X, R)
    pin(foot+U*(1+(s+1)//2), X*s, 6558)
    pin(foot+U*(9+(s+1)//2), X, 32556)
    axle(4, foot+s*Z)
    axle(4, foot+11.5*U+s*Z, Y)
    part(32184, R, foot+2*s*X, X, Z)
    part(32184, R, foot+10*U+s*X, Y, Z)
step("56-57", "Stack four large tyres around the red beams. Lock the gear and thin beam on top. Keep the tower separate.|Tre fire store dekk over de røde bjelkene. Lås tannhjulet og den tynne bjelken på toppen. Sett tårnet for seg.|Наденьте четыре шины на красные балки. Закрепите шестерню и тонкую балку сверху. Поставьте башню отдельно.|Schiebe vier große Reifen über die roten Balken. Sichere Zahnrad und dünnen Balken oben. Stelle den Turm getrennt auf.", eye=side, start=14)
for i in range(4):
    wheel(44309, 256, foot+(2.1+2.7*i)*U, Y)
wheel(32498, G, foot+12.4*U, Y)
beam(6632, foot+13.15*U+Z, -Z, Y, G)

b.chapter("Shoulders and chest|Skuldre og bryst|Плечи и грудь|Schultern und Brust")
shoulder = V(0, -21, -1)
ir = shoulder+2*U


def bracket(s):
    q = shoulder+s*5*X
    for d in sides:
        part(32271, K, q+s*d*X, -back, X)
        pin(q+s*d*X+2*Y, Z)
        axle(2, q+s*d*X+U, Z)
    axle(3, q)
    pin(q+Y, X, 6558)
    part(48989, G, q+3*Y, Y, Z)
    part(32138, R, q+Z)
    part(41678, R, q+U)
    pin(q+5*Y, X, 32054)
    axle(8, shoulder+4*s*X)
    part(42003, R, q+3*s*X+Y)
    part(62462, G, q+1.5*s*X)
    part(6536, G, q+.5*s*X, X, Y)
    axle(2, q+.5*s*X+Y+.5*Z, Z)


step("60-63", "Join two bent rails with grey and red crosspieces. Pin the first shoulder to the brick and pass the axle through the grey sleeve.|Koble to bøyde bjelker med grå og røde tverrstykker. Fest første skulder til klossen og før akslingen gjennom den grå hylsen.|Соедините две изогнутые балки серой и красной поперечинами. Установите первое плечо на блок и вставьте ось в серую втулку.|Verbinde zwei Winkelbalken mit grauen und roten Querstücken. Befestige die erste Schulter am Stein und führe die Achse durch die graue Hülse.", eye=side, start=13)
bracket(1)
step("64-68", "Face the infrared sensor forward. Stack short black beams under it, then join it to the first shoulder with the red sleeve.|Vend infrarødsensoren fremover. Sett korte svarte bjelker under og koble den til første skulder med den røde hylsen.|Направьте ИК-датчик вперёд. Установите короткие чёрные балки снизу и соедините датчик с первым плечом красной муфтой.|Richte den Infrarotsensor nach vorn. Setze kurze Balken darunter und verbinde ihn über die rote Hülse mit der ersten Schulter.", eye=top, start=16)
part(95654, W, ir, -X, Y)
for s in sides:
    beam(3, ir+s*X+Y, Y)
    beam(3, ir+2*s*X+Y, Y)
    part(59443, R, shoulder+3*s*X, X, Y)
    pin(ir+s*X, X*s, 6558)
    axle(3, ir+Y+s*X)
axle(5, shoulder)
beam(2, ir+Y, Y)
step("69-74", "Mirror the second shoulder. Pin the long rear crossbar across the brick and route the infrared lead to input 4.|Speil den andre skulderen. Fest den lange tverrbjelken bak klossen og før sensorkabelen til inngang 4.|Зеркально установите второе плечо. Закрепите длинную поперечину за блоком и подключите ИК-датчик к входу 4.|Spiegle die zweite Schulter. Setze den langen Querbalken hinter den Stein und schließe den Infrarotsensor an Eingang 4 an.", eye=rear, start=13)
bracket(-1)
beam(15, shoulder-3*Z, X, Z)
for s in sides:
    pin(shoulder+5*s*X-2.5*Z, Z)


def lapel(s):
    p = shoulder+4*s*X+1.6*Z
    inward = turn(Y, -s*X, 42)
    beam(32348, p, inward, Z)
    beam(32140, p+X*s, Y, Z)
    part(64683 if s > 0 else 64391, W, p+Z, turn(X, Y, 35*s), -Z)
    part(41678, G, p+2*Y, X, Z)
    part(42003, R, p+3*Y)
    part(32184, R, p+3*Y-2*s*X)
    axle(2, p+.5*Z, Z)
    axle(2, p+2*Y+.5*Z, Z)
    axle(3, p+2*Y, X)
    pin(p+inward, Z, 32054)
    pin(p+2*inward, Z, 43093)
    pin(p+3*inward, Z)
    pin(p+4*inward, Z)
    beam(2, p+3*inward, Y, Z)
    for i in range(2):
        beam(41669, p+(i+3)*inward+Z, inward, Z, R)


step("75-78", "Pin a short white panel over the first pair of bent beams. Fit two red teeth and tilt the panel inward under the sensor.|Fest et kort hvitt panel over de bøyde bjelkene. Sett på to røde tenner og vipp panelet innover under sensoren.|Закрепите короткую белую панель на паре изогнутых балок. Установите два красных зуба и наклоните панель внутрь под датчик.|Stecke die kurze weiße Verkleidung auf zwei Winkelbalken. Setze zwei rote Zähne an und neige sie unter dem Sensor nach innen.", eye=[1, -.3, 1], start=16)
lapel(1)
step("79-82", "Reverse the bracket and panel for the other side. The two red edges meet below the sensor.|Speil festet og panelet på den andre siden. De røde kantene møtes under sensoren.|Зеркально соберите крепление и панель с другой стороны. Сведите красные края под датчиком.|Spiegle Halter und Verkleidung auf der Gegenseite. Beide roten Kanten treffen sich unter dem Sensor.", eye=[-1, -.3, 1], start=16)
lapel(-1)
step("83-87", "Join the two long white breastplates around a bent centre beam. Add the red teeth and two grey gears. Clip white covers over the shoulder axles.|Koble de lange brystpanelene rundt en bøyd midtbjelke. Sett på røde tenner og to grå tannhjul. Fest hvite deksler over skulderakslingene.|Соедините нагрудные панели вокруг изогнутой балки. Установите красные зубья и две серые шестерни. Закройте плечевые оси белыми кожухами.|Verbinde die langen Brustplatten um den gebogenen Mittelbalken. Ergänze rote Zähne und zwei graue Zahnräder. Stecke die weißen Abdeckungen auf die Schulterachsen.", eye=[.3, -.5, 1], start=16)
p = shoulder+Y+3*Z
part(32009, K, p+2*Y, Z, -X)
for s in sides:
    part(64681 if s > 0 else 64393, W, p+2*s*X, X, -Z)
    pin(p+1.5*s*X, s*X, 6558)
    pin(p+2*s*X+3*Y, Z)
    pin(p+2*s*X+Y, Z, 43093)
    beam(41669, p+1.5*s*X+Z, s*X, Z, R)
    axle(2, p+1.5*s*X+2*Z)
    wheel(32269, G, p+2*s*X+2*Z)
    part(61071 if s == 1 else 61070, W, shoulder+s*7*X+U, -X, Y)

b.chapter("Arm links|Armstag|Тяги рук|Armgestänge")


def forearm(s):
    wrist = V(s*7, -8, 8)
    upper = shoulder+8*s*X
    link = turn(Y, s*X, 40)
    lateral = turn(-s*X, Y, 40)
    elbow = upper+link*7.2+lateral*1.6
    length = (elbow-wrist).unit()
    normal = length.cross(Y).unit()
    outer = normal*s
    up = length.cross(normal)
    # The 8-by-4 offset of the bent beam runs from the fourth wrist hole
    # to the elbow. Rotate both local axes so its end lands at the pivot.
    long_leg = (2*length+up).unit()
    short_leg = (length-2*up).unit()
    for d in sides:
        part(32009, K, elbow-4*short_leg+normal*d,
             short_leg, long_leg.cross(short_leg))
        pin(wrist+length*(d+4), normal, 6558)
        pin(wrist+length*(d+2)+outer*1.5, outer)
    beam(9, wrist+4*length, length, normal)
    axle(3, wrist, normal)
    axle(3, elbow-up, normal)
    part(48989, G, wrist+5*length, up, length)
    part(42003, R, wrist+length, normal, length)
    part(32184, R, elbow+length, normal, length)
    part(32192, R, wrist+outer, normal, up)
    part(32192, R, elbow+outer, normal, up)
    for p in (elbow, wrist):
        pin(p+.5*normal, normal, 43093)
    part(64681 if s > 0 else 64393, W, elbow+2*outer, -normal, up)
    for i in (2, 4):
        pin(elbow-i*length+1.5*outer, outer)
    pin(elbow+2.5*outer, outer, 43093)
    beam(41669, elbow+3*outer, -length, normal, W)
    for d in sides:
        part(32271, K, upper+Z*d, lateral, link.cross(lateral))
        pin(upper+link*(3+d), Z, 43093)
    axle(3, upper)
    axle(3, elbow, Z)
    part(48989, G, upper+link*4, Z, link)
    part(87082, G, upper+link*6)
    part(32013, R, upper+link, X, Y)
    axle(2, upper+link+X*.5)
    pin(upper+link*2, X, 32054)
    beam(41669, upper+link*3, U, X, W)


step("88-95", "Line the first forearm with a long white panel. Enclose the grey connector between the upper rails. Seat the elbow axle and join shoulder and wrist.|Fest et langt hvitt panel på underarmen. Lås den grå koblingen mellom bjelkene. Sett inn albueakslingen og fest skulder og håndledd.|Закройте предплечье длинной панелью. Зажмите серый соединитель между балками. Вставьте локтевую ось и соедините плечо с запястьем.|Setze eine lange weiße Verkleidung an den Unterarm. Fasse den grauen Verbinder zwischen den Balken ein. Setze die Ellbogenachse ein und verbinde Schulter und Handgelenk.", eye=side, start=16)
forearm(1)
step("96-103", "Build the opposite arm with the other long panel. Insert both pivots from outside and keep the links clear of the track.|Bygg den andre armen med motsatt panel. Sett begge akslingene inn utenfra og hold stagene unna beltet.|Соберите вторую руку с зеркальной панелью. Вставьте обе оси снаружи, оставьте зазор между тягами и гусеницей.|Baue den zweiten Arm mit der anderen Verkleidung. Stecke beide Achsen von außen ein und halte die Stangen von der Kette fern.", eye=[-1, -.5, .3], start=16)
forearm(-1)
step("104-107", "Add a red angled connector and two blue axle pins to each long outer cover. Fit the short white shoulder plates above them.|Fest en rød vinkelkobling og to blå akselpinner på hvert ytterpanel. Sett de korte hvite skulderpanelene over.|Закрепите красный уголок и два синих штифта на каждой длинной панели. Сверху поставьте короткие белые наплечники.|Setze einen roten Winkelverbinder und zwei blaue Achsstifte an jede lange Außenverkleidung. Montiere darüber die kurzen weißen Schulterplatten.", eye=rear, start=16)
for s in sides:
    p = shoulder+s*8*X
    down = turn(Y, s*X, 25)
    outward = turn(X, U, 25*s)
    part(64681 if s > 0 else 64393, W, p+outward*s*2, -Z, -outward)
    part(64683 if s > 0 else 64391, W, p+3*Z, X, -Z)
    for i in (1, 3):
        pin(p+down*i+1.5*s*outward, s*outward, 43093)
    part(32013, R, p+down*3, X, Y)

b.chapter("Crest and touch switch|Hodepynt og trykksensor|Гребень и датчик касания|Kopfschmuck und Tastsensor")
step("108-111", "Build the helmet from two L-shaped sides, red blocks and four small white blades. Pin a short white cover to each side.|Bygg hjelmen av to L-formede sider, røde klosser og fire små hvite blader. Fest et kort hvitt deksel på hver side.|Соберите шлем из двух уголков, красных блоков и четырёх белых лезвий. По бокам закрепите короткие белые панели.|Baue den Helm aus zwei L-förmigen Seiten, roten Blöcken und vier kleinen weißen Klingen. Stecke beidseitig eine kurze weiße Verkleidung auf.", eye=side, start=25)
crown = ir+U*4
axle(3, crown)
part(32184, R, crown)
part(32014, R, crown+Y)
for s in sides:
    beam(32140, crown+s*X, Z, s*X)
    beam(32140, crown+s*X+2*Z, U, s*X)
    pin(crown+s*X+Z, s*X, 6558)
    pin(crown+2*Z+1.5*s*X, s*X)
    pin(crown+s*X+Y, s*X)
    part(64683 if s > 0 else 64391, W, crown+2*s*X-2*Z, s*Y, -s*X)
    pin(crown+1.5*s*X, s*X)
    pin(crown+1.5*s*X-2*Z, s*X)
    for d in (.75, 1.25):
        part(98347, W, crown+d*s*X+3*Z, -X, Y)
step("112-116", "Fit the red sockets to a seven-hole bar. Fan four blades upwards, attach the bar to the helmet and insert the last pair sideways. Fit it above the sensor.|Fest de røde koblingene på en sjuhullsbjelke. Spre fire blader oppover, fest bjelken til hjelmen og sett de siste to ut til siden. Fest hjelmen over sensoren.|Поставьте красные крепления на балку длиной 7. Расправьте четыре лезвия вверх. Закрепите балку на шлеме и вставьте ещё два лезвия по бокам. Наденьте шлем на датчик.|Stecke die roten Halter auf einen 7er-Balken. Fächere vier Klingen nach oben auf. Setze den Balken an den Helm und stecke das letzte Paar seitlich ein. Befestige den Helm über dem Sensor.", eye=[-.65, -.42, 1], start=25)
beam(7, crown, X, Z)
for s in sides:
    for x in (1, 2, 3):
        p = crown+s*x*X+U
        pin(p-U, Z, 6558 if x != 2 else 2780)
        if x != 3:
            part(32013, R, p, X, Z)
        vector = (turn(U, Z, 39) if x == 1 else
                  turn(U, -Z, 46) if x == 2 else turn(s*X, -Z, 16))
        normal = X if x < 3 else Y
        part("98568p02", R, p, normal, normal.cross(vector))
wheel(42610, G, crown+U, X)
step("119-122", "Fit two L-beams to the touch sensor. Add the grey crosspieces and red bushes. Place it underneath, button towards the claw. Connect input 1 and set the beacon beside the load.|Fest to L-bjelker på trykksensoren. Sett på grå tverrstykker og røde bøssinger. Monter under roboten med knappen mot kloen. Koble til inngang 1 og legg fjernkontrollen ved lasten.|Прикрепите два уголка к датчику касания. Добавьте серые соединители и красные втулки. Установите снизу кнопкой к захвату. Подключите вход 1 и положите пульт у груза.|Bringe zwei L-Balken am Tastsensor an. Ergänze graue Querverbinder und rote Buchsen. Setze ihn unten mit der Taste zum Greifer ein. Schließe Eingang 1 an und lege die Fernbedienung neben die Last.", eye=[-.5, .8, .85])
touch = V(0, -1.75, 2)
part(95648, W, touch, -X, Y)
axle(5, touch)
for s in sides:
    beam(32140, touch+s*2*X, -Z, X)
    part(48989, G, touch+2*s*X-2*Z, Y, Z)
    wheel(3713, R, touch+2*s*X)
    for z in (1, 3):
        pin(touch+2*s*X+U-z*Z, Y)
part(72156, W, (-17.5, -2.5, 14))
b.finish()
