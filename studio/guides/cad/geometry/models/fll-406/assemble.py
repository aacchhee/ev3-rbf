"""Independent static proposal for FLLCasts 406. Grid pitch = 20 LDraw units."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import basis, tilt
from fieldguide import build

source = "https://www.fllcasts.com/materials/406-drag-car-lego-mindstorms-ev3-car"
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
                  source=f"[FLLCasts · 406]({source}) · independent variant · {name}")
    if detail:
        selected = sum((groups[key] for key in detail.split(",")), [])
        record.update(focus=selected+groups[name], detail_eye=view or (-eye[0], eye[1], eye[2]))
    steps.append(record)
    loose.clear()


def out(s):
    return "xyz" if s > 0 else "XyZ"


def hub(s):
    return "Zyx" if s > 0 else "zyX"


# The output lies at the origin. Positive Z points to the small wheels.
put(95658, 15, 0, 0, 0, "XyZ")
put(44294, 71, 0, 0, 0)
step("motor", rear,
     "Centre a 7L axle through the red hub. Leave 2L on each side. The cable socket points towards the nose.|"
     "Sentrer en 7L-aksel i det røde navet. La 2L stikke ut på hver side. Kabelkontakten peker fremover.|"
     "Выставьте ось 7L по центру красной ступицы. С обеих сторон должно выступать по 2L. Гнездо кабеля направлено вперёд.|"
     "Schiebe eine 7L-Achse mittig durch die rote Nabe. Auf jeder Seite bleiben 2L frei. Die Kabelbuchse zeigt nach vorn.")

put(32269, 0, 2, 0, 0, hub(1))
put(3713, 71, -2, 0, 0, hub(-1))
step("driver", (1, -.33, -.67),
     "Fit the 20-tooth gear on the near end and a grey bush opposite it. Leave the last module clear for each bearing.|"
     "Sett tannhjulet med 20 tenner på nærmeste ende og en grå bøssing på den andre. La 1L stå igjen til hvert lager.|"
     "На ближний конец наденьте шестерню с 20 зубьями, на дальний — серую втулку. Оставьте по 1L для опор.|"
     "Stecke das Rad mit 20 Zähnen auf das nahe Ende und gegenüber eine graue Buchse. Lasse für jedes Lager 1L frei.",
     "motor")

# Rotate the entire second axle half a 12-tooth pitch to mesh the two gears.
put(3708, 0, 0, 0, -2, tilt("xyz", 15))
put(32270, 0, 2, 0, -2, tilt(hub(1), 15))
put(3713, 71, -2, 0, -2, tilt(hub(-1), 15))
step("rear shaft", (.64, -1, -.36),
     "On a separate 12L axle, place the 12-tooth gear and bush opposite the first pair. Set the shafts two holes apart. Mesh a tooth with a gap.|"
     "Sett tannhjulet med 12 tenner og bøssingen på en egen 12L-aksel, rett overfor det første paret. Hold to hullavstander mellom akslene. Legg en tann i et mellomrom.|"
     "На отдельной оси 12L установите шестерню с 12 зубьями и втулку напротив первой пары. Между осями два шага. Совместите зуб с впадиной.|"
     "Setze das Rad mit 12 Zähnen und die Buchse auf eine eigene 12L-Achse, gegenüber dem ersten Paar. Halte zwei Lochabstände ein. Lege einen Zahn in eine Lücke.",
     "motor,driver", (1, -.1, -.28))

for s in sides:
    for z in (7, 9):
        put(6558, 1, s*2, 0, z, out(s))
    put(32523, 0, s*2, 0, 8, along)
step("motor tabs", under,
     "Turn the motor over. Put the short blue ends into the two outer holes on each foot. Slide a black 3L beam onto each pair.|"
     "Snu motoren. Sett de korte blå endene i de to ytterste hullene på hver fot. Tre en svart 3L-bjelke på hvert par.|"
     "Переверните мотор. Вставьте короткие синие концы в крайние отверстия каждой лапки. На каждую пару наденьте чёрную балку 3L.|"
     "Drehe den Motor um. Stecke die kurzen blauen Enden in die äußeren Löcher jedes Fußes. Schiebe je einen schwarzen 3L-Balken auf die Stifte.",
     "motor", (-.95, .8, .31))

for s in sides:
    put(32278, 15, s*3, 0, 4, along)
step("bearings", (1, .42, -.59),
     "Count from the rear of each white 15L rail. Guide the long axle through hole 2, the motor axle through 4 and the blue ends through 11 and 13.|"
     "Tell bakfra på hver hvite 15L-bjelke. Før den lange akselen gjennom hull 2, motorakselen gjennom 4 og de blå endene gjennom 11 og 13.|"
     "Считайте сзади на каждой белой балке 15L. Длинная ось проходит через отверстие 2, ось мотора через 4, синие концы через 11 и 13.|"
     "Zähle an den weißen 15L-Trägern von hinten. Führe die lange Achse durch Loch 2, die Motorachse durch 4 und die blauen Enden durch 11 und 13.",
     "motor,driver,rear shaft,motor tabs", (-1, .42, -.65))

for s in sides:
    for z in (10, 11):
        put(2780, 0, s*3.5, 0, z)
    put(32316, 71, s*4, 0, 11, along)
    for z in (12, 13):
        put(2780, 0, s*3.5, 0, z)
    put(32316, 71, s*3, 0, 14, along)
step("cable gap", (.86, .43, .31),
     "Join holes 2 and 3 of an outer 5L beam to the last two white holes. Use holes 4 and 5 to attach a second 5L beam inside. Keep the motor socket accessible.|"
     "Fest hull 2 og 3 i en ytre 5L-bjelke til de to siste hvite hullene. Bruk hull 4 og 5 til en ny 5L-bjelke innenfor. La motorkontakten være tilgjengelig.|"
     "Соедините отверстия 2 и 3 наружной балки 5L с двумя последними белыми отверстиями. К отверстиям 4 и 5 присоедините вторую балку 5L изнутри. Оставьте доступ к разъёму мотора.|"
     "Verbinde Loch 2 und 3 eines äußeren 5L-Balkens mit den letzten beiden weißen Löchern. Setze innen an Loch 4 und 5 einen weiteren 5L-Balken. Halte die Motorbuchse frei.",
     "bearings")

for s in sides:
    for z in (15, 16):
        put(2780, 0, s*3.5, 0, z)
    put(32278, 15, s*4, 0, 21, along)
step("extensions", under,
     "Join holes 2 and 3 of each new white 15L rail to the last two holes of the inner grey beam. Keep the new rails outside.|"
     "Fest hull 2 og 3 i hver ny hvit 15L-bjelke i de to siste hullene på den indre grå bjelken. De nye bjelkene skal stå ytterst.|"
     "Соедините отверстия 2 и 3 каждой новой белой балки 15L с двумя последними отверстиями внутренней серой балки. Новые балки снаружи.|"
     "Verbinde Loch 2 und 3 der neuen weißen 15L-Träger mit den letzten beiden Löchern der inneren grauen Balken. Die neuen Träger liegen außen.",
     "cable gap")

put(64179, 71, 0, 0, 22, "Zyx")
for s in sides:
    for z in (21, 23):
        put(2780, 0, 3.5*s, 0, z)
step("cross brace", front,
     "Lay the 5 × 7 frame across the gap. Pin through holes 8 and 10 from the rear of each extension. Check that both rails stay parallel.|"
     "Legg 5 × 7-rammen på tvers. Fest den i hull 8 og 10 bakfra i begge forlengelsene. Sjekk at bjelkene er parallelle.|"
     "Уложите раму 5 × 7 поперёк. Закрепите её через отверстия 8 и 10 сзади на обоих удлинителях. Проверьте параллельность балок.|"
     "Lege den Rahmen 5 × 7 quer in die Lücke. Befestige ihn in Loch 8 und 10 beider Verlängerungen, von hinten gezählt. Beide Träger sollen parallel bleiben.",
     "extensions", (-.75, -1, .45))

put(95646, 15, 0, -6, 23, "XyZ")
for s in sides:
    for z in (19, 27):
        for y in (-6, -4):
            put(2780, 0, s*4.5, y, z)
step("controller pins", side,
     "Prepare the EV3 separately, screen up and motor ports towards the large wheels. Insert black pins in the top and bottom of each vertical row.|"
     "Klargjør EV3-klossen for seg, med skjermen opp og motorportene mot de store hjulene. Sett svarte pinner øverst og nederst i hver loddrette rad.|"
     "Подготовьте блок EV3 отдельно. Экран сверху, порты моторов обращены к большим колёсам. Вставьте чёрные штифты сверху и снизу в каждом вертикальном ряду.|"
     "Bereite den EV3 separat vor. Das Display zeigt nach oben, die Motoranschlüsse zu den großen Rädern. Stecke schwarze Stifte oben und unten in jede senkrechte Reihe.",
     "cross brace", (-1, -.23, -.4))

for s in sides:
    for z in (19, 27):
        put(32524, 71, s*5, -3, z, vertical)
    put(2780, 0, s*4.5, 0, 19)
step("uprights", (-1, -.32, .27),
     "Press holes 1 and 3 of four 7L uprights over the pins. Join the two rear feet to hole 6 of the extensions. Keep front feet free.|"
     "Trykk hull 1 og 3 på fire stående 7L-bjelker inn på pinnene. Fest de to bakre føttene i hull 6 på forlengelsene. La fremre føtter stå åpne.|"
     "Наденьте четыре стойки 7L на штифты отверстиями 1 и 3. Задние стойки закрепите в отверстиях 6 удлинителей. Передние пока не фиксируйте.|"
     "Drücke Loch 1 und 3 der vier 7L-Stützen auf die Stifte. Verbinde die hinteren Füße mit Loch 6 der Verlängerungen. Die vorderen Füße bleiben frei.",
     "controller pins,extensions", side)

for s in sides:
    put(32526, 15, 5*s, 0, 28, "yXz")
    for z in (27, 28):
        put(6558, 1, 5*s, 0, z, out(s))
step("front arms", under,
     "Place one white angle outside each tip, short arm pointing down. Push two long blue pins outwards through the last foot and the angle.|"
     "Sett en hvit vinkel ytterst på hver spiss med kortarmen ned. Skyv to lange blå pinner utover gjennom den siste foten og vinkelen.|"
     "Установите снаружи по белому уголку коротким плечом вниз. Изнутри вставьте два длинных синих штифта через стойку и уголок.|"
     "Lege außen an jede Spitze einen weißen Winkel, kurzer Schenkel nach unten. Schiebe zwei lange blaue Stifte durch den vorderen Fuß und den Winkel nach außen.",
     "extensions,uprights")

for s in sides:
    put(32523, 4, 6*s, 0, 27, along)
    put(3749, 19, 5.5*s, 2, 32, out(s))
step("front journals", (.9, .16, 1),
     "Lock each blue pair with holes 2 and 3 of a red beam. Insert the round tan ends into the lowest holes. The cross ends face out.|"
     "Lås hvert blått pinnepar med hull 2 og 3 i en rød bjelke. Sett de runde beige endene i de nederste hullene med kryssene ut.|"
     "Зафиксируйте каждую пару отверстиями 2 и 3 красной балки. Вставьте круглые бежевые концы в нижние отверстия крестовиной наружу.|"
     "Sichere jedes blaue Paar mit Loch 2 und 3 eines roten Balkens. Setze die runden beigen Enden in die untersten Löcher. Die Kreuzenden zeigen nach außen.",
     "front arms")

for s in sides:
    put("4185b", 72, 5.75*s, 2, 32, hub(s))
    put("32123b", 14, 6.25*s, 2, 32, hub(s))
step("front rollers", front,
     "Fit the narrow pulleys without tyres. Keep them on the tan ends with yellow half bushes. Each pulley must turn independently.|"
     "Sett på de smale trinsene uten dekk. Lås dem på de beige endene med gule halvbøssinger. Hver trinse skal kunne rulle fritt.|"
     "Наденьте узкие шкивы без шин. Закрепите их жёлтыми полувтулками. Каждый шкив должен вращаться независимо.|"
     "Setze die schmalen Rollen ohne Reifen auf. Sichere sie mit gelben Halbbuchsen. Jede Rolle soll sich unabhängig drehen.",
     "front arms,front journals")

for s in sides:
    put(56908, 71, 5.35*s, 0, -2, tilt(hub(s), 15))
    put(41897, 0, 5.35*s, 0, -2, tilt(hub(s), 15))
step("drive wheels", rear,
     "Fit the wide tyres to the two rims. Slide the rims onto the rear axle, deep side out. Leave a gap at each rail. Route the lead above the gears.|"
     "Legg brede dekk på begge felgene. Skyv felgene på bakakselen med fordypningen ut. La det være litt klaring ved hver bjelke. Før kabelen over tannhjulene.|"
     "Установите широкие шины. Наденьте диски на заднюю ось выемкой наружу. Оставьте зазор у балок. Проведите кабель над шестернями.|"
     "Ziehe die breiten Reifen auf die Felgen. Schiebe die Felgen mit der Vertiefung nach außen auf die Hinterachse. Lasse Spiel neben den Trägern. Führe das Kabel über den Zahnrädern.",
     "driver,rear shaft,bearings", (.95, -.48, -.56))


build(__file__, "Drag car · 406 · Long-frame variant", "ev3-rbf contributors, inspired by FLLCasts material 406", source, steps, cover=(-1.2,-.83,.82))
