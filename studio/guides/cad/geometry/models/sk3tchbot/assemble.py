"""Build the Twin Dial Console and its illustrated manual."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fieldguide import build


INTRO = (
    'Use EV3 Home 31313. Set aside two 25 cm, two 35 cm and one 50 cm cable. Supply six AA cells separately. Keep power off and the keypad towards you. One hole spacing is 8 mm.',
    'Bruk EV3 Home 31313. Legg klar to kabler på 25 cm, to på 35 cm og én på 50 cm. Du trenger også seks AA-batterier. La strømmen være av og tastene vende mot deg. Hullavstanden er 8 mm.',
    'Возьмите EV3 Home 31313. Отложите по два кабеля длиной 25 и 35 см и один на 50 см. Понадобятся также шесть батареек AA. Оставьте блок выключенным, кнопками к себе. Шаг отверстий 8 мм.',
    'Nimm EV3 Home 31313. Lege je zwei Kabel mit 25 und 35 cm sowie eins mit 50 cm bereit. Dazu brauchst du sechs AA-Batterien. Lass den EV3 aus und richte die Tasten zu dir. Der Lochabstand beträgt 8 mm.',
)
FINISH = (
    'With motor drive off, turn each dial through a full turn. Keep the cables clear. The drawing program reads white B on the right for horizontal movement and red C on the left for vertical movement. Check both directions.',
    'Med motordriften av dreier du hvert hjul én runde. Hold kablene unna. Tegneprogrammet leser hvitt hjul B til høyre for vannrett bevegelse og rødt hjul C til venstre for loddrett bevegelse. Sjekk begge retninger.',
    'Не включая привод, поверните каждую ручку на полный оборот. Провода не должны мешать. Программа рисования считывает угол белой ручки B справа для движения по горизонтали и красной C слева для движения по вертикали. Проверьте оба направления.',
    'Drehe bei ausgeschaltetem Antrieb jedes Rad einmal von Hand. Halte die Kabel fern. Das Zeichenprogramm liest rechts das weiße Rad B für waagerechte Bewegung und links das rote Rad C für senkrechte. Prüfe beide Richtungen.',
)

# Focus indices count from zero in the full placement list.
STEPS = [
    {  # 1
        "text": (
            'Face the keypad towards you. Insert a black pin in each of the two lowest holes on each side. Keep the four pin ends pointing out.',
            'Vend tastene mot deg. Sett en svart pinne i hvert av de to nederste hullene på hver side. Alle fire endene skal peke utover.',
            'Поставьте блок кнопками к себе. Вставьте по чёрному штифту в два самых нижних отверстия с каждой стороны. Все четыре конца направьте наружу.',
            'Richte die Tasten zu dir. Stecke je einen schwarzen Stift in die beiden untersten Löcher auf jeder Seite. Alle vier Enden zeigen nach außen.',
        ),
        "eye": [0.85, -0.44, 1],
        "detail_eye": [1, 0.36, 0.48],
        "focus": [0, 2, 4],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("95646", 15, 0, 0, 0, (-1, 0, 0, 0, 1, 0, 0, 0, -1)),
            ("2780", 0, -90, 40, -80, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
            ("2780", 0, 90, 40, -80, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
            ("2780", 0, -90, 40, 80, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
            ("2780", 0, 90, 40, 80, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
        ],
    },
    {  # 2
        "text": (
            'Slide both 5 × 11 frames onto the black pins. The long edges run along the brick. Keep the frames level.',
            'Skyv begge 5 × 11-rammene inn på de svarte pinnene. Langsidene skal følge klossen. Hold rammene vannrette.',
            'Наденьте обе рамки 5 × 11 на чёрные штифты длинными сторонами вдоль блока. Держите рамки горизонтально.',
            'Schiebe beide 5 × 11-Rahmen auf die schwarzen Stifte. Die Längsseiten verlaufen am EV3 entlang. Halte beide Rahmen waagerecht.',
        ),
        "eye": [-0.54, -1, 1],
        "detail_eye": [-1, 0.7, 0.38],
        "focus": [0, 1, 3, 5],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("64178", 71, -140, 40, 0, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
            ("64178", 71, 140, 40, 0, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
        ],
    },
    {  # 3
        "text": (
            'From below, insert three blue pins per frame, short ends first. Put two on the crossbar far from the keypad, one at each end. On the near crossbar use only the hole beside the EV3.',
            'Sett inn tre blå pinner per ramme nedenfra med kortenden først. Sett én i hver ende av tverrbjelken lengst fra tastene. På den nærmeste tverrbjelken bruker du bare hullet ved EV3.',
            'Вставьте снизу по три синих штифта в каждую рамку короткими концами вперёд. На дальней от кнопок поперечине поставьте по одному с каждого края. На ближней используйте только отверстие у блока EV3.',
            'Stecke von unten je drei blaue Stifte mit dem kurzen Ende ein. Nimm am Querholm fern der Tasten beide Endlöcher. Am nahen Querholm belegst du nur das Loch direkt neben dem EV3.',
        ),
        "eye": [0.32, 1.55, 1],
        "detail_eye": [0.62, 1, 0.37],
        "focus": [6, 8, 10, 12],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("6558", 1, -100, 60, -60, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
            ("6558", 1, 100, 60, -60, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
            ("6558", 1, -100, 60, 60, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
            ("6558", 1, 100, 60, 60, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
            ("6558", 1, -180, 60, -60, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
            ("6558", 1, 180, 60, -60, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
        ],
    },
    {  # 4
        "text": (
            'Fit red 11L beams underneath at the far end, using holes 1 and 5. Near the keypad use hole 1 of each black 7L beam. Count outwards from the brick.',
            'Fest røde 11L-bjelker under den bortre enden i hull 1 og 5. Ved tastene bruker du hull 1 i hver svarte 7L-bjelke. Tell fra klossen og utover.',
            'Снизу у дальнего края поставьте красные балки 11L на отверстия 1 и 5. У кнопок используйте отверстие 1 каждой чёрной балки 7L. Считайте от блока наружу.',
            'Setze hinten unten die roten 11L-Träger mit Loch 1 und 5 auf. Nutze bei den Tasten Loch 1 der schwarzen 7L-Träger. Zähle vom EV3 nach außen.',
        ),
        "eye": [0.48, 1.45, 1],
        "detail_eye": [-1, 0.72, 0.6],
        "focus": [5, 7, 9, 11, 13, 15],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("32525", 4, -200, 60, -60, (0, 0, 1, 0, 1, 0, -1, 0, 0)),
            ("32525", 4, 200, 60, -60, (0, 0, 1, 0, 1, 0, -1, 0, 0)),
            ("32524", 0, -160, 60, 60, (0, 0, 1, 0, 1, 0, -1, 0, 0)),
            ("32524", 0, 160, 60, 60, (0, 0, 1, 0, 1, 0, -1, 0, 0)),
        ],
    },
    {  # 5
        "text": (
            'Count 8 holes out from the EV3 along each red beam. Insert a blue pin from above, short end down. Leave 16 mm standing up for the two 3L beams in step 8.',
            'Tell åtte hull fra EV3 og utover på hver rød bjelke. Sett inn en blå pinne ovenfra med kortenden ned. La 16 mm stå opp til de to 3L-bjelkene i trinn 8.',
            'Отсчитайте от EV3 восьмое отверстие на каждой красной балке. Вставьте сверху синий штифт коротким концом вниз. Сверху оставьте 16 мм для двух балок 3L из шага 8.',
            'Zähle vom EV3 nach außen bis Loch 8 jedes roten Trägers. Stecke einen blauen Stift von oben mit dem kurzen Ende nach unten ein. Lass oben 16 mm für die zwei 3L-Träger aus Schritt 8 stehen.',
        ),
        "eye": [-0.35, -1.25, 1],
        "detail_eye": [-0.6, -0.72, 1],
        "focus": [5, 11, 13, 17],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("6558", 1, -240, 40, -60, (0, 1, 0, -1, 0, 0, 0, 0, 1)),
            ("6558", 1, 240, 40, -60, (0, 1, 0, -1, 0, 0, 0, 0, 1)),
        ],
    },
    {  # 6
        "text": (
            'From below, fit black pins at hole 10 of each red beam and hole 7 of each black beam.',
            'Sett svarte pinner nedenfra i hull 10 på de røde og hull 7 på de svarte bjelkene.',
            'Вставьте снизу чёрные штифты в отверстия 10 красных и 7 чёрных балок.',
            'Stecke schwarze Stifte von unten in Loch 10 der roten und Loch 7 der schwarzen Träger.',
        ),
        "eye": [0.46, 1.35, 1],
        "detail_eye": [0.45, 1, 0.44],
        "focus": [14, 16, 20, 22],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("2780", 0, -280, 70, -60, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
            ("2780", 0, 280, 70, -60, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
            ("2780", 0, -220, 70, 60, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
            ("2780", 0, 220, 70, 60, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
        ],
    },
    {  # 7
        "text": (
            'Press the matching beams underneath the first layer. Align red with red and black with black. Set the console on a flat table and check that all four feet sit evenly.',
            'Trykk tilsvarende bjelker på undersiden av det første laget. Legg rødt mot rødt og svart mot svart. Sett konsollen på bordet og sjekk at alle fire føttene står støtt.',
            'Прижмите второй слой балок снизу. Совместите красные балки с красными, чёрные с чёрными. Поставьте консоль на ровный стол. Все четыре опоры должны касаться стола.',
            'Drücke die passenden Träger von unten an die erste Lage. Lege Rot auf Rot und Schwarz auf Schwarz. Stelle die Konsole auf einen ebenen Tisch. Alle vier Füße sollen aufliegen.',
        ),
        "eye": [0.44, 1.45, 1],
        "detail_eye": [1, 0.58, 0.73],
        "focus": [8, 10, 12, 14, 16, 20, 22, 24, 26],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("32525", 4, -200, 80, -60, (0, 0, 1, 0, 1, 0, -1, 0, 0)),
            ("32525", 4, 200, 80, -60, (0, 0, 1, 0, 1, 0, -1, 0, 0)),
            ("32524", 0, -160, 80, 60, (0, 0, 1, 0, 1, 0, -1, 0, 0)),
            ("32524", 0, 160, 80, 60, (0, 0, 1, 0, 1, 0, -1, 0, 0)),
        ],
    },
    {  # 8
        "text": (
            'Stack two black 3L beams on each upright blue pin through their middle holes. Run them parallel to the brick.',
            'Tre to svarte 3L-bjelker på hver stående blå pinne gjennom midthullene. Legg dem langs klossen.',
            'Через средние отверстия наденьте на каждый вертикальный синий штифт по две чёрные балки 3L вдоль блока.',
            'Stecke je zwei schwarze 3L-Träger mit den Mittellöchern auf die senkrechten blauen Stifte. Richte sie parallel zum EV3 aus.',
        ),
        "eye": [-0.6, -1, 1],
        "detail_eye": [-1, -0.58, 0.47],
        "focus": [13, 17, 27, 29],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("32523", 0, -240, 40, -60, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
            ("32523", 0, 240, 40, -60, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
            ("32523", 0, -240, 20, -60, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
            ("32523", 0, 240, 20, -60, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
        ],
    },
    {  # 9
        "text": (
            'Push the long ends of four blue pins down through both layers at the ends of the stacks. Leave one hole spacing above.',
            'Trykk de lange endene på fire blå pinner ned gjennom de to lagene i ytterhullene. La 8 mm stikke opp.',
            'Вставьте четыре синих штифта длинными концами вниз через крайние отверстия обоих слоёв. Оставьте сверху 8 мм.',
            'Stecke die langen Enden von vier blauen Stiften durch die äußeren Löcher beider Schichten. Lass oben 8 mm frei.',
        ),
        "eye": [0.28, -1.3, 1],
        "detail_eye": [0.84, -0.52, 0.94],
        "focus": [14, 18, 28, 30, 32, 34],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("6558", 1, -240, 20, -80, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
            ("6558", 1, 240, 20, -80, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
            ("6558", 1, -240, 20, -40, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
            ("6558", 1, 240, 20, -40, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
        ],
    },
    {  # 10
        "text": (
            'On each outer rail push a blue pin long end down into the black foot. Add a black pin two holes farther from you. Leave one empty hole between them.',
            'På hver ytterkant setter du en blå pinne med langenden ned i den svarte foten. Sett en svart pinne to hull lenger fra deg. La ett hull stå åpent mellom dem.',
            'У внешнего края каждой рамки вставьте синий штифт длинным концом вниз в чёрную опору. Дальше от себя поставьте чёрный штифт, пропустив одно отверстие.',
            'Drücke an jedem Außenholm einen blauen Stift mit dem langen Ende nach unten in den schwarzen Fuß. Lass ein Loch frei und setze dahinter einen schwarzen Stift ein.',
        ),
        "eye": [-0.35, -1.45, 1],
        "detail_eye": [-1, -0.66, 0.53],
        "focus": [5, 15, 35, 37],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("6558", 1, -180, 40, 60, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
            ("6558", 1, 180, 40, 60, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
            ("2780", 0, -180, 30, 20, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
            ("2780", 0, 180, 30, 20, (0, -1, 0, 1, 0, 0, 0, 0, 1)),
        ],
    },
    {  # 11
        "text": (
            'Fit two short blue tips into the upper row on each side by the keypad. Skip one hole. Slide a black 3L beam over each pair, leaving the tips exposed.',
            'Sett to korte blå ender i øverste hullrad på hver side ved tastene. Hopp over ett hull. Skyv en svart 3L-bjelke inn på hvert par. La endene stikke ut.',
            'У кнопок вставьте с обеих сторон в верхний ряд по два синих штифта короткими концами, пропустив одно отверстие. Наденьте на каждую пару чёрную балку 3L. Концы оставьте свободными.',
            'Stecke neben den Tasten je zwei kurze blaue Enden mit einem freien Loch dazwischen in die obere Lochreihe. Schiebe je einen schwarzen 3L-Träger auf. Lass die Enden frei.',
        ),
        "eye": [0.44, -0.8, 1],
        "detail_eye": [1, -0.28, 0.4],
        "focus": [0, 40, 42, 44],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("6558", 1, -100, 0, 40, (-1, 0, 0, 0, 1, 0, 0, 0, -1)),
            ("6558", 1, 100, 0, 40, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
            ("6558", 1, -100, 0, 80, (-1, 0, 0, 0, 1, 0, 0, 0, -1)),
            ("6558", 1, 100, 0, 80, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
            ("32523", 0, -100, 0, 60, (0, 1, 0, -1, 0, 0, 0, 0, 1)),
            ("32523", 0, 100, 0, 60, (0, 1, 0, -1, 0, 0, 0, 0, 1)),
        ],
    },
    {  # 12
        "text": (
            'Face both sensors towards you. Mount Touch on your right and Colour on your left. Connect the 25 cm leads now. Follow the printed numbers, Touch to 1 and Colour to 3.',
            'Vend begge sensorene mot deg. Fest trykksensoren til høyre og fargesensoren til venstre. Koble til 25 cm-kablene nå. Følg tallene på klossen og koble trykksensoren til 1 og fargesensoren til 3.',
            'Направьте датчики к себе. Справа установите датчик касания, слева датчик цвета. Подключите кабели 25 см по номерам на блоке. Датчик касания подключите ко входу 1, датчик цвета к 3.',
            'Beide Sensoren zeigen zu dir. Setze rechts den Berührungssensor und links den Farbsensor ein. Schließe jetzt die 25-cm-Kabel nach den aufgedruckten Nummern an. Berührung an 1, Farbe an 3.',
        ),
        "eye": [-0.34, -0.84, 1],
        "detail_eye": [-0.75, -0.41, 1],
        "focus": [39, 41, 43, 45],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("95648", 15, -120, 0, 60, (-1, 0, 0, 0, 1, 0, 0, 0, -1)),
            ("95650", 15, 120, 0, 60, (-1, 0, 0, 0, 1, 0, 0, 0, -1)),
        ],
    },
    {  # 13
        "text": (
            'At the far end of the EV3’s left side, insert two black pins in the upper row. Fit holes 1 and 3 of the black 13L beam so its long end extends away from you.',
            'Sett to svarte pinner i øverste hullrad lengst fra deg på venstre side av EV3. Bruk hull 1 og 3 på den svarte 13L-bjelken. Den lange enden skal peke fra deg.',
            'Слева у дальнего края блока EV3 вставьте два чёрных штифта в верхний ряд. Наденьте чёрную балку 13L отверстиями 1 и 3, направив длинный конец от себя.',
            'Stecke auf der linken EV3-Seite hinten zwei schwarze Stifte in die obere Lochreihe. Befestige den schwarzen 13L-Träger an Loch 1 und 3. Das lange Ende zeigt von dir weg.',
        ),
        "eye": [0.46, -1.24, 1],
        "detail_eye": [1, -0.53, -0.4],
        "focus": [0, 47, 48, 49],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("2780", 0, 90, 0, -40, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
            ("2780", 0, 90, 0, -80, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
            ("41239", 0, 100, 0, -160, (0, 1, 0, -1, 0, 0, 0, 0, 1)),
        ],
    },
    {  # 14
        "text": (
            'On your left, attach the IR sensor inside the free end of the 13L beam at holes 11 and 13. Point the lens away from you. Connect the 50 cm cable to input 4.',
            'På venstre side fester du IR-sensoren på innsiden av 13L-bjelken i hull 11 og 13. Vend linsen fra deg. Koble kabelen på 50 cm til inngang 4.',
            'Слева прикрепите ИК-датчик к внутренней стороне балки 13L в отверстиях 11 и 13. Направьте линзу от себя. Подключите кабель 50 см ко входу 4.',
            'Befestige links den IR-Sensor innen am 13L-Träger in Loch 11 und 13. Die Linse zeigt von dir weg. Schließe das 50-cm-Kabel an Eingang 4 an.',
        ),
        "eye": [0.58, -1, -1],
        "detail_eye": [-1, -0.6, -0.26],
        "focus": [49, 50, 51],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("2780", 0, 90, 0, -240, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
            ("2780", 0, 90, 0, -280, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
            ("95654", 15, 80, 0, -260, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
        ],
    },
    {  # 15
        "text": (
            'Set each Large motor on four free pins, red hub up and socket towards you. Connect the right motor to B and the left to C. Route the 35 cm leads outside the wheels.',
            'Sett hver store motor på fire ledige pinner med rødt nav opp og kontakten mot deg. Koble høyre motor til B og venstre til C. Før 35 cm-kablene utenom hjulene.',
            'Установите каждый большой мотор на четыре свободных штифта. Красная ступица сверху, разъём к вам. Правый мотор подключите к B, левый к C. Проложите кабели 35 см снаружи, подальше от колёс.',
            'Setze jeden großen Motor auf vier freie Stifte. Rote Nabe nach oben, Buchse zu dir. Schließe den rechten Motor an B und den linken an C an. Führe die 35-cm-Kabel außen um die Räder.',
        ),
        "eye": [0.33, -1.1, 1],
        "detail_eye": [1, 0.66, 0.52],
        "focus": [6, 28, 30, 32, 34, 36, 38, 54],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("95658", 15, -180, 0, -120, (0, 1, 0, 1, 0, 0, 0, 0, -1)),
            ("95658", 15, 180, 0, -120, (0, -1, 0, -1, 0, 0, 0, 0, -1)),
        ],
    },
    {  # 16
        "text": (
            'Insert each 7L axle into the centre of a red hub. Leave 36 mm above the red face.',
            'Sett en 7L-aksel midt i hvert røde nav. La 36 mm stikke opp over navet.',
            'Вставьте оси 7L в центр красных ступиц. Оставьте над красной поверхностью 36 мм.',
            'Stecke eine 7L-Achse mittig in jede rote Nabe. Lass 36 mm über der roten Fläche frei.',
        ),
        "eye": [-0.24, -0.86, 1],
        "detail_eye": [-1, -0.45, 0.45],
        "focus": [53, 55],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("44294", 71, -180, -50, -120, (0, 1, 0, -1, 0, 0, 0, 0, 1)),
            ("44294", 71, 180, -50, -120, (0, 1, 0, -1, 0, 0, 0, 0, 1)),
        ],
    },
    {  # 17
        "text": (
            'Fit the tyres. Slide the wheels on with the raised cross holes facing up. Leave about 1 mm between each tyre and the motor.',
            'Sett på dekkene. Tre hjulene på med de utstikkende krysshullene opp. La det være ca. 1 mm mellom dekk og motor.',
            'Установите шины. Наденьте колёса выступающей ступицей с крестообразным отверстием вверх. Оставьте около 1 мм между шиной и мотором.',
            'Ziehe die Reifen auf. Schiebe die Räder mit der vorstehenden Kreuzaufnahme nach oben auf. Lass etwa 1 mm zwischen Reifen und Motor.',
        ),
        "eye": [0.27, -0.96, 1],
        "detail_eye": [1, -0.29, 0.51],
        "focus": [54, 56, 59, 60],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("56145", 0, -180, -60, -120, (1, 0, 0, 0, 0, 1, 0, -1, 0)),
            ("44309", 0, -180, -60, -120, (1, 0, 0, 0, 0, 1, 0, -1, 0)),
            ("56145", 0, 180, -60, -120, (1, 0, 0, 0, 0, 1, 0, -1, 0)),
            ("44309", 0, 180, -60, -120, (1, 0, 0, 0, 0, 1, 0, -1, 0)),
        ],
    },
    {  # 18
        "text": (
            'Slide a red bush down each axle until it touches the raised hub. Leave 8 mm of axle above the bush for the pointer.',
            'Tre en rød bøssing på hver aksel ned til det opphøyde navet. La 8 mm av akselen stikke opp over bøssingen til viseren.',
            'Наденьте на каждую ось красную втулку до выступающей ступицы. Оставьте над втулкой 8 мм оси для стрелки.',
            'Schiebe auf jede Achse eine rote Buchse bis an die vorstehende Nabe. Lass darüber 8 mm Achse für den Zeiger frei.',
        ),
        "eye": [-0.36, -0.97, 1],
        "detail_eye": [-1, -0.43, 0.56],
        "focus": [55, 57, 58, 61],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("3713", 4, -180, -90, -120, (1, 0, 0, 0, 0, 1, 0, -1, 0)),
            ("3713", 4, 180, -90, -120, (1, 0, 0, 0, 0, 1, 0, -1, 0)),
        ],
    },
    {  # 19
        "text": (
            'Fit the white pointer on your right above B and the red one on your left above C. Point both away from you and turn each wheel by hand.',
            'Fest den hvite viseren til høyre over B og den røde til venstre over C. Rett begge fra deg og drei hvert hjul for hånd.',
            'Справа над мотором B установите белую стрелку, слева над мотором C красную. Направьте обе от себя и поверните каждое колесо вручную.',
            'Stecke den weißen Zeiger rechts über B und den roten links über C auf. Richte beide von dir weg und drehe jedes Rad von Hand.',
        ),
        "eye": [0.17, -1.9, 1],
        "detail_eye": [0.3, -0.72, 1],
        "focus": [55, 56, 57, 58, 59, 60, 61, 62, 63, 64],
        "source": "[Assembly notes](SOURCES.md)",
        "parts": [
            ("41669", 15, -180, -110, -120, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
            ("41669", 4, 180, -110, -120, (1, 0, 0, 0, 1, 0, 0, 0, 1)),
        ],
    },
]

if __name__ == "__main__":
    build(__file__, "Twin Dial Console", "Laurens Valk",
          "https://robotsquare.com/books/ev3discovery/", STEPS,
          intro=INTRO, finish=FINISH,
          cover=[0.32, -1.6, 1],
          front=[0, -0.84, 1],
          back=[-0.37, -0.87, -1],
          underside=[0.28, 1.65, 0.74])
