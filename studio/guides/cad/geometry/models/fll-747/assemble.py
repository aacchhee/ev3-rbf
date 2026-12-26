"""Paddle Skiff · original classroom variant. Static, untested."""
from math import cos, sin, radians, sqrt, pi, atan2, degrees
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import basis, tilt
from fieldguide import build

source = "https://www.fllcasts.com/materials/747-gen-lego-mindstorms-ev3-pedalo-robot"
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
               source="FLLCasts 747 · inspiration · independent variant")
    if focus is not None:
        row.update(focus=list(focus) + list(range(n, n+len(parts))), detail_eye=detail or eye)
    steps.append(row)
    return list(range(n, n+len(parts)))


gyro = add([p(99380, 15, 0, 0, -160), *[p(32523, 4, 20*d, 0, -160, 'Yxz') for d in sides]],
    "Keep the gyro face up. Flank its rib with two red 3L beams."
    "|Vend gyroen opp. Sett to røde 3L-bjelker rundt festet."
    "|Направьте гироскоп вверх. Поставьте по бокам крепления красные балки 3L."
    "|Richte den Gyrosensor nach oben. Lege zwei rote 3L-Balken an den Steg.")
motors = add([p(95658, 15, 60*d, 0, 0, "XYz") for d in sides],
    "Place both large motors upside down. Set the rear forks against the red beams."
    "|Legg begge store motorer opp ned med bakgaflene mot de røde bjelkene."
    "|Переверните оба больших мотора. Прижмите задние вилки к красным балкам."
    "|Drehe beide großen Motoren um. Lege die hinteren Gabeln an die roten Balken.",
    (1, -.8, -.55), gyro)
ties = add([p(3708, 0, 0, 0, z) for z in (-140, -180)],
    "Centre two 12L axles through the outer holes of both forks and the gyro rib."
    "|Sentrer to 12L-aksler gjennom ytterhullene i begge gaflene og gyrofestet."
    "|Пропустите две оси 12L через крайние отверстия обеих вилок и крепления гироскопа."
    "|Zentriere zwei 12L-Achsen in den äußeren Löchern der Gabeln und des Sensorstegs.",
    (.8, -.9, .6), gyro, (.6, -.9, -.6))
add([p(3713, 71, d*100, 0, z, "Zyx") for d in sides for z in (-140, -180)],
    "Push one bush against each fork on both axles. Leave equal tips."
    "|Sett en bøssing mot hver gaffel på begge akslene. La endene stikke like langt ut."
    "|Прижмите втулки к вилкам с двух сторон. Выровняйте концы осей."
    "|Schiebe auf beiden Achsen je eine Buchse an die Gabeln. Richte die Enden gleich aus.",
    (1, -.45, -.6), ties, (-1, -.35, -.6))
pins = add([p(6558, 1, d*60, 60, z) for d in sides for z in (-80, -40)],
    "Centre two long pins in the narrow rib below each motor."
    "|Sentrer to lange pinner i det smale festet under hver motor."
    "|Вставьте по два длинных штифта в узкое ребро под каждым мотором."
    "|Zentriere zwei lange Stifte im schmalen Steg unter jedem Motor.",
    (-1, .6, .9), motors, (1, .75, .9))
rails = add([p(32525, 71, x, 60, 20, "Yxz") for x in (-80, -40, 40, 80)],
    "Fit the inner and outer 11L rails on each side using holes 1 and 3."
    "|Sett på indre og ytre 11L-bjelke på hver side. Bruk hull 1 og 3."
    "|Наденьте внутреннюю и внешнюю балки 11L с каждой стороны через отверстия 1 и 3."
    "|Setze innen und außen je einen 11L-Träger mit Loch 1 und 3 auf.",
    (1, .9, .8), pins, (-1, .7, .6))
eyes = add([piece for d in sides for z in (60, 100) for piece in
            (p(6536, 71, d*60, 60, z, "xzY"), p(4519, 71, d*60, 60, z))],
    "Insert two blocks between each pair. Push 3L axles through holes 8 and 10. The eyes sit at 9 and 11."
    "|Legg to klosser mellom hvert par. Før 3L-aksler gjennom hull 8 og 10. Øynene er ved 9 og 11."
    "|Положите между балками по два блока. Вставьте оси 3L в отверстия 8 и 10. Проушины у 9 и 11."
    "|Lege zwei Blöcke zwischen jedes Paar. Schiebe 3L-Achsen durch Loch 8 und 10. Die Ösen liegen bei 9 und 11.",
    (.6, -.9, 1), rails)
skids = add([p(41239, 71, d*60, 80, 200) for d in sides] +
            [p(32523, 0, d*60, 100, 280) for d in sides],
    "Line up each 13L runner below the eyes. Place a black 3L shoe beneath the far end."
    "|Legg en 13L-meie under hvert øyepar med en svart 3L-kloss under den andre enden."
    "|Выровняйте полозья 13L под проушинами. Под дальние концы положите чёрные балки 3L."
    "|Lege eine 13L-Kufe unter jedes Ösenpaar und einen schwarzen 3L-Schuh unter das freie Ende.",
    (.7, .75, .8), eyes)
mounts = add([p(6558, 1, d*60, 60, 80, "yXz") for d in sides] +
             [p(2780, 0, d*60, 70, 120, "yXz") for d in sides] +
             [p(2780, 0, d*60, 90, z, "yXz") for d in sides for z in (260, 300)] +
             [p(32523, 4, d*60, 60, 300) for d in sides] +
             [p(2780, 0, d*60, 70, 280, "yXz") for d in sides] +
             [p(6558, 1, d*60, 60, 320, "yXz") for d in sides],
    "Add red spacers at the far end. Fit blue pins in holes 1 and 13, black pins in 3, 10, 11 and 12. Four tips face the brick."
    "|Legg røde avstandsstykker i enden. Bruk blå pinner i hull 1 og 13, svarte i 3, 10, 11 og 12. Fire spisser peker mot klossen."
    "|Добавьте красные проставки в конце. Вставьте синие штифты в отверстия 1 и 13, чёрные в 3, 10, 11 и 12. Четыре конца обращены к блоку."
    "|Setze rote Abstandshalter ans Ende. Stecke blaue Stifte in Loch 1 und 13, schwarze in 3, 10, 11 und 12. Vier Spitzen zeigen zum Stein.",
    (-1, -.65, .4), skids, (1, .6, -.35))
add([p(95646, 15, 0, -40, 200)],
    "Lower the brick onto the four tips. Route all three leads between the motor housings, clear of both hubs."
    "|Senk klossen på de fire spissene. Før alle tre ledningene mellom motorene, unna navene."
    "|Опустите блок на четыре штифта. Проложите три кабеля между моторами в стороне от ступиц."
    "|Senke den Stein auf die vier Spitzen. Führe alle drei Kabel mittig zwischen den Motoren an den Naben vorbei.",
    (1, -.7, 1), mounts + skids[:2], (-1, .6, .6))

# Each side has its own shaft. A 40T gear acts only as a perforated mounting disc.
for d in sides:
    eye = (d, -.42, .56)
    shaft = add([p(3707, 0, d*110, 0, 0), p(3713, 71, d*100, 0, 0, "Zyx")],
        "Fit the 8L shaft flush inside and a bush outside."
        "|Sett 8L-akselen i flukt på innsiden og en bøssing utenpå."
        "|Вставьте ось 8L заподлицо изнутри. Снаружи наденьте втулку."
        "|Setze die 8L-Achse innen bündig ein. Schiebe außen eine Buchse auf.",
        eye, [motors[int(d > 0)]])
    disc = add([p(3649, 71, d*120, 0, 0, "Zyx")],
        "Slide on the 40-tooth disc. Use its four inner holes. Its teeth stay free."
        "|Skyv på hjulet med 40 tenner. Bruk de fire innerste hullene. Tennene går fritt."
        "|Наденьте диск с 40 зубьями. Используйте четыре внутренних отверстия. Зубья остаются свободными."
        "|Schiebe die Scheibe mit 40 Zähnen auf. Nutze die vier inneren Löcher. Die Zähne bleiben frei.",
        eye, shaft)
    pinset = add([p(2780, 0, d*130, y, 0) for y in (-20, 20)] +
                 [p(6558, 1, d*140, 0, z, "xyz" if d > 0 else "XyZ") for z in (-20, 20)],
        "Set short pins above and below the shaft, long pins fore and aft. Mark the upright start."
        "|Sett korte pinner over og under akselen og lange foran og bak. Merk loddrett start."
        "|Поставьте короткие штифты сверху и снизу, длинные спереди и сзади. Отметьте вертикаль."
        "|Stecke kurze Stifte oben und unten ein, lange vorn und hinten. Markiere die Senkrechte.",
        eye, disc)
    arms = add([p(41239, 71, d*140, 0, 0, "zxy"), p(41239, 71, d*160, 0, 0, "Yxz")],
        "Use the middle holes of two 13L beams. Seat the vertical arm first. The cross has four equal legs."
        "|Bruk midthullene i to 13L-bjelker. Sett den loddrette armen på først. Alle fire bein er like lange."
        "|Используйте центральные отверстия двух балок 13L. Сначала поставьте вертикальную. Все четыре плеча равны."
        "|Nutze die Mittellöcher zweier 13L-Balken. Setze zuerst den senkrechten Arm auf. Alle vier Arme sind gleich lang.",
        eye, pinset + disc, (d, -.15, -.3))
    tips = add([p(3713, 71, d*180, 0, 0, "Zyx")] +
               [p(2780, 0, d*x, y, z) for s in sides for r in (80, 120)
                for x, y, z in ((150, s*r, 0), (170, 0, s*r))],
        "Lock the shaft with a bush. Insert two pins per tip, leaving one hole between them."
        "|Lås akselen med en bøssing. Sett to pinner i hver ende med ett ledig hull mellom."
        "|Закрепите ось втулкой. На каждом конце вставьте два штифта через одно отверстие."
        "|Sichere die Achse mit einer Buchse. Setze an jede Spitze zwei Stifte mit einem freien Loch dazwischen.",
        eye, arms)
    add([p(32523, colour, d*x, y, z, code) for s in sides for colour, x, y, z, code in
         ((4, 160, s*100, 0, "zxy"), (1, 180, 0, s*100, "Yxz"))],
        "Fit red feet vertically and blue feet horizontally. Matching colours mark zero phase only. The two rotors turn independently."
        "|Sett røde føtter loddrett og blå vannrett. Like farger viser bare nullstilling. Rotorene dreier uavhengig."
        "|Красные опоры поставьте вертикально, синие горизонтально. Совпадение цветов отмечает нулевую фазу. Роторы независимы."
        "|Setze rote Füße senkrecht und blaue waagerecht auf. Gleiche Farben markieren nur die Nullstellung. Beide Rotoren drehen unabhängig.",
        eye, arms + tips)

build(__file__, "Paddle Skiff · 747 · Original variant", "ev3-rbf contributors, inspired by FLLCasts 747", source, steps, cover=(.85, -.64, 1))
