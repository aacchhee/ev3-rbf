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


number = "662"
url = "https://www.fllcasts.com/materials/662-iftx-a-useless-machine-built-from-lego-mindstorms-ev3"

# The lever rotates about X. +Z runs back to the motor cable.
def pair(pid, colour, x, y, z, axis=X):
    return [p(pid, colour, s*x, y, z, axis) for s in side]
def bushes(x, y, z):
    return pair(3713, 71, x, y, z, "zyX")
add(front, [p(95658, 15, 0, 0, 0, "xYZ")] + [p(6558, 1, -40, 0, z, "XyZ") for z in (140, 180)] + [p(32523, 0, -40, 0, 160, along_z)],
    "Point the hub forward. Insert the short ends in the left rear flange and slip a black spacer over the pair."
    "|Vend navet frem. Stikk kortendene i venstre flens bak og tre på en svart avstandsbjelke."
    "|Направьте ступицу вперёд. Вставьте короткие концы в левый задний фланец и наденьте чёрную проставку."
    "|Nabe nach vorn. Stecke die kurzen Enden hinten links in den Flansch und schiebe den schwarzen Abstandhalter auf.", [], left)
add(low, [p(6558, 1, 0, 60, z) for z in (40, 80)] + pair(41239, 71, 20, 60, -40, along_z),
    "Sandwich the narrow rib between two 13L rails. Put blue pins in the first and third holes from the back."
    "|Sett den smale ribben mellom to 13L-skinner. Plasser blå pinner i første og tredje hull bakfra."
    "|Охватите узкое ребро двумя балками 13L. Синие штифты поставьте в первое и третье отверстия сзади."
    "|Lege den schmalen Steg zwischen zwei 13L-Träger. Blau sitzt im ersten und dritten Loch von hinten.", [1], left)
add(front, pair(32524, 71, 40, 0, -40, along_z) + [p(2780, 0, x, 0, z) for x in (-30, 30) for z in (-20, 20)],
    "Press each 7L finger rail onto two pins beside the hub cross. Leave the front ends level."
    "|Trykk hver 7L-bjelke på to pinner ved navkrysset. Hold fronten vannrett."
    "|Поставьте балки 7L на два штифта по бокам от креста ступицы. Выровняйте концы."
    "|Befestige jeden 7L-Arm mit zwei Stiften am Nabenkreuz. Halte die Spitzen waagerecht.", [], left)
add(right, [p(44294, 71, 0, 0, -100)] + bushes(60, 0, -100) + bushes(20, 0, -100) + [p(3713, 71, 0, 0, -100, "zyX")],
    "Pass a 7L axle through the finger tips and three grey roller bushes. Retain it with bushes on both sides."
    "|Tre en 7L-aksel gjennom fingertuppene og tre grå bøssinger. Lås med bøssinger på begge sider."
    "|Пропустите ось 7L через концы рычагов и три серые втулки. Закрепите втулками с обеих сторон."
    "|Führe eine 7L-Achse durch die Spitzen und drei graue Buchsen. Sichere sie beidseits mit Buchsen.", [3], front)
add(front, [p(95648, 15, 0, 120, -260, "xZy")] + pair(32526, 71, 20, 140, -260, "ZxY"),
    "Build the switch stand separately. Point the button up and the short legs forward. The socket points down. Leave it unplugged on a flat table. For cable space, bridge a gap with both feet supported."
    "|Bygg bryterstativet separat. Rett knappen opp og de korte beina frem. Kontakten vender ned. La kabelen være frakoblet på flatt bord. Gi kabelen plass i en åpning med støtte under begge føttene."
    "|Соберите стойку отдельно. Направьте кнопку вверх, короткие плечи вперёд. Разъём направлен вниз. На ровном столе кабель не подключайте. Для кабеля оставьте зазор, подперев обе ножки."
    "|Baue den Schalterständer separat. Der Taster zeigt nach oben, die kurzen Schenkel nach vorn. Die Buchse zeigt nach unten. Auf einer ebenen Platte bleibt sie frei von Kabeln. Lasse für das Kabel eine Lücke und stütze beide Füße ab.", [], low)
add(low, [p(4519, 71, 0, 120, -260), p(6558, 1, 0, 100, -260)],
    "Lock the cross with a 3L axle. Fit the blue pin one hole above it."
    "|Lås krysset med en 3L-aksel. Sett den blå pinnen ett hull høyere."
    "|Вставьте ось 3L в крест. Синий штифт ставится на одно отверстие выше."
    "|Stecke eine 3L-Achse ins Kreuz. Setze Blau ein Loch darüber.", [5], right)
add(right, pair(32525, 71, 40, 60, -200, along_z) + [p(2780, 0, x, 60, z) for x in (-30, 30) for z in (-300, -260)],
    "Connect the stand to both 11L extensions at holes 1 and 3 from the front. Overlap the main rails by four holes."
    "|Fest stativet til begge 11L-forlengere i hull 1 og 3 forfra. La fire hull overlappe hovedskinnene."
    "|Соедините стойку с удлинителями 11L через отверстия 1 и 3 спереди. Перекройте основные балки на четыре отверстия."
    "|Verbinde den Ständer mit beiden 11L-Verlängerungen an Loch 1 und 3 von vorn. Überlappe die Hauptträger um vier Löcher.", [6], left)
add(right, pair(32526, 15, 60, -20, -160, "zxy") + [p(6558, 1, s*40, 60, z, "xyz" if s > 0 else "XyZ") for s in side for z in (-160, -120)],
    "Turn the short legs towards the motor. Tie all three layers together at the elbows and tips."
    "|Vend de korte beina mot motoren. Lås alle tre lag ved vinklene og endene."
    "|Поверните короткие плечи к мотору. Соедините три слоя на сгибах и концах."
    "|Drehe die kurzen Schenkel zum Motor. Verbinde alle drei Lagen am Knick und an den Spitzen.", [7], low)
add(front, [p(32524, 71, 0, 20, -160, along_z)] + bushes(20, 20, -160) + bushes(40, 20, -160),
    "Centre a 7L rocker under the grey roller. Its front tip sits above the button. Line up two spacers on each side."
    "|Sentrer en 7L-vippe under den grå rullen. Fremre ende ligger over knappen. Rett inn to bøssinger på hver side."
    "|Выровняйте качалку 7L под серым роликом. Передний конец над кнопкой. Совместите по две втулки по бокам."
    "|Zentriere eine 7L-Wippe unter der grauen Rolle. Die vordere Spitze liegt über dem Taster. Richte je zwei Buchsen aus.", [8], right)
add(left, [p(3708, 0, 0, 20, -160)] + pair(64179, 71, 80, -40, -200, "zxy") + pair(2780, 0, 70, -20, -160),
    "Thread a 12L pivot through the loose spacers. Slide the two open guards on from the sides and pin their rear edges."
    "|Tre en 12L-aksel gjennom bøssingene. Skyv de åpne vernene inn fra sidene og fest bakkantene."
    "|Проведите ось 12L через втулки. Наденьте открытые ограждения с боков и зафиксируйте задние края."
    "|Fädle die 12L-Achse durch die Buchsen. Schiebe die offenen Schutzrahmen seitlich auf und stecke die hinteren Kanten fest.", [9], right)
add(front, bushes(100, 20, -160) + [p(3708, 0, 0, -100, -240)] + bushes(100, -100, -240),
    "Retain the pivot. Thread the top tie across the front of the open cover. Check that the grey roller remains visible."
    "|Sikre akselen. Tre toppstaget gjennom fronten av det åpne dekselet. Sjekk at den grå rullen er synlig."
    "|Закрепите ось. Вставьте верхнюю стяжку спереди открытого кожуха. Серая втулка должна оставаться видимой."
    "|Sichere die Achse. Schiebe die obere Strebe vorn durch die offene Abdeckung. Die graue Rolle bleibt sichtbar.", [10], rear)
add(left, [p("95646c01", 15, -140, 0, 100)],
    "Seat the EV3 on the two exposed blue tips with the numbered sockets towards the switch."
    "|Fest EV3 på de to blå tappene med tallportene mot bryteren."
    "|Наденьте EV3 на синие концы, направив порты с цифрами к переключателю."
    "|Setze den EV3 auf die beiden blauen Enden. Die nummerierten Buchsen zeigen zum Schalter.", [1], low)
add(rear, [p(2780, 0, -230, y, z) for y in (0, 40) for z in (20, 180)] + [p(40490, 71, -240, 60, z, along_y) for z in (20, 180)],
    "Fit two 9L legs through holes 2 and 4 from the top. Trace the return from finger to rocker with both leads disconnected."
    "|Fest to 9L-bein i hull 2 og 4 ovenfra. Følg returen fra finger til vippe med begge kabler frakoblet."
    "|Закрепите ножки 9L через отверстия 2 и 4 сверху. Проследите возврат от пальца к качалке при отключённых кабелях."
    "|Befestige zwei 9L-Beine an Loch 2 und 4 von oben. Verfolge die Rückstellung vom Finger zur Wippe bei abgezogenen Kabeln.", [12], left)

finish("Iftx · Open rocker", (.78, -.55, -1))
