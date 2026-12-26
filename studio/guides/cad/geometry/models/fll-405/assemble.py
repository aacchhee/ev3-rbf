"""Independent teaching chassis. 20 LDU per stud, +Z to the nose and +Y down."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import basis
from fieldguide import build

title = "Open Differential · Francesco 405 · workshop variant"
url = "https://www.fllcasts.com/materials/405-francesco-simple-lego-ev3-car-with-differential-rear-wheel-drive"
steps = []
sides = (-1, 1)
normal = [1, -.72, .68]
low = [-1, .64, .58]

def p(pid, c, x, y, z, rotation="xyz"):
    a,b,k,d,e,f,g,h,i = matrix = basis(rotation) if isinstance(rotation,str) else rotation
    assert abs(a*(e*i-f*h) + b*(f*g-d*i) + k*(d*h-e*g) - 1) < 1e-7
    return (pid,c,x,y,z,matrix)

def step(rows, words, eye=normal, detail=None, other=low):
    first = sum(len(s["parts"]) for s in steps)
    entry = dict(parts=rows, eye=eye, text=words.split("|"), source="Original EV3 workshop variant · " + title)
    assert len(entry["text"]) == 4
    if detail is not None:
        entry.update(focus=list(detail)+list(range(first,first+len(rows))), detail_eye=other)
    steps.append(entry)
    return list(range(first,first+len(rows)))

def turn(matrix, deg, axis):
    # Index only the parts that turn together. The motor case stays fixed.
    import math
    c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg))
    r=(c,0,s,0,1,0,-s,0,c) if axis=="y" else (c,-s,0,s,c,0,0,0,1)
    m=basis(matrix)
    return tuple(sum(r[3*i+k]*m[3*k+j] for k in range(3)) for i in range(3) for j in range(3))

def hub(d):
    return "Zyx" if d>0 else "zyX"

def wheel(x,z):
    return [p(pid,c,d*x,0,z,hub(d)) for d in sides for pid,c in [(56908,71),(41897,0)]]

# Exposed differential in a removable two-frame cage.
case = step([p(62821,72,0,0,0,"Zyx")],
    "Lay the 28-tooth differential on its side. Keep the opening accessible for the three small gears.|Legg differensialen med 28 tenner på siden. La åpningen være tilgjengelig for de tre små tannhjulene.|Положите дифференциал с 28 зубьями на бок. Оставьте окно открытым для трёх шестерён.|Lege das Differential mit 28 Zähnen auf die Seite. Halte die Öffnung für die drei kleinen Räder frei.")
bevel = step([p(6589,19,0,-17,0,turn("xZy",15,"y"))]+[p(6589,19,17*d,0,0,hub(-d)) for d in sides],
    "Seat the 12-tooth bevel on the carrier stud. Turn it half a tooth to mesh. Face the two side gears inward. Hold both crosses in line.|Sett et 12-tanns konisk hjul på tappen. Drei det en halv tann til inngrep. Vend sidehjulene innover og hold kryssene på linje.|Наденьте коническую шестерню на 12 зубьев на палец. Сместите её на ползуба для зацепления. Направьте боковые шестерни внутрь, совместив оси крестов.|Stecke ein Kegelrad mit 12 Zähnen auf den Zapfen. Drehe es zum Eingriff um einen halben Zahn. Richte beide Seitenräder nach innen und die Kreuzlöcher fluchtend aus.",[.4,-1,.55],case)
frame = step([p(64179,71,0,0,0),p(32269,0,0,0,40,turn("xyz",9,"z")),p(4519,71,0,0,60,turn("zyX",9,"z"))],
    "Lower the differential into the 5×7 frame. Mesh the 20-tooth gear in the front gap before adding its axle. Feed a 3L axle through the front wall into the gear.|Legg differensialen i 5×7-rammen. La hjulet med 20 tenner gripe inn foran. Før en 3L-aksel gjennom fronten inn i hjulet.|Опустите дифференциал в рамку 5×7. Введя переднее колесо с 20 зубьями в зацепление, проденьте ось 3L через переднюю стенку в колесо.|Senke das Differential in den 5×7-Rahmen. Lass das Rad mit 20 Zähnen vorn eingreifen. Schiebe eine 3L-Achse durch die Vorderwand ins Rad.",[.35,-1,.7],case+bevel)
ends = step([p(44294,71,d*80,0,0) for d in sides]+[p(3713,71,d*x,0,0,hub(d)) for d in sides for x in (60,80)],
    "Insert one 7L output on each side, stopping short of the centre. Fit two bushes on each shaft. Check the side gears remain seated.|Sett inn én 7L-aksel fra hver side, uten å nå midten. Sett to bøssinger på hver. Se at sidehjulene sitter.|Вставьте оси 7L с обеих сторон, не доходя до центра. Наденьте по две втулки и проверьте посадку боковых шестерён.|Führe je eine 7L-Achse von außen bis kurz vor die Mitte. Setze je zwei Buchsen auf. Prüfe den Sitz der Seitenräder.",[1,-.7,-.5],case+bevel+frame)
guide = step([p(2780,0,d*20,0,70,"zyX") for d in sides],
    "Set two black pins beside the input, pointing forwards. The axle must project just as far as the pins.|Sett to svarte pinner på hver sin side av inngangen. Akselen skal stikke like langt frem som pinnene.|По бокам входного вала установите два чёрных штифта. Ось должна выступать на ту же длину.|Stecke zwei schwarze Stifte neben die Eingangswelle. Die Achse soll so weit vorstehen wie die Stifte.",[.5,-.4,1],frame)
rear = step([p(99455,15,0,0,70)],
    "Turn the motor output by hand to match the shaft. Slide the medium motor onto the shaft and both pins. Keep the window clear for checking the 20:28 gear pair.|Drei motorutgangen for hånd til den passer på akselen. Skyv den mellomstore motoren på akselen og begge pinnene. Hold åpningen fri for kontroll av tannhjulene 20:28.|Вручную совместите выход среднего мотора с осью. Наденьте мотор на ось и оба штифта. Оставьте окно открытым для осмотра пары шестерён 20:28.|Drehe den Motorabtrieb von Hand passend zur Achse. Setze den mittleren Motor auf die Achse und beide Stifte. Halte die Öffnung zum Prüfen des Zahnradpaars 20:28 frei.",low,guide+frame)
lock = step([p(2780,0,d*50,y,z) for d in sides for y in (0,-200) for z in (-40,40)]+[p(64179,71,0,-200,0)],
    "Prepare a second flat frame above the first. Fit two outward pins on each long edge of both frames. Keep the centre holes free.|Legg en ny ramme flatt over den første. Sett to pinner utover på hver langside i begge rammene. Hold midthullene åpne.|Подготовьте вторую горизонтальную рамку над первой. На каждой длинной стороне обеих рамок установите по два штифта наружу, оставив центры свободными.|Lege einen zweiten flachen Rahmen über den ersten. Setze an jeder Längsseite beider Rahmen zwei Stifte nach außen. Lasse die Mitte frei.",[-1,-.6,-.6],frame)
posts = step([p(32525,71,d*60,-100,z,"zxy") for d in sides for z in (-40,40)],
    "Join the frames with four upright 11L beams. Press the posts on from outside. Count all eight corner pins. Keep the wheels off until both sides are braced.|Koble rammene med fire stående 11L-bjelker. Trykk dem på utenfra. Tell alle åtte hjørnepinner. Vent med hjulene til begge sider er avstivet.|Соедините рамки четырьмя стойками 11L. Наденьте их снаружи на все восемь угловых штифтов. Отложите колёса до установки обоих раскосов.|Verbinde die Rahmen mit vier 11L-Stützen. Drücke sie von außen auf alle acht Eckstifte. Montiere die Räder erst nach den beiden Streben.",normal,lock)
# Holes 1 and 6 of a 7L form the hypotenuse of a 3-4-5 triangle.
brace = step([p(2780,0,d*70,y,z) for d in sides for y,z in [(-100,-40),(-160,40)]]+
    [p(32524,71,d*80,-136,8,(0,1,0,-.8,0,-.6,-.6,0,.8)) for d in sides],
    "Count from the bottom. Pin an outside 7L brace from hole 6 of the rear post to hole 9 of the front post. Use holes 1 and 6 of the brace. Repeat on the other side.|Tell nedenfra. Fest en 7L-skråstøtte utvendig fra hull 6 i bakre stolpe til hull 9 i fremre stolpe. Bruk hull 1 og 6 i støtten. Gjenta på motsatt side.|Считайте снизу. Поставьте снаружи раскос 7L от отверстия 6 задней стойки до отверстия 9 передней. Используйте отверстия 1 и 6 раскоса. Повторите с другой стороны.|Zähle von unten. Verbinde außen Loch 6 der hinteren Stütze mit Loch 9 der vorderen. Nutze Loch 1 und 6 der 7L-Strebe. Wiederhole das auf der anderen Seite.",[-1,-.25,.25],posts,[1,-.25,-.25])
step(wheel(110,0)+[p(3713,71,d*140,0,0,hub(d)) for d in sides],
    "Add the rear wheels with their recesses out. Secure each output with its own bush. Leave the inspection window open.|Sett på bakhjulene med fordypningene ut. Lås hver utgang med en egen bøssing. Hold inspeksjonsåpningen fri.|Установите задние колёса выемками наружу. Закрепите каждую полуось отдельной втулкой. Оставьте окно для осмотра.|Setze die Hinterräder mit den Vertiefungen nach außen auf. Sichere jede Achse einzeln. Halte das Sichtfenster frei.",normal,ends)
rails = step([p(2780,0,d*40,-210,z,"yXz") for d in sides for z in (-60,60)]+[p(32278,15,d*40,-220,80) for d in sides],
    "Fit the white rails onto the top frame using holes 1 and 7 from the rear. Both long ends project forwards.|Sett de hvite vangene på topprammen med hull 1 og 7 bakfra. Begge langendene peker fremover.|Закрепите белые балки на верхней рамке через отверстия 1 и 7 от заднего края. Длинные концы смотрят вперёд.|Stecke die weißen Träger mit Loch 1 und 7 von hinten auf den oberen Rahmen. Beide langen Enden zeigen nach vorn.",normal,lock)
lap = step([p(2780,0,d*40,-210,z,"yXz") for d in sides for z in (160,220)]+[p(40490,71,d*40,-200,240) for d in sides],
    "Lap a 9L beam underneath each rail. Lock holes 1 and 4 of the new beams. Keep both front ends level.|Legg en 9L-bjelke under hver vange. Fest hull 1 og 4 i de nye bjelkene. Hold fronten i vater.|Добавьте снизу балки 9L. Скрепите через отверстия 1 и 4 новых балок. Выровняйте передние концы.|Lege unter jeden Träger einen 9L-Balken. Verbinde Loch 1 und 4 der neuen Balken. Richte die vorderen Enden waagerecht aus.",low,rails)
F = 460
motor = step([p(95658,15,0,-140,F,"Yxz")],
    "Turn the large steering motor so its hub axis is vertical. Point the socket towards the rear drive.|Snu den store styremotoren slik at navaksen står loddrett. Vend kontakten mot bakhjulsdriften.|Разверните большой рулевой мотор осью вертикально. Направьте разъём к заднему приводу.|Stelle die Achse des großen Lenkmotors senkrecht. Die Buchse zeigt zum Heckantrieb.",low,[])
ties = step([p(32316,71,0,-220,z,"Zyx") for z in (280,320)]+[p(2780,0,d*40,-210,320,"yXz") for d in sides]+[p(6558,1,d*40,-220,280,"yXz") for d in sides],
    "Bridge the extensions at holes 7 and 9 with two 5L beams. Leave both middle holes free for the fork.|Koble forlengelsene i hull 7 og 9 med to 5L-bjelker. La begge midthullene være åpne til gaffelen.|Соедините удлинители в отверстиях 7 и 9 двумя балками 5L. Оставьте середины свободными для вилки.|Verbinde die Verlängerungen an Loch 7 und 9 mit zwei 5L-Trägern. Lasse beide Mittellöcher für die Gabel frei.",normal,lap)
stops = step([p(44294,71,0,-180,z,"yXz") for z in (280,320)]+[p(3713,71,0,y,z,"xzY") for z in (280,320) for y in (-240,-200,-180,-140)],
    "Fit a bush flush on top of each 7L axle. Feed down through each bridge, two spacer bushes, the upper fork cheek, a bush and the lower cheek. Check that the upper stops seat on the bridges.|Sett en bøssing i flukt med toppen av hver 7L-aksel. Tre ned gjennom broen, to bøssinger, øvre gaffelside, én bøssing og nedre gaffelside. Kontroller at de øvre bøssingene hviler på broene.|Установите втулку заподлицо с верхним концом каждой оси 7L. Проденьте ось вниз через перемычку, две втулки, верхнюю щёку вилки, втулку и нижнюю щёку. Проверьте упор сверху.|Stecke je eine Buchse oben bündig auf die 7L-Achsen. Führe sie durch Brücke, zwei Buchsen, obere Gabelwange, Buchse und untere Wange. Prüfe, dass die oberen Buchsen auf den Brücken sitzen.",low,motor+ties,[1,-.7,.55])
pins = step([p(2780,0,d*40,-230,40,"yXz") for d in sides]+
    [p(32524,71,0,-240,40,"Zyx")]+[p(32523,4,d*40,-240,280,"Zyx") for d in sides]+[p(2780,0,d*20,-250,z,"yXz") for d in sides for z in (40,280)],
    "Fit a 7L rear crossbar. Put one red 3L beam on each exposed front pin using its middle hole. Leave the stop between them. Fit the four upward pins one hole in from the rails.|Fest en 7L-tverrbjelke bak. Sett midten av hver røde 3L-bjelke på en utstikkende pinne foran. La stoppet stå mellom dem. Sett de fire pinnene opp ett hull innenfor vangene.|Поставьте сзади поперечину 7L. Спереди наденьте красные балки 3L средними отверстиями на выступающие штифты. Оставьте упор между ними. Вставьте четыре штифта вверх на одно отверстие ближе к центру от лонжеронов.|Setze hinten einen 7L-Querträger ein. Stecke vorn je einen roten 3L-Träger mit dem mittleren Loch auf den freien Stift. Lass den Anschlag dazwischen. Setze die vier Stifte ein Loch innerhalb der Längsträger nach oben ein.",normal,rails+ties+stops)
# The whole crosshead turns. The front shaft runs in three round bores.
cross = step([p(32184,0,x,0,F+20,"yzx") for x in (-40,0,40)],
    "Line up the three black blocks. The round bores face the wheels and the cross bores stand upright.|Still de tre svarte blokkene på linje. Vend de runde hullene mot hjulene og krysshullene opp.|Выровняйте три чёрных блока. Круглые отверстия смотрят к колёсам, крестообразные вверх.|Richte die drei schwarzen Blöcke aus. Runde Löcher zeigen zu den Rädern, Kreuzlöcher nach oben.",low,[])
joint = step([p(43093,1,x,10,z,"Yxz") for x in (-40,0,40) for z in (F,F+40) if (x,z)!=(0,F)]+
    [p(32316,71,0,20,z,"Zyx") for z in (F,F+40)],
    "Push the round ends of five blue pins down into the two 5L ties. Leave the rear centre hole empty. Lift the ties and seat the upper cross ends in the black blocks.|Trykk de runde endene av fem blå pinner ned i de to 5L-bjelkene. La midthullet bak stå åpent. Løft bjelkene og trykk kryssendene inn i de svarte klossene.|Вставьте круглые концы пяти синих штифтов сверху в две балки 5L. Оставьте свободным среднее отверстие задней балки. Поднимите балки и вдавите крестообразные концы в чёрные блоки.|Drücke die runden Enden der fünf blauen Stifte von oben in die beiden 5L-Querträger. Lass das hintere Mittelloch frei. Hebe die Träger an und drücke die Kreuzenden in die schwarzen Blöcke.",low,cross,[.4,1,-.5])
steer = step([p(3737,0,0,-50,F,"yXz")]+[p(3713,71,0,y,F,"xzY") for y in (-100,-80,-60,-40,-20,40)],
    "Pass the vertical 10L axle through the empty hole and the central cross. Fit the spacers shown, then insert the top into the output. Centre the crosshead.|Før den loddrette 10L-akselen gjennom det åpne hullet og krysset. Sett på avstandsstykkene som vist. Før toppen inn i motoren og rett opp hjulholderen.|Проденьте вертикальную ось 10L через свободное отверстие и крест. Установите проставки по рисунку. Вставьте верхний конец в мотор и выровняйте поперечину.|Führe die senkrechte 10L-Achse durch das freie Loch und das Kreuz. Setze die gezeigten Abstandhalter auf. Stecke das obere Ende in den Motor und richte den Querträger gerade aus.",[.9,.22,1],cross+joint+motor,[1,.06,.3])
swivel = step([p(3708,0,0,0,F+20)]+[p(3713,71,d*60,0,F+20,hub(d)) for d in sides],
    "Run the 12L axle through all three round holes. Add a full bush outside each bearing. Check that the axle can rotate.|Tre 12L-akselen gjennom de tre runde hullene. Sett en hel bøssing utenfor hvert lager. Kontroller fri rotasjon.|Проведите ось 12L через три круглых отверстия. Добавьте полные втулки у внешних опор. Проверьте свободное вращение.|Führe die 12L-Achse durch die drei runden Löcher. Schiebe außen je eine ganze Buchse auf. Prüfe den freien Lauf.",[1,.55,1],cross+joint)
step(wheel(90,F+20)+[p("32123b",14,d*115,0,F+20,hub(d)) for d in sides],
    "Fit both front tyres and rims, recesses out. Use a yellow half bush outside each rim sleeve. Allow slight end play. Both wheels turn together on this axle.|Sett på begge forhjul med fordypningene ut. Bruk gule halvbøssinger utenfor navene med litt slakk. Hjulene roterer sammen.|Поставьте передние колёса выемками наружу. Установите снаружи жёлтые полувтулки с небольшим зазором. Оба колеса вращаются вместе.|Setze die Vorderräder mit den Vertiefungen nach außen auf. Lasse an den äußeren gelben Halbbuchsen etwas Spiel. Beide Räder drehen gemeinsam.",normal,swivel,[-1,-.17,.38])
step([p(95646,15,0,-340,160)],
    "Route the leads above the frame. Lower the EV3 onto all four pins with the display clear. Leave slack at every plug.|Før kablene over rammen. Senk EV3 ned på alle fire pinnene med fri skjerm. La det være slakk ved pluggene.|Проведите кабели над рамой. Опустите EV3 на четыре штифта, оставив экран открытым. Не натягивайте кабели у разъёмов.|Führe die Kabel über den Rahmen. Senke den EV3 auf alle vier Stifte. Halte die Anzeige frei und lasse an jedem Stecker Spiel.",[-1,-.68,.75],pins,[.7,1,-.5])
build(__file__,title,"ev3-rbf contributors · concept credit FLLCasts",url,steps,
      cover=[1,-.67,.85],front=[.12,-.2,1],back=[-.12,-.2,-1],underside=[.24,1,.16])
