"""Build the EV3RSTORM tracked variant and its offline 31313 manual."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / 'tracked-base'))
from tracked_variant import BAR, mount, save, stage, start_model
from home_steps import Vec, X, Y, Z, BLACK, RED, TAN, WHITE, turn
from tracked_manual import base_details

SHOULDER = BAR - 2*X - 2*Y
WRIST = BAR - 2*X
NEUTRAL_ARM = Vec(0, .6, .8)


def build(wrist_angle=0, shoulder_angles=(0, 0)):
    b = start_model(__file__, 'Tracked torso', 21)
    b.details = base_details(21)
    b.variant = 'Tracked torso|Beltegående torso|Корпус на гусеницах|Oberkörper mit Kettenantrieb'
    b.summary = (
        'Build a tracked EV3RSTORM with an infrared head, two poseable shoulders and a motor-driven wrist crank.|'
        'Bygg en beltegående EV3RSTORM med infrarødt hode, to justerbare skuldre og en motordrevet håndsveiv.|'
        'Соберите EV3RSTORM на гусеницах с ИК-головой, двумя подвижными плечами и кривошипом с приводом от мотора.|'
        'Baue einen EV3RSTORM mit Kettenantrieb, Infrarotkopf, zwei verstellbaren Schultern und motorgetriebener Handkurbel.'
    )
    b.test = [
        (
            'The four AA-housing mounts hold the EV3 brick. Connect the two drive motors to B and C, the medium motor to A and the infrared sensor to port 4.|'
            'De fire festene under batterihuset holder EV3-klossen. Koble drivmotorene til B og C, den mellomstore motoren til A og den infrarøde sensoren til port 4.|'
            'Блок EV3 держится на четырёх креплениях корпуса батарей. Подключите моторы гусениц к B и C, средний мотор к A, ИК-датчик к порту 4.|'
            'Die vier Befestigungen am Batteriegehäuse halten den EV3-Stein. Schließe die Antriebsmotoren an B und C, den mittleren Motor an A und den Infrarotsensor an Anschluss 4 an.'
        ),
        (
            'The neutral crank points down. Start with a slow 20° swing of A to either side. Keep the leads clear of the crank and tracks. Adjust the two arms by hand.|'
            'Sveiven peker ned i midtstillingen. Prøv først å kjøre A sakte 20° til hver side. Hold ledningene unna sveiven og beltene. Juster armene for hånd.|'
            'В среднем положении кривошип направлен вниз. Сначала медленно поверните мотор A на 20° в каждую сторону. Провода должны проходить вдали от кривошипа и гусениц. Плечи регулируются вручную.|'
            'In der Mittelstellung zeigt die Kurbel nach unten. Bewege Motor A zunächst langsam um 20° zu jeder Seite. Halte die Kabel von Kurbel und Ketten fern. Stelle die Arme von Hand ein.'
        ),
        (
            'The original EV3RSTORM program uses the original linkage. This chassis and wrist have been checked in CAD. Cable flex, motor torque and track tension need a physical build.|'
            'Originalprogrammet for EV3RSTORM bruker det opprinnelige leddsystemet. Understellet og sveiven er kontrollert i CAD. Kabelbøy, motormoment og beltestramming må sjekkes på en fysisk modell.|'
            'Штатная программа EV3RSTORM рассчитана на исходный механизм. Шасси и кривошип проверены в CAD. Изгиб проводов, момент мотора и натяжение гусениц проверяйте на собранной модели.|'
            'Das Originalprogramm für EV3RSTORM nutzt das ursprüngliche Gestänge. Fahrgestell und Kurbel wurden im CAD geprüft. Kabelbiegung, Motordrehmoment und Kettenspannung brauchen einen aufgebauten Roboter.'
        ),
    ]
    mount(b)
    b.chapter('Shoulders and head|Skuldre og hode|Плечи и голова|Schultern und Kopf')
    first = len(b.pages)

    def step(words, eye=(-1, -.44, .65)):
        stage(b, words, list(eye), first)

    step(
        'Pin the short foot of each black T-beam to the front of the 9L beam. Put two pins at each end of the 9L, leaving its middle hole clear.|'
        'Fest den korte foten på hver svarte T-bjelke foran på 9L-bjelken. Bruk to pinner i hver ende, og la midthullet stå åpent.|'
        'Прикрепите короткую ножку каждой чёрной Т-балки к передней стороне балки 9L. Поставьте по два штифта с каждого края, оставив среднее отверстие свободным.|'
        'Befestige den kurzen Fuß jedes schwarzen T-Balkens vorn am 9L-Balken. Setze zwei Stifte an jedes Ende und lasse die mittlere Bohrung frei.'
    )
    for side in (-1, 1):
        b.part(60484, BLACK, SHOULDER+X+side*3*Z, Z, X)
    for offset in (-4, -2, 2, 4):
        b.part(2780, BLACK, BAR-.5*X+offset*Z, X, Y)

    step(
        'Place the black 7L crossbar across the high tips of the uprights. Feed the long ends of the blue pins from the front through the crossbar and then the uprights. The short ends project forward for the arms.|'
        'Legg den svarte 7L-bjelken over toppen av stolpene. Før de lange endene på de blå pinnene inn forfra gjennom tverrbjelken og inn i stolpene. De korte endene stikker ut foran til armene.|'
        'Положите чёрную поперечину 7L на верхние концы стоек. Вставьте длинные концы синих штифтов спереди через поперечину в стойки. Короткие концы останутся спереди для рычагов.|'
        'Setze den schwarzen 7L-Querbalken auf die Spitzen der Stützen. Führe die langen Enden der blauen Stifte von vorn durch den Querbalken und in die Stützen. Die kurzen Enden stehen vorn für die Arme heraus.'
    )
    b.part(32524, BLACK, SHOULDER, -Y, X)
    for side in (-1, 1):
        b.part(6558, 1, SHOULDER+side*3*Z, X, Y)

    step(
        'Press the end hole of each 5L arm onto its blue pin. Set the arms symmetrically, angled down and away from the centre.|'
        'Trykk endehullet på hver 5L-arm inn på den blå pinnen. Still armene symmetrisk, nedover og utover.|'
        'Наденьте крайнее отверстие каждого рычага 5L на синий штифт. Направьте оба рычага симметрично вниз и наружу.|'
        'Drücke das Endloch jedes 5L-Arms auf seinen blauen Stift. Richte beide Arme symmetrisch nach unten und außen aus.'
    )
    for side, angle in zip((-1, 1), shoulder_angles, strict=True):
        neutral = Vec(0, NEUTRAL_ARM.y, side*NEUTRAL_ARM.z)
        direction = turn(neutral, X.cross(neutral), angle*side)
        pivot = SHOULDER-X+side*3*Z
        b.part(32316, BLACK, pivot+2*direction, X.cross(direction), X)

    step(
        'Pin the red angle connectors at holes 3 and 5 of the crossbar through their lower round holes. Set the IR sensor between the connectors with the lenses forward. Feed a grey 5L axle sideways through both upper cross holes and the sensor’s middle cross hole. Fit a red bush at each end.|'
        'Fest de røde vinkelkoblingene i hull 3 og 5 på tverrbjelken gjennom de nedre runde hullene. Sett den infrarøde sensoren mellom koblingene med linsene fremover. Før en grå 5L-aksling på tvers gjennom de to øvre krysshullene og sensorens midtre krysshull. Sett på en rød bøssing i hver ende.|'
        'Закрепите красные угловые соединители в отверстиях 3 и 5 поперечины через нижние круглые отверстия. Поставьте ИК-датчик между соединителями линзами вперёд. Проденьте серую ось 5L сбоку через верхние крестовые отверстия и среднее крестовое отверстие датчика. Установите по красной втулке на каждый конец.|'
        'Stecke die roten Winkelverbinder durch ihre unteren Rundlöcher an die Löcher 3 und 5 des Querbalkens. Setze den Infrarotsensor mit den Linsen nach vorn zwischen die Verbinder. Führe eine graue 5L-Achse seitlich durch beide oberen Kreuzlöcher und das mittlere Kreuzloch des Sensors. Sichere jedes Ende mit einer roten Buchse.'
    )
    for side in (-1, 1):
        b.part(2780, BLACK, SHOULDER-.5*X+side*Z, X, Y)
    head = SHOULDER-X-Y
    for side in (-1, 1):
        b.part(6536, RED, head+side*Z, -Z, Y)
    b.part(95654, WHITE, head, -Z, Y)
    b.part(32073, 71, head, -Z, Y)
    for side in (-1, 1):
        b.part(3713, RED, head+side*2*Z)

    b.chapter('Wrist crank|Sveiv|Кривошип|Handkurbel')
    step(
        'Feed the longer keyed end of the tan stop axle through the central guide into motor A. Seat the upper cross hole of the red crank on the short exposed end. Insert the ball pin sideways in the middle round hole.|'
        'Før den lange kryssenden på den beige stoppakslingen gjennom det midterste hullet og inn i motor A. Trykk det øvre krysshullet i den røde sveiven på den korte enden som stikker ut. Sett kulepinnen inn fra siden i det midterste runde hullet.|'
        'Вставьте длинный крестовой конец бежевой оси с упором через среднее отверстие в мотор A. Наденьте верхнее крестовое отверстие красного кривошипа на короткий выступающий конец. Вставьте шаровой штифт сбоку в среднее круглое отверстие.|'
        'Schiebe das lange Kreuzende der beigen Stoppachse durch das mittlere Führungsloch in Motor A. Setze das obere Kreuzloch der roten Kurbel auf das kurze freie Ende. Stecke den Kugelstift seitlich in das mittlere Rundloch.'
    )
    direction = turn(Y, Z, wrist_angle)
    side = X.cross(direction)
    b.part(99008, TAN, BAR-.5*X, -X, direction)
    b.part(32184, RED, WRIST+direction, X, direction)
    b.part(6628, BLACK, WRIST+direction+.5*side, -side, direction)
    b.details[22] = [(
        'Seat each black lock across both exposed pins.|Fest hver svarte lås over begge de frie pinnene.|Наденьте каждый чёрный фиксатор на оба открытых штифта.|Setze jeden schwarzen Riegel auf beide freien Stifte.',
        [153, 154, 155, 156, 161, 162, 186, 187], [-.45, -.95, .65],
    )]
    b.details[23] = [(
        'The two black pins flank the open centre hole.|De to svarte pinnene sitter på hver side av det åpne midthullet.|Два чёрных штифта стоят по краям от свободного среднего отверстия.|Die beiden schwarzen Stifte sitzen neben dem offenen Mittelloch.',
        [188, 189, 190], [.85, -.44, .65],
    )]
    b.details[25] = [(
        'The long pins span the tip and crossbar, leaving one section for each arm.|De lange pinnene går gjennom både toppen og tverrbjelken, med én del fri til hver arm.|Длинные штифты проходят через стойку и поперечину. Один участок остаётся для рычага.|Die langen Stifte gehen durch Spitze und Querbalken. Ein Abschnitt bleibt für jeden Arm frei.',
        [190, 191, 192, 197, 198, 199], [-.56, -.66, .8],
    )]
    b.details[27] = [(
        'Pin the red blocks first. Their upper cross holes face sideways.|Fest de røde klossene først. De øvre krysshullene vender sidelengs.|Сначала установите красные блоки. Их верхние крестовые отверстия направлены в стороны.|Stecke zuerst die roten Blöcke ein. Ihre oberen Kreuzlöcher zeigen zur Seite.',
        [197, 198, 199, 202, 203, 204, 205], [-.7, -.35, .85],
    ), (
        'The grey axle links the red blocks and the middle cross hole under the sensor.|Den grå akslingen går gjennom de røde klossene og det midterste krysshullet under sensoren.|Серая ось соединяет красные блоки со средним крестовым отверстием под датчиком.|Die graue Achse verbindet die roten Blöcke mit dem mittleren Kreuzloch unter dem Sensor.',
        [204, 205, 207, 208, 209], [-.7, -.45, .85],
    )]
    b.details[28] = [(
        'The axle enters the motor through the middle hole of the guide.|Akslingen går inn i motoren gjennom styrebjelkens midthull.|Ось проходит в мотор через среднее отверстие направляющей.|Die Achse führt durch das Mittelloch des Führungsbalkens zum Motor.',
        [190, 210, 211, 212], [-.8, -.4, .9],
    )]
    return b


if __name__ == '__main__':
    save(build())
