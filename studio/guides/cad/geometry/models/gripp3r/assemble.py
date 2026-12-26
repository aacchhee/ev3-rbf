"""Generate this tracked 31313 variant and its standalone four-language guide."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent/'tracked-base'))
from tracked_variant import BAR as O, start_model, mount, stage, save
from home_steps import X, Y, Z, U, Vec as V, BLACK as K, WHITE as W, RED as R, GREY as G, YELLOW, turn


def build(angle=90):
    b = start_model(__file__, 'Tracked gripper', 23)
    b.variant = 'Tracked gripper|Beltegriper|Захват на гусеницах|Kettengreifer'
    b.summary = ('This 31313 variant replaces the original triangle tracks and gears with a TRACK3R base, one fixed jaw and one driven roller arm. The rear IR sensor uses input 4. Leave the touch sensor out.|'
                  'Denne 31313-varianten bruker et TRACK3R-understell, en fast klo og en drevet rullearm i stedet for trekantbelter og tannhjul. IR-sensoren bak bruker inngang 4. La trykksensoren ligge.|'
                  'В этой версии 31313 вместо треугольных гусениц и передачи используются шасси TRACK3R, неподвижная губка и рычаг с роликом от мотора. Задний ИК-датчик подключается ко входу 4. Датчик касания не нужен.|'
                  'Diese Variante aus 31313 verwendet ein TRACK3R-Fahrgestell, eine feste Backe und einen angetriebenen Rollenarm anstelle der Dreiecksketten und des Getriebes. Der hintere IR-Sensor liegt an Eingang 4. Der Tastsensor bleibt übrig.')
    b.test = [
        ('From the staged position shown, slide the tyre stack about 58 mm toward the robot until the upper tyre is at roller depth. Its centre sits about 3 mm toward the fixed jaw from the robot centreline.|'
         'Skyv dekkstabelen omtrent 58 mm mot roboten fra den viste startstillingen til det øverste dekket er på høyde med rullene i kjøreretningen. Sentrum av dekket ligger omtrent 3 mm mot den faste kjeven fra robotens midtlinje.|'
         'Из показанного исходного положения сдвиньте стопку примерно на 58 мм к роботу, до уровня роликов по продольной оси. Центр верхней шины смещён на 3 мм от оси робота к неподвижной губке.|'
         'Schiebe den Reifenstapel etwa 58 mm aus der gezeigten Ausgangslage zum Roboter, bis der obere Reifen auf Rollentiefe liegt. Seine Mitte liegt etwa 3 mm von der Mittelachse zur festen Backe.'),
        ('Starting with the moving arm horizontal, turn it down toward the stack. Nominal contact is about 57° from open. Stop at first contact. Reverse to release the upper tyre. Keep the stack on the table.|'
         'Start med den bevegelige armen vannrett og drei den ned mot stabelen. Beregnet kontakt er omtrent 57° fra åpen stilling. Stopp straks rullene berører dekket. Drei tilbake for å slippe det øverste dekket. La stabelen stå på bordet.|'
         'От горизонтального положения поверните рычаг вниз к стопке. Расчётный угол касания около 57°. Остановитесь при первом касании. Поверните обратно и отпустите верхнюю шину. Оставьте стопку на столе.|'
         'Drehe den waagerechten Arm nach unten zum Stapel. Der berechnete Kontakt liegt etwa 57° von der offenen Stellung entfernt. Halte beim ersten Kontakt an. Drehe zum Loslassen des oberen Reifens zurück. Lass den Stapel auf dem Tisch.'),
        ('Checked in CAD. The stock mission program uses different gearing. Grip force and belt tension have no physical test.|'
         'Kontrollert i CAD. Originalprogrammet bruker en annen utveksling. Gripekraft og beltestramming er ikke testet fysisk.|'
         'Проверено в CAD. Исходная программа рассчитана на другую передачу. Сила захвата и натяжение гусениц физически не проверялись.|'
         'In CAD geprüft. Das Originalprogramm setzt eine andere Übersetzung voraus. Greifkraft und Kettenspannung sind am Modell ungeprüft.'),
    ]
    mount(b)
    part, pin, beam, axle, wheel = b.part, b.pin, b.beam, b.axle, b.wheel
    first = len(b.pages)
    def next_step(words, eye=(-1,-.25,.34), start=first):
        stage(b, words, list(eye), start)
    b.chapter('Fixed and moving jaws|Fast og bevegelig klo|Неподвижная и подвижная губки|Feste und bewegliche Backe')
    next_step('Fit the short leg of the L across holes 7 to 9 of the bar. Pin both ends. Secure the straight 7L jaw in the second and fourth holes down.|'
              'Legg den korte delen av L-bjelken over hull 7 til 9 i tverrbjelken. Fest begge ender. Fest den rette 7L-kloen i andre og fjerde hull ovenfra.|'
              'Приложите короткую сторону уголка к отверстиям 7–9 поперечины. Закрепите края. Прямую губку 7L закрепите во втором и четвёртом отверстиях сверху.|'
              'Lege den kurzen L-Schenkel über die Löcher 7 bis 9 der Querstrebe. Sichere beide Enden. Befestige die gerade 7L-Backe am zweiten und vierten Loch von oben.')
    fixed = O-X+4*Z
    part(32526, K, fixed+4*Y, -Z, X)
    for i in (2, 4):
        pin(O-.5*X+i*Z, -X)
    beam(7, fixed-X+3*Y, Y)
    for i in (1, 3):
        pin(fixed-.5*X+i*Y, -X)
    next_step('Hold the other 7L arm horizontal. Lock the red crank behind it with the short red axle in hole 3. Push the 5L through hole 1, crank and bar into A. Fit the red bush.|'
              'Hold den andre 7L-armen vannrett. Lås den røde sveiven på baksiden med rød aksling i hull 3. Før 5L gjennom hull 1, sveiv og bjelke inn i A. Sett på rød bøssing.|'
              'Держите вторую балку 7L горизонтально. Закрепите сзади красный кривошип короткой осью в отверстии 3. Введите ось 5L через отверстие 1, кривошип и поперечину в A. Наденьте красную втулку.|'
              'Halte den zweiten 7L-Arm waagerecht. Sichere die rote Kurbel dahinter mit der kurzen Achse in Loch 3. Führe die 5L-Achse durch Loch 1, Kurbel und Strebe in A. Setze die rote Buchse auf.')
    down = turn(Y, -Z, angle)
    part(32184, R, O-X+down, X, down)
    beam(7, O-2*X+3*down, down)
    part(32062, R, O-1.5*X+2*down, X, down)
    part(32073, G, O-X, X, down)
    part(3713, R, O-3*X, down, X.cross(down))
    for i, end in enumerate([fixed-X+6*Y, O-2*X+6*down]):
        next_step((
            'Start the fixed roller with a yellow half bush behind the beam. Pass a 5L axle through the last hole. Fit the red bush, leave a half-pitch gap, then add yellow, rim with tyre, yellow.|'
            'Start med en gul halvbøssing bak den faste kloen. Før en 5L-aksling gjennom siste hull. Sett på rød bøssing, la det være et halvt hullrom, så gul, felg med dekk og gul.|'
            'Начните с жёлтой полувтулки за неподвижной губкой. Проденьте ось 5L через крайнее отверстие. Установите красную втулку, оставьте полшага, затем жёлтую, обод с шиной и жёлтую.|'
            'Beginne mit einer gelben Halbbuchse hinter der festen Backe. Führe die 5L-Achse durch das letzte Loch. Setze die rote Buchse auf, lasse eine halbe Einheit frei und montiere Gelb, Felge mit Reifen, Gelb.',
            'Repeat on the moving arm. Measure three holes from the beam centre to the tyre centre along each axle. Check both yellow end stops.|'
            'Gjenta på den bevegelige armen. Mål tre hullavstander fra midten av bjelken til midten av dekket på begge akslinger. Sjekk begge gule endestopp.|'
            'Повторите на подвижной губке. От центра балки до середины каждой шины должно быть три шага вдоль оси. Проверьте жёлтые ограничители.|'
            'Wiederhole dies am beweglichen Arm. Vom Balken bis zur Reifenmitte sind es auf beiden Achsen drei Lochabstände. Prüfe die gelben Endanschläge.'
        )[i], (-.72,-.3,.94 if i==0 else -.94))
        axle(5, end-1.5*X, -X)
        wheel('32123b', YELLOW, end+.75*X)
        wheel(3713, R, end-X)
        wheel('32123b', YELLOW, end-2.25*X)
        wheel(42610, G, end-3*X)
        wheel(50951, 256, end-3*X)
        wheel('32123b', YELLOW, end-3.75*X)
    next_step('Stack two large loose tyres flat in front. Wire the large motors to B and C. Centre the upper tyre between the rollers at the same depth as the small rims.|'
              'Legg to store løse dekk flatt oppå hverandre foran. Koble de store motorene til B og C. Sentrer det øverste dekket mellom rullene i høyde med de små felgene.|'
              'Положите две большие шины плашмя одну на другую перед роботом. Подключите большие моторы к B и C. Совместите середину верхней шины с поперечной линией роликов.|'
              'Lege zwei große Reifen flach aufeinander vor das Modell. Verbinde die großen Motoren mit B und C. Richte die Mitte des oberen Reifens auf die Linie zwischen den kleinen Felgen aus.',
              (-.84,-.7,.7),1)
    for i in (0, 1):
        wheel(44309, 256, V(-26, 2.75-1.35-i*2.7, .35), Y)
    b.details = {
        25: [('Align the two pins with the side holes in A.|Rett pinnene mot sidehullene i A.|Совместите штифты с боковыми отверстиями A.|Richte die Stifte an den seitlichen Löchern von A aus.',[149,200,201],[-1,-.46,.6])],
        26: [('Pin the L before covering the corner.|Fest L-bjelken før du dekker hjørnet.|Закрепите уголок до установки накладки.|Sichere den Winkel vor dem Abdecken.',list(range(202,206)),[-1,-.3,.54])],
        27: [('Both cross holes take an axle.|Begge krysshullene får en aksling.|В оба крестообразных отверстия входят оси.|Beide Kreuzlöcher nehmen eine Achse auf.',[209,211,212],[.65,-.56,1])],
        28: [('Rear half bush first.|Bakre halvbøssing først.|Сначала задняя полувтулка.|Zuerst die hintere Halbbuchse.',[206,214,215,216,217],[-.36,-.12,1])],
        29: [('The rim sits between two yellow stops.|Felgen sitter mellom to gule stopp.|По обе стороны обода стоят жёлтые ограничители.|Die Felge liegt zwischen zwei gelben Anschlägen.',list(range(221,228)),[-.3,-1,.32])],
    }

    return b


if __name__ == '__main__':
    save(build())
