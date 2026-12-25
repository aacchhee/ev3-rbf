"""MR-B3AM. Transverse shafts run along X, feed runs along Z."""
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
    8: ("Bush depth is estimated. Check that all four rims turn clear of the frame.",
        "Bøssingdybden er anslått. Sjekk at alle fire felgene går fri av rammen.",
        "Глубина втулок приблизительна. Проверьте, что все четыре обода вращаются, не касаясь рамы.",
        "Die Buchsentiefe ist geschätzt. Prüfe, ob alle vier Felgen frei am Rahmen vorbeilaufen."),
    23: ("The angle is approximate. Check that a loose beam can slide up the centre without catching on the pivot.",
         "Vinkelen er omtrentlig. Prøv at en løs bjelke kan gli opp langs midten uten å hekte seg i leddet.",
         "Угол приблизительный. Проверьте, что свободная балка скользит по центру, не цепляясь за шарнир.",
         "Der Winkel ist geschätzt. Ein loser Träger soll mittig nach oben gleiten, ohne am Gelenk zu hängen."),
    39: ("Check the estimated offset by looking down the tray. The lens must face the side of a beam between the rollers.",
         "Kontroller den anslåtte plasseringen ved å se langs rampen. Linsen skal vende mot siden av bjelken mellom rullene.",
         "Проверьте примерное смещение, глядя вдоль лотка. Линза должна смотреть на боковую грань балки между роликами.",
         "Prüfe den geschätzten Versatz entlang der Rutsche. Die Linse muss zur Seite des Trägers zwischen den Rollen zeigen."),
    54: ("The knob phase is inferred. Turn the shaft gently by hand and check that both pinions move in opposite directions.",
         "Knastenes stilling er anslått. Drei akselen forsiktig for hånd og sjekk at de to småhjulene går hver sin vei.",
         "Фаза кулачков примерная. Осторожно поверните вал рукой и проверьте, что малые шестерни вращаются в разные стороны.",
         "Die Stellung der Knopfräder ist geschätzt. Drehe die Welle vorsichtig von Hand und prüfe, ob die Ritzel gegenläufig laufen."),
    61: ("The guard positions are estimated. Check the tyre clearance and keep all teeth free.",
         "Dekslene er plassert på skjønn. Sjekk avstanden til dekkene og hold alle tennene frie.",
         "Положение кожухов приблизительно. Проверьте зазор у шин и свободный ход зубьев.",
         "Die Lage der Verkleidung ist geschätzt. Prüfe den Abstand zu den Reifen und halte alle Zähne frei."),
    84: ("The slope is inferred. Check that the feet sit flat and the top holes align before pressing the pins in.",
         "Hellingen er anslått. Sjekk at føttene står flatt og at de øvre hullene flukter før du presser inn pinnene.",
         "Угол наклона примерный. Перед установкой штифтов проверьте, что опоры стоят ровно и верхние отверстия совпали.",
         "Die Neigung ist geschätzt. Prüfe vor dem Eindrücken der Stifte, ob die Füße flach stehen und die oberen Löcher fluchten."),
}


def stage(start, stop, en, nb, ru, de, eye=None):
    words = [en, nb, ru, de]
    if start in checks:
        words = [a + " " + b for a, b in zip(words, checks[start])]
    STEPS.append((start, stop, words, rows.copy(), eye or EYE))
    rows.clear()


def put(pid, col, x, y, z, code='xyz'):
    part(rows, pid, col, x, y, z, code)


def pin(x, y, z, direction='xyz', pid=2780):
    put(pid, {2780:black, 6558:blue, 43093:blue, 32054:red,
              32556:tan, 3673:grey}[pid], x, y, z, direction)


def bar(length, x, y, z, code='Yxz', color=black):
    put(beam[length], color, x, y, z, code)


def across(side):
    return 'xyz' if side > 0 else 'XyZ'


SHA256 = "96b8605bc308282daceecce0db12d263f09e4f75ef6502948e529fef7476d041"
EYE = [-0.72, -0.6, -1.25]
drive = [-1.4, -0.55, -0.6]
sensor = [1.4, -0.45, -0.55]
rear = [0.75, -0.65, 1.1]
under = [0.7, 1.2, -0.8]
FOCUS = {4:4, 7:7, 10:10, 11:10, 14:14, 15:14, 16:14, 17:17, 18:14, 19:19, 22:22, 24:24, 27:27}
shafts = [(y, z) for y in (-80, -200) for z in (-60, 60)]

put(64178, grey, 40, -40, 0, 'yxZ')
for z in (-40, 0, 40):
    pin(40, -90, z, 'yxZ')
put(64179, grey, 40, -140, 0, 'yxZ')
pin(40, -190, 0, 'yxZ')
for s in sides:
    pin(40, -190, s*40, 'Yxz', 43093)
    put(6536, red, 40, -200, s*40, 'yzx' if s>0 else 'YzX')
stage(2, 3,
      "Stand a long frame upright and pin a small one above it. Turn the red bearings out so the top pair of round holes lies six studs apart.",
      "Still en lang ramme oppreist og fest en liten oppå. Vend de røde lagrene utover slik at de øvre runde hullene får seks hulls avstand.",
      "Поставьте длинную раму вертикально и закрепите сверху малую. Разверните красные опоры наружу, чтобы круглые отверстия сверху оказались на расстоянии шести шагов.",
      "Stelle einen langen Rahmen auf und stecke einen kleinen darüber. Drehe die roten Lager nach außen, sodass die oberen runden Löcher sechs Noppen auseinanderliegen.", sensor)
for s in sides:
    z = 80*s
    bar(5, 40, -140, z, 'Xzy')
    pin(40, -160, s*70, 'zyX')
    pin(40, -120, z, 'zyX' if s>0 else 'Zyx', 6558)
    pin(40, -100, s*90, 'zyX')
    put(42003, red, 40, -120, s*100)
    bar(2, 20, -140, s*100, 'Yxz' if s>0 else 'yxZ')
    put(32062, red, 30, -140, s*100)
stage(4, 7,
      "On both edges add vertical 5-hole beams. Pin one red upright to each beam and set a short black liftarm on its red axle, pointing inwards.",
      "Fest loddrette 5-hullsbjelker på begge sider. Sett en rød kloss på hver bjelke og en kort svart arm vendt innover på den røde akselen.",
      "По краям закрепите вертикальные балки на 5 отверстий. Поставьте на каждую красный блок. Направьте короткие чёрные рычаги на красных осях внутрь.",
      "Befestige an beiden Kanten senkrechte 5er-Träger. Stecke je einen roten Verbinder darauf und richte den kurzen schwarzen Hebel auf seiner roten Achse nach innen.", sensor)
for y,z in shafts:
    put(55013, dark, -25, y, z)
    put('32123b', yellow, 25, y, z, 'Zyx')
    put(56145, black, 0, y, z, 'Zyx')
    put(44309, black, 0, y, z, 'Zyx')
    put(3713, red, -10, y, z, 'Zyx')
    put('32123b', yellow, -25, y, z, 'Zyx')
stage(8, 10,
      "Push four stop axles in from behind. Fit a yellow half bush, a tyre on its rim, a red bush and another yellow half bush on each shaft.",
      "Skyv fire stoppaksler inn bakfra. Monter en gul halvbøssing, et dekk med felg, en rød bøssing og en ny gul halvbøssing på hver aksel.",
      "Вставьте сзади четыре оси с упорами. На каждую наденьте жёлтую полувтулку, колесо с шиной, красную втулку и ещё одну жёлтую полувтулку.",
      "Schiebe vier Anschlagachsen von hinten ein. Setze je eine gelbe Halbbuchse, ein Rad mit Reifen, eine rote Buchse und eine weitere gelbe Halbbuchse auf.", drive)
put(64178, grey, -40, -40, 0, 'yxZ')
put(64179, grey, -40, -160, 0, 'yxZ')
bar(7, -40, -100, 0, 'xyz')
bar(5, -40, -220, 0, 'xyz')
for z in (-40, 0, 40):
    pin(-40, -100, z, 'Yxz', 6558)
    pin(-40, -220 if z==0 else -210, z, 'Yxz', 6558 if z==0 else 2780)
stage(11, 13,
      "Build the second wall separately. Insert the 7-hole spacer between its frames and cap the small frame with the 5-hole beam. Let the blue centre pin project.",
      "Bygg den andre veggen separat. Legg 7-hullsbjelken mellom rammene og 5-hullsbjelken oppå den lille rammen. La den blå midtpinnen stikke opp.",
      "Вторую стенку соберите отдельно. Между рамами вставьте балку на 7 отверстий, над малой рамой поставьте балку на 5. Оставьте синий центральный штифт выступающим.",
      "Baue die zweite Wand separat. Lege den 7er-Träger zwischen ihre Rahmen und den 5er-Träger auf den kleinen Rahmen. Lasse den blauen Mittelstift vorstehen.", drive)
for s in sides:
    for y in (-180, -100):
        pin(-50, y, s*20)
    for y in (-120, 0):
        pin(-50, y, s*60)
    bar(11, -60, -100, s*60, 'zxy', red)
for y in (-180, -100):
    bar(3, -60, y, 0)
for y,z in shafts:
    put(32498, black, -80, y, z, 'Zyx')
stage(14, 17,
      "Add the two red 11-hole uprights and the short black ties. Slide the wall onto all four wheel shafts. Place the four large gears outside.",
      "Monter to røde 11-hullsstolper og de korte svarte tverrbjelkene. Skyv veggen på alle fire hjulakslene. Sett de fire store tannhjulene utenpå.",
      "Закрепите красные стойки на 11 отверстий и короткие чёрные поперечины. Наденьте стенку на все четыре оси колёс, затем установите снаружи четыре большие шестерни.",
      "Montiere zwei rote 11er-Pfosten und die kurzen schwarzen Stege. Schiebe die Wand auf alle vier Radachsen und setze außen vier große Zahnräder auf.", drive)
bar(15, 0, -20, 0, 'zyX')
for s in sides:
    pin(40*s, -10, 0, 'yxZ')
    pin(-120+s*20, -10, 0, 'yxZ')
    put(4519, grey, -140, 0, 20*s)
    put(32184, red, -120+s*20, 0, 0, 'xZy')
stage(18, 19,
      "Thread the 15-hole base rail through both lower windows. On the gear side fit two red blocks and leave both 3L axles exposed.",
      "Tre 15-hullsbjelken gjennom begge nedre åpninger. Sett på to røde klosser ved tannhjulene og la begge 3L-akslene stikke ut.",
      "Проденьте балку на 15 отверстий через нижние окна рам. Со стороны шестерён установите два красных блока, оставив концы осей 3L снаружи.",
      "Führe den 15er-Bodenträger durch beide unteren Öffnungen. Stecke auf der Zahnradseite zwei rote Blöcke auf und lasse die beiden 3L-Achsen vorstehen.", under)

# Sloping feed tray. The panel pair is shown in the lowered pose of p. 27.
put(32526, black, 40, -20, -100, 'XyZ')
for z in (-100,-120,-160):
    pin(40, -30, z, 'yxZ')
pin(20, -30, -180, 'yxZ')
put(32140, black, 20, -40, -180, 'zyX')
bar(2, -40, -20, -160, 'xyz')
put(32062, red, -40, -30, -160, 'yxZ')
put(6628, black, 40, -50, -140, 'yxZ')
pin(0, -30, -100, 'yxZ')
pin(-40, -10, -100, 'yxZ')
put(60484, black, 0, -20, -140, 'xyz')
pin(-40, -30, -80, 'yxZ')
stage(20, 22,
      "Stack the black elbows around the T brace. Insert the small red axle through the two-hole beam. Leave the ball stud clear for the tray.",
      "Bygg de svarte vinklene rundt T-støtten. Før den lille røde akselen gjennom tohullsbjelken. La kulen være fri til rampen.",
      "Сложите чёрные уголки вокруг Т-образной опоры. Проденьте малую красную ось в двухместную балку. Оставьте шаровой штифт свободным для лотка.",
      "Schichte die schwarzen Winkel um den T-Träger. Führe die kleine rote Achse durch den 2er-Träger. Lasse den Kugelzapfen für die Rutsche frei.", under)
put(3706, black, 0, -40, -200)
put(41678, red, 0, -40, -200, tilt('xZy',39))


def tray(x, y, z):
    a = radians(39)
    return x, -40 + y*cos(a) - z*sin(a), -200 + y*sin(a) + z*cos(a)

for s in sides:
    put('32123b', yellow, 25*s, -40, -200, 'Zyx')
    put(6536, red, 40*s, -40, -180, 'yZX')
    pin(s*40, -30, -180, 'Yxz', 43093)
    put(64391 if s>0 else 64683, white, *tray(s*10,-20,-40),
        tilt('yXz' if s>0 else 'Yxz', 39))
    pin(*tray(s*10,-20,-20), tilt('zyX',39))
for z in (0,40):
    pin(*tray(0,-20,z))
bar(5, -40, -60, -140, 'zxy')
bar(3, -60, -80, -140, 'zxy')
put(42003, red, -60, -40, -140, 'zyX')
for y in (-100, -60, -40, -20):
    pin(-50, y, -140)
stage(23, 27,
      "Centre the red pivot on the 6L axle with a yellow spacer on each side. Join the two white halves. Attach the tray below the rollers and swing it down towards the table.",
      "Sentrer det røde leddet på 6L-akselen med en gul avstandsskive på hver side. Koble de hvite halvdelene. Fest rampen under rullene og sving den ned mot bordet.",
      "Расположите красный шарнир по центру оси 6L, по бокам поставьте жёлтые полувтулки. Соедините белые половины. Закрепите лоток под роликами и опустите его к столу.",
      "Zentriere das rote Gelenk auf der 6L-Achse mit je einer gelben Scheibe daneben. Verbinde die weißen Hälften. Bringe die Rutsche unter den Walzen an und schwenke sie zum Tisch hinunter.")


# Colour sensor cradle and its lateral anchor.
put(32291, red, 120, -60, -90, 'zYx')
put(41678, red, 120, -60, -90, 'zXY')
put(32062, red, 120, -60, -90, 'zyX')
for z in (-80, -100):
    pin(140, -80, z, 'xyz', 6558)
    pin(130, -40, z)
put(32526, black, 140, 0, -100, 'ZxY')
put(32009, black, 140, 0, -80, 'zxy')
pin(160, -160, -80, 'xyz', 6558)
pin(130, -20, -40)
for x in (120, 140):
    pin(120, 0, -20 if x == 120 else -40, 'xyz', 6558)
    pin(x, -10, 0, 'Yxz', 43093)
    put(42003, red, x, 0, -20, 'yZX')
stage(28, 33,
      "Join the split blocks with a 2L axle. Add the two bent supports and red feet. Push the upright up underneath the free end of the base rail.",
      "Koble de delte klossene med en 2L-aksel. Fest begge vinkelstøttene og de røde føttene. Skyv stolpen opp under den frie enden av bjelken.",
      "Соедините разрезные блоки осью 2L. Добавьте изогнутые опоры и красные ножки. Закрепите стойку снизу под свободным концом балки.",
      "Verbinde die geteilten Blöcke mit einer 2L-Achse. Füge die Winkelstützen und die roten Füße hinzu. Drücke den Pfosten von unten an das freie Ende des Bodenträgers.", sensor)

for y in (-60, -80):
    put(48989, grey, 60, y, 0, 'yzx')
for z in (-20,20):
    pin(60, -90, z, 'yxZ')
    put(75535, grey, 90, -60, z)
pin(70, -60, 0)
put(60484, black, 80, -40, 0, 'ZxY')
pin(110, -40, 0)
pin(100, -80, 0, 'xyz', 6558)
for y in (-80, -40):
    put(32034, red, 120, y, 0)
    for s in sides:
        put(4519, grey, 120, y, 40*s, 'zyX')
stage(34, 37,
      "Stack two grey pin blocks against the black T. Add the round sleeves. Make two equal crossbars from straight red joiners and four 3L axles.",
      "Legg to grå pinneklosser mot den svarte T-en. Sett på hylsene. Lag to like tverrstenger av rette røde skjøter og fire 3L-aksler.",
      "Сложите два серых блока у чёрной Т-образной детали. Установите цилиндрические муфты. Сделайте две поперечины из прямых красных соединителей и четырёх осей 3L.",
      "Staple zwei graue Stiftblöcke am schwarzen T-Träger. Setze die Hülsen auf. Baue zwei gleiche Querstreben aus geraden roten Verbindern und vier 3L-Achsen.", sensor)
put(32009, black, 120, -20, 40, 'xZy')
put(32184, red, 120, -60, 60, 'zyX')
put(32034, red, 200, -20, 0, 'yxZ')
for s in sides:
    put(32062, red, 200, -20, 30*s, 'zyX')
stage(38, 38,
      "Slide the first bent leg onto both shafts. Lock it with a red block. Fit a short red axle into each end of the straight joiner at the toe.",
      "Skyv det første bøyde benet på begge akslene. Lås det med en rød kloss. Sett en kort rød aksel i hver ende av den rette skjøten ved foten.",
      "Наденьте первую изогнутую ногу на обе оси. Зафиксируйте красным блоком. Вставьте короткие красные оси в концы прямого соединителя на носке.",
      "Schiebe das erste gebogene Bein über beide Achsen. Sichere es mit einem roten Block. Setze je eine kurze rote Achse in die Enden des Verbinders an der Fußspitze.", rear)
put(95650, white, 100, -180, 0, 'zYx')
for x in (80,120):
    put(32073, grey, x, -180, 0, 'zyX')
put(3713,red,80,-180,0,'Zyx')
for s in sides:
    put(32184, red, 100, -180, 20*s, 'zxy')
    pin(100, -190, 20*s, 'yxZ')
    put(32013, red, 80, -180, 60*s, across(s))
    pin(50, -180, 60*s)
put(32009, black, 120, -20, -40, 'xZy')
put(32184, red, 120, -60, -60, 'zyX')
for z in (-60,-20,20,60):
    pin(150, -80, z)
stage(39, 42,
      "Point the colour sensor lens through the frame towards the gap between the tyres. Fit its top axle pair and second leg. Pin the assembly to the wall.",
      "Rett fargesensorens linse gjennom rammen mot åpningen mellom dekkene. Sett i de to øverste akslene og det andre benet. Fest enheten til veggen.",
      "Направьте линзу датчика цвета сквозь раму к зазору между шинами. Установите обе верхние оси и вторую ногу. Закрепите узел на стенке.",
      "Richte die Linse des Farbsensors durch den Rahmen auf den Spalt zwischen den Reifen. Setze das obere Achsenpaar und das zweite Bein ein. Stecke die Baugruppe an die Wand.", sensor)
bar(9, 160, -80, -20)
put(60484, black, 60, -200, 0, 'Zyx')
bar(3, 80, -220, 0, 'zyX')
for x in (60,80):
    pin(x,-220,0,'Yxz',6558)
pin(100,-210,0,'yxZ')
bar(7, 20, -240, 0, 'zyX')
stage(43, 44,
      "Pin the 9-hole beam across the legs. Stack the T brace and short beam above the sensor, then bridge to the opposite wall with the 7-hole beam.",
      "Fest 9-hullsbjelken over bena. Legg T-støtten og den korte bjelken over sensoren og forbind med motsatt vegg med 7-hullsbjelken.",
      "Соедините ноги балкой на 9 отверстий. Сложите Т-образную опору и короткую балку над датчиком. Установите балку на 7 отверстий до противоположной стенки.",
      "Stecke den 9er-Träger quer über die Beine. Setze T-Stütze und kurzen Träger über den Sensor. Verbinde die gegenüberliegende Wand mit dem 7er-Träger.", [1.1,-1,-0.6])

# Motor, spine and reduction train
put(99455, white, -120, -260, 0, 'zYx')
for s in sides:
    pin(-110, -280, 30*s, 'zyX')
    pin(-110, -240, 30*s, 'zyX')
    pin(-130, -260, 20*s)
    pin(-130, -260+20*s, 0)
bar(13,-110,-160,-40,'Xzy')
pin(-110,-140,-30,'zyX')
for y in (-180,-60):
    put(44294, grey, -110, y, 0, 'zyX')
    put(32184, red, -110, y-20, -60, 'zyX')
    pin(-110, y-40,-50,'zyX',43093)
stage(45, 46,
      "Fit eight pins around the medium motor output. Hang a 13-hole rail from one side. Thread two 7L axles through it, with a red block above each axle.",
      "Sett åtte pinner rundt utgangen på den mellomstore motoren. Fest en 13-hullsbjelke på én side. Tre to 7L-aksler gjennom med en rød kloss over hver.",
      "Поставьте восемь штифтов вокруг вала среднего мотора. Сбоку закрепите балку на 13 отверстий. Проденьте две оси 7L, над каждой расположите красный блок.",
      "Stecke acht Stifte um den Abtrieb des mittleren Motors. Hänge einen 13er-Träger seitlich an. Führe zwei 7L-Achsen mit je einem roten Block darüber hindurch.")
for z in (-20,20):
    bar(9,-110,-120,z,'Xzy')
for y in (-180,-60):
    put(48989,grey,-110,y,0)
pin(-110,-140,30,'zyX')
pin(-130,-40,0,'XyZ',6558)
bar(13,-110,-160,40,'Xzy')
bar(15,-130,-140,0,'zxy')
for y in (-180,-60):
    put(32184,red,-110,y-20,60,'zyX')
    pin(-110,y-40,50,'Zyx',43093)
stage(47, 49,
      "Sandwich the grey pin blocks between the 9-hole beams. Slide this spine onto the long axles. Close the other side with the long beams and matching red blocks.",
      "Sett de grå pinneklossene mellom 9-hullsbjelkene. Skyv denne stammen på de lange akslene. Lukk den andre siden med lange bjelker og tilsvarende røde klosser.",
      "Поместите серые блоки между балками на 9 отверстий. Наденьте эту стойку на длинные оси. Закройте другую сторону длинными балками и парными красными блоками.",
      "Klemme die grauen Stiftblöcke zwischen die 9er-Träger. Schiebe die Säule auf die langen Achsen. Schließe die zweite Seite mit den langen Trägern und den roten Blöcken.", rear)
for y in (-200,-80):
    put(32073,grey,-110,y,0)
    put(32270,black,-80,y,0,'Zyx')
    put(32072,black,-150,y,0,'Zyx')
for s in sides:
    put(32140,black,-130,-220,s*40,'ZxY' if s>0 else 'zXY')
    pin(-150,-240, s*20)
    pin(-160,-220,s*20,'XyZ',43093)
put(4519,grey,-130,-260,0)
put(6589,tan,-150,-260,0,'zyX')
pin(-150,-300,0)
stage(50, 52,
      "Pair each 12-tooth pinion with a knob wheel on the opposite end of its 5L axle. Add both black elbows and fit the small tan bevel gear to the motor.",
      "Sett et 12-tanns hjul og et knasthjul på hver sin ende av hver 5L-aksel. Monter begge svarte vinkler og det lille beige vinkelhjulet på motoren.",
      "На каждый вал 5L поставьте шестерню с 12 зубьями и кулачковое колесо с разных концов. Установите два чёрных уголка и малую бежевую коническую шестерню мотора.",
      "Setze auf die Enden jeder 5L-Achse ein 12er-Ritzel und ein Knopfrad. Montiere beide schwarzen Winkel und das kleine beige Kegelrad am Motor.", drive)

put(3706,black,-170,-130,0,'yxZ')
put(3713,red,-170,-140,0,'xZy')
for y in (-160,-120):
    put(32034,red,-170,y,0,'yzx')
    for s in sides:
        pin(-170+s*30,y,0,across(-s),43093)
stage(53, 53,
      "Start a vertical shaft with a red bush between two straight red joiners. Fit a blue axle pin in each end of both joiners.",
      "Start en loddrett aksel med en rød bøssing mellom to rette røde skjøter. Sett en blå akselpinne i hver ende av skjøtene.",
      "Установите красную втулку между двумя прямыми красными соединителями на вертикальной оси. Вставьте синие осевые штифты с обоих концов соединителей.",
      "Beginne die senkrechte Welle mit einer roten Buchse zwischen zwei geraden roten Verbindern. Stecke blaue Achsstifte in beide Enden der Verbinder.", drive)
for y in (-180,-100):
    put(32072,black,-170,y,0,'xZy')
put(59443,red,-170,-190,0,'xZy')
put(99008,tan,-170,-230,0,'yxZ')
put(32034,red,-170,-220,0,'yzx')
for s in sides:
    pin(-170+s*30,-220,0,across(-s),43093)
put('32198a',tan,-170,-240,0,'xzY')
put(59443,red,-170,-265,0,'xZy')
stage(54, 56,
      "Add both knob wheels. Extend the top with the tan axle, third bearing and large bevel. Press the shaft onto the spine with the tan gears facing each other.",
      "Monter begge knasthjulene. Forleng toppen med den beige akselen, det tredje lageret og det store vinkelhjulet. Trykk akselen på stammen med de beige hjulene mot hverandre.",
      "Установите оба кулачковых колеса. Сверху добавьте бежевую ось, третью опору и большую коническую шестерню. Закрепите вал на стойке, направив бежевые шестерни друг к другу.",
      "Ergänze beide Knopfräder. Verlängere die Welle oben mit der beigen Achse, dem dritten Lager und dem großen Kegelrad. Drücke die Welle so an die Säule, dass die beigen Zahnräder ineinandergreifen.", drive)
for s in sides:
    put(64393 if s>0 else 64681, white,-190,-260,20*s,'xZy' if s>0 else 'Xzy')
    pin(-190,-280,20*s,'XyZ',6558)
put(87082,grey,-190,-240,0,'zyX')
pin(-200,-240,0)
put(48989,grey,-190,-280,0,'Xzy')
pin(-220,-280,0)
bar(3,-210,-280,0)
bar(5,-170,-280,0)
stage(57, 60,
      "Hang two long white guards with their tips down. Tie the broad ends together with the grey pins and short black beams. Push the guard onto the motor support.",
      "Heng opp to lange hvite deksler med spissene ned. Koble de brede endene med grå pinner og korte svarte bjelker. Skyv vernet på motorstøtten.",
      "Разверните две длинные белые панели концами вниз. Соедините широкие концы серыми штифтами и короткими чёрными балками. Поставьте кожух на опору мотора.",
      "Hänge zwei lange weiße Schutzbleche mit den Spitzen nach unten. Verbinde die breiten Enden mit grauen Stiften und kurzen schwarzen Trägern. Drücke den Schutz auf die Motorstütze.", drive)
bar(11,-210,-180,0,'zxy',red)
put(4519,grey,-190,-280,0,'yxZ')
bar(3,-190,-300,0,'xyz')
for s in sides:
    put(64683 if s>0 else 64391,white,-70,-300,s*60,'zYx')
    put(42003,red,-90,-280,s*40,'Zyx')
    pin(-90,-300,30*s,'zyX' if s>0 else 'Zyx',43093)
    pin(-80,-280,40*s)
    pin(-80,-260,40*s)
    pin(-50,-260,30*s,'zyX')
stage(61, 64,
      "Close the front with a red 11-hole beam and the short cap. Fit the two short white panels above the rollers. Slide the tower home with the pinions between the large gears.",
      "Lukk fronten med en rød 11-hullsbjelke og den korte toppen. Fest de to korte hvite panelene over rullene. Skyv tårnet på plass med småhjulene mellom de store tannhjulene.",
      "Закройте переднюю сторону красной балкой на 11 отверстий и верхней перемычкой. Поставьте короткие белые панели над роликами. Надвиньте башню, совмещая малые шестерни с большими.",
      "Schließe die Vorderseite mit einem roten 11er-Träger und der kurzen Kappe. Setze beide kurzen weißen Verkleidungen über die Walzen. Schiebe den Turm mit den Ritzeln zwischen die großen Zahnräder.")
put(87082,grey,-160,-40,0,'zxy')
for s in sides:
    put(42003,red,-160,-20,s*20,'xYZ')
stage(65, 65,
      "Join two red feet with the grey pin. Press their lower axle holes onto the exposed base shafts and the centre hole onto the blue pin.",
      "Koble to røde føtter med den grå pinnen. Før de nederste akselhullene over bunnakslene og midten over den blå pinnen.",
      "Соедините две красные ножки серым штифтом. Наденьте нижние отверстия на выступающие оси, а центральное отверстие на синий штифт.",
      "Verbinde zwei rote Füße mit dem grauen Stift. Schiebe die unteren Achslöcher auf die freien Bodenachsen und die Mitte auf den blauen Stift.", [-1,-0.1,-0.4])

# The two diagonal supports are handed. The long tip meets the next-to-last hole in the shorter arm.
for s in sides:
    z = 120*s
    put(87082,grey,-60,-100,z,'xzY')
    put(4519,grey,-60,-100,100*s,'zyX')
    put(99008,tan,-20,-100,z,'xyz')
    put(32140,black,-60,-100,100*s,'YZx')
    for h in (-100,-120):
        pin(0,h,90*s,'zyX')
    pin(-60,-100,60*s,'Zyx' if s>0 else 'zyX',32054)
    stage(66 if s<0 else 71, 67 if s<0 else 72,
          "Start the tray-side brace with a grey pin bearing and two perpendicular axles. Add a short elbow and point the red pin towards the gears." if s<0 else "Mirror the pin bearing behind the rollers. Reverse the elbow so the red pin points inwards again.",
          "Bygg støtten ved rampen med et grått pinnelager og to vinkelrette aksler. Monter en kort vinkel og rett den røde pinnen mot tannhjulene." if s<0 else "Speil pinnelageret bak rullene. Snu vinkelen så den røde pinnen peker innover igjen.",
          "Соберите опору у лотка из серого держателя и двух перпендикулярных осей. Добавьте короткий уголок и направьте красный штифт к шестерням." if s<0 else "Зеркально повторите опору за роликами. Разверните уголок так, чтобы красный штифт снова смотрел внутрь.",
          "Baue die Stütze an der Rutsche mit einem grauen Stiftlager und zwei rechtwinkligen Achsen. Setze den kurzen Winkel mit dem roten Stift zu den Zahnrädern ein." if s<0 else "Spiegele das Stiftlager hinter den Walzen. Drehe den Winkel so um, dass der rote Stift wieder nach innen zeigt.", rear if s>0 else EYE)
    put(32184,red,0,-80,z,'xyz')
    put(32062,red,-10,-60,z)
    put(32271,black,-20,-60,z,'zXY' if s<0 else 'ZxY')
    pin(-10,-204,88*s,'XyZ',43093)
    put(32348,black,0,-120,z,'zXY' if s<0 else 'ZxY')
    bar(2,20,-100,z,'Yxz' if s<0 else 'yxZ')
    pin(-10,-120,z,'xyz',43093)
    stage(68 if s<0 else 73, 70 if s<0 else 75,
          "Pair a long and short angled arm. Pin the top edges together, then secure the brace over the tray between the two frames." if s<0 else "Close the second pair of angled arms. Fit it on the opposite edge, with the short arm facing the sensor.",
          "Sett sammen en lang og en kort vinkelarm. Fest de øvre endene og monter støtten over rampen mellom rammene." if s<0 else "Koble det andre vinkelarmparet. Monter det på motsatt kant med den korte armen mot sensoren.",
          "Соедините длинный и короткий изогнутые рычаги сверху. Закрепите опору над лотком между рамами." if s<0 else "Соедините вторую пару изогнутых рычагов. Поставьте её на противоположную сторону коротким рычагом к датчику.",
          "Verbinde einen langen und einen kurzen Winkelarm oben. Befestige die Stütze über der Rutsche zwischen beiden Rahmen." if s<0 else "Schließe das zweite Paar Winkelarme. Befestige es auf der gegenüberliegenden Seite mit dem kurzen Arm zum Sensor.", rear if s>0 else EYE)

# Offset base extension and the second pivot for the display.
bar(7,260,0,0,'zyX')
for x in (200,220,240):
    pin(x,-20,0,'Yxz',6558)
bar(9,280,-20,0,'zyX')
bar(13,320,-40,0,'zyX')
for x in (260,280,300,360,440):
    pin(x,-20,0,'yxZ',6558)
stage(76, 77,
      "Extend the base under the sensor with a 7-hole beam. Stack the 9- and 13-hole beams over it. Leave the last blue pins pointing down for the far foot.",
      "Forleng sokkelen under sensoren med en 7-hullsbjelke. Legg bjelkene med 9 og 13 hull over. La de siste blå pinnene peke ned mot den ytre foten.",
      "Удлините основание под датчиком балкой на 7 отверстий. Сверху поставьте балки на 9 и 13 отверстий. Крайние синие штифты направьте вниз к дальней опоре.",
      "Verlängere den Sockel unter dem Sensor mit einem 7er-Träger. Lege den 9er- und den 13er-Träger darauf. Lass die letzten blauen Stifte für den äußeren Fuß nach unten weisen.", sensor)
for x in (380,420):
    bar(7,x,0,0)
for z in (-60,40):
    pin(400,0,z,'xyz',6558)
put(32526,black,400,0,-80,'ZxY')
put(32009,black,400,0,-60,'zxy')
put(4519,grey,400,0,60)
put(3713,red,400,0,-20,'Zyx')
for z in (-20,20):
    put(3706,black,410,0,z)
put(32184,red,460,0,0,'xZy')
stage(78, 80,
      "Build the outer foot across two 7-hole beams. Raise the bent leg at one end. Thread two black shafts through the opposite end and join them with a red block.",
      "Bygg den ytre foten over to 7-hullsbjelker. Reis vinkelbenet i den ene enden. Tre to svarte aksler gjennom motsatt ende og koble dem med en rød kloss.",
      "Соберите дальнюю опору на двух балках с 7 отверстиями. С одного края поднимите изогнутую ногу. С другого проденьте две чёрные оси и соедините их красным блоком.",
      "Baue den äußeren Fuß quer zu zwei 7er-Trägern. Stelle das gebogene Bein an einem Ende auf. Führe am anderen Ende zwei schwarze Wellen ein und verbinde sie mit einem roten Block.", rear)
put(32184,red,360,0,0,'xZy')
pin(390,-160,-60,'xyz',43093)
for y,z in ((-40,-60),(-80,-60),(-40,-80),(-80,-80)):
    pin(390,y,z)
pin(410,-60,-80)
put(32184,red,440,0,0,'xZy')
put(32291,red,380,-60,-70,'zYx')
put(41678,red,380,-60,-70,'zXY')
put(32062,red,380,-60,-70,'zyX')
stage(81, 83,
      "Insert the five black pins and the blue top pivot. Fit the paired split blocks. Press the outer foot onto the projecting pins at the end of the rail.",
      "Sett i fem svarte pinner og den blå toppinnen. Monter det delte klossparet. Trykk den ytre foten på pinnene i bjelkeenden.",
      "Вставьте пять чёрных штифтов и верхний синий шарнир. Установите пару разрезных блоков. Нажмите на дальнюю опору, закрепив её на выступающих штифтах балки.",
      "Setze fünf schwarze Stifte und den oberen blauen Drehstift ein. Befestige die beiden geteilten Blöcke. Drücke den äußeren Fuß auf die vorstehenden Stifte am Trägerende.", sensor)

# 3-4-5 inclination. The assembly coordinates below share a single transform.
pitch = -36.86989765


def display(x, y, z):
    return (280+x, -132+0.6*y-0.8*z, -120+0.8*y+0.6*z)

for s in sides:
    bar(9,*display(100*s,20,0),tilt('zxy',pitch))
    for z in (-80,80):
        pin(*display(90*s,20,z),across(-s),32054)
stage(84, 84,
      "Put a red stop pin at each end of both 9-hole rails. Set the rails at equal angles, with all four pins pointing towards the EV3.",
      "Sett en rød stoppepinne i hver ende av begge 9-hullsbjelkene. Monter bjelkene med lik helling og alle fire pinnene inn mot EV3.",
      "Вставьте красные штифты с упором в концы двух балок на 9 отверстий. Наклоните балки одинаково и направьте четыре штифта внутрь к EV3.",
      "Stecke rote Anschlagstifte in die Enden beider 9er-Träger. Stelle die Träger gleich schräg, alle vier Stifte zeigen zum EV3.", [1.2,-0.4,-0.7])
put(95646,white,*display(0,0,0),tilt('xzY',pitch))
stage(85, 86,
      "Seat the EV3 with the screen above the keys. Use two 25 cm cables. Connect the medium motor to A and the colour sensor to 3. Route both behind the display.",
      "Sett inn EV3 med skjermen over tastene. Bruk to 25 cm kabler. Koble den mellomstore motoren til A og fargesensoren til 3. Før begge bak skjermen.",
      "Установите EV3 экраном над кнопками. Возьмите два кабеля по 25 см. Подключите средний мотор к A, датчик цвета к 3. Проложите кабели за экраном.",
      "Setze den EV3 mit dem Bildschirm über den Tasten ein. Verwende zwei 25-cm-Kabel. Verbinde den mittleren Motor mit A und den Farbsensor mit 3. Führe beide hinter dem Bildschirm entlang.", [0.6,-0.55,-1.3])
for s in sides:
    for z in (-80,-40):
        pin(*display(90*s,0,z))
    put(64393 if s>0 else 64681,white,*display(100*s,0,-120),tilt('zXY' if s>0 else 'ZxY',pitch))
stage(87, 88,
      "Insert two black pins per side and add the long white panels beside the keys, tips upwards. Keep the tray clear at the entry to the four rollers.",
      "Sett i to svarte pinner på hver side og monter de lange hvite panelene ved tastene med spissene opp. Hold rampen fri ved inngangen til de fire rullene.",
      "Вставьте по два чёрных штифта с каждой стороны и установите длинные белые панели по бокам кнопок остриём вверх. Оставьте лоток перед четырьмя роликами свободным.",
      "Setze links und rechts je zwei schwarze Stifte ein. Montiere die langen weißen Verkleidungen neben den Tasten mit den Spitzen nach oben. Halte die Rutsche vor den vier Walzen frei.", [0.6,-0.55,-1.3])
