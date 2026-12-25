"""Independent placement script. Stud coordinates. Positive Y is down."""
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from assembly import part, tilt
info = next(r for r in json.loads((root / '../../../../catalogue.json').read_text(encoding='utf8'))
            if r['id'] == root.name)
rows = ['0 ' + info['profiles'][0]['name'] + ' | static reconstruction',
        '0 Name: model.ldr', '0 Author: ev3-rbf contributors, after ' + info['author'],
        '0 // ' + info['url'], '0 // See AUDIT.md for proposed joints and limitations.']
notes = []
both = (-1, 1)
V, W, D = 'yXz', 'zxy', 'xZy'  # pin along Y, pin along Z, gear along Y
BX, BY, BZ = 'zyX', 'zxy', 'Yxz'  # beam along X, Y or Z
# Straight beams: second local axis through holes, third axis along beam.


def p(pid, colour, x, y, z, axis='xyz'):
    part(rows, pid, colour, 20*x, 20*y, 20*z, axis)


def pin(x, y, z, axis='xyz'):
    p(2780, 0, x, y, z, axis)


def step(src, en, nb, ru, de, eye=(.68, -.58, 1), first=1):
    if notes:
        rows.append('0 STEP')
    rows.append('0 // ' + en)
    notes.append(dict(en=en, nb=nb, ru=ru, de=de, source=src, eye=eye, first=first))


def save(front):
    notes[-1]['front'] = front
    (root/'stages.json').write_bytes((json.dumps(notes, ensure_ascii=False, indent=2)+'\n').encode())
    (root/'model.ldr').write_bytes(('\n'.join(rows)+'\n').encode())

# Proposed bench variant. The two large outputs are transverse to each other.
front = (.38,-.48,-1)
left = (-.77,-.5,-1)
top = (.2,-1,-.4)
across = 'Zyx'
Ybeam = 'xZy'
Xbeam = 'yzx'

step('00:14–00:29',
     'Set EV3 flat with the screen up. In both outer vertical rows on the near side, put black pins in the lower two holes. Hang the white 3×5 angles with their short ends pointing inward. Keep the sockets accessible.',
     'Legg EV3 med skjermen opp. Sett svarte pinner i de to nederste hullene i hver ytre rekke på siden mot deg. Heng hvite 3×5-vinkler med kortendene innover. Hold kontaktene åpne.',
     'Положите EV3 экраном вверх. В двух крайних рядах ближней стенки вставьте чёрные штифты в нижние пары отверстий. Поставьте белые уголки 3×5 короткими концами внутрь. Не закрывайте порты.',
     'EV3 mit Anzeige nach oben hinlegen. An der nahen Seite schwarze Stifte in die unteren zwei Löcher der äußeren Reihen stecken. Weiße 3×5-Winkel mit den kurzen Enden nach innen einhängen. Buchsen freihalten.', front)
p('95646c01', 15, 3, -1, 19, across)
for s in both:
    x = 3+4*s
    for y in (0,1):
        pin(x,y,14.5,W)
    p(32526, 15, x, 4, 14, 'XZY' if s>0 else 'xzY')

step('01:30',
     'Lay the first large motor with the output toward you. Fit two bent white beams to the long side tabs, bends pointing up above the hub. Use a long blue pin in the first round hole before each cross. Fit a grey 9L across the front.',
     'Legg den første store motoren med utgangen mot deg. Fest to knekte hvite bjelker på langsidene med knekkene opp over navet. Bruk en lang blå pinne i første runde hull foran hvert kryss. Fest grå 9L foran.',
     'Поверните первый большой мотор валом к себе. Поставьте по бокам две белые изогнутые балки концами вверх над ступицей. В круглые отверстия перед крестами вставьте длинные синие штифты. Поперёк спереди поставьте серую 9L.',
     'Ersten großen Motor mit Abtrieb nach vorn legen. Zwei geknickte weiße Balken an den seitlichen Laschen befestigen, Knicke über der Nabe nach oben. Je einen langen blauen Stift vor das Kreuz setzen. Grauen 9L vorne quer befestigen.',left,2)
p(95658, 15, -2, 0, 11, 'zyX')
for z in (9,13):
    p(32009, 15, -2, 0, z, 'YzX')
    p(6558, 1, 5, 0, z, W if z==9 else 'Zyx')
p(40490, 71, 4, 0, 8, Xbeam)
for x in (1,4):
    pin(x,0,8.5,W)

step('02:14–03:00',
     'Put the black 36-tooth wheel on the upper 10L axle between the two white tips. Fit a rear bush. Pin the short black crank to a spoke one hole off centre and push its cross onto the same axle. Fit the frame to the two EV3 angles.',
     'Sett svart hjul med 36 tenner på øvre 10L-aksel mellom de hvite tuppene. Sett en bøssing bak. Fest kort svart sveiv til et eikehull ett hakk fra midten. Skyv krysset på samme aksel. Fest rammen til vinklene på EV3.',
     'Поставьте чёрное колесо на 36 зубьев на верхнюю ось 10L между белыми стойками. Сзади поставьте втулку. Закрепите короткий чёрный кривошип штифтом на спице в одном отверстии от центра. Наденьте крест на ту же ось. Соедините раму с уголками EV3.',
     'Schwarzes 36er-Rad oben auf die 10L-Achse zwischen den weißen Spitzen stecken. Hinten Buchse ansetzen. Kurze schwarze Kurbel ein Loch neben der Nabe an die Speiche stecken und ihr Kreuz auf dieselbe Achse schieben. Rahmen mit beiden EV3-Winkeln verbinden.',front)
p(3737, 0, -2, -3, 8.5, W)
p(32498, 0, -2, -3, 7)
p(3713, 4, -2, -3, 8)
p(60483,0,-2,-3,6,'yzx')
pin(-1,-3,6.5,W)
pin(1,0,13.5,W)

step('03:31–04:30',
     'Feed the grey 5L through the black 12-tooth double bevel into the red hub below. Add the yellow half bush. Leave three studs between shaft centres. Turn the 12t half a tooth to put a gap under a large tooth. Three input teeth should move three large-wheel teeth, one third the angle.',
     'Tre grå 5L gjennom det svarte doble 12-tenners hjulet inn i det røde navet under. Sett på gul halvbøssing. Bruk tre hulls senteravstand. Drei 12t en halv tann så en stor tann går i mellomrommet. Tre tenner flytter også det store tre tenner, en tredel av vinkelen.',
     'Вставьте серую 5L через двойную шестерню на 12 зубьев в нижнюю красную ступицу. Добавьте жёлтую полувтулку. Между осями три модуля. Поверните малую на ползуба до зацепления, затем на три зуба. Большая пройдёт три зуба, то есть втрое меньший угол.',
     'Grauen 5L durch das schwarze 12er-Doppelkegelrad unten in die rote Nabe stecken. Gelbe Halbbuchse aufsetzen. Drei Noppen Achsabstand prüfen. Das 12er um einen halben Zahn bis zur Lücke drehen, dann um drei Zähne. Das große folgt um drei Zähne mit einem Drittel des Winkels.', front)
# Both wheel files have a tooth on each cardinal axis. Key the small
# shaft and half-bush to its tooth gap by half a 12t pitch.
from math import sin, cos, radians
cp,sp12=cos(radians(15)),sin(radians(15))
index12=(cp,-sp12,0, sp12,cp,0, 0,0,1)
p(32073, 71, -2, 0, 8.5, (0,cp,-sp12, 0,sp12,cp, 1,0,0))
p(32270, 0, -2, 0, 7, index12)
p('32123b', 14, -2, 0, 6.25, index12)

step('04:30–06:01',
     'Build the lift separately. Seat the medium motor between two grey 5L side bars. Pin each bar to both round holes in the bottom tab and add a vertical 7L at the front. Hold its output facing you. Keep the cable hole at the rear clear.',
     'Bygg løftet separat. Legg medium motor mellom to grå 5L. Fest hver side i begge runde hull under motoren. Fest en stående 7L foran. Hold utgangen mot deg. La kontakten bak være fri.',
     'Отдельно соберите подъёмник. Зажмите средний мотор между двумя серыми 5L. Соедините их с круглыми отверстиями нижней лапки. Спереди добавьте две вертикальные 7L. Поверните вал к себе. Оставьте доступ к заднему порту.',
     'Hub getrennt bauen. Mittleren Motor zwischen zwei graue 5L setzen. Jede Strebe mit beiden Rundlöchern der unteren Lasche verbinden. Vorn je einen senkrechten 7L anstecken. Abtrieb zu dir drehen. Hintere Buchse frei lassen.',left,5)
p(99455, 71, -2, -8, 3.5)
for s in both:
    x=-2+2*s
    p(32316, 71, x, -6, 6, BZ)
    for z in (5,7):
        pin(x-.5*s,-6,z)
    p(32524, 71, x+s, -6, 4, BY)
    pin(x+.5*s,-6,4)
    p(6558, 1, x,-7,4,'xyz' if s<0 else 'XYz')

step('06:01',
     'Fit a 3L axle and tan bevel to the medium motor. Run a second 5L axle across the front, with the other tan bevel at a right angle. Index the transverse shaft half a tooth (15°) for the mesh. Pin two black cross blocks to the lower bar and join their upper crosses to the uprights with blue axle pins. Key the bar to the sweep axle. Check both axes with the motors off.',
     'Sett 3L-aksel og lyst konisk hjul på middels motor. Før en 5L på tvers med et tilsvarende hjul i rett vinkel. Drei tverrakselen en halv tann (15°) til inngrep. Fest to svarte kryssblokker på nedre tverrbjelke. Koble de øvre kryssene til stolpene med blå akselpinner. Lås bjelken på svingakselen. Prøv begge aksler med motorene av.',
     'На средний мотор поставьте ось 3L и бежевую коническую шестерню. Спереди поперёк вставьте ось 5L со второй шестернёй под прямым углом. Поверните поперечную ось на ползуба (15°) до зацепления. На нижней поперечине закрепите два чёрных блока. Верхние кресты соедините со стойками синими штифтами. Зафиксируйте поперечину на оси поворота. Проверьте обе оси без питания.',
     '3L-Achse und helles Kegelrad auf den mittleren Motor stecken. Vorn 5L quer mit dem zweiten Kegelrad im rechten Winkel einsetzen. Querachse für den Eingriff um einen halben Zahn (15°) drehen. Zwei schwarze Kreuzverbinder an den unteren Querbalken stecken. Obere Kreuze mit blauen Achsstiften an den Pfosten befestigen. Querbalken mit der Schwenkachse verbinden. Beide Achsen stromlos prüfen.',front)
p(4519, 71, -2, -8, 3, W)
p(6589, 19, -2, -8, 1.85, 'XyZ')
p(32073, 71, -3, -8, 1, tilt('xyz',15))
p(6589, 19, -2.85, -8, 1, tilt(across,15))
p(32524, 71, -2, -3, 5, Xbeam)
for x in (-4,0):
    p(42003,0,x,-3,4)
    p(43093,1,x+(-.5 if x<0 else .5),-4,4,'xyz' if x<0 else 'XYz')
    pin(x,-3,4.5,W)
p(60483, 0, -2, -3, 4, 'yzx')
pin(-1,-3,4.5,W)

step('06:48',
     'Prepare the second large motor with its red hub facing right. At the upper tab insert a black pin and a long blue pin, blue axle pin between them. Fit the black strip and outer 9L with the red foot. Build a white leg down from the lower row and bend its foot toward the hub.',
     'Vend det røde navet på den andre store motoren mot høyre. Sett en svart og en lang blå pinne med blå akselpinne mellom dem i øvre flik. Fest den svarte listen og ytre 9L med rød fot. Bygg et hvitt ben fra nedre rad med foten mot navet.',
     'Поверните ступицу второго большого мотора вправо. В верхнюю лапку вставьте чёрный и длинный синий штифты, синий осевой между ними. Добавьте чёрную планку и наружную 9L с красной опорой. От нижнего ряда опустите белую ножку носком к ступице.',
     'Zweite große Motornabe rechts ausrichten. In die obere Lasche einen schwarzen und einen langen blauen Stift mit blauem Achsstift dazwischen stecken. Schwarze Leiste und äußeren 9L mit rotem Fuß ansetzen. Weißes Bein unten ansetzen, Fuß zur Nabe richten.', front,7)
p(95658, 15, -9, -1, 0, 'XyZ')
pin(-8.5,-4,2)
p(6558,1,-9,-4,4)
p(60483,0,-10,-4,3,BZ)
p(43093,1,-10.5,-4,3)
p(40490,71,-11,-1,3,BY)
p(32140,4,-10,1,3,BY)
for y in (2,3):
    pin(-10.5,y,3)
p(43093, 1, -8.5, -4, 3, 'XYz')
p(32523, 0, -8, -4, 3, BZ)
p(32526, 15, -7, 3, 7, 'zXY')
for z in (7,9):
    pin(-7.5,-1,z)

step('07:31',
     'Lay the white 15L rails parallel with one empty row between them. Pin the flat 5×7 frame into holes 1 and 5 from the left. Set the third rail on edge beside the motor foot. Join it to the frame with two 7L axles, spacing each shaft with three bushes.',
     'Legg hvite 15L parallelt med én tom rad imellom. Fest en flat 5×7-ramme i hull 1 og 5 fra venstre. Reis den tredje skinnen på kant ved motorfoten. Fest den til rammen med to 7L-aksler og tre bøssinger mellom delene på hver aksel.',
     'Положите белые 15L параллельно с зазором в один ряд. Плашмя прикрепите раму 5×7 в первое и пятое отверстия слева. Рядом с ножкой мотора поставьте третью рейку на ребро. Соедините её с рамой двумя осями 7L с тремя втулками на каждой.',
     'Weiße 15L parallel mit einer freien Reihe dazwischen auslegen. Flachen 5×7-Rahmen in Loch 1 und 5 von links anstecken. Dritte Schiene hochkant an den Motorfuß stellen. Zwei 7L-Achsen mit je drei Buchsen Abstand zum Rahmen durchstecken.',top,7)
p(64179,71,0,3,2)
for z in (1,3):
    p(32278,15,5,4,z,BX)
    for x in (-2,2):
        pin(x,3.5,z,V)
p(32278,15,-6,3,5,BZ)
pin(-6.5,3,7)
for z in (0,4):
    p(44294,71,-4,3,z)
    for x in (-7,-5,-4,-3,-1):
        p(3713,4,x,3,z,across)

step('08:24',
     'Stand the two 5×7 frames seven holes high with a one-stud gap. Face the vertical rows toward you. Test a straight axle through both front rows at the third hole from the top. Remove it. Reserve the next-to-bottom hole in the right frame for the gear shaft.',
     'Sett to 5×7-rammer sju hull høyt med ett hulls mellomrom. Vend de loddrette radene mot deg. Prøv en rett aksel gjennom begge fremre rader i tredje hull ovenfra. Ta den ut. Hold nest nederste hull i høyre ramme ledig til tannhjulsakselen.',
     'Поставьте две рамы 5×7 высотой в семь отверстий с зазором в один модуль. Выведите вертикальные ряды вперёд. Проверьте прямой осью третье отверстие сверху в обоих передних рядах. Выньте её. Предпоследнее отверстие снизу справа оставьте для вала шестерни.',
     'Zwei 5×7-Rahmen sieben Löcher hoch mit einer Noppe Abstand aufstellen. Senkrechte Reihen nach vorn richten. Eine gerade Achse probeweise durchs dritte Loch von oben in beiden vorderen Reihen schieben. Entfernen und rechts das zweite Loch von unten für die Zahnradachse freihalten.',front,9)
for x in (10,12):
    p(64179,71,x,0,2,BY)

step('09:01',
     'Bridge the frames with two red 3L bars on top, a hole in from each edge. Pin the grey 5L crosspiece between the feet from below. Join the black block at the front, its cross on the left. Leave the four outer foot holes free for the rails.',
     'Forbind rammene med to røde 3L oppe, ett hull innenfor hver kant. Fest grå 5L mellom føttene nedenfra. Koble på den svarte blokken foran med krysset til venstre. La fire ytre hull i føttene stå åpne til skinnene.',
     'Соедините рамы сверху двумя красными 3L, отступив по отверстию от каждого края. Снизу между опорами поставьте серую 5L поперёк. Спереди присоедините чёрный блок крестом влево. Оставьте четыре крайних отверстия опор под рейки.',
     'Rahmen oben mit zwei roten 3L eine Reihe vom jeweiligen Rand verbinden. Grauen 5L quer zwischen den Füßen von unten ansetzen. Schwarzen Block vorne mit Kreuz links anstecken. Vier äußere Fußlöcher für die Schienen freihalten.',left,9)
for z in (1,3):
    p(32523,4,11,-4,z,BX)
    for x in (10,12):
        pin(x,-3.5,z,V)
p(32316,71,11,3,2)
p(42003,0,11,4,0,'zxy')
pin(11,3.5,0,V)

step('09:24–10:08',
     'Anchor the upper grey elbow with a blue axle pin and the lower with a red 2L axle. Thread a 7L vertically through upper eye, half bush, worm, half bush and lower eye. Seat the black knob. Pass an 8L through the 24-tooth gear, bush and right frame. Leave its rear end open.',
     'Fest øvre grå vinkel med blå akselpinne, nedre med rød 2L. Før en 7L loddrett gjennom øvre øye, halvbøssing, snekkeskrue, halvbøssing og nedre øye. Sett på svart ratt. Tre 8L gjennom 24-tenners hjul, bøssing og høyre ramme. La bakenden stå fri.',
     'Верхний уголок закрепите синим осевым штифтом, нижний красной осью 2L. Сверху на 7L наденьте верхнюю опору, полувтулку, червяк, полувтулку и нижнюю опору. Поставьте ручку. Пропустите 8L через колесо на 24 зуба, втулку и правую раму. Сзади оставьте место.',
     'Oberen Winkel mit blauem Achsstift, unteren mit roter 2L-Achse befestigen. Auf 7L von oben Auge, Halbbuchse, Schnecke, Halbbuchse und unteres Auge auffädeln. Knopf aufsetzen. 8L durch 24er-Rad, Buchse und rechten Rahmen führen. Hinteres Ende frei lassen.', front,9)
for y in (0,4):
    p(32013,71,10,y,-2,'yxZ')
p(43093,1,10,0,-.5,'Zyx')
p(32062,4,10,4,-.5,W)
p(44294,71,10,1,-2,V)
p(4716,71,10,2,-2,D)
for y in (.75,3.25):
    p('32123b',14,10,y,-2,D)
p(32072,0,10,-1.5,-2,D)
p('3648b',72,12,2,-2)
p(3707,0,12,2,1.5,W)
p(3713,4,12,2,-1)

step('10:28–11:18',
     'Fit the white 3×5 arm behind the front wall. Key a black 2L to the shaft and pin its other hole to the white arm. Add the red upright on the front face with pins at its ends. Put a bush on either side of the rear wall. Turn the knob one turn toward opening. Keep the arm free.',
     'Sett hvit 3×5 bak frontveggen. Tre svart 2L på akselen og fest det andre hullet til den hvite armen. Fest rød stolpe foran med pinner i endene. Sett bøssinger på hver side av bakveggen. Drei rattet én omdreining i åpningsretningen. Armen skal gå fritt.',
     'Поставьте белый рычаг 3×5 за передней стенкой. Наденьте чёрную 2L крестом на вал, второе отверстие соедините с рычагом. Спереди закрепите красную стойку штифтами по концам. Поставьте втулки по обе стороны задней стенки. Откройте на оборот ручки и проверьте ход.',
     'Weißen 3×5-Arm hinter die Vorderwand setzen. Schwarzen 2L mit Kreuz auf die Welle stecken und das zweite Loch mit dem Arm verbinden. Rote Strebe vorne an beiden Enden anstecken. Hinterwand beidseitig mit Buchsen sichern. Zum Öffnen den Knopf einmal drehen. Freigang prüfen.',(1,-.25,.65),9)
p(32526,15,14,-2,1,'Xzy')
p(60483,0,12,2,2,'yzx')
pin(13,2,1.5,W)
p(32523,4,14,-1,0,Ybeam)
for y in (-2,0):
    pin(14,y,.5,W)
for z in (3,5):
    p(3713,4,12,2,z)

step('11:33',
     'Start the driven jaw separately. Press the round ends of eight blue axle pins into the 40-tooth wheel, in four adjacent pairs. All crosses face the egg. Pass a black 6L axle into the centre with its end flush on the pin side.',
     'Bygg drivskålen separat. Trykk runde ender på åtte blå akselpinner parvis inn i hjulet med 40 tenner. La alle kryss vende mot egget. Før svart 6L gjennom midten i flukt med hjulflaten mot pinnene.',
     'Отдельно соберите ведущую чашку. Вставьте круглые концы восьми синих штифтов четырьмя парами в колесо на 40 зубьев. Кресты направьте к яйцу. Вставьте чёрную ось 6L в центр заподлицо с лицевой стороной.',
     'Antriebsschale separat bauen. Runde Enden von acht blauen Achsstiften paarweise ins 40er-Rad drücken. Kreuze zum Ei richten. Schwarze 6L-Achse bündig zur Radfläche auf der Stiftseite einschieben.', (1,-.25,-.35),13)
p(3649, 71, -7, -1, 0, across)
p(3706, 0, -9.5, -1, 0)
ring = [(s*.5,t*1.5) for s in both for t in both]
ring += [(z,y) for y,z in ring]
for y,z in ring:
    p(43093, 1, -6.5, y-1,z)

step('12:02',
     'Slide a yellow half bush onto each blue cross. Bridge each pair with one black flexible connector. The four soft faces form a shallow cup. Check that every corner holds equally.',
     'Skyv en gul halvbøssing på hvert blått kryss. Forbind hvert par med ett svart fleksibelt ledd. De fire myke flatene danner en grunn skål. Sjekk likt feste i hvert hjørne.',
     'Наденьте на каждый крест жёлтую полувтулку. Каждую пару соедините чёрной гибкой муфтой. Получится неглубокая чашка. Проверьте, что все четыре опоры держатся одинаково.',
     'Über jedes blaue Kreuz eine gelbe Halbbuchse schieben. Paare mit je einem schwarzen flexiblen Verbinder überbrücken. Die vier weichen Flächen bilden eine flache Schale. Gleichmäßigen Halt prüfen.', (1,-.42,-.61),13)
for y,z in ring:
    p('32123b',14,-6.25,y-1,z,across)
for s in both:
    p(45590, 0, -5.5, -1.5, s*1.5, 'yzx')
    p(45590, 0, -5.5, s*1.5-1, -.5, 'zYx')

step('12:52–12:59',
     'Set four tan axle pins a quarter turn apart with crosses to the egg. Fit the blue cross into the central axle hole. Join its round end and the round end of a fifth tan pin in the grey sleeve. Couple the exposed cross to the grey 7L with the red joiner.',
     'Sett fire lyse akselpinner en kvart omdreining fra hverandre med kryssene mot egget. Sett det blå krysset i midthullet. Skjøt den runde enden og den runde enden av en femte lys pinne i grå hylse. Koble det frie krysset til grå 7L med rød skjøt.',
     'Поставьте четыре бежевых осевых штифта через четверть оборота крестами к яйцу. Вставьте синий крест в центр. Круглые концы синего и пятого бежевого штифтов соедините серой муфтой. Свободный крест соедините красной муфтой с серой осью 7L.',
     'Vier beige Achsstifte im Viertelkreisabstand mit Kreuzen zum Ei setzen. Blaues Kreuz mittig einstecken. Runde Enden des blauen und eines fünften beigen Stifts in der grauen Hülse verbinden. Freies Kreuz durch roten Verbinder mit der grauen 7L-Achse verbinden.', left,15)
jaw = 3.05  # drive at neutral. First visible contact face is x = 14 - .45
p(3649,71,jaw,-1,0,across)
for y,z in ((-.5,-1.5),(1.5,-.5),(.5,1.5),(-1.5,.5)):
    p(3749,19,jaw-.5,y-1,z,'XYz')
p(43093,1,jaw+.5,-1,0,'XYz')
p(62462,71,jaw+1.5,-1,0)
p(3749,19,jaw+2.5,-1,0)
p(59443,4,jaw+3.5,-1,0,across)
p(44294,71,jaw+7,-1,0)

step('13:12–13:20',
     'Pin both feet and the crosspiece to the rails. Slide the 7L through both aligned holes to the red face. Return the white arm upright. Turning the knob inward should push the spindle. To reopen, follow the retreating arm by hand. Fit the left cup and attach the rear rail to the EV3 brackets.',
     'Fest føttene og tverrbjelken på skinnene. Tre 7L gjennom begge hullene frem til rød flate. Reis den hvite armen igjen. Rattet skal skyve spindelen innover. Før den tilbake for hånd når armen går ut. Monter venstre skål og koble bakre skinne til EV3-festene.',
     'Закрепите обе опоры и перемычку на рейках. Введите 7L через оба отверстия до красного упора. Верните рычаг в вертикальное положение. При закрытии рычаг толкает ось. При открытии отведите её рукой вслед за рычагом. Установите левую чашку и соедините заднюю рейку с EV3.',
     'Füße und Querstrebe auf Schienen stecken. 7L durch beide Löcher zur roten Fläche schieben. Weißen Hebel wieder aufrichten. Beim Schließen schiebt er die Spindel. Beim Öffnen Spindel von Hand nachführen. Linke Schale aufsetzen und hintere Schiene mit EV3 verbinden.',front)
for x in (10,11,12):
    for z in (1,3):
        pin(x,3.5,z,V)
p(41239,71,5,3,7)
p(32316,71,3,2,13,BX)
p(32523,0,0,3,13,BX)
for x in (-1,7):
    p(42003,0,0 if x<0 else 6,4,13,'zxy' if x<0 else 'ZXy')
    p(43093,1,x,4,13.5,'Zyx')
for x in (1,5):
    p(6558,1,x,3,13,V)
pin(0,3.5,13,V)
for z in (1,3):
    pin(5,3.5,z,V)

step('13:32–14:02',
     'Make the marker fork separately. Stand the two grey 9L bars parallel. Separate them with yellow 3L bars at holes 2 and 7 from the top. Set the yellow bars upright. Use long pins through their middle and upper holes. Pin a white angle alongside the lower bar with the foot pointing forward.',
     'Lag pennegaffelen separat. Sett to grå 9L parallelt. Legg gule 3L mellom dem i hull 2 og 7 ovenfra. Reis de gule bjelkene. Bruk lange pinner i midtre og øvre hull. Sett en hvit vinkel på siden nederst med foten fremover.',
     'Отдельно соберите вилку для фломастера. Параллельно поставьте серые 9L. Между ними поставьте жёлтые 3L во второе и седьмое отверстия сверху. Поставьте жёлтые балки вертикально, длинные штифты в среднее и верхнее отверстия. Внизу сбоку закрепите белый уголок носком вперёд.',
     'Stifthalter separat bauen. Zwei graue 9L parallel stellen. Gelbe 3L bei Loch 2 und 7 von oben dazwischen legen. Gelbe Balken hochkant stellen. Lange Stifte in die mittleren und oberen Löcher stecken. Weißen Winkel unten seitlich befestigen, Fuß nach vorn.',left,17)
for x in (-3,-1):
    p(40490, 71, x, -8, -1, BY)
for y in (-11,-6):
    p(32523, 14, -2, y, -1, BY)
    for dy in (-1,0):
        p(6558, 1, -2, y+dy, -1)
p(32526,15,-4,-7,-1,'ZXy')
for y in (-5,-4):
    pin(-3.5,y,-1)

step('14:12–14:42',
     'Bring the fork to the bevel shaft. Fit the 12-tooth wheel to the outer end and the 20-tooth wheel to the parallel fork axle two holes forward. Seat the pen on the rear faces of the yellow bars, between the greys. Loop an elastic over each end and around the barrel.',
     'Sett gaffelen ved vinkelakselen. Fest 12-tenners hjul ytterst og 20-tenners hjul på parallell aksel to hull foran. Plasser tusjen bak de gule bjelkene, mellom de grå. Legg strikk over hver ende rundt tusjen.',
     'Подведите вилку к конической передаче. Снаружи насадите шестерню на 12 зубьев, двумя отверстиями ближе на параллельную ось вилки поставьте колесо на 20 зубьев. Прижмите фломастер сзади к жёлтым балкам между серыми и закрепите резинками сверху и снизу.',
     'Gabel an die Kegelradachse halten. Außen 12er-Rad aufsetzen, zwei Löcher weiter vorn 20er auf die parallele Gabelachse. Stift hinten an die gelben Balken zwischen den grauen anlegen. Oben und unten je ein Gummiband um den Schaft legen.',left)
p(32270, 0, -5, -8, 1, tilt(across,15))
p(18575, 0, -5, -8, -1, across)
p(3706, 0, -2.5, -8, -1)
p(32524, 71, -4, -8, 2, BZ)
pin(-4.5,-8,4)

step('14:52–14:57',
     'Key a black 2L to the 6L axle and pin its round end one hole higher on the fork. With power off and pen raised, put a practice egg between the jaws. Slide the right spindle in until both ends just touch. Turn by hand and check pen clearance. Sudanov uses A spin, B sweep, C lift. The classroom profile uses A for lift. Check the program before wiring.',
     'Sett svart 2L på 6L-akselen og fest det runde hullet ett hakk lenger opp på gaffelen. Slå av, hev tusjen og sett inn et øvingsegg. Skyv høyre spindel til lett kontakt. Drei for hånd og sjekk klaring til tusjen. Sudanov bruker A rotasjon, B sving og C løft. Skoleprofilen bruker A til løft. Sjekk programmet før tilkobling.',
     'Наденьте чёрную 2L на ось 6L и закрепите второе отверстие на одно выше на вилке. Отключите питание и поднимите фломастер. Вставьте макет яйца и подвиньте правую ось до лёгкого касания. Вручную проверьте вращение и зазор. У Суданова A вращает яйцо, B перемещает, C поднимает фломастер. В учебном профиле подъём на A. Сверьтесь с программой.',
     'Schwarzen 2L mit Kreuz auf die 6L-Achse stecken und Rundloch ein Loch höher an der Gabel befestigen. Strom aus, Stift anheben und ein Übungsei einlegen. Rechte Spindel bis zur leichten Berührung einschieben. Von Hand drehen und Abstand zur Spitze prüfen. Sudanov nutzt A zum Drehen, B zum Schwenken und C zum Heben. Im Schulprofil hebt A. Vor dem Anschluss Programm prüfen.', front)
p(60483,0,0,-8,-1,'ZxY')
pin(-.5,-9,-1)
# Check actual transforms written to LDraw. All local offsets below are stud units.
from math import cos, sin, radians, dist, hypot

def at(pid, center, offset=(0, 0, 0), through=None):
    """Locate a local bearing, pin or gear. through is (local axis, world axis)."""
    def transform(m, v):
        return tuple(sum(a*b for a,b in zip(row,v)) for row in (m[:3], m[3:6], m[6:]))
    for line in rows:
        f = line.split()
        if f[0] != '1' or f[14] != str(pid)+'.dat':
            continue
        q = tuple(float(t)/20 for t in f[2:5])
        if dist(q,center) > 1e-6:
            continue
        m = tuple(map(float, f[5:14]))
        if through:
            i,j = through
            assert abs(abs(m[j*3+i])-1) < 1e-6, (pid,q,through)
        return tuple(a+b for a,b in zip(q,transform(m,offset)))
    raise AssertionError((pid, center))

def axis(k, *points):
    """A common line along axis k. Compare both perpendicular coordinates."""
    q = points[0]
    for p0 in points[1:]:
        assert all(abs(p0[j]-q[j]) < 1e-6 for j in range(3) if j != k), (k,q,p0)
X,Y,Z = range(3)

# The narrow side of 64179 alternates X and Z holes. Crosses on 43093 face +local X.
sp = at(44294, (jaw+7,-1,0), through=(X,X))
axis(X, sp, at(3649,(jaw,-1,0),through=(Z,X)), at(59443,(jaw+3.5,-1,0),through=(Z,X)),
     at(95658,(-9,-1,0),through=(X,X)), at(3649,(-7,-1,0),through=(Z,X)),
     *(at(64179,(x,0,2),(-2,0,-1),(Y,X)) for x in (10,12)))
for y,z in ring:
    end = at(43093,(-6.5,y-1,z),(1,0,0))
    assert dist(end,(-5.5,y-1,z)) < 1e-6
    axis(X,end,at('32123b',(-6.25,y-1,z),through=(Z,X)))
for pid,x,direction in ((43093,jaw+.5,-1),(3749,jaw+2.5,1)):
    assert abs(at(pid,(x,-1,0),(1,0,0))[X]-x-direction)<1e-6

wheel = at('3648b',(12,2,-2),through=(Z,Z))
worm = at(4716,(10,2,-2),through=(Z,Y))
axis(Y, worm, at(44294,(10,1,-2),through=(X,Y)),
     *(at(32013,(10,y,-2),through=(X,Y)) for y in (0,4)))
assert abs(wheel[X]-worm[X])==2  # 24/16 + nominal half-stud worm pitch radius
assert wheel[Z]==worm[Z]
axis(Z,wheel,at(3707,(12,2,1.5),through=(X,Z)),
     *(at(64179,(12,0,2),(z,0,2),(X,Z)) for z in (-2,2)),
     at(60483,(12,2,2),through=(Y,Z)), at(32526,(14,-2,1),(2,0,4),(Y,Z)))
axis(Z,at(60483,(12,2,2),(0,0,1)),at(32526,(14,-2,1),(1,0,4)),
     at(2780,(13,2,1.5),through=(X,Z)))
face = at(32523,(14,-1,0),through=(Y,Z))
for y in (-2,0):
    axis(Z, at(32523,face,(0,0,y+1)),at(32526,(14,-2,1),(0,0,y+2)),
         at(2780,(14,y,.5),through=(X,Z)))

# One turn of a single-start worm moves the elbow 15 degrees. Intersect its
# 0.45-stud half-width straight flank with the spindle line. The real bevel
# on the axle end means first contact can differ from the centre-line value.
previous = 0
for i in range(61):
    a=radians(i*15/60)
    c,s=cos(a),sin(a)
    dx=face[X]-wheel[X]-.45
    h=wheel[Y]-sp[Y]
    tip=wheel[X]+(dx+h*s)/c
    stroke=tip-(sp[X]+3.5)
    assert previous-1e-6 <= stroke < .9
    assert jaw+4.5+stroke < 9.5  # red joiner clears first bearing
    assert sp[X]+3.5+stroke > 12.5  # through both uprights
    # Axle radius envelope in the moving red bar's local vertical coordinates.
    for dy in (-.3,.3):
        assert 2 <= (h+dy+dx*s)/c <= 4
    previous=stroke
assert .85 < stroke < .87

# Sweep and pen. 36/12 and 12/20 use module 1 mm, or 1/8 of a stud.
large = at(32498,(-2,-3,7),through=(Z,Z))
small = at(32270,(-2,0,7),through=(Z,Z))
assert dist(large,small)==(36+12)/16
for pid,q,local in [(32270,small,(1,0,0)),('32123b',(-2,0,6.25),(1,0,0)),
                    (32073,(-2,0,8.5),(0,1,0))]:
    assert dist(at(pid,q,local),(q[0]+cp,q[1]+sp12,q[2])) < 1e-6
assert dist(at(32498,large,(0,1,0)),(-2,-2,7)) < 1e-6
axis(Z,small,at(32073,(-2,0,8.5),through=(X,Z)),at(95658,(-2,0,11),through=(X,Z)))
axis(Z,at(32498,large,(1,0,0)),at(60483,(-2,-3,6),(0,0,1)),at(2780,(-1,-3,6.5),through=(X,Z)))
axis(Z,large,at(60483,(-2,-3,6),through=(Y,Z)),at(3737,(-2,-3,8.5),through=(X,Z)),
     *(at(32009,(-2,0,z),(3,0,0),(Y,Z)) for z in (9,13)),
     at(60483,(-2,-3,4),through=(Y,Z)))
# The 12t bevel backs face outward. A .85 offset leaves the +.35 tooth
# ends half a stud from the two-axis intersection, with .50 stud keyed.
bevel=at(6589,(-2,-8,1.85),through=(Z,Z))
axis(Z,bevel,at(4519,(-2,-8,3),through=(X,Z)),at(99455,(-2,-8,3.5),through=(Z,Z)))
for b in (bevel,at(6589,(-2.85,-8,1))):
    assert abs(dist(b,(-2,-8,1))-.85)<1e-6
drive=at(32270,(-5,-8,1),through=(Z,X))
fork=at(18575,(-5,-8,-1),through=(Z,X))
for pid,q in [(32270,drive),(6589,(-2.85,-8,1)),(32073,(-3,-8,1))]:
    assert dist(at(pid,q,(0,1,0)),(q[0],q[1]+cp,q[2]+sp12)) < 1e-6
assert dist(at(18575,fork,(0,1,0)),(-5,-7,-1)) < 1e-6
assert dist(drive,fork)==(12+20)/16
axis(X,drive,at(32073,(-3,-8,1),through=(X,X)),at(6589,(-2.85,-8,1),through=(Z,X)),
     at(32524,(-4,-8,2),(0,0,-1),(Y,X)))
axis(X,fork,at(3706,(-2.5,-8,-1),through=(X,X)),at(60483,(0,-8,-1),through=(Y,X)),
     at(32524,(-4,-8,2),(0,0,-3),(Y,X)),
     *(at(40490,(x,-8,-1),through=(Y,X)) for x in (-3,-1)))
axis(X,at(2780,(-.5,-9,-1),through=(X,X)),at(60483,(0,-8,-1),(0,0,1)),
     at(40490,(-1,-8,-1),(0,0,-1)))
assert not any(line.startswith('1 ') and line.split()[2:5]==['-40','-180','-20']
               and line.endswith('6558.dat') for line in rows)

save([.38,-.54,-1])
