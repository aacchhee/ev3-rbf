"""Sebastian, measured from the EV3 output end. Original geared rocker adaptation."""
from math import sqrt, hypot, cos, sin, radians
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import basis
from fieldguide import build

source = "https://www.fllcasts.com/materials/746-sebastian-a-crab-robot-built-with-lego-mindstorms-ev3"
steps = []
sides = (-1, 1)
# Axis positions in LDraw units. Look from +Z at the A–D end for all six legs.
stations = ((140, 1), (-20, 1), (-140, -1))
front, oblique, low = [.05, -.12, 1], [.82, -.48, 1], [.45, .67, 1]


def part(pid, col, x, y, z, axes='xyz'):
    return pid, col, x, y, z, basis(axes) if isinstance(axes, str) else axes


def add(eye, parts, en, nb, ru, de, focus=None, angle=None):
    old = sum(len(s['parts']) for s in steps)
    ids = list(range(old, old + len(parts)))
    row = dict(eye=eye, parts=parts, text=[en, nb, ru, de],
               source='Six-legged rocker · original design inspired by FLLCasts 746')
    if focus is not None:
        row.update(focus=focus + ids, detail_eye=angle or eye)
    steps.append(row)
    return ids


def span(pid, colour, a, b, z, length):
    # Local Z runs between the end holes. Local Y runs through the holes.
    vx, vy = b[0] - a[0], b[1] - a[1]
    assert abs(hypot(vx, vy) - 20 * (length - 1)) < 1e-6
    x, y = vx / hypot(vx, vy), vy / hypot(vx, vy)
    return part(pid, colour, (a[0]+b[0])/2, (a[1]+b[1])/2, z,
                (y, 0, x, -x, 0, y, 0, -1, 0))


rails = add([.4, -.9, 1],
    [part(32278, 15, d*60, -40, 0) for d in sides] +
    [part(2780, 0, d*60, -30, z, 'yXz') for d in sides for z, _ in stations],
    "Start the six-legged rocker. Lay the two 15L rails six holes apart. Place three pins under each rail, at holes 1, 9 and 15 from the output end.",
    "Start med rammen til de seks beina. Legg de to 15L-bjelkene med seks hulls avstand. Sett pinner under hver bjelke i hull 1, 9 og 15 fra motorportene.",
    "Начните со схемы для шести ног. Разнесите балки 15L на шесть шагов. Вставьте штифты снизу в отверстия 1, 9 и 15 от края с портами моторов.",
    "Beginne mit dem Rahmen für sechs Beine. Lege die 15L-Träger sechs Lochabstände auseinander. Setze von unten Stifte in Loch 1, 9 und 15 ab der Motorseite.")
ties = add(low,
    [part(32525, 71, 0, -20, z, 'Zyx') for z, _ in stations],
    "Fit three 11L ties. Pin through the third hole from each end. The middle tie sits one hole behind the centre.",
    "Fest tre 11L-tverrbjelker i tredje hull fra hver ende. Den midterste ligger ett hull bak midten.",
    "Поставьте три поперечины 11L на третьи отверстия от краёв. Средняя балка смещена на один шаг назад.",
    "Stecke die drei 11L-Querträger auf die jeweils dritten Löcher von außen. Der mittlere Träger sitzt ein Loch hinter der Mitte.", rails)
seats = add([-.62, .75, 1],
    [part(43093, 1, d*x, -10, z, 'yXz') for d in sides for z, _ in stations for x in (80,40)] +
    [part(6536, 71, d*x, 0, z, 'yxZ' if d > 0 else 'yXz') for d in sides for z, _ in stations for x in (80,40)],
    "Use holes 2 and 4 from each end of all three crossbars. Insert blue pins with the axle ends down. Fit the blocks with their eyes pointing out under holes 1 and 3.",
    "Bruk hull 2 og 4 fra hver ende av alle tre tverrbjelkene. Sett blå pinner med akselendene ned. Fest klossene med hullene utover under hull 1 og 3.",
    "Вставьте синие штифты полуосями вниз в отверстия 2 и 4 от обоих краёв каждой из трёх перекладин. Наденьте блоки, развернув проушины наружу под отверстиями 1 и 3.",
    "Nutze an allen drei Querträgern Loch 2 und 4 von jedem Ende. Setze die blauen Stifte mit den Achsenden nach unten ein. Richte die Ösen der Verbinder nach außen unter Loch 1 und 3.",
    ties, [.2, .4, -1])
braces = add(low,
    [part(32526, 71, d*100, 80, z-20*h, 'XZY' if d>0 else 'xzY') for d in sides for z, h in stations] +
    [part(2780, 0, d*60, 0, z-10*h, 'zxy') for d in sides for z,h in stations] +
    [part('32556a', 19, d*100, 0, z, 'zxy' if h == 1 else 'ZxY') for d in sides for z, h in stations],
    "Fit six L hangers with short arms pointing in. Place them inside the end pairs and on the input side of the middle pair. Lock the inner tip with a black pin and the elbow with a tan pin. Leave one tan module for the moving link.",
    "Monter seks L-vinkler med korte armer inn. Sett dem innenfor endeparene og mot inngangene i midten. Fest innertuppen med en svart pinne og hjørnet med en beige. La ett hakk stå ut til staget.",
    "Прикрепите шесть уголков короткими плечами внутрь. На концах ставьте их изнутри, в центре со стороны входных портов. Закрепите короткий конец чёрным штифтом, угол бежевым. Оставьте один шаг под тягу.",
    "Montiere sechs Winkel mit den kurzen Schenkeln oben nach innen. An den Enden liegen sie innen, in der Mitte auf der Eingangsseite. Sichere die innere Spitze mit Schwarz und die Ecke mit Beige. Lass ein Modul für die Schwinge frei.",
    seats[12:], [-1, .35, .55])
hang = add([.65, .45, .95],
    [part(43093, 1, d*60, -30, z+20, 'yXz') for d in sides for z in (60, 20)] +
    [part(6536, 71, d*60, -20, z+20, 'yZX') for d in sides for z in (60, 20)] +
    [part(2780, 0, d*50, -20, z) for d in sides for z in (60, 20)],
    "Fit blue axle pins in holes 4 and 6 of both rails. Keep the four blocks loose. Point their round eyes one hole back. Push black pins into the eyes from inside.",
    "Sett blå akselpinner i hull 4 og 6 på begge bjelkene. Hold de fire festene løse. Vend de runde hullene ett hakk bak og sett inn svarte pinner fra innsiden.",
    "Вставьте синие полуоси со штифтами в отверстия 4 и 6 обеих балок. Четыре блока пока не крепите. Направьте проушины на шаг назад. Вставьте чёрные штифты изнутри.",
    "Setze blaue Achsstifte in Loch 4 und 6 beider Träger. Lass die vier Verbinder lose. Richte die Ösen ein Loch nach hinten und stecke die schwarzen Stifte von innen ein.",
    rails[:2], [-.5, .4, 1])

motor = add([-.65, .45, 1],
    [part(99455, 15, 0, 80, 70, 'XyZ')] +
    [(part(2780, 0, 30*d, 60, 60) if short else
      part(43093, 1, 30*d, 120, 20, 'XyZ' if d > 0 else 'xyz'))
     for d in sides for short in (True, False)] +
    [part(pid, 71, 40*d, y, z, 'zxy') for d in sides for pid,y,z in ((32316,20,60),(40490,60,20))],
    "With the output towards A–D, pin both 5L hangers to the motor in black. Push the blue axle ends into the lower crosses from both sides. Seat the round ends in hole 2 from below on both 9L hangers. Add the loose blocks at the tops, then press the unit up onto all four axle ends.",
    "Rett motoren mot A–D. Fest begge 5L-oppheng med svarte pinner. Før de blå akselendene inn i de nedre krysshullene fra hver side. Fest de runde endene i hull 2 nedenfra på 9L-opphengene. Sett de løse festene øverst. Press enheten opp på de fire akselendene.",
    "Направьте выход мотора к A–D. Закрепите подвески 5L чёрными штифтами. Вставьте синие полуоси в нижние кресты с обеих сторон. На круглые концы наденьте подвески 9L через отверстия 2 снизу. Закрепите блоки сверху на подвесках и наденьте весь узел снизу на четыре полуоси.",
    "Richte den Motor auf A–D. Befestige die 5L-Hänger mit schwarzen Stiften. Drücke die blauen Achsenden von beiden Seiten in die unteren Kreuze. Die runden Enden kommen in Loch 2 von unten der 9L-Hänger. Setze die losen Verbinder oben an die Hänger und drücke die Einheit von unten auf alle vier Achsenden.",
    hang[4:], [.8, .4, -.55])

# Half a tooth separates the centre driver from the two parallel outputs.
c, s = cos(radians(4.5)), sin(radians(4.5))
driver = add([.22,.35,1],
    [part(4519, 71, 0,80,80, (0,-s,-c,0,c,-s,1,0,0)),
     part(3649,71,0,80,100, (c,-s,0,s,c,0,0,0,1))],
    "Slide a 3L axle into the output. Seat a 40-tooth gear on the end with a half-module gap to the motor. Centre a tooth opposite a gap on either side.",
    "Sett en 3L-aksel i motoren. Monter et 40-tannshjul ytterst med en halv modul til motoren. La tennene møte mellomrommene på begge sider.",
    "Вставьте ось 3L в мотор. Поставьте шестерню на 40 зубьев на конце, оставив зазор в полмодуля. Совместите зубцы с впадинами с обеих сторон.",
    "Stecke eine 3L-Achse in den Ausgang. Lasse zwischen dem Motor und dem 40-Zahn-Rad ein halbes Modul frei. Auf beiden Seiten trifft Zahn auf Lücke.",
    motor[:1], [.82,.28,1])

shafts = add([1, .37, .5],
    [part(60485, 71, d*100,80,-60, 'zxy') for d in sides] +
    [part(3713,71,d*100,80,z) for d in sides for z in (-100,-60)] +
    [part('3648b', 72, d*100, 80, -20) for d in sides] +
    [part(59443,71,d*100,80,30) for d in sides] +
    [part(3706,0,d*100,80,90,'zxy') for d in sides] +
    [part(3649,71,d*100,80,100) for d in sides],
    "Insert each 9L axle from the inputs. Add two bushes before the middle hanger and a 24T gear just after it. Then add the coupler. Feed a 6L axle from A–D through the front hanger and a 40T gear into the coupler.",
    "Tre inn hver 9L-aksel fra inngangene. Sett to bøssinger før midtre oppheng og et 24-tannshjul rett etter. Sett på skjøten. Tre en 6L-aksel fra A–D gjennom fremre oppheng og et 40-tannshjul inn i skjøten.",
    "Вставьте оси 9L от входов. Перед средней опорой наденьте две втулки, сразу за ней шестерню на 24 зуба. Затем поставьте муфту. Со стороны A–D введите в муфту ось 6L через переднюю опору и шестерню на 40 зубьев.",
    "Führe die 9L-Achsen von den Eingängen her ein. Vor die mittlere Stütze kommen zwei Buchsen, direkt dahinter ein 24er-Rad. Stecke dann die Kupplung auf. Schiebe von A–D eine 6L-Achse durch die vordere Stütze und ein 40er-Rad in die Kupplung.",
    braces[:6]+driver, [-.8, .48, -.85])
gears = add(front,
    [part('3648b', 72, d*100, 80, z) for d in sides for z in (140,-140)],
    "Fit the four remaining 24-tooth wheels. From the motor-port end, choose the upper hole nearest the centre on the end pairs. Use the lower outside hole on the middle pair.",
    "Monter de fire siste 24-tannshjulene. Sett fra motorportene velger du øvre hull mot midten på endeparene. I midten velger du nedre hull ut mot siden.",
    "Наденьте четыре оставшиеся шестерни с 24 зубьями. Смотрите со стороны моторных портов. На крайних парах выберите верхнее внутреннее отверстие, на средней нижнее наружное.",
    "Setze die vier übrigen 24-Zahn-Räder auf. Vom Motoranschluss aus wähle bei den Endpaaren das obere innere Loch und beim mittleren Paar das untere äußere Loch.",
    shafts[:6], [.45, .4, -1])

gussets, bolts = [], []
upper, lower, knees, shins, inserts, anchors, toes = [], [], [], [], [], [], []
for d in sides:
    for z, h in stations:
        # Solve the annulus intersection for the open, outward elbow.
        middle = z == -20
        ox, oy = 100, 0
        px, py = (110, 90) if middle else (90, 70)
        dx, dy = px-ox, py-oy
        # A 4-by-4-by-4 triangle locks the elbow. The coupler runs 11 intervals.
        r = hypot(dx, dy)
        fixed = 20 * sqrt(12**2 + 5**2 - 12*5)
        assert abs(fixed-220) < 80-sqrt(200) < 80+sqrt(200) < fixed+220
        a = (fixed**2 + r*r - 220**2) / (2*r)
        b = sqrt(fixed**2 - a*a)
        mx, my = (a*dx+b*dy)/r, (a*dy-b*dx)/r
        a = (240**2 + fixed**2 - 100**2)/(2*fixed)
        b = sqrt(240**2 - a*a)
        kx, ky = (a*mx+b*my)/fixed, (a*my-b*mx)/fixed
        ux, uy = (mx-kx)/100, (my-ky)/100
        kx += ox
        def point(i):
            return d*(kx+20*i*ux), ky+20*i*uy
        face = z+20*h
        upper.append(span(41239, 72, (d*ox, oy), point(0), face, 13))
        shoulder = (d*(kx+(ox-kx)/3), ky*2/3)
        gussets.append(span(32316, 71, shoulder, point(4), face+40*h, 5))
        bolts += [part(4519, 71, *shoulder, face+20*h, 'zxy'),
                  part(3713, 71, *shoulder, face+20*h),
                  part(87083, 72, *point(4), face+10*h, 'zxy' if h > 0 else 'ZxY'),
                  part(3713, 71, *point(4), face)]
        mx, my = point(5)
        # One empty hole beyond the lower hinge.
        tip = (mx+(mx-d*px)/11, my+(my-py)/11)
        lower.append(span(41239, 15, (d*px, py), tip, face, 13))
        knees += [part(3673, 71, d*px, py, z+10*h, 'zxy')]
        knees += [part('32556a', 19, *point(i), face, 'zxy') for i in (0, 5)]
        shins += [span(32278, 15, point(0), point(14), face+20*j, 15) for j in (-1, 1)]
        inserts.append(span(32525, 71, point(8), point(18), face, 11))
        anchors += [part(6558, 1, *point(i), face, 'zxy') for i in (12, 14)]
        # Both short toes turn towards the midline. Never reflect a mesh.
        rot = (-uy*d, 0, -d*ux, ux, 0, -uy, 0, -d, 0)
        toes += [part(32140, 71 if z == 140 and j == 1 and d == 1 else 4,
                      *point(19), face+20*j, rot) for j in (-1, 1)]
        toes += [part(6558, 1, *point(i), face, 'zxy') for i in (16, 18)]
        toes += [part(3713, 71, *point(19), face), part(4519, 71, *point(19), face, 'zxy')]

pins = add(oblique, knees[::3],
    "Insert a smooth grey pin in each selected hole. Compare both ends before fitting the white rods. This sets a proposed static pose only.",
    "Sett en glatt grå pinne i hvert valgt hull. Sammenlign endene før du monterer de hvite stagene. Dette er kun en foreslått stilling.",
    "Вставьте гладкие серые штифты в выбранные отверстия. Перед установкой белых тяг сравните оба конца. Показана только предполагаемая поза.",
    "Setze je einen glatten grauen Stift ins gewählte Loch. Vergleiche beide Enden vor dem Einbau der weißen Streben. Die Stellung ist ein Vorschlag.",
    gears+shafts[6:8], [-.24, .35, 1])
a = add(front, upper,
    "Fit the grey 13L links on the upper pivots. From the same end check that each pair opens outwards and upwards.",
    "Sett de grå 13L-stagene på de øvre dreiepinnene. Se fra samme ende og sjekk at hvert par går oppover og utover.",
    "Поставьте серые тяги 13L на верхние шарниры. Глядя с того же торца, проверьте, что каждая пара расходится вверх и наружу.",
    "Setze die grauen 13L-Streben auf die oberen Drehpunkte. Prüfe vom selben Ende, dass jedes Paar nach oben auseinanderläuft.")
b = add([-.65, -.25, 1], lower,
    "Place the first hole of each white 13L rod on its grey pin. Leave hole 13 open. Hole 12 takes the knee pivot.",
    "Sett første hull i hvert hvite 13L-stag på den grå pinnen. La hull 13 stå åpent. Kneleddet går i hull 12.",
    "Наденьте белые тяги 13L первыми отверстиями на серые штифты. Оставьте отверстие 13 свободным. В отверстие 12 войдёт шарнир колена.",
    "Setze Loch 1 jeder weißen 13L-Strebe auf den grauen Stift. Loch 13 bleibt frei. Loch 12 nimmt den Kniezapfen auf.", pins)
k = add([1, -.33, -.62], [v for i,v in enumerate(knees) if i%3],
    "Centre a tan pivot in every grey tip and in hole 12 of every white rod. Keep five intervals between these two pivots.",
    "Sentrer beige dreiepinner i de grå tuppene og i hull 12 på de hvite stagene. La det være fem hullavstander mellom pinnene.",
    "Установите бежевые штифты по центру серых концов и в отверстиях 12 белых тяг. Расстояние между шарнирами равно пяти шагам.",
    "Setze die beigen Drehstifte mittig in die grauen Enden und in Loch 12 der weißen Streben. Der Abstand beträgt fünf Lochschritte.",
    a+b, [.15, -.4, 1])
s = add(oblique, shins,
    "Trap each pair of pivots between two white 15L beams. Count from the top and use holes 1 and 6. Make six separate forks.",
    "Legg hvert pinnepar mellom to hvite 15L-bjelker. Bruk hull 1 og 6 ovenfra. Lag seks separate gafler.",
    "Зажмите каждую пару шарниров между двумя белыми балками 15L. Считайте сверху, используйте отверстия 1 и 6. Всего шесть вилок.",
    "Fasse je zwei Drehstifte zwischen zwei weißen 15L-Trägern. Nutze Loch 1 und 6 von oben. Baue sechs einzelne Gabeln.")
locking = add([-.63,-.45,1], gussets+bolts,
    "Lock the elbow with a 5L brace on the outer face. Use hole 5 on the grey beam and the white fork, counting their common top pivot as hole 1. Add a 3L shaft at the grey beam and a stopped 4L shaft at the fork. Space each with a bush.",
    "Lås vinkelen med en 5L-bjelke på utsiden. Bruk hull 5 på den grå bjelken og den hvite gaffelen. Tell det felles øvre leddet som hull 1. Sett en 3L-aksel ved det grå staget og en 4L-aksel med stopp i gaffelen. Bruk en hylse på hver.",
    "Закрепите угол наружной распоркой 5L. Используйте пятые отверстия серой балки и белой вилки, считая общий верхний шарнир первым отверстием. Вставьте ось 3L со стороны серой тяги и ось 4L с упором в вилку. Поставьте по втулке на обе оси.",
    "Sichere die Ecke außen mit einer 5L-Strebe. Nutze Loch 5 am grauen Träger und an der weißen Gabel. Zähle das gemeinsame obere Gelenk als Loch 1. Setze eine 3L-Achse am grauen Träger und eine 4L-Achse mit Anschlag an der Gabel ein. Setze auf beide eine Buchse.",
    a+s, [.5, .6, -.72])
ext = add([-.83, .25, 1], inserts+anchors,
    "Slide one grey 11L beam between the white cheeks from below. Match its first hole to hole 9. Insert long blue pins through white holes 13 and 15.",
    "Skyv en grå 11L-bjelke inn nedenfra mellom de hvite sidene. Første hull skal møte hull 9. Sett lange blå pinner i de hvite hullene 13 og 15.",
    "Снизу вставьте серую балку 11L между белыми. Её первое отверстие должно совпасть с девятым. Проведите длинные синие штифты через отверстия 13 и 15 белых балок.",
    "Schiebe einen grauen 11L-Träger von unten zwischen die weißen Wangen. Sein erstes Loch trifft Loch 9. Drücke lange blaue Stifte durch die weißen Löcher 13 und 15.",
    s, [.65, .15, -1])
for d, face in enumerate((1, -1)):
    begin = 18*d
    add([face*.5, .2, 1], toes[begin:begin+18],
        *(
        ("Fit the three feet on the right as seen from A–D. Both short arms face in. Pin the elbows and the holes above the crosses. Keep a bush between each pair of crosses on a 3L axle.",
         "Fest tre føtter til høyre sett fra A–D. Begge korte armer vender inn. Fest vinklene og hullene over kryssene. Sett en hylse mellom hvert krysspar på en 3L-aksel.",
         "Поставьте три правые стопы, глядя от A–D. Короткие плечи направьте внутрь. Закрепите углы и отверстия над крестами. Вставьте между крестами втулку на оси 3L.",
         "Montiere von A–D aus gesehen die drei rechten Füße. Die kurzen Arme zeigen nach innen. Verstifte die Ecken und die Löcher über den Kreuzen. Setze eine Buchse auf jeder 3L-Achse zwischen die Kreuze.")
        if d == 0 else
        ("Stay at A–D and mirror the three feet on the left. The grey angle goes on the near outside face. Compare all six toes without turning the body.",
         "Bli ved A–D og speil de tre føttene på venstre side. Sett den grå vinkelen ytterst på den nærmeste foten. Sammenlign alle seks tærne uten å snu kroppen.",
         "Оставайтесь со стороны A–D. Зеркально соберите три левые стопы. Поставьте серый уголок снаружи на ближнюю стопу. Сравните все шесть носков, не поворачивая корпус.",
         "Bleibe bei A–D und spiegle die drei Füße links. Der graue Winkel liegt außen am nahen Fuß. Vergleiche alle sechs Spitzen, ohne den Rumpf zu drehen.")),
        focus=ext[3*d:3*d+3], angle=[-.75*face, .4, 1])
studs = add([.55, -.85, 1],
    [part(2780, 0, d*60, -50, t*120, 'yXz') for d in sides for t in sides],
    "Pin the second holes from both ends of each rail. Bring the motor lead up on the input side. Keep it clear of the moving rods.",
    "Sett pinner i nest ytterste hull i hver ende. Før motorkabelen opp på inngangssiden, unna stagene.",
    "Вставьте штифты во вторые отверстия с каждого конца. Выведите кабель мотора вверх со стороны входов, вдали от тяг.",
    "Stecke Stifte in die zweiten Löcher von beiden Enden. Führe das Motorkabel an den Eingängen nach oben, weg von den Streben.", rails[:2])
add(oblique, [part(95646, 15, 0, -140, 0)],
    "Lower the EV3 onto the pins. Route the lead to A. This original rocker has no claws. Check the crank path and foot contact before applying a load. Walking is untested.",
    "Senk EV3-klossen ned på pinnene. Før kabelen til A. Denne varianten har ingen klør. Sjekk sveivbanen og fotfestet før belastning. Gangen er uprøvd.",
    "Поставьте EV3 на штифты. Подведите кабель к A. В этой версии нет клешней. До нагрузки проверьте ход кривошипов и контакт стоп. Ходьба не испытана.",
    "Senke den EV3 auf die Stifte. Führe das Kabel zu A. Diese Variante hat keine Scheren. Prüfe Kurbelweg und Bodenkontakt vor jeder Belastung. Das Gehen ist ungetestet.",
    studs, [-.4, 1, .45])
build(__file__, "Six-legged rocker", "ev3-rbf contributors", source, steps,
      cover=oblique, front=front, back=[-.22, -.28, -1], underside=[-.24, 1, .38])
