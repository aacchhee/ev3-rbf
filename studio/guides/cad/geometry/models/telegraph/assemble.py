"""Independent static reconstruction in stud coordinates. Run with Python 3.11+."""
from pathlib import Path
from math import acos, degrees, cos, sin, radians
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
    if 14 <= len(notes) <= 15:
        h += 2
        z -= 4
    if 16 <= len(notes) <= 20:
        z -= 3
    if len(notes) == 19:
        h += .15  # jaw follows the sliding rail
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


def turn_z(axes, angle):
    c, b = cos(radians(angle)), sin(radians(angle))
    m = basis(axes)
    return (*(c*i-b*k for i,k in zip(m[:3],m[3:6])),
            *(b*i+c*k for i,k in zip(m[:3],m[3:6])),*m[6:])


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
Lay both 5 × 7 frames flat. Pin the long sides at the middle hole and two holes back. Pass the axles through post hole 2. Seat the half bushes outside the hubs with the spokes facing out. Check each hub turns.
Legg begge 5 × 7-rammer flatt. Fest langsidene i midten og to hull bak. Tre akslene gjennom hull 2 i stolpen. Sett halvforingene utenfor navene med eikene ut. Sjekk at hvert nav roterer.
Положите рамы 5 × 7 плашмя. Скрепите длинные стороны в центре и на два отверстия сзади. Вставьте оси во вторые отверстия стоек. Наденьте полувтулки снаружи ступиц, спицы наружу. Проверьте вращение.
Lege beide 5 × 7-Rahmen flach hin. Verbinde die Längsseiten mittig und zwei Löcher dahinter. Führe die Achsen durch Loch 2 der Pfosten. Setze die Halbbuchsen außen an die Naben, Speichen nach außen. Prüfe den Lauf.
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
Join the two 6L inner axles with the red sleeve. Slip two yellow half bushes onto each. Fit the bearings and red No. 2 sockets. Stack the three grey blocks with the middle block one hole forward. The four pins on each side must enter different holes of the 5L.
Skjøt de to indre 6L-akslene med den røde hylsen. Tre på to gule halvforinger på hver. Sett på lagrene og røde nr. 2. Forskyv den midtre grå blokken ett hull frem. De fire tappene på hver side går i hvert sitt hull i 5L.
Соедините внутренние оси 6L красной муфтой. Наденьте по две жёлтые полувтулки, опоры и красные соединители № 2. Средний серый блок сдвиньте на одно отверстие вперёд. Четыре штифта с каждой стороны должны входить в разные отверстия 5L.
Kopple die inneren 6L-Achsen mit der roten Hülse. Stecke je zwei gelbe Halbbuchsen, Lager und rote Nr. 2 auf. Versetze den mittleren grauen Block um ein Loch nach vorn. Die vier Stifte je Seite müssen in verschiedene Löcher des 5L greifen.
""", front)
for s in sides:
    place(32034, 4, s*6, 1, 0, "Zyx")
    axle(6, s*3, 1, 0)
    bush(s*1.75, 1, 0, half=True)
    bush(s*2.25, 1, 0, half=True)
    place(32348, 0, 4*s, -2, 0, "zXY")
    place(32009, 0, 3*s, 3, 0, "yxZ")
    pin(3.5*s, -1, 0, "X" if s > 0 else "x", 43093)
    beam(5, s, 3, 6, "Yxz")
place(59443, 4, 0, 1, 0, "Zyx")
for x in (-2,0,2):
    place(48989, 71, x, 3, 5 if x else 6, "yzx")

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
# Half a 12-tooth pitch places a tooth opposite the other gear's gap.
place(87083, 72, -13.4, 4, 0, tilt("xyz",15))
place(32270, 0, -13, 4, 0, tilt("Zyx",15))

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
    rocker(87083, 72, 8.6*s, 0, 4, "xyz" if s>0 else "XyZ")
    rocker("4265c", 14, 9.25*s, 0, 4, "Zyx")
    for pid in (56145,44309):
        rocker(pid, 0, 8*s, 0, 4, "zyX" if s>0 else "Zyx")
    rocker(32034, 4, 6*s, 0, 4, "Zyx")

stage("1701printer 4–10", """
Join the wheel axles to the central red No. 2 with two grey 5L shafts. Use the short 2 × 4 L beams with the cross holes on the rear tie shaft. Retain both sleeve ends with red bushes. Check that the two outer arms share a pivot line.
Koble hjulakslene til midtre røde nr. 2 med to grå 5L. Bruk korte 2 × 4-vinkler med krysshull på bakre tverraksel. Lås hylsene med røde foringer. Sjekk at ytre armer har felles dreieakse.
Соедините колёса с центральной красной деталью № 2 двумя серыми осями 5L. Наденьте уголки 2 × 4 крестовыми отверстиями на задний вал. Закрепите муфты красными втулками. Сверьте соосность наружных рычагов.
Verbinde die Radachsen über zwei graue 5L mit der roten Nr. 2 in der Mitte. Schiebe die kurzen 2 × 4-Winkel mit den Kreuzlöchern auf die hintere Querachse. Sichere die Hülsen mit roten Buchsen. Prüfe die gemeinsame Drehachse.
""", (-.55,-1,1), 8)
for s in sides:
    rocker(32073, 71, 3*s, 0, 4, "xyz")
    rocker(32140, 0, 2*s, 0, 1, "YXZ")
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
axle(8, -.6, 3, -3, "X")
bush(-4, 3, -3)

stage("1701printer 58–61", """
Attach the red 3L block to the upright T with two black pins. Slide the 2L axle through its cross hole and the colour sensor. Point the lens up. Close the far side with a 3 × 5 angle and two more black pins. Fit the blades and check the sheet covers the lens.
Fest den røde 3L til stående T med to svarte tapper. Før 2L-akselen gjennom krysshullet og fargesensoren. Vend linsen opp. Lukk med 3 × 5 og to svarte tapper. Monter bladene og sjekk at arket dekker linsen.
Прикрепите красный блок 3L к стойке Т двумя чёрными штифтами. Проведите ось 2L через крестовое отверстие и датчик цвета линзой вверх. Закройте бок уголком 3 × 5 и двумя чёрными штифтами. Установите лопасти. Лист должен закрывать линзу.
Befestige den roten 3L am stehenden T mit zwei schwarzen Stiften. Führe die 2L-Achse durchs Kreuzloch und den Farbsensor, Linse nach oben. Schließe die Seite mit dem 3 × 5-Winkel und zwei schwarzen Stiften. Lege die Blätter an. Das Papier soll die Linse bedecken.
""", (.65,-.65,-1), 11)
for s in sides:
    place("98568p02", 4, s*3, 2.5, -5.5, "XYz")
    for z in (-5,-7):
        pin(s*10, 2.5, z, "Y", 43093)
place(42003, 4, 0, 1, -7, "XYz")
for h in (1,2):
    pin(0, h, -6.5, "z")
axle(2, .5, 0, -7)
place(95650, 15, 1, 0, -7, "Xzy")
place(32526, 0, 2, 2, -7, "ZXy")
for h in (-1,1):
    pin(1.5, h, -7, "x")

stage("1701printer 68–72", """
Turn the bed upright. Stand both 5 × 11 frames on edge along the paper path, hole rows below the outer blocks. Pin the elbows from outside and lock the front feet to the lower rails. Check that the colour lens is level with the guide.
Snu platen rett vei. Sett 5 × 11-rammene på høykant langs papirbanen, hullradene under ytterblokkene. Fest vinklene utenfra og lås føttene til de nedre skinnene. Linsen skal ligge på høyde med føringen.
Переверните стол. Поставьте рамы 5 × 11 на ребро вдоль пути бумаги отверстиями под крайние блоки. Закрепите уголки снаружи и соедините ножки с нижними рейками. Линза должна быть на уровне направляющих.
Drehe den Tisch um. Stelle die 5 × 11-Rahmen hochkant längs der Papierbahn unter die äußeren Blöcke. Stecke die Winkel von außen an und verbinde die Füße mit den unteren Schienen. Prüfe die Höhe der Linse zur Führung.
""", rear)
for s in sides:
    place(64178, 71, 10*s, 0, -7, "Yxz")
    place(32009, 0, 11*s, 2, -13, "zxy")
    beam(13, 12*s, 10, -11, "Yxz")
    pin(s*11.5, 10, -13, "x" if s<0 else "X", 43093)
    pin(s*10.5, 7, -13)
    pin(s*10.5, 8, -13)
    pin(s*11, -2, -6, "x" if s<0 else "X", 32054)
    pin(s*11, -2, -4, "x" if s<0 else "X", 32054)
    place(32271, 0, 10*s, 10, -13, "zxy")
    pin(s*10.5, 4, -13)
    if s > 0:
        pin(s*10.5, 9, -13)

stage("1701printer 62–65", """
Use a 5L here in place of the short stop axle. Push its end one pitch into the medium motor. Add the worm and grey end bearing. Pin the 3L stay to the small L and onto the bearing. Run the 8L through the 24-tooth gear two pitches above the worm. Turn by hand.
Bruk en 5L her i stedet for den korte stoppakselen. Før den ett hull inn i mellomstor motor. Legg til snekke og grått endelager. Fest 3L til den lille L-en og lageret. Før 8L gjennom 24-tannshjulet to hull over snekken. Drei for hånd.
Вместо короткой оси с упором возьмите 5L. Введите конец на один шаг в средний мотор. Наденьте червяк и серую опору. Свяжите опору с малым уголком балкой 3L. Пропустите 8L через колесо на 24 зуба двумя шагами выше червяка. Проверните рукой.
Nimm hier eine 5L anstelle der kurzen Anschlagachse. Stecke sie eine Noppe tief in den mittleren Motor. Ergänze Schnecke und graues Endlager. Verbinde das Lager über die 3L mit dem kleinen Winkel. Führe die 8L durch das 24er-Rad zwei Löcher über der Schnecke. Drehe von Hand.
""", (-1,-.4,-.4),14)
place(99455, 15, -14, 2, -10.5, "xYZ")
axle(5, -14, 2, -9, "z")
place(4716, 71, -14, 2, -9)
place(87082, 71, -14, 2, -7, "xZy")
beam(3, -13, 2, -7, "Yxz")
pin(-12.5, 2, -8)
place(3648, 72, -14, 4, -9, "Zyx")
axle(8, -10.6, 4, -9, "X")
for x in (-16,-12):
    beam(7, x, 4, -12, "Yxz")
    if x == -16:
        place(32271, 0, x, 1, -14, "yXz")
    else:
        place(32140, 0, x, 1, -11, "Yxz")
    if x == -12:
        pin(-12.5, 1, -11, "x", 43093)
    else:
        pin(-15.5, 1, -11)
    pin(x+.5 if x==-16 else x-.5, 4, -12)
    pin(x+.5 if x==-16 else x-.5, 4, -14)
place(60483, 0, -15, 1, -8, "zXY")
axle(3, -16, 1, -8)

stage("1701printer 65–74", """
Slide both cranks onto the lift shaft before closing the couplers. Bring the 9L shaft to the left No. 2, then the right 8L to the sleeve. Check each crank is eight holes from the centre, both round holes above the shaft. Leave them free for step 21.
Tre begge sveivene inn før skjøting. Før 9L til venstre nr. 2 og høyre 8L til hylsen. Sjekk at sveivene står åtte hull fra midten med begge runde hull over akselen. Hold dem fri til trinn 21.
До соединения валов наденьте оба кривошипа. Соедините 9L слева с № 2, правую 8L с муфтой. От центра до каждого кривошипа восемь шагов, оба отверстия сверху. Оставьте их свободными до шага 21.
Schiebe beide Kurbeln vor dem Koppeln auf. Führe die 9L links in Nr. 2 und die rechte 8L in die Hülse. Jede Kurbel sitzt acht Löcher von der Mitte entfernt, beide Rundlöcher oben. Halte sie für Schritt 21 frei.
""", rear)
place(59443, 4, 3.5, 4, -9, "Zyx")
axle(9, -1, 4, -9)
axle(8, 7.6, 4, -9)
place(32034, 4, -6, 4, -9, "Zyx")
for s in sides:
    place(42003, 4, 8*s, 5, -9, "XYz")
    if s>0:
        bush(7*s, 4, -9)
    pin(s*10.5, 3, -9)
    pin(s*11.5, 8, -4, "X" if s>0 else "x", 43093)
    pin(s*11.5, 8, -1)

stage("1701printer 39–44", """
Bridge the 13L with the 7L on the left and the 5L on the right. Put the 3 × 5 elbows upright. Capture each grey four-pin block between the long elbow and the short 2 × 4. Tie the lower 15L to both 5L beams with two pins per side. Check the grey double pins face the cranks.
Legg 7L til venstre og 5L til høyre bak 13L. Reis 3 × 5-vinklene. Sett hver grå blokk med fire tapper mellom lang vinkel og kort 2 × 4. Fest nedre 15L til 5L med to tapper på hver side. Sjekk at dobbelttappene vender mot sveivene.
Сзади балки 13L поставьте 7L слева и 5L справа. Поставьте вертикально уголки 3 × 5. Зажмите каждый серый блок с четырьмя штифтами между длинным уголком и коротким 2 × 4. Скрепите нижнюю 15L с балками 5L двумя штифтами с каждой стороны. Двойные штифты должны смотреть на кривошипы.
Setze hinter den 13L links den 7L und rechts den 5L. Stelle die 3 × 5-Winkel auf. Fasse die grauen Vierstiftblöcke zwischen den langen Winkeln und den kurzen 2 × 4 ein. Verbinde den unteren 15L mit beiden 5L durch je zwei Stifte. Die Doppelstifte weisen zu den Kurbeln.
""", (.55,-.65,1),16)
beam(13, 0, 9, -8)
beam(7, -6, 9, -9)
beam(5, 6, 9, -9)
for s in sides:
    for x in ((4,6) if s>0 else (5,6)):
        pin(x*s, 9, -9 if s>0 else -8, "Z", 6558)
    place(32526, 0, 8*s, 6, -8, "xzY" if s>0 else "XZY")
    pin(8*s, 6, -7.5, "z", 43093)
    place(6536, 4, 8*s, 6, -7, "zxy" if s>0 else "zXY")
    pin(9*s, 6.5, -7, "y")
    beam(5, 7*s, 7, -7, "zyX")
    for x in (5,7):
        pin(s*x, 6.5, -7, "y")
    place(48989, 71, 9*s, 10, -7, "Yxz")
    place(32140, 0, 11*s, 10, -6, "YzX" if s>0 else "YZx")
    place(32138, 71, 8*s, 7.5, -9, "zyX")
beam(15, 0, 6, -7, "zyX")

stage("1701printer 44–47", """
Fit the 36-tooth gear on the middle 5L shaft. Put the pinion three holes left, teeth facing gaps. Close with the second 13L. Join each bent arm to its short support through the top two holes. Hang both from hole 3 with the black pins in step 20.
Sett 36-tannshjulet på midtre 5L. Sett drevet tre hull til venstre med tenner mot mellomrom. Lukk med den andre 13L. Koble hver vinkelarm til kort støtte gjennom de to øverste hullene. Heng dem i hull 3 med de svarte pinnene i trinn 20.
Наденьте колесо на 36 зубьев на среднюю ось 5L. На три отверстия левее поставьте малую шестерню, зубья напротив впадин. Закройте второй 13L. Соедините гнутые рычаги с опорами через два верхних отверстия. В шаге 20 подвесьте их за третье на чёрных штифтах.
Setze das 36er-Rad auf die mittlere 5L-Achse. Setze das Ritzel drei Löcher links ein, Zähne auf Lücken. Schließe mit der zweiten 13L. Verbinde beide Winkelarme durch die oberen zwei Löcher mit ihren kurzen Stützen. Hänge sie in Schritt 20 an Loch 3 auf die schwarzen Stifte.
""", (-.65,-.6,1),16)
place(32498, 0, 0, 9, -7)
place(32270, 0, -3, 9, -7, turn_z("xyz",15))
axle(5, 0, 9, -6, "z")
place(55013, 72, -3, 9, -9.5, turn_z(rx["Z"],15))
beam(13, 0, 9, -6)
place(32140, 0, 3, 9, -5, "YZx")
pin(4,9,-6,"z",6558)
pin(5,9,-5.5,"z")
pin(3,9,-5.5,"z",43093)
# Centre the rail between the two drive rings and the lower idlers.
# The bent arms hang from their third holes. Swing both the same way.
drop = 1.9 + .9 + .95
swing = (4**2-drop**2)**.5
arm_angle = degrees(acos(drop/4))
for s in sides:
    x, h = s-swing/2, 9+drop/2
    place(60483, 0, x, h, -6, turn_z("xZy",-arm_angle))
    place(32062, 4, x, h, -5.5, turn_z(rx["z"],-arm_angle))
    pin(s-swing/4, 9+drop/4, -5.5, "z")
    shape = "Xzy" if s < 0 else "xZy"
    place(32271, 0, x, h, -5, turn_z(shape,-arm_angle))


stage("1701printer 48–50", """
Join the sliding 15L beams at their ends with grey pin eyes. Seat the rubber rings on the pulleys above the rear rail. Fit both small tyres on smooth pins in hole 7 of each arm. Swing the lower ends together about 20° to the right until both tyres touch the rail.
Koble endene på de to 15L med grå pinneøyne. Sett gummiringene på remskivene over bakre skinne. Monter de små dekkene med glatte pinner i hull 7 på armene. Sving begge nedre ender omtrent 20° mot høyre til dekkene berører skinnen.
Свяжите концы двух подвижных 15L серыми соединителями. Установите резиновые кольца на шкивы над задней рейкой. Поставьте малые шины на гладких штифтах в отверстия 7 обоих рычагов. Отклоните нижние концы вместе примерно на 20° вправо до касания рейки.
Verbinde die Enden beider 15L mit grauen Stiftösen. Lege die Gummiringe auf die Rollen über der hinteren Schiene. Setze die kleinen Reifen mit glatten Stiften in Loch 7 beider Arme. Schwenke beide unteren Enden etwa 20° nach rechts, bis die Reifen die Schiene berühren.
""", front,16)
for z in (-4,-2):
    beam(15, 0, 6.65, z)
for x in (-7,7):
    place(87082, 71, x, 6.65, -3, "zyX")
for z in (-4.25,-3.75):
    place(4185, 71, 0, 9, z)
    place(70162, 0, 0, 9, z)
for s in sides:
    pin(s+swing,9-drop,-4.5,"z",3673)
    place(42610, 71, s+swing,9-drop,-4)
    place(50945, 0, s+swing,9-drop,-4)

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
Insert the two black pivot pins and check all four rubber surfaces touch the rail. Slide it four pitches each way. Seat the large motor on the pinion shaft, socket right. Engage both rear lug pins. Recheck traction and lens clearance before locking the sides.
Sett inn de to svarte dreiepinnene. Sjekk at alle fire gummiflatene berører skinnen. Skyv den fire hull hver vei. Sett stor motor på drevakselen, kontakten mot høyre. Fest begge bakre ører. Sjekk grep og klaring til linsen før sidene låses.
Вставьте два чёрных штифта шарниров. Проверьте касание рейки всеми четырьмя резиновыми поверхностями. Сдвиньте её на четыре шага в обе стороны. Посадите большой мотор на ось шестерни разъёмом вправо. Зацепите задние ушки. До фиксации проверьте тягу и зазор у линзы.
Stecke beide schwarzen Drehstifte ein. Prüfe, ob alle vier Gummiflächen die Schiene berühren. Verschiebe sie vier Noppen in beide Richtungen. Setze den großen Motor mit der Buchse rechts auf die Ritzelachse. Raste beide hinteren Laschen ein. Prüfe Grip und Abstand zur Linse.
""", (.4,-.6,-1),16)
place(95658, 15, -3, 9, -11, "zyX")
for s in sides:
    pin(s*8, 9, -7, "z", 6558)
    pin(s, 9, -5.5, "z")

stage("1701printer 74–76", """
Support the carriage above the sensor. Press both pairs of grey pins into the red crank holes together. Lock the frame with the red stops. Turn the disconnected lift gently. Check the jaw clears the feed tyres throughout its stroke. Stop at resistance.
Støtt vognen over sensoren. Press begge grå tappepar inn i de røde sveivene samtidig. Lås rammen med røde stoppere. Drei løftet forsiktig uten strøm. Sjekk at kjeven går klar av dekkene hele veien. Stopp ved motstand.
Поддерживая каретку над датчиком, одновременно введите обе пары серых штифтов в отверстия кривошипов. Закройте раму стопорами. Без питания осторожно проверните подъёмник. Проверьте зазор до шин на всём ходе. При сопротивлении остановитесь.
Stütze den Schlitten über dem Sensor. Drücke beide grauen Stiftpaare zugleich in die roten Kurbeln. Sichere den Rahmen mit roten Anschlägen. Drehe den Hub stromlos vorsichtig. Prüfe den Abstand der Klemme zu den Reifen über den ganzen Weg. Bei Widerstand stoppen.
""", (.9,-.65,-1))
for s in sides:
    pin(s*11, 2, -10, "x" if s<0 else "X", 32054)
    pin(s*12, 10, -6, "x" if s<0 else "X", 32054)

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
