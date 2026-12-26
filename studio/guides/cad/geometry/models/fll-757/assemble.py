"""Rollbar · original classroom variant. Static, untested."""
from math import cos, sin, radians, sqrt, pi, atan2, degrees
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import basis, tilt
from fieldguide import build

source = "https://www.fllcasts.com/materials/757-rollbar-a-lego-mindstorms-ev3-distance-measuring-robot"
steps = []
sides = (-1, 1)


def p(pid, colour, x, y, z, axis="xyz"):
    m = basis(axis) if isinstance(axis, str) else axis
    a, b, c, d, e, f, g, h, i = m
    assert abs(a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) - 1) < 1e-7, (pid, axis)
    return (pid, colour, x, y, z, m)


def add(parts, text, eye=(1, -.5, .8), focus=None, detail=None):
    n = sum(len(s["parts"]) for s in steps)
    row = dict(eye=eye, parts=parts, text=text.split("|"),
               source="FLLCasts 757 · inspiration · independent variant")
    if focus is not None:
        row.update(focus=list(focus) + list(range(n, n+len(parts))), detail_eye=detail or eye)
    steps.append(row)
    return list(range(n, n+len(parts)))


motor = add([p(95658, 15, 0, 0, 0), p(44294, 71, -40, 0, 0)],
    "Slide the 7L shaft through the large motor until it is flush on the right. This proposal uses the shaft encoder."
    "|Skyv 7L-akselen gjennom den store motoren til den ligger i flukt på høyre side. Forslaget bruker motorens rotasjonsmåler."
    "|Вставьте ось 7L в большой мотор заподлицо справа. В этом варианте угол измеряет датчик мотора."
    "|Schiebe die 7L-Achse rechts bündig durch den großen Motor. Dieser Entwurf nutzt dessen Drehgeber.",
    (-1, -.4, 1))
marker = add([p(4519, 71, 0, -60, -80), p(6558, 1, 0, -60, -40)],
    "Before fitting the wheel, centre a grey 3L axle in the rear hole above the hub. Push the blue pin through the front hole from the left, long end first."
    "|Før hjulet monteres, sentrer en grå 3L-aksel i bakre hull over navet. Skyv den blå pinnen inn fra venstre i fremre hull med langenden først."
    "|До установки колеса отцентрируйте серую ось 3L в заднем отверстии над ступицей. Спереди вставьте синий штифт слева длинным концом вперёд."
    "|Setze vor der Radmontage die graue 3L-Achse mittig in das hintere Loch über der Nabe. Stecke den blauen Stift von links mit dem langen Ende zuerst durch das vordere Loch.", (1, -.65, .7), motor[:1])
arm = add([p(32271, 71, 20, -60, -80, "yXz"), p(32523, 71, -20, -60, -60, "Yxz")],
    "On the right fit the bent arm with its rear cross hole on the grey axle and the tip down. Join the left ends with the short beam."
    "|Sett vinkelarmen til høyre med bakre krysshull på den grå akselen og spissen ned. Sett den korte bjelken på venstre side."
    "|Справа наденьте заднее крестовое отверстие изогнутого рычага на серую ось. Кончик направьте вниз. Соедините концы слева короткой балкой."
    "|Setze rechts das hintere Kreuzloch des Winkelarms auf die graue Achse. Die Spitze zeigt nach unten. Verbinde die linken Enden mit dem kurzen Träger.",
    (1, -.45, .6), marker, (-1, -.4, .6))
# The terminal cross follows the 3:4 bend, while the yellow sight takes a round pin.
tip_roll = (1, 0, 0, 0, .6, .8, 0, -.8, .6)
add([p(43093, 1, 10, -28, 64, tip_roll), p(32523, 14, 0, -8, 64, "zxy")],
    "From the left, fit the blue connector's cross end into the arm tip. Press the yellow sight onto the round end, pointing down. Only the rolling tyre measures distance."
    "|Sett kryssenden av den blå koblingen inn fra venstre i armspissen. Fest det gule siktet pekende ned på den runde enden. Bare dekket måler lengden."
    "|Слева вставьте крестовой конец синего соединителя в кончик рычага. На круглый конец наденьте жёлтый указатель вниз. Расстояние измеряет только колесо."
    "|Stecke das Kreuzende des blauen Verbinders von links in die Armspitze. Drücke den gelben Zeiger nach unten gerichtet auf das runde Ende. Nur das rollende Rad misst die Strecke.",
    (-.2, -.25, 1), arm[:1])
spacer = add([p(3713, 71, -40, 0, 0, "zyX")],
    "Seat one bush against the left red hub. Leave the four round holes open."
    "|Sett en bøssing mot det røde navet til venstre. La de fire runde hullene være åpne."
    "|Прижмите втулку к левому красному диску. Оставьте четыре круглых отверстия свободными."
    "|Schiebe eine Buchse an die linke rote Nabe. Lass die vier runden Löcher frei.",
    (-1, .25, 1), motor)
wheel = add([p(56908, 71, -70, 0, 0, "zyX"), p(41897, 0, -70, 0, 0, "zyX")],
    "Fit the tyre to the rim. Slide it onto the shaft with the recess facing out."
    "|Sett dekket på felgen. Skyv hjulet på akselen med fordypningen ut."
    "|Наденьте шину на обод. Установите колесо углублением наружу."
    "|Ziehe den Reifen auf die Felge. Stecke sie mit der Vertiefung nach außen auf die Achse.",
    (-1, -.25, .7))
add([p(3713, 71, -100, 0, 0, "zyX")],
    "Fit the outer bush without squeezing the hub. The tyre touches the line. One wheel turn equals one encoder turn in this layout."
    "|Sett på den ytre bøssingen uten å klemme navet. Dekket følger linjen. Én hjulomdreining gir én målt omdreining her."
    "|Установите наружную втулку без зажима. Шина касается линии. Один оборот колеса даёт один оборот датчика."
    "|Setze die äußere Buchse ohne Druck auf die Nabe. Der Reifen folgt der Linie. Eine Radumdrehung entspricht hier einer Geberumdrehung.",
    (-1, .07, .18), wheel + motor[1:])
railpins = add([p(4519, 71, -40, 0, -160), p(43093, 1, 30, 0, -160, "XyZ"),
                p(6558, 1, -40, 0, -180, "XyZ"), p(2780, 0, 30, 0, -180)],
    "Turn the motor over. In the wheel-side fork fit the grey 3L axle in the centre and the short end of the long blue pin at the back. Opposite, fit the blue axle pin cross end first and a black pin at the back."
    "|Snu motoren. På hjulsiden setter du den grå 3L-akselen i midten av gaffelen og kortenden av den lange blå pinnen bakerst. På motsatt side setter du den blå akselpinnen med kryssenden først og en svart pinne bakerst."
    "|Переверните мотор. Со стороны колеса вставьте серую ось 3L в центр вилки, сзади поставьте длинный синий штифт коротким концом внутрь. Напротив вставьте синий переходник крестовым концом внутрь, сзади — чёрный штифт."
    "|Drehe den Motor um. Setze auf der Radseite die graue 3L-Achse mittig in die Gabel und hinten das kurze Ende des langen blauen Stifts. Gegenüber kommt der blaue Achsstift mit dem Kreuzende zuerst hinein, hinten ein schwarzer Stift.",
    (-.8, 1, -.7), motor[:1], (.8, 1, -.7))
rails = add([p(32278, 15, d*40, 0, -280, "Yxz") for d in sides],
    "Fit the 15L rails over the ends using holes 2 and 3 from the wheel."
    "|Monter 15L-bjelkene over endene med hull 2 og 3 fra hjulet."
    "|Установите балки 15L на выступающие концы через отверстия 2 и 3 от колеса."
    "|Setze die 15L-Träger mit Loch 2 und 3 vom Rad aus auf die Enden.",
    (1, .65, -.4), railpins, (-1, .6, -.5))
button = add([p(32526, 15, -60, -80, -160, "ZXy"), p(2780, 0, -70, -60, -160),
              p(32062, 4, -70, -40, -160)],
    "Fit the white L beam on the grey axle and the blue pin. From the top, insert the black pin in hole 2 and the red axle in hole 3."
    "|Fest den hvite L-bjelken på den grå akselen og den blå pinnen. Sett svart pinne i hull 2 og rød aksel i hull 3 ovenfra."
    "|Наденьте белый уголок на серую ось и синий штифт. Считая сверху, вставьте чёрный штифт в отверстие 2, красную ось в отверстие 3."
    "|Setze den weißen Winkel auf die graue Achse und den blauen Stift. Stecke von oben gezählt den schwarzen Stift in Loch 2 und die rote Achse in Loch 3.",
    (-1, -.5, -.4), rails[:1] + railpins[::2])
add([p(95648, 15, -80, -40, -160, "xZy")],
    "Set the sensor on both ends with its button up and body toward the wheel. Plug in from below. Run the lead back along the outside, clear of the tyre."
    "|Fest sensoren på begge endene med knappen opp og huset mot hjulet. Sett pluggen inn nedenfra. Før ledningen bakover på utsiden, vekk fra dekket."
    "|Наденьте датчик на оба крепления кнопкой вверх и корпусом к колесу. Вставьте штекер снизу. Отведите провод назад по внешней стороне, подальше от шины."
    "|Setze den Sensor auf beide Enden. Die Taste zeigt nach oben, das Gehäuse zum Rad. Stecke das Kabel von unten ein und führe es außen nach hinten. Halte es vom Reifen fern.",
    (-1, -.4, .5), button, (.6, .4, 1))
eyes = add([piece for d in sides for z in (-360, -400) for piece in
            (p(6536, 71, d*60, 0, z, "xZy"), p(4519, 71, d*60, 0, z))],
    "Fix the four blocks at holes 12 and 14 with 3L axles. Keep the eyes upright one hole farther back."
    "|Fest klossene i hull 12 og 14 med 3L-aksler. Øynene skal stå opp ett hull bak."
    "|Закрепите блоки осями 3L в отверстиях 12 и 14. Проушины смотрят вверх на шаг дальше."
    "|Befestige die Blöcke mit 3L-Achsen in Loch 12 und 14. Die Ösen zeigen ein Loch weiter hinten nach oben.",
    (.7, -.85, -.7), rails)
foot = add([p(3713, 71, d*80, 0, z, "Zyx") for d in sides for z in (-360, -400)] +
           [p(41239, 71, d*60, 20, -500) for d in sides],
    "Fit full bushes on the four axle ends. Leave the 13L runners loose with holes 1 and 3 lined up below the eyes."
    "|Sett hele bøssinger på de fire akselendene. La 13L-meiene ligge løst med hull 1 og 3 under øynene."
    "|Наденьте целые втулки на четыре конца осей. Пока не крепите полозья 13L. Совместите отверстия 1 и 3 с проушинами снизу."
    "|Setze ganze Buchsen auf die vier Achsenden. Lege die 13L-Kufen lose mit Loch 1 und 3 unter die Ösen.",
    (1, .8, -.45), eyes, (-1, .7, -.65))
mounts = add([p(6558, 1, d*60, 0, -380, "yXz") for d in sides] +
             [p(2780, 0, d*60, 10, -420, "yXz") for d in sides] +
             [p(32523, 4, d*60, 0, -600) for d in sides] +
             [p(2780, 0, d*60, 10, -580, "yXz") for d in sides] +
             [p(6558, 1, d*60, 0, -620, "yXz") for d in sides],
    "First put short black pins pointing up in holes 3 and 11 of each runner. Press the rear eye onto pin 3 and a red spacer onto pin 11. Push blue pins through holes 1 and 13, long ends down."
    "|Sett først korte svarte pinner opp i hull 3 og 11 i hver meie. Trykk bakre øye på pinne 3 og et rødt avstandsstykke på pinne 11. Før de blå pinnene med langenden ned gjennom hull 1 og 13."
    "|Сначала вставьте короткие чёрные штифты вверх в отверстия 3 и 11 полозьев. На штифт 3 наденьте заднюю проушину, на 11 красную проставку. В отверстия 1 и 13 вставьте синие штифты длинными концами вниз."
    "|Stecke zuerst kurze schwarze Stifte nach oben in Loch 3 und 11 jeder Kufe. Drücke die hintere Öse auf Stift 3 und den roten Abstandhalter auf Stift 11. Stecke blaue Stifte mit dem langen Ende nach unten durch Loch 1 und 13.",
    (.55, -1, -.3), eyes + foot)
brick = add([p(95646, 15, 0, -100, -500)],
    "Route the motor lead through the gap. Lower the brick onto the four tips."
    "|Legg motorledningen i åpningen. Senk klossen ned på de fire endene."
    "|Выведите кабель мотора через проём. Опустите блок на четыре штифта."
    "|Führe das Motorkabel durch den Zwischenraum. Senke den Stein auf die vier Spitzen.",
    (1, -.4, .6), mounts + foot[4:], (-1, .75, .6))
posts = add([p(2780, 0, d*90, -100, z) for d in sides for z in (-560, -440)],
    "Insert a pin in the centre hole of each upper side group."
    "|Sett en pinne i midthullet i hver øvre hullgruppe på sidene."
    "|Вставьте штифт в среднее отверстие каждой верхней боковой группы."
    "|Stecke je einen Stift in das mittlere Loch jeder oberen Seitengruppe.",
    (1, -.6, -.5), brick, (-1, -.45, -.6))
frames = add([p(64179, 71, d*100, -140, -500, "yXz") for d in sides],
    "Set both frames upright using their lower corners. Check the two top edges are level."
    "|Sett begge rammene loddrett på de nederste hjørnene. Kontroller at overkantene er i samme høyde."
    "|Закрепите рамки вертикально за нижние углы. Проверьте высоту верхних кромок."
    "|Stelle beide Rahmen auf die unteren Ecken. Prüfe die gleiche Höhe der Oberkanten.",
    (-1, -.4, .6), posts, (1, -.4, -.6))
grips = add([p(2780, 0, d*100, -190, z, "yXz") for d in sides for z in (-540, -500, -460)],
    "Insert three upward pins per frame. Keep a gap between neighbouring pins."
    "|Sett tre pinner oppover i hver ramme. La det være avstand mellom pinnene."
    "|Вставьте по три штифта вверх в каждую рамку с промежутками."
    "|Stecke drei Stifte je Rahmen nach oben ein. Lass jeweils Abstand.",
    (.5, -1, .8), frames)
add([p(32525, 71, 0, -200, z, "Zyx") for z in (-540, -500, -460)],
    "Bridge both frames with three 11L beams. Check hand clearance before using this proposed handle. No load test."
    "|Forbind rammene med tre 11L-bjelker. Kontroller plass til hånden under håndtaket. Belastningen er ikke testet."
    "|Соедините рамки тремя балками 11L. Проверьте зазор для руки. Нагрузка не проверялась."
    "|Verbinde beide Rahmen mit drei 11L-Balken. Prüfe den Platz für die Hand unter dem Griff. Kein Belastungstest.",
    (1, -.7, 1), grips + frames, (-1, .65, .7))

build(__file__, "Curve Gauge · 757 · Original variant", "ev3-rbf contributors, inspired by FLLCasts 757", source, steps, cover=(1, -.4, .62))
