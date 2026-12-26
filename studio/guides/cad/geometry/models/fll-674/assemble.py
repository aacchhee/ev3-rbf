"""Elephant with a lifting trunk. Original EV3 mechanism. +Y down, −Z forward, 20 LDU per module."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assembly import basis
from fieldguide import build

source = "https://www.fllcasts.com/materials/674-elephant-lego-mindstorms-ev3-robot-that-looks-like-an-elephant"
steps = []
sides = (-1, 1)
front, flank, rear, under = [.42,-.35,-1], [1,-.38,-.64], [-.76,-.4,1], [.45,1,-.37]


def p(pid, colour, x, y, z, axis='xyz'):
    return pid, colour, x, y, z, basis(axis)


def add(eye, parts, en, nb, ru, de, detail=None, view=None):
    start = sum(len(s['parts']) for s in steps)
    ids = list(range(start, start+len(parts)))
    row = dict(eye=eye, parts=parts, text=[en, nb, ru, de],
               source="Original design by ev3-rbf contributors · inspired by FLLCasts 674")
    if detail is not None:
        row.update(focus=detail+ids, detail_eye=view or eye)
    steps.append(row)
    return ids


cross = (-140,-100,-60,60,140)
deck = add(rear,
    [p(32278,71,d*60,-100,0) for d in sides] +
    [p(2780,0,d*60,-90,z,'yXz') for d in sides for z in cross],
    "Build a standing elephant. Space two 15L rails six modules apart. Pin holes 1, 3, 5, 11 and 15 underneath, counting from the head.",
    "Bygg en stående elefant. Legg to 15L-bjelker med seks modulers avstand. Sett pinner under i hull 1, 3, 5, 11 og 15 fra hodet.",
    "Соберите стоящего слона. Разнесите балки 15L на шесть шагов. Снизу вставьте штифты в отверстия 1, 3, 5, 11 и 15 от головы.",
    "Baue einen stehenden Elefanten. Lege zwei 15L-Träger sechs Module auseinander. Setze unten vom Kopf aus Stifte in Loch 1, 3, 5, 11 und 15.")
bars = add(under, [p(32525,71,0,-80,z,'Zyx') for z in cross],
    "Fit the five 11L bars through the third holes from the ends. The three close bars are at the head.",
    "Fest fem 11L-bjelker i tredje hull fra hver ende. De tre som ligger tett, er ved hodet.",
    "Закрепите пять балок 11L за третьи отверстия от краёв. Три близкие балки находятся у головы.",
    "Setze fünf 11L-Träger jeweils mit den dritten Löchern von außen auf. Die drei dicht beieinander liegen am Kopf.")
corners = [(80*d,z,dz) for d in sides for z,dz in ((-140,20),(-60,20),(60,-20),(140,-20))]
# All four frame pivots use the same inward offset on a given end.
corners = [(x,z,20 if z < 0 else -20) for x,z,_ in corners]
collars = add([-.7,.45,-1],
    [p(43093,1,x,-70,z,'yXz') for x,z,_ in corners] +
    [p(6536,71,x,-60,z,'yzx' if dz > 0 else 'yZX') for x,z,dz in corners],
    "Seat the blue round ends in the second holes from the outside. Fit grey blocks to the crosses. Turn all eight eyes towards the middle of the body.",
    "Sett de runde blå endene i nest ytterste hull. Trykk grå klosser på kryssene. Vend alle åtte hull inn mot midten av kroppen.",
    "Вставьте круглые синие концы во вторые отверстия от краёв. Наденьте серые блоки на кресты. Все восемь проушин разверните к середине корпуса.",
    "Stecke die runden blauen Enden in die zweiten Löcher von außen. Drücke die grauen Verbinder auf die Kreuze. Richte alle acht Ösen zur Körpermitte.",
    bars, [1,.52,.35])
frames = add(flank,
    [p(2780,0,90*d,-60,t) for d in sides for t in (40,120)] +
    [p(6558,1,100*d,-60,t) for d in sides for t in (-40,-120)] +
    [p(64179,71,d*100,0,t*80,'zxy') for d in sides for t in sides],
    "Hang four 5 × 7 frames from their upper corners. Use short black pins at the rear and long blue pins at the front. Leave one module out for each ear.",
    "Heng fire 5 × 7-rammer i de øvre hjørnene. Bruk korte svarte pinner bak og lange blå foran. La én modul stikke ut til ørene.",
    "Подвесьте четыре рамы 5 × 7 за верхние углы. Сзади используйте короткие чёрные штифты, спереди длинные синие. Оставьте по одному шагу для ушей.",
    "Hänge vier 5 × 7-Rahmen an den oberen Ecken auf. Nutze hinten kurze schwarze und vorn lange blaue Stifte. Lasse je ein Modul für die Ohren frei.",
    collars[8:], [-1,.1,.6])
feet = [(d*100,t*80) for d in sides for t in sides]
pegs = add(under,
    [p(3706,0,x,80,z,'yXz') for x,z in feet] +
    [p(3713,71,x,y,z,'xZy') for x,z in feet for y in (40,80)],
    "Pass one 6L axle vertically through the middle of each lower bar. Place a bush on either side of the bar. Leave two and a half modules projecting below the lower bush.",
    "Tre en 6L-aksel loddrett gjennom midten av hver nedre bjelke. Sett en bøssing på hver side av bjelken. La to og en halv modul stikke ut under den nederste bøssingen.",
    "Пропустите ось 6L вертикально через середину каждой нижней перекладины. Поставьте по втулке с обеих сторон перекладины. Под нижней втулкой оставьте два с половиной шага оси.",
    "Stecke je eine 6L-Achse senkrecht durch die Mitte des unteren Stegs. Setze beidseits des Stegs eine Buchse auf. Lass unter der unteren Buchse zweieinhalb Module herausragen.",
    frames[8:], [-.5,.4,-1])
add([1,.24,.53], [p(56908,71,x,124,z,'xZy') for x,z in feet],
    "Press the four bare rims onto the shafts with matching profiles. Level all four lower edges. These feet stay fixed.",
    "Trykk fire felger uten dekk på akslene, med samme side ned. Rett inn underkantene. Føttene står stille.",
    "Наденьте четыре обода без шин одинаковыми сторонами вниз. Выровняйте нижние кромки. Стопы неподвижны.",
    "Stecke die vier Felgen ohne Reifen mit derselben Seite nach unten auf. Richte alle vier Unterkanten aus. Die Füße bleiben fest.")
hang = add(under,
    [p(43093,1,d*40,-70,z,'yXz') for d in sides for z in (-140,-100)] +
    [p(6536,71,d*40,-60,z,'yZX') for d in sides for z in (-140,-100)] +
    [p(6558,1,d*40,-60,z,'xyz' if d>0 else 'XyZ') for d in sides for z in (-160,-120)],
    "Put four blue axle pins in holes 4 and 8 of the first two bars, crosses down. Prepare four loose blocks with the long pins centred in the forward holes. Keep the blocks off the chassis until step 8.",
    "Sett fire blå akselpinner i hull 4 og 8 i de to første bjelkene med akselendene ned. Sentrer de lange pinnene i de fremre hullene på fire løse klosser. Vent til trinn 8 med å feste klossene.",
    "Установите четыре синих штифта в отверстия 4 и 8 первых двух перекладин полуосями вниз. Отдельно вставьте длинные штифты по центру передних отверстий четырёх блоков. Не крепите блоки до шага 8.",
    "Stecke vier blaue Achsstifte in Loch 4 und 8 der ersten beiden Träger, Achsenden nach unten. Zentriere die langen Stifte in den vorderen Ösen der vier losen Verbinder. Befestige die Verbinder erst in Schritt 8.",
    bars[:2], [-.6,.6,-1])
drive = add([.64,.35,-1],
    [p(95658,15,0,60,-200,'XyZ')] +
    [p(32316,71,d*20,-20,z,'zxy') for d in sides for z in (-160,-120)] +
    [p(6558,1,0,0,z) for z in (-160,-120)],
    "Work off the chassis. Face the large hub forward. Pin both pairs of 5L beams through the motor rib at hole 4 from the top. Press each loose block onto a beam top from outside. Support the inverted chassis and press all four blocks onto the axle ends together.",
    "Bygg separat med det store navet frem. Fest begge par 5L-bjelker gjennom motorribben i hull 4 ovenfra. Trykk de løse klossene inn utenfra øverst på bjelkene. Støtt understellet opp ned og press alle fire klossene inn på akselendene samtidig.",
    "Соберите узел отдельно, ступицей вперёд. Соедините обе пары балок 5L через ребро мотора в отверстиях 4 сверху. Снаружи установите блоки на верхушки балок. Придерживая перевёрнутое шасси, одновременно наденьте все четыре блока на полуоси.",
    "Baue die Einheit separat mit der Nabe nach vorne. Verstifte beide Paare 5L-Träger in Loch 4 von oben durch den Motorsteg. Drücke die losen Verbinder von außen in die oberen Löcher. Stütze das umgedrehte Chassis ab und drücke alle vier Verbinder zugleich auf die Achsenden.",
    hang[4:], [-.75,.4,.8])
face = add(front,
    [p(40490,72,d*60,-60,-200,'Yxz') for d in sides] +
    [p(95652,15,0,-60,-240)],
    "Attach the 9L cheeks to the outer ends using holes 1 and 3 from the rear. Put the ultrasonic sensor between them, eyes forward. Allow space for its plug.",
    "Sett 9L-kinnene utenpå i hull 1 og 3 bakfra. Plasser ultralydsensoren mellom dem med øynene frem. La det være plass til kontakten.",
    "Поставьте наружные балки 9L на отверстия 1 и 3 сзади. Установите между ними ультразвуковой датчик глазами вперёд. Оставьте место для штекера.",
    "Stecke die 9L-Wangen außen mit Loch 1 und 3 von hinten auf. Setze den Ultraschallsensor mit den Augen nach vorn dazwischen. Lasse Platz für den Stecker.")
add([.84,-.5,-1],
    [p(44294,71,0,-60,z) for z in (-240,-260)] +
    [p(3713,71,x,-60,z,'Zyx') for z in (-240,-260) for x in (-40,-20,20,40)],
    "Align two 7L shafts with cheek holes 7 and 8 from the rear. Thread two bushes on each side of the sensor as you insert each shaft.",
    "Legg to 7L-aksler ved hull 7 og 8 bakfra. Tre to hylser på hver side av sensoren mens du skyver inn hver aksel.",
    "Вставьте две оси 7L в отверстия 7 и 8 от заднего края. При установке каждой оси наденьте по две втулки с обеих сторон датчика.",
    "Schiebe zwei 7L-Achsen durch Loch 7 und 8 von hinten. Fädle dabei auf jeder Seite des Sensors je zwei Buchsen auf.",
    face, [-.62,.45,-1])
root = add([.81,.6,-1],
    [p(44294,71,0,60,-200)] +
    [p(6558,1,d*40,60,z,'xyz' if d>0 else 'XyZ') for d in sides for z in (-180,-220)],
    "Centre a 7L shaft in the red hub. Put long blue pins through the front and rear holes of both hub faces. The top and bottom holes stay free.",
    "Sentrer en 7L-aksel i det røde navet. Sett lange blå pinner i fremre og bakre hull på begge sider. La hullene oppe og nede stå åpne.",
    "Отцентрируйте ось 7L в красной ступице. Вставьте длинные синие штифты спереди и сзади с обеих сторон. Верхние и нижние отверстия оставьте пустыми.",
    "Zentriere eine 7L-Achse in der roten Nabe. Stecke auf beiden Seiten lange blaue Stifte in die vorderen und hinteren Löcher. Oben und unten bleiben die Löcher frei.",
    drive[:1], [1,-.18,-.6])
arms = add(flank,
    [p(32525,71,d*40,60,-280,'Yxz') for d in sides] +
    [p(32271,15,d*60,60,-160,'YXZ') for d in sides],
    "Lay out the two grey 11L arms and white tusks, tips up. Leave all four pieces off the hub until the trunk tip is assembled in step 13.",
    "Legg frem de to grå 11L-armene og de hvite støttennene med spissene opp. Vent med å feste alle fire til snabelspissen er bygd i trinn 13.",
    "Разложите две серые балки 11L и белые бивни концами вверх. До сборки кончика хобота на шаге 13 не надевайте эти детали на ступицу.",
    "Lege beide grauen 11L-Arme und die weißen Stoßzähne mit den Spitzen nach oben bereit. Setze sie erst nach dem Bau der Rüsselspitze in Schritt 13 auf die Nabe.",
    root, [-.13,.5,-1])
add([-.92,.3,-1],
    [p(2780,0,d*30,60,z) for d in sides for z in (-380,-340)] +
    [p(32526,71,d*20,-20,-380,'zxy') for d in sides] +
    [p(32523,72,0,0,-380,'zxy')] +
    [p(6558,1,0,y,-380) for y in (-20,20)],
    "Centre the blue pins in the dark 3L. Press both upright L beams onto it. Fit black pins facing out. Press each 11L onto the tip pins at holes 1 and 3 and the hub fasteners together. Add the tusks, rear crosses free.",
    "Sentrer de blå pinnene i den mørke 3L. Press de to stående L-bjelkene på. Sett svarte pinner utover. Trykk hver 11L samtidig på spissens pinner i hull 1 og 3 og på navfestene. Sett på støttennene med bakre krysshull åpne.",
    "Вставьте синие штифты в тёмную балку 3L по центру. Наденьте оба уголка длинными концами вверх. Установите чёрные штифты наружу. Наденьте каждую балку 11L сразу на штифты кончика отверстиями 1 и 3 и на крепления ступицы. Добавьте бивни, оставив задние кресты свободными.",
    "Zentriere die blauen Stifte im dunklen 3L-Träger. Setze beide L-Träger aufrecht darauf. Stecke die schwarzen Stifte nach außen. Drücke jeden 11L-Arm gleichzeitig mit Loch 1 und 3 auf die Spitzenstifte und auf die Nabenbefestigungen. Setze die Stoßzähne auf. Hintere Kreuzlöcher bleiben frei.",
    arms[:2], [.7,-.3,-1])
add(rear, [p(64782,0,d*120,-140,-80,'yxZ') for d in sides],
    "Before fitting the ears, lead the sensor cable towards input 4 and the motor cable towards A at the tail. Pin each black panel through its two lower corner holes.",
    "Legg sensorkabelen mot inngang 4 og motorkabelen mot A ved halen før ørene monteres. Fest hvert svart panel i de to nedre hjørnehullene.",
    "Перед установкой ушей выведите кабель датчика к входу 4, а кабель мотора к A у хвоста. Закрепите каждую чёрную панель за два нижних угловых отверстия.",
    "Führe vor den Ohren das Sensorkabel zu Eingang 4 und das Motorkabel zu A am Schwanz. Stecke jedes schwarze Element an den beiden unteren Ecklöchern auf.",
    frames[4:8], [1,.3,-.62])
add([.45,-.85,-1],
    [p(2780,0,d*60,-110,z,'yXz') for d in sides for z in (-120,120)] +
    [p(95646,15,0,-200,0)],
    "Lower the EV3 onto four pins, one hole from the rail ends. Inputs face the eyes. Leave the trunk level and unloaded. Powered travel and balance have not been tested.",
    "Senk EV3 ned på fire pinner ett hull fra bjelkeendene. Inngangene vender mot øynene. La snabelen ligge vannrett uten last. Motorbevegelse og balanse er uprøvd.",
    "Поставьте EV3 на четыре штифта во вторых отверстиях от краёв. Входы направьте к глазам. Оставьте хобот горизонтально без груза. Движение и устойчивость не испытаны.",
    "Senke den EV3 auf vier Stifte in den zweiten Löchern von außen. Eingänge zu den Augen. Lasse den Rüssel waagerecht und unbelastet. Antrieb und Balance sind ungetestet.",
    deck[:2], [-.5,.8,1])
build(__file__, "Elephant with a lifting trunk", "ev3-rbf contributors", source, steps,
      cover=[.94,-.42,-1], front=[.04,-.22,-1], back=rear, underside=under)
