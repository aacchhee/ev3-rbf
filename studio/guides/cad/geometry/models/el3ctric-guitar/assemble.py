"""Independent placement script. Stud coordinates. Positive Y is down."""
from math import cos, sin, radians, asin, degrees, hypot, dist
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

# Front is the display face. Lay the neck pointing to the left, screen up.
eye = (.32, -1.0, -1)
back = (.35, .95, -1)
side = (.7, -.45, -1)

step('pp. 2–3',
     'Hold the black 15L edge on. From the far side put long pins in holes 1, 5, 6, 8, 10 and 12 from the tip. Add the short pin in 3. Press the 13L and the short angle behind it. Leave a three-hole slot for the sensor.',
     'Sett svart 15L på kant. Sett lange pinner bakfra i hull 1, 5, 6, 8, 10 og 12 fra spissen. Sett kort pinne i 3. Fest 13L og vinkelen bak. La tre hull stå åpne for sensoren.',
     'Поставьте чёрную 15L на ребро. Сзади вставьте длинные штифты в 1, 5, 6, 8, 10 и 12 от конца. В 3 поставьте короткий. Добавьте сзади 13L и уголок. Оставьте три отверстия для датчика.',
     'Stelle den schwarzen 15L hochkant. Von hinten lange Stifte ab der Spitze in 1, 5, 6, 8, 10 und 12, kurzen in 3 stecken. 13L und Winkel dahinter setzen. Drei Löcher für den Sensor freilassen.', eye)
p(32278, 0, -16, 1, 1, 'yzx')
p(41239, 0, -21, 1, 0, 'yzx')
for x in (-23, -19, -18, -16, -14, -12):
    p(6558, 1, x, 1, 0, 'Zyx')
pin(-21, 1, .5, W)
p(32526, 0, -9, 5, 0, 'XZY')
pin(-11, 1, .5, W)

step('pp. 4–5',
     'Aim the infrared window along the neck. Seat the two round tab holes over the pins, then close the near side with the other 15L. Keep the lens above the rail and its central cross empty.',
     'Sikt IR-vinduet langs halsen. Sett de to runde hullene på pinnene. Lukk nærmeste side med den andre 15L. Hold linsen over skinnen og midtkrysset tomt.',
     'Направьте ИК-окно вдоль грифа. Посадите два круглых отверстия на штифты и закройте ближнюю сторону второй 15L. Линза выше рейки, средний крест свободен.',
     'Richte das IR-Fenster den Hals entlang. Beide runden Löcher aufstecken und die nahe Seite mit dem zweiten 15L schließen. Linse über der Schiene und mittleres Kreuz frei halten.', (-.66,-.48,-1))
p(95654, 71, -13, 1, 0, 'Zyx')
p(32278, 0, -16, 1, -1, 'yzx')
for x in (-17,-10):
    p(6558, 1, x, 1, 0, W)
pin(-20, 1, -.5, W)

step('pp. 6–8',
     'Run the 9L spine right from the base of the angle. Pin the bent braces on both sides. Pass the 7L and 9L axles across the joint. Put a red connector on each end and bend the 25 cm lead away from the lens. Check both crosses.',
     'La 9L gå til høyre fra vinkelen. Fest knekte avstivere på begge sider. Før akslene 7L og 9L på tvers. Fest røde blokker ytterst og bøy kabelen på 25 cm bort fra linsen. Sjekk begge kryss.',
     'От низа уголка направьте 9L вправо. По бокам прикрепите изогнутые распорки. Пропустите поперёк оси 7L и 9L. Наденьте красные блоки на концы. Отведите кабель 25 см от линзы. Проверьте кресты.',
     'Führe den 9L vom Winkel nach rechts. Knickstreben beidseitig anstecken. 7L und 9L quer durchstecken. Rote Verbinder auf die Enden setzen. Die 25-cm-Leitung von der Linse wegführen. Beide Kreuze prüfen.',side)
p(40490, 0, -4, 6, 0, 'yzx')
for s in both:
    p(32009, 0, -9, 6, s, 'YzX')
    for z in (3,4):
        p(42003, 4, -6, 2, s*z, 'zxy')
    for y in (1,2):
        pin(-4.5, y, s*4)
p(6558, 1, -4, 6, 0, W)
p(4519, 71, -1, 6, 0, W)
p(44294, 71, -9, 2, 0, W)
for s in both:
    p(32184, 4, -8, 2, 2*s, 'zxy')
p(60485, 71, -7, 2, 0, W)

step('pp. 9–10',
     'Fit the bent rails under the EV3. Use a blue axle pin at the cross end of each rail and a black pin in hole 6. Fit the grey collars on the long blue pins and join EV3 to the four red mounts.',
     'Fest knekkbjelkene under EV3. Bruk blå akselpinne i kryssenden og svart pinne i hull 6. Sett grå hylser på lange blå pinner og fest EV3 til de fire røde festene.',
     'Закрепите изогнутые балки снизу EV3. В крайний крест вставьте синюю полуось, в отверстие 6 чёрный штифт. Наденьте серые муфты на длинные синие штифты и соедините EV3 с четырьмя красными опорами.',
     'Knickbalken unter EV3 anbringen. Blauen Achsstift ins Kreuzende und schwarzen Stift in Loch 6 stecken. Graue Hülsen auf die langen blauen Stifte schieben und EV3 mit den vier roten Haltern verbinden.',back)
p(95646, 15, 0, 0, 0)
for s in both:
    p(32271, 0, -3, 5, s*6, 'Zyx' if s>0 else 'zYx')
    p(43093, 1, -3, 4.5, s*6, V)
    pin(2, 4.5, s*6, V)
    p(6558, 1, -2, 6, s*6, V)
    p(62462, 71, -2, 6.5, s*6, V)

step('pp. 11–12',
     'Align the feet of 5L, 5L, 7L, 7L and 5L uprights. From the bottom join the first three gaps with grey blocks in holes 2+4, 3+5 and 4+6. In the last gap pin the touch tab at holes 1 and 3 with two blue pins. Point the button up.',
     'Still 5L, 5L, 7L, 7L og 5L med føttene på linje. Sett grå blokker i de tre første gapene i hull 2+4, 3+5 og 4+6 nedenfra. Fest sensorfliken i siste gap i hull 1 og 3 med blå pinner. Knappen peker opp.',
     'Выровняйте низ стоек 5L, 5L, 7L, 7L и 5L. В первых трёх промежутках поставьте серые блоки в отверстия 2+4, 3+5 и 4+6 снизу. В последний вставьте датчик кнопкой вверх и закрепите синими штифтами в отверстиях 1 и 3.',
     '5L, 5L, 7L, 7L und 5L unten bündig stellen. Graue Blöcke in die ersten drei Lücken bei Loch 2+4, 3+5 und 4+6 von unten setzen. In der letzten Lücke die Sensorlasche bei 1 und 3 mit blauen Stiften befestigen. Taster nach oben.', side, 5)
for z in (-4,-2,0,2,4):
    tall = z in (0,2)
    p(32524 if tall else 32316, 0, 5, 1 if tall else 2, z, 'xZy')
for z in (-3,-1,1):
    p(48989, 71, 5, {-3:2, -1:1, 1:0}[z], z)
for y in (2,4):
    p(6558, 1, 5, y, 3, W)
p(95648, 71, 5, 3, 3, 'ZXy')
for z in (-4,4):
    for y in ((0,) if z<0 else (0,1)):
        pin(4.5,y,z)

step('pp. 13–14',
     'Alternate three red links and both tall rails on a 5L pivot. Put the stopped 4L through the wheel and two links above the button. Fit one ball under the third link and one in the grey block below. Loop the elastic between them. Lift and release the wheel gently.',
     'Tre tre røde ledd vekselvis med de høye skinnene på 5L. Før 4L med stopp gjennom hjul og begge ledd over knappen. Sett én kule under tredje ledd og én i grå blokk under. Legg strikken rundt kulene. Løft og slipp hjulet forsiktig.',
     'Чередуйте три красных звена и две высокие стойки на оси 5L. Проденьте 4L с упором сквозь шкив и два звена над кнопкой. Поставьте шарики под третьим звеном и в сером блоке ниже. Соедините резинкой. Осторожно поднимите и отпустите шкив.',
     'Drei rote Glieder und beide hohen Schienen abwechselnd auf 5L auffädeln. 4L mit Stopp durch Rad und zwei Glieder über dem Taster stecken. Je einen Kugelstift unter dem dritten Glied und im grauen Block darunter einsetzen. Gummi darumlegen. Rad vorsichtig anheben und loslassen.',side)
def spin(axis, a):
    # Right-handed rotation around the string of cross holes (world Z).
    from assembly import basis
    r=basis(axis) if isinstance(axis,str) else axis
    c,s=cos(a),sin(a)
    return tuple(c*u-s*v for u,v in zip(r[:3],r[3:6]))+tuple(s*u+c*v for u,v in zip(r[:3],r[3:6]))+tuple(r[6:])

angle=asin(.15)
c,s=cos(angle),sin(angle)
p(32073, 71, 5, -2, 1, spin(W,angle))
for z in (-1,1,3):
    p(32184, 4, 5+c, -2+s, z, spin('zxy',angle))
p(87083, 72, 5+2*c, -2+2*s, 2.95, spin(W,angle))
p('4185a', 0, 5+2*c, -2+2*s, 4.5, spin('xyz',angle))
p(6628, 0, 5+c-.5*s, -2+s+.5*c, -1, spin('Yxz',angle))
p(6628, 0, 5.5, 2, -1, 'XYz')

step('pp. 15–16',
     'Clip the switch bank onto the outer EV3 rows. Bridge to the upright 5×7 frame with two rows of beams, leaving the band free. Pin the two round motor tabs through the lower frame row, three holes apart counting both ends. Leave the output cross open.',
     'Fest bryterrekken i de ytre radene på EV3. Bygg bro til stående 5×7 med to bjelkerekker. Hold strikken fri. Fest begge runde motorhull til nedre rammerad med ett hull imellom. La drivkrysset være fritt.',
     'Закрепите блок кнопки в крайних рядах EV3. Соедините с вертикальной рамой 5×7 двумя рядами балок, оставив место резинке. Прикрепите круглые отверстия мотора к нижнему ряду рамы через одно отверстие. Оставьте выходной крест свободным.',
     'Schalterblock an den äußeren EV3-Reihen befestigen. Mit zwei Balkenreihen zum stehenden 5×7-Rahmen verbinden. Gummi frei lassen. Runde Motorlaschen mit einem freien Loch dazwischen an der unteren Rahmenreihe anstecken. Abtriebskreuz frei lassen.', side,7)
p(64179, 71, 9, 2, 0, 'yxZ')
p(48989, 71, 6, 2, -3, 'zyX')
p(32524, 0, 7, 2, -3, BY)
p(32524, 0, 8, 2, -3, BY)
for y in (-1,5):
    pin(7.5,y,-3)
for x in (6,7,8):
    p(32316, 0, x, 2, 1, BY)
for x,y in [(5.5,1),(6.5,0),(6.5,3),(7.5,1),(7.5,2)]:
    pin(x,y,1)
for z in (-3,1):
    for y in (0,4):
        if (y,z)==(4,-3):
            p(6558, 1, 9, y, z)
        else:
            pin(8.5, y, z)
p(99455, 71, 11, 2, -4.5, 'xyz')
pin(9.5, 4, -1)

step('pp. 17–19',
     'Key the short bent arm to D with a 3L. Continue the sloping end with two red links, one each side. Join the long arm using two more 3L axles turned to match the sloping crosses. Pin two 5L supports above the motor for the white panels. Check travel by hand.',
     'Fest kort knekkarm til D med 3L. Forleng den skrå enden med røde ledd på hver side. Fest langarmen med to 3L dreid etter skråkryssene. Sett to 5L over motoren til de hvite panelene. Prøv bevegelsen for hånd.',
     'Закрепите короткий рычаг на D осью 3L. Продолжите наклон двумя красными звеньями по бокам. Соедините длинный рычаг двумя осями 3L по направлению наклонных крестов. Над мотором закрепите две 5L под белые панели. Проверьте ход вручную.',
     'Kurzen Knickarm mit 3L an D befestigen. Schräge mit je einem roten Glied pro Seite verlängern. Den langen Arm mit zwei an den schrägen Kreuzen ausgerichteten 3L verbinden. Über dem Motor zwei 5L für die weißen Blenden anstecken. Freigang von Hand prüfen.',eye)
# Raise the unloaded D handle away from the upper bow.
handle_angle=-radians(45)
def raised(q):
    x,y,z=q
    u,v=cos(handle_angle),sin(handle_angle)
    return 11+(x-11)*u-(y-2)*v, 2+(y-2)*u+(x-11)*v, z

def lever(pid,colour,x,y,z,orientation):
    p(pid,colour,*raised((x,y,z)),spin(orientation,handle_angle))

lever(4519, 71, 11, 2, -5, W)
lever(32348, 0, 11, 2, -6, 'YZx')
lever(32271, 0, 24.2, -3.6, -6, 'yZX')
bend=asin(.8)
for z in (-5,-7):
    lever(32184, 4, 16.4, -1.2, z, spin('zxy',-bend))
for x,y in ((15.8,-.4),(17,-2)):
    lever(4519, 71, x, y, -6, spin(W,-bend))
for z in (-2,0):
    p(32316, 0, 11, -1, z, BX)
    pin(9,-.5,z,V)
    for x in (10,12):
        pin(x,-1.5,z,V)
p(64683, 15, 12, -2, 2, 'XyZ')
p(64391, 15, 10, -2, 2, 'XyZ')

step('pp. 20–24',
     'Build a double bow on two 5L posts. Stack a red connector, opposed bends, middle connector, second pair and cap. Fit the two short ties below. Pin the bow around the back of D, open ends toward the neck. Check the clearance of the plug.',
     'Bygg dobbel bue på to 5L. Stable rød blokk, motstående vinkler, midtblokk, neste par og topp. Fest to korte bånd under. Sett buen rundt D med endene mot halsen. Sjekk plass til pluggen.',
     'Соберите двойную дугу на двух осях 5L. Снизу вверх установите красный блок, встречные уголки, средний блок, вторую пару и верхний блок. Добавьте две нижние связи. Прикрепите дугу вокруг D концами к грифу. Проверьте доступ к штекеру.',
     'Doppelbogen auf zwei 5L-Achsen aufbauen. Roten Block, gegenläufige Winkel, Mittelblock, zweites Paar und Deckblock stapeln. Zwei kurze Streben unten befestigen. Bogen um D mit Enden zum Hals anstecken. Steckerzugang prüfen.',back)
for z in (-1,1):
    p(32073, 71, 14, 2, z, V)
for y in (0,2,4):
    p(32184, 4, 14, y, 0, 'yzx')
for y in (1,3):
    for s in both:
        p(32009, 0, 14, y, 9*s, 'XYz' if s>0 else 'XyZ')
for s in both:
    p(32523, 0, 14, 4, 4*s)
    for z in (3,5):
        pin(14,3.5,z*s,V)
p(32348, 0, 7, 5, -5, 'Zyx')
p(32271, 0, 7, 5, 5, 'zYx')

step('pp. 25–28',
     'On both sides pin two bent ribs to a grey block. Put a white tooth on a red 2L axle at each free end. Slide the paired ribs over the bow ends and lock each pair from the top with a stopped 4L. Do not trap the return band.',
     'Fest to knekte ribber til en grå blokk på hver side. Sett hvit tann på rød 2L ytterst. Tre ribbene på buen og lås ovenfra med 4L med stopp. Ikke klem strikken.',
     'С каждой стороны присоедините к серому блоку две изогнутые балки. На концах поставьте белые зубцы на красные оси 2L. Наденьте пары на дугу и закрепите сверху осями 4L с упором. Не зажмите резинку.',
     'Je zwei Knickbalken an einen grauen Block stecken. Außen einen weißen Zahn auf eine rote 2L-Achse setzen. Seiten über die Bogenenden schieben und mit je einer 4L-Stoppachse von oben sichern. Gummiband freihalten.', eye)
for s in both:
    z=s*9
    for y in (1,3):
        p(32271, 0, 9, y, z, 'zyX' if s<0 else 'ZYX')
    p(48989, 71, 5, 2, z, 'zxy')
    p(60483, 0, 7, 2, z, 'Zyx')
    p(32523, 0, 10, 2, z, BX)
    for x in (8,11):
        p(32556 if x==8 else 6558, 19 if x==8 else 1, x,2,z,V)
    p(87083, 72, 10, 1.5, z, 'Yxz')
    p(32062, 4, 9, .5, z, V)
    p(41669, 15, 9, 0, z, 'Zyx')

step('pp. 29–32',
     'Assemble the two horns separately. Join the short white panel pair above the neck, the long pair below. Fit two red connectors behind each broad end. Pin its bent brace to the shoulder. Keep the lens corridor clear.',
     'Bygg hornene hver for seg. Fest korte hvite paneler over halsen og lange under. Sett to røde blokker bak hver brede ende. Fest avstiveren til skulderen. Hold veien fra linsen fri.',
     'Соберите рога отдельно. Сверху поставьте короткую пару белых панелей, снизу длинную. Добавьте два красных блока за широкими концами. Прикрепите распорки к плечам. Не закрывайте поле зрения датчика.',
     'Beide Hörner einzeln bauen. Kurzes weißes Paar oberhalb, langes unterhalb des Halses verbinden. Je zwei rote Blöcke hinter die breiten Enden setzen. Knickstreben an die Schultern stecken. Sichtweg frei halten.',eye)
for s in both:
    for t in both:
        panel = (64391 if t*s>0 else 64683) if s>0 else (64393 if t*s>0 else 64681)
        p(panel, 15, -7+t, 1, 5*s, 'xyz' if s>0 else 'XyZ')
        p(42003, 4, -7+t, 2, 6*s, 'Xzy')
        pin(-7+t, 1.5, 7*s, V)
    p(32348, 0, -7, 3, 5*s, 'ZYX' if s>0 else 'zyX')
    p(32062, 4, -7, 2.5, 5*s, V)

step('pp. 33–34',
     'Start the extension separately. Lay a 13L beside the red 11L so three holes overlap. Insert long pins across this lap and at the far end. Keep their shoulders on the same face.',
     'Bygg forlengelsen separat. Legg 13L ved rød 11L med tre felles hull. Sett lange pinner gjennom skjøten og ytterst. La kragene sitte på samme side.',
     'Отдельно соберите удлинитель. Положите 13L рядом с красной 11L с перекрытием в три отверстия. Вставьте длинные штифты в стык и конец. Буртики смотрят в одну сторону.',
     'Verlängerung einzeln bauen. 13L und roten 11L drei Löcher überlappen lassen. Lange Stifte in die Überlappung und ans Ende stecken. Bünde auf derselben Seite halten.',eye,12)
p(41239, 0, -43, 1, 1, 'yzx')
p(32525, 4, -52, 1, 0, 'yzx')
for x in (-47,-46,-45,-43,-39,-38,-37):
    p(6558, 1, x, 1, 0, 'Zyx')

step('pp. 35–38',
     'Continue the centre with 5L and 13L end to end. Close the outside with 5L, 9L and 13L. Insert a 3L through the red bush at the centre joint. Press on the short spacers. Check for a straight, burr-free edge.',
     'Fortsett midten med 5L og 13L ende mot ende. Lukk utsiden med 5L, 9L og 13L. Sett en 3L gjennom rød bøssing i skjøten. Fest avstandsstykkene. Kanten skal være rett og glatt.',
     'Продолжите сердцевину балками 5L и 13L встык. Закройте снаружи 5L, 9L и 13L. Вставьте 3L сквозь красную втулку в стыке. Добавьте короткие проставки. Проверьте гладкость кромки.',
     'Mitte mit 5L und 13L auf Stoß fortsetzen. Außen mit 5L, 9L und 13L schließen. 3L durch die rote Buchse am Stoß schieben. Kurze Distanzstücke aufsetzen. Die Kante muss glatt und gerade sein.', eye,12)
p(32316, 0, -44, 1, 0, 'yzx')
p(41239, 0, -34, 1, 0, 'yzx')
p(40490, 0, -43, 1, -1, 'yzx')
p(32316, 0, -50, 1, -1, 'yzx')
p(41239, 0, -30, 1, 1, 'yzx')
for x in (-36,-34,-29,-28,-26,-24):
    p(6558, 1, x, 1, 0, 'Zyx')
p(4519, 71, -41, 1, 0, W)
p(3713, 4, -41, 1, 0)
p(32523, 0, -54, 1, -1, 'yzx')
p(32523, 0, -53, 1, 1, 'yzx')
for x in (-54,-53):
    p(4519, 71, x, 1, 0, W)

step('p. 39',
     'Join both 2×4 ends to a 5L floor with long pins. Add 7L, 5L and 7L across the top. On both blue axle pins the cross goes down into the bend. Pin each white panel twice with one hole between. Keep a clear 3×1 opening.',
     'Fest to 2×4 til 5L-bunnen med lange pinner. Sett 7L, 5L og 7L på tvers over. På begge blå akselpinner går krysset ned i vinkelen. Fest hvert hvitt panel med to pinner og ett hull imellom. Hold 3×1 fri.',
     'Закрепите оба уголка 2×4 на основании 5L длинными штифтами. Поперёк сверху поставьте 7L, 5L и 7L. Синие полуоси направьте крестом вниз в уголки. Закрепите каждую белую панель двумя штифтами через одно отверстие. Оставьте просвет 3×1.',
     'Beide 2×4-Winkel mit langen Stiften am 5L-Boden befestigen. Oben 7L, 5L und 7L quer legen. Beide blauen Achsstifte mit Kreuz nach unten in die Winkel stecken. Jede weiße Blende mit zwei Stiften und einem freien Loch dazwischen sichern. Öffnung 3×1 frei halten.',side,14)
p(32316, 0, -35, 2, 0)
for s in both:
    p(32140, 0, -36, 1, s*2, 'Zyx' if s<0 else 'zYx')
    p(32524, 0, -36 if s>0 else -33, 0, 0)
    p(6558, 1, -35, 1, 2*s, V)
    p(43093, 1, -36, .5, 2*s, V)
    for z in (2,3):
        pin(-33, .5, z*s, V)
    p(64683 if s<0 else 64391, 15, -31, -1, s, 'zyX')
p(32316, 0, -35, 0, 0)
for z in (-1,1):
    for x in (-33,-35):
        pin(x,-.5,z,V)

step('pp. 40–41',
     'Slip the slider on first. Fit the head panels in two adjacent rows. Alternate a 3L pin and a 2L pin across the five layers, reversing sides in the next row. Join the projecting 13L tongue and close the neck with 15L. Slide gently along the straight section toward the lens.',
     'Tre på glideren først. Monter hodeplatene i to naborader. Bruk 3L og 2L pinne over fem lag. Bytt side i neste rad. Koble 13L-tungen og lukk halsen med 15L. Skyv forsiktig langs den rette delen mot linsen.',
     'Сначала наденьте ползунок. Соедините панели головки в двух соседних рядах. На пять слоёв ставьте штифты 3L и 2L, во втором ряду поменяйте стороны. Соедините выступ 13L и закройте гриф балкой 15L. Ведите ползунок по прямой части к объективу.',
     'Zuerst Schieber aufschieben. Kopfblenden in zwei benachbarten Reihen verbinden. 3L- und 2L-Stift über fünf Lagen verteilen, in der nächsten Reihe die Seiten tauschen. 13L-Zunge verbinden und Hals mit 15L schließen. Auf der Geraden vorsichtig zur Linse schieben.',eye)
for s in both:
    p(64681 if s>0 else 64393, 15, -46, 1, 2*s, 'yZX' if s>0 else 'YzX')
    x=-49 if s>0 else -48
    p(6558, 1, x, 1, s, W if s>0 else 'Zyx')
    pin(x,1,-1.5*s,W)
p(32278, 0, -31, 1, -1, 'yzx')

step('pp. 42–44',
     'Turn the guitar over. Route 25 cm leads from IR to 4 and touch to 1, and a 25 cm lead to optional D. Keep slack below the ribs. Start the separate stand with a flat 5×11 frame. Push three black pins out on each long edge.',
     'Snu gitaren. Bruk 25 cm fra IR til 4 og trykk til 1, 25 cm til valgfri D. Hold slakken under ribbene. Start stativet med en flat 5×11-ramme. Sett tre svarte pinner utover på hver langside.',
     'Переверните гитару. Подключите ИК к 4 и касание к 1 кабелями 25 см, дополнительный D кабелем 50 см. Запас уложите под рёбра. Для подставки положите раму 5×11. Вставьте наружу по три чёрных штифта вдоль боковин.',
     'Gitarre wenden. IR an 4 und Taster an 1 mit 25 cm, optionales D mit 25 cm anschließen. Schlaufen unter den Rippen führen. Separaten Ständer mit flachem 5×11-Rahmen beginnen. Je drei schwarze Stifte an beiden Längsseiten nach außen setzen.',back,16)
p(64178, 71, 32, 6, 0)
for s in both:
    for z in (-2,0,5):
        pin(32+s*2.5, 6, z)

step('pp. 44–45',
     'Fit one bent beam along each base edge, short ends up at the front. Overlap the entire short arms with the upright bends. At each end of the slope a blue axle pin goes cross into cross. Push grey 3L axles through the rear ends, leaving one stud outside.',
     'Legg knekkbjelkene langs sidekantene med korte ender opp foran. Legg kortarmene på stående bjelker helt over de skrå endene. Bruk blå akselpinner med kryss i kryss i begge ender. La grå 3L stikke én tapp ut bak.',
     'Установите вдоль краёв основания изогнутые балки короткими концами вверх спереди. Полностью совместите наклонные участки со стойками. На обоих концах наклона вставьте синие полуоси крестом в крест. Сзади оставьте по модулю серых осей 3L снаружи.',
     'Knickbalken an beiden Grundkanten mit kurzen Enden vorne nach oben anbringen. Schräge Abschnitte der stehenden Balken ganz überlappen lassen. Beide Enden mit blauen Achsstiften Kreuz in Kreuz verbinden. Graue 3L hinten jeweils ein Raster außen vorstehen lassen.',side,16)
for s in both:
    x=32+s*3
    # Both 3x7 ends share the 2-stud inclined leg. 0.96^2 + 0.28^2 = 1.
    p(32271, 0, x, 6, 2, 'YXZ')
    p(32271, 0, x+s, -1.36, -3.52, tilt('zxy',-degrees(asin(.28))))
    p(43093, 1, x+.5*s, 6, -4, tilt('xyz' if s>0 else 'XYz',-degrees(bend)))
    p(43093, 1, x+.5*s, 4.4, -5.2, tilt('XYz' if s>0 else 'xyz',-degrees(bend)))
    p(4519, 71, x, 6, 2)

step('pp. 46–50',
     'Pin red 11L posts at the back. Fix the second frame in holes 2 and 6 from the top. On each 7L diagonal put hole 1 on the projecting axle and hole 6 on the post, three studs back and four up. Support the guitar until both cradles seat.',
     'Fest røde 11L bak. Fest neste ramme i hull 2 og 6 ovenfra. På hver 7L-diagonal går hull 1 på utstikkende aksel og hull 6 på stolpen, tre tapper bak og fire opp. Støtt gitaren til begge sidene hviler.',
     'Поставьте красные 11L сзади. Закрепите вторую раму во 2-м и 6-м отверстиях сверху. На каждом раскосе 7L наденьте отверстие 1 на выступающую ось, а 6 на стойку, три шага назад и четыре вверх. Поддерживайте гитару до посадки на обе опоры.',
     'Rote 11L hinten anstecken. Zweiten Rahmen bei Loch 2 und 6 von oben sichern. An jeder 7L-Strebe Loch 1 auf die vorstehende Achse, Loch 6 am Pfosten drei Raster nach hinten und vier nach oben befestigen. Gitarre bis zur beidseitigen Auflage stützen.',side,16)
p(64178, 71, 32, -3, 5, D)
for s in both:
    p(32525, 4, 32+s*3, 1, 5, BY)
    for y in (-3,1):
        pin(32+s*2.5, y, 5)
    p(32524, 0, 32+s*4, 3.6, 3.8, tilt(BY, -36.86989765))
    pin(32+s*3.5, 2, 5)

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
        if dist(q,center) > 1e-5:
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
        assert all(abs(p0[j]-q[j]) < 1e-5 for j in range(3) if j != k), (k,q,p0)
X,Y,Z = range(3)

# Plucking lever. The pivot goes through both tall rails and all three
# red cross sockets. The outer moving socket above the button is at Z=3.
pivot=at(32073,(5,-2,1),through=(X,Z))
wheel=at('4185a',(5+2*c,-2+2*sin(angle),4.5),through=(Z,Z))
axis(Z,wheel,at(87083,(5+2*c,-2+2*sin(angle),2.95),through=(X,Z)))
for z in (0,2):
    axis(Z,pivot,at(32524,(5,1,z),(0,0,-3),(Y,Z)))
for z in (-1,1,3):
    red=(5+c,-2+sin(angle),z)
    axis(Z,pivot,at(32184,red,(0,-1,0),(X,Z)))
    if z>0:
        axis(Z,wheel,at(32184,red,(0,1,0),(X,Z)))
button=at(95648,(5,3,3),(0,-2,-4),(Z,Y))
assert button==(7,-1,3)
for i in range(26):
    # 0.25 stud vertical sweep to first nominal contact. No sensor compression.
    y=-1.7+i*.01
    dx=(4-(y+2)**2)**.5
    assert abs(hypot(dx,y+2)-2)<1e-6 and 0<=2-dx<.08
    assert y+.45<=button[Y]+1e-6
assert abs(y+.45-button[Y])<1e-6
for z in (-3,-1):
    axis(X,at(99455,(11,2,-4.5),(0,2,z+4.5),(X,X)),
         at(64179,(9,2,0),(2,0,-z),(Y,X)),
         at(6558 if z==-3 else 2780,(9 if z==-3 else 9.5,4,z),through=(X,X)))
axis(Z,at(99455,(11,2,-4.5),through=(Z,Z)),at(4519,(11,2,-5),through=(X,Z)),
     at(32348,(11,2,-6),through=(Y,Z)))
for sign,pid,q in [(-1,32348,(11,2,-6)),(1,32271,(24.2,-3.6,-6))]:
    key=at(pid,raised(q),(2.4,0,4.8) if sign<0 else (1.6,0,7.2),(Y,Z))
    axis(Z,key,at(4519,key,through=(X,Z)))
    for z in (-5,-7):
        axis(Z,key,at(32184,raised((16.4,-1.2,z)),(0,sign,0),(X,Z)))

# Neck. Check end stops, slider attachment and the actual three rail layers.
for t in both:
    axis(Y,at(32140,(-36,1,2*t),through=(Y,Y)),at(43093,(-36,.5,2*t),through=(X,Y)),
         at(32524,(-36,0,0),(0,0,2*t),(Y,Y)))
    for z in (2,4):
        axis(Y,at(64391 if t>0 else 64683,(-31,-1,t),(0,0,z),(Y,Y)),
             at(2780,(-31-z,-.5,t),through=(X,Y)))
    for x in (-48,-49):
        axis(Z,at(64681 if t>0 else 64393,(-46,1,2*t),(0,0,-46-x),(Y,Z)),
             at(6558,(x,1,1 if x==-49 else -1),through=(X,Z)))
rails={z:set() for z in both+(0,)}
for line in rows:
    f=line.split()
    if f[0]!='1' or f[14][:-4] not in ('32278','41239','40490','32316','32525'):
        continue
    x,y,z=(float(a)/20 for a in f[2:5])
    if x>-15 or y!=1 or z not in rails:
        continue
    half={'32278':7,'41239':6,'40490':4,'32316':2,'32525':5}[f[14][:-4]]
    assert abs(float(f[7]))==1
    rails[z].update(range(int(x)-half,int(x)+half+1))
assert all(set(range(-40,-21))<=row for row in rails.values())
for i in range(53):
    centre=-38+i*.25
    assert centre-2.3>-45.5 and centre+4.5<-17.5
    assert centre-1.45>-40.5 and centre+2.45<-21.5

# Two keyed 3x7 bends per cradle. The straight 7L diagonal uses a
# 3:4:5 hole pattern, with one hole projecting above its upper pin.
for t in both:
    x=32+3*t
    foot=(x,6,2)
    rail=(x+t,-1.36,-3.52)
    for q,r,y,z in [((0,0,6),(1.6,0,7.2),6,-4),((1.6,0,7.2),(0,0,6),4.4,-5.2)]:
        axis(X,at(32271,foot,q,(Y,X)),at(32271,rail,r,(Y,X)),
             at(43093,(x+.5*t,y,z),through=(X,X)))
    upper=at(32524,(x+t,3.6,3.8),(0,0,-2),(Y,X))
    lower=at(32524,(x+t,3.6,3.8),(0,0,3),(Y,X))
    axis(X,upper,at(32525,(x,1,5),(0,0,1),(Y,X)),at(2780,(x+.5*t,2,5),through=(X,X)))
    axis(X,lower,at(32271,foot),at(4519,foot,through=(X,X)),at(64178,(32,6,0),(2*t,0,2),(X,X)))
    assert abs(dist(upper,lower)-5)<1e-6
    for y in (-3,1):
        axis(X,at(64178,(32,-3,5),(2*t,0,y+3),(X,X)),
             at(2780,(32+2.5*t,y,5),through=(X,X)),at(32525,(x,1,5),(0,0,y-1),(Y,X)))

save([.27,-1,-.7])
