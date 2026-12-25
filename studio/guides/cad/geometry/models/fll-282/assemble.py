"""Independent Castor Bot static study. Coordinates are LDraw units with +Z forward."""
from math import asin, atan2, hypot, degrees, cos, sin
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import tilt
from fieldguide import build

source = "https://www.fllcasts.com/materials/282-lego-mindstorms-castor-bot-building-instruction"
# Solve 20 cos(a) + 240 sin(a) + ball radius = wheel radius.
pitch = asin((70 - 22.5) / hypot(20, 240)) - atan2(20, 240)
c, s = cos(pitch), sin(pitch)
assert abs(20*c + 240*s + 22.5 - 70) < 1e-9
steps = []
sides = (-1, 1)


def part(number, color, x, y, z, axis='xyz'):
    return number, color, x, c*y - s*z, s*y + c*z, tilt(axis, degrees(pitch))


def step(eye, parts, captions, mapping, detail=None, opposite=None):
    start = sum(len(st['parts']) for st in steps)
    row = dict(eye=eye, parts=parts, text=captions, source=mapping)
    if detail is not None:
        row.update(focus=detail + list(range(start, start + len(parts))), detail_eye=opposite or eye)
    steps.append(row)


step([.5, -.4, -1],
     [part(95658, 15, d*60, 0, 0) for d in sides]
     + [part(2780, 0, d*x, y, -210, 'zxy') for d in sides for y in (-100, -20) for x in (40, 80)],
     ["Set both red hubs forward, 6 holes apart. Insert two black pins in each rear row, leaving the middle holes free.",
      "Vend begge røde nav fremover med seks hulls avstand. Sett to svarte pinner i hver bakre rad og la midthullene stå åpne.",
      "Направьте красные ступицы вперёд с разносом в 6 шагов. В каждый задний ряд вставьте два чёрных штифта, оставив середину пустой.",
      "Richte die roten Naben nach vorn aus, Abstand 6 Lochabstände. Stecke hinten in jede Reihe zwei schwarze Stifte. Die Mitte bleibt frei."],
     "#282 · Motor pair. Proposed rear mounting holes.")

step([-.65, -.25, -1],
     [part(41239, 71, 0, y, -220, 'yzx') for y in (-100, -20)],
     ["Press one 13L beam across each row. Use holes 3, 5, 9 and 11. Keep the sockets between the beams accessible.",
      "Trykk en 13L-bjelke på hver rad i hull 3, 5, 9 og 11. Hold kontaktene mellom bjelkene åpne.",
      "Наденьте на каждый ряд балку 13L через отверстия 3, 5, 9 и 11. Оставьте разъёмы между балками открытыми.",
      "Drücke pro Reihe einen 13L-Balken auf die Stifte in Löchern 3, 5, 9 und 11. Lass die Buchsen dazwischen frei."],
     "#429 · Two 13L beams. The 15L demonstration pair is a separate option.")

step([.35, .5, -1],
     [part(2780, 0, x, -20, -230, 'zxy') for x in (-20, 20)]
     + [part(92911, 72, 0, 20, -240, 'xzY')],
     ["Pin the socket behind the lower beam at holes 6 and 8. Point the open cup down. Keep the centre clear.",
      "Fest holderen bak den nedre bjelken i hull 6 og 8. Vend åpningen ned og hold midten fri.",
      "Закрепите обойму за нижней балкой в отверстиях 6 и 8. Чашку поверните вниз, центр оставьте свободным.",
      "Befestige die Fassung hinter dem unteren Balken an Loch 6 und 8. Die Schale öffnet sich nach unten. Halte die Mitte frei."],
     "#282 · Rear ball mount, inferred from the rear support and the socket geometry.", [11], [-.6, .5, -1])

step([.45, .95, -1], [part(99948, 494, 0, 20, -240)],
     ["Seat the steel ball from below, past the retaining lip. Check that it stays captured and rolls in every direction.",
      "Trykk stålkulen inn nedenfra forbi kanten. Sjekk at den sitter fast og ruller i alle retninger.",
      "Вдавите стальной шар снизу за кромку. Убедитесь, что он удерживается и свободно катится во все стороны.",
      "Drücke die Stahlkugel von unten über den Halterand. Prüfe, ob sie gehalten wird und frei in alle Richtungen rollt."],
     "#282 · Ball and socket.", [12, 13, 14], [.95, .22, -.5])

step([.25, -.7, 1],
     [part(42003, 72, d*40, -60, -40, 'Xzy') for d in sides]
     + [part(32062, 4, d*50, -60, -60) for d in sides],
     ["Inside each motor tab, point the two round holes of a cross block up and forward. Push a red 2L axle sideways through each pair of crosses.",
      "Legg en krysskloss innenfor hvert motorfeste med de to runde hullene opp og frem. Skyv en rød 2L-aksel sidelengs gjennom hvert par krysshull.",
      "Поставьте блоки изнутри креплений, два круглых отверстия сверху и впереди. Вставьте красные оси 2L сбоку в совмещённые крестовые отверстия.",
      "Setze die Verbinder innen an die Motorlaschen. Die runden Löcher zeigen nach oben und liegen vorn. Schiebe die roten 2L-Achsen seitlich durch die Kreuzlöcher."],
     "#282 · Proposed hidden front support.", [0, 1], [-1, -.35, .25])

step([.4, -.9, .65],
     [part(2780, 0, d*40, -70, z, 'yXz') for d in sides for z in (-40, -20)]
     + [part(40490, 71, d*40, -80, 40) for d in sides],
     ["Put two black pins into each block from above. Seat holes 1 and 2 of each 9L beam on them. Point the long ends forward.",
      "Sett to svarte pinner i hver kloss ovenfra. Trykk hull 1 og 2 i hver 9L-bjelke på dem. Vend de lange endene fremover.",
      "Вставьте сверху по два чёрных штифта в блоки. Нажмите на отверстия 1 и 2 балок 9L. Длинные концы направьте вперёд.",
      "Stecke von oben zwei schwarze Stifte in jeden Verbinder. Drücke Loch 1 und 2 der 9L-Balken darauf. Die langen Enden zeigen nach vorn."],
     "#282 · Proposed hidden front support.", [16, 17], [.6, .8, .9])

step([-.6, -.5, 1],
     [part(2780, 0, d*40, -90, 80, 'yXz') for d in sides]
     + [part(32523, 0, d*40, -100, 100) for d in sides]
     + [part(6558, 1, d*40, -100, 120, 'yXz') for d in sides],
     ["Pin a black 3L spacer over holes 7–9 of each beam at hole 7. Feed blue 3L pins up through hole 9, leaving one length above.",
      "Fest et svart 3L-mellomstykke over hull 7–9 på hver bjelke med en pinne i hull 7. Før blå 3L-pinner opp i hull 9 med én lengde fri over.",
      "Закрепите чёрные проставки 3L над отверстиями 7–9 штифтами в отверстии 7. Введите синие штифты 3L в отверстие 9 снизу, оставив один шаг сверху.",
      "Setze schwarze 3L-Abstandhalter über Loch 7–9 und sichere sie an Loch 7. Schiebe blaue 3L-Stifte von unten durch Loch 9, oben eine Länge frei."],
     "#282 · Front pins below the screen end. Proposed spacers.", [24, 25], [.9, .5, .3])

step([-.5, -.6, 1],
     [part(95646, 15, 0, -200, 0)] + [part(43093, 1, d*90, -160, -80, 'xyz' if d>0 else 'XyZ') for d in sides],
     ["Lower the EV3 screen up, A–D forward. Engage the middle hole of each front underside row. Push the round ends of the blue pins into the lowest rear side holes.",
      "Senk EV3 med skjermen opp og A–D frem. Treff midthullet i hver fremre rad på undersiden. Trykk de runde blå endene i de nederste sidehullene bak.",
      "Опустите EV3 экраном вверх, A–D вперёд. Попадите в средние отверстия передних рядов снизу. Вставьте круглые концы синих штифтов в нижние боковые отверстия сзади.",
      "Senke den EV3 mit Display oben und A–D vorn auf die mittleren Löcher der beiden vorderen Bodenreihen. Stecke die runden blauen Enden hinten in die unteren Seitenlöcher."],
     "#282 · Display and ports as shown.", [28, 29, 30, 31], [.7, .55, -.9])

step([1, .3, -.55],
     [part(2780, 0, d*90, 0, -140) for d in sides]
     + [part(32062, 4, d*90, 0, -160) for d in sides]
     + [part(32009, 15, d*100, 0, -80, 'ZXy') for d in sides],
     ["Fit one short red axle in each lower motor cross and a pin one hole forward. Slide the white bends on from outside, long leg up over the blue axle end.",
      "Sett en kort rød aksel i hvert nedre motorkryss og en pinne ett hull frem. Skyv de hvite vinkelbjelkene inn fra siden med den lange armen opp på det blå akselkrysset.",
      "В нижние кресты моторов вставьте короткие красные оси, на шаг впереди поставьте штифты. Надвиньте белые балки снаружи длинной частью вверх на синие оси.",
      "Stecke unten je eine kurze rote Achse ins Motorkreuz und einen Stift ein Loch weiter vorn. Schiebe die weißen Winkel von außen auf, langer Schenkel nach oben über das blaue Achsende."],
     "#282 · White side braces. Check these joints before fitting the wheels.", [0, 1, 32, 33, 34], [-1, .12, .25])

step([.9, -.15, 1],
     [part(32054, 4, d*100, -200, z, 'XyZ' if d>0 else 'xyz') for d in sides for z in (-80,-40)]
     + [part(44294, 71, d*100, 0, 0) for d in sides],
     ["Leave the four upper red pins one hole proud as shown. Slide a 7L axle through each red output, flush with its inner face.",
      "La de fire øvre røde pinnene stikke ett hull ut som vist. Skyv en 7L-aksel gjennom hvert røde nav til den flukter på innsiden.",
      "Оставьте четыре верхних красных штифта выдвинутыми на один шаг. Проведите оси 7L через красные ступицы заподлицо с внутренней стороной.",
      "Lass die vier oberen roten Stifte wie gezeigt eine Lochbreite vorstehen. Schiebe je eine 7L-Achse von außen innen bündig durch die rote Nabe."],
     "#282 · Upper pins and output shafts.", [0, 1, 32], [-.9, .1, -.65])

step([-.95, -.45, .85],
     [part(56908, 71, d*150, 0, 0, 'Zyx' if d>0 else 'zyX') for d in sides]
     + [part(41897, 0, d*150, 0, 0, 'Zyx') for d in sides],
     ["Seat each tyre on a grey rim first. Slide both wheels onto the axles, recesses out. Measure 15 holes between tyre centres. Check the ball and both tyres touch together.",
      "Legg hvert dekk på en grå felg først. Skyv hjulene på akslene med fordypningen ut. Mål 15 hull mellom dekkmidtene. Sjekk at kulen og begge dekk berører gulvet samtidig.",
      "Сначала наденьте шины на серые диски. Насадите колёса углублением наружу. Между центрами шин 15 шагов. Проверьте одновременное касание пола шаром и обеими шинами.",
      "Ziehe die Reifen zuerst auf die grauen Felgen. Schiebe die Räder mit der Vertiefung nach außen auf die Achsen. Prüfe 15 Lochabstände zwischen Reifenmitten und alle drei Bodenkontakte."],
     "#282 · Wheel pair and rear contact.", [45, 46], [.95, .15, 1])

build(__file__, "Castor Bot · 282", "FLLCasts", source, steps,
      cover=[.95, -.56, 1], front=[.05, -.16, 1], back=[-.15, .1, -1], underside=[.15, 1, -.45])
