"""BANNER PRINT3R. Independent static representation of the 31313 PLOTT3R."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembly import *

STEPS = []
rows = []
sides = (-1, 1)
beam = {2: 60483, 3: 32523, 5: 32316, 7: 32524, 9: 40490, 11: 32525, 13: 41239, 15: 32278}
tan = 19

checks = {
    5: ("Bush depth is estimated. Look along the shafts. Both pairs of tyres should line up without touching the side rails.",
        "Bøssingdybden er anslått. Se langs akslene. Begge dekkparene skal stå på linje uten å berøre sidebjelkene.",
        "Глубина втулок приблизительна. Посмотрите вдоль осей. Обе пары шин должны стоять ровно и не задевать боковые балки.",
        "Die Buchsentiefe ist geschätzt. Peile entlang der Achsen. Beide Reifenpaare sollen fluchten und die Seitenträger freilassen."),
    8: ("Turn the middle gear gently. Both rollers should advance in the same direction. Check the inferred gear spacing if either roller binds.",
        "Drei midtre tannhjul forsiktig. Begge rullene skal gå samme vei. Kontroller den anslåtte avstanden mellom hjulene hvis en rull går tregt.",
        "Слегка поверните среднюю шестерню. Оба валика должны крутиться в одну сторону. При заедании проверьте расчётное расстояние между шестернями.",
        "Drehe das mittlere Rad vorsichtig. Beide Walzen sollen gleichsinnig laufen. Prüfe den geschätzten Zahnradabstand, falls eine Walze klemmt."),
    18: ("The lower pin positions are inferred. Check that the links clear the tyres. Gather six ball pins for the full build, including two for the carriage mechanism.",
         "Plasseringen av de nedre pinnene er anslått. Sjekk at stagene går fri av dekkene. Finn fram seks kulepinner i alt, to av dem til vognmekanismen.",
         "Положение нижних штифтов примерное. Убедитесь, что тяги не касаются шин. Для всей сборки нужно шесть шаровых штифтов, включая два для механизма каретки.",
         "Die Lage der unteren Stifte ist geschätzt. Prüfe den Abstand der Stangen zu den Reifen. Lege insgesamt sechs Kugelstifte bereit, davon zwei für den Schlittenmechanismus."),
    32: ("The outer gear depth is estimated. Align the teeth across their full width and keep the shaft clear of the leg.",
         "Dybden på det ytre hjulet er anslått. Rett inn tennene over hele bredden og pass på at akselen går fri av benet.",
         "Посадка наружной шестерни примерная. Совместите зубья по всей ширине и проверьте зазор между валом и ногой.",
         "Die Tiefe des äußeren Rads ist geschätzt. Richte die Zähne über die ganze Breite aus und halte die Welle vom Bein frei."),
    39: ("The crank angle is inferred. Before attaching the link, check that the crank can turn clear of the motor housing.",
         "Vinkelen på sveiven er anslått. Før du fester staget, sjekk at sveiven kan rotere uten å berøre motorhuset.",
         "Угол кривошипа примерный. Перед креплением тяги проверьте, что кривошип вращается, не касаясь корпуса мотора.",
         "Die Kurbelstellung ist geschätzt. Prüfe vor dem Anbringen der Stange, ob die Kurbel am Motorgehäuse vorbeiläuft."),
    46: ("The pivot spacing is estimated. Move both arms together and check that the guide stays square to the paper path.",
         "Avstanden mellom leddene er anslått. Beveg armene sammen og se at føringen står vinkelrett på papirbanen.",
         "Расстояние между шарнирами приблизительное. Переместите оба рычага вместе. Направляющая должна оставаться поперёк пути бумаги.",
         "Der Gelenkabstand ist geschätzt. Bewege beide Arme zusammen und prüfe, ob die Führung quer zur Papierrichtung bleibt."),
    50: ("The pen height is adjustable. With power off, pass a sheet over both rollers. Set the tip just against the paper. Check that the clamp clears the rails at both ends of travel.",
         "Pennens høyde kan justeres. Slå av strømmen og før et ark over begge rullene. La spissen så vidt berøre papiret. Sjekk at klemmen går fri av skinnene i begge ender.",
         "Высота маркера регулируется. При отключённом питании проведите лист поверх обоих валиков. Наконечник должен едва касаться бумаги. Проверьте зазоры зажима у обоих концов направляющих.",
         "Die Stifthöhe ist einstellbar. Schiebe bei ausgeschaltetem Gerät Papier über beide Walzen. Die Spitze soll es gerade berühren. Prüfe an beiden Enden des Wegs den Abstand der Klemme zu den Schienen."),
}


def stage(start, stop, en, nb, ru, de, eye=None):
    words = [en, nb, ru, de]
    if start in checks:
        words = [a + " " + b for a, b in zip(words, checks[start])]
    STEPS.append((start, stop, words, rows.copy(), eye or EYE))
    rows.clear()


def put(pid, col, x, y, z, code='xyz'):
    # The drawings measure X toward the geared edge. Reverse that convention
    # for LDraw and reverse one symmetry axis on each part to retain handedness.
    mirror = 1 if pid in (2780, 6558, 3673, 43093, 32054, 32009, 32271, 32140,
                           60484, 55013, 6587, 87083, 6628) else 0
    m = basis(code) if isinstance(code, str) else code
    turn = tuple(-v if ((j < 3) != (j%3 == mirror)) else v for j, v in enumerate(m))
    part(rows, pid, col, -x, y, z, turn)


def pin(x, y, z, direction='xyz', pid=2780):
    put(pid, {2780:black, 6558:blue, 43093:blue, 32054:red,
              32556:tan, 3673:grey}[pid], x, y, z, direction)


def bar(length, x, y, z, code='Yxz', color=black):
    put(beam[length], color, x, y, z, code)


def across(side):
    return 'xyz' if side > 0 else 'XyZ'


def hub(side):
    return 'Zyx' if side > 0 else 'zyX'

SHA256 = "ff1936bbcb4c94532aa5067af1a5b2105202afba92131eb5abe5ac9dafc47177"
EYE = [-0.75, -0.65, 1.25]
drive = [-1.3, -0.7, 0.65]
back = [0.8, -0.6, -1.25]
above = [0.05, -1, 0.2]
bottom = [0.8, 1.5, -0.3]


# X is the pen traverse, Z the paper feed.
def bearing(x):
    bar(15, x, 20, 0, 'xyz')
    for z in (-60, 0, 60):
        put(32184, red, x, 0, z, 'yzx')
        for d in (-20, 20):
            pin(x, 10, z+d, 'Yxz', 43093)
    for z in (-140, 140):
        pin(x, 30, z, 'yxZ')


def roller(z):
    put(44294, grey, 60, 0, z)
    put(32073, grey, -60, 0, z)
    put(59443, red, -10, 0, z, 'Zyx')
    for x in (-60, 20, 60):
        put(3713, red, x, 0, z, 'Zyx')
    for s in sides:
        put(56145, black, 30*s, 0, z, hub(s))
        put(44309, black, 30*s, 0, z, hub(s))


bearing(80)
put(87083, dark, 90, 0, 0)
put(32270, black, 100, 0, 0, 'Zyx')
stage(2, 2,
      "Set three red bearings on the 15-hole rail, centres three holes apart. Pass the stop axle through the small gear and middle bearing.",
      "Sett tre røde lager på 15-hullsskinnen med tre hulls avstand. Før stoppakselen gjennom det lille tannhjulet og midtlageret.",
      "Установите три красные опоры через три шага на балке с 15 отверстиями. Проденьте ось с упором через малую шестерню и среднюю опору.",
      "Setze drei rote Lager im Abstand von drei Löchern auf die 15er-Schiene. Schiebe die Anschlagachse durch das kleine Zahnrad und das mittlere Lager.", drive)
roller(60)
stage(3, 4,
      "Join a 7L and a 5L axle. Push two tyres onto their rims. Secure the wheels with red bushes and seat the long end in the first outer bearing.",
      "Skjøt en 7L- og en 5L-aksel. Sett dekk på to felger. Fest hjulene med røde bøssinger og legg den lange enden i det første ytterlageret.",
      "Соедините оси 7L и 5L. Наденьте две шины на обода, закрепите колёса красными втулками и вставьте длинный конец в первую крайнюю опору.",
      "Verbinde eine 7L- und eine 5L-Achse. Ziehe zwei Reifen auf die Felgen, sichere die Räder mit roten Buchsen und stecke das lange Ende ins erste Außenlager.")
bearing(-80)
roller(-60)
stage(5, 7,
      "Build the other rail without a gear. Fit the second twin roller in the far bearings. Leave the three drive ends on the same side.",
      "Bygg den andre skinnen uten tannhjul. Monter det andre rulleparet i de siste lagrene. La de tre drivendene stikke ut på samme side.",
      "Соберите вторую балку без шестерни. Установите вторую пару роликов в оставшиеся опоры. Все три приводных конца должны выходить с одной стороны.",
      "Baue die zweite Schiene ohne Zahnrad. Setze die zweite Doppelwalze in die freien Lager. Alle drei Antriebsenden müssen auf derselben Seite liegen.", above)
for s in sides:
    put(64178, grey, 0, 0, 140*s, 'yzx')
    put(32498, black, 100, 0, 60*s, 'Zyx')
bar(5, 140, 20, -140, 'zyX')
pin(100, 30, -140, 'yxZ')
pin(160, 40, -140, 'Yxz', 32054)
bar(13, 120, 0, -60)
for z in (-140, -180):
    pin(140, 0, z, 'XyZ', 32054)
stage(8, 10,
      "Stand a long frame across each end. Mesh both 36-tooth gears with the centre pinion, then close the three axle ends with a 13-hole rail and add the short rear bracket.",
      "Sett en lang ramme på tvers i hver ende. La begge 36-tannshjulene gripe i midten. Lukk de tre akselendene med en 13-hullsskinne og fest den korte støtten bak.",
      "Установите по длинной раме с обоих торцов. Введите обе шестерни на 36 зубьев в зацепление с центральной. Соедините концы осей балкой на 13 отверстий и установите заднюю опору.",
      "Stelle an jedes Ende einen langen Querrahmen. Bringe beide 36er-Räder mit dem Mittelritzel in Eingriff. Verbinde die drei Achsenden mit einer 13er-Schiene und füge die kurze Stütze hinten an.", drive)
bar(5, 60, 60, 140, 'zyX')
bar(9, 120, 80, 140, 'zyX')
for x in (40, 100):
    pin(x, 60, 140, 'yxZ', 6558)
pin(160, 80, 140, 'Yxz', 32054)
for s in sides:
    bar(5, 60*s, -40, 160, 'yzx')
    for x in (20, 60):
        pin(x*s, -40, 150, 'zyX')
stage(11, 13,
      "Add the stepped front support under the frame. Mount two short beams along the upper edge. Keep the gap in the centre.",
      "Fest den trinnformede støtten under fremre ramme. Sett to korte bjelker langs overkanten med åpning i midten.",
      "Под передней рамой установите ступенчатую опору. Закрепите вдоль верхнего края две короткие балки с зазором в центре.",
      "Montiere die abgestufte Stütze unter dem vorderen Rahmen. Setze oben zwei kurze Träger mit einer Lücke in der Mitte an.", drive)
for z in (160, -160):
    for s in sides:
        pin(20*s, 40, z*15/16, 'zyX' if z>0 else 'Zyx', 43093)
        pin(60*s, 40, z*15/16, 'zyX')
        leg = (-.8*s, 0, -.6*s, .6, 0, -.8, 0, -s, 0)
        put(32271, black, s*132, 136, z, leg)
stage(14, 17,
      "Pair the four bent legs. Seat their short ends on the lower pins with the long arms splayed away from the tyres.",
      "Sett de fire vinkelbeina parvis på de nedre pinnene. La de lange armene sprike ut fra dekkene.",
      "Установите четыре изогнутые ножки попарно короткими концами на нижние штифты. Разведите длинные концы в стороны от шин.",
      "Stecke die kurzen Enden der vier Winkelbeine paarweise auf die unteren Stifte. Spreize die langen Arme von den Reifen weg.", back)
for s in sides:
    bar(15, 100*s, -60, 0, 'xyz')
    for x in (-100, 100):
        pin(x, -50, s*140, 'yxZ')
    for x in (-80, 80):
        put(6628, black, x, 30, s*100, 'Yxz')
    put(32293, black, -80, 40, s*100, 'Zyx')
stage(18, 21,
      "Pin the two long rails across the top. Invert the bed and snap both links over the four ball studs beneath the roller shafts.",
      "Fest de to lange skinnene øverst. Snu understellet og klikk de to stagene på de fire kulene under rulleakslene.",
      "Закрепите сверху две длинные направляющие. Переверните основание и защёлкните обе тяги на четырёх шаровых пальцах под осями роликов.",
      "Befestige oben beide langen Schienen. Drehe das Gestell um und drücke beide Stangen auf die vier Kugelzapfen unter den Walzenachsen.", bottom)

def bridge(z):
    bar(11, 0, -100, z, 'zyX', red)
    d = 1 if z > 0 else -1
    for s in sides:
        put(48989, grey, 100*s, -80, z+20*d, 'xZy')
    for offset in (0, 40*d):
        bar(3, -120, -80, z+offset, 'zxy')
        pin(-110, -80, z+offset)
    if z>0:
        pin(100, -90, 60, 'Yxz')
    else:
        for offset in (0, -40):
            bar(2, 120, -70, z+offset, 'zxy')
            pin(110, -80, z+offset, 'xyz', 43093)


bridge(40)
stage(22, 23,
      "Seat the first red crossbeam on two grey four-pin blocks. Keep the two 3-hole vertical stops opposite the medium motor.",
      "Sett den første røde tverrbjelken på to grå firepinners blokker. Begge loddrette 3-hulls stoppere skal være på motsatt side av den mellomstore motoren.",
      "Поставьте первую красную поперечину на два серых блока с четырьмя штифтами. Обе вертикальные балки на 3 отверстия оставьте на стороне напротив среднего мотора.",
      "Setze den ersten roten Querträger auf zwei graue Vierstift-Verbinder. Lasse beide senkrechten 3er-Anschläge gegenüber dem mittleren Motor.", drive)
bar(9, 0, -80, 0, 'yzx')
for s in sides:
    for x in (60, 80):
        pin(x*s, -80, 0, 'zyX', 6558)
    for z in (-20, 20):
        put(42003, red, 80*s, -80, z, 'Yxz' if s<0 else 'yxZ')
        pin(100*s, -70, z, 'Yxz', 43093)
bridge(-40)
stage(24, 27,
      "Centre the black tie with four red end fittings. Add the second red crossbeam parallel to the first, with the short black guides outside.",
      "Sentrer den svarte bjelken med fire røde endestykker. Sett neste røde tverrbjelke parallelt med den første med korte svarte føringer utvendig.",
      "Установите по центру чёрную балку с четырьмя красными креплениями. Поставьте вторую красную поперечину параллельно первой, короткими направляющими наружу.",
      "Zentriere den schwarzen Steg mit vier roten Endstücken. Setze den zweiten roten Querträger parallel zum ersten ein. Die kurzen schwarzen Führungen liegen außen.", above)
put(95658, white, 180, 0, 0)
put(32269, black, 220, 0, 0, hub(1))
put(87083, dark, 190, 0, 0)
put(6536, red, 180, 0, -160, 'xZy')
put(6587, 28, 180, 0, -160)
put(48989, grey, 140, -60, -60, 'yzx')
stage(28, 30,
      "Fit the 20-tooth gear to the first large motor. Face the socket backwards and attach the front lugs to the upper guide blocks on the geared side.",
      "Sett 20-tannshjulet på den første store motoren. Vend kontakten bakover og fest de fremre ørene til de øvre føringene på tannhjulsiden.",
      "Установите шестерню на 20 зубьев на первый большой мотор. Разверните разъём назад. Закрепите передние проушины на верхних направляющих со стороны шестерён.",
      "Setze das 20er-Rad auf den ersten großen Motor. Richte die Buchse nach hinten und verbinde die vorderen Laschen auf der Zahnradseite mit den oberen Führungen.", drive)

def stand(s, n):
    bar(5, s*220, 0, -160)
    bar(11, s*220, 160, -160, 'Yxz', red)
    for d in sides:
        put(32009, black, s*240, 160, -160+d*40, 'zxy' if d>0 else 'ZXy')
        pin(210*s, 0, -160+d*20)
        pin(230*s, 0, -160+d*40)
        for dz in (80, 100):
            pin(230*s, 160, -160+d*dz)
    stage(n, n,
          "Make a motor stand with two double bends and a red foot. Pin the short top beam into the motor mounts. Spread the toes outwards.",
          "Bygg et motorstativ med to dobbeltbøyde bjelker og en rød fot. Fest den korte toppbjelken til motorfestene. La tærne peke ut.",
          "Соберите моторную стойку из двух балок с двойным изгибом и красной опоры. Закрепите короткую верхнюю балку на моторе. Разведите лапки наружу.",
          "Baue einen Motorständer aus zwei doppelt geknickten Trägern und einem roten Fuß. Stecke den kurzen oberen Träger in die Motoraufnahme. Die Zehen zeigen nach außen.", [-s*1.5,-0.35,0.7])


stand(1, 31)
put(95658, white, -180, 0, 0)
pin(-150, 20, 0, 'xyz', 3673)
put(75535, grey, -120, 20, 0, 'yxZ')
put(87082, grey, -120, 0, 0, 'yxZ')
put(87082, grey, -120, 40, 0, 'yxZ')
put(32034, red, -120, -40, 0, 'xZy')
put(48989, grey, -140, -60, -60, 'yzx')
bar(9, -140, -80, 0, 'xyz')
for z in (-80, -40, 40, 80):
    pin(-140, -70, z, 'yxZ')
put(48989, grey, -140, -60, 60, 'yzx')
put(4519, grey, -200, 0, 0)
put(32269, black, -220, 0, 0, hub(-1))
stage(32, 35,
      "Assemble the other drive with its offset pin, sleeve and upright linkage. Fit the outer gear. Match both grey blocks to the opposite guide and close the drive side.",
      "Bygg det andre drevet med forskjøvet pinne, hylse og loddrett stag. Sett på det ytre tannhjulet. Tilpass begge grå klossene til føringen på motsatt side.",
      "Соберите второй привод со смещённым штифтом, втулкой и вертикальной тягой. Поставьте наружную шестерню. Совместите два серых блока с противоположной направляющей.",
      "Baue den anderen Antrieb mit versetztem Stift, Hülse und senkrechtem Gestänge. Montiere das äußere Zahnrad. Richte beide grauen Verbinder an der gegenüberliegenden Führung aus.", back)
stand(-1, 36)
for s in sides:
    bar(9, 90*s, -100, -220, 'yzx')
    for x in (30, 50, 150, 170):
        pin(s*x, -100, -210 if x>100 else -230, 'zyX')
bar(7, 0, -100, -240, 'yzx')
stage(37, 37,
      "Join the two 9-hole beams with the short middle overlap. Press the bridge across both motors just above their sockets.",
      "Skjøt de to 9-hullsbjelkene med en kort bjelke på midten. Fest broen over begge motorene like over kontaktene.",
      "Соедините две балки на 9 отверстий короткой накладкой в центре. Закрепите перемычку над разъёмами обоих моторов.",
      "Verbinde beide 9er-Träger mittig mit dem kurzen Überlappungsstück. Stecke die Brücke über den Buchsen auf beide Motoren.", back)
# pp. 38–40. The 9L rails flank the motor and the 5L rails flank the grey block.
put(99455, white, 200, -40, 70, 'XYz')
put(32062, red, 200, -40, 70, 'zyX')
put(6589, tan, 200, -40, 60, 'XyZ')
for s in sides:
    for y in (-60, -20):
        pin(200+s*30, y, 80)
    bar(9, 200+s*40, -80, 80)
    bar(5, 200+s*20, -80, 40)
    for z in (0, 80):
        pin(200+s*30, -80, z)
# Only one rear upper pin. The other side takes the stopped axle on p. 39.
pin(230, -80, 140)
put(48989, grey, 200, -80, 40, 'yzx')
pin(200, -90, 60, 'yxZ')
stage(38, 38,
      "Set aside ten black friction pins. Insert the red axle and tan bevel into the medium motor. Sandwich the grey spacer between the pairs of short and long black rails.",
      "Legg klar ti svarte friksjonspinner. Sett den røde akselen og det beige vinkelhjulet i den mellomstore motoren. Legg den grå klossen mellom parene av korte og lange svarte skinner.",
      "Подготовьте десять чёрных штифтов с трением. Вставьте красную ось и бежевую коническую шестерню в средний мотор. Установите серую распорку между парами коротких и длинных чёрных балок.",
      "Lege zehn schwarze Reibungsstifte bereit. Setze die rote Achse mit dem beigen Kegelrad in den mittleren Motor. Lege das graue Zwischenstück zwischen die kurzen und langen schwarzen Schienen.", drive)
put(87083, dark, 180, -80, 100, 'XyZ')
put(48989, grey, 140, -80, 40, 'yzx')
pin(140, -90, 60, 'yxZ')
bar(5, 120, -80, 40)
for z in (40, 80):
    pin(110, -80, z)
put(87083, dark, 200, -110, 20, 'Yxz')
put(32498, black, 200, -60, 20, 'xZy')
put(32269, black, 200, -110, 20, 'xZy')
put(32140, black, 200, -140, 20, 'zyX')
put(6628, black, 140, -150, 40, 'yxZ')
put(64179, grey, 160, 0, 120, 'zxy')
stage(39, 42,
      "Stack the large and small gears on the upright stop axle with the crank on top. Fit a black ball pin in the short arm of the crank. Fit the small frame below the motor and seat this unit between the red locking pins.",
      "Tre stort og lite tannhjul på den loddrette stoppakselen med sveiven øverst. Sett en svart kulepinne i den korte sveivarmen. Fest den lille rammen under motoren og sett enheten mellom de røde låsepinnene.",
      "Наденьте большую и малую шестерни на вертикальную ось с упором, сверху поставьте кривошип. Вставьте чёрный шаровой штифт в короткое плечо кривошипа. Установите малую раму снизу мотора и закрепите узел между красными фиксаторами.",
      "Setze das große und kleine Rad auf die senkrechte Anschlagachse und die Kurbel darüber. Setze einen schwarzen Kugelstift in den kurzen Kurbelarm. Füge den kleinen Rahmen unter dem Motor an und setze das Modul zwischen die roten Sicherungsstifte.", drive)
# The three upward pins are at x=100, 140 and 200. The opposite view adds no beam.
bar(9, 120, -100, 60, 'zyX')
stage(43, 45,
      "Press one black 9-hole beam onto the three upright pins beside the medium motor. Turn the printer around and press in the two red locking pins.",
      "Trykk én svart 9-hullsbjelke på de tre loddrette pinnene ved den mellomstore motoren. Snu skriveren og trykk inn de to røde låsepinnene.",
      "Наденьте одну чёрную балку на 9 отверстий на три вертикальных штифта у среднего мотора. Разверните принтер и вдавите два красных фиксатора.",
      "Drücke einen schwarzen 9er-Träger auf die drei senkrechten Stifte am mittleren Motor. Drehe den Drucker um und drücke die zwei roten Sicherungsstifte hinein.", above)
for y,z in ((-100, 80), (-180, 240)):
    put(32034, red, 0, y, z, 'zyX')
    for s in sides:
        put(32073, grey, 60*s, y, z)
for s in sides:
    put(32009, black, s*80, -100, 240, 'Yxz')
    put(3713, red, 60*s, -100, 80, hub(s))
    put(6536, red, 100*s, -100, 80, 'xZy')
stage(46, 48,
      "Join two pairs of 5L axles with straight red connectors. Keep the bent arms parallel and lock the lower pivot between the red bushes and end blocks.",
      "Skjøt to par 5L-aksler med rette røde koblinger. Hold de bøyde armene parallelle og lås den nedre akselen mellom røde bøssinger og endestykker.",
      "Соедините две пары осей 5L прямыми красными муфтами. Выставьте изогнутые рычаги параллельно и зафиксируйте нижнюю ось между красными втулками и концевыми блоками.",
      "Verbinde zwei Paare von 5L-Achsen mit geraden roten Verbindern. Richte die Winkelarme parallel aus und sichere die untere Achse zwischen roten Buchsen und Endstücken.")
for s in sides:
    bar(13, -40, -120, 20*s, 'yzx')
    put(60484, black, 40*s, -160, 0, 'Xzy')
    for dx in (-20, 20):
        pin(40*s+dx, -120, 0, 'zyX', 6558)
    pin(40*s, -160, 0, 'zyX', 6558)
    put(87082, grey, 40*s, -180, 0, 'zyX')
    pin(40*s, -190, 0, 'yxZ')
    for face in sides:
        put(42003, red, 40*s, -160, 20*face, 'XYz')
stage(49, 49,
      "For the carriage, trap two T pieces between parallel 13-hole beams. Mount the four upright red blocks with their axle holes down. Leave the black pins pointing up.",
      "Fest to T-stykker mellom parallelle 13-hullsbjelker på vognen. Monter fire røde klosser med akselhullene ned og de svarte pinnene opp.",
      "Для каретки зажмите две Т-балки между параллельными балками на 13 отверстий. Поставьте четыре красных блока отверстиями под оси вниз, чёрными штифтами вверх.",
      "Setze für den Schlitten zwei T-Träger zwischen parallele 13er-Träger. Montiere vier rote Blöcke mit Achslöchern nach unten. Die schwarzen Stifte zeigen nach oben.", back)
for s in sides:
    put(55013, dark, 20, -140, s*20)
    for x in (-40, 40):
        put(41678, red, x-10, -140, s*20, 'xYZ' if s>0 else 'xyz')
    put(92907, grey, s*40, -200, 0, 'Zyx' if s>0 else 'zyX')
    put(32073, grey, 20*s, -220, 0, 'zyX')
    put(32184, red, 80+10*s, -140, 0, 'xZy')
    put(32184, red, 0, -220, 40*s, 'zxy')
put(6628, black, 40, -150, 40, 'yxZ')
put(32005, black, 40, -160, 40, 'Zyx')
stage(50, 52,
      "Slide both stop axles through the split blocks. Close the upper clamp on its two short shafts. Seat the last black ball pin in the carriage. Insert a marker point down, place the carriage on the guides and clip its link to the crank.",
      "Skyv begge stoppakslene gjennom de delte klossene. Lukk den øvre klemmen på de to korte akslene. Sett den siste svarte kulepinnen i vognen. Sett en tusj med spissen ned, plasser vognen på skinnene og klikk staget på sveiven.",
      "Вставьте обе оси с упором в разрезные блоки. Замкните верхний зажим на двух коротких осях. Установите последний чёрный шаровой штифт на каретку. Вставьте маркер остриём вниз, поставьте каретку на направляющие и защёлкните тягу на кривошипе.",
      "Schiebe beide Anschlagachsen durch die geteilten Blöcke. Schließe die obere Klemme auf den kurzen Achsen. Stecke den letzten schwarzen Kugelstift in den Schlitten. Setze den Stift mit der Spitze nach unten ein, lege den Schlitten auf die Führungen und verbinde ihn mit der Kurbel.", drive)
put(95646, white, -360, 70, -160)
for s in sides:
    z = -160 + 80*s
    for y in (0, 40):
        put(32140, black, -260, y+70, z-s*60, 'yxZ' if s<0 else 'Yxz')
        pin(-270, y+70, z)
        pin(-250, y+70, z-s*20)
    pin(-270, 90, z)
    pin(-260, 70, z-s*40, 'xyz', 6558)
stage(53, 59,
      "Build the four small elbows on the EV3 side. Face the screen upwards and engage the two extended blue pins in the nearest motor stand. Connect A to the medium motor (50 cm), B to the near large motor (25 cm) and C to the far one (35 cm).",
      "Bygg de fire små vinklene på siden av EV3. Vend skjermen opp og fest de to utstikkende blå pinnene i nærmeste motorstativ. Koble A til mellomstor motor (50 cm), B til nærmeste store motor (25 cm) og C til den andre (35 cm).",
      "Установите четыре малых уголка сбоку блока EV3. Разверните экран вверх и соедините два выступающих синих штифта с ближней моторной стойкой. К A подключите средний мотор (50 см), к B ближний большой (25 см), к C дальний (35 см).",
      "Setze die vier kleinen Winkel an die Seite des EV3. Richte das Display nach oben und stecke die zwei vorstehenden blauen Stifte in den nahen Motorständer. Verbinde A mit dem mittleren (50 cm), B mit dem nahen großen (25 cm) und C mit dem anderen großen Motor (35 cm).", back)
