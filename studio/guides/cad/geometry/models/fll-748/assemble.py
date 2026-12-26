"""Laboratory. Open paddle on the X axis, overhead range sensor and side pinch lever."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import basis
from fieldguide import build

source = "https://www.fllcasts.com/materials/748-laboratory-a-lego-mindstorms-ev3-experiment-robot"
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
               source="FLLCasts 748 · independent classroom variant")
    if detail:
        include = [i for k in earlier for i in steps[k-1]["indices"]]
        row.update(focus=include + list(range(n, n+len(parts))), detail_eye=detail)
    row["indices"] = list(range(n, n+len(parts)))
    steps.append(row)


front = [.85, -.42, 1]
rear = [-.86, -.36, -1]
side = [1, -.25, -.38]
top = [.4, -1, .25]
under = [-.4, 1, -.55]

add(top, [p(32278, 15, -40, 0, z, "Zyx") for z in (-200, -120, 0, 40)] +
    [p(41239, 71, 80, 0, z, "Zyx") for z in (80, 160)] +
    [p(32525, 71, 0, 0, 260, "Zyx")],
    "Lay out seven crossbars with holes up. From the motor end leave centre distances of 4, 6, 2, 2, 4 and 5 modules. The long right ends carry the valve.",
    "Legg sju tverrbjelker med hull opp. Fra motorenden er senteravstandene 4, 6, 2, 2, 4 og 5 moduler. De lange endene til høyre bærer ventilen.",
    "Разложите семь поперечин отверстиями вверх. От мотора отмерьте между осями 4, 6, 2, 2, 4 и 5 модулей. Длинные правые концы несут клапан.",
    "Lege sieben Querträger mit Löchern nach oben aus. Die Achsabstände vom Motorende betragen 4, 6, 2, 2, 4 und 5 Module. Die langen rechten Enden tragen das Ventil.")
add(rear, [p(2780, 0, x, -10, z, "yXz") for x in (-60, 100) for z in (-200, -120, 0, 40)],
    "On the first four beams put upright pins in holes 7 and 15 from the EV3 side. The pins make two parallel rows.",
    "Sett pinner opp i hull 7 og 15 fra EV3-siden på de fire første bjelkene. Pinnene danner to parallelle rekker.",
    "Вставьте вертикальные штифты в отверстия 7 и 15 от края EV3 на первых четырёх балках. Получатся два параллельных ряда.",
    "Setze auf den ersten vier Trägern Stifte in Loch 7 und 15 von der EV3-Seite. Sie bilden zwei parallele Reihen.",
    top, [1])
add(front, [p(32278, 15, x, -20, -100) for x in (-60, 100)],
    "Fit two white 15L rails onto those rows. Use holes 3, 7, 13 and 15 from the motor end.",
    "Trykk to hvite 15L-bjelker på rekkene. Bruk hull 3, 7, 13 og 15 fra motorenden.",
    "Прижмите две белые балки 15L. От мотора используйте отверстия 3, 7, 13 и 15.",
    "Drücke zwei weiße 15L-Schienen auf die Reihen. Nutze vom Motorende Loch 3, 7, 13 und 15.",
    under, [2])
add(top, [p(2780, 0, x, -10, z, "yXz") for x in (-40, 0, 40) for z in (0, 40, 80, 160, 260)],
    "Start the bed on the third crossbar. Add three pins per crossbar, one on the centreline and one two modules to either side. Centre the bed on holes 8, 10 and 12 on bars 3 and 4. Use 1, 3 and 5 on bars 5 and 6.",
    "Start bunnen på tredje tverrbjelke. Sett tre pinner per bjelke, én i midten og én to moduler til hver side. Bruk hull 8, 10 og 12 på bjelke 3 og 4 og hull 1, 3 og 5 på bjelke 5 og 6.",
    "Начните ложе с третьей поперечины. Ставьте по три штифта, в центре и в двух модулях по бокам. На балках 3 и 4 выберите отверстия 8, 10 и 12, на балках 5 и 6 отверстия 1, 3 и 5.",
    "Beginne das Bett am dritten Querträger. Setze je drei Stifte auf die Mittellinie und zwei Module daneben. Nutze an Träger 3 und 4 Loch 8, 10 und 12 und an Träger 5 und 6 Loch 1, 3 und 5.",
    front, [1])
add(side, [p(32278, 15, x, -20, 140) for x in (-40, 0, 40)],
    "Press the three white bed rails down from above. One hole overhangs the last crossbar on each rail.",
    "Trykk de tre hvite bunnbjelkene ned. Ett hull stikker forbi siste tverrbjelke på hver side.",
    "Прижмите сверху три белые балки ложа. На каждой за последней поперечиной остаётся одно отверстие.",
    "Drücke die drei weißen Bettschienen auf. Je ein Loch ragt über den letzten Querträger hinaus.",
    under, [4])
add(rear, [p(2780, 0, d*20, -10, z, "yXz") for d in sides for z in (-200, -120)] +
    [p(64179, 71, 20, -60, z, "yzx") for z in (-200, -120)],
    "Stand one 5 × 7 frame over each of the first two crossbars, holes 9 and 11. Place each frame centre one module toward the valve. Leave the gap clear for the motor casing.",
    "Reis én 5 × 7-ramme på hver av de to første tverrbjelkene i hull 9 og 11. Forskyv hver ramme én modul mot ventilen. La mellomrommet stå fritt for motorhuset.",
    "Установите по рамке 5 × 7 на две первые поперечины через отверстия 9 и 11. Сместите центр каждой на модуль к клапану. Оставьте зазор для корпуса мотора.",
    "Stelle je einen 5 × 7-Rahmen auf die ersten beiden Querträger in Loch 9 und 11. Versetze die Rahmenmitte ein Modul zum Ventil. Halte die Lücke für das Motorgehäuse frei.",
    under, [1])
add(top, [p(2780, 0, d*20, -110, z, "yXz") for d in sides for z in (-200, -120)],
    "Repeat those four positions on the top edges. Keep all four pins vertical before adding the motor.",
    "Gjenta de fire plasseringene på overkantene. Hold alle pinnene loddrett før motoren settes på.",
    "Повторите четыре позиции на верхних кромках. Перед установкой мотора выровняйте все штифты по вертикали.",
    "Wiederhole die vier Positionen an den Oberkanten. Richte alle Stifte vor dem Aufsetzen des Motors senkrecht aus.",
    rear, [6])
add(front, [p(95658, 15, 0, -320, -100, "xzY")],
    "Seat the motor with the hub high and the fork facing the bed. Match the outside holes of both socket rows. Keep the motor lead clear of the paddle.",
    "Sett motoren med navet øverst og gaffelen mot bunnen. Bruk ytterhullene i begge hullrekker. Hold motorledningen unna klaffen.",
    "Поставьте мотор ступицей вверх и вилкой к ложу. Совместите крайние отверстия обоих рядов. Оставьте место для провода вне хода створки.",
    "Setze den Motor mit der Nabe oben und der Gabel zum Bett auf. Nutze die äußeren Löcher beider Reihen. Halte das Kabel von der Klappe fern.",
    under, [7])
add(side, [p(6558, 1, d*40, -320, z, "XyZ" if d > 0 else "xyz") for d in sides for z in (-120, -80)] +
    [p(32523, 4, d*40, -320, -100, "Yxz") for d in sides],
    "Seat the short ends of the blue pins in the two horizontal holes on each hub face. Slide a red 3L spacer over each pair. The central cross remains visible.",
    "Sett kortendene av de blå pinnene i de to vannrette hullene på hver navside. Skyv en rød 3L-bjelke på hvert par. Midtkrysset skal synes.",
    "Вставьте короткие концы синих штифтов в два горизонтальных отверстия с каждой стороны ступицы. Наденьте красные балки 3L. Центральный крест остаётся виден.",
    "Stecke die kurzen Enden der blauen Stifte beidseits in die waagerechten Nabenlöcher. Schiebe je einen roten 3L-Träger auf. Das Mittelkreuz bleibt sichtbar.",
    [-1, -.35, .6], [8])
add(top, [p(64179, 71, 0, -320, 100)] +
    [p(2780, 0, d*50, -320, z) for d in sides for z in (60, 140)],
    "Set a 5 × 7 frame flat as the paddle. Insert two black pins outwards per long edge, one module in from each end. Keep the opening clear for the sensor.",
    "Legg en 5 × 7-ramme flatt som klaff. Sett to svarte pinner utover i hver langside, én modul fra hver ende. Hold åpningen fri for sensoren.",
    "Положите рамку 5 × 7 плашмя. Вставьте по два чёрных штифта наружу с длинных сторон, на модуль от концов. Оставьте проём для датчика.",
    "Lege einen 5 × 7-Rahmen flach als Klappe aus. Stecke pro Längskante zwei schwarze Stifte einen Platz vom Ende nach außen. Halte das Fenster für den Sensor frei.",
    front)
add(front, [p(32278, 15, d*60, -320, 20, "Yxz") for d in sides],
    "Attach each white arm from outside. Holes 1 and 3 catch the blue pins. Holes 10 and 14 catch the paddle pins. Keep both arms level.",
    "Fest de hvite armene utenfra. Hull 1 og 3 tar de blå pinnene. Hull 10 og 14 tar klaffpinnene. Hold armene vannrette.",
    "Установите белые рычаги снаружи. На синие штифты идут отверстия 1 и 3, на штифты рамки 10 и 14. Держите рычаги горизонтально.",
    "Setze beide weißen Arme von außen auf. Loch 1 und 3 greifen die blauen Stifte, Loch 10 und 14 die Klappenstifte. Halte die Arme waagerecht.",
    rear, [9, 10])
add(side, [p(3707, 0, 0, -320, -100)] +
    [p("32123a", 14, d*75, -320, -100, "Zyx") for d in sides],
    "Centre an 8L axle in hole 2 through the hub. Add a yellow half bush on each side. Leave the paddle unloaded.",
    "Sentrer en 8L-aksel i hull 2 gjennom navet. Sett en gul halvbøssing på hver side. La klaffen være uten last.",
    "Отцентрируйте ось 8L через отверстия 2 и ступицу. Наденьте по жёлтой полувтулке с каждой стороны. Не нагружайте створку.",
    "Zentriere eine 8L-Achse in Loch 2 durch die Nabe. Setze außen je eine gelbe Halbbuchse auf. Lasse die Klappe unbelastet.",
    rear, [9, 11])
add(front, [p(43093, 1, d*40, -30, 120, "Yxz") for d in sides] +
    [p(42003, 72, d*40, -40, 100, "yZX") for d in sides],
    "In hole 7 of each outer white rail put the round end down. Press a grey block onto each blue cross. Point both free holes toward the motor.",
    "Sett den runde enden ned i hull 7 på hver ytre hvite bjelke. Press en grå kloss på hvert blått kryss. Vend de ledige hullene mot motoren.",
    "Вставьте круглые концы вниз в отверстия 7 крайних белых балок. Наденьте серые блоки на синие кресты. Направьте свободные отверстия к мотору.",
    "Stecke die runden Enden in Loch 7 der äußeren weißen Schienen. Drücke je einen grauen Block auf die blauen Kreuze. Beide freien Löcher zeigen zum Motor.",
    side, [5])
add(rear, [p(2780, 0, d*30, -40, z) for d in sides for z in (80, 100)] +
    [p(32526, 71, d*20, -120, 80, "zxy") for d in sides],
    "Fit the two grey angles inside the blocks. Pin the elbow and adjacent foot hole on each side. Leave one module between the upright legs.",
    "Sett de grå vinklene innenfor klossene. Fest vinkelen og nabohullet i foten på hver side. La én modul stå fri mellom stolpene.",
    "Поставьте серые уголки между блоками. Закрепите угол и соседнее отверстие основания с каждой стороны. Оставьте между стойками один модуль.",
    "Setze die grauen Winkel innen an die Blöcke. Verstifte jeweils die Ecke und das nächste Fußloch. Zwischen den aufrechten Schenkeln bleibt ein Modul frei.",
    front, [13])
add(side, [p(95648, 15, 0, -100, 80, "xZy"), p(4519, 71, 0, -100, 80), p(6558, 1, 0, -80, 80)],
    "Lower the touch sensor between the angles, red button up. Put the 3L axle through the second hole from the top and the blue pin through the third.",
    "Senk trykksensoren mellom vinklene med rød knapp opp. Sett 3L-akselen i andre hull ovenfra og den blå pinnen i tredje.",
    "Опустите датчик касания между уголками красной кнопкой вверх. Во второе отверстие сверху вставьте ось 3L, в третье синий штифт.",
    "Senke den Tastsensor mit rotem Knopf nach oben zwischen die Winkel. Setze die 3L-Achse ins zweite Loch von oben und den blauen Stift ins dritte.",
    [-.7, -.45, .65], [14])
add(front, [p(2780, 0, x, -10, z, "yXz") for x in (100, 180) for z in (80, 160)] +
    [p(32316, 71, x, -20, 120) for x in (100, 180)],
    "Fit the two valve bearers across bars 5 and 6. Use holes 2 and 6 from their outer ends. Leave the three inner holes of each bearer clear.",
    "Fest to ventilbjelker på tvers av bjelke 5 og 6. Bruk hull 2 og 6 fra ytterendene. La de tre midterste hullene stå åpne.",
    "Установите опоры клапана на поперечины 5 и 6. Используйте отверстия 2 и 6 с внешнего края. Оставьте свободными три средних отверстия каждой опоры.",
    "Setze zwei Ventilträger auf Querträger 5 und 6. Nutze Loch 2 und 6 von außen. Lasse die drei mittleren Löcher der Ventilträger frei.",
    top, [1])
add(top, [p(2780, 0, x, -30, z, "yXz") for x, z in ((100, 100), (180, 100), (100, 140))] +
    [p(32524, 71, 160, -40, 100, "Zyx")],
    "Pin the fixed 7L jaw through holes 1 and 5 on the motor side. Leave the third pin in the inner bearer for the lever pivot.",
    "Fest den faste 7L-kjeven i hull 1 og 5 på motorsiden. La den tredje pinnen stå i den indre bjelken som dreiepunkt.",
    "Закрепите неподвижную губку 7L со стороны мотора через отверстия 1 и 5. Третий штифт на внутренней опоре станет шарниром.",
    "Verstifte die feste 7L-Backe motorseitig durch Loch 1 und 5. Der dritte Stift im inneren Träger bildet den Drehpunkt.",
    [.6, -.8, .2], [16])
add(side, [p(40490, 71, 180, -40, 140, "Zyx"), p(32523, 4, 260, -20, 140),
    p(32054, 4, 260, -40, 140, "yXz")],
    "Set the 9L lever on the free pin. Lock the red grip under its outer tip with the red collar on top. Keep the slot open and the balloon empty.",
    "Sett 9L-spaken på den ledige pinnen. Fest det røde grepet under spissen med den røde kragen opp. La spalten stå åpen og ballongen være tom.",
    "Наденьте рычаг 9L на свободный штифт. Закрепите снизу красную ручку буртиком вверх. Оставьте щель открытой, а шарик ненадутым.",
    "Setze den 9L-Hebel auf den freien Stift. Sichere den roten Griff unter der Spitze mit dem roten Bund oben. Lasse den Schlitz offen und den Ballon leer.",
    top, [16, 17])
add(front, [p(2780, 0, d*40, -30, z, "yXz") for d in sides for z in (200, 240)] +
    [p(64179, 71, d*40, -100, 220, "zxy") for d in sides],
    "Stand the last two 5 × 7 frames on the outer white rails. Use holes 11 and 13 from the motor. Put the taller edges upright.",
    "Reis de siste 5 × 7-rammene på de ytre hvite bjelkene. Bruk hull 11 og 13 fra motoren. Sett langsidene loddrett.",
    "Поставьте две оставшиеся рамки 5 × 7 на крайние белые балки через отверстия 11 и 13 от мотора. Длинные стороны вертикальны.",
    "Stelle die letzten zwei 5 × 7-Rahmen hochkant auf die äußeren weißen Schienen. Nutze Loch 11 und 13 vom Motor aus.",
    under, [5])
add(rear, [p(2780, 0, d*30, y, 260) for d in sides for y in (-120, -160)] +
    [p(32278, 15, d*20, -240, 260, "zxy") for d in sides],
    "Inside the outer edges mount two white 15L uprights. Use holes 2 and 4 from the lower end of each upright. Keep a one-module gap between them.",
    "Fest to hvite 15L-stolper innenfor ytterkantene. Bruk hull 2 og 4 nedenfra. La én modul stå fri mellom stolpene.",
    "Установите изнутри у внешних кромок две белые стойки 15L отверстиями 2 и 4 снизу. Между стойками оставьте один модуль.",
    "Setze zwei weiße 15L-Pfosten innen an die Außenkanten. Nutze Loch 2 und 4 von unten. Lasse ein Modul zwischen den Pfosten frei.",
    side, [19])
add(front, [p(2780, 0, d*30, y, 260) for d in sides for y in (-340, -380, -400, -440)] +
    [p(32524, 71, d*40, -380, 260, "zxy") for d in sides],
    "On each 7L splice use holes 2, 4, 5 and 7 from below. Attach the bottom pair to the white post. Point both upper pins inwards.",
    "Bruk hull 2, 4, 5 og 7 nedenfra på hver 7L-skjøt. Fest de to nederste til den hvite stolpen. Vend de øvre pinnene innover.",
    "На накладках 7L используйте отверстия 2, 4, 5 и 7 снизу. Нижнюю пару соедините с белой стойкой. Верхние штифты направьте внутрь.",
    "Nutze an jeder 7L-Lasche Loch 2, 4, 5 und 7 von unten. Verbinde das untere Paar mit dem weißen Pfosten. Oben zeigen die Stifte nach innen.",
    [1, -.28, .4])
add(side, [p(32525, 71, d*20, -500, 260, "zxy") for d in sides],
    "Continue both uprights with grey 11L beams. Press holes 1 and 3 onto the exposed pins. Check the top ends are level.",
    "Forleng begge stolpene med grå 11L-bjelker. Trykk hull 1 og 3 på de ledige pinnene. Sjekk at toppene er like høye.",
    "Продлите стойки серыми балками 11L. Прижмите отверстия 1 и 3 к свободным штифтам. Верхние концы должны совпасть по высоте.",
    "Verlängere beide Pfosten mit grauen 11L-Trägern. Drücke Loch 1 und 3 auf die freien Stifte. Prüfe die gleiche Höhe beider Spitzen.",
    rear, [21])
add(rear, [p(2780, 0, d*30, y, 260) for d in sides for y in (-560, -520)] +
    [p(32526, 15, d*40, -560, 180, "yXz") for d in sides],
    "Attach two white elbows outside the tower at holes 3 and 5 from the top. Point their long arms toward the motor. Keep the two brackets at the same height.",
    "Fest hvite vinkler utenpå tårnet i hull 3 og 5 ovenfra. Vend de lange armene mot motoren. Hold begge i samme høyde.",
    "Закрепите белые уголки снаружи башни через отверстия 3 и 5 сверху. Направьте длинные стороны к мотору. Высота обоих уголков одинакова.",
    "Setze außen weiße Winkel in Loch 3 und 5 von oben. Die langen Schenkel zeigen zum Motor. Beide Winkel liegen auf gleicher Höhe.",
    side, [22])
add(side, [p(95652, 15, 0, -560, 160, "xzY")] +
    [p(32526, 15, d*20, -560, 240, "YXZ") for d in sides] +
    [p(4519, 71, 0, -560, 160), p(6558, 1, 0, -580, 160)],
    "Build the head separately with both eyes down. Put a 3L axle through both elbows and the sensor cross. Add a blue pin one hole above. Point the long arms toward the tower.",
    "Bygg hodet separat med begge øynene ned. Sett en 3L-aksel gjennom begge vinklene og sensorkrysset. Fest en blå pinne ett hull over. Vend de lange armene mot tårnet.",
    "Соберите головку отдельно глазами вниз. Вставьте ось 3L через оба угла и крест датчика. На отверстие выше вставьте синий штифт. Длинные плечи направьте к башне.",
    "Baue den Kopf separat mit beiden Augen nach unten. Führe eine 3L-Achse durch beide Ecken und das Sensorkreuz. Setze einen blauen Stift ein Loch darüber. Die langen Schenkel zeigen zum Turm.",
    [-.7, .45, -.6])
add(top, [p(2780, 0, d*30, -560, z) for d in sides for z in (180, 220)],
    "Slide the head between the outer arms. Insert two pins per side through holes 1 and 3 from the free tips of the outside brackets. Sight down through the paddle window.",
    "Skyv hodet inn mellom ytterarmene. Sett to pinner på hver side i hull 1 og 3 fra de frie ytterspissene. Se ned gjennom åpningen i klaffen.",
    "Вдвиньте головку между наружными рычагами. С каждой стороны вставьте два штифта в отверстия 1 и 3 от свободных концов внешних уголков. Посмотрите сквозь проём створки.",
    "Schiebe den Kopf zwischen die äußeren Arme. Setze je zwei Stifte in Loch 1 und 3 von den freien Enden der äußeren Winkel. Peile durch das Klappenfenster.",
    [.7, -.35, .75], [23, 24])
add(under, [p(2780, 0, x, -10, z, "yXz") for x in (-160, -120) for z in (-200, 40)],
    "On bars 1 and 4 fit upright pins in holes 2 and 4 from the EV3 end. Keep the space beside the motor sockets clear.",
    "Sett pinner opp i hull 2 og 4 fra EV3-enden på bjelke 1 og 4. Hold området ved motorkontakten fritt.",
    "На поперечинах 1 и 4 вставьте штифты вверх в отверстия 2 и 4 со стороны EV3. Оставьте свободное место у разъёма мотора.",
    "Stecke auf Träger 1 und 4 Stifte aufrecht in Loch 2 und 4 vom EV3-Ende. Halte den Platz am Motoranschluss frei.",
    top, [1])
add(rear, [p(95646, 15, -180, -100, -80)],
    "Lower the EV3 onto the pins with the display up and A–D toward the tower. Check the valve remains accessible. Leave the balloon empty and the EV3 off.",
    "Senk EV3 på pinnene med skjermen opp og A–D mot tårnet. Kontroller at ventilen er tilgjengelig. La ballongen være tom og EV3 avslått.",
    "Опустите EV3 на штифты экраном вверх и портами A–D к башне. Проверьте доступ к клапану. Не надувайте шарик и не включайте EV3.",
    "Senke den EV3 mit Display oben und A–D zum Turm auf. Prüfe die Zugänglichkeit des Ventils. Lasse den Ballon leer und den EV3 ausgeschaltet.",
    under, [26])

for step in steps:
    del step["indices"]

build(__file__, "Laboratory · 748", "ev3-rbf contributors (challenge by FLLCasts)", source, steps,
      cover=[.82, -.36, -.85], front=[1, -.15, .24],
      back=[-1, -.18, -.38], underside=under)
