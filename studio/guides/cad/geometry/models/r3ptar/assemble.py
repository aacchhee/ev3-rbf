"""R3PTAR from the LEGO 31313 drawings. Positions in hole pitches."""
from math import hypot, sqrt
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
step("4-7", "Bridge two bent beams with the grey block. Fit the white tooth and angle the red blade up. Look along the beams. The blade should sit midway between them.|Koble to knekkbjelker med den grå klossen. Sett på den hvite tannen og vipp det røde bladet opp. Se langs bjelkene. Bladet skal sitte midt mellom dem.|Соедините две изогнутые балки серым блоком. Поставьте белый зуб и направьте красное лезвие вверх. Посмотрите вдоль балок. Лезвие должно быть посередине.|Verbinde zwei Winkelbalken mit dem grauen Block. Setze den weißen Zahn auf und richte die rote Klinge nach oben aus. Blicke entlang der Balken. Die Klinge sitzt mittig dazwischen.", eye=side)


def fork(p, tip):
    for s in sides:
        part(32271, K, p+s*X, U, -X)
    axle(3, p)
    part(48989, G, p-3*Z, Y, -Z)
    pin(p-2*Z-.5*Y, U, 43093)
    beam(41669, p-2*Z+U, Z, U, W)
    part(41678, R, p+Z+.5*U, Y, -X)
    axle(2, p+Z+.5*U, U)
    if tip:
        q = p-7.2*Z+1.6*U
        axle(3, q)
        direction = turn(-Z, U, 53.13)
        part(32039, G, q, X, X.cross(direction))
        blade(q+.5*direction, direction)
    else:
        for i in (5, 6):
            pin(p-i*Z, X, 6558)
        # One offset rail runs between the matching outer pair.
        part(32271, K, p-3*Z, U, -X)
        end = p-10.2*Z+1.6*U
        for i in (0, 1):
            axle(2, end+i*Y)
        part(92907, G, end-Z, X, Z)


fork(V(0, -2.6, -58.2), True)
step("8-11", "Offset the second pair with two blue pins. Trap the two red axles in the joint and attach the tip. Check the inferred pin depth. The tip must pivot without spreading the beams.|Forskyv det andre paret med to blå pinner. Lås de røde akslingene i leddet og fest spissen. Sjekk pinnedybden. Spissen skal vippe uten å presse bjelkene fra hverandre.|Сместите вторую пару на двух синих штифтах. Закрепите две красные оси в шарнире и присоедините кончик. Уточните глубину посадки штифтов. Кончик должен поворачиваться, не раздвигая балки.|Versetze das zweite Paar mit zwei blauen Stiften. Sichere beide roten Achsen im Gelenk und befestige die Spitze. Prüfe die Einstecktiefe. Die Spitze muss schwenken, ohne die Balken zu spreizen.", eye=rear)
fork(V(0, -2, -46), False)
step("12-17", "Place the 13-hole rail above the 15-hole rail and join them with L-beams. Add the white covers and hinge the narrow end to the tail. Check that the tapered covers clear the hinge.|Legg bjelken med 13 hull over bjelken med 15 hull. Koble dem med L-bjelker. Fest de hvite dekslene og heng den smale enden på halen. Sjekk at de smale endene går klar av leddet.|Положите балку длиной 13 над балкой длиной 15 и соедините их уголками. Добавьте белые панели и соедините узкий конец с хвостом. Проверьте зазор между узкими концами панелей и шарниром.|Lege den 13er-Balken über den 15er-Balken und verbinde beide mit L-Balken. Setze die weißen Verkleidungen auf und verbinde das schmale Ende mit dem Schwanz. Prüfe den Abstand der schmalen Enden zum Gelenk.", eye=side)
# The tail rails share the far end, with the shorter one on top (pp.13–15).
beam(13, V(0, -4, -39), Z)
beam(15, V(0, -2, -38), Z)
for s in sides:
    beam(32140, V(s, -1, -32), U, -X)
for y in (-2, -4):
    part(42003, R, (0, y, -30), Y, -Z)
for z in (-32, -33, -36, -38):
    pin(V(0, -4, z), X, 6558)
pin(V(0, -2, -32), X, 6558)
axle(3, V(0, -1, -32))
part(92907, G, (0, -3, -45), X, Z)
for y in (-3, -2):
    axle(2, V(0, y, -44))
flank(V(0, -3.7, -32), -Z, U, False)

b.chapter("Drive and brick|Drivverk og kloss|Привод и блок|Antrieb und Stein")
step("18-19", "Pin a nine-hole rail to the bent frame. Put the red sockets across the tall end. Keep both socket openings accessible from the inside.|Fest en nihullsbjelke til den bøyde rammen. Sett de røde koblingene på tvers ved den høye enden. La begge åpningene være tilgjengelige fra innsiden.|Прикрепите балку на девять отверстий к изогнутой раме. Установите красные соединители поперёк высокого конца. Оставьте доступ к обоим гнёздам изнутри.|Stecke einen Neunerbalken an den gebogenen Rahmen. Verbinde das hohe Ende quer mit den roten Verbindern. Beide Öffnungen müssen von innen zugänglich bleiben.", eye=side, start=4)


def motor_side(s):
    corner(V(s*3, -2, -29), Z, U)
    beam(9, V(s*3, -2, -17), Z)
    for z in (-20, -22, -23):
        pin(V(s*2.5, -2, z), s*X)
    pin(V(s*2.5, -2, -21), s*X, 43093)
    pin(V(s*2, -5, -29), s*X, 43093)
    axle(2, V(s*2.5, -6, -29))


motor_side(-1)
for y in (-5, -6):
    part(32034, R, V(0, y, -29), Z, Y)
step("20-23", "Run a seven-hole axle through the large motor hub. Fit both pulleys, tyres and yellow half bushes. Plug in a 25 cm lead. Turn the axle by hand. Both pulleys should follow.|Før en sjuhullsaksling gjennom motornavet. Sett på begge remskivene, dekkene og de gule halvbøssingene. Koble til en 25 cm kabel. Drei akslingen for hånd. Begge remskivene skal følge med.|Вставьте ось длиной 7 в ступицу большого мотора. Установите шкивы, шины и жёлтые полувтулки. Подключите кабель 25 см. Поверните ось рукой. Оба шкива должны вращаться вместе.|Schiebe eine 7er-Achse durch die große Motornabe. Setze beide Riemenscheiben, Reifen und gelben Halbbuchsen auf. Stecke ein 25-cm-Kabel ein. Drehe die Achse von Hand. Beide Riemenscheiben müssen mitlaufen.", eye=rear, start=4)
hub = V(0, -2, -15)
part(95658, W, hub)
axle(7, hub)
for s in sides:
    for item, colour in (("4185a", G), (2815, 256)):
        wheel(item, colour, hub+2.75*s*X)
    wheel("32123b", YELLOW, hub+3.25*s*X)
motor_side(1)
step("24-28", "Enclose the motor with the upper rails. Fit the crosspieces at the hub end. Use a four-hole stop axle at the tail pivot. Check the pivot against page 28. Neither rail should rub the tyres.|Lukk rammen rundt motoren med de øvre bjelkene. Sett tverrstykkene ved navet. Bruk en aksling med stopp i haleleddet, lengde fire. Sjekk leddet mot side 28. Bjelkene skal ikke gnisse mot dekkene.|Закройте мотор верхними балками. Установите поперечины у ступицы. Вставьте в шарнир хвоста ось длиной 4 с упором. Сверьте шарнир со страницей 28. Балки не должны задевать шины.|Schließe den Motorrahmen mit den oberen Balken. Montiere die Querstreben an der Nabe und eine 4er-Achse mit Anschlag am Schwanzgelenk. Prüfe das Gelenk auf Seite 28. Die Balken dürfen nicht an den Reifen schleifen.", eye=side)
for s in sides:
    corner(V(s, -5, -11), -Z, Y)
    wheel(3713, R, V(s, -3, -11), X)
    beam(2, V(s, -5, -12.5), Z, X)
    part(32013, R, V(3*s, -5, -12), Y, -s*Z)
    pin(V(3*s, -5.5, -12), U)
for y in (-1, -3):
    part(42003, R, V(0, y, -10), X, Z)
    axle(3, V(0, y, -11))
for z in (-15, -16, -18, -19):
    pin(V(0, -5, z), X, 6558)
pin(V(0, -2, -11), X, 6558)
beam(5, V(0, -5, -13), Z)
axle(5, V(0, -5, -12))
pin(V(0, -5, -13), X, 6558)
pin(V(0, -3.5, -29), Y, 87083, DARK)
step("29-31", "Build a side rail with its bends facing in. Hold the centre between red blocks and leave the blue pins pointing inward. Check the estimated spacing. Both blue pins must line up with the brick before pressing.|Bygg en sidebjelke med bøyene inn. Fest midten mellom røde klosser og la de blå pinnene peke inn. Sjekk avstanden. Begge blå pinner må treffe hullene på klossen før du trykker.|Соберите боковину изгибами внутрь. Зажмите середину красными блоками и направьте синие штифты внутрь. Уточните расстояние. Перед нажатием совместите оба синих штифта с отверстиями блока.|Baue eine Seitenstrebe mit den Biegungen nach innen. Fasse die Mitte mit roten Blöcken ein. Die blauen Stifte zeigen nach innen. Prüfe den Abstand. Beide blauen Stifte müssen vor dem Eindrücken mit den Löchern am Stein fluchten.", eye=side, start=7)


def brick_side(s):
    for d in sides:
        corner(V(s*5, -1.5, 9*d), -d*Z, -s*X)
        axle(3, V(s*5, -1.5, d), Y)
        for z in (5, 6):
            pin(V(s*5, -2, d*z), Y)
        part(42003, R, V(s*5, -2.5, d*5), X, d*Z)
        pin(V(s*4.5, -2.5, d*4), -s*X, 43093)
        part(32184, R, V(s*5, -1.5+d, 0), Y, Z)


brick_side(1)
step("31-34", "Seat the small bevel gear across the fork and the larger gear on the upright axle. Pin this side to the EV3 with the screen up. Check gear depth by turning the upper axle gently. The side axle should follow without binding.|Sett det lille koniske tannhjulet på tvers i gaffelen og det store på den loddrette akslingen. Fest siden til EV3-klossen med skjermen opp. Sjekk inngrepet ved å dreie øvre aksling forsiktig. Sideakslingen skal følge med uten å kile seg.|Установите малую коническую шестерню поперёк вилки, большую на вертикальную ось. Прикрепите боковину к блоку EV3 экраном вверх. Уточните зацепление. Слегка поверните верхнюю ось. Боковая ось должна вращаться без заеданий.|Stecke das kleine Kegelrad quer in die Gabel und das große auf die senkrechte Achse. Befestige diese Seite am EV3 mit dem Display nach oben. Prüfe den Eingriff durch vorsichtiges Drehen der oberen Achse. Die seitliche Achse muss ohne Klemmen mitlaufen.", eye=side, start=7)
gear = V(0, -4, 9)
# The fork points back towards the EV3. The gear backs stop against
# its inner faces at Z=1.5 and Y=-0.5 relative to the shaft crossing.
part(87408, K, gear+2.5*Z, X, Z)
axle(3, gear+2.5*Z, Z)
wheel(6589, TAN, gear+1.35*Z, -Z)
axle(6, gear+1.5*U, U)
wheel("32198a", TAN, gear+.35*U, U)
part(6536, R, gear+2*U, Y, -Z)
pin(gear+2*U-Z, X, 6558)
beam(6632, gear+1.75*Y-X, X, Y, G)
for s in sides:
    axle(2, gear+2.5*Y+s*X, Y)
    part(62462, G, gear+2*U-Z+1.5*s*X)
    pin(gear+s*Y+2.5*Z, -Z, 43093)
part(95646, W, V(0, -5, 0), -X, Y)
step("35-40", "Mirror the second side. Bridge the ends with the short black beams, insert the rear pivot and connect the drive to B. Swing the tail slightly. The B lead must stay loose.|Speil den andre siden. Fest korte svarte bjelker på tvers, sett inn bakre leddaksling og koble drivmotoren til B. Sving halen litt. B-kabelen skal ha slakk.|Соберите вторую сторону зеркально. Соедините концы короткими чёрными балками, вставьте заднюю ось шарнира и подключите привод к B. Слегка качните хвост. Кабель B не должен натягиваться.|Baue die zweite Seite spiegelbildlich. Überbrücke die Enden mit kurzen schwarzen Balken, setze die hintere Gelenkachse ein und schließe den Antrieb an B an. Schwenke den Schwanz leicht. Kabel B muss Spiel behalten.", eye=rear)
brick_side(-1)
for d in sides:
    beam(7, V(0, -.5, d*9), X, Y)
for s in sides:
    part(32138, G, (s*2.5, -1.5, 9), Y, X)
    axle(3, V(s, -1.5, -9), Y)
    pin(V(s*2, -1.5, -9), Y, 6558)
    pin(V(s*3, -1, -9), Y)
beam(5, V(0, -2.5, -9), X, Y)
pin(V(0, -2.5, -9), Y, 87083, DARK)

b.chapter("Steering|Styring|Рулевой узел|Lenkung")
step("41-44", "Make the first steering frame with two bent beams. Trap the small wheel and tyre on the tan pin and put a bare rim on the stop axle. Check the wheel spacing on page 43. Turn the tyre and rim separately.|Lag den første styrerammen av to bøyde bjelker. Sett hjulet med dekk på den beige pinnen og en løs felg på stoppakslingen. Kontroller avstanden på side 43. Drei dekket og felgen hver for seg.|Соберите первую рамку из двух изогнутых балок. Установите колесо с шиной на бежевый штифт, а обод без шины на ось с упором. Уточните расстояние по странице 43. Прокрутите колесо и обод отдельно.|Baue den ersten Lenkrahmen aus zwei Winkelbalken. Setze das Rad mit Reifen auf den beigen Stift und eine Felge ohne Reifen auf die Achse mit Anschlag. Prüfe die Abstände auf Seite 43. Drehe Reifen und Felge einzeln.", eye=side, start=10)


def skid(s):
    # The two bent rails meet face to face at opposite ends of the opening.
    # Keep the 50951 tread tangent to the same plane as the 2815s.
    row = hub.y+1.90-.95
    corner(V(s*2, row, 20), -Z, U)
    corner(V(s*2, row-4, 11), Z, Y)
    beam(32526, V(s*3, row, 15), -Z, -X)
    beam(5, V(s*4, row, 15), Z)
    beam(3, V(s*5, row, 16), Z)
    for z in (15, 17):
        pin(V(4.5*s, row, z), s*X)
    for z in (12, 15):
        pin(V(2.5*s, row, z), s*X)
    pin(V(3.5*s, row, 13), s*X)
    pin(V(3*s, row, 14), s*X, 6558)
    pin(V(3*s, row, 16), s*X, 32556)
    pin(V(2*s, row-1, 11), -s*X, 6558)
    pin(V(2.5*s, row-2, 11), s*X)
    pin(V(3*s, row, 11), s*X, 6587)
    wheel(42610, G, V(4*s, row, 11))
    wheel(42610, G, V(3*s, row, 16))
    wheel(50951, 256, V(3*s, row, 16))


skid(1)
part(32034, R, (0, -5.05, 20), Y, Z)
for s in sides:
    pin(V(s*1.5, -5.05, 20), s*X, 43093)
part(99455, W, gear+3*Z)
step("45-49", "Close the opposite frame around the medium motor. Slide the output onto the geared shaft without forcing it. Check both frames are parallel and the motor plug is reachable.|Lukk motsatt ramme rundt den mellomstore motoren. Før utgangen inn på tannhjulsakslingen uten å bruke makt. Sjekk at rammene er parallelle og at motorpluggen er tilgjengelig.|Закройте вторую рамку вокруг среднего мотора. Наденьте выход мотора на ось шестерни без усилия. Рамки должны быть параллельны. Оставьте доступ к разъёму мотора.|Schließe den zweiten Rahmen um den mittleren Motor. Schiebe den Abtrieb ohne Druck auf die Getriebewelle. Die Rahmen müssen parallel sein. Der Motorstecker muss erreichbar bleiben.", eye=rear, start=7)
skid(-1)
step("50-51", "Bridge the steering frame with L-beams and grey connectors. Lock the span with the long axle and fit both red sockets. Check the axle holes against page 50. Both sockets should face up.|Bind styrerammen sammen med L-bjelker og grå koblinger. Lås med lang aksling og sett inn de to røde festene. Sjekk akselhullene mot side 50. Begge festene skal vende opp.|Свяжите рамку уголками и серыми соединителями. Зафиксируйте длинной осью и установите оба красных крепления. Сверьте отверстия оси со страницей 50. Оба гнезда должны смотреть вверх.|Verbinde den Lenkrahmen mit L-Balken und grauen Verbindern. Sichere ihn mit der langen Achse und setze beide roten Halter ein. Prüfe die Achslöcher auf Seite 50. Beide Aufnahmen zeigen nach oben.", eye=side, start=7)
for s in sides:
    beam(32140, V(s*2, -6, 12), Z, -s*X)
    part(87082, G, V(s, -6, 12))
    part(42003, R, (s*2, -5.05, 15), Y, Z)
    pin(V(s*2, -5.55, 14), U, 43093)
    pin(V(s*2.5, -5.05, 16), s*X)
pin(V(0, -6, 13), X, 6558)
beam(32140, V(0, -6, 12), Z)
axle(3, V(0, -6, 12))
axle(5, V(0, -4.5, 13))
step("52-57", "Build two white covers. Put five pins and a central blade on each crossbar. Fit one over steering and the other over the rear drive. Connect steering to A. The two blades must run along the centre of the body.|Bygg to hvite deksler med fem pinner og et blad midt på hver tverrbjelke. Fest ett over styringen og ett over bakmotoren. Koble styringen til A. Begge bladene skal følge midtlinjen på kroppen.|Соберите два белых кожуха. На каждой поперечине закрепите пять штифтов и лезвие в центре. Накройте рулевой узел и задний привод. Подключите рулевой мотор к A. Оба лезвия должны идти по центру корпуса.|Baue zwei weiße Abdeckungen. Stecke je fünf Stifte und eine mittlere Klinge auf die Querbalken. Decke Lenkung und Heckantrieb ab und verbinde die Lenkung mit A. Beide Klingen verlaufen längs der Körpermitte.", eye=[.7, -1, .2])
for q in (V(0, -7, 16), V(0, -6.5, -12)):
    beam(5, q, X, Z)
    for x in range(-2, 3):
        pin(q+x*X-.5*Z, Z)
    beam(2, q-Z, U, X)
    blade(q-Z+U, -Z)
    flank(q-Z, -Z, U)

b.chapter("Neck|Hals|Шея|Hals")
step("60-65", "Unclip the rear cover. Pin two angled braces around the second large motor. Pass the seven-hole axle through both spacers and connect the motor to D. Refit the cover. Check the inferred brace angle. The axle should slide through both sides without bending the frame.|Ta av bakdekselet. Fest to vinklede støtter på den andre store motoren. Før sjuhullsakslingen gjennom avstandsstykkene og koble motoren til D. Sett på dekselet igjen. Kontroller støttevinkelen. Akslingen skal gli gjennom begge sider uten å bøye rammen.|Снимите заднюю крышку. Закрепите два уголка на втором большом моторе. Проведите ось длиной 7 через обе втулки и подключите мотор к D. Верните крышку. Уточните наклон опор. Ось должна проходить через обе стороны без изгиба рамы.|Löse die hintere Abdeckung. Setze zwei Winkelstützen an den zweiten großen Motor. Führe die 7er-Achse durch beide Abstandhalter und verbinde den Motor mit D. Setze die Abdeckung wieder auf. Prüfe den geschätzten Stützwinkel. Die Achse muss ohne Verbiegen des Rahmens durch beide Seiten gleiten.", eye=side, start=10)
rise = turn(Z, U, 51)
motor = V(0, -5.05, 21)+8*rise
part(95658, W, motor, X, rise.cross(X))
for s in sides:
    for z in (17, 18):
        pin(V(2.5*s, -5.05, z), s*X, 43093)
    part(32348, K, V(s*2, -5.05, 16), U, -X)
    pin(V(1.5*s, -5.05, 19), s*X, 43093)
    beam(3, motor-8*rise+2*s*X, rise, X)
    pin(motor-7*rise+1.5*s*X, s*X)
    pin(motor-9*rise+2*s*X, s*X, 6558)
axle(7, motor-8*rise)
step("66-69", "Attach a blade and a white tooth to the paired 15-hole beams. Fit the temporary red peg three holes from the free end as on page 67. Brace both sides of the red hub with seven-hole beams. Keep the peg head accessible.|Fest et blad og en hvit tann til de to 15-hullsbjelkene. Sett den røde hjelpepinnen i det tredje hullet fra den frie enden som på side 67. Støtt det røde navet med en sjuhullsbjelke på hver side. La pinnehodet stikke ut.|Закрепите лезвие и белый зуб на паре балок длиной 15. Вставьте временный красный штифт в третье отверстие от свободного конца, как на странице 67. Усильте обе стороны красной ступицы балками длиной 7. Оставьте головку штифта снаружи.|Befestige eine Klinge und einen weißen Zahn an den beiden 15er-Balken. Stecke den roten Hilfsstift wie auf Seite 67 ins dritte Loch vom freien Ende. Stütze die rote Nabe beidseitig mit 7er-Balken. Lass den Stiftkopf zugänglich.", eye=rear, start=14)
up = turn(U, Z, 14)
ahead = up.cross(X)
for s in sides:
    beam(15, motor+8*up+s*X, up)
    beam(7, motor+3*up+2*s*X, up)
    for i in (3, 4, 5, 6):
        pin(motor+i*up+1.5*s*X, s*X)
for i in (1, 2):
    pin(motor+i*up, X, 6558)
part(41678, R, motor+1.5*up+ahead, up, X)
blade(motor+1.5*up+ahead, up)
beam(41669, motor+1.5*up+2*ahead, up, X, W)
step("70-76", "Make the two short white cheeks on five-hole beams. Keep the tan pin on the first side. Add the bent link and the nine-hole spine between the cheeks. Look along the spine. The two bent ends should point the same way.|Bygg de hvite kinnene på femhullsbjelker. La den beige pinnen være på første side. Legg den bøyde koblingen og nihullsbjelken mellom kinnene. Se langs ryggen. Begge bøyde ender skal peke samme vei.|Соберите белые щёки на балках длиной 5. Оставьте бежевый штифт на первой стороне. Вставьте изогнутое звено и балку длиной 9 между щёками. Посмотрите вдоль спинки. Оба загиба должны смотреть в одну сторону.|Baue die weißen Wangen auf 5er-Balken. Lass den beigen Stift auf der ersten Seite. Setze das Winkelstück und den 9er-Balken zwischen die Wangen. Blicke entlang des Rückens. Beide Knicke zeigen in dieselbe Richtung.", eye=side, start=14)
for s in sides:
    beam(5, motor-2*rise+2*s*X, rise)
    part(64391 if s > 0 else 64683, W, motor+s*3*X, -X, rise.cross(X))
    pin(motor+2.5*s*X, s*X, 43093)
    part(32013, R, motor+s*3*X+ahead, X, Y)
    for i in (2, 4):
        pin(motor-i*rise+2.5*s*X, s*X)
for i in (1, 3):
    pin(motor-i*rise, X, 6558)
# Solve a planar two-link closure from the two end-hole distances.
# For a vector AB and a prescribed offset BC, constrain the length AC.
def closing_direction(ab, bc, ac, side=1):
    length = hypot(*ab)
    along = (ac*ac-length*length-bc*bc)/(2*length*bc)
    return along*ab.unit()+side*sqrt(1-along*along)*ab.unit().cross(X)


# At the bottom of the head linkage, 32184 imposes a two-hole span.
# The opposite top pivot is one hole back along each 9L head beam.
nose = turn(Z, U, 17)
hinge = motor+14*up
joint = hinge+12*up
rear_joint = joint-nose
span = closing_direction(rear_joint-hinge, 2, hypot(12, 2))
rear_hinge = hinge-2*span
reach = rear_joint-rear_hinge
rear_up = (12*reach-2*reach.cross(X)).unit()
across = rear_up.cross(X)
spine = rear_hinge-14*up
pin(spine+up, X, 32556)
beam(9, spine+10*up, up)
beam(5, spine+3*up, up)
for s in sides:
    part(32271, K, spine+6*up+s*X, -ahead, X)
for i in (7, 9, 11):
    pin(spine+i*up, X, 6558)
axle(3, spine+6*up)
step("77-80", "Slip the long rails over the temporary red peg. Join the tops with a 3 × 5 L-beam. Sandwich both linkages between red blocks on two five-hole axles. Check the inferred hole spacing against page 79. The two axles must be parallel.|Tre de lange bjelkene over den midlertidige røde pinnen. Koble toppene med en 3 × 5 L-bjelke. Lås leddene mellom røde klosser med to femhullsakslinger. Kontroller hullavstanden mot side 79. Akslingene skal være parallelle.|Наденьте продольные балки на временный красный штифт. Соедините верхушки уголком 3 × 5. Зажмите тяги между красными блоками на двух осях длиной 5. Сверьте расстояние между отверстиями со страницей 79. Оси должны быть параллельны.|Schiebe die langen Balken auf den roten Hilfsstift. Verbinde sie oben mit einem 3 × 5 L-Balken. Fasse beide Gelenke mit roten Blöcken auf zwei 5er-Achsen ein. Prüfe den Lochabstand auf Seite 79. Beide Achsen müssen parallel liegen.", eye=rear, start=14)
beam(15, joint-7*up, up)
bridge = rear_hinge+8*rear_up
for s in sides:
    beam(13, rear_hinge+5*rear_up+s*X, rear_up)
    pin(bridge+(2+s)*rear_up, X, 6558)
    part(32184, R, hinge-span+2*s*X, X, span)
beam(32526, bridge, rear_up, -X)
for axis in (hinge, rear_hinge):
    axle(5, axis)

b.chapter("Head and jaw|Hode og kjeve|Голова и челюсть|Kopf und Kiefer")
step("81-84", "Build the lower jaw between two seven-hole beams. Use the tan pin as the hinge. Insert a grey pin on each side in the next hole and clip on four white fangs. Lift the jaw gently. The fangs must clear both rails.|Bygg underkjeven mellom to sjuhullsbjelker. Bruk den beige pinnen som hengsel. Sett en grå pinne i neste hull på hver side og fest fire hvite tenner. Løft kjeven forsiktig. Tennene skal gå klar av bjelkene.|Соберите нижнюю челюсть между двумя балками длиной 7. Вставьте бежевый шарнирный штифт. В соседнее отверстие с каждой стороны вставьте серый штифт. Закрепите четыре белых клыка. Приподнимите челюсть. Клыки не должны задевать балки.|Baue den Unterkiefer zwischen zwei 7er-Balken. Verwende den beigen Stift als Gelenk. Stecke je einen grauen Stift in das nächste Loch auf jeder Seite und befestige vier weiße Fangzähne. Hebe den Kiefer vorsichtig an. Die Zähne müssen an beiden Balken vorbeigehen.", eye=side, start=14)
jaw = joint-4*up
# The grey pegs in the first free jaw holes meet the penultimate holes
# of 32348. The latter are at (1.6, 0, 4.2) in local beam coordinates.
down = closing_direction(jaw-rear_joint, 1, hypot(1.6, 4.2), side=-1)
lift = X.cross(down)
cheek = jaw+down-rear_joint
cheek_axis = (4.2*cheek-1.6*X.cross(cheek)).unit()
for s in sides:
    beam(7, jaw+s*X+3*down, down)
    for d in (.75, 1.25):
        part(98347, W, joint-2*up+d*s*X, -X, Y)
pin(jaw, X, 32556)
for i in (4, 5):
    pin(jaw+i*down, X, 6558)
part(42003, R, jaw+4*down, lift, down)
beam(2, jaw+3.5*down-lift, down, lift)
beam(41669, jaw+3*down+lift, down, lift, R)
axle(3, jaw+3*down, lift)
pin(joint-2*up, X, 6558)
for s in sides:
    pin(jaw+down+1.5*s*X, s*X, 3673)
step("85-88", "Set the infrared sensor between two nine-hole rails. Slide the red teeth onto the long front axle. Use two red bushes on the head hinge. Compare the hinge holes with the inset on page 88 before seating the bushes.|Fest den infrarøde sensoren mellom to nihullsbjelker. Tre de røde tennene på den lange frontakslingen. Lås hodeleddet med to røde bøssinger. Sammenlign leddhullene med detaljen på side 88 før du presser inn bøssingene.|Зажмите ИК-датчик между двумя балками длиной 9. Наденьте красные зубья на длинную переднюю ось. Закрепите шарнир головы двумя красными втулками. Перед установкой втулок сверьте отверстия шарнира со вставкой на странице 88.|Setze den Infrarotsensor zwischen zwei 9er-Balken. Schiebe die roten Zähne auf die lange vordere Achse. Sichere das Kopfgelenk mit zwei roten Buchsen. Vergleiche die Gelenklöcher vor dem Aufschieben der Buchsen mit der Detailansicht auf Seite 88.", eye=side, start=17)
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
step("89-93", "Brace both sides of the jaw. Socket two blades along the back of the neck and clip the long white panels outside them. Check the inferred panel positions. Neither tip should cover the temporary peg.|Støtt begge sider av kjeven. Fest to blader langs nakken og sett de lange hvite panelene utenpå. Sjekk plasseringen av panelene. Ingen av spissene skal dekke hjelpepinnen.|Укрепите челюсть с двух сторон. Закрепите два лезвия вдоль задней части шеи, снаружи установите длинные белые панели. Уточните положение панелей. Концы не должны закрывать временный штифт.|Verstrebe beide Kieferseiten. Stecke zwei Klingen am Nacken ein und setze die langen weißen Verkleidungen außen an. Prüfe die Lage der Platten. Beide Spitzen müssen den Hilfsstift frei lassen.", eye=rear, start=14)
for s in sides:
    beam(32348, rear_joint+2*s*X, cheek_axis, X)
    for i in (5, 6):
        pin(joint-i*up-3*ahead+s*1.5*X, s*X)
    q = joint-3*up-4*ahead+s*X
    part(6536, R, q, up, ahead)
    blade(q-.5*up, -up)
    pin(q+s*1.5*X, s*X, 43093)
    beam(41669, q+2*s*X, -ahead, X, R)
axle(5, rear_joint)
pin(bridge+2*rear_up, X, 6558)
flank(joint-2*up-3*ahead, -up, -ahead)
step("94-98", "Route the 50 cm lead to port 4 with slack at both pivots. Attach the red brackets and white head covers. Remove the temporary red peg. Check that each blue pin reaches the middle hole of its cover.|Før 50 cm kabelen til port 4 med slakk i begge ledd. Fest de røde brakettene og de hvite hodedekslene. Fjern den midlertidige røde pinnen. Sjekk at hver blå pinne når det midtre hullet i dekselet.|Проложите кабель 50 см до порта 4 с запасом у обоих шарниров. Закрепите красные кронштейны и белые крышки головы. Снимите временный красный штифт. Убедитесь, что синие штифты входят в средние отверстия крышек.|Führe das 50-cm-Kabel mit Spiel an beiden Gelenken zu Anschluss 4. Befestige die roten Halter und weißen Kopfverkleidungen. Ziehe den roten Hilfsstift heraus. Jeder blaue Stift muss im mittleren Loch der Abdeckung sitzen.", eye=side, start=14)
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
step("98-101", "Place the beacon beside the robot for Mission 4. Keep both pivots and the jaw free of cables. Check from the front that the dark sensor windows are unobstructed.|Legg fjernkontrollen ved siden av roboten til oppdrag 4. Hold ledninger unna begge leddene og kjeven. Se forfra at de mørke sensorvinduene er frie.|В задании 4 положите пульт рядом с роботом. Освободите оба шарнира и челюсть от проводов. Проверьте спереди, что тёмные окна датчика открыты.|Lege die Fernbedienung für Mission 4 neben den Roboter. Halte beide Gelenke und den Kiefer frei von Kabeln. Prüfe von vorn, ob die dunklen Sensorfenster frei sind.", eye=[1, -.7, .55])
part(72156, W, (13, -2.5, 6))
b.finish()
