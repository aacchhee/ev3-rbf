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

brace = '[#129](https://www.fllcasts.com/tutorials/129-ev3-basics-course-build-a-robot-tasks-part2)'
wire = '[#130](https://www.fllcasts.com/tutorials/130-ev3-basics-course-motors-control-and-program-from-the-brick-part3)'
kit = '[45544 p. 4](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf#page=4)'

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

stage(preview, [-0.74, -0.35, 0.8],
      "Match the grey elbow to the visible three-hole corner. Make two identical units. Point the elbow’s spare pins back. Press its two downward pins through the straight block. Check the four pins of that block point sideways.",
      "Finn den grå vinkelen med tre synlige hull. Lag to like enheter. La de ekstra pinnene på vinkelen peke bakover. Trykk de to nedre pinnene ned i den rette blokken. De fire pinnene på blokken skal peke ut til sidene.",
      "Найдите серый уголок с тремя видимыми отверстиями. Соберите два одинаковых узла. Свободные штифты уголка направьте назад. Два нижних вставьте в прямой блок. Его четыре штифта должны смотреть в стороны.",
      "Suche den grauen Winkel mit den drei sichtbaren Löchern. Baue zwei gleiche Einheiten. Die übrigen Stifte des Winkels zeigen nach hinten. Drücke beide unteren Stifte in den geraden Block. Dessen vier Stifte zeigen seitlich.", first=3)
for s in sides:
    put(55615, grey, s*120, 60, 40)
    put(48989, grey, s*120, 80, 60, 'yzx')

stage(preview, [0.82, -0.2, 0.94],
      "Insert a black pin in each hanging 5L arm one hole below the bend. Slide each unit in sideways. The black pin catches its top hole and its inner rear pin enters the lowest hole of the arm. The inner front tip stays exposed as on the cover.",
      "Sett en svart pinne i hver hengende 5L-arm ett hull under knekken. Skyv enhetene inn fra siden. Svart pinne går i topphullet, bakre innerpinne i armens nederste hull. Fremre innerpinne står fri som på bildet.",
      "Вставьте чёрный штифт на одно отверстие ниже сгиба каждого плеча 5L. Надвиньте узлы сбоку. Чёрный штифт входит в верхнее отверстие, внутренний задний — в нижнее отверстие плеча. Внутренний передний остаётся свободным, как на обложке.",
      "Stecke je einen schwarzen Stift ein Loch unter dem Knick in den hängenden 5er-Arm. Schiebe die Einheiten seitlich auf. Schwarz greift oben, der hintere innere Stift unten am Arm. Die vordere innere Spitze bleibt wie auf dem Bild frei.")
for s in sides:
    put(2780, black, s*110, 20, 40)

stage(preview, [-.72, -.43, 1],
      'Hold a large motor on either side, white casing up, hub by inputs 1–4. Push the small tab above each hub onto the grey pins through its end holes. Check the sockets face back and both red hubs share one line.',
      'Hold en stor motor på hver side med hvitt hus opp og nav ved 1–4. Trykk ytterhullene i fliken over navet på de grå pinnene. Sjekk at kontaktene vender bak og navene flukter.',
      'Держите большие моторы по бокам белым корпусом вверх, ступицами к входам 1–4. Наденьте крайние отверстия планок над ступицами на серые штифты. Разъёмы смотрят назад, ступицы соосны.',
      'Halte je einen großen Motor seitlich mit weißem Gehäuse oben und Nabe bei den Eingängen 1–4. Drücke die Endlöcher der Lasche über der Nabe auf die grauen Stifte. Buchsen hinten, beide Naben in einer Linie.')
for s in sides:
    put(95658, white, s*140, 140, 120)

stage(preview + ' · ' + kit, [-0.88, -0.32, 1],
      "Fit a 7L axle flush inside each motor. Add a grey bush, a 43.2 mm tyre on a 30 mm rim with the deep side out, then a grey bush. Check 1L projects. For stock 45544 use the [56 mm option](WHEELS.md) here instead.",
      "Sett en 7L-aksel i flukt med innsiden av hvert motornav. Legg til en grå bøssing, et 43,2 mm dekk på 30 mm felg med dyp side ut og en grå bøssing. 1L skal stikke ut. For 45544 bruker du [56 mm](WHEELS.md) her i stedet.",
      "Вставьте ось 7L заподлицо с внутренней стороной ступицы каждого мотора. Наденьте серую втулку, шину 43,2 мм на ободе 30 мм выемкой наружу и серую втулку. Снаружи останется 1L. Для 45544 выберите здесь [56 мм](WHEELS.md).",
      "Stecke je eine 7L-Achse innen bündig in die Motornabe. Schiebe eine graue Buchse, den 43,2-mm-Reifen auf 30-mm-Felge mit der tiefen Seite nach außen und eine graue Buchse auf. 1L steht über. Für 45544 nimm hier [56 mm](WHEELS.md).")
def wheels(rim, tyre):
    for s in sides:
        put(44294, grey, s*180, 140, 120)
        put(3713, grey, s*180, 140, 120, 'Zyx')
        put(rim, grey, s*210, 140, 120, 'Zyx' if s == 1 else 'zyX')
        put(tyre, black, s*210, 140, 120, 'Zyx')
        put(3713, grey, s*(220 if rim == 56145 else 240), 140, 120, 'Zyx')


start = len(rows)
wheels(56145, 44309)
stop = len(rows)

stage(caster + ' · ' + brace, [0.61, 1.8, -1],
      "Proposed rigid bridge. Turn over. Pin holes 1 and 7 of a grey 7L across the rear underside rows using both outermost brick holes. Clip a straight four-pin block into 3 and 5. Its two free tips point towards the floor.",
      "Foreslått fast støtte. Snu. Legg en grå 7L over bakre hullrader på undersiden og fest hull 1 og 7 i klossens ytterste hull. Trykk en rett blokk med fire pinner inn i 3 og 5. To spisser peker mot gulvet.",
      "Предлагаемая жёсткая опора. Переверните. Поперёк задних рядов снизу закрепите серую балку 7L отверстиями 1 и 7 в крайних отверстиях блока. Вставьте прямой блок с четырьмя штифтами в 3 и 5. Два конца смотрят к полу.",
      "Vorgeschlagene feste Brücke. Wende das Modell. Befestige Loch 1 und 7 eines grauen 7er-Balkens quer an den äußersten hinteren Löchern der Unterseite. Setze den geraden Vierstiftblock in 3 und 5. Zwei Spitzen zeigen zum Boden.")
put(32524, grey, 0, 100, -120, 'Zyx')
for s in sides:
    put(2780, black, 60*s, 90, -120, 'yxZ')
put(48989, grey, 0, 120, -120, 'zxy')

stage(brace, [0.55, 0.95, -1],
      "Proposed motor lock. Lower a 13L between the block and the motors before adding pins. From behind push red stops through 1 and 13 into the inner lower motor holes. Insert black pins through the block into 6 and 8. Check both sockets stay clear and the beam resists twisting.",
      "Foreslått motorlås. Legg en 13L mellom blokken og motorene før du setter i pinner. Trykk røde stoppinner bakfra gjennom 1 og 13 i de innerste nedre motorhullene. Sett svarte pinner gjennom blokken i 6 og 8. Sjekk frie kontakter og at bjelken ikke vrir seg.",
      "Предлагаемая фиксация моторов. Перед установкой штифтов положите балку 13L между блоком и моторами. Сзади вставьте красные штифты через 1 и 13 во внутренние нижние отверстия моторов. Чёрные проведите через блок в 6 и 8. Проверьте жёсткость и доступ к разъёмам.",
      "Vorgeschlagene Motorsicherung. Lege einen 13er zwischen Block und Motoren, bevor du Stifte einsetzt. Drücke von hinten rote Stifte durch 1 und 13 in die inneren unteren Motorlöcher. Stecke schwarze Stifte durch den Block in 6 und 8. Prüfe Verdrehschutz und freie Buchsen.")
put(41239, grey, 0, 120, -100, 'yzx')
for s in sides:
    put(32054, red, 120*s, 120, -100, 'zxy')
    put(2780, black, 20*s, 120, -110, 'zxy')

stage(caster + ' · ' + brace, [0.58, 1.12, -1],
      "Proposed socket. Push one end of each grey double pin into an outer socket hole. Keep both centre eyes vertical. Slide the pair together onto the two downward pins under the bridge. The opening faces the floor. Check both eyes seat flush.",
      "Foreslått holder. Sett én ende av hver grå dobbeltpinne i hvert sitt ytterhull på holderen. Hold øynene loddrett. Skyv begge samtidig på de to pinnene under støtten. Åpningen vender mot gulvet. Sjekk at begge øyne ligger helt inntil.",
      "Предлагаемое гнездо. Вставьте по концу серого двойного штифта в крайние отверстия гнезда. Оба ушка поставьте вертикально. Одновременно наденьте их на два нижних штифта опоры. Открытая сторона смотрит к полу. Оба ушка должны сесть до упора.",
      "Vorgeschlagene Pfanne. Stecke je ein Ende der grauen Doppelstifte in die äußeren Löcher der Pfanne. Richte beide Ösen senkrecht aus. Schiebe sie gemeinsam auf die Stifte unter der Brücke. Öffnung zum Boden. Beide Ösen müssen bündig anliegen.")
for s in sides:
    put(87082, grey, s*20, 140, -120, 'zyX')
put(92911, grey, 0, 180, -140, 'xzY')

stage(caster + ' · ' + wire, [0.6, 0.45, -1],
      "Push the metal ball in from below. On a flat table check all three contacts and roll in two directions. Turn each wheel fully. Route two leads behind the motors above the bridge. Use left B and right C for this profile. Lesson 130 uses A and D.",
      "Trykk metallkulen inn nedenfra. Sjekk tre kontaktpunkter på et flatt bord og trill i to retninger. Drei hvert hjul en hel runde. Legg to kabler bak motorene over støtten. Bruk venstre B og høyre C for denne profilen. Leksjon 130 bruker A og D.",
      "Вдавите металлический шар снизу. На ровном столе проверьте три точки контакта и качение в двух направлениях. Прокрутите оба колеса на оборот. Проложите два кабеля сзади выше опоры. Для этого профиля левый мотор — B, правый — C. В уроке 130 используются A и D.",
      "Drücke die Metallkugel von unten ein. Prüfe auf ebener Fläche drei Auflagepunkte und rolle in zwei Richtungen. Drehe beide Räder ganz herum. Führe zwei Kabel hinten über die Brücke. Für dieses Profil links B und rechts C. Lektion 130 verwendet A und D.")
put(99948, 494, 0, 180, -140)

# The Education wheel pack shares the chassis. Keep the two geometries separate.
cover_rows = rows.copy()
del rows[start:]
wheels(56908, 41897)
rows.extend(cover_rows[stop:])
rows[0] = '0 EasyBot | material 3 | 45544 wheel option'
rows[1] = '0 Name: wheels.ldr'
rows[start - 1] = '0 // Fit 56 mm tyres to 43 mm rims. Outer bushes end flush with the axle.'
(root / 'wheels.ldr').write_bytes(('\n'.join(rows) + '\n').encode())
rows[:] = cover_rows

notes[-1]['front'] = [-.9,-.78,1]
(root / 'model.ldr').write_bytes(('\n'.join(rows) + '\n').encode())
(root / 'stages.json').write_bytes((json.dumps(notes, indent=2, ensure_ascii=False) + '\n').encode())
