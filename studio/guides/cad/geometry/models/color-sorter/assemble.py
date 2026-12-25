"""Independent reconstruction from LEGO Education's Color Sorter, in stud units."""
from math import cos, sin, pi, dist
from guide import Guide, V, X, Y, Z, B, G, D, W, R, U, H, T, sides

book = Guide(__file__, "Color Sorter", "https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc07cd1e69ab4c867/5f8801f31e95ad78fa1e8bac/ev3-model-core-set-color-sorter.pdf?locale=en-us")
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
part("95646c01",W,(0,-3.2,-10.6),-X,.8*Y-.6*Z)
rod(3673,G,(-4.5,-5,-13),X)
rod(6558,U,(5,-5,-13),X)
for s in sides:
    beam(11,(s*5,0,-13),Y,X)

step("13-16", "Brace both sides with bent beams, black spacers and 3L axles. Pin the colour sensor to the right upright with its lens up. Connect port 3.|Avstiv sidene med vinkelbjelker, svarte avstandsstykker og 3L-akslinger. Fest fargesensoren på høyre stolpe med linsen opp. Koble til port 3.|Укрепите боковины изогнутыми балками, чёрными проставками и осями 3L. Закрепите датчик цвета на правой стойке линзой вверх. Подключите порт 3.|Verstrebe beide Seiten mit Winkelbalken, schwarzen Abstandhaltern und 3L-Achsen. Stecke den Farbsensor rechts mit der Linse nach oben auf. Verbinde ihn mit Port 3.",console,right)
for s in sides:
    face(32271,G,(s*5,-2.6,-9.8),slope,-X)
    beam(3,(s*4,2,-5),Y,X,B)
    rod(6558,U,(s*4,1,-5),-s*X)
    axle(3,(s*4,3,-5),X)
    for k,pid,c in ((0,43093,U),(1,3673,G)):
        rod(pid,c,(s*4.5,-2.6+.6*k,-9.8+.8*k),s*X)
rod(3673,G,(5.5,-3,-13),X)
part(95650,G,(6,-4,-13),X,-Z)

chapter("Drive end|Drivside|Привод|Antriebsseite")
def rail(s,t):
    """Handed halves. The 13L rails and guide blocks share the same drilling pattern."""
    beam(13,(11*s,0,3*t))
    for n in (5,7):
        rod(2780,B,(s*n,0,3.5*t))
    for n in (10,12):
        rod(3749,T,(s*n,0,3.5*t),t*Z)
    part(32184,B,(s*11,0,t*4),Z,X)


def foot(s,t):
    face(32526,W,(s*17,4,t*4),-Y,-s*Z)
    rod(6558,U,(s*17,0,t*4),t*Z)
    rod(2780,B,(s*17,4,t*4.5))


def rollers(s):
    for x in (15,6):
        if x==15:
            rod(55013,D,(s*x,0,-.5),Z)
        else:
            axle(7,(s*x,0,0))
        face("3648b",D,(s*x,0,2))
        face(57519,B,(s*x,0,0))
        face(4019,G,(s*x,0,-2))


def tie(s):
    beam(7,(s*11,1,0),Z,Y)
    for t in sides:
        rod(2780,B,(s*11,.5,3*t),Y)


drive = step("17-19", "Set pins in holes 1 and 3 of a 13-hole rail, counting from the middle of the conveyor. Add the black cross block on two tan axle pins and fit the white end leg.|Sett pinner i hull 1 og 3 på en bjelke med 13 hull, regnet fra midten av båndet. Fest den svarte krysskoblingen med to beige akselpinner og sett på det hvite endebeinet.|От центра конвейера отсчитайте отверстия 1 и 3 балки на 13 отверстий и вставьте штифты. Прикрепите чёрный блок двумя бежевыми полуосями и установите белую ножку.|Stecke vom Bandzentrum aus Stifte in Loch 1 und 3 des Dreizehnerbalkens. Befestige den schwarzen Querverbinder mit zwei beigen Achsstiften und das weiße Endbein.",5,right)
rail(-1,1)
foot(-1,1)
step("20-23", "Use the 8L stop axle at the outer roller and 7L inside. Fit the 24-tooth gear, sprocket and 16-tooth gear in that order on each axle.|Bruk 8L-akslingen med stopp ytterst og 7L innerst. Tre på tannhjul med 24 tenner, beltehjul og tannhjul med 16 tenner i denne rekkefølgen.|Снаружи поставьте ось 8L с упором, внутри ось 7L. На каждую наденьте шестерню на 24 зуба, ведущее колесо и шестерню на 16 зубьев.|Verwende außen die 8L-Achse mit Anschlag, innen die 7L-Achse. Schiebe jeweils das 24er-Zahnrad, das Kettenrad und das 16er-Zahnrad auf.",drive,back)
rollers(-1)
step("24-27", "Close the rollers with a second rail and its cross block. Pin a seven-hole tie underneath and add the rear L-shaped leg.|Lukk rullene med den andre skinnen og krysskoblingen. Fest en tverrbjelke med sju hull under og sett på det bakre L-beinet.|Закройте ролики второй рейкой с блоком. Закрепите снизу поперечину на семь отверстий и добавьте заднюю Г-образную ножку.|Schließe die Rollen mit der zweiten Schiene und ihrem Querverbinder ein. Stecke einen Siebenerbalken darunter und montiere das hintere L-Bein.",drive,back)
rail(-1,-1)
tie(-1)
foot(-1,-1)
step("28-31", "Pin a long white upright to the rear leg. Stack two cross blocks on the 4L stop axles. Feed the 9L shaft across them. Mesh its knob wheel with the one on the 5L axle and red sleeve. Gear phase is estimated. Check that each knob sits between two knobs of the other wheel.|Fest en lang hvit stolpe til bakbeinet. Stable to krysskoblinger på 4L-akslingene med stopp. Før 9L-akslingen gjennom dem. La knasthjulet gripe inn i hjulet på 5L-akslingen med rød hylse. Tannstillingen er anslått. Sjekk at hver knast ligger mellom to knaster på det andre hjulet.|Прикрепите длинную белую стойку к задней ножке. Наденьте два блока на оси 4L с упором. Вставьте ось 9L поперёк. Сцепите её кулачковое колесо с колесом оси 5L с красной муфтой. Положение зубьев приблизительное. Убедитесь, что выступ каждого колеса входит между двумя выступами другого.|Stecke die lange weiße Stütze an das hintere Bein. Staple zwei Querverbinder auf die 4L-Achsen mit Anschlag. Führe die 9L-Achse quer hindurch. Verzahne ihr Nockenrad mit dem Rad der 5L-Achse mit roter Hülse. Die Zahnstellung ist geschätzt. Prüfe, dass jeder Zapfen zwischen zwei Zapfen des anderen Rads sitzt.",drive,back)
face(32009,W,(-17,-3,-5),-Y,-Z)
for y in (-1,1):
    rod(87083,D,(-17,y,-6.5),Z)
for z in (-6,-7):
    part(32184,B,(-17,0,z),Z,Y)
rod(2780,B,(-19,-3,-4.5))
axle(9,(-20,0,-7),X)
face(32072,B,(-16,0,-7),X,Y)
axle(5,(-15,0,-7))
face(59443,R,(-15,0,-4.5))
for z in (-5.75,-6.25):
    face("32123a",H,(-15,0,z))
face(32072,B,(-15,0,-7))
step("32-35", "Lock the rear T-beam with two red pins and a bush. Add the four-pin block and white elbow. Join the two bent black beams to carry the motor.|Lås den bakre T-bjelken med to røde pinner og en bøssing. Sett på blokken med fire pinner og den hvite vinkelen. Koble de to svarte vinkelbjelkene til motorfestet.|Зафиксируйте заднюю Т-балку двумя красными штифтами и втулкой. Добавьте блок с четырьмя штифтами и белый угольник. Соедините две чёрные изогнутые балки опоры мотора.|Sichere den hinteren T-Balken mit zwei roten Stiften und einer Buchse. Setze Vierstiftblock und weißen Winkel ein. Verbinde die beiden schwarzen Winkelbalken zur Motorstütze.",drive,back)
for y in (-1,1):
    rod(32054,R,(-17,y,-9),-Z)
face(60484,B,(-15,0,-8),-X,Z)
face(6590,G,(-15,0,-9))
part(48989,G,(-17,0,-9),Z,Y)
face(32348,W,(-17,2,-8),-Y,Z)
for x in (-18,-19):
    face(6629,B,(x,0,-6),-Z,X)
rod(43093,U,(-18.5,0,-6),X)
rod(2780,B,(-18.5,0,-8),X)
rod(6558,U,(-18,0,-10),-X)
step("36-37", "Slide the red hub onto the long shaft, then fit the two large grey gears side by side at the exposed end. The support angle is approximate. Check the shaft enters the hub without bending the frame.|Skyv det røde navet på den lange akslingen. Sett de to store grå tannhjulene ved siden av hverandre på enden. Støttevinkelen er anslått. Sjekk at akslingen går inn i navet uten at rammen bøyer seg.|Наденьте красную ступицу на длинную ось. На свободный конец рядом друг с другом установите две большие серые шестерни. Угол опоры приблизительный. Ось должна входить в ступицу без изгиба рамы.|Schiebe die rote Nabe auf die lange Achse. Setze die beiden großen grauen Zahnräder nebeneinander auf das freie Ende. Der Stützwinkel ist geschätzt. Prüfe, dass die Achse in die Nabe passt, ohne den Rahmen zu verbiegen.",drive,back)
part(95658,G,(-21,0,-7),X,-Y)
for x in (-23,-24):
    face(32498,D,(x,0,-7),X,Y)
step("38-40", "Slide the touch sensor onto the 10L cross axle with its button toward the belt. Add the front white upright, tooth and grey L-brace. Leave the cable socket accessible. The pivot angle is estimated. Check that the button can move without rubbing the rail.|Skyv trykksensoren på 10L-akslingen med knappen mot båndet. Sett på fremre hvite stolpe, tann og grå L-støtte. Hold kontakten fri. Vinkelen er anslått. Sjekk at knappen går fritt uten å gnisse mot skinnen.|Наденьте датчик касания на ось 10L кнопкой к ленте. Добавьте переднюю белую стойку, зуб и серый угольник. Оставьте гнездо кабеля открытым. Угол поворота приблизительный. Проверьте, что кнопка свободно ходит и не задевает рейку.|Schiebe den Berührungssensor mit der Taste zum Band auf die 10L-Achse. Ergänze weiße Frontstütze, Zahn und grauen Winkel. Halte die Buchse frei. Der Drehwinkel ist geschätzt. Prüfe, dass der Taster frei beweglich ist und nicht an der Schiene reibt.",drive)
axle(10,(-21,-3,.5),Z)
part(95648,G,(-20,-3,-4),Z,Y)
face(32009,W,(-17,-3,5),-Y,-Z)
face(41669,W,(-21,-3,5),-X,Z)
face(32526,G,(-21,1,6),X,Z)
for y in (1,3):
    rod(6558,U,(-17,y,5),-Z)
for x in (-20,-21):
    rod(2780,B,(x,1,5.5))

chapter("Conveyor frame|Transportbåndets ramme|Рама конвейера|Förderrahmen")
step("41", "Overlap the white 15-hole and grey nine-hole rails. Put long blue pins in the second hole from each end of the short rail. Fit this bridge at the rear.|Legg den hvite 15-hullsbjelken og den grå ni-hullsbjelken over hverandre. Sett lange blå pinner i det andre hullet fra hver ende av den korte bjelken. Monter bak.|Совместите белую балку на 15 отверстий и серую на девять. Вставьте длинные синие штифты во второе отверстие с каждого конца короткой балки. Закрепите перемычку сзади.|Lege den weißen Fünfzehner und den grauen Neuner übereinander. Stecke lange blaue Stifte ins zweite Loch von beiden Enden des kurzen Balkens. Montiere die Brücke hinten.",drive,back)
def bridge(t):
    beam(15,(0,0,4*t),X,Z,W)
    beam(9,(0,0,3*t))
    for s in sides:
        rod(6558,U,(s*3,0,t*4),t*Z)
bridge(-1)

idler = step("42-47", "Build the free end separately. Pin the first rail, cross block and white leg together. Insert both roller stacks with the 24-tooth gears toward the front.|Bygg den frie enden separat. Fest første skinne, krysskobling og hvitt bein sammen. Sett inn begge rullene med 24-tannshjulene frem.|Отдельно соберите свободный конец. Соедините первую рейку, блок и белую ножку. Установите оба ролика шестернями на 24 зуба вперёд.|Baue das freie Ende separat. Verbinde erste Schiene, Querverbinder und weißes Bein. Setze beide Rollen mit den 24er-Zahnrädern nach vorn ein.",12,right)
rail(1,1)
foot(1,1)
rollers(1)
step("48-52", "Close with the rear rail and leg. Add the red axle sleeve, lower tie and two tall white beams. Pass the 10L axle across the tips and cap it with the tooth.|Lukk med bakre skinne og bein. Monter rød hylse, nedre tverrbjelke og to høye hvite bjelker. Tre en 10L-aksling gjennom tuppene og sett på tannen.|Добавьте заднюю рейку и ножку, красную муфту, нижнюю поперечину и две белые стойки. Проденьте ось 10L через концы и поставьте зуб.|Schließe mit hinterer Schiene und Bein. Ergänze rote Hülse, untere Strebe und beide weißen Stützen. Schiebe die 10L-Achse durch die Spitzen und setze den Zahn auf.",idler,(.75,-.6,-1))
rail(1,-1)
foot(1,-1)
face(59443,R,(15,0,-4.5))
tie(1)
for t in sides:
    face(32009,W,(17,-3,t*5),-Y,Z)
axle(10,(21,-3,-.5))
face(41669,W,(21,-3,5),X,Z)

step("53-56", "Join the two ends at the rear bridge. Make two spacers from 3L axles and red stop pins. Add the front bridge and press the rear blue pins into the console frame.|Føy endene sammen ved bakre bro. Lag to avstandsstykker av 3L-akslinger og røde stoppinner. Sett på fremre bro og trykk bakre blå pinner inn i konsollrammen.|Соедините концы задней перемычкой. Соберите две распорки из осей 3L и красных штифтов. Поставьте переднюю перемычку, задними синими штифтами соедините раму с пультом.|Verbinde beide Enden an der hinteren Brücke. Baue zwei Abstandhalter aus 3L-Achsen und roten Stiften. Ergänze die vordere Brücke und drücke die hinteren blauen Stifte in den Konsolenrahmen.",console,right)
for x in (-2,2):
    axle(3,(x,0,0))
    for t in sides:
        rod(32054,R,(x,0,3*t),t*Z)
bridge(1)
step("57-61", "Fit two nine-hole feet to the front frame with dark grey blocks. Press onto the blue pins. Swing the feet back and tie them with the two 8L axles and thin beams. Connect touch to 1 and the large motor to D with 50 cm. The lower ties are inferred. Check both feet lie flat and neither cable crosses a sprocket.|Fest to nihullsføtter på frontrammen med mørkegrå blokker. Trykk rammen på de blå pinnene. Sving føttene bakover og lås med to 8L-akslinger og tynne bjelker. Koble trykksensoren til 1 og den store motoren til D med 50 cm. Festene under er anslått. Sjekk at begge føtter ligger flatt og at ledningene går klar av kjedehjulene.|Установите две опоры на девять отверстий с тёмно-серыми блоками на переднюю рамку. Прижмите к синим штифтам. Разверните опоры назад и свяжите двумя осями 8L с тонкими балками. Подключите датчик касания к 1, большой мотор к D кабелем 50 см. Положение нижних стяжек приблизительное. Обе опоры должны стоять ровно, а кабели проходить вдали от звёздочек.|Befestige zwei Neunerfüße mit dunkelgrauen Blöcken am vorderen Rahmen. Drücke ihn auf die blauen Stifte. Schwenke die Füße zurück und sichere sie mit zwei 8L-Achsen und dünnen Balken. Verbinde den Tastsensor mit 1 und den großen Motor mit D über 50 cm. Die unteren Streben sind geschätzt. Prüfe, dass beide Füße flach stehen und die Kabel von den Kettenrädern fern bleiben.",console,under)
face(64179,G,(0,2,5),X,Z)
for s in sides:
    beam(9,(3*s,5,0),Z,X)
    part(42003,D,(2*s,5,4),Y,-Z)
    rod(43093,U,(2*s,4.5,5),Y)
    for z in (4,3):
        rod(2780,B,(s*2.5,5,z),X)
    face(32449,B,(3.75*s,3.5,0),Y,X)
for y in (2,5):
    axle(8,(0,y,0),X)


chapter("Feed gate|Materport|Заслонка|Zuführklappe")
# The incline rises three holes for four in depth. q measures distance up
# the feed path and h the offset from its bed towards the open side.
rise, normal = -.6*Y-.8*Z, -.8*Y+.6*Z
def ramp(x, q, h=0):
    return V(-9,-6.6,4.8) + x*X + q*rise + h*normal


gate = step("62-64", "Insert a short red axle and sleeve in the medium motor. Build the crank around the tan pin with two grey blocks. Add a black 4L axle, bush and two yellow half bushes.|Sett en kort rød aksling og hylse i den mellomstore motoren. Bygg sveiven rundt den beige pinnen med to grå blokker. Monter svart 4L-aksling, bøssing og to gule halvbøssinger.|Вставьте короткую красную ось и муфту в средний мотор. Соберите кривошип из двух серых блоков вокруг бежевого штифта. Добавьте чёрную ось 4L, втулку и две жёлтые полувтулки.|Stecke kurze rote Achse und Hülse in den mittleren Motor. Baue die Kurbel mit zwei grauen Blöcken um den beigen Stift. Ergänze schwarze 4L-Achse, Buchse und zwei gelbe Halbbuchsen.",17,right)
part(99455,W,ramp(0,5,-2),X,normal)
axle(2,ramp(0,5,-2),rise)
face(59443,R,ramp(0,3.5,-2),rise,X)
# The black crank shaft is coaxial with the motor and the sleeve.
# The tan pivot crosses the next hole down, between the two cheeks.
part(48989,G,ramp(0,1,-3),rise,normal)
rod(32556,T,ramp(0,1,-3),X)
for s in sides:
    part(63869,G,ramp(s,0,-3),normal,rise)
axle(4,ramp(0,1.5,-2),rise)
face(60483,B,ramp(0,0,-2),-normal,rise)
face(6590,G,ramp(0,2,-2),rise,X)
axle(2,ramp(-1,0,-2.5),normal)
for h in (-2.25,-1.75):
    face("32123a",H,ramp(-1,0,h),normal,X)

step("65-68", "Pin a bent grey beam on either side of the motor. Slide the black coupling between the two corner connectors. Lock the outer joints with the two tan studded axles.|Fest en grå vinkelbjelke på hver side av motoren. Skyv den svarte koblingen mellom hjørneblokkene. Lås leddene med de to beige akslingene med knott.|Установите серые изогнутые балки по бокам мотора. Поместите чёрный соединитель между угловыми блоками. Зафиксируйте шарниры двумя бежевыми осями с выступом.|Befestige je einen grauen Winkelbalken seitlich am Motor. Schiebe den schwarzen Verbinder zwischen die Eckstücke. Sichere die äußeren Gelenke mit den beiden beigen Achsen mit Noppe.",gate,right)
for s in sides:
    face(32271,G,ramp(2*s,6,-1),-rise,-X)
    rod(3673,G,ramp(1.5*s,5.5,-1),X)
    rod(6558,U,ramp(2*s,0,-1),s*X)
    part(55615,G,ramp(3*s,0,-1),X,-rise)
    rod(6587,T,ramp(2*s,-1.2,-2.6),s*X)
face(32034,B,ramp(0,-1.2,-2.6),X,Y)

step("69-74", "Join two nine-hole arms with a 5L axle and red pins. On the 9L cross axle trap the grey sleeve between yellow and grey bushes. Pivot both arms onto the motor and add the two thin black links. The crank position is inferred. Check that the two black links stay parallel and clear of the bushes.|Koble to nihulls armer med 5L-aksling og røde pinner. Lås den grå hylsen mellom gule og grå bøssinger på 9L-akslingen. Heng armene på motoren og sett på de tynne svarte leddene. Sveivstillingen er anslått. Sjekk at de to svarte leddene står parallelt og går klar av bøssingene.|Соедините рычаги на девять отверстий осью 5L и красными штифтами. На оси 9L зажмите серую муфту жёлтыми и серыми втулками. Закрепите рычаги на моторе и добавьте тонкие чёрные тяги. Положение кривошипа приблизительное. Проверьте параллельность чёрных тяг и зазор между тягами и втулками.|Verbinde zwei Neunerarme mit einer 5L-Achse und roten Stiften. Halte die graue Hülse auf der 9L-Achse mit gelben und grauen Buchsen fest. Stecke die Arme an den Motor und ergänze die dünnen schwarzen Laschen. Die Kurbelstellung ist geschätzt. Prüfe, dass die beiden schwarzen Laschen parallel stehen und Abstand zu den Buchsen haben.",gate,back)
for s in sides:
    beam(9,(-9+3*s,-5,-2),Y,X)
    rod(2780,B,(-9+3.5*s,-2,-2),X)
    rod(32054,R,(-9+3*s,-8,-2),-s*X)
    rod(32054,R,(-9+3*s,-1,-2),s*X)
    face(6590,G,(-9+s*2,-3,-2),X,Y)
    face("32123a",H,(-9+s*1.25,-3,-2),X,Y)
    face("33299a",B,(-9+4*s,-3,-2),Y,s*X)
axle(5,(-9,-1,-2),X)
axle(9,(-9,-3,-2),X)
rod(62462,G,(-9,-3,-2),X)

step("75-78", "Snap seven links together across the gate. Fit the two end stops with short red axles. Turn the unit over and attach the pair of red elbows to the four-pin blocks.|Klikk sju ledd sammen på tvers av porten. Fest de to stopperne med korte røde akslinger. Snu enheten og monter de to røde vinklene på blokkene med fire pinner.|Защёлкните семь звеньев поперёк заслонки. Установите два ограничителя с короткими красными осями. Переверните узел и поставьте красные уголки на блоки с четырьмя штифтами.|Verbinde sieben Glieder quer an der Klappe. Setze beide Anschläge mit kurzen roten Achsen ein. Drehe die Einheit um und befestige die roten Winkel an den Vierstiftblöcken.",gate,under)
# The seven starter links belong to the upper run, just as in LEGO's
# final loop. The 57518 hinges are 30 LDU apart. Each roller takes a
# five-link half turn at a ten-tooth pitch radius.
pitch = 1.5
radius = pitch/(2*sin(pi/10))
nodes = [V((j-10)*pitch,-radius,0) for j in range(20)]
nodes += [V(15+radius*sin(j*pi/5),-radius*cos(j*pi/5),0) for j in range(5)]
nodes += [-p for p in nodes]


def links(indices):
    for i in indices:
        a, b = nodes[i], nodes[(i+1)%50]
        assert abs(dist(a,b)-pitch)<1e-8
        tangent = (1/pitch)*(b-a)
        part(57518,B,a,Z,Z.cross(tangent))


links(range(1,8))
for s in sides:
    part(42003,D,(-9+s*4,-2,-1),Y,-Z)
    part(32291,B,(-9+s*4,-3,0),Y,-Z)
    axle(2,(-9+s*4,-2.5,0),Y)
    part(48989,G,(-9+s*4,-2,-2),X,Y)
    face(32140,R,(-9+s*5,-1,-2),-Y,X)

def pillar(s):
    x = -9 + 4*s
    beam(5,(x,-2,3),Y,X)
    for y in (-4,-2):
        rod(6558,U,(x,y,3),s*X)
    for y in (-3,-1):
        rod(2780,B,(x+s*.5,y,3),X)
    part(32291,B,(x+s,-1.5,2),Y,Z)
    part(42003,D,(x+s,0,3),Y,Z)
    axle(2,(x+s,-.5,2),Y)
    face(60484,B,(x+s,-3,1),Z,X)
    part(63869,G,(x-s,-3,2),Y,-s*X)
    axle(3,(x-s,-3,2),Y)
    for y in (-4,-2):
        part(6536,G,(x-s,y,2),Y,Z)


step("79-84", "Start a five-hole post with two black and two long blue pins. Add the elbow block, red axle and black T. Trap the 3L axle between the grey connectors and press the post onto the left corner.|Sett to svarte og to lange blå pinner i en femhullsstolpe. Monter vinkelblokk, rød aksling og svart T. Lås 3L-akslingen mellom de grå koblingene og fest stolpen i venstre hjørne.|Вставьте в стойку на пять отверстий два чёрных и два длинных синих штифта. Добавьте угловой блок, красную ось и чёрную Т-балку. Зажмите ось 3L серыми соединителями и поставьте стойку слева.|Bestücke einen Fünferpfosten mit zwei schwarzen und zwei langen blauen Stiften. Ergänze Winkelblock, rote Achse und schwarzes T. Halte die 3L-Achse zwischen grauen Verbindern und stecke den Pfosten links auf.",21)
pillar(-1)
step("85-90", "Make a mirrored post. Put the grey connectors on the inside first, then the black T outside. Fit both posts with their feet pointing down. The lower mounts are inferred. Check both posts reach the same height before seating the pins.|Lag den speilvendte stolpen. Fest grå koblinger på innsiden først, deretter svart T på utsiden. La begge føttene peke ned. De nedre festene er anslått. Sjekk at stolpene har samme høyde før pinnene trykkes inn.|Зеркально соберите вторую стойку. Сначала закрепите серые соединители внутри, затем чёрную Т-балку снаружи. Направьте обе опоры вниз. Нижние крепления показаны приблизительно. Перед установкой штифтов выровняйте стойки по высоте.|Baue den zweiten Pfosten spiegelbildlich. Setze zuerst die grauen Verbinder innen und dann das schwarze T außen an. Beide Füße zeigen nach unten. Die unteren Halter sind geschätzt. Prüfe vor dem Eindrücken der Stifte, dass beide Pfosten gleich hoch sind.",gate,right)
pillar(1)

chapter("Feed chute and belt|Materenne og bånd|Лоток и лента|Rutsche und Band")
step("91-96", "Pin the 11-hole spine between two short rails. Insert the three cross axles. Extend the top with twin seven-hole beams, a black spacer and a 3L axle.|Fest midtbjelken med 11 hull mellom to korte bjelker. Sett inn de tre tverrakslingene. Forleng toppen med to sjuhullsbjelker, et svart avstandsstykke og en 3L-aksling.|Закрепите среднюю балку на 11 отверстий между двумя короткими. Вставьте три поперечные оси. Нарастите верх двумя балками на семь отверстий, чёрной проставкой и осью 3L.|Befestige den Elferbalken zwischen zwei kurzen Schienen. Setze drei Querachsen ein. Verlängere das obere Ende mit zwei Siebenerbalken, schwarzem Abstandhalter und 3L-Achse.",gate,right)
beam(11,ramp(0,8),rise,X)
for q in (3,4,14):
    rod(6558,U,ramp(0,q),X)
for q in (2,9,13):
    rod(32556,T,ramp(0,q),X)
for s in sides:
    beam(5,ramp(s,2),rise,X)
    beam(7,ramp(s,12),rise,X)
for q,n in ((0,5),(6,5),(1,7),(15,3)):
    axle(n,ramp(0,q),X)
for q in (1,15):
    face(60483,B,ramp(0,q),rise if q==1 else -rise,X)

def slide(s):
    # The first rail hole projects two positions beyond the 5L shaft.
    # The transverse bearings are offset one hole from their retaining pins.
    beam(13,ramp(s*2,4,1),rise,normal)
    for q in (-2,2,7):
        rod(2780,B,ramp(s*2,q,1.5 if q==-2 else .5),normal)
    part(44809,R,ramp(s*2,2,0),X,normal)
    part(6536,G,ramp(s*2,6,0),X,rise)
    face(32140,R,ramp(s*2,0,2),-rise,s*normal)
    rod(43093,U,ramp(s*2,0,1.5),normal)


step("97-98", "Build the left guide on a 13-hole beam. Count black pins from the outlet at holes 1, 5 and 10. Add the red angle, grey connector and red elbow, then lower onto the cross axles. The drawing uses an alternative mount. The elbow sits on the outer face with the blue axle pin in hole 3 to clear the 5L cross axle.|Bygg venstre føring på en bjelke med 13 hull. Sett svarte pinner i hull 1, 5 og 10 fra utløpet. Monter rød vinkel, grå kobling og rød vinkelbjelke og senk ned på akslingene. Tegningen viser en alternativ montering. Vinkelbjelken sitter på utsiden med blå akselpinne i hull 3 for å gå klar av den tverrgående 5L-akslingen.|Возьмите левую направляющую на 13 отверстий. От выхода отсчитайте отверстия 1, 5 и 10 для чёрных штифтов. Установите красный уголок, серый соединитель и красную Г-балку. Опустите на оси. Здесь показан другой вариант крепления. Красная Г-балка стоит снаружи, с синим штифтом-полуосью в отверстии 3, чтобы не задеть поперечную ось 5L.|Baue die linke Führung auf einem Dreizehnerbalken. Zähle vom Auslass ab und stecke schwarze Stifte in Loch 1, 5 und 10. Ergänze roten Winkel, grauen Verbinder und roten Winkelbalken. Setze die Führung auf die Achsen. Die Zeichnung zeigt eine alternative Befestigung. Der Winkelbalken sitzt außen mit dem blauen Achsstift in Loch 3, damit die 5L-Querachse frei bleibt.",gate,(-1,-.6,.6))
slide(-1)
step("99-100", "Build the matching right guide with the narrow red return pointing inward. Check that the gap stays straight. Use the same outer mounting as on the left.|Bygg høyre føring med den korte røde armen innover. Kontroller at spalten er rett. Bruk samme utvendige feste som på venstre side.|Соберите правую направляющую коротким красным концом внутрь. Проверьте прямолинейность щели. Закрепите Г-балку снаружи, как и слева.|Baue die rechte Führung mit dem kurzen roten Schenkel nach innen. Prüfe, ob der Spalt gerade bleibt. Befestige den Winkelbalken wie links außen.",gate,right)
slide(1)

step("101-102", "Sandwich the black and grey blocks between two red elbows on four 3L axles. Add the bush and blue pin and mount the retainer across the outlet. The retainer depth is estimated. Compare pin alignment with LEGO page 102 before pressing it in.|Legg den svarte og den grå blokken mellom to røde vinkelbjelker på fire 3L-akslinger. Monter bøssing og blå pinne. Fest holderen på tvers ved utløpet. Dybden på holderen er anslått. Sjekk pinnens plassering mot LEGO side 102 før du trykker den inn.|Соедините красные уголки четырьмя осями 3L с чёрным и серым блоками между ними. Добавьте втулку и синий штифт. Закрепите упор поперёк выхода. Глубина установки упора приблизительная. Перед установкой сверьте положение штифта со страницей 102 инструкции LEGO.|Verbinde zwei rote Winkel über vier 3L-Achsen mit schwarzem und grauem Block dazwischen. Ergänze Buchse und blauen Stift. Montiere den Halter quer am Auslass. Die Einbautiefe des Halters ist geschätzt. Prüfe die Stiftposition vor dem Eindrücken auf Seite 102 der LEGO-Anleitung.",gate,right)
for h in (-2,0):
    face(32140,R,ramp(-1.5,-1,h),X,normal)
for x,q in ((-1.5,-1),(-.5,-1),(1.5,-1),(1.5,-2)):
    axle(3,ramp(x,q,-1),normal)
face(6590,G,ramp(-1.5,-1,-1),normal,X)
part(32184,B,ramp(.5,-1,-1),normal,X)
part(63869,G,ramp(1.5,-2,-1),normal,-X)
rod(6558,U,ramp(.5,-2,-1),-rise)

step("103-105", "Brace the mouth with one thin triangle below and a pair above. Make the upper stops with red sleeves. Use black pins on the left and long blue pins on the right.|Avstiv åpningen med én tynn trekant under og to over. Bygg øvre stoppere med røde hylser. Bruk svarte pinner til venstre og lange blå til høyre.|Укрепите выход одной тонкой треугольной пластиной снизу и двумя сверху. Соберите верхние упоры с красными муфтами. Слева используйте чёрные штифты, справа длинные синие.|Versteife die Öffnung unten mit einem dünnen Dreieck und oben mit zweien. Baue die oberen Anschläge mit roten Hülsen. Verwende links schwarze und rechts lange blaue Stifte.",gate,right)
for q,h in ((-3,2.75),(1,1.75),(1,2.25)):
    face(99773,G,ramp(0,q,h),rise if q>0 else -rise,normal)
for s in sides:
    for q in (-3,1):
        rod(43093,U,ramp(2*s,q,2.5 if q==-3 else 1.5),normal)
    axle(3,ramp(2*s,11,1),rise)
    face(59443,R,ramp(2*s,12.5,1),rise,X)
    part(41678,B,ramp(2*s,10.5,1),rise,X)
    for q in (10,11):
        rod(2780 if s<0 else 6558,B if s<0 else U,ramp((1.5 if s<0 else 2)*s,q,0),X)

step("106-110", "Pin short fairings 2 and 1 at the outlet with the grey swivel blocks. Fit wide panels 18 on the left and 17 on the right. Leave the chute open down the centre. The panel spacing is estimated. Check a sample can slide between the guides without catching.|Fest korte paneler 2 og 1 ved utløpet med grå dreieblokker. Sett bredt panel 18 til venstre og 17 til høyre. Hold rennen åpen i midten. Panelavstanden er anslått. Sjekk at en prøve kan gli mellom føringene uten å sette seg fast.|Закрепите у выхода короткие панели 2 и 1 серыми поворотными блоками. Установите широкую панель 18 слева, 17 справа. Оставьте середину лотка открытой. Расстояние между панелями приблизительное. Проверьте, что образец свободно скользит между направляющими.|Befestige die kurzen Verkleidungen 2 und 1 mit grauen Drehblöcken am Auslass. Setze die breiten Schalen 18 links und 17 rechts ein. Lasse die Mitte der Rutsche offen. Der Schalenabstand ist geschätzt. Prüfe, dass eine Probe zwischen den Führungen hindurchgleitet, ohne hängen zu bleiben.",gate,right)
for s in sides:
    rod(87082,G,ramp(3*s,2,0),normal)
    rod(6558,U,ramp(s*3,3,0),s*X)
    part(6536,G,ramp(s*3,2,1),normal,rise)
    part(87086 if s<0 else 87080,B,ramp(s*3,1,1),X,normal)
    part(64682 if s<0 else 64392,B,ramp(s*3,5,1),X,normal)

step("111-114", "Join the remaining 43 links. Thread them under the gate and around the four sprockets, then close the loop. Mount the gate above the driven end and connect the medium motor to A with 35 cm. Belt tension is unverified. Check engagement at both ends and clearance below the outlet. Keep leads outside the moving loop.|Føy sammen de siste 43 leddene. Tre dem under porten og rundt de fire beltehjulene og lukk løkken. Monter porten over drivenden og koble den mellomstore motoren til A med 35 cm. Båndstrammingen er ukjent. Sjekk inngrepet i begge ender og klaringen under utløpet. Hold ledningene unna båndet.|Соедините оставшиеся 43 звена. Проведите ленту под заслонкой вокруг четырёх колёс и замкните её. Установите заслонку над приводом. Подключите средний мотор к A кабелем 35 см. Натяжение ленты не проверялось. Проверьте зацепление с обоих концов и зазор под выходом лотка. Отведите кабели от ленты.|Verbinde die übrigen 43 Glieder. Führe sie unter der Klappe um die vier Kettenräder und schließe das Band. Setze die Klappe auf die Antriebsseite und verbinde den mittleren Motor über 35 cm mit A. Die Kettenspannung ist ungeprüft. Prüfe den Eingriff an beiden Enden und den Abstand unter dem Auslass. Halte die Kabel von der laufenden Kette fern.",1,right)
links([0,*range(8,50)])
book.save()
