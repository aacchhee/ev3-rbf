"""Voli direct tilt. +Z is the wall direction. Both wheel axes lie at Y=Z=0."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import basis
from fieldguide import build

source = "https://www.fllcasts.com/materials/761-voli-lego-mindstorms-ev3-robot-measuring-volume"
steps = []
sides = (-1, 1)


def p(pid, colour, x, y, z, axis="xyz"):
    rot = basis(axis) if isinstance(axis, str) else axis
    a, b, c, d, e, f, g, h, i = rot
    assert abs(a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) - 1) < 1e-7, (pid, axis)
    return (pid, colour, x, y, z, rot)


def add(view, parts, en, nb, ru, de, detail=None, earlier=()):
    n = sum(len(s["parts"]) for s in steps)
    row = dict(eye=view, parts=parts, text=[en, nb, ru, de],
               source="FLLCasts 761 · independent classroom variant")
    if detail:
        include = [i for k in earlier for i in steps[k-1]["indices"]]
        row.update(focus=include + list(range(n, n+len(parts))), detail_eye=detail)
    row["indices"] = list(range(n, n+len(parts)))
    steps.append(row)


front = [.55, -.38, 1]
back = [-.48, -.38, -1]
side = [-1, -.38, .42]
under = [.54, 1, .32]

add(under, [p(2780, 0, d*60, 50, z, "yXz") for d in sides for z in (-260, -220)] +
    [p(32523, 4, d*60, 60, -240) for d in sides],
    "Start with two red 3L skids. Insert black pins in both end holes. Keep the centre holes free.",
    "Start med to røde 3L-meier. Sett svarte pinner i endehullene. La midthullene stå åpne.",
    "Соберите две красные опоры 3L. Вставьте чёрные штифты в крайние отверстия. Средние оставьте свободными.",
    "Beginne mit zwei roten 3L-Kufen. Setze schwarze Stifte in die Endlöcher. Die Mitte bleibt frei.")
add(back, [p(32278, 15, d*60, 40, -140) for d in sides],
    "Press a white rail onto each skid at holes 2 and 4 from the rear. Lay them parallel, six modules apart.",
    "Fest en hvit bjelke på hver meie i hull 2 og 4 bakfra. Legg dem parallelt med seks moduler mellom senterlinjene.",
    "Закрепите белые балки на опорах через отверстия 2 и 4 сзади. Расстояние между осями балок равно шести модулям.",
    "Drücke je einen weißen Träger mit Loch 2 und 4 von hinten auf die Kufen. Die Mittellinien liegen sechs Module auseinander.",
    under, [1])
add(front, [p(2780, 0, d*60, 30, z, "yXz") for d in sides for z in (-240, 0)],
    "Insert upright pins at the front tips and over each skid centre. The rear pins sit between the skid pins.",
    "Sett pinner opp ved fremre spiss og midt over hver meie. De bakre pinnene står mellom meiepinnene.",
    "Поставьте штифты вверх на передних концах и над серединой каждой опоры. Сзади они стоят между штифтами опор.",
    "Stecke Stifte vorn an die Spitzen und hinten über die Kufenmitten. Die hinteren Stifte sitzen zwischen den Kufenstiften.",
    [.3, -.6, -1], [2])
add(front, [p(95646, 15, 0, -60, -120)],
    "Seat the EV3 by the outermost holes under both ends. Point A–D forward. The skids remain at the opposite end.",
    "Sett EV3 på de ytterste hullene under begge ender. Vend A–D fremover, med meiene bak.",
    "Установите EV3 крайними нижними отверстиями на штифты. Направьте A–D вперёд, опоры остаются сзади.",
    "Drücke den EV3 mit den äußersten Bodenlöchern an beiden Enden auf. A–D zeigen nach vorn, die Kufen bleiben hinten.",
    under, [3])
add(side, [p(2780, 0, d*90, y, -40) for d in sides for y in (-40, -20)],
    "At the A–D end put two black pins into each vertical row of side holes. Use the lower two positions.",
    "Sett to svarte pinner i hver loddrette hullrekke på sidene ved A–D. Bruk de to nederste hullene.",
    "Со стороны A–D поставьте по два чёрных штифта в каждый вертикальный боковой ряд. Займите два нижних отверстия.",
    "Setze am Ende A–D auf jeder Seite zwei schwarze Stifte in die unteren Löcher der senkrechten Reihe.",
    [1, .25, .35], [4])
add(front, [p(41239, 71, -100, -100, -40, "zxy"), p(32525, 71, 100, -80, -40, "zxy")],
    "Use a 13L post on the negative X side and an 11L post opposite. Fit holes 3 and 4 from the bottom. The tall post will support the sensor axle.",
    "Sett en 13L-stolpe på siden med negativ X og en 11L-stolpe på motsatt side. Bruk hull 3 og 4 nedenfra. Den høye stolpen bærer sensorakselen.",
    "Поставьте стойку 13L со стороны отрицательных X и стойку 11L напротив. Используйте отверстия 3 и 4 снизу. Высокая стойка поддержит ось датчика.",
    "Setze den 13L-Pfosten auf die Seite mit negativem X und den 11L-Pfosten gegenüber. Nutze Loch 3 und 4 von unten. Der hohe Pfosten trägt die Sensorachse.",
    [.55, -.25, -.8], [5])
add(side, [p(2780, 0, d*110, y, -40) for d in sides for y in (-120, -100)] +
    [p(32526, 15, d*120, -140, -40, "ZXy") for d in sides],
    "Add pins at holes 7 and 8 from the bottom of each post. Fit white L beams outside by holes 2 and 3 from their upper tips. Turn both short legs toward the skids.",
    "Sett pinner i hull 7 og 8 nedenfra på hver stolpe. Fest hvite L-bjelker utenpå i hull 2 og 3 ovenfra. Vend de korte armene mot meiene.",
    "Вставьте штифты в отверстия 7 и 8 снизу стоек. Наденьте снаружи белые уголки отверстиями 2 и 3 сверху. Обе короткие стороны направьте к опорам.",
    "Stecke Stifte in Loch 7 und 8 von unten. Drücke außen weiße Winkel mit Loch 2 und 3 von oben auf. Beide kurzen Schenkel zeigen zu den Kufen.",
    [1, -.24, -.4], [6])
add(back, [p(6558, 1, d*120, -60, -40, "XyZ" if d == 1 else "xyz") for d in sides] +
    [p(2780, 0, d*130, -60, -80) for d in sides],
    "Push a blue pin through each elbow and post with one module projecting out. Put black pins in the rear tips. Leave each middle hole open.",
    "Før en blå pinne gjennom hver vinkel og stolpe. La én modul stikke ut. Sett svarte pinner i de bakre spissene. Hold midthullene åpne.",
    "Пропустите синий штифт через каждый угол и стойку, оставив снаружи один модуль. В задние концы вставьте чёрные штифты. Средние отверстия свободны.",
    "Stecke blaue Stifte durch Winkel und Pfosten. Ein Modul ragt nach außen. Setze schwarze Stifte in die hinteren Spitzen. Die Mitte bleibt frei.",
    [.45, -.4, .95], [7])
add(front, [p(95658, 15, d*140, 0, 0) for d in sides],
    "Bring each large motor in from the side. Match both pins to its narrow upper tab. Keep the red hubs at the A–D end.",
    "Skyv inn én stor motor fra hver side. Treff begge pinnene med den smale øvre fliken. De røde navene skal stå ved A–D.",
    "Надвиньте большие моторы с боков, совместив узкие верхние выступы с двумя штифтами. Красные ступицы находятся у A–D.",
    "Schiebe die großen Motoren von außen mit der schmalen oberen Lasche auf beide Stifte. Die roten Naben liegen am Ende A–D.",
    [-1, .35, -.6], [8])
add(under, [p(44294, 71, d*180, 0, 0) for d in sides] +
    [p(3713, 71, d*180, 0, 0, "Zyx") for d in sides],
    "Insert 7L axles flush with the inner hub faces. Fit a full grey bush outside each hub before adding wheels.",
    "Sett inn 7L-aksler i flukt med innsiden av navene. Skyv en hel grå bøssing utenpå hvert nav før hjulene settes på.",
    "Вставьте оси 7L заподлицо с внутренней стороной ступиц. До установки колёс наденьте снаружи по целой серой втулке.",
    "Setze 7L-Achsen innen bündig in die Naben. Schiebe vor den Rädern außen je eine ganze graue Buchse auf.",
    [-.7, .4, 1], [9])
add(side, [p(pid, col, d*210, 0, 0, "Zyx" if d > 0 else "zyX")
              for d in sides for pid, col in ((56908, 71), (41897, 0))] +
    [p("32123a", 14, d*235, 0, 0, "Zyx") for d in sides],
    "Seat both tyres and slide on the wheels with the deep recesses out. Add yellow half bushes. Compare the tyre bottoms with both skid faces.",
    "Legg på dekkene og skyv på hjulene med de dype fordypningene ut. Sett på gule halvbøssinger. Sammenlign undersiden av dekkene med begge meiene.",
    "Установите шины и наденьте колёса глубокими выемками наружу. Закрепите жёлтыми полувтулками. Сравните низ шин с обеими опорами.",
    "Ziehe die Reifen auf. Schiebe die Räder mit der tiefen Seite nach außen auf und setze gelbe Halbbuchsen davor. Vergleiche die Reifenunterseiten mit beiden Kufen.",
    [1, .28, .5], [10])
add(front, [p(2780, 0, d*110, y, -40) for d in sides for y in (-180, -160)] +
    [p(42003, 72, d*120, -180, -40, "zyX") for d in sides],
    "Fit a dark grey block outside each post directly above the white L. Use holes 10 and 11 from the bottom. The top cross points front to back.",
    "Fest en mørkegrå kloss utenpå hver stolpe rett over den hvite vinkelen. Bruk hull 10 og 11 nedenfra. Øverste kryss peker fremover.",
    "Установите тёмно-серые блоки снаружи стоек над белыми уголками. Используйте отверстия 10 и 11 снизу. Верхние кресты направьте вперёд.",
    "Setze außen über jeden weißen Winkel einen dunkelgrauen Block. Nutze Loch 10 und 11 von unten. Das obere Kreuz zeigt nach vorn.",
    back, [6])
add(side, [p(32073, 71, d*120, -200, -40, "zxy") for d in sides] +
    [p(3713, 71, d*120, -200, z, "xyz") for d in sides for z in (-60, -20)],
    "Centre a 5L axle in each top cross. Put a grey bush on either side of each block. Leave one module free at each end.",
    "Sentrer en 5L-aksel i hvert øvre kryss. Sett en grå bøssing på begge sider av hver kloss. La én modul være fri i hver ende.",
    "Отцентрируйте оси 5L в верхних крестах. Наденьте серые втулки с обеих сторон каждого блока. Оставьте на концах по одному модулю.",
    "Zentriere je eine 5L-Achse im oberen Kreuz. Schiebe auf beide Seiten jedes Blocks eine graue Buchse. Lasse an jedem Ende ein Modul frei.",
    front, [12])
add(back, [p(99455, 15, -90, -220, -40, "Zyx")] +
    [p(2780, 0, -80, -200, z, "zxy") for z in (-70, -10)],
    "Set the medium motor across the posts with its red socket facing the top hole in the tall post. Put black pins in the two lower side holes just behind the red face.",
    "Legg den mellomstore motoren på tvers med den røde utgangen mot topphullet i den høye stolpen. Sett svarte pinner i de nederste sidehullene like bak fronten.",
    "Положите средний мотор поперёк красным выходом к верхнему отверстию высокой стойки. Вставьте чёрные штифты в нижние боковые отверстия за красным выходом.",
    "Lege den mittleren Motor quer. Der rote Ausgang zeigt ins oberste Loch des hohen Pfostens. Stecke schwarze Stifte in die unteren Seitenlöcher direkt hinter der roten Stirnseite.",
    [1, .55, .75])
add(front, [p(32278, 15, 0, -200, z, "yzx") for z in (-80, 0)],
    "Press the white bridges on from front and rear. Match hole 2 from each end to the grey axles and hole 4 from the tall side to the black pin.",
    "Trykk på de hvite broene forfra og bakfra. Bruk hull 2 fra hver ende til akslene og hull 4 fra den høye siden til den svarte pinnen.",
    "Наденьте белые перемычки спереди и сзади. Серые оси входят во вторые отверстия от концов, чёрные штифты в четвёртые от высокой стойки.",
    "Drücke die weißen Brücken von vorn und hinten auf. Nutze die zweiten Löcher von beiden Enden für die grauen Achsen und Loch 4 von der hohen Seite für den schwarzen Stift.",
    back, [13, 14])
add(side, [p(60485, 71, -160, -220, -40)] +
    [p(3713, 71, x, -220, -40, "Zyx") for x in (-120, -140, -160, -180, -200)] +
    [p("32123a", 14, -215, -220, -40, "Zyx")],
    "Pass a 9L axle through the tall post into the motor by one module. From the post outwards fit five grey bushes and a yellow half bush. Keep the last 1½ modules free.",
    "Før en 9L-aksel gjennom den høye stolpen én modul inn i motoren. Sett på fem grå bøssinger og en gul halvbøssing fra stolpen og utover. La 1½ modul stå fri.",
    "Проденьте ось 9L через высокую стойку на один модуль в мотор. От стойки наденьте пять серых втулок и жёлтую полувтулку. Оставьте 1½ модуля свободными.",
    "Schiebe eine 9L-Achse durch den hohen Pfosten ein Modul tief in den Motor. Setze ab dem Pfosten fünf graue Buchsen und eine gelbe Halbbuchse auf. Halte 1½ Module frei.",
    [.5, -.6, -1], [6, 14])
add(front, [p(95652, 15, -230, -220, -40, "XyZ"),
    p("32123a", 14, -245, -220, -40, "Zyx")],
    "Slide the sensor rib onto the axle by the centre cross. Aim both eyes forward and add the outer half bush. The red eye centres define the sightline. Keep the plug clear and the EV3 off.",
    "Tre sensorens midtkryss inn på akselen. Vend begge øynene frem og sett på den ytre halvbøssingen. Sentrene på de røde øynene gir siktelinjen. Hold kontakten fri og EV3 avslått.",
    "Наденьте датчик центральным крестом на ось. Направьте оба излучателя вперёд и добавьте наружную полувтулку. Линия визирования проходит между красными центрами. Оставьте разъём свободным и EV3 выключенным.",
    "Schiebe den Sensor mit dem mittleren Kreuz auf die Achse. Richte beide Augen nach vorn und stecke die äußere Halbbuchse auf. Die Mitte zwischen den roten Augen ist die Messlinie. Halte die Buchse frei und den EV3 ausgeschaltet.",
    [-.5, .3, -.75], [16])

for step in steps:
    del step["indices"]

build(__file__, "Voli · 761", "ev3-rbf contributors (challenge by FLLCasts)", source, steps,
      cover=[-.87, -.5, 1], front=[.15, -.15, 1],
      back=[.18, -.2, -1], underside=under)
