"""Flat LDraw placements in LDU. Positive Z faces forward, positive Y points down."""
import json
from functools import partial
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from assembly import part, tilt, black, blue, red, yellow, white, grey, dark

rows = ['0 DomaBot | NXT light sensor version | independent reconstruction',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Damien Kee',
        '0 https://damienkee.com/blog/domabot-classroom-robot-design-damien-kee/', '0 See AUDIT.md for source scope and uncertainties.']
put = partial(part, rows)
notes = []
sides = (-1, 1)


def stage(source, eye, en, nb, ru, de, first=1):
    if notes:
        rows.append('0 STEP')
    rows.append('0 // ' + en)
    notes.append(dict(source=source, eye=eye, first=first, en=en, nb=nb, ru=ru, de=de))


def page(*pages):
    return ' · '.join(f'[{p}](https://damienkee.com/img/storage/domabot/web_domabot{p}.jpg)'
                      for p in pages)

stage(page(1), [.82, -.67, -1],
      'Set the NXT display up, four input sockets forward. Push two black pins into each rear vertical row from outside, leaving the middle hole open.',
      'Legg NXT med skjermen opp og fire innganger frem. Trykk to svarte pinner inn utenfra i hver bakre loddrette rad. La midthullet stå åpent.',
      'Положите NXT экраном вверх, четырьмя входами вперёд. Снаружи вставьте по два чёрных штифта в задние вертикальные ряды. Оставьте средние отверстия пустыми.',
      'Lege den NXT mit Anzeige oben und vier Eingängen nach vorn. Drücke je zwei schwarze Stifte von außen in die hinteren senkrechten Reihen. Lass die Mitte frei.')
put(53788, white, 0, 0, 0, 'XyZ')
for s in sides:
    for y in (-90, -50):
        put(2780, black, s*90, y, -40)

stage(page(2), [-.83, -.53, 1],
      'Seat the short legs of the two 3×5 angles on those pins. Run both long legs forward. Clip the grey four-pin blocks onto holes 3 and 5 from the bend. Two pins on each face outward.',
      'Sett de korte armene på begge 3×5-vinklene over pinnene. La langarmene peke frem. Fest de grå blokkene i hull 3 og 5 fra knekken. To pinner på hver side peker ut.',
      'Наденьте короткие плечи двух угольников 3×5 на штифты. Длинные направьте вперёд. Установите серые блоки в отверстия 3 и 5 от угла. С каждой стороны наружу торчат два штифта.',
      'Stecke die kurzen Schenkel der zwei 3×5-Winkel auf die Stifte. Lange Schenkel nach vorn. Raste die grauen Blöcke in Loch 3 und 5 ab der Ecke ein. Je zwei Stifte zeigen nach außen.')
for s in sides:
    put(32526, dark, s*100, -50, 40, 'YXZ')
    put(48989, grey, s*120, -50, 20, 'yzx')

stage(page(3), [.8, -.44, 1],
      'Hold both NXT motors with sockets aft, orange hubs forward. Push the two outer holes in each top tab onto its pair of grey pins. Check that the hubs line up.',
      'Hold begge NXT-motorene med kontaktene bak og oransje nav frem. Trykk de to ytterhullene i hver øvre flik på de grå pinnene. Navene skal stå på linje.',
      'Разверните оба мотора NXT разъёмами назад, оранжевыми ступицами вперёд. Наденьте крайние отверстия верхних планок на серые штифты. Проверьте соосность ступиц.',
      'Halte beide NXT-Motoren mit Buchsen hinten und orangefarbenen Naben vorn. Drücke die äußeren Löcher jeder oberen Lasche auf die grauen Stifte. Die Naben fluchten.')
for s in sides:
    put(53787, white, s*140, -10, 60, 'XYz')

stage(page(4, 5, 6), [.55, .73, -1],
      'Turn over. Press two black pins into the inner and middle holes under each motor socket. Fit the 15L beam, end holes and neighbours. Insert blue pin ends from behind into holes 7 and 9. Both crosses protrude.',
      'Snu. Sett to svarte pinner i innerste og midtre hull under hver motorkontakt. Fest 15L-bjelken i de to ytterste hullene på hver side. Stikk de blå pinneendene bakfra i hull 7 og 9. Kryssene stikker ut.',
      'Переверните. Вставьте по два чёрных штифта во внутреннее и среднее отверстия под каждым разъёмом мотора. Закрепите балку 15L за две крайние пары. Вставьте сзади круглые концы синих штифтов в отверстия 7 и 9. Кресты видны.',
      'Wende das Modell. Stecke je zwei schwarze Stifte ins innere und mittlere Loch unter jeder Motorbuchse. Setze den 15L-Balken mit den beiden äußeren Lochpaaren auf. Blaue Stiftenden von hinten in Loch 7 und 9. Beide Kreuze stehen vor.')
for x in (-140, -120, 120, 140):
    put(2780, black, x, -10, -150, 'zxy')
put(32278, grey, 0, -10, -160, 'yzx')
for x in (-20, 20):
    put(43093, blue, x, -10, -170, 'Zyx')

stage(page(7, 8), [-.58, .64, -1],
      'Press the black block across both blue ends. With the base upright, slide a 5L axle down through a bush, the centre hole, yellow half-bush, bush and grey elbow. The free round bore trails behind. Check swivel play.',
      'Trykk den svarte blokken over begge blå ender. Snu tilbake. Før en 5L-aksel ned gjennom bøssing, midthull, gul halvbøssing, bøssing og grå vinkel. Det runde hullet peker bakover. Sjekk at vinkelen svinger.',
      'Наденьте чёрный блок на синие концы. Поставьте основание прямо. Проведите ось 5L вниз через втулку, середину блока, жёлтую полувтулку, втулку и серый уголок. Свободное отверстие сзади. Проверьте поворот.',
      'Drücke den schwarzen Block über beide blauen Enden. Stelle das Modell aufrecht. Führe eine 5L-Achse nach unten durch Buchse, Mittelloch, gelbe Halbbuchse, Buchse und grauen Winkel. Das freie Rundloch sitzt hinten. Prüfe das Schwenkspiel.')
put(32184, black, 0, -10, -180, 'zxy')
put(32073, grey, 0, 0, -180, 'yXz')
for y in (-30, 20):
    put(3713, grey, 0, y, -180, 'xZy')
put('32123b', yellow, 0, 5, -180, 'xZy')
put(6536, grey, 0, 40, -180, 'YZx')

stage(page(9), [.68, .36, -1],
      'Centre a 5L axle across the elbow and slide a pulley on each side. Leave a hairline gap. Turn the pair together and check the axle ends clear the beam through a full swivel.',
      'Sentrer en 5L-aksel gjennom vinkelen og skyv på et trinsehjul fra hver side. La det være litt slark. Drei paret og sjekk at akselen går klar av bjelken hele veien rundt.',
      'Отцентрируйте ось 5L поперёк уголка. Наденьте по шкиву с каждой стороны с малым зазором. Прокрутите пару и проверьте, что при развороте концы оси не задевают балку.',
      'Zentriere eine 5L-Achse quer durch den Winkel. Schiebe von beiden Seiten je eine Riemenscheibe mit etwas Spiel auf. Drehe das Paar und prüfe beim Schwenken den Abstand der Achsenden zum Balken.')
put(32073, grey, 0, 40, -200)
for s in sides:
    put('4185a', grey, s*16, 40, -200, 'Zyx')

stage(page(10, 11, 12), [.7, -.43, 1],
      'Push a 6L axle into each orange hub from outside, flush inside. Follow with one bush per side. Seat both knobby tyres on their rims and slide on until the inner hubs touch the bushes. Check equal gaps.',
      'Før en 6L-aksel utenfra inn i hvert oransje nav til enden flukter på innsiden. Sett på én bøssing per side. Press knastedekkene på felgene og skyv dem inn mot bøssingene. Sjekk like avstander.',
      'Вставьте оси 6L снаружи в оранжевые ступицы заподлицо с внутренней стороной. Добавьте по втулке. Натяните шины с протектором на диски и сдвиньте до втулок. Сравните зазоры.',
      'Schiebe je eine 6L-Achse von außen innen bündig in die orange Nabe. Setze je eine Buchse auf. Ziehe die Stollenreifen auf die Felgen und schiebe die Räder bis an die Buchsen. Prüfe gleiche Abstände.')
for s in sides:
    put(3706, black, s*170, -10, 60)
    put(3713, grey, s*180, -10, 60, 'Zyx')
    put(56145, grey, s*211, -10, 60, 'Zyx' if s == 1 else 'zyX')
    put(55976, black, s*211, -10, 60, 'Zyx')

stage(page(13, 14), [-.64, -.58, 1],
      'Push a double pin into the front two top holes per side. Facing the four sockets, put ultrasound on your left and sound on your right, both facing you. Check that both orange rings clear the case.',
      'Sett en dobbeltpinne i de to fremste øvre hullene på hver side. Se mot de fire inngangene. Sett ultralyd til venstre og lyd til høyre, vendt mot deg. Begge oransje ringer skal gå klar av huset.',
      'Вставьте двойной штифт в два передних верхних отверстия каждого борта. Смотрите на четыре входа. Слева поставьте датчик расстояния, справа датчик звука, оба к себе. Оранжевые кольца не касаются корпуса.',
      'Drücke je einen Doppelstift in die vorderen zwei oberen Löcher. Von den vier Buchsen aus gesehen kommt Ultraschall nach links und Schall nach rechts, beide zu dir. Die orangen Ringe bleiben frei.')
for s in sides:
    put(32138, black, s*100, -90, 70, 'xzY')
    put(53792 if s == 1 else 55963, white, s*120, -90, 80, 'XyZ')

stage(page(15, 16), [.75, .8, 1],
      'Under the front use the two holes nearest the middle on the ultrasound side. Push in two pins and fit the short leg of the 2×4 angle. Its long leg runs forward. Slide the 5L axle up through the cross at its tip.',
      'Under fronten på ultralydsiden bruker du de to hullene nærmest midten. Sett inn to pinner og fest kortarmen på 2×4-vinkelen. Langarmen går frem. Skyv 5L-akselen opp i krysset ytterst.',
      'Снизу спереди со стороны ультразвука выберите два ближайших к центру отверстия. Вставьте два штифта и короткое плечо угольника 2×4. Длинное смотрит вперёд. Вдвиньте ось 5L снизу в крест на конце.',
      'Nutze vorn unten auf der Ultraschallseite die zwei Löcher neben der Mitte. Stecke zwei Stifte und den kurzen Arm des 2×4-Winkels auf. Der lange Arm zeigt nach vorn. Schiebe die 5L-Achse von unten ins Kreuz an der Spitze.')
for x in (20, 40):
    put(2780, black, x, 0, 120, 'yXz')
put(32140, dark, 20, 10, 180, 'xYZ')
put(32073, grey, 20, -10, 180, 'yXz')

stage(page(17, 18), [.66, -.15, 1],
      'Lower a bush then the twin-hole block over the shaft, holes forward in a vertical pair. Put both black pins in from the centre side. Trial-fit the height so the sensor will clear the floor.',
      'Senk en bøssing og så blokken med doble hull på akselen. Hullene sitter loddrett foran. Sett begge svarte pinner inn fra midtsiden. Prøv høyden så sensoren går klar av gulvet.',
      'Опустите втулку и блок на ось. Пара отверстий впереди, одно над другим. Вставьте оба чёрных штифта со стороны центра. Проверьте высоту для зазора под датчиком.',
      'Schiebe Buchse und Doppelblock von oben auf. Beide Löcher liegen vorne übereinander. Stecke beide schwarzen Stifte von der Mitte aus ein. Prüfe die Höhe für Bodenfreiheit am Sensor.')
put(3713, grey, 20, -10, 180, 'xZy')
put(32291, dark, 20, -40, 180, 'yzx')
for y in (-30, -50):
    put(2780, black, 10, y, 200)

stage(page(19), [.44, -.32, 1],
      'Clip the NXT light sensor sideways onto the pins, lens down. Check that it clears the table. Suggested NXT leads from behind, left B and right C. Loop light to 3, sound to 2 and ultrasound to 4 above the wheels. The software touch option on 1 is separate.',
      'Klikk NXT-lyssensoren sidelengs på pinnene med linsen ned. Sjekk klaring til bordet. Foreslåtte NXT-kabler sett bakfra, venstre B og høyre C. Før lys til 3, lyd til 2 og ultralyd til 4 over hjulene. Berøring på 1 i programmet er et eget valg.',
      'Защёлкните сбоку датчик освещённости NXT линзой вниз. Проверьте зазор над столом. Предлагаемое подключение сзади — левый B, правый C. Над колёсами проложите кабели света к 3, звука к 2, ультразвука к 4. Касание на 1 относится к отдельному варианту программы.',
      'Klicke den NXT-Lichtsensor seitlich auf, Linse nach unten. Prüfe den Abstand zum Tisch. Vorgeschlagene Kabel von hinten gesehen, links B und rechts C. Führe Licht zu 3, Schall zu 2 und Ultraschall zu 4 über den Rädern. Der Taster an 1 gehört zur separaten Softwarevariante.')
put(55969, white, 0, -30, 200, 'XZY')

notes[-1]['front'] = [.6,-.48,1]
(root / 'model.ldr').write_bytes(('\n'.join(rows) + '\n').encode())
(root / 'stages.json').write_bytes((json.dumps(notes, indent=2, ensure_ascii=False) + '\n').encode())
