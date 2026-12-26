"""Independent reconstruction from LEGO Education's Color Sorter, in stud units."""
from math import cos, sin, pi, dist
from guide import Guide, V, X, Y, Z, B, G, D, W, R, U, H, T, sides

# In 57518 the two mounting bores are 17 LDU along the link, 20
# either side of centre. Their rims sit 14 LDU outside the pitch line.
# The 55615 corner centre is another half stud above those rims.
pitch = 1.5
radius = pitch/(2*sin(pi/10))
# Ten teeth give a 36 degree pitch. A keyed 45 degree drive
# advances the nearest hinge by 9 degrees from top dead centre.
entry = pi/20
advance = radius*sin(entry)
height = radius*cos(entry)
shift = V(17/20-advance,2-height-14/20-.5,-2)


class Sorter(Guide):
    def part(self, pid, colour, at, x=X, y=Y):
        if 2 <= self.n <= 4:
            # Stand the console five pitches behind the rear bridge.
            # The lower tray tabs then clear both diagonal supports.
            at = V(*at) - 4*Z
        elif self.n >= 17 and pid != 57518:
            at = V(*at) + shift
        super().part(pid, colour, at, x, y)


book = Sorter(__file__, "Color Sorter", "https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc07cd1e69ab4c867/5f8801f31e95ad78fa1e8bac/ev3-model-core-set-color-sorter.pdf?locale=en-us")
chapter, step, part, beam = book.chapter, book.step, book.part, book.beam
face, rod, axle = book.face, book.rod, book.axle
right = (0.8, -0.6, 1)
back = (-0.6, -0.6, -1)
under = (0.5, 0.9, 1)

chapter("Samples and console|Prøver og konsoll|Образцы и пульт|Farbproben und Konsole")
step("3", "Make two samples of each colour. Join matching three-hole beams at both ends and set them aside.|Lag to prøver av hver farge. Koble like trehullsbjelker i begge ender og legg dem til side.|Соберите по два образца каждого цвета. Соедините одинаковые балки с тремя отверстиями по краям и отложите их.|Baue zwei Proben je Farbe. Verbinde gleichfarbige Dreierbalken an beiden Enden und lege sie beiseite.")
for i, colour in enumerate((U, 2, R, H)):
    for z in (10, 14):
        x = (i-1.5)*4
        for s in sides:
            beam(3, (x,5,z+s*.5), X, Z, colour)
            rod(2780, B, (x+s,5,z))

console = step("4-7", "Insert two black pins upright in the long frame. Fit the white elbows on the sides with the red stops outside. Stand the small frame on the pins.|Sett to svarte pinner loddrett i den lange rammen. Fest de hvite vinkelbjelkene med røde stoppere ut. Sett den lille rammen på pinnene.|Вставьте два чёрных штифта вертикально в длинную рамку. Установите белые угольники красными упорами наружу. Поставьте малую рамку на штифты.|Setze zwei schwarze Stifte senkrecht in den langen Rahmen. Befestige die weißen Winkel mit den roten Anschlägen außen. Stecke den kleinen Rahmen auf die Stifte.", 2, right)
part(64178,G,(0,5,-8))
for s in sides:
    rod(2780,B,(2*s,4.5,-5),Y)
    face(32348,W,(3*s,5,-10),-Z,-X)
    rod(32054,R,(3*s,5,-13),-s*X)
    for x,z in ((2.5,-10),(4.5,-13)):
        rod(43093,U,(x*s,5,z),-s*X if x==4.5 else s*X)
face(64179,G,(0,2,-5),X,Z)

step("8-12", "Fit the battery. Insert the grey and long blue side pins. Plug 35 cm into 1 and 25 cm into 3. Tilt the EV3 forward between two upright 11-hole beams. The tilt is estimated. Check both pins enter the same side holes on the EV3.|Sett inn batteriet. Fest grå og lang blå sidepinne. Koble 35 cm til 1 og 25 cm til 3. Vipp EV3 frem mellom to stående bjelker med 11 hull. Helningen er anslått. Kontroller at pinnene går inn i tilsvarende hull på hver side av EV3.|Установите аккумулятор, серый и длинный синий штифты. Подключите кабели 35 см к 1 и 25 см к 3. Наклоните EV3 вперёд между двумя стойками на 11 отверстий. Наклон приблизительный. Проверьте, что штифты попали в одинаковые отверстия по бокам EV3.|Setze Akku, grauen und langen blauen Stift ein. Schließe 35 cm an 1 und 25 cm an 3 an. Neige den EV3 zwischen zwei senkrechten Elferbalken nach vorn. Die Neigung ist geschätzt. Prüfe, dass die Stifte beidseits in gleich hoch liegende Löcher des EV3 greifen.",console,right)
slope = .6*Y+.8*Z
part("95646c01",W,V(0,-5,-13)+2*slope,-X,.8*Y-.6*Z)
rod(3673,G,(-4.5,-5,-13),X)
rod(6558,U,(5,-5,-13),X)
for s in sides:
    beam(11,(s*5,0,-13),Y,X)

step("13-16", "Brace both sides with bent beams, black spacers and 3L axles. Pin the colour sensor to the right upright. In this build the body sits behind the post with the lens up. Plug it into 3. Hold each sample above the lens before loading.|Avstiv sidene med vinkelbjelker, svarte avstandsstykker og 3L-akslinger. Fest fargesensoren på høyre stolpe. Her sitter huset bak stolpen med linsen opp. Koble til port 3. Hold hver prøve over linsen før du legger den i rennen.|Укрепите боковины изогнутыми балками, чёрными проставками и осями 3L. Закрепите датчик цвета на правой стойке. В нашей версии корпус находится за стойкой, линза сверху. Подключите порт 3. Поднесите образец к линзе перед загрузкой.|Verstrebe beide Seiten mit Winkelbalken, schwarzen Abstandhaltern und 3L-Achsen. Stecke den Farbsensor rechts auf. Bei uns sitzt das Gehäuse hinter der Stütze mit der Linse nach oben. Verbinde ihn mit Port 3. Halte jede Probe vor dem Einlegen über die Linse.",console,right)
for s in sides:
    face(32271,G,(s*5,-2.6,-9.8),slope,-X)
    beam(3,(s*4,2,-5),Y,X,B)
    rod(6558,U,(s*4,1,-5),-s*X)
    axle(3,(s*4,3,-5),X)
    for k,pid,c in ((0,43093,U),(1,3673,G)):
        part(pid,c,(s*4.5,-2.6+.6*k,-9.8+.8*k),s*X,slope)
rod(3673,G,(5.5,-3,-13),X)
part(95650,G,(6,-4,-13),-X,Z)

chapter("Drive end|Drivside|Привод|Antriebsseite")
def rail(s,t):
    """Handed halves. The 13L rails and guide blocks share the same drilling pattern."""
    beam(13,(11*s,0,2*t))
    for n in (5,7):
        rod(2780,B,(s*n,0,2.5*t))
    for n in (10,12):
        rod(3749,T,(s*n,0,2.5*t),t*Z)
    part(32184,B,(s*11,0,t*3),Z,X)


def foot(s,t):
    face(32526,W,(s*17,4,t*3),-Y,-s*Z)
    rod(6558,U,(s*17,0,t*3),t*Z)
    rod(2780,B,(s*17,4,t*3.5))


# The drive roller takes the 45 degree phase offset of the knob pair.
drive_key = 2**-.5*(X+Y)


def rollers(s):
    for x in (15,6):
        key = drive_key
        if x==15:
            part(55013,D,(s*x,0,-.4),Z,key)
        else:
            part(44294,G,(s*x,0,0),Z,key)
        face("3648b",D,(s*x,0,1),Z,key)
        face(57519,B,(s*x,0,0),Z,key)
        face(4019,G,(s*x,0,-1),Z,key)


def tie(s):
    beam(7,(s*11,1,0),Z,Y)
    for t in sides:
        rod(2780,B,(s*11,.5,3*t),Y)


drive = step("17-19", "Set pins in holes 1 and 3 of a 13-hole rail, counting from the middle of the conveyor. Add the black cross block on two tan axle pins and fit the white end leg.|Sett pinner i hull 1 og 3 på en bjelke med 13 hull, regnet fra midten av båndet. Fest den svarte krysskoblingen med to beige akselpinner og sett på det hvite endebeinet.|От центра конвейера отсчитайте отверстия 1 и 3 балки на 13 отверстий и вставьте штифты. Прикрепите чёрный блок двумя бежевыми полуосями и установите белую ножку.|Stecke vom Bandzentrum aus Stifte in Loch 1 und 3 des Dreizehnerbalkens. Befestige den schwarzen Querverbinder mit zwei beigen Achsstiften und das weiße Endbein.",5,right)
rail(-1,1)
foot(-1,1)
step("20-23", "Use the 8L stop axle at the outer roller and 7L inside. Keep the sprocket teeth in step. Fit the 24-tooth gear, sprocket and 16-tooth gear in that order on each axle.|Bruk 8L-akslingen med stopp ytterst og 7L innerst. Rett inn tennene på beltehjulene. Tre på tannhjul med 24 tenner, beltehjul og tannhjul med 16 tenner i denne rekkefølgen.|Снаружи поставьте ось 8L с упором, внутри ось 7L. Совместите зубцы ведущих колёс. На каждую наденьте шестерню на 24 зуба, ведущее колесо и шестерню на 16 зубьев.|Verwende außen die 8L-Achse mit Anschlag, innen die 7L-Achse. Richte die Zähne der Kettenräder gleich aus. Schiebe jeweils das 24er-Zahnrad, das Kettenrad und das 16er-Zahnrad auf.",drive,back)
rollers(-1)
step("24-27", "Close the rollers with a second rail and its cross block. Pin a seven-hole tie underneath and add the rear L-shaped leg.|Lukk rullene med den andre skinnen og krysskoblingen. Fest en tverrbjelke med sju hull under og sett på det bakre L-beinet.|Закройте ролики второй рейкой с блоком. Закрепите снизу поперечину на семь отверстий и добавьте заднюю Г-образную ножку.|Schließe die Rollen mit der zweiten Schiene und ihrem Querverbinder ein. Stecke einen Siebenerbalken darunter und montiere das hintere L-Bein.",drive,back)
rail(-1,-1)
tie(-1)
foot(-1,-1)
step("28-31", "Pin a long white upright to the rear leg. Stack two cross blocks on the 4L stop axles. Feed the 9L shaft across them. Mesh its knob wheel with the one on the 5L axle and red sleeve. Turn the 5L axle and outer roller together by 45°. Check that each knob sits between two knobs of the other wheel.|Fest en lang hvit stolpe til bakbeinet. Stable to krysskoblinger på 4L-akslingene med stopp. Før 9L-akslingen gjennom dem. La knasthjulet gripe inn i hjulet på 5L-akslingen med rød hylse. Drei 5L-akslingen og den ytre rullen sammen 45°. Sjekk at hver knast ligger mellom to knaster på det andre hjulet.|Прикрепите длинную белую стойку к задней ножке. Наденьте два блока на оси 4L с упором. Вставьте ось 9L поперёк. Сцепите её кулачковое колесо с колесом оси 5L с красной муфтой. Поверните ось 5L и крайний ролик вместе на 45°. Убедитесь, что выступ каждого колеса входит между двумя выступами другого.|Stecke die lange weiße Stütze an das hintere Bein. Staple zwei Querverbinder auf die 4L-Achsen mit Anschlag. Führe die 9L-Achse quer hindurch. Verzahne ihr Nockenrad mit dem Rad der 5L-Achse mit roter Hülse. Drehe die 5L-Achse mit der äußeren Rolle um 45°. Prüfe, dass jeder Zapfen zwischen zwei Zapfen des anderen Rads sitzt.",drive,back)
face(32009,W,(-17,-3,-4),-Y,-Z)
for y in (-1,1):
    rod(87083,D,(-17,y,-5.5),Z)
for z in (-5,-6):
    part(32184,B,(-17,0,z),Z,Y)
rod(2780,B,(-19,-3,-3.5))
# Keep the whole input axle stack in phase. The drive motor turns about X.
input_up = Y
part(60485,G,(-20,0,-6),X,input_up)
face(32072,B,(-16,0,-6),X,input_up)
part(32073,G,(-15,0,-7),Z,drive_key)
face(59443,R,(-15,0,-4.5),Z,drive_key)
for z in (-5.75,-6.25):
    face("32123a",H,(-15,0,z),Z,drive_key)
face(32072,B,(-15,0,-7),Z,drive_key)
step("32-35", "Lock the rear T-beam with two red pins and a bush. Add the four-pin block and white elbow. Join the two bent black beams to carry the motor.|Lås den bakre T-bjelken med to røde pinner og en bøssing. Sett på blokken med fire pinner og den hvite vinkelen. Koble de to svarte vinkelbjelkene til motorfestet.|Зафиксируйте заднюю Т-балку двумя красными штифтами и втулкой. Добавьте блок с четырьмя штифтами и белый угольник. Соедините две чёрные изогнутые балки опоры мотора.|Sichere den hinteren T-Balken mit zwei roten Stiften und einer Buchse. Setze Vierstiftblock und weißen Winkel ein. Verbinde die beiden schwarzen Winkelbalken zur Motorstütze.",drive,back)
for y in (-1,1):
    rod(32054,R,(-17,y,-8),-Z)
face(60484,B,(-15,0,-8),-X,Z)
face(6590,G,(-15,0,-9),Z,drive_key)
part(48989,G,(-17,0,-9),Z,Y)
face(32348,W,(-16,2,-9),-Y,-X)
for x in (-18,-19):
    face(6629,B,(x,0,-5),-Z,X)
rod(43093,U,(-18.5,0,-5),X)
rod(2780,B,(-18.5,0,-7),X)
rod(6558,U,(-18,0,-9),-X)
step("36-37", "Slide the red hub onto the long shaft, then fit the two large black gears side by side at the exposed end. The support angle is approximate. Check the shaft enters the hub without bending the frame.|Skyv det røde navet på den lange akslingen. Sett de to store svarte tannhjulene ved siden av hverandre på enden. Støttevinkelen er anslått. Sjekk at akslingen går inn i navet uten at rammen bøyer seg.|Наденьте красную ступицу на длинную ось. На свободный конец рядом друг с другом установите две большие чёрные шестерни. Угол опоры приблизительный. Ось должна входить в ступицу без изгиба рамы.|Schiebe die rote Nabe auf die lange Achse. Setze die beiden großen schwarzen Zahnräder nebeneinander auf das freie Ende. Der Stützwinkel ist geschätzt. Prüfe, dass die Achse in die Nabe passt, ohne den Rahmen zu verbiegen.",drive,back)
part(95658,W,(-21,0,-6),X,-Y)
for x in (-23,-24):
    face(32498,B,(x,0,-6),X,input_up)
step("38-40", "Slide the touch sensor onto the 10L cross axle with its button toward the belt. Add the front white upright, tooth and grey L-brace. Leave the cable socket accessible. The pivot angle is estimated. Check that the button can move without rubbing the rail.|Skyv trykksensoren på 10L-akslingen med knappen mot båndet. Sett på fremre hvite stolpe, tann og grå L-støtte. Hold kontakten fri. Vinkelen er anslått. Sjekk at knappen går fritt uten å gnisse mot skinnen.|Наденьте датчик касания на ось 10L кнопкой к ленте. Добавьте переднюю белую стойку, зуб и серый угольник. Оставьте гнездо кабеля открытым. Угол поворота приблизительный. Проверьте, что кнопка свободно ходит и не задевает рейку.|Schiebe den Berührungssensor mit der Taste zum Band auf die 10L-Achse. Ergänze weiße Frontstütze, Zahn und grauen Winkel. Halte die Buchse frei. Der Drehwinkel ist geschätzt. Prüfe, dass der Taster frei beweglich ist und nicht an der Schiene reibt.",drive)
axle(10,(-21,-3,.5),Z)
part(95648,G,(-20,-3,-3),Z,Y)
face(32009,W,(-17,-3,4),-Y,-Z)
face(41669,W,(-21,-3,5),-X,Z)
face(32526,G,(-21,1,5),X,Z)
for y in (1,3):
    rod(6558,U,(-17,y,4),-Z)
for x in (-20,-21):
    rod(2780,B,(x,1,4.5))

chapter("Conveyor frame|Transportbåndets ramme|Рама конвейера|Förderrahmen")
step("41", "Overlap the white 15-hole and grey nine-hole rails. Put short black pins in the second hole from each end of the short rail. Fit this bridge at the rear.|Legg den hvite 15-hullsbjelken og den grå ni-hullsbjelken over hverandre. Sett korte svarte pinner i det andre hullet fra hver ende av den korte bjelken. Monter bak.|Совместите белую балку на 15 отверстий и серую на девять. Вставьте короткие чёрные штифты во второе отверстие с каждого конца короткой балки. Закрепите перемычку сзади.|Lege den weißen Fünfzehner und den grauen Neuner übereinander. Stecke kurze schwarze Stifte ins zweite Loch von beiden Enden des kurzen Balkens. Montiere die Brücke hinten.",drive,back)
def bridge(t):
    beam(15,(0,0,3*t),X,Z,W)
    beam(9,(0,0,2*t))
    for s in sides:
        if t < 0:
            rod(2780,B,(s*3,0,-2.5),-Z)
        else:
            rod(6558,U,(s*3,0,3),Z)
bridge(-1)

idler = step("42-47", "Build the free end separately. Pin the first rail, cross block and white leg together. Insert both roller stacks with the 24-tooth gears toward the front.|Bygg den frie enden separat. Fest første skinne, krysskobling og hvitt bein sammen. Sett inn begge rullene med 24-tannshjulene frem.|Отдельно соберите свободный конец. Соедините первую рейку, блок и белую ножку. Установите оба ролика шестернями на 24 зуба вперёд.|Baue das freie Ende separat. Verbinde erste Schiene, Querverbinder und weißes Bein. Setze beide Rollen mit den 24er-Zahnrädern nach vorn ein.",12,right)
rail(1,1)
foot(1,1)
rollers(1)
step("48-52", "Close with the rear rail and leg. Add the red axle sleeve, lower tie and two tall white beams. Pass the 10L axle across the tips and cap it with the tooth.|Lukk med bakre skinne og bein. Monter rød hylse, nedre tverrbjelke og to høye hvite bjelker. Tre en 10L-aksling gjennom tuppene og sett på tannen.|Добавьте заднюю рейку и ножку, красную муфту, нижнюю поперечину и две белые стойки. Проденьте ось 10L через концы и поставьте зуб.|Schließe mit hinterer Schiene und Bein. Ergänze rote Hülse, untere Strebe und beide weißen Stützen. Schiebe die 10L-Achse durch die Spitzen und setze den Zahn auf.",idler,(.75,-.6,-1))
rail(1,-1)
foot(1,-1)
face(59443,R,(15,0,-4.5),Z,drive_key)
tie(1)
for t in sides:
    face(32009,W,(17,-3,t*4),-Y,Z)
axle(10,(21,-3,.5))
face(41669,W,(21,-3,5),X,Z)

step("53-56", "Join the two ends at the rear bridge. Make two spacers from 3L axles and red stop pins. Fit the front bridge with long blue pins. Our console stands separately. Leave five hole pitches between the rear bridge and console to clear the moving tray.|Føy endene sammen ved bakre bro. Lag to avstandsstykker av 3L-akslinger og røde stoppinner. Fest fremre bro med lange blå pinner. Konsollen vår står for seg selv. La det være fem hullavstander mellom bakre bro og konsollen slik at vognen går fri.|Соедините концы задней перемычкой. Соберите две распорки из осей 3L и красных штифтов. Закрепите переднюю перемычку длинными синими штифтами. Пульт нашей модели стоит отдельно. Оставьте между пультом и задней перемычкой пять шагов отверстий для движения каретки.|Verbinde beide Enden an der hinteren Brücke. Baue zwei Abstandhalter aus 3L-Achsen und roten Stiften. Montiere die vordere Brücke mit langen blauen Stiften. Unser Bedienpult steht separat. Lasse zwischen hinterer Brücke und Pult fünf Lochabstände für den Schlitten frei.",console,right)
for x in (-2,2):
    axle(3,(x,0,0))
    for t in sides:
        rod(32054,R,(x,0,2*t),t*Z)
bridge(1)
step("57-61", "Pin the dark grey blocks to the two 9-hole feet. Press the front frame onto the blue pins. In this version both 8L axles pass under the belt. Count from the back of each foot and use holes 2 and 5. Fit one thin black 4-hole beam over the ends on each side. Check both feet lie flat. Connect touch to 1 and the large motor to D (50 cm). Keep wires clear.|Fest de mørkegrå blokkene på de to føttene med 9 hull. Trykk frontrammen på de blå pinnene. Her ligger begge 8L-akslingene under båndet. Tell bakfra på hver fot og bruk hull 2 og 5. Tre én tynn svart bjelke med 4 hull over endene på hver side. Begge føttene må ligge flatt. Koble trykksensoren til 1 og den store motoren til D (50 cm). Hold ledningene unna båndet.|Закрепите тёмно-серые блоки на двух опорах с 9 отверстиями. Наденьте переднюю рамку на синие штифты. В этой версии обе оси 8L проходят под лентой. Отсчитайте от заднего края каждой опоры отверстия 2 и 5. Вставьте оси и наденьте на их концы с каждой стороны по тонкой чёрной балке с 4 отверстиями. Обе опоры должны лежать ровно. Подключите датчик касания к 1, большой мотор к D (50 см). Отведите провода от ленты.|Stecke die dunkelgrauen Blöcke an die beiden Füße mit 9 Löchern. Drücke den vorderen Rahmen auf die blauen Stifte. Hier liegen beide 8L-Achsen unter dem Band. Zähle an jedem Fuß von hinten und nutze die Löcher 2 und 5. Stecke auf jeder Seite einen dünnen schwarzen Viererbalken auf die Enden. Beide Füße müssen flach aufliegen. Verbinde den Tastsensor mit 1 und den großen Motor mit D (50 cm). Halte die Kabel frei.",console,under)
face(64179,G,(0,2,4),X,Z)
for s in sides:
    beam(9,(3*s,5,0),Z,X)
    part(42003,D,(2*s,5,3),Y,-Z)
    rod(43093,U,(2*s,4.5,4),Y)
    for z in (3,2):
        rod(2780,B,(s*2.5,5,z),X)
    # The flat straps bridge foot holes 2 and 5 from the rear.
    # Keep both shafts at foot height, below the return run.
    face(32449,B,(3.75*s,5,-1.5),Z,X)
for z in (-3,0):
    axle(8,(0,5,z),X)


chapter("Feed gate|Materport|Заслонка|Zuführklappe")
# The incline rises three holes for four in depth. q measures distance up
# the feed path and h the offset from its bed towards the open side.
rise, normal = -.6*Y-.8*Z, -.8*Y+.6*Z
def ramp(x, q, h=0):
    return V(-9,-6.4,4.8) + x*X + q*rise + h*normal


gate = step("62-64", "Insert a short red axle and sleeve in the medium motor. Build the crank around the tan pin with two grey blocks. Add a black 4L axle, bush and two yellow half bushes.|Sett en kort rød aksling og hylse i den mellomstore motoren. Bygg sveiven rundt den beige pinnen med to grå blokker. Monter svart 4L-aksling, bøssing og to gule halvbøssinger.|Вставьте короткую красную ось и муфту в средний мотор. Соберите кривошип из двух серых блоков вокруг бежевого штифта. Добавьте чёрную ось 4L, втулку и две жёлтые полувтулки.|Stecke kurze rote Achse und Hülse in den mittleren Motor. Baue die Kurbel mit zwei grauen Blöcken um den beigen Stift. Ergänze schwarze 4L-Achse, Buchse und zwei gelbe Halbbuchsen.",17,right)
part(99455,W,ramp(0,3.5,-2),X,normal)
axle(2,ramp(0,3.5,-2),rise)
face(59443,R,ramp(0,2.5,-2),rise,X)
# The black crank shaft is coaxial with the motor and the sleeve.
# The tan pivot crosses the next hole down, between the two cheeks.
part(48989,G,ramp(0,0,-1),rise,normal)
rod(32556,T,ramp(0,0,-1),X)
for s in sides:
    part(63869,G,ramp(s,-s,-2),normal,s*rise)
axle(4,ramp(0,.5,-2),rise)
face(60483,B,ramp(0,-1,-2),-normal,rise)
face(6590,G,ramp(0,1,-2),rise,X)
axle(2,ramp(-1,1,-1.5),normal)
for h in (-1.25,-.75):
    face("32123a",H,ramp(-1,1,h),normal,X)

step("65-68", "Pin a bent grey beam on either side of the motor. Slide the black coupling between the two corner connectors. Lock the outer joints with the two dark tan studded axles.|Fest en grå vinkelbjelke på hver side av motoren. Skyv den svarte koblingen mellom hjørneblokkene. Lås leddene med de to mørk beige akslingene med knott.|Установите серые изогнутые балки по бокам мотора. Поместите чёрный соединитель между угловыми блоками. Зафиксируйте шарниры двумя тёмно-бежевыми осями с выступом.|Befestige je einen grauen Winkelbalken seitlich am Motor. Schiebe den schwarzen Verbinder zwischen die Eckstücke. Sichere die äußeren Gelenke mit den beiden dunkelbeigen Achsen mit Noppe.",gate,right)
for s in sides:
    face(32271,G,ramp(2*s,6,-3),-rise,-X)
    rod(3673,G,ramp(1.5*s,4,-3),X)
    rod(6558,U,ramp(2*s,0,-3),s*X)
    part(55615,G,ramp(3*s,-1.2,-4.6),X,Z)
    rod(6587,28,ramp(2*s,-1.2,-4.6),s*X)
face(32034,B,ramp(0,-1.2,-4.6),X,Y)

step("69-74", "Join two nine-hole arms with a 5L axle and red pins. On the 9L cross axle trap the grey sleeve between yellow and grey bushes. Pivot both arms onto the motor and add the two thin black links. The crank position is inferred. Check that the two black links stay parallel and clear of the bushes.|Koble to nihulls armer med 5L-aksling og røde pinner. Lås den grå hylsen mellom gule og grå bøssinger på 9L-akslingen. Heng armene på motoren og sett på de tynne svarte leddene. Sveivstillingen er anslått. Sjekk at de to svarte leddene står parallelt og går klar av bøssingene.|Соедините рычаги на девять отверстий осью 5L и красными штифтами. На оси 9L зажмите серую муфту жёлтыми и серыми втулками. Закрепите рычаги на моторе и добавьте тонкие чёрные тяги. Положение кривошипа приблизительное. Проверьте параллельность чёрных тяг и зазор между тягами и втулками.|Verbinde zwei Neunerarme mit einer 5L-Achse und roten Stiften. Halte die graue Hülse auf der 9L-Achse mit gelben und grauen Buchsen fest. Stecke die Arme an den Motor und ergänze die dünnen schwarzen Laschen. Die Kurbelstellung ist geschätzt. Prüfe, dass die beiden schwarzen Laschen parallel stehen und Abstand zu den Buchsen haben.",gate,back)
# The 9L arms turn about the last round hole of the 32271. Their cross
# shaft is five holes away. Each thin link reaches two holes to the
# open end of the 55615. Use the rear intersection of those circles.
hinge = ramp(0,5,-3)
fixed = V(-9,-2,1)
span = dist(hinge,fixed)
axis = (1/span)*(fixed-hinge)
a = (span**2+5**2-2**2)/(2*span)
crossbar = hinge+a*axis-(25-a*a)**.5*X.cross(axis)
arm = .2*(crossbar-hinge)
link = .5*(fixed-crossbar)


def rocker(x, d):
    return hinge+x*X+d*arm


for s in sides:
    beam(9,rocker(3*s,3),arm,X)
    rod(2780,B,rocker(3.5*s,6),X)
    rod(32054,R,rocker(3*s,0),-s*X)
    rod(32054,R,rocker(3*s,7),s*X)
    face(6590,G,rocker(2*s,5),X,Y)
    face("32123a",H,rocker(1.25*s,5),X,Y)
    face("33299a",B,rocker(4*s,5),link,-s*X)
axle(5,rocker(0,7),X)
axle(9,crossbar,X)
rod(62462,G,crossbar,X)

step("75-78", "Snap seven links together across the gate. Fit the two end stops with short red axles. Turn the unit over and attach the pair of red elbows to the four-pin blocks.|Klikk sju ledd sammen på tvers av porten. Fest de to stopperne med korte røde akslinger. Snu enheten og monter de to røde vinklene på blokkene med fire pinner.|Защёлкните семь звеньев поперёк заслонки. Установите два ограничителя с короткими красными осями. Переверните узел и поставьте красные уголки на блоки с четырьмя штифтами.|Verbinde sieben Glieder quer an der Klappe. Setze beide Anschläge mit kurzen roten Achsen ein. Drehe die Einheit um und befestige die roten Winkel an den Vierstiftblöcken.",gate,under)
# The seven starter links belong to the upper run, just as in LEGO's
# final loop. The 57518 hinges are 30 LDU apart. Each roller takes a
# five-link half turn at a ten-tooth pitch radius.
nodes = [V((j-10)*pitch-advance,-height,0) for j in range(20)]
nodes += [V(15+radius*sin(j*pi/5-entry),-radius*cos(j*pi/5-entry),0) for j in range(5)]
nodes += [-p for p in nodes]


def links(indices):
    for i in indices:
        a, b = nodes[i], nodes[(i+1)%50]
        assert abs(dist(a,b)-pitch)<1e-8
        tangent = (1/pitch)*(b-a)
        part(57518,B,a,Z,Z.cross(tangent))


links(range(1,8))
for s in sides:
    outside = arm.cross(X)
    part(42003,D,rocker(3*s,7.5)+outside,arm,-s*X)
    part(32291,B,rocker(4*s,6.5)+outside,arm,-outside)
    axle(2,rocker(4*s,7)+outside,arm)
    part(48989,G,rocker(4*s,3),X.cross(arm),arm)
    face(32140,R,rocker(5*s,5),-arm,X)

def pillar(s):
    x = -9 + 3*s
    beam(5,(x,-2,5),Y,X)
    for y in (-4,-2):
        rod(6558,U,(x,y,5),s*X)
    for y in (-1,0):
        rod(2780,B,(x+s*.5,y,5),X)
    part(32291,B,(x+s,-.5,6),Y,-Z)
    part(42003,D,(x,.5,6),Y,-s*X)
    axle(2,(x+s,0,6),Y)
    face(60484,B,(x+s,-3,3),Z,X)
    part(63869,G,(x-s,-3,4),Y,s*X)
    axle(3,(x-s,-3,4),Y)
    for y in (-4,-2):
        part(6536,G,(x-s,y,4),Y,Z)


step("79-84", "Start a five-hole post with two black and two long blue pins. Add the elbow block, red axle and black T. Trap the 3L axle between the grey connectors and press the post onto the left corner.|Sett to svarte og to lange blå pinner i en femhullsstolpe. Monter vinkelblokk, rød aksling og svart T. Lås 3L-akslingen mellom de grå koblingene og fest stolpen i venstre hjørne.|Вставьте в стойку на пять отверстий два чёрных и два длинных синих штифта. Добавьте угловой блок, красную ось и чёрную Т-балку. Зажмите ось 3L серыми соединителями и поставьте стойку слева.|Bestücke einen Fünferpfosten mit zwei schwarzen und zwei langen blauen Stiften. Ergänze Winkelblock, rote Achse und schwarzes T. Halte die 3L-Achse zwischen grauen Verbindern und stecke den Pfosten links auf.",21)
pillar(-1)
step("85-90", "Make a mirrored post. Put the grey connectors on the inside first, then the black T outside. Fit both posts with their feet pointing down. The lower mounts are inferred. Check both posts reach the same height before seating the pins.|Lag den speilvendte stolpen. Fest grå koblinger på innsiden først, deretter svart T på utsiden. La begge føttene peke ned. De nedre festene er anslått. Sjekk at stolpene har samme høyde før pinnene trykkes inn.|Зеркально соберите вторую стойку. Сначала закрепите серые соединители внутри, затем чёрную Т-балку снаружи. Направьте обе опоры вниз. Нижние крепления показаны приблизительно. Перед установкой штифтов выровняйте стойки по высоте.|Baue den zweiten Pfosten spiegelbildlich. Setze zuerst die grauen Verbinder innen und dann das schwarze T außen an. Beide Füße zeigen nach unten. Die unteren Halter sind geschätzt. Prüfe vor dem Eindrücken der Stifte, dass beide Pfosten gleich hoch sind.",gate,right)
pillar(1)

chapter("Feed chute and belt|Materenne og bånd|Лоток и лента|Rutsche und Band")
step("91-96", "Fit both 5L beams on the existing grey pegs. The 5L axle pictured on page 91 goes through the motor mount on page 92. Insert the 7L axle and its black link near the mouth. Extend the spine with twin 7L beams, a black link and a 3L axle.|Sett begge 5L-bjelkene på de grå tappene som alt er der. Bruk 5L-akslingen fra side 91 i motorfestet på side 92. Sett inn 7L-akslingen og det svarte leddet ved åpningen. Forleng midtbjelken med to 7L-bjelker, et svart ledd og en 3L-aksling.|Установите обе балки 5L на уже имеющиеся серые штифты. Ось 5L со страницы 91 вставьте в крепление мотора на странице 92. У выхода поставьте ось 7L с чёрным звеном. Удлините основание двумя балками 7L, чёрным звеном и осью 3L.|Setze beide 5L-Balken auf die vorhandenen grauen Zapfen. Stecke die 5L-Achse von Seite 91 auf Seite 92 durch die Motorhalterung. Setze die 7L-Achse mit schwarzem Verbinder am Auslass ein. Verlängere die Mitte mit zwei 7L-Balken, einem schwarzen Verbinder und einer 3L-Achse.",gate,right)
beam(11,ramp(0,8),rise,X)
for q in (3,4,14):
    rod(6558,U,ramp(0,q),X)
for q in (2,9,13):
    rod(32556,T,ramp(0,q),X)
for s in sides:
    beam(5,ramp(s,2),rise,X)
    beam(7,ramp(s,12),rise,X)
for q,n in ((6,5),(1,7),(15,3)):
    part({3:4519,5:32073,7:44294}[n],G,ramp(0,q),X,normal)
for q in (1,15):
    face(60483,B,ramp(0,q),rise if q==1 else -rise,X)

def slide(s):
    # The first rail hole projects two positions beyond the grey cheek peg.
    # The transverse bearings are offset one hole from their retaining pins.
    beam(13,ramp(s*2,4,1),rise,normal)
    for q in (-2,2,7):
        rod(2780,B,ramp(s*2,q,.5),normal)
    part(44809,R,ramp(s*2,1,0),rise,X)
    part(6536,G,ramp(s*2,6,0),X,rise)
    face(32140,R,ramp(s*2,0,0),-rise,s*normal)
    rod(43093,U,ramp(s*2,0,.5),-normal)


step("97-98", "Use black pins in holes 1, 5 and 10 of the left 13-hole guide, counting from the outlet. Put the red elbow underneath and fit its blue axle pin in hole 3. Slide the red block onto the 7L shaft and the grey block onto the 5L shaft.|Sett svarte pinner i hull 1, 5 og 10 på venstre 13-hullsføring, regnet fra utløpet. Legg den røde vinkelbjelken under og sett den blå akselpinnen i hull 3. Skyv den røde blokken på 7L-akslingen og den grå på 5L-akslingen.|Вставьте чёрные штифты в отверстия 1, 5 и 10 левой направляющей на 13 отверстий, считая от выхода. Под ней закрепите красную Г-балку синим штифтом-полуосью в отверстии 3. Наденьте красный блок на ось 7L, серый на ось 5L.|Setze schwarze Stifte in Loch 1, 5 und 10 der linken 13er-Führung, vom Auslass gezählt. Befestige den roten Winkel darunter mit dem blauen Achsstift in Loch 3. Schiebe den roten Block auf die 7L-Achse und den grauen auf die 5L-Achse.",gate,(-1,-.6,.6))
slide(-1)
step("99-100", "Mirror the right guide with the short red end pointing inward. Keep the same pin pattern and check both guide faces are parallel.|Speil føringen på høyre side med den korte røde enden innover. Bruk samme pinnemønster og sjekk at føringene er parallelle.|Соберите правую направляющую зеркально, коротким красным концом внутрь. Сохраните расположение штифтов и проверьте параллельность направляющих.|Spiegle die Führung rechts mit dem kurzen roten Ende nach innen. Verwende dasselbe Stiftmuster und prüfe, ob beide Seiten parallel sind.",gate,right)
slide(1)

step("101-102", "Join the two red cheeks with four 3L cross axles and the bush. Pass the blue pin through the grey and black blocks. Lower the retainer between the cheeks of the outlet with the blue pin pointing downhill. Check its sliding stop against page 102.|Sett sammen de røde sidene med fire 3L-akslinger og bøssingen. Før den blå pinnen gjennom grå og svart blokk. Senk holderen mellom sidene på utløpet med den blå pinnen nedover langs rennen. Sjekk endestillingen på side 102.|Соедините красные боковины четырьмя поперечными осями 3L и втулкой. Проденьте синий штифт сквозь серый и чёрный блоки. Опустите упор между стенками выхода, направив синий штифт вниз вдоль лотка. Сверьте крайнее положение со страницей 102.|Verbinde die roten Seiten mit vier 3L-Querachsen und der Buchse. Schiebe den blauen Stift durch den grauen und den schwarzen Block. Senke den Halter in die Öffnung. Der blaue Stift zeigt die Rutsche hinunter. Vergleiche die Endlage mit Seite 102.",gate,right)
for s in sides:
    face(32140,R,ramp(s,-2,-3),normal,X)
for q,h in ((-2,-3),(-2,-2),(-2,0),(-1,0)):
    part(4519,G,ramp(0,q,h),X,normal)
face(6590,G,ramp(0,-2,-3),X,normal)
part(32184,B,ramp(0,-2,-1),X,normal)
part(63869,G,ramp(0,-1,0),X,-normal)
rod(6558,U,ramp(0,-2,-1),-rise)

step("103-105", "Brace the mouth with one thin triangle below and a pair above. Make the upper stops with red sleeves. Use black pins on the left and long blue pins on the right.|Avstiv åpningen med én tynn trekant under og to over. Bygg øvre stoppere med røde hylser. Bruk svarte pinner til venstre og lange blå til høyre.|Укрепите выход одной тонкой треугольной пластиной снизу и двумя сверху. Соберите верхние упоры с красными муфтами. Слева используйте чёрные штифты, справа длинные синие.|Versteife die Öffnung unten mit einem dünnen Dreieck und oben mit zweien. Baue die oberen Anschläge mit roten Hülsen. Verwende links schwarze und rechts lange blaue Stifte.",gate,right)
for q,h in ((-3,.75),(1,1.75),(1,2.25)):
    face(99773,G,ramp(0,q,h),rise if q>0 else -rise,normal)
for s in sides:
    for q in (-3,1):
        rod(43093,U,ramp(2*s,q,.5 if q==-3 else 1.5),normal)
    axle(3,ramp(2*s,12,1),rise)
    face(59443,R,ramp(2*s,13.5,1),rise,X)
    part(41678,B,ramp(2*s,11.5,1),rise,X)
    for q in (11,12):
        rod(2780 if s<0 else 6558,B if s<0 else U,ramp((1.5 if s<0 else 2)*s,q,0),X)

step("106-110", "Pin short fairings 2 and 1 at the outlet with the grey swivel blocks. In this version turn both short guards up, clear of the lower pins. Fit wide panels 18 on the left and 17 on the right. Leave the chute open down the centre. The panel spacing is estimated. Check a sample can slide between the guides without catching.|Fest korte paneler 2 og 1 ved utløpet med grå dreieblokker. Her vender de korte panelene opp, klar av de nedre pinnene. Sett bredt panel 18 til venstre og 17 til høyre. Hold rennen åpen i midten. Panelavstanden er anslått. Sjekk at en prøve kan gli mellom føringene uten å sette seg fast.|Закрепите у выхода короткие панели 2 и 1 серыми поворотными блоками. В нашей версии обе короткие панели направлены вверх, чтобы не задеть нижние штифты. Установите широкую панель 18 слева, 17 справа. Оставьте середину лотка открытой. Расстояние между панелями приблизительное. Проверьте, что образец свободно скользит между направляющими.|Befestige die kurzen Verkleidungen 2 und 1 mit grauen Drehblöcken am Auslass. Bei uns zeigen die kurzen Schalen nach oben und lassen die unteren Stifte frei. Setze die breiten Schalen 18 links und 17 rechts ein. Lasse die Mitte der Rutsche offen. Der Schalenabstand ist geschätzt. Prüfe, dass eine Probe zwischen den Führungen hindurchgleitet, ohne hängen zu bleiben.",gate,right)
for s in sides:
    part(87082,G,ramp(3*s,0,1),normal,rise)
    rod(6558,U,ramp(3*s,1,1),rise)
    part(6536,G,ramp(3*s,1,0),X,normal)
    part(87086 if s<0 else 87080,B,ramp(s*4,1,2),-X,rise)
    part(64682 if s<0 else 64392,B,ramp(s*4,2,-2),-X,-normal)

step("111-114", "Fit the last 43 links around the four sprockets under the gate. Close the belt without force. Mount the gate above the drive and connect the medium motor to A (35 cm). Keep leads clear. Normal travel spans 13 link pitches (156 mm). Leave one full link flat beyond each mount. For a separate home check, switch off. From the switch end of normal travel, slide slowly by hand towards the red button. Stop at the first click or after 6 mm more, whichever comes first. Watch from the side. Both links pinned to the tray must stay completely flat, with both hinges level on each link. The free link beside the sprocket may tilt down, as shown at the 6 mm limit. Slide back into range. If there was no click, check alignment.|Legg de siste 43 leddene rundt de fire beltehjulene under porten. Lukk båndet uten å bruke makt. Monter porten over drivverket og koble den mellomstore motoren til A (35 cm). Hold ledningene unna. Vanlig vandring er 13 ledd (156 mm). La ett helt ledd ligge flatt utenfor hvert feste. Slå av for å sjekke nullpunktet separat. Start ved enden av arbeidsområdet nærmest bryteren. Skyv sakte for hånd mot den røde knappen. Stopp ved første klikk eller etter 6 mm ekstra, det som kommer først. Se fra siden. Begge leddene som vognen er festet til, må ligge helt flatt med hengslene i samme høyde. Det frie leddet ved beltehjulet kan vippe ned, som vist ved grensen på 6 mm. Skyv tilbake. Sjekk innrettingen hvis det ikke klikket.|Оберните последние 43 звена вокруг четырёх звёздочек под заслонкой. Замкните ленту без усилия. Поставьте заслонку над приводом и подключите средний мотор к A (35 см). Отведите провода. Рабочий ход равен 13 звеньям (156 мм). За каждым креплением оставляйте одно целое звено на прямом участке. Для отдельной проверки нулевого положения выключите питание. От ближнего к датчику конца рабочего хода медленно сдвигайте каретку рукой к красной кнопке. Остановитесь при первом щелчке или через 6 мм, если щелчка нет. Посмотрите сбоку. Оба звена, к которым крепится каретка, должны лежать ровно, с шарнирами на одной высоте. Соседнее свободное звено у звёздочки может наклониться вниз, как на рисунке при предельном смещении на 6 мм. Верните каретку в рабочую зону. Если щелчка нет, проверьте положение датчика.|Lege die letzten 43 Glieder um die vier Kettenräder unter der Klappe. Schließe das Band ohne Kraft. Setze die Klappe über den Antrieb und verbinde den mittleren Motor mit A (35 cm). Halte die Kabel frei. Der Arbeitsweg beträgt 13 Glieder (156 mm). Hinter jeder Halterung bleibt ein ganzes Glied flach. Schalte für die separate Prüfung der Nullstellung den Strom aus. Schiebe den Schlitten vom schalternahen Ende des Arbeitswegs langsam von Hand zur roten Taste. Stoppe beim ersten Klick oder nach höchstens 6 mm zusätzlich. Prüfe von der Seite, dass die beiden Glieder mit den Schlittenbefestigungen ganz flach liegen und ihre Gelenke auf gleicher Höhe sind. Das freie Glied am Kettenrad darf sich nach unten neigen, wie im Bild bei der Grenze von 6 mm. Schiebe den Schlitten zurück. Prüfe bei fehlendem Klick die Ausrichtung.",1,right)
links([0,*range(8,50)])
book.save()
from manual import write
write(book)
