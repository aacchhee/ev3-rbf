"""Bevel-wing walking bird. Independent dual-link ankles and a bevel-driven wing shaft. All dimensions in studs. Positive Y points down, negative Z forward."""
from math import asin, atan2, cos, degrees, hypot, pi, sin, sqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import tilt
from fieldguide import build

source = "https://www.fllcasts.com/materials/646-alice-the-rooster-robot-built-with-lego-mindstorms-ev3"
steps = []
sides = (-1, 1)


def part(pid, colour, x, y, z, axes="xyz", angle=0):
    matrix = tilt(axes, degrees(angle))
    a, b, c, d, e, f, g, h, i = matrix
    assert abs(a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) - 1) < 1e-8, axes
    return pid, colour, 20*x, 20*y, 20*z, matrix


def add(eye, items, en, nb, ru, de, detail=None, previous=()):
    first = sum(len(st["parts"]) for st in steps)
    refs = list(range(first, first + len(items)))
    step = dict(eye=eye, parts=items, text=[en, nb, ru, de],
                source="Independent design · Bevel-wing walking bird · ev3-rbf contributors")
    if detail:
        step.update(detail_eye=detail, focus=[*previous, *refs])
    steps.append(step)
    return refs


s, c = .6, .8
pitch = atan2(s, c)
pairs = [(d, k) for d in sides for k in sides]
front, rear = [1, -.42, -1], [-1, -.35, 1]
side, other = [1, -.2, -.3], [-1, -.2, -.3]


def body(pid, colour, x, y, z, axes="xyz"):
    return part(pid, colour, x, c*y+s*z, c*z-s*y, axes, -pitch)


# The lower hub hole Q and the forward casing hole P are fixed in this pose.
# The heel H and the toe pivot T lie eight pitches apart on the same level.
# Intersect circles of radius 4 around Q and radius 10 around P + (0, 8).
py, pz = -3*c-2*s, 3*s-2*c
qy, qz = c, -s
dy, dz = py-qy, pz+8-qz
r = hypot(dy, dz)
u = (r*r + 4**2 - 10**2)/(2*r)
v = sqrt(4**2 - u*u)
hy, hz = qy+(u*dy+v*dz)/r, qz+(u*dz-v*dy)/r
tz = hz - 8
assert abs(hypot(hy-py, tz-pz) - 10) < 1e-8
assert abs(hypot(hy-qy, hz-qz) - 4) < 1e-8


def links(pid, y, z, lower_z):
    return [part(pid, 71, d*(7+2*k), (hy+y)/2, (lower_z+z)/2,
                 "ZxY", atan2(lower_z-z, hy-y)) for d, k in pairs]


motors = add(front, [body(95658, 15, d*7, 0, 0) for d in sides] +
             [body(3706, 0, d*7, -3, -2) for d in sides] +
             [body(3713, 71, d*(7+k), -3, -2, "Zyx") for d, k in pairs],
    "Set the large motors parallel, hubs low at the rear. Slide a 6L axle through the round rib hole nearest each hub. Add a bush on both sides.",
    "Hold de store motorene parallelt med navene lavt bak. Før en 6L-aksel gjennom det runde hullet nærmest navet i hver ribbe. Sett på en bøssing på hver side.",
    "Установите большие моторы параллельно, ступицами назад и вниз. Проведите ось 6L через ближнее к ступице круглое отверстие ребра. Добавьте втулки с обеих сторон.",
    "Richte die großen Motoren parallel aus, Naben hinten unten. Schiebe je eine 6L-Achse durch das runde Stegloch neben der Nabe. Setze beidseits eine Buchse auf.",
    other)
fore = add([-.8, .45, -1], links(32525, py, pz, tz) +
           [body("4265c", 14, d*(7+2.75*k), -3, -2, "Zyx") for d, k in pairs],
    "Lay out the four 11L links angled down and forward. Leave the links and yellow half bushes off the shafts until step 6.",
    "Legg de fire 11L-stagene skrått ned og frem. Vent med å sette stagene og de gule halvforingene på akslene til trinn 6.",
    "Разложите четыре тяги 11L с наклоном вниз и вперёд. До шага 6 оставьте тяги и жёлтые полувтулки снятыми с осей.",
    "Lege die vier 11L-Streben schräg nach unten und vorn aus. Schiebe die Streben und die gelben Halbbuchsen erst in Schritt 6 auf die Achsen.",
    [1, .26, .65], motors)
pins = add(rear, [body(3673, 71, d*(7+1.5*k), 1, 0) for d, k in pairs],
    "Use the same low round hole on both faces of each hub. Keep the centre cross free.",
    "Bruk det samme nedre runde hullet på begge sider av hvert nav. Hold krysset i midten fritt.",
    "Вставьте штифты с двух сторон в одно и то же нижнее круглое отверстие каждой ступицы. Оставьте центральный крест свободным.",
    "Nutze auf beiden Seiten jeder Nabe dasselbe untere runde Loch. Lass das zentrale Kreuz frei.",
    [1, .2, .55], motors[:2])
heels = add(side, links(32316, qy, qz, hz) +
            [part(3673, 71, d*(7+1.5*k), hy, z) for d, k in pairs for z in (hz, tz)],
    "Lay out the 5L links sloping back from the hubs. Keep them loose. Reserve the eight grey pins for the runners in step 6.",
    "Legg 5L-stagene skrått bakover fra navene uten å feste dem. Spar de åtte grå pinnene til meiene i trinn 6.",
    "Разложите тяги 5L с наклоном назад от ступиц. Пока не крепите их. Отложите восемь серых штифтов для полозьев до шага 6.",
    "Lege die 5L-Streben von den Naben schräg nach hinten aus. Lass sie lose. Lege die acht grauen Stifte für die Kufen in Schritt 6 bereit.",
    [-1, .45, .58], pins + fore[:4])
feet = add([.4, .7, -1],
    [part(32278, 71, d*(7+k), hy, hz-7, "Yxz") for d, k in pairs],
    "Lay two 15L runners parallel for each foot. Count from the heel. Keep holes 1 and 9 free. Assemble each foot separately in step 6.",
    "Legg to 15L-meier parallelt for hver fot. Tell fra hælen. Hold hull 1 og 9 åpne. Bygg hver fot for seg i trinn 6.",
    "Положите по два полоза 15L параллельно. Считайте от пятки. Оставьте отверстия 1 и 9 свободными. На шаге 6 соберите каждую стопу отдельно.",
    "Lege je Fuß zwei 15L-Kufen parallel. Zähle von der Ferse. Lass die Löcher 1 und 9 frei. Baue jeden Fuß in Schritt 6 separat.",
    [-.6, .8, 1], heels)
add([-.6, .8, -.9],
    [part(32523, 0, d*7, hy, hz-i, "Yxz") for d in sides for i in (3, 11)] +
    [part(6558, 1, d*7, hy, hz-i) for d in sides for i in (2, 4, 10, 12)],
    "Seat blue pins in holes 3, 5, 11 and 13 of one runner. Add both black spacers and the other runner. Set grey pins facing out on both sides at 1 and 9. Bring the 5L links onto the heel and hub pins together. Fit the 11L links over hole 9 and the shafts. Add the half bushes.",
    "Sett blå pinner i hull 3, 5, 11 og 13 på én meie. Legg på begge svarte mellomstykkene og den andre meien. Sett grå pinner utover i hull 1 og 9 på begge sider. Fest 5L på hæl og nav samtidig. Tre 11L over pinnene i hull 9 og akslene. Sett på halvforingene.",
    "Вставьте синие штифты в отверстия 3, 5, 11 и 13 одного полоза. Добавьте две чёрные проставки и второй полоз. В отверстиях 1 и 9 с обеих сторон направьте серые штифты наружу. Наденьте тяги 5L сразу на штифты пятки и ступицы, а 11L на штифты в отверстиях 9 и на оси. Добавьте полувтулки.",
    "Setze blaue Stifte in die Löcher 3, 5, 11 und 13 einer Kufe. Setze beide schwarzen Abstandhalter und die zweite Kufe auf. Graue Stifte zeigen beidseits aus Loch 1 und 9 nach außen. Stecke die 5L-Streben gleichzeitig auf Fersen- und Nabenstifte, die 11L-Streben auf die Stifte in Loch 9 und die Achsen. Ergänze die Halbbuchsen.",
    [.6, -.45, 1], feet)

ev3 = add([.6, .55, -1], [body(95646, 15, 0, 0, -11, "xYZ")] +
          [body(2780, 0, d*4.5, y, -15) for d in sides for y in (0, -2)],
    "Hold the EV3 between the motors with the display underneath. Put black pins in the two ends of each front column.",
    "Hold EV3 mellom motorene med skjermen ned. Sett svarte pinner i endene av hver fremre hullrekke.",
    "Удерживайте EV3 между моторами экраном вниз. Установите чёрные штифты в крайние отверстия каждой передней колонки.",
    "Halte den EV3 mit dem Display nach unten zwischen den Motoren. Setze schwarze Stifte an beide Enden jeder vorderen Lochreihe.",
    [-.8, -.22, -1])
mounts = add(rear, [body(32316, 71, d*5, 0, -8, "Yxz") for d in sides] +
             [body(6558, 1, d*5, 0, z) for d in sides for z in (-9, -7)],
    "Fit a 5L between each motor fork and the EV3. The inset shows the two loose spacers. Match holes 2 and 4. Trap the blue pins between the inner fork tabs and the brick as you bring them together.",
    "Legg en 5L mellom hver motorgaffel og EV3. Detaljbildet viser de to løse avstandsstykkene. Bruk hull 2 og 4. Sett i de blå pinnene før du presser de indre gaflene mot klossen.",
    "Установите балку 5L между каждой вилкой и EV3. На врезке показаны обе проставки отдельно. Используйте отверстия 2 и 4. Вставьте синие штифты до соединения внутренних проушин с блоком.",
    "Setze je einen 5L-Träger zwischen Motorgabel und EV3. Die Detailansicht zeigt beide Abstandhalter einzeln. Nutze Loch 2 und 4. Stecke die blauen Stifte ein, bevor du die inneren Laschen und den Stein zusammendrückst.",
    [-1, .35, .8])
posts = add(front, [body(40490, 15, d*5, -4, -15, "ZxY") for d in sides] +
            [body(32523, 71, d*4, -6, -15, "ZxY") for d in sides] +
            [body(6558, 1, d*4, y, -15) for d in sides for y in (-6, -7)],
    "Fit the white 9L uprights to the front pins. Place a grey 3L inside each post, one hole below the top. Leave the lowest hole in each 3L open.",
    "Sett hvite 9L-stolper på pinnene foran. Legg en grå 3L innenfor hver stolpe ett hull fra toppen. Hold nederste hull i hver 3L fritt.",
    "Поставьте белые стойки 9L на передние штифты. Установите серую балку 3L изнутри, на одно отверстие ниже верха. Оставьте её нижнее отверстие свободным.",
    "Stecke die weißen 9L-Stützen auf die vorderen Stifte. Setze innen je einen grauen 3L-Träger ein Loch unter der Spitze an. Lass dessen unteres Loch frei.",
    other, ev3)
brackets = add([.9, -.7, .6],
    [body(32526, 15, d*3, -7, -11, "yxZ") for d in sides],
    "Set the white angles beside their blue pins with the short arms down and the long arms back. Leave them loose until the motor is between them in step 12.",
    "Legg de hvite vinklene ved siden av de blå pinnene med korte armer ned og lange bakover. La dem være løse til motoren er mellom dem i trinn 12.",
    "Положите белые угольники рядом с синими штифтами короткими плечами вниз, длинными назад. Закрепите их только на шаге 12, когда между ними будет мотор.",
    "Lege die weißen Winkel neben ihre blauen Stifte. Die kurzen Schenkel zeigen nach unten, die langen nach hinten. Lass die Winkel lose, bis in Schritt 12 der Motor dazwischen liegt.",
    [-.6, -.65, -.8], posts)
head = add([-.85, -.5, .9],
    [body(99455, 15, 0, -7, -13.5, "XyZ")] +
    [body(32523, 0, d*2, -7, -14, "ZxY") for d in sides] +
    [body(32054, 4, d*2, -8, -14, "XyZ" if d > 0 else "xyz") for d in sides] +
    [body(2780, 0, d*1.5, -6, -14) for d in sides],
    "Turn the medium motor socket forward. Attach a black 3L upright to each side of the drive end. Red collars face out at the top.",
    "Vend kontakten på den mellomstore motoren frem. Fest en loddrett svart 3L på hver side av drivenden. Røde krager vender ut øverst.",
    "Разверните средний мотор разъёмом вперёд. По бокам выходного вала закрепите вертикальные чёрные балки 3L. Красные втулки сверху смотрят наружу.",
    "Richte die Buchse des mittleren Motors nach vorn. Setze beidseits am Abtrieb einen schwarzen 3L-Träger senkrecht an. Die roten Kragen zeigen oben nach außen.",
    [.8, .25, -.7])
seat = add([1, -.12, .56],
    [body(2780, 0, d*2.5, -7, -14) for d in sides] +
    [body(3708, 0, 0, -5, -15)] +
    [body("4265c", 14, d*5.75, -5, -15, "Zyx") for d in sides],
    "Pin each black upright to its white bracket before pressing the sides together. Slide the 12L axle through both posts and the lower motor tabs. Cap both ends.",
    "Fest de svarte stolpene i de hvite vinklene før du presser sidene sammen. Skyv 12L-akselen gjennom stolpene og de nedre motorfestene. Lås begge ender.",
    "Соедините чёрные стойки с белыми угольниками перед сжатием боковин. Проведите ось 12L через стойки и нижние проушины мотора. Закрепите концы.",
    "Stifte die schwarzen Streben an die weißen Winkel, bevor du die Seiten zusammendrückst. Schiebe die 12L-Achse durch beide Stützen und die unteren Motorlaschen. Sichere beide Enden.",
    [-1, .2, .7], head[:3] + brackets)
input_gear = add(rear,
    [body(4519, 71, 0, -7, -13, "zXY"), body(3713, 71, 0, -7, -13),
     body(32270, 0, 0, -7, -12)],
    "Slide the 3L axle into the motor cross. Add one full bush and a black 12-tooth double bevel gear. Leave the space behind it open.",
    "Skyv 3L-akselen inn i motorkrysset. Sett på en hel bøssing og et svart dobbelt konisk tannhjul med 12 tenner. La plassen bak stå fri.",
    "Вставьте ось 3L в крестовину мотора. Наденьте полную втулку и чёрную двойную коническую шестерню с 12 зубьями. Оставьте место за ней.",
    "Schiebe die 3L-Achse ins Motorkreuz. Setze eine ganze Buchse und ein schwarzes Doppelkegelrad mit 12 Zähnen auf. Lass dahinter Platz.",
    [1, -.32, .7], head[:1] + brackets)

# A half-tooth phase shift places a tooth opposite a gap at the bevel pair.
def cross(pid, colour, x, axes):
    return part(pid, colour, x, -7*c-11*s, -11*c+7*s, axes, -pitch+pi/12)


shaft = add([.45, -.92, 1],
    [cross(3737, 0, 0, "xyz"), cross(32270, 0, 1, "Zyx"),
     cross(3713, 71, 2, "Zyx"), cross(3713, 71, -2, "Zyx")],
    "Thread the 10L shaft across the brackets. Seat a bush inside each bracket. Place the second 12-tooth gear beside the bush on the left in the rear view. Check that a tooth faces a gap.",
    "Tre 10L-akselen gjennom vinklene. Sett en bøssing innenfor hver vinkel. Sett det andre 12-tannshjulet ved bøssingen til venstre sett bakfra. Sjekk at en tann møter et mellomrom.",
    "Проведите ось 10L через угольники. Поставьте втулки изнутри. Вторую шестерню с 12 зубьями установите у левой втулки, если смотреть сзади. Совместите зуб с впадиной.",
    "Schiebe die 10L-Achse quer durch die Winkel. Setze innen je eine Buchse auf. Platziere das zweite 12er-Rad von hinten gesehen neben der linken Buchse. Ein Zahn zeigt in eine Lücke.",
    [-.65, -.55, 1], input_gear + brackets)
wings = add([.65, -.22, 1],
    [cross(60935, 0, d*4, "xyz") for d in sides] +
    [cross("4265c", 14, d*4.75, "Zyx") for d in sides],
    "Slide both wing crosses onto the shaft. Keep the free round holes behind the shaft and both tips high. Fit the half bushes. Check the gap over the EV3 before trying any movement.",
    "Skyv krysshullene i vingene på akselen. La de runde hullene vende bakover og begge spissene opp. Sett på halve bøssinger. Sjekk klaringen over EV3 før du beveger vingene.",
    "Наденьте крылья крестовыми отверстиями на ось. Оставьте круглые отверстия сзади, а кончики вверху. Закрепите полувтулками. Проверьте зазор над блоком EV3 до движения.",
    "Schiebe beide Flügel mit den Kreuzlöchern auf die Achse. Die runden Löcher zeigen nach hinten, beide Spitzen nach oben. Setze halbe Buchsen auf. Prüfe vor jeder Bewegung den Abstand zum EV3.",
    [-.5, -.8, -.75], shaft + brackets)

build(__file__, "Bevel-wing walking bird", "ev3-rbf contributors", source, steps, cover=front,
      front=[.12, -.32, -1], back=[-.3, -.3, 1], underside=[.18, 1, .5])
