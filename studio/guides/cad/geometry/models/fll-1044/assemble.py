"""The rails are two open runs. The carriage rolls on top, with no frame pins in the rails."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import tilt
from fieldguide import build
from five_minute import add, mounts, motors, outward, part, sides

a = mounts(1044)
motors(a, 1044)
rear = "#1044 · cover, red lower ends and rear sprockets. Support holes and retainers inferred."
add(a, [part(32316, 71, s*100, 0, -220, "yxZ") for s in sides] +
    [part(6558, 1, s*100, 0, z, outward(s)) for s in sides for z in (-140, -180)],
    [.7, .8, -.55], rear,
    "Hold a 5L beam behind each white foot. From inside press one long blue end through the middle foot hole and another through hole 1 of the 5L into separate motor holes. Both collars stay inside with 1L tips free."
    "|Hold en 5L-bjelke bak hver hvit fot. Trykk én lang blå ende innenfra gjennom midthullet i foten og en annen gjennom hull 1 i bjelken, inn i hvert sitt motorhull. La kragene være inne med 1L fritt."
    "|Держите балки 5L за белыми опорами. Изнутри введите длинный конец одного синего штифта через среднее отверстие опоры, другого через первое отверстие балки, в разные отверстия мотора. Буртики внутри, свободные концы по 1L."
    "|Halte je einen 5L-Balken hinter den weißen Fuß. Schiebe von innen ein langes blaues Ende durch die Fußmitte und das zweite durch Loch 1 des Balkens in getrennte Motorlöcher. Beide Kragen bleiben innen mit je 1L freiem Ende.",
    [8, 18, 20, 23, 24], [-1, .45, -.45])
add(a, [part(43093, 1, s*90, 0, -160, outward(s)) for s in sides] +
    [part(2780, 0, s*90, 0, -220) for s in sides], [.3, 1, -.38], rear,
    "Insert the blue cross ends into the last white holes. Put the black pins halfway through hole 3 of the grey beams. Four round ends now face inwards on each side."
    "|Sett de blå kryssendene i de siste hvite hullene. Sett svarte pinner halvveis i hull 3 på de grå bjelkene. Fire runde ender peker nå innover på hver side."
    "|Вставьте синие крестовые концы в последние белые отверстия. В третьи отверстия серых балок наполовину вставьте чёрные штифты. С каждой стороны внутрь торчат четыре круглых конца."
    "|Setze die blauen Kreuzenden in die letzten weißen Löcher. Stecke die schwarzen Stifte halb durch Loch 3 der grauen Balken. Auf jeder Seite weisen vier runde Enden nach innen.",
    [7, 19, 21, 22, 25, 27], [1, .4, -.3])
add(a, [part(32524, 71, s*80, 0, -200, "yxZ") for s in sides] +
    [part(32054, 4, s*160, 0, -140, outward(-s)) for s in sides], [.7, .87, -.62], rear,
    "Fit each 7L beam from inside on holes 1, 2, 3 and 5 from the front. Keep both last holes aligned. Push red stops into the forward outer tabs from outside."
    "|Sett 7L-bjelkene innenfra på hull 1, 2, 3 og 5 forfra. Rett inn de bakerste hullene. Trykk røde stoppere utenfra i fremste hull på ytre motorfester."
    "|Установите балки 7L изнутри отверстиями 1, 2, 3 и 5 от переднего края. Совместите крайние задние отверстия. В передние наружные ушки снаружи вставьте красные фиксаторы."
    "|Setze die 7L-Balken von innen mit Loch 1, 2, 3 und 5 von vorn auf. Richte die letzten Löcher aus. Drücke die roten Stopper von außen in die vorderen Außenlaschen.",
    [8, 18, 20, 23, 24, 26, 28, 30, 32], [1, .43, -.5])

# The proposed rear axle sits in two round bearings. One pitch corresponds to 36 degrees.
def idle(n, c, x, ax):
    return part(n, c, x, 0, -260, tilt(ax, -12))


add(a, [idle(60485, 71, s*120, "xyz") for s in sides] +
    [idle(3713, 71, s*x, "Zyx") for s in sides for x in (60, 120, 140, 160)],
    [.36, .7, -1], rear,
    "Slide each 9L axle through the last holes of the 5L and 7L beams. Leave 2L inside and 5L outside. Fit one bush against the 7L beam inside and three outside the 5L beam. Keep the axle free to turn."
    "|Tre hver 9L-aksel gjennom de bakerste hullene i 5L- og 7L-bjelkene. La 2L stå igjen innenfor og 5L utenfor. Sett én bøssing innenfor 7L-bjelken og tre utenfor 5L-bjelken. Akselen skal dreie fritt."
    "|Проденьте каждую ось 9L через задние отверстия балок 5L и 7L. Оставьте 2L внутри и 5L снаружи. Наденьте одну втулку изнутри у балки 7L и три снаружи у балки 5L. Ось должна вращаться свободно."
    "|Schiebe jede 9L-Achse durch die hintersten Löcher der 5L- und 7L-Balken. Lass innen 2L und außen 5L frei. Setze eine Buchse innen an den 7L-Balken und drei außen an den 5L-Balken. Die Achse muss sich frei drehen.",
    [20, 30, 34, 39, 40, 41, 42], [.35, -.7, -1])
add(a, [part(32073, 71, s*160, 0, 0) for s in sides], [-.32, -.32, 1], rear,
    "Push 5L axles into both drive hubs until flush inside. All four shafts should now show 2L outside. Keep B/C loops off the wheels."
    "|Sett 5L-aksler i drivnavene i flukt på innsiden. Alle fire akslene skal nå ha 2L ute. Hold B/C-sløyfene unna hjulene."
    "|Установите оси 5L в ведущие ступицы заподлицо изнутри. Все четыре оси должны выступать на 2L наружу. Уведите провода B/C от колёс."
    "|Stecke die 5L-Achsen innen bündig in die Antriebsnaben. Alle vier Wellen sollen außen 2L zeigen. Halte die B/C-Schlaufen von den Rädern fern.")
add(a, [piece for s in sides for piece in (part(57519, 0, s*180, 0, 0, "Zyx"),
    idle(57519, 0, s*180, "Zyx"))], [1, -.43, .6], rear,
    "Fit all four sprockets up to the shoulders. Align each front and rear pair along one straight line. Leave the rear wheels free."
    "|Skyv de fire kjedehjulene inn til anslag. Rett inn for- og bakhjul på hver side langs en rett linje. Bakhjulene skal gå fritt."
    "|Сдвиньте четыре звёздочки до упоров. Выровняйте переднюю и заднюю с каждой стороны по прямой. Задние должны свободно крутиться."
    "|Schiebe die vier Kettenräder bis an die Anschläge. Richte Vorder- und Hinterrad jeder Seite in einer Linie aus. Die hinteren Räder müssen frei bleiben.",
    [17, 33, 35, 36, 37, 38, 43, 45, 46], [-1, .26, -.47])
add(a, [piece for s in sides for piece in (part("32123b", 14, s*195, 0, 0, "Zyx"),
    idle("32123b", 14, s*195, "Zyx"))], [-.8, -.3, -.75], rear,
    "Retain the four wheels with yellow half bushes. Keep a little play. Set the carriage aside."
    "|Lås de fire hjulene med gule halvbøssinger. La det være litt slark. Legg vognen til side."
    "|Зафиксируйте колёса жёлтыми полувтулками. Оставьте небольшой люфт. Отложите тележку."
    "|Sichere die vier Räder mit gelben Halbbuchsen. Lass etwas Spiel. Stelle den Wagen zur Seite.",
    [18, 34, 44, 47, 48, 51, 52], [.85, .22, -.8])

rail = "#1044 · cover, two grey ties and two open tread rows. Length and hidden pins inferred."
# 30 LDU from hinge to hinge. Each through hole lies 17 behind the front hinge.
# Show the carriage unloaded, with clearance at the sprockets before it settles.
level = 50
length = 29
ends = (270 - 17, 270 - 17 - 30*(length-1))
add(a, [part(32525, 71, s*120, level+24, z, "Zyx") for z in ends for s in sides],
    [.2, -.8, 1], rail,
    "Keep the carriage aside until step 20. Make two end ties. Lay two 11L beams end to end for each, holes up. Leave one empty hole width between them."
    "|La vognen stå til side til trinn 20. Lag to endestykker. Legg to 11L-bjelker etter hverandre med hullene opp i hvert stykke. La det være én hullbredde mellom dem."
    "|Оставьте тележку в стороне до шага 20. Соберите две торцевые стяжки. Для каждой положите две балки 11L в линию отверстиями вверх с зазором в один модуль."
    "|Lass den Wagen bis Schritt 20 beiseite. Baue zwei Querträger. Lege je zwei 11L-Balken mit den Löchern nach oben in eine Linie. Lass eine Lochbreite dazwischen.",
    [53, 54], [.28, -1, 1])
add(a, [part(2780, 0, x, level+14, z, "yXz") for z in ends for x in (-120, -20, 20, 120)] +
    [part(41239, 71, 0, level+4, z, "Zyx") for z in ends], [-.2, -.8, 1], rail,
    "On each lower beam place pins in holes 1 and 6 from the gap. Press the 13L bridge over them at holes 1, 6, 8 and 13."
    "|Sett pinner i hull 1 og 6 fra gapet på hver nedre bjelke. Trykk 13L-broen på i hull 1, 6, 8 og 13."
    "|Вставьте штифты в отверстия 1 и 6 от зазора каждой нижней балки. Наденьте перемычку 13L отверстиями 1, 6, 8 и 13."
    "|Stecke Stifte in Loch 1 und 6 von der Lücke aus in jeden unteren Balken. Drücke den 13L-Steg mit Loch 1, 6, 8 und 13 darauf.",
    [53, 54, 57, 58, 59, 60, 65], [.35, -.86, 1])
add(a, [part(3749, 19, s*x, level+14, z, "Yxz")
        for z in ends for s in sides for x in (160, 200)], [.3, -.66, 1], rail,
    "Push the round tan ends down into holes 2 and 4 from every outside end. Cross ends point up as locating pegs. Set the ties 336 mm apart, centre to centre."
    "|Trykk de runde beige endene ned i hull 2 og 4 fra hver ytterkant. Kryssendene peker opp som styretapper. Sett tverrstykkene 336 mm fra hverandre, målt fra midten."
    "|Вдавите круглые бежевые концы в отверстия 2 и 4 от каждого наружного края. Крестовые концы направьте вверх для центровки. Расстояние между центрами стяжек 336 мм."
    "|Drücke die runden beigen Enden von oben in Loch 2 und 4 von jedem Außenende. Die Kreuzenden zeigen als Führung nach oben. Abstand der Querträger von Mitte zu Mitte 336 mm.",
    [54, 65, 69, 70], [.35, -.6, .8])


def links(start, stop):
    return [part(57518, 0, s*180, level, 270 - i*30, "XYz")
            for s in sides for i in range(start, stop)]


add(a, links(0, 3), [-.3, -.82, 1], rail,
    "Build two identical chains separately, flat faces down. Snap three links together for each. Keep hooks towards the back and the raised ridges up."
    "|Lag to like kjeder separat med flatsiden ned. Klikk tre ledd sammen i hver. Hold krokene bakover og ryggene opp."
    "|Соберите отдельно по три звена двух одинаковых цепей плоской стороной вниз. Защёлки направьте назад, выступы вверх."
    "|Baue zwei gleiche Ketten separat, flache Seite unten. Raste je drei Glieder zusammen. Haken nach hinten, Stege nach oben.",
    [75, 76, 77], [1, -.7, .6])
add(a, links(3, 15), [-.6, -1, .6], rail,
    "Extend each row by twelve links. Count 15 per side. Keep both rows open and untwisted."
    "|Forleng hver rad med tolv ledd. Tell 15 på hver side. La begge radene være åpne og rette."
    "|Добавьте по двенадцать звеньев. Проверьте по 15 с каждой стороны. Не замыкайте и не перекручивайте цепи."
    "|Verlängere jede Reihe um zwölf Glieder. Zähle 15 je Seite. Lass beide Reihen offen und gerade.",
    [77, 81, 82, 83], [1, -.8, .3])
add(a, links(15, length), [.7, -1, -.28], rail,
    "Add 14 links per rail for 29 each. Lower each end link onto two tan pegs. Keep the rail centres 144 mm apart. Seat all four sprockets. Let the carriage rise slightly as the teeth pass. Stop if it binds."
    "|Legg til 14 ledd per skinne, til 29 på hver. Senk hvert endeledd ned på to beige tapper. Hold 144 mm mellom midtlinjene. Sett alle fire kjedehjulene i inngrep. La vognen løfte seg litt når tennene passerer. Stopp hvis den setter seg fast."
    "|Добавьте по 14 звеньев, чтобы на каждом рельсе было 29. Опустите каждое крайнее звено на два бежевых штифта. Между осями рельсов должно быть 144 мм. Введите все четыре звёздочки в зацепление. Дайте тележке слегка приподниматься при проходе зубьев. Если её заклинило, остановитесь."
    "|Ergänze jede Schiene um 14 Glieder auf 29. Setze jedes Endglied auf zwei beige Stifte. Halte 144 mm Abstand zwischen den Schienenmitten. Lass alle vier Kettenräder eingreifen. Der Wagen darf sich beim Abrollen leicht heben. Halte an, wenn er klemmt.",
    [56, 66, 73, 74, 128, 129, 130, 131, 132], [.8, -.85, -.66])

# Show the carriage in its final pose while the links are assembled separately.
for step in a[15:19]:
    for i, reminder in enumerate(("Keep the carriage aside.", "La vognen stå til side.",
                                  "Пока отложите тележку.", "Lass den Wagen beiseite.")):
        step["text"][i] += " " + reminder

assert ends[0] - ends[1] == 840
assert sum(len(step["parts"]) for step in a) == 133
build(__file__, "Five-minute robot + rails!", "FLLCasts",
      "https://www.fllcasts.com/materials/1044-five-minute-robot-rails",
      a, cover=[-.58, -.58, 1], front=[.07, -.47, 1], back=[-.06, -.43, -1], underside=[.3, 1, .09])
