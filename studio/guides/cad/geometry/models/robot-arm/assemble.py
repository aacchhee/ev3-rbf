"""H25 at rest. Units are Technic hole spacings. The gripper points towards -Z."""
import json
from math import hypot, sqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from home_steps import (Build, turn, Vec as V, X, Y, Z, U, GREY as G, BLACK as K,
                        DARK, RED as R, WHITE as W, TAN, YELLOW)

url = next(row["url"] for row in json.loads((HERE.parents[3] / "catalogue.json")
           .read_text(encoding="utf8")) if row["id"] == "robot-arm")
b = Build(__file__, kit=45544, title="Robot Arm H25", manual=url, front=(0, 0, -1))
part, pin, beam, axle, wheel = b.part, b.pin, b.beam, b.axle, b.wheel
sides = (-1, 1)
side, top, back = (1, -.44, -.55), (-.65, -1, -.55), (-.7, -.6, 1)
O = V(0, -7.5, 0)   # turntable seam, vertical axis through the 36 tooth wheel


def step(pages, text, *, eye=side, start=1):
    b.step(pages, text, eye=eye, start=start)


def black(p, direction=X):
    pin(p, direction, 2780)


def blue(p, direction=X):
    pin(p, direction, 6558)


def lock(p, direction):
    pin(p, direction, 32054)


def block(p, direction):
    pin(p, direction, 43093)


b.chapter("Loads and feet|Last og føtter|Грузы и опоры|Lasten und Füße")
step("3", "Make two loose loads. Slide two black sprockets onto each tan shaft with a space between them. Set both aside. Both loads should stand flat. Keep the stud on top.|Bygg to løse laster. Sett to svarte kjedehjul på hver beige aksel med et mellomrom. Legg dem til side. Begge lastene skal stå flatt. La knotten vende opp.|Соберите два груза. На каждую бежевую ось наденьте две чёрные звёздочки с промежутком. Отложите грузы. Оба груза должны стоять ровно. Оставьте выступ сверху.|Baue zwei lose Lasten. Schiebe je zwei schwarze Kettenräder mit Abstand auf eine beige Achse. Lege beide beiseite. Beide Lasten müssen eben stehen. Der Noppen zeigt nach oben.")
for x in (-12, -5):
    # The projecting rim sits 18.2 LDU below the sprocket centre.
    pin((x, -1.91, -16), U, 6587, 28)
    for y in (-2.81, -.91):
        wheel(57519, K, (x, y, -16), Y)
step("4-5", "Install the rechargeable battery. Turn the brick over and press two black pins into the outer underside holes. Keep the ports clear.|Sett inn batteripakken. Snu klossen og trykk to svarte pinner inn i de ytre hullene under. Hold kontaktene frie.|Установите аккумулятор. Переверните блок и вставьте два чёрных штифта в крайние отверстия снизу. Не перекрывайте порты.|Setze den Akku ein. Drehe den Stein um und drücke zwei schwarze Stifte in die äußeren Löcher der Unterseite. Lass die Anschlüsse frei.", eye=(-1,.9,-1), start=2)
part("95646c01", W, (-18, -6.5, 0), -X, Y)
for s in sides:
    black((-15, -2, s*6), Y)
step("6-9", "Build two mirrored white skids. Fit two red feet, a black pin, a grey corner connector and an L to each 15-hole rail. Press both skids onto the brick. Check that the red collars face the table.|Bygg to speilvendte meier med 15 hull. Fest to røde føtter, en svart pinne, en grå hjørnekobling og en L på hver. Trykk meiene på klossen. Sjekk at de røde kragene vender ned mot bordet.|Соберите две зеркальные лыжи из белых балок на 15 отверстий. Добавьте по две красные опоры, чёрному штифту, серому соединителю и уголку. Прижмите лыжи к блоку. Красные буртики должны быть обращены к столу.|Baue zwei spiegelbildliche weiße Kufen. Setze je zwei rote Füße, einen schwarzen Stift, einen grauen Eckverbinder und einen Winkel auf die 15er-Balken. Drücke beide unter den Stein. Die roten Kragen zeigen zur Tischplatte.", eye=(.8,.85,-1), start=2)
for s in sides:
    z = 6*s
    beam(15, (-14, -1.5, z), X, Y, W)
    for x in (-21, -9):
        lock((x, -1.5, z), U)
    black((-7, -2, z), Y)
    part(55615, G, (-12, -2.5, z), -Z, Y)
    part(32526, W, (-13, -2.5, z), -s*Z, s*X)
step("10", "Turn upright. Insert long blue pins in the two side sockets, then slide on the grey sleeves. Both sleeves should project equally.|Snu opp. Sett lange blå pinner i sidehullene og skyv på grå hylser. Begge hylsene skal stikke like langt ut.|Переверните экраном вверх. Вставьте длинные синие штифты в боковые отверстия и наденьте серые втулки. Обе втулки должны выступать одинаково.|Drehe den Stein um. Stecke lange blaue Stifte in die Seitenlöcher und schiebe die grauen Hülsen auf. Beide Hülsen stehen gleich weit über.", start=2)
for s in sides:
    blue((-13, -6.5, 4*s), X)
    pin((-11.5, -6.5, 4*s), X, 62462, G)

b.chapter("Rotation and limit switch|Rotasjon og endebryter|Поворот и концевик|Drehung und Endschalter")
step("11-12", "Start motor C separately with the grey double connector. Push the 6L axle and bush through the hub. Add the black 12-tooth gear. The small gear must face up in the base.|Bygg motor C separat med den grå dobbeltkoblingen. Før 6L-akselen med bøssing gjennom navet. Monter det svarte tannhjulet med 12 tenner. Det lille hjulet skal vende opp i sokkelen.|Отдельно соберите мотор C с серым двойным соединителем. Вставьте ось 6L со втулкой в ступицу и добавьте чёрную шестерню с 12 зубьями. При установке на основание малая шестерня должна быть сверху.|Beginne Motor C separat mit dem grauen Doppelverbinder. Schiebe die 6L-Achse mit Buchse durch die Nabe. Füge das schwarze 12er-Zahnrad hinzu. Im Sockel zeigt das kleine Rad nach oben.", start=5)
# Split only the freely rotating hubs of the two large motors.
small = turn(Z, X, 15)
stop = turn(X, Z, 30)
part("99550c01", W, (0, -3.5, 3), Y, Z)
part("99617c01", R, (0, -3.5, 3), Y, small)
part(48989, G, (-8, -1.5, 3), -Z, X)
part(3706, K, (0, -4, 3), Y, small)
part(3713, G, (0, -1.5, 3), small, Y.cross(small))
part(32270, K, (0, -5.5, 3), small, Y.cross(small))
step("13-15", "Link the five-hole rail to the green three-hole beam with long pins. Pass the second 6L shaft through the touch sensor with its button towards the turntable. Check the inferred switch position. Leave room to depress the button.|Koble femhullsbjelken til den grønne trehullsbjelken med lange pinner. Før den andre 6L-akselen gjennom trykksensoren med knappen mot dreieskiven. Bryterens plassering er anslått. La det være plass til å trykke inn knappen.|Соедините балки на пять и три отверстия длинными штифтами. Проденьте вторую ось 6L через датчик касания кнопкой к платформе. Положение датчика примерное. Оставьте место для нажатия кнопки.|Verbinde den Fünferbalken mit dem grünen Dreierbalken durch lange Stifte. Schiebe die zweite 6L-Achse durch den Tastsensor mit dem Knopf zum Drehteller. Die Schalterlage ist geschätzt. Lass Platz zum Drücken des Tasters.", eye=(-1,-.8,-.6), start=5)
beam(5, (-2, -4.5, 0), X, Y, G)
blue((-2, -3.5, 0), U)
beam(3, (-3, -2.5, 0), X, Y, 2)
blue((-3, -1.5, 0), Y)
axle(6, (-4, -3, 0), Y)
part(95648, W, (-4, -1.5, 0), U, Z)
step("16-18", "Build the white bent support with the 8L stop axle. Fit a bush on each side of the white pointer. Seat the 36-tooth gear opposite the pinion. Check that the two axles are three holes apart and the teeth engage freely.|Monter den hvite vinkelbjelken med 8L-stoppakselen. Sett en bøssing på hver side av den hvite pekeren. Sett 36-tannshjulet mot det lille hjulet. Kontroller at det er tre hullavstander mellom akslene, og at tennene går i inngrep uten å klemme.|На белую изогнутую балку поставьте ось 8L с упором. Поставьте по втулке с каждой стороны белого указателя. Подведите шестерню на 36 зубьев к малой. Между осями должно быть три шага отверстий. Зубья должны входить в зацепление без заедания.|Baue die weiße Winkelstütze mit der 8L-Stoppachse. Setze je eine Buchse auf jede Seite des weißen Zeigers. Setze das 36er-Rad neben das Ritzel. Prüfe drei Lochabstände zwischen den Achsen und leichtgängigen Zahneingriff.", eye=(.7,-1,-1), start=5)
part(32009, W, (-8, -.5, 0), Z, Y)
part(55013, DARK, (0, -4, 0), Y, stop)
part(3713, G, (0, -1.5, 0), stop, Y.cross(stop))
part(41669, W, (0, -2.5, 0), stop, Y)
part(3713, G, (0, -3.5, 0), stop, Y.cross(stop))
part(32498, K, (0, -5.5, 0), stop, Y.cross(stop))
step("19-23", "Join two black elbows with a 3L axle. Trap them between the grey frames with long pins. Fit a red pin in each frame and bridge the ends with a nine-hole beam. Check both frame openings are level.|Koble svarte vinkler med en 3L-aksel. Lås dem mellom de grå rammene med lange pinner. Sett en rød pinne i hver ramme og en nihullsbjelke på tvers. Begge rammeåpninger skal ligge i samme plan.|Соедините чёрные уголки осью 3L. Зажмите их между серыми рамами длинными штифтами. Поставьте в каждую раму красный штифт и закрепите балку на девять отверстий. Обе рамы должны лежать в одной плоскости.|Verbinde schwarze Winkel mit einer 3L-Achse. Fixiere sie mit langen Stiften zwischen den grauen Rahmen. Stecke in jeden Rahmen einen roten Stift und setze den Neunerbalken quer auf. Beide Rahmen müssen in einer Ebene liegen.", eye=top, start=8)
part(32013, K, (-8, -6.5, 0), Z, Y)
part(32014, K, (-4, -6.5, 0), -Z, X)
axle(3, (-6, -6.5, 0))
for x in (-8, -4):
    blue((x, -6.5, 0), Z)
for s in sides:
    part(64179, G, (-6, -6.5, 3*s), -Z, Y)
    lock((-3, -6.5, 3*s), X)
    blue((-10, -6.5, 4*s), -X)
beam(9, (-10, -6.5, 0), Z, X, G)
step("24-27", "Lower the frames onto the switch shaft. Fit the red corners. Join the console sleeves and route two 25 cm leads to C and input 1. The hidden pins are estimates. Check that the rails sit flush on both sleeves.|Senk rammene på bryterakselen. Monter de røde vinklene. Koble til hylsene og før to 25 cm kabler til C og inngang 1. Vend den korte armen opp. De to nabopinnene sitter over navet. Sjekk at skinnene ligger an mot begge hylsene.|Опустите рамы на ось датчика. Закрепите красные уголки. Соедините втулки пульта и проведите два кабеля 25 см к C и входу 1. Короткий конец уголка направьте вверх. Два соседних штифта находятся над ступицей. Проверьте прилегание балок к обеим втулкам.|Senke die Rahmen auf die Schalterachse. Setze die roten Winkel ein. Verbinde die Hülsen der Konsole und führe zwei 25-cm-Kabel zu C und Eingang 1. Drehe den kurzen Schenkel nach oben. Die beiden benachbarten Stifte sitzen über der Nabe. Prüfe, ob die Holme an beiden Hülsen anliegen.", eye=top, start=2)
for s in sides:
    part(32140, R, (-11, -3.5, 2*s), s*Z, -s*X)
    block((-10.5, -3.5, 2*s), -X)
    for z in (2, 3):
        black((-10.5, -6.5, z*s))
step("28-32", "Build the opposite white bow. Add four red feet, four axle pins and the short crossbar. Attach the grey corners and two nine-hole rails to close the base. All eight red feet should touch the table.|Bygg den hvite buen med fire røde føtter, fire akselpinner og en kort tverrbjelke. Fest grå hjørner og to nihullsbjelker for å lukke basen. Alle åtte røde føtter skal nå bordet.|Соберите белую дугу из двух балок, четырёх красных опор, четырёх полуосей и поперечины. Замкните основание серыми уголками и двумя балками на девять отверстий. Все восемь красных опор должны касаться стола.|Baue den weißen Bogen mit vier roten Füßen, vier Achsstiften und der kurzen Querstrebe. Schließe den Sockel mit grauen Eckverbindern und zwei Neunerbalken. Alle acht roten Füße müssen aufliegen.", eye=(1,-.8,.4), start=2)
for s in sides:
    part(32009, W, (5, -1.5, 6*s), -s*Z, s*Y)
    for x, z in ((-1, 6), (5, 3)):
        lock((x, -1.5, z*s), U)
    for x, z in ((-3, 6), (5, 2)):
        block((x, -2, z*s), Y)
    part(55615, G, (2, -2.5, 6*s), Z, Y)
    beam(9, (-5, -2.5, 6*s), X, Y, G)
beam(7, (5, -2.5, 0), Z, Y, G)

b.chapter("Turntable|Dreieskive|Поворотная платформа|Drehteller")
step("33-37", "Make a separate deck with an 11-hole beam, two grey connectors and a centre pin with a hole. Keep the centre pin’s transverse hole vertical for the axle shown on PDF page 43. Snap the black and grey turntable halves together. Close the opposite side with the other beam. Fit the four short black pins from the outer face before closing the deck.|Bygg et eget dekke med en 11-hullsbjelke, to grå koblinger og en midtpinne med hull. Hold tverrhullet i midtpinnen loddrett for akselen på PDF-side 43. Klikk dreieskivens deler sammen. Lukk med den andre bjelken. Sett de fire korte svarte pinnene inn fra utsiden før dekket lukkes.|Отдельно соберите настил из балки на 11 отверстий, двух серых соединителей и штифта с отверстием. Оставьте поперечное отверстие центрального штифта вертикальным для оси на странице 43 PDF. Защёлкните половины платформы и поставьте вторую балку. До закрытия платформы вставьте снаружи четыре коротких чёрных штифта.|Baue das Deck separat mit einem Elferbalken, zwei grauen Verbindern und einem Lochstift. Richte das Querloch im mittleren Stift senkrecht für die Achse auf PDF-Seite 43 aus. Raste beide Drehtellerhälften ein. Schließe mit dem zweiten Balken. Setze die vier kurzen schwarzen Stifte vor dem Schließen von außen ein.", eye=top, start=11)
for s in sides:
    beam(11, O+Y+s*X, Z, X, G)
    part(48989, G, O+Y+4*s*Z, U, -Z)
    blue(O+Y+s*Z, X)
    for z in (2, 4):
        black(O+Y-1.5*X+z*s*Z)
part(87082, G, O+Y, -X, Y)
part(99009, G, O, -Z, Y)
part(99010, K, O, -Z, Y)
step("38-42", "Pin on the black bent outriggers in pairs. Bridge each pair of tips with a straight connector and two red axles. Add the outer seven-hole beam. The end joints are inferred. Check both red axle ends sit flush.|Fest svarte vinkelstøtter parvis. Koble spissene med en rett kobling og to røde aksler. Fest den ytre sjuhullsbjelken. Endefestene er anslått. Sjekk at begge røde akselender ligger plant.|Попарно закрепите чёрные изогнутые опоры. Соедините концы прямой муфтой и двумя красными осями. Добавьте внешнюю балку на семь отверстий. Соединения на концах приблизительные. Красные оси не должны выступать.|Setze die schwarzen Winkelstützen paarweise auf. Verbinde die Spitzen mit je einem geraden Verbinder und zwei roten Achsen. Ergänze den äußeren Siebenerbalken. Die Endverbindungen sind geschätzt. Beide roten Achsen sollen bündig abschließen.", eye=back, start=11)
for s in sides:
    for x in (-2, 2):
        part(6629, K, O+Y+x*X+s*Z, Y, -s*X)
    p = O + 3.4*Y + 7.8*s*Z
    part(32034, K, p, Y, Z)
    for x in (-1.5, 1.5):
        axle(2, p+x*X)
    black(O+Y+2.5*X+3*s*Z)
    blue(O+Y+2*X+4*s*Z)
    black(O+Y+2.5*X+6*s*Z)
beam(7, O+Y+3*X, Z, X, G)
step("43-46", "Drop the deck over the vertical shaft. Connect the two grey L supports to the base and use the black socket above the turntable. Check that the ring turns clear of the frame.|Senk dekket over akselen. Koble to grå L-støtter til basen og sett den svarte holderen over dreieskiven. Ringen skal gå fri av rammen.|Опустите настил на вертикальную ось. Соедините две серые опоры с основанием. Поставьте чёрный держатель над платформой. Кольцо должно вращаться, не задевая раму.|Senke das Deck über die senkrechte Achse. Verbinde zwei graue L-Stützen mit dem Sockel. Setze die schwarze Aufnahme über den Drehteller. Der Ring muss sich frei über dem Rahmen drehen.", start=2)
for s in sides:
    part(32526, G, (3, -2.5, 6*s), -s*Z, s*X)
part(32013, K, O+U, X, Z)
blue(O+U)
step("47-51", "Build the top yoke with paired seven-hole beams, T supports and a black stop. Rotate the pointer clear of the switch as on page 51. Leave the two upper holes in each T clear.|Bygg toppen med to sjuhullsbjelker, T-støtter og en svart stopper. Vri pekeren fri av bryteren som på side 51. Hold de to øverste hullene i hver T åpne.|Соберите вилку из двух балок на семь отверстий, Т-опор и чёрного упора. Отведите указатель от кнопки как на странице 51. Оставьте свободными два верхних отверстия каждой Т-образной опоры.|Baue die Gabel aus zwei Siebenerbalken, T-Stützen und einem schwarzen Anschlag. Drehe den Zeiger wie auf Seite 51 vom Taster weg. Halte die beiden oberen Löcher jedes T-Stücks frei.", eye=(1,-1,-.25), start=5)
for s in sides:
    beam(7, O+U+s*X-Z, Z, X, G)
    part(60484, K, O+3*U+2*s*X, -Z, -X)
    black(O+U+1.5*X+s*Z)
    blue(O+U-X+s*Z, -X)
for z in (-4, -2):
    blue(O+U+z*Z, X)
part(87082, G, O+U+2*Z, X, -Z)
part(63869, K, O-3*Z, Z, U)

# The 3:4 slope makes the two end holes of each 32271 line up vertically.
pivot = O + 3*U
incline = (3*U + 4*Z).unit()
down = incline.cross(X)
hub = pivot + 11*incline
gear = hub + 3*U
b.chapter("Lift motor|Løftemotor|Мотор подъёма|Hubmotor")
step("52-54", "Slide the black 10L axle through motor B. Put a 7L axle and a 3L axle through the rear mounting ears. Extend the short one with red sleeves and grey axles. Centre the long axle. Its ends should protrude equally.|Skyv den svarte 10L-akselen gjennom motor B. Før en 7L- og en 3L-aksel gjennom bakfestene. Forleng den korte med røde hylser og grå aksler. Sentrer den lange akselen. Endene skal stikke like langt ut.|Проденьте чёрную ось 10L через мотор B. Поставьте в задние проушины оси 7L и 3L. Удлините короткую красными муфтами и серыми осями. Выровняйте длинную ось. Оба конца должны выступать одинаково.|Schiebe die schwarze 10L-Achse durch Motor B. Setze hinten eine 7L- und eine 3L-Achse ein. Verlängere die kurze mit roten Hülsen und grauen Achsen. Zentriere die lange Achse. Beide Enden stehen gleich weit über.", start=15, eye=back)
lift = turn(Y, Z, 22.5)
part("99550c01", W, hub, X, down)
part("99617c01", R, hub, X, lift)
part(3737, K, hub, X, lift)
axle(7, hub-8*incline)
axle(3, pivot+incline)
part(32184, K, pivot+2*incline, X, incline)
for s in sides:
    wheel(59443, R, pivot+incline+1.5*s*X)
    axle(3, pivot+incline+3*s*X)
step("55-57", "Brace the housing with two nine-hole rails. Pin on the two bent side beams and prepare the red stops for the yoke. Add a dark grey cross block at each end of the coupled axle. Leave both holes at each bend clear until the yoke is in place.|Stiv av huset med to nihullsbjelker. Fest begge vinkelbjelker og røde stoppere. Sett en mørkegrå kobling på hver ende av den skjøtte akselen. Hold to hull i hver bøy åpne til gaffelen er på plass.|Укрепите корпус двумя балками на девять отверстий. Закрепите боковые балки и красные упоры. На концы составной оси наденьте тёмно-серые соединители. Оставьте по два отверстия на сгибах свободными до установки на вилку.|Versteife das Gehäuse mit zwei Neunerbalken. Stecke beide Winkelbalken und die roten Anschläge auf. Setze dunkelgraue Verbinder auf die Enden der verlängerten Achse. Lass je zwei Löcher an den Knicken bis zum Aufsetzen auf die Gabel frei.", start=15)
for s in sides:
    beam(9, pivot+7*incline+2*s*X, incline, X, G)
    blue(pivot+4*incline+2*s*X, -s*X)
    heel = pivot+6*incline+3*s*X
    part(32271, G, heel, down, X)
    for h in (0, 1):
        hole = heel - (6+.6*h)*incline + .8*h*down
        if hypot(*(hole - (pivot+h*Y+3*s*X))) > 1e-6:
            raise ValueError('Yoke pins off centre')
    block(pivot+6*incline+2.5*s*X, s*X)
    part(42003, DARK, pivot+2*incline+4*s*X, X, incline)
step("58-61", "Build the first tall cheek with three black pins and a blue axle pin. Attach the red elbow, slide on the 8-tooth gear and fit the straight black joiner at the top. Point the short leg of the elbow up. The two adjacent pins sit above the hub. Check that the elbow clears the hub on both sides.|Bygg første sidestykke med tre svarte pinner og en blå akselpinne. Fest rød vinkel, skyv på 8-tannshjulet og sett den rette svarte koblingen øverst. Skjulte pinner er anslått. Sjekk at vinkelen går klar av navet på begge sider.|Соберите первую щёку с тремя чёрными штифтами и синей полуосью. Поставьте красный уголок, шестерню на 8 зубьев и прямую чёрную муфту сверху. Скрытые штифты показаны условно. Проверьте зазор между уголком и ступицей с обеих сторон.|Baue die erste Wange mit drei schwarzen Stiften und einem blauen Achsstift. Setze den roten Winkel, das 8er-Ritzel und oben den geraden schwarzen Verbinder auf. Die verdeckten Stifte sind geschätzt. Prüfe beidseitig den Abstand zwischen Winkel und Nabe.", start=15, eye=back)


def cheek(s):
    # The straight leg passes through the motor hub, six holes from the top.
    head = gear + 3*U
    part(32271, G, head+3*s*X, -Z, -X)
    axle(3, head+2*s*X)
    part(32140, R, hub+3*Z+2*s*X+U, U, -X)
    block(head+7.2*Y-1.6*Z+2.5*s*X, s*X)
    for n in (4, 5):
        black(head+n*Y+2.5*s*X)
    black(head+6.6*Y-.8*Z+2.5*s*X)
    part(10928, DARK, hub+4*s*X, lift, X.cross(lift))


cheek(-1)
part(32034, K, hub+3*Z+U, Z, U)
for s in sides:
    axle(2, hub+3*Z+U+1.5*s*X)
step("62-63", "Set the inclined lift on the yoke. Align both slots before pushing the four red pins into the two black T supports. Check the 7L axle is clear of all four red pins.|Sett løftet på gaffelen. Rett inn begge sporene før de fire røde pinnene skyves inn i T-støttene. Sjekk at 7L-akselen går klar av alle fire røde pinner.|Опустите наклонный узел на вилку. Совместите пазы и вдавите четыре красных штифта в Т-опоры. Ось 7L не должна задевать четыре красных штифта.|Setze den schrägen Antrieb auf die Gabel. Richte die Schlitze aus und drücke die vier roten Stifte in die T-Stützen. Die 7L-Achse muss alle vier roten Stifte freilassen.", start=2, eye=back)
for s in sides:
    for h in (0, 1):
        lock(pivot+h*Y+3*s*X, -s*X)

b.chapter("Parallel links|Parallelle stag|Параллельные тяги|Parallellenker")
step("64-66", "Overlap two 13-hole beams by four holes. Fit two black pins and the white brace. Reserve the end hole for the tan pivot. Leave the blue pins accessible.|Legg to 13-hullsbjelker over hverandre med fire hull felles. Monter to svarte pinner og hvit støtte. Spar endehullet til den beige tappen. La de blå pinnene være tilgjengelige.|Наложите две балки на 13 отверстий с перекрытием в четыре отверстия. Поставьте два чёрных штифта и белую распорку. Оставьте крайнее отверстие для бежевого штифта. Не закрывайте синие штифты.|Überlappe zwei 13er-Balken um vier Löcher. Setze zwei schwarze Stifte und die weiße Strebe ein. Halte das Endloch für den beigen Stift frei. Lasse die blauen Stifte zugänglich.", eye=back, start=19)
lower = gear
upper = lower+3*U
part(32009, W, lower-9*Z, U, X)


def link(s, high=False):
    start = upper if high else lower
    beam(13, start+2*s*X-6*Z, Z, X, G)
    length = 11 if high else 13
    beam(length, start+s*X-(21-(length-1)/2)*Z, Z, X, G)
    for z in (11 if high else 9, 12):
        black(start+1.5*s*X-z*Z)


link(-1)
blue(lower-16*Z, X)
blue(lower-11*Z, X)
step("67-69", "Slide both thin black liftarms onto the 10L and 5L axles. Seat their flat faces together as on PDF page 67. Add red elbows and blue pins. Mount the first rail and put the 40-tooth gear above the small pinion. Check a three-hole pitch between the gear centres. Turn gently to test the mesh.|Skyv begge de tynne svarte stagene inn på 10L- og 5L-akslene. Legg de flate sidene mot hverandre som på PDF-side 67. Monter røde vinkler og blå pinner. Fest første skinne og sett 40-tannshjulet over det lille hjulet. Sjekk tre hullavstander mellom akslene. Drei forsiktig for å prøve inngrepet.|Наденьте обе тонкие чёрные планки на оси 10L и 5L. Сложите их плоскими сторонами, как на странице 67 PDF. Добавьте красные уголки и синие штифты. Установите первую тягу и шестерню на 40 зубьев над малой. Между центрами шестерён должно быть три шага. Осторожно проверьте зацепление.|Schiebe beide dünnen schwarzen Laschen auf die 10L- und 5L-Achsen. Lege ihre flachen Seiten wie auf PDF-Seite 67 aneinander. Ergänze rote Winkel und blaue Stifte. Setze den ersten Holm und das 40er-Rad über das Ritzel. Prüfe drei Lochabstände zwischen den Radmitten. Drehe vorsichtig, um den Eingriff zu prüfen.", eye=back, start=15)
axle(10, gear)
axle(5, lower-3*Z)
for s in sides:
    part(32449, K, gear+.25*s*X-1.5*Z, Y, -X)
    part(32140, R, lower+s*X-3*Z, Y, -X)
    blue(lower+s*X-(1 if s<0 else 2)*Z, s*X)
    black(lower+1.5*s*X-(2 if s<0 else 1)*Z)
wheel(3649, G, gear-4*X)
step("70-72", "Make the upper link from 13- and 11-hole rails. Leave the tip open. Add the short black liftarm and joiner. The two pivot holes at the tip should be three pitches apart.|Lag øvre stag av bjelker med 13 og 11 hull. La endehullet stå åpent. Monter den korte svarte armen og koblingen. De to dreiehullene i spissen skal ha en avstand på tre hull.|Соберите верхнюю тягу из балок на 13 и 11 отверстий. Оставьте крайнее отверстие свободным. Установите чёрную планку и муфту. Между шарнирами на конце должно быть три шага.|Baue den oberen Lenker aus einem 13er- und einem 11er-Balken. Lass das Endloch frei. Setze die kurze schwarze Lasche und den Verbinder ein. Zwischen den beiden Gelenklöchern an der Spitze liegen drei Lochabstände.", eye=back, start=15)
link(-1, True)
part(60483, K, upper-14*Z, Y, -X)
axle(3, upper-14*Z)
blue(upper-13*Z, X)
part(32034, K, gear+3*U, Y, -Z)

def finger(s):
    d = 2 - 1/sqrt(2)
    gap = hypot(d, 1)
    projection = (3-gap*gap)/(2*gap)
    return projection*(d*s*X+U).unit() + sqrt(1-projection**2)*(s*X+d*Y).unit()


b.chapter("Gripper|Klo|Захват|Greifer")
# The centre of the driven 24-tooth pair sits eight pitches below the lower link.
jaw = lower - 23*Z + 8*Y
step("73-78", "Start the gripper separately. Place a black cross block and two grey sleeves on a 5L shaft. Add the nine-hole upright, triangle and two yellow half bushes. Install the first 24-tooth wheel and tan bevel gear. Leave holes 1 and 4 from the top free for the pivots.|Bygg kloen separat. Sett en svart kobling og to grå hylser på en 5L-aksel. Monter nihullsstolpen, trekanten og to gule halvbøssinger. Sett på 24-tannshjulet og det beige vinkelhjulet. Hold hull 1 og 4 fra toppen åpne for leddene.|Отдельно соберите захват. Поставьте на ось 5L чёрный соединитель и две серые втулки. Добавьте стойку на девять отверстий, треугольник и две жёлтые полувтулки. Установите колесо на 24 зуба и бежевую коническую шестерню. Оставьте первое и четвёртое отверстия сверху для шарниров.|Baue den Greifer separat. Setze einen schwarzen Querverbinder und zwei graue Hülsen auf die 5L-Achse. Füge Neunerstütze, Dreieck und zwei gelbe Halbbuchsen hinzu. Setze das 24er-Rad und das beige Kegelrad auf. Halte Loch 1 und 4 von oben für die Gelenke frei.", start=22, eye=back)
axle(5, jaw+5*U+2*Z)
for s in sides:
    part(32184, K, jaw+4*U+2*Z+s*2*X, X, U)
    part(6536, G, jaw+3*U+2*Z+s*X)
beam(9, jaw+7*U+2*Z, Y, X, G)
for s in sides:
    black(jaw+2*U+1.5*Z+s*X, Z)
part(99773, G, jaw+2*U+1.25*Z, -X, Z)
for s in sides:
    axle(3, jaw+2*U+2*s*X, Z)
    wheel("32123a", YELLOW, jaw+2*U+2*s*X+.75*Z, Z)
diagonal = (X+Y).unit()
part(32073, G, jaw, Z, diagonal)
part("3648b", DARK, jaw+2*Z, (X+Y).unit(), (Y-X).unit())
# The back of 6589 is 3 LDU behind its datum. Seat it on the triangle.
part(6589, TAN, jaw+.85*Z, diagonal, diagonal.cross(Z))
step("79-81", "Fit the green beam to motor A with black pins. Insert a 3L axle and bevel pinion. Build a five-hole cheek with two blocks and four blue pins on each side. Use the bottom axle hole of each dark block for the short pin. The socket should face up.|Fest grønn bjelke til motor A med svarte pinner. Sett inn 3L-aksel og vinkelhjul. Lag en side av en femhullsbjelke, to koblinger og fire blå pinner på hver side. Sett den korte pinnen i nederste akselhull på hver mørke kloss. Kontakten skal vende opp.|Чёрными штифтами закрепите зелёную балку на моторе A. Вставьте ось 3L и коническую шестерню. С каждой стороны поставьте балку на пять отверстий, два соединителя и четыре синих штифта. Вставьте короткий штифт в нижнее осевое отверстие каждого тёмного блока. Разъём должен смотреть вверх.|Befestige den grünen Balken mit schwarzen Stiften an Motor A. Setze eine 3L-Achse mit Kegelritzel ein. Baue jede Wange aus einem Fünferbalken, zwei Verbindern und vier blauen Stiften. Stecke den kurzen Stift in das untere Achsloch jedes dunklen Blocks. Die Buchse zeigt nach oben.", eye=side, start=23)
part(99455, W, jaw+2.5*U, X, Z)
beam(3, jaw+2*U, X, Y, 2)
for s in sides:
    black(jaw+2.5*U+s*X, Y)
axle(3, jaw+2*U, Y)
wheel(32270, K, jaw+U, Y)
for s in sides:
    beam(5, jaw+3*U+2*s*X, Y, Z, G)
    for j in (-1, 1):
        part(42003, DARK, jaw+4*U+2*s*X+j*Z, X, U)
        blue(jaw+(4.5+.5*j)*U+2*s*X, s*Z)
        block(jaw+3*U+1.5*s*X+j*Z, s*X)
step("82-87", "Seat the motor on the upright. Slide the second cross axle through the brackets. Add the second triangle, remaining yellow bushes, two 5L shafts with bushes and the second 24-tooth wheel. Seat the flat back of the tan bevel against the first triangle. Confirm free mesh before adding fingers.|Fest motoren på stolpen. Skyv tverrakselen gjennom festene. Monter neste trekant, gule bøssinger, to 5L-aksler med bøssinger og det andre 24-tannshjulet. Legg den flate baksiden av det beige tannhjulet mot den første trekanten. Sjekk inngrepet før fingrene monteres.|Закрепите мотор на стойке. Проденьте вторую поперечную ось. Добавьте треугольник, жёлтые втулки, две оси 5L со втулками и вторую шестерню на 24 зуба. Прижмите плоскую сторону бежевой шестерни к первому треугольнику. До установки пальцев проверьте зацепление.|Setze den Motor an die Stütze. Schiebe die zweite Querachse durch die Halter. Ergänze das zweite Dreieck, gelbe Buchsen, zwei 5L-Achsen mit Buchsen und das zweite 24er-Rad. Lege die flache Rückseite des beigen Kegelrads an das erste Dreieck. Prüfe den freien Lauf vor der Fingermontage.", start=22)
axle(5, jaw+3*U+2*Z)
part(99773, G, jaw+2*U-1.25*Z, -X, Z)
for s in sides:
    wheel("32123a", YELLOW, jaw+2*U+2*s*X-.75*Z, Z)
    # Both white fingers are keyed to their common outer shaft.
    direction = finger(s)
    part(32073, G, jaw+U+2*s*X, Z, direction)
    for j in (-1, 1):
        part(3713, G, jaw+U+2*s*X+j*Z, direction, Z.cross(direction))
part("3648b", DARK, jaw-2*Z, (X+Y).unit(), (Y-X).unit())
step("88-93", "Build the four white fingers as opposing pairs on the outer shafts. Put the four red beams between the wheel and finger pins. For the open pose, align the two crank pins on each wheel horizontally. Use the hole beside each finger pivot and check equal tip gaps.|Monter de fire hvite fingrene parvis mot hverandre på de ytre akslene. Fest fire røde bjelker mellom hjul og fingre. I åpen stilling skal de to veivpinnene på hvert hjul stå vannrett ved siden av hverandre. Bruk hullet ved siden av hvert fingerledd og sjekk at åpningene er like.|Установите четыре белых пальца попарно навстречу друг другу на внешних осях. Закрепите красные балки между колёсами и пальцами. Для раскрытого захвата поставьте оба штифта на каждом колесе на одной высоте. Используйте соседние с шарнирами отверстия и проверьте равенство зазоров.|Montiere die vier weißen Finger paarweise gegenüber auf den äußeren Achsen. Befestige die vier roten Balken zwischen Rad und Finger. Richte für die offene Stellung die beiden Kurbelstifte an jedem Rad waagerecht aus. Nutze das Loch neben jedem Fingergelenk und prüfe gleiche Öffnungen.", start=22, eye=(.56,-.26,-1))
for s in sides:
    # A pin one hole from the finger pivot drives a two-pitch link.
    # Rotate the 24T gear by 45 degrees so opposing crank holes lie on X.
    tangent = finger(s)
    across = tangent.cross(s*Z)
    for j in (-1, 1):
        centre = jaw+U+2*s*X+j*2*Z
        part(32348, W, centre, -across, s*Z)
        crank = jaw + j*2*Z + (s/sqrt(2))*X
        end = centre + tangent
        if abs(hypot(*(end-crank))-2) > 1e-6:
            raise ValueError("Red linkage did not close")
        for p in (crank, end):
            pin(p+.5*j*Z, j*Z, 3673, G)
        beam(3, (crank+end)*.5+j*Z, (end-crank).unit(), Z, R)
step("94-95", "Fit the gripper to the two tan pivots. Bring the 50 cm lead over the arm to A. Leave slack at the shoulder. Insert the pins from the first pair of rails towards the upright.|Fest kloen på de to beige tappene. Før 50 cm kabel over armen til A. La det være slakk ved skulderen. Før pinnene fra det første skinneparet inn mot stolpen.|Установите захват на два бежевых шарнира. Проведите кабель 50 см поверх стрелы к A с запасом у плеча. Вставьте штифты со стороны первой пары тяг в стойку.|Befestige den Greifer an beiden beigen Stiften. Führe das 50-cm-Kabel über den Arm zu A. Lasse an der Schulter Spiel. Schiebe die Stifte vom ersten Holmpaar zur Stütze.", start=15)
for start in (lower, upper):
    pin(start-21*Z, X, 32556, TAN)
b.chapter("Closing the arm|Lukk armen|Замыкание стрелы|Arm schließen")
step("96-100", "Fit the other lower rail. Build the second upper link with its grey double connector. Face the red lens towards the gripper. Keep the socket clear by the gear.|Fest den andre nedre skinnen. Bygg det andre øvre staget med grå dobbeltkobling. Vend den røde linsen mot kloa. Hold kontakten ved tannhjulet fri.|Установите вторую нижнюю тягу. Соберите вторую верхнюю тягу с серым двойным соединителем. Направьте красное окошко к захвату. Оставьте разъём у шестерни свободным.|Montiere den zweiten unteren Holm. Baue den oberen Lenker mit grauem Doppelverbinder. Richte die rote Linse zum Greifer. Halte die Buchse am Zahnrad frei.", start=15)
link(1)
link(1, True)
part(48989, G, upper+X-4*Z, Y, Z)
part(95650, W, upper-4*Z, X, Y)
step("101-104", "Close the upper linkage on both pivots. Mirror the bent cheek, red elbow and 8-tooth pinion. Press the second 40-tooth gear onto the long axle. Check the two large wheels have the same tooth alignment.|Lukk øvre stag på begge tappene. Speilvend vinkelbjelken, rød vinkel og 8-tannshjulet. Skyv det andre 40-tannshjulet på langakselen. Sjekk at tennene på de to store hjulene står likt.|Закройте верхнюю тягу на шарнирах. Зеркально поставьте боковину, красный уголок и шестерню на 8 зубьев. Насадите второе колесо на 40 зубьев на длинную ось. Зубья обоих больших колёс должны быть выставлены одинаково.|Schließe den oberen Lenker an den Gelenken. Spiegle Wange, roten Winkel und 8er-Ritzel. Drücke das zweite 40er-Rad auf die lange Achse. Richte die Zähne beider großen Räder gleich aus.", start=15, eye=(1,-.35,.63))
cheek(1)
wheel(3649, G, gear+4*X)
step("105-109", "Run a 35 cm lead to B. Pin the two black fairings to the sides. Run the other 35 cm lead from the colour sensor to input 3. Leave the turntable free. Place both loads beside the arm. Use the two holes nearest the broad end of each three-hole row. Check both panels and all leads clear the arm as it moves.|Før en 35 cm kabel til B. Fest de to svarte sidepanelene. Koble fargesensoren til inngang 3 med den andre 35 cm kabelen. Hold dreieskiven fri. Sett lastene ved armen. Velg de to hullene nærmest den brede enden i hver rad med tre hull. Pass på at armbevegelsen går klar av dekslene og kablene.|Подведите кабель 35 см к B. Закрепите две чёрные панели. Вторым кабелем 35 см соедините датчик цвета со входом 3. Освободите платформу. Поставьте грузы рядом. В каждом ряду из трёх отверстий используйте два ближайших к широкому краю. Проверьте, не задевает ли стрела панели и провода при движении.|Führe ein 35-cm-Kabel zu B. Stecke beide schwarzen Seitenverkleidungen auf. Verbinde den Farbsensor mit dem zweiten 35-cm-Kabel an Eingang 3. Halte den Drehteller frei. Stelle die Lasten daneben. Nimm in jeder Dreierreihe die beiden Löcher am breiten Ende. Prüfe, ob der Arm an beiden Blenden und allen Kabeln vorbeikommt.", eye=(-1,-.49,-.7))
for s in sides:
    part(64392 if s==1 else 64682, K, pivot+4*s*X-down, X, down)
    for i in (2, 3):
        black(pivot+4*s*X+i*incline-.5*down, down)
b.finish()
