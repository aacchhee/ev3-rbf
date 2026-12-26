"""Independent static proposal for FLLCasts 625. Grid pitch = 20 LDraw units."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import basis, tilt
from fieldguide import build

source = "https://www.fllcasts.com/materials/625-comet-a-lego-mindstorms-ev3-formula-1-racing-car"
steps, loose, groups = [], [], {}
sides = (-1, 1)
front = (.75, -.62, 1)
rear = (-.89, -.54, -1)
under = (.9, .67, .59)
side = (1, -.25, .32)
along, vertical = "Yxz", "ZXy"


def put(part, color, x, y, z, orientation="xyz"):
    matrix = basis(orientation) if isinstance(orientation, str) else orientation
    a, b, c, d, e, f, g, h, i = matrix
    assert abs(a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g) - 1) < 1e-7
    loose.append((str(part), color, x*20, y*20, z*20, matrix))


def step(name, eye, captions, detail="", view=None):
    start = sum(len(s["parts"]) for s in steps)
    groups[name] = list(range(start, start+len(loose)))
    record = dict(parts=loose[:], text=captions.split("|"), eye=eye,
                  source=f"[FLLCasts · 625]({source}) · independent variant · {name}")
    if detail:
        selected = sum((groups[key] for key in detail.split(",")), [])
        record.update(focus=selected+groups[name], detail_eye=view or (-eye[0], eye[1], eye[2]))
    steps.append(record)
    loose.clear()


def out(s):
    return "xyz" if s > 0 else "XyZ"


def hub(s):
    return "Zyx" if s > 0 else "zyX"


# Rear axle line z=0. The steering pivots are at (+/-5, 0, 33).
put(32523, 4, 0, 0, 8, along)
for s in sides:
    put(32523, 4, s, 0, 8, along)
    put(6558, 1, s, 0, 8+s, out(-s))
    put(2780, 0, s*1.5, 0, 8-s)
step("motor bridge", (.45, -.8, 1),
     "Stack three red 3L beams. At opposite ends insert long blue pins from opposite faces, short tips out. Fill the other end on each face with a black pin.|"
     "Legg tre røde 3L-bjelker sammen. Før lange blå pinner inn fra hver sin side i hver sin ende med kortenden ut. Fyll motsatt ende på hver side med en svart pinne.|"
     "Сложите три красные балки 3L. С противоположных сторон вставьте в разные концы длинные синие штифты короткими концами наружу. На каждой стороне добавьте чёрный штифт с другого конца.|"
     "Lege drei rote 3L-Balken zusammen. Stecke lange blaue Stifte von entgegengesetzten Seiten in die beiden Enden, kurze Spitzen nach außen. Setze je einen schwarzen Stift am anderen Ende jeder Seite ein.")

for s in sides:
    put(95658, 15, s*3, 0, 0, "XyZ")
    for z in (7, 9):
        put(2780, 0, s*4.5, 0, z)
step("two drives", under,
     "Set the two large motors side by side, red hubs at the tail. Press the outer holes of both inner feet onto the red bridge. Add black pins to the outer feet.|"
     "Legg de store motorene ved siden av hverandre med de røde navene bak. Press ytterhullene på de indre føttene inn på den røde broen. Sett svarte pinner i de ytre føttene.|"
     "Положите большие моторы рядом красными ступицами назад. Наденьте крайние отверстия внутренних лапок на штифты красной перемычки. Во внешние лапки вставьте чёрные штифты.|"
     "Lege die großen Motoren nebeneinander, rote Naben nach hinten. Drücke die äußeren Löcher der inneren Füße auf die rote Brücke. Bestücke die äußeren Füße mit schwarzen Stiften.",
     "motor bridge", (-.5, .95, -.45))

for s in sides:
    put(32278, 15, s*5, 0, 4, along)
    put(44294, 71, s*6, 0, 0)
step("rear bearings", rear,
     "Fit holes 11 and 13 of each long white rail over the black pins, counting from the tail. Insert a separate 7L axle through hole 4 into each motor. Leave 4L outside.|"
     "Tell bakfra på de lange hvite bjelkene og fest hull 11 og 13 på de svarte pinnene. Før en egen 7L-aksel gjennom hull 4 inn i hver motor. La 4L stikke ut.|"
     "Считая сзади, наденьте белые балки отверстиями 11 и 13 на чёрные штифты. Через отверстие 4 введите в каждый мотор отдельную ось 7L. Оставьте 4L снаружи.|"
     "Zähle vom Heck und setze Loch 11 und 13 der langen weißen Träger auf die schwarzen Stifte. Schiebe durch Loch 4 je eine eigene 7L-Achse in jeden Motor. Lasse 4L außen frei.",
     "two drives", (1, .33, -.62))

for s in sides:
    for z in (2, 4):
        put(2780, 0, 3.5*s, -3, z)
    put(32525, 71, s*4, -3, -1, along)
step("wing supports", (1, -.68, -.36),
     "Fit black pins to the ends of the raised three-hole rows. Add an 11L beam outside each row at holes 9 and 11 from the tail.|"
     "Fest svarte pinner ytterst i de øvre hullradene. Sett en 11L-bjelke utenfor hver rad med hull 9 og 11 bakfra.|"
     "В крайние отверстия верхних рядов вставьте чёрные штифты. Снаружи установите балки 11L отверстиями 9 и 11 сзади.|"
     "Stecke schwarze Stifte an die Enden der erhöhten Lochreihen. Setze außen 11L-Balken mit Loch 9 und 11 vom Heck auf.",
     "two drives")

put(95654, 15, 0, -3, -4)
for z in (-5, -3):
    put(6558, 1, 0, -3, z)
for s in sides:
    put(32316, 71, s, -3, -4, along)
step("IR mount", (-.68, .44, -.89),
     "Face the infrared receiver towards the driver behind the car. Centre two blue pins in the outer holes of its foot. Add a 5L beam to each side at holes 2 and 4.|"
     "Vend IR-mottakeren mot føreren bak bilen. Sentrer to blå pinner i ytterhullene i foten. Fest en 5L-bjelke på hver side i hull 2 og 4.|"
     "Направьте ИК-приёмник назад, к водителю. Отцентрируйте два синих штифта в крайних отверстиях лапки. По бокам установите балки 5L отверстиями 2 и 4.|"
     "Richte den Infrarotempfänger nach hinten zum Fahrer. Zentriere zwei blaue Stifte in den äußeren Fußlöchern. Setze je einen 5L-Balken mit Loch 2 und 4 auf.",
     "wing supports", (.69, .88, -.55))

for s in sides:
    for x in (2, 3):
        put(32316, 71, x*s, -3, -4, along)
    for z in (-6, -2):
        put(6558, 1, 2*s, -3, z, out(s))
step("wing panels", (.9, .33, -.64),
     "Add two more 5L beams on each side. Lock each group of three with long pins through both ends. Keep the two middle attachment points accessible.|"
     "Legg til to 5L-bjelker på hver side. Lås hver gruppe på tre med lange pinner gjennom begge ender. Hold de to indre festepunktene åpne.|"
     "Добавьте по две балки 5L с каждой стороны. Соедините каждую тройку длинными штифтами с обоих концов. Оставьте доступ к двум внутренним точкам крепления.|"
     "Ergänze auf jeder Seite zwei 5L-Balken. Verbinde jede Dreiergruppe an beiden Enden mit langen Stiften. Halte die beiden inneren Befestigungspunkte frei.",
     "IR mount")

for s in sides:
    for z in (-5, -3):
        put(2780, 0, 3.5*s, -3, z)
step("wing locks", under,
     "Slide the receiver between the supports. Lock it from outside through holes 2 and 4 from the tail. Route the cable between the motors, above the axles.|"
     "Skyv mottakeren mellom støttene. Lås den utenfra gjennom hull 2 og 4 bakfra. Før kabelen mellom motorene over akslene.|"
     "Вставьте приёмник между опорами. Снаружи зафиксируйте его через отверстия 2 и 4 сзади. Проложите кабель между моторами выше осей.|"
     "Schiebe den Empfänger zwischen die Stützen. Sichere ihn von außen durch Loch 2 und 4 vom Heck. Führe das Kabel zwischen den Motoren über den Achsen.",
     "IR mount,wing panels,wing supports", (-1, .47, -.64))

for s in sides:
    for z in (10, 11):
        put(2780, 0, 4.5*s, 0, z)
    put(32278, 15, 4*s, 0, 17, along)
step("cockpit rails", under,
     "Overlap the last two holes of each rear rail with the first two of a new 15L rail. Pin the new rails on the inside.|"
     "La de to siste hullene i hver bakre bjelke overlappe de to første i en ny 15L-bjelke. Fest de nye bjelkene på innsiden.|"
     "Совместите два последних отверстия задних балок с двумя первыми на новых балках 15L. Закрепите новые балки изнутри.|"
     "Verbinde die letzten beiden Löcher der Heckträger mit den ersten beiden der neuen 15L-Träger. Die neuen Träger sitzen innen.",
     "rear bearings")

for s in sides:
    put(40490, 71, 3*s, 0, 26, along)
    put(32524, 71, 4*s, 0, 28, along)
    for z in (22, 24, 26, 28):
        put(2780, 0, 3.5*s, 0, z)
step("nose rails", front,
     "Join the white rails to grey 7L tips. Use an inner 9L splice on each side. Insert black pins through holes 1, 3, 5 and 7 of each splice.|"
     "Forleng de hvite bjelkene med grå 7L-spisser. Bruk en indre 9L-bjelke på hver side. Sett svarte pinner i hull 1, 3, 5 og 7 på hver skjøt.|"
     "Удлините белые балки серыми балками 7L. Соедините их внутренними накладками 9L. Вставьте чёрные штифты в отверстия 1, 3, 5 и 7 накладок.|"
     "Verlängere die weißen Träger mit grauen 7L-Spitzen. Verbinde sie innen über je einen 9L-Balken. Setze schwarze Stifte in Loch 1, 3, 5 und 7 dieser Balken.",
     "cockpit rails")

put(95646, 15, 0, -8, 23, "XyZ")
for s in sides:
    for z in (19, 27):
        for y in (-8, -6, 0):
            put(2780, 0, 4.5*s, y, z)
step("cockpit pins", side,
     "Point the EV3 motor ports towards the rear. Pin the top and bottom of each upright row. Directly below, add pins to white hole 10 and grey tip hole 3.|"
     "Vend motorportene bakover. Fest pinner øverst og nederst i hver loddrette rad. Sett pinner rett under i hvitt hull 10 og grått spisshull 3.|"
     "Направьте порты моторов назад. Вставьте штифты в верхние и нижние отверстия вертикальных рядов. Под ними установите штифты в отверстие 10 белой балки и отверстие 3 серой.|"
     "Richte die Motoranschlüsse nach hinten. Setze Stifte oben und unten in die senkrechten Reihen. Bestücke darunter das weiße Loch 10 und das graue Loch 3 der Spitze.",
     "cockpit rails,nose rails")

for s in sides:
    for z in (19, 27):
        put(40490, 71, s*5, -4, z, vertical)
        put(2780, 0, s*4.5, -3, z)
    put(40490, 71, s*4, -3, 23, along)
step("cockpit uprights", (-.92, -.33, .4),
     "Fit four vertical 9L beams through holes 1, 3 and 9 from the top. Join each pair inside at hole 6 with a horizontal 9L beam.|"
     "Fest fire loddrette 9L-bjelker i hull 1, 3 og 9 ovenfra. Koble hvert par på innsiden i hull 6 med en vannrett 9L-bjelke.|"
     "Установите четыре стойки 9L отверстиями 1, 3 и 9 сверху. Соедините пары изнутри через отверстие 6 горизонтальной балкой 9L.|"
     "Befestige vier senkrechte 9L-Balken über Loch 1, 3 und 9 von oben. Verbinde jedes Paar innen an Loch 6 mit einem waagerechten 9L-Balken.",
     "cockpit pins", side)

put(99455, 15, 0, -2.5, 33, "xzY")
for s in sides:
    for z in (32, 34):
        put(2780, 0, 1.5*s, -3, z)
    put(32525, 71, s*2, -3, 29, along)
step("steering motor", (.67, .4, 1),
     "Point the medium motor output down. Pin the two holes on each side of the nose to holes 9 and 11 of an 11L beam. The long ends point back.|"
     "Vend akselutgangen på den mellomstore motoren ned. Fest de to hullene på hver side av enden i hull 9 og 11 på en 11L-bjelke. Langendene peker bakover.|"
     "Направьте выход среднего мотора вниз. Соедините два отверстия на каждой стороне выходного узла с отверстиями 9 и 11 балки 11L. Длинные концы смотрят назад.|"
     "Richte den Abtrieb des mittleren Motors nach unten. Verbinde die vorderen Bohrungen auf jeder Seite mit Loch 9 und 11 eines 11L-Balkens. Die langen Enden zeigen nach hinten.",
     "cockpit uprights")

for s in sides:
    put(32278, 15, 3*s, -3, 28, along)
    for x, z in ((3.5, 23), (3.5, 25), (2.5, 27), (2.5, 29)):
        put(2780, 0, x*s, -3, z)
step("steering supports", under,
     "Join each 15L side rail to the cockpit through holes 3 and 5 and the motor rail through holes 7 and 9. Count from the tail.|"
     "Koble hver 15L-bjelke til førerplassen via hull 3 og 5 og til motorbjelken via hull 7 og 9. Tell bakfra.|"
     "Закрепите каждую балку 15L на кабине через отверстия 3 и 5, а на опоре мотора через 7 и 9. Считайте сзади.|"
     "Verbinde jeden 15L-Träger über Loch 3 und 5 mit dem Cockpit und über Loch 7 und 9 mit dem Motorträger. Zähle vom Heck.",
     "steering motor", (-1, .28, .25))

for s in sides:
    put(32184, 0, s*4, -3, 32, "yzx")
    put(2780, 0, s*3.5, -3, 32)
    for z in (31, 33):
        put(43093, 1, s*4, -2.5, z, "Yxz")
step("bridge blocks", under,
     "Pin black cross blocks outside the white rails at hole 12. Fit blue cross ends into both ends of each block. Leave the round tips pointing down.|"
     "Fest svarte kryssklosser utenpå de hvite bjelkene i hull 12. Sett blå kryssender i begge endene av hver kloss. La de runde spissene peke ned.|"
     "Закрепите чёрные блоки снаружи белых балок в отверстиях 12. Вставьте синие крестовины в оба конца каждого блока круглыми концами вниз.|"
     "Befestige außen an Loch 12 der weißen Träger schwarze Kreuzblöcke. Stecke die blauen Kreuzenden in beide Enden jedes Blocks. Die runden Spitzen zeigen nach unten.",
     "steering supports,steering motor")

put(40490, 71, 0, -2, 31, "Zyx")
put(32525, 71, 0, -2, 33, "Zyx")
for s in sides:
    put(3673, 71, 5*s, -1.5, 33, "yXz")
step("fixed bridge", (.34, 1, .72),
     "Fit a 9L bar to the rear blue pair through its end holes. Fit the 11L front bar at holes 2 and 10. Fit smooth grey pivot pins in the end holes of the forward bar. Keep its centre open.|"
     "Sett en 9L-bjelke på de bakre blå pinnene via endehullene. Fest den fremre 11L-bjelken i hull 2 og 10. Sett glatte grå dreiepinner i endehullene på den fremste bjelken. Hold midten åpen.|"
     "На заднюю синюю пару наденьте балку 9L крайними отверстиями. Спереди поставьте балку 11L отверстиями 2 и 10. В крайние отверстия передней балки вставьте гладкие серые штифты. Оставьте центр открытым.|"
     "Setze hinten einen 9L-Balken mit den Endlöchern auf die blauen Spitzen. Nimm vorn Loch 2 und 10 eines 11L-Balkens. Setze glatte graue Drehstifte in die Endlöcher des vorderen Balkens. Lasse die Mitte frei.",
     "bridge blocks,steering motor")

for x in (-5, 0, 5):
    put(32316, 71, x, -1, 34)
    put(3673, 71, x, -.5, 36, "yXz")
step("three steering arms", (.36, .9, .72),
     "Hang the outer 5L arms by hole 2 from the rear. Hold the third arm under the centre hole. Add smooth grey pins to the forward tips of all three.|"
     "Fest de ytre 5L-armene i hull 2 bakfra. Hold den tredje armen under midthullet. Sett glatte grå pinner ytterst foran på alle tre.|"
     "Подвесьте крайние рычаги 5L за вторые отверстия сзади. Удерживайте третий под центральным отверстием. Вставьте гладкие серые штифты в передние концы всех трёх.|"
     "Hänge die äußeren 5L-Hebel an Loch 2 von hinten ein. Halte den dritten Hebel unter das Mittelloch. Stecke glatte graue Stifte in die vorderen Enden aller drei.",
     "fixed bridge")

put(60483, 0, 0, 0, 33)
put(2780, 0, 0, -.5, 34, "yXz")
put(3705, 0, 0, -1.5, 33, "yXz")
step("centre drive", under,
     "Align the black lever’s cross hole below hole 2 of the centre arm. Pin it at hole 3. Pass a 4L axle up through the cross hole, arm and bridge into the medium motor.|"
     "Rett inn krysshullet i den svarte armen under hull 2 i midtarmen. Fest den i hull 3. Før en 4L-aksel opp gjennom krysshullet, armen og broen inn i den mellomstore motoren.|"
     "Совместите крестовое отверстие чёрного рычага с отверстием 2 среднего рычага. Соедините их штифтом в отверстии 3. Введите ось 4L снизу через рычаги и перемычку в средний мотор.|"
     "Richte das Kreuzloch des schwarzen Hebels unter Loch 2 des mittleren Arms aus. Verstifte ihn an Loch 3. Führe eine 4L-Achse von unten durch Kreuzloch, Arm und Brücke in den mittleren Motor.",
     "steering motor,fixed bridge,three steering arms", (-.58, .81, .7))

for s in sides:
    for z in (32, 34):
        put(43093, 1, 5*s, -.5, z, "yXz")
    put(32184, 0, 5*s, 0, 33, "yzx")
step("steering knuckles", under,
     "Put round blue ends into holes 1 and 3 of both outer arms. Fit the two black blocks onto the cross ends. The open round holes must face the wheels.|"
     "Sett runde blå ender i hull 1 og 3 på begge ytterarmene. Press de to svarte klossene på kryssendene. De åpne rundhullene skal vende mot hjulene.|"
     "Вставьте круглые синие концы в отверстия 1 и 3 крайних рычагов. Поставьте два чёрных блока на крестовины. Открытые круглые отверстия направьте к колёсам.|"
     "Stecke die runden blauen Enden in Loch 1 und 3 der beiden Außenarme. Setze die schwarzen Blöcke auf die Kreuzenden. Die offenen Rundlöcher zeigen zu den Rädern.",
     "three steering arms,fixed bridge")

put(32525, 71, 0, 0, 36, "Zyx")
step("tie rod", (.01, 1, .17),
     "Connect all three grey tips with holes 1, 6 and 11 of the tie rod. At centre the three arms point straight ahead and the rod is parallel to the fixed bridge.|"
     "Koble de tre grå endene til hull 1, 6 og 11 i styrestaget. I midtstilling peker alle tre armene rett frem og staget er parallelt med den faste broen.|"
     "Соедините три серых конца отверстиями 1, 6 и 11 рулевой тяги. В среднем положении все три рычага направлены вперёд, а тяга параллельна неподвижной перемычке.|"
     "Verbinde alle drei grauen Spitzen mit Loch 1, 6 und 11 der Spurstange. In Mittelstellung zeigen alle drei Arme geradeaus. Die Spurstange liegt parallel zur festen Brücke.",
     "three steering arms,centre drive,steering knuckles,fixed bridge", (-.13, .97, .21))

for s in sides:
    put(3706, 0, 6.5*s, 0, 33)
    put(3713, 71, 4*s, 0, 33, hub(s))
    put("32123b", 14, 5.75*s, 0, 33, hub(s))
step("front spindles", (.74, .49, 1),
     "Insert one 6L axle into each black block. Fit a full grey bush inside and a yellow half bush outside. Both axles must spin freely.|"
     "Stikk en 6L-aksel gjennom hver svarte kloss. Sett en hel grå bøssing innenfor og en gul halvbøssing utenfor. Begge akslene skal rotere fritt.|"
     "Вставьте в каждый чёрный блок ось 6L. Поставьте целую серую втулку изнутри и жёлтую полувтулку снаружи. Обе оси должны свободно вращаться.|"
     "Setze in jeden schwarzen Block eine 6L-Achse ein. Schiebe innen eine ganze graue Buchse und außen eine gelbe Halbbuchse auf. Beide Achsen müssen frei drehen.",
     "steering knuckles,three steering arms,tie rod")

for z in (0, 33):
    for s in sides:
        put(56908, 71, 7.4*s, 0, z, hub(s))
        put(41897, 0, 7.4*s, 0, z, hub(s))
step("racing wheels", (-1, -.53, .79),
     "Fit all four tyres. Slide the rims onto the axles with the recesses outwards. Check the gaps beside the white rails before fitting the stops.|"
     "Monter alle fire dekkene. Skyv felgene på akslene med fordypningene ut. Kontroller klaringen ved de hvite bjelkene før du monterer stopperne.|"
     "Установите четыре шины. Наденьте диски выемками наружу. Перед установкой ограничителей проверьте зазоры у белых балок.|"
     "Ziehe alle vier Reifen auf. Schiebe die Felgen mit den Vertiefungen nach außen auf die Achsen. Prüfe vor dem Sichern das Spiel neben den weißen Trägern.",
     "rear bearings,front spindles", (1, -.5, -.6))

for z in (0, 33):
    for s in sides:
        put("32123b", 14, 8.75*s, 0, z, hub(s))
step("rim stops", side,
     "Seat a yellow half bush in each outer recess. Leave slight play on the front shafts. Sight along both sides to check the straight-ahead position before connecting cables.|"
     "Sett en gul halvbøssing i hver ytre fordypning. La forakslene ha litt slakk. Se langs begge sider og kontroller rettstilling før du kobler til kabler.|"
     "Вставьте жёлтую полувтулку в наружную выемку каждого колеса. Оставьте небольшой люфт передним осям. До подключения кабелей проверьте прямое положение колёс с обеих сторон.|"
     "Setze außen je eine gelbe Halbbuchse in die Vertiefung. Lasse den Vorderachsen etwas Spiel. Prüfe die Geradeausstellung von beiden Seiten, bevor du die Kabel anschließt.",
     "racing wheels", (-1, -.13, -.18))


build(__file__, "Comet · 625 · Three-arm variant", "ev3-rbf contributors, inspired by FLLCasts material 625", source, steps, cover=(-1.04,-.86,1.15))
