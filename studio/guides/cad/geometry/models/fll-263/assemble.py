"""Static reconstruction. One grid unit is the 8 mm hole pitch."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from fieldguide import build
from assembly import basis, tilt

steps = []
rows = []
sides = (-1, 1)
front = (.88, -.65, 1)
rear = (-.95, -.55, -1)
below = (1, .78, -.8)


def put(part, color, x, y, z, axes="xyz"):
    rows.append((str(part), color, x*20, y*20, z*20, basis(axes) if isinstance(axes, str) else axes))


def stage(eye, source, captions, detail=None):
    n = sum(len(s["parts"]) for s in steps)
    step = dict(parts=rows[:], eye=eye, text=captions.split("|"), source=source)
    if detail is not None:
        step.update(detail_eye=(-eye[0], eye[1], eye[2]), focus=detail + list(range(n, n + len(rows))))
    steps.append(step)
    rows.clear()


def out(s):
    return "xyz" if s > 0 else "XyZ"


def face(s):
    return "Zyx" if s > 0 else "zyX"


source = "https://www.fllcasts.com/materials/263-easy-bot-from-ev3"
mount = "[#263 preview](%s) · side brackets, inferred order" % source
tail = "[#263 preview](%s) · proposed rear support" % source
drive = "[#263 preview](%s) · visible wheel pair" % source

put(95646,15,0,-6,-6)
for s in sides:
    for y in (-6,-4):
        put(6558,1,5*s,y,-2,out(s))
stage(front,mount,"Set the display up with A–D towards you. On both sides push the short ends into the first and third holes of the upright row.|Legg skjermen opp med A–D mot deg. Sett kortendene i første og tredje hull i den loddrette raden på hver side.|Положите блок экраном вверх и портами A–D к себе. С обеих сторон вставьте короткие концы в первое и третье отверстия по вертикали.|Lege den Bildschirm nach oben und A–D zu dir. Stecke die kurzen Enden beidseits in Loch eins und drei der senkrechten Reihe.")

for s in sides:
    put(32316,71,5*s,-6,-2,"ZXy")
    put(2780,0,4.5*s,-6,-4)
stage((1,-.15,.48),mount,"Slide grey 5L beams onto the pins through holes 3 and 5 from the top. Fit black pins two holes behind the upper blue pair.|Skyv grå 5L-bjelker på pinnene med hull 3 og 5 ovenfra. Sett svarte pinner to hull bak de øverste blå.|Наденьте серые балки 5L отверстиями 3 и 5 сверху. Поставьте чёрные штифты на два отверстия позади верхних синих.|Schiebe graue 5L-Balken mit Loch 3 und 5 von oben auf die Stifte. Schwarze Stifte zwei Löcher hinter den oberen blauen einsetzen.", [0,1,2,3,4])

for s in sides:
    put(32009,15,5*s,0,-4,"ZXy")
    put(6558,1,6*s,-3,-4,out(s))
stage(front,mount,"Hang each white beam by hole 3 from the top, foot pointing back. Push a long blue pin through hole 6, short end inside.|Heng hver hvit bjelke i hull 3 ovenfra med foten bakover. Stikk en lang blå pinne i hull 6 med kortenden inn.|Подвесьте белые балки за отверстие 3 сверху, стопы назад. Вставьте длинные синие штифты в отверстия 6 короткими концами внутрь.|Hänge die weißen Balken an Loch 3 von oben ein, Fuß nach hinten. Lange blaue Stifte durch Loch 6 stecken, kurzes Ende nach innen.",[5,6,7,8])

for s in sides:
    put(32526,71,6*s,-7,-2,"ZXy")
    put(2780,0,6.5*s,-3,-2)
stage((1,-.3,.4),mount,"Fit the grey angles over the three exposed blue ends on each side. Short arms face back. Add a black pin at each elbow.|Sett grå vinkler på de tre blå endene på hver side. Kortarmene peker bakover. Sett en svart pinne i hver knekk.|Наденьте серые угольники на три синих конца с каждой стороны. Короткие плечи назад. Вставьте чёрные штифты в углы.|Setze die Winkel auf je drei blaue Enden. Kurze Schenkel nach hinten. In jede Ecke kommt ein schwarzer Stift.",[1,2,3,4,5,7,9,10,11,12])

for s in sides:
    put(95658,15,7*s,0,0)
stage(front,mount,"Press each motor tab sideways onto black and blue together, red output forward. Keep the lower tab against the white foot.|Trykk hvert motorfeste på svart og blå pinne samtidig, rødt nav frem. Hold nedre feste mot den hvite foten.|Насадите крепление каждого мотора сразу на чёрный и синий штифты, красные ступицы вперёд. Нижний выступ прижмите к белой стопе.|Drücke die Motorlaschen seitlich auf Schwarz und Blau zugleich, rote Naben vorn. Die untere Lasche liegt am weißen Fuß.")

for s in sides:
    put(6558,1,5*s,0,-9,out(-s))
    put(32526,15,5*s,2,-13,"Yxz")
stage(below,tail,"Turn over. Press short ends into rear holes on the inner motor tabs. Hang white angles by the tip of the short leg, long leg below and pointing back.|Snu. Sett kortendene i bakerste hull på indre motorfester. Heng hvite vinkler i tuppen av kortarmen. Langarmen nederst peker bakover.|Переверните. Вставьте короткие концы в задние отверстия внутренних креплений моторов. Навесьте уголки за концы коротких плеч, длинные внизу направьте назад.|Umdrehen. Kurze Enden hinten in die inneren Motorlaschen stecken. Weiße Winkel am Ende des kurzen Schenkels aufhängen, langer Schenkel unten nach hinten.",[9,11,17,18])

for s in sides:
    put(43093,1,4.5*s,0,-8,out(s))
    put(6558,1,5*s,0,-7,out(s))
    put(32526,15,4*s,0,-7,"yxZ")
stage((.45,.9,-1),tail,"Put blue axle ends into the rear crosses of the white feet. From inside insert long ends one hole forward. Fit inner angles over all three tips, short legs down.|Sett blå akselender i de bakerste kryssene i føttene. Før lange ender innenfra ett hull lenger frem. Fest vinklene over alle tre tuppene med kortarmene ned.|Вставьте синие осевые концы в задние кресты стоп. Изнутри введите длинные концы на отверстие впереди. Наденьте угольники на три штифта короткими плечами вниз.|Blaue Achsenden hinten in die Kreuze der Füße setzen. Lange Enden von innen ein Loch weiter vorn einschieben. Winkel über alle drei Spitzen setzen, kurze Schenkel nach unten.",[9,11,19,20,21,22])

for s in sides:
    put(32524,71,6*s,2,-13,"yxZ")
    put(6558,1,5*s,2,-11,out(-s))
    put(32054,4,6*s,2,-10,out(-s))
stage(below,tail,"Place each 7L bar outside. A long blue pin locks hole 2 from the front through both angles. Fit a red pin through hole 1, bush outside.|Legg 7L-bjelkene ytterst. Lås hull 2 forfra med en lang blå pinne gjennom begge vinklene. Sett rød pinne i hull 1, bøssing ut.|Расположите балки 7L снаружи. В отверстие 2 спереди вставьте длинный синий штифт через оба уголка. В первое вставьте красный, втулкой наружу.|Lege die 7L-Balken außen an. Lange blaue Stifte in Loch 2 von vorn durch beide Winkel stecken. Rote Stifte in Loch 1, Buchsen außen.",[20,22,25,28])

for s in sides:
    put(3749,19,6.5*s,2,-16,out(s))
    put("4185b",72,6.75*s,2,-16,face(s))
stage(rear,tail,"Press the round tan ends into the last holes from outside. Slide a narrow pulley over each cross end. Leave both discs free to roll.|Trykk de runde beige endene utenfra i de siste hullene. Tre et smalt hjul på hvert kryss. Begge må kunne rulle.|Вставьте круглые бежевые концы снаружи в последние отверстия. Наденьте узкие шкивы на крестовые концы. Оба должны вращаться.|Drücke die runden beigen Enden von außen ins letzte Loch. Schiebe die schmalen Räder auf die Kreuzenden. Beide müssen frei rollen.",[29,32])

for s in sides:
    put(32073,71,9.5*s,0,0)
stage((-.5,-.35,1),drive,"Insert each 5L axle from outside until 3½ units remain beyond the red face. Keep equal lengths visible.|Skyv inn hver 5L-aksel utenfra til 3½ enheter stikker ut fra det røde navet. Kontroller lik lengde.|Вставьте оси 5L снаружи, оставив 3½ модуля за красными ступицами. Сравните выступы.|Schiebe die 5L-Achsen von außen ein, bis noch 3½ Einheiten vor der roten Fläche liegen. Vergleiche beide Seiten.",[17,18])
for s in sides:
    put(56908,71,10.4*s,0,0,face(s))
    put(41897,0,10.4*s,0,0,face(s))
stage(front,drive,"Seat the rims in the tyres, deep side out. Slide them on leaving a small gap at the motor. Check four contacts and loop B/C leads above the wheels.|Sett felgene i dekkene med dyp side ut. Skyv dem på med litt klaring til motoren. Sjekk fire kontaktpunkter og før B/C-kablene over hjulene.|Вставьте диски в шины выемкой наружу. Наденьте с зазором у мотора. Проверьте четыре опоры и проложите кабели B/C над колёсами.|Setze die Felgen mit tiefer Seite außen in die Reifen. Lasse am Motor etwas Spiel. Prüfe vier Auflagepunkte und führe die B/C-Kabel über den Rädern.")

build(__file__, "Easy Bot from EV3 · 263", "FLLCasts", source, steps, cover=(-.93,-.79,1))
