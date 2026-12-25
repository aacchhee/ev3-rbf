"""Seven independent options for the 45544 driving base, in its coordinate system."""
import json

from assemble import (HERE, ENTRY, PAIR, FRONT, REAR, make, stages, X, Y, Z, U,
                      RED, GREY, WHITE, BLACK, DARK, YELLOW)
from home_steps import Vec, four
from plates import render_jobs


def probe(key):
    # Both colour guides show the same loose part stack on pp. 2–3.
    touch = key == "touch"
    down = key == "color-down"
    s = -1 if touch else 1
    b = make(key, {"touch": "Touch sensor", "color-down": "Colour sensor facing down",
                   "color-front": "Colour sensor facing forward"}[key])
    b.chapter("Sensor carrier|Sensorfeste|Держатель датчика|Sensorhalter")
    tip = Vec(s*7, .2, 7.4)
    forward = Y if down else Z
    vertical = -Z if down else Y
    axis = tip - forward
    b.step("2", "Push the grey 3L axle into the black two-hole beam.|Skyv den grå 3L-akselen inn i den svarte tohullsbjelken.|Вставьте серую ось 3L в чёрную балку с двумя отверстиями.|Schiebe die graue 3L-Achse in den schwarzen Zweierbalken.")
    b.axle(3, axis)
    b.part(60483, BLACK, axis - s*X, s*vertical, -s*X)
    b.step("3-4", "Seat the red button at the front. Close the axle with the thin black lever on the outside.|Vend den røde knappen fremover. Lås akselen med den tynne svarte armen på utsiden.|Направьте красную кнопку вперёд. Закройте ось тонким чёрным рычагом снаружи.|Richte den roten Taster nach vorn. Sichere die Achse außen mit dem dünnen schwarzen Hebel." if touch else
           "Slide the colour sensor onto the axle. Fit the thin lever on the other side with its pin in the sensor foot.|Skyv fargesensoren inn på akselen. Fest den tynne armen på motsatt side med pinnen i sensorfoten.|Наденьте датчик цвета на ось. С другой стороны поставьте тонкий рычаг штифтом в основание датчика.|Schiebe den Farbsensor auf die Achse. Stecke den dünnen Hebel auf die Gegenseite und seinen Stift in den Sensorfuß.")
    b.part(95648 if touch else 95650, WHITE, axis, -X, vertical)
    b.part("33299a", BLACK, tip + s*X, -s*vertical, -s*X)
    return b


def gyro():
    b = make("gyro", "Gyro mast")
    b.chapter("Rear mast|Bakre mast|Задняя стойка|Hinterer Mast")
    b.step("2-4", "Put a 3L axle in each end of one bent white beam. Slide the gyro onto the upper axle, socket facing back.|Sett en 3L-aksel i hver ende av en hvit vinkelbjelke. Skyv gyroen på øvre aksel med kontakten bakover.|Вставьте оси 3L в концы белой изогнутой балки. Наденьте гироскоп на верхнюю ось разъёмом назад.|Stecke je eine 3L-Achse in die Enden eines weißen Winkelbalkens. Schiebe den Gyrosensor mit der Buchse nach hinten auf die obere Achse.", eye=REAR)
    b.part(32348, WHITE, (-1, -10.8, -14.4), Z, X)
    for y, z in ((-10.8, -14.4), (-6, -12)):
        b.axle(3, (0, y, z))
    b.part(99380, WHITE, (0, -10.8, -14.4), -X, Y)
    b.step("4-6", "Hang a second bend between the cheeks. Close with the third beam. Add a 3L axle at the elbow and one at the foot.|Heng en ny vinkel mellom sidene. Lukk med tredje bjelke. Sett en 3L-aksel i knekken og en i foten.|Подвесьте вторую балку между боковинами. Закройте третьей. Вставьте оси 3L в сгиб и основание.|Hänge den zweiten Winkel zwischen die Wangen. Schließe mit dem dritten Balken. Stecke je eine 3L-Achse in Knick und Fuß.", eye=REAR)
    b.part(32348, WHITE, (0, -3, -12), -Z, X)
    b.part(32348, WHITE, (1, -10.8, -14.4), Z, X)
    for y, z in ((-7.8, -14.4), (-3, -12)):
        b.axle(3, (0, y, z))
    b.step("7", "Slide a grey block over each lower axle end. Insert the two red locking pins towards the robot.|Sett en grå kobling på hver ende av den nederste akselen. Før begge røde låsepinner mot roboten.|Наденьте серые соединители на концы нижней оси. Направьте два красных штифта к роботу.|Schiebe graue Verbinder auf beide Enden der unteren Achse. Richte die roten Sicherungsstifte zum Roboter.", eye=REAR)
    for s in PAIR:
        b.part(42003, DARK, (s, -4, -12), X, U)
        b.pin((s, -5, -12), Z, 32054)
    return b


def ultrasound():
    b = make("ultrasonic", "Ultrasonic rangefinder")
    b.chapter("Front crossbar|Fremre tverrbjelke|Передняя перекладина|Vordere Querstrebe")
    b.step("2", "On a seven-hole beam put black pins at the ends and long blue pins either side of the centre. Leave the middle open.|Sett svarte pinner i endene av en sjuhullsbjelke og lange blå pinner på hver side av midten. La midten stå åpen.|На концах балки с семью отверстиями поставьте чёрные штифты. По бокам от центра вставьте длинные синие. Оставьте центр свободным.|Stecke schwarze Stifte in die Enden des Siebenerbalkens und lange blaue neben die Mitte. Lasse die Mitte frei.", eye=REAR)
    b.beam(7, (0, -2, 4), X, Z, GREY)
    for s in PAIR:
        b.pin((3*s, -2, 3.5), Z)
        b.pin((s, -2, 3), -Z, 6558)
    b.step("3-4", "Press on two black T-beams with stems down. Put a black pin through each low hole towards the front.|Trykk på to svarte T-bjelker med stammen ned. Sett en svart pinne fremover i hvert nedre hull.|Насадите две чёрные Т-балки ножками вниз. Вставьте в нижние отверстия чёрные штифты вперёд.|Drücke zwei schwarze T-Balken mit dem Steg nach unten auf. Stecke unten je einen schwarzen Stift nach vorn.", eye=FRONT)
    for s in PAIR:
        b.part(60484, BLACK, (2*s, 0, 3), X, Z)
        b.pin((2*s, 0, 3.5), Z)
    b.step("5", "Press the sensor onto both pins with its two transducers facing forward.|Trykk sensoren inn på begge pinnene med de to lydhodene fremover.|Установите датчик на оба штифта обоими раструбами вперёд.|Drücke den Sensor mit beiden Schallwandlern nach vorn auf die Stifte.")
    # The two rear holes are two studs above the origin of 95652.
    b.part(95652, WHITE, (0, 2, 3), -X, Y)
    return b


def object_build():
    b = make("cuboid", "Colour cuboid")
    b.chapter("Separate target|Frittstående mål|Отдельная мишень|Separates Ziel")
    colours = [(-2, 2, 4), (2, 2, 2), (-2, -2, 1), (2, -2, 14)]
    b.step("2", "Lay a 5 × 7 frame flat. Stand four long blue pins along each long edge, skipping the centre and the next hole in from each end.|Legg en ramme på 5 × 7 flatt. Sett fire lange blå pinner langs hver langside. Hopp over midten og hull nummer to fra hver ende.|Положите раму 5 × 7. Поставьте по четыре длинных синих штифта вдоль длинных сторон, пропуская середину и второе отверстие с каждого конца.|Lege einen 5 × 7-Rahmen flach hin. Setze vier lange blaue Stifte an jeder Längsseite ein. Überspringe die Mitte und das zweite Loch von jedem Ende.")
    b.part(64179, GREY, (0, 0, 0), Z, Y)
    for x, z, c in colours:
        for gap in (-1, 1):
            b.pin((x+gap, -1, z), U, 6558)
    b.step("3-4", "Stack two beams of each colour. Pair green with red and yellow with blue. Insert one black pin into the middle hole of each same-colour stack.|Stable to bjelker av hver farge. Sett grønn ved rød og gul ved blå. Sett én svart pinne i det midterste hullet i hver ensfarget stabel.|Сложите по две балки каждого цвета. Соседние цвета — зелёный с красным и жёлтый с синим. Вставьте штифт в центр каждой стопки.|Stapele je zwei Balken einer Farbe. Grün liegt neben Rot, Gelb neben Blau. Stecke einen schwarzen Stift in das mittlere Loch jedes gleichfarbigen Stapels.")
    for x, z, c in colours:
        for y in (-1, -2):
            b.beam(3, (x, y, z), X, Y, c)
        b.pin((x, -2.5, z), U)
    b.step("5-6", "Build the lid separately. Insert eight black pins in the same pattern. Add the four coloured beams to match the lower stacks when turned over.|Bygg lokket separat. Sett inn åtte svarte pinner i samme mønster. Plasser de fire fargede bjelkene slik at de passer når lokket snus.|Соберите крышку отдельно. Поставьте восемь чёрных штифтов так же. Совместите цвета четырёх балок со стопками после переворота.|Baue den Deckel separat. Setze acht schwarze Stifte im gleichen Muster ein. Ordne die vier Balken so an, dass die Farben nach dem Wenden übereinstimmen.", start=3, eye=(.8, 1, 1))
    b.part(64179, GREY, (0, -4, 0), Z, Y)
    for x, z, c in colours:
        for gap in (-1, 1):
            b.pin((x+gap, -3.5, z), Y)
        b.beam(3, (x, -3, z), X, Y, c)
    return b


def lifter():
    b = make("medium", "Medium motor and lifting fork")
    b.chapter("Right-angle drive|Vinkeldrev|Угловая передача|Winkeltrieb")
    b.step("2-4", "Insert four side pins. Fit a red 2L axle and a knob wheel to the motor output. Add the two upper pins and the 7L cross axle.|Sett inn fire sidepinner. Sett en rød 2L-aksel og et knasthjul på motoren. Monter to øvre pinner og 7L-tverrakselen.|Вставьте четыре боковых штифта. Закрепите кулачковое колесо на красной оси 2L на выходе мотора. Добавьте два верхних штифта и поперечную ось 7L.|Setze vier Seitenstifte ein. Befestige ein Knopfrad mit der roten 2L-Achse am Motor. Ergänze die zwei oberen Stifte und die 7L-Querachse.")
    b.part(99455, WHITE, (0, -4, 6.5), X, U)
    for s in PAIR:
        for y in (-3, -5):
            b.pin((1.5*s, y, 6))
        b.pin((1.5*s, -6, 5))
    b.axle(2, (0, -4, 6.5), Z)
    b.part(32072, BLACK, (0, -4, 7))
    b.axle(7, (0, -6, 4))
    b.step("5", "Put both grey cross blocks on the 7L axle with the pin holes over the motor pins.|Sett begge grå koblingene på 7L-akselen med hullene over motorpinnene.|Наденьте серые соединители на ось 7L отверстиями на штифты мотора.|Schiebe beide grauen Verbinder auf die 7L-Achse und über die Motorstifte.", eye=REAR)
    for s in PAIR:
        b.part(42003, DARK, (2*s, -6, 4), U, Z)

    def bracket(s):
        b.part(41678, BLACK, (2*s, -4.5, 3), U, X)
        b.axle(3, (2*s, -5, 3), Y)
        b.part(32291, BLACK, (2*s, -4.5, 3), U, Z)
        for y in (-5, -4):
            b.pin((2.5*s, y, 4))
        b.part(60484, BLACK, (2*s, -4, 8), U, -X)
        b.part(32526, WHITE, (3*s, -4, 8), U, -X)

    b.step("6-8", "Join the split and solid blocks on a vertical 3L axle. Add two pins. Fasten a T-beam and a white L on this side. Point the split block’s two holes back towards the bridge and the other two towards the fork.|Samle delt og hel kobling på en loddrett 3L-aksel. Legg til to pinner. Fest en T-bjelke og en hvit L på denne siden. Vend de to hullene i den delte koblingen bakover mot broen og de to andre mot gaffelen.|Соедините раздельный и цельный блоки вертикальной осью 3L. Вставьте два штифта. Закрепите Т-балку и белый уголок. Два отверстия раздельного блока направьте назад к перемычке, а два других к вилке.|Verbinde geteilten und festen Block mit einer senkrechten 3L-Achse. Füge zwei Stifte hinzu. Befestige T-Balken und weißen Winkel auf dieser Seite. Die beiden Löcher des geteilten Blocks zeigen nach hinten zur Brücke, die anderen zwei zur Gabel.", eye=FRONT)
    bracket(1)
    b.step("9-10", "Fit a red sleeve and 5L axle through the white L. Add the yellow half bush. Insert a 6L axle from the other side through the second knob wheel into the sleeve.|Sett rød hylse og 5L-aksel gjennom vinkelen. Fest gul halvbøssing. Skyv en 6L-aksel fra motsatt side gjennom det andre knasthjulet inn i hylsen.|Вставьте красную муфту и ось 5L в уголок. Добавьте жёлтую полувтулку. С другой стороны проденьте ось 6L через второе кулачковое колесо в муфту.|Setze rote Hülse und 5L-Achse in den Winkel. Füge die gelbe Halbbuchse hinzu. Schiebe die 6L-Achse von der Gegenseite durch das zweite Knopfrad in die Hülse.")
    b.axle(5, (3, -4, 8))
    b.wheel(59443, RED, (.5, -4, 8))
    b.wheel("32123a", YELLOW, (3.75, -4, 8))
    b.axle(6, (-2.5, -4, 8))
    b.part(32072, BLACK, (-1, -4, 8), (Y-Z).unit(), (Y+Z).unit())
    b.step("11-13", "Mirror the vertical bracket, T-beam and white L. Add the second half bush. Check the two knob wheels meet at right angles. Aim one knob between two on the other wheel before seating the shaft.|Speilvend det loddrette festet, T-bjelken og den hvite vinkelen. Sett på den andre halvbøssingen. Kontroller at knasthjulene møtes i rett vinkel. La én knott peke mellom to på det andre hjulet før akselen skyves inn.|Зеркально соберите крепление, Т-балку и белый уголок. Добавьте вторую полувтулку. Проверьте, что колёса стоят под прямым углом. Перед установкой оси направьте выступ одного колеса между двумя выступами другого.|Spiegle Halter, T-Balken und weißen Winkel. Füge die zweite Halbbuchse hinzu. Prüfe die rechtwinklige Stellung der Knopfräder. Richte vor dem Einschieben der Achse einen Nocken auf die Lücke zwischen zwei Nocken des anderen Rads aus.")
    bracket(-1)
    b.wheel("32123a", YELLOW, (-3.75, -4, 8))
    b.chapter("Moving fork|Bevegelig gaffel|Подвижная вилка|Bewegliche Gabel")
    b.step("14-16", "Slide one bent white arm onto the shaft. Join the two red sleeves and short axles to a black 6L crossbar. Close with the second arm.|Skyv en hvit vinkelarm på akselen. Sett to røde hylser og korte aksler på en svart 6L-aksel. Lukk med den andre armen.|Наденьте белый рычаг на вал. Соедините две красные муфты и короткие оси с чёрной осью 6L. Замкните вторым рычагом.|Schiebe einen weißen Winkelarm auf die Welle. Stecke zwei rote Hülsen und kurze Achsen auf eine schwarze 6L-Achse. Schließe mit dem zweiten Arm.")
    for s in PAIR:
        b.part(32009, WHITE, (4.5*s, 0, 8), U, -X)
        b.wheel(59443, RED, (3*s, 0, 16))
        b.axle(2, (4*s, 0, 16))
    b.axle(6, (0, 0, 16))
    b.step("17-19", "Plug in the motor before sliding it through the bridge. Insert four red pins, two from each side, to lock the brackets.|Koble til motoren før du skyver den gjennom broen. Lås festene med fire røde pinner, to på hver side.|Подключите мотор перед установкой в раму. Закрепите кронштейны четырьмя красными штифтами, по два с каждой стороны.|Schließe das Motorkabel vor dem Einschieben in die Brücke an. Sichere die Halter mit je zwei roten Stiften pro Seite.", eye=REAR)
    for s in PAIR:
        for y in (-5, -4):
            b.pin((3*s, y, 2), -s*X, 32054)
    return b


MOUNT = {
    "color-front": ("5-7", "Use the fork on the D side with the lens forward. Connect 25 cm to input 3 above the wheel.|Bruk gaffelen på D-siden med linsen fremover. Før 25 cm kabel over hjulet til inngang 3.|Установите на вилку со стороны D линзой вперёд. Проведите кабель 25 см над колесом ко входу 3.|Nutze die Gabel auf Seite D mit der Linse nach vorn. Führe 25 cm Kabel über das Rad zu Eingang 3."),
    "color-down": ("5-7", "Turn the same carrier a quarter turn on the D-side fork so the lens faces the floor. Run 25 cm to input 3 clear of the tyre. Allow about 8 mm under the lens on a flat surface.|Drei holderen en kvart omdreining på gaffelen ved D så linsen vender ned. Før 25 cm kabel til inngang 3 utenom dekket. La det være omtrent 8 mm mellom linsen og et flatt underlag.|Поверните держатель на четверть оборота на вилке со стороны D линзой вниз. Проложите кабель 25 см мимо шины ко входу 3. На ровном полу зазор под линзой должен быть около 8 мм.|Drehe den Halter an der Gabel auf Seite D um eine Vierteldrehung mit der Linse nach unten. Führe 25 cm Kabel am Reifen vorbei zu Eingang 3. Auf ebenem Boden bleiben etwa 8 mm Platz unter der Linse."),
    "touch": ("5-7", "Slide onto the A-side fork with the button forward. Run 25 cm to input 1 above the tyre.|Skyv inn på gaffelen ved A med knappen frem. Før 25 cm kabel over dekket til inngang 1.|Наденьте на вилку со стороны A кнопкой вперёд. Проведите кабель 25 см над шиной ко входу 1.|Schiebe den Halter mit dem Taster nach vorn auf die Gabel bei A. Führe 25 cm Kabel über den Reifen zu Eingang 1."),
    "gyro": ("8-10", "Press both pins into the rear five-hole beam. Loop the 50 cm cable above the caster to input 2. Check the upper mast follows the tilt of the EV3 and the loop clears the ball.|Trykk begge pinnene inn i den bakre femhullsbjelken. Før 50 cm kabel over kulehjulet til inngang 2. Se at toppen av masten følger helningen på EV3 og kabelen ikke berører kulen.|Вставьте штифты в заднюю балку с пятью отверстиями. Проведите кабель 50 см над шаровой опорой ко входу 2. Проверьте, что верхняя часть стойки наклонена вместе с EV3, а петля не задевает шар.|Drücke beide Stifte in den hinteren Fünferbalken. Führe 50 cm Kabel über der Kugelrolle zu Eingang 2. Prüfe, ob das obere Mastende wie der EV3 geneigt ist und die Schlaufe die Kugel freilässt."),
    "medium": ("20-21", "Connect the 25 cm lead to A. Keep it above the gears and outside the fork sweep. Seat all four red stops flush. Check the fork can swing freely.|Koble 25 cm kabel til A. Hold den over drevene og unna gaffelen. Trykk inn alle fire røde stoppere til de ligger an. Kontroller at gaffelen kan bevege seg fritt.|Подключите кабель 25 см к A. Проложите его над передачей вне хода вилки. Вставьте все четыре красных упора до конца. Проверьте свободный ход вилки.|Verbinde das 25-cm-Kabel mit A. Halte es über den Rädern des Getriebes und außerhalb des Gabelwegs. Drücke alle vier roten Anschläge bündig ein. Prüfe, ob die Gabel frei schwenkt."),
    "ultrasonic": ("6-9", "Press the two blue pins into the lower front rail. Route 25 cm underneath between the motors and up to input 4, clear of the ball.|Trykk de blå pinnene inn i nedre frontbjelke. Før 25 cm kabel under mellom motorene og opp til inngang 4 utenom kulen.|Вставьте синие штифты в нижнюю переднюю балку. Проведите кабель 25 см снизу между моторами ко входу 4 в обход шара.|Drücke die blauen Stifte in den unteren Frontbalken. Führe 25 cm Kabel unten zwischen den Motoren an der Kugel vorbei zu Eingang 4."),
    "cuboid": ("7", "Close the lid on the four black centre pins. Stand the target separately in front of the robot.|Trykk lokket på de fire svarte midtpinnene. Sett målet løst foran roboten.|Закройте крышку на четырёх чёрных штифтах. Поставьте мишень отдельно перед роботом.|Drücke den Deckel auf die vier schwarzen Mittelstifte. Stelle das Ziel getrennt vor den Roboter."),
}

DIGESTS = {
    "color-down": "15f00147a91a2c3dc81634e339becb2ea81dceb6000bdd58697013ac278c2d0f",
    "color-front": "fa96610a537d30e07f84dcf530066d7da03fd8edc6c95d3c153889ba2e9f8f52",
    "cuboid": "eae5562acd445f1490add93ce89a99ec283febe6552122573cbb9661182058b4",
    "gyro": "5af50391a77a83948b47f35a984a2e593b4bc9a273b573a08372ee017556ec40",
    "medium": "62b5e68fbde046eccd044b2e10580d1fe34fb1419c38001944c9c2953d3ba4a6",
    "touch": "5ef6833f5279837b2bca55382237a80f92aced70ab9afa72c1d066b1d4e3d21c",
    "ultrasonic": "72c4463f77517095a352f002d1894e3a6be42ed7a4b547c078daf47fd3c4b214"
}


def save(path, text):
    path.write_text(text.rstrip() + "\n", encoding="utf8", newline="\n")


def finish_module(b, chassis, render):
    folder, key = b.folder, b.robot
    b.finish()
    groups = stages(folder / "model.ldr")
    rows, jobs = [], []
    shared = key.startswith("color-")
    for i, (_, new) in enumerate(groups, 1):
        old = len(rows)
        rows.extend(new)
        if key != "color-down":
            eye = b.eyes.get(i, (-.78, -.55, 1))
            start = 0 if i not in b.starts else old
            jobs.append([f"steps/{key}-{i:02}.png", eye, rows[start:], old-start, 800])
    for name, eye in [("front", [0, 0, 1]), ("side", [1, 0, 0]),
                      ("back", [0, 0, -1]), ("overview", FRONT)]:
        jobs.append([name + ".png", eye, rows, 0, 900])
    n = len(groups) + 1
    eye = {"gyro": REAR, "color-down": (-1, .3, .63)}.get(key, (-.82, -.57, 1))
    base_rows = [] if key == "cuboid" else chassis
    jobs.append([f"steps/{key}-{n:02}.png", eye, base_rows + rows, len(base_rows), 1000])
    if render:
        render_jobs(folder, jobs)
    pages, words = MOUNT[key]
    final = four(words)
    manual = folder / "BUILD.md"
    doc = manual.read_text(encoding="utf8").replace("AUDIT.md", "../AUDIT.md")
    doc = doc.replace(f"{len(groups)} stages", f"{n} stages")
    yaml = (folder / "assemblies.yml").read_text(encoding="utf8")
    if shared:
        doc += "\n*Steps 1–2 are common to the two colour sensor orientations.*\n"
        if key == "color-down":
            doc = doc.replace("(steps/color-down-", "(../color-front/steps/color-front-")
            yaml = yaml.replace("plate: color-down-", "plate: color-front-")
    doc += f"\n### {n}\n\n{final[0]}\n\n[LEGO pp. {pages}]({b.manual}#page={pages.split('-')[0]})\n\n"
    doc += f"![{final[0]}](steps/{key}-{n:02}.png)\n"
    yaml += f"      - plate: {key}-{n:02}\n        text: {json.dumps(final, ensure_ascii=False)}\n"
    save(manual, doc)
    save(folder / "assemblies.yml", yaml)
    return doc[doc.index("## "):].replace("](steps/", f"]({key}/steps/").replace("](../color-front/", "](color-front/")


def options(render):
    chassis = [r for _, rs in stages(HERE / "model.ldr") for r in rs]
    chapters = ["\n## Optional builds\n", "Choose one configuration at a time. Each chapter starts again with loose parts and has its own numbering. The A and D sides are named for the nearest output socket. The cuboid stays separate.\n"]
    audit = ["\n## Separate configurations\n", "Add one module file in the base coordinate system without translating it. Keep the cuboid in its own scene. Run the same two commands above to recreate all the options. [modules.py](modules.py) defines their stages, mounts and views.\n", "| Build | References | LEGO sources | PDF SHA-256 |", "|---|---:|---|---|"]
    for b in (probe("color-front"), probe("color-down"), probe("touch"), gyro(), ultrasound(), lifter(), object_build()):
        key = b.robot
        chapters.append(f"\n## {b.title}\n\n[Part model]({key}/model.ldr) · [Overview]({key}/overview.png) · [Views and steps]({key}/BUILD.md)\n")
        body = finish_module(b, chassis, render)
        chapters.append("\n".join("#" + line if line.startswith("##") else line
                                  for line in body.splitlines()) + "\n")
        count = sum(line.startswith("1 ") for line in b.rows)
        audit.append(f"| [{b.title}]({key}/BUILD.md) | {count} | [Guide]({b.manual}) · [Picture]({b.manual}#page=1) | `{DIGESTS[key]}` |")
    audit.append("\nCompare both colour guides on pp. 2–4. The loose assembly is identical. Both manuals expand those actions and reference one pair of pictures. The installed part frames differ by a quarter turn. The touch carrier is handed. The last image in each chapter shows the attachment on the base, or the closed cuboid. The medium motor and ultrasonic unit use the same front space. No simultaneous fit is implied. The numerical checks above cover the parked geometry. Confirm actual button travel, gear engagement, locking depth, wiring and the fork sweep before use.\n")
    save(HERE / "BUILD.md", (HERE / "BUILD.md").read_text(encoding="utf8") + "\n".join(chapters))
    record = HERE / "AUDIT.md"
    save(record, record.read_text(encoding="utf8").split("\n## Separate configurations")[0].rstrip() + "\n" + "\n".join(audit))
