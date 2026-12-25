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
for x in (-4,-1):
    p(6558, 1, x, 6, 0, W)
p(44294, 71, -9, 2, 0, W)
for s in both:
    p(32184, 4, -8, 2, 2*s, 'zxy')
p(60485, 71, -7, 2, 0, W)

step('pp. 9–10',
     'Turn EV3 face down. Plug pins in the two outer holes of each socket row on the underside. Lay the bent beams along the underside with a grey collar on each blue pin. Slide the controller onto the four red mounts from the right.',
     'Snu EV3 med skjermen ned. Sett pinner i ytterhullene ved hver kontaktrekke under. Legg de knekte bjelkene under og fest en grå hylse på hver blå pinne. Skyv klossen inn på de fire røde festene fra høyre.',
     'Переверните EV3 экраном вниз. Под рядами разъёмов вставьте штифты в крайние отверстия. Положите изогнутые балки снизу, на синие штифты наденьте серые муфты. Надвиньте блок справа на четыре красных крепления.',
     'Lege EV3 mit Anzeige nach unten. Stecke Stifte in die äußeren Löcher unter beiden Buchsenreihen. Knickbalken darunter legen und graue Hülsen auf die blauen Stifte stecken. Baustein von rechts auf die vier roten Halter schieben.',back)
p(95646, 15, 0, 0, 0)
for s in both:
    p(32271, 0, -3, 5, s*6, 'Zyx' if s>0 else 'zYx')
    for x in (-3, 2):
        pin(x, 4.5, s*6, V)
    p(6558, 1, -2, 6, s*6, V)
    p(62462, 71, -2, 6.5, s*6, V)

step('pp. 11–12',
     'Stand five 5L beams on edge. Couple consecutive pairs with the grey blocks in holes 3 and 5, then 2 and 4, then 1 and 3. Leave the final pair open. Push blue pins through holes 3 and 5 and close around the touch tab with the button up.',
     'Reis fem 5L på kant. Forbind parene med grå blokker i hull 3 og 5, deretter 2 og 4, så 1 og 3. La siste par stå åpent. Før blå pinner gjennom 3 og 5 og lukk om trykksensorens flik med knappen opp.',
     'Поставьте пять балок 5L на ребро. Серые блоки вставляйте поочерёдно в отверстия 3 и 5, 2 и 4, затем 1 и 3. Оставьте последнюю пару открытой. Пропустите синие штифты в 3 и 5 и зажмите лапку датчика кнопкой вверх.',
     'Fünf 5L hochkant stellen. Paare mit grauen Blöcken in Loch 3 und 5, dann 2 und 4, dann 1 und 3 verbinden. Letztes Paar offen lassen. Blaue Stifte durch 3 und 5 schieben und die Sensorlasche mit Knopf oben einschließen.', side, 5)
for z in (-4,-2,0,2,4):
    p(32316, 0, 5, 2, z, 'xZy')
for z in (-3,-1,1):
    p(48989, 71, 5, {-3:3, -1:2, 1:1}[z], z)
for y in (2,4):
    p(6558, 1, 5, y, 3, W)
p(95648, 71, 5, 3, 3, 'ZXy')
for z in (-4,4):
    for y in ((0,) if z<0 else (0,1)):
        pin(4.5,y,z)

step('pp. 13–14',
     'Pass the stopped axle through the pulley and link. Fit a ball pin at the outer hole and a return anchor below. Loop the red band between them. Clip the bank onto EV3 at the two outer side rows. Check the wheel releases the button.',
     'Før stoppakselen gjennom trinsen og lenken. Fest en kulepinne ytterst og et anker under. Legg rød strikk mellom dem. Fest blokken på EV3 i de ytre sideradene. Sjekk at hjulet slipper knappen.',
     'Проденьте ось с упором через шкив и рычаг. Поставьте шаровой штифт с краю и нижний упор. Соедините их красной резинкой. Закрепите узел на крайних боковых рядах EV3. Проверьте возврат кнопки.',
     'Stoppachse durch Riemenscheibe und Hebel führen. Kugelstift außen und Anker unten einsetzen. Rotes Gummiband einhängen. Einheit auf den beiden äußeren Seitenreihen am EV3 befestigen. Prüfen, ob der Knopf zurückkommt.',side)
p('4185a', 0, 7, -1, 1)
p(87083, 72, 7, -1, 1, W)
for z in (0,2):
    p(32184, 4, 6, -1.5, z, 'zxy')
p(32073, 71, 5, -1.5, 2, W)
p(6628, 0, 6, -1.5, 2.5, W)
p(6628, 0, 5.5, 3, 4)

step('pp. 15–16',
     'Hold a 5×7 frame upright, long edge horizontal. Insert four pins in the end pairs. Join the motor by its lower tab with the output pointing out. Add red blocks at the corners and a black 2×4 under the face. Leave the output cross open.',
     'Hold en 5×7-ramme oppreist med langsiden vannrett. Fest fire pinner ytterst. Fest motoren i den nedre fliken med utgangen ut. Sett røde blokker i hjørnene og en svart 2×4 under fronten. Hold utgangen fri.',
     'Поставьте раму 5×7 длинной стороной горизонтально. Вставьте четыре крайних штифта. Прикрепите мотор нижней лапкой валом наружу. Поставьте красные уголки и чёрную 2×4 снизу. Оставьте вал свободным.',
     '5×7-Rahmen senkrecht mit langer Kante waagerecht halten. Vier Stifte an den Enden einstecken. Motor mit Lasche unten und Abtrieb nach außen befestigen. Rote Eckblöcke und schwarzen 2×4 unten ansetzen. Abtrieb freilassen.', side,7)
p(64179, 71, 9, 2, 0, 'yxZ')
for z in (-4,0):
    p(48989, 71, 6, 2, z, 'zyX')
    p(32524, 0, 7, 2, z, BY)
    p(48989, 71, 8, 1, z, 'zyX')
p(99455, 71, 11, 0, -4.5, 'xyz')
for z in (-3, 3):
    for y in (0,4):
        pin(8.5, y, z)
for z in (-3,-1):
    pin(9.5, 2, z)
for y in (-1,5):
    p(42003, 4, 9, y, -3, 'yzx')
p(32140, 0, 11, 3, -4, 'Yxz')
p(48989, 71, 10, 4, 0, 'yzx')
p(32316, 0, 11, 4, 0, BZ)

step('pp. 17–19',
     'Trial lever. Press a 3L axle into D. Join the short and long bent arms with two red blocks at the knees. Add the two white covers and a T stop. Slide this yoke onto the right bank. Check that the raised handle clears EV3.',
     'Prøv spaken. Sett 3L i D. Forbind kort og lang knekkbjelke med to røde blokker i knekken. Sett på hvite deksler og T-stopp. Skyv holderen på høyre side. Sjekk at spaken går klar av EV3.',
     'Примерьте рычаг. Вставьте 3L в D. Соедините короткую и длинную изогнутые балки двумя красными блоками. Добавьте белые накладки и Т-упор. Надвиньте узел справа. Проверьте зазор между рычагом и EV3.',
     'Hebelprobe. 3L in D stecken. Kurzen und langen Knickarm mit zwei roten Blöcken am Knick verbinden. Weiße Abdeckungen und T-Anschlag aufsetzen. Einheit rechts aufschieben. Prüfen, ob der Hebel am EV3 vorbeikommt.',eye)
p(4519, 71, 11, 0, -5, W)
p(32348, 0, 11, 0, -6, 'YZx')
p(32271, 0, 11, -3, -7, 'xzY')
for z in (-6,-8):
    p(32184, 4, 11, -2, z, 'zyX')
for y in (-1,-3):
    p(4519, 71, 11, y, -7, W)
p(60484, 0, 11, 4, -5)
p(64683, 15, 12, -2, 3, 'XyZ')
p(64391, 15, 10, -2, 3, 'XyZ')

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
for x in (-49,-47,-46,-45,-43,-39,-38,-37):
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
     'Make the slider separately. Pin two 2×4 ends to a 5L floor. Stack two 7L and a 5L across them, leaving a 3×1 passage. Press on both white panels. Check for a square tunnel before inserting the neck.',
     'Bygg sleiden separat. Fest to 2×4 til en 5L-bunn. Legg to 7L og en 5L på tvers med en 3×1-åpning. Fest de hvite panelene. Kontroller at åpningen er rett.',
     'Соберите ползунок отдельно. Прикрепите два уголка 2×4 к нижней 5L. Поставьте поперёк две 7L и 5L, оставив канал 3×1. Наденьте две белые панели. Проверьте прямоугольность канала.',
     'Schieber einzeln bauen. Zwei 2×4-Winkel am 5L-Boden anstecken. Zwei 7L und einen 5L quer stapeln. Kanal 3×1 offen lassen. Weiße Blenden aufsetzen und den Durchgang prüfen.',side,14)
p(32316, 0, -35, 2, 0)
for s in both:
    p(32140, 0, -34 if s>0 else -37, 1, s*2, 'Zyx' if s<0 else 'zyX')
    p(32524, 0, -35+s, 0, 0)
    p(6558, 1, -35, 1, 2*s, V)
    p(43093 if s>0 else 2780, 1 if s>0 else 0, -34, .5, 2*s, 'Yxz')
    pin(-36, .5, 2*s, V)
    p(64683 if s<0 else 64391, 15, -32, -1, s, 'zyX')
p(32316, 0, -35, 0, 0)
for z in (-1,1):
    for x in (-34,-35,-36):
        pin(x,-.5,z,V)

step('pp. 40–41',
     'Slip the carriage onto the rail before closing the head. Attach the long white panels along the red tip. Slide the projecting 13L tongue into the neck and press the last 15L over the exposed blue pins. Push the slider toward the IR window by hand.',
     'Tre sleiden på skinnen før hodet lukkes. Fest de lange hvite panelene ved den røde enden. Skyv 13L-tungen inn i halsen og press siste 15L på de blå pinnene. Skyv sleiden mot IR-vinduet for hånd.',
     'Наденьте ползунок до установки головки. Закрепите длинные белые панели у красного конца. Введите выступ 13L в гриф и наденьте последнюю 15L на синие штифты. Подвиньте ползунок к ИК-окну вручную.',
     'Schieber vor dem Schließen aufschieben. Lange weiße Blenden an der roten Spitze befestigen. 13L-Zunge in den Hals schieben und letzten 15L auf die blauen Stifte drücken. Schieber von Hand zum IR-Fenster führen.',eye)
for s in both:
    p(64393 if s>0 else 64681, 15, -46, 1, 2*s, 'zyX')
p(32278, 0, -31, 1, -1, 'yzx')

step('pp. 42–44',
     'Turn the guitar over. Route 25 cm leads from IR to 4 and touch to 1, and a 25 cm lead to optional D. Keep slack below the ribs. Start the separate stand with a flat 5×11 frame. Push three black pins out on each long edge.',
     'Snu gitaren. Bruk 25 cm fra IR til 4 og trykk til 1, 25 cm til valgfri D. Hold slakken under ribbene. Start stativet med en flat 5×11-ramme. Sett tre svarte pinner utover på hver langside.',
     'Переверните гитару. Подключите ИК к 4 и касание к 1 кабелями 25 см, дополнительный D кабелем 50 см. Запас уложите под рёбра. Для подставки положите раму 5×11. Вставьте наружу по три чёрных штифта вдоль боковин.',
     'Gitarre wenden. IR an 4 und Taster an 1 mit 25 cm, optionales D mit 25 cm anschließen. Schlaufen unter den Rippen führen. Separaten Ständer mit flachem 5×11-Rahmen beginnen. Je drei schwarze Stifte an beiden Längsseiten nach außen setzen.',back,16)
p(64178, 71, 24, 6, 0)
for s in both:
    for z in (-2,0,5):
        pin(24+s*2.5, 6, z)

step('pp. 44–45',
     'Fit two black 3×7 bends along the base and a second pair upright at the front. Join at the front corners with grey 3L axles. Tip both cradles inward equally. Test the footprint on a flat surface.',
     'Fest to svarte 3×7 langs bunnen og to stående foran. Bruk grå 3L-aksler i fremre hjørner. Vipp begge holdere like mye innover. Prøv på et flatt bord.',
     'Поставьте две чёрные 3×7 вдоль основания и две вертикально спереди. Передние углы соедините серыми осями 3L. Наклоните обе опоры одинаково внутрь. Проверьте устойчивость основания.',
     'Zwei schwarze 3×7 am Boden und zwei aufrecht vorn ansetzen. Vordere Ecken mit grauen 3L-Achsen verbinden. Beide Auflagen gleich weit nach innen neigen. Standfläche prüfen.',side,16)
for s in both:
    x=24+s*3
    p(32271, 0, x, 6, -5, 'Yxz')
    p(32271, 0, x+s, 0, -5, 'zxy')
    p(4519, 71, x, 6, -5)

step('pp. 46–50',
     'Pin the two red 11L posts at the back. Lock the second frame between them using holes 2 and 6 from the top. Add both 7L braces to the base. Trial fit the guitar upright with the display visible. Support its weight until both sides seat.',
     'Fest røde 11L-stolper bak. Fest neste ramme mellom dem i hull 2 og 6 ovenfra. Legg begge 7L-stag til bunnen. Prøv gitaren oppreist med synlig skjerm. Hold vekten til begge sider sitter.',
     'Прикрепите красные стойки 11L сзади. Вторую раму поставьте между ними в отверстия 2 и 6 сверху. Добавьте две распорки 7L. Примерьте гитару вертикально экраном наружу. Не отпускайте её до опоры с обеих сторон.',
     'Rote 11L-Pfosten hinten anstecken. Zweiten Rahmen zwischen ihnen in Loch 2 und 6 von oben befestigen. Zwei 7L-Streben bis zur Basis einsetzen. Gitarre aufrecht mit sichtbarer Anzeige einpassen. Gewicht bis zum sicheren Sitz abstützen.',side,16)
p(64178, 71, 24, -3, 5, D)
for s in both:
    p(32525, 4, 24+s*3, 1, 5, BY)
    for y in (-3,1):
        pin(24+s*2.5, y, 5)
    p(32524, 0, 24+s*4, 3.6, 3.8, tilt(BY, -36.86989765))
    pin(24+s*3.5, 2, 5)
    pin(24+s*3.5, 6, 2)
save([.27,-1,-.7])
