"""Independent static proposal for FLLCasts 430. Grid pitch = 20 LDraw units."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import basis, tilt
from fieldguide import build

source = "https://www.fllcasts.com/materials/430-mack-truck-built-from-lego-mindstorms-ev3"
steps, loose, groups = [], [], {}
sides = (-1, 1)
front = (.75, -.62, 1)
rear = (-.89, -.54, -1)
under = (.9, .67, .59)
side = (1, -.25, .32)
along, vertical = "Yxz", "ZXy"


def put(part, color, x, y, z, orientation="xyz"):
    matrix = basis(orientation) if isinstance(orientation, str) else orientation
    a, b, c, d, e, f, g, h, i = matrix
    assert abs(a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g) - 1) < 1e-7
    loose.append((str(part), color, x*20, y*20, z*20, matrix))


def step(name, eye, captions, detail="", view=None):
    start = sum(len(s["parts"]) for s in steps)
    groups[name] = list(range(start, start+len(loose)))
    record = dict(parts=loose[:], text=captions.split("|"), eye=eye,
                  source=f"[FLLCasts · 430]({source}) · independent variant · {name}")
    if detail:
        selected = sum((groups[key] for key in detail.split(",")), [])
        record.update(focus=selected+groups[name], detail_eye=view or (-eye[0], eye[1], eye[2]))
    steps.append(record)
    loose.clear()


def out(s):
    return "xyz" if s > 0 else "XyZ"


def hub(s):
    return "Zyx" if s > 0 else "zyX"


# Station zero is the rear wheel line. Positive Z points towards the cab.
put(95658, 15, 0, 0, 0, "XyZ")
for s in sides:
    for z in (7, 9):
        put(6558, 1, 2*s, 0, z, out(s))
    put(32523, 0, 2*s, 0, 8, along)
step("drive mount", under,
     "Turn the large motor over. Fit short blue ends in the outer holes of each foot. Press a black 3L spacer onto each pair.|"
     "Snu den store motoren. Stikk de korte blå endene i ytterhullene i hver fot. Press en svart 3L-bjelke på hvert par.|"
     "Переверните большой мотор. Вставьте короткие синие концы в крайние отверстия каждой лапки. На каждую пару наденьте чёрную балку 3L.|"
     "Drehe den großen Motor um. Stecke die kurzen blauen Enden in die äußeren Löcher jedes Fußes. Schiebe je einen schwarzen 3L-Balken auf die Stifte.")

for s in sides:
    put(32278, 15, 3*s, 0, 4, along)
    for z in (-2, 4):
        put(2780, 0, 3.5*s, 0, z)
step("base rails", (-.9, .52, -.59),
     "Fit white rails on the blue ends through holes 11 and 13 from the tail. Add black pins to holes 2 and 8, pointing out.|"
     "Fest hvite bjelker på de blå endene i hull 11 og 13 bakfra. Sett svarte pinner i hull 2 og 8 med endene ut.|"
     "Установите белые балки отверстиями 11 и 13 от кормы на синие концы. Вставьте наружу чёрные штифты в отверстия 2 и 8.|"
     "Setze die weißen Träger mit Loch 11 und 13 vom Heck auf die blauen Enden. Stecke schwarze Stifte nach außen in Loch 2 und 8.",
     "drive mount")

for s in sides:
    put(41239, 71, 4*s, 0, 0, along)
step("outer bearings", rear,
     "Centre a 13L rail on the red hub line on each side. Press holes 5 and 11 onto the pins. Keep both centre holes open.|"
     "Sentrer en 13L-bjelke mot det røde navet på hver side. Trykk hull 5 og 11 på pinnene. La begge midthullene stå åpne.|"
     "Выставьте середину каждой балки 13L на уровне красной ступицы. Насадите отверстия 5 и 11 на штифты. Оставьте центральные отверстия открытыми.|"
     "Richte die Mitte beider 13L-Träger an der roten Nabe aus. Setze Loch 5 und 11 auf die Stifte. Halte beide Mittellöcher frei.",
     "base rails")

put(60485, 71, 4.5, 0, 0)
put(44294, 71, -5.5, 0, 0)
put("32123b", 14, -2.25, 0, 0, hub(-1))
step("split shafts", (.15, .88, -1),
     "Slide a 9L axle through both bearings to the centre of the red motor hub. On the other side fit a separate 7L axle. Catch its inner tip with a yellow half bush. Keep a gap between shafts.|"
     "Skyv en 9L-aksel gjennom begge lagrene til midten av det røde motornavet. Sett en egen 7L-aksel på motsatt side. Lås den innerst med en gul halvbøssing. Hold akslene fra hverandre.|"
     "Введите ось 9L через обе опоры до середины красной ступицы мотора. С другой стороны установите отдельную ось 7L. Закрепите её изнутри жёлтой полувтулкой. Между осями должен остаться зазор.|"
     "Schiebe die 9L-Achse durch beide Lager bis zur Mitte der Motornabe. Setze gegenüber eine eigene 7L-Achse ein. Sichere sie innen mit einer gelben Halbbuchse. Lasse eine Lücke zwischen den Achsen.",
     "drive mount,base rails,outer bearings", (-.35, .81, -.7))

for s in sides:
    put("32123b", 14, 4.75*s, 0, 0, hub(s))
    for x in (5.5, 6.5):
        put(3713, 71, x*s, 0, 0, hub(s))
step("wheel offsets", rear,
     "Add a yellow half bush and two grey bushes to each outer end. Leave the free shaft just enough play to turn without driving the motor.|"
     "Tre en gul halvbøssing og to grå bøssinger på hver ytterende. La den frie akselen ha nok slakk til å rotere uten å dra motoren med seg.|"
     "Снаружи наденьте на каждую ось жёлтую полувтулку и две серые втулки. Оставьте люфт, чтобы свободная ось вращалась отдельно от мотора.|"
     "Schiebe außen je eine gelbe Halbbuchse und zwei graue Buchsen auf. Lasse genug Spiel, damit sich die freie Achse unabhängig vom Motor dreht.",
     "split shafts,outer bearings")

for s in sides:
    for z in (-3, 5):
        put(2780, 0, 4.5*s, 0, z)
        put(32524, 71, 5*s, -3, z, vertical)
        put(2780, 0, 4.5*s, -6, z)
step("bed posts", side,
     "Prepare four loose 7L posts. Put a black pin in each end, both facing inward. The drawing shows where the posts will go. Set them aside until step 8.|"
     "Gjør klar fire løse 7L-stolper. Sett en svart pinne i hver ende, begge vendt innover. Bildet viser hvor stolpene skal stå. Legg dem til side til trinn 8.|"
     "Подготовьте четыре отдельные стойки 7L. Вставьте по чёрному штифту в оба конца, направив их внутрь. На рисунке показано будущее положение стоек. Отложите их до шага 8.|"
     "Bereite vier lose 7L-Stützen vor. Stecke in jedes Ende einen schwarzen Stift. Beide zeigen nach innen. Das Bild zeigt die spätere Lage. Lege die Stützen bis Schritt 8 beiseite.",
     "outer bearings", (-1, -.24, -.31))

for z in (-3, 3):
    put(64179, 71, 0, -6, z, "Zyx")
    for s in sides:
        for dz in (-1, 1):
            put(2780, 0, 3.5*s, -6, z+dz)
step("bed frames", (.56, -1, -.69),
     "Prepare two open frames beside each other. Keep the long edges across the truck. Fit two outward pins in each short edge, leaving the centre clear.|"
     "Legg to åpne rammer ved siden av hverandre med langsidene på tvers av bilen. Sett to pinner utover i hver kortside. La midten stå åpen.|"
     "Положите рядом две рамы длинными сторонами поперёк грузовика. В каждую короткую сторону вставьте по два штифта наружу. Оставьте центр свободным.|"
     "Lege zwei offene Rahmen nebeneinander, die langen Seiten quer zum Lkw. Stecke je zwei Stifte nach außen in die kurzen Seiten. Die Mitte bleibt frei.",
     "bed posts")

for s in sides:
    put(41239, 71, 4*s, -6, 0, along)
step("bed edges", (-.72, -.84, -.88),
     "Attach a 13L rail to each bed edge at holes 3, 5, 9 and 11. Hold the bed level above the base. From outside, press both pins of each post into matching holes 4 or 12 of the upper and lower rails, counting from the tail.|"
     "Fest en 13L-bjelke på hver side av planet i hull 3, 5, 9 og 11. Hold planet vannrett over understellet. Tell bakfra og trykk begge pinnene på hver stolpe inn utenfra i hull 4 eller 12 i øvre og nedre bjelke.|"
     "Закрепите балки 13L по краям кузова через отверстия 3, 5, 9 и 11. Держите кузов ровно над рамой. Снаружи нажмите на каждую стойку, совместив оба штифта с отверстиями 4 или 12 верхней и нижней балок. Считайте от заднего края.|"
     "Befestige an jeder Ladekante einen 13L-Träger über Loch 3, 5, 9 und 11. Halte die Ladefläche waagerecht über dem Rahmen. Drücke die Stützen von außen an. Beide Stifte greifen oben und unten in Loch 4 oder 12, vom Heck gezählt.",
     "bed posts,bed frames")

for s in sides:
    put(6558, 1, 4*s, 0, 10, out(s))
    put(2780, 0, 3.5*s, 0, 11)
    put(41239, 71, 4*s, 0, 15, along)
step("cab base", under,
     "Insert the short end of a blue pin in the next-to-last hole of each white base rail and a black pin in the last hole. Lay out the grey 13L rails as shown. Leave them loose until step 12.|"
     "Sett kortenden av en blå pinne i nest siste hull i hver hvite bunnbjelke og en svart pinne i siste hull. Legg de grå 13L-bjelkene som vist. Vent med å feste dem til trinn 12.|"
     "В предпоследнее отверстие каждой белой нижней балки вставьте синий штифт коротким концом, в последнее — чёрный. Разложите серые балки 13L по рисунку. До шага 12 не закрепляйте их.|"
     "Stecke das kurze Ende eines blauen Stifts in das vorletzte Loch jedes weißen Grundträgers und einen schwarzen Stift ins letzte Loch. Lege die grauen 13L-Träger wie gezeigt bereit. Befestige sie erst in Schritt 12.",
     "base rails")

for s in sides:
    for z in (13, 17):
        for y in (0, -4):
            put(2780, 0, 3.5*s, y, z)
        put(32316, 71, 3*s, -2, z, vertical)
    put(32525, 71, 4*s, -4, 15, along)
step("cab sides", front,
     "Prepare four loose 5L uprights with their end pins facing out. Leave the middle holes open. Lay the 11L sills beside them. This is a dry layout for step 12.|"
     "Gjør klar fire løse 5L-stolper med endepinnene vendt utover. Hold midthullene åpne. Legg 11L-bjelkene ved siden av. Delene festes først i trinn 12.|"
     "Подготовьте четыре отдельные стойки 5L. Направьте крайние штифты наружу, оставьте средние отверстия свободными. Положите рядом балки 11L. Детали крепятся на шаге 12.|"
     "Bereite vier lose 5L-Stützen mit den Endstiften nach außen vor. Lass die mittleren Löcher offen. Lege die 11L-Schweller daneben. Verbinde die Teile erst in Schritt 12.",
     "cab base", (-.79, -.56, .9))

put(99455, 15, 0, -1.5, 24, "xzY")
for s in sides:
    for z in (23, 25):
        put(2780, 0, 1.5*s, -2, z)
    for z in (13, 17):
        put(2780, 0, 2.5*s, -2, z)
step("steering pins", (.7, .61, 1),
     "Point the medium motor output down. Put two black pins on each side of its nose pointing out. Fit one inward pin in the middle of each loose upright.|"
     "Rett utgangen på den mellomstore motoren ned. Sett to svarte pinner utover på hver side av fronten. Sett en pinne innover i midten av hver løse stolpe.|"
     "Направьте выход среднего мотора вниз. С каждой стороны его носовой части вставьте по два чёрных штифта наружу. В центре каждой отдельной стойки поставьте штифт внутрь.|"
     "Richte den Abtrieb des mittleren Motors nach unten. Setze vorn auf jeder Seite zwei schwarze Stifte nach außen ein. Stecke in jede lose Stütze mittig einen Stift nach innen.",
     "cab sides")

for s in sides:
    put(32278, 15, 2*s, -2, 20, along)
step("steering rails", under,
     "Count from the bed. Press the 15L rails onto the motor at holes 11 and 13. Add the uprights from outside at holes 1 and 5. Hold the nose in place. Press each 13L rail in from outside onto the base pins at holes 2 and 3 and the lower upright pins at 5 and 9. Leave the blue tips out. Press the 11L sills onto the upper pins at holes 4 and 8.|"
     "Tell fra planet. Fest 15L-bjelkene på motoren i hull 11 og 13. Trykk stolpene på utenfra i hull 1 og 5. Hold fronten på plass. Trykk hver 13L-bjelke inn utenfra med hull 2 og 3 på bunnpinnene og 5 og 9 på de nedre stolpepinnene. La de blå endene stikke ut. Fest 11L-bjelkene på de øvre pinnene i hull 4 og 8.|"
     "Считайте от кузова. Насадите балки 15L на мотор через отверстия 11 и 13. Снаружи прикрепите стойки через отверстия 1 и 5. Удерживая передний узел, прижмите снаружи каждую балку 13L. Совместите отверстия 2 и 3 со штифтами основания, а 5 и 9 — с нижними штифтами стоек. Синие концы оставьте снаружи. На верхние штифты наденьте балки 11L отверстиями 4 и 8.|"
     "Zähle von der Ladefläche aus. Drücke die 15L-Träger mit Loch 11 und 13 auf den Motor. Setze die Stützen von außen in Loch 1 und 5 ein. Halte die Front in Position. Drücke jeden 13L-Träger von außen mit Loch 2 und 3 auf die Grundstifte und mit Loch 5 und 9 auf die unteren Stützenstifte. Die blauen Enden ragen heraus. Setze die 11L-Schweller mit Loch 4 und 8 auf die oberen Stifte.",
     "steering pins,cab sides")

put(32525, 71, 0, -1, 24, "Zyx")
put(32525, 71, 0, -1, 26, "Zyx")
for s in sides:
    for z in (24, 26):
        put(43093, 1, 5*s, -.5, z, "yXz")
step("front crossbars", (.25, .81, 1),
     "Lay two 11L bars across the truck one empty row apart. Push blue round ends up into all four end holes. The cross ends point down.|"
     "Legg to 11L-bjelker på tvers med én tom rad mellom. Press de runde blå endene opp i alle fire endehull. Kryssene peker ned.|"
     "Расположите две балки 11L поперёк с одним пустым рядом между ними. Вставьте снизу круглые синие концы в четыре крайних отверстия. Крестовины направлены вниз.|"
     "Lege zwei 11L-Balken quer mit einer leeren Reihe dazwischen. Drücke die runden blauen Enden von unten in alle vier Endlöcher. Die Kreuzenden zeigen nach unten.",
     "steering pins")

for s in sides:
    put(32184, 0, 5*s, 0, 25, "yzx")
put(60483, 0, 0, 0, 24, "Zyx")
put(2780, 0, 1, -.5, 24, "yXz")
step("steering key", under,
     "Bridge each blue pair with a black cross block. Its round hole faces the wheel. Below the rear bar, align the 2L cross hole with the centre and pin the next hole.|"
     "Forbind hvert blått par med en svart krysskloss. Rundhullet peker mot hjulet. Under bakre bjelke plasserer du krysshullet i 2L-bjelken midt på. Fest nabohullet med en pinne.|"
     "Соедините синие пары чёрными блоками. Круглое отверстие смотрит к колесу. Под задней балкой совместите крестовое отверстие рычага 2L с центром и закрепите соседнее штифтом.|"
     "Verbinde die blauen Paare mit schwarzen Kreuzblöcken. Die runden Löcher zeigen zu den Rädern. Richte unter dem hinteren Balken das Kreuzloch des 2L-Hebels mittig aus. Verstifte das Nachbarloch.",
     "front crossbars", (-.2, 1, -.59))

put(3705, 0, 0, -.5, 24, "yXz")
put(3713, 71, 0, 1, 24, "xzY")
step("steering spindle", under,
     "Square both bars to the chassis. Insert a 4L axle from below through the key and centre hole into the medium motor. Fit a grey bush underneath.|"
     "Still begge bjelkene vinkelrett på understellet. Før en 4L-aksel nedenfra gjennom krysshullet og midten inn i den mellomstore motoren. Sett på en grå bøssing under.|"
     "Поставьте балки перпендикулярно раме. Введите ось 4L снизу через рычаг и центральное отверстие в средний мотор. Установите снизу серую втулку.|"
     "Stelle beide Balken quer zum Fahrgestell. Führe eine 4L-Achse von unten durch Hebel und Mittelloch in den mittleren Motor. Setze unten eine graue Buchse auf.",
     "steering pins,front crossbars,steering key", (.24, .96, .52))

for s in sides:
    put(3706, 0, 6.5*s, 0, 25)
    put(3713, 71, 4*s, 0, 25, hub(s))
    put(3713, 71, 6*s, 0, 25, hub(s))
    put("32123b", 14, 6.75*s, 0, 25, hub(s))
step("front shafts", (.54, .62, 1),
     "Slide a 6L axle through each black block. Keep 1L inside for a grey bush. Fit a grey bush and yellow half bush outside. Check for free rotation.|"
     "Skyv en 6L-aksel gjennom hver svarte kloss. La 1L stå igjen til en grå bøssing innerst. Sett en grå bøssing og en gul halvbøssing utenpå. Sjekk fri rotasjon.|"
     "Проденьте ось 6L через каждый чёрный блок. Оставьте 1L внутри для серой втулки. Снаружи поставьте серую втулку и жёлтую полувтулку. Проверьте свободное вращение.|"
     "Führe eine 6L-Achse durch jeden schwarzen Block. Lasse innen 1L für eine graue Buchse. Setze außen eine graue Buchse und eine gelbe Halbbuchse auf. Prüfe den Freilauf.",
     "front crossbars,steering key")

put(95646, 15, 0, -12, 14, "XyZ")
for s in sides:
    for z in (10, 18):
        for y in (-12, -10, -4):
            put(2780, 0, 4.5*s, y, z)
    put(2780, 0, 4.5*s, 0, 18)
step("cab pins", (-1, -.36, .23),
     "Pin both ends of each vertical row on the EV3. On both sides count from the bed. Pin upper rail holes 1 and 9 and lower rail hole 10. Hold the EV3 above the rails with ports A–D facing the bed.|"
     "Sett pinner i begge ender av hver loddrette hullrad på EV3-klossen. Tell fra planet på begge sider. Sett pinner i hull 1 og 9 øverst og hull 10 nederst. Hold EV3-klossen over bjelkene med portene A–D mot planet.|"
     "Вставьте штифты в крайние отверстия каждого вертикального ряда EV3. С обеих сторон считайте от кузова. Поставьте штифты в отверстия 1 и 9 верхней балки и 10 нижней. Держите EV3 над балками портами A–D к кузову.|"
     "Bestücke die Enden jeder senkrechten Lochreihe am EV3. Zähle beidseits ab der Ladefläche. Setze Stifte oben in Loch 1 und 9 und unten in Loch 10. Halte den EV3 mit den Anschlüssen A–D zur Ladefläche über die Träger.",
     "cab base,cab sides", side)

for s in sides:
    for z in (10, 18):
        put(32278, 15, 5*s, -7, z, vertical)
step("cab clips", side,
     "Count down each white 15L post. Fit holes 3 and 5 to the EV3 and holes 11 and 15 to the rails. The rear posts catch the blue pins. Keep both leads above the steering bars.|"
     "Tell ovenfra på hver hvite 15L-stolpe. Fest hull 3 og 5 til EV3-klossen og hull 11 og 15 til bjelkene. De bakre stolpene festes på de blå pinnene. Hold begge ledningene over styrestagene.|"
     "Считайте сверху на каждой белой стойке 15L. Закрепите отверстия 3 и 5 на EV3, а 11 и 15 на балках. Задние стойки наденьте на синие штифты. Проложите оба провода над рулевыми тягами.|"
     "Zähle an jeder weißen 15L-Stütze von oben. Befestige Loch 3 und 5 am EV3 und Loch 11 und 15 an den Trägern. Die hinteren Stützen greifen auf die blauen Stifte. Führe beide Kabel über den Lenkstangen.",
     "cab pins,cab base,cab sides")

for z in (0, 25):
    for s in sides:
        put(56908, 71, 8.9*s, 0, z, hub(s))
        put(41897, 0, 8.9*s, 0, z, hub(s))
step("four wheels", front,
     "Seat four tyres and fit the rims with the deep faces out. Sight along the truck. Both front wheels must point straight ahead. Only one rear wheel should turn the motor.|"
     "Sett på fire dekk og skyv felgene på med fordypningen ut. Se langs bilen. Begge forhjul skal peke rett frem. Bare ett bakhjul skal dra motoren rundt.|"
     "Установите четыре шины и наденьте диски выемками наружу. Посмотрите вдоль рамы. Оба передних колеса должны смотреть прямо. Только одно заднее колесо должно вращать мотор.|"
     "Ziehe vier Reifen auf und schiebe die Felgen mit der Vertiefung nach außen auf. Peile am Lkw entlang. Beide Vorderräder müssen gerade stehen. Nur ein Hinterrad soll den Motor mitdrehen.",
     "split shafts,wheel offsets,front shafts", (-.91, .69, -.82))


build(__file__, "Mack · 430 · Open-bed variant", "ev3-rbf contributors, inspired by FLLCasts material 430", source, steps, cover=(-1.23,-.74,-.78))
