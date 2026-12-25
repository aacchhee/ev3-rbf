"""Independent static reconstruction in stud coordinates. Run with Python 3.11+."""
from pathlib import Path
from math import cos, sin, radians
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from assembly import part, basis, tilt

# Coordinates are studs right, up, towards viewer. Uppercase axes reverse LDraw.
rows, notes = [], []
sides = (-1, 1)
beam_ids = {3: 32523, 5: 32316, 7: 32524, 9: 40490, 11: 32525, 13: 41239, 15: 32278}
axle_ids = {2: 32062, 3: 4519, 4: 87083, 5: 32073, 6: 3706, 7: 44294, 8: 55013, 9: 60485}
pin_color = {2780: 0, 3673: 71, 6558: 1, 43093: 1, 32054: 4, 32556: 19, 87082: 71, 3749: 19}
rx = {"x": "xyz", "X": "XyZ", "y": "yxZ", "Y": "Yxz", "z": "zYx", "Z": "Zyx"}
rz = {"x": "Zyx", "X": "zyX", "y": "xZy", "Y": "xzY", "z": "xyz", "Z": "XyZ"}


def place(pid, color, x, h, z, axes="xyz"):
    # With +Z towards the viewer, LDraw +X runs left on the printed page.
    # Pick the symmetric section of each part to preserve right-handed axes.
    matrix = basis(axes) if isinstance(axes, str) else axes
    mirror = (1 if pid in (*beam_ids.values(), 32009, 32140, 32526, 32271,
                           32348, 60484, 60483, 87082) else
              2 if pid in (42003, 6536, 63869, 32138) else
              2 if pid in (*pin_color, *axle_ids.values(), 62462, 6628) else 0)
    pose = tuple(v*(-1 if (j < 3) != (j % 3 == mirror) else 1)
                 for j,v in enumerate(matrix))
    part(rows, pid, color, -20*x, -20*h, 20*z, pose)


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
        place(pid, 0, x, h, z, rz["x" if sign > 0 else "X"])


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


# The outer faces are twelve pitches from centre. h=0 is the bottom pillar hole.
front = (.55, -.44, 1)
rear = (1, -.55, -.6)
stage("1701printer 11–13", """
Stand two 9L posts 24 pitches apart. From the outside put the long pins in hole 1 (bottom), axle pins in 3 and 7 and black pins in 4 and 9. Mirror the bent rails inwards, long ends pointing back. Check the 12-pitch opening.
Sett to 9L-stolper med 24 hullavstander imellom. Sett lange pinner utenfra i hull 1 (nederst), akselpinner i 3 og 7 og svarte i 4 og 9. Speil de bøyde bjelkene på innsiden med lange ender bakover. Sjekk åpningen på 12 hullavstander.
Поставьте стойки 9L с интервалом 24 шага. Вставьте снаружи длинные штифты в отверстия 1 снизу, осевые в 3 и 7, чёрные в 4 и 9. Изнутри поставьте гнутые балки зеркально длинными концами назад. Проверьте проём в 12 шагов.
Stelle die 9L-Pfosten im Abstand von 24 Rastern auf. Setze von außen lange Stifte in Loch 1 (unten), Achsstifte in 3 und 7 und schwarze in 4 und 9. Stecke die Winkelträger innen spiegelbildlich auf, lange Enden nach hinten. Prüfe die Öffnung von 12 Rastern.
""", rear)
for s in sides:
    a = "X" if s > 0 else "x"
    beam(9, 12*s, 4, 0, "zxy")
    pin(11*s, 0, 0, a, 6558)
    for h in ((2,6) if s>0 else (2,)):
        pin(11.5*s, h, 0, a, 43093)
    for h in (3, 8):
        pin(11.5*s, h, 0)
    place(32009, 0, 11*s, -2, 0, "Yxz")
    place(32009, 0, 11*s, 10, 0, "yXz")
    place(32526, 0, 11*s, 3, 0, "Yxz")
    for z in (2, 4):
        pin(10.5*s, 3, z)
    place(32009, 0, 10*s, 3, 0, "yxZ")

stage("1701printer 14–16", """
Pin each 5 × 7 frame flat between the rails with its long sides pointing forward. Use blue pins in holes 2 and 4 from the back through both side walls. Feed the outer axles through post hole 2. Seat a tyre on each hub and slide both in from inside. Leave a narrow gap at the bearings.
Fest hver 5 × 7-ramme flatt mellom skinnene med langsidene forover. Bruk blå pinner i hull 2 og 4 bakfra gjennom begge sider. Før de ytre akslene gjennom hull 2 i stolpene. Sett dekk på felgene og skyv inn fra innsiden. La det være litt klaring ved lagrene.
Положите рамы 5 × 7 длинными сторонами вперёд. Вставьте синие штифты в отверстия 2 и 4 сзади по обоим бортам. Проведите оси через вторые отверстия стоек. Наденьте шины на диски и установите колёса изнутри. Оставьте зазор у опор.
Lege die Rahmen 5 × 7 flach ein, lange Seiten nach vorne. Stecke blaue Stifte von beiden Seiten in Loch 2 und 4 von hinten. Führe die Außenachsen durch Pfostenloch 2. Drücke Reifen auf die Felgen und schiebe sie von innen auf. Lass etwas Spiel an den Lagern.
""", (1,-.9,.45))
for s in sides:
    place(64179, 71, s*7, 3, 7)
    for z in (5,7):
        pin(10*s, 3, z, "x" if s > 0 else "X", 6558)
        pin(4*s, 3, z, "X" if s > 0 else "x", 6558)
    beam(9, s*4, 3, 9, "Yxz")
    beam(3, s*11, 3, 6, "Yxz")
    axle(6 if s > 0 else 7, 10 if s > 0 else -10.5, 1, 0)
    bush(9.25*s, 1, 0, half=True)
    wheel(s*8, 1, 0, s)

stage("1701printer 17–27", """
Join each outer shaft to a 6L axle with a straight red No. 2 socket. Thread the bent bearings from the centre, hole 3 from the short tip. Slip the red sleeve between the shafts. Align the three grey blocks across the middle and squeeze the halves together. Check the wheels turn as a pair.
Koble hver ytre aksel til en 6L-aksel med en rett rød nr. 2-kobling. Tre de bøyde lagrene på fra midten, hull 3 fra den korte enden. Sett den røde hylsen mellom akslene. Rett inn de tre grå blokkene og klem halvdelene sammen. Hjulene skal rotere sammen.
Соедините каждую наружную ось с осью 6L прямой красной муфтой № 2. Наденьте гнутые опоры из центра, отверстие 3 от короткого конца. Между осями поставьте красную втулку. Совместите три серых блока и сожмите половины. Оба колеса должны вращаться вместе.
Kopple jede äußere Achse mit einem geraden roten Verbinder Nr. 2 an eine 6L-Achse. Schiebe die Winkelträger von der Mitte auf, Loch 3 vom kurzen Ende. Setze die rote Hülse zwischen die Achsen. Richte die drei grauen Blöcke aus und drücke die Hälften zusammen. Beide Räder sollen zusammen laufen.
""", front)
for s in sides:
    place(32034, 4, s*6, 1, 0, "Zyx")
    axle(6, s*3, 1, 0)
    bush(s*4.75, 1, 0, half=True)
    bush(s*2.25, 1, 0, half=True)
    place(32348, 0, 4*s, -2, 0, "zXY")
    place(32009, 0, 3*s, 3, 0, "yxZ")
    pin(3.5*s, -1, 0, "x" if s > 0 else "X", 43093)
    beam(5, s, 3, 6, "Yxz")
place(59443, 4, 0, 1, 0, "Zyx")
for x in (-2,0,2):
    place(48989, 71, x, 3, 6, "yzx")

stage("1701printer 2", """
Make a stepped foot with 3L, 9L and red 11L beams, holes vertical. Snap the lower grey block into the ends of the 3L and the upper blocks into holes 1, 3, 7 and 9 of the 9L. Pin the red ends up under the frames. Check all three beams share a centre.
Bygg en trinnfot av 3L, 9L og rød 11L med loddrette hull. Fest den nederste blokken i endene på 3L og de øvre i hull 1, 3, 7 og 9 på 9L. Fest de røde endene opp under rammene. Sjekk at alle bjelkene er sentrert.
Сделайте опору из 3L, 9L и красной 11L, отверстия вертикальны. Защёлкните нижний блок на концах 3L, верхние в отверстиях 1, 3, 7 и 9 балки 9L. Прикрепите края красной балки снизу к рамам. Проверьте центровку всех трёх балок.
Baue einen Stufenfuß aus 3L, 9L und rotem 11L mit senkrechten Löchern. Raste den unteren Block in die Enden des 3L und die oberen in Loch 1, 3, 7 und 9 des 9L ein. Stecke die roten Enden von unten an die Rahmen. Prüfe die gemeinsame Mitte.
""", (-.65,1.4,1))
for n,h in ((3,-2),(9,0),(11,2)):
    beam(n, 0, h, 10, "zyX", 4 if n==11 else 0)
for x,h in ((0,-1),(-3,1),(3,1)):
    place(48989, 71, x, h, 10, "zxy")
for s in sides:
    pin(5*s, 2.5, 10, "y")

stage("1701printer 19–31", """
Pin two long fingers to holes 8 and 9 of each 9L rail with the short bends descending. Put the 36-tooth gear on the left feed axle. Fit the 12-tooth gear above it in post hole 5 on the 4L stop axle. Their centres must be three holes apart.
Fest de to lange føringene i hull 8 og 9 i hver 9L-skinne med knekkene ned. Sett 36-tannshjulet på venstre mateaksel. Fest 12-tannshjulet over i hull 5 på 4L-stoppakselen. Sentrene skal ligge tre hullavstander fra hverandre.
Прикрепите направляющие к отверстиям 8 и 9 каждой рейки 9L изгибами вниз. Наденьте колесо 36 зубьев на левую ось подачи. Установите шестерню 12 зубьев над ним в отверстии 5 стойки на оси 4L с упором. Между центрами три шага.
Verbinde die Führungen mit Loch 8 und 9 jeder 9L-Schiene, Knicke nach unten. Setze das 36er-Rad auf die linke Vorschubachse. Setze das 12er darüber in Pfostenloch 5 auf die 4L-Anschlagachse. Der Achsabstand muss drei Raster betragen.
""", (-1,-.45,.32))
for s in sides:
    place(32271, 0, 3*s, 3, 9, "yXz")
    for z in (12,13):
        pin(3.5*s, 3, z)
place(32498, 0, -13, 1, 0, "Zyx")
axle(4, -13.5, 4, 0)
place(32270, 0, -13, 4, 0, "Zyx")

stage("1701printer 29–35", """
Fit the grey T blocks behind the upper bends. Join the two red 11L beams with the black 9L across their inner ends. Put the 5L stiffener on the left. Pin the vertical red beam at the left end and over the pinion axle. Check the crossbar stays level.
Sett de grå T-blokkene bak de øvre knekkene. Skjøt de røde 11L-bjelkene med svart 9L over de indre endene. Sett 5L-forsterkningen til venstre. Fest den loddrette røde bjelken ved venstre ende og på tannhjulsakselen. Sjekk at tverrbjelken er vannrett.
Установите серые Т-блоки за верхними изгибами. Соедините внутренние концы красных балок 11L чёрной 9L. Поставьте слева усилитель 5L. Закрепите вертикальную красную балку слева и наденьте на ось малой шестерни. Перекладина должна быть горизонтальной.
Setze die grauen T-Blöcke hinter die oberen Knicke. Verbinde die inneren Enden der roten 11L mit einem schwarzen 9L. Setze die 5L-Verstärkung links an. Stecke den roten senkrechten Träger links und auf die Ritzelachse. Prüfe die waagerechte Traverse.
""", front)
for s in sides:
    place(63869, 71, 12*s, 11, -3, "zyX")
    pin(11.5*s, 10, -3, "x")
    pin(12*s, 11, -2.5, "Z", 43093)
    beam(11, 7*s, 11, -2, "yzx", 4)
    for x in (2,4):
        pin(x*s, 11, -1.5, "z")
beam(9, 0, 11, -1)
beam(5, -10, 11, -1)
for x in (-9,-11):
    pin(x, 11, -1.5, "z")
place(42003, 4, -13, 12, 0, "zyX")
beam(11, -14, 9, 0, "zxy", 4)
pin(-14, 12, 0, "X", 6558)
pin(-14.5, 13, 0)
pin(-14, 11, 0, "X", 6558)
place(87082, 71, -13, 6, 0, "xyz")

stage("1701printer 36", """
Push the large feed motor onto the pinion shaft from the left, socket up. Engage its two rear lugs with the red stay. Check the gears roll freely and the connector faces away from the paper.
Skyv den store matemotoren inn på drevet fra venstre med kontakten opp. Fest de to øvre hullene til den røde støtten. Sjekk fri gange og at kontakten vender bort fra papiret.
Надвиньте большой мотор подачи на ось слева разъёмом вверх. Закрепите два верхних ушка на красной стойке. Проверьте свободный ход шестерён и доступ к разъёму вне пути бумаги.
Schiebe den großen Vorschubmotor von links auf die Ritzelachse, Buchse oben. Stecke seine zwei Laschen auf die rote Strebe. Prüfe freien Lauf und Abstand der Buchse zum Papier.
""",(-1,-.45,-.55))
place(95658, 15, -16, 4, 0, "xZy")
pin(-11.5, 7, 0)

# t is distance along the roller arms toward their free ends.
angle = -20.487315
def rocker(pid, color, x, h, t, axes="xyz"):
    a = radians(angle)
    place(pid, color, x, 5+h*cos(a)-t*sin(a), 4-h*sin(a)-t*cos(a), tilt(axes, angle))


stage("1701printer 3–6", """
Build the upper roller separately. Put a stopped 4L through the last hole of each 5L arm, then a yellow spacer, wheel and red socket. Point the arms toward the paper entry. Do the two hubs face out?
Bygg overvalsen separat. Før 4L med stopp gjennom siste hull i hver 5L-arm og sett på gul avstandshylse, hjul og rød kobling. La armene peke mot papirinnløpet. Vender navene ut?
Соберите верхний валик отдельно. Через крайние отверстия рычагов 5L вставьте оси 4L с упором, затем жёлтые втулки, колёса и красные муфты. Направьте рычаги к входу бумаги. Ступицы смотрят наружу?
Baue die obere Rolle getrennt. Schiebe je eine 4L mit Anschlag durch das letzte Loch eines 5L-Arms, dann gelbe Distanzhülse, Rad und roten Verbinder aufschieben. Richte die Arme zum Papiereinzug. Zeigen beide Naben nach außen?
""", (.55,-1,1), 8)
for s in sides:
    rocker(32316, 0, 10*s, 0, 2, "Yxz")
    rocker(87083, 72, 8.5*s, 0, 4, "xyz" if s>0 else "XyZ")
    rocker("4265c", 14, 9.25*s, 0, 4, "Zyx")
    for pid in (56145,44309):
        rocker(pid, 0, 8*s, 0, 4, "Zyx" if s>0 else "zyX")
    rocker(32034, 4, 6*s, 0, 4, "Zyx")

stage("1701printer 4–10", """
Link the wheels with two 5L axles and a middle socket. Slide the L beams over the shafts with their toes up. Tie the long ends with 6L and 7L axles, grey sleeves and end bushes. Line up both free ends of the arms at the pivots before pressing in the tan pins.
Koble hjulene med to 5L-aksler og en midtkobling. Tre L-bjelkene på med tærne opp. Bind de lange endene med 6L- og 7L-aksler, grå hylser og endefôringer. Rett inn begge frie armender før du trykker inn de lysebrune pinnene.
Соедините колёса двумя осями 5L и центральной муфтой. Наденьте балки Г-образными концами вверх. Стяните длинные концы осями 6L и 7L, серыми трубками и втулками. Перед установкой бежевых штифтов совместите оба рычага с опорами.
Kopple die Räder mit zwei 5L-Achsen und einer mittleren Muffe. Stecke die L-Träger mit den Füßen nach oben auf. Verbinde die langen Enden mit 6L- und 7L-Achsen, grauen Hülsen und Buchsen. Richte beide freien Armenden an den Lagern aus und stecke die beigen Stifte ein.
""", (-.55,-1,1), 8)
for s in sides:
    rocker(32073, 71, 3*s, 0, 4, "xyz")
    rocker(32526, 0, 2*s, 0, 1, "YXZ")
    rocker(32523, 0, 3*s, 0, 2, "Yxz")
    rocker(2780, 0, 2.5*s, 0, 2)
    rocker(62462, 71, 4.5*s, 0, 1)
    rocker(3713, 4, 6*s, 0, 1, "Zyx")

rocker(32034, 4, 0, 0, 4, "Zyx")
rocker(3706, 0, 3.5, 0, 1)
rocker(44294, 71, -3, 0, 1)
rocker(59443, 4, .5, 0, 1, "Zyx")
for x in (-1,0,1):
    rocker(60483, 0, x, 2, 5, "zxy")
rocker(43093, 1, 1.5, 2, 5, "XyZ")
rocker(32073, 71, 0, 1, 5)
rocker(2780, 0, -1.5, 2, 5)
rocker(3713, 4, -1, 0, 1, "Zyx")

stage("1701printer 36", """
Seat the tan pivots at the top of both small L supports. The upper and lower rollers should meet above the feed axis. Check by drawing paper through by hand. The exact rest angle depends on tyre compression.
Sett de lysebrune tappene øverst i begge små L-støtter. Valsene skal møtes over mateakselen. Trekk papir gjennom for hånd. Hvilevinkelen avhenger av hvor mye dekkene presses sammen.
Установите бежевые шарниры наверху малых угольников. Валки должны соприкасаться над осью подачи. Протяните бумагу рукой. Угол зависит от сжатия шин.
Setze die beigen Drehstifte oben in die kleinen Winkelstützen. Die Rollen sollen sich über der Vorschubachse berühren. Ziehe Papier von Hand durch. Der Ruhewinkel hängt von der Reifenverformung ab.
""", front)
# Unloaded tyre diameter 108 LDU. Allow 5.4 pitches vertically before seating.
assert abs(5 - 4*sin(radians(angle)) - 6.4) < .001
for s in sides:
    pin(s*11, 5, 4, "x" if s<0 else "X", 32556)

stage("1701printer 53–57", """
Build the bed upside down. Pin the T at the middle of the 15L. Overlap the two bent extensions by four holes. Fit red cross blocks at the ends, bores vertical. Run an 8L stop axle between the angled red sockets. Check for equal overhang.
Bygg platen opp ned. Fest T-en midt på 15L. La de bøyde forlengelsene overlappe fire hull. Monter røde kryssblokker ytterst med loddrette hull. Før en 8L-stoppaksel mellom vinkelkoblingene. Sjekk likt overheng.
Собирайте стол снизу. Закрепите Т-балку в центре 15L. Наложите гнутые удлинители с перекрытием на четыре отверстия. Поставьте красные блоки на краях вертикальными отверстиями вверх. Соедините угловые муфты осью 8L с упором. Сравните свесы.
Baue den Tisch kopfüber. Stecke das T mittig an den 15L. Überlappe die Winkelenden um vier Löcher. Setze rote Querblöcke außen mit senkrechten Bohrungen ein. Schiebe die 8L-Anschlagachse durch beide Winkelverbinder. Prüfe gleichen Überstand.
""", (.4,1,-1), 11)
beam(15, 0, 3, -5)
place(60484, 0, 0, 1, -6, "xzY")
for x in (-1,1):
    pin(x, 3, -5.5, "z")
for s in sides:
    place(32271, 0, 4*s, 3, -6, "YzX" if s<0 else "YZx")
    beam(5, 7*s, 3, -4)
    for x in (5,6,7):
        pin(x*s, 3, -5, "z", 6558)
    place(42003, 4, 9*s, 3, -5, "Yxz" if s<0 else "YXZ")
    place(6536, 4, 10*s, 3, -7, "YXZ")
    pin(9*s, 3, -4.5, "z")
    place(32192, 4, 3*s, 3, -3, "xYZ")
    pin(3*s, 3, -4.5, "z", 43093)
axle(8, -.5, 3, -3, "X")
bush(-4, 3, -3)

stage("1701printer 58–61", """
Face the colour lens up at the centre of the sheet. Trap its two base holes between the red block and a 3 × 5 L. Point both blade guides rearwards with the smooth edge up. Slide a half sheet over the lens to check the path.
Rett fargesensoren opp midt under arket. Fest de to hullene mellom rød blokk og en 3 × 5 L. Vend begge sverdføringene bakover med glatt kant opp. Skyv et halvt ark over linsen.
Поверните линзу датчика цвета вверх по центру листа. Зажмите два отверстия между красным блоком и уголком 3 × 5. Установите клинки назад гладкой кромкой вверх. Проведите половиной листа над линзой.
Richte den Farbsensor mittig unter dem Papier nach oben. Befestige die zwei Löcher zwischen rotem Block und 3 × 5-Winkel. Richte beide Klingen mit glatter Kante oben nach hinten. Schiebe ein halbes Blatt über die Linse.
""", (.65,-.65,-1), 11)
for s in sides:
    place("98568p02", 4, s*3, 2.5, -5.5, "XYz")
    for z in (-5,-7):
        pin(s*10, 2.5, z, "Y", 43093)
place(95650, 15, 0, 0, -7, "Xzy")
place(42003, 4, -1, 0, -7, "Zyx")
place(32526, 0, 1, -1, -7, "XZY")
for h in (-1,1):
    pin(0, h, -7, "x", 6558)
axle(2, -.5, 0, -7)

stage("1701printer 68–72", """
Turn the bed upright. Stand both 5 × 11 frames on edge along the paper path, hole rows below the outer blocks. Pin the elbows from outside and lock the front feet to the lower rails. Check that the colour lens is level with the guide.
Snu platen rett vei. Sett 5 × 11-rammene på høykant langs papirbanen, hullradene under ytterblokkene. Fest vinklene utenfra og lås føttene til de nedre skinnene. Linsen skal ligge på høyde med føringen.
Переверните стол. Поставьте рамы 5 × 11 на ребро вдоль пути бумаги отверстиями под крайние блоки. Закрепите уголки снаружи и соедините ножки с нижними рейками. Линза должна быть на уровне направляющих.
Drehe den Tisch um. Stelle die 5 × 11-Rahmen hochkant längs der Papierbahn unter die äußeren Blöcke. Stecke die Winkel von außen an und verbinde die Füße mit den unteren Schienen. Prüfe die Höhe der Linse zur Führung.
""", rear)
for s in sides:
    place(64178, 71, 10*s, 0, -7, "Yxz")
    place(32009, 0, 11*s, 2, -10, "zxy")
    beam(13, 12*s, 10, -11, "Yxz")
    pin(s*11.5, 10, -10, "x" if s<0 else "X", 43093)
    pin(s*10.5, 7, -10)
    pin(s*10.5, 8, -10)
    pin(s*11, -2, -8, "x" if s<0 else "X", 32054)
    pin(s*11, -2, -4, "x" if s<0 else "X", 32054)
    place(32271, 0, 10*s, 10, -10, "zxy")
    pin(s*10.5, 4, -10)
    pin(s*10.5, 9, -10, "X" if s>0 else "x", 43093)

stage("1701printer 62–65", """
Build the lift with the medium motor socket facing back. Insert the 4L axle, worm and grey end bearing. Pass the 8L shaft sideways through the 24-tooth gear two pitches above the worm. Check mesh with a slow hand turn before closing the outer brace.
Bygg løftet med kontakten på medium-motoren bakover. Sett inn 4L-aksel, snekkeskrue og grått endelager. Før 8L-akselen på tvers gjennom 24-tannshjulet to hullavstander over skruen. Drei langsomt for hånd før ytre støtte monteres.
Соберите подъёмник разъёмом среднего мотора назад. Установите ось 4L, червяк и серую опору. Проведите ось 8L поперёк через колесо 24 зуба на два шага выше червяка. Перед закрытием опоры проверьте зацепление рукой.
Baue den Hub mit der Buchse des mittleren Motors nach hinten. Setze 4L-Achse, Schnecke und graues Endlager ein. Schiebe die 8L-Welle quer durch das 24er-Rad zwei Raster über der Schnecke. Prüfe den Eingriff von Hand, bevor du die äußere Strebe schließt.
""", (-1,-.4,-.4),14)
place(99455, 15, -14, 2, -10.5, "xYZ")
axle(4, -14, 2, -9.5, "z")
place(4716, 71, -14, 2, -9)
place(87082, 71, -14, 2, -7.5, "xZy")
place(3648, 72, -14, 4, -9, "Zyx")
axle(8, -13, 4, -9, "X")
for x in (-16,-12):
    beam(7, x, 4, -12, "Yxz")
    if x == -16:
        place(32271, 0, x, 1, -14, "yXz")
    else:
        place(32140, 0, x, 1, -11, "Yxz")
    pin(x+.5 if x==-16 else x-.5, 1, -11)
    pin(x+.5 if x==-16 else x-.5, 4, -12)
    pin(x+.5 if x==-16 else x-.5, 4, -14)
place(60483, 0, -15, 1, -7.5, "zXY")
axle(3, -16, 1, -7.5)

stage("1701printer 65–74", """
Mount the lift outside the left frame. Join the long transverse shafts above the blades with a red sleeve. Use a red crank on each side with both free eyes above the shaft. Check the cranks are parallel before attaching the carriage.
Fest løftet utenpå venstre ramme. Skjøt de lange tverrakslene over sverdene med en rød hylse. Sett en rød sveiv på hver side med frie hull opp. Sjekk at sveivene er parallelle før vognen monteres.
Прикрепите подъёмник снаружи левой рамы. Соедините длинные валы над клинками красной муфтой. На обе стороны наденьте красные кривошипы отверстиями вверх. До монтажа каретки проверьте параллельность.
Befestige den Hub außen am linken Rahmen. Kopple die langen Querwellen über den Klingen mit der roten Hülse. Setze je eine rote Kurbel mit den freien Löchern oben auf. Prüfe die Parallelität vor Einbau des Schlittens.
""", rear)
place(59443, 4, 1, 4, -9, "Zyx")
axle(9, -3.5, 4, -9)
axle(8, 5, 4, -9)
place(32034, 4, -7, 4, -9, "Zyx")
for s in sides:
    place(42003, 4, 9*s, 5, -9, "XYz")
    if s>0:
        bush(8*s, 4, -9)
    for h in (5,6):
        pin(s*10.5, h, -10)
    if s>0:
        pin(s*10, 9, -8, "x", 6558)
    else:
        pin(s*10.5, 9, -8)
    for h in (5,6):
        pin(s*9, h, -8.5, "z")

stage("1701printer 39–44", """
Start the carriage with the rear 13L beam, holes facing you. Pin the 5L and 7L extensions behind it. Use L brackets and grey four-pin blocks at both ends to support the lower 15L. Check that the bottom beam is parallel and its holes face up.
Start vognen med bakre 13L med hullene mot deg. Fest 5L og 7L bak. Bruk L-vinkler og grå blokker med fire pinner i begge ender til nedre 15L. Sjekk at den er parallell med hullene opp.
Начните каретку с задней балки 13L отверстиями к себе. Закрепите сзади 5L и 7L. Установите по краям уголки и серые блоки с четырьмя штифтами для нижней 15L. Проверьте параллельность и ориентацию отверстий вверх.
Beginne den Schlitten mit dem hinteren 13L, Löcher zu dir. Stecke 5L und 7L hinten an. Befestige den unteren 15L mit Winkeln und grauen Vierstiftblöcken an beiden Enden. Er soll parallel liegen, Löcher nach oben.
""", (.55,-.65,1),16)
beam(13, 0, 9, -8)
beam(7, -6, 9, -9)
beam(5, 7, 9, -9)
for s in sides:
    for x in (5,6):
        pin(x*s, 9, -8, "Z", 6558)
    place(32140, 0, 8*s, 6, -8, "xzY" if s<0 else "XZY")
    pin(8*s, 6, -7.5, "z", 43093)
    place(6536, 4, 8*s, 6, -7, "zxy" if s>0 else "zXY")
    pin(7*s, 6.5, -7, "y")
    beam(5, 5*s, 7, -7, "zyX")
    for x in (3,6):
        pin(s*x, 6.5, -7, "y")
    place(48989, 71, 9*s, 9, -8, "Yxz")
    place(32140, 0, 11*s, 9, -7, "YzX" if s>0 else "YZx")
    place(32138, 71, 8*s, 8.5, -10, "zyX")
beam(15, 0, 6, -7, "zyX")

stage("1701printer 44–47", """
Pass the 5L shaft through the middle hole and the 36-tooth gear. Place the pinion on the long stop shaft three holes to the left. Close with the second 13L. Fit the short carriers in front. Spin the shaft and watch the gap at both ends.
Før 5L-akselen gjennom midten og 36-tannshjulet. Sett drevet på den lange stoppakselen tre hull til venstre. Lukk med den andre 13L. Monter de korte støttene foran. Drei akselen og se etter klaring.
Вставьте ось 5L в середину и колесо 36 зубьев. Малую шестерню на длинной оси с упором поставьте на три отверстия левее. Закройте второй 13L. Установите короткие опоры спереди. Поверните ось и проверьте зазоры.
Schiebe die 5L-Achse durch die Mitte und das 36er-Rad. Setze das Ritzel auf die lange Anschlagachse drei Löcher links. Schließe mit dem zweiten 13L und befestige die kurzen Stützen vorne. Drehe die Achse und prüfe das Spiel.
""", (-.65,-.6,1),16)
place(32498, 0, 0, 9, -7)
place(32270, 0, -3, 9, -7)
axle(5, 0, 9, -5, "z")
axle(8, -3, 9, -9.5, "Z")
beam(13, 0, 9, -6)
place(32140, 0, 2, 9, -5, "YZx")
for x in (3,4):
    pin(x,9,-5.5,"z")
place(60483, 0, 2, 9, -4, "xZy")
axle(2, 2, 9, -4.5, "z")
place(60483, 0, 1, 11, -4, "xZy")
axle(2, 1, 11, -4.5, "z")
pin(1, 10, -4.5, "z", 43093)
pin(2, 8, -4.5, "z", 43093)
for s in sides:
    place(32271, 0, s*1.5, 11, -5, "Xzy" if s<0 else "xZy")

stage("1701printer 48–50", """
Trap the sliding 15L rails on either side of two grey spacers, pins in the end holes. Put both large rubber rings on the pulleys and slide them onto the central shaft. Add the two small tyres on smooth pins below. Check that the rail rolls sideways without tipping.
Lås to 15L-skinner på hver side av de grå avstandsstykkene, pinner i endehullene. Sett gummiringer på skivene og tre dem på midtakselen. Fest småhjulene på glatte pinner under. Skinnen skal gå sidelengs uten å vippe.
Соедините скользящие рейки 15L через серые проставки крайними отверстиями. Наденьте резинки на шкивы и установите их на центральную ось. Малые колёса поставьте снизу на гладкие штифты. Рейка должна двигаться поперёк без перекоса.
Verbinde die 15L-Schienen an den Endlöchern über graue Abstandhalter. Ziehe Gummiringe auf beide Scheiben und schiebe sie auf die Mittelachse. Setze die kleinen Räder unten auf glatte Stifte. Die Schiene soll seitlich ohne Kippen laufen.
""", front,16)
for z in (-4,-2):
    beam(15, 0, 6.5, z)
for x in (-7,7):
    place(87082, 71, x, 6.5, -3, "zyX")
for z in (-3.25,-2.75):
    place(4185, 71, 0, 9, z)
    place(70162, 0, 0, 9, z)
for s in sides:
    pin(1.5*s,5,-4.5,"z",3673)
    place(42610, 71, 1.5*s,5,-4)
    place(50945, 0, 1.5*s,5,-4)

stage("1701printer 37–38", """
Pin the red jaw to the middle of the moving rail. Stack the two short L pieces with a 3L axle at the right and the grey pin eye at the left. Fit the three ball studs outside. Loop the elastic around them, leaving the opening free for a gel pen.
Fest den røde kjeven midt på skinnen. Legg de korte L-delene over hverandre med 3L-aksel til høyre og grått øye til venstre. Sett inn de tre kulepinnene utenpå. Tre strikken rundt dem og la åpningen til gelpennen være fri.
Закрепите красный зажим в середине рейки. Соедините короткие уголки осью 3L справа и серой проушиной слева. Вставьте три шаровых штифта снаружи. Обведите их резинкой, оставив проём для гелевой ручки.
Stecke die rote Backe mittig an die Schiene. Verbinde die kurzen Winkel rechts mit einer 3L-Achse, links mit der grauen Öse. Stecke drei Kugelstifte außen ein. Lege das Gummiband herum und lasse die Öffnung für den Gelstift frei.
""", (-.55,-.95,1),19)
place(42003, 4, 2, 6.5, -1, "Yxz")
for x in (2,3):
    pin(x,6.5,-1.5,"z")
axle(3, 1, 6.5,-1,"y")
for h in (5.5,7.5):
    place(32140, 0, 1,h,-1,"zyX")
place(87082, 71, -2,6.5,0, "yzx")
place(42003, 4, -2,6.5,-1,"zxy")
for x in (-2,-1):
    pin(x,6.5,-1,"y",6558)
place(6628, 0, 0,8,-1, "yxZ")
place(6628, 0, 0,5,-1, "Yxz")
place(6628, 0, -2,6.5,.5, "Zyx")

stage("1701printer 51–52", """
Click the clip onto the rail. Slip the large motor onto the back of the 12-tooth shaft with its cable socket to the right. Engage the blue pins through the two rear motor lugs. Check rail clearance over the lens before securing the frame.
Fest klemmen på skinnen. Tre den store motoren på baksiden av drevet med kontakten til høyre. Trykk blå pinner gjennom begge motorfestene. Sjekk klaringen over linsen før du låser rammen.
Защёлкните зажим. Сзади наденьте большой мотор на ось малой шестерни разъёмом вправо. Вставьте синие штифты через оба крепления мотора. До фиксации рамы проверьте зазор над линзой.
Raste die Klemme ein. Schiebe den großen Motor von hinten auf die Ritzelachse, Buchse nach rechts. Drücke die blauen Stifte durch beide Motorlaschen. Prüfe den Abstand zur Linse vor dem Fixieren des Rahmens.
""", (.4,-.6,-1),16)
place(95658, 15, -3, 9, -11, "zyX")
for s in sides:
    pin(s*8, 9, -8.5, "z", 43093)
    pin(s*8, 7, -7.5, "z")

stage("1701printer 74–76", """
Lower the carriage between the two 13L side rails. Secure the rear pivots before fitting the remaining red retaining pins. Check the pen tip can rise above the sheet. The crank angle and pin depths here are inferred.
Senk vognen mellom 13L-sideskinnene. Fest de bakre dreiepunktene før de røde låsepinnene monteres. Sjekk at pennespissen kan løftes over arket. Sveivvinkel og pinnedyp er antatt.
Опустите каретку между боковыми рейками 13L. Сначала закрепите задние шарниры, затем красные фиксаторы. Проверьте подъём пера над бумагой. Угол кривошипа и глубина штифтов предположительны.
Senke den Schlitten zwischen die 13L-Seitenschienen. Befestige zuerst die hinteren Drehpunkte, dann die roten Sicherungsstifte. Prüfe, ob sich die Spitze vom Blatt hebt. Kurbelwinkel und Einstecktiefen sind geschätzt.
""", (.9,-.65,-1))
for s in sides:
    for z in (-8,-6):
        pin(s*11, 2, z, "x" if s<0 else "X", 32054)

stage("1701printer 66", """
On the separate EV3 unit put four black pins into the outer holes of the battery cover. Fit a 7L and a 9L across the ends. Pin the upright to the left side at holes 1 and 3 by the numbered sockets. Check both feet sit flat.
Sett fire svarte pinner i de ytre hullene på batteridekselet. Fest en 7L og en 9L på tvers. Fest stolpen til venstre i hull 1 og 3 ved de nummererte portene. Begge føttene skal stå flatt.
Вставьте четыре чёрных штифта в крайние отверстия крышки EV3. Закрепите поперёк 7L и 9L. Прикрепите стойку слева в отверстия 1 и 3 у цифровых портов. Обе опоры должны стоять ровно.
Setze vier schwarze Stifte in die äußeren Löcher des EV3-Batteriedeckels. Stecke 7L und 9L quer auf. Befestige die Stütze links an Loch 1 und 3 bei den nummerierten Buchsen. Beide Füße sollen flach aufliegen.
""",(-1,1,.55),22)
place(95646,15,-24,3,5,"XyZ")
for z in (-1,11):
    for x in (-27,-21):
        pin(x,-1.5,z,"y")
beam(7,-24,-2,-1,"zyX")
beam(9,-24,-2,11,"zyX")
beam(7,-29,1,9,"zxy")
for h in (1,3):
    pin(-29,h,9,"X",6558)

stage("1701printer 67", """
Pin the touch sensor to the upright with the red plunger pointing up. Add the T foot under it. Push the 2L axle into the plunger and cap it with a rubber-rimmed pulley and tan gear. Tap the key gently and check it springs back.
Fest trykksensoren med rød knapp opp og T-fot under. Sett 2L-akselen i knappen og monter skiven med gummiring og lysebrunt tannhjul. Trykk lett og sjekk at tasten fjærer tilbake.
Закрепите датчик касания кнопкой вверх, под ним Т-опору. Вставьте в кнопку ось 2L, наденьте шкив с резиновым ободом и бежевую шестерню. Нажмите и проверьте возврат клавиши.
Befestige den Tastsensor mit dem roten Taster oben und dem T-Fuß darunter. Stecke die 2L-Achse ein, darauf die Scheibe mit Gummiring und das beige Zahnrad. Prüfe, ob die Taste zurückfedert.
""",(-.75,-.7,1),22)
place(95648,15,-30,2,9,"xZy")
place(60484,0,-30,0,9,"zxy")
for h in (-1,0):
    pin(-29.5,h,9)
axle(2, -30,6,11,"y")
place(4185, 71,-30,6.25,11,"xZy")
place(70162,0,-30,6.25,11,"xZy")


stage("1701printer 77", """
Set the key left of the feed motor. Route cables clear of the carriage. For the original design use A traverse, B feed, C lift, 1 key and 4 colour. Insert a gel pen and half a Letter sheet. With power off, check the tip just reaches the paper at the low stop.
Sett nøkkelen til venstre for matemotoren. Hold kablene unna vognen. Originalen bruker A sideveis, B mating, C løft, 1 tast og 4 farge. Sett inn gelpenn og et halvt Letter-ark. Uten strøm skal spissen så vidt nå arket i nedre stilling.
Поставьте ключ слева от подачи. Отведите кабели от каретки. У автора A ход каретки, B подача, C подъём, 1 ключ, 4 цвет. Вставьте гелевую ручку и половину листа Letter. Без питания проверьте касание бумаги в нижней точке.
Stelle die Taste links vom Vorschub auf. Halte die Kabel vom Schlitten fern. Im Original gilt A Querfahrt, B Vorschub, C Hub, 1 Taste und 4 Farbe. Setze Gelstift und ein halbes Blatt Letter ein. Stromlos soll die Spitze unten gerade das Papier berühren.
""", front)
place(32198,19,-30,6.75,11,"xzY")
# The telegraph key is a cabled console, not pinned to the feed tower.
save("Telegraph and Printer", "https://jkbrickworks.com/telegraph-machine-and-printer/", front)
