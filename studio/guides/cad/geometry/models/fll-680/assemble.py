"""Mantis with geared pincers. Original EV3 mechanism. +Y down, −Z forward, 20 LDU per module."""
from math import radians, cos, sin
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import basis
from fieldguide import build

source = "https://www.fllcasts.com/materials/680-mantissa-a-lego-mindstorms-ev3-mantis-robot"
steps = []
sides = (-1, 1)
front, flank, rear, under = [.42,-.35,-1], [1,-.38,-.64], [-.76,-.4,1], [.45,1,-.37]


def p(pid, colour, x, y, z, axis='xyz'):
    return pid, colour, x, y, z, basis(axis) if isinstance(axis,str) else axis


def add(eye, parts, en, nb, ru, de, detail=None, view=None):
    start = sum(len(s['parts']) for s in steps)
    ids = list(range(start, start+len(parts)))
    row = dict(eye=eye, parts=parts, text=[en, nb, ru, de],
               source="Original design by ev3-rbf contributors · inspired by FLLCasts 680")
    if detail is not None:
        row.update(focus=detail+ids, detail_eye=view or eye)
    steps.append(row)
    return ids


drive = add(front, [p(95658,15,d*80,0,0,'XyZ') for d in sides] +
    [p(2780,0,d*70,-60,z) for d in sides for z in (40,80)],
    "Point both motor sockets back. Fit two black pins to the inside of each raised rib, leaving the middle hole empty.",
    "Vend begge motorkontaktene bakover. Sett to svarte pinner på innsiden av hver ribbe. La midthullet stå åpent.",
    "Поверните разъёмы моторов назад. Установите два чёрных штифта изнутри каждого ребра. Среднее отверстие оставьте свободным.",
    "Richte die Motorbuchsen nach hinten. Setze innen an jeden Steg zwei schwarze Stifte. Lasse das mittlere Loch frei.")
rail = add([-.66,-.55,-1],[p(32525,71,d*60,-60,-20,'Yxz') for d in sides],
    "Fit one 11L rail to the inner face of each motor. Use holes 1 and 3 from the back. The long ends extend forward.",
    "Fest en 11L-bjelke på innsiden av hver motor. Bruk hull 1 og 3 bakfra. De lange endene peker frem.",
    "Установите по балке 11L с внутренней стороны каждого мотора через отверстия 1 и 3 сзади. Длинные концы смотрят вперёд.",
    "Stecke innen an jeden Motor einen 11L-Träger mit Loch 1 und 3 von hinten. Die langen Enden zeigen nach vorn.",
    drive, [.34,.45,1])
support = (-120,-60,-20)
tabs = add(under,
    [p(2780,0,d*50,-60,z) for d in sides for z in (-100,0)] +
    [p(6558,1,d*60,-60,-40) for d in sides] +
    [p(6536,71,d*40,-60,z,'yzx') for d in sides for z in support],
    "From the front put short pins in rail holes 2 and 7 and one long pin in hole 5. Fit three blocks inside each rail. Point their crosses up and one hole forward.",
    "Fra fronten setter du korte pinner i hull 2 og 7 og en lang i hull 5. Fest tre klosser på innsiden av hver bjelke. Kryssene vender opp og ett hull frem.",
    "Спереди поставьте короткие штифты в отверстия 2 и 7, длинный в отверстие 5. Наденьте по три блока изнутри. Кресты направьте вверх на шаг впереди штифтов.",
    "Setze von vorn kurze Stifte in Loch 2 und 7 und einen langen in Loch 5. Befestige innen je drei Verbinder mit den Kreuzen oben, ein Loch weiter vorn.",
    rail, [.3,-.8,-1])
ties = add(flank,
    [p(43093,1,d*40,-70,z,'yXz') for d in sides for z in support] +
    [p(40490,71,0,-80,z,'Zyx') for z in support],
    "Push blue axle ends down into the blocks. Span the rails with three 9L ties through holes 3 and 7.",
    "Skyv de blå akselendene ned i klossene. Legg tre 9L-tverrbjelker over rammen i hull 3 og 7.",
    "Вставьте синие концы осей вниз в блоки. Поставьте три поперечины 9L на отверстия 3 и 7.",
    "Drücke die blauen Achsenden nach unten in die Verbinder. Setze drei 9L-Querträger mit Loch 3 und 7 auf.",
    tabs[6:], [-.46,.7,-1])
tail = add(rear, [p(6558,1,x,-20,220,'zxy') for x in (-100,-60,60,100)] +
    [p(32525,71,0,-20,220,'yzx')] +
    [p(32526,15,d*100,60,240,'XZY' if d>0 else 'xzY') for d in sides],
    "Use the outer holes below each socket for long blue pins. Fit the rear 11L tie and two L-shaped skids. Short arms face in. Leave the plugs accessible.",
    "Sett lange blå pinner i ytterhullene under hver kontakt. Fest en 11L-bjelke og to L-formede meier bak. Vend de korte armene inn. Hold kontaktene frie.",
    "Вставьте длинные синие штифты в крайние отверстия под каждым разъёмом. Установите балку 11L и два полоза короткими плечами внутрь. Не закройте разъёмы.",
    "Setze lange blaue Stifte außen unter jede Buchse. Montiere den 11L-Heckträger und zwei L-Kufen mit den kurzen Armen nach innen. Halte die Buchsen frei.",
    drive[:2], [-.45,.56,1])
posts = add(flank,
    [p(32523,72,d*80,-80,-40,'zxy') for d in sides] +
    [p(2780,0,d*70,-100,-40) for d in sides] +
    [p(6536,71,d*60,-100,-20,'yZX') for d in sides] +
    [p(2780,0,d*80,-100,210,'zxy') for d in sides] +
    [p(6536,71,d*60,-100,220,'yxZ' if d>0 else 'yXz') for d in sides],
    "Hang 3L uprights on the exposed pins. Put a grey block inside each top hole, crosses up. Pin two more above the rear sockets, crosses facing in towards the centre.",
    "Fest loddrette 3L-bjelker på pinnene som stikker ut. Sett klosser ved øvre hull med kryssene opp. Fest to over kontaktene bak med kryssene mot midten.",
    "Наденьте стойки 3L на выступающие штифты. В верхних отверстиях изнутри закрепите блоки крестами вверх. Ещё два поставьте над задними портами, кресты ближе к середине.",
    "Setze senkrechte 3L-Träger auf die freien Stifte. Befestige die oberen Verbinder innen mit den Kreuzen nach oben. Setze zwei weitere über die Heckbuchsen mit den Kreuzen zur Mitte.",
    tabs[4:6]+drive[:2], [-.7,-.8,1])
seat = add([.56,-1,1],
    [p(43093,1,d*60,-110,z,'yXz') for d in sides for z in (-20,220)] +
    [p(32524,71,0,-120,z,'Zyx') for z in (-20,220)] +
    [p(2780,0,d*40,-130,z,'yXz') for d in sides for z in (-20,220)],
    "Set the blue axle ends down. Fit two 7L bridges across the four supports. Put black pins one hole in from each end for the EV3.",
    "Sett blå akselender ned. Monter to 7L-broer mellom de fire festene. Sett svarte pinner til EV3 i nest ytterste hull.",
    "Вставьте синие осевые концы вниз. Установите две перемычки 7L на четыре опоры. Для EV3 поставьте чёрные штифты во вторые отверстия от краёв.",
    "Setze die blauen Achsenden nach unten. Lege zwei 7L-Brücken auf die vier Stützen. Setze die schwarzen Stifte für den EV3 in die zweiten Löcher von außen.")
# The left axle keys into the motor. Index the other 16T wheel half a tooth away.
phase = radians(11.25)


def limb(d,pid,col,x,y,z,axis):
    a = 0 if d<0 else -phase
    c,s = cos(a),sin(a)
    m = basis(axis)
    r = (*(c*i+s*j for i,j in zip(m[:3],m[6:])), *m[3:6],
         *(-s*i+c*j for i,j in zip(m[:3],m[6:])))
    return p(pid,col,20*d+c*x+s*z,y,-120-s*x+c*z,r)


hubs = add([.63,-.55,-1],
    [limb(d,3706 if d<0 else 32073,0 if d<0 else 71,0,-90 if d<0 else -80,0,'yXz') for d in sides] +
    [limb(d,94925,72,0,-100,0,'xZy') for d in sides] +
    [limb(1,3713,71,0,-120,0,'xZy')],
    "Facing the front crossbar with the rear motor sockets away from you, put the 6L axle on your left and the 5L axle on your right. Use holes 4 and 6 in the front tie. Mesh the 16-tooth gears above it. Bush the short axle on top.",
    "Stå ved fremre tverrbjelke med motorkontaktene vendt fra deg. Sett 6L-akselen til venstre og 5L-akselen til høyre i hull 4 og 6 på fremste bjelke. La 16-tannshjulene gripe i hverandre over bjelken. Sett en hylse øverst på den korte akselen.",
    "Встаньте у передней перекладины, разъёмы моторов от вас. Установите ось 6L слева, ось 5L справа в отверстия 4 и 6 передней поперечины. Введите в зацепление шестерни на 16 зубьев сверху. Закрепите короткую ось втулкой.",
    "Blicke von vorne auf den ersten Querträger. Die Motorbuchsen zeigen von dir weg. Setze links die 6L-Achse und rechts die 5L-Achse in Loch 4 und 6 des vorderen Querträgers. Verzahne oben die 16-Zahn-Räder. Sichere die kurze Achse oben mit einer Buchse.",
    ties[6:7],[-.4,.55,-1])
arms = add(under,
    [limb(d,32271,15,0,-60,0,'xYZ' if d>0 else 'XyZ') for d in sides] +
    [limb(d,3713,71,0,-40,0,'xZy') for d in sides] +
    [limb(d,2780,0,0,-50,z,'yXz') for d in sides for z in (-80,-100)] +
    [limb(d,32525,15,0,-40,-180,'xyz') for d in sides],
    "Point both bent ends out. Lock the roots under the tie with bushes. Pin white 11L extensions below the fifth and sixth holes from each axle. One arm opens slightly to set the gear phase.",
    "Vend begge knekkene ut. Lås armene under bjelken med hylser. Fest hvite 11L-forlengelser under hull 5 og 6 fra hver aksel. Den ene armen peker litt utover for å passe tannhjulene.",
    "Разверните изгибы наружу. Зафиксируйте основания втулками снизу. Установите белые удлинители 11L под пятым и шестым отверстиями от каждой оси. Одна рука немного отведена для зацепления шестерён.",
    "Richte beide Knicke nach außen. Sichere die Ansätze unter dem Querträger mit Buchsen. Setze weiße 11L-Verlängerungen unter Loch 5 und 6 ab jeder Achse. Ein Arm öffnet sich für die Zahnstellung etwas weiter.",
    hubs+ties[6:7],[.3,.94,-1])
add(front,
    [limb(d,32073,71,0,-20,z,'yXz') for d in sides for z in (-280,-240)] +
    [limb(d,3713,0,0,y,z,'xZy') for d in sides for z in (-280,-240) for y in (-60,-20)],
    "Place two 5L feelers through holes 1 and 3 from each tip. Put a bush on each face of the beam. Leave two modules below each lower bush.",
    "Sett to 5L-følere i hull 1 og 3 fra hver tupp. Sett en hylse på hver side av bjelken. La to moduler stå ut under hver nedre hylse.",
    "Вставьте по два щупа 5L в отверстия 1 и 3 от кончиков. Установите втулки с обеих сторон балки. Оставьте два шага под каждой нижней втулкой.",
    "Setze je zwei 5L-Fühler in Loch 1 und 3 ab der Spitze. Sichere sie mit Buchsen beiderseits des Trägers. Lasse unter der unteren Buchse zwei Module frei.")
anchors = add([-.85,-.47,-1],
    [p(43093,1,x,-90,-60,'Yxz') for x in (-80,0)] +
    [p(6536,71,x,-100,-60,'yZX') for x in (-80,0)] +
    [p(2780,0,x,-100,-80) for x in (-70,10)],
    "Off the chassis, make two mounting blocks. Fit a blue axle end in each cross from below. Aim the round holes forward. Both black pins point towards the 5L side.",
    "Lag to fester løst. Sett en blå akselende i hvert krysshull nedenfra. Vend de runde hullene frem. Begge svarte pinner peker mot 5L-siden.",
    "Отдельно соберите две опоры. Вставьте синие полуоси снизу в крестовые отверстия. Круглые отверстия направьте вперёд. Оба чёрных штифта направьте к оси 5L.",
    "Baue zwei lose Halter. Stecke die blauen Achsenden von unten in die Kreuze. Die runden Löcher zeigen nach vorne. Beide schwarzen Stifte zeigen zur 5L-Seite.",
    [],[.54,-.38,1])
neck = add(flank,
    [p(99455,15,-20,-130,-120,'xzY')] +
    [p(2780,0,x,y,-80) for x in (-50,10) for y in (-160,-200)] +
    [p(32278,15,x,-240,-80,'zxy') for x in (-60,20)],
    "Connect the motor cable. Set the black side pins at holes 4 and 6 from the bottom of each 15L. Keep both rails separate from the motor. Leave the two blocks loose and the mast off the chassis.",
    "Koble til motorledningen. Rett inn de svarte sidepinnene ved hull 4 og 6 nedenfra på hver 15L. Hold begge skinnene adskilt fra motoren. La blokkene ligge løst og masten stå av understellet.",
    "Подключите кабель мотора. Совместите боковые чёрные штифты с отверстиями 4 и 6 снизу на каждой балке 15L. Пока не крепите балки к мотору, блоки к балкам или мачту к раме.",
    "Schließe das Motorkabel an. Richte die schwarzen Seitenstifte an Loch 4 und 6 von unten jeder 15L-Schiene aus. Halte die Schienen vom Motor getrennt. Lass die Blöcke lose und den Mast vom Fahrgestell getrennt.",
    anchors+hubs+ties[7:8],[-.6,-.28,-1])
add(front,
    [p(95652,15,-20,-360,-80)] +
    [p(32140,4,x,-300,-80,'ZxY') for x in (-40,0)] +
    [p(6558,1,-20,-360,-100),p(3706,0,-20,-360,-80)] +
    [p(2780,0,x,-320,-80) for x in (-50,10)] +
    [p("4265c",14,x,-360,-80,'Zyx') for x in (-75,35)],
    "Pin both red tips to the front sensor hole in blue. Fit black pins facing out. Seat each rail on the sensor pin at hole 4 from the top and the motor pins together. Fit the 6L axle at hole 2 from the top and cap both ends. Fit the blocks at the bottom. Lower the mast onto the shaft and holes 1 and 5 of the second tie from the 6L side.",
    "Fest begge røde spisser i fremre sensorhull med blå pinne. Sett svarte pinner utover. Press hver skinne på sensorpinnen i hull 4 ovenfra og motorpinnene samtidig. Sett 6L-akselen i hull 2 ovenfra og lås endene. Fest blokkene nederst. Senk masten på akselen og i hull 1 og 5 på andre tverrbjelke fra 6L-siden.",
    "Соедините красные уголки через переднее отверстие датчика синим штифтом. Вставьте чёрные штифты наружу. Наденьте каждую балку сразу на штифт датчика отверстием 4 сверху и на штифты мотора. Вставьте ось 6L во вторые сверху отверстия и закрепите концы. Добавьте нижние блоки. Опустите мачту на вал и в отверстия 1 и 5 второй поперечины со стороны оси 6L.",
    "Verbinde beide roten Spitzen mit dem blauen Stift im vorderen Sensorloch. Setze die schwarzen Stifte nach außen. Drücke jede Schiene zugleich auf den Sensorstift in Loch 4 von oben und die Motorstifte. Sichere die 6L-Achse in Loch 2 von oben beidseitig. Setze die Blöcke unten an. Senke den Mast auf die Welle und in Loch 1 und 5 des zweiten Querträgers von der 6L-Seite.",
    neck[-2:],[-.7,.4,-1])
add([.93,.25,-1],
    [p(44294,71,120*d,0,0) for d in sides] +
    [p(pid,col,150*d,0,0,'Zyx' if d>0 else 'zyX') for d in sides for pid,col in ((56908,71),(41897,0))],
    "Slide in two 7L wheel shafts. Fit the tyres and rims with four modules of each axle outboard of its hub. Compare tyre height with both rear skids.",
    "Sett inn to 7L-hjulaksler. Monter dekk og felger med fire moduler av akselen utenfor navet. Sammenlign dekkhøyden med begge meiene bak.",
    "Установите две оси 7L. Оставьте по четыре шага снаружи ступиц и наденьте обода с шинами. Сравните высоту шин и задних полозьев.",
    "Schiebe zwei 7L-Radachsen ein. Montiere Reifen und Felgen mit je vier Modulen Achse außerhalb der Nabe. Vergleiche die Reifenhöhe mit beiden Heckkufen.")
add(rear,[p(95646,15,0,-220,100)],
    "Lower the EV3 with the motor ports to the rear. Route both drive leads to B and C, the pincers to A and the sensor to 4. Keep leads outside the gears. Motion and grip remain untested.",
    "Senk EV3 med motorportene bak. Før drivkablene til B og C, klørne til A og sensoren til 4. Hold kablene unna tannhjulene. Bevegelse og grep er uprøvd.",
    "Опустите EV3 моторными портами назад. Подведите приводы к B и C, клешни к A, датчик ко входу 4. Уберите провода от шестерён. Движение и захват не испытаны.",
    "Setze den EV3 mit den Motorbuchsen hinten auf. Führe die Antriebe zu B und C, die Greifer zu A und den Sensor zu 4. Halte Kabel von den Zahnrädern fern. Bewegung und Griff sind ungetestet.",
    seat,[-.6,.8,.35])
build(__file__, "Mantis with geared pincers", "ev3-rbf contributors", source, steps,
      cover=[.87,-.46,-1], front=[.16,-.24,-1], back=rear, underside=under)
