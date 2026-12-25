"""Independent EV3RSTORM study. Local coordinates are in 20 LDU pitches."""
from math import asin, atan2, cos, hypot, sin
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from home_steps import (Build, X, Y, Z, U, Vec as V, turn, BLACK as K, BLUE, WHITE as W,
                        RED as R, GREY as G, TAN, DARK, YELLOW)

# In the upright construction frame the runner axle is 32 LDU lower and
# 144 LDU behind the tyre axle. Radius difference = 54 - 14 = 40 LDU.
PITCH = asin(40/hypot(144, 32)) - atan2(32, 144)
ROVER = V(-27, -2.7, 7)


def incline(v):
    return V(v.x, cos(PITCH)*v.y-sin(PITCH)*v.z, sin(PITCH)*v.y+cos(PITCH)*v.z)


class Storm(Build):
    def part(self, pid, colour, pos, x=X, y=Y):
        if len(self.pages) >= 29:
            pos = ROVER+.1*U+incline(V(*pos)-ROVER)
            x, y = incline(x), incline(y)
        super().part(pid, colour, pos, x, y)


b = Storm(__file__, 6)
part, axle, pin, beam, wheel, step = b.part, b.axle, b.pin, b.beam, b.wheel, b.step
sides = (-1, 1)
front = [.38, -.45, 1]
rear = [-.6, -.62, -1]
top = [.4, -1, .35]


def belt(p):
    # Long runs between a rim and a narrower gear pair.
    for d in sides:
        for i in range(6):
            a = (i+1)*30
            part("53992k02", 256, p+6*d*Z, d*turn(Z, Y, a), d*turn(Y, -Z, a))
        for i in range(12):
            part("53992k01", 256, p+(i-5.5)*Z, d*Z, d*Y)


def leg(s, first, pages, captions):
    p = V(s*9, -2.4, 1)
    outer = s*X
    eye = [s, -.6, .32]
    hub = p-6*Z
    knee = hub-6*s*X
    hip = knee+12*U
    step(pages[0], captions[0], eye=eye, start=first)
    for d in sides:
        q = p+d*2*X
        # Three separate layers. Reserve the bore through the red block
        # for the transverse 7L axle and keep the rim bore clear.
        part(32271, K, q+d*X-Z, Y, X)
        beam(9, q+2*Z, Z)
        if d == s:
            beam(3, q-6*Z, Z)
            beam(5, q-d*X, Z)
            for z in (-7, -5, -1):
                pin(q+z*Z+.5*d*X, X)
            for z in (-2, 2):
                pin(q+z*Z-.5*d*X, X)
        else:
            beam(5, q-5*Z, Z)
            for z in (-5, -3, -2):
                pin(q+z*Z+.5*d*X, X)
        part(32184, R, q+d*X+Z, X, Z)
    part(32184, R, p+Z, X, Z)
    axle(7, p, X)
    pin(hub-2*outer, -outer, 55013, DARK)
    wheel(56145, K, hub)
    wheel("32123b", YELLOW, hub+1.75*outer)
    step(pages[1], captions[1], eye=eye, start=first)
    toe = p+6*Z
    axle(5, toe)
    for d in sides:
        wheel(32269, G, toe+d*X)
        pin(p+d*3*X+Z+.5*U, Y)
    pin(p+Z+.5*U, Y)
    wheel(3713, R, toe)
    beam(7, p+U+Z, X, Y)
    belt(p)
    step(pages[2], captions[2], eye=eye, start=first)
    part(95658, W, knee, -X, Z)
    beam(3, hip, X, Y)
    part(48989, G, hip+Y, Y, Z)
    beam(60484, knee+4*U+outer, Z, X)
    for i in (3, 5):
        pin(knee+i*U+1.5*outer, outer)
    part(32271, K, knee+6*U-outer*2, -Z, X)
    pin(knee+7*U-1.5*outer, outer, 43093)
    pin(knee+9*U-1.5*outer, outer)
    axle(6, hip)
    step(pages[3], captions[3], eye=rear, start=first+2)
    # The two parallel 6L shafts run through the end holes in each
    # red cross block. Their centre holes remain available for the links.
    q = hip-Z+2*U
    part(32526, K, q+4*Z, U, -X)
    beam(5, q+outer, U, X)
    beam(3, q-outer, U, X)
    for d in sides:
        axle(6, q+d*Z)
        part(32184, R, q+d*2.5*X, X, Z)
        pin(q+U+d*1.5*X+Z, X)
    pin(q+U, X, 6558)
    pin(q+2*U, outer, 43093)
    part(42003, R, q+3*U, X, U)
    part(32271, K, q-Z-1.5*outer, -Z, X)
    part(32271, K, knee+6*U+outer*2, -Z, X)
    pin(knee+7*U+1.5*outer, outer, 43093)
    pin(knee+9*U+1.5*outer, outer)
    for d in sides:
        pin(q+2.5*d*X, U, 6558)
    if first == 1:
        beam(13, hip+Y, X, Y)
    step(pages[4], captions[4], eye=front, start=first+2)
    shin = knee+5*Z
    beam(9, shin+4*U, U, X)
    # The stopped ends are on the small wheels. The long ends run
    # outwards, one stud aft of each foot's transverse 7L axle.
    pin(shin+2.5*outer, outer, 55013, DARK)
    wheel(42610, G, shin-outer)
    wheel(50951, 256, shin-outer)
    part(48989, G, shin+7*U, Y, Z)
    part(32140, K, shin+4*U+2*outer, -s*Z, s*X)
    for d in sides:
        # The 3 × 7 double bend is drawn from its virtual inside corner.
        part(32009, K, shin+12*U+d*X, -Z, X)
        if d == s:
            part(60483, K, shin+12*U-4*Z+2*d*X, Y, X)
        else:
            beam(3, shin+11*U-4*Z+2*d*X, Y)
        pin(shin+11*U-4*Z+1.5*d*X, X)
        pin(shin+7*U+1.5*d*X, X)
    for i in (3, 6, 8):
        pin(shin+i*U, outer, 6558)
    pin(shin+4*U+1.5*outer, outer, 43093)
    pin(shin+U-.5*outer, outer, 3673, G)
    axle(3, shin+5*U)
    axle(6, shin+12*U-4*Z)
    step(pages[5], captions[5], eye=eye)
    for d in sides:
        # The panels fit on the pins already in the shin assembly.
        part(64681 if d > 0 else 64393, W, shin+2*d*X+U, Z*d, -X*d)
    if first == 1:
        for d in sides:
            beam(7, V(0, -15, -4+d), X, Y)
        part(48989, G, (0, -15, -4))
        pin(hip-2*Z+Y, Y, 6558)


b.chapter("First foot and shin|Første fot og legg|Первая стопа и голень|Erster Fuß und Unterschenkel")
leg(1, 1, ("4-7", "7-9", "10-12", "13-18", "19-23", "24-27"), [
    "Pin the three-hole spacers to the bent rails. Join each 5L beam to a 9L beam. Leave the transverse axle holes open. Add the long rails and red blocks. Put the rim and yellow half bush on the stop axle. Check that the yellow bush sits outside the rim.|Fest trehullsbjelkene på vinkelbjelkene. Fest hver 5L-bjelke til en 9L-bjelke. Hold hullene for tverrakslingen frie. Sett på lange bjelker og røde klosser. Tre felgen og den gule halvbøssingen på stoppakslingen. Sjekk at den gule bøssingen sitter utenfor felgen.|Прикрепите балки 3L к угловым балкам. Соедините каждую балку 5L с балкой 9L. Оставьте отверстия под поперечную ось свободными. Добавьте длинные балки и красные блоки. Наденьте обод и жёлтую полувтулку на ось с упором. Проверьте, что жёлтая втулка снаружи обода.|Stecke die 3er-Abstandhalter auf die Winkelbalken. Verbinde jeden 5er- mit einem 9er-Balken. Lass die Löcher für die Querachse frei. Ergänze lange Balken und rote Blöcke. Schiebe Felge und gelbe Halbbuchse auf die Anschlagachse. Die gelbe Buchse muss außen an der Felge sitzen.",
    "Seat two grey gears with a red bush between them. Fit the transverse seven-hole beam and stretch the first belt around rim and gears. Turn the rim by hand. The belt should stay centred.|Sett en rød bøssing mellom to grå tannhjul. Fest sjuhullsbjelken på tvers og tre beltet rundt felgen og hjulene. Drei felgen for hånd. Beltet skal ligge midt på.|Между серыми шестернями поставьте красную втулку. Закрепите поперечину длиной 7. Натяните гусеницу на обод и шестерни. Поверните обод рукой. Гусеница должна остаться по центру.|Setze eine rote Buchse zwischen zwei graue Zahnräder. Bringe den 7er-Querbalken an und spanne die Kette über Felge und Zahnräder. Drehe die Felge von Hand. Die Kette soll mittig laufen.",
    "Fit the grey block and T-beam to the first large motor. Plug in a 25 cm lead and attach the bent support with a six-hole axle. The motor socket must remain accessible from above.|Fest grå kloss og T-bjelke på den første store motoren. Sett inn en 25 cm kabel og fest den bøyde støtten med en aksling, lengde seks. Motorkontakten må være tilgjengelig ovenfra.|Установите серый блок и Т-балку на первый большой мотор. Подключите кабель 25 см. Закрепите изогнутую опору осью длиной 6. Оставьте доступ к разъёму мотора сверху.|Setze den grauen Block und den T-Balken an den ersten großen Motor. Stecke ein 25-cm-Kabel ein und befestige die Winkelstütze mit einer 6er-Achse. Die Motorbuchse muss von oben erreichbar bleiben.",
    "Build the hip on two parallel axles. Add the 13-hole rail and the opposite brace. Couple the red hub to the first foot. Check the estimated spacing before closing. Both axles should slide in without bending the rails.|Bygg hoften på to parallelle akslinger. Fest 13-hullsbjelken og den andre støtten. Koble det røde navet til første fot. Kontroller den anslåtte avstanden før lukking. Begge akslingene må gli inn uten å bøye bjelkene.|Соберите бедро на двух параллельных осях. Добавьте балку длиной 13 и вторую опору. Соедините красную ступицу с первой стопой. Уточните расстояние до закрытия. Обе оси должны входить без изгиба балок.|Baue die Hüfte auf zwei parallelen Achsen. Ergänze den 13er-Balken und die zweite Stütze. Verbinde die rote Nabe mit dem ersten Fuß. Prüfe den geschätzten Abstand vor dem Schließen. Beide Achsen müssen ohne Verbiegen der Balken passen.",
    "Pin the two bent shin rails around the grey block. Insert the upper axle and put the small wheel and tyre on the lower axle. Spin the small wheel. It should clear both rails.|Fest de bøyde leggbjelkene rundt den grå klossen. Sett inn øvre aksling og tre det lille hjulet med dekk på den nedre. Snurr det lille hjulet. Det skal gå klar av begge bjelkene.|Закрепите изогнутые балки голени вокруг серого блока. Вставьте верхнюю ось и наденьте колесо с шиной на нижнюю. Прокрутите колесо. Оно не должно касаться балок.|Stecke die gebogenen Schienbeinbalken um den grauen Block. Schiebe die obere Achse ein und setze das kleine Rad mit Reifen auf die untere. Drehe das kleine Rad. Es muss an beiden Balken vorbeilaufen.",
    "Clip on the white fairings. Swing the motor upright, lock the upper axle and add the paired hip beams. Check the panel tips against the moving belt.|Fest de hvite panelene. Vipp motoren opp, lås øvre aksling og sett på begge hoftebjelkene. Sjekk at panelspissene går klar av beltet.|Установите белые панели. Поднимите мотор, зафиксируйте верхнюю ось и вставьте парные балки бедра. Проверьте зазор между концами панелей и гусеницей.|Setze die weißen Verkleidungen auf. Schwenke den Motor aufrecht, sichere die obere Achse und füge die beiden Hüftbalken hinzu. Prüfe den Abstand der Plattenspitzen zur Kette.",
])
b.chapter("Second foot and shin|Andre fot og legg|Вторая стопа и голень|Zweiter Fuß und Unterschenkel")
leg(-1, 7, ("28-31", "31-33", "34-36", "37-40", "41-45", "46-49"), [
    "Reverse the second pair of rails and spacers. Leave the long end of the rim axle pointing towards the other motor. Stand both feet together. The axle ends should face each other.|Speil neste par bjelker og avstandsstykker. La den lange enden av hjulakslingen peke mot den andre motoren. Still føttene sammen. Akselendene skal peke mot hverandre.|Зеркально расположите вторую пару балок и распорок. Направьте длинный конец оси обода ко второму мотору. Поставьте стопы рядом. Концы осей должны смотреть друг на друга.|Spiegle das zweite Paar Balken und Abstandhalter. Das lange Ende der Felgenachse zeigt zum anderen Motor. Stelle beide Füße nebeneinander. Die Achsenden zeigen zueinander.",
    "Fit the other two gears and the crossbar. Centre the second belt over the rim and both gears. The two rim centres must be level.|Sett på de to andre tannhjulene og tverrbjelken. Sentrer det andre beltet rundt felgen og begge hjulene. Felgsentrene skal stå like høyt.|Закрепите две оставшиеся шестерни и поперечину. Выровняйте вторую гусеницу на ободе и шестернях. Центры ободов должны быть на одной высоте.|Montiere die anderen beiden Zahnräder und den Querbalken. Zentriere die zweite Kette über Felge und Zahnrädern. Die Felgenmitten müssen auf gleicher Höhe liegen.",
    "Pin the second T-beam and grey block to the other motor. Plug in its 25 cm lead and mirror the bracket. Run both leads up the inside, clear of the hubs.|Fest den andre T-bjelken og grå klossen på neste motor. Sett inn en 25 cm kabel og speil festet. Før begge kablene opp på innsiden, unna navene.|Закрепите вторую Т-балку и серый блок на другом моторе. Подключите кабель 25 см и зеркально поставьте скобу. Проложите оба кабеля вверх изнутри, вдали от ступиц.|Setze den zweiten T-Balken und grauen Block an den anderen Motor. Stecke ein 25-cm-Kabel ein und spiegle den Halter. Führe beide Kabel innen nach oben, weg von den Naben.",
    "Build the opposite hip. Pass the two black axles through the red blocks. Seat its motor against the second foot. Check both hips from behind. The red blocks should line up.|Bygg motsatt hofte. Før de svarte akslingene gjennom de røde klossene. Monter motoren på den andre foten. Se på hoftene bakfra. De røde klossene skal stå på linje.|Соберите второе бедро. Проденьте две чёрные оси через красные блоки. Соедините мотор со второй стопой. Проверьте бёдра сзади. Красные блоки должны стоять на одной линии.|Baue die zweite Hüfte. Führe beide schwarzen Achsen durch die roten Blöcke und setze den Motor an den zweiten Fuß. Prüfe die Hüften von hinten. Die roten Blöcke müssen fluchten.",
    "Space the other two shin rails with the grey block. Slide the small wheel and tyre onto the stopped end of the axle. Check both small wheels turn freely.|Hold de to neste leggbjelkene fra hverandre med den grå klossen. Tre hjulet med dekk på enden med stoppkrage. Sjekk at begge små hjul går fritt.|Разведите балки второй голени серым блоком. Наденьте колесо с шиной на конец оси с упором. Проверьте свободное вращение обоих колёс.|Trenne die beiden anderen Schienbeinbalken mit dem grauen Block. Schiebe Rad und Reifen auf das Achsende mit Anschlag. Beide kleinen Räder müssen frei drehen.",
    "Attach both white panels. Rotate this motor upright. Align the hips and press the blue pins into the bridge. Set the legs upright. Both tracks should lie flat.|Fest begge hvite panelene. Drei motoren opp. Rett inn hoftene og trykk de blå pinnene inn i broen. Reis beina opp. Begge beltene skal ligge flatt.|Установите обе белые панели. Поверните мотор вверх. Совместите бёдра и вставьте синие штифты в перемычку. Поставьте ноги вертикально. Обе гусеницы должны стоять ровно.|Setze beide weißen Verkleidungen auf. Drehe den Motor hoch. Richte die Hüften aus und drücke die blauen Stifte in die Brücke. Stelle die Beine auf. Beide Ketten müssen flach aufliegen.",
])

b.chapter("Brick and leads|Kloss og kabler|Блок и кабели|Stein und Kabel")
step("50-52", "Join the hips with the 13-hole beam. Face the EV3 display forward and secure the red pins. Viewed from the display, connect the right motor to B and left to C. Check the holes before pressing in the pins. Both sides should hold without spreading.|Koble hoftene med 13-hullsbjelken. Vend skjermen frem og lås de røde pinnene. Sett fra skjermen kobles høyre motor til B og venstre til C. Kontroller hullene før du presser inn pinnene. Sidene skal ikke sprike.|Соедините бёдра балкой длиной 13. Разверните экран вперёд и закрепите красные штифты. Если смотреть на экран, подключите правый мотор к B, а левый к C. Перед установкой штифтов совместите отверстия. Боковины не должны расходиться.|Verbinde die Hüften mit dem 13er-Balken. Richte das Display nach vorn und sichere die roten Stifte. Vom Display aus gesehen kommt der rechte Motor an B und der linke an C. Prüfe die Löcher vor dem Eindrücken der Stifte. Die Seiten dürfen sich nicht spreizen.", eye=front)
body = V(0, -23, -1)
beam(13, V(0, -16, -5), X, Z)
for s in sides:
    pin(V(5*s, -19, -3), -X*s, 32054)
part(95646, W, body, -X, -Z)
step("55-62", "Release the red pins to run 25 cm leads to 1 and 3 and a 35 cm lead to 4. Reseat the brick. Add the two long side panels and plug the other 35 cm lead into A. Check that the EV3 clips shut without pinching a lead.|Løsne de røde pinnene. Koble 25 cm kabler til 1 og 3 og en 35 cm kabel til 4. Sett klossen tilbake. Fest de to lange sidepanelene og koble den andre 35 cm kabelen til A. Sjekk at EV3-klossen låses uten å klemme en kabel.|Освободите красные штифты. К входам 1 и 3 подключите кабели 25 см, к входу 4 кабель 35 см. Установите блок обратно. Добавьте длинные панели и подключите второй кабель 35 см к A. Убедитесь, что крепления блока не зажимают провода.|Löse die roten Stifte. Stecke 25-cm-Kabel in 1 und 3 und ein 35-cm-Kabel in 4. Setze den Stein wieder ein. Ergänze die langen Seitenplatten und stecke das zweite 35-cm-Kabel in A. Beim Einrasten des EV3 darf kein Kabel eingeklemmt sein.", eye=rear, start=13)
for s in sides:
    p = body+5*s*X+6*U
    part(64681 if s > 0 else 64393, W, p, -Z*s, -s*X)
    for y in (2, 3, 4):
        pin(p+y*Y-.5*s*X, s*X)
    for x in (0,1):
        pin(p+s*x*X-Z+.5*U, Y)
    pin(p+.5*U, Y, 43093)
    beam(41669, p+U, -s*X, Y, W)

b.chapter("Shoulder frame|Skulderramme|Плечевая рама|Schulterrahmen")
shoulder = V(0, -31, -5)
step("63-66", "Fit four pins to a 15-hole beam. Stack two bushings and a bent beam at each end. Add the grey axle supports and four red end blocks. Count seven holes from the middle to each end.|Sett fire pinner i en 15-hullsbjelke. Fest bøssinger og en bøyd bjelke i hver ende. Legg til grå akselstøtter og fire røde endestykker. Tell sju hull fra midten til hver ende.|Вставьте четыре штифта в балку длиной 15. По краям поставьте втулки и изогнутые балки. Добавьте серые опоры осей и четыре красных блока. Отсчитайте по семь отверстий от середины до краёв.|Stecke vier Stifte in einen 15er-Balken. Ergänze Buchsen und je einen Winkelbalken an beiden Enden. Setze die grauen Achshalter und vier rote Endblöcke auf. Zähle von der Mitte aus sieben Löcher nach jeder Seite.", eye=top, start=15)
beam(15, shoulder, X, Z)
for s in sides:
    q = shoulder+7*s*X
    for x in (4, 7):
        pin(shoulder+s*x*X+.5*Z, Z)
    for x in (5, 6):
        pin(shoulder+s*x*X+.5*Z, Z, 87083, DARK)
        part(6536, R, shoulder+s*x*X+2*Z, Z, Y)
    part(32138, G, q+Z, Y, X)
    part(63869, G, q-2*s*X+Z+Y, X, U)
    beam(2, q+s*X-Z, s*X, Z)
    pin(q+2*s*X-Z*.5, Z)
    axle(3, q+s*X, Z)
    wheel(3713, R, q+s*X+Z, Z)
    part(32009, K, q+4*s*X, -s*X, -s*Z)
step("66-68", "With the display facing you, fit the touch sensor on the left and the colour sensor on the right. Enclose the supports with bent rails. The red button and colour lens must face up.|Sett fra skjermen sitter trykksensoren til venstre og fargesensoren til høyre. Lukk støttene med bøyde bjelker. Den røde knappen og fargelinsen skal vende opp.|Если смотреть на экран, установите датчик касания слева, датчик цвета справа. Закройте опоры изогнутыми балками. Красная кнопка и линза датчика цвета должны смотреть вверх.|Vom Display aus gesehen sitzt der Tastsensor links und der Farbsensor rechts. Schließe die Halter mit Winkelbalken. Der rote Taster und die Farbsensorlinse zeigen nach oben.", eye=front, start=15)
for s in sides:
    q = shoulder+11*s*X
    part(32009, K, q-2*Z, -s*X, -s*Z)
    for i in (2, 4, 6):
        pin(q+i*Y-Z, Z, 6558)
    part(48989, G, q+6*Y-Z, X, Y)
    axle(3, q+8*Y-Z, Z)
    part(95648 if s > 0 else 95650, W, q+3*Y-Z, -s*Z, -s*X)
    beam(9, q+9*Y-Z-s*X, Y, X)
    pin(q+12*Y-Z-1.5*s*X, -s*X, 43093)
step("69-71", "On each 8L stop axle, put the worm between two yellow half bushes and the round holes of the grey supports. Fit the red bush above and bevel gear below. Use two 3L cross axles in the grey blocks and one 5L axle through the black gear between them.|På hver 8L-aksling med stopp skal snekkeskruen ligge mellom to gule halvbøssinger og de runde hullene i de grå festene. Sett rød bøssing over og konisk hjul under. Bruk to 3L-tverrakslinger i festene og én 5L-aksling gjennom det svarte hjulet mellom dem.|На каждой оси 8L с упором поставьте червяк между двумя жёлтыми полувтулками и круглыми отверстиями серых опор. Сверху поставьте красную втулку, снизу коническую шестерню. Вставьте две поперечные оси 3L в опоры и ось 5L в чёрную шестерню между ними.|Setze die Schnecke auf jeder 8L-Anschlagachse zwischen zwei gelbe Halbbuchsen und die runden Löcher der grauen Halter. Setze die rote Buchse oben und das Kegelrad unten auf. Schiebe zwei 3L-Querachsen durch die Halter und eine 5L-Achse durch das schwarze Rad dazwischen.", eye=rear, start=15)
for s in sides:
    q = shoulder+s*11*X+11*Y-Z
    # On p. 69 the worm rotates through the round ends of two
    # 32068s. The cross holes two studs away seat the support axles.
    worm = q-2*Z
    pin(worm, U, 55013, DARK)
    wheel(3713, R, worm+3.5*U, Y)
    # The support axles are transverse like the black wheel axle.
    for i in (-2, 2):
        part(32068, G, worm+i*Y+Z-.5*X, Y, X)
        axle(3, q+i*Y)
    wheel(4716, G, worm, Y)
    for i in (-1.25, 1.25):
        wheel("32123b", YELLOW, worm+i*Y, Y)
    wheel(32270, G, worm+3*Y, Y)
    beam(13, q+s*X-4*Y, Y, X)
    pin(q+Y+1.5*s*X, s*X, 43093)
    axle(5, q)
    wheel("3648b", K, q)
step("72-74", "Pin the frame to the EV3 from behind. Connect touch to 1 and colour to 3. Close the rear clamps and add two bent rails on the touch side. Move the rails gently. Both leads should stay loose.|Fest rammen bak EV3. Koble trykksensoren til 1 og fargesensoren til 3. Lukk festene bak og sett to bøyde bjelker på siden med trykksensoren. Beveg bjelkene forsiktig. Begge kablene skal ha slakk.|Закрепите раму за блоком EV3. Подключите датчик касания к 1, датчик цвета к 3. Закройте задние зажимы. Поставьте две изогнутые балки со стороны датчика касания. Осторожно сдвиньте балки. Оба кабеля должны оставаться свободными.|Stecke den Rahmen hinten an den EV3. Verbinde den Tastsensor mit 1 und den Farbsensor mit 3. Schließe die hinteren Klemmen. Setze zwei Winkelbalken auf die Seite des Tastsensors. Bewege die Balken vorsichtig. Beide Kabel müssen Spiel haben.", eye=rear)
for s in sides:
    # The narrow centre of 32291 nests inside the split 41678 socket.
    q = shoulder+2.5*s*X+Y-Z
    axle(2, q)
    part(32291, R, q, X, U)
    part(41678, R, q, X, Z)
    for dx in (-1, 1):
        for dy in (-1, 1):
            pin(q+.5*dx*X+.5*Z+dy*Y, Z)
    part(32009, K, V(11+2*s, -16, -6), U, -X)
pin(V(11, -16, -4), X, 32054)

b.chapter("Gripper and motor|Klo og motor|Захват и мотор|Greifer und Motor")
step("75-77", "Start the gripper on a T-beam. Put two short white covers around it and fit the L-beams on blue pins. Leave the two rear holes free for the elbow axle.|Begynn kloen med en T-bjelke. Fest to korte hvite deksler rundt den og sett L-bjelkene på blå pinner. La de to bakre hullene være frie for albueakslingen.|Начните захват с Т-балки. Закрепите две короткие белые панели и посадите уголки на синие штифты. Оставьте два задних отверстия для оси локтя.|Beginne den Greifer mit einem T-Balken. Bringe zwei kurze weiße Verkleidungen an und stecke die L-Balken auf blaue Stifte. Lass die beiden hinteren Löcher für die Ellbogenachse frei.", eye=top, start=19)
elbow = V(11, -15, -2)
hand = elbow+12*Z+U
part(60484, K, elbow+7*Z+2*U, Z, X)
for dz, dy in ((6,0), (8,0), (7,1), (7,2)):
    pin(elbow+dz*Z+dy*U, X, 6558)
for s in sides:
    part(64683 if s < 0 else 64391, W, elbow+10*Z+s*X, -s*Y, -s*X)
    part(32140, K, elbow+4*Z+s*X+U, U, X)
step("77-79", "Slide two 5.5L stop axles through the single grey block. Fit four yellow half bushes and both layers of jaws. Loop the red band around both ball pins as on p. 78. Its unstretched circle marks the band in the plate. Fit the 5L elbow axle.|Før to 5,5L-akslinger med stopp gjennom den grå klossen. Sett på fire gule halvbøssinger og begge lagene med kjever. Legg den røde strikken rundt begge kulepinnene som på s. 78. Tegningen viser strikken som en ustrukket sirkel. Sett inn 5L-albueakslingen.|Вставьте две оси 5,5L с упорами в общий серый блок. Установите четыре жёлтые полувтулки и оба слоя губок. Обведите красную резинку вокруг двух шаровых штифтов по стр. 78. На иллюстрации резинка показана кольцом без натяжения. Вставьте ось локтя 5L.|Schiebe zwei 5,5L-Anschlagachsen durch den gemeinsamen grauen Block. Montiere vier gelbe Halbbuchsen und beide Backenlagen. Lege das rote Band wie auf S. 78 um beide Kugelstifte. Die Abbildung zeigt den ungedehnten Ring. Setze die 5L-Ellbogenachse ein.", eye=[1, -.8, .45], start=19)
for s in sides:
    q = hand+s*X
    pin(q-1.25*Z, -Z, 59426, DARK)
    for i in (-.75, .75):
        wheel("32123b", YELLOW, q+i*Z, Z)
    # Each jaw pivots on a peg of the common 48989. The two
    # forked blocks tie the upper and lower layers to one another.
    run = turn(Z, -s*X, 30)
    out = turn(s*X, Z, 30)
    part(32138, G, q+1.5*out, Y, out)
    for d in sides:
        part(32526, K, q+2*out+4*run+d*Y, -out, s*Y)
    pin(q+2*out+run+1.5*U, Y, 6628)
part(48989, G, hand, Z, X)
part(32184, R, hand-4*Z, Z, X)
wheel(85544, R, hand+2*U+1.8660254*Z, Y)
axle(5, elbow+4*Z+U)
step("80-83", "Join each pair of white shoulder panels to a short L-beam with one 3L axle and one long blue pin. Check the panel ends clear the sensors.|Fest hvert hvite skulderpanelpar til en kort L-bjelke med én 3L-aksling og én lang blå pinne. Sjekk at endene går klar av sensorene.|Соедините каждую пару белых плечевых панелей с короткой Г-балкой одной осью 3L и длинным синим штифтом. Проверьте зазор до датчиков.|Verbinde jedes weiße Schulterpaneelpaar mit einer 3L-Achse und einem langen blauen Stift mit einem kurzen L-Balken. Prüfe den Abstand zu den Sensoren.", eye=front, start=13)
for s in sides:
    p = shoulder+X*s*6+Z+U
    beam(32140, p, -Z, X)
    axle(3, p)
    pin(p+Z, X, 6558)
    for d in sides:
        part(64683 if d*s < 0 else 64391, W, p+2*d*Z+.5*U,
             -Z*s, turn(Y, -s*X, 14))
step("86-88", "Fit one bent rail on the colour side. Fix the medium motor with its output forward, connect A and close the other rail. Leave the output free for the final attachment. Check the outer rails are parallel to the motor sides.|Sett en bøyd bjelke ved fargesensoren. Fest den mellomstore motoren med utgangen frem, koble til A og sett på neste bjelke. La utgangen stå fri til siste modul. Sjekk at de ytre bjelkene er parallelle med motorsidene.|Установите изогнутую балку со стороны датчика цвета. Поставьте средний мотор выходом вперёд, подключите к A и закройте второй балкой. Оставьте выход свободным для насадки. Проверьте, что боковые балки параллельны стенкам мотора.|Setze einen Winkelbalken an die Farbseite. Befestige den mittleren Motor mit dem Abtrieb nach vorn, verbinde A und schließe den zweiten Balken. Halte den Abtrieb für den letzten Aufsatz frei. Die äußeren Balken müssen parallel zum Motor liegen.", eye=rear, start=15)
motor = V(-11, -18, 2.5)
for s in sides:
    part(32009, K, V(-11+s*2, -16, -6), U, -X)
    pin(motor+1.5*s*X-3.5*Z+2*Y, s*X)
part(99455, W, motor, -X, Y)
axle(5, motor+2*Y-1.5*Z)

b.chapter("Infrared head|Infrarødt hode|Голова с ИК-датчиком|Infrarotkopf")
step("95-96", "Place the red blocks on the infrared sensor. Centre the short axles and add the blue pins. Keep both dark windows clear.|Sett de røde klossene på infrarødsensoren. Sentrer de korte akslingene og sett i de blå pinnene. La begge mørke vinduer være frie.|Установите красные блоки на ИК-датчик. Выровняйте короткие оси и вставьте синие штифты. Оставьте оба тёмных окна открытыми.|Setze die roten Blöcke auf den Infrarotsensor. Zentriere die kurzen Achsen und stecke die blauen Stifte ein. Lass beide dunklen Fenster frei.", eye=rear, start=23)
head = V(0, -33, -2)
part(95654, W, head, -X, Y)
for i in range(2):
    axle(3, head+i*Y)
    pin(head+i*Y-Z, X, 6558)
    part(32184, R, head+X*(2*i-1), X, Y)
beam(2, head, U)
for s in sides:
    part(42003, R, head+2*s*X, X, Y)
step("97-101", "Build the visor from mirrored white shells. Add the three red sockets and fan the saw blades upward. Fit the visor above the sensor. Look from the front. The middle blade should stand straight.|Bygg visiret med speilvendte hvite deksler. Fest tre røde koblinger og spre sagbladene oppover. Fest visiret over sensoren. Se forfra. Bladet i midten skal stå rett.|Соберите козырёк из зеркальных белых панелей. Установите три красных крепления и разверните лезвия веером вверх. Закрепите козырёк над датчиком. Проверьте спереди. Среднее лезвие должно стоять прямо.|Baue das Visier aus gespiegelten weißen Schalen. Ergänze drei rote Halter und fächere die Sägeblätter nach oben. Stecke das Visier über den Sensor. Schau von vorn. Die mittlere Klinge soll gerade stehen.", eye=front, start=23)
cap = head+U*4
for s in sides:
    p = cap+X*s*2
    part(48989, G, p+Y)
    beam(3, p+Y-Z, Y, Z)
    part(62462, G, p+1.5*Z, Z, X)
    pin(p+2.5*Z, Z, 43093)
    beam(41669, p+3*Z, -s*X, Z, R)
    part(61071 if s > 0 else 61070, W, cap+s*X)
pin(cap+1.5*X, X)
for s in (-1, 0, 1):
    v = turn(U, Z, s*23)
    p = cap+s*Z
    pin(p-X if s == 0 else p, X, 6558)
    part(32013, R, p, X, X.cross(v))
    part("98568p02", R, p+v, X, X.cross(v))
step("102-103", "Attach the head from behind with both tan 3L studded axles. Route the infrared lead to input 4. Leave slack and check visor clearance.|Fest hodet bakfra med begge lysebrune 3L-akslingene med knott. Før den infrarøde ledningen til inngang 4. La den henge litt løst og sjekk klaringen til visiret.|Прикрепите голову сзади двумя бежевыми осями 3L с шипом. Подключите ИК-датчик к порту 4. Оставьте запас кабеля и проверьте зазор под козырьком.|Verbinde den Kopf von hinten mit beiden beigefarbenen 3L-Achsen mit Noppe. Führe das Infrarotkabel zu Eingang 4. Lass etwas Spiel und prüfe den Abstand zum Visier.", eye=rear, start=13)
for s in sides:
    pin(head+s*X+2*Y-2*Z, -Z, 6587, TAN)

b.chapter("Final wrist attachment|Siste håndleddsmodul|Конечная насадка|Letzter Handaufsatz")
step("106-108", "Pin two short rails together. Centre the large grey gear on its axle. Fit the small bevel gear and half bush beside the red sleeve. Insert the other 3L axle one hole off centre in the gear. Check gear spacing against page 108 with the motor disconnected.|Koble to korte bjelker. Sentrer det store grå tannhjulet på akslingen. Monter det lille koniske tannhjulet og halvbøssingen ved den røde hylsen. Sett den andre 3L-akslingen ett hull fra midten av tannhjulet. Kontroller tannhjulene mot side 108 med motoren frakoblet.|Соедините две короткие балки. Выровняйте большую серую шестерню по центру оси. Установите малую коническую шестерню и полувтулку у красной муфты. Вставьте вторую ось 3L в соседнее с центром отверстие шестерни. Отключите мотор и сверьте зацепление со страницей 108.|Verbinde zwei kurze Balken. Zentriere das große graue Zahnrad auf der Achse. Setze das kleine Kegelrad und die Halbbuchse neben die rote Hülse. Stecke die andere 3er-Achse ins Loch neben der Zahnradmitte. Prüfe den Zahnabstand bei abgezogenem Motorkabel auf Seite 108.", eye=top, start=26)
# The 5L side beams overlap in two layers. The 36T wheel sits one
# pitch to the left of the motor axis so its face meshes with the bevel.
base = motor+.5*Z
hub = base+3*Z
for s in sides:
    beam(5, base+2*s*X+2*Z, Z)
    pin(base+2.5*s*X+Z, X)
    pin(base+2.5*s*X+4*Z, X, 3673 if s < 0 else 2780, G if s < 0 else K)
axle(3, hub-X)
wheel(32498, G, hub-X)
part(32034, R, base, Z, Y)
for s in sides:
    pin(base+1.5*s*X, -s*X, 43093)
# The bevel occupies +10 to +20 LDU and the half bush +20 to +30.
# The shoulder before the stud starts at +28 in 6587's local coordinates.
pin(base+.1*Z, Z, 6587, TAN)
wheel(6589, TAN, base+.65*Z, Z)
wheel("32123b", YELLOW, base+1.25*Z, Z)
axle(3, hub+U)
step("109-112", "Fit the fork to both red holders with a 2L axle on each side. Pass the black 6L axle down the centre of the fork and fit its red eye onto the offset gear axle. Close the rails. Use two 3L axles in each upright red block.|Fest gaffelen i begge røde holdere med en 2L-aksling på hver side. Før den svarte 6L-akslingen gjennom midten og sett det røde øyet på tannhjulets forskjøvede aksling. Lukk skinnene. Sett to 3L-akslinger i hver loddrette røde kloss.|Соедините вилку с красными держателями двумя боковыми осями 2L. Проведите чёрную ось 6L по центру вилки и наденьте её красную проушину на смещённую ось шестерни. Замкните боковые балки. В каждый вертикальный красный блок вставьте по две оси 3L.|Befestige die Gabel mit je einer 2L-Achse an beiden roten Haltern. Führe die schwarze 6L-Achse mittig durch die Gabel und schiebe die rote Öse auf die versetzte Zahnradachse. Schließe die Streben. Stecke zwei 3L-Achsen durch jeden senkrechten roten Block.", eye=front, start=26)
fork = base+6.5*Z+U
part(54271, DARK, fork, -X, Y)
for s in sides:
    # The 2L axle crosses both prongs and the ear between them.
    axle(2, fork+2*s*X, Z)
    part(41678, R, fork+2*s*X, Z, -X)
    beam(5, base+3*s*X+5*Z, Z)
    pin(base+2.5*s*X+6*Z, X)
    pin(base+2.5*s*X+7*Z, X, 3673 if s > 0 else 2780, G if s > 0 else K)
    part(42003, R, base+3*s*X+Z, Z, Y)
    for d in sides:
        axle(3, base+3*s*X+d*Y, Z)
# The pusher shares the fork axis. Its slider rides on the offset
# gear axle one pitch above the transverse gear centre.
axle(6, hub+U+3.5*Z, Z)
part(32013, R, hub+U, X, U)
part(60483, K, hub+U+X, Z, X)
pin(hub+2*X, X, 32556, TAN)
step("113-116", "Close the rear bracket around the two seven-hole beams. Fit the magazine and cap. Attach this assembly to A. Only use the specified balls and keep away from faces. Check alignment with the magazine empty and power off.|Lukk festet rundt de to sjuhullsbjelkene. Monter magasin og lokk. Fest enheten på motor A. Bruk bare riktige kuler og hold den unna ansikter. Sjekk innrettingen uten strøm og med tomt magasin.|Закройте скобу на двух балках длиной 7. Установите магазин и крышку. Закрепите узел на моторе A. Используйте только штатные шарики, не направляйте в лицо. Проверьте соосность с пустым магазином и выключенным питанием.|Schließe den Halter um die beiden 7er-Balken. Setze Magazin und Kappe auf und befestige die Einheit an Motor A. Verwende nur die vorgesehenen Kugeln und halte sie von Gesichtern fern. Prüfe die Ausrichtung bei leerem Magazin und abgeschaltetem Strom.", eye=[-.8, -.6, 1], start=13)
for d in sides:
    beam(7, base+d*Y, X, Z)
    pin(base+X+d*Y+.5*Z, Z)
    pin(base+d*Y, Z, 6558)
    part(32184, R, base+3*d*X-Z, Z, Y)
part(60484, K, base-X+Z, Y, Z)
# The 53550 feed sockets are angled 22.5 degrees to the rails.
# The upper socket takes the red 90-degree cap and the retaining axle.
mag = fork+3*U+Z
feed = turn(U, -Z, 22.5)
part(53550, DARK, mag, X, feed)
part(54821, R, fork+4.06*Z+.166*Y)
part(54821, R, fork+3.35*Z+1.77*U)
part(54821, R, fork+3.31*Z+3.832*U)
cap = mag+3*feed
part(32014, R, cap, X, feed)
retainer = feed.cross(X)
axle(3, cap+2*retainer, retainer)
b.chapter("Beacon rover|Fjernkontrollbil|Машинка с пультом|Fernsteuerungsfahrzeug")
step("120-122", "Start the separate rover with a bent beam and two-hole spacer. Use the last angled hole for the 9L rear axle and fit the red tooth. Add the L-bracket and axle block. The short red tooth should point backwards.|Start bilen med en bøyd bjelke og et avstandsstykke med to hull. Tre 9L-bakakslingen gjennom siste hull i knekken og sett på den røde tannen. Legg til L-feste og akselkloss. Den korte røde tannen skal peke bakover.|Начните машинку с изогнутой балки и распорки на два отверстия. Вставьте заднюю ось 9L в крайнее отверстие изгиба и поставьте красный зуб, уголок и осевой блок. Короткий красный зуб должен смотреть назад.|Beginne das Fahrzeug mit einem Winkelbalken und einem 2er-Abstandhalter. Stecke die 9er-Hinterachse ins letzte Loch des Knicks und setze den roten Zahn auf. Ergänze L-Halter und Achsblock. Der kurze rote Zahn zeigt nach hinten.", eye=front, start=29)
rover = ROVER
q = rover-6*Z
# Follow the two angled holes at the ends of the rear rails.
tail = q+1.6*Y-1.2*Z
part(32271, K, rover+2*X, Y, X)
part(60483, K, tail+3*X, -.6*Y-.8*Z, X)
pin(q+2.5*X+.8*Y-.6*Z, X)
axle(9, tail)
beam(41669, tail+4*X, Z, X, R)
for s in sides:
    part(32140, K, q+2*Z+3*U+s*X, -Z, -X)
    part(60483, K, q+2*Z+2*s*X+3*U, Z, X)
    pin(q+Z+1.5*s*X, X)
    pin(q+2*Z+2*s*X+2*U, s*X, 32556)
    axle(3, q+2*Z+2*s*X+3*U)
part(42003, R, q+2*Z+U, Z, Y)
pin(q+2*Z+U, X)
for s in sides:
    pin(q+2*Z+s*2*X, X, 6558)
step("123-124", "Seat the tyre on the large rim. Fit two pulley wheels on one side and one on the other. Centre the red bush between the rear rims and add the second rail and tooth. Check that the tyre turns freely.|Sett dekket på den store felgen. Fest to remskiver på én side og én på den andre. Sentrer den røde bøssingen mellom bakfelgene og sett på den andre skinnen og tannen. Sjekk at dekket går fritt.|Наденьте шину на большой обод. Установите два шкива с одной стороны и один с другой. Поместите красную втулку между задними ободами, добавьте вторую балку и зуб. Проверьте свободное вращение шины.|Ziehe den Reifen auf die große Felge. Befestige zwei Riemenscheiben auf einer Seite und eine auf der anderen. Setze die rote Buchse zwischen die hinteren Felgen. Montiere die zweite Strebe und den Zahn. Prüfe den Freilauf des Reifens.", eye=rear, start=29)
for s in sides:
    wheel(42610, G, tail+s*X)
    wheel("4185a", G, rover+s*1.25*X)
wheel("4185a", G, rover+1.75*X)
wheel(3713, R, tail)
axle(5, rover)
wheel(56145, K, rover)
wheel(44309, 256, rover)
part(32271, K, rover-2*X, Y, X)
part(60483, K, tail-3*X, -.6*Y-.8*Z, X)
pin(q-2.5*X+.8*Y-.6*Z, X)
beam(41669, tail-4*X, Z, X, R)
step("125-126", "With the black end facing away from the teeth, insert a ball pin in the second hole from that end on each side. Fit the two angled supports. Keep the buttons accessible and the lower edge off the tyre.|La den svarte enden vende bort fra tennene. Sett en kulepinne i hull 2 fra denne enden på begge sider. Fest begge vinkelstøttene. Hold knappene tilgjengelige og den nedre kanten klar av dekket.|Направьте чёрный конец от зубьев. Вставьте по шаровому штифту во второе отверстие от этого конца с обеих сторон. Установите обе угловые опоры. Оставьте доступ к кнопкам и зазор до шины.|Richte das schwarze Ende von den Zähnen weg. Stecke auf jeder Seite einen Kugelstift ins zweite Loch von diesem Ende. Montiere die beiden Winkelstützen. Halte die Tasten frei und prüfe den Abstand zum Reifen.", eye=front, start=29)
# The lower arm rises three holes before the bend. The upper arm
# follows the 3:4 slope of 32348 and the row of holes in the handset.
mount = rover-4*Z+U
direction = .8*Z+.6*U
beacon = mount+3*U+4*direction
part(72156, W, beacon, -X, direction.cross(X))
for s in sides:
    part(32348, K, mount+3*s*X, Z, -X)
    # The lower three holes use the pins and axles installed in stage 29.
    pin(beacon+2.5*s*X-2*direction, s*X)
    pin(beacon+2.5*s*X-direction, s*X, 43093)
    pin(beacon+2.5*s*X+direction, -s*X, 6628)
step("127-129", "Build two mirrored arms with a short beam and a bent beam on each side. Clip on two pairs of white blades. Keep the rover separate from the robot. Set the rover down. All four points must clear the table.|Speil armene med en kort og en bøyd bjelke på hver side. Sett på to par hvite blader. Hold bilen adskilt fra roboten. Sett vognen ned. Alle fire spissene skal gå klar av bordet.|Соберите зеркальные рычаги из коротких и изогнутых балок. Закрепите две пары белых лезвий. Поставьте машинку отдельно от робота. Поставьте тележку на стол. Все четыре острия должны быть над поверхностью.|Baue spiegelbildliche Arme mit je einem kurzen und einem gebogenen Balken. Stecke zwei Paar weiße Klingen auf. Stelle das Fahrzeug getrennt vom Roboter auf. Setze den Wagen ab. Alle vier Spitzen müssen über der Tischplatte bleiben.", eye=[.8, -.6, 1], start=29)
for s in sides:
    bend = beacon+5*direction+3*s*X
    beam(3, bend-direction+s*X, direction)
    part(32348, K, bend+3*U, -Z, -X)
    pin(bend-3*direction-.5*s*X, s*X, 43093)
    for j in (1, 2):
        pin(bend-j*direction+.5*s*X, s*X)
    tip = bend+2*U
    pin(tip-.5*s*X, s*X)
    for i in (-1, 1):
        part(98347, W, tip+(.25*i-1)*s*X, X, turn(Y, Z, -90+i*32))
b.finish()
from checks import verify
verify(Path(__file__).with_name("model.ldr"))
