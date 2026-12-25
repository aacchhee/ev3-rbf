"""Flat LDraw placements in LDU. Positive Z faces forward, positive Y points down."""
import json
from functools import partial
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from assembly import part, tilt, black, blue, red, yellow, white, grey, dark

rows = ['0 EasyBot | material 3 | provisional | independent reconstruction',
        '0 Name: model.ldr', '0 Author: Brick Studio, after FLLCasts',
        '0 https://www.fllcasts.com/materials/3-easybot-build-with-lego-mindstorms-ev3', '0 See AUDIT.md for source scope and uncertainties.']
put = partial(part, rows)
notes = []
sides = (-1, 1)


def stage(source, eye, en, nb, ru, de, first=1):
    if notes:
        rows.append('0 STEP')
    rows.append('0 // ' + en)
    notes.append(dict(source=source, eye=eye, first=first, en=en, nb=nb, ru=ru, de=de))


preview = '[#3](https://www.fllcasts.com/materials/3-easybot-build-with-lego-mindstorms-ev3)'
caster = '[#126](https://www.fllcasts.com/tutorials/126-back-to-basics-course-introducing-lego-mindstorms-ev3-nxt-robots-part1)'

stage(preview, [-.86, -.58, 1],
      'Start with the EV3 screen up and sockets 1–4 facing you. On both sides find the L-shaped rows nearest you. The red stops are visible in the preview. The following hidden joints are proposed. Check each fit before continuing.',
      'Legg EV3 med skjermen opp og inngangene 1–4 mot deg. Finn de nærmeste L-formede hullradene på begge sider. Røde stoppinner vises i bildet. Skjulte fester er forslag. Prøv hvert feste før du går videre.',
      'Положите EV3 экраном вверх, входами 1–4 к себе. Найдите ближние угловые ряды с обеих сторон. На изображении видны красные штифты. Все скрытые крепления предложены для проверки. Примеряйте их по ходу сборки.',
      'Lege den EV3 mit Anzeige oben und Eingängen 1–4 zu dir. Finde beidseits die vorderen L-förmigen Reihen. Die Vorschau zeigt rote Anschlagstifte. Die verdeckten Verbindungen sind Vorschläge. Prüfe jede Passung.')
put(95646, white, 0, 0, 0, 'XyZ')

stage(preview, [-.84, -.36, 1],
      'Place the short arm of a grey 3×5 angle over each horizontal row. The long arm drops at the end nearer the screen. Push the two red stops per side in from outside at holes 1 and 3. Keep the middle open.',
      'Legg kortarmen på hver grå 3×5-vinkel langs vannrett rad. Langarmen går ned ved enden nærmest skjermen. Trykk to røde stoppinner inn utenfra på hver side i hull 1 og 3. Hold midten åpen.',
      'Приложите короткие плечи серых угольников 3×5 к горизонтальным рядам. Длинные плечи опускаются со стороны экрана. Вставьте снаружи по два красных штифта в отверстия 1 и 3. Середина свободна.',
      'Lege den kurzen Schenkel der grauen 3×5-Winkel auf die waagerechte Reihe. Der lange hängt am Ende zur Anzeige nach unten. Drücke je zwei rote Anschlagstifte von außen in Loch 1 und 3. Die Mitte bleibt frei.')
for s in sides:
    put(32526, grey, s*100, 80, 40, 'zXY')
    for z in (40, 80):
        put(32054, red, s*100, 0, z, 'XyZ' if s == 1 else 'xyz')

stage(preview, [.9, .2, 1],
      'Proposed brace. Put a black pin in each lowest side hole below the front stop. Hang a blue 3L beam by its top hole. Press the grey four-pin block across the two bottom ends. The free pins must point out, two pitches apart.',
      'Foreslått støtte. Sett en svart pinne i hvert nederste hull under fremre stopper. Heng en blå 3L-bjelke i øverste hull. Trykk den grå blokken over de to nedre endene. Ledige pinner peker ut med to hullavstander.',
      'Вариант опоры. Поставьте чёрный штифт в нижнее отверстие под передним красным штифтом с каждой стороны. Подвесьте синюю балку 3L за верхнее отверстие. Соедините нижние концы серым блоком. Свободные штифты смотрят наружу с шагом два.',
      'Vorschlag für die Strebe. Stecke je einen schwarzen Stift ins unterste Loch unter dem vorderen Anschlag. Hänge einen blauen 3L-Balken am oberen Loch ein. Verbinde die unteren Enden mit dem grauen Vierstiftblock. Die freien Stifte zeigen mit zwei Lochabständen nach außen.')
for s in sides:
    put(2780, black, s*90, 40, 80)
    put(32523, blue, s*100, 60, 80, 'ZXy')
    put(48989, grey, s*120, 80, 60, 'yzx')

stage(preview, [-.72, -.43, 1],
      'Hold a large motor on either side, white casing up, hub by inputs 1–4. Push the small tab above each hub onto the grey pins through its end holes. Check the sockets face back and both red hubs share one line.',
      'Hold en stor motor på hver side med hvitt hus opp og nav ved 1–4. Trykk ytterhullene i fliken over navet på de grå pinnene. Sjekk at kontaktene vender bak og navene flukter.',
      'Держите большие моторы по бокам белым корпусом вверх, ступицами к входам 1–4. Наденьте крайние отверстия планок над ступицами на серые штифты. Разъёмы смотрят назад, ступицы соосны.',
      'Halte je einen großen Motor seitlich mit weißem Gehäuse oben und Nabe bei den Eingängen 1–4. Drücke die Endlöcher der Lasche über der Nabe auf die grauen Stifte. Buchsen hinten, beide Naben in einer Linie.')
for s in sides:
    put(95658, white, s*140, 140, 120)

stage(preview, [.78, -.34, 1],
      'From outside fit each 5L axle flush at the inner hub face. Add a yellow half-bush, then the grey rim seated in its tyre, recess outwards. This spacing is inferred. Rotate by hand and check tyre clearance at the angle.',
      'Skyv hver 5L-aksel utenfra til den flukter med navets innside. Sett på en gul halvbøssing, så grå felg med dekk og hulside ut. Avstanden er anslått. Drei for hånd og sjekk at dekket går klar av vinkelen.',
      'Вставьте оси 5L снаружи заподлицо с внутренней поверхностью ступиц. Наденьте жёлтую полувтулку и серый диск с шиной, углублением наружу. Зазор предполагаемый. Прокрутите рукой, проверьте расстояние до угольника.',
      'Schiebe die 5L-Achsen von außen innen bündig in die Naben. Schiebe je eine gelbe Halbbuchse und eine graue Felge mit Reifen auf, Vertiefung außen. Der Abstand ist geschätzt. Prüfe von Hand den Freilauf am Winkel.')
for s in sides:
    put(32073, grey, s*160, 140, 120)
    put('32123b', yellow, s*175, 140, 120, 'Zyx')
    put(56145, grey, s*200, 140, 120, 'Zyx' if s == 1 else 'zyX')
    put(44309, black, s*200, 140, 120, 'Zyx')

stage(caster, [-.54, 1.4, -1],
      'Proposed rear support. Turn over. Stack one red and one black 3L beam over each rear underside row. Pin the two outer holes per stack to the brick with blue 3L pins. The inner holes must remain free.',
      'Foreslått bakstøtte. Snu. Legg en rød og en svart 3L-bjelke over hver bakre rad på undersiden. Fest de to ytre hullene per stabel til klossen med blå 3L-pinner. La innerste hull stå åpent.',
      'Предлагаемая задняя опора. Переверните. Сложите красную и чёрную балки 3L над каждым задним рядом снизу. Прикрепите к блоку через два наружных отверстия синими штифтами 3L. Внутренние отверстия свободны.',
      'Vorschlag für die hintere Stütze. Wende das Modell. Staple einen roten und einen schwarzen 3L-Balken auf jede hintere Lochreihe der Unterseite. Verbinde die beiden äußeren Löcher je Stapel mit blauen 3L-Stiften mit dem Stein. Innen bleibt je ein Loch frei.')
for s in sides:
    put(32523, red, s*40, 100, -120, 'Zyx')
    put(32523, black, s*40, 120, -120, 'Zyx')
    for x in (40, 60):
        put(6558, blue, s*x, 100, -120, 'Yxz')

stage(caster, [.6, 1.12, -1],
      'Proposed socket mount. Push a grey pin with eye into each free inner hole. Turn both eyes towards the rear. From behind pin the socket to the two eyes through its outer holes, mouth towards the floor. Check both pins seat together.',
      'Foreslått kulefeste. Sett en grå øyepinne i hvert ledige innerhull. Drei begge øyne bakover. Fest holderen bakfra til øynene gjennom ytterhullene med åpningen mot gulvet. Sjekk at pinnene går inn samtidig.',
      'Вариант крепления. Вставьте серые штифты с ушками во внутренние отверстия. Поверните ушки назад. Сзади прикрепите к ним гнездо через крайние отверстия, раскрытием к полу. Оба штифта должны войти одновременно.',
      'Vorschlag für die Aufnahme. Stecke die grauen Ösenstifte in die freien inneren Löcher. Drehe beide Ösen nach hinten. Befestige die Pfanne von hinten durch ihre äußeren Löcher an den Ösen, Öffnung zum Boden. Beide Stifte müssen gleichzeitig greifen.')
for s in sides:
    put(87082, grey, s*20, 140, -120, 'yzx')
    put(2780, black, s*20, 140, -130, 'zxy')
put(92911, grey, 0, 180, -140, 'xzY')

stage(preview + ' · ' + caster, [.56, .8, -1],
      'Press the steel ball into the socket from below. The creator confirms a metal third wheel. Check that all three contacts rest on a flat surface and the ball rolls freely. With the EV3 off, route left to B and right to C behind the motor cases. Keep both leads off the ball.',
      'Trykk stålkulen inn nedenfra. Skaperen bekrefter et tredje hjul av metall. Sjekk at alle tre berører et plant underlag og at kulen ruller fritt. Med EV3 avslått føres venstre til B og høyre til C bak motorhusene, klar av kulen.',
      'Вставьте снизу стальной шар. Автор подтверждает металлическую третью опору. Проверьте три точки контакта на ровном столе и свободное вращение шара. На выключенном EV3 проложите левый кабель к B и правый к C за моторами, в стороне от шара.',
      'Drücke die Stahlkugel von unten ein. Der Autor bestätigt ein drittes Rad aus Metall. Prüfe alle drei Auflagepunkte und den freien Lauf auf ebener Fläche. Führe bei ausgeschaltetem EV3 das linke Kabel zu B und das rechte zu C hinter den Motoren an der Kugel vorbei.')
put(99948, 494, 0, 180, -140)

notes[-1]['front'] = [-.9,-.78,1]
(root / 'model.ldr').write_bytes(('\n'.join(rows) + '\n').encode())
(root / 'stages.json').write_bytes((json.dumps(notes, indent=2, ensure_ascii=False) + '\n').encode())
