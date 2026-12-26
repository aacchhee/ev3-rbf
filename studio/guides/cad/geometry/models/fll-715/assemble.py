"""Three-axis grabber. A stationary six-brace animal with independent jaws. All dimensions in studs. Positive Y points down, negative Z forward."""
from math import asin, atan2, cos, degrees, hypot, pi, sin, sqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import tilt
from fieldguide import build

source = "https://www.fllcasts.com/materials/715-antares-a-simple-lego-mindstorms-ev3-scorpion-robot"
steps = []
sides = (-1, 1)


def part(pid, colour, x, y, z, axes="xyz", angle=0):
    matrix = tilt(axes, degrees(angle))
    a, b, c, d, e, f, g, h, i = matrix
    assert abs(a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) - 1) < 1e-8, axes
    return pid, colour, 20*x, 20*y, 20*z, matrix


def add(eye, items, en, nb, ru, de, detail=None, previous=()):
    first = sum(len(st["parts"]) for st in steps)
    refs = list(range(first, first + len(items)))
    step = dict(eye=eye, parts=items, text=[en, nb, ru, de],
                source="Independent design · Three-axis grabber · ev3-rbf contributors")
    if detail:
        step.update(detail_eye=detail, focus=[*previous, *refs])
    steps.append(step)
    return refs


front, rear = [-.9, -.55, -1], [.95, -.5, 1]
left, right = [-1, -.25, .4], [1, -.25, -.4]
pairs = [(d, z) for d in sides for z in (-4, 4)]

body = add(front, [part(95646, 15, 0, 0, 0)] +
    [part(2780, 0, d*4.5, y, z) for d, z in pairs for y in (0, 1)],
    "Set the EV3 screen up, inputs forward. Put a pair of black pins in the upper two holes of each side column.",
    "Legg EV3 med skjermen opp og inngangene frem. Sett to svarte pinner i de to øverste hullene i hver siderekke.",
    "Положите EV3 экраном вверх, входами вперёд. Вставьте чёрные штифты в два верхних отверстия каждой боковой колонки.",
    "Lege den EV3 mit dem Display nach oben und den Eingängen nach vorn. Stecke schwarze Stifte in die oberen beiden Löcher jeder Seitenspalte.",
    right)
mount = add(rear, [part(42003, 71, d*5, 1, z, "zYx") for d, z in pairs] +
    [part(32062, 4, d*5, 2, -4.5, "zXY") for d in sides] +
    [part(4519, 71, d*5, 2, 4, "zXY") for d in sides],
    "Fit four blocks with the cross holes below the pins. Point the red 2L axles forward. Centre grey 3L axles in the rear blocks.",
    "Fest fire klosser med krysshullene under pinnene. La røde 2L-aksler peke frem. Sentrer grå 3L-aksler i de bakre klossene.",
    "Закрепите четыре блока крестами вниз. Направьте красные оси 2L вперёд. Отцентрируйте серые оси 3L в задних блоках.",
    "Setze vier Blöcke mit den Kreuzlöchern unter den Stiften auf. Die roten 2L-Achsen zeigen nach vorn. Zentriere graue 3L-Achsen in den hinteren Blöcken.",
    [-1, .25, -.5], body[1:])
legs = add(front, [part(32009, 15, d*13, 2, z, "yzx" if d > 0 else "yZX")
                   for d in sides for z in (-5, 3, 5)],
    "Slide one bent leg onto each red axle. At each rear block fit only the forward leg on the grey axle. Keep the other leg loose. Point all short ends down.",
    "Tre ett bøyd bein på hver rød aksel. På hver bakre grå aksel setter du bare på det fremste beinet. La det andre ligge løst. Vend alle korte ender ned.",
    "Наденьте на каждую красную ось по изогнутой ноге. На задних серых осях установите только передние ноги каждой пары. Вторые пока отложите. Направьте короткие концы вниз.",
    "Stecke auf jede rote Achse ein Winkelbein. Setze an jedem hinteren Block nur das vordere Bein auf die graue Achse. Lass das zweite Bein lose. Alle kurzen Enden zeigen nach unten.",
    right, mount)
feet = add([.6, .28, -.9],
    [part(40490, 71, d*13, 8, z, "Xzy") for d, z in pairs] +
    [part(2780, 0, d*13, y, -4.5, "zXY") for d in sides for y in (4, 5)] +
    [part(6558, 1, d*13, y, 4, "zXY") for d in sides for y in (4, 5)],
    "Pin a 9L behind each front leg. Centre two blue pins in the top two holes of each rear 9L. Press them into the first leg. Slide the second leg over the pins and grey axle together. Level all four feet.",
    "Fest en 9L bak hvert forbein. Sentrer to blå pinner i de to øverste hullene på hver bakre 9L. Trykk dem inn i første bein. Tre det andre beinet over pinnene og den grå akselen samtidig. Still alle fire føtter plant.",
    "Закрепите по балке 9L за каждой передней ногой. Вставьте по два синих штифта в два верхних отверстия каждой задней балки 9L по центру. Прижмите к первой ноге. Наденьте вторую сразу на штифты и серую ось. Выровняйте четыре стопы.",
    "Befestige je eine 9L-Strebe hinter den Vorderbeinen. Zentriere zwei blaue Stifte in den oberen beiden Löchern jeder hinteren 9L-Strebe. Drücke sie ins erste Bein. Setze das zweite gleichzeitig auf Stifte und graue Achse. Richte die vier Füße eben aus.",
    [-.5, .25, .9], legs)

cradle = add([.6, 1, -.6],
    [part(32526, 71, -1, 5, -6, "zYx"), part(32526, 71, -2, 5, -6, "zyX")] +
    [part(2780, 0, x, 4.5, -6, "yXz") for x in (-2, -1, 1)] +
    [part(6558, 1, -3, 5, -6, "yXz")] + [part(6558, 1, 3, 6, z, "yXz") for z in (-6, -4)],
    "Under the front edge, set two L beams end to end. Both short arms point back. Fit one blue pin through the left bracket into the EV3. Put two blue pins in the opposite short arm, long ends down.",
    "Sett to L-bjelker ende mot ende under forkanten. Begge korte armer peker bakover. Fest venstre vinkel til EV3 med én blå pinne. Sett to i motsatt kortarm med de lange endene ned.",
    "Установите два угольника встык под передним краем. Короткие плечи направлены назад. Левый угольник закрепите синим штифтом на EV3. В противоположное короткое плечо вставьте два синих штифта длинными концами вниз.",
    "Setze unter der Vorderkante zwei Winkel aneinander. Beide kurzen Arme zeigen nach hinten. Verbinde den linken Winkel mit einem blauen Stift mit dem EV3. Stecke zwei blaue Stifte mit den langen Enden nach unten in den anderen kurzen Arm.",
    [-.5, 1, -.7], body[:1])
motor = add([1, .45, -1],
    [part(32523, 71, 3, 6, -5), part(95658, 15, 3, 8, -13, "yxZ")],
    "Fit a 3L spacer on the two long ends. Press the upper fork tab of the large motor onto the same pins. The hub axis must be vertical.",
    "Sett en 3L-bjelke på de to lange endene. Fest øvre motorfeste på de samme pinnene. Navaksen skal stå loddrett.",
    "Наденьте проставку 3L на два длинных конца. Установите верхнюю проушину большого мотора на те же штифты. Ось ступицы вертикальна.",
    "Stecke einen 3L-Träger als Abstandhalter auf die beiden langen Enden. Drücke die obere Motorlasche auf dieselben Stifte. Die Nabenachse steht senkrecht.",
    [1, -.35, .8], cradle)
hubs = add([-.6, -.6, -1],
    [part(2780, 0, 3, 8+d*1.5, z, "yXz") for d in sides for z in (-12, -14)],
    "Put two pins in each hub face, one ahead of the centre and one behind. Keep the cross clear.",
    "Sett to pinner på hver side av navet, én foran og én bak midten. Hold krysset fritt.",
    "Вставьте по два штифта с обеих сторон ступицы, перед центром и за ним. Оставьте крест свободным.",
    "Setze je zwei Stifte in beide Nabenseiten, einen vor und einen hinter der Mitte. Lass das Kreuz frei.",
    [.4, 1, -.6], motor[1:])
jaws = add([.5, -.45, -1],
    [part(32526, 15, 3, y, -12, "XyZ") for y in (6, 10)] +
    [part(32525, 71, -3, 6, -11)],
    "Fit matching white L jaws above and below the hub. Point their tips inwards. Hang an 11L rail on the other long pin under the EV3.",
    "Sett like hvite L-kjever over og under navet. Vend spissene innover. Heng en 11L-bjelke på den andre lange pinnen under EV3.",
    "Поставьте белые угольники над и под ступицей концами внутрь. Подвесьте балку 11L на другой длинный штифт под EV3.",
    "Setze gleiche weiße Winkel über und unter die Nabe. Die Spitzen zeigen nach innen. Hänge einen 11L-Träger an den anderen langen Stift unter dem EV3.",
    [-.6, .55, -1], hubs)
stop = add([-.8, .25, -1],
    [part(3706, 0, -3, 7, z, "yXz") for z in (-12, -14)] +
    [part(32526, 15, -3, y, -12, "xYZ") for y in (5, 9)] +
    [part(3713, 71, -3, y, z, "zxy") for y in (7, 8) for z in (-12, -14)] +
    [part("4265c", 14, -3, y, z, "zxy") for y in (4.25, 9.75) for z in (-12, -14)],
    "On each 6L axle stack the top jaw, rail, two bushes and bottom jaw. Lock both ends. The fixed jaws sit one pitch above the matching moving jaws.",
    "Tre øvre kjeve, bjelken, to bøssinger og nedre kjeve på hver 6L-aksel. Lås endene. De faste kjevene sitter én hullavstand høyere enn de bevegelige.",
    "На каждую ось 6L наденьте верхнюю губку, балку, две втулки и нижнюю губку. Закрепите концы. Неподвижные губки на один шаг выше подвижных.",
    "Schiebe auf jede 6L-Achse die obere Backe, den Träger, zwei Buchsen und die untere Backe. Sichere beide Enden. Die festen Backen sitzen einen Lochabstand höher als die beweglichen.",
    [1, .5, -1], jaws)
add([.5, .25, -1],
    [part(3706, 0, x, y, -16, "yXz") for x, y in ((-1, 7), (1, 8))] +
    [part(3713, 4, x, y+k, -16, "zxy") for x, y in ((-1, 7), (1, 8)) for k in (-1, 0, 1)] +
    [part("4265c", 14, x, y+k, -16, "zxy") for x, y in ((-1, 7), (1, 8)) for k in (-2.75, 2.75)],
    "At each tip pass a 6L axle through both jaws and three red bushes between them. Lock the ends. These two vertical posts overlap in height.",
    "Før en 6L-aksel gjennom begge kjevene og tre røde bøssinger mellom dem ved hver spiss. Lås endene. Stolpene overlapper i høyden.",
    "На каждом конце проведите ось 6L через обе губки и три красные втулки между ними. Закрепите концы. По высоте стойки перекрываются.",
    "Führe an jeder Spitze eine 6L-Achse durch beide Backen und drei rote Buchsen dazwischen. Sichere die Enden. Die beiden Pfosten überlappen in der Höhe.",
    [-.4, -.25, -1], jaws[:2] + stop[2:4])
anchor = add(front,
    [part(6536, 71, -6, 6, z, "yzx") for z in (-6, -4)] +
    [part(43093, 1, -6, 5.5, z, "yXz") for z in (-6, -4)] +
    [part(2780, 0, -6.5, 6, z) for z in (-5, -3)],
    "On the other short arm, fit two blocks underneath. Blue cross ends point down. Put the black pins in the round ends facing outwards.",
    "Fest to klosser under den andre korte armen. Blå kryssender peker ned. Sett svarte pinner utover i de runde hullene.",
    "Под другим коротким плечом установите два блока. Синие крестовые концы направлены вниз. В круглые отверстия вставьте чёрные штифты наружу.",
    "Setze zwei Blöcke unter den anderen kurzen Arm. Blaue Kreuzenden zeigen nach unten. Setze schwarze Stifte nach außen in die runden Löcher.",
    [-.7, .8, -.5], cradle)
lift = add([-.9, .25, -1],
    [part(99455, 15, -8, 8, -6.5, "XYz"), part(32062, 4, -8, 8, -6.5, "zXY")],
    "Slide the medium motor onto the pins. Turn its connector towards the rear. Push a red axle into the forward drive cross.",
    "Skyv den mellomstore motoren inn på pinnene. Vend kontakten bakover. Sett en rød aksel inn i krysset foran.",
    "Наденьте средний мотор на штифты разъёмом назад. Вставьте красную ось в выходное отверстие спереди.",
    "Schiebe den mittleren Motor auf die Stifte. Die Buchse zeigt nach hinten. Schiebe eine rote Achse ins vordere Antriebskreuz.",
    [.6, .4, -.85], anchor)
# Cross blocks straddle the motor rib. The vertical jaw swings in the XY plane.
add([-.65, -.35, -1],
    [part(32009, 0, -16, 8, -7, "YzX")],
    "Push the long end of the black jaw onto the red axle. The bend rises at the outside. Keep the front leg behind its plane.",
    "Skyv den lange enden av den svarte kjeven på den røde akselen. Vinkelen peker opp ytterst. Hold det fremre benet bak kjeven.",
    "Наденьте длинный конец чёрной губки на красную ось. Поднимите внешний изгиб вверх. Передняя нога остаётся позади губки.",
    "Stecke das lange Ende der schwarzen Backe auf die rote Achse. Die äußere Biegung zeigt nach oben. Das Vorderbein bleibt dahinter.",
    [.5, -.2, -1], lift)
shelf = add([-.4, .55, -1],
    [part(32523, 71, -5, 4, -7)] +
    [part(2780, 0, -5, 4.5, z, "yXz") for z in (-6, -7)] +
    [part(32525, 15, -9, 5, -7, "Zyx")],
    "Bridge from the cradle to the white 11L stop with a short beam. The stop sits above the black jaw. Sight along their front edges.",
    "Koble festet til den hvite 11L-stoppen med en kort bjelke. Stoppen ligger over den svarte kjeven. Se langs forkantene.",
    "Соедините опору с белым упором 11L короткой балкой. Упор находится над чёрной губкой. Сравните их передние кромки.",
    "Verbinde den Träger über zwei kurze Balken mit dem weißen 11L-Anschlag. Er liegt über der schwarzen Backe. Prüfe die Vorderkanten.",
    [-1, -.4, -.4], cradle)
add([.5, .8, -.5],
    [part(32523, 0, -4, 6, -7), part(32523, 71, -3, 5, -8, "Zyx")] +
    [part(2780, 0, x, 5.5, z, "yXz") for x, z in ((-4, -6), (-4, -7), (-4, -8), (-3, -8))],
    "Tie the long rail to the cradle with two short beams at right angles. The black beam runs front to back. Do not drive the finger into the stop. The model shows contact by 10 degrees.",
    "Lås den lange bjelken til festet med to korte bjelker i rett vinkel. Den svarte går forfra og bakover. Ikke kjør fingeren mot anslaget. Modellen viser kontakt senest ved 10 grader.",
    "Свяжите длинную балку с опорой двумя короткими балками под прямым углом. Чёрная идёт спереди назад. Не прижимайте рычаг к упору мотором. В модели при 10 градусах уже есть контакт.",
    "Verbinde den langen Träger und die Halterung mit zwei kurzen Balken im rechten Winkel. Der schwarze verläuft längs. Fahre den Finger nicht gegen den Anschlag. Im Modell berühren sie sich spätestens bei 10 Grad.",
    [-.5, .7, 1], jaws[2:] + shelf[-1:])

arches = add(rear,
    [part(32526, 15, d*5, -4, 3, "ZXy") for d in sides] +
    [part(2780, 0, d*4.5, 0, z) for d in sides for z in (2, 3)],
    "On the rear side holes, stand white L beams with the short arms pointing forward. Both posts stand four pitches above the pins.",
    "Fest hvite L-bjelker i de bakre sidehullene med korte armer fremover. Stolpene når fire hullavstander over pinnene.",
    "На задних боковых отверстиях установите белые угольники короткими плечами вперёд. Верх стоек на четыре шага выше штифтов.",
    "Stelle weiße Winkel mit den kurzen Armen nach vorn auf die hinteren Seitenlöcher. Die Stützen ragen vier Lochabstände über die Stifte.",
    left, body[:1])
top = add(front,
    [part(32526, 71, d*4, -4, -1, "yXz") for d in sides] +
    [part(2780, 0, d*4.5, y, 3) for d in sides for y in (-3, -2)],
    "Pin a grey L inside each white post. Long arms point forward above the screen. Keep both top corner holes open.",
    "Fest en grå L innenfor hver hvite stolpe. De lange armene peker frem over skjermen. Hold begge øvre hjørnehull åpne.",
    "Изнутри каждой стойки прикрепите серый угольник длинным плечом вперёд над экраном. Оставьте верхние угловые отверстия свободными.",
    "Setze innen an jede weiße Stütze einen grauen Winkel. Die langen Arme zeigen über dem Display nach vorn. Lass die oberen Ecklöcher frei.",
    right, arches)
sting = add(rear, [part(95658, 15, 0, -4, 10)] +
    [part(3708, 0, 0, -4, z) for z in (1, 3)] + [part("6538a", 0, d*2.5, -4, z, "Zyx") for d in sides for z in (1, 3)] +
    [part("4265c", 14, d*5.75, -4, 3, "Zyx") for d in sides] +
    [part(3713, 71, d*5, -4, 1, "Zyx") for d in sides],
    "Slide the other large motor between the brackets. Its hub points back. On each 12L axle, place one black 2L sleeve on each side of the fork. Lock the back one with half bushes and the front one with full bushes.",
    "Sett den andre store motoren mellom vinklene med navet bak. Sett en svart 2L-hylse på hver side av gaffelen på begge 12L-akslene. Lås den bakre med halve bøssinger og den fremre med hele.",
    "Установите второй большой мотор между угольниками ступицей назад. На обе оси 12L наденьте по чёрной муфте 2L с каждой стороны вилки. Закрепите заднюю полувтулками, переднюю целыми втулками.",
    "Setze den zweiten großen Motor mit der Nabe nach hinten zwischen die Winkel. Setze auf beide 12L-Achsen je eine schwarze 2L-Hülse auf jeder Seite der Gabel. Sichere die hintere mit halben und die vordere mit ganzen Buchsen.",
    [-1, .3, .6], top[:2] + arches[:2])
keys = add([.75, -.28, 1],
    [part(2780, 0, d*1.5, y, 10) for d in sides for y in (-3, -5)],
    "Fit two black pins to each hub face, above and below the centre cross. This pivot runs across the body.",
    "Sett to svarte pinner i hver navside over og under krysset. Dreieaksen går på tvers av kroppen.",
    "Поставьте по два чёрных штифта с обеих сторон ступицы над и под крестом. Ось проходит поперёк корпуса.",
    "Setze auf beiden Seiten der Nabe je einen schwarzen Stift über und unter das Kreuz. Diese Achse verläuft quer.",
    [-1, -.1, .7], sting[:1])
tail = add([-.7, -.24, 1],
    [part(32525, 71, d*2, -8, 10, "ZxY") for d in sides] +
    [part(32526, 4, d, -13, 10, "yxZ") for d in sides] +
    [part(2780, 0, d*1.5, -13, 10) for d in sides],
    "Lay out the two long links beside the hub. Leave them loose. Turn the red tips forward and down. Put one black pin in each red elbow pointing out.",
    "Legg de to lange stagene løst ved navet. Vend de røde spissene frem og ned. Sett en svart pinne utover i hver røde vinkel.",
    "Положите обе длинные тяги рядом со ступицей, пока не закрепляя. Разверните красные концы вперёд и вниз. Вставьте в угол каждой красной детали по чёрному штифту наружу.",
    "Lege beide langen Streben lose neben die Nabe. Richte die roten Spitzen nach vorn und unten. Setze in jede rote Ecke einen schwarzen Stift nach außen.",
    [.7, -.24, 1], keys)
add(right,
    [part(32523, 0, 0, -13, 8, "Yxz")] +
    [part(6558, 1, 0, -13, z) for z in (7, 9)],
    "Fit the two blue pins to one red tip. Add the black spacer and the other tip. Press each long link onto its tip pin and both hub pins from outside. Check clearance to the motor.",
    "Sett to blå pinner i den ene røde spissen. Fest det svarte mellomstykket og den andre spissen. Trykk hvert langt stag utenfra på pinnen i spissen og de to navpinnene. Sjekk avstanden til motoren.",
    "Вставьте два синих штифта в одну красную деталь. Добавьте чёрную проставку и вторую деталь. Снаружи наденьте каждую длинную тягу сразу на штифт наконечника и два штифта ступицы. Проверьте зазор до мотора.",
    "Setze beide blauen Stifte in eine rote Spitze. Ergänze den schwarzen Abstandhalter und die zweite Spitze. Drücke jede lange Strebe von außen auf den Stift der Spitze und die beiden Nabenstifte. Prüfe den Abstand zum Motor.",
    [-.6, -.45, -.5], tail[2:4])
neck = add([-1, -.36, -.5],
    [part(40490, 15, d*3, -4, -4, "Yxz") for d in sides] +
    [part(2780, 0, d*3.5, -4, z) for d in sides for z in (-1, 0)],
    "Pin the two 9L rails inside the grey brackets. Seven holes project towards the jaws. Keep the motor socket accessible.",
    "Fest to 9L-bjelker innenfor de grå vinklene. Sju hull stikker frem mot kjevene. Hold motorkontakten fri.",
    "Закрепите две балки 9L внутри серых угольников. Семь отверстий выступают к губкам. Сохраните доступ к разъёму мотора.",
    "Setze die beiden 9L-Träger innen an die grauen Winkel. Sieben Löcher ragen nach vorn zu den Backen. Lass die Motorbuchse frei.",
    right, top[:2])
add([.5, -.34, -1],
    [part(95652, 15, 0, -4, -7)] +
    [part(3707, 0, 0, -4, z) for z in (-8, -7)] +
    [part("4265c", 14, d*3.75, -4, z, "Zyx") for d in sides for z in (-8, -7)] +
    [part(3713, 71, d*x, -4, -7, "Zyx") for d in sides for x in (1, 2)],
    "Centre the ultrasonic head with two bushes on either side of the cross hole. Pass two 8L axles through the rails and rib. Fit four half bushes outside. Leave the jaws and tail unloaded.",
    "Sentrer ultralydhodet med to bøssinger på hver side av krysshullet. Før to 8L-aksler gjennom bjelker og ribbe. Sett fire halve bøssinger utenpå. La kjever og hale være uten last.",
    "Отцентрируйте датчик двумя втулками с каждой стороны крестового отверстия. Проведите две оси 8L через балки и ребро. Снаружи поставьте четыре полувтулки. Не нагружайте губки и хвост.",
    "Zentriere den Ultraschallkopf mit je zwei Buchsen auf beiden Seiten des Kreuzlochs. Führe zwei 8L-Achsen durch Träger und Steg. Setze außen vier halbe Buchsen auf. Lass Backen und Schwanz unbelastet.",
    [-.65, .32, -1], neck[:2])

build(__file__, "Three-axis grabber", "ev3-rbf contributors", source, steps, cover=front,
      front=[-.1, -.2, -1], back=[.18, -.22, 1], underside=[.25, 1, -.45])
