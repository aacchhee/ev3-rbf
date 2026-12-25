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
Lay a 15L beam along each long side with the holes facing out. Align the centre holes. Pin the beams through the frame side holes two pitches either side of each frame centre. Keep the bottom holes clear for the later red rails.
Legg en 15L-bjelke langs hver langside med hullene ut. Rett inn midten. Fest gjennom sidehullene to hullavstander på hver side av rammesentrene. Hold bunnhullene åpne for de røde skinnene.
Приложите с каждой стороны по 15L отверстиями наружу. Совместите середины. Закрепите в боковых отверстиях на два шага в обе стороны от центра каждой рамы. Оставьте нижние отверстия под красные рейки.
Lege außen je einen 15L-Träger mit den Löchern nach außen an. Richte die Mitten aus. Befestige ihn an den seitlichen Löchern zwei Raster beiderseits jeder Rahmenmitte. Halte die unteren Löcher für die roten Schienen frei.
""", back)
for s in sides:
    beam(15,.5,0,3*s)
    for x in (-5.5,-1.5,1.5,5.5):
        pin(x,0,2.5*s,"z")

core("9–11", """
Assemble four wheels, spokes outward. Push each 6L axle through its hub with a red bush inside and a yellow half bush against the outer rim. Press on the tyres with all four sidewalls seated evenly.
Bygg fire hjul med eikene ut. Skyv hver 6L-aksel gjennom navet med rød hylse innenfor og gul halv hylse mot ytre felg. Trykk på dekkene med jevne sidevegger.
Соберите четыре колеса спицами наружу. Вставьте ось 6L через ступицу, с красной втулкой внутри и жёлтой полувтулкой снаружи. Наденьте шины и проверьте равномерную посадку.
Baue vier Räder mit Speichen nach außen. Schiebe je eine 6L durch die Nabe mit roter Buchse innen und gelber Halbbuchse am äußeren Felgenrand. Ziehe die Reifen gleichmäßig auf.
""", (.9,-1,-.7),3)
for s in sides:
    for z in (-6,6):
        wheel(12*s,0,z,s)
        axle(6,12*s,0,z)
        bush(11.5*s,0,z)
        bush(13.25*s,0,z,half=True)

core("10–11", """
Pass the shafts through holes 2 and 14 of each inner 15L. Fit the outer 13L over the free ends. Stack the 5L and 3L spacers on the grey eyes at the middle. Check the inner rails are parallel before joining the frame.
Tre akslene gjennom hull 2 og 14 i hver indre 15L. Sett ytre 13L på de frie endene. Stable 5L og 3L på de grå øynene i midten. Sjekk at de indre skinnene er parallelle.
Проденьте оси через отверстия 2 и 14 внутренних балок 15L. Наденьте наружные 13L на концы. Закрепите 5L и 3L на серых проушинах в центре. Внутренние рейки должны быть параллельны.
Führe die Achsen durch Loch 2 und 14 der inneren 15L. Stecke die äußeren 13L auf die freien Enden. Staple 5L und 3L auf die grauen Ösen in der Mitte. Prüfe parallele Innenschienen.
""", (.55,-1,-1),3)
for s in sides:
    beam(15,10*s,0,0,"Yxz")
    beam(13,14*s,0,0,"Yxz")
    beam(5,12*s,0,0,"Yxz")
    beam(3,13*s,0,0,"Yxz")
    for z in (-2,2):
        place(87082,71,11*s,0,z,"xZy")
    for z in (-1,1):
        pin(12.5*s,0,z)
    pin(13.5*s,0,0)

core("17–23", """
Slide both wheel units onto the end connectors. Add the drive motor beside the rear right wheel, output facing right. Extend its axle into the red output before tightening the supports. Check the opposite wheels can turn independently.
Skyv hjulenhetene på endefestene. Monter drivmotoren ved høyre bakhjul med utgang mot høyre. Før akselen inn i det røde navet før støttene festes. Sjekk at de andre hjulene kan rotere uavhengig.
Надвиньте колёсные узлы на торцы. У правого заднего колеса установите мотор выходом вправо. Введите ось в красный выход до фиксации опор. Остальные колёса должны свободно вращаться.
Schiebe die Radeinheiten auf die Endverbinder. Setze den Fahrmotor ans rechte Hinterrad, Abtrieb nach rechts. Schiebe die Achse vor dem Befestigen ins rote Rad. Prüfe die anderen Räder auf unabhängigen Lauf.
""",back)
place(99455,15,9,0,6,"ZYX")
for s in sides:
    beam(3,9*s,0,0,"Yxz")
    for z in (-1,1):
        pin(9.5*s,0,z)
place(60484,0,6.5,2,4,"xzY")
place(60484,0,6.5,2,8,"xzY")
for x in (5.5,7.5):
    pin(x,2,4.5,"z")
    pin(x,2,7.5,"z")
pin(6.5,1.5,3,"Y",43093)

core("13–16", """
Stand the 7L and 9L uprights inside the left frame, separated by three pitches. Face the shorter one forward. Pin the long bent arms to the foot with their tips extending left. Use a grey 3L axle through the low cross holes, blue pins through the round holes. Match the pivot heights.
Sett 7L og 9L opp i venstre ramme med tre hullavstanders mellomrom. Den korte vender forover. Fest de bøyde armene i foten med endene til venstre. Tre en grå 3L-aksel gjennom nederste krysshull og blå tapper gjennom runde hull. Begge øvre dreiepunkter skal ha samme høyde.
Установите стойки 7L и 9L внутри левой рамы с интервалом три шага, короткую вперёд. Прикрепите гнутые балки к основанию концами влево. Через нижние крестовые отверстия проденьте серую ось 3L, через круглые — синие штифты. Совместите верхние шарниры по высоте.
Stelle 7L und 9L im Abstand von drei Rastern in den linken Rahmen, den kürzeren nach vorn. Stecke die geknickten Arme mit den Enden nach links an den Fuß. Schiebe eine graue 3L-Achse durch die unteren Kreuzlöcher und blaue Stifte durch runde Löcher. Beide oberen Drehpunkte müssen gleich hoch sein.
""")
beam(7,-5,3,-1,"Xzy")
beam(9,-2,4,-1,"Xzy")
for z in (-2,0):
    place(32009,0,-2,5,z,"yzx")
axle(3,-2,1,-1,"z")
pin(-5,5,-1,"z",6558)
beam(3,-2,1,1,"Xzy")
axle(4,-2,2,-2,"Z")
pin(-4,5,-1,"z",6558)

core("16–19", """
Feed the long stop axle from behind at the fourth hole of the tall upright. Add the short link and L brace toward the left. Fit one free grey pin through each moving eye. Check the arm can swing without clamping the bearing.
Før den lange stoppakselen bakfra gjennom fjerde hull i den høye stolpen. Sett kort ledd og L-støtte til venstre. Sett en glatt grå pinne i hvert bevegelig øye. Armen skal kunne svinge fritt.
Вставьте длинную ось с упором сзади в четвёртое отверстие высокой стойки. Установите короткое звено и уголок влево. Вставьте гладкие серые штифты в шарниры. Рычаг должен качаться без зажима.
Führe die lange Anschlagachse von hinten durchs vierte Loch des hohen Pfostens. Setze das kurze Glied und die L-Stütze nach links. Verwende glatte graue Stifte in den beweglichen Augen. Der Arm muss frei schwenken.
""",back)
axle(8,-2,3,0,"z")
place(32526,0,-9,6,-1,"xZy")
beam(7,-5,3,1)
beam(7,-5,7,1)
for h in (3,7):
    pin(-5,h,.5,"z",3673)
    pin(-8,h,1.5,"z",3673)
    beam(5,-6,h,2)
    pin(-4,h,1.5,"z")
beam(7,-2,4,2,"Xzy")
for h in (2,6):
    pin(-2,h,1.5,"z")

core("17–19", """
Mount the large arm motor with the cable socket to the left and its red hub high. Seat the rear lugs on the tall end support. Insert smooth pivot pins through the top links and sight along them for parallelism.
Monter den store armmotoren med kontakten mot venstre og rødt nav høyt. Fest bakre ører på endestøtten. Sett glatte pinner i toppleddene og sjekk at de er parallelle.
Закрепите большой мотор рычага разъёмом влево и красной ступицей вверх. Посадите задние ушки на торцевую опору. Вставьте гладкие штифты в верхние звенья и проверьте параллельность.
Montiere den großen Armmotor mit der Buchse links und der roten Nabe oben. Befestige die hinteren Laschen an der Endstütze. Setze glatte Gelenkstifte in die oberen Glieder und prüfe die parallele Ausrichtung.
""",back)
place(95658,15,-2,8,4,"zYx")
place(32526,0,-9,4,1,"XZY")
place(60484,0,-9,0,3,"xzY")
for x in (-11,-9):
    pin(x,8,2.5,"z")
    pin(x,8,5.5,"z")
beam(9,-6,8,6)
pin(-2,8,5.5,"z",43093)

core("20–23", """
Place the second large motor lower, hub pointing toward the back and socket right. Bridge the two motors at the rear with the 13L. Leave the lower hub free to retract the switch carriage. Check the plugs remain accessible.
Plasser den andre store motoren lavere, med nav bakover og kontakt mot høyre. Bind motorene sammen bak med 13L. Hold nedre nav fritt for brytervognen. Sjekk tilgang til kontaktene.
Второй большой мотор поставьте ниже, ступицей назад и разъёмом вправо. Соедините моторы сзади балкой 13L. Оставьте нижнюю ступицу свободной для отвода переключателя. Проверьте доступ к разъёмам.
Setze den zweiten großen Motor tiefer, Nabe hinten, Buchse rechts. Verbinde beide Motoren hinten mit dem 13L. Lass die untere Nabe für den Schalterrückzug frei. Prüfe den Zugang zu den Buchsen.
""",back)
place(95658,15,1,4,4,"zyX")
beam(13,0,8,7)
for x in (-4,-1):
    pin(x,8,6.5,"z")
for x in (3,5):
    pin(x,7,5,"z",6558)
place(32526,0,8,0,2,"xzY")
for x in (8,10):
    pin(x,4,2.5,"z")
    pin(x,4,5.5,"z")
beam(5,9,4,6)
pin(10,0,3.5,"z",43093)

core("24–30", """
Build the sensor tower on the right end beam. Lock the angled stay at its lowest axle eye, then add the 7L and L uprights, holes facing forward. Insert the red stop pins from outside. Check that the wheel still clears the lower bracket.
Bygg sensortårnet på høyre endebjelke. Lås skråstøtten i nederste akselhull og sett på 7L og L-stolper med hullene frem. Sett røde stoppeplugger utenfra. Sjekk klaringen til hjulet.
Постройте башню датчиков справа. Зафиксируйте наклонную опору в нижнем осевом отверстии, добавьте 7L и уголки отверстиями вперёд. Введите красные фиксаторы снаружи. Колесо не должно цеплять кронштейн.
Baue den Sensorturm rechts auf. Sichere die Schrägstütze im untersten Achsloch. Setze 7L und Winkel mit Löchern nach vorn an. Stecke die roten Stifte von außen ein. Das Rad muss frei bleiben.
""")
place(32009,0,15,4,1,"yzx")
beam(7,13,3,3,"Xzy")
place(32526,0,11,1,-1,"YZx")
beam(3,14,5,-2,"Xzy")
beam(9,11,3,-3)
for z in (-2,2):
    place(42003,4,15,1,z,"XYz")
    pin(15,1,z*.75,"z")
for z in (-3,3):
    pin(14,0,z,"X",32054)
pin(15,2,0,"Z",6558)
pin(11,3,-2,"z",6558)

core("28–31", """
Put the colour sensor on the horizontal shelf facing left toward the lower red flag. Turn the IR eyes upward beside the right edge. Check the two sight lines separately. The IR window will be in the roof.
Sett fargesensoren på hyllen mot det nedre røde flagget til venstre. Vend IR-øynene opp ved høyre kant. Sjekk begge siktlinjene separat. IR-vinduet kommer i taket.
Направьте датчик цвета с полки влево на нижний красный флажок. Разверните ИК-датчик вверх у правого края. Проверьте оба направления отдельно. В крыше будет окно для ИК-датчика.
Richte den Farbsensor auf der Ablage nach links zur unteren roten Fahne. Drehe die IR-Augen am rechten Rand nach oben. Prüfe beide Sichtlinien einzeln. Das IR-Fenster kommt in den Deckel.
""")
place(95650,15,10,4,-2,"Zyx")
place(95654,15,13.5,5,0,"ZXy")
for x in (9,11):
    pin(x,4,-2.5,"z")
for h in (4,6):
    pin(14,h,2.5,"z")

pin(14,3,-2,"Z",32054)

core("31–32", """
Fit the 5 × 11 frame flat in front for the controller. Run the upper 13L and lower 9L links left from the switch end. Bush the short axle at the upper joint on both sides. Leave room for the lid to lift.
Sett 5 × 11-rammen flatt foran til styreenheten. La øvre 13L og nedre 9L gå mot venstre fra bryteren. Sett halvforinger på begge sider av kortakselen i øvre ledd. La lokket ha løfterom.
Положите спереди раму 5 × 11 для блока. От переключателя проведите влево верхнюю 13L и нижнюю 9L. Поставьте полувтулки по обе стороны верхней короткой оси. Оставьте место для подъёма крышки.
Lege den 5 × 11-Rahmen vorn für den EV3 flach ein. Führe oben 13L und unten 9L vom Schalter nach links. Sichere die kurze Achse beidseitig mit Halbbuchsen. Lass Raum für die Klappe.
""",(.4,-1,-1))
place(64178,71,.5,0,-6,"Zyx")
for x in (-3.5,4.5):
    pin(x,0,-3.5,"z")
beam(13,-6,8,-3)
beam(9,-4,6,-3)
place(48989,71,-11,6,-2,"Yxz")
axle(2,-1,8,-3,"z")
for z in (-3.75,-2.25):
    bush(-1,8,z,"z",True)
for x in (-11,-9):
    pin(x,8,-2.5,"z")
pin(-5,6,-2.5,"z")

core("4–5", """
Make a red toggle with two straight No. 2 connectors joined by a 2L axle. Add the short sleeve above and the elbow below on the remaining axles. Put the tiny grey wheel on a tan pivot. Let the elbow point toward the colour lens.
Lag en rød spak av to rette nr. 2-koblinger og en 2L-aksel. Sett den korte hylsen øverst og vinkelen nederst på de andre akslene. Sett det lille grå hjulet på en lysebrun tapp. Vinkelen peker mot fargelinsen.
Соедините две прямые красные муфты № 2 осью 2L. На остальных осях добавьте короткую муфту сверху и уголок снизу. Поставьте малый серый диск на бежевый штифт. Уголок направлен к датчику цвета.
Baue den roten Hebel aus zwei geraden Verbindern Nr. 2 und einer 2L-Achse. Montiere die kurze Muffe oben und den Winkel unten auf die anderen Achsen. Setze die kleine graue Felge auf einen beigen Stift. Der Winkel zeigt zum Farbsensor.
""", front,13)
# 14 degrees from upright in this study. The elbow is below the pivot.
theta = radians(14)
def toggle(pid,col,h,orient):
    a=cos(theta)
    b=sin(theta)
    old=basis(orient)
    mat=(*(a*x-b*y for x,y in zip(old[:3],old[3:6])),
         *(b*x+a*y for x,y in zip(old[:3],old[3:6])),*old[6:])
    place(pid,col,2+h*b,5+h*a,0,mat)


for h in (0,3):
    toggle(32034,4,h,"zxy")
toggle(32013,4,6,"ZxY")
toggle(32014,4,-3,"ZXy")
for h in (1.5,4.5):
    toggle(32062,4,h,"Yxz")
toggle(4519,71,-1.5,"Yxz")
place(42610,71,2,5,1)
pin(2,5,0,"z",32556)


core("6–8", """
Frame the lever between the two short L pieces. Run the 5L across the front with two blue pins at its ends. Add the lower support and check the flag can rock freely around the tan pivot.
Sett spaken mellom to korte L-stykker. Legg 5L foran med blå tapper i endene. Sett på den nedre støtten og sjekk at flagget vipper fritt rundt den lysebrune tappen.
Зажмите рычаг между короткими уголками. Спереди поставьте 5L с синими штифтами по краям. Добавьте нижнюю опору и проверьте свободное качание флажка на бежевом шарнире.
Setze den Hebel zwischen die kurzen Winkel. Befestige den 5L vorn mit zwei blauen Stiften an den Enden. Ergänze die untere Stütze. Die Fahne soll frei um den hellbraunen Stift kippen.
""",(.6,-.65,-1),13)
place(32140,0,1,5,-1,"xzY")
place(32140,0,1,8,1,"Xzy")
place(32526,0,5,4,-1,"XZY")
beam(5,3,8,-2)
beam(3,2,5,-2)
for x in (1,5):
    pin(x,8,-1,"z",6558)
pin(1,5,-1.5,"z",43093)
pin(3,5,-1.5,"z")

core("33", """
Hang the switch module from the front links. Seat the top pivot first, then the lower link. Couple the back L to the hole one pitch above the low motor axle with the blue 3L. Slide the frame by hand. Compare the two end positions with the sensor lens before fitting the EV3.
Heng brytermodulen på de fremre leddene. Sett i øvre tapp før nedre arm. Koble bakre L til hullet rett over nedre motoraksel med blå 3L. Skyv rammen for hånd og sammenlign endestillingene med sensoren før EV3 monteres.
Подвесьте узел к передним тягам. Сначала установите верхний шарнир, затем нижнюю тягу. Соедините задний уголок с отверстием на шаг выше оси нижнего мотора синим 3L. Вручную передвиньте рамку и сравните крайние положения с линзой до установки EV3.
Hänge den Schalter an die vorderen Streben. Setze erst das obere Gelenk und dann die untere Strebe ein. Verbinde den hinteren Winkel per blauem 3L mit dem Loch direkt über der unteren Motorachse. Verschiebe den Rahmen und prüfe beide Endlagen vor der Linse, bevor du den EV3 einsetzt.
""")
place(32140,0,0,5,-2,"XZY")
pin(0,6,-2.5,"z")
pin(0,8,-2.5,"z")
pin(2,8,-2.5,"z")
pin(1,5,2,"z",6558)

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
Clip two socket blocks to each wheel rail, one near each end. Face the studs up and cap each pair of perforated bricks with a 2 × 4. Check the blocks sit level with a straight beam.
Fest to festegrupper til hver hjulbjelke, én ved hver ende. Vend knottene opp. Dekk hvert par hullklosser med en 2 × 4. Sjekk høyden med en rett bjelke.
Закрепите два блока на каждой колёсной балке ближе к концам. Шипы направьте вверх. Накройте каждую пару дырчатых кирпичей деталью 2 × 4. Проверьте высоту прямой балкой.
Befestige zwei Auflagen nahe den Enden jeder Radstrebe. Die Noppen zeigen nach oben. Setze auf jedes Paar Lochsteine einen 2 × 4. Vergleiche die Höhe mit einem geraden Balken.
""",(.76,-.72,-1))
for s in sides:
    for k in sides:
        z=5*k
        brick(3701,15*s,.5,z,True)
        brick(3701,16*s,.5,z,True)
        pin(15*s,0,4*k,"x" if s>0 else "X",6558)
        brick(3001,15.5*s,1.7,z,True)
        brick(3022,15.5*s,-.7,6*k)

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
Turn over the hatch. Mount two 1 × 8 Technic bricks parallel to its long edges. Join the short L levers and 5L links with smooth pins. Use the round hole at the opposite end from each cross hole for the tan 3L hinge pins. Check the free edge lifts under light pressure.
Snu luken. Monter to 1 × 8 Technic-klosser langs langsidene. Sett sammen korte L-armer og 5L med glatte tapper. Bruk det runde hullet i motsatt ende av krysshullet til lysebrune 3L-tapper. Sjekk at den frie kanten løftes lett.
Переверните люк. Вдоль длинных сторон поставьте два кирпича Technic 1 × 8. Гладкими штифтами соедините короткие уголки с 5L. Вставьте бежевые штифты 3L в круглые отверстия на противоположном от крестовых конце. Свободный край должен легко подниматься.
Drehe die Klappe um. Setze zwei 1 × 8-Lochsteine parallel zu den Längskanten ein. Verbinde kurze Winkel und 5L mit glatten Stiften. Nimm für die hellbraunen 3L-Stifte das Rundloch am Ende gegenüber dem Kreuzloch. Der freie Rand soll sich leicht anheben lassen.
""",below,19)
for s in sides:
    brick(3702,-12,8.9,1.5*s)
    place(32140,0,-13,9.2,2.5*s,"yZX")
    beam(5,-10,9.2,2.5*s)
    pin(-13,9.2,2*s,"z" if s>0 else "Z",3749)
    pin(-10,9.2,2*s,"z",3673)
    pin(-16,9.2,3.5*s,"z" if s>0 else "Z",32556)

case("14–16", """
Work upside down on the fixed roof. Pair a 6 × 12 with a 6 × 6 on each side of the opening. Fit the cross plate along the left edge. Keep exactly 16 × 8 clear for the loose hatch.
Bygg det faste taket opp ned. Legg en 6 × 12 og en 6 × 6 på hver side av åpningen. Legg tverrplaten til venstre. Hold 16 × 8 ledig til luken.
Собирайте крышу вверх дном. С каждой стороны проёма положите 6 × 12 и 6 × 6. Замкните левый торец поперечной пластиной. Оставьте проём ровно 16 × 8 для люка.
Baue das feste Dach kopfüber. Lege auf beiden Seiten der Öffnung jeweils eine 6 × 12 und eine 6 × 6 zusammen. Verbinde sie links mit der Querplatte. Lasse genau 16 × 8 für die Klappe frei.
""",below,21)
for s in sides:
    brick(3028,-13,9.3,s*7)
    brick(3958,-4,9.3,s*7)
brick(3034,-18,9.3,0,True)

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
Make the roof 38 × 22 with a one-stud strip along front and back. Bridge the joints below with six 2 × 16 plates. Press along every seam before turning it over.
Utvid taket til 38 × 22 med en smal rad foran og bak. Dekk skjøtene under med seks 2 × 16. Trykk langs alle skjøtene før du snur.
Доведите крышу до 38 × 22, добавив спереди и сзади полосы шириной в шип. Снизу перекройте стыки шестью 2 × 16. Прижмите все швы перед переворотом.
Ergänze vorn und hinten je eine Reihe auf 38 × 22. Überbrücke unten die Fugen mit sechs 2 × 16-Platten. Drücke alle Nähte an, bevor du das Dach wendest.
""",below,21)
for s in sides:
    for x in (-15,-7):
        brick(3460,x,9.3,s*10.5)
    brick(3666,0,9.3,s*10.5)
    brick(3666,6,9.3,s*10.5)
    brick(4477,14,9.3,s*10.5)
    for x in (-8,8):
        brick(4282,x,8.9,10*s)
    brick(4282,18*s,8.9,0,True)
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
for x in (1.5,5.5,6.5):
    brick(4162,x,9.7,0,True)
for x in range(-18,19,2):
    for z in range(-9,10,2):
        if (abs(z)<4 and (-17<x<-1 or 1<x<7)) or (x==16 and abs(z)<2):
            continue
        brick("3068b",x,9.7,z)


case("25–27", """
Turn the roof over again. Lower the hatch into the large opening and capture both pivots beside it with perforated bricks. Frame the perimeter with 28 double-width bricks. Overlap each corner by two studs. Check for rubbing before adding the walls.
Snu taket igjen. Sett luken i den store åpningen og fest begge hengslene med hullklosser på sidene. Lag ytterrammen med 28 doble klosser. Overlapp hvert hjørne med to knotter. Sjekk at luken ikke subber.
Снова переверните крышу. Опустите люк в большой проём и закрепите шарниры дырчатыми кирпичами по бокам. Обведите край 28 двойными кирпичами, перекрывая углы на два шипа. Убедитесь, что люк не трёт.
Wende das Dach erneut. Setze die Klappe in die große Öffnung. Fange die Gelenke seitlich mit Lochsteinen ab. Baue den Rand aus 28 Doppelsteinen mit zwei Noppen Überlappung an den Ecken. Prüfe, ob die Klappe schleift.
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
