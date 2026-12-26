"""Five Minute Bot. Roll the complete pose onto the three nominal contacts."""
import sys
from math import acos, atan2, hypot, cos, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from fieldguide import build
from five_minute import add, mounts, motors, outward, part, sides

a = mounts(265)
ref = "#265 · steel ball in the public transcript of tutorial 386. Cradle and hidden holes inferred."
add(a, [part(92911, 72, 0, 40, -140, "xzY")] +
    [part(6558, 1, s*20, 0, -140, "zxy") for s in sides] +
    [part(87082, 71, s*80, 0, -140, "zxy") for s in sides], [.7, .58, 1], ref,
    "Build the cradle separately, cup facing down. Push the long end of each blue pin through a side lug from the rear. Leave 1L showing at each end. Lay the two grey double pins parallel to them, eyes facing sideways."
    "|Bygg holderen separat med åpningen ned. Skyv langenden av hver blå pinne bakfra gjennom et sidefeste. La 1L stikke ut i hver ende. Legg de to grå dobbeltpinnene parallelt med de blå, med midthullene vendt til siden."
    "|Соберите опору отдельно, отверстием вниз. Сзади вставьте длинный конец каждого синего штифта в боковое ушко. Оставьте по 1L с обоих концов. Рядом положите параллельно два серых двойных штифта, центральными отверстиями в стороны."
    "|Baue die Halterung separat mit der Öffnung nach unten. Schiebe das lange Ende jedes blauen Stifts von hinten durch eine Seitenlasche. Lass an beiden Enden je 1L frei. Lege die beiden grauen Doppelstifte parallel dazu, die Ösen zur Seite.",
    list(range(17, 22)))
add(a, [part(40490, 71, 0, 0, z, "yzx") for z in (-160, -120)], [.45, .9, -.65], ref,
    "Sandwich the socket between two 9L beams. Use holes 4 and 6 for blue, 1 and 9 for grey. Lift this unit from below between the white feet."
    "|Klem holderen mellom to 9L-bjelker. Bruk hull 4 og 6 for blått, 1 og 9 for grått. Løft enheten opp mellom de hvite føttene nedenfra."
    "|Зажмите гнездо между балками 9L. Синие штифты входят в отверстия 4 и 6, серые в 1 и 9. Поднимите узел снизу между белыми опорами."
    "|Klemme die Fassung zwischen zwei 9L-Balken. Blau in Loch 4 und 6, Grau in 1 und 9. Hebe die Einheit von unten zwischen die weißen Füße.",
    list(range(17, 24)), [.45, -.8, 1])
add(a, [part(6558, 1, s*100, 0, -140, outward(-s)) for s in sides] +
    [part(99948, 494, 0, 40, -140)], [.7, 1, .28], ref,
    "Push the long blue ends from outside through the middle holes in the white feet and through the grey eyes. Leave 1L outside each foot for the motor. Press the ball up into the cup. Check the lip holds it."
    "|Skyv de lange blå endene utenfra gjennom midthullene i de hvite føttene og videre gjennom de grå øynene. La 1L stå ut til hver motor. Press kula opp i holderen. Sjekk at kanten holder den på plass."
    "|Снаружи проденьте длинные синие концы через средние отверстия белых опор и серые проушины. Оставьте снаружи по 1L для моторов. Вдавите шар снизу. Проверьте, удерживает ли его край гнезда."
    "|Schiebe die langen blauen Enden von außen durch die mittleren Löcher der weißen Füße und durch die grauen Ösen. Lass außen je 1L für den Motor frei. Drücke die Kugel von unten ein. Prüfe, ob der Rand sie hält.",
    [8, 17, 19, 21, 23, 25, 26], [1, .8, -.4])
motors(a, 265, [25])
add(a, [part(3705, 0, s*130, 0, -160) for s in sides], [.82, .8, -.62], ref,
    "Pass each black 4L axle through the lower motor cross and white foot. Stop flush with the outer lug. Detail omits the motor to show the shaft."
    "|Før hver svarte 4L-aksel gjennom nedre motorkryss og hvit fot. Stopp i flukt med ytre feste. Motoren er skjult i detaljbildet så du ser akselen."
    "|Проведите чёрные оси 4L через нижние крестовые отверстия моторов и белых опор до уровня наружных краёв. На крупном плане мотор скрыт, чтобы показать ось."
    "|Führe beide schwarzen 4L-Achsen durch die unteren Motorkreuze und die weißen Füße. Außen bündig abschließen. Die Detailansicht blendet den Motor aus und zeigt die Achse.",
    [8, 30], [.46, .47, -1])
add(a, [part(32073, 71, s*160, 0, 0) for s in sides], [-.72, .18, 1],
    "#265 · cover, front hubs. Shaft length inferred.",
    "Push each grey 5L axle into a red hub from outside. Stop when the inside tip is flush. Two lengths remain outside."
    "|Skyv hver grå 5L-aksel inn i et rødt nav fra utsiden. Stopp når spissen er i flukt på innsiden. To lengder står igjen ute."
    "|Вставьте серые оси 5L в красные ступицы снаружи до уровня внутренней плоскости. Снаружи останется по два модуля."
    "|Schiebe die grauen 5L-Achsen von außen in die roten Naben. Innen bündig stoppen. Außen bleiben zwei Längen frei.")
add(a, [part(n, c, s*207, 0, 0, "Zyx" if s > 0 else "zyX")
        for s in sides for n, c in ((56908, 71), (41897, 0))], [-.68, -.42, 1],
    "#265 · cover, wheel pair and B/C. See the source notes for the separate caster option.",
    "Seat each tyre on a rim first. Push the wheels on with the projecting tube out. Leave a thin gap to the motor. Check both tyres and the ball touch a flat board. Route B/C away from the hubs."
    "|Sett dekkene på felgene først. Skyv hjulene på med røret ut. La det være litt luft til motoren. Kontroller at begge dekk og kula treffer et flatt underlag. Før B/C unna navene."
    "|Сначала наденьте шины на диски. Установите колёса выступом наружу с малым зазором до мотора. Проверьте касание плоскости обеими шинами и шаром. Уберите провода B/C от ступиц."
    "|Ziehe die Reifen zuerst auf die Felgen. Schiebe die Räder mit dem Rohr nach außen auf. Lass etwas Luft zum Motor. Beide Reifen und die Kugel sollen die Ebene berühren. Halte B/C von den Naben fern.")

# The 56 mm tyre is 70 LDU in radius. A small rigid pitch brings the 18 mm ball down.
pitch = atan2(140, 40) - acos((70 - 22.5) / hypot(140, 40))
c, s = cos(pitch), sin(pitch)


def on_floor(p):
    pid, col, x, y, z, m = p
    return (pid, col, x, c*y - s*z, s*y + c*z,
            (*m[:3], *(c*a - s*b for a, b in zip(m[3:6], m[6:])),
             *(s*a + c*b for a, b in zip(m[3:6], m[6:]))))


assert abs(c*40 + s*140 + 22.5 - 70) < 1e-8
for stage in a:
    stage["parts"] = list(map(on_floor, stage["parts"]))
build(__file__, "Wide Track Caster", "FLLCasts", "https://www.fllcasts.com/materials/265-five-minute-bot",
      a, cover=[-.68, -.42, 1])
