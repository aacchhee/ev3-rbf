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


number = "976"
url = "https://www.fllcasts.com/materials/976-cup-up-and-away-lego-mindstorms-cup-lifting-robot"

# Parallel links. The hub sits two pitches forward of the lower fixed bearing.
arms = (120, 200)
plates = (140, 180)
add(front, [p(95658, 15, 160, 0, -100, "xYZ")],
    "Set the large motor upside down with its red hub at the front. Leave the brick aside."
    "|Legg den store motoren opp ned med det røde navet foran. Vent med klossen."
    "|Переверните большой мотор красной ступицей вперёд. Блок пока отложите."
    "|Lege den großen Motor umgedreht mit der roten Nabe nach vorn hin. Lass den Stein beiseite.")
add(left, [p(2780, 0, 130, 0, z) for z in (40, 80)] + [p(32316, 71, 120, 0, 60, along_z)],
    "Put two black pins in the inner rear flange. Fit holes 2 and 4 of a grey 5L beam."
    "|Sett to svarte pinner i den indre flensen bak. Bruk hull 2 og 4 i en grå 5L-bjelke."
    "|Вставьте два чёрных штифта во внутренний задний фланец. Наденьте серую балку 5L отверстиями 2 и 4."
    "|Stecke zwei schwarze Stifte in den hinteren Innenflansch. Setze einen grauen 5L-Träger mit Loch 2 und 4 darauf.", [], rear)
add(left, [p(2780, 0, 110, 0, z) for z in (20, 60, 100)] + [p(32316, 71, 100, 0, 60, along_z)] + [p(2780, 0, 90, 0, z) for z in (40, 80)],
    "Join the second 5L beam at holes 1, 3 and 5. Leave two pins facing the brick in the gaps."
    "|Fest den andre 5L-bjelken i hull 1, 3 og 5. La to pinner peke mot klossen i mellomrommene."
    "|Закрепите вторую балку 5L через отверстия 1, 3 и 5. В соседних отверстиях оставьте два штифта для блока."
    "|Verbinde den zweiten 5L-Träger an Loch 1, 3 und 5. Stecke zwei Stifte für den Stein in die Lücken.", [2], left)
add(front, [p(2780, 0, x, 0, z) for x in (130, 190) for z in (-120, -80)],
    "Put a black pin on either side of the cross on each red disc. Leave the centre free."
    "|Sett en svart pinne på hver side av krysset på begge røde skiver. La midten være åpen."
    "|Вставьте чёрные штифты с двух сторон от креста на каждом красном диске. Центр оставьте свободным."
    "|Setze auf jeder roten Scheibe je einen schwarzen Stift vor und hinter das Kreuz. Die Mitte bleibt frei.", [1], low)
add(right, [p(41239, 71, x, 0, -200, along_z) for x in arms],
    "Fit two grey 13L arms over both pin pairs. Count holes 1 and 3 from the motor end."
    "|Trykk to grå 13L-armer på pinneparene. Tell hull 1 og 3 fra motorenden."
    "|Поставьте серые рычаги 13L на обе пары штифтов. Считайте отверстия 1 и 3 от мотора."
    "|Drücke zwei graue 13L-Arme auf die Stiftpaare. Zähle Loch 1 und 3 vom Motorende.", [4], left)
add(low, [p(44294, 71, 160, 60, -60)] + [p(3713, 71, x, 60, -60, "zyX") for x in plates],
    "Centre a 7L axle in the front hole of the lower row. Slide one bush against each side of the lug."
    "|Sentrer en 7L-aksel i fremste hull i nedre rad. Skyv en bøssing inntil hver side av festet."
    "|Вставьте ось 7L по центру переднего отверстия нижнего ряда. С обеих сторон прижмите втулки к выступу."
    "|Zentriere eine 7L-Achse im vorderen Loch der unteren Reihe. Schiebe beidseits eine Buchse bis an den Steg.", [1], front)
add(right, [p(41239, 71, x, 60, -160, along_z) for x in arms] + [p(3713, 71, x, 60, -60, "zyX") for x in (100, 220)],
    "Slide hole 2 of each lower arm onto the shaft. Add outer bushes without squeezing the arms."
    "|Tre hull 2 i hver nedre arm på akselen. Sett på ytre bøssinger uten å klemme armene."
    "|Наденьте нижние рычаги вторым отверстием на ось. Поставьте наружные втулки без зажима."
    "|Schiebe Loch 2 der unteren Arme auf die Achse. Sichere außen mit Buchsen, ohne die Arme zu klemmen.", [6], left)
add(left, [p("95646c01", 15, 0, 0, 0)],
    "Press the EV3 onto the two exposed pins with numbered ports towards the arms. Keep the cable loose and disconnected."
    "|Trykk EV3 på de to frie pinnene med tallportene mot armene. La kabelen ligge frakoblet."
    "|Прижмите EV3 к двум штифтам, направив пронумерованные порты к рычагам. Кабель не подключайте."
    "|Drücke den EV3 auf die zwei freien Stifte. Die nummerierten Buchsen zeigen zu den Armen. Lass das Kabel abgezogen.", [2, 3], rear)
add(front, [p(32524, 71, 160, y, -360, along_z) for y in (-20, 60)] + [p(6558, 1, 160, y, z) for y in (-20, 60) for z in (-420, -340, -320)],
    "Build the carrier separately. Space two 7L beams four pitches apart. Centre long blue pins at holes 1, 5 and 6 from the cup end."
    "|Bygg holderen separat. Legg to 7L-bjelker med fire hullavstanders mellomrom. Sentrer lange blå pinner i hull 1, 5 og 6 fra koppen."
    "|Соберите держатель отдельно. Разнесите балки 7L на четыре шага. Установите синие штифты по центру отверстий 1, 5 и 6 от чашки."
    "|Baue den Halter separat. Lege zwei 7L-Träger im Abstand von vier Lochmitten aus. Zentriere lange blaue Stifte in Loch 1, 5 und 6 vom Becherende.", [], right)
add(front, [p(64179, 71, x, 0, -380, "zxy") for x in plates],
    "Slide a 5 × 7 frame on each side at holes 1 and 5. These two upright frames represent the decorative cup."
    "|Sett en 5 × 7-ramme på hver side i hull 1 og 5. De stående rammene utgjør pyntekoppen."
    "|Установите рамки 5 × 7 по бокам на штифты в отверстиях 1 и 5. Вертикальные рамки изображают декоративную чашку."
    "|Stecke beidseits einen 5 × 7-Rahmen auf Loch 1 und 5. Die stehenden Rahmen bilden den Schaubecher.", [9], right)
add(right, [p(32526, 71, x, -20, -320, "zxy") for x in plates],
    "Press two L beams onto the remaining tips. Point their short legs back along the lower arms."
    "|Trykk to L-bjelker på de siste tappene. Vend de korte armene bakover langs de nedre bjelkene."
    "|Наденьте два уголка на свободные концы. Направьте короткие плечи назад вдоль нижних рычагов."
    "|Drücke zwei Winkel auf die übrigen Enden. Die kurzen Schenkel weisen an den unteren Armen nach hinten.", [9], low)
add(front, [p(3673, 71, x, y, z) for x in (130, 190) for y, z in ((0, -320), (60, -280))],
    "Nest the carrier between the arms. Fit four smooth pins from outside at the tips. Check the cup stays vertical in the drawing. No power, real cup or liquid."
    "|Sett holderen mellom armene. Trykk inn fire glatte pinner utenfra ytterst. Sjekk at koppen står loddrett på tegningen. Ingen strøm, ekte kopp eller væske."
    "|Вложите держатель между рычагами. Снаружи вставьте четыре гладких штифта в концы. Проверьте вертикаль чашки по рисунку. Без питания, настоящей чашки и жидкости."
    "|Setze den Halter zwischen die Arme. Stecke vier glatte Stifte von außen durch die Spitzen. Prüfe den senkrechten Becher in der Zeichnung. Kein Strom, echter Becher oder Flüssigkeit.", [11], left)

finish("Short Reach · Cup lift", (.75, -.48, -1))
