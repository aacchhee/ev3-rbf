"""Editable proposal in LDraw units. +Y down. One row per physical occurrence."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import basis
from fieldguide import build

steps = []
side = (-1, 1)
front = (.7, -.45, -1)
rear = (-.65, -.48, 1)
right = (1, -.32, -.42)
left = (-1, -.32, -.42)
low = (.74, .6, -1)
X, Y, Z = "xyz", "yxZ", "zxy"
# Full beams have local holes along Y and length along Z.
along_z, along_y, along_x = "yxZ", "zxy", "yzx"


def p(pid, colour, x, y, z, axis="xyz"):
    return pid, colour, x, y, z, basis(axis) if isinstance(axis, str) else axis


def add(eye, parts, captions, detail=None, close=None):
    start = sum(len(step["parts"]) for step in steps)
    item = dict(parts=parts, eye=eye, text=captions.split("|"),
                source=f"Independent variant · FLLCasts challenge #{number}")
    if detail is not None:
        prior = [i for n in detail for i in steps[n-1]["rows"]]
        item.update(focus=prior + list(range(start, start + len(parts))), detail_eye=close or eye)
    item["rows"] = list(range(start, start + len(parts)))
    steps.append(item)


def finish(title, cover):
    for step in steps:
        del step["rows"]
    build(__file__, title + " · " + number, "ev3-rbf contributors (challenge by FLLCasts)", url, steps,
          cover=cover, front=(.12, -.18, -1), back=(-.18, -.28, 1), underside=(.24, 1, -.3))


number = "576"
url = "https://www.fllcasts.com/materials/576-cron-lego-mindstorms-ev3-crane"

# Luff about X at the rotor. +Z points to the moving jaw.
def twins(pid, colour, spread, y, z, axis=X):
    return [p(pid, colour, 140+s*spread, y, z, axis) for s in side]
def links(centres, depth, y=-370):
    return [p(2780, 0, x, y, z) for x in centres for z in depth]
face = (.85, -.33, 1)
add(face, [p("95646c01", 15, 0, -150, 0, "XZY")] + links((-90, 90), (0,), -70) + links((-90, 90), (0,), -90),
    "Stand the EV3 with the display in front. Fit two black pins low on each side."
    "|Reis EV3 med skjermen foran. Sett to svarte pinner nederst på hver side."
    "|Поставьте блок экраном вперёд. Внизу по бокам установите по два чёрных штифта."
    "|Stelle den EV3 mit dem Display nach vorn. Setze unten beidseits zwei schwarze Stifte ein.", [], left)
add(rear, [p(32526, 71, x, -90, 0, "zxy") for x in (-100, 100)] + links((-110, 110), (0, 40), -10),
    "Seat two grey brackets. Point the feet forward and pin through the heel and toe."
    "|Fest de grå vinklene. Vend føttene frem og sett pinner i hæl og tå."
    "|Установите два уголка носками вперёд. Вставьте штифты у пятки и носка."
    "|Setze beide Winkel mit den Füßen nach vorne auf. Stecke Stifte in Ferse und Spitze.", [1], low)
add(face, [p(32278, 15, x, -10, 0, along_z) for x in (-120, 120)],
    "Place holes 8 and 10 of each white skid over the pins, counting from the back."
    "|Sett hull 8 og 10 i hver hvite meie på pinnene, telt bakfra."
    "|Наденьте белые полозья отверстиями 8 и 10, считая сзади."
    "|Setze die weißen Kufen mit Loch 8 und 10 von hinten auf.")
add(rear, [p(43093, 1, 130, -10, 140), p(2780, 0, 130, -10, 120), p(95652, 15, 140, -10, 140, "XyZ")],
    "Point the ultrasonic eyes out along the right skid. Seat the sensor cross on the blue axle end. Leave the socket clear."
    "|Rett ultralydsensoren frem langs høyre meie. Sett krysset på den blå akselenden. Hold kontakten fri."
    "|Направьте ультразвуковой датчик вперёд по правому полозу. Посадите крест на синюю полуось. Оставьте разъём свободным."
    "|Richte den Ultraschallsensor entlang der rechten Kufe nach vorne. Setze das Kreuz aufs blaue Achsende. Halte die Buchse frei.", [3], right)
add(face, [p(6558, 1, 100, y, 0) for y in (-230, -190)] + [p(32523, 0, 100, -210, 0, along_y)],
    "Insert the short blue ends high on the right. Slip a 3L spacer over the pins."
    "|Sett kortendene høyt på høyre side. Tre på en 3L-bjelke."
    "|Вставьте короткие синие концы вверху справа. Наденьте проставку 3L."
    "|Stecke die kurzen blauen Enden oben rechts ein. Schiebe einen 3L-Abstandhalter auf.", [1], right)
add(face, [p(95658, 15, 140, -370, 0, "xzY")] + links((110, 170), (-20, 20)),
    "Stand the motor on its tail with the hub above the brick. Match the two flange holes, then flank both hub crosses with black pins."
    "|Reis motoren med navet over klossen. Treff de to flenshullene og sett svarte pinner på hver side av begge navkryss."
    "|Поставьте мотор ступицей над блоком. Совместите два отверстия фланца, поставьте чёрные штифты по сторонам крестов обеих ступиц."
    "|Richte den Motor mit der Nabe über dem Stein auf. Triff die beiden Flanschlöcher und stecke schwarze Stifte neben beide Nabenkreuze.", [5], left)
add(right, twins(32278, 15, 40, -370, 0, along_z),
    "Support both ends. Press holes 7 and 9 of the white jib halves over the drive pins."
    "|Støtt begge ender. Trykk hull 7 og 9 i begge bomhalvdeler på drivpinnene."
    "|Подоприте оба конца. Установите белые половины стрелы отверстиями 7 и 9 на приводные штифты."
    "|Stütze beide Enden. Drücke Loch 7 und 9 beider weißen Ausleger auf die Antriebsstifte.", [6], front)
add(front, links((110, 170), (-140, -100)) + twins(40490, 71, 20, -370, -180, along_z),
    "Splice the two 9L rails inside the rear ends. Keep the outermost holes aligned."
    "|Skjøt to 9L-bjelker på innsiden bak. Rett inn ytterhullene."
    "|Закрепите две балки 9L изнутри на задних концах. Совместите крайние отверстия."
    "|Verbinde die beiden 9L-Träger innen am Heck. Richte die äußeren Löcher aus.", [7], low)
add(front, [p(3708, 0, 140, -370, -260)] + [p(3713, 71, x, -370, -260, "zyX") for x in (100, 140, 180)],
    "Pass a 12L axle through the rear holes. Trap one bush between the rails and one outside each."
    "|Før en 12L-aksel gjennom bakhullene. Sett en bøssing mellom bjelkene og en på hver utside."
    "|Вставьте ось 12L сзади. Поставьте одну втулку между балками и по одной снаружи."
    "|Schiebe eine 12L-Achse durch die hinteren Löcher. Setze eine Buchse zwischen die Träger und je eine außen.", [8], right)
add(front, [p(pid, c, 140+s*80, -370, -260, "Zyx" if s > 0 else "zyX") for s in side for pid, c in ((56908, 71), (41897, 0))],
    "Rear ballast is required. Fit the tyres on the rims and centre them on the exposed ends. This pair is illustrative. Keep the jib supported."
    "|Motvekt bak er nødvendig. Sett dekkene på felgene og sentrer dem på endene. Paret er et eksempel. Støtt bommen."
    "|Нужен задний противовес. Наденьте шины на диски и поставьте на концы оси. Эта пара для примера. Подпирайте стрелу."
    "|Gegengewicht hinten erforderlich. Ziehe die Reifen auf und zentriere sie auf den Enden. Das Paar ist ein Beispiel. Stütze den Ausleger.", [9], low)
add(rear, links((110, 170), (100, 140)) + twins(41239, 71, 20, -370, 220, along_z),
    "Add two 13L forward rails on the inside, using holes 1 and 3 from their rear ends."
    "|Fest to 13L-bjelker foran på innsiden, bruk hull 1 og 3 bakfra."
    "|Закрепите спереди изнутри две балки 13L через отверстия 1 и 3 сзади."
    "|Setze zwei 13L-Träger vorne innen an. Nutze Loch 1 und 3 von hinten.", [7], front)
add(face, twins(32526, 15, 40, -290, 220, "zXY" ) + links((110, 170), (220, 260)),
    "Fit two white cheeks at the fixed jaw. Point their short legs forward along the jib."
    "|Fest to hvite sider ved den faste kjeven. Vend de korte beina frem langs bommen."
    "|Установите две белые опоры неподвижной губки короткими плечами вперёд."
    "|Befestige zwei weiße Wangen an der festen Backe. Die kurzen Schenkel zeigen nach vorn.", [11], left)
add(right, twins(32526, 71, 20, -350, 220, "zxy") + [p(2780, 0, x, y, 220) for x in (110, 170) for y in (-350, -290)],
    "Add the two grey fingers inside the cheeks. Join each with two pins. Both tips point towards the opening."
    "|Sett grå fingre innenfor sidene. Bruk to pinner på hver. Begge spissene peker inn mot åpningen."
    "|Закрепите серые пальцы изнутри двумя штифтами каждый. Оба конца смотрят в проём."
    "|Setze die grauen Finger innen ein. Nimm je zwei Stifte. Beide Spitzen zeigen zur Öffnung.", [12], low)
add(face, twins(32526, 15, 40, -290, 320, "ZxY") + links((110, 170), (280, 320)),
    "Mirror the last white brackets at the nose with short legs facing back. Leave the middle bearing holes free."
    "|Speil de siste hvite vinklene i nesen med korte bein bakover. Hold lagerhullene åpne."
    "|Зеркально установите передние белые уголки короткими плечами назад. Оставьте отверстия под ось свободными."
    "|Setze die weißen Winkel an der Spitze spiegelbildlich mit kurzen Schenkeln nach hinten ein. Lass die Lagerlöcher frei.", [12], left)
add(face, [p(2780, 0, 190, y, 320) for y in (-330, -290)] + [p(99455, 15, 190, -310, 320, "yzx")],
    "Seat the medium motor outside the right cheek. Use the two holes above and below its output."
    "|Fest mellomstor motor utenpå høyre side. Bruk hullene over og under utgangen."
    "|Закрепите средний мотор снаружи справа через отверстия над и под выходом."
    "|Setze den mittleren Motor außen rechts an. Nutze die Löcher über und unter dem Abtrieb.", [14], right)
add(rear, twins(32140, 4, 20, -310, 320, "ZXy") + [p(44294, 71, 140, -310, 320)] + [p(3713, 71, x, -310, 320, "zyX") for x in (80, 140)],
    "Line up the red fingers with their tips inward. Thread the axle from the left through the fingers and centre bush into the motor. Retain at the left."
    "|Rett inn røde fingre med spissene innover. Før akselen fra venstre gjennom fingrene og midtbøssingen inn i motoren. Lås til venstre."
    "|Направьте красные пальцы внутрь. Слева вставьте ось через пальцы и среднюю втулку в мотор. Поставьте фиксатор слева."
    "|Richte die roten Spitzen nach innen. Schiebe die Achse von links durch Finger und Mittelbuchse in den Motor. Sichere links.", [14], left)
add(rear, [p(6558, 1, 140, -250, 300)] + [p(32523, 4, 140, -250, 300, along_y)],
    "Tie the tips together. With the jib supported, inspect the shaft ends and ballast on the drawing only. No power or load. Balance remains untested."
    "|Bind spissene sammen. Støtt bommen. Kontroller akselender og motvekt bare på tegningen. Ingen strøm eller last. Balansen er uprøvd."
    "|Соедините кончики. Подоприте стрелу. Сверяйте ось и противовес только с рисунком. Без питания и груза. Баланс не проверен."
    "|Verbinde die Spitzen. Stütze den Ausleger. Prüfe Achsenden und Gegengewicht nur in der Zeichnung. Kein Strom oder Last. Balance ungeprüft.", [16], low)

# Isolate the mounting pins before the motor closes the bracket.
steps[14]["focus"] = steps[13]["rows"] + steps[14]["rows"][:2]
finish("Cron · Low tower crane", (-.95, -.38, .47))
