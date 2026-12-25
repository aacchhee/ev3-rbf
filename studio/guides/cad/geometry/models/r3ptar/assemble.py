"""R3PTAR from the LEGO 31313 drawings. Positions in hole pitches."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from home_steps import (Build, Vec as V, X, Y, Z, U, turn, BLACK as K, BLUE, WHITE as W,
                        RED as R, GREY as G, TAN, DARK, YELLOW)

b = Build(__file__, 4)
part, axle, pin, beam, wheel, step = b.part, b.axle, b.pin, b.beam, b.wheel, b.step
sides = (-1, 1)
side = [1, -.5, .23]
rear = [-1, -.55, -.35]


def blade(p, direction, normal=X):
    part("98568p02", R, p, normal, normal.cross(direction))


def corner(p, a, c):
    # A 32009 reaches eight holes along a and four along c from a virtual corner.
    part(32009, K, p, c, c.cross(a))


def flank(p, direction, up, long=True):
    # Local +Z follows the taper. The mirrored panel is a separate mould.
    lateral = direction.cross(up)
    for s in sides:
        pair = (64681, 64393) if long else (64683, 64391)
        part(pair[s > 0], W, p + 2*s*lateral, lateral, -up)


b.chapter("Tail|Hale|Хвост|Schwanz")
step("4-7", "Bridge two bent beams with the grey block. Fit the white tooth and angle the red blade up.|Koble to knekkbjelker med den grå klossen. Sett på den hvite tannen og vipp det røde bladet opp.|Соедините две изогнутые балки серым блоком. Поставьте белый зуб и направьте красное лезвие вверх.|Verbinde zwei Winkelbalken mit dem grauen Block. Setze den weißen Zahn auf und richte die rote Klinge nach oben aus.", eye=side)


def fork(p, tip):
    for s in sides:
        part(32271, K, p+s*X, U, -X)
    axle(3, p)
    part(48989, G, p-3*Z, Y, -Z)
    pin(p-2*Z-.5*Y, U, 43093)
    beam(41669, p-2*Z+U, Z, U, W)
    part(32184, R, p, X, Y)
    axle(2, p+Y+.5*Z, Z)
    if tip:
        q = p-7.2*Z+1.6*U
        axle(3, q)
        part(6536, G, q, X, turn(-Z, U, 53.13))
        blade(q+U, turn(-Z, U, 53.13))
    else:
        for i in (5, 6):
            pin(p-i*Z, X, 6558)
        for s in sides:
            part(32271, K, p-4*Z+2*s*X, U, -X)
            axle(2, p-11.2*Z+1.6*U+1.5*s*X)
        part(92907, G, p-11.2*Z+1.6*U)


fork(V(0, -3.6, -57.2), True)
step("8-11", "Offset the second pair with two blue pins. Trap the two red axles in the joint and attach the tip.|Forskyv det andre paret med to blå pinner. Lås de røde akslingene i leddet og fest spissen.|Сместите вторую пару на двух синих штифтах. Закрепите две красные оси в шарнире и присоедините кончик.|Versetze das zweite Paar mit zwei blauen Stiften. Sichere beide roten Achsen im Gelenk und befestige die Spitze.", eye=rear)
fork(V(0, -2, -46), False)
step("12-17", "Join two 15-hole rails with L-beams. Add the white covers and hinge the narrow end to the tail.|Koble to 15-hullsbjelker med L-bjelker. Fest de hvite dekslene og heng den smale enden på halen.|Соедините две балки на 15 отверстий уголками. Добавьте белые панели и соедините узкий конец с хвостом.|Verbinde zwei 15er-Balken mit L-Balken. Setze die weißen Verkleidungen auf und verbinde das schmale Ende mit dem Schwanz.", eye=side)
for s in sides:
    beam(15, V(s, -2, -38), Z)
    beam(32140, V(2*s, -1, -31), U, -s*X)
    for z in (-31, -32, -34):
        pin(V(1.5*s, -2, z), s*X, 6558 if z != -34 else 2780)
    axle(2, V(s*1.5, -2, -45))
for y in (-1, -3):
    part(32184, R, (0, y, -30), X, Z)
axle(3, V(0, -1, -31))
part(92907, G, (0, -2, -45))
flank(V(0, -2.7, -32), -Z, U, False)

b.chapter("Drive and brick|Drivverk og kloss|Привод и блок|Antrieb und Stein")
step("18-19", "Pin a nine-hole rail to the bent frame. Put the red sockets across the tall end.|Fest en nihullsbjelke til den bøyde rammen. Sett de røde koblingene på tvers ved den høye enden.|Прикрепите балку на девять отверстий к изогнутой раме. Установите красные соединители поперёк высокого конца.|Stecke einen Neunerbalken an den gebogenen Rahmen. Verbinde das hohe Ende quer mit den roten Verbindern.", eye=side, start=4)


def motor_side(s):
    corner(V(s*3, -2, -29), Z, U)
    beam(9, V(s*3, -2, -17), Z)
    for z in (-20, -22):
        pin(V(s*2.5, -2, z), s*X)
    pin(V(s*3, -2, -21), s*X, 6558)
    pin(V(s*2, -5, -29), s*X, 43093)
    axle(2, V(s*2.5, -6, -29))


motor_side(-1)
for y in (-5, -6):
    part(32034, R, V(0, y, -29), Z, Y)
step("20-23", "Run a seven-hole axle through the large motor hub. Fit both pulleys, tyres and yellow half bushes. Plug in a 25 cm lead.|Før en sjuhullsaksling gjennom motornavet. Sett på begge remskivene, dekkene og de gule halvbøssingene. Koble til en 25 cm kabel.|Вставьте ось длиной 7 в ступицу большого мотора. Установите шкивы, шины и жёлтые полувтулки. Подключите кабель 25 см.|Schiebe eine 7er-Achse durch die große Motornabe. Setze beide Riemenscheiben, Reifen und gelben Halbbuchsen auf. Stecke ein 25-cm-Kabel ein.", eye=rear, start=4)
hub = V(0, -2, -15)
part(95658, W, hub)
axle(7, hub)
for s in sides:
    for item, colour in (("4185a", G), (2815, 256)):
        wheel(item, colour, hub+2.75*s*X)
    wheel("32123b", YELLOW, hub+3.25*s*X)
motor_side(1)
step("24-28", "Enclose the motor with the upper rails. Fit the crosspieces at the hub end. Use a four-hole stop axle at the tail pivot.|Lukk rammen rundt motoren med de øvre bjelkene. Sett tverrstykkene ved navet. Bruk en aksling med stopp i haleleddet, lengde fire.|Закройте мотор верхними балками. Установите поперечины у ступицы. Вставьте в шарнир хвоста ось длиной 4 с упором.|Schließe den Motorrahmen mit den oberen Balken. Montiere die Querstreben an der Nabe und eine 4er-Achse mit Anschlag am Schwanzgelenk.", eye=side)
for s in sides:
    corner(V(2*s, -5, -11), -Z, Y)
    for z in (-15, -16, -18, -19):
        pin(V(1.5*s, -5, z), s*X, 43093 if z == -15 else 2780)
    part(42003, R, (s, -2, -11), X, Z)
    pin(V(1.5*s, -3, -11), X, 6558)
    beam(5, V(2*s, -5, -14), Z)
axle(3, V(0, -3, -11))
axle(3, V(0, -5, -11))
beam(2, V(0, -5, -11), Y, X)
wheel(3713, R, V(0, -4, -11), X)
part(32034, R, V(0, -5, -13), Y, Z)
pin(V(0, -4, -13), Y, 32054)
pin(V(0, -3.5, -29), Y, 87083, DARK)
step("29-31", "Build a side rail with its bends facing in. Hold the centre between red blocks and leave the blue pins pointing inward.|Bygg en sidebjelke med bøyene inn. Fest midten mellom røde klosser og la de blå pinnene peke inn.|Соберите боковину изгибами внутрь. Зажмите середину красными блоками и направьте синие штифты внутрь.|Baue eine Seitenstrebe mit den Biegungen nach innen. Fasse die Mitte mit roten Blöcken ein. Die blauen Stifte zeigen nach innen.", eye=side, start=7)


def brick_side(s):
    for d in sides:
        corner(V(s*5, -1.5, 9*d), -d*Z, -s*X)
        axle(3, V(s*5, -1.5, d), Y)
        for z in (4, 6):
            pin(V(s*5, -2, d*z), Y)
        part(42003, R, V(s*5, -2.5, d*5), Y, Z)
        pin(V(s*4.5, -2.5, d*5), -s*X, 43093)
        part(32184, R, V(s*5, -1.5+d, 0), Y, Z)


brick_side(1)
step("31-34", "Seat the small bevel gear across the fork and the larger gear on the upright axle. Pin this side to the EV3 with the screen up.|Sett det lille koniske tannhjulet på tvers i gaffelen og det store på den loddrette akslingen. Fest siden til EV3-klossen med skjermen opp.|Установите малую коническую шестерню поперёк вилки, большую на вертикальную ось. Прикрепите боковину к блоку EV3 экраном вверх.|Stecke das kleine Kegelrad quer in die Gabel und das große auf die senkrechte Achse. Befestige diese Seite am EV3 mit dem Display nach oben.", eye=side, start=7)
gear = V(0, -3.5, 9)
part(87408, K, gear+1.7*Y, X, Y)
axle(3, gear+Z, Z)
wheel(6589, TAN, gear+.95*Z, -Z)
axle(6, gear+1.5*Y, Y)
wheel("32198a", TAN, gear+.6*Y, Y)
part(32184, R, gear+1.5*U, X, Z)
beam(6632, gear+2.25*U, Z, Y, G)
for s in sides:
    axle(2, gear+1.5*U+s*Z, Y)
    wheel(62462, G, gear+1.5*U+s*X)
    pin(gear+s*Y+1.5*Z, Z, 43093)
part(95646, W, V(0, -5, 0), -X, Y)
step("35-40", "Mirror the second side. Bridge the ends with the short black beams, insert the rear pivot and connect the drive to B.|Speil den andre siden. Fest korte svarte bjelker på tvers, sett inn bakre leddaksling og koble drivmotoren til B.|Соберите вторую сторону зеркально. Соедините концы короткими чёрными балками, вставьте заднюю ось шарнира и подключите привод к B.|Baue die zweite Seite spiegelbildlich. Überbrücke die Enden mit kurzen schwarzen Balken, setze die hintere Gelenkachse ein und schließe den Antrieb an B an.", eye=rear)
brick_side(-1)
for d in sides:
    beam(7, V(0, -.5, d*9), X, Y)
    for s in sides:
        part(41678, G, (s*2, -1.5, d*9), X, Z)
        pin(V(s*3, -1, d*9), Y, 6558 if d < 0 else 2780)
beam(5, V(0, -1.5, -9.5), X, Y)
pin(V(0, -2.5, -10.5), Y, 87083, DARK)

b.chapter("Steering|Styring|Рулевой узел|Lenkung")
step("41-44", "Make the first steering frame with two bent beams. Trap the small wheel and tyre on the tan pin and put a bare rim on the stop axle.|Lag den første styrerammen av to bøyde bjelker. Sett hjulet med dekk på den beige pinnen og en løs felg på stoppakslingen.|Соберите первую рамку из двух изогнутых балок. Установите колесо с шиной на бежевый штифт, а обод без шины на ось с упором.|Baue den ersten Lenkrahmen aus zwei Winkelbalken. Setze das Rad mit Reifen auf den beigen Stift und eine Felge ohne Reifen auf die Achse mit Anschlag.", eye=side, start=10)


def skid(s):
    # The two bent rails meet face to face at opposite ends of the opening.
    corner(V(s*2, -2.5, 12), Z, U)
    corner(V(s*3, -6.5, 20), -Z, Y)
    beam(32526, V(s*3, -2.5, 16), -Z, -X)
    beam(5, V(s*4, -2.5, 16), Z)
    beam(3, V(s*5, -2.5, 17), Z)
    for z in (16, 18):
        pin(V(4.5*s, -2.5, z), s*X)
    for z in (12, 14):
        pin(V(2.5*s, -2.5, z), s*X)
    pin(V(3.5*s, -2.5, 15), s*X, 6558)
    pin(V(3*s, -2.5, 17), s*X, 32556)
    pin(V(2*s, -4.5, 12), -s*X, 6558)
    pin(V(2.5*s, -5.5, 12), s*X)
    pin(V(3*s, -2.5, 13), s*X, 6587)
    for z in (13, 17):
        wheel(42610, G, V(3*s, -2.5, z))
    wheel(50951, 256, V(3*s, -2.5, 17))


skid(1)
part(32034, R, (0, -4.5, 12), Y, Z)
for s in sides:
    pin(V(s*1.5, -4.5, 12), s*X, 43093)
part(99455, W, (0, -3.5, 11))
step("45-49", "Close the opposite frame around the medium motor. Slide the output onto the geared shaft without forcing it.|Lukk motsatt ramme rundt den mellomstore motoren. Før utgangen inn på tannhjulsakslingen uten å bruke makt.|Закройте вторую рамку вокруг среднего мотора. Наденьте выход мотора на ось шестерни без усилия.|Schließe den zweiten Rahmen um den mittleren Motor. Schiebe den Abtrieb ohne Druck auf die Getriebewelle.", eye=rear, start=7)
skid(-1)
step("50-51", "Bridge the steering frame with L-beams and grey connectors. Lock the span with the long axle and fit both red sockets.|Bind styrerammen sammen med L-bjelker og grå koblinger. Lås med lang aksling og sett inn de to røde festene.|Свяжите рамку уголками и серыми соединителями. Зафиксируйте длинной осью и установите оба красных крепления.|Verbinde den Lenkrahmen mit L-Balken und grauen Verbindern. Sichere ihn mit der langen Achse und setze beide roten Halter ein.", eye=side, start=7)
for s in sides:
    beam(32140, V(s*2, -5.5, 12), Z, -s*X)
    part(87082, G, V(s, -5.5, 12))
    part(42003, R, (s*2, -5.5, 15), Y, Z)
    pin(V(s*2, -6, 15), U, 43093)
    pin(V(s*2, -5, 14), Y)
    pin(V(s, -4.5, 13), X, 6558)
beam(32140, V(0, -5.5, 12), Z)
axle(3, V(0, -5.5, 12))
axle(5, V(0, -4.5, 13))
step("52-57", "Build two white covers. Put four pins and a central blade on each crossbar. Fit one over steering and the other over the rear drive. Connect steering to A.|Bygg to hvite deksler med fire pinner og et blad midt på hver tverrbjelke. Fest ett over styringen og ett over bakmotoren. Koble styringen til A.|Соберите два белых кожуха. На каждой поперечине закрепите четыре штифта и лезвие в центре. Накройте рулевой узел и задний привод. Подключите рулевой мотор к A.|Baue zwei weiße Abdeckungen. Stecke je vier Stifte und eine mittlere Klinge auf die Querbalken. Decke Lenkung und Heckantrieb ab und verbinde die Lenkung mit A.", eye=[.7, -1, .2])
for q in (V(0, -7, 16), V(0, -6.5, -12)):
    beam(5, q, X, Z)
    for x in (-2, -1, 1, 2):
        pin(q+x*X-.5*Z, Z)
    beam(2, q-Z, U, X)
    blade(q-Z+U, -Z)
    flank(q-Z, -Z, U)

b.chapter("Neck|Hals|Шея|Hals")
step("60-65", "Unclip the rear cover. Pin two angled braces around the second large motor. Pass the seven-hole axle through both spacers and connect the motor to D. Refit the cover.|Ta av bakdekselet. Fest to vinklede støtter på den andre store motoren. Før sjuhullsakslingen gjennom avstandsstykkene og koble motoren til D. Sett på dekselet igjen.|Снимите заднюю крышку. Закрепите два уголка на втором большом моторе. Проведите ось длиной 7 через обе втулки и подключите мотор к D. Верните крышку.|Löse die hintere Abdeckung. Setze zwei Winkelstützen an den zweiten großen Motor. Führe die 7er-Achse durch beide Abstandhalter und verbinde den Motor mit D. Setze die Abdeckung wieder auf.", eye=side, start=10)
motor = V(0, -12.5, 26)
rise = turn(Z, U, 51)
part(95658, W, motor, X, rise.cross(X))
for s in sides:
    pin(V(1.5*s, -6.5, 20), s*X, 43093)
    part(32348, K, V(s*2, -6.5, 16), U, X)
    pin(V(1.5*s, -6.5, 19), s*X, 6558)
    beam(3, motor-8*rise+2*s*X, rise, X)
    pin(motor-7*rise+1.5*s*X, s*X)
    pin(motor-9*rise+2*s*X, s*X, 6558)
axle(7, motor-8*rise)
step("66-69", "Attach a blade and a white tooth to the paired 15-hole beams. Fit the temporary red peg three holes from the free end as on page 67. Brace both sides of the red hub with seven-hole beams.|Fest et blad og en hvit tann til de to 15-hullsbjelkene. Sett den røde hjelpepinnen i det tredje hullet fra den frie enden som på side 67. Støtt det røde navet med en sjuhullsbjelke på hver side.|Закрепите лезвие и белый зуб на паре балок длиной 15. Вставьте временный красный штифт в третье отверстие от свободного конца, как на странице 67. Усильте обе стороны красной ступицы балками длиной 7.|Befestige eine Klinge und einen weißen Zahn an den beiden 15er-Balken. Stecke den roten Hilfsstift wie auf Seite 67 ins dritte Loch vom freien Ende. Stütze die rote Nabe beidseitig mit 7er-Balken.", eye=rear, start=14)
up = turn(U, Z, 14)
ahead = up.cross(X)
for s in sides:
    beam(15, motor+8*up+s*X, up)
    beam(7, motor+2*up+2*s*X, up)
    for i in (0, 1, 3, 5):
        pin(motor+i*up+1.5*s*X, s*X)
for i in (13, 15):
    pin(motor+i*up, X, 6558)
part(32184, R, motor+14*up, X, ahead)
blade(motor+14*up+ahead, -up)
beam(41669, motor+14*up+2*ahead, up, X, W)
step("70-76", "Make the two short white cheeks on five-hole beams. Keep the tan pin on the first side. Add the bent link and the nine-hole spine between the cheeks.|Bygg de hvite kinnene på femhullsbjelker. La den beige pinnen være på første side. Legg den bøyde koblingen og nihullsbjelken mellom kinnene.|Соберите белые щёки на балках длиной 5. Оставьте бежевый штифт на первой стороне. Вставьте изогнутое звено и балку длиной 9 между щёками.|Baue die weißen Wangen auf 5er-Balken. Lass den beigen Stift auf der ersten Seite. Setze das Winkelstück und den 9er-Balken zwischen die Wangen.", eye=side, start=14)
for s in sides:
    beam(5, motor-2*rise+2*s*X, rise)
    part(64391 if s > 0 else 64683, W, motor+s*3*X, -X, rise.cross(X))
    pin(motor+2.5*s*X, s*X, 43093)
    part(32013, R, motor+s*3*X+ahead, X, Y)
    for i in (2, 4):
        pin(motor-i*rise+2.5*s*X, s*X)
    for i in (1, 3):
        pin(motor-i*rise+1.5*s*X, s*X, 6558)
pin(motor-rise, X, 32556)
# Rear spine. The bent links turn back at the top, opposite the front rails.
spine = motor-3*ahead
beam(9, spine+9*up, up)
beam(5, spine+3*up, up)
for s in sides:
    part(32271, K, spine+6*up+s*X, -ahead, X)
for i in (7, 9, 11):
    pin(spine+i*up, X, 6558)
axle(3, spine+6*up)
step("77-80", "Slip the long rails over the temporary red peg. Join the tops with an L-beam. Sandwich both linkages between red blocks on two five-hole axles.|Tre de lange bjelkene over den midlertidige røde pinnen. Koble toppene med en L-bjelke. Lås leddene mellom røde klosser med to femhullsakslinger.|Наденьте продольные балки на временный красный штифт. Соедините верхушки уголком. Зажмите тяги между красными блоками на двух осях длиной 5.|Schiebe die langen Balken auf den roten Hilfsstift. Verbinde sie oben mit einem L-Balken. Fasse beide Gelenke mit roten Blöcken auf zwei 5er-Achsen ein.", eye=rear, start=14)
joint = motor+26*up
beam(15, joint-7*up, up)
for s in sides:
    beam(13, joint-7*up-3*ahead+s*X, up)
    pin(joint-(3+s)*up-3*ahead, X, 6558)
    part(32184, R, motor+14*up-1.5*ahead+2*s*X, X, ahead)
beam(32140, joint, -ahead, -X)
for q in (0, 3):
    axle(5, motor+14*up-q*ahead)

b.chapter("Head and jaw|Hode og kjeve|Голова и челюсть|Kopf und Kiefer")
step("81-84", "Build the lower jaw between two seven-hole beams. Hinge it with the tan pin and clip on four white fangs.|Bygg underkjeven mellom to sjuhullsbjelker. Bruk den beige pinnen som hengsel og fest fire hvite tenner.|Соберите нижнюю челюсть между двумя балками длиной 7. Вставьте бежевый шарнирный штифт и закрепите четыре белых клыка.|Baue den Unterkiefer zwischen zwei 7er-Balken. Verwende den beigen Stift als Gelenk und stecke vier weiße Fangzähne auf.", eye=side, start=14)
jaw = joint-4*up
down = turn(Y, Z, 42)
for s in sides:
    beam(7, jaw+s*X+3*down, down)
    for d in (.75, 1.25):
        part(98347, W, joint-2*up+d*s*X, -X, Y)
pin(jaw, X, 32556)
for i in (4, 5):
    pin(jaw+i*down, X, 6558)
part(42003, R, jaw+4*down, X, down)
beam(2, jaw+3*down, down)
beam(41669, jaw+5*down+Z, Y, X, R)
axle(3, jaw+3*down)
pin(joint-2*up, X, 6558)
part(41678, G, joint-3*up)
step("85-88", "Set the infrared sensor between two nine-hole rails. Slide the red teeth onto the long front axle. Use two red bushes on the head hinge.|Fest den infrarøde sensoren mellom to nihullsbjelker. Tre de røde tennene på den lange frontakslingen. Lås hodeleddet med to røde bøssinger.|Зажмите ИК-датчик между двумя балками длиной 9. Наденьте красные зубья на длинную переднюю ось. Закрепите шарнир головы двумя красными втулками.|Setze den Infrarotsensor zwischen zwei 9er-Balken. Schiebe die roten Zähne auf die lange vordere Achse. Sichere das Kopfgelenk mit zwei roten Buchsen.", eye=side, start=17)
nose = turn(Z, U, 17)
h = nose.cross(X)
part(95654, W, joint+2*nose, -X, h)
for s in sides:
    beam(9, joint+3*nose+s*X, nose)
    beam(41669, joint+7*nose+2*s*X, -h, X, R)
    wheel(3713, R, joint+2*s*X)
    pin(joint+2.5*nose-2*h+2*s*X, nose)
for i in (1, 3):
    pin(joint+i*nose, X, 6558)
part(32184, R, joint+6*nose, X, nose)
for i, length in ((0, 5), (5, 3), (7, 5)):
    axle(length, joint+i*nose)
step("89-93", "Brace both sides of the jaw. Socket two blades along the back of the neck and clip the long white panels outside them.|Støtt begge sider av kjeven. Fest to blader langs nakken og sett de lange hvite panelene utenpå.|Укрепите челюсть с двух сторон. Закрепите два лезвия вдоль задней части шеи, снаружи установите длинные белые панели.|Verstrebe beide Kieferseiten. Stecke zwei Klingen am Nacken ein und setze die langen weißen Verkleidungen außen an.", eye=rear, start=14)
for s in sides:
    part(32348, K, joint-ahead+s*2*X, ahead, X)
    for i in (4, 6):
        pin(joint-i*up-3*ahead+s*1.5*X, s*X)
    q = joint-3*up-4*ahead+s*X
    part(32013, R, q, X, up.cross(X))
    blade(q-up, -up)
    pin(q+s*1.5*X, s*X, 43093)
    beam(41669, q+2*s*X, -ahead, X, R)
axle(5, joint-ahead)
pin(joint-up-3*ahead, X, 6558)
flank(joint-2*up-3*ahead, -up, -ahead)
step("94-98", "Route the 50 cm lead to port 4 with slack at both pivots. Attach the red brackets and white head covers. Remove the temporary red peg.|Før 50 cm kabelen til port 4 med slakk i begge ledd. Fest de røde brakettene og de hvite hodedekslene. Fjern den midlertidige røde pinnen.|Проложите кабель 50 см до порта 4 с запасом у обоих шарниров. Закрепите красные кронштейны и белые крышки головы. Снимите временный красный штифт.|Führe das 50-cm-Kabel mit Spiel an beiden Gelenken zu Anschluss 4. Befestige die roten Halter und weißen Kopfverkleidungen. Ziehe den roten Hilfsstift heraus.", eye=side, start=14)
axle(3, spine+5*up)
for s in sides:
    # Each brow carries two adjacent axle/pin/axle blocks. The upper
    # axle-pin seats in the middle hole of the white three-hole fairing.
    p = joint+2*nose+2*s*X-2*h
    for d in (0, 1):
        part(32184, R, p+d*s*X, X, h)
    pin(p-h+1.5*s*X, -s*X, 43093)
    axle(2, p+h+s*.5*X)
    part(61071 if s == 1 else 61070, W, p-h+2*s*X, -X, h)
step("98-101", "Place the beacon beside the robot for Mission 4. Keep both pivots and the jaw free of cables.|Legg fjernkontrollen ved siden av roboten til oppdrag 4. Hold ledninger unna begge leddene og kjeven.|В задании 4 положите пульт рядом с роботом. Освободите оба шарнира и челюсть от проводов.|Lege die Fernbedienung für Mission 4 neben den Roboter. Halte beide Gelenke und den Kiefer frei von Kabeln.", eye=[1, -.7, .55])
part(72156, W, (13, -2.5, 6))
b.finish()
