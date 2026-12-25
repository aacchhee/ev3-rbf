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


from math import atan2, asin, hypot, degrees, sin, cos

source = "https://www.fllcasts.com/materials/337-ev3-easy-bot-v2"
mount = "[#337 preview](%s) · white side brackets, inferred order" % source
tail = "[#337 preview](%s) · hidden rear, proposed ball support" % source
drive = "[#337 preview](%s) · narrow tyres, inferred size" % source
put(95646,15,0,-7,-6,"XyZ")
stage(front,mount,"Set the display up and inputs 1–4 forward. Find the three horizontal holes at the front on each side.|Legg skjermen opp og inngangene 1–4 frem. Finn tre vannrette hull foran på hver side.|Положите блок экраном вверх и входами 1–4 вперёд. Найдите спереди по три отверстия в ряд с каждой стороны.|Lege das Display nach oben, Eingänge 1–4 nach vorn. Suche beidseits vorn die drei waagerechten Löcher.")
for s in sides:
    put(32526,15,5*s,-3,-4,"zXY")
    for z in (-2,-4):
        put(32054,4,5*s,-7,z,out(-s))
stage((-.8,-.4,1),mount,"Lay the short white arms along those rows, long arms dropping at the screen ends. Insert red pins in holes 1 and 3, bushes out.|Legg de korte hvite armene langs radene. Langarmene går ned nær skjermen. Sett røde pinner i hull 1 og 3 med bøssingene ut.|Совместите короткие плечи с рядами, длинные опустите у экрана. В отверстия 1 и 3 вставьте красные штифты втулками наружу.|Lege die kurzen Schenkel auf die Reihen, die langen hängen näher am Display. Rote Stifte in Loch 1 und 3 stecken, Buchsen außen.",[0])
for s in sides:
    put(48989,71,6*s,-3,-3,"yzx")
    put(49130,71,6*s,-4,-4)
stage((1,-.45,.32),mount,"First press each grey corner down into a four-pin bar. Its spare pins face back. Press the rear inner peg of the bar into the lowest white hole.|Trykk hvert grå hjørne ned i en blokk med fire pinner. Ledige pinner peker bakover. Trykk blokkens bakre innerpinne inn i nederste hvite hull.|Сначала вставьте серые уголки сверху в блоки с четырьмя штифтами. Свободные штифты назад. Задний внутренний штифт блока вставьте в нижнее белое отверстие.|Drücke jede graue Ecke von oben in einen Vierstiftblock. Freie Stifte nach hinten. Drücke den hinteren inneren Stift des Blocks ins unterste weiße Loch.",[1,4])
for s in sides:
    put(2780,0,5.5*s,-6,-4)
stage((-.95,-.1,.45),mount,"Lock each grey corner from outside through its highest hole, one pitch below the rear red stop. Check two free pins point out on each side.|Lås hvert grå hjørne utenfra i øverste hull, ett trinn under bakre røde stopp. To ledige pinner skal peke ut på hver side.|Зафиксируйте уголки снаружи через верхнее отверстие на шаг ниже заднего красного упора. Проверьте, что наружу выступают по два штифта.|Sichere die grauen Ecken von außen im höchsten Loch einen Abstand unter dem hinteren roten Stift. Zwei freie Stifte zeigen je Seite nach außen.",[1,4,7,8,9,10])
for s in sides:
    put(95658,15,7*s,0,0)
stage((-.6,-.5,1),mount,"Slide each motor’s top tab over both grey pins. Red hubs face the input end, cable sockets face back. Check the two rearward pins clear the casing.|Skyv øvre motorfester på begge grå pinner. Røde nav mot inngangene, kontakter bakover. Sjekk klaring mellom de bakre pinnene og huset.|Наденьте верхние выступы моторов на серые штифты. Ступицы у входов, разъёмы сзади. Проверьте зазор между корпусом и задними штифтами.|Schiebe die oberen Motorlaschen auf die grauen Stifte. Rote Naben bei den Eingängen, Buchsen hinten. Prüfe den Abstand der rückwärtigen Stifte zum Gehäuse.")
for s in sides:
    for x in (2,3):
        put(6558,1,x*s,-2,-12,"yXz")
    put(32523,4,2*s,-2,-12,"Zyx")
    put(32523,0,2*s,-1,-12,"Zyx")
stage((.24,1,-.45),tail,"Proposed support. Turn over. Put short ends into the two outer holes of each rear row. Add red then black 3L bars, leaving inner holes free.|Foreslått støtte. Snu. Sett kortendene i de to ytterste hullene i hver bakre rad. Tre på røde og så svarte 3L-bjelker. Hold innerste hull åpne.|Вариант опоры. Переверните. Вставьте короткие концы в два крайних отверстия каждого заднего ряда. Наденьте красные и чёрные балки 3L, оставьте внутренние отверстия свободными.|Vorgeschlagene Stütze. Wenden. Kurze Enden in die zwei äußeren Löcher jeder hinteren Reihe setzen. Erst rote, dann schwarze 3L-Balken aufsetzen. Innere Löcher frei lassen.",[0])
for s in sides:
    put(87082,71,s,0,-12,"yzx")
    put(6558,1,s,0,-13,"ZxY")
put(32523,1,0,0,-13,"yzx")
stage(rear,tail,"Push the double pins into the inner black holes. Turn both eyes towards the rear and press in the short ends of the blue pins. Bridge them with the blue beam.|Sett dobbeltpinnene i de innerste svarte hullene. Vend begge øynene bakover og sett i de korte blå endene. Sett på den blå bjelken.|Вставьте двойные штифты во внутренние отверстия чёрных балок. Разверните ушки назад, вставьте короткие синие концы. Соедините синей балкой.|Stecke die Doppelstifte in die inneren schwarzen Löcher. Richte beide Ösen nach hinten aus und setze die kurzen blauen Enden ein. Schiebe den blauen Balken auf.",[17,18,21,22])
put(92911,72,0,2,-14,"xzY")
put(99948,494,0,2,-14)
stage(below,tail,"Press the socket onto both blue pins, opening down. Seat the ball past the lip from below. Check retention and free rotation.|Trykk holderen på begge blå pinner, åpningen ned. Press kulen over kanten nedenfra. Sjekk at den sitter og ruller fritt.|Установите гнездо на оба штифта отверстием вниз. Вдавите шар снизу за край. Проверьте фиксацию и свободное вращение.|Stecke die Fassung auf beide Stifte, Öffnung nach unten. Drücke die Kugel von unten über den Rand. Prüfe Halt und freien Lauf.",[23,24,25,26,27])
for s in sides:
    put(44294,71,9*s,0,0)
stage(front,drive,"Slide each 7L axle through a red hub, flush inside. Measure 4L outside the red face.|Skyv hver 7L-aksel gjennom et rødt nav, kant i kant på innsiden. Mål 4L utenfor navet.|Вставьте оси 7L в красные ступицы заподлицо с внутренней стороной. Снаружи должно остаться 4L.|Schiebe die 7L-Achsen innen bündig durch die roten Naben. Außen bleiben je 4L frei.",[13,14])
for s in sides:
    put(56145,71,10*s,0,0,face(s))
    put(44309,0,10*s,0,0,face(s))
stage((-.5,-.6,1),drive,"Fit the narrow tyres to the rims, recesses out. Slide the wheels on, leaving axle tips exposed. Check both tyres and the ball touch. Route B/C leads behind the screen.|Sett smale dekk på felgene, fordypninger ut. Skyv hjulene på med synlige akselender. Sjekk kontakt for dekk og kule. Før B/C-kablene bak skjermen.|Наденьте узкие шины на диски выемками наружу. Установите колёса, оставив концы осей видимыми. Проверьте опору на шины и шар. Кабели B/C проложите за экраном.|Setze die schmalen Reifen auf die Felgen, Vertiefungen außen. Räder aufschieben, Achsenden sichtbar lassen. Prüfe alle drei Auflagepunkte. B/C-Kabel hinter dem Display führen.")

# Pitch the entire frame together so the nominal 43.2 mm tyres and 18 mm ball share a floor.
pitch = asin((54-22.5)/hypot(40,280)) - atan2(40,280)
c, d = cos(pitch), sin(pitch)
assert abs(40*c+280*d+22.5-54)<1e-8
for step in steps:
    step["parts"] = [(p, col, x, c*y-d*z, d*y+c*z,
                      (*m[:3], *(c*a-d*b for a,b in zip(m[3:6],m[6:])),
                       *(d*a+c*b for a,b in zip(m[3:6],m[6:]))))
                     for p,col,x,y,z,m in step["parts"]]

build(__file__, "EV3 Easy Bot v2 · 337", "FLLCasts", source, steps, cover=(.48,-.69,1))
