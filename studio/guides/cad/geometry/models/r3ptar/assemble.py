"""Generate this tracked 31313 variant and its standalone four-language guide."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent/'tracked-base'))
from tracked_variant import BAR as O, start_model, mount, stage, save
from home_steps import X, Y, Z, U, Vec as V, BLACK as K, WHITE as W, RED as R, GREY as G, YELLOW, turn


def build(angle=0):
    b = start_model(__file__, 'Tracked cobra', 21)
    b.variant = 'Tracked cobra|Beltekobra|Кобра на гусеницах|Kettenkobra'
    b.summary = ('This 31313 variant uses the TRACK3R drive. Motor A swings a four-bar neck sideways. The IR head stays level. The wheeled tail and snapping jaw are omitted.|'
                  'Denne varianten av 31313 bruker TRACK3R-understellet. Motor A svinger en firleddet hals sidelengs. IR-hodet holder seg vannrett. Halen med hjul og den bevegelige kjeven er utelatt.|'
                  'Эта версия 31313 использует привод TRACK3R. Мотор A отклоняет четырёхзвенную шею в стороны. Голова с ИК-датчиком остаётся горизонтальной. Хвост на колёсах и подвижная челюсть исключены.|'
                  'Diese Variante aus 31313 fährt mit dem TRACK3R-Antrieb. Motor A schwenkt den Hals über ein Viergelenk seitwärts. Der IR-Kopf bleibt waagerecht. Der Schwanz mit Rädern und der bewegliche Kiefer entfallen.')
    b.test = [
        ('Start with both arms upright. Limit A to 18° either side of centre. Check the cable clears the grey block at both ends of travel. The original mission program uses a different linkage.|'
         'Start med begge armene loddrett. Begrens A til 18° på hver side av midten. Sjekk at kabelen går klar av den grå klossen i begge ytterstillinger. Originalprogrammet bruker en annen mekanisme.|'
         'Начинайте с вертикальных рычагов. Ограничьте ход A углом 18° в каждую сторону от центра. В крайних положениях кабель не должен задевать серый блок. В исходной программе используется другой механизм.|'
         'Beginne mit senkrechten Armen. Begrenze A auf 18° zu jeder Seite der Mitte. Prüfe in beiden Endlagen, ob das Kabel am grauen Block vorbeiläuft. Das Originalprogramm verwendet ein anderes Gestänge.'),
        ('Checked in CAD. Cable flex, torque and track tension need a physical test.|'
         'Kontrollert i CAD. Kabelbøy, dreiemoment og beltestramming må testes fysisk.|'
         'Проверено в CAD. Изгиб кабеля, момент мотора и натяжение гусениц требуют проверки на модели.|'
         'In CAD geprüft. Kabelbiegung, Drehmoment und Kettenspannung müssen am Modell geprüft werden.'),
    ]
    mount(b)
    part, pin, beam, axle, wheel = b.part, b.pin, b.beam, b.axle, b.wheel
    first = len(b.pages)
    def next_step(words, eye=(-1,-.25,.34), start=first):
        stage(b, words, list(eye), start)
    b.chapter('Cobra linkage|Koblingen til kobraen|Механизм кобры|Kobragestänge')
    up = turn(U, Z, angle)
    def hinge(p):
        axle(3,p,X)
        for s in (-1,1):
            wheel('32123b', YELLOW, p+s*1.25*X)
    next_step('Hold the driven 9L upright. Lock the red crank on its front with a red 2L axle through hole 3. Pass a grey 5L through hole 1, the crossbar and into motor A. Fit the red bush.|'
              'Hold den drevne 9L-bjelken loddrett. Lås sveiven foran med en rød 2L-aksling i hull 3. Før grå 5L gjennom hull 1, tverrbjelken og inn i motor A. Monter rød bøssing.|'
              'Держите ведущую балку 9L вертикально. Закрепите кривошип спереди красной осью 2L в отверстии 3. Проведите серую ось 5L через отверстие 1 и поперечину в мотор A. Наденьте красную втулку.|'
              'Halte den angetriebenen 9L-Balken senkrecht. Sichere die Kurbel vorn mit der roten 2L-Achse in Loch 3. Schiebe die graue 5L-Achse durch Loch 1 und die Querstrebe in Motor A. Setze die rote Buchse auf.')
    part(32184, R, O-2*X+up, X, up)
    beam(9, O-X+4*up, up)
    part(32062, R, O-1.5*X+2*up, X, up)
    part(32073, G, O-X, X, up)
    part(3713, R, O-3*X, up, X.cross(up))
    next_step('Count four holes from the motor shaft to the end of the crossbar. Fit the second upright on a 3L axle. Capture the joint with two yellow half bushes without squeezing the beams.|'
              'Tell fire hull fra motorakslingen til enden av tverrbjelken. Fest den andre stolpen på en 3L-aksling. Lås med to gule halvbøssinger uten å klemme bjelkene sammen.|'
              'Отсчитайте четыре шага от оси мотора до края поперечины. Установите вторую стойку на ось 3L. Закрепите двумя жёлтыми полувтулками, не сжимая балки.|'
              'Zähle von der Motorachse vier Lochabstände zum Ende der Querstrebe. Setze den zweiten Balken auf eine 3L-Achse. Sichere ihn mit zwei gelben Halbbuchsen, ohne die Balken einzuklemmen.')
    beam(9, O-X+4*Z+4*up, up)
    hinge(O-.5*X+4*Z)
    H = O-2*X+8*up
    next_step('Bridge the top holes with a black 5L on the front. Use a 3L axle and two yellow half bushes at each end. Both uprights must remain parallel.|'
              'Fest en svart 5L på forsiden over de øverste hullene. Bruk en 3L-aksling og to gule halvbøssinger i hver ende. Stolpene skal være parallelle.|'
              'Соедините верхние отверстия спереди чёрной балкой 5L. Поставьте ось 3L и две жёлтые полувтулки на каждом конце. Стойки должны оставаться параллельными.|'
              'Verbinde die obersten Löcher vorn mit einem schwarzen 5L-Balken. Verwende an beiden Enden je eine 3L-Achse und zwei gelbe Halbbuchsen. Die Arme bleiben parallel.')
    beam(5, H+2*Z, Z)
    for i in (0,4):
        hinge(H+.5*X+i*Z)
    b.chapter('Head and fangs|Hode og hoggtenner|Голова и клыки|Kopf und Fangzähne')
    next_step('Pin the small L to holes 2 and 3 on the top bar, starting at the driven end. Fit the grey block with a black pin below and a blue axle pin in the top cross hole.|'
              'Fest den lille L-bjelken i hull 2 og 3 fra den drevne siden på toppbjelken. Fest den grå klossen med svart pinne nederst og blå akselpinne i krysshullet øverst.|'
              'Закрепите малый уголок в отверстиях 2 и 3 верхней балки от ведущего конца. Поставьте серый блок на чёрный штифт снизу и синий штифт с осью в верхнее крестовое отверстие.|'
              'Befestige den kleinen Winkel an Loch 2 und 3 vom angetriebenen Ende der oberen Strebe. Sichere den grauen Block unten mit einem schwarzen Stift und oben mit einem blauen Achsstift im Kreuzloch.',
              (-.8,-.42,.92),26)
    part(32140, K, H-X+3*U+Z, Z, X)
    for i in (1,2):
        pin(H-.5*X+i*Z, -X)
    C = H-2*X+2*U+Z
    part(48989, G, C)
    for s in (-1,1):
        pin(C+.5*X+s*Y, X if s == -1 else -X, 43093 if s == -1 else 2780)
    next_step('Point the dark sensor windows forward. Slide a 3 × 5 L on each side of the grey four-pin block. Put the blue 3L pins through the first and third sensor holes.|'
              'Vend de mørke sensorvinduene fremover. Fest en 3 × 5 L-bjelke på hver side av den grå klossen med fire tapper. Sett blå 3L-pinner i første og tredje sensorhull.|'
              'Поверните тёмные окна датчика вперёд. Поставьте уголки 3 × 5 с двух сторон серого блока с четырьмя штифтами. Вставьте синие штифты 3L в первое и третье отверстия датчика.|'
              'Richte die dunklen Sensorfenster nach vorn. Setze je einen 3 × 5-Winkel auf beide Seiten des grauen Vierfachverbinders. Schiebe die blauen 3L-Stifte durch das erste und dritte Sensorloch.',
              (-.38,-.52,1),26)
    ir = C-3*X+U
    part(95654, W, ir, -Z, Y)
    for s in (-1,1):
        part(32526, K, ir-X+s*Z, Y, Z)
    for i in (-1,1):
        pin(ir+i*X, Z, 6558)
    next_step('Centre the 5L axle in the middle sensor hole. Press both white teeth onto it pointing down. Connect the tracks to B and D and leave slack in the 50 cm lead to input 4.|'
              'Sentrer en 5L-aksling i det midterste sensorhullet. Fest de hvite tennene med spissene ned. Koble beltene til B og D og la 50 cm-ledningen til inngang 4 ha slakk.|'
              'Отцентрируйте ось 5L в среднем отверстии датчика. Наденьте белые клыки остриём вниз. Подключите гусеницы к B и D. Оставьте запас длины кабеля 50 см к входу 4.|'
              'Zentriere die 5L-Achse im mittleren Sensorloch. Setze die weißen Zähne mit den Spitzen nach unten auf. Verbinde die Ketten mit B und D. Führe das 50-cm-Kabel locker zu Eingang 4.',
              (-.7,.6,1),26)
    axle(5,ir,Z)
    for s in (-1,1):
        beam(41669, ir+2*s*Z, U, Z, W)
    b.details = {
        23: [('Pin positions before the bar.|Pinner før tverrbjelken.|Штифты до установки поперечины.|Stifte vor der Querstrebe.',[149,188,189],[-1,-.46,.6])],
        24: [('Both crank holes are keyed.|Begge hullene i sveiven er krysshull.|Оба отверстия кривошипа крестообразные.|Beide Kurbelbohrungen sind Kreuzlöcher.',[191,193,194],[.59,-.54,1])],
        25: [('Fit one yellow stop on each side.|Sett en gul stopper på hver side.|Поставьте жёлтые ограничители с двух сторон.|Bringe auf beiden Seiten einen gelben Anschlag an.',[190,196,197,198,199],[.5,-.12,1])],
        27: [('Push the axle end into the L. Keep both round ends facing forward.|Sett akselenden inn i L-bjelken. Begge runde endene skal vende fremover.|Вставьте конец с осью в уголок. Оба круглых конца направлены вперёд.|Drücke das Achsende in den Winkel. Beide runden Enden zeigen nach vorn.',[207,211,212],[-.55,-.28,1])],
        28: [('Leave the central hole for the teeth.|La midthullet stå åpent til tennene.|Оставьте среднее отверстие для клыков.|Das mittlere Loch bleibt für die Zähne frei.',[210,213,214,216,217],[.55,.5,-1])],
        29: [('The cable leaves above the bracket.|Ledningen går ut over festet.|Кабель выходит над креплением.|Das Kabel verläuft über der Halterung.',list(range(207,221)),[.91,-.43,.48])],
    }

    return b


if __name__ == '__main__':
    save(build())
