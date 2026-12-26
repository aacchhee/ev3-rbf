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


gyro = add([p(99380, 15, 0, 0, -160), *[p(32523, 71, 20*d, 0, -160, 'Yxz') for d in sides]],
    "Keep the gyro face up. Flank its rib with two grey 3L beams."
    "|Vend gyroen opp. Sett to grå 3L-bjelker rundt festet."
    "|Направьте гироскоп вверх. Поставьте по бокам крепления серые балки 3L."
    "|Richte den Gyrosensor nach oben. Lege zwei graue 3L-Balken an den Steg.")
motors = add([p(95658, 15, 60*d, 0, 0, "XYz") for d in sides],
    "Place both large motors upside down. Set the rear forks against the grey beams."
    "|Legg begge store motorer opp ned med bakgaflene mot de grå bjelkene."
    "|Переверните оба больших мотора. Прижмите задние вилки к серым балкам."
    "|Drehe beide großen Motoren um. Lege die hinteren Gabeln an die grauen Balken.",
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
    "Leave the runners loose. Align holes 1 and 3 with the eyes and holes 10 and 12 with the black shoe below."
    "|La meiene ligge løst. Rett inn hull 1 og 3 mot øynene og hull 10 og 12 mot den svarte klossen under."
    "|Пока не крепите полозья. Совместите отверстия 1 и 3 с проушинами, а 10 и 12 с чёрной балкой снизу."
    "|Lasse die Kufen lose. Richte Loch 1 und 3 an den Ösen aus und Loch 10 und 12 am schwarzen Schuh darunter.",
    (.7, .75, .8), eyes)
mounts = add([p(6558, 1, d*60, 60, 80, "yXz") for d in sides] +
             [p(2780, 0, d*60, 70, 120, "yXz") for d in sides] +
             [p(2780, 0, d*60, 90, z, "yXz") for d in sides for z in (260, 300)] +
             [p(32523, 4, d*60, 60, 300) for d in sides] +
             [p(2780, 0, d*60, 70, 280, "yXz") for d in sides] +
             [p(6558, 1, d*60, 60, 320, "yXz") for d in sides],
    "Fit black pins up in 3 and 11, down in 10 and 12. Attach the eye at 3, red spacer at 11 and black shoe below. Push the blue pins down through 1 and 13, long ends first."
    "|Sett svarte pinner opp i 3 og 11, ned i 10 og 12. Fest øyet ved 3, rødt avstandsstykke ved 11 og svart kloss under. Skyv blå pinner ned gjennom 1 og 13 med langenden først."
    "|Чёрные штифты направьте вверх в 3 и 11, вниз в 10 и 12. На 3 наденьте проушину, на 11 красную проставку, снизу чёрную балку. Сверху в 1 и 13 вставьте синие штифты длинным концом вперёд."
    "|Setze schwarze Stifte in 3 und 11 nach oben, in 10 und 12 nach unten. Befestige die Öse an 3, den roten Abstandhalter an 11 und den schwarzen Schuh unten. Stecke blaue Stifte mit dem langen Ende voran von oben durch 1 und 13.",
    (-1, -.65, .4), skids, (1, .6, -.35))
add([p(95646, 15, 0, -40, 200)],
    "Plug the gyro into a middle sensor port before seating the brick on all four tips. Run all three leads above the motors, away from both hubs."
    "|Koble gyroen til en av de to midtre sensorportene før du setter klossen på alle fire spissene. Før de tre ledningene over motorene, unna begge navene."
    "|Подключите гироскоп к одному из двух средних портов датчиков. Установите блок на четыре штифта. Проложите три кабеля над моторами в стороне от обеих ступиц."
    "|Schließe den Gyrosensor an einen der beiden mittleren Sensoreingänge an. Setze den Stein auf alle vier Spitzen. Führe die drei Kabel über den Motoren entlang, weg von den beiden Naben.",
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
    pinset = add([p(32062, 4, d*130, y, 0) for y in (-20, 20)] +
                 [p(4519, 71, d*140, 0, z) for z in (-20, 20)],
        "Press red 2L axles into the cross holes above and below the shaft, grey 3L axles fore and aft. Keep all four flush on the motor side."
        "|Sett røde 2L-aksler i krysshullene over og under akselen, grå 3L-aksler foran og bak. La alle fire flukte på motorsiden."
        "|В крестовые отверстия сверху и снизу вставьте красные оси 2L, спереди и сзади серые оси 3L. Со стороны мотора все четыре конца должны быть заподлицо."
        "|Drücke rote 2L-Achsen oben und unten in die Kreuzlöcher, graue 3L-Achsen vorn und hinten. Alle vier schließen auf der Motorseite bündig ab.",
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
