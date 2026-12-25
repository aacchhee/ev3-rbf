"""DINOR3X. Large motor centres define X, the jaws face +Z and the feet extend down +Y."""
import sys
from math import atan2, degrees, hypot
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import part

STEPS = []
rows = []
sides = (-1, 1)
B, U, R, Y, W, T, G, D = 0, 1, 4, 14, 15, 19, 71, 72


def place(pid, colour, x, y, z, axes='xy', pitch=0, roll=0, yaw=0):
    """Stud coordinates. First two local axes fix the third by the right hand rule."""
    from math import radians, sin, cos
    def vec(a):
        return tuple((1 if a.islower() else -1) * int(c == a.lower()) for c in 'xyz')
    a, b = map(vec, axes)
    c = tuple(a[i-2]*b[i-1] - a[i-1]*b[i-2] for i in range(3))
    mat = list(zip(a, b, c))
    for i, j, angle in ((1, 2, pitch), (0, 1, roll), (2, 0, yaw)):
        co, si = cos(radians(angle)), sin(radians(angle))
        u, v = mat[i], mat[j]
        mat[i] = tuple(co*a-si*b for a, b in zip(u, v))
        mat[j] = tuple(si*a+co*b for a, b in zip(u, v))
    part(rows, pid, colour, 20*x, 20*y, 20*z, sum(mat, ()))


def stage(a, b, en, nb, ru, de, eye=None):
    STEPS.append((a, b, [en, nb, ru, de], rows.copy(), eye or EYE))
    rows.clear()


def pin(x, y, z, direction='x', pid=2780, colour=None):
    if colour is None:
        colour = {2780:B, 43093:U, 6558:U, 32054:R, 3673:G, 6628:B, 2736:G}[pid]
    place(pid, colour, x, y, z, direction+('z' if direction.lower()=='y' else 'y'))


def beam(length, x, y, z, line='z', hole='x', colour=B, **turn):
    pid = {3:32523, 5:32316, 7:32524, 9:40490, 11:32525, 13:41239, 15:32278}[length]
    # Local Z follows the beam, local Y is its hole axis. Reversing the line has no effect.
    first = next(c for c in 'xyz' if c not in (line, hole))
    place(pid, colour, x, y, z, first+hole, **turn)


def outward(side):
    return 'x' if side > 0 else 'X'



SHA256 = '35ff3d945fb15da75587e1b0204fefe45018c138ef3ffc936cb904192a438814'
EYE = [1.36, -.54, 1.45]
back = [1.25, -.95, -1.3]

beam(9, 1, 3, -4, 'y')
for y in (7, 5):
    pin(0, y, -4, 'X', 6558)
for y in (3, 4):
    pin(1.5, y, -4)
pin(.5, 2, -4, 'x', 43093)
place(95648, W, 0, 6, -4, 'xZ')
beam(7, 0, 2, -1)
for z in (-1, 2):
    pin(0, 2, z, 'x', 32062, R)
place(92907, G, 0, 3, 0, 'XY')
place(92907, G, 0, 3, 1, 'xY')
pin(0, 3, .5, 'z')
stage(2, 4,
      'On a vertical nine-hole beam put long pins through the bottom hole and third from bottom. Fit the switch button up. Pivot the seven-hole beam just over it with grey tips forward.',
      'Sett lange pinner i nederste og tredje hull nedenfra på en loddrett nihullsbjelke. Monter bryteren med knappen opp. Heng sjuhullsbjelken rett over med grå ender frem.',
      'Вставьте длинные штифты в первое и третье отверстия снизу стойки на девять отверстий. Поставьте датчик кнопкой вверх. Над ним закрепите качалку на семь отверстий серыми концами вперёд.',
      'Setze lange Stifte ins erste und dritte Loch von unten am senkrechten 9er-Träger. Montiere den Taster nach oben. Lagere den 7er-Hebel direkt darüber mit den grauen Enden nach vorn.',
      [-1.3,-.45,1])
beam(9, -1, 3, -4, 'y')
for y in (3, 4):
    pin(-1.5, y, -4)
for s in sides:
    place(32140, B, 2*s, 3, -1, 'yx')
    pin(2.5*s, 3, -1, outward(-s), 43093)
    pin(2.5*s, 3, -3)
stage(5, 6,
      'Close the switch between the two uprights. Pin on both short L pieces. Try the inferred pivot position. The beam must depress and release the red button freely.',
      'Lukk bryteren mellom stolpene. Fest begge korte vinklene. Prøv det anslåtte dreiepunktet. Bjelken må kunne trykke inn og slippe den røde knappen fritt.',
      'Зажмите датчик между стойками. Закрепите два коротких уголка. Проверьте предполагаемую точку опоры. Рычаг должен свободно нажимать и отпускать красную кнопку.',
      'Schließe den Taster zwischen den Streben ein. Befestige beide kurzen Winkel. Prüfe den geschätzten Drehpunkt. Der Hebel muss die rote Taste frei drücken und loslassen.')
for s in sides:
    place(95658, W, 3*s, 0, 0, 'XY')
    place(60483, B, s, 0, 0, 'yx')
    pin(1.5*s, 0, 0, outward(s), 32062, R)
    pin(1.5*s, 0, -1)
stage(7, 8,
      'Fit a short black crank to each inner red hub on a 2L axle and pin. Keep both cranks pointing towards the sockets. Slide the motors onto the brackets from opposite sides.',
      'Fest en kort svart sveiv til hvert indre røde nav med 2L og en pinne. Begge skal peke mot kontaktene. Skyv motorene inn fra hver sin side.',
      'На внутренних красных ступицах закрепите короткие чёрные кривошипы осями 2L и штифтами. Направьте оба к разъёмам. Надвиньте моторы на уголки с двух сторон.',
      'Befestige kurze schwarze Kurbeln mit 2L-Achse und Stift an den inneren roten Naben. Richte beide zu den Buchsen aus. Schiebe die Motoren von beiden Seiten auf die Winkel.',
      back)
place(64179, G, 0, 0, -8, 'zy')
for s in sides:
    pin(3*s, 0, -9, outward(s), 32054)
    pin(3.5*s, 0, -8, outward(-s), 43093)
    pin(3*s, 0, -7, outward(s), 6558)
    for x in (1, 3):
        pin(x*s, -.5, -10, 'y')
    pin(3*s, -.5, -6, 'y')
    pin(3*s, 1, -10.5, 'z')
    pin(2*s, 0, -10.5, 'z')
    pin(2*s, 1, -10.5, 'z')
    pin(s, -1, -6, 'Y', 6558)
stage(9, 10,
      'Lay a 5 × 7 frame over the motor sockets. From each side insert red, short blue and long blue fasteners, red nearest the sockets. Leave two long blue pins upright at the front.',
      'Legg en 5 × 7-ramme over motorkontaktene. Sett inn rød, kort blå og lang blå fra hver side, rød nærmest kontaktene. La to lange blå pinner stå opp foran.',
      'Положите раму 5 × 7 над разъёмами моторов. С каждого бока поставьте красный, короткий синий и длинный синий штифты. Красный ближе к разъёму. Спереди оставьте две синие стойки.',
      'Lege einen 5 × 7-Rahmen über die Motorbuchsen. Stecke beidseitig Rot, kurz Blau und lang Blau ein, Rot bei den Buchsen. Vorn stehen zwei lange blaue Stifte hoch.',
      back)
place(63869, G, 0, -1, -5, 'xZ')
pin(0, -1, -5, 'x', 4519, G)
beam(3, 0, -2, -6, 'x', 'y')
for s in sides:
    place(60484, B, 2*s, -2, -11, 'xZ')
    beam(5, 3*s, -1, -8, 'z', 'y')
    pin(3*s, -1.5, -7, 'y')
stage(11, 13,
      'Centre 3L in the grey block. Cap it with the three-hole beam. Pin two T pieces stems up behind the frame, then fit the five-hole rails. Check that both sockets remain open.',
      'Sentrer 3L i den grå blokken og sett trehullsbjelken over. Fest to T-stykker med stammen opp bak rammen, så femhullsskinnene. Hold begge kontaktene åpne.',
      'Отцентрируйте ось 3L в сером блоке и накройте балкой на три отверстия. Сзади закрепите Т-детали ножкой вверх и две балки на пять отверстий. Проверьте доступ к разъёмам.',
      'Zentriere 3L im grauen Block. Setze die 3er-Strebe darauf. Befestige zwei T-Stücke mit dem Stiel nach oben hinter dem Rahmen, dann die 5er-Schienen. Halte beide Buchsen frei.',
      back)


def rail(s):
    beam(15, 5*s, 0, -2)
    place(3713, R, 3.6*s, 0, -6, 'yz')
    pin(5.85*s, 0, -6, outward(s), 32209, D)


rail(1)
stage(14, 14,
      'Put a red bush inside hole four from the rear of a 15-hole beam. Pass the short end of the 5.5L stop axle through the bush and press the beam onto the exposed pins, long axle end outside.',
      'Legg en rød foring innenfor fjerde hull bakfra på en 15-hullsbjelke. Før den korte enden av 5,5L-akselen med stopp gjennom foringen og press bjelken inn på pinnene med lang akselende ut.',
      'Поставьте красную втулку изнутри у четвёртого сзади отверстия балки на 15 отверстий. Вставьте во втулку короткий конец оси 5,5L с упором. Наденьте балку на штифты длинным концом оси наружу.',
      'Lege eine rote Buchse innen ans vierte Loch von hinten am 15er-Träger. Schiebe das kurze Ende der 5,5L-Achse mit Anschlag durch die Buchse. Drücke den Träger mit dem langen Achsende außen auf die Stifte.',
      back)
place(64178, G, 0, 1, 4, 'zy')
for s in sides:
    pin(4*s, 1, 4, 'z', 32073, G)
    for z in (3, 5):
        place(32184, R, 4*s, 0, z, 'zy')
    beam(3, 4*s, 0, 4, 'y')
stage(15, 17,
      'Start the front box separately. Pass a 5L axle through each end of the long frame, trapping a black three-hole piece between two red blocks. Leave the blocks able to swing.',
      'Bygg frontkassen separat. Før en 5L-aksel gjennom hver ende av den lange rammen med en svart trehullsdel mellom to røde blokker. La blokkene kunne svinge.',
      'Отдельно соберите переднюю коробку. Через оба конца длинной рамы проденьте оси 5L. На каждой зажмите чёрную балку на три отверстия между двумя красными блоками. Оставьте их подвижными.',
      'Baue den vorderen Kasten separat. Führe durch jedes Ende des langen Rahmens eine 5L-Achse mit einem schwarzen 3er-Teil zwischen roten Blöcken. Lasse die Blöcke schwenkbar.')
beam(3, 0, 0, 5, 'y', 'z')
pin(0, 1, 5.5, 'z')
pin(0, 0, 5.5, 'z', 43093)
for z in (5.75, 6.25):
    place('32123a', Y, 0, 0, z, 'xy')
place(48989, G, 0, 0, 2, 'zx')
place(48989, G, 0, 0, 4, 'zy')
for z in (2.75, 3.25):
    place('4185a', G, 0, 0, z, 'xy')
for s in sides:
    pin(4.5*s, 0, 6, outward(-s), 55013, D)
    for x in (1, 3):
        place(87082, G, x*s, 0, 6, 'yx')
        place(3713, R, (x+1)*s, 0, 6, 'yz')
stage(18, 20,
      'Centre the two pulleys between grey pin blocks. Put two upright pin holders on each stopped 8L axle, alternating holders and red bushes. Leave equal lengths sticking out.',
      'Sentrer begge trinsene mellom grå pinneblokker. Sett to loddrette pinneholdere på hver 8L-aksel med stopp, vekselvis holder og rød foring. La like mye stikke ut på begge sider.',
      'Отцентрируйте два шкива между серыми блоками. На каждую ось 8L с упором поставьте по два вертикальных держателя, чередуя их с красными втулками. Выровняйте выступающие концы.',
      'Zentriere die zwei Rollen zwischen grauen Stiftblöcken. Stecke abwechselnd zwei aufrechte Stifthalter und rote Buchsen auf jede 8L-Achse mit Anschlag. Beide Enden ragen gleich weit heraus.',
      [1,-1.2,1])
place(64178, G, 0, -1, 4, 'zy')
pin(0, 0, 3, 'z', 6558)
for s in sides:
    pin(4*s, -1, 4, 'z', 32073, G)
    for z in (3,5):
        pin(4.5*s, 0, z)
    pin(3*s, -1.5, 2, 'y')
stage(21, 25,
      'Swing the red blocks upright and close with the second frame and two 5L shafts. Check the inferred pulley clearance before locking the four side pins into the box and mounting it to the rail.',
      'Sving de røde blokkene opp og lukk med ramme to og to 5L-aksler. Sjekk den anslåtte klaringen ved trinsen før du setter inn fire sidepinner og monterer kassen på skinnen.',
      'Поднимите красные блоки и закройте второй рамой и двумя осями 5L. Проверьте расчётный зазор шкива перед установкой четырёх боковых штифтов и креплением коробки к балке.',
      'Schwenke die roten Blöcke hoch und schließe mit dem zweiten Rahmen und zwei 5L-Achsen. Prüfe das geschätzte Rollenspiel vor dem Einsetzen der vier Seitenstifte und dem Anbau an die Schiene.',
      back)
rail(-1)
for s in sides:
    place(60483, B, 5*s, 0, 0, 'zx')
    pin(4.5*s, 0, 0, outward(s), 99008, T)
    pin(7*s, 1, 0, outward(s), '32556a', T)
    beam(15, 3*s, -2, -3, 'z', 'y')
    for z in (-5,4):
        pin(3*s, -2.5, z, 'y')
stage(26, 29,
      'Close the other side with a matching 15-hole rail. Fit the short outer cranks pointing down on both hubs. Put tan pins in their free ends. Add two upper rails with the end pins upright.',
      'Lukk motsatt side med en lik 15-hullsskinne. Monter begge korte yttersveiver rett ned fra navene med beige pinner i de frie endene. Legg på to toppskinner med endepinnene opp.',
      'Закройте вторую сторону такой же балкой. Направьте оба наружных кривошипа вниз. Вставьте в свободные концы бежевые штифты. Установите две верхние балки концевыми штифтами вверх.',
      'Schließe die andere Seite mit einer gleichen 15er-Schiene. Richte beide Außenkurbeln nach unten. Stecke beige Stifte in die freien Enden. Ergänze oben zwei Schienen mit Endstiften nach oben.',
      [-1.3,-.9,-1])


# Static closure in the side plane, measured from the drive centre.
# Starting from the downward 1L crank, intersect the 5-pitch rocker radius
# with the 4-pitch elbow radius. Extend the rocker by 3 pitches to the ball.
top_y, top_z = -2.8486079041, 3.19189868265
low_y, low_z = 3.30916474248, 1.91513920959
ankle_y, ankle_z = 6.65371605879, 9.18246172153
for reach, expected in [
        (hypot(top_y, 6-top_z), 4), (hypot(top_y-1, top_z), 5),
        (hypot(low_y-top_y, low_z+top_z), 8),
        (hypot(ankle_y-low_y, ankle_z-low_z), 8),
        (hypot(ankle_y, ankle_z-6), hypot(7.2, 1.6))]:
    assert abs(reach-expected) < 1e-6


def mechanism(s, page):
    for f in (1, -1):
        # The front ankle is driven by the rocker hinged at the rear.
        pitch = degrees(atan2(top_y, f*(top_z-6)))
        place(32526, B, 6*s, top_y, -top_z*f, 'Yx' if f>0 else 'yX', pitch)
        layer = 7 if f>0 else 8
        angle = degrees(atan2(top_y-low_y, f*(top_z+low_z)))
        beam(9, layer*s, (top_y+low_y)/2, (low_z-top_z)*f/2, pitch=angle)
        pin((layer+.5)*s, low_y, low_z*f, outward(-s), 6628)
        if f>0:
            pin(6.5*s, top_y, -top_z, outward(s), 3673)
        else:
            pin(7*s, top_y, top_z, outward(s), '32556a', T)
            beam(3, 7*s, top_y + (1-top_y)/5, top_z*4/5, pitch=angle)
            pin(7.5*s, top_y + (1-top_y)/5, top_z*4/5)
    stage(page, page+1,
          'Mount the rear L on its axle and pivot the first nine-hole beam on the grey pin. Put its sixth hole over the tan crank pin. Cross the second beam outside it with the three-hole spacer at the top. Both balls face out.',
          'Sett bakre vinkel på akselen. Heng første nihullsbjelke på grå pinne og før sjette hull over den beige sveivpinnen. Kryss med den andre bjelken ytterst og trehullsstykket øverst. Begge kulene vender ut.',
          'Поставьте задний уголок на ось. Закрепите первую балку на девять отверстий серым штифтом. Шестое отверстие наденьте на бежевый палец кривошипа. Вторую балку поставьте крестом снаружи с короткой проставкой сверху. Оба шарика наружу.',
          'Setze den hinteren Winkel auf die Achse und den ersten 9er-Träger auf den grauen Stift. Führe sein sechstes Loch über den beigen Kurbelstift. Kreuze außen den zweiten Träger mit dem 3er-Abstandsstück oben. Beide Kugeln zeigen nach außen.',
          [s*2,-.6,-.56])


def leg(s, f, page):
    front = f == 1
    view = [s*1.6, -.35, f*1.1]
    y, z = ankle_y, f*ankle_z
    inner = outward(-s)
    layer = 7 if front else 8
    place(32140, B, layer*s, y+3, z, 'zx' if front else 'ZX')
    pin((layer-.5)*s, y+3, z, outward(s), 43093)
    pin((layer-.5)*s, y+4, z)
    pin((layer-.5)*s, y+6, z+f)
    beam(7, (layer-1)*s, y+3, z, 'y')
    if front:
        beam(5, (layer-1)*s, y+4, z+f, 'y')
    else:
        place(32271, B, (layer-1)*s, y+6, z+f, 'Zx')
    for h in (2, 6):
        pin((layer-.5)*s, y+h, z)
    if front:
        pin((layer-.5)*s, y+2, z+f)
        stage(page, page+2,
              'Make a front foot. Use the blue axle pin at the top of the short L. Stand the seven- and five-hole rails side by side with their lower ends level. Leave three black pins projecting.',
              'Bygg en fremfot. Bruk den blå akselpinnen øverst i den korte vinkelen. Still sju- og femhullsskinnene ved siden av hverandre med nedre ender i flukt. La tre svarte pinner stikke ut.',
              'Соберите переднюю стопу. Сверху короткого уголка вставьте синий осевой штифт. Поставьте рядом балки на семь и пять отверстий, выровняв нижние концы. Оставьте три чёрных штифта снаружи.',
              'Baue den Vorderfuß. Stecke den blauen Achsstift oben in den kurzen Winkel. Stelle 7er- und 5er-Träger unten bündig nebeneinander. Lasse drei schwarze Stifte hervorstehen.',
              view)
    else:
        pin((layer-.5)*s, y+2, z+f, inner, 3673)
        stage(page, page+2,
              'For the hind foot stand the long bent beam beside the seven-hole upright. Keep the bend at the top pointing back. Use the grey free pin above the black pins.',
              'På bakfoten setter du den lange bøyde bjelken ved sjuhullsstolpen. La knekken øverst peke bakover. Sett den grå, glatte pinnen over de svarte.',
              'На задней стопе поставьте длинную изогнутую балку рядом с семидырочной стойкой. Верхний изгиб направьте назад. Гладкий серый штифт поставьте над чёрными.',
              'Stelle beim Hinterfuß den langen Winkel neben die 7er-Strebe. Die Biegung zeigt oben nach hinten. Setze den leichtgängigen grauen Stift über die schwarzen.',
              view)
    # The bent beam's far hole is 1.6 pitches across and 7.2 along its local axes.
    angle = degrees(atan2(y, 6*f-z) - f*atan2(1.6, 7.2))
    for x in (layer-2, layer):
        place(32271, B, x*s, y, z, 'Yx' if front else 'yX', angle)
        if front or x==layer:
            pin((x+.5)*s, .81, f*7.82, inner, 43093)
    place(60483, B, (layer+1)*s, .81, f*7.82, 'yx' if front else 'Yx', pitch=25*f)
    pin((layer-2)*s, y, z, inner, 4519, G)
    place('32123a', Y, (layer-2.75)*s, y, z, 'yz')
    beam(3, layer*s, y+2, z)
    pin((layer+.5)*s, y, z, inner, 2736)
    if front:
        from math import sin, cos, radians
        bend_y = y-6*sin(radians(angle))
        bend_z = z+6*cos(radians(angle))
        pin((layer-2)*s, bend_y, bend_z, inner, 32054)
        pin((layer-2.5)*s, y-4*sin(radians(angle)), z+4*cos(radians(angle)))
        place(61071 if s>0 else 61070, W, (layer-3)*s, y-5*sin(radians(angle)),
              z+5*cos(radians(angle)), 'xy', pitch=angle-180)
        stage(page+3, page+6,
              'Add a three-hole crosspiece above the heel. Slide 3L through the ankle and keep the yellow half bush inside. Put the white guard over the inner bent beam before the outer beam. The grey ball faces out.',
              'Legg en trehullsbjelke over hælen. Skyv 3L gjennom ankelen med gul halvforing inni. Sett den hvite skjermen over den indre bøyen før den ytre bjelken. Grå kule ut.',
              'Над пяткой закрепите поперечину на три отверстия. Вставьте ось 3L в лодыжку, жёлтую полувтулку поставьте изнутри. Перед внешней балкой накройте внутренний изгиб белым щитком. Серый шарик наружу.',
              'Setze die 3er-Querstrebe über die Ferse. Führe 3L durchs Gelenk mit gelber Halbbuchse innen. Montiere die weiße Abdeckung über dem inneren Winkel vor dem äußeren Träger. Graue Kugel nach außen.',
              view)
    else:
        pin((layer-.5)*s, y-1, z+.2)
        stage(page+3, page+4,
              'Trap the three-hole bridge between the rear links. Push 3L from the yellow half bush towards the grey ball. Keep the two short bends pointing towards the body.',
              'Klem trehullsbroen mellom de bakre stagene. Skyv 3L fra gul halvforing mot grå kule. La de korte bøyene peke mot kroppen.',
              'Зажмите перемычку с тремя отверстиями между задними тягами. Вставьте 3L от жёлтой полувтулки к серому шарику. Оба коротких изгиба направьте к корпусу.',
              'Fasse die 3er-Brücke zwischen den hinteren Streben. Schiebe 3L von der gelben Halbbuchse zur grauen Kugel. Beide kurzen Biegungen zeigen zum Körper.',
              view)
    angle = degrees(atan2(low_y-y, z-f*low_z))
    place(32293, B, (layer+1)*s, low_y, f*low_z, 'Yx', angle)
    end = page + (8 if front else 6)
    stage(end-1, end,
          'Slide the leg onto the projecting shaft. Snap a long rod over the adjacent black and grey balls. The pose is inferred. Turn the crank by hand and check the crossed bars stay in separate layers.',
          'Skyv benet på akselen som stikker ut. Klikk et langt stag på nærmeste svarte og grå kule. Stillingen er anslått. Drei sveiven for hånd og sjekk at kryssbjelkene går i hvert sitt lag.',
          'Надвиньте ногу на выступающую ось. Защёлкните длинную тягу на соседних чёрном и сером шариках. Положение расчётное. Вручную поверните кривошип и убедитесь, что перекрещенные балки движутся в разных плоскостях.',
          'Schiebe das Bein auf die herausragende Achse. Raste die lange Stange an der benachbarten schwarzen und grauen Kugel ein. Die Stellung ist geschätzt. Drehe die Kurbel von Hand. Die Kreuzstreben müssen in getrennten Ebenen bleiben.',
          view)


for s, p in ((-1, 30), (1, 48)):
    mechanism(s, p)
    leg(s, 1, p+2)
    leg(s, -1, p+11)


place(64179, G, 0, -4, -12, 'xz')
for s in sides:
    pin(2*s, -1, -11, 'Z', 32054)
place(95646, W, 0, -7, -3, 'xy')
stage(66, 67,
      'Stand a 5 × 7 frame on the two rear T pieces with the red pins low. Press the brick onto the top rails with the screen up and the motor ports towards the white knees.',
      'Reis en 5 × 7-ramme på de to bakre T-stykkene med røde pinner nederst. Trykk klossen på toppskinnene med skjermen opp og motorportene mot de hvite knærne.',
      'Закрепите раму 5 × 7 на задних Т-деталях красными штифтами внизу. Прижмите блок к верхним балкам экраном вверх, моторными портами к белым коленям.',
      'Stelle einen 5 × 7-Rahmen auf die beiden hinteren T-Stücke, rote Stifte unten. Drücke den Stein auf die oberen Schienen, Display nach oben und Motoranschlüsse zu den weißen Knien.',
      back)
for s in sides:
    place(32140, B, 3*s, -4, -10, 'yx')
    pin(2*s, -4, -12, outward(s), 32054)
    pin(2.5*s, -4, -11)
stage(68, 73,
      'Looking from tail to head use 35 cm leads for B left and C right. Route them over the brick. Plug the 25 cm switch lead into 1. Run 50 cm from A under the belly to the front. Pin a short L beside each rear post.',
      'Sett bakfra går 35 cm ledninger fra B til venstre og C til høyre. Før dem over klossen. Sett 25 cm bryterledning i 1. Før 50 cm fra A under buken til fronten. Fest en kort vinkel ved hver bakstolpe.',
      'Глядя от хвоста, подключите кабелями 35 см B слева и C справа. Проложите их над блоком. Кабель кнопки 25 см вставьте в 1. От A проведите 50 см под брюхом вперёд. У каждой задней стойки закрепите короткий уголок.',
      'Vom Schwanz aus gesehen führen 35-cm-Kabel von B nach links und C nach rechts über den Stein. Stecke den Taster mit 25 cm in 1. Führe 50 cm von A unter dem Bauch nach vorn. Setze kurze Winkel an die hinteren Pfosten.',
      back)
pin(0, -6, -12, 'x', 60485, G)
place(32348, B, 0, -6, -12, 'ZX', pitch=-25)
# Each end of the 3L axle enters a 32054 bush. Its bore and the axle are coaxial.
pin(0, -7, -13, 'x', 4519, G)
place(6536, R, 0, -7, -13)
for s in sides:
    pin(2*s, -7, -13, outward(s), 32054)
    pin(1.5*s, -5, -13, outward(s), 43093)
    place(42003, R, 2*s, -6, -13)
stage(74, 75,
      'Thread 9L through the rear posts and centre a bent black beam on it. Make the red hinge on 3L. Drop both red tabs over the back of the frame and keep the cables between them.',
      'Tre 9L gjennom bakstolpene og sentrer en bøyd svart bjelke. Lag det røde hengslet på 3L. Legg de røde flikene bak på rammen med kablene mellom.',
      'Вставьте ось 9L в задние стойки и отцентрируйте на ней изогнутую балку. Соберите красный шарнир на оси 3L. Опустите красные ушки за рамой, оставив между ними кабели.',
      'Fädle 9L durch die hinteren Pfosten und zentriere einen schwarzen Winkel darauf. Baue das rote Scharnier auf 3L. Setze die roten Laschen hinten an den Rahmen und lasse die Kabel dazwischen.',
      back)

# Use one pitch for the long tail plates and both rows of panels. The end turns back up.
from math import cos, radians, sin
tail = -33
def at(t):
    return (-5+t*cos(radians(tail)), -13+t*sin(radians(tail)))


def tail_side(s):
    beam(13, 2*s, *at(6), 'y', pitch=tail)
    for h in (2, 4):
        pin(2*s, *at(h), outward(s), 6558)
    for h in (8,11):
        pin(1.5*s, *at(h))


tail_side(-1)
place(48989, G, 0, *at(3), 'zx', pitch=tail)
for s in sides:
    beam(5, s, *at(3), 'y', pitch=tail)
stage(76, 77,
      'Start the tail on a 13-hole beam. Two long pins face out near the top. Fit a five-hole beam to each side of the grey four-pin block and seat it against the inside of the rail.',
      'Start halen på en 13-hullsbjelke. To lange pinner peker ut nær toppen. Fest en femhullsbjelke på hver side av den grå blokken med fire pinner og sett den innenfor skinnen.',
      'Начните хвост с балки на 13 отверстий. Два длинных штифта сверху направьте наружу. К серой детали с четырьмя штифтами прикрепите с двух сторон балки на пять отверстий и поставьте узел изнутри.',
      'Beginne den Schwanz an einem 13er-Träger. Zwei lange Stifte weisen oben nach außen. Setze beidseitig 5er-Träger auf den grauen Vierstiftblock und lege ihn innen an die Schiene.',
      [-1,-.65,-1.3])
pin(0, *at(7), 'x', 32073, G)
place(3713, R, 0, *at(7), 'yz')
beam(13, 0, *at(9), 'y', pitch=tail)
y, z = at(15)
for s in sides:
    place(32009, B, s, y, z, 'ZX', pitch=tail)
for h in (10,13):
    pin(0, *at(h), 'x', 6558)
pin(0, y-4*sin(radians(-tail)), z-4*cos(radians(tail)), 'x', 4519, G)
beam(7, 0, y-4*sin(radians(-tail)), z-4*cos(radians(tail)), pitch=tail)
tail_side(1)
stage(78, 80,
      'Stack the two double bends on the 5L axle with the red spacer inside. Close the upturned tip on 3L. Add the second side rail. Tail angle inferred. Check that the lower end clears the feet and the four leads run freely.',
      'Tre begge dobbeltvinklene på 5L med rød foring inni. Lås den oppbøyde enden med 3L. Fest den andre sideskinnen. Halevinkelen er anslått. Sjekk at halen går fri av føttene og at de fire ledningene ligger løst.',
      'На ось 5L наденьте два двойных уголка, красную втулку поставьте между ними. Зафиксируйте загнутый конец осью 3L. Установите вторую боковую балку. Угол расчётный. Проверьте зазор у стоп и свободный ход четырёх кабелей.',
      'Setze beide Doppelwinkel mit roter Buchse dazwischen auf 5L. Verbinde die hochgebogene Spitze mit 3L. Baue die zweite Seitenschiene an. Schwanzwinkel geschätzt. Prüfe den Abstand zu den Füßen und die vier Kabel.',
      back)
for s in sides:
    place(64393 if s>0 else 64681, W, 3*s, *at(1), 'xZ', pitch=tail)
pin(0, *at(3), 'x', 4519, G)
for h in (1, 5, 6, 9):
    pin(0, *at(h), 'x', 6558)
stage(81, 82,
      'Hang the long white outer panels on the blue pins with the tips down. Centre the short axle, then insert four long blue pins across the middle of the tail.',
      'Heng de lange hvite ytterskjermene på de blå pinnene med spissene ned. Sentrer den korte akselen og sett fire lange blå pinner på tvers i midten av halen.',
      'Навесьте длинные белые боковины на синие штифты остриём вниз. Отцентрируйте короткую ось и вставьте поперёк середины хвоста четыре длинных синих штифта.',
      'Hänge die langen weißen Außenverkleidungen mit den Spitzen nach unten an die blauen Stifte. Zentriere die kurze Achse und stecke vier lange blaue Stifte quer durch die Schwanzmitte.',
      back)
for s in sides:
    for h, panel in [(6, 64681 if s>0 else 64393), (3, 64683 if s>0 else 64391)]:
        py, pz = at(h-1)
        place(panel, W, .45*s, py-.55, pz-.85, 'ZX' if s>0 else 'zx', pitch=tail)
stage(83, 84,
      'Put the long central panels on the lower pair of pins. Add the shorter upper pair like overlapping scales. Verify both pairs lie outside the cable loop.',
      'Sett de lange midtpanelene på det nedre pinneparet. Legg det korte paret øverst som overlappende skjell. Begge par skal ligge utenfor kabelløkken.',
      'Поставьте длинные средние панели на нижнюю пару штифтов. Сверху перекройте их короткими. Проверьте, что обе пары лежат снаружи кабельной петли.',
      'Setze die langen mittleren Verkleidungen auf das untere Stiftpaar. Überlappe sie oben mit dem kürzeren Paar. Beide Paare müssen außerhalb der Kabelschlaufe liegen.',
      back)


def flank(s, page):
    # Two top pegs take the panels. The lower rear peg takes the short rail.
    place(6536, R, 3*s, -6, -12, 'xZ')
    for y, z in [(-6, -7), (-7, -5), (-7, -1)]:
        pin(4.5*s, y, z)
    if s<0:
        for x in (-1, 1):
            pin(x, -7.5, -12, 'Y', 43093)
            place(41669, W, x, -8, -12, 'xy')
    place(32184, R, 4*s, -6, -11, 'xz')
    pin(4.5*s, -6, -10, outward(-s), 43093)
    beam(5, 5*s, -6, -8)
    place(64393 if s>0 else 64681, W, 6*s, -5, -4, 'Xy')
    place(64683 if s>0 else 64391, W, 6*s, -5, -2, 'xy')
    for y in (-7, -6):
        pin(5*s, y, -3, 'Z' if s<0 else 'z', 6558)
    pin(5.5*s, -5, -3, 'x', 32062, R)
    place(41669, R, 6*s, -5, -3, 'ZX' if s>0 else 'zx')
    place(42003, R, 5*s, -6, -3, 'XY')
    if s<0:
        stage(page, page+3,
              'Cap the rear frame with two white teeth. On this side put three pins in the brick and attach the short rail. Join the long and short white panels at the red tooth, long tip towards the tail.',
              'Sett to hvite tenner øverst på bakrammen. Sett tre pinner i denne siden av klossen og fest den korte skinnen. Møt de hvite panelene ved den røde tannen med lengste spiss mot halen.',
              'Поставьте два белых зуба на заднюю раму. Вставьте три штифта в бок блока и прикрепите короткую балку. Соедините белые панели у красного зуба длинным концом к хвосту.',
              'Setze zwei weiße Zähne auf den hinteren Rahmen. Befestige die kurze Schiene mit drei Stiften seitlich am Stein. Verbinde beide weißen Verkleidungen am roten Zahn, lange Spitze zum Schwanz.',
              [-1.5,-.8,-1])
    else:
        stage(page, page+3,
              'Fit the opposite flank, placing the red three-hole block behind its panel joint. Check the inferred pin depth. Neither white panel should rub a moving leg.',
              'Monter motsatt side med den røde trehullsblokken bak panelskjøten. Kontroller den anslåtte pinnedybden. Ingen av panelene skal berøre et ben i bevegelse.',
              'На другой стороне добавьте красную деталь на три отверстия под стыком панелей. Проверьте предполагаемую глубину штифтов. Обе панели должны проходить мимо движущихся ног.',
              'Baue die Gegenseite mit dem roten Dreierblock hinter dem Stoß. Prüfe die geschätzte Stifttiefe. Keine Verkleidung darf ein laufendes Bein streifen.')


flank(-1, 85)
flank(1, 89)


# Head subassembly. Use the 3L input and the cross shaft at right angles.
place(99455, W, 0, 3, 12.5, 'xY')
place(87408, B, 0, 3, 12.5, 'yZ')
for s in sides:
    pin(s, 3, 12.5, 'Z', 43093)
pin(0, 3, 13, 'z', 4519, G)
place('32123a', Y, 0, 3, 13.25)
place(6589, T, 0, 3, 13.7)
pin(0, 3, 15, 'x', 32073, G)
place('32123a', Y, -.75, 3, 15, 'yz')
stage(93, 95,
      'Start a separate head with the medium motor tabs up. Pin the fork around its output and slide in 3L with a yellow half bush and small bevel. Feed 5L across the fork with the second half bush inside.',
      'Begynn på et eget hode med festene på midtmotoren opp. Fest gaffelen rundt akselutgangen. Sett inn 3L med gul halvforing og lite konisk hjul. Tre 5L gjennom gaffelen med den andre halvforingen inni.',
      'Отдельно начните голову со среднего мотора проушинами вверх. Закрепите вилку вокруг выхода. Вставьте 3L с жёлтой полувтулкой и малой конической шестернёй. Поперёк проведите 5L со второй полувтулкой внутри.',
      'Beginne den separaten Kopf mit den Laschen des mittleren Motors nach oben. Befestige die Gabel am Abtrieb. Führe 3L mit gelber Halbbuchse und kleinem Kegelrad ein. Schiebe 5L quer durch die Gabel, zweite Halbbuchse innen.')
place(32271, B, 0, 3, 15, 'Yx')
place('32198a', T, .91, 3, 15, 'yz')
for s in sides:
    place(32184, R, 2*s, 3, 16, 'xz')
pin(0, 3, 21, 'x', 32073, G)
pin(0, 1.4, 22.2, 'x', 4519, G)
for s in sides:
    place(32184, R, s, 2.2, 21.6, 'xy', pitch=-36.869898)
stage(96, 99,
      'Thread the long lower jaw onto the cross shaft with the tip curling up. Mesh the large bevel with the small one. Add the two outer red blocks and link the front 5L and 3L shafts with the other pair.',
      'Tre den lange underkjeven på tverrakselen med spissen opp. La det store koniske hjulet gripe inn i det lille. Legg til to ytre røde blokker og bind fremre 5L og 3L sammen med det andre paret.',
      'Наденьте длинную нижнюю челюсть на поперечную ось загибом вверх. Совместите большую коническую шестерню с малой. Установите наружные красные блоки и соедините второй парой передние оси 5L и 3L.',
      'Schiebe den langen Unterkiefer mit der Spitze nach oben auf die Querachse. Verzahne das große und kleine Kegelrad. Setze zwei rote Außenblöcke ein und verbinde die vordere 5L- und 3L-Achse mit dem zweiten Paar.')
pin(0, 3, 19, 'x', 4519, G)
for s in sides:
    place(41669, R, 2*s, 3, 21, 'yx', pitch=145)
    pin(s, 1.5, 20.5, 'y')
    place(6536, R, s, 3, 19, 'xY')
    pin(s, 2, 19.5, 'z')
stage(100, 101,
      'Seat the red lower teeth on the projecting axle ends. Pin the two small red blocks upright behind them. Check the inferred gear depth by swinging the jaw without forcing it.',
      'Sett de røde undertennene på akselendene. Fest de to små røde blokkene stående bak. Kontroller den anslåtte tannhjulsdybden ved å svinge kjeven forsiktig.',
      'На выступающие концы оси поставьте красные нижние зубы. За ними закрепите вертикально два малых красных блока. Осторожно отклоните челюсть и проверьте предполагаемую посадку шестерён.',
      'Setze die roten unteren Zähne auf die Achsenden. Befestige die kleinen roten Blöcke dahinter aufrecht. Schwenke den Kiefer vorsichtig und prüfe die geschätzte Einstecktiefe der Zahnräder.')
for s in sides:
    place(60484, B, 2*s, 3, 14, 'yx')
    for y in (2, 4):
        pin(1.5*s, y, 12)
    pin(2.5*s, 3, 14)
pin(0, 0, 10, 'z', 6558)
pin(0, 1, 10, 'x', 32073, G)
place(63869, G, 0, 1, 10, 'xY')
place(32184, R, 0, 0, 11, 'xy')
place(42003, R, 0, 0, 9, 'xY')
for z in (9, 11):
    pin(0, 1, z, 'x', 4519, G)
stage(102, 104,
      'Anchor two T pieces with three pins each beside the motor output. Pass 5L across the upper tabs and grey block. Add the long blue pin and red blocks. Keep the two 3L shafts parallel.',
      'Fest to T-stykker ved motorutgangen med tre pinner i hvert. Tre 5L gjennom de øvre festene og grå blokk. Sett på lang blå pinne og røde blokker. Hold de to 3L-akslene parallelle.',
      'Поставьте по Т-детали на трёх штифтах у выхода мотора. Проведите 5L через верхние ушки и серый блок. Вставьте длинный синий штифт и красные блоки. Обе оси 3L должны быть параллельны.',
      'Befestige zwei T-Stücke mit je drei Stiften am Motorausgang. Führe 5L durch die oberen Laschen und den grauen Block. Ergänze langen blauen Stift und rote Blöcke. Halte die beiden 3L-Achsen parallel.',
      [-1.1,-1.1,1])
for s in sides:
    place(87082, G, 2*s, 1, 10, 'zx')
    pin(2*s, 1, 8.5, 'Z', 43093)
pin(0, -1, 11, 'x', 3706, B)
place(32526, B, 2, -1, 14, 'ZX')
place(32009, B, 3, -1, 18, 'yX')
beam(9, 2, -1, 14)
for z in (10, 12, 14):
    pin(2.5, -1, z)
for z in (11, 13, 15):
    pin(1, -1, z, 'X', 6558)
stage(105, 108,
      'Leave the blue axle ends facing back for the body joint. Centre the black 6L shaft above the motor. Pin a nine-hole rail to the L and double bend on the first cheek. Put three long pins inwards.',
      'La de blå akselendene vende bakover mot kroppen. Sentrer svart 6L over motoren. Fest en nihullsskinne til vinkelen og dobbeltbøyen på første kinn. La tre lange pinner peke inn.',
      'Синие концы осей направьте назад к корпусу. Отцентрируйте чёрную ось 6L над мотором. Соедините уголок и двойной изгиб первой щеки балкой на девять отверстий. Вставьте три длинных штифта внутрь.',
      'Richte die blauen Achsenden zum Körper nach hinten. Zentriere die schwarze 6L-Achse über dem Motor. Verbinde Winkel und Doppelwinkel der ersten Wange mit einem 9er-Träger. Setze drei lange Stifte nach innen.')
pin(0, 0, 18, 'x', 32073, G)
pin(0, 2, 18, 'x', 3706, B)
beam(5, 0, 0, 19)
for s in sides:
    place(32184, R, 1.5*s, 1, 18, 'xy')
    beam(3, s, 0, 20)
    place(98347, W, .25*s, 0, 21, 'xy', pitch=-116)
    place(41669, R, 2*s, 0, 18, 'yx', pitch=160)
for z in (19, 20, 21):
    pin(0, 0, z, 'x', 6558)
stage(109, 109,
      'Build the snout on 5L above 6L. Put a red block on each side of the central beam. Clamp the two white tips between black rails and slide the projecting shafts into the open cheek.',
      'Bygg snuten med 5L over 6L. Sett en rød blokk på hver side av midtbjelken. Klem to hvite spisser mellom svarte skinner og skyv akslene inn i det åpne kinnet.',
      'Соберите морду на осях 5L над 6L. По сторонам средней балки поставьте красные блоки. Зажмите два белых острия между чёрными балками и введите выступающие оси в открытую щёку.',
      'Baue die Schnauze mit 5L über 6L. Setze rote Blöcke beiderseits des Mittelträgers. Klemme zwei weiße Spitzen zwischen schwarze Schienen und schiebe die Achsen in die offene Wange.')
place(95654, W, 0, -1, 14, 'Xy')
beam(9, -2, -1, 14)
place(32009, B, -3, -1, 18, 'yX')
for z in (10,12,14):
    pin(-2.5, -1, z)
stage(110, 112,
      'Put the infrared sensor between the cheeks with the black window facing the snout. Close the second side with the nine-hole rail and double bend. Leave the rear socket clear.',
      'Sett IR-sensoren mellom kinnene med svart vindu mot snuten. Lukk den andre siden med nihullsskinnen og dobbeltbøyen. Hold kontakten bak fri.',
      'Поместите ИК-датчик между щёк чёрным окном к носу. Закройте вторую сторону балкой на девять отверстий и двойным изгибом. Оставьте доступ к заднему разъёму.',
      'Setze den Infrarotsensor zwischen die Wangen, schwarzes Fenster zur Schnauze. Schließe die zweite Seite mit 9er-Schiene und Doppelwinkel. Halte die hintere Buchse frei.',
      [-1.4,-.6,1])
pin(0, -1, 18, 'x', 4519, G)
for s in sides:
    place(32192, R, 2*s, -1, 18, 'xy', pitch=45*s)
place(32526, B, -2, -1, 14, 'ZX')
place('6575a', B, -2.5, 1, 18, 'Zy')
stage(113, 114,
      'Fit two angled red sockets on 3L above the red teeth. Close one side with its L and cam. Confirm the estimated cam angle leaves room for the lower jaw to rise.',
      'Sett to røde vinkelfester på 3L over de røde tennene. Lukk den ene siden med vinkel og kam. Kontroller at den anslåtte kamvinkelen lar underkjeven gå opp.',
      'На ось 3L над красными зубами поставьте два угловых соединителя. Закройте одну сторону уголком и кулачком. Проверьте, что при расчётном угле кулачка нижняя челюсть поднимается свободно.',
      'Setze zwei rote Winkelverbinder auf 3L über den roten Zähnen. Schließe eine Seite mit Winkel und Nocke. Prüfe, ob die geschätzte Nockenstellung den Unterkiefer aufgehen lässt.',
      [-1.4,-.7,1])


def brow(s):
    place(41678, R, 3.5*s, -6, 15, 'xy')
    place(3713, R, 3.5*s, -6, 15, 'yz')
    pin(3.5*s, -5, 15.5, 'z')
    place(98568, R, 3.5*s, -5.8, 16+.23*s, 'Xy', pitch=11, yaw=-92*s)
    place(32348, B, 3.5*s, -.2, 15, 'zX')
    pin(3*s, -.2, 15, outward(s), 43093)


brow(-1)
stage(115, 115,
      'Put a red bush between the ears of a split block. Feed one blade across the top of the window. Pin the black cheek brace to its base. Keep the infrared lenses clear.',
      'Sett en rød foring mellom ørene på den delte blokken. Tre ett blad over vinduet. Fest den svarte kinnstøtten i festet. Hold IR-linsene frie.',
      'Вставьте красную втулку между ушками раздвоенного блока. Проденьте одно лезвие над окном. Закрепите чёрную распорку щеки у основания. Оставьте ИК-линзы открытыми.',
      'Setze eine rote Buchse zwischen die Laschen des geteilten Blocks. Führe eine Klinge über das Fenster. Stecke die schwarze Wangenstütze an die Basis. Halte die Infrarotlinsen frei.',
      [-1,-.5,1.4])
place(41678, R, 0, -7, 15)
place(32291, R, 0, -6, 16)
pin(0, -7, 15, 'x', 32062, R)
for x in (-.5, .5):
    pin(x, -6.5, 15.5, 'z')
pin(0, -8, 15.5, 'z')
pin(0, -6, 16, 'x', 4519, G)
place(6536, R, 0, -8, 15, 'xy')
for s in sides:
    pin(3*s, -6, 16, 'x', 4519, G)
    place(59443, R, 1.5*s, -6, 16, 'yz')
    place(6536, R, 3*s, -6, 16, 'xY')
place('6575a', B, 2.5, 1, 18, 'Zy')
brow(1)
stage(116, 118,
      'Build the red crest bar on three 3L shafts and two red sleeves. Centre the split holder with three black pins facing forward. Turn the head, fit the second cam and add the other blade above the infrared window.',
      'Bygg den røde kambjelken på tre 3L-aksler og to røde hylser. Sentrer festet med tre svarte pinner frem. Snu hodet, sett på den andre kammen og legg neste blad over IR-vinduet.',
      'Соберите красную перекладину гребня на трёх осях 3L и двух красных муфтах. Отцентрируйте держатель тремя чёрными штифтами вперёд. Разверните голову, добавьте второй кулачок и второе лезвие над ИК-окном.',
      'Baue die rote Kammstange aus drei 3L-Achsen und zwei roten Hülsen. Zentriere den geteilten Halter mit drei schwarzen Stiften nach vorn. Drehe den Kopf, ergänze die zweite Nocke und die zweite Klinge über dem Infrarotfenster.')
place(32348, B, -2.4, -6, 14, 'yz', roll=27)
for s in sides:
    pin(2.4*s, -6, 14.5, 'z', 32062, R)
    for x in (1,2):
        pin(x*s, -6.8, 13.5, 'z')
    place(32034, R, 2*s, -7, 14, 'zy', roll=s*49)
    place(41669, W, 3*s, -6, 16, 'xz', roll=-s*51)
    place(32013, R, s, -8, 14, 'zy', roll=s*15)
    for x, y, angle in ((1, -8, 19), (2.3, -7, 56)):
        place(98568, R, x*s, y, 14, 'xy', pitch=-68, roll=s*angle)
stage(119, 121,
      'Pin a bent beam behind the crest. Put the white teeth outside the red sockets. Fan four blades upwards, narrow pair in the middle. Splay inferred. Test that no tip touches the brick or the cable when the head moves.',
      'Fest en bøyd bjelke bak kammen. Sett hvite tenner utenfor de røde festene. Spre fire blad opp med det smale paret i midten. Vinklene er anslått. Ingen spiss må treffe klossen eller kabelen når hodet beveger seg.',
      'За гребнем закрепите изогнутую балку. Белые зубья поставьте снаружи красных гнёзд. Расправьте четыре лезвия веером вверх, узкая пара в центре. Углы приблизительны. Проверьте, что при движении головы лезвия не задевают блок и кабель.',
      'Stecke einen Winkel hinter den Kamm. Setze die weißen Zähne außen an die roten Aufnahmen. Fächere vier Klingen nach oben, das enge Paar in der Mitte. Spreizung geschätzt. Prüfe den Abstand zu Stein und Kabel beim Bewegen des Kopfes.')
for s in sides:
    place(64391 if s>0 else 64683, W, 3*s, 1, 7, 'xy')
stage(122, 125,
      'Plug the waiting A lead into the jaw motor and attach the head below the front frame. Run 25 cm from the infrared sensor to input 4. Add the white neck panels. Check the jaw by hand and keep the cable clear of the front feet.',
      'Koble ledningen fra A til kjevemotoren og fest hodet under frontrammen. Før 25 cm fra IR-sensoren til inngang 4. Sett på de hvite halsplatene. Prøv kjeven for hånd og hold kabelen unna fremføttene.',
      'Подключите кабель A к мотору челюсти и закрепите голову под передней рамой. Проведите кабель 25 см от ИК-датчика ко входу 4. Поставьте белые панели шеи. Проверьте челюсть вручную и уберите кабель от передних стоп.',
      'Schließe das bereitgelegte Kabel A an den Kiefermotor an und befestige den Kopf unter dem Frontrahmen. Führe 25 cm vom Infrarotsensor zu Eingang 4. Setze die weißen Halsplatten auf. Prüfe den Kiefer von Hand und halte das Kabel von den Vorderfüßen fern.')

# Show separate subassemblies at a readable size up to their first attachment.
FOCUS = {n:first for first, last in ((7,8), (12,13), (15,16), (19,20), (22,23), (34,44))
         for n in range(first,last+1)}

# Call out the less visible seats at the build step where they are still accessible.
for first, _, words, *_ in STEPS:
    if first in (9, 11, 15, 18, 27, 32, 41, 50, 59, 74, 85, 102, 105, 109, 115, 116, 122):
        for i, prompt in enumerate((
                'Hidden seats inferred. Try the fit before closing the joint.',
                'Skjulte fester er anslått. Prøv passformen før du lukker skjøten.',
                'Скрытые крепления предположительны. Примерьте детали перед фиксацией.',
                'Verdeckte Anschlüsse geschätzt. Prüfe die Passung vor dem Schließen.')):
            words[i] += ' ' + prompt
