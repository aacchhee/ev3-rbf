"""BOBB3E from LEGO's 72-page instructions. Coordinates in LDraw units."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import *

STEPS = []
rows = []
sides = (-1, 1)
beam = {2: 60483, 3: 32523, 5: 32316, 7: 32524, 9: 40490, 11: 32525, 13: 41239, 15: 32278}
tan = 19

rim_check = (
    "Spacer depth is estimated. Spin both rims and check for rubbing on the outer rail.",
    "Avstanden er anslått. Drei begge felgene og sjekk at de går fri av den ytre bjelken.",
    "Глубина установки втулок примерная. Прокрутите оба обода и проверьте зазор у наружной балки.",
    "Die Einstecktiefe ist geschätzt. Drehe beide Felgen und achte auf Abstand zum äußeren Träger.")
tower_check = (
    "Count down the outer 5-hole beam. Leave the top hole free for the lift shaft. Fit the long blue pins in holes 2 and 4 and point the grey pivot outwards from hole 3. Leave hole 5 empty.",
    "Tell ovenfra på den ytre 5-hullsbjelken. La øverste hull stå åpent for løfteakselen. Sett de lange blå pinnene i hull 2 og 4 og la den grå tappen stikke ut av hull 3. La hull 5 stå tomt.",
    "Считайте отверстия наружной балки сверху. Оставьте первое свободным для оси подъёма. Вставьте длинные синие штифты во второе и четвёртое отверстия, а серый штифт направьте наружу из третьего. Пятое оставьте пустым.",
    "Zähle am äußeren 5er-Träger von oben. Lass das oberste Loch für die Hubachse frei. Stecke die langen blauen Stifte in Loch 2 und 4. Der graue Drehstift ragt aus Loch 3 nach außen. Loch 5 bleibt leer.")
checks = {
    6: rim_check, 15: rim_check,
    21: ("The belt path is approximate. Roll each track by hand and check that the teeth stay centred on both rims.",
         "Beltebanen er omtrentlig. Rull hvert belte for hånd og se at tennene holder seg midt på begge felgene.",
         "Положение ленты приблизительное. Прокрутите каждую гусеницу рукой. Зубцы должны оставаться по центру обоих ободов.",
         "Der Kettenverlauf ist geschätzt. Bewege beide Ketten von Hand und prüfe, ob die Zähne auf beiden Felgen mittig bleiben."),
    22: tower_check, 28: tower_check,
    41: ("The bevel depth is inferred. Turn the long axle gently and check that the small gear follows without skipping.",
         "Dybden på vinkelhjulet er anslått. Drei den lange akselen forsiktig og se at det lille hjulet følger uten å hoppe.",
         "Посадка конической шестерни примерная. Слегка поверните длинную ось. Малая шестерня должна вращаться без проскальзывания.",
         "Die Tiefe des Kegelrads ist geschätzt. Drehe die lange Achse vorsichtig und prüfe, ob das kleine Rad ohne Überspringen mitläuft."),
    56: ("Align each top hole with its red axle joiner and insert a 3L axle from outside. Pin the red rails to the front T supports. Leave slack in the A and 4 leads.",
         "Rett inn hvert topphull mot den røde akselkoblingen og sett inn en 3L-aksel utenfra. Fest de røde skinnene til T-støttene foran. La kablene til A og 4 ha litt slakk.",
         "Совместите верхнее отверстие каждой стойки с красной муфтой и вставьте снаружи ось 3L. Закрепите красные балки на передних Т-образных опорах. Оставьте запас длины у кабелей A и 4.",
         "Richte jedes oberste Loch auf den roten Achsverbinder aus und schiebe von außen eine 3L-Achse ein. Befestige die roten Träger an den vorderen T-Stützen. Lass den Kabeln an A und 4 etwas Spiel."),
    70: ("The drawing shows one position. The travel limits are unknown. Move the empty forks slightly by hand. Both tines should rise together and stay clear of the tracks.",
         "Tegningen viser én stilling. Endestillingene er ukjente. Løft den tomme gaffelen litt for hånd. Begge tennene skal stige sammen og gå fri av beltene.",
         "Показано одно положение. Пределы хода неизвестны. Слегка приподнимите пустые вилы рукой. Оба зубца должны подниматься вместе, не задевая гусеницы.",
         "Die Zeichnung zeigt eine Stellung. Die Endlagen sind unbekannt. Hebe die leere Gabel von Hand etwas an. Beide Zinken sollen zusammen steigen und die Ketten freilassen."),
}


def stage(start, stop, en, nb, ru, de, eye=None):
    words = [en, nb, ru, de]
    if start in checks:
        words = [a + " " + b for a, b in zip(words, checks[start])]
    STEPS.append((start, stop, words, rows.copy(), eye or EYE))
    rows.clear()


def put(pid, col, x, y, z, code='xyz'):
    part(rows, pid, col, x, y, z, code)


def pin(x, y, z, direction='xyz', pid=2780):
    put(pid, {2780:black, 6558:blue, 43093:blue, 32054:red,
              32556:tan, 3673:grey}[pid], x, y, z, direction)


def bar(length, x, y, z, code='Yxz', color=black):
    put(beam[length], color, x, y, z, code)


def across(side):
    return 'xyz' if side > 0 else 'XyZ'


def hub(side):
    return 'Zyx' if side > 0 else 'zyX'

SHA256 = "8342770709d5a5b17e7bee04adc6821bbfecb1b65b2b8de510fe888ca45131ff"
EYE = [-1.05, -0.62, 1.18]
rear = [-0.8, -0.5, -1.2]
bottom = [0.6, 1.2, 0.8]

# The drive hubs lie on the X axis. Positive Z is the fork end.
put(64179, grey, 0, 0, -160, 'zyX')
for s in sides:
    put(95658, white, 60*s, 0, 0)
    for z in (-140, -180):
        pin(80*s, 0, z, across(s), 6558)
stage(2, 2,
      "Lay both motors sockets back. Centre the small frame between their feet and slide in four long pins.",
      "Legg begge motorene med kontaktene bak. Sentrer den lille rammen mellom føttene og sett inn fire lange pinner.",
      "Положите моторы разъёмами назад. Установите малую раму между опорами и вставьте четыре длинных штифта.",
      "Lege beide Motoren mit den Buchsen nach hinten. Setze den kleinen Rahmen zwischen die Füße und schiebe vier lange Stifte ein.", bottom)
for s in sides:
    put(60484, black, 40*s, -100, -60, 'zxy')
    for z in (-40, -80):
        pin(60*s, -60, z, across(s), 6558)
    put(6536, red, 40*s, -120, -220)
    pin(40*s, -100, -210, 'zyX')
stage(3, 3,
      "Turn upright. Fix a T inside each front lug and a red block above each socket. Leave the axle holes horizontal.",
      "Snu modellen. Fest en T-bjelke innenfor hvert fremre feste og en rød kloss over hver kontakt. La akselhullene ligge vannrett.",
      "Переверните узел. Изнутри поставьте Т-балки на передние опоры, над разъёмами закрепите красные блоки. Отверстия под оси должны быть горизонтальны.",
      "Drehe den Aufbau um. Befestige innen an jeder vorderen Lasche einen T-Träger und über jeder Buchse einen roten Block. Die Achslöcher liegen waagerecht.", rear)


def track(s, start, label):
    eye = [s*1.3, -0.55, 0.65]
    bar(15, 120*s, 0, -140)
    for z in (-260, -180, -60, -20):
        pin(130*s, 0, z)
    for z in (-240, -160, -120):
        pin(110*s, 0, z)
    for z in (-220, -100):
        pin(120*s, 0, z, across(s), 6558)
    put(87083, dark, 90*s, 0, 0, across(s))
    put(32270, black, 100*s, 0, 0, hub(s))
    stage(start, start,
          f"Start the {label[0]} track with a 15-hole beam. Fit the stop axle and the 12-tooth gear at the front, teeth inboard.",
          f"Begynn med bjelken med 15 hull på {label[1]} side. Sett inn stoppakselen foran og 12-tannshjulet på innsiden.",
          f"Начните {label[2]} гусеницу с балки на 15 отверстий. Спереди установите ось с упором и шестерню на 12 зубьев с внутренней стороны.",
          f"Beginne das {label[3]} Laufwerk mit dem 15er-Träger. Setze vorne die Achse mit Anschlag und innen das Zahnrad mit 12 Zähnen ein.", eye)
    for z in (-40, -260):
        bar(3, 140*s, 0, z)
    bar(7, 140*s, 0, -160)
    bar(5, 100*s, 0, -140)
    put(32009, black, 100*s, 0, -360, 'YXZ')
    pin(110*s, 0, -200, across(-s), 43093)
    stage(start+1, start+1,
          "Place two short bearings outside. Bridge them with the 7-hole beam. Turn the double bend up at the rear.",
          "Legg to korte lagerbjelker på utsiden og en 7-hulls bjelke mellom dem. La den doble knekken peke opp bak.",
          "Поставьте снаружи две короткие опоры, между ними балку на 7 отверстий. Двойной изгиб сзади направьте вверх.",
          "Setze außen zwei kurze Lager und dazwischen den 7er-Träger ein. Richte die doppelte Biegung hinten nach oben.", eye)
    put(32269, black, 100*s, 0, -40, hub(s))
    put(32209, dark, 145*s, 0, -40, across(s))
    for z in (-40, -280):
        put(56145, black, 170*s, 0, z, hub(s))
        put('32123b', yellow, 185*s, 0, z, hub(s))
    put(3706, black, 150*s, 0, -280)
    put(48989, grey, 160*s, 0, -180, 'yzx')
    put(32138, grey, 160*s, 0, -130, 'xzY')
    pin(180*s, 0, -180, across(s), 6558)
    bar(7, 180*s, 0, -160)
    for z in (-220, -100):
        pin(190*s, 0, z)
    bar(15, 200*s, 0, -160)
    stage(start+2, start+6,
          "Mesh the 20-tooth gear two holes behind the pinion. Fit both rims with yellow half bushes, the grey spacers and outer rail. Slide onto the drive hub.",
          "La 20-tannshjulet gripe inn to hull bak det lille hjulet. Monter felgene med gule halvbøssinger, grå avstandsstykker og ytre bjelke. Skyv inn på drivnavet.",
          "Установите шестерню на 20 зубьев через два шага от малой. Поставьте обода с жёлтыми полувтулками, серые распорки и наружную балку. Соедините с приводом.",
          "Setze das 20er-Zahnrad zwei Löcher hinter das Ritzel. Montiere beide Felgen mit gelben Halbbuchsen, graue Abstandhalter und den Außenträger. Schiebe die Einheit auf die Antriebsnabe.", eye)
    bar(9, 100*s, 20, -180, 'zyX')
    bar(3, 40*s, 20, -220, 'zyX')
    put(48989, grey, 40*s, 20, -200, 'Yxz')
    for z in (-160, -200):
        put(42003, red, 140*s, 20, z, 'Yxz' if s<0 else 'yxZ')
        pin(160*s, 10, z, 'yxZ', 43093)
    for x in (120, 140):
        pin(x*s, 20, -180, 'zyX', 6558)
    for x in (20, 60):
        pin(x*s, 10, -220, 'yxZ')
    stage(start+7, start+7,
          "Underneath, bridge the frame and track with the 9-hole beam. Press both blue axle pins into the grey spacer.",
          "Bind rammen og beltet sammen under med 9-hullsbjelken. Trykk begge blå akselpinnene inn i det grå mellomstykket.",
          "Снизу свяжите раму с гусеницей балкой на 9 отверстий. Вставьте оба синих штифта с полуосью в серую распорку.",
          "Verbinde unten Rahmen und Laufwerk mit dem 9er-Träger. Drücke beide blauen Achsstifte in das graue Zwischenstück.", [s*0.9, 1.3, -0.6])


track(-1, 4, ("right", "høyre", "правую", "rechte"))
for z in (-260, -300):
    put(32034, red, 0, 0, z, 'zyX')
    for s in sides:
        put(4519, grey, 40*s, 0, z)
        pin(80*s, 0, z, across(s), 32054)
for s in sides:
    put(32184, red, 40*s, 0, -280, 'xZy')
    put(32526, black, 80*s, -80, -300, 'zxy')
stage(12, 12,
      "Build the red rear ladder on four short axles. Add the L supports with their tall arms up and pin the ladder into the first rail.",
      "Bygg den røde stigen bak på fire korte aksler. Sett L-støttene med den lange armen opp og fest stigen til den første skinnen.",
      "Соберите заднюю красную перемычку на четырёх коротких осях. Поставьте Г-образные опоры длинными концами вверх и соедините с первой боковиной.",
      "Baue die rote Leiter auf vier kurzen Achsen. Setze die L-Stützen mit dem langen Arm nach oben auf und stecke die Leiter in den ersten Träger.", rear)
track(1, 13, ("left", "venstre", "левую", "linke"))
for s in sides:
    # Two straight runs and two six-link returns per one-piece belt.
    for flip in (0, 180):
        for i in range(12):
            put('53992k01', 256, s*175, 0, -50-20*i, tilt('zyX', flip))
        for i in range(6):
            put('53992k02', 256, s*175, 0, -280 if flip==0 else -40, tilt('zyX', flip-30*i))
stage(21, 21,
      "Stretch one continuous belt over each pair of rims. Centre both runs between the rails.",
      "Tre ett sammenhengende belte rundt hvert felgpar. Sentrer beltene mellom skinnene.",
      "Натяните на каждую пару ободов по одной цельной гусенице. Расположите их по центру между балками.",
      "Ziehe je ein durchgehendes Band um jedes Felgenpaar. Richte beide Bänder mittig zwischen den Trägern aus.")

# PDF pp. 22–24 and 28–30. The outside 5L is the shaft bearing.
# Its five holes, top to bottom, carry the shaft, pin, pivot, pin and no fastener.
lift_y, lift_z = -220, -220
free_y = lift_y + 40
for s,n in ((-1,22),(1,28)):
    view = [s, -0.45, -1]
    put(32140, black, 80*s, -140, lift_z, 'ZxY')
    for y in (lift_y + 20, lift_y + 60):
        pin(80*s, y, lift_z, across(s), 6558)
    pin(70*s, -200, -240)
    pin(70*s, -140, lift_z, across(s), 43093)
    bar(5, 60*s, -200, -260)
    bar(5, 100*s, free_y, lift_z, 'zxy')
    pin(110*s, free_y, lift_z, across(s), 3673)
    put(32526, black, 60*s, -120, -300, 'Yxz')
    bar(9, 80*s, -180, -300, 'zxy')
    for y in (-240, -220, -200, -120):
        pin(70*s, y, -300)
    stage(n, n+2,
          "Build a tower around the 4 × 2 elbow. Join both crosspieces to the 9-hole upright.",
          "Bygg et tårn rundt 4 × 2-vinkelen. Fest begge tverrstykkene til 9-hullsstolpen.",
          "Соберите стойку вокруг уголка 4 × 2. Закрепите обе поперечины на стойке с 9 отверстиями.",
          "Baue einen Turm um den 4 × 2-Winkel. Verbinde beide Querträger mit dem 9er-Pfosten.", view)
    # The rear 9L ends immediately above the p. 12 L support at x = ±80.
    put(32009, black, 100*s, -220, -300, 'ZxY')
    put(42003, red, 60*s, -240, -300, 'zyX')
    pin(60*s, -260, -310, 'zyX', 43093)
    for y in (-180, -80):
        pin(90*s, y, -300)
    pin(110*s, -140, -300)
    pin(100*s, -100, -300, across(-s), 6558)
    pin(90*s, -60, -300, across(s), 43093)
    put(6536, red, 80*s, -120, lift_z)
    pin(80*s, -100, -210, 'zyX')
    put(6587, 28, 60*s, -120, lift_z, across(s))
    stage(n+3, n+5,
          "Point the double bend backwards. Pin this tower to its rear L support and secure the red blocks with the studded axle.",
          "La den doble knekken peke bakover. Fest tårnet til den bakre L-støtten og lås de røde klossene med akselen med knott.",
          "Направьте двойной изгиб назад. Закрепите стойку на задней Г-образной опоре и зафиксируйте красные блоки осью с шипом.",
          "Richte den doppelten Knick nach hinten. Stecke den Turm auf seine hintere L-Stütze und sichere die roten Blöcke mit der Noppenachse.", view)

put(95646, white, 0, -140, -400, 'xzY')
for s in sides:
    for y in (-60, -220):
        pin(100*s, y, -360, across(-s), 32054)
stage(34, 37,
      "Route four 25 cm leads before fitting the brick screen out. Seen from the screen, connect the left drive to C and right to B. Reserve A for the lift and 4 for infrared. Fit four red locking pins.",
      "Legg fire 25 cm kabler før du monterer EV3 med skjermen ut. Sett fra skjermen går venstre motor til C og høyre til B. Hold av A til løftet og 4 til IR. Sett inn fire røde låsepinner.",
      "Проложите четыре кабеля по 25 см. Установите блок экраном наружу. Со стороны экрана левый привод подключите к C, правый к B. Оставьте A для подъёма и 4 для ИК-датчика. Вставьте четыре красных фиксатора.",
      "Verlege vier 25-cm-Kabel. Setze den EV3 mit dem Display nach außen ein. Vom Display aus gesehen kommt der linke Antrieb an C, der rechte an B. Halte A für den Hub und 4 für Infrarot frei. Setze vier rote Sicherungsstifte ein.", rear)
for s in sides:
    put(64681 if s<0 else 64393, white, 100*s, -20, -400, 'zXY' if s>0 else 'ZxY')
    for y in (-60, -100):
        pin(90*s, y, -400)
    # The two side pins enter the grey block along X. Its four pegs point along Z.
    bar(3, 120*s, -120, -320, 'xZy')
    put(48989, grey, 120*s, -120, -300)
    put(64393 if s<0 else 64681, white, 120*s, -60, -280, 'XZY')
stage(38, 40,
      "Fit the long white panels in pairs. The tips face up. On each tower use a short beam and a four-pin spacer behind the panel.",
      "Monter de lange hvite panelene parvis med spissene opp. Bruk en kort bjelke og et mellomstykke med fire pinner bak panelet på hvert tårn.",
      "Попарно установите длинные белые панели остриём вверх. На каждой стойке поставьте за панелью короткую балку и блок с четырьмя штифтами.",
      "Bringe die langen weißen Verkleidungen paarweise mit der Spitze nach oben an. Lege an jedem Turm einen kurzen Träger und einen Vierstift-Verbinder hinter die Verkleidung.", rear)

# Local inclined bed. Z follows the medium motor from shaft to socket.
from math import atan2, degrees
# The p. 60 front pins run through (y,z)=(-100,-60), ten stud pitches from the shaft.
# The 120 by 160 triangle fixes the pitch without rounding either attachment.
pitch = -degrees(atan2(-100 - lift_y, -60 - lift_z))


def bed(pid, col, x, y, z, code='xyz'):
    c, t = cos(radians(pitch)), sin(radians(pitch))
    put(pid, col, x, lift_y+c*y-t*z, lift_z+t*y+c*z, tilt(code, pitch))


bed(64178, grey, 0, 0, 0)
bed(32498, black, 20, 0, 0, 'Zyx')
bed(75535, grey, -10, 0, 0)
bed(44294, grey, 0, 0, 0)
bed(6589, tan, 0, 0, 48)
bed(99008, tan, 0, 0, 80, 'zyX')
for s in sides:
    bed(59443, red, 70*s, 0, 0, hub(s))
    bed(2780, black, 50*s, 0, 40)
    bed(2780, black, 20*s, 0, 90, 'zyX')
    bed(6558, blue, 60*s, 0, 100, across(s))
stage(41, 43,
      "In the long frame, slide the 7L axle through the sleeve and 36-tooth gear. Leave the red joiners outboard. Mesh the small tan bevel at right angles.",
      "Skyv 7L-akselen gjennom hylsen og 36-tannshjulet i den lange rammen. La de røde skjøtene sitte utenpå. Sett det lille beige vinkelhjulet vinkelrett i inngrep.",
      "В длинной раме проденьте ось 7L через втулку и шестерню на 36 зубьев. Поставьте красные муфты снаружи. Введите малую бежевую шестерню в зацепление под прямым углом.",
      "Schiebe im langen Rahmen die 7L-Achse durch die Hülse und das 36er-Zahnrad. Die roten Verbinder bleiben außen. Setze das kleine beige Kegelrad im rechten Winkel ein.", [-0.95, -1.2, 0.45])
bed(99455, white, 0, 0, 90, 'XYz')
for s in sides:
    bed(6536, red, 40*s, -20, 80, 'yzx')
    bed(43093, blue, 40*s, -10, 80, 'Yxz')
    bed(32054, red, 40*s, -20, 100, across(-s))
    bed(32184, red, 40*s, 0, 140)
    bed(43093, blue, 30*s, -20, 140, across(s))
    bed(43093, blue, 50*s, 20, 140, across(-s))
    bed(32525, red, 60*s, 0, 140, 'Yxz')
    for z in (120, 160):
        bed(2780, black, 70*s, 0, z)
    bed(42003, red, 80*s, 0, 120, 'YZx')
    bed(43093, blue, 80*s, -10, 140, 'yxZ')
    bed(6536, red, 80*s, 0, 180, 'YZx')
    bed(43093, blue, 80*s, -10, 180, 'yxZ')
stage(44, 48,
      "Couple the medium motor to the tan axle. Secure it between two red 11-hole beams. Leave the paired blue panel pins pointing up.",
      "Koble den mellomstore motoren til den beige akselen. Fest motoren mellom to røde 11-hullsbjelker. La de blå pinneparene til panelene peke opp.",
      "Соедините средний мотор с бежевой осью. Закрепите его между двумя красными балками на 11 отверстий. Синие парные штифты для панелей направьте вверх.",
      "Verbinde den mittleren Motor mit der beigen Achse. Befestige ihn zwischen zwei roten 11er-Trägern. Richte die blauen Stiftpaare für die Verkleidungen nach oben.", [1.4, -0.6, 0.4])
bed(32009, black, 0, -80, -20, 'yxZ')
bed(32140, black, 0, -80, 160, 'yXz')
bed(4519, grey, 0, -80, 140)
bed(4519, grey, 0, 0, -20)
bed(6558, blue, 0, -80, 60)
bed(6558, blue, 0, -80, 180)
for s in sides:
    bed(64683 if s>0 else 64391, white, 20*s, -60, 80, 'yXz' if s>0 else 'Yxz')
    bed(64391 if s>0 else 64683, white, 20*s, -60, 60, 'YXZ' if s>0 else 'yxZ')
    for z in (-20, 20):
        bed(2780, black, 40*s, -10, z, 'yxZ')
    for x in (20, 40):
        bed(2780, black, s*x, -60, 70, 'zyX')
    bed(64681 if s>0 else 64393, white, 60*s, -20, 240, 'XyZ')
    bed(2780, black, 80*s, -40, 230, 'zyX')
    bed(43093, blue, 80*s, -20, 250, 'zyX')
    bed(41669, white, 80*s, -20, 260, 'zxy')
stage(49, 55,
      "Join two pairs of medium white shells around the black spine. Pin the cover to the frame and clip the long side panels, each with a white tooth, onto the blue pins.",
      "Koble to par mellomstore hvite paneler rundt den svarte midtbjelken. Fest dekselet til rammen og sett de lange sidepanelene med en hvit tann hver på de blå pinnene.",
      "Соберите две пары средних белых панелей вокруг чёрной балки. Закрепите кожух на раме. Установите длинные боковины с белыми зубцами на синие штифты.",
      "Verbinde zwei Paar mittlere weiße Schalen um den schwarzen Mittelträger. Stecke die Haube auf den Rahmen und die langen Seitenverkleidungen mit je einem weißen Zahn auf die blauen Stifte.")
bed(32140, black, 0, -60, -100, 'zxy')
bed(4519, grey, 0, -60, -100)
bed(6558, blue, 0, -20, -100)
for s in sides:
    bed(32271, black, 20*s, 0, -100, 'ZxY')
for z in (-100, -80):
    bed(3713, red, 0, 0, z, 'Zyx')
    bed(32073, grey, 0, 0, z)
bed(95654, white, 0, -144, -132, 'XyZ')
bed(4519, grey, 0, -144, -132)
bed(6558, blue, 0, -144, -112)
for s in sides:
    put(4519, grey, 100*s, lift_y, lift_z)
    pin(60*s, -100, -60, across(-s), 6558)
    put(60484, black, 80*s, -100, -60, 'zxy')
stage(56, 61,
      "Trap the IR sensor between the bent arms, lenses forward. Pass two 5L axles through the red bushes. Set the bed between the towers and connect blue to 4, green to A.",
      "Fest IR-sensoren mellom de bøyde armene med linsene fremover. Før to 5L-aksler gjennom de røde bøssingene. Legg enheten mellom tårnene og koble blå til 4, grønn til A.",
      "Закрепите ИК-датчик между изогнутыми балками линзами вперёд. Проденьте две оси 5L через красные втулки. Вставьте узел между стойками и подключите синий кабель к 4, зелёный к A.",
      "Setze den IR-Sensor mit den Linsen nach vorn zwischen die Winkelträger. Führe zwei 5L-Achsen durch die roten Buchsen. Setze die Einheit zwischen die Türme und verbinde Blau mit 4, Grün mit A.")
for s in sides:
    bed(63869, grey, 40*s, -180, -96, 'zxy' if s>0 else 'ZXy')
    bed(61071 if s<0 else 61070, white, 60*s, -200, -96, 'Yxz' if s>0 else 'yXz')
    bed(43093, blue, 40*s, -180, -106, 'zyX')
    for z in (-116, -76):
        bed(2780, black, 60*s, -190, z, 'yxZ')
stage(62, 63,
      "Fit the two small mirrored fairings over the sensor. Keep both lenses clear.",
      "Monter de to små speilvendte panelene over sensoren. Hold begge linsene frie.",
      "Установите две малые панели зеркально над датчиком. Оставьте обе линзы открытыми.",
      "Setze beide kleinen Verkleidungen spiegelbildlich über den Sensor. Halte beide Linsen frei.", rear)

def arms(s, n):
    for y in (free_y, lift_y):
        # pp. 64–65. Both 13L beams start three pitches forward of the tower.
        bar(13, 100*s, y, -40)
        if y == free_y:
            bar(5, 120*s, y, -180)
        else:
            put(32271, black, 120*s, y, lift_z, 'yXz')
        for z in (-160, -140 if y == free_y else -100):
            pin(110*s, y, z)
    stage(n, n+1 if n==64 else 72,
          "Overlap the lower beams by two holes and the upper pair by four. Fit the 5L to the grey pivot and the bent arm to the lift axle. Keep them parallel and fit the fork pivots without clamping the joints.",
          "La bjelkene overlappe med to hull nederst og fire øverst. Fest 5L-bjelken på den grå tappen og den bøyde armen på løfteakselen. Hold stagene parallelle og monter gaffelleddene uten å klemme dem.",
          "Совместите два отверстия на нижней паре балок и четыре на верхней. Посадите балку 5L на серый штифт, а изогнутый рычаг на ось подъёма. Сохраните параллельность и установите шарниры вил без зажима.",
          "Lass die Träger unten um zwei Löcher und oben um vier überlappen. Stecke den 5er-Träger auf den grauen Stift und den gebogenen Arm auf die Hubachse. Halte sie parallel und setze die Gabelgelenke ein, ohne sie einzuklemmen.", [s*1.4,-0.6,1])

arms(1, 64)
fork_y = (lift_y + free_y) // 2
fork_z = lift_z + 15*20
put(64179, grey, 0, fork_y, fork_z, 'xZy')
for s in sides:
    bar(7, 60*s, fork_y, fork_z, 'zxy')
    bar(3, 80*s, fork_y-40, fork_z, 'zxy')
    put(32526, black, 80*s, fork_y, fork_z, 'zxy')
    for y in (lift_y, free_y):
        pin(80*s, y, fork_z, across(-s), 32556)
    for y in (fork_y-40, fork_y, fork_y+40):
        pin(60*s, y, fork_z, across(s), 6558)
    for y in (fork_y-60, fork_y+60):
        pin(70*s, y, fork_z)
stage(66, 67,
      "Stand the second small frame on end. Add the two cheeks, keeping the four tan pivot pins facing out and the feet forward.",
      "Sett den andre lille rammen på høykant. Fest sidene med de fire beige leddpinnene ut og føttene frem.",
      "Поставьте вторую малую раму вертикально. Установите боковины так, чтобы четыре бежевых шарнирных штифта смотрели наружу, а лапки вперёд.",
      "Stelle den zweiten kleinen Rahmen hochkant. Bringe die Seitenteile mit den vier beigen Gelenkstiften nach außen und den Füßen nach vorn an.", [0.6,-0.5,1.5])
tine_y = fork_y + 80
for s in sides:
    bar(9, 60*s, tine_y, fork_z+100)
    bar(5, 80*s, tine_y, fork_z+100)
    bar(2, 80*s, tine_y, fork_z+160)
    for dz in (20, 40, 60, 140, 180):
        pin(70*s, tine_y, fork_z+dz)
    pin(70*s, tine_y, fork_z+160, across(s), 43093)
stage(68, 69,
      "Build both flat tines with the 9-hole beams inboard. Keep their tips level and fit the carriage to the first pair of links.",
      "Bygg begge flate gaflene med 9-hullsbjelkene innerst. Hold spissene i samme høyde og fest rammen til det første stagparet.",
      "Соберите оба зубца вил, расположив балки на 9 отверстий изнутри. Выровняйте концы и соедините каретку с первой парой тяг.",
      "Baue beide flachen Zinken mit den 9er-Trägern innen. Richte die Spitzen auf gleicher Höhe aus und stecke die Gabel auf das erste Stangenpaar.")
arms(-1, 70)
