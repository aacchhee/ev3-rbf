"""Standing Puppy for set 45544. The red rear hips define y=0, z=0."""
from pathlib import Path
from math import atan2, cos, pi, sin
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "color-sorter"))
from guide import Guide, V, X, Y, Z, B, G, D, W, R, U, H, T, sides

# Equal tyres on the two axles. The side projection from the back wheel
# to the front wheel is (7.68 - 7, 14.24 - 2) studs before pitching.
pitch = atan2(.68, 12.24)


def level(v):
    return V(v.x, v.y*cos(pitch)-v.z*sin(pitch), v.y*sin(pitch)+v.z*cos(pitch))


class Standing(Guide):
    def part(self, pid, colour, at, x=X, y=Y):
        if self.n > 1:
            at, x, y = level(V(*at)), level(x), level(y)
        super().part(pid, colour, at, x, y)


book = Standing(__file__, "Puppy", "https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt074d025a1a1eccd9/5f8801e41189001a2dc76d4d/ev3-model-core-set-puppy.pdf?locale=en-us")
chapter, part, beam = book.chapter, book.part, book.beam
face, rod, axle = book.face, book.rod, book.axle
right = (1,-.45,.62)
left = (-1,-.5,.62)
under = (.8,.8,-1)
back = (1,-.5,-.5)

checks = {
    "13-16": "With the large spokes upright, aim a gap between two small teeth at each large gear. Both small gears share one axle.|Med eikene loddrette skal en åpning mellom to tenner på hvert lite hjul vende mot det store. Begge små hjul sitter på samme aksling.|При вертикальных спицах направьте впадины между зубьями малых шестерён к большим. Обе малые шестерни сидят на одной оси.|Bei senkrechten Speichen zeigt je eine Zahnlücke der kleinen Räder zum großen Rad. Beide kleinen Räder sitzen auf derselben Achse.",
    "17-18": "Use the round hole by the cable socket. Fold the sensor level to line up its centre hole with the 9L axle in the next step.|Bruk det runde hullet ved kabelkontakten. Legg sensoren vannrett slik at midthullet passer til 9L-akslingen i neste trinn.|Используйте круглое отверстие рядом с разъёмом. Поверните датчик горизонтально, чтобы в следующем шаге вставить ось 9L в центральное отверстие.|Nutze das runde Loch an der Kabelbuchse. Schwenke den Sensor waagerecht, damit im nächsten Schritt die 9L-Achse durch die Mitte passt.",
    "118-120": "Use the two outer holes of each coloured beam. Check that the battery clears both rails.|Bruk de to ytterhullene på hver fargede bjelke. Sjekk at batteriet går klar av begge skinnene.|Используйте оба крайних отверстия каждой цветной балки. Проверьте зазор между аккумулятором и рейками.|Benutze die beiden äußeren Löcher jedes farbigen Balkens. Prüfe den Abstand zwischen Akku und Schienen.",
    "95-98": "Set all four tyres on one flat surface with the toes clear. The body tips up slightly at the front.|Sett alle fire dekk på et flatt underlag med tærne over gulvet. Kroppen heller litt opp foran.|Поставьте все четыре шины на ровную поверхность так, чтобы носки лап не касались её. Корпус слегка приподнят спереди.|Setze alle vier Reifen auf eine ebene Fläche. Die Zehen bleiben frei und der Körper steigt vorn leicht an.",
    "124-125": "Use the highest side hole by the display, two holes forward of the black support pin.|Bruk det øverste sidehullet ved skjermen, to hull foran den svarte støttepinnen.|Используйте верхнее боковое отверстие у экрана, на два шага впереди чёрного штифта опоры.|Wähle das oberste Seitenloch am Display, zwei Löcher vor dem schwarzen Stützstift.",
    "32-37": "The tail angle is approximate. Check the socket clears both long white beams.|Halevinkelen er anslått. Sjekk at kuleholderen går klar av begge lange hvite bjelker.|Наклон хвоста приблизительный. Проверьте зазор между держателем шара и обеими длинными белыми балками.|Der Schwanzwinkel ist geschätzt. Prüfe den Abstand der Kugelpfanne zu beiden langen weißen Balken.",
    "40-41": "Check the estimated mount. The red stops must enter holes two spaces apart.|Kontroller det anslåtte festet. Det skal være ett ledig hull mellom de røde stopperne.|Уточните посадку опоры. Между красными упорами должно быть одно свободное отверстие.|Prüfe die geschätzte Position. Zwischen den roten Anschlägen muss ein Loch frei bleiben.",
    "54-58": "The panel angle is estimated. Check both holes line up with the switch bar before pressing.|Panelvinkelen er anslått. Kontroller begge hull mot bryterstangen før du trykker.|Наклон панели приблизительный. Перед установкой совместите оба отверстия с планкой датчика.|Der Schalenwinkel ist geschätzt. Prüfe vor dem Andrücken beide Löcher an der Schalterstange.",
    "70-71": "The bracket position is inferred. Check that both pins enter the inner upright without bending the bar.|Festet er anslått. Sjekk at begge pinnene går inn i den indre stolpen uten å bøye tverrbjelken.|Положение уголка приблизительное. Оба штифта должны войти во внутреннюю стойку без изгиба перекладины.|Die Halterposition ist geschätzt. Beide Stifte müssen in den inneren Holm passen, ohne den Querbalken zu biegen.",
    "86-87": "The leg angle is estimated. Match both hip pin holes before seating the axle.|Beinvinkelen er anslått. Rett inn begge hull i hoften før akslingen settes inn.|Угол лапы приблизительный. Совместите отверстия для обоих штифтов перед установкой оси.|Der Beinwinkel ist geschätzt. Richte vor dem Einsetzen der Achse beide Hüftlöcher aus.",
    "131-134": "The tilt is approximate. Keep every cable clear of the neck gears throughout the tilt range shown.|Helningen er anslått. Hold alle ledninger unna nakkegirene i hele det viste vinkelområdet.|Наклон приблизительный. Во всём показанном диапазоне наклона провода должны проходить вдали от шестерён шеи.|Die Neigung ist geschätzt. Halte sämtliche Kabel über den gesamten gezeigten Neigungsbereich von den Halszahnrädern fern."
}


def step(pages, caption, start=1, eye=None):
    if pages in checks:
        caption = "|".join(f"{a} {b}" for a,b in zip(caption.split("|"), checks[pages].split("|"), strict=True))
    return book.step(pages, caption, start, eye)


chapter("Bone and head drive|Bein og hodedrev|Косточка и привод головы|Knochen und Kopfantrieb")
step("3", "Build the bone separately. Put four long blue pins at each end of the white 15-hole beam, alternating sides. Pair the short beams, green opposite blue and red opposite yellow.|Bygg beinet separat. Sett fire lange blå pinner i hver ende av den hvite bjelken med 15 hull, vekselvis fra hver side. Sett korte bjelker parvis, grønt mot blått og rødt mot gult.|Отдельно соберите косточку. С каждого конца белой балки на 15 отверстий вставьте по четыре длинных синих штифта, чередуя стороны. Поставьте короткие балки парами, зелёные напротив синих, красные напротив жёлтых.|Baue den Knochen separat. Stecke an beiden Enden des weißen Fünfzehnerbalkens je vier lange blaue Stifte abwechselnd von beiden Seiten ein. Setze kurze Balken paarweise auf, Grün gegenüber Blau und Rot gegenüber Gelb.")
# Keep the loose bone flat. The 2815 tyre radius is 38 LDU and the
# coloured beams extend 9 LDU below their centres.
bone = level(V(0,7,2)).y + (38-9)/20
beam(15,(0,bone,27),X,Z,W)
for s in sides:
    for t in sides:
        c = {(1,1):R, (1,-1):H, (-1,1):2, (-1,-1):U}[s,t]
        for k in (1,2):
            beam(3,(5.5*s-.5*t,bone,27+k*t),X,Z,c)
        for k in (-1,1):
            rod(6558,U,(5.5*s-.5*t+k,bone,27+t),t*Z)

body = step("4-8", "Stack two thin triangles. Pass a 3L axle through each end. Fit a grey bearing block and the 6L axle carrying a worm between two yellow half bushes. Close with the other block.|Legg to tynne trekanter sammen. Før en 3L-aksling gjennom hver ende. Sett på grå lagerblokk og 6L-aksling med snekke mellom to gule halvbøssinger. Lukk med den andre blokken.|Сложите две тонкие треугольные пластины и вставьте по оси 3L на концах. Установите серую опору и ось 6L с червяком между двумя жёлтыми полувтулками. Добавьте вторую опору.|Lege zwei dünne Dreiecke übereinander. Führe durch jedes Ende eine 3L-Achse. Setze den grauen Lagerblock und die 6L-Achse mit der Schnecke zwischen zwei gelben Halbbuchsen ein. Schließe mit dem zweiten Block.",2,right)
def cheek(s):
    for n in (.75,1.25):
        face(99773,G,(n*s,-5,11),-Y,X)
cheek(-1)
for z in (9,13):
    axle(3,(0,-5,z),X)
    part(63869,G,(0,-5,z),X,Y)
axle(6,(0,-4,10.5))
face(4716,G,(0,-4,11))
for s in sides:
    face("32123a",H,(0,-4,11+1.25*s))

step("9-12", "Slide a 12-tooth gear onto the 7L axle, then the 24-tooth gear over the worm. Close with the two remaining triangles and the second 12-tooth gear. Join the dark blocks through the middle hole of the yellow beam. Leave the top hole free.|Tre et 12-tannshjul på 7L-akslingen og sett 24-tannshjulet over snekken. Lukk med to trekanter og det andre 12-tannshjulet. Fest de mørke blokkene gjennom midthullet i den gule bjelken. La øverste hull stå fritt.|Наденьте шестерню на 12 зубьев на ось 7L и поставьте шестерню на 24 зуба над червяком. Установите ещё две пластины и вторую малую шестерню. Соедините тёмные блоки через среднее отверстие жёлтой балки. Оставьте верхнее отверстие свободным.|Schiebe das 12er-Rad auf die 7L-Achse und das 24er-Rad über die Schnecke. Schließe mit zwei Dreiecken und dem zweiten 12er-Rad ab. Verbinde die dunklen Blöcke durch das mittlere Loch des gelben Balkens. Lasse das obere Loch frei.",body,right)
# The driven gears keep their vertical spokes as on p.14. Both small
# gears need half a tooth pitch. Rotate their axle and 24T gear with them.
phase = cos(pi/12)*Y+sin(pi/12)*Z
part(44294,G,(0,-6,11),X,phase)
face(32270,B,(-2,-6,11),X,phase)
face("3648b",D,(0,-6,11),X,phase)
cheek(1)
face(32270,B,(2,-6,11),X,phase)
beam(3,(0,-5,14),Y,X,H)
rod(6558,U,(0,-5,14),X)
for s in sides:
    part(42003,D,(s,-5,14),Z,-Y)
    rod(43093,U,(s,-4,13.5),Z)

step("13-16", "Centre the two 36-tooth gears on the 10L shaft around the yellow support. Align both sets of spokes vertically. Insert two black pins and slide the medium motor onto the worm axle.|Sett de to 36-tannshjulene på 10L-akslingen rundt den gule støtten. Rett eikene på begge hjul loddrett. Sett i to svarte pinner og skyv den mellomstore motoren inn på snekkeakslingen.|Установите две шестерни на 36 зубьев на ось 10L по бокам жёлтой опоры. Совместите спицы вертикально. Вставьте два чёрных штифта и надвиньте средний мотор на ось червяка.|Setze die beiden 36er-Räder auf die 10L-Achse beidseits der gelben Stütze. Richte beide Speichen senkrecht aus. Stecke zwei schwarze Stifte ein und schiebe den mittleren Motor auf die Schneckenachse.",body,right)
axle(10,(0,-6,14),X)
for s in sides:
    face(32498,B,(s*2,-6,14),X)
    rod(2780,B,(s,-4,8.5))
part(99455,W,(0,-4,8.5),X,-Y)

step("17-18", "Place a bush on the 5L axle, pass it through the raised mount and the touch sensor and add the second bush. Point the button back toward the tail.|Sett en bøssing på 5L-akslingen. Før den gjennom festet og trykksensoren og sett på den andre bøssingen. Knappen skal peke bakover mot halen.|Наденьте втулку на ось 5L. Проведите ось через выступ и датчик касания, наденьте вторую втулку. Направьте кнопку к хвосту.|Stecke eine Buchse auf die 5L-Achse. Führe sie durch die Halterung und den Tastsensor und stecke die zweite Buchse auf. Richte den Taster zum Schwanz.",body,back)
axle(5,(0,-6,7),X)
for s in sides:
    face(6590,G,(s*2,-6,7),X)
# The 5L shaft at z=7 crosses the round hole. The 9L at z=6 locks
# the centre axle hole after the sensor folds down on pp.18–24.
part(95648,G,(0,-6,6),X,Y)

chapter("Back and tail|Rygg og hale|Спина и хвост|Rücken und Schwanz")
def rail(s):
    beam(11,(s*3,-6,9),Z,X)
    for z in (4,10,12):
        rod(2780,B,(s*3.5 if z!=4 else s*2.5,-6,z),X)
    # Long arm runs from the front of the motor to the bent tail support.
    face(32009,W,(s*2,-6,-2),-Z,X)
    beam(5,(s,-6,2),Z,X)
    rod(6558,U,(s*2,-6,3),-s*X)
    for z in (0,6):
        face(41669,W,(s*3,-6,z),Z if z==0 else -Z,X)


step("19-24", "Pin the 11-hole rail to the long white elbow. Add the short inner beam, two white teeth and cross axles. Link the 5L and 7L axles with the flexible black connector. Seat the rail on the gear shaft.|Fest 11-hullsbjelken til den lange hvite vinkelen. Monter kort innerbjelke, to hvite tenner og tverrakslinger. Koble 5L og 7L med den svarte fleksible koblingen. Sett skinnen på girakslingen.|Прикрепите балку на 11 отверстий к длинному белому уголку. Добавьте короткую балку, два белых зуба и поперечные оси. Соедините оси 5L и 7L гибким чёрным соединителем. Установите рейку на вал шестерни.|Befestige den Elferbalken am langen weißen Winkel. Ergänze kurze Innenschiene, zwei weiße Zähne und Querachsen. Kopple die 5L- und 7L-Achsen mit dem schwarzen flexiblen Verbinder. Setze die Schiene auf die Getriebeachse.",body,left)
rail(-1)
axle(9,(0,-6,6),X)
axle(5,(0,-6,1),X)
axle(7,(0,-6,0),X)
part(45590,B,(0,-6,1),Z,Y)

step("25-26", "Fit the black cross block over a 5L and a 7L axle with a bush. Plug the 35 cm lead into the medium motor before fitting the tail.|Sett den svarte kryssblokken på en 5L- og en 7L-aksling med en bøssing. Koble 35 cm-ledningen til den mellomstore motoren før halen monteres.|Поставьте чёрный соединительный блок на оси 5L и 7L со втулкой. До установки хвоста подключите провод 35 см к среднему мотору.|Setze den schwarzen Querblock auf eine 5L- und eine 7L-Achse mit Buchse. Stecke vor der Schwanzmontage das 35-cm-Kabel an den mittleren Motor.",body,back)
rocker = .8*Y+.6*Z
bar = V(0,-6,2)-2*rocker
part(32073,G,bar,X,rocker)
part(44294,G,(0,-6,2),X,rocker)
part(32184,B,bar+rocker,X,rocker)
face(6590,G,(-3,-6,2),X,rocker)

tail = step("27-31", "Clamp the ball socket between the short white elbows with a 3L axle and a blue pin. Bridge the other ends with a cross block and two axles. Press the steel ball into the socket.|Klem kuleholderen mellom de korte hvite vinklene med 3L-aksling og blå pinne. Koble de andre endene med en kryssblokk og to akslinger. Trykk inn stålkulen.|Зажмите гнездо шара между белыми уголками осью 3L и синим штифтом. Соедините концы блоком с двумя осями. Вставьте стальной шар.|Klemme die Kugelpfanne mit 3L-Achse und blauem Stift zwischen die weißen Winkel. Verbinde die anderen Enden mit einem Querblock und zwei Achsen. Drücke die Stahlkugel ein.",8,back)
for s in sides:
    face(32348,W,(s,-2,-2),-Y,X)
part(4519,G,(0,-6.8,-4.4),X,.6*Y+.8*Z)
rod(6558,U,(0,-5.6,-2.8),X)
part(32184,B,(0,-3,-2),X,Y)
axle(5,(0,-4,-2),X)
axle(7,(0,-2,-2),X)
socket = V(0,-4.6,-4.8)
face(92911,D,socket,-.8*Y+.6*Z,X)
part(99948,383,socket)

step("32-37", "Fit the tail between the rails. Mirror the short grey and long white beams on the second side. Add the second 11-hole rail and pin a grey bearing block under each rail at the front.|Monter halen mellom skinnene. Speil den korte grå og den lange hvite bjelken på den andre siden. Fest den andre 11-hullsbjelken og sett en grå lagerblokk under hver skinne foran.|Установите хвост между рейками. Зеркально закрепите короткую серую и длинную белую балки с другой стороны. Добавьте вторую рейку на 11 отверстий и по серому блоку под передним концом каждой рейки.|Setze den Schwanz zwischen die Schienen. Spiegle den kurzen grauen und den langen weißen Balken auf der Gegenseite. Ergänze die zweite Elferschiene und vorn unter jeder Schiene einen grauen Lagerblock.",body,back)
rail(1)
face(6590,G,(3,-6,2),X,rocker)
for s in sides:
    part(63869,G,(4*s,-5,11),Z,-Y)

chapter("Hip motors and floor|Hoftemotorer og bunn|Моторы бёдер и основание|Hüftmotoren und Boden")
def hip(s):
    part(95658,W,(s*4,0,0),-X,Y)
    rod(3749,T,(s*2.5,0,0),s*X)
    for z in (7,9):
        rod(6558,U,(s*3,0,z),-s*X)
    axle(3,(s*3,-4,3))
    part(42003,D,(s*3,-5,3),Z,-Y)
    for z in (2,4):
        part(6536,G,(s*3,-4,z),Z,Y)
        rod(32054,R,(s*3,-3,z),s*X)


def seat(s):
    rod(6587,28,(4*s,-5,11),Z)
    face(6590,G,(s*4,-5,12),Z)


step("38-39", "Prepare the first large motor separately. Fit the tan pin in the hub and two blue pins below the case. Lock the upright connector and 3L axle to the top with two red stop pins.|Klargjør den første store motoren separat. Sett beige pinne i navet og to blå under huset. Fest den stående koblingen og 3L-akslingen med to røde stoppinner.|Подготовьте первый большой мотор отдельно. Вставьте бежевый штифт в ступицу и два синих под корпус. Закрепите стойку с осью 3L сверху двумя красными штифтами.|Bereite den ersten großen Motor separat vor. Stecke den beigen Stift in die Nabe und zwei blaue unter das Gehäuse. Sichere den aufrechten Verbinder und die 3L-Achse oben mit zwei roten Anschlagstiften.",10,left)
hip(-1)
step("40-41", "Hook the upright onto the blue rail pin. Secure the grey bearing with a dark tan studded axle and a bush.|Hekt stolpen på den blå skinnepinnen. Fest det grå lageret med en mørk beige aksling med knott og en bøssing.|Наденьте стойку на синий штифт рейки. Закрепите опору тёмно-бежевой осью с выступом и втулкой.|Hänge die Stütze an den blauen Schienenstift. Sichere das Lager mit einer dunkelbeigen Noppenachse und einer Buchse.",body,left)
seat(-1)
step("42-45", "Join two small frames end to end with blue pins and cap them with a red beam. Thread three black flexible links onto the 3L and 7L axles at the rear.|Koble to små rammer ende mot ende med blå pinner og lås med en rød bjelke. Tre tre svarte fleksible ledd på 3L- og 7L-akslingene bak.|Состыкуйте две малые рамки синими штифтами и закрепите красной балкой. Сзади наденьте три гибких звена на оси 3L и 7L.|Verbinde zwei kleine Rahmen hintereinander mit blauen Stiften und sichere sie mit einem roten Balken. Fädle hinten drei flexible schwarze Verbinder auf die 3L- und 7L-Achse.",12,under)
for z in (0,7):
    part(64179,G,(0,0,z))
for s in sides:
    rod(6558,U,(s,0,3),Z)
beam(3,(0,0,2),X,Z,R)
axle(7,(0,0,-2),X)
axle(3,(0,-1,-2),X)
for x in (-1,0,1):
    part(45590,B,(x,-1,-2),-Y,-Z)

step("46-47", "Turn over the body and fit the floor against the motor pins. Close both sides of the tail hinge with black cross blocks.|Snu kroppen og trykk bunnen på motorpinnene. Lukk begge sider av haleleddet med svarte kryssblokker.|Переверните корпус и наденьте основание на штифты мотора. Закрепите шарнир хвоста чёрными блоками с обеих сторон.|Drehe den Körper um und stecke den Boden auf die Motorstifte. Schließe beide Seiten des Schwanzgelenks mit schwarzen Querblöcken.",body,under)
for s in sides:
    part(32184,B,(3*s,-1,-2),X,Y)

step("48-49", "Build the other motor with its hub toward the tail. Reverse the tan and blue pin directions. Repeat the top bracket with the two red stops facing in.|Bygg den andre motoren med navet mot halen. Snu de beige og blå pinnene. Gjenta toppfestet med de røde stopperne innover.|Подготовьте второй мотор ступицей к хвосту. Разверните бежевый и синие штифты. Повторите верхнюю опору красными упорами внутрь.|Baue den anderen Motor mit der Nabe zum Schwanz. Kehre beige und blaue Stifte um. Wiederhole die obere Halterung mit den roten Anschlägen innen.",14,right)
hip(1)
step("50-53", "Fit the second motor against the floor and pin it to the rail. Add the dark tan axle with bush. Point both black links up towards the head. Align their cross holes with the 5L axle and add the pins.|Fest den andre motoren mot bunnen og til skinnen. Sett inn mørk beige aksling med bøssing. Pek begge svarte ledd opp mot hodet. Rett krysshullene inn etter 5L-akslingen og sett i pinnene.|Прикрепите второй мотор к основанию и рейке. Установите тёмно-бежевую ось со втулкой. Направьте оба чёрных рычага вверх к голове. Совместите крестовые отверстия с осью 5L и вставьте штифты.|Stecke den zweiten Motor an Boden und Schiene. Ergänze die dunkelbeige Achse mit Buchse. Richte beide schwarzen Laschen nach oben zum Kopf. Drehe die Kreuzlöcher passend zur 5L-Achse und setze die Stifte ein.",body,back)
seat(1)
# The short links and the cross block key onto the same 5L axle.
up = rocker
along = X.cross(rocker)
for s in sides:
    face(60483,B,bar+s*X,along,X)
    rod(2780,B,bar+1.5*s*X+along,X)

def flap(s):
    panel = 87086 if s<0 else 87080

    def lever(x, d, h=0):
        return bar+s*x*X+d*along+h*up

    # The panel's transverse holes at 40 and 60 LDU share the black
    # pin and pivot axle. Tan pins point their axle ends into the links.
    part(panel,B,lever(2,3),-s*up,-s*X)
    for x,h in ((2,0),(4,-1)):
        rod(3749,T,lever(x,3.5,h),along)
        face(32034,B,lever(x,5,h),along,X)
        axle(2,lever(x,6.5,h),along)
    part(32014,B,lever(4,8,-1),-X,-up)
    part(32013,B,lever(2,8),X,up)
    rod(3673,G,lever(3.5,8,-1),X)
    part(43093,U,lever(2.5,8),s*X,up)
    face(60483,B,lever(3,8),-up,X)


step("54-58", "Put two tan pins in short panel 2. Extend them with straight black connectors and red axles. Close the open end with angle connectors 1 and 6 and the short black liftarm. Attach by the switch.|Sett to beige pinner i kort panel 2. Forleng med rette svarte koblinger og røde akslinger. Lukk med vinkelkobling 1 og 6 og kort svart arm. Fest ved bryteren.|Вставьте два бежевых штифта в панель 2. Добавьте прямые чёрные соединители и красные оси. Замкните уголками 1 и 6 с коротким чёрным рычагом. Установите у датчика.|Stecke zwei beige Stifte in die kurze Schale 2. Verlängere mit geraden schwarzen Verbindern und roten Achsen. Schließe mit den Winkeln 1 und 6 und dem kurzen schwarzen Arm. Befestige die Einheit am Schalter.",16,(-.4,-1,.4))
flap(-1)
step("59-63", "Build the mirror image with panel 1 and mount it on the other side. Keep both paddles clear of the red button.|Speil delen med panel 1 og monter på motsatt side. La begge klaffene gå klar av den røde knappen.|Зеркально соберите узел с панелью 1 и закрепите с другой стороны. Оставьте зазор у красной кнопки.|Baue das Gegenstück mit Schale 1 und befestige es gegenüber. Lasse die rote Taste frei.",body,(.75,-1,-.25))
flap(1)


chapter("Front legs|Forbein|Передние лапы|Vorderbeine")
# Two holes across the knee form a 3:4:5 bend. The two 53-degree
# corners together give a 16.26 degree lean from vertical.
down = .96*Y+.28*Z
across = -.28*Y+.96*Z


def fore(s, x, n, k=0):
    return V(s*x,0,12+k)+n*down


def shoulder(s):
    face(32271,G,(s*6,0,6),Z,X)
    for z in (7,9):
        rod(2780,B,(s*5.5,0,z),X)
    for z in (10,12):
        rod(2780,B,(s*6.5,0,z),X)
    beam(9,fore(s,6,5,-2),down,X)
    beam(7,fore(s,7,3,-2),down,X)
    for n in (1,6,9):
        rod(2780,B,fore(s,6.5,n,-2),X)


def elbow(s):
    face(32271,G,fore(s,7,6),-down,-X)
    part(32062,R,(s*6.5,-1.6,13.2),X,-.8*Y+.6*Z)
    part(43093,U,fore(s,6.5,6),s*X,down)


def forepaw(s):
    beam(9,fore(s,6,5),down,X)
    for n in (2,7):
        rod(2780,B,fore(s,6.5 if n==2 else 5.5,n),X)
    rod(6558,U,fore(s,6,9),s*X)
    beam(3,fore(s,7,9,-1),Z,X,B)
    part(43093,U,fore(s,5.5,8),-s*X,down)
    wheel(s,fore(s,5,8),down)


def wheel(s, centre, diameter=Y):
    face("4185a",D,centre,s*X,diameter)
    # A vertex of the faceted tread meets the floor on all four tyres.
    face(2815,B,centre,s*X,cos(pitch)*Y-sin(pitch)*Z)


step("64-65", "Pin the grey bent shoulder in four places. Overlap a nine-hole and a seven-hole upright so the top hole of the longer one meets hole two of the shorter one. Leave three holes exposed below.|Fest fire pinner i den grå vinkelskulderen. Legg en stående nihullsbjelke og sjuhullsbjelke over hverandre slik at øverste hull i den lange møter hull to i den korte. La tre hull stå fri nederst.|Вставьте четыре штифта в изогнутое плечо. Совместите верхнее отверстие длинной стойки на девять отверстий со вторым на короткой стойке на семь отверстий. Оставьте три отверстия свободными снизу.|Bestücke den grauen Schulterwinkel mit vier Stiften. Lege einen Neuner- und einen Siebenerbalken so übereinander, dass das erste Loch des langen am zweiten Loch des kurzen liegt. Lasse unten drei Löcher frei.",18,right)
shoulder(1)
step("66-69", "Lock the two bends together with a short red axle. Add the second nine-hole upright and black toe beam. Stretch a tyre around the pulley and hold it with a blue axle pin.|Lås vinklene sammen med en kort rød aksling. Monter den andre nihullsbjelken og svart tåbjelke. Tre dekket rundt remskiven og fest med blå akselpinne.|Соедините два изгиба короткой красной осью. Добавьте вторую стойку на девять отверстий и чёрную планку лапы. Натяните шину на шкив и закрепите синей полуосью.|Verbinde beide Winkel mit einer kurzen roten Achse. Ergänze den zweiten Neunerbalken und die schwarze Fußleiste. Ziehe den Reifen auf die Riemenscheibe und stecke den blauen Achsstift ein.",18,left)
elbow(1)
forepaw(1)
step("70-71", "Mount the leg under the motor case. Put a grey corner block under each end of the 11-hole crossbar and join its first end to the leg.|Monter beinet under motorhuset. Fest en grå hjørneblokk under hver ende av tverrbjelken med 11 hull og koble den ene enden til beinet.|Установите лапу под корпусом мотора. Поставьте по угловому блоку снизу на концах поперечины на 11 отверстий и присоедините её к лапе.|Befestige das Bein unter dem Motorgehäuse. Stecke je einen grauen Eckblock unter beide Enden des Elferquerbalkens und verbinde ein Ende mit dem Bein.",body,under)
beam(11,(0,0,12),X,down)
for s in sides:
    part(55615,G,fore(s,5,1),-s*across,-down)

step("72-74", "Reverse the shoulder and pin pattern for the opposite leg. Join the seven- and nine-hole beams and secure the second bend with a red axle and blue axle pin.|Speil skulder og pinner for det andre beinet. Koble sammen sju- og nihullsbjelkene. Lås den andre vinkelen med rød aksling og blå akselpinne.|Зеркально установите плечо и штифты второй лапы. Соедините балки на семь и девять отверстий. Закрепите изгиб красной осью и синей полуосью.|Spiegle Schulter und Stiftmuster für das andere Bein. Verbinde Siebener- und Neunerbalken. Sichere den zweiten Winkel mit roter Achse und blauem Achsstift.",21,left)
shoulder(-1)
elbow(-1)
step("75-78", "Complete the outer upright and black toe. Fit the second pulley and tyre on the inside. Press the leg onto the case and the free end of the crossbar.|Fullfør ytre stolpe og svart tå. Monter den andre remskiven med dekk på innsiden. Trykk beinet mot huset og den frie enden av tverrbjelken.|Завершите стойку и чёрную планку. Установите второй шкив с шиной с внутренней стороны. Прижмите лапу к корпусу и свободному концу поперечины.|Ergänze die äußere Stütze und den schwarzen Fuß. Befestige die zweite Riemenscheibe mit Reifen innen. Stecke das Bein auf Gehäuse und freies Ende der Querstrebe.",body,left)
forepaw(-1)

chapter("Rear legs|Bakbein|Задние лапы|Hinterbeine")
def shin(s):
    beam(5,(s*6,6,2),Y,X)
    for y in (5,6,8):
        rod(2780,B,(s*6.5,y,2),X)
    face(60484,B,(s*7,6,2),Y,X)
    for z in (1,3):
        rod(43093,U,(s*6.5,8,z),-s*X)
    face(32009,W,(s*6,0,3),-Y,X)
    face(6629,B,(s*6,8,1),-Y,X)


def bridge(s):
    for z in (1,3):
        rod(2780,B,(s*6.5,3,z),X)
    face(60484,B,(s*7,5,2),-Y,X)


def hindpaw(s):
    rod(2780,B,(s*5.5,0,1),X)
    rod(43093,U,(s*5.5,0,-1),s*X)
    wheel(s,(s*5,7,2))
    rod(3749,T,(s*5.5,7,2),-s*X)


def lock(s):
    axle(4,(s*5.5,0,0),X)
    face(94925,G,(s*7,0,0),X)


step("79-81", "Put three pins in the five-hole beam. Use a black T with two blue axle pins to join the white double bend and the shorter black bend.|Sett tre pinner i femhullsbjelken. Bruk en svart T med to blå akselpinner for å koble den hvite doble vinkelen og den korte svarte vinkelen.|Вставьте три штифта в балку на пять отверстий. Соедините двойную белую и короткую чёрную изогнутые балки чёрной Т-балкой с двумя синими полуосями.|Setze drei Stifte in den Fünferbalken. Verbinde weißen Doppelwinkel und kürzeren schwarzen Winkel mit einem schwarzen T und zwei blauen Achsstiften.",23,right)
shin(1)
step("82-85", "Pin a second T across the upper holes. Fit the two hip pins toward the motor and a rubber-rimmed pulley inside the foot on a tan axle pin.|Sett en ny T over de øvre hullene. Vend de to hoftepinnene mot motoren og fest remskiven med dekk på innsiden av foten med beige akselpinne.|Закрепите вторую Т-балку сверху. Направьте два штифта бедра к мотору. Внутри лапы поставьте шкив с шиной на бежевую полуось.|Stecke ein zweites T über die oberen Löcher. Richte beide Hüftstifte zum Motor und setze die bereifte Riemenscheibe innen mit einem beigen Achsstift ein.",23,left)
bridge(1)
hindpaw(1)
step("86-87", "Press the leg onto the red hub. Fit a 16-tooth gear on a black 4L axle and push the axle through the centre.|Trykk beinet på det røde navet. Monter et tannhjul med 16 tenner på en svart 4L-aksling og skyv akslingen gjennom midten.|Установите лапу на красную ступицу. Наденьте шестерню на 16 зубьев на чёрную ось 4L и вставьте ось в центр.|Drücke das Bein auf die rote Nabe. Stecke ein 16er-Zahnrad auf eine schwarze 4L-Achse und schiebe die Achse durch die Mitte.",body,back)
lock(1)
step("88-92", "Mirror the five-hole spine and lower T for the other rear leg. Fit the white beam on the forward edge and the black beam behind it. Add the upper T.|Speil femhullsbjelken og den nedre T-en på det andre bakbeinet. Fest hvit bjelke foran og svart bak. Monter øvre T.|Зеркально соберите вторую заднюю лапу из балки на пять отверстий и нижней Т-балки. Поставьте белую балку спереди, чёрную сзади. Добавьте верхнюю Т-балку.|Spiegle den Fünferbalken und das untere T für das andere Hinterbein. Befestige den weißen Balken vorn und den schwarzen dahinter. Ergänze das obere T.",26,left)
shin(-1)
bridge(-1)
step("93-94", "Insert the hub pins inward and the last pulley with its tyre and tan axle pin. Check both rear pulleys face one another.|Sett inn navpinnene innover og den siste remskiven med dekk og beige akselpinne. Sjekk at remskivene vender mot hverandre.|Направьте штифты внутрь и установите последний шкив с шиной и бежевой полуосью. Проверьте, что задние шкивы обращены друг к другу.|Richte die Nabenstifte nach innen. Montiere die letzte Riemenscheibe mit Reifen und beigem Achsstift. Prüfe, dass die hinteren Scheiben einander zugewandt sind.",26,right)
hindpaw(-1)
step("95-98", "Mount and lock the other hip with its axle and gear. Plug a 25 cm lead into the first large motor. Bring the cable up beside the neck gears.|Monter og lås det andre hofteleddet med aksling og tannhjul. Koble en 25 cm-ledning til første store motor. Før ledningen opp ved siden av nakkegirene.|Установите второе бедро и зафиксируйте осью с шестернёй. Вставьте кабель 25 см в первый большой мотор и проведите вверх рядом с шестернями шеи.|Sichere das andere Hüftgelenk mit Achse und Zahnrad. Stecke ein 25-cm-Kabel an den ersten großen Motor und führe es neben den Halszahnrädern nach oben.",body,(-1,-.5,-.5))
lock(-1)


chapter("Head and colour sensor|Hode og fargesensor|Голова и датчик цвета|Kopf und Farbsensor")
# At the chosen head angle the short end of the white elbow runs
# 1.8 holes up the rail and 2.4 back, reaching the neck axle exactly.
long = .8*Y+.6*Z
out = -.6*Y+.8*Z
pivot = V(0,-6,14)


def neck(x, d, h=0):
    return pivot+x*X+(d+1.8)*long+(h+2.4)*out


def headrail(s):
    face(32348,W,neck(s*4,3),-long,X)
    part(4519,G,neck(s*3,3),X,long)
    rod(6558,U,neck(s*3,2),-s*X)
    rod(2780,B,neck(s*3.5,0),X)
    beam(13,neck(s*3,0),long,X)
    for d in (4,5):
        rod(6558,U,neck(s*3,d),s*X)
    for d in (-5,-4):
        rod(2780,B,neck(s*2.5,d),X)
    for t in sides:
        part(42003,D,neck(s*2,t*5),out,-t*long)
        # This version uses two short pin ends in the shallow EV3 sockets.
        # The axle half of the centre pin goes into the 42003 cross hole.
        rod(43093,U,neck(s*2,t*6,.5),-out)
        beam(3,neck(s*2,t*6,1),X,out,U if t < 0 else 2)
        for x in (1,3):
            rod(2780,B,neck(s*x,t*6,1.5),out)


def yoke(s):
    face(32140,R,neck(s*2,3,-3),out,X)


def strap(s):
    face(32449,B,neck(4.75*s,-.9,-1.2),.6*long+.8*out,X)


step("99-103", "Build the white bend with a 3L axle, blue pin and black pin. Add the 13-hole rail, both pin pairs, red elbow and end blocks. Our version replaces the red stops. Insert a blue axle pin into each end block, axle end first. Put a 3-hole beam on each pin, blue by the black pair and green by the blue pair. Add two black pins per beam.|Sett en 3L-aksling, en blå og en svart pinne i den hvite vinkelen. Monter skinnen med 13 hull, begge pinneparene, rød vinkel og endeblokker. Vi erstatter de røde stoppinnene. Sett en blå akselpinne med akselenden først i hver endeblokk. Fest en trehullsbjelke på hver pinne, blå ved det svarte paret og grønn ved det blå. Sett to svarte pinner i hver bjelke.|Вставьте ось 3L, синий и чёрный штифты в белый уголок. Добавьте рейку на 13 отверстий, обе пары штифтов, красный уголок и концевые блоки. Вместо красных упоров вставьте в каждый блок синий штифт осевой частью вперёд. На каждый штифт наденьте балку на три отверстия, синюю у чёрной пары и зелёную у синей. Добавьте по два чёрных штифта.|Stecke eine 3L-Achse, einen blauen und einen schwarzen Stift in den weißen Winkel. Ergänze Dreizehnerschiene, beide Stiftpaare, roten Winkel und Endblöcke. Wir ersetzen die roten Anschläge. Stecke je einen blauen Achsstift mit dem Achsende voran in die Endblöcke. Setze einen Dreierbalken auf jeden Stift, blau am schwarzen Paar und grün am blauen. Ergänze je zwei schwarze Stifte.",29,left)
headrail(1)
yoke(1)
step("104-105", "Slide a bush, the colour sensor and another bush onto a 5L axle between the two red elbows. Aim the lens toward the end nearest the blue pins.|Tre en bøssing, fargesensoren og en bøssing til på en 5L-aksling mellom de røde vinklene. Vend linsen mot enden med blå pinner.|Между красными уголками на ось 5L наденьте втулку, датчик цвета и ещё одну втулку. Направьте линзу к концу с синими штифтами.|Schiebe eine Buchse, den Farbsensor und eine zweite Buchse auf eine 5L-Achse zwischen den roten Winkeln. Richte die Linse zum Ende mit den blauen Stiften.",29,(-.36,1,.8))
yoke(-1)
part(32073,G,neck(0,3,-3),X,long)
for s in sides:
    face(6590,G,neck(s,3,-3),X,long)
part(95650,G,neck(0,3,-3),-X,-out)
step("106-108", "Fit the white bend over the neck axle. Cover its short arm with a thin black four-hole beam. Plug a second 25 cm lead into the other large motor.|Tre den hvite vinkelen på nakkeakslingen. Dekk kortarmen med en tynn svart firehullsbjelke. Sett en ny 25 cm-ledning i den andre store motoren.|Установите белую изогнутую балку на ось шеи. Накройте короткое плечо тонкой чёрной балкой на четыре отверстия. Подключите второй кабель 25 см к другому большому мотору.|Setze den weißen Winkel auf die Halsachse. Decke den kurzen Arm mit einem dünnen schwarzen Viererbalken ab. Stecke ein zweites 25-cm-Kabel in den anderen großen Motor.",body,right)
strap(1)
step("109-113", "Mirror the white bend, 13-hole rail, pin pairs and end blocks. Repeat our short mounts. Press each blue axle pin into the block, fit the blue and green 3-hole beams and leave two black pins pointing out of each.|Speil den hvite vinkelen, skinnen med 13 hull, pinneparene og endeblokkene. Gjenta de korte festene våre. Trykk de blå akselpinnene inn i blokkene, sett på blå og grønn trehullsbjelke og la to svarte pinner peke ut fra hver.|Зеркально соберите уголок, рейку на 13 отверстий, пары штифтов и концевые блоки. Повторите наши короткие крепления. Вставьте синие осевые штифты в блоки, добавьте синюю и зелёную балки на три отверстия и выведите по два чёрных штифта наружу.|Spiegle weißen Winkel, Dreizehnerschiene, Stiftpaare und Endblöcke. Wiederhole unsere kurzen Halter. Setze die blauen Achsstifte in die Blöcke, stecke den blauen und grünen Dreierbalken auf und lasse jeweils zwei schwarze Stifte herausragen.",32,right)
headrail(-1)
step("114-117", "Join the second rail to the neck and the free red elbow. Add the thin black beam, then two blue pins per side pointing out. Run a 25 cm lead from the colour sensor up between the rails.|Koble den andre skinnen til nakken og den frie røde vinkelen. Monter tynn svart bjelke og to blå pinner utover på hver side. Før 25 cm-ledningen fra fargesensoren opp mellom skinnene.|Соедините вторую рейку с шеей и свободным красным уголком. Добавьте тонкую чёрную балку и по два синих штифта наружу с каждой стороны. Поднимите кабель 25 см от датчика цвета между рейками.|Verbinde die zweite Schiene mit Hals und freiem roten Winkel. Ergänze den dünnen schwarzen Balken und je zwei blaue Stifte nach außen. Führe ein 25-cm-Kabel vom Farbsensor zwischen den Schienen hoch.",body,(-.5,-1,1))
strap(-1)
for s in sides:
    for d in (-3,-2):
        rod(6558,U,neck(4*s,d),s*X)

chapter("EV3 and ears|EV3 og ører|EV3 и уши|EV3 und Ohren")
step("118-120", "Seat the rechargeable battery in the EV3. Fit the brick to the eight short black pins with the display above the keypad. Connect the medium motor to C and the colour sensor to 4.|Sett det oppladbare batteriet i EV3. Fest klossen på de åtte korte svarte pinnene med skjermen over tastene. Koble den mellomstore motoren til C og fargesensoren til 4.|Установите аккумулятор в EV3. Закрепите блок на восьми коротких чёрных штифтах экраном выше клавиш. Подключите средний мотор к C, датчик цвета к 4.|Setze den Akku in den EV3 ein. Befestige den Stein an den acht kurzen schwarzen Stiften, mit der Anzeige über den Tasten. Verbinde den mittleren Motor mit C und den Farbsensor mit 4.",body,left)
part("95646c01",W,neck(0,0,6),-X,-out)


def temple(s):
    for d in (-2.5,4.5):
        part(41678,B,neck(s*4,d,1),long,-X)
    rod(2780,B,neck(4.5*s,-4,4),X)
    face(32526,W,neck(s*5,-4,4),-out,X)


def ear(s):
    # Looking from the front, the second panel is the mirror of the first.
    knuckle = neck(5*s,-4,6)
    part(64392 if s==1 else 64682,B,knuckle+s*X+across-down,-X,across)
    part(87082,G,knuckle,down,X)
    rod(62462,G,knuckle+1.5*down,down)
    rod(3673,G,knuckle-.5*s*X,X)


step("121-123", "Plug the second large motor into D. Add two black split blocks, a short black pin and a white L beside the EV3. Keep the cable outside the neck gears.|Koble den andre store motoren til D. Sett to svarte delte blokker, en kort svart pinne og en hvit L ved EV3. Hold ledningen unna nakkegirene.|Подключите второй большой мотор к D. Рядом с EV3 установите два чёрных разрезных блока, короткий чёрный штифт и белую Г-образную балку. Отведите кабель от шестерён шеи.|Schließe den zweiten großen Motor an D an. Setze zwei schwarze geteilte Blöcke, einen kurzen schwarzen Stift und einen weißen L-Balken neben den EV3. Halte das Kabel von den Halszahnrädern fern.",body,right)
temple(1)
step("124-125", "Fit the grey pin with a centre hole inside panel 17. Slide on the round sleeve, insert the short grey pin through the centre hole and hang the first ear at the screen corner.|Sett den grå pinnen med midthull i panel 17. Tre på den runde hylsen, sett den korte grå pinnen i midthullet og heng første øre ved skjermhjørnet.|В панель 17 вставьте серый штифт с отверстием посередине. Наденьте круглую муфту и вставьте короткий серый штифт в отверстие. Подвесьте первое ухо у угла экрана.|Stecke den grauen Stift mit Mittelloch in Schale 17. Schiebe die runde Hülse auf und stecke den kurzen grauen Stift ins Mittelloch. Hänge das erste Ohr an der Bildschirmecke ein.",body,(1,-.3,1))
ear(1)
step("126-130", "Connect the touch sensor to 1 with a 25 cm lead. Plug the first large motor into A. Repeat the two black blocks, pin and white L on the other side.|Koble trykksensoren til 1 med 25 cm-ledning. Koble første store motor til A. Speil de to svarte blokkene, pinnen og den hvite L-en.|Кабелем 25 см подключите датчик касания к 1. Подключите первый большой мотор к A. Повторите два чёрных блока, штифт и белую Г-образную балку с другой стороны.|Schließe den Tastsensor mit einem 25-cm-Kabel an 1 an. Verbinde den ersten großen Motor mit A. Wiederhole die beiden schwarzen Blöcke, den Stift und den weißen L-Balken gegenüber.",body,left)
temple(-1)
step("131-134", "Build the matching ear with panel 18, centre-hole pin, sleeve and short grey pin. Hang it beside the display. Put the bone in front. Compare the resting head angle with the checked position on the final LEGO page.|Bygg det andre øret med panel 18, pinne med midthull, hylse og kort grå pinne. Heng det ved skjermen. Legg beinet foran og sammenlign hodevinkelen med den avmerkede stillingen på siste LEGO-side.|Соберите второе ухо из панели 18, штифта с отверстием, муфты и короткого серого штифта. Подвесьте рядом с экраном. Положите косточку впереди. Сравните наклон головы с отмеченным положением на последней странице LEGO.|Baue das zweite Ohr mit Schale 18, Stift mit Mittelloch, Hülse und kurzem grauen Stift. Hänge es neben die Anzeige. Lege den Knochen davor und vergleiche die Kopfneigung mit der markierten Stellung auf der letzten LEGO-Seite.",1,(-.8,-.4,1))
ear(-1)

book.save()
# Both Education models have their own manual. Load this one locally.
from runpy import run_path
run_path(str(book.root / "manual.py"))["write"](book)
