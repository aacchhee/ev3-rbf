"""Matching bracket pattern on FLLCasts 265 and 1044. LDU, +Z at the drives."""
from assembly import basis

sides = (-1, 1)


def part(n, c, x, y, z, axis="xyz"):
    return (n, c, x, y, z, basis(axis) if isinstance(axis, str) else axis)


def outward(s):
    return "xyz" if s > 0 else "XyZ"


def add(steps, pieces, eye, ref, lines, detail=None, close=None):
    step = dict(parts=pieces, eye=eye, source=ref, text=lines.split("|"))
    if detail is not None:
        step["focus"] = detail
        step["detail_eye"] = close or eye
    steps.append(step)


def mounts(number):
    ref = f"#{number} · cover, screen end and side brackets. Inner joints inferred."
    a = []
    add(a, [part("95646c01", 15, 0, -120, -120)], [.63, -.75, 1], ref,
        "Put the display up and the A–D sockets towards you. This edge is the front."
        "|Legg skjermen opp med A–D mot deg. Denne kanten er foran."
        "|Положите блок экраном вверх и гнёздами A–D к себе. Это передний край."
        "|Lege den Stein mit Display nach oben und A–D zu dir. Diese Kante ist vorn.")
    add(a, [part(6558, 1, s*100, y, -40, outward(s)) for s in sides for y in (-120, -80)] +
        [part(2780, 0, s*90, -120, -80) for s in sides], [1, -.48, .6], ref,
        "On each side use the front group of five holes. Push short ends of blue pins into the top and bottom of the front column. Put black in the back hole of the top row."
        "|Bruk de fem fremste hullene på hver side. Sett kortenden av de blå pinnene øverst og nederst i fremste kolonne. Sett svart pinne bakerst i øverste rad."
        "|С обеих сторон найдите переднюю группу из пяти отверстий. Вставьте короткие концы синих штифтов в верх и низ переднего столбца, чёрный штифт в заднее отверстие верхнего ряда."
        "|Nutze auf beiden Seiten die vordere Gruppe mit fünf Löchern. Stecke die kurzen blauen Enden oben und unten in die vordere Spalte. Schwarz kommt oben nach hinten.",
        [0, 1, 2, 5], [-1, -.3, .5])
    add(a, [part(32009, 15, s*100, 0, -80, "ZXy") for s in sides], [-1, .2, .64], ref,
        "Hang each long white arm on the black pin through hole 3 from the top. Point the short foot back. Leave both cross holes open."
        "|Heng hver lange hvite arm på en svart pinne gjennom hull 3 ovenfra. Vend den korte foten bakover. La begge krysshull stå åpne."
        "|Наденьте длинные белые плечи на чёрные штифты третьим отверстием сверху. Короткие концы направьте назад. Оставьте крестовые отверстия свободными."
        "|Hänge jeden langen weißen Arm mit Loch 3 von oben auf den schwarzen Stift. Der kurze Fuß zeigt nach hinten. Halte beide Kreuzlöcher frei.")
    add(a, [part(32316, 71, s*100, -120, -40, "ZXy") for s in sides], [.87, -.3, 1], ref,
        "Slide each 5L beam on the blue tips using holes 3 and 5 from the top. Leave one length of each pin showing."
        "|Skyv 5L-bjelkene på de blå pinnene med hull 3 og 5 ovenfra. La én enhet av hver pinne stikke ut."
        "|Наденьте балки 5L на синие штифты отверстиями 3 и 5 сверху. Оставьте снаружи по одному модулю."
        "|Schiebe die 5L-Balken mit Loch 3 und 5 von oben auf die blauen Spitzen. Eine Länge bleibt jeweils frei.")
    add(a, [part(32526, 71, s*120, -140, -40, "ZXy") for s in sides], [1, -.25, .32], ref,
        "Set each grey L one hole lower, short leg pointing back. Press holes 2 and 4 of the long leg onto the blue pins."
        "|Sett hver grå L én rad lavere med kort arm bakover. Trykk hull 2 og 4 på langarmen inn på de blå pinnene."
        "|Поставьте серые уголки на одно отверстие ниже, коротким плечом назад. Наденьте отверстия 2 и 4 длинного плеча на синие штифты."
        "|Setze jeden grauen Winkel ein Loch tiefer, kurzer Schenkel nach hinten. Drücke Loch 2 und 4 des langen Schenkels auf die blauen Stifte.",
        [3, 4, 8, 10, 12], [1, -.2, .55])
    add(a, [part(2780, 0, s*130, -60, -40) for s in sides] +
        [part(6558, 1, s*120, -60, -80, outward(-s)) for s in sides], [-1, -.23, .66], ref,
        "Black goes into each grey elbow. Push the long blue end through the rear tip into the white arm. Leave equal stubs for the motors."
        "|Sett svart pinne i hver grå vinkel. Trykk den lange blå enden gjennom bakerste hull og inn i den hvite armen. La like lange ender stå ut til motorene."
        "|Вставьте чёрные штифты в сгибы серых уголков. Проведите длинные синие концы через задние отверстия в белые плечи. Выступы для моторов должны быть равны."
        "|Schwarz kommt in jede graue Ecke. Schiebe das lange blaue Ende durch die hintere Spitze in den weißen Arm. Lass gleich lange Stifte für die Motoren frei.",
        [8, 10, 12, 14, 16], [1, .25, .45])
    return a


def motors(steps, number, extra=()):
    start = sum(len(step["parts"]) for step in steps)
    add(steps, [part(95658, 15, s*140, 0, 0) for s in sides], [.9, -.5, 1],
        f"#{number} · cover, matching drives. Check the lower sockets before pressing.",
        "Face both red hubs forward. Slide each motor straight in from its side, matching the two upper pins and the lower support. Keep B and C clear."
        "|Vend begge røde nav fremover. Skyv motorene rett inn fra hver side mot de to øvre pinnene og nedre støtte. Hold B og C fri."
        "|Направьте красные ступицы вперёд. Сдвиньте моторы с боков на два верхних штифта и нижнюю опору. Не закрывайте B и C."
        "|Beide roten Naben nach vorn. Schiebe die Motoren von der Seite auf die zwei oberen Stifte und die untere Stütze. Halte B und C frei.",
        [8, 12, 14, 16, *extra, start+1], [1, .38, .65])
