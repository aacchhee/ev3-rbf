"""Flat LDraw placements in LDU. Positive Z faces forward, positive Y points down."""
import json
from functools import partial
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from assembly import part, tilt, black, blue, red, yellow, white, grey, dark

rows = ['0 BALANC3R | EV3 gyro | independent reconstruction',
        '0 Name: model.ldr', '0 Author: Brick Studio, after Laurens Valk',
        '0 https://robotsquare.com/2014/06/23/tutorial-building-balanc3r/', '0 See AUDIT.md for source scope and uncertainties.']
put = partial(part, rows)
notes = []
sides = (-1, 1)


def stage(source, eye, en, nb, ru, de, first=1):
    if notes:
        rows.append('0 STEP')
    rows.append('0 // ' + en)
    notes.append(dict(source=source, eye=eye, first=first, en=en, nb=nb, ru=ru, de=de))


def page(*pages):
    base = 'https://robotsquare.com/wp-content/uploads/2014/06/BALANC3R_'
    names = [f"{p:02}{'b' if p in (19, 21) else ''}" for p in pages]
    return ' · '.join(f'[{n}]({base}{n}.jpg)' for n in names)


# Lay the robot screen up for measurement. Export with the wheels at the bottom.
def place(number, colour, x, y, z, axes='xyz'):
    put(number, colour, x, z, -y, axes.translate(str.maketrans('xyzXYZ', 'xZyXzY')))

stage(page(1), [.83, -.45, -1],
      'Stand both large motors with hubs down and sockets up. At the rear choose the tab nearer the centre on each motor. From inside put a black pin through the lower round hole. Start the long end of a blue pin in the upper hole. Pull it back flush inside the slot until the bracket is in. Mirror the tabs.',
      'Sett begge store motorer med navene ned og kontaktene opp. Velg innerste flik bak på hver motor. Sett en svart pinne innenfra i nedre runde hull. Før langenden av en blå inn i øvre hull. Hold åpningen fri til festet er på plass. Flikene skal være speilvendte.',
      'Поставьте большие моторы ступицами вниз, разъёмами вверх. Сзади выберите внутренние планки. Изнутри вставьте чёрный штифт в нижнее круглое отверстие, длинный конец синего наживите в верхнем. Оставьте паз свободным до установки опоры. Проверьте симметрию.',
      'Stelle beide großen Motoren mit Naben unten und Buchsen oben auf. Wähle hinten jeweils die innere Lasche. Stecke von innen einen schwarzen Stift ins untere Rundloch und das lange Ende eines blauen nur leicht ins obere. Halte den Schlitz frei, bis der Halter sitzt. Prüfe die Spiegelung.')
for s in sides:
    place(95658, white, s*100, 0, 0)
    place(2780, black, s*70, 0, -140)
    place(6558, blue, s*80, 0, -180, 'xyz' if s == 1 else 'XyZ')

stage(page(1, 2), [-.73, -.45, -1],
      'Build two mirror brackets. Snap a grey four-pin block into holes 3 and 5 from the long tip of each double bend. Start two red stops from outside in the short round holes. Slide the long tip between motor tabs, then seat the blue pin at hole 2. Check that both crosses coincide.',
      'Lag speilvendte fester. Sett en grå blokk med fire pinner i hull 3 og 5 fra langenden av hver dobbeltknekk. Før to røde stoppeplugger utenfra i de korte rundhullene. Sett langenden mellom motorflikene med blå pinne i hull 2. Sjekk at kryssene flukter.',
      'Соберите зеркальные опоры. Защёлкните серые блоки в отверстиях 3 и 5 от длинного конца каждой дважды изогнутой балки. Наживите снаружи два красных штифта в круглых отверстиях короткого плеча. Введите длинный конец между планками мотора, синий штифт в отверстие 2. Кресты совпадают.',
      'Baue zwei spiegelgleiche Halter. Raste den grauen Vierstiftblock in Loch 3 und 5 vom langen Ende jedes Doppelwinkels ein. Stecke zwei rote Anschlagstifte von außen in die kurzen Rundlöcher. Schiebe das lange Ende zwischen die Motorlaschen, blauer Stift in Loch 2. Prüfe die Kreuzflucht.')
for s in sides:
    place(32009, black, s*100, 0, -320, 'YXZ')
    place(48989, grey, s*80, 0, -220, 'yzx')
    for y in (-60, -40):
        place(32054, red, s*100, y, -320, 'XyZ' if s == 1 else 'xyz')

stage(page(2, 3, 4), [.67, .22, -1],
      'Clip each 13L inner rail over the four exposed pins, holes 8, 10, 11 and 13 counting from the hub. From inside insert the 4L stop axle at 9 through the crosses, then the 8L stop axle at 1 through the hub. Seat both shoulders flat against the inner rail. Compare left and right.',
      'Fest hver indre 13L-bjelke på de fire pinnene i hull 8, 10, 11 og 13 fra navet. Før en 4L-stoppaksel innenfra i hull 9 gjennom kryssene og en 8L i hull 1 gjennom navet. Legg begge stoppene flatt mot innsiden av bjelken. Sammenlign sidene.',
      'Закрепите внутренние балки 13L на четырёх штифтах в отверстиях 8, 10, 11 и 13 от ступицы. Изнутри проведите ось с упором 4L через отверстие 9 и кресты, ось 8L через отверстие 1 и ступицу. Упоры должны прилегать изнутри к балке. Сверьте обе стороны.',
      'Drücke die inneren 13L-Balken auf die vier Stifte in Loch 8, 10, 11 und 13 ab der Nabe. Schiebe von innen die 4L-Stoppachse bei 9 durch die Kreuze und die 8L-Stoppachse bei 1 durch die Nabe. Beide Anschläge liegen innen am Balken an. Vergleiche beide Seiten.')
for s in sides:
    inward = 'XyZ' if s == 1 else 'xyz'
    place(41239, black, s*60, 0, -120, 'yXz')
    place(87083, dark, s*88, 0, -160, inward)
    place(55013, dark, s*128, 0, 0, inward)

stage(page(5, 6), [-.56, -.4, 1],
      'From outside slide on yellow half-bushes, the two black rims in their tyres, then red bushes. Point the deep recesses out. About 11 mm of axle should show beyond each red bush. Spin both wheels by hand and check the tyres clear the cases.',
      'Skyv på gule halvbøssinger utenfra, begge svarte felger med dekk og røde bøssinger. Den dype siden vender ut. La ca. 11 mm av akselen stikke ut fra hver rød bøssing. Drei hjulene for hånd og sjekk at dekkene går klar av motorhusene.',
      'Снаружи наденьте жёлтые полувтулки, чёрные диски в шинах, затем красные втулки. Глубокие выемки наружу. За каждой красной втулкой выступает около 11 мм оси. Проверните колёса рукой. Шины не должны задевать моторы.',
      'Schiebe von außen gelbe Halbbuchsen, schwarze Felgen mit Reifen und rote Buchsen auf. Tiefe Seite nach außen. Hinter jeder roten Buchse ragen etwa 11 mm Achse heraus. Drehe beide Räder von Hand und prüfe den Abstand der Reifen zum Motor.')
for s in sides:
    place('32123b', yellow, s*135, 0, 0, 'Zyx')
    place(56145, black, s*160, 0, 0, 'Zyx' if s == 1 else 'zyX')
    place(44309, black, s*160, 0, 0, 'Zyx')
    place(3713, red, s*170, 0, 0, 'Zyx')

stage(page(7, 8), [.72, -.72, 1],
      'Fit four black pins at 1, 3, 11 and 13 of another 13L beam. Press down from above into the front rows beside the sockets. The motor centres must be ten pitches apart.',
      'Sett fire svarte pinner i hull 1, 3, 11 og 13 på en ny 13L-bjelke. Trykk ned i fremre rader ved kontaktene. Hjulnavene på motorene skal ha ti hullavstander mellom sentrene.',
      'Вставьте четыре чёрных штифта в отверстия 1, 3, 11 и 13 новой балки 13L. Нажмите сверху на передние ряды возле разъёмов. Между центрами моторов десять шагов.',
      'Stecke vier schwarze Stifte in Loch 1, 3, 11 und 13 eines weiteren 13L-Balkens. Drücke ihn von oben in die vorderen Reihen an den Buchsen. Die Motormitten liegen zehn Lochabstände auseinander.')
place(41239, black, 0, -100, -220, 'yzx')
for x in (-120, -80, 80, 120):
    place(2780, black, x, -100, -210, 'zxy')

stage(page(9, 10), [.44, -.78, -1],
      'Put blue long pins through both ends of the 9L beam. From behind plug the short ends into the lower holes in the grey blocks. Put a grey pin with eye in each upper hole. Check the eyes sit level with the beam.',
      'Sett lange blå pinner i endene på 9L-bjelken. Trykk kortendene bakfra i nedre hull i de grå blokkene. Sett en grå pinne med øye i hvert øvre hull. Øynene ligger i flukt med bjelken.',
      'Вставьте длинные синие штифты в концы балки 9L. Сзади вставьте короткие концы в нижние отверстия серых блоков. В верхние вставьте серые штифты с ушками. Ушки вровень с балкой.',
      'Stecke lange blaue Stifte in die Enden des 9L-Balkens. Drücke die kurzen Enden von hinten in die unteren Löcher der grauen Blöcke. Setze oben graue Stifte mit Öse ein. Prüfe, dass die Ösen mit dem Balken fluchten.')
place(40490, black, 0, 20, -200, 'Zyx')
for s in sides:
    place(6558, blue, s*80, 20, -200, 'yXz')
    place(87082, grey, s*80, 20, -240, 'yXz')

stage(page(10, 11), [-.7, -.33, -1],
      'On each 3×5 angle start two red stops in the free holes of the short arm. Face the arms inward at the top. Press long-arm holes 1 and 3 onto blue and grey respectively, working up from below. Leave four red ends ready.',
      'Sett to røde stoppinner i de ledige hullene på hver kortarm på 3×5-vinklene. La kortarmene vende innover øverst. Trykk hull 1 og 3 fra bunnen på blå og grå pinne. Fire røde ender er klare.',
      'Наживите по два красных штифта в свободных отверстиях коротких плеч угольников 3×5. Плечи направьте внутрь вверху. Нажмите отверстиями 1 и 3 снизу на синий и серый штифты. Четыре красных конца свободны.',
      'Setze je zwei rote Anschlagstifte in die freien Löcher am kurzen Schenkel der 3×5-Winkel. Kurze Schenkel oben nach innen. Drücke Loch 1 und 3 von unten gezählt auf Blau und Grau. Vier rote Enden bleiben frei.')
for s in sides:
    place(32526, black, s*80, 40, -200, 'XyZ' if s == 1 else 'xYZ')
    for x in (40, 60):
        place(32054, red, s*x, 40, -280, 'Yxz')

stage(page(12, 13, 14), [.73, -.42, 1],
      'Plug the two motor leads into the motors now, before the space above the sockets narrows. With the screen forward and inputs down, offer the EV3 between the bends. Align the four stops with the outer pairs on the lower battery edge. Seat them, then both side pairs. Loop the cables up behind the battery to A on the USB side and D on the speaker side. Keep input 2 free.',
      'Koble begge ledningene til motorene før det blir trangt ved kontaktene. Sett EV3 mellom knekkene med skjerm frem og innganger ned. Fest de fire stopperne i de ytterste parene langs nedre batterikant, deretter sideparene. Før motorkabler bak batteriet til A på USB-siden og D på høyttalersiden. Hold inngang 2 fri.',
      'Подключите кабели к моторам, пока есть место над разъёмами. Вставьте EV3 между изгибами экраном вперёд и входами вниз. Утопите четыре штифта в крайние пары отверстий у нижнего края батареи, затем боковые пары. Проведите кабели за батареей к A со стороны USB и D со стороны динамика. Освободите вход 2.',
      'Stecke die Motorkabel in die Motoren, solange die Buchsen frei sind. Setze den EV3 mit Anzeige nach vorn und Eingängen nach unten zwischen die Bögen. Drücke die vier Stifte in die äußeren Lochpaare am unteren Batterierand, dann beide Seitenpaare. Führe die Motorkabel hinter der Batterie zu A auf der USB-Seite und D auf der Lautsprecherseite. Halte Eingang 2 frei.')
place(95646, white, 0, -60, -400, 'XyZ')

stage(page(15), [1, .72, -.83],
      'Build the IR head separately, eyes forward, plug behind. Sandwich the central cross of its tab between two red double-axle blocks with a 3L axle. Use another 3L at their rear ends through a third red block pointing down. Check both shafts are flush.',
      'Lag IR-hodet separat med øyne frem og kontakt bak. Fest to røde dobbeltakselblokker rundt midtkrysset i fliken med en 3L-aksel. Bruk en ny 3L bakerst gjennom en tredje rød blokk nedover. Begge aksler skal flukte.',
      'Отдельно соберите ИК-головку глазами вперёд, разъёмом назад. Осью 3L закрепите два красных блока по сторонам среднего креста планки. Второй осью 3L соедините задние концы через третий блок, направленный вниз. Обе оси заподлицо.',
      'Baue den IR-Kopf einzeln, Augen vorn und Buchse hinten. Fasse das mittlere Kreuz der Lasche mit zwei roten Doppelachsblöcken und einer 3L-Achse ein. Verbinde die hinteren Enden durch einen dritten, abwärts gerichteten Block mit einer weiteren 3L-Achse. Beide Achsen schließen bündig ab.', first=9)
place(95654, white, 0, -40, -600, 'Xzy')
for y in (-40, 0):
    place(4519, grey, 0, y, -600)
for s in sides:
    place(32184, red, s*20, -20, -600)
place(32184, red, 0, 0, -580, 'xzY')

stage(page(15, 16), [-.6, -.72, -1],
      'Link two rearward double-axle blocks to the free cross with a 3L axle. Centre a 5L axle through their rear crosses and add both mixed blocks pointing down. Insert black pins in their bottom holes facing forward. The pin centres are 32 mm apart. All four shafts run parallel. Lock the red links at right angles on the cross axles.',
      'Fest to dobbeltakselblokker bakover i ledig kryss med 3L-aksel. Sentrer en 5L-aksel gjennom de bakre kryssene og sett de to blandede blokkene nedover. Stikk svarte pinner fremover fra nederste hull. Det er 32 mm mellom pinnesentrene. Alle fire aksler er parallelle. Lås de røde leddene i rette vinkler.',
      'Осью 3L прикрепите к свободному кресту два блока с двумя крестами, направив их назад. Вставьте ось 5L в задние кресты симметрично, наденьте смешанные блоки вниз. В нижние отверстия вставьте чёрные штифты концами вперёд. Между центрами штифтов 32 мм. Все четыре оси параллельны. Зафиксируйте красные звенья под прямым углом.',
      'Verbinde zwei nach hinten gerichtete Doppelachsblöcke am freien Kreuz mit einer 3L-Achse. Zentriere eine 5L-Achse in den hinteren Kreuzen und stecke die gemischten Blöcke nach unten auf. Stecke schwarze Stifte in die unteren Löcher, Enden nach vorn. Der Stiftabstand beträgt 32 mm. Alle vier Achsen liegen parallel. Setze die roten Verbinder rechtwinklig zueinander.', first=9)
place(4519, grey, 0, 0, -560)
place(32073, grey, 0, 40, -560)
for s in sides:
    place(32184, red, s*20, 20, -560)
    place(42003, red, s*40, 40, -540, 'xzY')
    place(2780, black, s*40, 30, -520, 'yXz')

stage(page(17, 18), [.8, -.56, 1],
      'Snap the head into the middle hole of each upper battery row. Route its lead down the back to 4. Separately pass a 3L axle through the EV3 gyro’s centre cross, socket down. Place the longer red block towards the screen and the shorter one towards the battery.',
      'Fest hodet i midthullene i øvre batterirader. Før kabelen ned baksiden til 4. Før separat en 3L-aksel gjennom midtkrysset på EV3-gyroen med kontakten ned. Sett den lange røde blokken mot skjermen og den korte mot batteriet.',
      'Защёлкните головку в средних отверстиях верхних рядов у батареи. Проложите кабель сзади к 4. Отдельно проведите ось 3L через средний крест гиродатчика EV3 разъёмом вниз. Длинный красный блок поверните к экрану, короткий к батарее.',
      'Raste den Kopf in das mittlere Loch jeder oberen Batteriereihe ein. Führe sein Kabel hinten zu 4. Schiebe separat eine 3L-Achse durch das mittlere Kreuz des EV3-Kreisels, Buchse unten. Der lange rote Verbinder liegt zum Display hin, der kurze zum Akku.')
place(99380, white, 100, -40, -500, 'yXz')
place(4519, grey, 100, -40, -500, 'yXz')
place(42003, red, 100, -60, -480, 'yzx')
place(6536, red, 100, -20, -500, 'yzx')

stage(page(18, 19), [1, -.42, .74],
      'Fit three black pins to the red blocks and press them into the USB-side corner, its neighbour towards the wheels and the hole two pitches behind the corner. Arrows face out along the wheel axis. Route to 2. Hold the frame upright. For remote use retain IR 4 and keep the beacon separate. This pose cannot show balance.',
      'Sett tre svarte pinner i de røde blokkene og trykk dem inn på USB-siden i hjørnet, nabohullet mot hjulene og hullet to trinn bak hjørnet. Pilene vender ut langs hjulaksen. Koble til 2. Hold rammen oppreist. Behold IR på 4 ved fjernstyring og hold senderen separat. Stillingen viser ikke balanse.',
      'Вставьте три чёрных штифта в красные блоки и закрепите их со стороны USB в угол, соседнее отверстие к колёсам и отверстие на два шага позади угла. Стрелки смотрят наружу вдоль оси колёс. Кабель к 2. Поддерживайте раму. Для пульта сохраните ИК на 4 и держите маяк отдельно. Поза не доказывает равновесие.',
      'Stecke drei schwarze Stifte in die roten Verbinder und drücke sie auf der USB-Seite in die Ecke, das Nachbarloch zu den Rädern und das Loch zwei Schritte hinter der Ecke. Pfeile nach außen entlang der Radachse. Kabel zu 2. Stütze den Rahmen. Für die Fernsteuerung bleibt IR an 4, der Sender separat. Die Pose belegt kein Gleichgewicht.')
for y, z in ((-60, -480), (-60, -460), (-20, -480)):
    place(2780, black, 90, y, z)

notes[-1]['front'] = [.72,-.27,1]
(root / 'model.ldr').write_bytes(('\n'.join(rows) + '\n').encode())
(root / 'stages.json').write_bytes((json.dumps(notes, indent=2, ensure_ascii=False) + '\n').encode())
