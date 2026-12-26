"""Twin Trail · original classroom variant. Static, untested."""
from math import cos, sin, radians, sqrt, pi, atan2, degrees
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import basis, tilt
from fieldguide import build

source = "https://www.fllcasts.com/materials/642-skid00-the-lego-mindstorms-ev3-snowmobile-robot"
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
               source="FLLCasts 642 · inspiration · independent variant")
    if focus is not None:
        row.update(focus=list(focus) + list(range(n, n+len(parts))), detail_eye=detail or eye)
    steps.append(row)
    return list(range(n, n+len(parts)))


# A ten-sided pitch polygon gives ten 30 LDU chords per turn.
from math import atan, asin, hypot
radius = 15 / sin(pi / 10)
# The rearmost straight lower tread starts at z=-150.
# Its lowest lug is 14 below that run and another 28 toward the rear.
clearance = 100 - radius - 14
angle = atan(clearance / 498) + asin(9 / hypot(498, clearance))
c, s = cos(angle), sin(angle)
assert abs(c*clearance + 9 - s*498) < 1e-8


def q(pid, colour, x, y, z, axis="xyz", rotation=0):
    return p(pid, colour, x, c*y - s*z, s*y + c*z, tilt(axis, degrees(angle) + rotation))


motor = add([q(95658, 15, 0, 0, 0), q(3708, 0, 0, 0, 0), q(3708, 0, 0, 0, -180)],
    "Centre two 12L axles. Run the drive shaft through the red hub and the idler through the last fork hole."
    "|Sentrer to 12L-aksler. Før drivakselen gjennom navet og løpeakselen gjennom siste gaffelhull."
    "|Отцентрируйте две оси 12L. Ведущую пропустите через красную ступицу, ведомую через крайнее отверстие вилки."
    "|Zentriere zwei 12L-Achsen. Führe den Antrieb durch die rote Nabe und den Mitläufer durch das letzte Gabelloch.")
pins = add([q(2780, 0, d*30, 0, -140) for d in sides],
    "Put black pins in the first fork holes.|Sett svarte pinner i de første gaffelhullene."
    "|Вставьте чёрные штифты в первые отверстия вилки.|Stecke schwarze Stifte in die ersten Gabellöcher.", (1, .5, -.7), motor, (-1, .6, -.7))
rails = add([q(32525, 71, d*40, 0, -80, "Yxz") for d in sides],
    "Fit both 11L bearing rails. Use holes 1 and 10 for the shafts, hole 3 for the pin."
    "|Sett på to 11L-bjelker. Bruk hull 1 og 10 til akslene og hull 3 til pinnen."
    "|Поставьте балки 11L. Оси идут в отверстия 1 и 10, штифт в 3."
    "|Setze beide 11L-Lagerträger auf. Die Achsen belegen Loch 1 und 10, der Stift Loch 3.", (-1, .6, .5), pins + motor, (1, .6, -.6))


def links(d):
    # Hinge to hinge, right around the front sprocket, then back on the ground.
    path = [(-radius, -180 + 30*j, 0) for j in range(6)]
    for sign, z, offset in ((1, 0, 0), (-1, -180, 180)):
        for j in range(5):
            t = pi*j/5
            path.append((-sign*radius*cos(t), z + sign*radius*sin(t), offset + 36*j + 18))
        if sign == 1:
            path.extend((radius, -30*j, 180) for j in range(6))
    assert len(path) == 22
    for (y, z, a), (yy, zz, _) in zip(path, path[1:] + path[:1]):
        assert abs(y + 30*sin(radians(a)) - yy) < 1e-8
        assert abs(z + 30*cos(radians(a)) - zz) < 1e-8
    return [q(57518, 0, d*100, y, z, "XyZ", -a) for y, z, a in path]


mount = add([q(6558, 1, 0, -60, z) for z in (-80, -40)],
    "Centre long pins above the drive hub.|Sentrer lange pinner over drivnavet."
    "|Отцентрируйте длинные штифты над ступицей.|Zentriere lange Stifte über der Antriebsnabe.", (.5, -1, 1), motor[:1])
spine = add([q(32278, 15, d*20, -60, 60, "Yxz") for d in sides],
    "Fit white 15L beams using holes 1 and 3 from the rear."
    "|Fest hvite 15L-bjelker i hull 1 og 3 bakfra."
    "|Установите белые балки 15L за отверстия 1 и 3 сзади."
    "|Setze weiße 15L-Träger mit Loch 1 und 3 von hinten auf.", (1, -.8, .4), mount, (-1, -.6, .5))
posts = add([q(2780, 0, d*30, -60, z) for d in sides for z in (-20, 80)] +
            [q(2780, 0, d*50, -100, z) for d in sides for z in (-20, 20, 60, 80)] +
            [q(32523, 4, d*40, -80, -20, "zxy") for d in sides] +
            [q(32526, 15, d*40, -100, 0, "yXz") for d in sides],
    "Pin red posts at hole 4 and white L beams at hole 9. Turn their long arms back. Fit one top pin to each post and three to each L beam."
    "|Fest røde stolper i hull 4 og hvite L-bjelker i hull 9. Vend langarmene bakover. Sett én øvre pinne i hver stolpe og tre i hver L-bjelke."
    "|Закрепите красные стойки в отверстиях 4, белые угольники в отверстиях 9. Длинные плечи направьте назад. Сверху вставьте по одному штифту в стойки и по три в угольники."
    "|Stecke rote Stützen an Loch 4 und weiße Winkel an Loch 9. Die langen Schenkel zeigen nach hinten. Setze oben je einen Stift in die Stützen und drei in jeden Winkel.", (.7, -.7, 1), spine, (-1, -.5, .6))
rack = add([q(32278, 15, d*60, -100, -40, "Yxz") for d in sides] +
           [part for d in sides for z, code in ((-160, "xZy"), (40, "xzY")) for part in
            (q(6536, 71, d*80, -100, z, code), q(32062, 4, d*70, -100, z))],
    "Seat the upper rails at holes 9, 11, 13 and 14. Put red axles in holes 2 and 12 with the eyes at holes 1 and 13."
    "|Sett øvre bjelker på hull 9, 11, 13 og 14. Fest røde aksler i hull 2 og 12 med øynene ved hull 1 og 13."
    "|Посадите верхние балки на отверстия 9, 11, 13 и 14. Красные оси вставьте в отверстия 2 и 12, проушины разверните к 1 и 13."
    "|Setze die oberen Träger an Loch 9, 11, 13 und 14. Stecke rote Achsen in Loch 2 und 12. Die Ösen liegen an Loch 1 und 13.", (1, -.7, -.4), posts, (-1, -.7, .4))
for d in sides:
    eye = (d, -.55, .5)
    bushes = add([q(3713, 71, d*x, 0, z, "Zyx") for z in (-180, 0) for x in (60, 80)],
        ("Start on the left. Fit two bushes per axle.|Start til venstre. Sett to bøssinger på hver aksel."
         "|Начните слева. Наденьте по две втулки на ось.|Beginne links. Setze je zwei Buchsen auf beide Achsen."
         if d == -1 else "Repeat on the right with two bushes per axle.|Gjenta til høyre med to bøssinger per aksel."
         "|Справа также поставьте по две втулки на ось.|Setze rechts ebenfalls je zwei Buchsen auf beide Achsen."),
        eye, motor[1:] + rails)
    hubs = add([q(57519, 0, d*100, 0, z, "Zyx") for z in (0, -180)],
        "Fit two sprockets in the same plane, nine holes apart."
        "|Sett to kjedehjul i samme plan med ni hullavstander mellom akslene."
        "|Выровняйте звёздочки в одной плоскости. Между осями девять шагов."
        "|Setze zwei Kettenräder in eine Ebene. Der Achsabstand beträgt neun Lochabstände.", eye, bushes)
    add([q(32123, 14, d*115, 0, z, "Zyx") for z in (0, -180)],
        "Add half bushes without pinching the idler.|Sett på halve bøssinger uten å klemme løpehjulet."
        "|Наденьте полувтулки без зажима ведомой звёздочки.|Setze halbe Buchsen auf. Der Mitläufer braucht Spiel.", eye, hubs)
    belt = links(d)
    first = add(belt[:11],
        "Join six links across the upper run and five around the drive end. Keep the broad faces out."
        "|Klikk sammen seks ledd på toppen og fem rundt drivhjulet. Vend flatsidene ut."
        "|Соедините шесть звеньев сверху и пять вокруг привода. Плоские стороны наружу."
        "|Verbinde sechs Glieder oben und fünf um das Antriebsrad. Die flachen Seiten zeigen nach außen.", eye, hubs)
    add(belt[11:],
        "Add six below and five around the idler. Close the loop at 22. Inspect the tooth seating before any physical trial."
        "|Legg seks under og fem rundt løpehjulet. Lukk etter 22 ledd. Kontroller tanninngrepet før fysisk utprøving."
        "|Добавьте шесть снизу и пять вокруг ведомой звёздочки. Замкните 22 звена. Перед испытанием проверьте зацепление."
        "|Ergänze sechs unten und fünf am Mitläufer. Schließe die Kette mit 22 Gliedern. Prüfe vor einem Praxistest den Zahneingriff.",
        (d, .6, -.4), hubs + first, (d, .55, .55))
deck = add([q(2780, 0, d*80, -110, z, "yXz") for d in sides for z in (-180, 60)] +
           [q(32525, 71, 0, -120, z, "Zyx") for z in (-180, 60)] +
           [q(2780, 0, d*40, -130, z, "yXz") for d in sides for z in (-180, 60)],
    "Pin two bridges over the eyes. Leave upward pins two holes either side of each centre."
    "|Fest to broer over øynene. Sett pinner opp to hull fra midten på hver side."
    "|Закрепите две перемычки над проушинами. Вставьте штифты вверх в двух шагах от центра."
    "|Setze zwei Brücken auf die Ösen. Stecke beidseits zwei Löcher neben der Mitte Stifte nach oben.", (.5, -1, .3), rack, (.5, 1, .3))
add([q(95646, 15, 0, -220, -60)],
    "Seat the controller. Keep the leads above the track returns."
    "|Sett på klossen. Hold kablene over beltenes øvre løp."
    "|Установите блок. Держите кабели выше верхних ветвей гусениц."
    "|Setze den Stein auf. Führe die Kabel über den oberen Kettenläufen.", (.8, -.6, .6), deck, (1, .7, .6))
nose = add([q(2780, 0, d*30, -60, z) for d in sides for z in (160, 200)] +
           [q(40490, 71, d*40, -60, 240, "Yxz") for d in sides],
    "Extend both lower beams with 9L rails. Overlap three holes and pin the outer two."
    "|Forleng med to 9L-bjelker. Overlapp tre hull og fest de to ytterste."
    "|Удлините обе балки рейками 9L. Перекройте три отверстия и закрепите крайние два."
    "|Verlängere beide Balken mit 9L-Trägern. Überlappe drei Löcher und verbinde die äußeren zwei.", (.9, -.6, 1), spine)
bridge = add([q(6536, 71, d*60, -60, 280, "xzY") for d in sides] +
             [q(2780, 0, d*60, -50, 300, "yXz") for d in sides] +
             [q(32524, 71, 0, -40, 300, "Zyx")],
    "Pin the steering beam under both eyes. Hold the blocks outside the rails with the cross holes at hole 7. Leave the cross holes open."
    "|Fest styrebjelken under begge øynene. Hold klossene utenfor bjelkene med krysshullene ved hull 7. La krysshullene stå åpne."
    "|Закрепите рулевую балку под двумя проушинами. Удерживайте блоки снаружи реек крестовыми отверстиями у отверстий 7. Оставьте их открытыми."
    "|Stecke den Lenkträger unter beide Ösen. Halte die Blöcke außen mit den Kreuzlöchern an Loch 7 der Schienen. Lasse die Kreuzlöcher frei.", (1, .55, 1), nose, (-1, .6, 1))
pivot = add([q(32073, 71, 0, -20, 300, "yXz")] +
            [q(6536, 71, 0, y, 300, "yzx") for y in (-20, 0)] +
            [q(3713, 71, 0, 20, 300, "zxy")] +
            [q(2780, 0, x, -50, 300, "yXz") for x in (-20, 20)],
    "Place the 5L shaft between the pins. Point both offset holes forward. Retain the blocks with a bush."
    "|Sett 5L-akselen mellom pinnene. Vend begge rundhull frem. Lås klossene med en bøssing."
    "|Поставьте ось 5L между штифтами. Направьте отверстия вперёд. Зафиксируйте блоки втулкой."
    "|Setze die 5L-Achse zwischen die Stifte. Richte beide Rundlöcher nach vorn. Sichere die Blöcke mit einer Buchse.", (1, .4, 1), bridge)
add([q(99455, 15, 0, -50, 300, "xzY")] +
    [q(4519, 71, d*40, -60, 280) for d in sides] +
    [q(32054, 4, d*40, -60, 320, "xyz" if d<0 else "XyZ") for d in sides],
    "Seat the motor. Press one 3L axle through each block and rail into the motor at hole 7. Insert red stop pins from outside at hole 9."
    "|Sett på motoren. Press en 3L-aksel gjennom hver kloss og bjelke inn i motoren ved hull 7. Sett inn røde stoppepinner utenfra i hull 9."
    "|Установите мотор. В отверстиях 7 вставьте оси 3L через каждый блок и рейку в мотор. В отверстия 9 вставьте красные штифты упорами наружу."
    "|Setze den Motor auf. Schiebe bei Loch 7 je eine 3L-Achse durch Block und Schiene in den Motor. Setze rote Anschlagstifte von außen in Loch 9.", (.85, -.35, .8), nose + pivot + bridge, (-1, -.15, .5))
bars = add([q(3737, 0, 0, y, 320) for y in (-20, 0)] +
           [q(3713, 71, d*x, y, 320, "Zyx") for d in sides for y in (-20, 0) for x in (20, 40)],
    "Centre both 10L bars. Add two bushes on every side of each block."
    "|Sentrer to 10L-aksler. Sett to bøssinger på hver side av hver kloss."
    "|Отцентрируйте оси 10L. Наденьте по две втулки с обеих сторон каждого блока."
    "|Zentriere beide 10L-Achsen. Stecke je zwei Buchsen auf jede Seite der Blöcke.", (1, .4, 1), pivot)
uprights = add([q(32524, 71, d*60, 40, 320, "zxy") for d in sides] +
               [q(3713, 71, d*80, y, 320, "Zyx") for d in sides for y in (-20, 0)],
    "Hang each 7L leg from its top two holes. Secure the ends with bushes."
    "|Heng hvert 7L-bein i de to øverste hullene. Lås med bøssinger."
    "|Подвесьте стойки 7L за верхние два отверстия. Закрепите втулками."
    "|Hänge jedes 7L-Bein an den oberen beiden Löchern ein. Sichere die Enden mit Buchsen.", (.8, .3, 1), bars)
for d in sides:
    row = [p(32524, 71, d*x, c*100-s*320, s*100+c*320, "Yxz") for x in (40, 80)]
    row += [q(32556, 19, d*60, 100, 320),
            p(32523, 4, d*60, c*100-s*320, s*100+c*320+40, "Yxz")]
    row += [p(6558, 1, d*60, c*100-s*320, s*100+c*320+k) for k in (20, 60)]
    add(row, "Centre two skid rails around the leg. Join at hole 4 with a smooth pin. Pin the red nose across holes 5 and 7. Leave the pivot free."
        "|Legg to meier rundt beinet. Fest i hull 4 med en glatt pinne. Fest den røde tuppen ved hull 5 og 7. La skien vippe fritt."
        "|Поставьте полозья вокруг стойки. Соедините гладким штифтом в отверстии 4. Закрепите красный носок через отверстия 5 и 7. Оставьте лыже свободный ход."
        "|Lege zwei Kufen um das Bein. Verbinde sie in Loch 4 mit einem glatten Stift. Befestige die rote Spitze an Loch 5 und 7. Die Kufe bleibt kippbar.",
        (d, .55, .7), uprights[:2], (d, -.5, .7))

build(__file__, "Twin Trail · 642 · Original variant", "ev3-rbf contributors, inspired by FLLCasts 642", source, steps, cover=(.95, -.45, 1))
