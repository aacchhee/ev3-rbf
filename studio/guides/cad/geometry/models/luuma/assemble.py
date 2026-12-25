"""Independent static reconstruction in stud coordinates. Run with Python 3.11+."""
from pathlib import Path
from math import cos, sin, radians
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from assembly import part, basis, tilt

# Coordinates are studs right, up, away from viewer. Uppercase axes reverse LDraw.
rows, notes = [], []
sides = (-1, 1)
beam_ids = {3: 32523, 5: 32316, 7: 32524, 9: 40490, 11: 32525, 13: 41239, 15: 32278}
axle_ids = {2: 32062, 3: 4519, 4: 87083, 5: 32073, 6: 3706, 7: 44294, 8: 55013, 9: 60485}
pin_color = {2780: 0, 3673: 71, 6558: 1, 43093: 1, 32054: 4, 32556: 19, 87082: 71, 3749: 19}
rx = {"x": "xyz", "X": "XyZ", "y": "yxZ", "Y": "Yxz", "z": "zYx", "Z": "Zyx"}
rz = {"x": "Zyx", "X": "zyX", "y": "xZy", "Y": "xzY", "z": "xyz", "Z": "XyZ"}


def place(pid, color, x, h, z, axes="xyz"):
    # The moving deck uses the half-stud centres of the two base frames.
    if len(notes) in (6,7,8,9,13,14,15):
        x += .5
    part(rows, pid, color, 20*x, -20*h, 20*z, axes)


def beam(n, x, h, z, axes="yzx", color=0):
    place(beam_ids[n], color, x, h, z, axes)


def pin(x, h, z, axis="x", pid=2780):
    place(pid, pin_color[pid], x, h, z, rx[axis])


def axle(n, x, h, z, axis="x"):
    place(axle_ids[n], {2: 4, 4: 72, 6: 0, 8: 72}.get(n, 71), x, h, z, rx[axis])


def bush(x, h, z, axis="x", half=False):
    place("4265c" if half else 3713, 14 if half else 4, x, h, z, rz[axis])


def wheel(x, h, z, sign):
    for pid in (56145, 44309):
        place(pid, 0, x, h, z, rz["X" if sign > 0 else "x"])


def stage(pages, text, eye=(.58,-.55,1), first=1):
    if notes:
        rows.append("0 STEP")
    captions = dict(zip(("en","nb","ru","de"), text.strip().splitlines(), strict=True))
    rows.append("0 // " + captions["en"])
    pdf, page = pages.split(" ")
    url = "https://bricksafe.com/files/JKBrickworks/instructions/" + pdf + ".pdf#page=" + page.split("–")[0]
    notes.append(dict(**captions, eye=eye, first=first, source=f"[{pages}]({url})"))


def save(name, url, front):
    notes[-1]["front"] = front
    header = [f"0 {name}", "0 Name: model.ldr", "0 Author: Brick Studio",
              "0 Design by Jason Allemann, JK Brickworks. Independent study. See AUDIT.md.", "0 " + url]
    (HERE / "model.ldr").write_bytes(("\n".join(header + rows) + "\n").encode())
    (HERE / "stages.json").write_bytes((json.dumps(notes, ensure_ascii=False, indent=2) + "\n").encode())


# h=0 is the wheel axis. The EV3 display faces -Z.
front = (.62,-.42,-1)
back = (.68,-.45,1)
below = (-.55,1,-.74)


def core(pages,text,eye=front,first=1):
    stage("5981luuma " + pages,text,eye,first)


def case(pages,text,eye=front,first=1):
    stage("5982luumaFrame " + pages,text,eye,first)


core("12", """
Put two grey 5 × 7 frames end to end on the table. Join the narrow edges through holes 2 and 4 with black pins. Fit a cross block at the left and two grey pin eyes at the right. The long sides should line up.
Legg to grå 5 × 7-rammer etter hverandre. Fest kortsidene i hull 2 og 4 med svarte pinner. Sett en kryssblokk til venstre og to grå pinneøyne til høyre. Langsidene skal flukte.
Положите две серые рамы 5 × 7 в ряд. Соедините узкие стороны чёрными штифтами в отверстиях 2 и 4. Слева поставьте крестовой блок, справа две серые проушины. Проверьте прямолинейность сторон.
Lege zwei graue 5 × 7-Rahmen hintereinander. Verbinde die schmalen Seiten an Loch 2 und 4 mit schwarzen Stiften. Links sitzt ein Kreuzblock, rechts zwei graue Stiftösen. Prüfe die Flucht der Längsseiten.
""", (.55,-1.3,-1))
for s in sides:
    place(64179, 71, 3.5*s, 0, 0, "Zyx")
    pin(0,0,s)
    place(87082,71,7.5,0,s)
place(48989,71,-7.5,0,0,"yzx")

core("13–15", """
Centre the two 15L rails along the long edges. Join each with four pins. Use two blue 3L pins at the front left through the frame. Let them project one pitch inside for the uprights in step 6.
Sentrer begge 15L langs langsidene og fest hver med fire pinner. Bruk to blå 3L foran til venstre gjennom rammen. La dem stikke ett hull inn for stolpene i trinn 6.
Выровняйте две балки 15L по длинным сторонам и закрепите каждую четырьмя штифтами. Спереди слева пропустите два синих 3L сквозь раму. Выпустите их на шаг внутрь для стоек шага 6.
Zentriere beide 15L an den Längsseiten und befestige jede mit vier Stiften. Stecke vorne links zwei blaue 3L durch den Rahmen. Lass sie für die Stützen in Schritt 6 eine Noppe nach innen ragen.
""", back)
for s in sides:
    beam(15,.5,0,3*s)
    for x in (-5.5,-1.5,1.5,5.5):
        if s<0 and x<0:
            pin(x,0,-2,"z",6558)
        else:
            pin(x,0,2.5*s,"z")

core("9–11", """
Fit tyres to all four rims with the spokes out. Slide a yellow half bush then a red bush onto each 6L from the inside. Follow with the hub and another half bush. Leave two pitches of shaft inboard and one outboard.
Sett dekk på alle fire felger med eikene ut. Skyv en gul halv bøssing og en rød bøssing på hver 6L innenfra, så navet og en gul halv bøssing. La to lengder stå fri inne og én ute.
Наденьте шины, спицы наружу. На каждую ось 6L изнутри поставьте жёлтую полувтулку, красную втулку, ступицу и ещё полувтулку. Оставьте два шага оси внутри и один снаружи.
Setze die Reifen mit den Speichen nach außen auf. Schiebe von innen eine gelbe Halbbuchse und eine rote Buchse auf jede 6L, dann die Nabe und eine weitere Halbbuchse. Lass innen zwei Noppen und außen eine frei.
""", (.9,-1,-.7),3)
for s in sides:
    for z in (-6,6):
        wheel(11.5*s,0,z,s)
        axle(6,11*s,0,z)
        bush(10.25*s,0,z,half=True)
        bush(11*s,0,z)
        bush(12.75*s,0,z,half=True)

core("10–11", """
Fit the grey connectors in holes 6 and 10 of the inner 15L. Stack the 5L and 3L across their ends. Pass the wheel axles through holes 2 and 14 in both 15L rails. Tie the outer rail to the stack with two blue 3L pins and a black centre pin.
Sett grå koblinger i hull 6 og 10 i indre 15L. Legg 5L og 3L over endene. Før hjulakslene gjennom hull 2 og 14 i begge 15L. Fest ytre bjelke med to blå 3L og én svart pinne i midten.
Вставьте серые соединители в отверстия 6 и 10 внутренней балки 15L. Наберите на них 5L и 3L. Пропустите оси через отверстия 2 и 14 обеих балок 15L. Скрепите наружную балку двумя синими 3L и чёрным штифтом посередине.
Stecke graue Verbinder in Loch 6 und 10 der inneren 15L. Setze die 5L und 3L darüber. Führe die Radachsen durch Loch 2 und 14 beider 15L. Befestige die äußere Schiene mit zwei blauen 3L und einem schwarzen Mittelstift.
""", (.55,-1,-1),3)
for s in sides:
    beam(15,9.5*s,0,0,"Yxz")
    beam(15,13.5*s,0,0,"Yxz")
    beam(5,11.5*s,0,0,"Yxz")
    beam(3,12.5*s,0,0,"Yxz")
    for z in (-2,2):
        place(87082,71,10.5*s,0,z,"xZy")
    for z in (-1,1):
        pin(12.5*s,0,z,"x",6558)
    pin(13*s,0,0)

core("17–23", """
Pin the ends of each 7L to holes 5 and 11 of an inner rail, then press the middle onto the grey frame pins. Insert the rear right shaft one pitch into D. Pin both T supports to the motor, feet down. Pin the inner foot to the rear rail. Check all wheels turn.
Fest endene på hver 7L i hull 5 og 11 i indre bjelke. Trykk midten på rammepinnene. Før høyre bakaksel ett hull inn i D. Fest begge T-støttene til motoren med foten ned, så indre fot til bakbjelken. Sjekk at alle hjul går rundt.
Прикрепите концы каждой 7L к отверстиям 5 и 11 внутренней балки и наденьте середину на штифты рамы. Введите правую заднюю ось на шаг в D. Закрепите обе Т-опоры на моторе ножками вниз, внутреннюю ножку на задней балке. Проверьте вращение колёс.
Befestige die Enden jeder 7L an Loch 5 und 11 der Innenschiene. Drücke die Mitte auf die Rahmenstifte. Stecke die rechte Hinterachse eine Noppe in D. Befestige beide T-Stützen mit dem Fuß unten am Motor und den inneren Fuß an der hinteren Schiene. Prüfe alle Räder.
""",back)
place(99455,15,9,0,6,"ZYX")
for s in sides:
    beam(7,8.5*s,0,0,"Yxz")
    for z in (-3,3):
        pin(9*s,0,z)
place(60484,0,6.5,0,4,"xzY")
place(60484,0,6.5,0,8,"xzY")
for x in (5.5,7.5):
    pin(x,2,4.5,"z")
    pin(x,2,7.5,"z")
pin(6.5,0,3.5,"z")

core("13–16", """
For this alternate arm support, stand the two 9L uprights on the projecting blue pins, four pitches apart. Span their third and fifth holes with 5L ties. Leave the upper left hole for the long pin in step 7.
Sett de to 9L-stolpene på de utstikkende blå pinnene med fire hulls avstand. I denne varianten binder to 5L sammen tredje og femte hull. La øvre venstre hull stå åpent til trinn 7.
Для этого варианта опоры наденьте две стойки 9L на выступающие синие штифты на расстоянии четырёх шагов. Соедините третьи и пятые отверстия балками 5L. Слева вверху оставьте отверстие под длинный штифт шага 7.
Setze für diese Armvariante zwei 9L im Abstand von vier Noppen auf die blauen Stifte. Verbinde das dritte und fünfte Loch mit je einer 5L. Lass das Loch links oben für den langen Stift in Schritt 7 frei.
""")
for x in (-6,-2):
    beam(9,x,4,-1,"Xzy")
for h in (2,4):
    beam(5,-4,h,-2)
    pin(-2,h,-1.5,"z")
pin(-6,2,-1.5,"z")

core("16–19", """
Fasten the two 7L braces behind the left upright. Put the tan axle pin into its top hole with the cross end in the short L, toe up. Join the next hole left to one end of the 5L rod. Put the smooth 3L pin through its other end and the centre of the upright 3L spacer.
Fest to 7L bak venstre stolpe. Sett den beige akselpinnen øverst med kryssenden i den korte L-en, tå opp. Fest neste hull til venstre til enden av 5L-stangen. Før glatt 3L gjennom motsatt ende og midten av det stående 3L-mellomstykket.
Прикрепите две распорки 7L за левой стойкой. В верхнее отверстие вставьте бежевый штифт крестовым концом в короткий уголок, выступом вверх. Свяжите соседнее отверстие слева с концом тяги 5L. Гладкий 3L пройдёт через другой конец и середину вертикальной 3L.
Setze zwei 7L hinter die linke Stütze. Stecke den beigen Achsstift oben mit dem Kreuzende in den kurzen Winkel, Spitze nach oben. Verbinde das nächste Loch links mit der 5L-Stange. Führe den glatten 3L durch das andere Ende und die Mitte der senkrechten 3L.
""",back)
# One-stud input and follower cranks with a four-pitch connecting rod.
place(32140,0,-6,8,0,"YzX")
pin(-6,8,-.5,"z",3749)
beam(5,-5,8,1)
pin(-7,8,.5,"z",3673)
beam(3,-3,8,2,"Xzy")
pin(-3,8,2,"z",32556)
for h in (4,6):
    beam(7,-6,h,0)
    pin(-9,h,.5,"z")
pin(-6,4,-1,"z",6558)
pin(-6,6,-.5,"z")

core("17–19", """
Fit the large L to the left ends of the braces. Place C behind it with the socket left. Bridge the rear mounting holes with a 9L and the front holes with a 3L. Insert the rod pin into the red hub one pitch left of centre. Turn by hand until the short L rises.
Fest stor L til venstre på avstiverne. Plasser C bak med kontakten mot venstre. Koble bakre festehull med 9L og fremre med 3L. Sett stangpinnen i rødt nav ett hull til venstre for sentrum. Drei for hånd til kort L løftes.
Установите большой уголок на левые концы распорок. Разместите за ним C разъёмом влево. Свяжите задние отверстия балкой 9L, передние балкой 3L. Вставьте штифт тяги в красную ступицу на шаг левее центра. Вручную поднимите короткий уголок поворотом ступицы.
Befestige den großen Winkel links an den Streben. Setze C mit der Buchse nach links dahinter. Verbinde die hinteren Löcher mit der 9L und die vorderen mit der 3L. Stecke den Stangenstift ein Loch links der Nabenmitte ein. Drehe von Hand, bis der kurze Winkel steigt.
""",back)
place(95658,15,-2,8,4,"zYx")
place(32526,0,-9,4,1,"XZY")
beam(3,-10,8,2)
for x in (-11,-9):
    pin(x,8,2,"z",6558)
    pin(x,8,5.5,"z")
beam(9,-7,8,6)

core("20–23", """
Set B lower with the socket right. Pin the 3L spacer and inverted T to the upper lugs. Join the T to C’s rear beam with a 13L. Fit the L and 5L to the right lugs. Let both blue pins project forward for step 10.
Plasser B lavere med kontakten mot høyre. Fest 3L og omvendt T på øvre ører. Koble T til bakbjelken på C med en 13L. Fest L og 5L til høyre ører. La begge blå pinner stikke fram til trinn 10.
Установите B ниже, разъёмом вправо. Прикрепите 3L и перевёрнутую Т-деталь к верхним ушкам. Свяжите её с задней балкой C через 13L. К правым ушкам прикрепите уголок и 5L. Два синих штифта выпустите вперёд для шага 10.
Setze B tiefer, Buchse nach rechts. Befestige 3L und umgedrehtes T an den oberen Laschen. Verbinde das T über eine 13L mit dem hinteren Träger von C. Setze Winkel und 5L an die rechten Laschen. Lass beide blauen Stifte für Schritt 10 vorn überstehen.
""",back)
place(95658,15,1,4,4,"zyX")
beam(13,0,8,7)
for x in (-5,-3):
    pin(x,8,6.5,"z")
for x in (3,5):
    pin(x,7,5,"z",6558)
place(32526,0,8,4,2,"yzx")
place(60484,0,4,9,6,"Xzy")
beam(3,4,7,5)
pin(4,8,6.5,"z")
for x in (8,10):
    pin(x,4,2,"z",6558)
    pin(x,4,5.5,"z")
beam(5,9,4,6)
pin(12,2,2.5,"z")


core("24–30", """
Press the bent stay onto the two blue pins. Key the red blocks into holes 6 and 10 of the outer right rail with blue axle pins. Bridge them to the 3L and 5L ties. Stand the rear 7L upright. Lay the other 7L flat over the two grey connector eyes.
Trykk vinkelstøtten på de blå pinnene. Fest de røde klossene i hull 6 og 10 i ytre høyre bjelke med blå akselpinner. Koble til 3L og 5L. Reis bakre 7L og legg den andre flatt over de to grå koblingene.
Наденьте гнутую балку на синие штифты. Прикрепите красные блоки синими полуосями к отверстиям 6 и 10 правой наружной балки. Свяжите их с 3L и 5L. Заднюю 7L поставьте вертикально, другую положите на два серых соединителя.
Drücke die Winkelstrebe auf die blauen Stifte. Setze rote Blöcke mit blauen Achsstiften in Loch 6 und 10 der rechten Außenschiene. Verbinde sie mit 3L und 5L. Stelle die hintere 7L aufrecht. Lege die zweite 7L flach über die beiden grauen Verbinder.
""")
place(32009,0,14.5,4,1,"yzx")
beam(7,13.5,4,2,"Xzy")
for z in (-2,2):
    place(42003,4,14.5,1,z,"XYz")
    pin(14,0,z,"x",43093)
    beam(5,12.5,2,1.5*z)
    beam(3,13.5,1,1.5*z)
    for h in (1,2):
        if z>0:
            pin(14.5,h,2,"z",6558)
            pin(13.5,h,2.5,"z")
        else:
            pin(14.5,h,-2.5,"z")
for x in (10.5,11.5):
    place(87082,71,x,2,-2,"yzx")
    pin(x,2,-2.5,"z")
beam(3,11.5,1,-2,"Zyx")
beam(7,8.5,3,-2,"Zyx")

core("28–31", """
Hang the colour sensor below the shelf with vertical pins two pitches apart. The lens faces left, level with the red flag. Pin the IR sensor to the upright with its eyes toward the roof. Check the two sight lines separately.
Heng fargesensoren under hyllen med loddrette pinner to hull fra hverandre. Linsen vender til venstre i høyde med det røde flagget. Fest IR til stolpen med øynene opp. Sjekk begge siktlinjene hver for seg.
Подвесьте датчик цвета под полкой на двух вертикальных штифтах через два шага. Линза смотрит влево на уровне красного флажка. Закрепите ИК-датчик на стойке глазами вверх. Проверьте оба направления отдельно.
Hänge den Farbsensor mit zwei senkrechten Stiften im Abstand von zwei Noppen unter den Träger. Die Linse zeigt nach links auf Höhe der roten Fahne. Setze den IR-Sensor mit den Augen nach oben an die Stütze. Prüfe beide Sichtlinien einzeln.
""")
place(95650,15,8.5,2,-2,"YZx")
place(95654,15,13.5,5,0,"ZXy")
for x in (7.5,9.5):
    pin(x,2.5,-2,"Y")
for h in (4,6):
    pin(13.5,h,1.5,"z")

core("31–32", """
Pin the flat 5 × 11 frame in front for the EV3. Place the 3L spacer against the right upright. Pivot the 13L above the 9L with smooth pins through the spacer. The two free right ends must stay two pitches apart.
Fest den flate rammen 5 × 11 foran for EV3. Legg 3L mot høyre stolpe. Heng 13L over 9L på glatte pinner gjennom mellomstykket. Hold to hulls avstand mellom de frie endene til høyre.
Спереди закрепите плоскую раму 5 × 11 для EV3. Приложите 3L к правой стойке. Подвесьте 13L над 9L на гладких штифтах через 3L. Расстояние между свободными правыми концами должно составлять два шага.
Stecke den flachen Rahmen 5 × 11 vorn für den EV3 an. Lege die 3L an die rechte Stütze. Lagere die 13L über der 9L mit glatten Stiften durch die 3L. Halte zwei Noppen Abstand zwischen den freien rechten Enden.
""",(.4,-1,-1))
place(64178,71,.5,0,-6,"Zyx")
for x in (-3.5,4.5):
    pin(x,0,-3.5,"z")
beam(13,-5.5,8,-3)
beam(9,-3.5,6,-3)
beam(3,-1.5,7,-2,"Xzy")
for h in (6,8):
    pin(-1.5,h,-2,"z",32556)

core("4–5", """
Build the toggle with a red 2L axle between each pair of sleeves. Point the lower elbow right. Slide the tan pivot through the lower straight sleeve, then the grey wheel. Keep one pitch free for the bearing.
Bygg spaken med én rød 2L-aksel mellom hvert par hylser. Vend nedre vinkel mot høyre. Sett beige pinne gjennom nedre rette hylse og deretter det grå hjulet. La ett hull stå fritt for lageret.
Соедините каждую пару красных муфт осью 2L. Нижнее колено направьте вправо. Проденьте бежевый штифт через нижнюю прямую муфту и серое колёсико. Оставьте один шаг для опоры.
Verbinde je zwei rote Hülsen mit einer 2L-Achse. Richte den unteren Winkel nach rechts. Stecke den beigen Stift durch die untere gerade Hülse und das graue Rad. Lass eine Noppe für die Lagerung frei.
""", front,13)
# The elbow faces the colour lens, eight degrees toward the far stop.
theta = radians(8)
def toggle(pid,col,h,orient):
    a=cos(theta)
    b=sin(theta)
    old=basis(orient)
    mat=(*(a*x-b*y for x,y in zip(old[:3],old[3:6])),
         *(b*x+a*y for x,y in zip(old[:3],old[3:6])),*old[6:])
    place(pid,col,3+h*b,5+h*a,0,mat)


for h in (0,3):
    toggle(32034,4,h,"zxy")
toggle(32013,4,6,"ZxY")
toggle(32014,4,-3,"ZXy")
for h in (1.5,4.5):
    toggle(32062,4,h,"Yxz")
toggle(32062,4,-1.5,"Yxz")
place(42610,71,3,5,1)
pin(3,5,0,"z",32556)


core("6–8", """
Seat the pivot in the middle hole of the lower 5L. Fit one short L at each end using blue axle pins, toes out. Tie the tops with the second 5L. Pin the large L behind them with its short arm down on the left. Check the wheel turns.
Sett dreiepinnen i midten av nedre 5L. Fest korte L-er i endene med blå akselpinner, tærne ut. Koble toppene med den andre 5L. Sett stor L bak med kort arm ned til venstre. Sjekk hjulet.
Вставьте ось в центр нижней балки 5L. Синими полуосями прикрепите к концам малые уголки выступами наружу. Свяжите их сверху второй 5L. Сзади установите большой уголок коротким плечом вниз слева. Проверьте вращение колёсика.
Stecke den Drehstift ins mittlere Loch der unteren 5L. Setze die kurzen Winkel mit blauen Achsstiften an beide Enden, Spitzen nach außen. Verbinde sie oben mit der zweiten 5L. Befestige den großen Winkel hinten, kurzer Arm links unten. Prüfe das Rad.
""",(.6,-.65,-1),13)
beam(5,3,5,-1)
beam(5,3,8,-1)
place(32140,0,1,5,0,"XZY")
place(32140,0,5,5,0,"xzY")
place(32526,0,5,7,1,"yZX")
for x in (1,5):
    pin(x,5,-.5,"z",43093)
    pin(x,7,.5,"z")
pin(5,8,-.5,"z")

core("33", """
Connect the right ends of the long links to the last short L using two grey pins. Swing the frame onto the projecting upper corner with a tan 3L. Couple the rear L to the hole one pitch above the centre of B with a second tan 3L. Rock gently before fitting the EV3.
Koble høyre ender av de lange stengene til siste korte L med to grå pinner. Heng rammen på øvre hjørne med en beige 3L. Koble bakre L til hullet ett hakk over sentrum i B med en ny beige 3L. Vipp forsiktig før EV3 monteres.
Свяжите правые концы длинных тяг с последним малым уголком двумя серыми штифтами. Подвесьте рамку на верхний выступ бежевым 3L. Вторым бежевым 3L соедините задний уголок с отверстием на шаг выше центра B. Осторожно покачайте до установки EV3.
Verbinde beide rechten Stangenenden über zwei graue Stifte mit dem letzten kurzen Winkel. Hänge den Rahmen mit einem beigen 3L an der oberen Ecke ein. Verbinde den hinteren Winkel über einen zweiten beigen 3L ein Loch über der Mitte von B. Bewege ihn vorsichtig vor dem Einbau des EV3.
""")
place(32140,0,0,5,-2,"xzY")
pin(0,6,-2.5,"z",3673)
pin(0,8,-2.5,"z",3673)
pin(1,8,-1,"z",32556)
pin(1,5,2,"z",32556)

core("34–35", """
Set the EV3 upright on the projecting grey frame, display outward, numbered sockets right. Turn the core over with support under the motors. Insert two red stop pins through the lower frame into the EV3.
Sett EV3 oppreist på den grå rammen med skjermen ut og tallportene til høyre. Vend understellet med støtte under motorene. Før to røde stoppstifter gjennom rammen og inn i EV3.
Установите EV3 вертикально на серой раме экраном наружу и цифровыми портами вправо. Поддерживая моторы, переверните основу. Через раму вставьте в блок два красных стопорных штифта.
Stelle den EV3 aufrecht auf den grauen Rahmen, Anzeige außen, Zahlenanschlüsse rechts. Stütze die Motoren beim Umdrehen. Stecke zwei rote Anschlagstifte durch den Rahmen in den EV3.
""",(.6,.32,-1))
place(95646,15,.5,5,-8,"YzX")
for x in (-2.5,3.5):
    pin(x,0,-8,"Y",32054)

core("35–36", """
On the underside insert four pins per red 11L rail. Keep their outer ends level. Wire with power off. Use B for switch, C for arm, D for wheels, 3 for IR and 4 for colour. Route four 25 cm cables and one 35 cm clear of moving parts.
Sett fire tapper under hver rød 11L og rett inn endene. Slå av før tilkobling. Bruk B for bryter, C for arm, D for hjul, 3 for IR og 4 for farge. Legg fire 25 cm kabler og én 35 cm unna bevegelige deler.
Закрепите каждую красную 11L снизу четырьмя штифтами, выровняйте концы. Отключите питание. Подключите B к переключателю, C к руке, D к колёсам, 3 к ИК, 4 к датчику цвета. Уберите четыре кабеля 25 см и один 35 см от подвижных деталей.
Stecke jede rote 11L-Schiene unten auf vier Stifte. Richte die Enden aus. Verkable bei ausgeschaltetem EV3. B für Schalter, C für Arm, D für Räder, 3 für IR und 4 für Farbe. Verlege vier 25-cm-Kabel und ein 35-cm-Kabel abseits beweglicher Teile.
""",below)
for z in (-2,2):
    for s in sides:
        beam(11,5.5*s,-1,z,"Zyx",4)
        for x in (.5,2.5,4.5,6.5):
            pin(s*x,-.5,z,"Y")


# Plate and brick locations use the top surface, excluding studs.
def brick(pid,x,h,z,turn=False):
    # Raise the removable shell two plates to clear the controller and tyres.
    place(pid,0,x,h + (.8 if len(notes)>=19 else 0),z,"Zyx" if turn else "xyz")


case("3–9", """
At each wheel end use two 3L pins, one either side of the axle, through the rail and both perforated bricks. Cap with a 2 × 4 brick, reinforce underneath and lay a smooth 1 × 8 tile along the outer row, centred above the axle. The four tiles must be level.
Bruk to 3L ved hvert hjul, én på hver side av akselen, gjennom bjelken og begge hullklossene. Legg 2 × 4 øverst og en plate under. Sentrer en glatt 1 × 8 langs ytre rad over hver aksel. Alle fire skal ligge i samme plan.
У каждого колеса пропустите два 3L по обе стороны оси через балку и оба кирпича с отверстиями. Накройте кирпичом 2 × 4, укрепите снизу пластиной. По наружному ряду положите гладкую 1 × 8 центром над осью. Все четыре опоры должны быть в одной плоскости.
Setze an jedem Rad zwei 3L neben der Achse durch Schiene und beide Lochsteine. Lege oben einen 2 × 4 und unten eine Platte an. Zentriere eine glatte 1 × 8-Fliese über der Achse auf der Außenreihe. Prüfe alle vier auf gleiche Höhe.
""",(.76,-.72,-1))
for s in sides:
    for k in sides:
        z=6*k
        brick(3701,14.5*s,.5,z,True)
        brick(3701,15.5*s,.5,z,True)
        for q in (5,7):
            pin(14.5*s,0,q*k,"x" if s>0 else "X",6558)
        brick(3001,15*s,1.7,z,True)
        brick(3022,15*s,-.7,6*k)
        brick(4162,15.5*s,2.1,6*k,True)

case("10–11", """
Set the chassis aside. Make a separate 16 × 8 hatch. Lay the eight plates with staggered joints. Cover with 32 square tiles, four rows of eight, spanning the joints. Keep all four edges flush.
Legg understellet til side. Bygg en egen luke på 16 × 8 av åtte plater med forskjøvede skjøter. Legg 32 kvadratiske fliser i fire rader på åtte over skjøtene. Rett inn kantene.
Отложите шасси. Соберите отдельный люк 16 × 8 из восьми пластин со сдвигом стыков. Перекройте стыки 32 квадратными плитками в четыре ряда по восемь. Выровняйте края.
Lege das Fahrwerk beiseite. Baue eine eigene 16 × 8-Klappe aus acht versetzt liegenden Platten. Decke die Fugen mit 32 quadratischen Fliesen in vier Achterreihen ab. Richte die Kanten aus.
""",(.45,-1.5,-1),19)
for s in sides:
    brick(3832,-12,9.3,3*s)
    brick(3795,-4,9.3,3*s)
    brick(3795,-14,9.3,s)
    brick(3832,-6,9.3,s)
for x in range(-16,0,2):
    for z in range(-3,4,2):
        brick("3068b",x,9.7,z)

case("12–13", """
Under the hatch fit the two 1 × 8 bricks. Use holes 2 and 7 for the L and 5L links, axle pin in the L. Span their free ends with another 5L using smooth 3L pins. The left and right links have three and four pitches between axes. Leave the pins projecting outward.
Sett to 1 × 8 under luken. Bruk hull 2 og 7 til L og 5L, akselpinnen i L. Koble frie ender med en ny 5L og glatte 3L. Venstre og høyre arm har tre og fire hullavstander mellom aksene. La pinnene stikke ut.
Под люком поставьте два кирпича 1 × 8. В отверстиях 2 и 7 закрепите уголок и 5L, крестовым концом в уголок. Свяжите свободные концы ещё одной 5L на гладких 3L. Между осями слева три шага, справа четыре. Выпустите штифты наружу.
Setze beide 1 × 8 unter die Klappe. Verbinde Winkel und 5L in Loch 2 und 7, Kreuzende im Winkel. Verbinde die freien Enden mit einer weiteren 5L und glatten 3L. Die Achsabstände links und rechts betragen drei und vier Noppen. Lass die Stifte außen überstehen.
""",below,19)
for s in sides:
    brick(3702,-11,8.9,1.5*s)
    place(32140,0,-13,9.2,2.5*s,"yZX")
    beam(5,-10,9.2,2.5*s)
    pin(-13,9.2,2*s,"z" if s>0 else "Z",3749)
    pin(-8,9.2,2*s,"z",3673)
    beam(5,-14,9.2,3.5*s)
    for x in (-16,-12):
        pin(x,9.2,3.5*s,"z" if s>0 else "Z",32556)

case("14–16", """
Work upside down. Pair a 6 × 12 with a 6 × 6 on each side of the opening. Put a 1 × 8 across the far left edge. This version leaves a 17 × 8 opening so the hatch can shift one pitch toward that edge.
Arbeid opp ned. Legg 6 × 12 og 6 × 6 sammen på hver side av åpningen. Sett 1 × 8 langs venstre ytterkant. Denne utgaven har en åpning på 17 × 8 så luken kan gli ett hakk mot kanten.
Работайте вверх дном. Соедините 6 × 12 с 6 × 6 по обе стороны проёма. Вдоль левого края поставьте 1 × 8. В этом варианте проём 17 × 8 позволяет люку сдвигаться на шаг к краю.
Arbeite kopfüber. Lege je eine 6 × 12 und 6 × 6 neben die Öffnung. Setze eine 1 × 8 an die linke Außenkante. Die Öffnung misst hier 17 × 8, damit die Klappe eine Noppe zur Kante rücken kann.
""",below,21)
for s in sides:
    brick(3028,-13,9.3,s*7)
    brick(3958,-4,9.3,s*7)
brick(3460,-18.5,9.3,0,True)

case("17–19", """
Extend right with paired 6 × 8 and 4 × 12 plates. Fill between them as shown. Leave a 3 × 2 slot for the switch and a 2 × 4 window at the right. Check from both faces.
Forleng mot høyre med par av 6 × 8 og 4 × 12. Fyll mellomrommene som vist. La det stå en spalte på 3 × 2 til bryteren og et vindu på 2 × 4 til høyre. Sjekk begge sider.
Продолжите вправо парами 6 × 8 и 4 × 12. Заполните промежутки по рисунку. Оставьте щель 3 × 2 под переключатель и окно 2 × 4 справа. Проверьте с двух сторон.
Erweitere rechts mit Paaren aus 6 × 8 und 4 × 12. Fülle die Zwischenräume wie gezeigt. Lass einen 3 × 2-Schlitz für den Hebel und rechts ein 2 × 4-Fenster frei. Prüfe beide Seiten.
""",(.08,2,-.47),21)
for s in sides:
    for pid,x,z in [(3036,3,7),(3029,13,8),(3832,12,5),(3022,18,5),
                    (3035,11,2),(3020,17,3),(3020,3,3),(3623,3.5,1.5)]:
        brick(pid,x,9.3,z*s)
    for x in (0,6):
        brick(3020,x,9.3,2*s,True)
brick(3020,18,9.3,0,True)
brick(3710,1.5,9.3,0,True)

case("20–21", """
Complete the 38 × 22 roof with a one-stud strip front and back. Use five 2 × 16 plates underneath. Run two 1 × 8 plates end to end along the left edge to preserve the clearance strip.
Fullfør taket på 38 × 22 med én rad foran og bak. Bruk fem 2 × 16 under. Legg to 1 × 8 etter hverandre langs venstre kant for å bevare klaringen.
Завершите крышу 38 × 22 полосками в один ряд спереди и сзади. Снизу поставьте пять пластин 2 × 16. Вдоль левого края положите две 1 × 8 встык, сохранив зазор.
Ergänze das Dach auf 38 × 22 mit je einer Reihe vorne und hinten. Setze fünf 2 × 16 darunter. Lege links zwei 1 × 8 hintereinander, damit der Spalt frei bleibt.
""",below,21)
for s in sides:
    for x in (-15,-7):
        brick(3460,x,9.3,s*10.5)
    brick(3666,0,9.3,s*10.5)
    brick(3666,6,9.3,s*10.5)
    brick(4477,14,9.3,s*10.5)
    for x in (-8,8):
        brick(4282,x,8.9,10*s)
    if s > 0:
        brick(4282,18,8.9,0,True)
    else:
        for z in (-4,4):
            brick(3460,-18.5,8.9,z,True)
    for z in (-8.5,8.5):
        brick(3023,18*s,8.9,z)
    for x in (-17.5,17.5):
        brick(3021,x,8.9,10*s)

case("22–24", """
Turn the roof face up. Edge the two long sides and line the switch slot with narrow tiles. Lay square tiles in ten rows. Leave all three openings clear.
Snu taket opp. Legg smale fliser langs begge langsider og rundt bryterspalten. Legg kvadratiske fliser i ti rader. La alle tre åpningene stå fri.
Переверните крышу. Уложите узкие плитки вдоль длинных краёв и у щели. Заполните поле квадратными плитками в десять рядов. Оставьте все три проёма свободными.
Wende das Dach. Fasse die Längskanten und den Hebelschlitz mit schmalen Fliesen ein. Verlege zehn Reihen quadratische Fliesen. Alle drei Öffnungen bleiben frei.
""",(.25,-2,-.8),21)
for s in sides:
    for x in (-15,-7,7,15):
        brick(4162,x,9.7,s*10.5)
    brick(6636,0,9.7,s*10.5)
    for z in (1.5,2.5,3.5):
        brick(63864,3.5,9.7,s*z)
brick(4162,-18.5,9.7,0,True)
for x in (1.5,5.5,6.5):
    brick(4162,x,9.7,0,True)
for x in range(-18,19,2):
    for z in range(-9,10,2):
        if (abs(z)<4 and (-19<x<-1 or 1<x<7)) or (x==16 and abs(z)<2):
            continue
        brick("3068b",x,9.7,z)


case("25–27", """
Turn the roof over. Place the hatch flush with the right edge of the opening. Seat each pair of projecting pivots in holes 1 and 5 of a 1 × 8 brick. Anchor these bricks under the roof. Build the wide perimeter course. Lift gently and check both sides move together.
Snu taket. Legg luken mot åpningens høyre kant. Sett hvert pinnepar i hull 1 og 5 i en 1 × 8. Fest klossene under taket. Bygg det brede kantlaget. Løft forsiktig og sjekk at sidene går likt.
Переверните крышу. Прижмите люк к правому краю проёма. Вставьте каждую пару штифтов в отверстия 1 и 5 кирпича 1 × 8. Закрепите кирпичи под крышей. Соберите широкий ряд по периметру. Осторожно поднимите люк и проверьте синхронность сторон.
Drehe das Dach um. Lege die Klappe an die rechte Öffnungskante. Setze beide Stiftpaare in Loch 1 und 5 je eines 1 × 8-Steins. Befestige diese unter dem Dach. Baue die breite Randlage. Hebe vorsichtig an und prüfe den Gleichlauf.
""",below,19)
for s in sides:
    brick(3702,-13,8.9,4.5*s)
    for x in range(-17,16,4):
        brick(3001,s*x,8.5,10*s)
    for z in range(-9,8,4):
        brick(3001,18*s,8.5,-z*s,True)


def wall(level):
    h=8.5-1.2*level
    # Alternate which pair of sides extends through the corners.
    for s in sides:
        if level in (5,7):
            long=[-4,4,4,4,6,4,4,4,-4] if level==5 else [4,4,4,6,4,4,4,4]
            end=[-4,4,6,-4] if level==5 else [-4,4,6,4,-4]
        elif level%2:
            long=[6]+[4]*8
            end=[4]*5
        else:
            long=[4]*9
            end=[4,4,6,4,4]
        if level in (6,8):
            long=[6]+[4]*8
            end=[-4,4,4,4,-4]
        for lengths,turn in ((long,False),(end,True)):
            u=-sum(map(abs,lengths))/2
            for i,n in enumerate(lengths):
                center=s*(u+abs(n)/2)
                edge=s*((19 if turn else 11)-(1 if n<0 else .5))
                x,z=(edge,center) if turn else (center,edge)
                if level==1 and s==1 and turn and i==2:
                    for dz in (-1,1):
                        brick(3660,x,h,z+dz,True)
                else:
                    brick({4:3010,6:3009,-4:3001}[n],x,h,z,turn)
                u+=abs(n)


case("28–29", """
Keep building upside down. Add a narrow course with two slopes on the right, sloping inward. On the next course run the short walls across the ends. Count 38 studs along the long edge and 22 across.
Bygg videre opp ned. Legg et smalt lag med to skråklosser til høyre med hellingen inn. Før kortveggene helt ut i neste lag. Tell 38 knotter langs langsiden og 22 på tvers.
Продолжайте вверх дном. Добавьте узкий ряд с двумя скосами справа внутрь. В следующем ряду продлите короткие стенки до углов. Проверьте размер 38 × 22 шипа.
Baue kopfüber weiter. Setze eine schmale Reihe mit zwei nach innen geneigten Steinen rechts ein. Führe in der nächsten Lage die kurzen Wände bis zu den Ecken. Prüfe 38 Noppen längs und 22 quer.
""",below,19)
wall(1)
wall(2)

case("30–31", """
Repeat the two thin courses, long sides through first. Place the 1 × 6 bricks at opposite ends of the long walls. Rotate the work and press each corner square.
Gjenta de to smale lagene med langsidene først. Legg 1 × 6 i motsatte ender av langveggene. Snu arbeidet og trykk hjørnene i vinkel.
Повторите два узких ряда, начните с длинных сторон. Ставьте кирпичи 1 × 6 на противоположных концах длинных стен. Поверните коробку и выровняйте углы.
Wiederhole beide schmalen Reihen, zuerst mit durchgehenden Längsseiten. Setze 1 × 6 an entgegengesetzte Enden der Längswände. Drehe den Kasten und drücke die Ecken rechtwinklig an.
""",(.62,1,.78),19)
wall(3)
wall(4)

case("32–33", """
Thicken all four corners on both sides using eight 2 × 4 bricks. Keep the extra width inside. On the next course use four wide bricks, one at each end of the two short walls.
Forsterk begge sider av alle hjørnene med åtte 2 × 4. Legg ekstra bredde innvendig. Bruk fire brede klosser i neste lag, én i hver ende av kortveggene.
Усильте обе стороны четырёх углов восемью кирпичами 2 × 4 внутрь. В следующем ряду поставьте четыре широких кирпича на концах коротких стенок.
Verstärke jede Ecke beidseitig mit insgesamt acht 2 × 4 nach innen. Verwende in der nächsten Lage vier breite Steine, einen an jedem Ende der kurzen Wände.
""",below,19)
wall(5)
wall(6)

case("34–35", """
Complete two courses. Stagger the 1 × 6 bricks and keep the corner supports on the inside. Measure across both diagonals. They should match before the final rim goes on.
Bygg to lag til. Forskyv 1 × 6 og behold hjørnestøttene på innsiden. Mål begge diagonalene. De skal være like før siste kant monteres.
Достройте два ряда. Сместите кирпичи 1 × 6, оставьте опоры углов внутри. Измерьте диагонали. До установки обода они должны совпадать.
Baue zwei weitere Lagen. Versetze die 1 × 6 und halte die Eckstützen innen. Miss beide Diagonalen. Sie sollen vor dem Abschlussrand gleich sein.
""",(.75,.72,1),19)
wall(7)
wall(8)

case("36–37", """
Close the rim with thin plates. Stand the box over the chassis and guide the red lever through the slot. Check the wheels carry the load, the IR eyes see through the small window and the arm can open the hatch. Remove the cover if anything binds.
Lukk kanten med tynne plater. Sett kassen over understellet og styr spaken gjennom spalten. Sjekk at hjulene bærer vekten, IR ser gjennom vinduet og armen åpner luken. Ta av dekselet hvis noe sitter fast.
Закройте обод пластинами. Опустите корпус на шасси, направив рычаг в щель. Проверьте опору на колёса, обзор ИК-датчика через окно и подъём люка рукой механизма. Если что-то заедает, снимите корпус.
Schließe den Rand mit dünnen Platten. Setze den Kasten auf das Fahrwerk und führe den Hebel durch den Schlitz. Prüfe, ob die Räder tragen, der IR-Sensor durchs Fenster sieht und der Arm die Klappe öffnet. Bei Widerstand hebe die Haube ab.
""",(.48,.53,-1))
for s in sides:
    for x in (-15,-7,1,9):
        brick(3460,s*x,-2.3,10.5*s)
    brick(3666,16*s,-2.3,10.5*s)
    for z in (-6,2):
        brick(3460,18.5*s,-2.3,s*z,True)
    brick(3710,18.5*s,-2.3,s*8,True)
save("LuuMa EV3","https://jkbrickworks.com/luuma-ev3/",front)
